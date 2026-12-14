"""LoadoutRuntime — A–Z skin load as inventory loadout (entity econ identity).

Goal
----
Behave like skins already equipped in inventory loadouts:
  hub/menu     → provision virtual items from config (unique item_id)
  match enter  → wait stable bag → bind ALL weapons once (memory identity)
  warm once    → one light visual / unique gun def; knife SetModel only if held
  armed        → memory repair only if game wipes paint (no Attr/Body/UpdateSkin storm)

True SOCache EquipItemInLoadout is NOT available on this client build (pattern miss).
This module fakes the same *ownership identity* the renderer expects from inventory
items (unique item_id, account_id, initialized, disallowSOC, reapply parity).

Phases
------
  IDLE → PROVISIONED → ENTER_WAIT → BIND → WARM → ARMED
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from enum import IntEnum
from typing import Any

import app_log
import event_trace


class LoadoutPhase(IntEnum):
    IDLE = 0
    PROVISIONED = 1
    ENTER_WAIT = 2
    BIND = 3
    WARM = 4
    ARMED = 5


# From engine_capture: aw_def flickers hard on Q — require stability.
_STABLE_AW_SEC = 0.18
_ENTER_MIN_SEC = 0.12
_WARM_GAP_SEC = 0.06
_MAX_WARM_PER_MATCH = 20


@dataclass
class VirtualItem:
    """One loadout slot → synthetic inventory item."""

    def_index: int
    paint_kit: int
    seed: int
    wear: float
    team: int  # 0=shared/any, 2=T, 3=CT
    is_knife: bool = False
    is_glove: bool = False
    model_path: str = ""
    item_id: int = 0


def _make_item_id(def_index: int, paint_kit: int, team: int) -> int:
    """Unique 64-bit id (inventory-style). Avoid hardcoded 1337 collision."""
    # high nibble 0xA = synthetic client item; pack def/paint/team
    return (
        (0xA << 60)
        | ((team & 0xF) << 56)
        | ((def_index & 0xFFFF) << 32)
        | (paint_kit & 0xFFFFFFFF)
    )


@dataclass
class LoadoutRuntime:
    """Owns A–Z loadout bind for one CS2 session / match."""

    enabled: bool = True
    phase: LoadoutPhase = LoadoutPhase.IDLE
    items: list[VirtualItem] = field(default_factory=list)
    _by_def: dict[tuple[int, int], VirtualItem] = field(default_factory=dict)
    _match_serial: int = 0
    _enter_at: float = 0.0
    _stable_aw: int = 0
    _stable_aw_def: int = 0
    _stable_since: float = 0.0
    _bound_weapons: set[int] = field(default_factory=set)
    _warm_queue: list[tuple[int, int, int]] = field(default_factory=list)  # w, def, paint
    _warm_done_defs: set[int] = field(default_factory=set)
    _warm_retries: dict[int, int] = field(default_factory=dict)  # def → lần warm fail
    _warm_abandoned: set[int] = field(default_factory=set)  # def bỏ warm (nerv tự lo)
    _warm_pending_defs: set[int] = field(default_factory=set)  # def chờ DLL xác nhận
    _last_warm_at: float = 0.0
    _glove_warmed: bool = False
    _armed_at: float = 0.0
    _last_verify_at: float = 0.0

    @property
    def armed(self) -> bool:
        return self.enabled and self.phase == LoadoutPhase.ARMED

    def visual_warmed_weapon(self, weapon: int, def_i: int) -> bool:
        """Def này đã warm material thật chưa (ARMED chỉ ghi memory)?"""
        del weapon
        d = int(def_i or 0)
        if not d:
            return False
        if d in self._warm_abandoned or d in self._warm_pending_defs:
            return False
        return d in self._warm_done_defs

    def note_visual_confirmed(self, weapon: int, def_i: int, ok: bool) -> None:
        """DLL xác nhận / bỏ lệnh warm — chốt hoặc mở lại def cho nerv."""
        del weapon
        d = int(def_i or 0)
        if not d or d not in self._warm_pending_defs:
            return
        self._warm_pending_defs.discard(d)
        if not ok:
            self._warm_done_defs.discard(d)

    @property
    def owns_gun_dll(self) -> bool:
        """True → nerv must not queue legacy GUN.trigger UpdateSkin."""
        return self.enabled and self.phase in (
            LoadoutPhase.ENTER_WAIT,
            LoadoutPhase.BIND,
            LoadoutPhase.WARM,
            LoadoutPhase.ARMED,
        )

    def dump(self) -> str:
        return (
            f"loadout phase={self.phase.name} match=#{self._match_serial} "
            f"items={len(self.items)} bound={len(self._bound_weapons)} "
            f"warm_q={len(self._warm_queue)} warm_defs={len(self._warm_done_defs)} "
            f"glove={int(self._glove_warmed)}"
        )

    # ---------------------------------------------------------- provision
    def provision_from_config(self, cfg: Any, *, knife_model: str = "") -> int:
        """Build virtual inventory from ResolvedConfig. Call at hub / start."""
        self.items.clear()
        self._by_def.clear()
        n = 0

        def _add(info: Any, team: int, *, knife: bool = False, glove: bool = False) -> None:
            nonlocal n
            if not info or int(getattr(info, "paint_kit", 0) or 0) <= 0:
                return
            def_i = int(getattr(info, "target_def_index", 0) or 0)
            paint = int(info.paint_kit)
            seed = int(getattr(info, "seed", 0) or 0)
            wear = float(getattr(info, "wear", 0.001) or 0.001)
            it = VirtualItem(
                def_index=def_i,
                paint_kit=paint,
                seed=seed,
                wear=wear,
                team=team,
                is_knife=knife,
                is_glove=glove,
                model_path=knife_model if knife else "",
                item_id=_make_item_id(def_i, paint, team),
            )
            self.items.append(it)
            self._by_def[(def_i, team)] = it
            if team == 0:
                self._by_def[(def_i, 2)] = it
                self._by_def[(def_i, 3)] = it
            n += 1

        if getattr(cfg, "enable_guns", True):
            for team_key, team_num, gmap in (
                ("shared", 0, getattr(cfg, "gun_map", {}) or {}),
                ("ct", 3, getattr(cfg, "gun_map_ct", {}) or {}),
                ("t", 2, getattr(cfg, "gun_map_t", {}) or {}),
            ):
                del team_key
                for _def, info in gmap.items():
                    _add(info, team_num)
        else:
            app_log.info("LoadoutRuntime: Áp súng tắt — chỉ provision dao/găng")

        if getattr(cfg, "enable_knife", True):
            for team_num, kinfo in (
                (0, getattr(cfg, "knife", None)),
                (3, getattr(cfg, "knife_ct", None)),
                (2, getattr(cfg, "knife_t", None)),
            ):
                if kinfo:
                    _add(kinfo, team_num, knife=True)

        if getattr(cfg, "enable_gloves", True):
            for team_num, ginfo in (
                (0, getattr(cfg, "glove", None)),
                (3, getattr(cfg, "glove_ct", None)),
                (2, getattr(cfg, "glove_t", None)),
            ):
                if ginfo:
                    _add(ginfo, team_num, glove=True)

        self.phase = LoadoutPhase.PROVISIONED
        event_trace.emit(
            "LOADOUT", "provisioned",
            n=n, knives=sum(1 for i in self.items if i.is_knife),
            gloves=sum(1 for i in self.items if i.is_glove),
        )
        app_log.info(
            f"LoadoutRuntime: provisioned {n} virtual items "
            f"(guns/knives/gloves) — inventory-style identity",
        )
        return n

    def lookup(self, def_index: int, team: int) -> VirtualItem | None:
        it = self._by_def.get((def_index, team))
        if it:
            return it
        return self._by_def.get((def_index, 0))

    # ---------------------------------------------------------- match hooks
    def on_match_enter(self) -> None:
        if not self.enabled:
            return
        self._match_serial += 1
        self._enter_at = time.time()
        self._bound_weapons.clear()
        self._warm_queue.clear()
        self._warm_done_defs.clear()
        self._warm_retries.clear()
        self._warm_abandoned.clear()
        self._warm_pending_defs.clear()
        self._glove_warmed = False
        self._stable_aw = 0
        self._stable_aw_def = 0
        self._stable_since = 0.0
        self._armed_at = 0.0
        self.phase = LoadoutPhase.ENTER_WAIT
        event_trace.emit("LOADOUT", "enter_wait", match=self._match_serial)
        app_log.info(
            f"LoadoutRuntime: ENTER_WAIT match=#{self._match_serial} — "
            f"chờ bag ổn định rồi bind 1 lần",
        )

    def on_match_exit(self, *, why: str = "exit") -> None:
        if self.phase == LoadoutPhase.IDLE:
            return
        event_trace.emit(
            "LOADOUT", "exit",
            why=why, phase=self.phase.name, match=self._match_serial,
        )
        self.phase = (
            LoadoutPhase.PROVISIONED if self.items else LoadoutPhase.IDLE
        )
        self._warm_queue.clear()
        self._bound_weapons.clear()

    def on_team_change(self) -> None:
        """Keep ARMED materials; re-bind memory for new team paints."""
        if not self.armed:
            return
        self._bound_weapons.clear()
        self._glove_warmed = True  # no Body again
        event_trace.emit("LOADOUT", "team_keep_armed", match=self._match_serial)
        app_log.info("LoadoutRuntime: đổi phe — giữ ARMED, re-bind memory only")

    # ---------------------------------------------------------- tick
    def tick(self, nerv: Any) -> dict[str, Any]:
        meta = {
            "loadout_phase": self.phase.name,
            "loadout_armed": self.armed,
            "did_work": False,
        }
        if not self.enabled:
            return meta

        in_match = bool(getattr(nerv, "_in_match", False))
        if not in_match:
            if self.phase not in (LoadoutPhase.IDLE, LoadoutPhase.PROVISIONED):
                self.on_match_exit(why="not_in_match")
            return meta

        if self.phase == LoadoutPhase.IDLE:
            return meta
        if self.phase == LoadoutPhase.PROVISIONED:
            # Nerv may set in_match without calling on_match_enter.
            self.on_match_enter()

        pawn = int(getattr(nerv, "_tick_pawn", 0) or 0)
        if not pawn:
            return meta

        if self.phase == LoadoutPhase.ENTER_WAIT:
            meta["did_work"] = self._phase_enter_wait(nerv)
        elif self.phase == LoadoutPhase.BIND:
            meta["did_work"] = self._phase_bind(nerv)
        elif self.phase == LoadoutPhase.WARM:
            meta["did_work"] = self._phase_warm(nerv)
        elif self.phase == LoadoutPhase.ARMED:
            meta["did_work"] = self._phase_armed(nerv)
        return meta

    def _phase_enter_wait(self, nerv: Any) -> bool:
        now = time.time()
        if (now - self._enter_at) < _ENTER_MIN_SEC:
            return False
        weapons = list(getattr(nerv, "_tick_weapons", None) or [])
        aw = int(getattr(nerv, "_tick_active", 0) or 0)
        if not weapons and not aw:
            return False
        # Stable active def (engine_capture: flicker 4/7/49/59).
        try:
            aw_def = int(nerv._read_def(aw) or 0) if aw else 0
        except Exception:  # noqa: BLE001
            aw_def = 0
        if aw and aw_def:
            if aw == self._stable_aw and aw_def == self._stable_aw_def:
                if self._stable_since <= 0:
                    self._stable_since = now
            else:
                self._stable_aw = aw
                self._stable_aw_def = aw_def
                self._stable_since = now
            if (now - self._stable_since) < _STABLE_AW_SEC:
                return False
        elif len(weapons) < 1:
            return False

        self.phase = LoadoutPhase.BIND
        event_trace.emit(
            "LOADOUT", "phase",
            cur="BIND", aw_def=aw_def, weps=len(weapons), match=self._match_serial,
        )
        app_log.info(
            f"LoadoutRuntime: BIND bag={len(weapons)} aw_def={aw_def} "
            f"(stable {_STABLE_AW_SEC:.2f}s)",
        )
        return True

    def _phase_bind(self, nerv: Any) -> bool:
        """Memory-bind every bag weapon to virtual inventory item."""
        pawn = int(getattr(nerv, "_tick_pawn", 0) or 0)
        team = int(getattr(nerv, "m_last_team", 0) or 0)
        weapons = list(getattr(nerv, "_tick_weapons", None) or [])
        aw = int(getattr(nerv, "_tick_active", 0) or 0)
        steam = int(nerv._steam_id_fast() or nerv._steam_id() or 0)
        n = 0
        seen: set[int] = set()
        for w in ([aw] if aw else []) + weapons:
            if not w or w in seen:
                continue
            seen.add(w)
            try:
                def_i = int(nerv._read_def(w) or 0)
            except Exception:  # noqa: BLE001
                continue
            if not def_i:
                continue
            # Default knife defs → resolve configured knife item.
            item = None
            is_default_knife = def_i in (42, 59)
            knife_defs = getattr(nerv, "knife_defs", None) or set()
            is_knife = is_default_knife or def_i in knife_defs or (500 <= def_i <= 526)
            if is_knife:
                for cand in self.items:
                    if cand.is_knife and cand.team in (0, team):
                        item = cand
                        break
            else:
                item = self.lookup(def_i, team)
            if not item or item.is_glove:
                continue
            if self._bind_weapon(nerv, pawn, w, item, steam, held=(w == aw)):
                n += 1
                self._bound_weapons.add(w)
                if not item.is_knife and item.def_index not in self._warm_done_defs:
                    self._warm_queue.append((w, item.def_index, item.paint_kit))

        # Glove memory identity (no Body here).
        try:
            gitem = next(
                (i for i in self.items if i.is_glove and i.team in (0, team)),
                None,
            )
            if gitem:
                self._bind_glove_memory(nerv, pawn, gitem, steam)
        except Exception:  # noqa: BLE001
            pass

        event_trace.emit(
            "LOADOUT", "bind_done",
            n=n, warm_q=len(self._warm_queue), match=self._match_serial,
        )
        app_log.info(f"LoadoutRuntime: BIND done n={n} warm_q={len(self._warm_queue)}")
        self.phase = LoadoutPhase.WARM
        self._last_warm_at = 0.0
        return n > 0

    def _bind_weapon(
        self,
        nerv: Any,
        pawn: int,
        weapon: int,
        item: VirtualItem,
        steam: int,
        *,
        held: bool,
    ) -> bool:
        """Write inventory-style econ identity + paint (no DLL)."""
        try:
            from weapon_apply import apply_loadout_item
            apply_loadout_item(
                nerv.mem, nerv.off, weapon, item, steam,
                swap_model=item.is_knife,
                inject_attrs=False,
            )
            if item.is_knife:
                nerv._bust_def_cache(weapon)
                nerv._knife_applied.add(weapon)
                if held and weapon not in getattr(nerv, "_knife_setmodel_done", set()):
                    nerv._knife_dll_pending = weapon
            else:
                # Mark applied so legacy paths skip.
                nerv._applied.add(weapon)
                nerv._expected_paint[weapon] = item.paint_kit
                if held:
                    nerv._held_ok.add(weapon)
            # Parity đã được apply_loadout_item bump — bump lần 2 ở đây làm econ
            # re-provision thêm một lượt (nửa trạng thái nhìn thấy được).
            return True
        except Exception as exc:  # noqa: BLE001
            app_log.warn(f"Loadout bind fail 0x{weapon:X}: {exc}")
            return False

    def _bind_glove_memory(
        self, nerv: Any, pawn: int, item: VirtualItem, steam: int,
    ) -> None:
        try:
            from weapon_apply import apply_loadout_glove_memory
            apply_loadout_glove_memory(nerv.mem, nerv.off, pawn, item, steam)
        except Exception:  # noqa: BLE001
            # Fallback to existing helper.
            try:
                from config import ApplyInfo
                info = ApplyInfo(
                    target_def_index=item.def_index,
                    paint_kit=item.paint_kit,
                    seed=item.seed,
                    wear=item.wear,
                )
                nerv._write_glove_def_only(pawn, info, steam)
            except Exception:  # noqa: BLE001
                pass

    def _phase_warm(self, nerv: Any) -> bool:
        """One light UpdateSkin per unique gun def; knife SetModel if pending held."""
        now = time.time()
        if now - self._last_warm_at < _WARM_GAP_SEC:
            return False
        pawn = int(getattr(nerv, "_tick_pawn", 0) or 0)
        team = int(getattr(nerv, "m_last_team", 0) or 0)
        aw = int(getattr(nerv, "_tick_active", 0) or 0)

        # Knife SetModel first if holding knife pending (model must change).
        try:
            if (
                aw
                and getattr(nerv, "_knife_dll_pending", 0) == aw
                and nerv.cfg.enable_knife
            ):
                if not nerv._dll_ipc_busy():
                    did = bool(nerv._try_knife_dll_once(pawn, aw))
                    self._last_warm_at = now
                    if did:
                        event_trace.emit("LOADOUT", "warm_knife_setmodel", weapon=aw)
                        return True
        except Exception:  # noqa: BLE001
            pass

        # Gun warm queue.
        while self._warm_queue and len(self._warm_done_defs) < _MAX_WARM_PER_MATCH:
            w, def_i, paint = self._warm_queue.pop(0)
            if def_i in self._warm_done_defs or def_i in self._warm_abandoned:
                continue
            if not w:
                continue
            try:
                if nerv._dll_ipc_busy():
                    self._warm_queue.insert(0, (w, def_i, paint))
                    return False
                ok = False
                job = nerv._job_for_gun(w, team) if hasattr(nerv, "_job_for_gun") else None
                if (
                    job
                    and hasattr(nerv, "dll")
                    and nerv.dll
                    and hasattr(nerv.dll, "apply_gun_instant")
                ):
                    # mask=1 + hud=0 cứng làm skin composite (mask 2) warm sai →
                    # súng vẫn default dù log "warm ok". Lấy mask/hud như preload.
                    mask = 2
                    attr_vec = 0
                    hud = 0
                    try:
                        attr_vec = int(w + nerv.off.weapon_attribute_vector)
                    except Exception:  # noqa: BLE001
                        attr_vec = 0
                    try:
                        fn_mask = getattr(nerv, "gun_mesh_mask", None) or getattr(
                            nerv, "_gun_mesh_mask", None,
                        )
                        if callable(fn_mask):
                            mask = int(fn_mask(int(job.info.paint_kit)))
                    except Exception:  # noqa: BLE001
                        mask = 2
                    try:
                        hud = int(nerv._resolve_hud_weapon(pawn, w) or 0)
                    except Exception:  # noqa: BLE001
                        hud = 0
                    ok = bool(nerv.dll.apply_gun_instant(
                        w, hud, mask,
                        paint_kit=paint,
                        seed=int(job.info.seed),
                        wear=float(job.info.wear),
                        attr_vector=attr_vec,
                        wait=False,
                    ))
                self._last_warm_at = now
                if not ok:
                    # Warm fail = KHÔNG done: mark DONE ở đây thì súng cold
                    # vĩnh viễn (audit S22). Retry tối đa 2 lần / def.
                    tries = self._warm_retries.get(def_i, 0) + 1
                    self._warm_retries[def_i] = tries
                    if tries <= 2:
                        self._warm_queue.append((w, def_i, paint))
                    else:
                        # Bỏ cuộc: KHÔNG cho vào _warm_done_defs, nếu không nerv
                        # tưởng đã warm và không bao giờ UpdateSkin khẩu này.
                        self._warm_abandoned.add(def_i)
                    event_trace.emit(
                        "LOADOUT", "warm_gun_retry",
                        def_i=def_i, paint=paint, tries=tries, weapon=w,
                    )
                    return True
                self._warm_done_defs.add(def_i)
                # Lệnh async chỉ vừa được xếp hàng — DONE thật do
                # nerv._poll_render_inflight chốt theo reserved2 của DLL.
                try:
                    if hasattr(nerv, "_begin_render_inflight"):
                        self._warm_pending_defs.add(def_i)
                        nerv._begin_render_inflight(w, def_i, hud=hud)
                    else:
                        nerv._mark_weapon_visual_done(w, def_i)
                except Exception:  # noqa: BLE001
                    # Không track được lệnh → đừng coi def là đã warm.
                    self._warm_pending_defs.discard(def_i)
                    self._warm_done_defs.discard(def_i)
                event_trace.emit(
                    "LOADOUT", "warm_gun",
                    def_i=def_i, paint=paint, ok=int(ok), weapon=w,
                )
                app_log.info(
                    f"LoadoutRuntime: WARM gun def={def_i} paint={paint} ok={ok}",
                )
                return True
            except Exception as exc:  # noqa: BLE001
                self._warm_abandoned.add(def_i)
                app_log.warn(f"Loadout warm fail def={def_i}: {exc}")
                self._last_warm_at = now
                return True

        # Glove Attr once (Body at most once via nerv existing debounce).
        if not self._glove_warmed and nerv.cfg.enable_gloves:
            try:
                steam = int(nerv._steam_id_fast() or 0)
                # Attr only — Body skipped if already done on pawn.
                skip_body = bool(nerv._glove_body_done_on_pawn(pawn))
                nerv._apply_glove_once(
                    pawn, steam, queue_body=not skip_body, team=team,
                )
                self._glove_warmed = True
                self._last_warm_at = now
                event_trace.emit("LOADOUT", "warm_glove", skip_body=int(skip_body))
                return True
            except Exception:  # noqa: BLE001
                self._glove_warmed = True

        self.phase = LoadoutPhase.ARMED
        self._armed_at = time.time()
        event_trace.emit("LOADOUT", "armed", match=self._match_serial, **{
            "warm_defs": len(self._warm_done_defs),
            "bound": len(self._bound_weapons),
        })
        app_log.info(
            f"LoadoutRuntime: ARMED — {self.dump()} | runtime = memory repair only",
        )
        return True

    def _phase_armed(self, nerv: Any) -> bool:
        """Periodic paint repair — no DLL."""
        # KG: không verify bag 1.2s/lần (FPS).
        try:
            if callable(getattr(nerv, "_knife_glove_only", None)) and nerv._knife_glove_only():
                return False
            if callable(getattr(nerv, "_guns_enabled", None)) and not nerv._guns_enabled():
                return False
        except Exception:  # noqa: BLE001
            pass
        now = time.time()
        if now - self._last_verify_at < 15.0:
            return False
        self._last_verify_at = now
        pawn = int(getattr(nerv, "_tick_pawn", 0) or 0)
        team = int(getattr(nerv, "m_last_team", 0) or 0)
        weapons = list(getattr(nerv, "_tick_weapons", None) or [])
        aw = int(getattr(nerv, "_tick_active", 0) or 0)
        steam = int(nerv._steam_id_fast() or 0)
        miss = 0
        for w in ([aw] if aw else []) + [x for x in weapons if x != aw]:
            if not w:
                continue
            try:
                def_i = int(nerv._read_def(w) or 0)
            except Exception:  # noqa: BLE001
                continue
            knife_defs = getattr(nerv, "knife_defs", None) or set()
            is_knife = def_i in (42, 59) or def_i in knife_defs or (500 <= def_i <= 526)
            if is_knife:
                item = next(
                    (i for i in self.items if i.is_knife and i.team in (0, team)),
                    None,
                )
            else:
                item = self.lookup(def_i, team)
            if not item or item.is_glove:
                continue
            try:
                got = int(nerv._read_paint(w) or 0)
            except Exception:  # noqa: BLE001
                got = 0
            need = False
            if got != item.paint_kit:
                need = True
            if is_knife and def_i in (42, 59):
                need = True
            if not need:
                continue
            if self._bind_weapon(nerv, pawn, w, item, steam, held=(w == aw)):
                miss += 1
        if miss:
            event_trace.emit_throttled(
                "loadout_repair",
                "LOADOUT", "memory_repair",
                every_sec=3.0,
                miss=miss, mirror=True,
            )
        return miss > 0
