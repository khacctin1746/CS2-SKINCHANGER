"""Inventory loadout — skin đi theo inventory của game.

Hub: Create CEconItem + schema paint + AddObject(SOCache) + EquipItemInLoadout.
Vào trận: Equip lại slot (game precache material như skin thật). In-match Nerv
chỉ bind ItemID lên entity vừa spawn + 1 UpdateSkin khi rút — không sơn cả túi.
"""

from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Any

import app_log
import event_trace

# loadout_slot_t (client)
SLOT_MELEE = 0
SLOT_SECONDARY0 = 2
SLOT_SMG0 = 8
SLOT_RIFLE0 = 14
SLOT_HEAVY0 = 20
SLOT_EQUIPMENT0 = 32
SLOT_HANDS = 41

_PISTOLS = {1, 2, 3, 4, 30, 32, 36, 61, 63, 64}
_SMGS = {17, 19, 23, 24, 26, 33, 34}
_RIFLES = {7, 8, 9, 10, 11, 13, 16, 38, 39, 40, 60}
_HEAVY = {14, 25, 27, 28, 29, 35}
_KNIVES = set(range(500, 527)) | {42, 59}

# Status mode 8 do môi trường chưa sẵn sàng, không phải item hỏng:
# 1=no fns 2=no mgr 3=no inv 4=no socache 5=no typecache.
_INJECT_TRANSIENT_ST = frozenset({1, 2, 3, 4, 5})
_INJECT_TRANSIENT_MAX_TRY = 20

# Mode 10 (EquipItemInLoadout) chạy trên game thread trong FSN stage 7.
# Crash 193312 (DM): mỗi respawn ~5s lại xếp 21 lệnh Equip, lệnh đầu chạy ngay
# frame spawn (pawn/túi đang tạo lại) → FSN treo → cs2 exit 4s sau.
#   - SETTLE: sau respawn chờ pawn/weapon ổn định rồi mới Equip.
#   - MIN_GAP: loadout SOC không bị wipe giữa 2 lần chết → không Equip lại
#     cả túi mỗi life; DM chỉ re-Equip tối đa 1 lần/phút.
#   - HOT_DEFER: nhường SetModel/render/Body đang chạy (mode 10 block 1s tick).
#   - TIMEOUT_BACKOFF: FSN không trả cmd_done = game đang hitch/treo — dừng
#     queue ngay, không bồi thêm lệnh (log crash: 4 timeout liên tiếp).
_SPAWN_REEQUIP_SETTLE_SEC = 2.0
_SPAWN_REEQUIP_MIN_GAP_SEC = 60.0
_REEQUIP_HOT_DEFER_MAX_SEC = 6.0
_REEQUIP_TIMEOUT_BACKOFF_SEC = 8.0

# Per-weapon loadout slots (prefer exact slot over category bucket).
_DEF_SLOT: dict[int, int] = {
    # pistols
    1: 4, 2: 5, 3: 3, 4: 2, 30: 2, 32: 2, 36: 3, 61: 2, 63: 6, 64: 7,
    # smg
    17: 8, 19: 12, 23: 10, 24: 11, 26: 13, 33: 9, 34: 8,
    # rifle
    7: 14, 8: 17, 9: 18, 10: 15, 11: 19, 13: 14, 16: 16, 38: 19, 39: 16, 40: 18, 60: 15,
    # heavy
    14: 21, 25: 20, 27: 22, 28: 21, 29: 22, 35: 20,
    31: 32,  # zeus
}


def def_to_slot(def_index: int, *, knife: bool = False, glove: bool = False) -> int:
    if glove:
        return SLOT_HANDS
    if knife or def_index in _KNIVES:
        return SLOT_MELEE
    if def_index in _DEF_SLOT:
        return _DEF_SLOT[def_index]
    if def_index in _PISTOLS:
        return SLOT_SECONDARY0
    if def_index in _SMGS:
        return SLOT_SMG0
    if def_index in _RIFLES:
        return SLOT_RIFLE0
    if def_index in _HEAVY:
        return SLOT_HEAVY0
    if def_index == 31:
        return SLOT_EQUIPMENT0
    return SLOT_RIFLE0


