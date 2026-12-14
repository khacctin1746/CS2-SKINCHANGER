"""IPC shared memory giữa Python và skinhook.dll."""

from __future__ import annotations

import ctypes
import time
from ctypes import wintypes

IPC_NAME = "Local\\CS2SkinChangerIPC_v2"
IPC_VERSION = 5
IPC_SIZE = 512
IPC_MAX_WEAPONS = 32
# Andromeda SOC sticky — reserved1 high byte (cmd_ready==0).
SOC_STICKY_MAGIC = 0xA5000000

# reserved2 khi DLL KHÔNG apply thật — Python không được đánh DONE:
#   0xF9 = Python tự hủy lệnh trước khi FSN chạy (cancel_pending)
#   0xFA = SetBodyGroup bị debounce trong DLL (chưa tới hạn) → Body chưa xảy ra
#   0xFB = model vừa SetModel chưa resolve (chống crash rút dao) → retry
#   0xFC = entity stale (vtable không thuộc module) → resolve lại ptr
#   0xFD = freeze (đang chết) skip
#   0xFE = lệnh chạy ngoài FSN → retry stage-7 sau
# Mọi mã >= 0xF9 là status: SOC sticky (quality) không được đọc nhầm (P18/S26).
DLL_STATUS_CANCELLED = 0xF9
DLL_STATUS_BODY_DEBOUNCE = 0xFA
DLL_STATUS_MODEL_WARM = 0xFB
DLL_STATUS_STALE_ENTITY = 0xFC
DLL_STATUS_FROZEN = 0xFD
DLL_STATUS_OFF_THREAD = 0xFE
DLL_SKIP_STATUS = frozenset({0xF9, 0xFA, 0xFB, 0xFC, 0xFD, 0xFE})

_kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
_kernel32.CreateFileMappingW.restype = wintypes.HANDLE
_kernel32.MapViewOfFile.restype = wintypes.LPVOID
_kernel32.UnmapViewOfFile.argtypes = [wintypes.LPCVOID]
_kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
_kernel32.GetLastError.restype = wintypes.DWORD

_ERROR_ALREADY_EXISTS = 183
_ipc_singleton: "IPCServer | None" = None


class SkinIPC(ctypes.Structure):
    _pack_ = 8
    _fields_ = [
        ("version", ctypes.c_uint32),
        ("cmd_ready", ctypes.c_uint32),
        ("cmd_done", ctypes.c_uint32),
        ("dll_ready", ctypes.c_uint32),
        ("weapon", ctypes.c_uint64),
        ("hud_weapon", ctypes.c_uint64),
        ("fn_regen", ctypes.c_uint64),
        ("fn_update_subclass", ctypes.c_uint64),
        ("fn_update_composite", ctypes.c_uint64),
        ("fn_update_composite_set", ctypes.c_uint64),
        ("fn_update_skin", ctypes.c_uint64),
        ("fn_set_model", ctypes.c_uint64),
        ("mesh_mask", ctypes.c_int32),
        ("rebuild_full", ctypes.c_uint32),
        ("subclass_def", ctypes.c_uint32),
        ("freeze", ctypes.c_uint32),
        ("model_path", ctypes.c_char * 88),
        ("paint_kit", ctypes.c_uint32),
        ("seed", ctypes.c_int32),
        ("wear", ctypes.c_float),
        ("attr_vector", ctypes.c_uint64),
        ("reserved0", ctypes.c_uint32),
        ("reserved1", ctypes.c_uint32),
        ("reserved2", ctypes.c_uint32),
        ("local_pawn", ctypes.c_uint64),
        ("local_controller", ctypes.c_uint64),
        ("cached_weapon_count", ctypes.c_uint32),
        ("cached_active_handle", ctypes.c_uint32),
        ("cached_active_weapon", ctypes.c_uint64),
        ("cached_weapons", ctypes.c_uint64 * IPC_MAX_WEAPONS),
    ]


