"""Backend render qua skinhook.dll — 100% NervFixed trên game thread."""

from __future__ import annotations

import time

import app_log
from injector import eject, inject, is_built, is_loaded
from ipc import IPCServer, get_ipc
from internal import InternalFunctions
from memory import Memory


class DLLRenderBackend:
    supports_knife_model = True
    skip_restore = False

    def __init__(self, mem: Memory) -> None:
        self.mem = mem
        self._ipc = get_ipc()
        self._internals = InternalFunctions(mem, quiet=True, enable_calls=False)
        self.last_error = ""
        self._hook_ok = False

    def _wait_ready(self, timeout: float = 15.0) -> int:
        deadline = time.time() + timeout
        while time.time() < deadline:
            state = self._ipc.dll_ready
            if state in (1, 2):
                return state
            time.sleep(0.25)
        return self._ipc.dll_ready

    def ensure_injected(self) -> bool:
        self.last_error = ""
        if not is_built():
            self.last_error = "Chưa build skinhook.dll"
            app_log.error(self.last_error)
            return False

        if is_loaded(self.mem.pm):
            state = self._wait_ready(timeout=2.0)
            if state == 1:
                self._ipc.set_functions(self._internals.addresses())
                self._hook_ok = True
                # Stale freeze từ session trước / death-lock sót → chặn skin mãi.
                try:
                    if self._ipc.frozen:
                        self._ipc.set_freeze(False)
                        app_log.warn("DLL: clear stale freeze trên reconnect")
                except Exception:  # noqa: BLE001
                    pass
                self._sync_schema_offsets()
                return True
            if state == 2:
                self._hook_ok = False
                app_log.warn("DLL: VMT FrameStageNotify thất bại — Nerv mode cần hook OK")
                return False
            eject(self.mem.pm)
            time.sleep(0.5)
            self._ipc.reset()

        app_log.info("DLL: inject skinhook ...")
        t0 = time.perf_counter()
        try:
            import event_trace
            event_trace.emit("INJECT", "begin")
        except Exception:  # noqa: BLE001
            pass
        if not inject(self.mem.pm):
            self.last_error = "Inject DLL thất bại"
            app_log.error(self.last_error)
            try:
                import event_trace
                event_trace.emit(
                    "INJECT", "fail",
                    reason="inject",
                    dur_ms=int((time.perf_counter() - t0) * 1000),
                )
            except Exception:  # noqa: BLE001
                pass
            return False

        state = self._wait_ready()
        if state == 1:
            self._ipc.set_functions(self._internals.addresses())
            self._hook_ok = True
            self._sync_schema_offsets()
            app_log.info("DLL: FrameStageNotify VMT hooked — Nerv rebuild trên game thread")
            try:
                import event_trace
                event_trace.emit(
                    "INJECT", "ok",
                    dll_ready=1, hook=True,
                    dur_ms=int((time.perf_counter() - t0) * 1000),
                )
            except Exception:  # noqa: BLE001
                pass
            return True
        if state == 2:
            self._hook_ok = False
            self.last_error = "Hook FrameStageNotify (VMT) thất bại"
            app_log.error(self.last_error)
            try:
                import event_trace
                event_trace.emit(
                    "INJECT", "fail",
                    reason="hook", dll_ready=2,
                    dur_ms=int((time.perf_counter() - t0) * 1000),
                )
            except Exception:  # noqa: BLE001
                pass
            return False
        self.last_error = "DLL không phản hồi IPC"
        app_log.error(f"{self.last_error} (dll_ready={state})")
        try:
            import event_trace
            event_trace.emit(
                "INJECT", "fail",
                reason="timeout", dll_ready=int(state),
                dur_ms=int((time.perf_counter() - t0) * 1000),
            )
        except Exception:  # noqa: BLE001
            pass
        return False

    @property
    def available(self) -> bool:
        return is_built()

    @property
    def hook_ok(self) -> bool:
        return self._hook_ok

    def _sync_schema_offsets(self, off: object | None = None) -> None:
        """Đẩy offsets cs2-dumper vào DLL (mode 9) — sticky/FSN khỏi lệch schema."""
        try:
            if off is None:
                from offsets import load as load_offsets
                off = load_offsets()
            ok = self._ipc.publish_schema_offsets(off)
            if ok:
                app_log.info("DLL: schema offsets synced (mode 9)")
            else:
                app_log.warn("DLL: schema offset sync skipped/failed — dùng default native")
        except Exception as exc:  # noqa: BLE001
            app_log.warn(f"DLL: schema offset sync error: {exc}")

    def rebuild_nerv(
        self,
        weapon: int,
        hud_weapon: int,
        mask: int,
        *,
        rebuild_mode: int = 2,
        subclass_def: int = 0,
        model_path: str = "",
        paint_kit: int = 0,
        seed: int = 0,
        wear: float = 0.01,
        attr_vector: int = 0,
        wait: bool = True,
        timeout: float = 2.5,
    ) -> bool:
        if not self._hook_ok:
            return False
        if not weapon:
            return False
        if self._ipc.frozen and rebuild_mode not in (4, 5, 8, 9, 10):
            return False
        kwargs = dict(
            mesh_mask=mask,
            hud_weapon=hud_weapon,
            rebuild_mode=rebuild_mode,
            subclass_def=subclass_def,
            model_path=model_path,
            paint_kit=paint_kit,
            seed=seed,
            wear=wear,
            attr_vector=attr_vector,
        )
        if wait:
            ok = self._ipc.request_rebuild(weapon, timeout=timeout, **kwargs)
            if not ok:
                app_log.warn(f"Nerv: rebuild timeout 0x{weapon:X} mode={rebuild_mode}")
            return ok
        return self._ipc.request_rebuild_async(weapon, **kwargs)

    def apply_gun_instant(
        self,
        weapon: int,
        hud_weapon: int,
        mask: int,
        *,
        paint_kit: int,
        seed: int,
        wear: float,
        attr_vector: int,
        wait: bool = False,
        timeout: float = 2.5,
    ) -> bool:
        """Attr + UpdateSkin light (mode 2) — KHÔNG mode 6 Full/HUD wipe.

        Log 003154: mode=6 ready=1 done=0 treo → cs2 exit ngay vào trận.
        Mode 2 đã hỗ trợ attr_vector + ApplySkinVisualLight an toàn hơn.
        """
        return self.rebuild_nerv(
            weapon, hud_weapon, mask,
            rebuild_mode=2,
            paint_kit=paint_kit,
            seed=seed,
            wear=wear,
            attr_vector=attr_vector,
            wait=wait,
            timeout=timeout,
        )

    def apply_knife_instant(
        self,
        weapon: int,
        hud_weapon: int,
        mask: int,
        *,
        subclass_def: int,
        model_path: str,
        paint_kit: int,
        seed: int,
        wear: float,
        attr_vector: int,
        wait: bool = False,
        timeout: float = 2.5,
    ) -> bool:
        """Mode 7: SetModel+Attr + Andromeda visual cùng 1 FSN."""
        return self.rebuild_nerv(
            weapon, hud_weapon, mask,
            rebuild_mode=7,
            subclass_def=subclass_def,
            model_path=model_path,
            paint_kit=paint_kit,
            seed=seed,
            wear=wear,
            attr_vector=attr_vector,
            wait=wait,
            timeout=timeout,
        )

    def cancel_pending(self) -> None:
        try:
            self._ipc.cancel_pending()
        except Exception:  # noqa: BLE001
            pass

    def set_freeze(self, enabled: bool) -> None:
        """Freeze DLL ProcessRebuild — bắt buộc lúc chết để tránh SetModel trên entity stale."""
        try:
            self._ipc.set_freeze(enabled)
        except Exception:  # noqa: BLE001
            pass

    @property
    def frozen(self) -> bool:
        try:
            return self._ipc.frozen
        except Exception:  # noqa: BLE001
            return False

    @property
    def ipc_busy(self) -> bool:
        try:
            return self._ipc.ipc_busy
        except Exception:  # noqa: BLE001
            return False

    @property
    def last_status(self) -> int:
        try:
            return int(self._ipc.last_status)
        except Exception:  # noqa: BLE001
            return 0

    def last_apply_ok(self) -> bool:
        """Lệnh async vừa xong có apply thật hay bị DLL bỏ (warm/stale/freeze).

        Lỗi đọc IPC = fail-closed: coi như chưa apply để caller retry, còn hơn
        đánh DONE cho lệnh không chạy (skin cold vĩnh viễn).
        """
        try:
            return bool(self._ipc.last_apply_ok())
        except Exception:  # noqa: BLE001
            return False

    def release_stale_slot(self) -> bool:
        """Giải phóng cmd slot của lệnh treo vĩnh viễn (FSN đã chết).

        Mở cờ ready/done cũng là cho phép lệnh sau ghi đè payload. Nếu FSN chỉ
        kẹt chứ chưa chết, nó đã validate `weapon` từ đầu rồi mới đọc tiếp
        model_path/attr_vector — con trỏ của lệnh khác lọt vào giữa là ghi bậy.
        Zero payload trước: FSN tỉnh dậy chỉ đọc được 0 và tự bail.
        """
        try:
            shm = self._ipc.shm
            # Đổi mode TRƯỚC khi zero weapon. weapon=0 + mode visual = Regen
            # trên DLL cũ (crash vào trận). Mode 5 = AttrRemove, null là no-op.
            shm.rebuild_full = 5
            shm.weapon = 0
            shm.hud_weapon = 0
            shm.attr_vector = 0
            shm.paint_kit = 0
            shm.mesh_mask = 0
            shm.model_path = b"\x00"
            # reserved2 vẫn là 0 của lệnh chưa chạy → last_apply_ok() sẽ báo OK
            # và caller mark skin DONE giả. Đóng cờ status trước khi mở slot.
            shm.reserved2 = 0xFD
            shm.cmd_ready = 0
            shm.cmd_done = 1
            return True
        except Exception:  # noqa: BLE001
            return False

    def ipc_snapshot(self) -> str:
        try:
            return self._ipc.ipc_snapshot()
        except Exception as exc:  # noqa: BLE001
            return f"ipc_err={exc}"

    def wait_idle(self, timeout: float = 1.0) -> bool:
        try:
            return self._ipc.wait_idle(timeout)
        except Exception:  # noqa: BLE001
            return False

    def safe_regen(self, *, timeout: float = 2.5) -> bool:
        if not self._hook_ok:
            return False
        self.wait_idle(1.5)
        self.cancel_pending()
        ok = self._ipc.request_rebuild(0, mesh_mask=0, rebuild_mode=0, timeout=timeout)
        if not ok:
            app_log.warn("Nerv: RegenerateWeaponSkins timeout")
            self.cancel_pending()
            self.wait_idle(0.5)
        return ok

    def set_body_group(
        self, pawn: int, *, wait: bool = True, force: bool = False, team: int = 0,
        arms: int = 0,
    ) -> bool:
        """Gọi SetBodyGroup trên pawn — refresh model găng (game thread).

        force=False: cùng pawn thì DLL không gọi game (respawn DM).
        force=True + team khác: pawn chỉ set group 1. Arms (viewmodel tay)
        mới được 0→1 — đó là model first-person.
        team: 2 hoặc 3, ghi vào subclass_def để DLL biết phe.
        """
        if not self._hook_ok or not pawn:
            return False
        if self._ipc.frozen:
            try:
                import event_trace
                event_trace.emit("API", "set_body_skip_freeze", pawn=int(pawn), mirror=False)
            except Exception:  # noqa: BLE001
                pass
            return False
        # A16: ưu tiên async; sync không cancel IPC (cancel giữa FSN = crash).
        if wait:
            # Sync Body giữ GIL = tụt FPS + Q trễ (audit P19) — chặn ngắn thôi.
            self.wait_idle(0.05)
            ok = self._ipc.request_rebuild(
                pawn, mesh_mask=0, hud_weapon=int(arms or 0), rebuild_mode=3,
                timeout=0.6, subclass_def=int(team) & 0xFF, force_body=force,
            )
            try:
                import event_trace
                event_trace.api("dll.set_body", ok=ok, pawn=int(pawn), wait=True)
            except Exception:  # noqa: BLE001
                pass
            return ok
        ok = self._ipc.request_rebuild_async(
            pawn, mesh_mask=0, hud_weapon=int(arms or 0), rebuild_mode=3,
            subclass_def=int(team) & 0xFF, force_body=force,
        )
        try:
            import event_trace
            event_trace.api("dll.set_body", ok=ok, pawn=int(pawn), wait=False, mirror=False)
        except Exception:  # noqa: BLE001
            pass
        return ok

    def inject_attrs(
        self,
        vector_addr: int,
        paint_kit: int,
        seed: int,
        wear: float,
        *,
        timeout: float = 1.2,
    ) -> bool:
        """GameAlloc + gắn CUtlVector attrs trên game thread (mode 4)."""
        if not self._hook_ok or not vector_addr or paint_kit <= 0:
            return False
        import struct
        wear_bits = struct.unpack("<I", struct.pack("<f", float(wear)))[0]
        # Chờ lệnh đang chạy — không cancel (cancel giữa rebuild = crash).
        # Timeout ngắn: treo mode=4 quá lâu = crash chọn team (log 23:40).
        if not self.wait_idle(0.5):
            return False
        return self._ipc.request_rebuild(
            vector_addr,
            mesh_mask=int(seed),
            hud_weapon=wear_bits,
            rebuild_mode=4,
            subclass_def=int(paint_kit),
            timeout=timeout,
            allow_when_frozen=True,
        )

    def inject_inventory_item(
        self,
        *,
        item_id: int,
        def_index: int,
        paint_kit: int = 0,
        seed: int = 0,
        wear: float = 0.01,
        quality: int = 4,
        rarity: int = 6,
        slot: int = -1,
        team: int = 0,
        attr_defs_pack: bytes | None = None,
        timeout: float = 2.5,
    ) -> tuple[bool, int, int]:
        """Mode 8: SOCache inject + paint attrs + optional Equip.

        Returns (ok, status, item_id).
        """
        if not self._hook_ok or def_index <= 0:
            return False, -1, 0
        if not self.wait_idle(0.8):
            return False, -1, 0
        return self._ipc.request_inventory_inject(
            item_id=item_id,
            def_index=def_index,
            paint_kit=paint_kit,
            seed=seed,
            wear=wear,
            quality=quality,
            rarity=rarity,
            slot=slot,
            team=team,
            attr_defs_pack=attr_defs_pack,
            timeout=timeout,
        )

    def equip_inventory_item(
        self,
        *,
        item_id: int,
        slot: int,
        team: int = 0,
        timeout: float = 1.2,
    ) -> tuple[bool, int]:
        """Mode 10: Equip loadout slot → SOCache item_id (hub visibility path)."""
        if not self._hook_ok or int(item_id) <= 0 or int(slot) < 0:
            return False, -1
        if not self.wait_idle(0.8):
            return False, -1
        return self._ipc.request_inventory_equip(
            item_id=item_id,
            slot=slot,
            team=team,
            timeout=timeout,
        )

    def remove_attrs(self, vector_addr: int, *, timeout: float = 1.0) -> bool:
        """GameFree attribute list trên game thread (mode 5)."""
        if not self._hook_ok or not vector_addr:
            return False
        # Không ghi đè SetModel/UpdateSkin đang chạy — overwrite = crash spawn.
        if not self.wait_idle(0.5):
            return False
        return self._ipc.request_rebuild(
            vector_addr,
            mesh_mask=0,
            hud_weapon=0,
            rebuild_mode=5,
            timeout=timeout,
            allow_when_frozen=True,
        )

    def request_global_regen(self, *, timeout: float = 0.4) -> bool:
        return self.safe_regen(timeout=timeout)

    def close(self) -> None:
        try:
            self._ipc.close()
        except Exception:  # noqa: BLE001
            pass