@dataclass
class InvItem:
    def_index: int
    paint_kit: int
    seed: int
    wear: float
    team: int  # 0=both, 2=T, 3=CT
    item_id: int  # SOC m_ulID after inject (0 until injected)
    slot: int
    is_knife: bool = False
    is_glove: bool = False
    quality: int = 4
    rarity: int = 6  # CS2 schema: 1..7 (Covert/Extraordinary=6)
    equipped: bool = False


class InventoryLoadout:
    """SOCache inject + Equip — hub and in-match (same path others can see)."""

    def __init__(self) -> None:
        self.items: list[InvItem] = []
        self._injected = False
        self._inject_at = 0.0
        self._by_def: dict[tuple[int, int], InvItem] = {}
        self._inject_ok = 0
        self._inject_fail = 0
        self._inject_started_at = 0.0
        self._inject_skip: set[tuple] = set()
        self._inject_tries: dict[tuple, int] = {}
        self._inject_timeouts = 0
        # Map load / spawn: game may wipe loadout slots — Equip lại item SOC đã có.
        self._reequip_pending = False
        self._reequip_at = 0.0
        self._reequip_queue: list[InvItem] = []
        self._reequip_ok = 0
        self._reequip_fail = 0
        self._reequip_done_at = 0.0  # lần re-Equip cả túi xong gần nhất
        self._reequip_hot_defer_since = 0.0
        self._reequip_backoff_until = 0.0  # sau mode 10 timeout
        self._last_new_soc_defs: list[int] = []

    def provision_from_config(self, cfg: Any) -> int:
        self.items.clear()
        self._by_def.clear()
        self._injected = False
        self._inject_at = 0.0
        self._inject_ok = 0
        self._inject_fail = 0
        self._inject_started_at = 0.0
        self._inject_skip.clear()
        self._inject_tries.clear()
        self._inject_timeouts = 0
        self._reequip_pending = False
        self._reequip_at = 0.0
        self._reequip_queue.clear()
        self._reequip_ok = 0
        self._reequip_fail = 0
        self._reequip_done_at = 0.0
        self._reequip_hot_defer_since = 0.0
        self._reequip_backoff_until = 0.0
        self._last_new_soc_defs.clear()
        n = 0
        # KG (enable_guns=false): KHÔNG inject súng vào SOCache — hub mode8 storm + FSN.
        guns_on = True
        try:
            if callable(getattr(cfg, "guns_active", None)):
                guns_on = bool(cfg.guns_active())
            else:
                guns_on = bool(getattr(cfg, "enable_guns", True))
        except Exception:  # noqa: BLE001
            guns_on = bool(getattr(cfg, "enable_guns", True))

        skin_db = None
        try:
            import web_server as _ws
            skin_db = getattr(getattr(_ws, "state", None), "db", None)
        except Exception:  # noqa: BLE001
            skin_db = None
        if skin_db is None:
            try:
                from skins import SkinDatabase
                skin_db = SkinDatabase()
            except Exception:  # noqa: BLE001
                skin_db = None

        def add(info: Any, team: int, *, knife: bool = False, glove: bool = False) -> None:
            nonlocal n
            if not info or int(getattr(info, "paint_kit", 0) or 0) <= 0:
                return
            def_i = int(getattr(info, "target_def_index", 0) or 0)
            if def_i <= 0:
                return
            paint = int(info.paint_kit)
            seed = int(getattr(info, "seed", 0) or 0)
            wear = float(getattr(info, "wear", 0.001) or 0.001)
            st = int(getattr(info, "stattrak", -1))
            slot = def_to_slot(def_i, knife=knife, glove=glove)
            if st >= 0:
                quality = 9
            elif knife or glove:
                quality = 3
            else:
                quality = 4
            rarity = 6 if (knife or glove) else 1
            if skin_db is not None:
                try:
                    rarity = int(
                        skin_db.rarity_schema_for_paint(
                            paint, knife=knife, glove=glove,
                        )
                    )
                except Exception:  # noqa: BLE001
                    pass
            it = InvItem(
                def_index=def_i,
                paint_kit=paint,
                seed=seed,
                wear=wear,
                team=team,
                item_id=0,
                slot=slot,
                is_knife=knife,
                is_glove=glove,
                quality=quality,
                rarity=rarity,
            )
            self.items.append(it)
            self._by_def[(it.def_index, team)] = it
            if team == 0:
                self._by_def[(it.def_index, 2)] = it
                self._by_def[(it.def_index, 3)] = it
            n += 1

        if guns_on:
            for team_num, gmap in (
                (0, getattr(cfg, "gun_map", {}) or {}),
                (3, getattr(cfg, "gun_map_ct", {}) or {}),
                (2, getattr(cfg, "gun_map_t", {}) or {}),
            ):
                for _d, info in gmap.items():
                    add(info, team_num)

        if getattr(cfg, "enable_knife", True):
            # Team-specific first — tránh 1 dao shared đè CT/T khác paint.
            k_ct = getattr(cfg, "knife_ct", None)
            k_t = getattr(cfg, "knife_t", None)
            k_shared = getattr(cfg, "knife", None)
            if k_ct is not None or k_t is not None:
                if k_ct is not None:
                    add(k_ct, 3, knife=True)
                if k_t is not None:
                    add(k_t, 2, knife=True)
            elif k_shared is not None:
                add(k_shared, 0, knife=True)

        if getattr(cfg, "enable_gloves", True):
            # CT + T = 2 SOC items (Andromeda: mỗi skin 1 CEconItem, equip đúng phe).
            g_ct = getattr(cfg, "glove_ct", None)
            g_t = getattr(cfg, "glove_t", None)
            g_shared = getattr(cfg, "glove", None)
            if g_ct is not None or g_t is not None:
                if g_ct is not None:
                    add(g_ct, 3, glove=True)
                if g_t is not None:
                    add(g_t, 2, glove=True)
            elif g_shared is not None:
                add(g_shared, 0, glove=True)

        app_log.info(f"InventoryLoadout: provisioned {n} items for SOCache inject")
        return n

    def lookup(self, def_index: int, team: int = 0) -> InvItem | None:
        it = self._by_def.get((def_index, team))
        if it and it.item_id:
            return it
        it = self._by_def.get((def_index, 0))
        if it and it.item_id:
            return it
        if team in (2, 3):
            for cand in self.items:
                if (
                    cand.def_index == def_index
                    and cand.item_id
                    and cand.team == team
                ):
                    return cand
        for cand in self.items:
            if cand.def_index == def_index and cand.item_id and cand.team in (0, team):
                return cand
        for cand in self.items:
            if cand.def_index == def_index and cand.item_id:
                return cand
        return None

    def glove_item(self, team: int = 0) -> InvItem | None:
        """Team-specific glove SOC item (CT=3 / T=2)."""
        if team in (2, 3):
            for it in self.items:
                if it.is_glove and it.item_id and it.team == team:
                    return it
        for it in self.items:
            if it.is_glove and it.item_id and it.team in (0, team):
                return it
        for it in self.items:
            if it.is_glove and it.item_id:
                return it
        return None

    def ready(self) -> bool:
        """Hub inject finished with at least one real SOC item_id."""
        return bool(self._injected and any(it.item_id > 0 for it in self.items))

    def prepare_done(self) -> bool:
        """True when inject batch finished (success or gave up)."""
        return bool(self._injected)

    def has_pending_work(self) -> bool:
        """Inject chưa xong hoặc đang re-Equip sau vào trận/spawn."""
        if self._reequip_pending or self._reequip_queue:
            return True
        if not self._injected and bool(self.items):
            return True
        return bool(self._unique_pending())

    def invalidate_after_match(self) -> None:
        """Rời trận: SOC id cũ vô hiệu — inject lại ở hub prepare."""
        self._injected = False
        self._inject_at = 0.0
        self._inject_ok = 0
        self._inject_fail = 0
        self._inject_started_at = 0.0
        self._inject_skip.clear()
        self._inject_tries.clear()
        self._inject_timeouts = 0
        self._reequip_pending = False
        self._reequip_at = 0.0
        self._reequip_queue.clear()
        self._reequip_ok = 0
        self._reequip_fail = 0
        self._reequip_done_at = 0.0
        self._reequip_hot_defer_since = 0.0
        self._reequip_backoff_until = 0.0
        self._last_new_soc_defs.clear()
        for it in self.items:
            it.item_id = 0
            it.equipped = False
        app_log.info("InventoryLoadout: invalidate SOC ids — hub prepare inject lại")

    def on_match_enter(self) -> None:
        """Vào map: loadout slots có thể bị wipe — Equip lại sau settle (entity đang load)."""
        self.request_reequip(
            why="match_enter", force=True, settle=_SPAWN_REEQUIP_SETTLE_SEC,
        )

    def on_spawn(self) -> None:
        """Respawn: Equip lại để identity loadout còn cho người khác.

        Nếu queue re-Equip đang chạy — không rebuild (spawn_load retry sẽ spam
        request_reequip và reset timer → mode 10 bung chồng FSN).

        DM chết mỗi ~5s: SOC loadout không bị wipe giữa 2 lần chết, Equip lại
        21 item mỗi life = 21 lệnh game-thread ngay frame spawn (crash 193312).
        Chỉ re-Equip khi đã lâu chưa làm, và luôn lùi qua settle sau spawn.
        """
        if self._reequip_pending or self._reequip_queue:
            return
        now = time.time()
        if self._reequip_done_at > 0:
            age = now - self._reequip_done_at
            if age < _SPAWN_REEQUIP_MIN_GAP_SEC:
                event_trace.emit(
                    "INJECT", "inventory_reequip_skip",
                    why="spawn_gap", age_ms=int(age * 1000),
                )
                return
        self.request_reequip(why="spawn", settle=_SPAWN_REEQUIP_SETTLE_SEC)

    def request_reequip(
        self, *, why: str = "", force: bool = False, settle: float = 0.0,
    ) -> None:
        ready_items = [it for it in self.items if it.item_id > 0 and it.slot >= 0]
        if not ready_items:
            # Chưa inject xong — inject in-match sẽ Equip sẵn (mode 8).
            return
        # Dedup by item_id (shared CT/T cùng id).
        seen: set[int] = set()
        queue: list[InvItem] = []
        for it in ready_items:
            oid = int(it.item_id)
            if oid in seen:
                continue
            seen.add(oid)
            it.equipped = False
            queue.append(it)
        # Giữ tiến độ nếu đang re-Equip cùng (hoặc subset) id — trừ force (match_enter).
        if not force and (self._reequip_pending or self._reequip_queue):
            old_ids = {int(it.item_id) for it in self._reequip_queue}
            new_ids = {int(it.item_id) for it in queue}
            if new_ids and new_ids <= old_ids:
                return
            for it in queue:
                oid = int(it.item_id)
                if oid not in old_ids:
                    self._reequip_queue.append(it)
            if self._reequip_queue:
                self._reequip_pending = True
                return
        # Găng + dao trước.
        queue.sort(key=lambda x: (0 if x.is_glove else 1 if x.is_knife else 2))
        self._reequip_queue = queue
        self._reequip_pending = True
        # settle>0: lệnh mode 10 đầu tiên không được chạy ngay frame spawn.
        self._reequip_at = (time.time() + float(settle)) if settle > 0 else 0.0
        self._reequip_hot_defer_since = 0.0
        self._reequip_ok = 0
        self._reequip_fail = 0
        app_log.info(
            f"InventoryLoadout: re-Equip {len(queue)} SOC items ({why or 'manual'})"
            + (f" sau {settle:.1f}s" if settle > 0 else ""),
        )
        event_trace.emit(
            "INJECT", "inventory_reequip_start",
            n=len(queue), why=why or "", settle_ms=int(settle * 1000),
        )

    def soc_item_id(self, def_index: int, team: int = 0) -> int:
        """Real SOCache item id for in-match Andromeda bind (0 if not injected)."""
        it = self.lookup(def_index, team)
        return int(it.item_id) if it else 0

    def knife_item(self, team: int = 0) -> InvItem | None:
        for it in self.items:
            if not it.is_knife or not it.item_id:
                continue
            if it.team in (0, team) or team == 0:
                return it
        for it in self.items:
            if it.is_knife and it.item_id:
                return it
        return None

    def take_new_soc_defs(self) -> list[int]:
        """Defs vừa inject xong trong trận — Nerv wake SOC-bind."""
        out = list(self._last_new_soc_defs)
        self._last_new_soc_defs.clear()
        return out

    @staticmethod
    def _item_key(it: InvItem) -> tuple:
        team_k = it.team if it.team in (2, 3) else 0
        return (
            int(it.def_index),
            int(it.paint_kit),
            int(it.seed),
            round(float(it.wear), 5),
            team_k,
        )

    def _unique_pending(self) -> list[InvItem]:
        seen: set[tuple] = set()
        out: list[InvItem] = []
        for it in self.items:
            if it.item_id > 0:
                continue
            key = self._item_key(it)
            if key in seen or key in self._inject_skip:
                continue
            seen.add(key)
            out.append(it)
        # Găng + dao trước súng.
        out.sort(key=lambda x: (0 if x.is_glove else 1 if x.is_knife else 2))
        return out

    def _dll_ready(self, nerv: Any) -> Any | None:
        dll = getattr(nerv, "dll", None)
        if not dll or not getattr(dll, "hook_ok", False):
            return None
        try:
            if getattr(dll, "frozen", False):
                dll.set_freeze(False)
        except Exception:  # noqa: BLE001
            pass
        return dll

    def maybe_maintain(self, nerv: Any) -> None:
        """Hub + in-match: inject còn thiếu, rồi Equip lại loadout (người khác thấy)."""
        self.maybe_inject(nerv)
        self.maybe_reequip(nerv)

    def maybe_inject(self, nerv: Any) -> None:
        """Inject 1 item / tick — hub và trong trận (cùng mode 8 + Equip).

        Hết queue / timeout → _injected=True (prepare_done).
        """
        if self._injected:
            return
        dll = self._dll_ready(nerv)
        if not dll:
            return

        now = time.time()
        # Rời trận / signon rơi về 0: CreateEconItem trên map đang unload = crash
        # (log 193654: leave → lobby → inv_inject_timeout → cs2_exit).
        if now < float(getattr(nerv, "_inv_quiet_until", 0.0) or 0.0):
            return
        try:
            from player_diag import read_signon_quick
            mem = getattr(nerv, "mem", None)
            if mem is not None and read_signon_quick(mem) == 0:
                return
        except Exception:  # noqa: BLE001
            pass
        in_match = bool(getattr(nerv, "_in_match", False))
        # Hub: chờ 0.6s inventory sẵn. Trong trận: inject ngay nếu còn pending.
        boot_delay = 0.15 if in_match else 0.6
        gap_ok = 0.04 if in_match else 0.05
        if self._inject_at <= 0.0:
            self._inject_at = now + boot_delay
            return
        if now < self._inject_at:
            return
        # Trong trận: mode 8 (CreateEconItem + AddObject + Equip) cũng chạy game
        # thread — không chạy trong cửa sổ vừa spawn (cùng lý do mode 10).
        if in_match:
            try:
                life_at = float(getattr(nerv, "_life_started_at", 0.0) or 0.0)
            except Exception:  # noqa: BLE001
                life_at = 0.0
            if life_at > 0 and (now - life_at) < _SPAWN_REEQUIP_SETTLE_SEC:
                self._inject_at = now + 0.15
                return

        pending = self._unique_pending()
        if not pending:
            self._injected = True
            app_log.info(
                f"InventoryLoadout inject xong: ok={self._inject_ok} "
                f"fail={self._inject_fail}"
                f"{' (in-match)' if in_match else ''}",
            )
            if not in_match:
                app_log.info("Sẵn sàng để vào trận")
            else:
                # Vừa xong inject trong trận → Equip lại toàn bộ (đảm bảo slot).
                self.request_reequip(why="inject_done_in_match")
            event_trace.emit(
                "INJECT", "inventory_loadout_done",
                ok=self._inject_ok, fail=self._inject_fail,
                in_match=in_match,
            )
            return

        if self._inject_started_at <= 0.0:
            self._inject_started_at = now
        elif (now - self._inject_started_at) > 90.0:
            self._injected = True
            app_log.warn(
                f"InventoryLoadout inject timeout — ok={self._inject_ok} "
                f"fail={self._inject_fail} leftover={len(pending)}",
            )
            if in_match and any(it.item_id > 0 for it in self.items):
                self.request_reequip(why="inject_timeout_partial")
            return

        it = pending[0]
        equip_team = it.team if it.team in (2, 3) else 0
        try:
            ok, st, out_id = dll.inject_inventory_item(
                item_id=0,
                def_index=it.def_index,
                paint_kit=it.paint_kit,
                seed=it.seed,
                wear=it.wear,
                quality=it.quality,
                rarity=int(getattr(it, "rarity", 6) or 6),
                slot=it.slot,
                team=equip_team,
                attr_defs_pack=None,
                timeout=0.85 if not in_match else 0.45,
            )
        except Exception as exc:  # noqa: BLE001
            app_log.warn(f"Inventory inject err def={it.def_index}: {exc}")
            self._inject_fail += 1
            self._inject_at = now + 1.5
            return

        kind = "glove" if it.is_glove else ("knife" if it.is_knife else "gun")
        key = self._item_key(it)
        if ok and out_id and st in (0, 8):
            oid = int(out_id)
            it.item_id = oid
            for other in self.items:
                if other is it or other.item_id:
                    continue
                if self._item_key(other) == key:
                    other.item_id = oid
            if st == 0:
                it.equipped = True
            self._inject_ok += 1
            self._inject_timeouts = 0
            self._last_new_soc_defs.append(int(it.def_index))
            where = "in-match" if in_match else "hub"
            app_log.info(
                f"Inventory inject ok ({where}): {kind} def={it.def_index} "
                f"paint={it.paint_kit} team={equip_team} id={oid} st={st}",
            )
            self._inject_at = now + gap_ok
        elif ok and st == 12:
            it.item_id = 0
            self._inject_skip.add(key)
            self._inject_fail += 1
            app_log.warn(
                f"Inventory inject unpainted (st=12): {kind} "
                f"def={it.def_index} — skip, fallback memory",
            )
            self._inject_at = now + 0.08
        elif st == -1:
            self._inject_fail += 1
            self._inject_timeouts += 1
            # Trong trận, CreateEconItem + Equip trên FSN mà không trả lời = hitch
            # ~1s và dễ treo lúc respawn (log 214833, timeout mỗi 2 giây).
            # Hai lần là dừng. Skin local vẫn đi memory.
            if in_match and self._inject_timeouts >= 2:
                self._injected = True
                app_log.warn(
                    "Inventory inject dừng trong trận sau timeout — "
                    "không CreateEconItem nữa"
                )
                return
            app_log.warn(f"Inventory inject hang def={it.def_index} st=-1 — backoff")
            self._inject_at = now + (8.0 if in_match else 2.0)
        elif st in _INJECT_TRANSIENT_ST:
            # 1..5 = chưa resolve fns / chưa có inventory manager / SOCache /
            # type cache. Ở hub lúc mới boot thì đó là bình thường, vài trăm ms
            # sau là có. Blacklist ngay = mất vĩnh viễn skin đó cả session
            # (st=1 thì mất sạch), nên chỉ lùi lịch và thử lại.
            self._inject_fail += 1
            tries = self._inject_tries.get(key, 0) + 1
            self._inject_tries[key] = tries
            if tries > _INJECT_TRANSIENT_MAX_TRY:
                self._inject_skip.add(key)
                app_log.warn(
                    f"Inventory inject bỏ def={it.def_index} st={st} sau "
                    f"{tries} lần — SOCache không lên",
                )
            self._inject_at = now + 0.5
        else:
            self._inject_fail += 1
            self._inject_skip.add(key)
            app_log.warn(
                f"Inventory inject fail def={it.def_index} paint={it.paint_kit} "
                f"team={equip_team} st={st}",
            )
            self._inject_at = now + 0.15

    def maybe_reequip(self, nerv: Any) -> None:
        """Mode 10: EquipItemInLoadout từng item SOC — cùng đường hub người khác thấy."""
        if not self._reequip_pending and not self._reequip_queue:
            return
        # Ưu tiên inject trước — mode 8 đã Equip sẵn item mới.
        if not self._injected and self._unique_pending():
            return
        dll = self._dll_ready(nerv)
        if not dll:
            return
        if not hasattr(dll, "equip_inventory_item"):
            self._reequip_pending = False
            self._reequip_queue.clear()
            app_log.warn("InventoryLoadout: DLL thiếu equip_inventory_item — bỏ re-Equip")
            return

        now = time.time()
        if self._reequip_at <= 0.0:
            self._reequip_at = now + 0.05
            return
        if now < self._reequip_at:
            return
        if now < self._reequip_backoff_until:
            return

        if not self._reequip_queue:
            self._reequip_pending = False
            self._reequip_done_at = now
            self._reequip_hot_defer_since = 0.0
            app_log.info(
                f"InventoryLoadout re-Equip xong: ok={self._reequip_ok} "
                f"fail={self._reequip_fail}",
            )
            event_trace.emit(
                "INJECT", "inventory_reequip_done",
                ok=self._reequip_ok, fail=self._reequip_fail,
            )
            return

        # Không Equip trong cửa sổ vừa spawn (pawn/túi đang tạo lại) và nhường
        # SetModel/render/Body đang chạy — mode 10 block tick 1s + FSN game thread.
        # Tổng thời gian nhường tối đa MAX_SEC cho cả queue (không reset từng
        # item — nếu không knife inflight kéo dài = mỗi item lại chờ thêm MAX).
        why_defer = self._reequip_defer_reason(nerv, now)
        if why_defer:
            if self._reequip_hot_defer_since <= 0:
                self._reequip_hot_defer_since = now
            if (now - self._reequip_hot_defer_since) < _REEQUIP_HOT_DEFER_MAX_SEC:
                self._reequip_at = now + 0.12
                event_trace.emit_throttled(
                    "inv_reequip_defer", "INJECT", "inventory_reequip_defer",
                    every_sec=1.0, why=why_defer, left=len(self._reequip_queue),
                    mirror=False,
                )
                return

        it = self._reequip_queue[0]
        equip_team = it.team if it.team in (2, 3) else 0
        try:
            ok, st = dll.equip_inventory_item(
                item_id=int(it.item_id),
                slot=int(it.slot),
                team=equip_team,
                timeout=1.0,
            )
        except Exception as exc:  # noqa: BLE001
            app_log.warn(f"Inventory re-Equip err id={it.item_id}: {exc}")
            self._reequip_fail += 1
            self._reequip_queue.pop(0)
            self._reequip_at = now + 0.2
            return

        self._reequip_queue.pop(0)
        if ok and st == 0:
            it.equipped = True
            for other in self.items:
                if other.item_id == it.item_id:
                    other.equipped = True
            self._reequip_ok += 1
            self._reequip_at = now + 0.03
        elif st == -1:
            # FSN không trả cmd_done trong 1s = game thread đang hitch/treo.
            # Bồi thêm mode 10 lúc này chỉ chồng lệnh lên FSN đang kẹt (crash
            # 193312: 4 timeout liên tiếp rồi cs2 exit). Dừng queue life này.
            self._reequip_fail += 1
            left = len(self._reequip_queue)
            self._reequip_queue.clear()
            self._reequip_pending = False
            self._reequip_backoff_until = now + _REEQUIP_TIMEOUT_BACKOFF_SEC
            app_log.warn(
                f"Inventory re-Equip timeout id={it.item_id} slot={it.slot} — "
                f"FSN không phản hồi, bỏ {left} item còn lại (thử lại sau)",
            )
            event_trace.emit(
                "INJECT", "inventory_reequip_abort",
                why="timeout", dropped=left, ok=self._reequip_ok,
                fail=self._reequip_fail, mirror=True,
            )
        else:
            self._reequip_fail += 1
            app_log.warn(
                f"Inventory re-Equip fail def={it.def_index} id={it.item_id} "
                f"slot={it.slot} team={equip_team} st={st}",
            )
            self._reequip_at = now + 0.08

    @staticmethod
    def _reequip_defer_reason(nerv: Any, now: float) -> str:
        """Lý do chưa nên gửi mode 10 tick này ('' = gửi được)."""
        try:
            life_at = float(getattr(nerv, "_life_started_at", 0.0) or 0.0)
            if life_at > 0 and (now - life_at) < _SPAWN_REEQUIP_SETTLE_SEC:
                return "spawn_settle"
            if getattr(nerv, "_death_locked", False):
                return "death"
            dll = getattr(nerv, "dll", None)
            if dll is not None and getattr(dll, "ipc_busy", False):
                return "ipc_busy"
            inflight = getattr(nerv, "_knife_setmodel_inflight", None)
            if callable(inflight) and inflight():
                return "knife_setmodel"
            if int(getattr(nerv, "_knife_finish_pending", 0) or 0):
                return "knife_finish"
            if int(getattr(nerv, "_pending_render_weapon", 0) or 0) or int(
                getattr(nerv, "_render_inflight_weapon", 0) or 0,
            ):
                return "gun_render"
            if getattr(nerv, "_glove_body_pending", False):
                return "glove_body"
        except Exception:  # noqa: BLE001
            return ""
        return ""