class IPCServer:
    """Python tạo shared memory, DLL đọc lệnh rebuild."""

    PAGE_READWRITE = 0x04
    FILE_MAP_ALL_ACCESS = 0xF001F

    def __init__(self) -> None:
        self._handle = _kernel32.CreateFileMappingW(
            wintypes.HANDLE(-1), None, self.PAGE_READWRITE, 0, IPC_SIZE, IPC_NAME,
        )
        if not self._handle:
            raise OSError("CreateFileMappingW failed")
        already = _kernel32.GetLastError() == _ERROR_ALREADY_EXISTS
        self._ptr = _kernel32.MapViewOfFile(self._handle, self.FILE_MAP_ALL_ACCESS, 0, 0, IPC_SIZE)
        if not self._ptr:
            raise OSError("MapViewOfFile failed")
        self.shm = SkinIPC.from_address(self._ptr)
        # reserved2 kiêm hai vai: status lệnh vừa xong VÀ quality của SOC sticky.
        # Sticky publish đè lên status chưa ai đọc → last_status thấy quality
        # (số nhỏ) và coi lệnh bị bỏ là thành công. Giữ lại status thật ở đây.
        self._sticky_hid_status = False
        self._status_before_sticky = 0
        if not already:
            ctypes.memset(ctypes.byref(self.shm), 0, IPC_SIZE)
            self.shm.version = IPC_VERSION
        elif int(self.shm.version) < IPC_VERSION:
            self.shm.version = IPC_VERSION

    def set_functions(self, addrs: dict[str, int]) -> None:
        self.shm.fn_regen = addrs.get("RegenerateWeaponSkins", 0)
        self.shm.fn_update_subclass = addrs.get("UpdateSubclass", 0)
        self.shm.fn_update_composite = addrs.get("UpdateCompositeMaterial", 0)
        self.shm.fn_update_composite_set = addrs.get("UpdateCompositeMaterialSet", 0)
        self.shm.fn_update_skin = addrs.get("UpdateSkin", 0)
        self.shm.fn_set_model = addrs.get("SetModel", 0)

    def _fill_rebuild(
        self,
        weapon: int,
        mesh_mask: int,
        *,
        hud_weapon: int = 0,
        rebuild_mode: int = 2,
        subclass_def: int = 0,
        model_path: str = "",
        paint_kit: int = 0,
        seed: int = 0,
        wear: float = 0.01,
        attr_vector: int = 0,
        force_body: bool = False,
    ) -> None:
        # CRITICAL: tắt SOC sticky TRƯỚC khi ghi mesh_mask/quality/cmd fields.
        # Nếu ghi mesh trước → FSN còn magic A5 sẽ nhầm mesh_mask = StatTrak.
        if (int(self.shm.reserved1) & 0xFF000000) == SOC_STICKY_MAGIC:
            self.shm.reserved1 = 0
        self.shm.cmd_done = 0
        self.shm.weapon = weapon
        self.shm.hud_weapon = hud_weapon
        self.shm.mesh_mask = mesh_mask
        self.shm.rebuild_full = int(rebuild_mode)
        self.shm.subclass_def = int(subclass_def)
        path = model_path.encode("ascii", errors="ignore")[:87]
        self.shm.model_path = path + b"\x00"
        self.shm.paint_kit = int(paint_kit) & 0xFFFFFFFF
        self.shm.seed = int(seed)
        self.shm.wear = float(wear) if wear >= 0.0 else 0.01
        self.shm.attr_vector = int(attr_vector) & 0xFFFFFFFFFFFFFFFF
        # Cmd chiếm IPC — reserved1 không còn sticky magic.
        if int(rebuild_mode) == 3:
            self.shm.reserved1 = 1 if force_body else 0
        else:
            self.shm.reserved1 = 0
        # reserved2 chỉ dùng sticky quality — clear để tránh quality=255 từ mode9.
        if int(rebuild_mode) != 8:
            self.shm.reserved2 = 0
        # Lệnh mới sở hữu ô status → bỏ snapshot của sticky trước đó.
        self._sticky_hid_status = False

    def _abandon_slot(self, reason: str = "timeout") -> None:
        """Hạ cờ cmd khi hết giờ — KHÔNG zero weapon.

        weapon=0 là tín hiệu Regen (mode 0). Zero giữa lúc FSN đang
        ProcessRebuild → DLL gọi RegenerateWeaponSkins lúc loading/spawn
        = crash cs2 khi vào trận. Payload để nguyên: lệnh đang chạy sẽ
        xong với con trỏ cũ; lệnh chưa chạy thì cmd_ready=0 nên bỏ.
        reserved2=0xFD → last_apply_ok() = False.
        """
        try:
            self.shm.reserved2 = 0xFD
            self.shm.cmd_ready = 0
            self.shm.cmd_done = 1
            self._sticky_hid_status = False
        except Exception:  # noqa: BLE001
            return
        try:
            import event_trace
            event_trace.emit(
                "IPC", "slot_abandon",
                reason=reason,
                mode=int(self.shm.rebuild_full),
                mirror=False,
            )
        except Exception:  # noqa: BLE001
            pass

    def request_inventory_inject(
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
        timeout: float = 3.0,
    ) -> tuple[bool, int, int]:
        """Mode 8: SOCache inject + paint attrs + optional Equip.

        Returns (ok, status, item_id). 0=ok, 8=equip fail (SOCache ok),
        12=in SOCache no paint, 9=no attr defs, -1=timeout.

        reserved1 pack: low8=quality, bits8..11=schema rarity (1..7).
        """
        if self.shm.cmd_ready and not self.shm.cmd_done:
            return False, -1, 0
        if int(self.shm.dll_ready) < 1:
            return False, -1, 0
        # Disarm SOC sticky trước khi ghi mesh_mask=slot / reserved1=quality.
        if (int(self.shm.reserved1) & 0xFF000000) == SOC_STICKY_MAGIC:
            self.shm.reserved1 = 0
        self.shm.cmd_done = 0
        self.shm.reserved2 = 0xFF
        self._sticky_hid_status = False
        self.shm.weapon = int(item_id) & 0xFFFFFFFFFFFFFFFF
        self.shm.hud_weapon = int(team) & 0xFF
        self.shm.mesh_mask = int(slot)
        self.shm.rebuild_full = 8
        self.shm.subclass_def = int(def_index) & 0xFFFF
        self.shm.paint_kit = int(paint_kit) & 0xFFFFFFFF
        self.shm.seed = int(seed)
        self.shm.wear = float(wear) if wear >= 0.0 else 0.01
        self.shm.attr_vector = 0
        q = int(quality) & 0xFF
        r = int(rarity) & 0xF
        if r <= 0:
            r = 6
        self.shm.reserved1 = q | (r << 8)
        # Pack 3×u64 attr defs into model_path. Must use addressof — accessing
        # c_char_Array returns bytes, so memmove(self.shm.model_path, ...) was a no-op
        # (DLL saw zeros → status 9).
        mp_off = SkinIPC.model_path.offset
        base = ctypes.addressof(self.shm)
        ctypes.memset(base + mp_off, 0, 88)
        if attr_defs_pack and len(attr_defs_pack) >= 24:
            ctypes.memmove(base + mp_off, attr_defs_pack, 24)
            # Also stash paint def in attr_vector as belt-and-suspenders.
            self.shm.attr_vector = int.from_bytes(attr_defs_pack[:8], "little")
        self.shm.cmd_ready = 1
        deadline = time.time() + timeout
        while time.time() < deadline:
            if self.shm.cmd_done:
                st = int(self.shm.reserved2)
                out_id = int(self.shm.weapon) or int(self.shm.attr_vector)
                self.shm.cmd_ready = 0
                return st in (0, 8), st, out_id  # 12=unpainted → not ok for SOC bind
            time.sleep(0.002)
        self._abandon_slot("inv_inject_timeout")
        return False, -1, 0

    def request_inventory_equip(
        self,
        *,
        item_id: int,
        slot: int,
        team: int = 0,
        timeout: float = 1.5,
    ) -> tuple[bool, int]:
        """Mode 10: EquipItemInLoadout only (item đã có trong SOCache).

        Returns (ok, status). 0=ok, 8=bad args / no equip fn, -1=timeout.
        """
        if self.shm.cmd_ready and not self.shm.cmd_done:
            return False, -1
        if int(self.shm.dll_ready) < 1:
            return False, -1
        if int(item_id) <= 0 or int(slot) < 0:
            return False, 8
        if (int(self.shm.reserved1) & 0xFF000000) == SOC_STICKY_MAGIC:
            self.shm.reserved1 = 0
        self.shm.cmd_done = 0
        self.shm.reserved2 = 0xFF
        self._sticky_hid_status = False
        self.shm.weapon = int(item_id) & 0xFFFFFFFFFFFFFFFF
        self.shm.hud_weapon = int(team) & 0xFF
        self.shm.mesh_mask = int(slot)
        self.shm.rebuild_full = 10
        self.shm.subclass_def = 0
        self.shm.paint_kit = 0
        self.shm.seed = 0
        self.shm.wear = 0.0
        self.shm.attr_vector = 0
        self.shm.reserved1 = 0
        self.shm.cmd_ready = 1
        deadline = time.time() + timeout
        while time.time() < deadline:
            if self.shm.cmd_done:
                st = int(self.shm.reserved2)
                self.shm.cmd_ready = 0
                return st == 0, st
            time.sleep(0.002)
        self._abandon_slot("inv_equip_timeout")
        return False, -1

    def request_rebuild_async(
        self,
        weapon: int,
        mesh_mask: int = 1,
        *,
        hud_weapon: int = 0,
        rebuild_mode: int = 2,
        subclass_def: int = 0,
        model_path: str = "",
        paint_kit: int = 0,
        seed: int = 0,
        wear: float = 0.01,
        attr_vector: int = 0,
        force_body: bool = False,
    ) -> bool:
        """Gửi lệnh rebuild không chờ — DLL xử lý ở frame stage 7 (NervFixed temple)."""
        if self.shm.freeze:
            return False
        if self.shm.cmd_ready and not self.shm.cmd_done:
            return False
        self._fill_rebuild(
            weapon, mesh_mask,
            hud_weapon=hud_weapon, rebuild_mode=rebuild_mode,
            subclass_def=subclass_def, model_path=model_path,
            paint_kit=paint_kit, seed=seed, wear=wear, attr_vector=attr_vector,
            force_body=force_body,
        )
        self.shm.cmd_ready = 1
        try:
            import event_trace
            event_trace.emit_throttled(
                f"ipc_async:{int(rebuild_mode)}",
                "IPC", "cmd_async",
                every_sec=0.15,
                mode=int(rebuild_mode),
                mode_name=event_trace.ipc_mode_name(rebuild_mode),
                weapon=int(weapon),
                hud=int(hud_weapon), paint=int(paint_kit),
                mask=int(mesh_mask), subclass=int(subclass_def),
            )
        except Exception:  # noqa: BLE001
            pass
        return True

    def request_rebuild(
        self,
        weapon: int,
        mesh_mask: int = 1,
        *,
        hud_weapon: int = 0,
        rebuild_mode: int = 2,
        subclass_def: int = 0,
        model_path: str = "",
        paint_kit: int = 0,
        seed: int = 0,
        wear: float = 0.01,
        attr_vector: int = 0,
        timeout: float = 8.0,
        allow_when_frozen: bool = False,
        force_body: bool = False,
    ) -> bool:
        if self.shm.freeze and not allow_when_frozen:
            return False
        if self.shm.cmd_ready and not self.shm.cmd_done:
            return False
        self._fill_rebuild(
            weapon, mesh_mask,
            hud_weapon=hud_weapon, rebuild_mode=rebuild_mode,
            subclass_def=subclass_def, model_path=model_path,
            paint_kit=paint_kit, seed=seed, wear=wear, attr_vector=attr_vector,
            force_body=force_body,
        )
        self.shm.cmd_ready = 1
        t0 = time.perf_counter()
        try:
            import event_trace
            event_trace.emit(
                "IPC", "cmd_sync_begin",
                mode=int(rebuild_mode),
                mode_name=event_trace.ipc_mode_name(rebuild_mode),
                weapon=int(weapon), paint=int(paint_kit),
                timeout_ms=int(timeout * 1000), mirror=False,
            )
        except Exception:  # noqa: BLE001
            pass
        ok = False
        done = False
        deadline = time.time() + timeout
        sleep_s = 0.004  # audit A15 — đừng spin 1ms
        while time.time() < deadline:
            if self.shm.freeze and not allow_when_frozen:
                break
            if self.shm.cmd_done:
                done = True
                status = int(getattr(self.shm, "reserved2", 0) or 0)
                ok = status not in DLL_SKIP_STATUS
                break
            time.sleep(sleep_s)
            # Backoff — đỡ spin GIL khi FSN chậm / CS2 hitch.
            sleep_s = min(0.012, sleep_s * 1.35)
        # Hết giờ / freeze cắt ngang mà không clear ready → ipc_busy kẹt True,
        # mọi lệnh cosmetic sau đó bị chặn tới khi _recover_hung_ipc() dọn ở
        # giây thứ 12. Đường sync phải tự trả ô như inventory inject/equip.
        if not done:
            self._abandon_slot("rebuild_timeout")
        try:
            import event_trace
            event_trace.api(
                f"ipc.{event_trace.ipc_mode_name(rebuild_mode)}",
                ok=ok,
                dur_ms=(time.perf_counter() - t0) * 1000,
                mode=int(rebuild_mode), weapon=int(weapon),
                paint=int(paint_kit),
            )
            event_trace.emit(
                "IPC", "cmd_sync_end",
                mode=int(rebuild_mode),
                mode_name=event_trace.ipc_mode_name(rebuild_mode),
                ok=ok,
                dur_ms=int((time.perf_counter() - t0) * 1000),
                weapon=int(weapon),
                mirror=not ok,
            )
        except Exception:  # noqa: BLE001
            pass
        return ok

    def cancel_pending(self) -> None:
        """Hủy lệnh chưa chạy — PHẢI đánh dấu là KHÔNG apply.

        Log 200601: mode3 Body bị cancel để nhường súng vừa rút, nhưng
        reserved2 vẫn = 0 (do _fill_rebuild clear) nên last_apply_ok() trả
        True → Nerv chốt "Body xong" cho lệnh chưa hề chạy; MAX_SENDS=1 +
        _glove_body_done_on_pawn thì chặn luôn lần sau = găng tay trần cả
        life. reserved2=0xF9 để confirm rollback và Body được gửi lại.
        """
        cancelled = bool(self.shm.cmd_ready and not self.shm.cmd_done)
        try:
            import event_trace
            if cancelled:
                event_trace.emit(
                    "IPC", "cancel",
                    mode=int(self.shm.rebuild_full),
                    mode_name=event_trace.ipc_mode_name(int(self.shm.rebuild_full)),
                    weapon=int(self.shm.weapon),
                )
        except Exception:  # noqa: BLE001
            pass
        self.shm.cmd_ready = 0
        self.shm.cmd_done = 0
        if cancelled:
            self.shm.reserved2 = DLL_STATUS_CANCELLED
            self._sticky_hid_status = False

    def set_freeze(self, enabled: bool) -> None:
        """Khi freeze=1 DLL bỏ qua mode1-3/6/7 (death-safe). Mode4/5 attr vẫn chạy.

        QUAN TRỌNG (log 183830): KHÔNG clear cmd_ready/done khi freeze.
        Abort mode3 giữa FSN (SetBodyGroup đang chạy) = CS2 crash ngay.
        DLL tự skip lệnh chưa chạy khi thấy freeze=1; lệnh đang chạy để xong.
        """
        prev = bool(self.shm.freeze)
        self.shm.freeze = 1 if enabled else 0
        if prev != bool(enabled):
            try:
                import event_trace
                event_trace.emit("IPC", "freeze", enabled=bool(enabled))
            except Exception:  # noqa: BLE001
                pass

    def sync_local_cache(
        self,
        pawn: int,
        *,
        active_weapon: int = 0,
        weapons: list[int] | None = None,
        controller: int = 0,
    ) -> None:
        """Python ghi pawn/controller/active đúng — DLL không quét FSN.

        Sticky/switch detect trong FSN đọc cached_active_weapon; sai = sticky đè FPS.
        """
        try:
            self.shm.local_pawn = int(pawn) & 0xFFFFFFFFFFFFFFFF
            if controller:
                self.shm.local_controller = int(controller) & 0xFFFFFFFFFFFFFFFF
            if active_weapon:
                self.shm.cached_active_weapon = int(active_weapon) & 0xFFFFFFFFFFFFFFFF
            if weapons is not None:
                n = min(len(weapons), IPC_MAX_WEAPONS)
                self.shm.cached_weapon_count = n
                for i in range(n):
                    self.shm.cached_weapons[i] = int(weapons[i]) & 0xFFFFFFFFFFFFFFFF
                # Chỉ clear 1 slot sau count — đủ sentinel; đừng zero cả 32 mỗi sync.
                if n < IPC_MAX_WEAPONS:
                    self.shm.cached_weapons[n] = 0
        except Exception:  # noqa: BLE001
            pass

    def publish_soc_sticky(
        self,
        *,
        paint_kit: int,
        seed: int = 0,
        wear: float = 0.001,
        item_id: int = 0,
        expect_def: int = 0,
        account_id: int = 0,
        stattrak: int = -1,
        quality: int = 0,
    ) -> None:
        """Andromeda: publish SOC-bind params — DLL rebind khi lệch (không UpdateSkin).

        Chỉ ghi khi IPC rảnh (cmd_ready==0). Cmd mới sẽ ghi đè; settle lại sau.
        mesh_mask = StatTrak; reserved2 = quality (0 = DLL bỏ qua quality).
        """
        try:
            if self.shm.cmd_ready and not self.shm.cmd_done:
                return
            if int(paint_kit) <= 0:
                return
            self.shm.paint_kit = int(paint_kit) & 0xFFFFFFFF
            self.shm.seed = int(seed)
            self.shm.wear = float(wear) if wear >= 0.0 else 0.001
            self.shm.attr_vector = int(item_id) & 0xFFFFFFFFFFFFFFFF
            self.shm.subclass_def = int(expect_def) & 0xFFFF
            self.shm.mesh_mask = int(stattrak)
            if not self._sticky_hid_status:
                self._status_before_sticky = int(self.shm.reserved2) & 0xFF
                self._sticky_hid_status = True
            self.shm.reserved2 = int(quality) & 0xFF if int(quality) > 0 else 0
            self.shm.reserved1 = SOC_STICKY_MAGIC | (int(account_id) & 0x00FFFFFF)
        except Exception:  # noqa: BLE001
            pass

    def clear_soc_sticky(self) -> None:
        """Tắt Andromeda SOC sticky (Q / IPC cmd / leave)."""
        try:
            if (int(self.shm.reserved1) & 0xFF000000) == SOC_STICKY_MAGIC:
                self.shm.reserved1 = 0
                self.shm.mesh_mask = 0
                self.shm.reserved2 = 0
        except Exception:  # noqa: BLE001
            pass

    def publish_schema_offsets(self, off: object) -> bool:
        """Mode 9: đồng bộ fallback/identity offsets từ cs2-dumper → DLL FSN."""
        try:
            if int(self.shm.dll_ready) < 1:
                return False
            if self.shm.cmd_ready and not self.shm.cmd_done:
                return False
            # Disarm sticky trước — reserved2 sẽ = status, không phải quality.
            if (int(self.shm.reserved1) & 0xFF000000) == SOC_STICKY_MAGIC:
                self.shm.reserved1 = 0
                self.shm.mesh_mask = 0
            vals = [
                int(getattr(off, "m_nFallbackPaintKit", 0) or 0),
                int(getattr(off, "m_nFallbackSeed", 0) or 0),
                int(getattr(off, "m_flFallbackWear", 0) or 0),
                int(getattr(off, "m_nFallbackStatTrak", 0) or 0),
                int(getattr(off, "item_id", 0) or 0),
                int(getattr(off, "item_id_high", 0) or 0),
                int(getattr(off, "item_id_low", 0) or 0),
                int(getattr(off, "account_id", 0) or 0),
                int(getattr(off, "item_initialized", 0) or 0),
                int(getattr(off, "item_disallow_soc", 0) or 0),
                int(getattr(off, "item_definition_index", 0) or 0),
                int(getattr(off, "entity_quality", 0) or 0),
                int(getattr(off, "m_pWeaponServices", 0) or 0),
                int(getattr(off, "m_hActiveWeapon", 0) or 0),
                int(getattr(off, "m_attribute_manager", 0) or 0),
            ]
            if any(v <= 0 for v in vals[:9]):
                return False
            blob = b"".join(int(v & 0xFFFFFFFF).to_bytes(4, "little") for v in vals)
            mp_off = SkinIPC.model_path.offset
            base = ctypes.addressof(self.shm)
            ctypes.memset(base + mp_off, 0, 88)
            ctypes.memmove(base + mp_off, blob, min(len(blob), 88))
            self.shm.cmd_done = 0
            self.shm.rebuild_full = 9
            self.shm.reserved2 = 0xFF
            self._sticky_hid_status = False
            self.shm.cmd_ready = 1
            deadline = time.time() + 2.0
            sleep_s = 0.002
            while time.time() < deadline:
                if self.shm.cmd_done:
                    st = int(self.shm.reserved2)
                    self.shm.cmd_ready = 0
                    return st == 0
                time.sleep(sleep_s)
                sleep_s = min(0.016, sleep_s * 1.5)
            self.shm.cmd_ready = 0
            return False
        except Exception:  # noqa: BLE001
            return False

    @property
    def frozen(self) -> bool:
        return bool(self.shm.freeze)

    @property
    def ipc_busy(self) -> bool:
        return bool(self.shm.cmd_ready and not self.shm.cmd_done)

    @property
    def last_status(self) -> int:
        """reserved2 của lệnh vừa xong (0 = apply thật)."""
        try:
            if self._sticky_hid_status:
                return int(self._status_before_sticky) & 0xFF
            return int(self.shm.reserved2) & 0xFF
        except Exception:  # noqa: BLE001
            return 0

    def last_apply_ok(self) -> bool:
        """False khi DLL bỏ lệnh (freeze / off-FSN / entity stale / model warm).

        Dùng cho lệnh async: không có nó thì Python đánh DONE cho lệnh chưa chạy
        → skin cold vĩnh viễn (audit B3/S1-S4).
        """
        if self.ipc_busy:
            return False
        return self.last_status not in DLL_SKIP_STATUS

    def ipc_snapshot(self) -> str:
        try:
            s = self.shm
            return (
                f"ready={int(s.cmd_ready)} done={int(s.cmd_done)} "
                f"freeze={int(s.freeze)} mode={int(s.rebuild_full)} "
                f"w=0x{int(s.weapon):X} hud=0x{int(s.hud_weapon):X} "
                f"dll={int(s.dll_ready)} pawn=0x{int(s.local_pawn):X} "
                f"weps={int(s.cached_weapon_count)}"
            )
        except Exception as exc:  # noqa: BLE001
            return f"ipc_err={exc}"

    def cached_weapons(self) -> list[int]:
        if int(self.shm.version) < 4:
            return []
        n = int(self.shm.cached_weapon_count)
        if n <= 0:
            return []
        out: list[int] = []
        for i in range(min(n, IPC_MAX_WEAPONS)):
            w = int(self.shm.cached_weapons[i])
            if w >= 0x10000:
                out.append(w)
        return out

    def cached_active_weapon(self) -> int:
        if int(self.shm.version) < 4:
            return 0
        w = int(self.shm.cached_active_weapon)
        return w if w >= 0x10000 else 0

    def wait_idle(self, timeout: float = 1.0) -> bool:
        # Freeze ≠ idle cho visual cmds (audit B49) — caller phải check frozen.
        if self.shm.freeze:
            return False
        if not self.shm.cmd_ready or self.shm.cmd_done:
            if self.shm.cmd_done:
                self.shm.cmd_ready = 0
            return True
        if timeout <= 0:
            return False
        t0 = time.perf_counter()
        deadline = time.time() + timeout
        sleep_s = 0.004
        while time.time() < deadline:
            if self.shm.freeze:
                return False
            if not self.shm.cmd_ready or self.shm.cmd_done:
                if self.shm.cmd_done:
                    self.shm.cmd_ready = 0
                return True
            time.sleep(sleep_s)
            sleep_s = min(0.016, sleep_s * 1.4)
        try:
            import event_trace
            event_trace.api(
                "ipc.wait_idle",
                ok=False,
                dur_ms=(time.perf_counter() - t0) * 1000,
                timeout_ms=int(timeout * 1000),
                mode=int(self.shm.rebuild_full),
                mirror=False,
            )
        except Exception:  # noqa: BLE001
            pass
        return False

    @property
    def dll_ready(self) -> int:
        return int(self.shm.dll_ready)

    def reset(self) -> None:
        ctypes.memset(ctypes.byref(self.shm), 0, IPC_SIZE)
        self.shm.version = IPC_VERSION

    def close(self) -> None:
        if self._ptr:
            _kernel32.UnmapViewOfFile(ctypes.c_void_p(self._ptr))
            self._ptr = 0
        if self._handle:
            _kernel32.CloseHandle(self._handle)
            self._handle = 0


def get_ipc() -> IPCServer:
    """Singleton — tránh tạo nhiều IPCServer (memset xóa dll_ready)."""
    global _ipc_singleton
    if _ipc_singleton is None:
        _ipc_singleton = IPCServer()
    return _ipc_singleton
