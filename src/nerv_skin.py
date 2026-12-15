"""Nerv — súng: respawn/nhặt/Q riêng; dao/găng: luồng cosmetic độc lập."""

from __future__ import annotations

import time
from dataclasses import dataclass

import app_log
import attributes
import event_trace
from config import ApplyInfo, ResolvedConfig
from entities import read_team_num, weapon_owned_by_local
from entities import get_active_weapon, get_active_weapon_ipc, find_viewmodel_entity
from entities import clear_weapon_caches, _weapons_from_pawn_services, get_my_weapons
from memory import Memory
from offsets import Offsets
from scenenode import (
    find_view_model_weapon, set_mesh_group_mask,
    hud_owner_entity, model_path_matches,
)
from weapon_apply import (
    apply_glove_nerv, apply_knife_nerv, apply_skin_nerv,
    read_weapon_def, is_valid_weapon_def,
)

# Timing Jul 8 (ổn định + skin nhanh): delay ≈ 0; SetModel dao CHỈ khi đang cầm + có HUD.
_SPAWN_GRACE_SEC = 0.0
_SPAWN_WAIT_GUNS_SEC = 1.5  # B8 — mở life sớm hơn (dao/găng); súng khi nhặt
_RESPAWN_GRACE_SEC = 0.0
_COSMETIC_AFTER_SPAWN_SEC = 0.0
_SWITCH_RENDER_GAP = 0.0
_LEAVE_MATCH_QUIET_SEC = 0.55  # rematch nhanh; into_match còn cap 0.5s
_LEAVE_DEBOUNCE_SEC = 0.75  # team=0 phải bền — leave sớm + IPC clear = crash CS2
_DEATH_DLL_QUIET_SEC = 0.0
_SPAWN_RENDER_DELAY_SEC = 0.0
_RESPAWN_RENDER_DELAY_SEC = 0.0
_GUN_RENDER_TIMEOUT_SEC = 1.2
_GLOVE_BODY_DELAY_SEC = 0.02
_GLOVE_BODY_SETTLE_SEC = 0.04  # Body sau Attr (life thường; native 0→1 đủ nhanh)
# Log 170931: DM 12 chết/78s → 13× SetBodyGroup cùng pawn → FPS 9 + crash.
# Log 170931/002648: SetBodyGroup mỗi DM respawn cùng pawn → FPS~9 + cs2 exit.
# 3s quá ngắn (chết 3–10s/lần). Đã Body trên pawn → cấm mode3 tới khi đổi phe.
_GLOVE_BODY_MIN_INTERVAL_SEC = 8.0  # B41 — cho Body lại khi đổi phe/def (trước 600s)
_GLOVE_BODY_AFTER_RESPAWN_SEC = 0.25  # A32 — ngắn hơn; ưu tiên Attr
_GLOVE_POST_LOAD_REGEN_SEC = 0.0  # temple: găng song song burst 4f, không chờ súng xong
_GLOVE_ATTR_FAIL_COOLDOWN = 2.0  # trước 12s — Attr fail không khóa găng cả life
_HELD_DELAY_SEC = 0.0
_HELD_TRIGGER_SEC = 0.01  # sau chết/vào trận/đổi tay: chờ 10ms rồi fire cầm tay
_SWITCH_STABLE_SEC = 0.032  # ~2 frame — chặn flicker 25ms, không delay 100ms
_GUN_RENDER_COOLDOWN_SEC = 1.5  # chống spam cùng ptr
_ACTIVE_APPLY_GAP_SEC = 0.01
_KNIFE_SWITCH_GAP = 0.0
# log 173517: 0.85s → LAG.knife_switch storm (delay→1.2s). 0.35 đủ sau Body FSN.
try:
    from smooth_perf import KNIFE_AFTER_BODY_SMOOTH_SEC as _KNIFE_AFTER_BODY_SEC
    from smooth_perf import KNIFE_VM_SETTLE_SMOOTH_SEC as _KNIFE_VM_SETTLE_SEC
except Exception:  # noqa: BLE001
    _KNIFE_AFTER_BODY_SEC = 0.35
    _KNIFE_VM_SETTLE_SEC = 0.12
_DLL_CMD_GAP_SEC = 0.01
_KNIFE_SETMODEL_GAP_SEC = 0.05
# Mode IPC được preempt khi rút dao/súng cầm tay (không hủy mode1/7 giữa FSN).
# CHỈ cancel mode3 Body — cancel mode2/6 UpdateSkin giữa FSN = crash 185619.
_PREEMPT_MODES_FOR_KNIFE = frozenset({3})
# mode7 SetModel+UpdateSkin cùng FSN khi vừa Q dao = crash (034458/033132).
# Tách mode1 → idle → mode2 an toàn hơn (dao chậm ~1 frame).
_USE_KNIFE_INSTANT_MODE7 = False
# Nhịp chờ trước khi bắn mode2 sau SetModel. Đây CHỈ là tiết kiệm IPC: DLL mới
# tự soi model state (m_hModel + m_ModelName) nên lệnh sớm chỉ nhận 0xFB rồi
# retry, không còn cửa sổ "hết 250ms là cho mesh chạy" = crash rút dao (200601).
_KNIFE_MODEL_WARM_SEC = 0.04  # DLL 0xFB nếu chưa resolve — khỏi chờ 260ms wall
# mode1 treo FSN > này → freeze, không spam SetModel (050538 hang→crash).
_KNIFE_SETMODEL_HANG_SEC = 1.20
_GLOVE_BODY_RETRY_GAP_SEC = 0.40
_GLOVE_BODY_AFTER_KNIFE_SEC = 0.50
_GLOVE_DEFER_HELD_SEC = 0.02
_GLOVE_BODY_MAX_SENDS = 1  # 1× Body / pawn — log 002648 sends=1 vẫn crash nếu lặp life
# Log 183830: Body 1.5s sau mode7 → mode3 treo → death freeze abort → crash.
# Body phải chạy KHI CẦM SÚNG (trước Q dao); sau knife giữ quiet dài.
_GLOVE_BODY_QUIET_AFTER_KNIFE_SEC = 2.50
# Fast path KG: găng trước; gate Body/VM tối thiểu (FSN 1–5 frame, không wall-clock dài).
_KG_KNIFE_VM_SETTLE_SEC = 0.0          # gate = scene node, không wall-clock
_KG_GLOVE_BODY_AFTER_RESPAWN_SEC = 0.0
_KG_GLOVE_QUIET_AFTER_KNIFE_SEC = 0.0
_KG_HOT_WINDOW_SEC = 0.12               # chỉ burst ngắn đầu life
_KG_HELD_TRIGGER_SEC = 0.0
# Body vừa gửi: chờ FSN xong — 80ms đủ; mở sớm nếu IPC idle (xem _glove_body_blocks_knife).
_KG_KNIFE_AFTER_BODY_SEC = 0.08
_KG_SYNC_GAP_SEC = 0.12                 # sync thưa hơn trước settle
# Nhịp poll KG (chờ dao / hard idle) do smooth_perf.PollTier quyết định — đừng
# khai báo lại ở đây, hai nơi lệch số sẽ dẫn tới tinh chỉnh nhầm.
_REQUIRE_HUD_AFTER_RESPAWN = True  # UpdateSkin cần HUD (crash hud=0); memory paint vẫn sớm
_HUD_SENTINELS = frozenset({
    0x3DCCCCCD,  # 0.1f
    0x3F800000,  # 1.0f
    0x3F000000,  # 0.5f
    0x40000000,  # 2.0f
    0x3DCCCCCC,
})
_DISABLE_GUN_DLL_REBUILD = False
_DISABLE_KNIFE_DLL_REBUILD = False
_DISABLE_GLOVE_BODYGROUP = False
_KNIFE_FAIL_COOLDOWN = 0.5
_KNIFE_DLL_TIMEOUT = 1.4
_KNIFE_AFTER_RESPAWN_SEC = 0.0
_PICKUP_AFTER_RESPAWN_SEC = 0.05
# DM respawn ~2–3.5s spectator; competitive = chờ round (death_at→spawn dài).
# Nhỏ hơn 0.10: memory paint 0ms + watchdog unfreeze; DLL chỉ cần 1 frame settle.
_POST_DEATH_DLL_DELAY_DM_SEC = 0.04
_POST_DEATH_DLL_DELAY_COMP_SEC = 0.04
_DM_DEATH_MAX_SEC = 5.0  # chết→sống < 5s = DM/FFA-like
_DEATH_APPLY_LOCK = False
_RENDER_RETRY_GAP_SEC = 0.0
_RENDER_MAX_RETRIES = 3
# DLL skip: stale/freeze/cancel → bỏ vũ khí đó life này, đừng queue lại mỗi frame.
_DLL_SKIP_NO_RETRY = frozenset({0xF9, 0xFC, 0xFD})
_DLL_SKIP_LIMITED_RETRY = frozenset({0xFA, 0xFB, 0xFE})
_RENDER_INFLIGHT_TIMEOUT = 1.2  # chốt sớm — đừng để inflight 9s (log Deagle 10:04)
_TEAM_CHANGE_QUIET_SEC = 0.80  # Attr/sticky settle trước dao (crash đổi phe 184718)
_TEAM_QUIET_PAINT_GAP_SEC = 0.20  # trong quiet: paint memory thưa, không mỗi tick
_DEAD_PAWN0_LEAVE_SEC = 6.0  # chết + pawn=0 lâu + controller mất team = đã ra menu
_SOFT_HUD_RETRY_SEC = 0.02
_HUD_CACHE_TTL_SEC = 0.25
_HUD_MISS_COOLDOWN_SEC = 0.08
_HUD_REFRESH_GAP_SEC = 0.08  # SetModel HUD lại khi Q / spawn — không mỗi frame
_IPC_HANG_SEC = 4.0
# Quá ngưỡng này = FSN chắc chắn không chạy nữa (hook rơi / loading / disconnect):
# DLL còn sống xử lý lệnh trong 1 frame, nên giữ slot thêm chỉ làm chết pipeline.
_IPC_STALE_RESET_SEC = 12.0
# Hub prepare hỏng liên tục (SOCache chưa sẵn / DLL không phản hồi): vẫn phải
# nhả về idle, nếu không tick nào cũng thử inject lại tới hết session.
_HUB_PREPARE_MAX_SEC = 30.0
# Memory ngay; IPC chỉ khi HUD strict OK (không floor thời gian — giảm flash default).
# Vào trận: mode6/UpdateSkin ngay spawn-wait = treo FSN (log 003154). Chờ settle.
# Non-inv: 0.45s. Inventory (Andromeda FSN): ~1–2 frame đủ — SOC đã paint.
_IPC_AFTER_SPAWN_SEC = 0.12  # B10 — giảm flash default 450ms
# Viewmodel vừa spawn: SetMesh trên HUD rồi chết ngay = client chết lúc teardown
# (log 200502: mode2 hud 160ms sau respawn, chết liên tiếp, cs2_exit).
_HUD_MESH_AFTER_LIFE_SEC = 0.40
_IPC_AFTER_SPAWN_INV_SEC = 0.05
# Dao VM settle: luôn chờ deploy. HUD sẵn + SetModel 0ms = crash rút dao (182625).
_KNIFE_VM_SETTLE_INV_SEC = 0.0
_INV_APPLY_GAP_SEC = 1.2
_GLOVE_TEAM_FRESH_SEC = 0.05
# Đổi phe: chặn knife DLL tới Body/Attr settle (tránh mode7 ngay sau mode4).
_TEAM_KNIFE_AFTER_GLOVE_SEC = 0.55
_GUN_DONE_MIN_WEPS = 2
_IPC_INFLIGHT_FORCE_DONE_SEC = 0.20  # flag IPC treo → vẫn DONE (tránh 9s default)
_IPC_FAULT_QUIET_SEC = 1.0  # trước 10s — render timeout không khóa cả life
# False: legacy (Galil/USP) dùng mask=2; True chỉ khi overlay đã đè composite đúng (AK).
# Ép mask=1 + overlay đè composite_inputs bằng legacy vcompmat = UV lộn (log 23:47).
_FORCE_GUN_COMPOSITE_MASK = False
# Temple: PHẢI create attrs trước UpdateSkin — tắt = skin mặc định dù vis=DONE (log 23:54).
# Spam mode4 tránh bằng attributes.inject skip-if-cached + chỉ inject 1 lần/entity.
_DISABLE_GUN_ATTR_INJECT = False
_CRUMB_MAX = 48
_DEF_CACHE_TTL_SEC = 0.75  # def chỉ đổi khi tool tự ghi (bust tại chỗ) / entity churn
_STEAM_LIVE_TTL_SEC = 5.0
_MATCH_TEAMS = frozenset({2, 3})
_KNIFE_DEFS_DEFAULT = frozenset({42, 59}) | set(range(500, 527))
_GRENADE_DEFS = frozenset({43, 44, 45, 46, 47, 48, 49})
_PLACEHOLDER_STEAM = frozenset({0, 76561198000000000})
_MAX_DEF_INDEX = 2000
# Tên hiển thị diag (fallback nếu không đọc được catalog)
_DEF_LABEL_FALLBACK: dict[int, str] = {
    1: "Deagle", 2: "Dual Berettas", 3: "Five-SeveN", 4: "Glock-18", 7: "AK-47",
    8: "AUG", 9: "AWP", 10: "FAMAS", 11: "G3SG1", 13: "Galil AR", 14: "M249",
    16: "M4A4", 17: "MAC-10", 19: "P90", 23: "MP5-SD", 24: "UMP-45", 25: "XM1014",
    26: "PP-Bizon", 27: "MAG-7", 28: "Negev", 29: "Sawed-Off", 30: "Tec-9",
    31: "Zeus", 32: "P2000", 33: "MP7", 34: "MP9", 35: "Nova", 36: "P250",
    38: "SCAR-20", 39: "SG 553", 40: "SSG 08", 42: "Knife", 59: "Knife",
    60: "M4A1-S", 61: "USP-S", 63: "CZ75-Auto", 64: "R8 Revolver",
}


@dataclass
class _ApplyJob:
    weapon: int
    orig_high: int
    info: ApplyInfo
    is_knife: bool


def _pawn_alive(mem: Memory, off: Offsets, pawn: int) -> bool:
    if not pawn or pawn < 0x10000:
        return False
    if not mem.is_readable(pawn + off.m_iHealth, 8):
        return False
    try:
        return mem.read_i32(pawn + off.m_iHealth) > 0
    except Exception:  # noqa: BLE001
        return False


def _weapon_entity_valid(mem: Memory, off: Offsets, weapon: int) -> bool:
    """Entity súng còn sống + có scene node (tránh ghi khi chết/destroy)."""
    if not weapon or weapon < 0x10000:
        return False
    if not mem.is_readable(weapon + off.item_definition_index, 16):
        return False
    # Offset từ cs2-dumper — hardcode 816 lệch sau update game = validate sai.
    sn = int(getattr(off, "m_pGameSceneNode", 816) or 816)
    if not mem.is_readable(weapon + sn, 8):
        return False
    try:
        node = mem.read_ptr(weapon + sn)
    except Exception:  # noqa: BLE001
        return False
    return bool(node) and node > 0x10000 and mem.is_readable(node, 16)


def _is_knife_def(def_index: int, knife_defs: set[int]) -> bool:
    return def_index in knife_defs or def_index in _KNIFE_DEFS_DEFAULT or (500 <= def_index <= 526)


def _is_holdable_gun(def_index: int, knife_defs: set[int]) -> bool:
    if def_index <= 0:
        return False
    if def_index == 49 or def_index in _GRENADE_DEFS:
        return False
    return not _is_knife_def(def_index, knife_defs)


def _mesh_mask(paint_kit: int, is_knife: bool) -> int:
    # Temple: gun uses_old→2 else 1; knife đảo ngược.
    try:
        from paint_lookup import paint_uses_legacy_model
        uses_old = paint_uses_legacy_model(paint_kit)
    except Exception:  # noqa: BLE001
        uses_old = False
    if is_knife:
        return 1 if uses_old else 2
    return 2 if uses_old else 1


def _gun_mesh_mask(paint_kit: int) -> int:
    """Súng: mask tự nhiên (legacy=2, composite=1). Chỉ ép 1 khi flag bật."""
    if _FORCE_GUN_COMPOSITE_MASK:
        return 1
    return _mesh_mask(paint_kit, False)


def _effective_steam_id(mem: Memory, off: Offsets, cfg_steam: int, *, log_once: set[int]) -> int:
    from entities import get_local_steam_id64

    live = get_local_steam_id64(mem, off)
    if live:
        if (
            cfg_steam
            and cfg_steam not in _PLACEHOLDER_STEAM
            and cfg_steam != live
            and cfg_steam not in log_once
        ):
            log_once.add(cfg_steam)
            app_log.warn(
                f"SteamID config ({cfg_steam}) khác acc đang chơi ({live}) — dùng acc game",
            )
        if live not in log_once:
            log_once.add(live)
            app_log.info(f"SteamID64 tự đọc từ game: {live}")
        return live
    if cfg_steam and cfg_steam not in _PLACEHOLDER_STEAM:
        return cfg_steam
    return 0


class NervSkinRunner:
    """Súng: respawn/nhặt/Q. Dao/găng: cosmetic riêng, không dùng regen súng."""

    def __init__(
        self,
        mem: Memory,
        off: Offsets,
        cfg: ResolvedConfig,
        knife_defs: set[int],
        dll_render=None,
        *,
        knife_model_path: str = "",
    ) -> None:
        self.mem = mem
        self.off = off
        self.cfg = cfg
        self.knife_defs = knife_defs
        self.dll = dll_render
        try:
            from scenenode import bind_offsets
            bind_offsets(off)
        except Exception:  # noqa: BLE001
            pass
        self.knife_model_path = knife_model_path or ""
        self._knife_model_by_def: dict[int, str] = {}
        if self.knife_model_path and cfg.knife:
            self._knife_model_by_def[cfg.knife.target_def_index] = self.knife_model_path
        if self.knife_model_path:
            app_log.info(f"Nerv dao model: {self.knife_model_path}")
        elif cfg.enable_knife and cfg.any_knife():
            app_log.warn("Nerv dao: không resolve được knife_model_path — SetModel sẽ bỏ")
        self.attr_cache: dict[int, int] = {}

        # Inventory path (SOCache+Equip) — LoadoutRuntime OFF.
        # When inventory is provisioned, it OWNS in-match apply (Andromeda-style).
        # MatchPreload / classic defer-spawn path is disabled.
        self._loadout = None
        self._inv_loadout = None
        self._preload = None
        n_items = 0
        try:
            from inventory_loadout import InventoryLoadout
            self._inv_loadout = InventoryLoadout()
            n_items = self._inv_loadout.provision_from_config(cfg)
            app_log.info(
                f"InventoryLoadout: ON — {n_items} items "
                f"(hub Equip; vào trận CS2 load skin từ SOC, không sơn túi)",
            )
        except Exception as exc:  # noqa: BLE001
            self._inv_loadout = None
            app_log.warn(f"InventoryLoadout init lỗi: {exc}")
        try:
            from match_preload import MatchPreloadController
            # Inventory path replaces preload warm pipeline (LAG.gun_switch ~500ms).
            use_preload = (
                bool(getattr(cfg, "match_preload", True))
                and bool(dll_render)
                and not (self._inv_loadout and n_items > 0)
            )
            self._preload = MatchPreloadController(enabled=use_preload)
            if self._inv_loadout and n_items > 0:
                app_log.info(
                    "MatchPreload: OFF — InventoryLoadout owns fast in-match apply",
                )
        except Exception:  # noqa: BLE001
            self._preload = None
        self._inventory_ui_injected = self._inv_loadout is None
        self._inventory_ui_inject_at = 0.0
        self._inv_maintain_retry_at = 0.0  # backoff sau maintain lỗi
        self._inv_visual_done: set[int] = set()  # weapon ptrs UpdateSkin'd via inv path
        self._inv_skin_queued: set[int] = set()  # queued once — never spam trigger_inv

        self.m_last_team = 0
        self._background_map = False  # menu/sảnh — map nền, không phải trận
        self._team_intro = False  # cutscene intro hoặc đang đổi phe cuối round
        self._visual_hold_until = 0.0  # chưa UpdateSkin/SetModel (intro vừa hết / vừa vào trận)
        self._inv_quiet_until = 0.0  # rời trận: đừng CreateEconItem lúc map đang tháo
        self._steam_log_once: set[int] = set()
        # Cache def_index theo weapon ptr (TTL ngắn) — _read_def bị gọi cho mọi
        # weapon mỗi tick 50ms, mỗi lần 2–6 syscall RPM. Def của 1 entity chỉ đổi
        # khi CHÍNH tool ghi (dao swap) → bust tại chỗ ghi; clear theo life/team.
        self._def_cache: dict[int, tuple[float, int]] = {}
        # SteamID live đọc từ game — cache ngắn, tránh đọc controller mỗi tick.
        self._steam_live = 0
        self._steam_live_at = 0.0

        self._spawn_grace_at: float | None = None
        self._life_loaded = False
        self._awaiting_respawn = False  # True chỉ khi chết trong trận (hub ≠ death)
        self._spawn_reequip_armed = False  # on_spawn 1×/life — tránh reset queue mỗi retry
        self._applied: set[int] = set()
        self._skipped_foreign: set[int] = set()
        self._pending_pickup: dict[int, float] = {}
        self._busy = False
        self._post_death_until = 0.0
        self._last_regen_at = 0.0
        self._last_active_weapon = 0
        self._last_active_def = 0
        self._last_switch_render = 0.0
        self._render_fail_until = 0.0
        self._dll_quiet_until = 0.0
        self._in_match = False
        self._death_handled = False
        self._pending_render_def = 0
        self._pending_render_weapon = 0
        self._pending_render_set_at = 0.0
        self._spawn_render_at = 0.0
        self._life_started_at = 0.0
        self._pickup_block_until = 0.0
        self._last_active_apply = 0.0
        self._last_inv_apply = 0.0
        self._last_stale_validation = 0.0
        # HUD cache ngắn — tránh arms-walk / entity scan mỗi lần resolve.
        self._hud_cache: dict[int, tuple[float, int]] = {}
        self._hud_cache_miss_at: dict[int, float] = {}
        self._knife_hud_ptr: dict[int, int] = {}  # knife world → HUD đã SetModel
        self._gun_hud_ptr: dict[int, int] = {}  # súng world → HUD đã mesh
        self._knife_setmodel_queued = 0  # mode1 đã enqueue, chưa chắc FSN OK
        self._knife_hud_at = 0.0
        # Găng — luồng hoàn toàn tách khỏi dao/DLL súng
        self._glove_init_done = False
        self._glove_ready_at = 0.0
        self._glove_phase = "idle"
        self._glove_clear_left = 0
        self._glove_update_left = 0
        self._glove_last_step = 0.0
        self._glove_sustain_at = 0.0
        self._glove_attr_cache: dict[int, int] = {}
        self._glove_bootstrapped = False
        self._glove_bootstrap_started_at = 0.0
        self._glove_pawn = 0  # pawn đã bootstrap — đổi pawn = trận/mạng mới
        self._knife_applied: set[int] = set()
        self._knife_dll_done = False  # legacy; dùng _knife_dll_done_weapons
        self._knife_dll_done_weapons: set[int] = set()
        self._knife_skin_done_defs: set[int] = set()  # target_def đã SetModel+skin / life (chống spam FPS)
        self._knife_dll_pending = 0  # weapon ptr chờ SetModel sau memory
        self._knife_finish_pending = 0  # weapon ptr chờ attrs+UpdateSkin sau SetModel
        self._knife_mode2_sent = False  # True sau khi enqueue mode2/7 paint — mới được DONE
        self._knife_setmodel_at = 0.0  # khi queue mode1 — hang watchdog
        self._knife_setmodel_weapon = 0
        self._death_locked = False  # True từ chết → spawn_load
        self._last_knife_weapon = 0
        self._last_knife_apply = 0.0
        self._knife_busy = False
        self._knife_ready_at = 0.0
        self._knife_spawn_defer = 0
        self._knife_fail_until = 0.0
        self._knife_pending = 0
        self._ipc_busy_since = 0.0  # phát hiện IPC treo (SetModel inv hang)
        self._glove_body_pending = False
        self._glove_body_ready_at = 0.0
        self._glove_body_queued_at = 0.0
        self._glove_done_at = 0.0
        self._glove_post_load_pending = False  # regen găng 1 lần sau primary(+dao) xong
        self._glove_post_load_at = 0.0
        self._glove_wait_weapons_since = 0.0
        self._glove_require_knife = False
        self._knife_setmodel_done: set[int] = set()  # ptr đã SetModel thật (không chỉ memory)
        self._last_seen_active = 0
        self._last_stable_active = 0
        self._switch_candidate = 0
        self._switch_candidate_at = 0.0
        self._gun_render_at: dict[int, float] = {}
        self._inv_render_queue: set[int] = set()
        self._last_inv_soft_render = 0.0
        self._cosmetic_block_until = 0.0
        self._respawn_after_death = False
        self._spawn_retry_until = 0.0
        self._last_gun_burst_at = 0.0
        self._regen_blocked_until = 0.0
        self._death_streak = 0
        self._life_did_regen = False
        self._rendered_defs: set[int] = set()
        self._gun_attr_done_defs: set[int] = set()  # GameAlloc Attr xong theo def / life (FPS)
        self._rendered_weapons: set[int] = set()  # đã queue render (chưa chắc xong)
        self._visual_done_weapons: set[int] = set()  # IPC xác nhận texture xong
        self._dll_skip_weapons: set[int] = set()  # 0xFC/FD — skip DLL life này
        self._render_inflight_weapon = 0
        self._render_inflight_def = 0
        self._render_inflight_at = 0.0
        self._render_inflight_hud = 0
        self._knife_model_done_def = 0  # SetModel inventory xong cho def dao này / life
        self._life_serial = 0
        # Active-first: đếm life + confirm tay cầm → trigger 0.01s.
        self._life_epoch = 0  # +1 mỗi chết / vào trận / respawn
        self._life_alive_at = 0.0
        self._hold_confirm_weapon = 0
        self._hold_confirm_def = 0
        self._hold_confirm_at = 0.0
        self._hold_trigger_at = 0.0
        self._hold_triggered_weapon = 0  # đã fire trigger cho ptr này / life
        self._weapon_labels: dict[int, str] | None = None
        self._entity_by_def: dict[int, int] = {}
        self._hudless_render_block_until: dict[int, float] = {}
        self._soft_render_weapons: set[int] = set()  # đã soft UpdateSkin 1 lần (chờ HUD)
        self._pending_render_retries = 0
        self._expected_paint: dict[int, int] = {}  # weapon_ptr → paint_kit
        self._gun_dll_block_until = 0.0
        self._gun_dll_memory_only = False  # chỉ True trong lúc chết (tới spawn_load)
        self._last_hp = -1  # theo dõi hp để bắt chết khi miss tick hp=0
        self._pawn_was_missing = False  # spectator/gap giữa chết→respawn
        self._last_dll_cmd_at = 0.0  # serialize mode1/2 — tránh chồng SetModel+UpdateSkin
        self._team_change_quiet_until = 0.0  # sau đổi phe: chặn knife/gun DLL + Attr
        self._team_quiet_paint_at = 0.0  # throttle memory paint trong quiet đổi phe
        self._glove_team_sustain_until = 0.0  # sau đổi phe: reapply găng nếu game reset
        self._glove_body_retry_left = 0  # SetBodyGroup thêm sau soft súng
        self._glove_body_ok = False  # True sau SetBodyGroup gửi OK (không bị cancel)
        self._glove_body_sends = 0  # số lần mode3 đã gửi life này
        self._glove_body_confirm_pawn = 0  # pawn chờ FSN xác nhận mode3 (S7)
        self._glove_body_confirm_tries = 0  # số lần mode3 bị DLL bỏ (cap 2)
        self._glove_body_fsn_ok = False  # True chỉ sau FSN nhận mode3, không phải lúc enqueue
        self._kg_glove_attr_tries = 0  # mode4 găng, tối đa 2 lần / phe khi tắt súng
        self._glove_body_quiet_until = 0.0  # chặn Body sau dao SetModel
        # Cross-life: chống spam mode3 mỗi DM respawn (cùng pawn).
        self._last_glove_body_at = 0.0
        self._glove_body_ok_pawn = 0
        self._glove_body_team = 0  # phe đã body — khác phe thì nudge set-1
        self._force_glove_body_once = False  # respawn: bắt buộc SetBodyGroup 1 lần
        self._knife_after_body_until = 0.0  # chặn dao mode7 sau Body (crash 192905)
        self._knife_visual_ready_at = 0.0  # sau SetModel: chờ model warm mới mode2
        # Chỉ dao+găng: True sau Attr+Body xong — dao mới được SetModel (0 delay).
        self._kg_gloves_ready = False
        self._kg_gloves_ready_at = 0.0
        self._life_settled_at = 0.0  # mốc life đã xong skin → tick nhẹ
        # Hub: "prepare" = inject inventory 1 item/tick; "idle" = không chạy gì.
        self._hub_phase = "prepare"
        self._hub_prepare_since = time.time()
        self._leave_candidate_at = 0.0  # debounce thoát trận (tránh crash unload)
        # Pawn lúc bắt đầu leave — đổi pawn trong debounce = rematch, KHÔNG hủy leave.
        self._leave_candidate_pawn = 0
        self._leave_abort_at = 0.0  # throttle leave_abort_ops spam
        self._fast_tick_memo = False  # memo needs_fast_tick trong 1 vòng loop
        self._fast_tick_memo_at = 0.0
        self._quiet_ipc_at = 0.0  # throttle sync IPC khi settled
        self._quiet_wep_sync_at = 0.0  # throttle cached_weapons list
        self._quiet_clear_sticky_at = 0.0  # throttle reserved0 clear (chỉ khi wake)
        self._quiet_team_at = 0.0  # throttle team re-read khi quiet
        self._quiet_bag_at = 0.0  # soft bag repair — rất thưa
        self._quiet_sticky_at = 0.0  # non-inv sticky active
        self._quiet_health_at = 0.0  # rare cosmetic health check
        self._soc_pub_sig: tuple | None = None
        self._soc_pub_at = 0.0
        self._glove_team_fresh = False  # đổi phe: apply găng kiểu first-spawn (chỉ găng)
        self._glove_attr_fail_until = 0.0  # Attr timeout → không inject lại (mode=4 treo = crash)
        self._team_change_at = 0.0  # debounce spam đổi phe (crash 23:09)
        self._team_glove_attr_at = 0.0  # Attr đổi phe xong — gate knife
        self._team_knife_gate_until = 0.0  # chặn mode7 tới Body/settle
        # Held gun/knife — schedule kiểu găng (phase)
        self._held_phase = "idle"  # idle|wait|update|done
        self._held_weapon = 0
        self._held_is_knife = False
        self._held_ready_at = 0.0
        self._held_update_left = 0
        self._held_last_step = 0.0
        self._held_done_at = 0.0
        self._held_team = 0
        self._held_candidate = 0
        self._held_candidate_at = 0.0
        self._held_ok: set[int] = set()  # weapon ptr đã apply OK (không spam lại)
        self._crumbs: list[str] = []
        self._last_crumb_at = 0.0
        self._death_at = 0.0
        if self._guns_enabled():
            app_log.info(
                f"Nerv: loadout {len(self.cfg.gun_defs())} súng "
                f"(chung={len(self.cfg.gun_map)} ct={len(self.cfg.gun_map_ct)} "
                f"t={len(self.cfg.gun_map_t)})"
            )
            app_log.info(
                "Nerv: primary→dao→găng sau visual OK mỗi respawn "
                "(đổi phe/entity mới = fresh găng sau dao; chết = freeze + abort)",
            )
        else:
            app_log.info(
                "Nerv: chế độ CHỈ DAO + GĂNG — bỏ hoàn toàn pipeline súng "
                "(HUD/UpdateSkin/SOC/overlay súng)",
            )

    def _dll_mode(self) -> bool:
        return bool(self.dll and self.dll.hook_ok)

    def _maybe_inject_inventory_ui(self) -> None:
        """Hub + in-match: SOCache inject + Equip (cùng đường người khác thấy ở hub)."""
        inv = getattr(self, "_inv_loadout", None)
        if inv is None:
            self._inventory_ui_injected = True
            return
        if time.time() < getattr(self, "_inv_maintain_retry_at", 0.0):
            return
        try:
            if hasattr(inv, "maybe_maintain"):
                inv.maybe_maintain(self)
            else:
                inv.maybe_inject(self)
            if inv.prepare_done():
                self._inventory_ui_injected = True
            # Item mới inject trong trận → wake SOC-bind / UpdateSkin.
            new_defs = []
            if hasattr(inv, "take_new_soc_defs"):
                new_defs = inv.take_new_soc_defs() or []
            if new_defs and self._in_match:
                self._wake_after_soc_inject(new_defs)
        except Exception as exc:  # noqa: BLE001
            # KHÔNG set _inventory_ui_injected ở đây: cờ đó nghĩa là "SOCache đã
            # có item", đánh dấu khi maintain vừa ném lỗi là báo thành công cho
            # một lần inject thất bại → hub prepare thoát sớm, không ai thử lại,
            # và súng rơi về đường memory chậm cả session. Để nguyên cờ cho vòng
            # sau retry; chỉ lùi nhịp để lỗi lặp không thành bão log.
            app_log.warn(f"InventoryLoadout maintain: {exc}")
            self._inv_maintain_retry_at = time.time() + 1.0

    def _wake_after_soc_inject(self, defs: list[int]) -> None:
        """Sau mode8/10 trong trận: bind lại weapon theo SOC item mới."""
        if not defs:
            return
        want = {int(d) for d in defs if int(d) > 0}
        if not want:
            return
        try:
            for w in list(self._applied):
                try:
                    d = self._read_def(w)
                except Exception:  # noqa: BLE001
                    continue
                if d in want:
                    self._applied.discard(w)
                    self._visual_done_weapons.discard(w)
                    self._inv_visual_done.discard(w)
                    self._rendered_weapons.discard(w)
        except Exception:  # noqa: BLE001
            pass
        try:
            self._life_settled_at = 0.0
        except Exception:  # noqa: BLE001
            pass
        event_trace.emit("INJECT", "soc_wake", defs=list(want)[:12])

    def _inv_has_pending_soc(self) -> bool:
        inv = getattr(self, "_inv_loadout", None)
        if not inv:
            return False
        try:
            if hasattr(inv, "has_pending_work"):
                return bool(inv.has_pending_work())
        except Exception:  # noqa: BLE001
            return False
        return False

    def gun_mesh_mask(self, paint_kit: int) -> int:
        """Public for match_preload (no circular import)."""
        return _gun_mesh_mask(paint_kit)

    def _preload_blocks_gun_dll(
        self, *, held: bool = False, weapon: int = 0, def_i: int = 0,
    ) -> bool:
        """Preload owns gun UpdateSkin during warm; held exempt (B30)."""
        if held:
            return False
        p = getattr(self, "_preload", None)
        if not p or not p.enabled:
            return False
        try:
            return bool(p.should_block_gun_dll(weapon=weapon, def_i=def_i))
        except TypeError:  # controller cũ không nhận tham số
            try:
                return bool(p.should_block_gun_dll())
            except Exception:  # noqa: BLE001
                return bool(getattr(p, "armed", False))
        except Exception:  # noqa: BLE001
            return bool(getattr(p, "armed", False))

    def _preload_blocks_knife_updateskin(self, weapon: int = 0) -> bool:
        # KG: luôn cho UpdateSkin — Plan B memory-only = dao vanilla.
        if self._knife_glove_only():
            return False
        p = getattr(self, "_preload", None)
        if not p or not p.enabled:
            return False
        try:
            return bool(p.should_block_knife_updateskin(weapon))
        except TypeError:  # runner cũ không nhận weapon
            try:
                return bool(p.should_block_knife_updateskin())
            except Exception:  # noqa: BLE001
                return bool(getattr(p, "armed", False))
        except Exception:  # noqa: BLE001
            return bool(getattr(p, "armed", False))

    def _preload_note_knife_updateskin(self, weapon: int) -> None:
        p = getattr(self, "_preload", None)
        fn = getattr(p, "note_knife_updateskin", None) if p else None
        if not callable(fn):
            return
        try:
            fn(weapon)
        except Exception:  # noqa: BLE001
            pass

    def _preload_blocks_glove_body(self) -> bool:
        p = getattr(self, "_preload", None)
        if not p:
            return False
        try:
            return bool(p.should_block_glove_body())
        except Exception:  # noqa: BLE001
            return False

    def needs_fast_tick(self) -> bool:
        """True khi còn việc IPC/skin / vừa Q — loop HOT; xong → quiet 25Hz.

        Gọi 3 lần / vòng loop (skin_changer + smooth_perf) → memo trong vòng
        (invalidate ở đầu tick) để không lặp read/scan (audit P25).
        """
        memo_at = getattr(self, "_fast_tick_memo_at", 0.0)
        if memo_at and (time.time() - memo_at) < 0.005:
            return bool(getattr(self, "_fast_tick_memo", False))
        val = self._needs_fast_tick_calc()
        self._fast_tick_memo = val
        self._fast_tick_memo_at = time.time()
        return val

    def _needs_fast_tick_calc(self) -> bool:
        if not self._in_match:
            return False
        # Đang debounce thoát trận — không HOT / không sync nặng.
        if self._leave_candidate_at > 0:
            return False
        if not self._life_loaded or self._awaiting_respawn:
            return True
        # Death/spectator: smooth_perf dùng interval 80ms — đừng HOT 16ms.
        if self._death_locked or self._gun_dll_memory_only:
            return False
        kg = self._knife_glove_only()
        # Chỉ dao+găng đã settle HỢP LỆ (dao DONE): tắt hẳn tới respawn.
        if kg and self._life_settled_at > 0:
            if self._kg_knife_work_remaining():
                self._life_settled_at = 0.0
            else:
                return False
        # Preload warm phases need HOT until ARMED.
        p = getattr(self, "_preload", None)
        if p and p.enabled:
            try:
                from match_preload import PreloadPhase
                if p.phase == PreloadPhase.ARMED:
                    # Plan B armed: không HOT — giảm RPM/lag (024410).
                    pass
                elif p.phase in (PreloadPhase.ENTER, PreloadPhase.MEMORY):
                    return True
                elif p.phase == PreloadPhase.VISUAL:
                    # HOT chỉ khi còn target để warm — queue rỗng/DLL freeze thì
                    # HOT là spin vô ích cả giai đoạn warm (audit P15).
                    if getattr(p, "_visual_queue", None):
                        dll = getattr(self, "dll", None)
                        return not (dll is not None and getattr(dll, "frozen", False))
                elif p.phase == PreloadPhase.GLOVE:
                    return bool(
                        self._glove_post_load_pending
                        or self._glove_body_pending
                        or self._dll_ipc_busy()
                    )
            except Exception:  # noqa: BLE001
                pass
        now = time.time()
        # KG sau găng: HOT chỉ khi đang fire Body/dao — chờ Q = QUIET (không 60Hz).
        if kg and self._kg_gloves_ready and self._life_settled_at <= 0:
            if self._glove_post_load_pending or self._glove_body_pending:
                return True
            if self._knife_finish_pending or self._dll_ipc_busy():
                return True
            if self._knife_dll_pending:
                return not self._glove_body_blocks_knife()
            # Chưa DONE nhưng không pending = đang cầm súng chờ Q — không HOT.
            return False
        # Vừa đổi tay cầm — luôn HOT dù life_settled (log 173517 Q trễ).
        if (not kg) and self._hold_confirm_at and (now - self._hold_confirm_at) < 0.45:
            return True
        if self._hold_confirm_at and (now - self._hold_confirm_at) < 0.12:
            return True
        if self._life_settled_at > 0:
            # Body deferred / knife gate only — ARMED không fast vì gun pending.
            body_imminent = False
            if self._glove_body_pending:
                eta = float(self._glove_body_ready_at or 0.0) - now
                body_imminent = eta <= 0.12
            knife_need = bool(
                self._knife_dll_pending or self._knife_finish_pending
            )
            # Plan B armed: bỏ gun pending khỏi fast tick.
            if p and getattr(p, "armed", False):
                return bool(
                    knife_need
                    or body_imminent
                    or now < self._knife_after_body_until
                )
            return bool(
                self._knife_dll_pending
                or self._knife_finish_pending
                or body_imminent
                or (not kg and self._pending_render_weapon)
                or now < self._knife_after_body_until
            )
        # Vài trăm ms đầu life / sau re-arm: poll HUD/mode6 dày.
        hot_win = _KG_HOT_WINDOW_SEC if kg else 0.45
        if self._life_started_at and (now - self._life_started_at) < hot_win:
            return True
        if self._life_alive_at and (now - self._life_alive_at) < hot_win:
            return True
        return bool(
            (not kg and (self._pending_render_weapon or self._render_inflight_weapon))
            or self._knife_dll_pending
            or self._knife_finish_pending
            or self._glove_post_load_pending
            or self._glove_body_pending
            or (kg and not self._kg_gloves_ready)
            or self._held_phase in ("wait", "update")
            or self._dll_ipc_busy()
            or now < self._knife_after_body_until
        )

    def _steam_id_fast(self) -> int:
        """SteamID không block — cache hoặc config. Dùng cho paint ngay."""
        if self._steam_live:
            return self._steam_live
        cfg = int(self.cfg.steam_id64 or 0)
        if cfg and cfg not in _PLACEHOLDER_STEAM:
            return cfg
        return 0

    def _steam_id(self) -> int:
        """SteamID hiệu lực (ưu tiên acc đang chơi) — cache ngắn cho hot path."""
        now = time.time()
        if self._steam_live and (now - self._steam_live_at) < _STEAM_LIVE_TTL_SEC:
            return self._steam_live
        sid = _effective_steam_id(
            self.mem, self.off, self.cfg.steam_id64, log_once=self._steam_log_once,
        )
        if sid:
            self._steam_live = sid
            self._steam_live_at = now
        return sid or self._steam_id_fast()

    def _crumb(self, msg: str, *, also_log: bool = False) -> None:
        """Breadcrumb chẩn đoán — chỉ ghi khi log bật / also_log (giảm CPU quiet).

        Không flood app_log mỗi crumb khi logging on — I/O giữa SetModel = hang/crash.
        """
        if not also_log and not app_log.is_enabled():
            return
        ts = time.strftime("%H:%M:%S")
        line = f"{ts} {msg}"
        self._crumbs.append(line)
        if len(self._crumbs) > _CRUMB_MAX:
            self._crumbs = self._crumbs[-_CRUMB_MAX:]
        self._last_crumb_at = time.time()
        if also_log:
            app_log.info(f"[crumb] {msg}")

    def crash_dump(self, reason: str = "cs2_exit") -> None:
        """Gọi ngay khi phát hiện cs2.exe chết — dump toàn bộ state gần nhất."""
        try:
            ipc = self.dll.ipc_snapshot() if self.dll else "no-dll"
        except Exception as exc:  # noqa: BLE001
            ipc = f"ipc_exc={exc}"
        age = (time.time() - self._death_at) if self._death_at else -1.0
        app_log.error(
            f"[CRASH-DUMP] reason={reason} | "
            f"death_age={age:.2f}s locked={self._death_locked} "
            f"mem_only={self._gun_dll_memory_only} life={self._life_loaded} "
            f"await_respawn={self._awaiting_respawn} busy={self._busy} "
            f"glove_bs={self._glove_bootstrapped} knife_dll={self._knife_dll_done} "
            f"held_phase={self._held_phase} held=0x{self._held_weapon:X} "
            f"pendR={self._pending_render_def} "
            f"quiet={max(0.0, self._post_death_until - time.time()):.1f}s | ipc={ipc}"
        )
        if self._crumbs:
            app_log.error("[CRASH-DUMP] === breadcrumb (mới → cũ) ===")
            for line in reversed(self._crumbs[-24:]):
                app_log.error(f"  ← {line}")
        else:
            app_log.error("[CRASH-DUMP] (không có breadcrumb)")

    def death_heartbeat(self) -> None:
        """Gọi mỗi ~0.5s khi đang death-lock — biết Python vẫn sống / IPC state."""
        if not self._death_locked and time.time() >= self._post_death_until:
            return
        try:
            ipc = self.dll.ipc_snapshot() if self.dll else "no-dll"
        except Exception as exc:  # noqa: BLE001
            ipc = f"err={exc}"
        age = (time.time() - self._death_at) if self._death_at else -1.0
        app_log.info(
            f"[death-hb] +{age:.1f}s locked={int(self._death_locked)} "
            f"grace={'set' if self._spawn_grace_at else 'none'} "
            f"ipc={ipc}"
        )
        self._crumb(f"death-hb +{age:.1f}s ipc={ipc}")

    def _cancel_ipc(self) -> None:
        if self.dll:
            self.dll.cancel_pending()

    def _clear_life_cosmetic_caches(self, *, keep_skin_latch: bool = False) -> None:
        """Xóa cache súng/dao/HUD như đổi phe — bắt buộc trước re-arm life mới."""
        self._hud_cache.clear()
        self._hud_cache_miss_at.clear()
        self._knife_hud_ptr.clear()
        self._gun_hud_ptr.clear()
        self._knife_setmodel_queued = 0
        self._knife_hud_at = 0.0
        self._knife_applied.clear()
        self._knife_dll_done = False
        self._knife_dll_done_weapons.clear()
        self._knife_setmodel_done.clear()
        self._knife_skin_done_defs.clear()
        self._knife_dll_pending = 0
        self._knife_finish_pending = 0
        self._knife_mode2_sent = False
        self._knife_setmodel_at = 0.0
        self._knife_setmodel_weapon = 0
        self._knife_model_done_def = 0
        self._last_knife_weapon = 0
        self._held_ok.clear()
        self._reset_held_state()
        self._applied.clear()
        self._skipped_foreign.clear()
        # Respawn DM tái dùng đúng địa chỉ attr. Xóa cache = GameAlloc lại
        # mỗi life (mode 4 treo FSN, log 185836 / 215438). Đổi phe vẫn xóa.
        self._def_cache.clear()
        if not keep_skin_latch:
            self.attr_cache.clear()
            self._visual_done_weapons.clear()
            self._rendered_weapons.clear()
            self._rendered_defs.clear()
            self._gun_attr_done_defs.clear()
            self._inv_visual_done.clear()
            self._inv_skin_queued.clear()
        self._dll_skip_weapons.clear()
        self._soft_render_weapons.clear()
        self._entity_by_def.clear()
        self._expected_paint.clear()
        self._pending_render_weapon = 0
        self._pending_render_def = 0
        self._render_inflight_weapon = 0
        self._render_inflight_def = 0
        self._inv_render_queue.clear()
        self._last_seen_active = 0
        self._last_stable_active = 0
        self._switch_candidate = 0
        self._switch_candidate_at = 0.0

    def _kg_invalidate_team_cosmetics(self, *, why: str = "") -> None:
        """Đổi phe KG: xóa DONE dao + găng ready — tránh hard-idle lại trước SetModel."""
        self._life_settled_at = 0.0
        self._kg_gloves_ready = False
        self._kg_gloves_ready_at = 0.0
        self._knife_after_body_until = 0.0
        self._knife_dll_done = False
        self._knife_dll_done_weapons.clear()
        self._knife_setmodel_done.clear()
        self._knife_skin_done_defs.clear()
        self._knife_dll_pending = 0
        self._knife_finish_pending = 0
        self._knife_mode2_sent = False
        self._knife_setmodel_queued = 0
        self._knife_hud_ptr.clear()
        self._knife_model_done_def = 0
        self._glove_body_fsn_ok = False
        self._kg_glove_attr_tries = 0
        self._kg_glove_attr_key = None
        self._glove_attr_cache.clear()
        self._kg_reapply_key = None
        self._soc_pub_sig = None
        if why:
            app_log.info(f"Nerv KG team invalidate: {why}")

    def _left_match_while_dead(self) -> bool:
        """Chết + pawn=0 lâu: đã ra menu/disconnect hay chỉ đang xem?

        Đọc thẳng controller (không pattern-scan) — mất controller hoặc team về 0
        nghĩa là không còn trong trận.
        """
        try:
            ctrl = int(
                self.mem.read_ptr(
                    self.mem.client_base + self.off.dwLocalPlayerController,
                ) or 0
            )
        except Exception:  # noqa: BLE001
            return True
        if ctrl < 0x10000:
            return True
        try:
            team = int(read_team_num(self.mem, self.off, ctrl) or 0)
        except Exception:  # noqa: BLE001
            return False  # đọc lỗi tạm — đừng leave oan
        return team not in _MATCH_TEAMS

    def _knife_target_changed(self, prev_team: int, team: int) -> bool:
        """Dao mục tiêu của 2 phe khác nhau (def hoặc paint)?"""
        try:
            a = self._knife_info(prev_team)
            b = self._knife_info(team)
        except Exception:  # noqa: BLE001
            return True
        if a is None or b is None:
            return a is not b
        return (
            int(a.target_def_index) != int(b.target_def_index)
            or int(a.paint_kit) != int(b.paint_kit)
        )

    def _rearm_life_like_team_change(
        self, *, why: str, keep_skin_latch: bool = False,
    ) -> None:
        """Respawn/đổi phe: clear + đếm tay cầm lại (trigger skin như đổi phe)."""
        self._life_settled_at = 0.0
        self._knife_after_body_until = 0.0
        self._clear_andromeda_soc()
        # Không reserved0 ở đây — đụng FSN lúc unfreeze = hitch từng frame.
        self._clear_gun_render_pending()
        self._clear_life_cosmetic_caches(keep_skin_latch=keep_skin_latch)
        self._arm_life_hold_trigger(why=why)
        app_log.info(f"Nerv re-arm life: {why}")

    def _clear_dll_sticky(self) -> None:
        """Báo DLL dừng sticky UpdateSkin (tránh apply súng khi đã cầm dao).

        KHÔNG ghi reserved0 khi IPC đang chạy mode6/7 — log 002340: clear
        ngay sau gun async trong lúc ready=1 → CS2 crash.
        """
        if not self.dll:
            return
        try:
            if self._dll_ipc_busy():
                return
            ipc = getattr(self.dll, "_ipc", None)
            if ipc and getattr(ipc, "shm", None):
                ipc.shm.reserved0 = 1
        except Exception:  # noqa: BLE001
            pass

    def _ipc_mode_pending(self) -> tuple[bool, int]:
        """(pending, mode) từ shared memory."""
        try:
            if not self.dll or not getattr(self.dll, "_ipc", None):
                return False, 0
            shm = self.dll._ipc.shm
            pending = bool(shm.cmd_ready and not shm.cmd_done)
            return pending, int(shm.rebuild_full) if pending else 0
        except Exception:  # noqa: BLE001
            return False, 0

    def _yield_ipc_for_held(self, *, why: str = "held") -> bool:
        """Nhường IPC cho súng/dao đang cầm — hủy mode2/3/4/5/6 đang treo.

        Log 123503: mode3 Body chiếm IPC → dao wait_idle fail 2s (flash default)
        rồi mode3+mode7 chồng = crash. Dao/súng cầm tay luôn thắng Body.

        Chỉ dao+găng: KHÔNG cancel mode3 — đợi Body xong rồi SetModel
        (cancel Body rồi rút dao = crash).
        """
        now = time.time()
        pending, mode = self._ipc_mode_pending()
        if not pending:
            # IPC rảnh: chỉ HOÃN Body queue — không drop pending (mất găng).
            if self._glove_body_pending:
                self._glove_body_ready_at = max(
                    self._glove_body_ready_at,
                    now + _GLOVE_BODY_AFTER_KNIFE_SEC,
                )
                self._glove_body_quiet_until = max(
                    self._glove_body_quiet_until,
                    now + _GLOVE_DEFER_HELD_SEC,
                )
            return True
        if mode in (1, 2, 6, 7):
            # Đang SetModel/UpdateSkin — CHỜ, không cancel (crash 185619 cancel mode=2).
            return False
        if mode in _PREEMPT_MODES_FOR_KNIFE:
            # KG: đừng hủy Body — SetModel đợi idle (tránh crash rút dao).
            if self._knife_glove_only() and mode == 3:
                event_trace.emit_block("kg_wait_body_no_cancel", why=why, mode=mode)
                return False
            try:
                self.dll.cancel_pending()
                event_trace.emit(
                    "IPC", "yield_for_held",
                    mode=mode, mode_name=event_trace.ipc_mode_name(mode),
                    why=why,
                )
                if mode == 3:
                    self._glove_body_quiet_until = (
                        now + self._glove_quiet_after_knife_sec()
                    )
                    # Requeue 1 Body muộn nếu chưa đủ sends / chưa OK.
                    if (
                        self._glove_body_sends < _GLOVE_BODY_MAX_SENDS
                        and not self._glove_body_ok
                    ):
                        self._glove_body_pending = True
                        self._glove_body_retry_left = 0
                        self._glove_body_ready_at = (
                            now + _GLOVE_BODY_AFTER_KNIFE_SEC
                        )
                    else:
                        self._glove_body_pending = False
            except Exception:  # noqa: BLE001
                return False
            return True
        return False

    def _preempt_gun_for_knife(self, knife_w: int, *, reason: str = "") -> None:
        """Rút dao → kill task súng/Body đang chờ; fire dao ngay.

        Không spam khi mode1 dao đã inflight (050538: preempt mỗi tick → storm).
        Chỉ dao+găng: chỉ clear queue súng — KHÔNG cancel Body / clear sticky.
        """
        # Mode1 dao đang chạy — đừng yield/clear lại (có thể đụng FSN).
        if (
            knife_w
            and self._knife_setmodel_weapon == knife_w
            and self._knife_setmodel_at > 0
            and self._dll_ipc_busy()
        ):
            return
        # KG: không đụng IPC Body — chỉ xóa queue súng sót.
        if self._knife_glove_only():
            self._pending_render_weapon = 0
            self._pending_render_def = 0
            self._pending_render_set_at = 0.0
            self._pending_render_retries = 0
            self._abandon_render_inflight(why=f"knife:{reason or 'preempt'}")
            self._render_inflight_def = 0
            self._render_inflight_at = 0.0
            self._spawn_render_at = 0.0
            return
        self._clear_dll_sticky()
        had_work = bool(
            self._pending_render_weapon
            or self._render_inflight_weapon
            or self._glove_body_pending
        )
        self._pending_render_weapon = 0
        self._pending_render_def = 0
        self._pending_render_set_at = 0.0
        self._pending_render_retries = 0
        # Lệnh súng bị dao chen ngang chưa có xác nhận nào — bỏ mark DONE để
        # lần sau còn UpdateSkin lại (trước: khẩu đó cold cả life).
        self._abandon_render_inflight(why=f"knife:{reason or 'preempt'}")
        self._render_inflight_def = 0
        self._render_inflight_at = 0.0
        self._spawn_render_at = 0.0
        yielded = self._yield_ipc_for_held(why=f"knife:{reason or 'preempt'}")
        if had_work or yielded:
            tag = f" ({reason})" if reason else ""
            app_log.info(
                f"Nerv preempt: clear queue → dao 0x{knife_w:X}{tag}",
            )
        # KHÔNG requeue Body ngay — đợi sau knife quiet (tránh spam/crash).

    def _knife_setmodel_inflight(self, weapon: int = 0) -> bool:
        """True nếu mode1 SetModel đang chiếm IPC cho dao này."""
        if self._dll_ipc_busy():
            try:
                _pending, mode = self._ipc_mode_pending()
            except Exception:  # noqa: BLE001
                mode = 0
            if int(mode or 0) == 1:
                return True
        w = weapon or self._knife_setmodel_weapon
        if not w or self._knife_setmodel_at <= 0:
            return False
        if weapon and w != weapon:
            return False
        return bool(self._dll_ipc_busy())

    def _abort_hung_knife_setmodel(self) -> bool:
        """mode1 treo → quiet Python, KHÔNG cancel/fake-DONE/retry khi IPC còn busy.

        Log 193653: hang 1.2s → fake DONE / re-queue mode1 trong lúc mode=1 vẫn
        ready=1 done=0 → CS2 crash. Chỉ nhường FSN tự xong; memory-only sau idle.
        """
        if self._knife_setmodel_at <= 0:
            return False
        age = time.time() - self._knife_setmodel_at
        if age < _KNIFE_SETMODEL_HANG_SEC:
            return False
        if not self._dll_ipc_busy():
            self._knife_setmodel_at = 0.0
            self._knife_setmodel_weapon = 0
            return False
        w = self._knife_setmodel_weapon
        app_log.warn(
            f"Nerv dao SetModel HANG {age:.1f}s: 0x{w:X} — quiet, "
            f"không cancel/retry (chờ IPC drain)",
        )
        self._crumb(f"knife_setmodel_hang w=0x{w:X} age={age:.1f}", also_log=True)
        # Không cancel_pending / không set_freeze lúc mode1 đang chạy.
        self._pause_dll(
            max(_IPC_FAULT_QUIET_SEC, 2.0),
            label="knife-setmodel-hang",
            cancel_ipc=False,
        )
        self._knife_fail_until = time.time() + max(_IPC_FAULT_QUIET_SEC, _KNIFE_FAIL_COOLDOWN, 2.0)
        # Giữ _knife_setmodel_at — IPC còn mode1 thì coi như inflight, đừng spam trigger.
        self._knife_dll_pending = 0
        self._knife_finish_pending = 0
        self._knife_mode2_sent = False
        self._knife_dll_done = False
        return True

    def _arm_life_hold_trigger(self, *, why: str = "") -> None:
        """Bắt đầu đếm life — 0.01s sau khi confirm tay cầm sẽ fire skin."""
        now = time.time()
        self._life_epoch += 1
        self._life_alive_at = now
        self._hold_confirm_weapon = 0
        self._hold_confirm_def = 0
        self._hold_confirm_at = 0.0
        self._hold_trigger_at = 0.0
        self._hold_triggered_weapon = 0
        tag = f" ({why})" if why else ""
        app_log.info(
            f"Nerv life#{self._life_epoch}: đếm tay cầm{tag} → trigger "
            f"{self._held_trigger_sec():.2f}s"
        )
        event_trace.mark("life")
        event_trace.mark("hold_arm")
        event_trace.emit("SPAWN", "life_arm", epoch=self._life_epoch, why=why or "")

    def _confirm_held_weapon(
        self, pawn: int, active_weapon: int, *, known_weapons: list[int] | None = None,
    ) -> tuple[int, int]:
        """Xác nhận CHÍNH XÁC đang cầm gì — services + inventory + def hợp lệ.

        Trả (weapon, def) hoặc (0, 0). Không tin IPC/cache khi inventory rỗng.
        known_weapons: list từ tick (đã merge active) — tránh chờ m_hMyWeapons +3s.
        """
        if not pawn or self._death_locked:
            return 0, 0
        try:
            aw = get_active_weapon(self.mem, self.off, pawn) or 0
        except Exception:  # noqa: BLE001
            aw = 0
        if not aw:
            return 0, 0
        # Ưu tiên services; nếu caller đưa active khớp thì dùng.
        if active_weapon and active_weapon != aw:
            # Caller lệch services → tin services (tránh AWP phantom).
            pass
        try:
            svc = _weapons_from_pawn_services(self.mem, self.off, pawn)
        except Exception:  # noqa: BLE001
            svc = []
        if not svc:
            # Đổi phe / flux: inventory rỗng — không confirm (tránh AWP phantom).
            # Trừ khi tick đã thấy aw trong known_weapons (spawn vừa có súng).
            if not (known_weapons and aw in known_weapons and aw == (active_weapon or aw)):
                event_trace.emit_block("hold_empty_inv", aw=aw)
                return 0, 0
        elif aw not in svc:
            # Active services đôi khi đi trước m_hMyWeapons (log 120010/121324: Q→confirm ~2–4s).
            try:
                from entities import _active_weapon_from_services
                svc_aw = _active_weapon_from_services(self.mem, self.off, pawn) or 0
            except Exception:  # noqa: BLE001
                svc_aw = 0
            in_known = bool(known_weapons and aw in known_weapons)
            if aw != svc_aw and not in_known:
                event_trace.emit_block("hold_not_in_inv", aw=aw, svc_n=len(svc))
                return 0, 0
            event_trace.emit(
                "HOLD", "confirm_inv_lag", aw=aw, svc_n=len(svc),
                known=in_known, mirror=False,
            )
        def_i = self._read_def(aw)
        if not def_i:
            event_trace.emit_block("hold_def0", aw=aw)
            return 0, 0
        if _is_knife_def(def_i, self.knife_defs):
            pass  # dao luôn confirm khi Áp dao
        elif _is_holdable_gun(def_i, self.knife_defs):
            # Chỉ dao+găng: bỏ hẳn confirm/HUD súng (tránh treo UpdateSkin).
            if not self._guns_enabled():
                return 0, 0
        else:
            event_trace.emit_block("hold_bad_def", aw=aw, def_i=def_i)
            return 0, 0
        # Đổi phe quiet: chỉ nhận dao (súng hay phantom AWP).
        if (
            time.time() < self._team_change_quiet_until
            and not _is_knife_def(def_i, self.knife_defs)
        ):
            # Súng sau đổi phe: bắt buộc có HUD thật (không phải inventory AWP).
            hud = self._resolve_hud_weapon(pawn, aw) if pawn else 0
            if not hud:
                event_trace.emit_block(
                    "hold_team_quiet_no_hud", aw=aw, def_i=def_i,
                )
                return 0, 0
        return aw, def_i

    def _trigger_confirmed_held(
        self, pawn: int, weapon: int, def_i: int, team: int, steam_id: int,
        *, force: bool = False,
    ) -> bool:
        """Fire UpdateSkin/SetModel NGAY cho tay đang cầm (sau 0.01s hoặc force khi Q dao)."""
        if not pawn or not weapon or not def_i or self._death_locked:
            return False
        if not force and self._hold_triggered_weapon == weapon:
            # Cùng ptr đã fire — chỉ skip khi đã DONE / đang queue.
            # Không return sớm chỉ vì inv_ready (045942: hold_triggered set
            # nhưng quên UpdateSkin → kẹt forever).
            if _is_knife_def(def_i, self.knife_defs):
                if weapon in self._knife_dll_done_weapons:
                    return False
            elif (
                weapon in self._visual_done_weapons
                or weapon in self._inv_visual_done
                or weapon in self._inv_skin_queued
            ):
                return False
            # else: first attempt chưa queue / fail — fall through re-trigger.
        now = time.time()
        switch_dt = (now - self._hold_confirm_at) if self._hold_confirm_at else 0.0
        # Cap: nếu loop từng stall vài giây, switch_dt phình to (log 190612: 22s).
        if switch_dt > 3.0:
            try:
                alt_ms = event_trace.since("hold_change")
                if alt_ms is not None and 0 <= alt_ms < switch_dt * 1000:
                    switch_dt = alt_ms / 1000.0
                else:
                    switch_dt = min(switch_dt, 3.0)
            except Exception:  # noqa: BLE001
                switch_dt = min(switch_dt, 3.0)
        life_dt = (now - self._life_alive_at) if self._life_alive_at else 0.0
        # Intro và ~0.45s sau intro/vào trận: viewmodel vừa tạo. UpdateSkin lúc
        # này trả về rồi client chết ~6s sau (log 191732 intro_end life_ms 1).
        if self._team_intro or now < self._visual_hold_until:
            return False
        event_trace.mark("trigger")
        if _is_knife_def(def_i, self.knife_defs):
            # IPC đang SetModel/Body — skip, đừng KNIFE.trigger mỗi frame (182625).
            if self._dll_ipc_busy() or self._knife_setmodel_inflight(weapon):
                return False
            if self._abort_hung_knife_setmodel():
                return False
            if weapon in self._knife_dll_done_weapons:
                job = self._knife_job(weapon, team)
                return bool(job and self._refresh_knife_hud(pawn, job))
            if weapon in self._knife_setmodel_done:
                # mode1 đã queue life này — chỉ finish mode2, không SetModel lại.
                self._hold_triggered_weapon = weapon
                return bool(self._try_knife_dll_once(pawn, weapon))
            self._preempt_gun_for_knife(weapon, reason="trigger cầm dao")
            did = False
            if self._knife_needs_memory(weapon, team):
                if self._knife_glove_only():
                    # Paint còn 0 tới khi mode2 chạy. Không được xóa finish
                    # mỗi trigger — đó là vòng SetModel (log 210326).
                    self._knife_dll_pending = weapon
                    if (
                        self._knife_finish_pending == weapon
                        or int(getattr(self, "_knife_setmodel_queued", 0) or 0) == weapon
                    ):
                        self._hold_triggered_weapon = weapon
                        return bool(self._try_knife_dll_once(pawn, weapon))
                else:
                    did = self._apply_knife_immediate(pawn, weapon, steam_id, team) or did
            self._knife_dll_pending = weapon
            # Giữ finish_pending nếu đang chờ mode2 sau SetModel (đừng xóa = dao vanilla).
            if self._knife_finish_pending != weapon:
                self._knife_finish_pending = 0
                self._knife_mode2_sent = False
            if self._try_knife_dll_once(pawn, weapon):
                did = True
            self._hold_triggered_weapon = weapon
            event_trace.emit(
                "KNIFE", "trigger",
                since_mark="switch_raw",
                def_i=def_i, weapon=weapon, did=did,
                switch_ms=int(switch_dt * 1000), life_ms=int(life_dt * 1000),
                force=force,
            )
            if switch_dt >= 0.15:
                try:
                    from smooth_perf import emit_lag_throttled
                    emit_lag_throttled(
                        event_trace.emit_lag,
                        "knife_switch",
                        delay_ms=int(switch_dt * 1000),
                        def_i=def_i, did=did,
                    )
                    try:
                        from apex_runtime import TUNER
                        TUNER.note_lag()
                    except Exception:  # noqa: BLE001
                        pass
                except Exception:  # noqa: BLE001
                    event_trace.emit_lag(
                        "knife_switch",
                        delay_ms=int(switch_dt * 1000),
                        def_i=def_i, did=did,
                    )
            if did:
                app_log.info(
                    f"Nerv trigger dao: Δswitch={switch_dt*1000:.0f}ms "
                    f"def={def_i} 0x{weapon:X}",
                )
            return did
        if _is_holdable_gun(def_i, self.knife_defs) and self._job_for_gun(weapon, team):
            # Inventory-first (Andromeda): SOC-bind memory + ONE UpdateSkin.
            # Never sync-flush here. Never skip UpdateSkin just because paint matches
            # (045942: p=OK vis=- = material never rebuilt).
            if self._inv_ready():
                self._hold_triggered_weapon = weapon
                if self._gun_already_visual_ok(weapon, team, pawn=pawn):
                    return False
                self._early_held_paint(pawn, weapon, team)
                if _DISABLE_GUN_DLL_REBUILD or self._gun_dll_memory_only:
                    self._inv_visual_done.add(weapon)
                    return False
                # Queue UpdateSkin once — Andromeda: bind rồi UpdateSkin ngay.
                self._inv_skin_queued.add(weapon)
                spawn_left = 0.0
                if self._life_started_at:
                    spawn_left = max(
                        0.0,
                        self._ipc_after_spawn_sec()
                        - (time.time() - self._life_started_at),
                    )
                self._queue_gun_render(weapon, def_i, delay=spawn_left)
                # Cùng tick flush nếu đã settle + có HUD (052107: chờ 450ms thừa).
                if spawn_left <= 0.0 and self._gun_dll_allowed_held():
                    try:
                        self._flush_pending_render(
                            pawn, team, active_weapon=weapon,
                        )
                    except Exception:  # noqa: BLE001
                        pass
                event_trace.emit(
                    "GUN", "trigger_inv",
                    def_i=def_i, weapon=weapon,
                    switch_ms=int(switch_dt * 1000),
                    spawn_delay_ms=int(spawn_left * 1000),
                )
                return True
            self._yield_ipc_for_held(why="trigger_gun")
            self._early_held_paint(pawn, weapon, team)
            if self._gun_already_visual_ok(weapon, team, pawn=pawn):
                self._hold_triggered_weapon = weapon
                event_trace.emit(
                    "GUN", "trigger_skip_done", def_i=def_i, weapon=weapon,
                )
                return False
            # IPC đang bận / đời còn non — chỉ memory, đừng spam queue (003154).
            if self._dll_ipc_busy() or self._gun_dll_memory_only:
                self._hold_triggered_weapon = weapon
                event_trace.emit(
                    "GUN", "trigger_skip_busy", def_i=def_i, weapon=weapon,
                )
                return False
            if (
                self._life_started_at
                and (time.time() - self._life_started_at) < self._ipc_after_spawn_sec()
            ):
                self._hold_triggered_weapon = weapon
                self._queue_gun_render(
                    weapon, def_i, delay=self._ipc_after_spawn_sec(),
                )
                event_trace.emit(
                    "GUN", "trigger_defer_spawn", def_i=def_i, weapon=weapon,
                )
                return False
            hud_block = self._hudless_render_block_until.get(int(weapon), 0.0)
            if now < hud_block:
                return False
            hud = self._resolve_hud_weapon(pawn, weapon) if pawn else 0
            if not hud:
                # Không HUD: đừng resolve + log mỗi frame (log 185836, ~18ms/lần).
                self._hudless_render_block_until[int(weapon)] = now + 0.35
                event_trace.emit_block(
                    "gun_trigger_no_hud", def_i=def_i, weapon=weapon,
                )
                return False
            if not _DISABLE_GUN_DLL_REBUILD:
                self._queue_gun_render(weapon, def_i, delay=0.0)
                if hud:
                    try:
                        self._flush_pending_render(pawn, team, active_weapon=weapon)
                    except Exception:  # noqa: BLE001
                        pass
                else:
                    event_trace.emit_block("gun_trigger_no_hud", def_i=def_i, weapon=weapon)
            self._hold_triggered_weapon = weapon
            event_trace.emit(
                "GUN", "trigger",
                since_mark="switch_raw",
                def_i=def_i, weapon=weapon, hud=hud,
                switch_ms=int(switch_dt * 1000), life_ms=int(life_dt * 1000),
            )
            if switch_dt >= 0.15:
                try:
                    from smooth_perf import emit_lag_throttled
                    emit_lag_throttled(
                        event_trace.emit_lag,
                        "gun_switch",
                        delay_ms=int(switch_dt * 1000),
                        def_i=def_i, hud=bool(hud),
                    )
                except Exception:  # noqa: BLE001
                    event_trace.emit_lag(
                        "gun_switch",
                        delay_ms=int(switch_dt * 1000),
                        def_i=def_i, hud=bool(hud),
                    )
            app_log.info(
                f"Nerv trigger súng: Δswitch={switch_dt*1000:.0f}ms "
                f"def={def_i} 0x{weapon:X} hud={'OK' if hud else '0'}",
            )
            return True
        return False

    def _tick_hold_trigger(
        self, pawn: int, active_weapon: int, team: int, steam_id: int,
        *, known_weapons: list[int] | None = None,
    ) -> bool:
        """Mỗi tick: confirm tay cầm → sau 0.01s fire skin cho đúng entity đó."""
        if not self._life_loaded or self._death_locked or self._gun_dll_memory_only:
            return False
        w, d = self._confirm_held_weapon(
            pawn, active_weapon, known_weapons=known_weapons,
        )
        if not w:
            return False
        now = time.time()
        if w != self._hold_confirm_weapon:
            self._hold_confirm_weapon = w
            self._hold_confirm_def = d
            self._hold_confirm_at = now
            event_trace.mark("hold_change")
            event_trace.emit(
                "HOLD", "confirm", def_i=d, weapon=w, epoch=self._life_epoch,
            )
            # Dao: đợi VM settle rồi fire — force ngay lúc Q = crash SetModel (034458).
            # KG: 0ms nếu HUD sẵn; 1 frame nếu chưa.
            if _is_knife_def(d, self.knife_defs):
                if w in self._knife_dll_done_weapons:
                    # Ptr world xong — HUD mới lúc Q / round mới.
                    self._hold_triggered_weapon = w
                    self._hold_trigger_at = now
                    job = self._knife_job(w, team)
                    return bool(job and self._refresh_knife_hud(pawn, job))
                if w in self._knife_setmodel_done:
                    # Đã SetModel ptr này — đừng reset settle mỗi flicker Q.
                    self._hold_triggered_weapon = w
                    self._hold_trigger_at = now
                    return False
                settle = self._knife_vm_settle_sec(w)
                self._hold_trigger_at = now + settle
                self._knife_dll_pending = w
                if settle <= 0.0:
                    return self._trigger_confirmed_held(
                        pawn, w, d, team, steam_id, force=True,
                    )
                return False
            # Súng: chỉ khi Áp súng — không resolve HUD khi chỉ dao/găng.
            if not self._guns_enabled() or not _is_holdable_gun(d, self.knife_defs):
                return False
            hud = self._resolve_hud_weapon(pawn, w)
            self._hold_trigger_at = now if hud else (now + self._held_trigger_sec())
            if hud:
                return self._trigger_confirmed_held(pawn, w, d, team, steam_id, force=True)
            return False
        if self._hold_trigger_at and now >= self._hold_trigger_at:
            return self._trigger_confirmed_held(pawn, w, d, team, steam_id)
        return False

    def _post_death_dll_delay(self) -> float:
        """Spectator→respawn: DM ~2–3.5s; competitive = chờ round (death_at dài)."""
        if not self._death_at:
            return _POST_DEATH_DLL_DELAY_DM_SEC
        gap = time.time() - self._death_at
        if gap <= _DM_DEATH_MAX_SEC:
            return _POST_DEATH_DLL_DELAY_DM_SEC
        return _POST_DEATH_DLL_DELAY_COMP_SEC

    def _schedule_glove_post_load(self, *, require_knife: bool = False) -> None:
        """Sau súng/dao visual OK → Attr+Body găng (respawn hoặc đổi phe)."""
        if not self._glove_post_load_pending:
            self._glove_require_knife = bool(require_knife)
        else:
            # Không hạ strict-order nếu một trigger khác schedule chồng lên.
            self._glove_require_knife = self._glove_require_knife or require_knife
        self._glove_post_load_pending = True
        now = time.time()
        self._glove_post_load_at = now + _GLOVE_POST_LOAD_REGEN_SEC
        self._glove_wait_weapons_since = now

    def _weapons_ready_for_glove(self) -> bool:
        """Cho ghi def găng sớm. IPC busy vẫn OK khi chỉ dao+găng (Body chờ sau)."""
        if self._busy:
            event_trace.emit_block("glove_ipc_busy", busy=True)
            return False
        kg = self._knife_glove_only()
        # body_pending không được chặn post_load (trước đây = mất găng nếu Body đã queue).
        if not kg and self._dll_ipc_busy():
            event_trace.emit_block("glove_ipc_busy", busy=False)
            return False
        if not kg and self._knife_dll_pending and self._dll_ipc_busy():
            event_trace.emit_block("glove_knife_ipc")
            return False
        if not kg and (time.time() - self._last_dll_cmd_at) < _DLL_CMD_GAP_SEC:
            event_trace.emit_block("glove_cmd_gap")
            return False
        return True

    def _kg_glove_soc_or_memory(
        self,
        pawn: int,
        steam_id: int,
        team: int,
        *,
        team_fresh: bool,
        inv: bool,
    ) -> bool:
        """Găng memory/SOC + Body 1× — không mode4 Attr (an toàn với dao)."""
        try:
            info_g = self._glove_info(team)
            if not info_g:
                self._glove_post_load_pending = False
                return False
            self._write_glove_def_only(pawn, info_g, steam_id)
            skip_body = self._glove_body_done_on_pawn(pawn)
            if getattr(self, "_force_glove_body_once", False):
                self._force_glove_body_once = False
                if not (self._knife_glove_only() and skip_body):
                    skip_body = False
            holding_knife = False
            try:
                aw = int(getattr(self, "_tick_active", 0) or 0) or (
                    self._hold_confirm_weapon or self._last_seen_active or 0
                )
                holding_knife = bool(
                    aw and _is_knife_def(self._read_def(aw), self.knife_defs)
                )
            except Exception:  # noqa: BLE001
                holding_knife = False
            knife_hot = bool(
                self._knife_finish_pending
                or self._knife_setmodel_inflight()
                or (
                    holding_knife
                    and not self._knife_settled_for_glove_body(
                        aw if holding_knife else 0,
                    )
                )
                or (
                    holding_knife
                    and self._last_knife_apply
                    and (time.time() - self._last_knife_apply)
                    < self._glove_quiet_after_knife_sec()
                )
            )
            if not skip_body:
                self._queue_glove_body()
                self._glove_body_retry_left = 0
                if knife_hot or self._dll_ipc_busy():
                    self._glove_body_quiet_until = max(
                        self._glove_body_quiet_until,
                        self._glove_body_quiet_deadline(),
                    )
                    event_trace.emit_block("glove_inv_body_defer")
            else:
                try:
                    self._pulse_glove_reapply(pawn)
                except Exception:  # noqa: BLE001
                    pass
            self._glove_post_load_pending = False
            self._glove_require_knife = False
            # KG: giữ team_fresh tới khi FSN xác nhận mode3. Xóa ở đây thì
            # flush force=False, cùng pawn = no-op, găng kẹt mặc định.
            if not self._knife_glove_only():
                self._glove_team_fresh = False
            self._glove_init_done = True
            self._glove_bootstrapped = True
            self._glove_phase = "done"
            self._glove_done_at = time.time()
            tag = "inv-soc" if inv else "mem-noattr"
            event_trace.emit(
                "GLOVE", "inv_soc_ok" if inv else "mem_ok",
                since_mark="life",
                paint=info_g.paint_kit,
                def_i=info_g.target_def_index,
                team=team, body_queued=not skip_body, knife_hot=knife_hot,
                inv=int(inv),
            )
            app_log.info(
                f"Nerv găng {tag}: paint={info_g.paint_kit} "
                f"def={info_g.target_def_index} team={team}"
                + (" [body-defer]" if (not skip_body and knife_hot) else "")
                + ("" if not skip_body else " [body-skip]"),
            )
            return True
        except Exception:  # noqa: BLE001
            self._glove_post_load_at = time.time() + 0.05
            return False

    def _tick_glove_post_load(self, pawn: int, steam_id: int) -> bool:
        """Găng temple-style — Attr+Body sớm, log mọi lần bị chặn."""
        if not self._glove_post_load_pending:
            return False
        # Đừng HỦY pending khi death — chỉ hoãn. gun_dll_memory_only không được
        # chặn găng (chỉ dao+găng: flag này từng làm mất Body forever).
        if self._death_locked:
            return False
        if self._gun_dll_memory_only and not self._knife_glove_only():
            return False
        now = time.time()
        if now < self._glove_post_load_at:
            return False
        if not _pawn_alive(self.mem, self.off, pawn):
            # Pawn chết tạm — hoãn, không clear (respawn cùng tick có thể sống lại).
            self._glove_post_load_at = now + 0.05
            return False
        if not self.cfg.enable_gloves or not self.cfg.any_glove():
            self._glove_post_load_pending = False
            self._glove_init_done = True
            return False
        if not self._weapons_ready_for_glove():
            self._glove_post_load_at = now + 0.01
            return False
        # Đang SetModel/finish dao — ghi def găng được, nhưng đừng queue Body cùng FSN.
        team_fresh = self._glove_team_fresh
        team = self.m_last_team
        if now < self._glove_attr_fail_until:
            event_trace.emit_block(
                "glove_attr_cooldown",
                left_ms=int((self._glove_attr_fail_until - now) * 1000),
            )
            self._glove_post_load_at = now + 0.05
            return False
        if self._dll_ipc_busy():
            # Vẫn ghi def găng memory khi chỉ dao+găng — Body chờ IPC rảnh.
            if self._knife_glove_only():
                try:
                    info_g = self._glove_info(team)
                    if info_g:
                        self._write_glove_def_only(pawn, info_g, steam_id)
                except Exception:  # noqa: BLE001
                    pass
            event_trace.emit_block("glove_attr_ipc_busy")
            self._glove_post_load_at = now + 0.05
            return False
        # Inventory (Andromeda SetGlove): SOC ItemID + NeedToReApplyGloves,
        # KHÔNG GameAlloc / attributes.remove (050538 Attr OK rồi crash mode1).
        if self._inv_ready():
            return self._kg_glove_soc_or_memory(
                pawn, steam_id, team, team_fresh=team_fresh, inv=True,
            )
        # Chỉ dao+găng + chưa inject lại sau leave: KHÔNG mode4 Attr
        # (Attr∩SetModel dao = crash vào trận mới).
        if self._knife_glove_only():
            return self._kg_glove_soc_or_memory(
                pawn, steam_id, team, team_fresh=team_fresh, inv=False,
            )
        try:
            # Đã găng trên pawn này: respawn chỉ pulse, đổi phe chỉ nudge set-1.
            # GameAlloc (mode 4) mỗi life treo FSN rồi cs2_exit (185836, 215438).
            if self._glove_attr_latched(pawn):
                info_g = self._glove_info(team)
                if info_g:
                    self._write_glove_def_only(pawn, info_g, steam_id)
                self._pulse_glove_reapply(pawn)
                self._glove_post_load_pending = False
                self._glove_require_knife = False
                self._glove_init_done = True
                self._glove_bootstrapped = True
                self._glove_phase = "done"
                self._glove_done_at = time.time()
                need_nudge = not self._glove_body_done_on_pawn(pawn)
                if need_nudge:
                    self._glove_team_fresh = True
                    self._glove_body_ok = False
                    self._glove_body_sends = 0
                    self._queue_glove_body()
                else:
                    self._skip_glove_body_debounce(pawn, why="dm_same_pawn")
                    self._glove_team_fresh = False
                event_trace.emit(
                    "GLOVE", "attr_ok",
                    since_mark="life",
                    paint=info_g.paint_kit if info_g else -1,
                    def_i=info_g.target_def_index if info_g else -1,
                    team=team, team_fresh=bool(need_nudge),
                    body_retries=0, skip_body=not need_nudge,
                )
                return True
            if team_fresh:
                self._glove_attr_cache.clear()
            try:
                attributes.remove(
                    self.mem,
                    pawn + self.off.m_EconGloves + self.off.iv_attribute_vector,
                    self._glove_attr_cache,
                )
            except Exception:  # noqa: BLE001
                pass
            event_trace.mark("glove_attr")
            # Đã Body trên pawn này → Attr + pulse only (170931/002648 crash).
            # team_fresh KHÔNG được vượt mặt nếu ok_pawn còn (đổi phe mới clear).
            skip_body = self._glove_body_done_on_pawn(pawn)
            if not self._apply_glove_once(
                pawn, steam_id, queue_body=not skip_body, team=team,
            ):
                event_trace.emit("GLOVE", "attr_fail_retry", since_mark="life")
                self._glove_post_load_at = time.time() + 0.05
                return False
            self._glove_post_load_pending = False
            self._glove_require_knife = False
            self._glove_body_retry_left = 0
            if skip_body:
                self._skip_glove_body_debounce(pawn, why="dm_same_pawn")
            else:
                self._glove_body_ok = False
                self._glove_body_sends = 0
            if team_fresh and not skip_body:
                self._glove_body_ready_at = time.time() + 0.70
                self._team_glove_attr_at = time.time()
                self._team_knife_gate_until = (
                    time.time() + _TEAM_KNIFE_AFTER_GLOVE_SEC
                )
                knife_hot = bool(
                    self._last_knife_apply
                    and (time.time() - self._last_knife_apply)
                    < self._glove_quiet_after_knife_sec()
                )
                if not knife_hot:
                    try:
                        self._clear_dll_sticky()
                        self._flush_glove_body(pawn)
                    except Exception:  # noqa: BLE001
                        pass
                else:
                    self._glove_body_quiet_until = self._glove_body_quiet_deadline()
                    event_trace.emit_block("glove_body_defer_knife_hot")
            self._glove_team_fresh = False
            self._glove_init_done = True
            self._glove_bootstrapped = True
            self._glove_phase = "done"
            self._glove_done_at = time.time()
            info_g = self._glove_info(team)
            event_trace.emit(
                "GLOVE", "attr_ok",
                since_mark="life",
                paint=info_g.paint_kit if info_g else -1,
                def_i=info_g.target_def_index if info_g else -1,
                team=team, team_fresh=team_fresh,
                body_retries=self._glove_body_retry_left,
                skip_body=skip_body,
            )
            app_log.info(
                f"Nerv găng: Attr OK — paint="
                f"{info_g.paint_kit if info_g else -1} "
                f"def={info_g.target_def_index if info_g else -1} team={team}"
                + (" [fresh]" if team_fresh else " [spawn]")
                + (" [no-body]" if skip_body else ""),
            )
            return True
        except Exception as exc:  # noqa: BLE001
            self._glove_post_load_at = time.time() + 0.05
            event_trace.emit("GLOVE", "attr_exc", err=str(exc))
            app_log.warn(f"Nerv găng post-load lỗi: {exc}")
            return False

    def _dll_ops_allowed(self) -> bool:
        return time.time() >= self._dll_quiet_until

    def _pause_dll(self, seconds: float, *, label: str = "", cancel_ipc: bool = True) -> None:
        if cancel_ipc:
            self._cancel_ipc()
        until = time.time() + seconds
        self._dll_quiet_until = max(self._dll_quiet_until, until)
        self._regen_blocked_until = max(self._regen_blocked_until, until)
        self._render_fail_until = max(self._render_fail_until, until)
        self._cosmetic_block_until = max(self._cosmetic_block_until, until)
        if label:
            app_log.info(f"Nerv: tạm dừng DLL ({label}) {seconds:.0f}s")

    def _grace_ready(self) -> bool:
        if self._spawn_grace_at is None:
            return False
        delay = _RESPAWN_GRACE_SEC if self._respawn_after_death else _SPAWN_GRACE_SEC
        return (time.time() - self._spawn_grace_at) >= delay

    def _gun_paths_ready(self) -> bool:
        if self._busy or time.time() < self._post_death_until:
            return False
        return self._life_loaded and not self._awaiting_respawn

    def _on_death(self) -> None:
        # Chỉ 1 lần/death.
        # FREEZE ngay — KHÔNG cancel_pending (cancel giữa/sau mode1/2 = crash trễ,
        # log 16:07: death lúc mode=2 done rồi cancel → CS2 exit ~4s sau).
        # DLL thấy freeze=1 sẽ bỏ qua mode1-3 an toàn; không đụng FSN đang chạy.
        self._death_handled = True
        self._death_locked = True
        self._death_at = time.time()
        self._awaiting_respawn = True
        self._life_loaded = False
        self._life_settled_at = 0.0
        self._spawn_reequip_armed = False
        try:
            clear_weapon_caches()  # B21 — bust stale bag qua respawn
        except Exception:  # noqa: BLE001
            pass
        self._clear_andromeda_soc()
        self._knife_after_body_until = 0.0
        self._busy = False
        self._knife_busy = False

        # Soft-wait: chỉ peek idle 0ms — không sleep 350ms (hitch death frame).
        try:
            if self.dll:
                before = self.dll.ipc_snapshot()
                try:
                    if self.dll.ipc_busy:
                        self.dll.wait_idle(0.0)
                except Exception:  # noqa: BLE001
                    pass
                self.dll.set_freeze(True)
                after = self.dll.ipc_snapshot()
                self._crumb(f"death FREEZE ipc before=[{before}] after=[{after}]", also_log=True)
        except Exception as exc:  # noqa: BLE001
            self._crumb(f"death FREEZE exc={exc}", also_log=True)
            app_log.warn(f"Nerv death freeze lỗi: {exc}")

        self._last_dll_cmd_at = 0.0
        self._applied.clear()
        self._skipped_foreign.clear()
        self._pending_pickup.clear()
        self._def_cache.clear()
        self._hud_cache.clear()
        self._hud_cache_miss_at.clear()
        self._knife_hud_ptr.clear()
        self._gun_hud_ptr.clear()
        self._knife_setmodel_queued = 0
        self._knife_hud_at = 0.0
        self._spawn_grace_at = None
        self._last_active_weapon = 0
        self._last_active_def = 0
        self._pending_render_def = 0
        self._pending_render_weapon = 0
        self._spawn_render_at = 0.0
        self._life_did_regen = False
        self._rendered_defs.clear()
        self._gun_attr_done_defs.clear()
        self._rendered_weapons.clear()
        self._visual_done_weapons.clear()
        self._dll_skip_weapons.clear()
        self._inv_visual_done.clear()
        self._inv_skin_queued.clear()
        self._soft_render_weapons.clear()
        self._render_inflight_weapon = 0
        self._render_inflight_def = 0
        self._render_inflight_at = 0.0
        self._render_inflight_hud = 0
        self._entity_by_def.clear()
        self._inv_render_queue.clear()
        self._pending_render_retries = 0
        self._expected_paint.clear()
        # Giữ state găng qua respawn. Clear held_ok vì entity mới sau chết.
        self._knife_applied.clear()
        self._knife_dll_done = False
        self._knife_dll_done_weapons.clear()
        self._knife_skin_done_defs.clear()
        self._knife_dll_pending = 0
        self._knife_finish_pending = 0
        self._knife_mode2_sent = False
        self._knife_setmodel_at = 0.0
        self._knife_setmodel_weapon = 0
        self._knife_model_done_def = 0
        self._last_knife_weapon = 0
        self._knife_setmodel_done.clear()
        self._knife_ready_at = 0.0
        self._knife_spawn_defer = 0
        self._knife_fail_until = 0.0
        self._glove_post_load_pending = False
        self._glove_post_load_at = 0.0
        self._glove_wait_weapons_since = 0.0
        self._knife_pending = 0
        self._glove_body_pending = False
        self._glove_init_done = False  # life sau sẽ apply găng lại sau súng/dao
        self._glove_team_sustain_until = 0.0
        self._glove_body_retry_left = 0
        self._glove_team_fresh = False
        # DM cùng pawn: SetBodyGroup mỗi respawn = crash 170931 (rút dao sau N lần).
        # Chỉ dao+găng: GIỮ ok_pawn — life sau Attr/pulse, không mode3 lại.
        if self._knife_glove_only():
            self._force_glove_body_once = False
            # giữ _glove_body_ok_pawn / _last_glove_body_at / sends
            # nhưng KHÔNG giữ bộ đếm retry: nó chỉ để chống storm trong một lần
            # apply. Cộng dồn cả trận thì sau 2 lần DLL bỏ mode3 (debounce 0xFA /
            # freeze 0xFD, rất hay gặp ở DM) là găng hết đường thử lại → tay trần
            # tới lúc rời trận. Mode3 vẫn bị chặn bởi ok_pawn/sends bên dưới.
            self._glove_body_confirm_tries = 0
        else:
            # Guns DM cùng pawn: Body lần 2 (0→1) = crash 031334. Giữ ok_pawn.
            self._force_glove_body_once = False
            self._glove_body_confirm_tries = 0
        self._glove_body_quiet_until = 0.0
        self._glove_pawn = 0
        self._kg_gloves_ready = False  # găng phải xong trước dao life sau
        self._kg_gloves_ready_at = 0.0
        self._reset_held_state()
        self._held_ok.clear()
        self._last_seen_active = 0
        self._last_stable_active = 0
        self._switch_candidate = 0
        self._switch_candidate_at = 0.0
        self._gun_render_at.clear()
        self._inv_render_queue.clear()
        self._last_inv_soft_render = 0.0
        self._cosmetic_block_until = 0.0
        self._respawn_after_death = True
        # Khóa cứng tới spawn_load — không hết giờ sớm.
        quiet = 60.0 if _DEATH_APPLY_LOCK else _DEATH_DLL_QUIET_SEC
        until = time.time() + quiet
        self._dll_quiet_until = until
        self._regen_blocked_until = until
        self._render_fail_until = until
        self._post_death_until = until
        self._knife_fail_until = until
        self._gun_dll_memory_only = True
        self._spawn_retry_until = 0.0
        self._last_gun_burst_at = 0.0
        self._life_started_at = 0.0
        self._pickup_block_until = 0.0
        self._gun_dll_block_until = until
        self._death_streak = min(self._death_streak + 1, 6)
        self._life_epoch += 1
        self._life_alive_at = 0.0
        self._hold_confirm_weapon = 0
        self._hold_confirm_def = 0
        self._hold_confirm_at = 0.0
        self._hold_trigger_at = 0.0
        self._hold_triggered_weapon = 0
        # Gate của đổi phe / Attr fail là chuyện của life trước — không mang qua
        # life mới, nếu không respawn ngay sau khi swap team là dao/súng bị chặn.
        self._team_change_quiet_until = 0.0
        self._team_quiet_paint_at = 0.0
        self._team_knife_gate_until = 0.0
        self._glove_attr_fail_until = 0.0
        self._crumb(
            f"death-lock ON quiet={quiet:.0f}s streak={self._death_streak} epoch={self._life_epoch}",
            also_log=True,
        )
        app_log.info("Nerv: chết — FREEZE DLL + khóa apply tới respawn")
        event_trace.mark("death")
        event_trace.emit("DEATH", "lock", epoch=self._life_epoch, streak=self._death_streak)

    def _load_weapon_labels(self) -> dict[int, str]:
        if self._weapon_labels is not None:
            return self._weapon_labels
        labels = dict(_DEF_LABEL_FALLBACK)
        try:
            from weapon_catalog import build_catalog
            for did, asset in build_catalog().items():
                raw = asset.item_class.replace("weapon_", "").replace("_", " ")
                labels[did] = raw.title() if raw else labels.get(did, f"def{did}")
        except Exception:  # noqa: BLE001
            pass
        self._weapon_labels = labels
        return labels

    def _weapon_label(self, def_i: int, team: int = 0) -> str:
        if def_i <= 0:
            return "?"
        if _is_knife_def(def_i, self.knife_defs):
            info = self._knife_info(team or self.m_last_team)
            base = self._load_weapon_labels().get(def_i, "Knife")
            if info and info.target_def_index and info.target_def_index != def_i:
                return f"{base}→{info.target_def_index}"
            return base
        return self._load_weapon_labels().get(def_i, f"def{def_i}")

    def _visual_status(self, weapon: int, def_i: int) -> str:
        if weapon in self._visual_done_weapons:
            return "DONE"
        if self._render_inflight_weapon == weapon:
            return "IPC"
        if weapon in self._rendered_weapons:
            return "QUE"
        prev = self._entity_by_def.get(def_i, 0)
        if prev and prev != weapon:
            return "NEW"
        return "-"

    def _mark_weapon_render_queued(self, weapon: int, def_i: int) -> None:
        if weapon:
            self._rendered_weapons.add(weapon)
        if def_i:
            self._entity_by_def[def_i] = weapon

    def _mark_weapon_visual_done(self, weapon: int, def_i: int) -> None:
        if weapon:
            self._visual_done_weapons.add(weapon)
            self._inv_visual_done.add(weapon)
            self._inv_skin_queued.discard(weapon)
            self._clear_dll_sticky()
            self._rendered_weapons.add(weapon)
            self._gun_render_at[weapon] = time.time()
        if def_i:
            self._rendered_defs.add(def_i)
            self._entity_by_def[def_i] = weapon

    def _clear_inv_gun_visual(self, weapon: int) -> None:
        """Cho phép UpdateSkin lại sau khi paint/SOC bị game ghi đè."""
        if not weapon:
            return
        self._inv_visual_done.discard(weapon)
        self._inv_skin_queued.discard(weapon)
        self._visual_done_weapons.discard(weapon)
        self._rendered_weapons.discard(weapon)
        if self._hold_triggered_weapon == weapon:
            self._hold_triggered_weapon = 0

    def _repair_inv_held_gun(
        self, pawn: int, weapon: int, team: int,
    ) -> bool:
        """Andromeda: mỗi frame re-bind SOC cheap. KHÔNG re-UpdateSkin.

        UpdateSkin chỉ 1 lần / composite (m_ApplySkin). Paint drop → memory only.
        First-hold chưa UpdateSkin vẫn do trigger_inv queue (không repair).
        """
        if not self._inv_ready() or not pawn or not weapon:
            return False
        if self._death_locked or self._gun_dll_memory_only:
            return False
        job = self._job_for_gun(weapon, team)
        if not job or job.info.paint_kit <= 0:
            return False
        if self._paint_matches(weapon, job.info.paint_kit):
            return False
        # Paint dropped — re-bind SOC only (Andromeda every-frame memory).
        try:
            self._write_gun_memory(
                pawn, job, self._steam_id_fast() or self._steam_id() or 0,
                inject_attrs=False, held=True,
            )
            self._applied.add(weapon)
            self._held_ok.add(weapon)
            self._expected_paint[weapon] = job.info.paint_kit
            return True
        except Exception:  # noqa: BLE001
            return False

    def _begin_render_inflight(self, weapon: int, def_i: int, hud: int) -> None:
        # Chỉ có 1 slot inflight: ghi đè mà không rollback thì khẩu cũ nằm mãi
        # trong _rendered_weapons (coi như DONE) dù DLL chưa xác nhận gì.
        if self._render_inflight_weapon and self._render_inflight_weapon != weapon:
            self._abandon_render_inflight(why="overwrite")
        self._render_inflight_weapon = weapon
        self._render_inflight_def = def_i
        self._render_inflight_at = time.time()
        self._render_inflight_hud = hud
        self._mark_weapon_render_queued(weapon, def_i)

    def _abandon_render_inflight(self, *, why: str) -> None:
        """Bỏ lệnh render đang chờ mà chưa có xác nhận — mở lại cho lần sau."""
        w = int(self._render_inflight_weapon or 0)
        if not w:
            return
        d = int(self._render_inflight_def or 0)
        self._render_inflight_weapon = 0
        self._rendered_weapons.discard(w)
        self._soft_render_weapons.discard(w)
        self._note_visual_confirmed(w, d, ok=False)
        event_trace.emit_throttled(
            f"render_abandon:{why}",
            "GUN", "render_inflight_abandon",
            every_sec=0.5, weapon=w, def_i=d, why=why,
        )

    def _poll_render_inflight(self) -> bool:
        w = self._render_inflight_weapon
        if not w:
            return False
        if self._death_locked or self._gun_dll_memory_only:
            self._abandon_render_inflight(why="death_lock")
            return False
        age = time.time() - self._render_inflight_at
        busy = self._dll_ipc_busy()
        # Đang UpdateSkin/Attr: CHỜ — đừng force DONE + clear sticky (crash 002340 mode6).
        if busy:
            if age > _RENDER_INFLIGHT_TIMEOUT:
                d = self._render_inflight_def or self._read_def(w)
                app_log.warn(
                    f"Nerv render IPC timeout: {self._weapon_label(d)} "
                    f"def={d} 0x{w:X} — memory-only life này (không retry)",
                )
                self._render_inflight_weapon = 0
                self._clear_gun_render_pending()
                self._pause_dll(
                    min(_IPC_FAULT_QUIET_SEC, 1.2),
                    label="render-inflight-timeout",
                    cancel_ipc=False,
                )
                # B17: scoped backoff — không brick toàn life.
                self._gun_dll_block_until = max(
                    self._gun_dll_block_until,
                    time.time() + 1.5,
                )
                # Không mark visual DONE trên timeout (false DONE) và bỏ cả cờ
                # "đã queue" — nếu giữ thì _gun_already_visual_ok = True mãi →
                # không bao giờ UpdateSkin lại (audit S3).
                self._rendered_weapons.discard(w)
                self._soft_render_weapons.discard(w)
                self._note_visual_confirmed(w, d, ok=False)
            return False
        d = self._render_inflight_def or self._read_def(w)
        hud = self._render_inflight_hud
        self._render_inflight_weapon = 0
        # DLL có thể đã BỎ lệnh (freeze / off-FSN / entity stale / model warm):
        # đánh DONE lúc đó = skin cold vĩnh viễn (audit S2).
        if not self._dll_last_apply_ok():
            st = 0
            try:
                st = int(getattr(self.dll, "last_status", 0) or 0)
            except Exception:  # noqa: BLE001
                st = 0
            self._rendered_weapons.discard(w)
            try:
                self.attr_cache.pop(w + self.off.weapon_attribute_vector, None)
            except Exception:  # noqa: BLE001
                pass
            self._note_visual_confirmed(w, d, ok=False)
            event_trace.emit_throttled(
                f"render_skip:{st:X}",
                "GUN", "render_dll_skip",
                every_sec=0.5,
                weapon=w, def_i=d, status=st,
            )
            # Stale/freeze/cancel: skip vũ khí này, đừng quét lại mỗi frame.
            if st in _DLL_SKIP_NO_RETRY or self._pending_render_retries >= _RENDER_MAX_RETRIES:
                self._dll_skip_weapons.add(w)
                self._pending_render_weapon = 0
                self._pending_render_def = 0
                return True
            if st in _DLL_SKIP_LIMITED_RETRY:
                self._pending_render_retries += 1
                if self._pending_render_retries >= _RENDER_MAX_RETRIES:
                    self._dll_skip_weapons.add(w)
                    self._pending_render_weapon = 0
                    self._pending_render_def = 0
                    return True
            self._pending_render_weapon = w
            self._pending_render_def = d
            self._pending_render_set_at = time.time()
            return True
        mask = _gun_mesh_mask(
            self._expected_paint.get(w) or self._read_paint(w) or 0,
        )
        # Composite (mask=1): overlay composite_inputs → DONE dù hud=0 (AK/Glock).
        # Legacy (mask=2): Temple cần mesh mask trên VIEWMODEL — hud=0 = vẫn default.
        if mask == 2 and not hud:
            if age < _IPC_INFLIGHT_FORCE_DONE_SEC:
                self._pending_render_weapon = w
                self._pending_render_def = d
                self._pending_render_set_at = time.time()
                self._spawn_render_at = time.time() + _SOFT_HUD_RETRY_SEC
                app_log.info(
                    f"Nerv render soft OK (chờ HUD legacy): {self._weapon_label(d)} "
                    f"def={d} 0x{w:X} mask=2 life=#{self._life_serial}",
                )
                return True
            # Hết cửa sổ mà HUD vẫn 0: viewmodel chưa nhận mesh mask → DONE lúc
            # này = súng default cả life (audit S27). Thử lại 1 lần với HUD mới.
            if w not in self._soft_render_weapons:
                self._soft_render_weapons.add(w)
                self._rendered_weapons.discard(w)
                self._pending_render_weapon = w
                self._pending_render_def = d
                self._pending_render_set_at = time.time()
                self._spawn_render_at = time.time() + _SOFT_HUD_RETRY_SEC
                event_trace.emit(
                    "GUN", "render_retry_no_hud",
                    weapon=w, def_i=d, age_ms=int(age * 1000),
                )
                return True
        try:
            exp = int(self._expected_paint.get(w) or self._read_paint(w) or 0)
            if exp > 0 and not self._attr_vec_filled(
                w + self.off.weapon_attribute_vector,
            ):
                self._rendered_weapons.discard(w)
                self._inv_visual_done.discard(w)
                self._pending_render_weapon = w
                self._pending_render_def = d
                self._pending_render_set_at = time.time()
                event_trace.emit_throttled(
                    "render_no_attr",
                    "GUN", "render_retry_no_attr",
                    every_sec=0.4,
                    weapon=w, def_i=d,
                )
                return True
        except Exception:  # noqa: BLE001
            pass
        self._mark_weapon_visual_done(w, d)
        self._note_visual_confirmed(w, d, ok=True)
        try:
            vec = w + self.off.weapon_attribute_vector
            if self._attr_vec_filled(vec):
                paint = int(self._expected_paint.get(w) or self._read_paint(w) or 0)
                if paint > 0:
                    self.attr_cache[vec] = paint
        except Exception:  # noqa: BLE001
            pass
        self._clear_gun_render_pending()
        app_log.info(
            f"Nerv render xong: {self._weapon_label(d)} def={d} 0x{w:X} "
            f"hud={'0x'+format(hud,'X') if hud else 'N'} "
            f"mask={mask} life=#{self._life_serial}",
        )
        self._crumb(f"render_done {self._weapon_label(d)} def={d} w=0x{w:X}")
        return True

    def diag_active_line(self, active_weapon: int, team: int, vm: int = 0) -> str:
        if not active_weapon:
            return "cầm=—"
        d = self._read_def(active_weapon)
        p = self._read_paint(active_weapon)
        name = self._weapon_label(d, team)
        vis = self._visual_status(active_weapon, d)
        vm_s = f"0x{vm:X}" if vm else "0x0"
        inflight = (
            f" inflight={self._weapon_label(self._render_inflight_def)}"
            if self._render_inflight_weapon else ""
        )
        return (
            f"cầm {name}(def={d}) p={p} vm={vm_s} vis={vis}{inflight} "
            f"life=#{self._life_serial}"
        )

    def _read_paint(self, weapon: int) -> int:
        """Đọc paint — ưu tiên RPM thẳng (tránh VirtualQueryEx mỗi lần)."""
        try:
            if weapon < 0x10000:
                return -1
            return self.mem.read_i32(weapon + self.off.m_nFallbackPaintKit)
        except Exception:  # noqa: BLE001
            return -1

    def _paint_matches(self, weapon: int, want: int) -> bool:
        got = self._read_paint(weapon)
        return got == want and want > 0

    def _gun_dll_allowed(self) -> bool:
        """False = chỉ memory/mesh — không UpdateSkin/rebuild sync.

        Không gắn knife_pending vào đây — dao SetModel cũng gọi hàm này;
        chặn theo pending = deadlock (log 22:54: pendR mãi, không SetModel).
        Soft súng nhường dao qua _flush_pending_render / early-return khi IPC busy.
        """
        if _DISABLE_GUN_DLL_REBUILD or self._gun_dll_memory_only:
            return False
        if self._team_intro:
            return False
        if not self._dll_ops_allowed():
            return False
        if time.time() < self._gun_dll_block_until:
            return False
        # Quiet đổi phe: chỉ chặn soft/inv — súng đang cầm dùng _gun_dll_allowed_held.
        if time.time() < self._team_change_quiet_until:
            return False
        if not self._glove_bootstrapped:
            return False
        if self._glove_phase in ("clear", "apply", "wait"):
            return False
        if self._dll_ipc_busy():
            return False
        if (
            self._glove_body_pending
            and self._glove_team_sustain_until
            and time.time() < self._glove_team_sustain_until
            and self._glove_body_blocks_guns()
        ):
            return False
        return True

    def _gun_dll_allowed_held(self) -> bool:
        """Súng ĐANG CẦM: trigger sau spawn settle — không chờ găng/Body."""
        if _DISABLE_GUN_DLL_REBUILD or self._gun_dll_memory_only:
            return False
        if self._team_intro:
            return False
        if not self._dll_ops_allowed():
            return False
        if time.time() < self._gun_dll_block_until:
            return False
        # Chặn UpdateSkin ngay frame spawn (003154 mode6 treo → crash vào trận).
        # Inventory: Andromeda FSN — chỉ ~50ms settle (052107: 450ms = chậm rõ).
        if (
            self._life_started_at
            and (time.time() - self._life_started_at) < self._ipc_after_spawn_sec()
        ):
            return False
        if self._dll_ipc_busy():
            return False
        return True

    def _dll_cmd_gap_ok(self) -> bool:
        """Gap giữa 2 lệnh — held weapon bỏ gap (0.01s path)."""
        return (time.time() - self._last_dll_cmd_at) >= _DLL_CMD_GAP_SEC

    def _dll_cmd_gap_ok_held(self) -> bool:
        return (time.time() - self._last_dll_cmd_at) >= 0.0

    def _dll_ipc_busy(self) -> bool:
        if not self.dll:
            return False
        try:
            return self.dll.ipc_busy
        except Exception:  # noqa: BLE001
            return False

    def _recover_hung_ipc(self) -> bool:
        """IPC ready=1 done=0 quá lâu — CHỈ log, KHÔNG cancel.

        cancel_pending giữa UpdateSkin/SetModel = crash CS2 (log 23:09 mode=2→clear→Attr).
        """
        if not self.dll:
            self._ipc_busy_since = 0.0
            return False
        try:
            busy = self.dll.ipc_busy
        except Exception:  # noqa: BLE001
            return False
        now = time.time()
        if not busy:
            self._ipc_busy_since = 0.0
            return False
        if self._ipc_busy_since <= 0.0:
            self._ipc_busy_since = now
            return False
        if (now - self._ipc_busy_since) < _IPC_HANG_SEC:
            return False
        # A6: treo lâu — quiet poll + chặn gun DLL ngắn; KHÔNG cancel IPC (crash).
        if (now - self._ipc_busy_since) < _IPC_HANG_SEC + 0.5:
            try:
                snap = self.dll.ipc_snapshot()
            except Exception:  # noqa: BLE001
                snap = "?"
            app_log.warn(f"Nerv IPC chậm {_IPC_HANG_SEC:.0f}s (giữ lệnh, không cancel) | {snap}")
            self._crumb(f"ipc_slow {snap}", also_log=False)
            self._gun_dll_block_until = max(
                self._gun_dll_block_until, now + 2.0,
            )
            self._dll_quiet_until = max(self._dll_quiet_until, now + 2.0)
        # Treo RẤT lâu = FSN không còn chạy (hook rơi / loading / disconnect).
        # DLL còn sống thì lệnh xong trong 1 frame, nên quá 12s là chắc chắn
        # không ai đang thực thi → giải phóng slot, nếu không cả pipeline skin
        # đứng tới khi restart tool. CHỈ xoá cờ, KHÔNG ghi lại payload
        # (ghi lại giữa lệnh mới là thứ gây crash 193653).
        if (now - self._ipc_busy_since) >= _IPC_STALE_RESET_SEC:
            try:
                snap = self.dll.ipc_snapshot()
            except Exception:  # noqa: BLE001
                snap = "?"
            if self._release_stale_ipc_slot():
                self._ipc_busy_since = 0.0
                self._pause_dll(2.0, label="ipc-stale-reset", cancel_ipc=False)
                event_trace.emit("IPC", "stale_slot_released", mirror=True, snap=snap)
                app_log.warn(f"Nerv IPC treo >{_IPC_STALE_RESET_SEC:.0f}s — giải phóng slot | {snap}")
        return True  # signal hung — callers may prefer QUIET

    def _release_stale_ipc_slot(self) -> bool:
        """Xoá cmd_ready/cmd_done của lệnh chết cứng (không đổi payload)."""
        fn = getattr(self.dll, "release_stale_slot", None) if self.dll else None
        if not callable(fn):
            return False
        try:
            return bool(fn())
        except Exception:  # noqa: BLE001
            return False

    def _dll_last_apply_ok(self) -> bool:
        """Lệnh async vừa xong có apply thật? False = DLL bỏ (warm/stale/freeze).

        Không có check này thì mọi lệnh async đều được coi là thành công →
        skin cold vĩnh viễn khi DLL skip (audit S1–S4).
        """
        if not self.dll:
            return True
        fn = getattr(self.dll, "last_apply_ok", None)
        if not callable(fn):
            return True
        try:
            return bool(fn())
        except Exception:  # noqa: BLE001
            # last_apply_ok() đã fail-closed sẵn; nuốt lỗi rồi trả True ở đây là
            # đảo ngược đúng thứ nó bảo vệ — lỗi đọc IPC lại thành "đã apply".
            return False

    def _sync_dll_local(
        self,
        pawn: int,
        *,
        active_weapon: int = 0,
        weapons: list[int] | None = None,
    ) -> None:
        """Ghi pawn/controller sang IPC — DLL sync được thì dùng, không thì skip."""
        if not self.dll or not getattr(self.dll, "hook_ok", False):
            return
        ipc = getattr(self.dll, "_ipc", None)
        if ipc is None or not hasattr(ipc, "sync_local_cache"):
            return
        ctrl = 0
        try:
            from entities import get_local_controller
            ctrl = int(get_local_controller(self.mem, self.off) or 0)
        except Exception:  # noqa: BLE001
            ctrl = 0
        ipc.sync_local_cache(
            int(pawn or 0),
            active_weapon=int(active_weapon or 0),
            weapons=weapons,
            controller=ctrl,
        )

    def _dll_wait_idle(self, timeout: float = 0.2) -> bool:
        if not self.dll:
            return True
        try:
            return self.dll.wait_idle(timeout)
        except Exception:  # noqa: BLE001
            return False

    def _dll_safe_for_cmd(self, *, cosmetic: bool = False, knife: bool = False, glove: bool = False) -> bool:
        """Chờ IPC rảnh + gap — găng không bị chặn bởi pending render súng."""
        if not self._dll_cmd_gap_ok():
            return False
        if self._dll_ipc_busy():
            return False
        # Held: idle 0 — trigger cùng tick detect.
        if glove:
            return self._dll_wait_idle(0.0)
        if cosmetic and not knife and self._pending_render_weapon:
            w = self._pending_render_weapon
            if w not in self._rendered_weapons:
                return False
        return self._dll_wait_idle(0.0)

    def _mark_dll_cmd(self) -> None:
        self._last_dll_cmd_at = time.time()

    def _reset_held_state(self) -> None:
        self._held_phase = "idle"
        self._held_weapon = 0
        self._held_is_knife = False
        self._held_ready_at = 0.0
        self._held_update_left = 0
        self._held_last_step = 0.0
        self._held_done_at = 0.0
        self._held_team = 0
        self._held_candidate = 0
        self._held_candidate_at = 0.0
        self._held_ok.clear()
        self._pending_render_weapon = 0
        self._pending_render_def = 0
        self._pending_render_set_at = 0.0
        self._pending_render_retries = 0

    def _held_paint_ok(self, weapon: int, *, is_knife: bool, team: int) -> bool:
        if is_knife:
            info = self._knife_info(team)
            if not info:
                return True
            want = info.paint_kit
            return want > 0 and self._read_paint(weapon) == want
        job = self._job_for_gun(weapon, team)
        if not job:
            return True
        return self._paint_matches(weapon, job.info.paint_kit)

    def _schedule_held(self, weapon: int, *, is_knife: bool, team: int = 0) -> None:
        """Giống găng: wait ngắn → apply memory vài tick cách nhịp."""
        if not weapon:
            return
        if not is_knife and not self._job_for_gun(weapon, team):
            return
        if (
            self._held_weapon == weapon
            and self._held_phase in ("wait", "update", "done")
            and self._held_is_knife == is_knife
        ):
            return
        # Đã OK rồi → không schedule lại (tránh spam Q).
        if weapon in self._held_ok and self._held_paint_ok(weapon, is_knife=is_knife, team=team):
            self._held_phase = "done"
            self._held_weapon = weapon
            self._held_is_knife = is_knife
            self._held_done_at = time.time()
            self._held_team = team
            return
        self._held_phase = "wait"
        self._held_weapon = weapon
        self._held_is_knife = is_knife
        self._held_ready_at = time.time() + _HELD_DELAY_SEC
        self._held_update_left = 0
        self._held_last_step = 0.0
        self._held_done_at = 0.0
        self._held_team = team
        kind = "dao" if is_knife else "súng"
        app_log.info(f"Nerv {kind}: schedule memory 0x{weapon:X}")

    def _hud_safe_for_rebuild(self, pawn: int, weapon: int, hud: int) -> bool:
        """HUD = viewmodel súng — không phải pawn/weapon world / float sentinel."""
        if not hud or hud < 0x10000:
            return False
        if hud in _HUD_SENTINELS:
            return False
        if pawn and hud == pawn:
            return False
        if weapon and hud == weapon:
            return False
        if not self.mem.is_readable(hud, 16):
            return False
        try:
            node = self.mem.read_ptr(hud + self.off.m_pGameSceneNode)
            if not node or node < 0x10000 or node in _HUD_SENTINELS:
                return False
            if not self.mem.is_readable(node, 8):
                return False
            owner = hud_owner_entity(self.mem, self.off, hud)
            if owner and owner != weapon and (not pawn or owner != pawn):
                return False
            return True
        except Exception:  # noqa: BLE001
            return False

    def _resolve_hud_weapon(self, pawn: int, weapon: int) -> int:
        """Viewmodel súng: attachment → arms graph (nhanh). Entity-scan chỉ cooldown.

        Log 190612: mỗi lần miss → quét 4000 entity = loop_ms 2–3s → skin chậm vài giây.
        """
        if not weapon:
            return 0
        now = time.time()
        cached = self._hud_cache.get(weapon)
        if cached is not None:
            at, hud = cached
            if (now - at) < _HUD_CACHE_TTL_SEC and hud and self._hud_safe_for_rebuild(
                pawn, weapon, hud,
            ):
                return hud
        miss_at = self._hud_cache_miss_at.get(weapon, 0.0)
        if miss_at and (now - miss_at) < _HUD_MISS_COOLDOWN_SEC:
            return 0
        try:
            hud = find_view_model_weapon(self.mem, self.off, pawn, weapon)
            if hud and self._hud_safe_for_rebuild(pawn, weapon, hud):
                self._hud_cache[weapon] = (now, hud)
                self._hud_cache_miss_at.pop(weapon, None)
                return hud
        except Exception:  # noqa: BLE001
            pass
        # Fallback scan chỉ khi attachment+arms đều miss — cooldown toàn cục trong entities.
        try:
            hud = find_viewmodel_entity(self.mem, self.off, weapon)
            if hud and self._hud_safe_for_rebuild(pawn, weapon, hud):
                self._hud_cache[weapon] = (now, hud)
                self._hud_cache_miss_at.pop(weapon, None)
                return hud
        except Exception:  # noqa: BLE001
            pass
        self._hud_cache_miss_at[weapon] = now
        return 0

    def _held_ipc_ready(self, pawn: int, weapon: int) -> bool:
        """Chỉ cho IPC cosmetic khi active weapon và viewmodel đã ổn định."""
        if not pawn or not weapon or not self._life_loaded:
            return False
        if (
            not self._life_started_at
            or (time.time() - self._life_started_at) < self._ipc_after_spawn_sec()
        ):
            return False
        if not _pawn_alive(self.mem, self.off, pawn):
            return False
        try:
            if get_active_weapon(self.mem, self.off, pawn) != weapon:
                return False
            # Readiness gate phải dùng resolver strict gắn với pawn. Resolver fallback
            # quét entity có thể gặp viewmodel cũ còn readable lúc vừa chọn phe.
            hud = find_view_model_weapon(self.mem, self.off, pawn, weapon)
        except Exception:  # noqa: BLE001
            return False
        return bool(hud and self._hud_safe_for_rebuild(pawn, weapon, hud))

    def _resolve_knife_active(
        self, pawn: int, weapons: list[int], active_weapon: int,
    ) -> int:
        """Tìm entity dao đang cầm — fallback khi active_weapon miss."""
        for w in (active_weapon, self._last_seen_active):
            if not w:
                continue
            d = self._read_def(w)
            if d and _is_holdable_gun(d, self.knife_defs) and not _is_knife_def(d, self.knife_defs):
                return 0
        candidates: list[int] = []
        for w in (active_weapon, self._last_seen_active):
            if w:
                candidates.append(w)
        try:
            aw = get_active_weapon_ipc(self.mem, self.off)
            if aw:
                candidates.append(aw)
        except Exception:  # noqa: BLE001
            pass
        for w in (
            self._knife_dll_pending,
            self._knife_finish_pending,
            self._last_knife_weapon,
            self._knife_pending,
        ):
            if w:
                candidates.append(w)
        for w in weapons:
            if _is_knife_def(self._read_def(w), self.knife_defs):
                candidates.append(w)
        seen: set[int] = set()
        for w in candidates:
            if not w or w in seen:
                continue
            seen.add(w)
            d = self._read_def(w)
            if _is_knife_def(d, self.knife_defs):
                return w
        return 0

    def _write_mesh_safe(self, pawn: int, weapon: int, mask: int, *, touch_hud: bool) -> None:
        """Ghi mesh mask — sau chết chỉ ghi lên weapon, không đụng HUD (stale → crash)."""
        if not _weapon_entity_valid(self.mem, self.off, weapon):
            return
        try:
            set_mesh_group_mask(self.mem, weapon, mask)
        except Exception:  # noqa: BLE001
            return
        if not touch_hud:
            return
        # Chỉ HUD súng thật — không arms (kéo giãn găng).
        hud = self._resolve_hud_weapon(pawn, weapon)
        if hud:
            try:
                set_mesh_group_mask(self.mem, hud, mask)
            except Exception:  # noqa: BLE001
                pass

    def _abort_leave_transition_ops(self, *, why: str = "") -> None:
        """Hủy Body/dao đang nhắm entity trận cũ — không cancel IPC mid-FSN.

        Log 140034: leave_candidate rồi pawn đổi, Body mode3 pawn cũ + knife
        SetModel entity chuyển tiếp → AV. Soft quiet thôi, không reserved0/freeze.
        """
        now = time.time()
        had = bool(
            self._glove_body_pending
            or self._glove_body_confirm_pawn
            or self._glove_post_load_pending
            or self._knife_dll_pending
            or self._knife_finish_pending
            or self._knife_pending
            or self._pending_render_weapon
        )
        self._glove_body_pending = False
        self._glove_body_ready_at = 0.0
        self._glove_body_confirm_pawn = 0
        self._glove_body_confirm_tries = 0
        self._glove_post_load_pending = False
        self._knife_dll_pending = 0
        self._knife_finish_pending = 0
        self._knife_pending = 0
        self._knife_busy = False
        self._busy = False
        self._pending_render_weapon = 0
        self._pending_render_def = 0
        until = now + 0.40
        self._dll_quiet_until = max(self._dll_quiet_until, until)
        self._cosmetic_block_until = max(self._cosmetic_block_until, until)
        if had and (now - self._leave_abort_at) >= 0.20:
            self._leave_abort_at = now
            try:
                event_trace.emit(
                    "PHASE", "leave_abort_ops",
                    why=why or "leave", mirror=True,
                )
            except Exception:  # noqa: BLE001
                pass

    def _leave_same_pawn(self, pawn: int = 0) -> bool:
        """True = pawn hiện tại vẫn là pawn lúc leave_candidate (team flicker)."""
        start = int(self._leave_candidate_pawn or 0)
        cur = int(pawn or getattr(self, "_tick_pawn", 0) or 0)
        if not start or not cur:
            return False
        return start == cur

    def _try_cancel_leave_candidate(
        self,
        pawn: int = 0,
        *,
        team: int = 0,
        weapons: list | None = None,
        active_weapon: int = 0,
    ) -> bool:
        """Hủy leave chỉ khi cùng pawn + team match lại (flicker). Rematch = giữ leave."""
        if self._leave_candidate_at <= 0:
            return False
        if not self._leave_same_pawn(pawn):
            return False
        if int(team or 0) not in _MATCH_TEAMS:
            return False
        # weapons/active optional — cùng pawn + team match là đủ (flicker hub).
        _ = weapons, active_weapon
        self._leave_candidate_at = 0.0
        self._leave_candidate_pawn = 0
        return True

    def _request_leave_match(self, *, why: str = "", pawn: int = 0) -> bool:
        """Debounce leave. True = đã ngoài trận / vừa leave xong.

        Leave ngay khi team flicker 1 tick + clear sticky IPC = crash CS2 (unload).
        """
        if not self._in_match:
            self._leave_candidate_at = 0.0
            self._leave_candidate_pawn = 0
            return True
        now = time.time()
        cur = int(pawn or getattr(self, "_tick_pawn", 0) or 0)
        if self._leave_candidate_at <= 0.0:
            self._leave_candidate_at = now
            self._leave_candidate_pawn = cur
            self._abort_leave_transition_ops(why=why or "leave_candidate")
            try:
                event_trace.emit(
                    "PHASE", "leave_candidate",
                    why=why or "team0", pawn=cur,
                )
            except Exception:  # noqa: BLE001
                pass
            return False
        # Pawn đổi trong debounce = disconnect/rematch — abort ops, giữ leave.
        start = int(self._leave_candidate_pawn or 0)
        if start and cur and cur != start:
            self._abort_leave_transition_ops(why="leave_pawn_change")
        if (now - self._leave_candidate_at) < _LEAVE_DEBOUNCE_SEC:
            return False
        self._on_leave_match()
        return True

    def _on_leave_match(self) -> None:
        if not self._in_match:
            return
        try:
            if getattr(self, "_loadout", None):
                self._loadout.on_match_exit(why="leave_match")
            if getattr(self, "_preload", None):
                self._preload.on_match_exit(why="leave_match")
        except Exception:  # noqa: BLE001
            pass
        # Hub: giữ SOC nếu đã inject — đừng invalidate+reinject (giật ~1s/item).
        inv = getattr(self, "_inv_loadout", None)
        keep_soc = False
        try:
            keep_soc = bool(inv and inv.ready())
        except Exception:  # noqa: BLE001
            keep_soc = False
        if inv and not keep_soc and hasattr(inv, "invalidate_after_match"):
            try:
                inv.invalidate_after_match()
            except Exception:  # noqa: BLE001
                pass
            self._inventory_ui_injected = False
            self._hub_phase = "prepare"
            self._hub_prepare_since = time.time()
        else:
            self._hub_phase = "idle"
            if keep_soc:
                self._inventory_ui_injected = True
        self._in_match = False
        self._inv_quiet_until = time.time() + 3.5
        try:
            from entities import invalidate_local_player_cache
            invalidate_local_player_cache()
        except Exception:  # noqa: BLE001
            pass
        self._leave_candidate_at = 0.0
        self._leave_candidate_pawn = 0
        # Bust same-tick team cache — stale team=0 blocks into_match forever
        # (hub gate reads live team=2/3, then team block trusts cached 0 and returns).
        self._tick_team_cache = -999
        self._awaiting_respawn = False
        self._life_loaded = False
        self._life_settled_at = 0.0
        self._spawn_reequip_armed = False
        self._kg_gloves_ready = False
        self._kg_gloves_ready_at = 0.0
        self._force_glove_body_once = False
        self._glove_body_ok = False
        self._glove_body_sends = 0
        self._knife_after_body_until = 0.0
        self._team_knife_gate_until = 0.0
        self._team_change_quiet_until = 0.0
        self._team_quiet_paint_at = 0.0
        self._respawn_after_death = False
        self._death_handled = False
        self._death_streak = 0
        # Soft leave: CHỈ clear state Python — KHÔNG reserved0 / clear_soc_sticky /
        # freeze toggle. Ghi IPC lúc disconnect/unload = crash CS2.
        # Native sticky được disarm sau khi into_match + IPC idle (xem bên dưới).
        self._soc_pub_sig = None
        self._soc_pub_at = 0.0
        self._busy = False
        self._knife_busy = False
        # Rematch lag: HOT/quiet residue giữ poll dày sang trận 2 — reset hết.
        self._ipc_busy_since = 0.0
        self._hold_confirm_weapon = 0
        self._hold_confirm_def = 0
        self._hold_confirm_at = 0.0
        self._hold_trigger_at = 0.0
        self._hold_triggered_weapon = 0
        self._life_alive_at = 0.0
        self._life_epoch = 0
        self._quiet_ipc_at = 0.0
        self._quiet_wep_sync_at = 0.0
        self._quiet_team_at = 0.0
        self._quiet_bag_at = 0.0
        self._quiet_sticky_at = 0.0
        self._quiet_health_at = 0.0
        self._quiet_clear_sticky_at = 0.0
        self._applied.clear()
        self._skipped_foreign.clear()
        self._pending_pickup.clear()
        self._def_cache.clear()
        self._hud_cache.clear()
        self._hud_cache_miss_at.clear()
        self._knife_hud_ptr.clear()
        self._gun_hud_ptr.clear()
        self._knife_setmodel_queued = 0
        self._knife_hud_at = 0.0
        self._spawn_grace_at = None
        self._last_active_weapon = 0
        self._last_active_def = 0
        self._pending_render_def = 0
        self._pending_render_weapon = 0
        self._spawn_render_at = 0.0
        self._life_did_regen = False
        self._rendered_defs.clear()
        self._gun_attr_done_defs.clear()
        self._rendered_weapons.clear()
        self._visual_done_weapons.clear()
        self._dll_skip_weapons.clear()
        self._inv_visual_done.clear()
        self._inv_skin_queued.clear()
        self._soft_render_weapons.clear()
        self._render_inflight_weapon = 0
        self._render_inflight_def = 0
        self._render_inflight_at = 0.0
        self._render_inflight_hud = 0
        self._entity_by_def.clear()
        self._inv_render_queue.clear()
        self._pending_render_retries = 0
        self._expected_paint.clear()
        self._life_started_at = 0.0
        self._pickup_block_until = 0.0
        self._gun_dll_block_until = 0.0
        self._gun_dll_memory_only = False
        self._death_locked = False
        self._last_stable_active = 0
        self._last_seen_active = 0
        self._switch_candidate = 0
        self._switch_candidate_at = 0.0
        self._gun_render_at.clear()
        self._death_at = 0.0
        self._held_ok.clear()
        self.attr_cache.clear()
        self._reset_held_state()
        self._reset_glove_state()
        self._glove_bootstrapped = False
        self._glove_bootstrap_started_at = 0.0
        self._glove_body_pending = False
        self._glove_body_ready_at = 0.0
        self._glove_done_at = 0.0
        self._glove_pawn = 0
        self._glove_attr_cache.clear()
        self._last_glove_body_at = 0.0
        self._glove_body_ok_pawn = 0
        self._knife_applied.clear()
        self._knife_dll_done = False
        self._knife_dll_done_weapons.clear()
        self._knife_skin_done_defs.clear()
        self._knife_dll_pending = 0
        self._knife_finish_pending = 0
        self._knife_mode2_sent = False
        self._knife_setmodel_at = 0.0
        self._knife_setmodel_weapon = 0
        self._knife_model_done_def = 0
        self._last_knife_weapon = 0
        self._knife_setmodel_done.clear()
        self._knife_pending = 0
        self._knife_fail_until = 0.0
        self._glove_post_load_pending = False
        self._glove_post_load_at = 0.0
        self._glove_wait_weapons_since = 0.0
        self._glove_body_quiet_until = 0.0
        self.m_last_team = 0
        self._team_intro = False
        until = time.time() + _LEAVE_MATCH_QUIET_SEC
        self._dll_quiet_until = until
        self._regen_blocked_until = until
        self._render_fail_until = until
        self._gun_dll_block_until = until
        # Drop AdaptiveLoop HOT residue so rematch không kẹt poll 16ms.
        try:
            from smooth_perf import get_controller
            get_controller().reset_hot()
        except Exception:  # noqa: BLE001
            pass
        self._crumb("leave_match", also_log=True)
        app_log.info(
            f"Nerv: rời trận — HUB "
            f"{'IDLE (giữ SOC)' if self._hub_phase == 'idle' else 'PREPARE (inject)'} "
            f"[soft, no IPC]",
        )
        event_trace.mark("leave_match")
        event_trace.emit("PHASE", "leave_match", since_mark="match")

    def _read_def(self, weapon: int) -> int:
        if not weapon:
            return 0
        now = time.time()
        hit = self._def_cache.get(weapon)
        if hit is not None and (now - hit[0]) < _DEF_CACHE_TTL_SEC:
            return hit[1]
        d = read_weapon_def(self.mem, self.off, weapon, max_def=526)
        d = d if is_valid_weapon_def(d) else 0
        if d:
            self._def_cache[weapon] = (now, d)
        else:
            # Không cache 0 — entity đang spawn có thể valid ngay tick sau.
            self._def_cache.pop(weapon, None)
        return d

    def _bust_def_cache(self, weapon: int) -> None:
        """Gọi ngay sau khi tool tự ghi item_definition_index (dao swap)."""
        if weapon:
            self._def_cache.pop(weapon, None)

    def _weapon_scan(self, weapons: list[int], team: int = 0) -> str:
        parts: list[str] = []
        for w in weapons:
            d = self._read_def(w)
            if self._gun_info(d, team):
                tag = "loadout"
            elif _is_knife_def(d, self.knife_defs):
                tag = "dao"
            elif not _is_holdable_gun(d, self.knife_defs):
                tag = "khác"
            else:
                tag = "?"
            parts.append(f"def={d}({tag})")
        return "[" + ", ".join(parts) + "]"

    def _knife_info(self, team: int = 0) -> ApplyInfo | None:
        return self.cfg.knife_for_team(team or self.m_last_team)

    def _glove_info(self, team: int = 0) -> ApplyInfo | None:
        return self.cfg.glove_for_team(team or self.m_last_team)

    def _knife_model_for(self, info: ApplyInfo | None) -> str:
        if not info:
            return self.knife_model_path
        def_i = info.target_def_index
        cached = self._knife_model_by_def.get(def_i)
        if cached:
            return cached
        try:
            from weapon_catalog import build_catalog
            asset = build_catalog().get(def_i)
            if asset and asset.model_player:
                path = asset.model_player.replace("\\", "/")
                self._knife_model_by_def[def_i] = path
                return path
        except Exception:  # noqa: BLE001
            pass
        return self.knife_model_path

    def _gun_info(self, def_index: int, team: int) -> ApplyInfo | None:
        if not self._guns_enabled():
            return None
        fn = getattr(self.cfg, "gun_for_team", None)
        if callable(fn):
            return fn(def_index, team)
        if team == 3 and def_index in self.cfg.gun_map_ct:
            return self.cfg.gun_map_ct[def_index]
        if team == 2 and def_index in self.cfg.gun_map_t:
            return self.cfg.gun_map_t[def_index]
        return self.cfg.gun_map.get(def_index)

    def _guns_enabled(self) -> bool:
        """False = chỉ dao/găng — bỏ hoàn toàn pipeline súng."""
        fn = getattr(self.cfg, "guns_active", None)
        if callable(fn):
            return bool(fn())
        if not bool(getattr(self.cfg, "enable_guns", True)):
            return False
        return bool(
            getattr(self.cfg, "gun_map", None)
            or getattr(self.cfg, "gun_map_ct", None)
            or getattr(self.cfg, "gun_map_t", None)
        )

    def _knife_glove_only(self) -> bool:
        return not self._guns_enabled()

    def _kg_mark_gloves_ready(self, *, why: str = "", body_just_sent: bool = False) -> None:
        """Găng xong — mở dao. Chỉ gate ngắn nếu vừa gửi mode3 Body."""
        self._kg_gloves_ready = True
        self._kg_gloves_ready_at = time.time()
        self._team_knife_gate_until = 0.0
        self._glove_body_quiet_until = 0.0
        # Body vừa bay: chờ IPC/FSN ngắn trước SetModel (tránh crash rút dao).
        # Attr/pulse only (DM cùng pawn): 0 delay.
        if body_just_sent:
            # Đổi phe: set 0 frame này, set 1 frame sau. Dao phải chờ hết
            # cửa đó, nếu không SetModel đè lên lúc game đang đọc lại găng.
            delay = 0.45 if self._glove_team_fresh else _KG_KNIFE_AFTER_BODY_SEC
            self._knife_after_body_until = time.time() + delay
        else:
            self._knife_after_body_until = 0.0
        if why:
            event_trace.emit(
                "GLOVE", "kg_ready", why=why, body_sent=int(body_just_sent),
            )
            # Không app_log mỗi ready — I/O spike cảm giác lag khi vào trận.

    def _kg_complete_gloves_first(self, pawn: int, steam_id: int) -> bool:
        """Chỉ dao+găng: Attr(+Body 1×/pawn) xong TRƯỚC mọi SetModel dao.

        DM cùng pawn: KHÔNG SetBodyGroup mỗi respawn (crash 170931 khi rút dao).
        """
        if not self._knife_glove_only():
            return True
        if self._kg_gloves_ready:
            return True
        if not self.cfg.enable_gloves or not self.cfg.any_glove():
            self._kg_mark_gloves_ready(why="gloves_off")
            return True
        if not pawn or not _pawn_alive(self.mem, self.off, pawn):
            return False
        # Lane găng: không kéo timer về 0 và không mở dao lúc vừa enqueue.
        # Log 210326: body + kg_ready cùng ms, rồi 52 lần SetModel, 0 lần UpdateSkin.
        already_body = self._glove_body_done_on_pawn(pawn)
        if (
            already_body
            and self._glove_init_done
            and not self._glove_team_fresh
            and not self._glove_body_pending
            and not self._glove_body_confirm_pawn
        ):
            self._kg_mark_gloves_ready(why="already_on_pawn")
            return True
        if (
            not self._glove_post_load_pending
            and not self._glove_body_pending
            and not self._glove_body_fsn_ok
        ):
            self._force_glove_body_once = not already_body
            if not already_body:
                self._glove_team_fresh = True
                self._glove_body_ok = False
                self._glove_body_sends = 0
                self._glove_body_fsn_ok = False
            self._schedule_glove_post_load(require_knife=False)
            if self._glove_team_fresh:
                self._glove_post_load_at = max(
                    float(self._glove_post_load_at or 0.0),
                    time.time() + 0.35,
                )
        try:
            self._tick_glove_post_load(pawn, steam_id)
        except Exception:  # noqa: BLE001
            pass
        if (
            self._glove_body_pending
            and time.time() >= float(self._glove_body_ready_at or 0.0)
        ):
            try:
                self._flush_glove_body(pawn)
            except Exception:  # noqa: BLE001
                pass
        if (
            self._glove_body_fsn_ok
            and not self._glove_team_fresh
            and not self._glove_body_pending
            and not self._glove_body_confirm_pawn
        ):
            self._kg_mark_gloves_ready(why="body_fsn", body_just_sent=False)
            return True
        # Body fail vài lần: vẫn mở dao. Không để găng kẹt chặn cả dao.
        if (
            int(self._glove_body_confirm_tries or 0) >= 3
            and not self._glove_body_pending
            and not self._glove_body_confirm_pawn
        ):
            self._kg_mark_gloves_ready(why="body_gave_up", body_just_sent=False)
            return True
        return False

    def _glove_quiet_after_knife_sec(self) -> float:
        return (
            _KG_GLOVE_QUIET_AFTER_KNIFE_SEC
            if self._knife_glove_only()
            else _GLOVE_BODY_QUIET_AFTER_KNIFE_SEC
        )

    def _knife_gated_now(self) -> bool:
        """True = dao đang bị gate đổi phe nên KHÔNG thể SetModel lúc này.

        Nhường IPC cho dao trong lúc dao không chạy được = găng trễ vô cớ
        (log 152535: đổi phe → dao +0.8s nhưng găng +3.7s).
        """
        if self._knife_glove_only():
            return False
        now = time.time()
        return bool(
            now < self._team_change_quiet_until
            or now < self._team_knife_gate_until
        )

    def _glove_body_quiet_deadline(self) -> float:
        """Mốc hết quiet của Body — neo vào lần SetModel dao THẬT.

        Crash 183830 là "Body ngay sau mode7", nên cooldown phải tính từ
        _last_knife_apply. Neo vào thời điểm queue khiến găng chờ đủ 2.5s dù
        dao chưa hề SetModel (đổi phe: dao còn bị team quiet khoá).
        """
        now = time.time()
        floor = now + _KG_KNIFE_AFTER_BODY_SEC
        if not self._last_knife_apply:
            return floor
        return max(self._last_knife_apply + self._glove_quiet_after_knife_sec(), floor)

    def _glove_body_after_respawn_sec(self) -> float:
        return (
            _KG_GLOVE_BODY_AFTER_RESPAWN_SEC
            if self._knife_glove_only()
            else _GLOVE_BODY_AFTER_RESPAWN_SEC
        )

    def _held_trigger_sec(self) -> float:
        return _KG_HELD_TRIGGER_SEC if self._knife_glove_only() else _HELD_TRIGGER_SEC

    def _purge_gun_pipeline(self, *, why: str = "") -> None:
        """Xóa mọi state/queue súng — gọi khi chỉ dao+găng hoặc tắt Áp súng."""
        had = bool(
            self._pending_render_weapon
            or self._render_inflight_weapon
            or self._inv_render_queue
            or self._inv_skin_queued
            or self._soft_render_weapons
        )
        self._clear_gun_render_pending()
        self._pending_render_weapon = 0
        self._pending_render_def = 0
        self._abandon_render_inflight(why=f"purge:{why or 'guns_off'}")
        self._render_inflight_def = 0
        self._inv_render_queue.clear()
        self._inv_skin_queued.clear()
        self._soft_render_weapons.clear()
        # Đừng clear sticky khi dao đang SetModel/UpdateSkin.
        if not (
            self._knife_dll_pending
            or self._knife_finish_pending
            or self._knife_setmodel_inflight()
        ):
            try:
                self._clear_dll_sticky()
            except Exception:  # noqa: BLE001
                pass
        if why and had:
            event_trace.emit_throttled(
                f"gun_purge:{why}", "GUN", "purged", every_sec=2.0, why=why,
            )

    def _soc_item_id(self, def_index: int, team: int = 0) -> int:
        """Andromeda: bind live weapon to SOCache item injected at hub."""
        inv = getattr(self, "_inv_loadout", None)
        if not inv:
            return 0
        try:
            return int(inv.soc_item_id(def_index, team) or 0)
        except Exception:  # noqa: BLE001
            return 0

    def _inv_ready(self) -> bool:
        """Hub đã Equip SOCache — in-match chỉ bind tay cầm, CS2 tự load material.

        Không còn sơn từng khẩu trong túi / chờ spawn 1.5s. Đổi súng = bind
        ItemID + một UpdateSkin, giống inventory thật.
        """
        inv = getattr(self, "_inv_loadout", None)
        if not inv:
            return False
        try:
            return bool(inv.ready())
        except Exception:  # noqa: BLE001
            return False

    def _ipc_after_spawn_sec(self) -> float:
        """Andromeda: apply ngay FSN. Inv chỉ cần 1–2 frame settle (050538/052107)."""
        if self._knife_glove_only():
            return 0.0  # không UpdateSkin súng — khỏi chờ spawn settle
        return _IPC_AFTER_SPAWN_INV_SEC if self._inv_ready() else _IPC_AFTER_SPAWN_SEC

    def _scene_node_ready(self, ent: int) -> bool:
        """True khi CGameSceneNode còn vtable — gate SetModel, không chờ 250ms."""
        if not ent or ent < 0x10000:
            return False
        try:
            node = self.mem.read_ptr(ent + int(self.off.m_pGameSceneNode))
            if not node or node < 0x10000:
                return False
            vt = self.mem.read_ptr(node)
            return bool(vt and vt >= 0x10000)
        except Exception:  # noqa: BLE001
            return False

    def _knife_vm_settle_sec(self, weapon: int = 0) -> float:
        """0ms khi scene node sẵn; 1 frame nếu chưa (UC: delay tới pointer tồn tại)."""
        if weapon and self._scene_node_ready(weapon):
            return 0.0
        if self._knife_glove_only():
            return _KG_KNIFE_VM_SETTLE_SEC
        if self._inv_ready():
            return _KNIFE_VM_SETTLE_INV_SEC
        return min(0.016, float(_KNIFE_VM_SETTLE_SEC or 0.016))

    def _job_for_gun(self, weapon: int, team: int = 0) -> _ApplyJob | None:
        """Chỉ súng trong gun_map — không bao gồm dao."""
        if weapon < 0x10000 or not self.mem.is_readable(weapon + self.off.item_definition_index, 8):
            return None
        try:
            def_index = self._read_def(weapon)
            if _is_knife_def(def_index, self.knife_defs):
                return None
            if def_index <= 0 or def_index > _MAX_DEF_INDEX:
                return None
            info = self._gun_info(def_index, team)
            if not info:
                return None
            try:
                orig_high = self.mem.read_i32(weapon + self.off.item_id_high)
            except Exception:  # noqa: BLE001
                orig_high = 0
        except Exception:  # noqa: BLE001
            return None
        return _ApplyJob(weapon, orig_high, info, False)

    def _knife_job(self, weapon: int, team: int = 0) -> _ApplyJob | None:
        info = self._knife_info(team)
        if not self.cfg.enable_knife or not info:
            return None
        if weapon < 0x10000 or not self.mem.is_readable(weapon + self.off.item_definition_index, 8):
            return None
        try:
            def_index = self._read_def(weapon)
            if not _is_knife_def(def_index, self.knife_defs):
                return None
            orig_high = self.mem.read_i32(weapon + self.off.item_id_high)
        except Exception:  # noqa: BLE001
            return None
        return _ApplyJob(weapon, orig_high, info, True)

    def _loadout_weapon_seen(self, weapons: list[int], team: int) -> bool:
        for w in weapons:
            if self._gun_info(self._read_def(w), team):
                return True
        return False

    def _has_pending_gun_skins(self, weapons: list[int], team: int) -> bool:
        if not self._guns_enabled():
            return False
        # B9: gồm gun_map_ct / gun_map_t — không chỉ shared gun_map.
        has_loadout = bool(
            (getattr(self.cfg, "gun_map", None) or {})
            or (getattr(self.cfg, "gun_map_ct", None) or {})
            or (getattr(self.cfg, "gun_map_t", None) or {})
        )
        if not has_loadout:
            return False
        if not self._loadout_weapon_seen(weapons, team):
            return True
        for w in weapons:
            if w in self._applied:
                continue
            def_index = self._read_def(w)
            if not _is_holdable_gun(def_index, self.knife_defs):
                continue
            if self._gun_info(def_index, team):
                return True
        return False

    def _collect_gun_jobs(self, weapons: list[int], steam_id: int, team: int) -> list[_ApplyJob]:
        jobs: list[_ApplyJob] = []
        for w in weapons:
            if w in self._applied or w in self._skipped_foreign:
                continue
            def_index = self._read_def(w)
            if not _is_holdable_gun(def_index, self.knife_defs):
                continue
            if not weapon_owned_by_local(
                self.mem, self.off, w, steam_id, from_inventory=True,
            ):
                self._skipped_foreign.add(w)
                app_log.info(f"Nerv bỏ qua súng lạ def={def_index}")
                continue
            job = self._job_for_gun(w, team)
            if job:
                jobs.append(job)
        return jobs

    def _apply_inventory_guns_memory(
        self, pawn: int, weapons: list[int], steam_id: int, team: int, *, label: str = "inv",
    ) -> int:
        """Legacy: SOC-bind memory cho cả túi. Inventory native không dùng.

        Skin đã nằm trong SOCache từ hub. Túi mặc định tới khi rút — lúc đó
        `_on_hold_trigger` bind ItemID và CS2 load material như inventory thật.
        """
        if self._inv_ready():
            return 0
        if not self._guns_enabled():
            return 0
        if not _pawn_alive(self.mem, self.off, pawn):
            return 0
        applied = 0
        inv_ready = self._inv_ready()
        # 1 dòng log / lượt quét thay vì 1 dòng / khẩu — I/O giữa spawn gây
        # stutter khi bag đầy (audit P16).
        done_defs: list[int] = []
        for w in weapons:
            if w in self._applied:
                continue
            job = self._job_for_gun(w, team)
            if not job:
                continue
            def_i = self._read_def(w)
            if not def_i or not _is_holdable_gun(def_i, self.knife_defs):
                continue
            if not weapon_owned_by_local(
                self.mem, self.off, w, steam_id, from_inventory=True,
            ):
                self._skipped_foreign.add(w)
                continue
            try:
                # Inventory path: never GameAlloc on bag sweep.
                self._write_gun_memory(pawn, job, steam_id, inject_attrs=False)
                self._applied.add(w)
                self._held_ok.add(w)
                self._expected_paint[w] = job.info.paint_kit
                applied += 1
                done_defs.append(int(def_i))
                event_trace.emit_throttled(
                    f"inv_mem:{label}",
                    "GUN", "memory_paint",
                    every_sec=1.0,
                    def_i=def_i, paint=job.info.paint_kit, weapon=w,
                )
            except Exception as exc:  # noqa: BLE001
                app_log.warn(f"Nerv {label} lỗi 0x{w:X}: {exc}")
        if done_defs:
            tag = "inv-soc" if inv_ready else label
            app_log.info(
                f"Nerv {tag}: {len(done_defs)} súng memory (def={done_defs[:12]})",
            )
        return applied

    def _tick_inventory_guns(
        self, pawn: int, weapons: list[int], steam_id: int, active_weapon: int, team: int,
    ) -> bool:
        """Jul 8: apply nền 1 súng/tick cho slot phụ (không block held/render).

        Inventory native: bỏ — skin túi load khi rút, không sơn trước từng tick.
        """
        if self._inv_ready():
            return False
        if not self._guns_enabled():
            return False
        if not self._life_loaded or self._awaiting_respawn or self._busy:
            return False
        if not _pawn_alive(self.mem, self.off, pawn):
            return False
        now = time.time()
        if now - self._last_inv_apply < _INV_APPLY_GAP_SEC:
            return False
        for w in weapons:
            if w == active_weapon or w in self._applied:
                continue
            if not _weapon_entity_valid(self.mem, self.off, w):
                continue
            job = self._job_for_gun(w, team)
            if not job:
                continue
            if not weapon_owned_by_local(
                self.mem, self.off, w, steam_id, from_inventory=True,
            ):
                self._skipped_foreign.add(w)
                app_log.debug(f"Nerv inv bỏ súng lạ def={self._read_def(w)} 0x{w:X}")
                continue
            try:
                # Inv tick: cũng memory-only — Attr chỉ khi cầm + flush render.
                self._write_gun_memory(pawn, job, steam_id, inject_attrs=False)
                self._applied.add(w)
                self._held_ok.add(w)
                self._expected_paint[w] = job.info.paint_kit
                self._last_inv_apply = now
                d = self._read_def(w)
                app_log.info(
                    f"Nerv inv: def={d} "
                    f"paint={job.info.paint_kit} 0x{w:X}",
                )
                return True
            except Exception as exc:  # noqa: BLE001
                app_log.warn(f"Nerv inv lỗi 0x{w:X}: {exc}")
                self._last_inv_apply = now
        return False

    def _weapon_needs_visual(self, weapon: int, def_i: int, paint_ok: bool) -> bool:
        if not paint_ok:
            return True
        pawn = int(getattr(self, "_tick_pawn", 0) or 0)
        if pawn:
            hud = self._resolve_hud_weapon(pawn, weapon)
            if hud and int(self._gun_hud_ptr.get(weapon, 0) or 0) != hud:
                return True
        # UpdateSkin/attrs thuộc entity pointer, không thuộc def. DM có thể respawn
        # quá nhanh để tick thấy HP=0 nhưng CS2 vẫn tạo USP/Glock ptr mới.
        return weapon not in self._visual_done_weapons

    def _note_active_entity(self, weapon: int, def_i: int) -> None:
        if not weapon or not def_i:
            return
        prev = self._entity_by_def.get(def_i, 0)
        if prev and prev != weapon:
            # Entity mới cùng def = pickup/respawn. Không chuyển DONE/Attr từ ptr cũ:
            # CUtlVector attrs và material state không dùng chung giữa hai entity.
            self._visual_done_weapons.discard(prev)
            self._rendered_weapons.discard(prev)
            self._held_ok.discard(prev)
            self._applied.discard(prev)
            self._gun_hud_ptr.pop(prev, None)
            self._gun_render_at.pop(prev, None)
            self._rendered_defs.discard(def_i)
            self._gun_attr_done_defs.discard(def_i)
            try:
                old_vec = prev + self.off.weapon_attribute_vector
                new_vec = weapon + self.off.weapon_attribute_vector
                self.attr_cache.pop(old_vec, None)
                self.attr_cache.pop(new_vec, None)
            except Exception:  # noqa: BLE001
                pass
            # Nếu death transition bị polling bỏ lỡ, vẫn reapply găng sau khi
            # súng mới render xong. Gate active+HUD trong post-load ngăn mode4 crash.
            if self.cfg.enable_gloves and self.cfg.any_glove():
                self._glove_init_done = False
                self._schedule_glove_post_load(require_knife=False)
            app_log.info(
                f"Nerv entity mới: def={def_i} 0x{prev:X}→0x{weapon:X} "
                f"— queue lại súng/găng",
            )
        self._entity_by_def[def_i] = weapon

    def _invalidate_stale_knife_done(self, weapons: list[int]) -> None:
        """Entity dao đổi ptr — BỎ done cũ, queue SetModel lại (không map DONE theo def).

        Quan trọng: khi cầm súng, IPC/list thường THIẾU dao → KHÔNG coi là entity chết
        (trước đây xóa DONE rồi spam UpdateSkin 'skin nhanh' mỗi ~1s → FPS/crash).
        """
        live = {
            w for w in weapons
            if w and _is_knife_def(self._read_def(w), self.knife_defs)
        }
        # List tạm thiếu dao (hay gặp) — giữ DONE / pending, đừng re-arm.
        if not live:
            return
        stale = self._knife_dll_done_weapons - live
        if stale:
            self._knife_dll_done_weapons -= stale
            self._knife_setmodel_done -= stale
            for w in stale:
                if self._knife_finish_pending == w:
                    self._knife_finish_pending = 0
                    self._knife_mode2_sent = False
                if self._knife_dll_pending == w:
                    self._knife_dll_pending = 0
                if self._last_knife_weapon == w:
                    self._last_knife_weapon = 0
                    self._knife_model_done_def = 0
        # Ptr live mới chưa DONE → arm 1 lần (không clear model_done nếu cùng ptr đang finish).
        for w in live:
            if w in self._knife_dll_done_weapons:
                continue
            if (
                self._knife_dll_pending == w
                or self._knife_finish_pending == w
                or self._knife_pending == w
            ):
                continue
            # Life này đã SetModel THẬT trên ptr này + def đúng → memory-only.
            if w in self._knife_setmodel_done and self._knife_model_done_def > 0:
                ad = self._read_def(w)
                if ad == self._knife_model_done_def or w in self._knife_dll_done_weapons:
                    if w not in self._knife_dll_done_weapons:
                        self._knife_finish_pending = w
                    self._knife_dll_pending = 0
                    continue
            # Chỉ arm SetModel khi đang cầm dao đó — cầm súng thì nhớ pending, đợi Q.
            if self._knife_glove_only():
                aw = int(
                    getattr(self, "_tick_active", 0)
                    or self._last_seen_active
                    or 0
                )
                if aw != w:
                    self._knife_pending = w
                    continue
            self._knife_dll_pending = w
            self._knife_pending = w
            self._knife_dll_done = False

    def _kg_knife_done_this_life(self) -> bool:
        """True khi dao đã SetModel(+UpdateSkin) ít nhất 1 lần life này, hoặc tắt dao."""
        if not self.cfg.enable_knife or not self.cfg.any_knife():
            return True
        return bool(self._knife_dll_done_weapons)

    def _kg_knife_work_remaining(self) -> bool:
        """Còn việc SetModel/UpdateSkin dao life này — chưa được hard-cut."""
        return bool(self._knife_glove_only() and not self._kg_knife_done_this_life())

    def _mark_knife_skin_done(self, knife_w: int, target_def: int) -> None:
        """Đánh dấu DONE theo weapon ptr + target_def (chống spam SetModel khi entity churn)."""
        self._knife_dll_done_weapons.add(knife_w)
        self._knife_setmodel_done.add(knife_w)
        self._knife_dll_done = True
        self._knife_applied.add(knife_w)
        self._held_ok.add(knife_w)
        self._last_knife_weapon = knife_w
        self._knife_model_done_def = target_def
        if target_def > 0:
            self._knife_skin_done_defs.add(target_def)
        # Entity này xong pipeline → ARMED mới được chặn UpdateSkin lần sau (S15).
        self._preload_note_knife_updateskin(knife_w)
        self._last_knife_apply = time.time()
        self._knife_dll_pending = 0
        self._knife_finish_pending = 0
        self._knife_mode2_sent = False
        self._clear_dll_sticky()
        # KG: CHỈ hard-cut SAU khi dao DONE (không settle sớm khi cầm súng).
        if self._knife_glove_only() and self._kg_gloves_ready:
            self._force_kg_hard_idle(why="knife_skin_done")

    def _force_kg_hard_idle(self, *, why: str = "") -> None:
        """Chỉ dao+găng: cắt apply/IPC/sticky/sync tới respawn — SAU khi dao DONE."""
        if not self._knife_glove_only():
            return
        if self._life_settled_at > 0:
            return
        if not self._life_loaded or self._awaiting_respawn:
            return
        # Invariant: không bao giờ hard-cut khi dao chưa DONE life này.
        if self._kg_knife_work_remaining():
            event_trace.emit(
                "LIFE", "kg_hard_idle_blocked",
                why=why or "", done=0,
            )
            return
        # UpdateSkin/SetModel còn bay — đừng ClearSticky∩cmd (crash) + đừng idle sớm.
        if self._dll_ipc_busy() or self._knife_finish_pending:
            return
        now = time.time()
        self._life_settled_at = now
        self._clear_dll_sticky()
        self._quiet_bag_at = 0.0
        self._quiet_health_at = 0.0
        self._quiet_ipc_at = 0.0
        self._quiet_sticky_at = 0.0
        self._soc_pub_sig = None
        self._purge_gun_pipeline(why="kg_hard_idle")
        self._knife_dll_pending = 0
        self._knife_finish_pending = 0
        self._knife_mode2_sent = False
        self._glove_post_load_pending = False
        self._glove_body_pending = False
        self._pending_render_weapon = 0
        self._render_inflight_weapon = 0
        try:
            # IPC idle: clear SOC sticky + reserved0 → FSN deep-idle thật.
            if self.dll and getattr(self.dll, "_ipc", None):
                ipc = self.dll._ipc
                try:
                    ipc.shm.reserved0 = 1
                except Exception:  # noqa: BLE001
                    pass
                try:
                    ipc.clear_soc_sticky()
                except Exception:  # noqa: BLE001
                    pass
        except Exception:  # noqa: BLE001
            pass
        app_log.info(
            "Nerv life settled (dao+găng) — HARD CUT tới respawn"
            + (f" ({why})" if why else ""),
        )
        event_trace.emit("LIFE", "kg_hard_idle", why=why or "", knife_done=1)

    def _invalidate_stale_gun_done(self, weapons: list[int]) -> None:
        """Entity súng đổi ptr — cần UpdateSkin lại.

        List IPC tạm thiếu (cầm dao → weps=1) → KHÔNG xóa DONE
        (log 14:40: xóa DONE → spam re-render Glock/AWP mỗi Q → FPS/crash).
        """
        if not self._guns_enabled():
            return
        live = {w for w in weapons if w}
        if not live:
            return
        # Inventory partial: giữ DONE / applied / rendered.
        if len(live) < _GUN_DONE_MIN_WEPS and self._visual_done_weapons:
            return
        # Chỉ xóa ptr chắc chắn chết: không còn trong list VÀ không còn readable.
        for def_i, ptr in list(self._entity_by_def.items()):
            if ptr in live:
                continue
            if _weapon_entity_valid(self.mem, self.off, ptr):
                # Entity còn sống nhưng list thiếu — giữ DONE.
                continue
            self._rendered_weapons.discard(ptr)
            self._visual_done_weapons.discard(ptr)
            # Giữ _rendered_defs — entity mới cùng def không cần UpdateSkin lại.
            self._entity_by_def.pop(def_i, None)
            self._held_ok.discard(ptr)
            self._applied.discard(ptr)

    def _gun_already_visual_ok(self, weapon: int, team: int, *, pawn: int = 0) -> bool:
        """True = đã UpdateSkin xong / đang inflight — không queue lại.

        Andromeda: memory SOC mỗi frame; UpdateSkin chỉ 1 lần / weapon.
        Paint khớp ≠ visual done (log 045942: p=OK nhưng thiếu UpdateSkin = mất skin).
        """
        if not self._guns_enabled():
            return True
        if not weapon:
            return False
        if weapon in self._dll_skip_weapons:
            return True
        if weapon == self._render_inflight_weapon:
            return True
        if weapon in self._visual_done_weapons or weapon in self._inv_visual_done:
            pawn = int(pawn or getattr(self, "_tick_pawn", 0) or 0)
            if pawn:
                hud = self._resolve_hud_weapon(pawn, weapon)
                if hud and int(self._gun_hud_ptr.get(weapon, 0) or 0) != hud:
                    return False
            return True
        # Queued but not done yet — don't spam more queues.
        if weapon in self._inv_skin_queued or weapon in self._rendered_weapons:
            return True
        job = self._job_for_gun(weapon, team)
        want_paint = int(job.info.paint_kit) if job else 0
        # Vector rỗng + chưa từng apply = chưa xong. Đã DONE thì đừng đọc vector
        # mỗi tick (UpdateSkin storm → FPS, live 1811).
        if want_paint > 0 and not self._gun_attrs_ready(weapon, want_paint):
            try:
                if not self._attr_vec_filled(
                    weapon + self.off.weapon_attribute_vector,
                ):
                    return False
            except Exception:  # noqa: BLE001
                return False
        # Plan B ARMED: paint memory là đủ — NHƯNG chỉ khi def đó đã được warm
        # material thật ở phase VISUAL. Warm fail mà vẫn coi là done thì súng
        # giữ paint đúng trong memory và model vanilla suốt trận.
        for ctl in (getattr(self, "_preload", None), getattr(self, "_loadout", None)):
            if not ctl or not getattr(ctl, "armed", False):
                continue
            if not self._ctl_visual_warmed(ctl, weapon):
                continue
            job = self._job_for_gun(weapon, team)
            if job and self._paint_matches(weapon, job.info.paint_kit):
                return True
        if self._gun_dll_memory_only:
            job = self._job_for_gun(weapon, team)
            return bool(job and self._paint_matches(weapon, job.info.paint_kit))
        return False

    def _note_visual_confirmed(self, weapon: int, def_i: int, *, ok: bool) -> None:
        """Báo preload/loadout lệnh warm đã apply thật hay bị DLL bỏ."""
        for ctl in (getattr(self, "_preload", None), getattr(self, "_loadout", None)):
            fn = getattr(ctl, "note_visual_confirmed", None) if ctl else None
            if not callable(fn):
                continue
            try:
                fn(weapon, def_i, ok)
            except Exception:  # noqa: BLE001
                pass

    def _ctl_visual_warmed(self, ctl: Any, weapon: int) -> bool:
        """Preload/loadout đã warm material cho def của súng này chưa?"""
        fn = getattr(ctl, "visual_warmed_weapon", None)
        if not callable(fn):
            return True  # controller cũ — giữ hành vi trước
        try:
            return bool(fn(weapon, self._read_def(weapon)))
        except Exception:  # noqa: BLE001
            return True

    def _clear_gun_render_pending(self) -> None:
        self._pending_render_weapon = 0
        self._pending_render_def = 0
        self._pending_render_set_at = 0.0
        self._pending_render_retries = 0

    def _queue_gun_render(
        self, weapon: int, def_i: int, *, delay: float = 0.0, force: bool = False,
    ) -> None:
        if not self._guns_enabled():
            return
        if not weapon or not def_i:
            return
        # Không có skin súng trong loadout → đừng queue HUD/UpdateSkin (treo khi chỉ dao/găng).
        if not self._job_for_gun(weapon, getattr(self, "m_last_team", 0) or 0):
            return
        if self._preload_blocks_gun_dll(weapon=weapon, def_i=def_i):
            return
        # Đã DONE gần đây — không queue lại (FPS). HUD mới (sau chết/Q) thì cho 1 lần.
        last_r = self._gun_render_at.get(weapon, 0.0)
        pawn = int(getattr(self, "_tick_pawn", 0) or 0)
        hud_stale = False
        if pawn:
            hud = self._resolve_hud_weapon(pawn, weapon)
            hud_stale = bool(
                hud and int(self._gun_hud_ptr.get(weapon, 0) or 0) != hud
            )
        if (
            not force
            and not hud_stale
            and weapon in self._visual_done_weapons
            and (time.time() - last_r) < _GUN_RENDER_COOLDOWN_SEC
        ):
            return
        now = time.time()
        self._pending_render_weapon = weapon
        self._pending_render_def = def_i
        self._pending_render_set_at = now
        self._pending_render_retries = 0
        self._spawn_render_at = now + max(0.0, delay)

    def _stable_active_weapon(
        self, active_weapon: int, team: int, *, pawn: int = 0,
    ) -> int:
        """Chỉ coi đổi tay khi active ổn định — flicker Q không SetModel/force HOT."""
        now = time.time()
        if active_weapon != self._switch_candidate:
            self._switch_candidate = active_weapon
            self._switch_candidate_at = now
        stable = bool(
            active_weapon
            and (now - self._switch_candidate_at) >= _SWITCH_STABLE_SEC
        )
        if stable and active_weapon != self._last_stable_active:
            self._handle_weapon_switch(
                self._last_stable_active, active_weapon, team, pawn=pawn,
            )
            self._last_stable_active = active_weapon
        if self._last_stable_active:
            return self._last_stable_active
        return active_weapon if stable else 0

    def _handle_weapon_switch(
        self, prev: int, active: int, team: int, *, pawn: int = 0,
    ) -> None:
        if not active or prev == active:
            return
        # Đổi phe flux: đừng queue súng từ active stale (AWP phantom).
        if (
            time.time() < self._team_change_quiet_until
            and not _is_knife_def(self._read_def(active), self.knife_defs)
        ):
            return
        act_def = self._read_def(active)
        to_knife = bool(_is_knife_def(act_def, self.knife_defs))
        # KG rút dao: đừng reserved0 clear — đụng FSN lúc SetModel = crash.
        if not (self._knife_glove_only() and to_knife):
            self._clear_dll_sticky()
        prev_def = self._read_def(prev) if prev else 0
        self._hud_cache.pop(prev, None)
        self._hud_cache.pop(active, None)
        self._hud_cache_miss_at.pop(active, None)
        if to_knife:
            # UC: SetModel 1 lần / ptr / life (respawn/mua) — không mỗi Q.
            if self._knife_setmodel_inflight(active):
                return
            if active in self._knife_dll_done_weapons:
                self._hold_confirm_weapon = active
                self._hold_confirm_def = act_def
                self._hold_triggered_weapon = active
                self._knife_finish_pending = 0
                self._knife_dll_pending = 0
                # World DONE — HUD mới mỗi lần Q / sau chết.
                self._knife_hud_ptr.pop(active, None)
                if pawn:
                    job = self._knife_job(active, team)
                    if job:
                        self._refresh_knife_hud(pawn, job)
                return
            if active in self._knife_setmodel_done:
                # mode1 đã chạy ptr này — đừng discard / SetModel lại khi Q.
                self._hold_confirm_weapon = active
                self._hold_confirm_def = act_def
                self._hold_triggered_weapon = active
                if not self._knife_finish_pending:
                    self._knife_dll_pending = active
                return
            # Kill task cũ + memory paint; SetModel sau settle (scene node sẵn).
            self._preempt_gun_for_knife(active, reason="switch dao")
            self._hold_confirm_weapon = active
            self._hold_confirm_def = act_def
            self._hold_confirm_at = time.time()
            settle = self._knife_vm_settle_sec(active)
            # LUÔN settle — HUD sẵn + fire 0ms = SetModel mid-swap crash 182625.
            self._hold_trigger_at = time.time() + settle
            self._knife_dll_pending = active
            self._knife_finish_pending = 0
            self._knife_mode2_sent = False
            self._knife_model_done_def = 0
            self._inv_render_queue.discard(active)
            if pawn:
                steam = self._steam_id()
                if self._knife_needs_memory(active, team):
                    # apply_knife_immediate: kg-only = arm SetModel-first (không paint).
                    self._apply_knife_immediate(pawn, active, steam, team)
            app_log.info(
                f"Nerv switch dao: def={act_def} 0x{active:X} "
                f"(SetModel sau {settle * 1000.0:.0f}ms)",
            )
            return
        # Súng: memory NGAY; confirm chỉ để UpdateSkin (tránh flash chờ 3s).
        if (
            _is_holdable_gun(act_def, self.knife_defs)
            and self._job_for_gun(active, team)
        ):
            if self._gun_already_visual_ok(active, team, pawn=pawn):
                return
            if pawn:
                # Paint/mesh trước mọi gate — user nhìn thấy skin memory ngay.
                self._early_held_paint(pawn, active, team)
                known = getattr(self, "_tick_weapons", None)
                cw, cd = self._confirm_held_weapon(
                    pawn, active, known_weapons=known,
                )
                if cw != active:
                    # Confirm chậm: vẫn queue render theo def đã đọc (ptr = active).
                    if known and active in known and act_def:
                        cw, cd = active, act_def
                    else:
                        self._queue_gun_render(active, act_def, delay=0.0)
                        return
                self._hold_confirm_weapon = cw
                self._hold_confirm_def = cd
                self._hold_confirm_at = time.time()
                prev_ent = self._entity_by_def.get(act_def, 0)
                if prev_ent and prev_ent != active:
                    self._note_active_entity(active, act_def)
                tag = " sau dao" if prev and _is_knife_def(prev_def, self.knife_defs) else ""
                hud = self._resolve_hud_weapon(pawn, cw)
                self._queue_gun_render(cw, cd, delay=0.0, force=True)
                if hud:
                    self._hold_trigger_at = time.time()
                    self._trigger_confirmed_held(
                        pawn, cw, cd, team, self._steam_id(), force=True,
                    )
                    app_log.info(
                        f"Nerv switch súng instant: def={act_def} 0x{cw:X}{tag}",
                    )
                else:
                    # Không HUD: memory đã ghi; arm cực ngắn rồi flush khi vm có.
                    self._hold_trigger_at = time.time()
                    app_log.info(
                        f"Nerv switch súng paint-first: def={act_def} 0x{cw:X}{tag}",
                    )
            return

    def _attr_vec_filled(self, vec: int) -> bool:
        """CUtlVector attr của entity này có phần tử thật? (size>0, ptr đọc được)"""
        try:
            size = self.mem.read_i32(vec)
            if size <= 0 or size > 64:
                return False
            ptr = self.mem.read_ptr(vec + 8)
        except Exception:  # noqa: BLE001
            return False
        return bool(ptr) and self.mem.is_readable(ptr, 16)

    def _gun_attrs_ready(self, weapon: int, paint_kit: int) -> bool:
        if paint_kit <= 0:
            return True
        vec = weapon + self.off.weapon_attribute_vector
        if self.attr_cache.get(vec) == paint_kit:
            return True
        # Life-level: đã GameAlloc def này → coi như OK (ptr mới / soft reconnect).
        # Nhưng "def từng inject" không có nghĩa entity NÀY có attr: rơi súng rồi
        # nhặt lại là entity khác, vector rỗng. Không soi vector thật thì hàm này
        # trả True rồi ghi luôn kết quả sai vào attr_cache (dính vĩnh viễn), và
        # _dll_render_gun gửi mode 2 với attr_vector=0 → súng trần cả đời.
        def_i = self._read_def(weapon)
        if def_i and def_i in self._gun_attr_done_defs and self._attr_vec_filled(vec):
            self.attr_cache[vec] = paint_kit
            return True
        return False

    def _inject_gun_attrs(
        self, pawn: int = 0, weapon: int = 0, *, held: bool = False,
    ) -> bool:
        """Cho phép GameAlloc Attr súng khi IPC rảnh (temple bắt buộc trước UpdateSkin)."""
        if _DISABLE_GUN_ATTR_INJECT:
            return False
        # Mode=4 chỉ dành cho entity thật sự đang cầm và đã có viewmodel.
        # Memory inventory vẫn ghi ngay; Attr sẽ retry trong pending-render.
        if not held or not self._held_ipc_ready(pawn, weapon):
            return False
        # Quiet đổi phe: súng đang cầm vẫn inject (skin tức thì).
        if not held and time.time() < self._team_change_quiet_until:
            return False
        if self._dll_ipc_busy():
            return False
        return True

    def _write_gun_memory(
        self,
        pawn: int,
        job: _ApplyJob,
        steam_id: int,
        *,
        inject_attrs: bool | None = None,
        held: bool = False,
    ) -> bool:
        """Ghi paint/mesh. True nếu attrs OK (hoặc không cần inject)."""
        def_i = self._read_def(job.weapon) or job.info.target_def_index
        # Chỉ tin vector/cache của ĐÚNG entity này. "def từng inject life này" không
        # được ghi đè attr_cache — rơi/nhặt hoặc spawn lại cùng def là CUtlVector rỗng.
        already = self._gun_attrs_ready(job.weapon, job.info.paint_kit)
        if inject_attrs is None:
            # SOC inventory không thay attribute vector trên entity — UpdateSkin
            # không attrs = súng trần dù fallback paint đúng (log 173043/temple 23:54).
            want_attrs = (not already) and self._inject_gun_attrs(
                pawn, job.weapon, held=held,
            )
        else:
            want_attrs = (
                bool(inject_attrs)
                and (not already)
                and self._inject_gun_attrs(pawn, job.weapon, held=held)
            )
        apply_skin_nerv(
            self.mem, self.off, job.weapon, job.info, steam_id, self.attr_cache,
            dll_mode=self._dll_mode(),
            inject_attrs=want_attrs,
            inventory_item_id=self._soc_item_id(def_i, self.m_last_team),
        )
        mask = _gun_mesh_mask(job.info.paint_kit)
        # Sau chết: không ghi mesh lên HUD (viewmodel stale vẫn readable → crash).
        touch_hud = not self._gun_dll_memory_only
        self._write_mesh_safe(pawn, job.weapon, mask, touch_hud=touch_hud)
        # Inv path: FSN sticky giữ paint — bỏ RPM verify (đỡ syscall / FPS).
        if not self._inv_ready():
            try:
                got = self.mem.read_i32(job.weapon + self.off.m_nFallbackPaintKit)
                if got != job.info.paint_kit:
                    app_log.warn(
                        f"Nerv: paint chưa giữ 0x{job.weapon:X} "
                        f"want={job.info.paint_kit} got={got}",
                    )
            except Exception:  # noqa: BLE001
                pass
        if job.info.paint_kit <= 0 or not self._dll_mode():
            return True
        # Inv: SOC giữ paint, không cần GameAlloc. Còn lại phải thấy vector thật.
        if self._inv_ready() or self._gun_attrs_ready(job.weapon, job.info.paint_kit):
            if want_attrs:
                if def_i:
                    self._gun_attr_done_defs.add(def_i)
                app_log.info(
                    f"Nerv Attr súng OK: def={def_i} "
                    f"paint={job.info.paint_kit} 0x{job.weapon:X}",
                )
            return True
        # Cần attrs nhưng chưa inject được (IPC busy / vector rỗng) → False để flush chờ.
        return False

    def _write_job_memory(
        self, pawn: int, job: _ApplyJob, steam_id: int, *, held: bool = False,
    ) -> None:
        if job.is_knife:
            kdef = int(job.info.target_def_index or 0)
            apply_knife_nerv(
                self.mem, self.off, job.weapon, job.info, steam_id, self.attr_cache,
                dll_mode=self._dll_mode(), swap_model=True, inject_attrs=False,
                inventory_item_id=self._soc_item_id(kdef, self.m_last_team),
            )
            self._bust_def_cache(job.weapon)
        else:
            self._write_gun_memory(pawn, job, steam_id, held=held)

    def _dll_render_gun(
        self, pawn: int, job: _ApplyJob, *, wait: bool = True, held: bool = False,
    ) -> bool:
        if not self._guns_enabled() or not self._dll_mode() or job.is_knife:
            return False
        # Súng đang cầm: không chờ quiet đổi phe / Body găng.
        if held:
            if not self._gun_dll_allowed_held():
                return False
        elif not self._gun_dll_allowed():
            return False
        if self._preload_blocks_gun_dll(
            held=held, weapon=job.weapon, def_i=self._read_def(job.weapon),
        ):
            # Preload VISUAL warms via apply_gun_instant; soft guns skip — held exempt.
            return False
        # Vào trận quá sớm: Attr+UpdateSkin trên entity vừa spawn = treo (003154).
        if (
            self._life_started_at
            and (time.time() - self._life_started_at) < self._ipc_after_spawn_sec()
        ):
            return False
        if not _pawn_alive(self.mem, self.off, pawn):
            return False
        # Chưa đụng viewmodel trong 0.40s đầu mỗi life. Chết liên tục lúc HUD
        # vừa SetMesh = crash teardown (log 200502).
        if (
            self._life_started_at
            and (time.time() - self._life_started_at) < _HUD_MESH_AFTER_LIFE_SEC
        ):
            return False
        # Súng cầm tay thắng Body — hủy mode3 nếu đang chiếm IPC (flash default).
        if held:
            self._yield_ipc_for_held(why="gun_render")
        hud = self._resolve_hud_weapon(pawn, job.weapon)
        # B31: held không HUD → memory-only frame này (không block forever).
        if not hud and _REQUIRE_HUD_AFTER_RESPAWN and not held:
            return False
        if self.dll:
            if not self.dll.wait_idle(0.0):
                if held:
                    self._yield_ipc_for_held(why="gun_idle")
                if not self.dll.wait_idle(0.0):
                    return False
        if held:
            self._glove_body_quiet_until = max(
                self._glove_body_quiet_until,
                time.time() + 0.25,
            )
        else:
            self._defer_glove_body_for_held()
        # Mask tự nhiên: legacy=2, composite=1 (ép 1 + overlay sai = UV lộn).
        # Không ghi m_MeshGroupMask từ thread này. Ghi trước làm SetMeshGroupMask
        # trên game thread thấy mask đã đúng và bỏ rebuild — da chỉ còn ở súng
        # vứt đất. DLL đảo mask rồi đặt lại sau UpdateSkin.
        mask = _gun_mesh_mask(job.info.paint_kit)
        # SOC loadout không điền CUtlVector trên entity. UpdateSkin thiếu attr
        # = material default (log 174649: mode2 paint=456/832, 0 lần AttrInject súng).
        # Spawn quá sớm: KHÔNG UpdateSkin không-attr (cháy slot 250ms + DONE mãi).
        life_age = (
            (time.time() - self._life_started_at) if self._life_started_at else 9.0
        )
        vec = job.weapon + self.off.weapon_attribute_vector
        need_attr = (
            job.info.paint_kit > 0
            and not self._gun_attrs_ready(job.weapon, job.info.paint_kit)
        )
        if need_attr and not held and life_age < max(0.05, self._ipc_after_spawn_sec()):
            return False
        if need_attr and held and life_age < 0.04:
            return False
        if job.info.paint_kit > 0:
            ok = self.dll.apply_gun_instant(
                job.weapon, hud or 0, mask,
                paint_kit=job.info.paint_kit,
                seed=job.info.seed,
                wear=job.info.wear,
                attr_vector=vec,
                wait=wait,
                timeout=_GUN_RENDER_TIMEOUT_SEC if wait else 0.1,
            )
            if ok:
                if hud:
                    self._gun_hud_ptr[job.weapon] = hud
                # Async chỉ enqueue — đừng cache paint trước khi FSN AttrInject xong.
                # wait: chỉ cache khi DLL apply thật (0xFB = alloc fail / warm).
                applied = (not wait) or self._dll_last_apply_ok()
                if wait and applied:
                    self.attr_cache[vec] = int(job.info.paint_kit)
                    def_i = self._read_def(job.weapon) or job.info.target_def_index
                    if def_i:
                        self._gun_attr_done_defs.add(def_i)
                elif wait:
                    self.attr_cache.pop(vec, None)
                self._mark_dll_cmd()
                app_log.info(
                    f"Nerv gun apply(mode2): def={self._read_def(job.weapon)} "
                    f"paint={job.info.paint_kit} 0x{job.weapon:X} hud=0x{hud:X}"
                    f"{'' if applied else ' (dll-skip)'}",
                )
        else:
            ok = self.dll.rebuild_nerv(
                job.weapon, hud or 0, mask, rebuild_mode=2, wait=wait,
                paint_kit=job.info.paint_kit,
                seed=job.info.seed,
                wear=job.info.wear,
                timeout=_GUN_RENDER_TIMEOUT_SEC if wait else 0.1,
            )
            if ok:
                if hud:
                    self._gun_hud_ptr[job.weapon] = hud
                self._mark_dll_cmd()
        if wait and not ok:
            # 0xFB/FC/FD = DLL bỏ lệnh, không phải treo FSN — đừng khóa súng 1.5s.
            if not self._dll_last_apply_ok():
                event_trace.emit_throttled(
                    "gun_dll_skip",
                    "GUN", "render_wait_skip",
                    every_sec=0.4,
                    weapon=job.weapon,
                    status=int(getattr(self.dll, "last_status", 0) or 0),
                )
            else:
                app_log.warn(f"Nerv render timeout: 0x{job.weapon:X}")
                self._pause_dll(
                    min(_IPC_FAULT_QUIET_SEC, 1.2), label="render-timeout", cancel_ipc=False,
                )
                self._gun_dll_block_until = max(
                    self._gun_dll_block_until,
                    time.time() + 1.5,
                )
        elif wait and ok:
            app_log.debug(
                f"Nerv render mask={mask} "
                f"({'legacy' if mask == 2 else 'composite'})",
            )
        if not wait and ok:
            # Andromeda: không sync-wait FSN. Inflight poll sẽ mark DONE.
            # wait_idle(0.35) sau async = treo Python + race sticky (002340/050538).
            d = self._read_def(job.weapon)
            app_log.info(
                f"Nerv render async: {self._weapon_label(d)} "
                f"mask={mask} 0x{job.weapon:X}"
                + (f" hud=0x{hud:X}" if hud else " (no-hud)"),
            )
            self._crumb(
                f"gun_async_render def={self._read_def(job.weapon)} "
                f"w=0x{job.weapon:X} mask={mask}"
            )
            return True
        return ok

    def _knife_ipc_blocking_gloves(self) -> bool:
        """True = đừng SetBodyGroup ngay bây giờ.

        CHỈ chặn khi IPC đang chạy, hoặc đang chờ UpdateSkin SAU SetModel.
        Không chặn theo knife_dll_pending (muốn SetModel) — đó gây deadlock
        Body↔dao (log 16:14: không Body, không SetModel, súng skip forever).
        """
        if self._dll_ipc_busy():
            return True
        fin = self._knife_finish_pending
        if fin and fin in self._knife_setmodel_done:
            return True
        return False

    def _knife_settled_for_glove_body(self, knife_w: int = 0) -> bool:
        """True = SetBodyGroup an toàn dù đang cầm dao (không chồng mode1/finish).

        Trước đây chặn Body mọi lúc cầm dao → chỉ dao+găng: cầm dao mãi = mất găng.
        """
        if self._knife_ipc_blocking_gloves():
            return False
        kw = int(knife_w or 0) or int(getattr(self, "_tick_active", 0) or 0)
        if self._knife_setmodel_inflight(kw):
            return False
        if self._knife_finish_pending:
            return False
        now = time.time()
        if (
            self._last_knife_apply
            and (now - self._last_knife_apply) < self._glove_quiet_after_knife_sec()
        ):
            return False
        # Chưa SetModel lần nào cho dao này — ưu tiên mode1 trước Body.
        # Trừ khi dao đang bị gate đổi phe: lúc đó mode1 không chạy được nên
        # giữ Body lại chỉ làm găng trễ (log 152535).
        if kw and (
            kw not in self._knife_setmodel_done
            and kw not in self._knife_dll_done_weapons
        ):
            if not self._knife_gated_now():
                return False
        return True

    def _glove_body_age(self) -> float:
        if not self._glove_body_pending:
            return 999.0
        t0 = getattr(self, "_glove_body_queued_at", 0.0) or 0.0
        if t0 <= 0.0:
            return 0.0
        return time.time() - t0

    def _glove_body_blocks_guns(self) -> bool:
        """Held súng không bao giờ nhường Body găng — găng chạy nền khi IPC rảnh."""
        return False

    def _glove_body_blocks_knife(self) -> bool:
        """Chặn dao SetModel khi Body vừa/ đang chạy — crash 192905 mode3∩mode7."""
        # Chỉ dao+găng: găng xong trước; gate ngắn nếu vừa Body; mở sớm khi IPC idle.
        if self._knife_glove_only():
            if not self._kg_gloves_ready:
                return True
            now = time.time()
            pending, mode = self._ipc_mode_pending()
            if pending and mode == 3:
                return True
            if pending and mode in (1, 2, 7):
                return True
            if now < self._knife_after_body_until:
                # Wall-clock còn nhưng FSN Body đã xong → mở dao ngay (bớt 80ms thừa).
                if not pending and not self._dll_ipc_busy():
                    self._knife_after_body_until = 0.0
                else:
                    return True
            if self._soc_sticky_armed():
                return True
            return False
        now = time.time()
        if now < self._knife_after_body_until:
            return True
        if self._glove_body_pending and now >= self._glove_body_ready_at:
            return True
        pending, mode = self._ipc_mode_pending()
        if pending and mode == 3:
            return True
        return False

    def _mark_life_settled_if_ready(self) -> None:
        """Khi súng/dao/găng xong — đánh dấu quiet (giảm RPM đọc memory + sticky)."""
        if self._life_settled_at > 0:
            return
        if not self._life_loaded or self._awaiting_respawn:
            return
        kg = self._knife_glove_only()
        now = time.time()
        if kg:
            # HARD CUT chỉ khi găng ready VÀ dao đã DONE life này (không settle sớm).
            if not self._kg_gloves_ready:
                return
            if self._glove_post_load_pending or self._glove_body_pending:
                return
            if self._knife_finish_pending or self._knife_setmodel_inflight():
                return
            if self._dll_ipc_busy():
                return
            if self._kg_knife_work_remaining():
                return  # chờ SetModel+UpdateSkin — kể cả khi đang cầm súng
            self._force_kg_hard_idle(why="settle_ready")
            return
        if (
            self._pending_render_weapon
            or self._render_inflight_weapon
            or self._knife_dll_pending
            or self._knife_finish_pending
            or self._glove_post_load_pending
            or self._glove_body_pending
        ):
            return
        if self._dll_ipc_busy():
            return
        self._life_settled_at = now
        self._clear_dll_sticky()  # một lần khi vào settle — không lặp trong quiet
        self._quiet_bag_at = 0.0
        self._quiet_health_at = 0.0
        self._quiet_ipc_at = 0.0
        self._quiet_sticky_at = 0.0
        self._soc_pub_sig = None
        # Andromeda: nhường SOC-bind cho FSN — Python thôi RPM sticky.
        try:
            aw = int(getattr(self, "_tick_active", 0) or self._last_seen_active or 0)
            team = int(self.m_last_team or 0)
            if aw and self._inv_ready():
                self._publish_andromeda_soc(aw, team)
                if self.dll and self.dll.hook_ok:
                    self._sync_dll_local(
                        int(getattr(self, "_tick_pawn", 0) or 0),
                        active_weapon=aw,
                        weapons=list(getattr(self, "_tick_weapons", []) or []) or None,
                    )
                    self._quiet_ipc_at = time.time()
                    self._quiet_wep_sync_at = time.time()
        except Exception:  # noqa: BLE001
            pass
        app_log.info("Nerv life settled — quiet tick")

    def _clear_andromeda_soc(self) -> None:
        self._soc_pub_sig = None
        self._soc_pub_at = 0.0
        try:
            if self.dll and getattr(self.dll, "_ipc", None):
                self.dll._ipc.clear_soc_sticky()
        except Exception:  # noqa: BLE001
            pass

    def _soc_sticky_armed(self) -> bool:
        try:
            from ipc import SOC_STICKY_MAGIC
            r1 = int(self.dll._ipc.shm.reserved1)
            return (r1 & 0xFF000000) == SOC_STICKY_MAGIC
        except Exception:  # noqa: BLE001
            return False

    def _publish_andromeda_soc(self, weapon: int, team: int) -> bool:
        """Publish paint/SOC id cho DLL FSN — skip nếu signature chưa đổi + magic còn."""
        if not weapon or not self.dll or not getattr(self.dll, "_ipc", None):
            return False
        if not self._inv_ready():
            return False
        try:
            def_i = int(self._read_def(weapon) or 0)
        except Exception:  # noqa: BLE001
            def_i = 0
        info = None
        expect_def = def_i
        if def_i and (_is_knife_def(def_i, self.knife_defs) or def_i in (42, 59)):
            info = self._knife_info(team)
            if info:
                expect_def = int(info.target_def_index or def_i)
        elif def_i and _is_holdable_gun(def_i, self.knife_defs):
            if not self._guns_enabled():
                return False
            info = self._gun_info(def_i, team)
            expect_def = def_i
        if not info or int(info.paint_kit or 0) <= 0:
            return False
        soc = self._soc_item_id(expect_def if expect_def else def_i, team)
        if not soc and def_i:
            soc = self._soc_item_id(def_i, team)
        steam = int(self._steam_id_fast() or 0) & 0xFFFFFFFF
        st = int(getattr(info, "stattrak", -1))
        wear = float(info.wear or 0.001)
        sig = (
            int(weapon),
            int(expect_def or 0),
            int(info.paint_kit),
            int(info.seed or 0),
            round(wear, 5),
            int(soc or 0),
            st,
            steam,
        )
        now = time.time()
        # Cùng loadout + sticky còn armed → không ghi IPC (tránh churn FSN).
        if (
            sig == self._soc_pub_sig
            and self._soc_sticky_armed()
            and (now - self._soc_pub_at) < 8.0
        ):
            return True
        try:
            from weapon_apply import _skin_quality
            self.dll._ipc.publish_soc_sticky(
                paint_kit=int(info.paint_kit),
                seed=int(info.seed or 0),
                wear=wear,
                item_id=int(soc or 0),
                expect_def=int(expect_def or 0),
                account_id=steam,
                stattrak=st,
                quality=_skin_quality(st),
            )
            self._soc_pub_sig = sig
            self._soc_pub_at = now
            return True
        except Exception:  # noqa: BLE001
            return False

    def _settled_quiet_eligible(self) -> bool:
        """True khi skin/SetModel xong — được đi quiet path sớm (bỏ apply nền)."""
        if self._life_settled_at <= 0 or not self._life_loaded:
            return False
        if not self._in_match:
            return False
        if (
            self._death_locked
            or self._awaiting_respawn
            or self._gun_dll_memory_only
        ):
            return False
        # Còn inject/re-Equip SOC → đừng quiet (cần giữ đường hub cho người khác).
        if self._inv_has_pending_soc():
            return False
        # KG: chỉ quiet sau hard-cut HỢP LỆ (dao đã DONE). Sai settle → wake.
        if self._knife_glove_only():
            if self._kg_knife_work_remaining():
                self._life_settled_at = 0.0
                return False
            return True
        if (
            self._pending_render_weapon
            or self._render_inflight_weapon
            or self._knife_dll_pending
            or self._knife_finish_pending
            or self._glove_post_load_pending
            or self._glove_body_pending
        ):
            return False
        return True

    def _run_settled_quiet_tick(
        self,
        pawn: int,
        weapons: list[int],
        active_weapon: int,
        *,
        hp_now: int,
        meta: dict,
    ) -> bool:
        """Deep-idle sau skin OK — gần như không RPM khi đang chơi.

        True = caller return meta. False = wake full path.
        Chỉ wake khi Q / đổi phe / thiếu visual (check rất thưa).
        Chỉ dao+găng: hard-idle — không wake Q, không sticky/IPC tới respawn.
        """
        if self._knife_glove_only():
            return self._run_kg_hard_idle_tick(
                pawn, active_weapon, hp_now=hp_now, meta=meta,
            )
        self._last_hp = hp_now if hp_now >= 0 else self._last_hp
        self._pawn_was_missing = False
        aw0 = int(active_weapon or 0)
        team = int(self.m_last_team or 0)
        now = time.time()
        inv = self._inv_ready()

        # Q → wake ngay (chỉ so handle, 0 RPM phụ).
        if aw0 and aw0 != self._last_seen_active:
            self._clear_andromeda_soc()
            self._soc_pub_sig = None
            self._life_settled_at = 0.0
            return False

        # Đổi phe ngay khi pending/pawn khác phe đang áp — không chờ 2.5s.
        side_now = self._live_side(pawn)
        if (
            side_now in _MATCH_TEAMS
            and self.m_last_team in _MATCH_TEAMS
            and side_now != self.m_last_team
        ):
            self._clear_andromeda_soc()
            self._soc_pub_sig = None
            self._life_settled_at = 0.0
            return False

        # Đổi phe — 2.5s/lần (trước 0.5s gây spike đều).
        if (now - self._quiet_team_at) >= 2.5:
            self._quiet_team_at = now
            try:
                t = side_now if side_now else int(read_team_num(self.mem, self.off, pawn) or 0)
            except Exception:  # noqa: BLE001
                t = 0
            if t in _MATCH_TEAMS:
                if not self._try_cancel_leave_candidate(pawn, team=t):
                    if self._leave_candidate_at > 0:
                        if self._request_leave_match(why="quiet_leave_hold", pawn=pawn):
                            meta["hub_idle"] = True
                            return True
                        meta["leave_pending"] = True
                        return True
                if self.m_last_team in _MATCH_TEAMS and t != self.m_last_team:
                    self._clear_andromeda_soc()
                    self._soc_pub_sig = None
                    self._life_settled_at = 0.0
                    return False
                self.m_last_team = t
                team = t
            elif self._in_match:
                # Soft leave — không clear_soc_sticky lúc unload.
                if self._request_leave_match(why="quiet_team0", pawn=pawn):
                    meta["hub_idle"] = True
                    return True
                meta["leave_pending"] = True
                return True

        if now < self._knife_after_body_until:
            self._clear_andromeda_soc()
            self._life_settled_at = 0.0
            return False

        # Cosmetic health — tối đa ~3s/lần; inv + DONE set thì bỏ hẳn.
        if aw0 and (now - self._quiet_health_at) >= 3.0:
            self._quiet_health_at = now
            wake = False
            if inv:
                # Đã DONE thì tin set — không đọc def/paint mỗi vài giây.
                if (
                    aw0 not in self._inv_visual_done
                    and aw0 not in self._visual_done_weapons
                    and aw0 not in self._knife_dll_done_weapons
                ):
                    d0 = self._read_def(aw0) or 0
                    if d0 and _is_knife_def(d0, self.knife_defs):
                        wake = True
                    elif d0 and _is_holdable_gun(d0, self.knife_defs):
                        wake = (
                            self._guns_enabled()
                            and not self._gun_already_visual_ok(aw0, team)
                        )
            else:
                d0 = self._read_def(aw0) or 0
                if d0 and _is_knife_def(d0, self.knife_defs):
                    wake = aw0 not in self._knife_dll_done_weapons
                elif d0 and _is_holdable_gun(d0, self.knife_defs):
                    wake = (
                        self._guns_enabled()
                        and not self._gun_already_visual_ok(aw0, team)
                    )
            if wake:
                self._clear_andromeda_soc()
                self._soc_pub_sig = None
                self._life_settled_at = 0.0
                return False

        # Non-inv: sticky active thưa — chỉ khi paint lệch (1 read trước).
        if aw0 and team in _MATCH_TEAMS and not inv:
            if (now - self._quiet_sticky_at) >= 1.2:
                self._quiet_sticky_at = now
                try:
                    info = None
                    d0 = self._read_def(aw0) or 0
                    if d0 and (_is_knife_def(d0, self.knife_defs) or d0 in (42, 59)):
                        info = self._knife_info(team)
                    elif d0 and _is_holdable_gun(d0, self.knife_defs):
                        info = self._gun_info(d0, team)
                    if info and not self._paint_matches(aw0, int(info.paint_kit)):
                        self._sticky_loadout_paint(pawn, [], aw0, team)
                except Exception:  # noqa: BLE001
                    pass

        # IPC sync + SOC publish — rất thưa; publish skip nếu signature giữ nguyên.
        if self.dll and self.dll.hook_ok:
            ipc_gap = 3.0 if inv else 0.85
            if (now - self._quiet_ipc_at) >= ipc_gap:
                self._quiet_ipc_at = now
                weps_arg = None
                wep_sync_gap = 12.0
                # Không đẩy full bag vào SHM khi tắt súng — chỉ active.
                if (now - self._quiet_wep_sync_at) >= wep_sync_gap:
                    self._quiet_wep_sync_at = now
                    if self._guns_enabled():
                        weps_arg = weapons or None
                    elif aw0:
                        weps_arg = [aw0]
                try:
                    self._sync_dll_local(
                        pawn, active_weapon=aw0 or 0, weapons=weps_arg,
                    )
                except Exception:  # noqa: BLE001
                    pass
                if inv and aw0 and team in _MATCH_TEAMS:
                    self._publish_andromeda_soc(aw0, team)

            # Bag repair.
            if (
                inv
                and weapons
                and self._guns_enabled()
                and (now - self._quiet_bag_at) >= 12.0
            ):
                self._quiet_bag_at = now
                try:
                    self._soft_bag_fallback_repair(pawn, weapons, aw0, team)
                except Exception:  # noqa: BLE001
                    pass

        # Preload verify — non-inv only, tối đa ~8s/lần.
        p = getattr(self, "_preload", None)
        if (
            p
            and getattr(p, "enabled", False)
            and getattr(p, "armed", False)
            and not inv
            and (now - self._quiet_bag_at) >= 8.0
        ):
            self._quiet_bag_at = now
            try:
                if p._phase_armed_verify(self):
                    meta["did_update"] = True
            except Exception:  # noqa: BLE001
                pass
            meta["preload_phase"] = getattr(getattr(p, "phase", None), "name", None)
            meta["preload_armed"] = True

        # KHÔNG clear_dll_sticky định kỳ — reserved0 mỗi 2s đánh thức game-thread.
        if aw0:
            self._last_seen_active = aw0
        meta["life_loaded"] = self._life_loaded
        return True

    def _run_kg_hard_idle_tick(
        self,
        pawn: int,
        active_weapon: int,
        *,
        hp_now: int,
        meta: dict,
    ) -> bool:
        """Chỉ dao+găng: hard-cut sau dao DONE.

        Wake: đổi phe / rời trận / rút dao khi CHƯA DONE life này (safety).
        Sau DONE: không Q-wake tới respawn.
        """
        self._last_hp = hp_now if hp_now >= 0 else self._last_hp
        self._pawn_was_missing = False
        aw0 = int(active_weapon or 0)
        now = time.time()
        # Safety: settle sai (dao chưa DONE) → mở lại full path ngay.
        if self._kg_knife_work_remaining():
            self._life_settled_at = 0.0
            if aw0:
                try:
                    d0 = self._read_def(aw0) or 0
                    if d0 and (_is_knife_def(d0, self.knife_defs) or d0 in (42, 59)):
                        self._knife_dll_pending = aw0
                        self._knife_pending = aw0
                except Exception:  # noqa: BLE001
                    pass
            meta["kg_wake_knife"] = True
            event_trace.emit("LIFE", "kg_wake_unfinished", w=aw0)
            return False
        # Đổi phe ngay (pending team), không chờ gap 5s của hard-idle.
        side_now = self._live_side(pawn)
        if (
            side_now in _MATCH_TEAMS
            and self.m_last_team in _MATCH_TEAMS
            and side_now != self.m_last_team
        ):
            self._kg_invalidate_team_cosmetics(why=f"idle {self.m_last_team}→{side_now}")
            return False
        # Đổi phe / leave — thưa khi đang chơi; nhanh khi mất active (thoát hub).
        check_gap = 0.35 if not aw0 else 5.0
        if (now - self._quiet_team_at) >= check_gap:
            self._quiet_team_at = now
            try:
                t = side_now if side_now else int(read_team_num(self.mem, self.off, pawn) or 0)
            except Exception:  # noqa: BLE001
                t = 0
            if t in _MATCH_TEAMS:
                if not self._try_cancel_leave_candidate(pawn, team=t):
                    if self._leave_candidate_at > 0:
                        if self._request_leave_match(why="kg_idle_leave_hold", pawn=pawn):
                            meta["hub_idle"] = True
                            return True
                        meta["leave_pending"] = True
                        return True
                if self.m_last_team in _MATCH_TEAMS and t != self.m_last_team:
                    self._kg_invalidate_team_cosmetics(why=f"idle {self.m_last_team}→{t}")
                    return False
                self.m_last_team = t
            elif self._in_match:
                if self._request_leave_match(why="kg_idle_team0", pawn=pawn):
                    meta["hub_idle"] = True
                    return True
                meta["leave_pending"] = True
                return True
        if aw0:
            self._last_seen_active = aw0
            try:
                d0 = self._read_def(aw0) or 0
            except Exception:  # noqa: BLE001
                d0 = 0
            if d0 and (_is_knife_def(d0, self.knife_defs) or d0 in (42, 59)):
                # Round mới / HUD mới: đừng kẹt hard-idle với FP dao default.
                # Chỉ một lần mỗi (weapon, phe). Lặp mỗi tick khi def vẫn 42
                # = SetModel storm (log 210326: 52 mode1, 0 mode2, rồi crash).
                if d0 in (42, 59):
                    key = (int(aw0), int(self.m_last_team or 0))
                    if getattr(self, "_kg_reapply_key", None) == key:
                        return True
                    self._kg_reapply_key = key
                    self._life_settled_at = 0.0
                    self._knife_dll_done_weapons.discard(aw0)
                    self._knife_setmodel_done.discard(aw0)
                    self._knife_dll_done = False
                    self._knife_hud_ptr.pop(aw0, None)
                    self._knife_dll_pending = aw0
                    self._knife_pending = aw0
                    meta["kg_wake_knife"] = True
                    event_trace.emit("LIFE", "kg_wake_def_reset", w=aw0, def_i=d0)
                    return False
                job = self._knife_job(aw0, self.m_last_team)
                if job and self._refresh_knife_hud(pawn, job):
                    meta["knife_hud"] = True
        meta["life_loaded"] = self._life_loaded
        meta["kg_hard_idle"] = True
        return True

    def _defer_glove_body_for_held(self) -> None:
        """Đang cần IPC cho súng/dao — hoãn Body găng ngắn (không stack 0.25s)."""
        if self._knife_glove_only():
            # Cầm súng không liên quan — găng chạy ngay. Chỉ hoãn khi dao chưa settle.
            try:
                aw = int(getattr(self, "_tick_active", 0) or 0) or (
                    self._hold_confirm_weapon or self._last_seen_active or 0
                )
                if not aw or not _is_knife_def(self._read_def(aw), self.knife_defs):
                    return
                if self._knife_settled_for_glove_body(aw):
                    return
            except Exception:  # noqa: BLE001
                return
        gap = _GLOVE_DEFER_HELD_SEC
        now = time.time()
        if self._glove_body_pending:
            # Chỉ đẩy nếu sắp sẵn sàng — tránh cộng dồn → Body +9s.
            if self._glove_body_ready_at <= now + gap:
                self._glove_body_ready_at = now + gap
        if self._glove_post_load_pending:
            if self._glove_post_load_at <= now + gap:
                self._glove_post_load_at = now + gap

    def _reset_glove_state(self) -> None:
        self._glove_init_done = False
        self._glove_require_knife = False
        self._glove_team_fresh = False
        self._glove_body_ok = False
        self._glove_body_sends = 0
        self._glove_body_confirm_pawn = 0
        self._glove_body_confirm_tries = 0
        self._glove_body_quiet_until = 0.0
        self._glove_ready_at = 0.0
        self._glove_phase = "idle"
        self._glove_clear_left = 0
        self._glove_update_left = 0
        self._glove_last_step = 0.0
        self._glove_sustain_at = 0.0

    def _pulse_glove_reapply(self, pawn: int) -> None:
        """Ép CS2 đọc lại m_EconGloves trước SetBodyGroup (đổi phe/arms stale)."""
        if not pawn:
            return
        try:
            self.mem.write_bytes(pawn + self.off.m_bNeedToReApplyGloves, b"\x01")
            changed = self.mem.read_i32(pawn + self.off.m_nEconGlovesChanged)
            self.mem.write_i32(pawn + self.off.m_nEconGlovesChanged, changed + 1)
        except Exception:  # noqa: BLE001
            pass

    def _glove_attr_latched(self, pawn: int) -> bool:
        """Pawn này đã có găng một lần — respawn không GameAlloc lại."""
        return bool(
            pawn
            and pawn == self._glove_body_ok_pawn
            and self._last_glove_body_at > 0
        )

    def _glove_body_done_on_pawn(self, pawn: int) -> bool:
        """True = pawn+phe này đã SetBodyGroup — DM không gọi lại (170931)."""
        team = int(self.m_last_team or 0)
        return bool(
            self._glove_attr_latched(pawn)
            and team in (2, 3)
            and int(self._glove_body_team or 0) == team
        )

    def _glove_body_recently_ok(self, pawn: int) -> bool:
        """True = đã Body trên pawn này trong cửa sổ debounce — skip mode3."""
        if not self._glove_body_done_on_pawn(pawn):
            return False
        return (time.time() - self._last_glove_body_at) < _GLOVE_BODY_MIN_INTERVAL_SEC

    def _skip_glove_body_debounce(self, pawn: int, *, why: str) -> None:
        """Attr/pulse đủ — không gọi mode3 (tránh hitch/crash DM)."""
        self._glove_body_pending = False
        self._glove_body_retry_left = 0
        self._glove_body_ok = True
        self._glove_body_ok_pawn = pawn
        self._glove_body_team = int(self.m_last_team or 0)
        try:
            self._pulse_glove_reapply(pawn)
        except Exception:  # noqa: BLE001
            pass
        if (
            self._knife_glove_only()
            and not self._kg_gloves_ready
            and not self._glove_team_fresh
        ):
            self._kg_mark_gloves_ready(why=f"skip_{why}")
        event_trace.emit(
            "GLOVE", "body_skip_debounce",
            pawn=pawn, why=why,
            age_ms=int((time.time() - self._last_glove_body_at) * 1000)
            if self._last_glove_body_at else -1,
        )
        app_log.info(f"Nerv găng: skip SetBodyGroup ({why})")

    def _queue_glove_body(self) -> None:
        self._glove_body_pending = True
        self._glove_body_queued_at = time.time()
        # Đổi phe liên tục: chờ phe đứng yên. Body ngay = găng đúng nháy một
        # frame rồi game ghi lại găng mặc định đè lên.
        if self._glove_team_fresh:
            self._glove_body_ready_at = time.time() + 0.70
            return
        # Chỉ dao+găng: Body ngay — găng phải xong trước dao, không arms-settle delay.
        if self._knife_glove_only():
            self._glove_body_ready_at = time.time()
            return
        # Attr mode=4 settle — team-fresh dùng delay riêng sau apply.
        delay = max(_GLOVE_BODY_DELAY_SEC, _GLOVE_BODY_SETTLE_SEC)
        # Đầu life/respawn: chờ arms settle trước mode3 (tránh hitch ngay spawn).
        after_spawn = self._glove_body_after_respawn_sec()
        if self._life_started_at:
            life_age = time.time() - self._life_started_at
            if life_age < after_spawn:
                delay = max(delay, after_spawn - life_age)
        self._glove_body_ready_at = time.time() + delay

    def _confirm_glove_body_async(self, pawn: int) -> None:
        """mode3 async đã gửi → chờ FSN xong rồi mới tin là Body thật (audit S7).

        DLL có thể bỏ lệnh (debounce / freeze / entity stale) nhưng
        set_body_group vẫn trả True vì chỉ là enqueue → găng tay trần.
        """
        w = int(self._glove_body_confirm_pawn or 0)
        if not w:
            return
        # Leave / pawn đổi: bỏ confirm + không retry mode3 trên entity cũ.
        cur = int(pawn or getattr(self, "_tick_pawn", 0) or 0)
        if self._leave_candidate_at > 0 or (cur and w != cur):
            self._glove_body_confirm_pawn = 0
            self._glove_body_pending = False
            event_trace.emit(
                "GLOVE", "body_confirm_drop_stale",
                pawn=w, cur=cur,
                leave=bool(self._leave_candidate_at > 0),
            )
            return
        if self._dll_ipc_busy():
            return
        self._glove_body_confirm_pawn = 0
        if self._dll_last_apply_ok():
            self._glove_team_fresh = False
            self._glove_body_fsn_ok = True
            return
        # DLL bỏ mode3 — nudge đổi phe được thử thêm (0xFB không gọi game).
        # Không xóa latch pawn: xóa = respawn sau đó GameAlloc lại.
        self._glove_body_sends = max(0, self._glove_body_sends - 1)
        self._glove_body_confirm_tries += 1
        if self._glove_team_fresh:
            self._glove_body_team = 0
        elif self._glove_body_ok_pawn == w:
            self._glove_body_ok_pawn = 0
            self._last_glove_body_at = 0.0
            self._glove_body_team = 0
        self._glove_body_ok = False
        event_trace.emit(
            "GLOVE", "body_async_dropped",
            pawn=w, tries=self._glove_body_confirm_tries,
            status=int(getattr(self.dll, "last_status", 0) or 0),
        )
        cap = 6 if self._glove_team_fresh else 2
        if self._glove_body_confirm_tries <= cap:
            self._glove_body_pending = True
            self._glove_body_ready_at = time.time() + 0.15

    def _flush_glove_body(self, pawn: int) -> bool:
        self._confirm_glove_body_async(pawn)
        if self._team_intro or time.time() < self._visual_hold_until:
            return False
        if not self._glove_body_pending or not pawn:
            return False
        # Leave / pawn lệch tick: tuyệt đối không mode3 (crash 140034).
        if self._leave_candidate_at > 0:
            self._glove_body_pending = False
            return False
        tick_p = int(getattr(self, "_tick_pawn", 0) or 0)
        if tick_p and int(pawn) != tick_p:
            self._glove_body_pending = False
            return False
        now = time.time()
        if now < self._glove_body_ready_at:
            return False
        if now < self._glove_body_quiet_until:
            return False
        # Hard cap — hết spam mode3 (log 123503 crash).
        if self._glove_body_sends >= _GLOVE_BODY_MAX_SENDS:
            self._glove_body_pending = False
            self._glove_body_retry_left = 0
            self._glove_body_ok = True
            if self._knife_glove_only() and not self._kg_gloves_ready:
                self._kg_mark_gloves_ready(why="body_max")
            return False
        # Preload ARMED + Body đã xong match này — không mode3 lại.
        # Đổi phe thì một nudge set-1 vẫn được (găng phe cũ đang ở trên tay).
        if self._preload_blocks_glove_body() and not self._glove_team_fresh:
            self._skip_glove_body_debounce(pawn, why="preload_armed")
            return False
        # Đã Body trên pawn → cấm mode3 kể cả team_fresh sót (002648 crash).
        # Đổi phe thật đã clear _glove_body_ok_pawn trước khi set fresh.
        if self._glove_body_done_on_pawn(pawn):
            self._skip_glove_body_debounce(pawn, why="pawn_body_done")
            return False
        # gun_dll_memory_only = chặn súng — không được chặn Body găng (đặc biệt chỉ dao+găng).
        if self._gun_dll_memory_only and not self._knife_glove_only():
            return False
        if _DISABLE_GLOVE_BODYGROUP:
            self._glove_body_pending = False
            return False
        if not self._dll_ops_allowed() or self._busy:
            return False
        # Chỉ dao+găng + chưa ready: Body ưu tiên tuyệt đối — bỏ chặn theo dao.
        kg_first = self._knife_glove_only() and not self._kg_gloves_ready
        if not kg_first:
            # Đang cầm dao / knife IPC thật — Body sau.
            if self._knife_ipc_blocking_gloves():
                self._glove_body_ready_at = now + 0.20
                return False
            try:
                aw = int(getattr(self, "_tick_active", 0) or 0) or (
                    self._hold_confirm_weapon or self._last_seen_active or 0
                )
                if aw and _is_knife_def(self._read_def(aw), self.knife_defs):
                    if not self._knife_settled_for_glove_body(aw):
                        self._glove_body_ready_at = now + 0.20
                        return False
            except Exception:  # noqa: BLE001
                pass
            holding_knife_pending = bool(
                self._knife_dll_pending
                and self._last_seen_active
                and self._last_seen_active == self._knife_dll_pending
            )
            if holding_knife_pending and not self._knife_settled_for_glove_body(
                self._knife_dll_pending,
            ):
                self._glove_body_ready_at = now + 0.15
                return False
            if (
                self._last_knife_apply
                and (now - self._last_knife_apply) < self._glove_quiet_after_knife_sec()
            ):
                self._glove_body_ready_at = now + 0.12
                return False
        # Đang cầm súng cần render — nhường (bỏ qua khi chỉ dao+găng).
        if self._dll_ipc_busy() or (
            self._guns_enabled() and self._pending_render_weapon
        ):
            self._glove_body_ready_at = now + 0.10
            return False
        if not self._dll_safe_for_cmd(cosmetic=True, glove=True):
            return False
        if self._dll_mode() and self.dll:
            if self.dll.frozen:
                return False
            if not self.dll.wait_idle(0.0):
                event_trace.emit_block(
                    "glove_body_wait_idle",
                    age_ms=int(self._glove_body_age() * 1000),
                )
                self._glove_body_ready_at = now + 0.12
                return False
            self._pulse_glove_reapply(pawn)
            info_g = self._glove_info(int(self.m_last_team or 0))
            if self._glove_team_fresh and info_g:
                self._write_glove_def_only(pawn, info_g, self._steam_id())
            # Tắt súng: IPC không còn bị súng giữ. Găng trần vì chưa có
            # attribute (log 211414: attr chỉ paint dao 415/618). Gắn một
            # lần cho paint phe này, body ở frame sau — không chồng mode4
            # với SetModel dao vì dao vẫn đóng tới khi body xong.
            if self._knife_glove_only() and info_g and int(info_g.paint_kit or 0) > 0:
                vec = pawn + self.off.m_EconGloves + self.off.iv_attribute_vector
                paint = int(info_g.paint_kit)
                if int(self._glove_attr_cache.get(vec, 0) or 0) != paint:
                    # Đếm theo (phe, paint). Cap 2 cho cả trận làm lần đổi
                    # về phe cũ không inject (log 211943: CT→T tries=2, T→CT
                    # không còn kg_attr, găng mất).
                    key = (int(self.m_last_team or 0), paint)
                    if getattr(self, "_kg_glove_attr_key", None) != key:
                        self._kg_glove_attr_key = key
                        self._kg_glove_attr_tries = 0
                    tries = int(self._kg_glove_attr_tries or 0)
                    if tries < 3:
                        self._kg_glove_attr_tries = tries + 1
                        ok_attr = apply_glove_nerv(
                            self.mem, self.off, pawn, info_g, self._steam_id(),
                            self._glove_attr_cache,
                            inventory_item_id=self._soc_item_id(
                                info_g.target_def_index, self.m_last_team,
                            ),
                        )
                        self._glove_body_ready_at = time.time() + 0.20
                        event_trace.emit(
                            "GLOVE", "kg_attr",
                            paint=paint, ok=bool(ok_attr), tries=tries + 1,
                            team=int(self.m_last_team or 0),
                        )
                        if not ok_attr:
                            self._glove_attr_fail_until = time.time() + 0.8
                        return False
            # force chỉ khi team_fresh (đổi phe). DM respawn: force=False + skip sớm.
            # Không truyền arms: 0→1 trên viewmodel tay = găng mặc định.
            body_ok = bool(self.dll.set_body_group(
                pawn, wait=False, force=bool(self._glove_team_fresh),
                team=int(self.m_last_team or 0),
            ))
            if not body_ok:
                # IPC busy / reject — đừng đánh dấu DONE (tránh mất Body + HOT flap).
                self._glove_body_ready_at = now + 0.15
                return False
            self._glove_body_sends += 1
            self._glove_body_ok = True
            self._last_glove_body_at = now
            self._glove_body_ok_pawn = pawn
            self._glove_body_team = int(self.m_last_team or 0)
            # Chờ FSN xác nhận — nếu DLL bỏ lệnh thì rollback (audit S7).
            self._glove_body_confirm_pawn = pawn
            # Notify preload — Body 1× / match.
            try:
                p = getattr(self, "_preload", None)
                if p:
                    p._body_done = True
                    p.stats.body_ok = True
            except Exception:  # noqa: BLE001
                pass
            # Sau Body: guns path chặn dao ngắn. Chỉ dao+găng: gate ngắn rồi mở dao.
            if self._knife_glove_only():
                self._kg_mark_gloves_ready(why="body_ok", body_just_sent=True)
            else:
                self._knife_after_body_until = max(
                    self._knife_after_body_until,
                    now + _KNIFE_AFTER_BODY_SEC,
                )
                if self._team_knife_gate_until:
                    self._team_knife_gate_until = max(
                        self._team_knife_gate_until,
                        now + _KNIFE_AFTER_BODY_SEC,
                    )
            event_trace.emit(
                "GLOVE", "body_async",
                since_mark="glove_attr", pawn=pawn,
                sends=self._glove_body_sends,
            )
            app_log.info(
                f"Nerv găng: SetBodyGroup async ({self._glove_body_sends}/"
                f"{_GLOVE_BODY_MAX_SENDS})",
            )
            self._crumb(f"glove_SetBodyGroup async pawn=0x{pawn:X}")
            self._mark_dll_cmd()
        self._glove_body_pending = False
        # Tối đa 1 retry (tổng ≤ MAX_SENDS).
        if (
            self._glove_body_retry_left > 0
            and self._glove_body_sends < _GLOVE_BODY_MAX_SENDS
        ):
            self._glove_body_retry_left -= 1
            self._glove_body_pending = True
            self._glove_body_queued_at = now
            self._glove_body_ready_at = now + _GLOVE_BODY_RETRY_GAP_SEC
        return True

    def _ensure_gloves_for_pawn(self, pawn: int) -> None:
        """Chỉ track pawn — găng apply qua post_load sau súng/dao, không force sớm."""
        if not pawn or not self.cfg.enable_gloves or not self.cfg.any_glove():
            return
        if pawn == self._glove_pawn:
            return
        self._glove_pawn = pawn
        # Pawn mới: đợi spawn_load schedule post_load — không Attr ngay.

    def _write_glove_def_only(self, pawn: int, info: ApplyInfo, steam_id: int) -> None:
        """SOC-bind or fake ItemID — no Attr/GameAlloc (FPS-safe)."""
        try:
            from weapon_apply import apply_loadout_glove_memory
            class _G:
                pass
            gitem = _G()
            gitem.def_index = int(info.target_def_index)
            gitem.paint_kit = int(info.paint_kit or 0)
            soc = self._soc_item_id(info.target_def_index, self.m_last_team)
            gitem.item_id = int(soc or 0)
            apply_loadout_glove_memory(self.mem, self.off, pawn, gitem, steam_id)
        except Exception:  # noqa: BLE001
            # Fallback minimal nếu helper lỗi.
            try:
                g = pawn + self.off.m_EconGloves
                self.mem.write_bytes(
                    g + self.off.iv_item_definition_index,
                    int(info.target_def_index & 0xFFFF).to_bytes(2, "little"),
                )
                self.mem.write_bytes(g + self.off.iv_initialized, b"\x01")
                self.mem.write_bytes(pawn + self.off.m_bNeedToReApplyGloves, b"\x01")
                try:
                    changed = self.mem.read_i32(pawn + self.off.m_nEconGlovesChanged)
                    self.mem.write_i32(pawn + self.off.m_nEconGlovesChanged, changed + 1)
                except Exception:  # noqa: BLE001
                    pass
            except Exception:  # noqa: BLE001
                pass

    def _apply_glove_once(
        self,
        pawn: int,
        steam_id: int,
        *,
        queue_body: bool = False,
        team: int = 0,
    ) -> bool:
        info = self._glove_info(team)
        if not info:
            return False
        now = time.time()
        # Inventory path: SOC-bind only — no GameAlloc mode4 (FPS killer log 045330).
        if self._inv_ready():
            self._write_glove_def_only(pawn, info, steam_id)
            if queue_body and not self._glove_body_done_on_pawn(pawn):
                if not self._dll_ipc_busy():
                    self._queue_glove_body()
            return True
        # Attr vừa fail / mode=4 còn treo: chỉ memory def — không inject lại (crash 23:40).
        if now < self._glove_attr_fail_until or self._dll_ipc_busy():
            self._write_glove_def_only(pawn, info, steam_id)
            app_log.debug("Nerv găng: memory-only (IPC busy / Attr cooldown)")
            return False
        # Attr inject cần IPC rảnh — nếu busy thì chỉ ghi def memory, body sau.
        ipc_ok = True
        if self._dll_mode() and self.dll:
            ipc_ok = self.dll.wait_idle(0.05)
            if not ipc_ok:
                self._write_glove_def_only(pawn, info, steam_id)
                event_trace.emit_block("glove_wait_idle")
                return False
        attrs_ok = apply_glove_nerv(
            self.mem, self.off, pawn, info, steam_id, self._glove_attr_cache,
            inventory_item_id=self._soc_item_id(info.target_def_index, self.m_last_team),
        )
        if not attrs_ok:
            # Timeout: IPC có thể vẫn ready=1 mode=4 — đừng retry / SetBodyGroup.
            self._glove_attr_fail_until = now + _GLOVE_ATTR_FAIL_COOLDOWN
            self._write_glove_def_only(pawn, info, steam_id)
            # Chặn soft súng trong lúc mode=4 còn treo trên game thread.
            self._gun_dll_block_until = max(
                self._gun_dll_block_until,
                now + min(_GLOVE_ATTR_FAIL_COOLDOWN, 6.0),
            )
            self._clear_gun_render_pending()
            app_log.info(
                "Nerv găng: Attr fail — memory-only "
                f"{_GLOVE_ATTR_FAIL_COOLDOWN:.0f}s (không retry khi mode=4 treo)",
            )
            return False
        if not queue_body:
            return True
        if attrs_ok and ipc_ok:
            self._queue_glove_body()
            return True
        app_log.info("Nerv găng: trì hoãn SetBodyGroup (IPC bận)")
        self._queue_glove_body()
        self._glove_body_ready_at = time.time() + max(_GLOVE_BODY_SETTLE_SEC, 0.12)
        return True

    def _inject_knife_attrs(self, weapon: int, info: ApplyInfo) -> None:
        """GameAlloc attrs sau SetModel (temple order)."""
        if info.paint_kit <= 0:
            return
        try:
            attributes.inject(
                self.mem, weapon + self.off.weapon_attribute_vector,
                info.paint_kit, info.seed, info.wear, self.attr_cache,
            )
        except Exception as exc:  # noqa: BLE001
            app_log.warn(f"Nerv dao attrs: {exc}")

    def _dll_render_knife(
        self, pawn: int, job: _ApplyJob, *, wait: bool = False, need_hud: bool = False,
    ) -> bool:
        """SetModel dao (mode 1) trên world model. HUD SetModel ở mode2 khi node sẵn.
        need_hud không còn chặn — chờ HUD = delay + crash Q (skeleton null)."""
        if not self._dll_mode():
            return False
        if _DISABLE_KNIFE_DLL_REBUILD:
            return False
        if self._gun_dll_memory_only or not self._dll_ops_allowed():
            return False
        if time.time() < self._gun_dll_block_until:
            return False
        if time.time() < self._team_change_quiet_until:
            return False
        kg = self._knife_glove_only()
        if kg:
            if self._glove_body_blocks_knife():
                return False
            pending_m, mode_m = self._ipc_mode_pending()
            if pending_m and mode_m == 3:
                event_trace.emit_block("knife_wait_body_mode3")
                return False
            if self._soc_sticky_armed():
                try:
                    if not self._dll_ipc_busy():
                        self._clear_andromeda_soc()
                except Exception:  # noqa: BLE001
                    pass
                if self._soc_sticky_armed() or self._dll_ipc_busy():
                    event_trace.emit_block("knife_dll_wait_soc")
                    return False
        else:
            self._yield_ipc_for_held(why="knife_dll")
        if not _pawn_alive(self.mem, self.off, pawn):
            return False
        model_path = self._knife_model_for(job.info)
        if not model_path:
            app_log.warn("Nerv dao: thiếu knife_model_path — bỏ SetModel")
            return False
        if self.dll and not self.dll.wait_idle(0.0):
            event_trace.emit_block("knife_wait_idle")
            return False
        if not _pawn_alive(self.mem, self.off, pawn):
            return False
        if not _weapon_entity_valid(self.mem, self.off, job.weapon):
            return False
        aw_now = get_active_weapon(self.mem, self.off, pawn) or 0
        if aw_now and aw_now != job.weapon:
            return False
        # Mode1 chỉ world. Resolve HUD ở đây vừa tốn tick vừa đưa pointer
        # viewmodel đang đổi vào SetModel (log 210326 hud đổi liên tục).
        hud = 0 if kg else self._resolve_hud_weapon(pawn, job.weapon)
        if need_hud and not hud:
            return False
        if not kg:
            try:
                from weapon_apply import _write_fallback_skin, _skin_quality
                _write_fallback_skin(
                    self.mem, self.off, job.weapon,
                    paint_kit=job.info.paint_kit,
                    seed=int(job.info.seed or 0),
                    wear=float(job.info.wear or 0.001),
                    stattrak=int(getattr(job.info, "stattrak", -1)),
                )
                self.mem.write_i32(
                    job.weapon + self.off.item_definition_index,
                    job.info.target_def_index,
                )
                self.mem.write_i32(
                    job.weapon + self.off.entity_quality,
                    _skin_quality(int(getattr(job.info, "stattrak", -1))),
                )
            except Exception:  # noqa: BLE001
                pass
            self._bust_def_cache(job.weapon)
        mask = _mesh_mask(job.info.paint_kit, True)
        ok = self.dll.rebuild_nerv(
            job.weapon, hud or 0, mask,
            rebuild_mode=1,
            subclass_def=job.info.target_def_index,
            model_path=model_path,
            wait=wait,
            timeout=_KNIFE_DLL_TIMEOUT if wait else 0.1,
        )
        if wait and not ok:
            app_log.warn(f"Nerv dao SetModel timeout: 0x{job.weapon:X} (giữ IPC, retry sau)")
            self._knife_fail_until = time.time() + _KNIFE_FAIL_COOLDOWN
            self._render_fail_until = time.time() + _KNIFE_FAIL_COOLDOWN
            return False
        if not wait and ok:
            tag = " [SetModel→paint]" if kg else ""
            app_log.info(
                f"Nerv dao SetModel async: 0x{job.weapon:X} "
                f"def={job.info.target_def_index} path={model_path}"
                + ("" if hud else " (inv)")
                + tag
            )
            self._crumb(
                f"knife_setmodel w=0x{job.weapon:X} "
                f"def={job.info.target_def_index} paint={job.info.paint_kit}"
            )
            return True
        return bool(ok)

    def _dll_finish_knife_skin(self, pawn: int, job: _ApplyJob) -> bool:
        """Sau SetModel idle: inject attrs + UpdateSkin (mode 2). Không sleep.

        Plan B ARMED: bỏ mode2 — chỉ memory+attrs (giảm lag/flash, log 024410).
        """
        if not self._dll_mode() or not self.dll:
            return False
        if not _pawn_alive(self.mem, self.off, pawn):
            return False
        # Re-write paint/seed/wear/StatTrak/def rồi attrs (temple sau SetModel).
        try:
            from weapon_apply import _write_fallback_skin, _skin_quality
            st = int(getattr(job.info, "stattrak", -1))
            q = _skin_quality(st)
            _write_fallback_skin(
                self.mem, self.off, job.weapon,
                paint_kit=job.info.paint_kit,
                seed=int(job.info.seed or 0),
                wear=float(job.info.wear or 0.001),
                stattrak=st,
            )
            self.mem.write_i32(
                job.weapon + self.off.item_definition_index,
                job.info.target_def_index,
            )
            self.mem.write_i32(job.weapon + self.off.entity_quality, q)
        except Exception:  # noqa: BLE001
            pass
        self._bust_def_cache(job.weapon)
        # SOC-bind + SetModel rồi UpdateSkin. Vẫn inject attrs — SOC không điền
        # vector trên entity (dao vanilla dù def=507, log 173043).
        if self._inv_ready():
            kdef = int(job.info.target_def_index or 0)
            soc = self._soc_item_id(kdef, self.m_last_team)
            if soc:
                try:
                    from weapon_apply import _write_econ_identity, _skin_quality
                    _write_econ_identity(
                        self.mem, self.off, job.weapon,
                        item_id=soc, steam_id64=self._steam_id_fast() or 0,
                        quality=_skin_quality(int(getattr(job.info, "stattrak", -1))),
                        soc_bind=True,
                    )
                except Exception:  # noqa: BLE001
                    pass
        self._inject_knife_attrs(job.weapon, job.info)
        hud = self._resolve_hud_weapon(pawn, job.weapon)
        mask = _mesh_mask(job.info.paint_kit, True)
        # Model dao vừa SetModel: DLL sẽ bỏ mesh/UpdateSkin (0xFB) — chờ warm.
        if time.time() < getattr(self, "_knife_visual_ready_at", 0.0):
            return False
        if self._preload_blocks_knife_updateskin(job.weapon):
            self._mark_knife_skin_done(job.weapon, int(job.info.target_def_index or 0))
            app_log.info(
                f"Nerv dao finish memory-only (plan B): 0x{job.weapon:X} "
                f"def={job.info.target_def_index} paint={job.info.paint_kit}",
            )
            return True
        if not self.dll.wait_idle(0.0):
            return False  # SetModel chưa xong — retry tick sau (không spin)
        # mode=2 hud=0 = treo FSN (crash 03:13) — đang cầm dao thì hud phải có.
        if _REQUIRE_HUD_AFTER_RESPAWN and not hud:
            return False
        # Mesh do DLL trên game thread (đảo mask). Ghi field ở đây = vfunc no-op.
        ok = self.dll.rebuild_nerv(
            job.weapon, hud or 0, mask,
            rebuild_mode=2,
            subclass_def=job.info.target_def_index,
            paint_kit=job.info.paint_kit,
            seed=int(job.info.seed or 0),
            wear=float(job.info.wear or 0.001),
            attr_vector=job.weapon + self.off.weapon_attribute_vector,
            wait=False,
            timeout=0.1,
        )
        if ok:
            tag = "inv-soc+UpdateSkin" if self._inv_ready() else "UpdateSkin"
            app_log.info(
                f"Nerv dao finish {tag}: 0x{job.weapon:X} "
                f"def={job.info.target_def_index} paint={job.info.paint_kit}"
                + (f" hud=0x{hud:X}" if hud else " (no-hud)")
            )
            if hud:
                self._knife_hud_ptr[job.weapon] = hud
            # Chỉ queue mode2 — DONE/hard-cut khi FSN idle (caller verify).
            # Trước: add DONE ngay khi enqueue → hard-idle mid-UpdateSkin.
        return bool(ok)

    def _refresh_knife_hud(self, pawn: int, job: _ApplyJob) -> bool:
        """World dao đã SetModel — mesh/UpdateSkin viewmodel mới (sau chết / Q).

        Mode1 không SetModel viewmodel (crash Q).
        """
        if not pawn or not job or not self._dll_mode() or not self.dll:
            return False
        if self._dll_ipc_busy() or self._death_locked:
            return False
        if not _pawn_alive(self.mem, self.off, pawn):
            return False
        now = time.time()
        if (now - float(getattr(self, "_knife_hud_at", 0.0) or 0.0)) < _HUD_REFRESH_GAP_SEC:
            return False
        hud = self._resolve_hud_weapon(pawn, job.weapon)
        if not hud or not self._hud_safe_for_rebuild(pawn, job.weapon, hud):
            return False
        if int(self._knife_hud_ptr.get(job.weapon, 0) or 0) == hud:
            return False
        path = self._knife_model_for(job.info) or ""
        if path and model_path_matches(self.mem, hud, path):
            self._knife_hud_ptr[job.weapon] = hud
            return False
        ok = self._dll_finish_knife_skin(pawn, job)
        if ok:
            self._knife_hud_at = now
            if hud:
                self._knife_hud_ptr[job.weapon] = hud
        return bool(ok)

    def _try_knife_dll_once(self, pawn: int, active_weapon: int) -> bool:
        """Phase A SetModel → Phase B UpdateSkin.
        Jul 8 praise: SetModel dao ưu tiên (không nhường pendR súng)."""
        if self._team_intro:
            return False
        if (
            _DISABLE_KNIFE_DLL_REBUILD
            or self._gun_dll_memory_only
            or not self._dll_ops_allowed()
            or not self._life_loaded
            or self._busy
            or self._death_locked
        ):
            return False
        if time.time() < self._gun_dll_block_until:
            return False
        if not _pawn_alive(self.mem, self.off, pawn):
            return False
        if not self.cfg.enable_knife or not self.cfg.any_knife():
            return False
        if self._life_started_at and (time.time() - self._life_started_at) < _KNIFE_AFTER_RESPAWN_SEC:
            return False
        if time.time() < self._knife_fail_until:
            return False
        if time.time() < self._team_change_quiet_until:
            # Chỉ dao+găng: găng đã tách — không quiet chặn dao.
            if not self._knife_glove_only():
                return False
        # mode1 hang / inflight — đừng queue SetModel lần 2 (050538).
        if self._abort_hung_knife_setmodel():
            return False
        if active_weapon and self._knife_setmodel_inflight(active_weapon):
            return False
        # mode1 xong (IPC idle) → clear hang tracker.
        if self._knife_setmodel_at > 0 and not self._dll_ipc_busy():
            self._knife_setmodel_at = 0.0
            self._knife_setmodel_weapon = 0
        # Đổi phe: đợi Attr/Body settle — mode7 ngay sau mode4 = crash 184718.
        # Chỉ dao+găng: găng xong trước → không team gate / không vm settle.
        if not self._knife_glove_only() and time.time() < self._team_knife_gate_until:
            event_trace.emit_block(
                "knife_team_gate",
                left_ms=int((self._team_knife_gate_until - time.time()) * 1000),
            )
            return False
        # Găng chưa xong (KG) hoặc Body đang bay — đừng SetModel.
        if self._glove_body_blocks_knife():
            return False
        # VM đang deploy (vừa Q dao) — SetModel lúc này = crash 034458.
        # Scene node chưa sẵn — retry tick sau (không wall-clock 250ms).
        if not self._scene_node_ready(active_weapon or 0):
            event_trace.emit_block("knife_scene_wait", weapon=active_weapon)
            return False
        vm_settle = self._knife_vm_settle_sec(active_weapon or 0)
        if (
            vm_settle > 0.0
            and self._hold_confirm_at
            and self._hold_confirm_weapon == (active_weapon or 0)
            and (time.time() - self._hold_confirm_at) < vm_settle
        ):
            event_trace.emit_block(
                "knife_vm_settle",
                left_ms=int(
                    (vm_settle - (time.time() - self._hold_confirm_at)) * 1000
                ),
            )
            return False

        # Jul 8: SetModel dao ƯU TIÊN — không nhường IPC cho pendR súng
        # (nhường → dao không bao giờ SetModel, soft gun re-inject crash).
        if not self._dll_safe_for_cmd(cosmetic=True, knife=True):
            # Held dao: thử idle 0 — đừng chờ gap dài.
            if self._dll_ipc_busy():
                return False
            if not self._dll_cmd_gap_ok_held():
                return False
            if not self._dll_wait_idle(0.0):
                return False

        # CHỈ active_weapon thật — KHÔNG fallback knife inventory (crash 00:22).
        if not active_weapon:
            return False
        aw_def = self._read_def(active_weapon)
        if not _is_knife_def(aw_def, self.knife_defs):
            return False

        # Đang cầm dao → SetModel đúng entity đang cầm (không lấy pending inventory khác).
        knife_w = active_weapon
        if not _weapon_entity_valid(self.mem, self.off, knife_w):
            return False
        # Chỉ skip world SetModel khi CÙNG ptr đã DONE — HUD có thể mới sau chết/Q.
        if knife_w in self._knife_dll_done_weapons:
            self._knife_finish_pending = 0
            self._knife_dll_pending = 0
            job_hud = self._knife_job(knife_w, self.m_last_team)
            if not job_hud:
                return False
            act = int(aw_def or 0)
            # Engine reset dao default (42/59) sau round — SetModel world lại.
            # Không soi path world mỗi Q (node tạm thiếu = SetModel storm / crash).
            if act in (42, 59):
                self._knife_dll_done_weapons.discard(knife_w)
                self._knife_setmodel_done.discard(knife_w)
                self._knife_dll_done = False
                self._knife_hud_ptr.pop(knife_w, None)
                self._knife_setmodel_queued = 0
                self._knife_dll_pending = knife_w
            else:
                return self._refresh_knife_hud(pawn, job_hud)

        pending_fin = self._knife_finish_pending == knife_w

        # Chỉ dao+găng: KHÔNG paint/def trước SetModel (crash). Có súng: paint sớm.
        if (
            not self._knife_glove_only()
            and not pending_fin
            and not self._held_paint_ok(knife_w, is_knife=True, team=self.m_last_team)
        ):
            job0 = self._knife_job(knife_w, self.m_last_team)
            if job0:
                try:
                    self.mem.write_i32(knife_w + self.off.m_nFallbackPaintKit, job0.info.paint_kit)
                    self.mem.write_i32(
                        knife_w + self.off.item_definition_index,
                        job0.info.target_def_index,
                    )
                    self._bust_def_cache(knife_w)
                except Exception:  # noqa: BLE001
                    return False
            else:
                return False

        job = self._knife_job(knife_w, self.m_last_team)
        if not job:
            return False
        if not _pawn_alive(self.mem, self.off, pawn):
            return False
        if not self._knife_model_for(job.info):
            app_log.warn("Nerv dao: thiếu knife_model_path")
            return False

        holding = True  # active_weapon đã xác nhận là dao
        target_def = job.info.target_def_index
        act_now = self._read_def(knife_w)
        # CHỈ skip SetModel khi ĐÃ SetModel thật trên CÙNG ptr.
        # Không dùng skin_done_defs sau memory-write def (immediate → act=507 nhưng
        # model vẫn default → bỏ SetModel = dao vanilla, log 16:25).
        if (
            not pending_fin
            and knife_w in self._knife_setmodel_done
            and self._knife_model_done_def == target_def
            and act_now == target_def
            and knife_w in self._knife_dll_done_weapons
        ):
            self._knife_finish_pending = 0
            self._knife_dll_pending = 0
            self._knife_mode2_sent = False
            return False
        # Gap: finish nhanh; SetModel (59→507) chậm hơn chống churn mỗi Q.
        # Chỉ dao+găng: 0.45s trùng cửa DLL bỏ mode2 ngay sau SetModel.
        # Gap 0 làm trigger gọi SetModel mỗi tick (log 210326).
        if self._knife_glove_only():
            gap = 0.45
        else:
            gap = _KNIFE_SWITCH_GAP if pending_fin else max(_KNIFE_SWITCH_GAP, _KNIFE_SETMODEL_GAP_SEC)
        if gap > 0.0 and time.time() - self._last_knife_apply < gap:
            return False

        self._busy = True
        try:
            if pending_fin:
                # Finish chỉ hợp lệ sau SetModel FSN OK — queue ≠ thành công (0xFB).
                if self._dll_ipc_busy():
                    if self._abort_hung_knife_setmodel():
                        return False
                    return False
                if knife_w not in self._knife_setmodel_done:
                    queued = int(getattr(self, "_knife_setmodel_queued", 0) or 0)
                    if queued == knife_w and self._dll_last_apply_ok():
                        self._knife_setmodel_done.add(knife_w)
                        self._knife_setmodel_queued = 0
                        self._knife_model_done_def = target_def
                    else:
                        # Mode1 bị bỏ (0xFB). Không rơi xuống SetModel cùng tick.
                        self._knife_finish_pending = 0
                        self._knife_mode2_sent = False
                        self._knife_setmodel_queued = 0
                        self._knife_fail_until = time.time() + 0.45
                        return False
                if knife_w in self._knife_setmodel_done:
                    self._knife_setmodel_at = 0.0
                    self._knife_setmodel_weapon = 0
                    # Mode2/7 paint ĐÃ gửi → chỉ chốt DONE khi FSN idle.
                    # BUG cũ: chốt DONE ngay sau SetModel (<2.5s) → dao không paint.
                    if self._knife_mode2_sent:
                        if not self._dll_last_apply_ok():
                            # DLL bỏ lệnh (model warm / entity stale) — gửi lại,
                            # không đánh DONE (dao sẽ mất paint vĩnh viễn).
                            self._knife_mode2_sent = False
                            return False
                        self._knife_finish_pending = 0
                        self._knife_dll_pending = 0
                        self._mark_knife_skin_done(knife_w, target_def)
                        return True
                    ok = self._dll_finish_knife_skin(pawn, job)
                    self._last_knife_apply = time.time()
                    if not ok:
                        return False
                    self._mark_dll_cmd()
                    self._knife_mode2_sent = True
                    # Mode2 vừa enqueue — giữ finish_pending tới FSN idle rồi mới DONE.
                    if self._dll_ipc_busy():
                        self._knife_finish_pending = knife_w
                        self._knife_dll_pending = 0
                        return True
                    if not self._dll_last_apply_ok():
                        self._knife_mode2_sent = False
                        self._knife_finish_pending = knife_w
                        return False
                    self._knife_finish_pending = 0
                    self._knife_dll_pending = 0
                    self._mark_knife_skin_done(knife_w, target_def)
                    return True

            # Cùng ptr đã SetModel THẬT trong life → chỉ finish khi ĐANG CẦM dao.
            # Không dùng spawn-prep memory (log 01:08 finish-only → vanilla).
            if (
                holding
                and knife_w in self._knife_setmodel_done
                and self._knife_model_done_def == target_def
                and knife_w == self._last_knife_weapon
                and knife_w not in self._knife_dll_done_weapons
            ):
                if self._dll_ipc_busy():
                    return False
                self._knife_setmodel_at = 0.0
                self._knife_setmodel_weapon = 0
                if self._dll_finish_knife_skin(pawn, job):
                    self._mark_dll_cmd()
                    self._last_knife_apply = time.time()
                    self._knife_mode2_sent = True
                    if self._dll_ipc_busy():
                        self._knife_finish_pending = knife_w
                        self._knife_dll_pending = 0
                        return True
                    if not self._dll_last_apply_ok():
                        self._knife_mode2_sent = False
                        self._knife_finish_pending = knife_w
                        return False
                    self._knife_finish_pending = 0
                    self._knife_dll_pending = 0
                    self._mark_knife_skin_done(knife_w, target_def)
                    app_log.info(
                        f"Nerv dao skin nhanh: 0x{knife_w:X} def={target_def} (bỏ SetModel)",
                    )
                    return True
                return False

            if not holding:
                return False
            if self._knife_finish_pending == knife_w and knife_w in self._knife_setmodel_done:
                return False

            # Nhường IPC (Body/gun) — không wait_idle 2s (flash default dao).
            # Chỉ dao+găng: đợi Body/idle — không cancel mode3, không clear sticky.
            if self._knife_glove_only():
                if self._glove_body_blocks_knife():
                    return False
                pending_m, mode_m = self._ipc_mode_pending()
                if pending_m and mode_m == 3:
                    event_trace.emit_block("knife_setmodel_wait_body")
                    return False
                # Tắt SOC sticky trước SetModel (nếu còn từ soft-leave/spawn).
                if self._soc_sticky_armed():
                    try:
                        if not self._dll_ipc_busy():
                            self._clear_andromeda_soc()
                    except Exception:  # noqa: BLE001
                        pass
                    if self._soc_sticky_armed() or self._dll_ipc_busy():
                        event_trace.emit_block("knife_wait_soc_sticky")
                        return False
                if not self._dll_wait_idle(0.0):
                    return False
            else:
                self._yield_ipc_for_held(why="knife_setmodel")
                if not self._dll_wait_idle(0.0):
                    return False
            if not _pawn_alive(self.mem, self.off, pawn):
                return False
            if not _weapon_entity_valid(self.mem, self.off, knife_w):
                return False
            aw_now = int(getattr(self, "_tick_active", 0) or 0) or (
                get_active_weapon(self.mem, self.off, pawn) or 0
            )
            if aw_now and aw_now != knife_w:
                return False
            # Chỉ dao+găng: găng đã xong — đừng quiet Body / sticky (đụng FSN).
            if not self._knife_glove_only():
                self._glove_body_quiet_until = (
                    time.time() + self._glove_quiet_after_knife_sec()
                )
                self._clear_dll_sticky()
            model_path = self._knife_model_for(job.info)
            if not model_path:
                app_log.warn("Nerv dao: thiếu knife_model_path")
                return False

            ok = self._dll_render_knife(pawn, job, need_hud=False, wait=False)
            self._last_knife_apply = time.time()
            if not ok:
                return False
            self._mark_dll_cmd()
            self._knife_setmodel_queued = knife_w
            self._knife_finish_pending = knife_w
            self._knife_mode2_sent = False
            self._knife_visual_ready_at = time.time() + _KNIFE_MODEL_WARM_SEC
            self._last_knife_weapon = knife_w
            self._knife_dll_pending = knife_w
            self._knife_setmodel_at = time.time()
            self._knife_setmodel_weapon = knife_w
            app_log.info(
                f"Nerv dao SetModel: 0x{knife_w:X} def={target_def} "
                f"paint={job.info.paint_kit} path={model_path} (finish sau idle)",
            )
            self._crumb(
                f"knife_setmodel w=0x{knife_w:X} def={target_def} paint={job.info.paint_kit}"
            )
            return True
        finally:
            self._busy = False

    def _knife_needs_memory(self, weapon: int, team: int) -> bool:
        if weapon not in self._knife_applied:
            return True
        cur = self._read_def(weapon)
        # Dao mặc định CT=42 / T=59 — luôn ép memory (log 025045 p=0).
        if cur in (0, 42, 59):
            return True
        info = self._knife_info(team)
        if info and cur and cur != int(info.target_def_index):
            return True
        try:
            if self._read_paint(weapon) <= 0:
                return True
        except Exception:  # noqa: BLE001
            return True
        return not self._held_paint_ok(weapon, is_knife=True, team=team)

    def _prep_knife_on_spawn(
        self, pawn: int, weapons: list[int], steam_id: int, active_weapon: int,
    ) -> None:
        """Spawn: chỉ memory dao — KHÔNG SetModel inventory (treo mode1 = crash 23:01).

        SetModel chạy khi rút dao (_try_knife_dll_once + holding).
        """
        if not self.cfg.enable_knife or not self.cfg.any_knife():
            return
        knife_w = 0
        for w in weapons:
            if _is_knife_def(self._read_def(w), self.knife_defs):
                knife_w = w
                break
        if not knife_w:
            return
        info = self._knife_info(self.m_last_team)
        if not info:
            return
        holding = bool(
            active_weapon
            and (
                active_weapon == knife_w
                or _is_knife_def(self._read_def(active_weapon), self.knife_defs)
            )
        )
        # Chỉ dao+găng: SetModel trước — không paint memory lúc spawn.
        if self._knife_glove_only():
            self._knife_pending = knife_w
            self._knife_finish_pending = 0
            self._knife_mode2_sent = False
            self._knife_dll_done_weapons.discard(knife_w)
            self._knife_setmodel_done.discard(knife_w)
            self._knife_dll_done = False
            self._knife_model_done_def = 0
            app_log.info(
                f"Nerv dao spawn-prep SetModel-first: 0x{knife_w:X} "
                f"def={info.target_def_index}",
            )
            # Defindex dao (butterfly/karambit). Không SetModel/paint — KG SetModel lúc rút.
            try:
                self.mem.write_i32(
                    knife_w + self.off.item_definition_index,
                    int(info.target_def_index),
                )
                self._bust_def_cache(knife_w)
            except Exception:  # noqa: BLE001
                pass
            if holding and self._kg_gloves_ready:
                self._knife_dll_pending = knife_w
                if (
                    not self._glove_body_blocks_knife()
                    and not self._gun_dll_memory_only
                    and self._dll_ops_allowed()
                ):
                    self._try_knife_dll_once(pawn, active_weapon)
            else:
                self._knife_dll_pending = knife_w if holding else 0
            return
        try:
            apply_knife_nerv(
                self.mem, self.off, knife_w, info, steam_id, self.attr_cache,
                dll_mode=False, swap_model=True, inject_attrs=False,
                inventory_item_id=self._soc_item_id(info.target_def_index, self.m_last_team),
            )
            self._bust_def_cache(knife_w)
            mask = _mesh_mask(info.paint_kit, True)
            self._write_mesh_safe(pawn, knife_w, mask, touch_hud=False)
        except Exception as exc:  # noqa: BLE001
            app_log.warn(f"Nerv dao spawn memory: {exc}")
            return
        self._knife_applied.add(knife_w)
        self._held_ok.add(knife_w)
        self._knife_pending = knife_w
        self._knife_finish_pending = 0
        self._knife_mode2_sent = False
        self._knife_dll_done_weapons.discard(knife_w)
        self._knife_setmodel_done.discard(knife_w)
        self._knife_dll_done = False
        self._knife_model_done_def = 0
        app_log.info(
            f"Nerv dao spawn-prep: 0x{knife_w:X} "
            f"def={info.target_def_index} paint={info.paint_kit}"
        )
        if holding:
            self._knife_dll_pending = knife_w
            if not self._gun_dll_memory_only and self._dll_ops_allowed():
                self._try_knife_dll_once(pawn, active_weapon)
        else:
            self._knife_dll_pending = 0

    def _apply_knife_immediate(
        self, pawn: int, weapon: int, steam_id: int, team: int,
    ) -> bool:
        """Khi vừa rút dao: ghi memory ngay để không thấy dao mặc định.

        Chỉ dao+găng: KHÔNG paint trước SetModel — chỉ arm pending (paint ở finish).
        """
        if not weapon or not _pawn_alive(self.mem, self.off, pawn):
            return False
        # Ptr đã DONE life này — chỉ skip nếu paint/def vẫn đúng.
        if weapon in self._knife_dll_done_weapons:
            if not self._knife_needs_memory(weapon, team):
                return False
            # Game reset paint/def=42 — phải memory + SetModel lại.
            self._knife_dll_done_weapons.discard(weapon)
            self._knife_setmodel_done.discard(weapon)
            self._knife_dll_done = False
            self._knife_dll_pending = weapon
        job = self._knife_job(weapon, team)
        if not job:
            return False
        target_def = job.info.target_def_index
        # Đã SetModel thật trên ptr này → chỉ finish UpdateSkin, không discard.
        if (
            weapon in self._knife_setmodel_done
            and self._knife_model_done_def == target_def
        ):
            if weapon not in self._knife_dll_done_weapons:
                self._knife_finish_pending = weapon
                self._knife_dll_pending = 0
            return False
        # Chỉ dao+găng: SetModel trước — đừng ghi paint/def memory sớm.
        # Đừng xóa finish đang chờ mode2 (needs_memory vẫn true vì paint=0).
        if self._knife_glove_only() and weapon not in self._knife_setmodel_done:
            if (
                self._knife_finish_pending == weapon
                or int(getattr(self, "_knife_setmodel_queued", 0) or 0) == weapon
            ):
                return False
            self._knife_dll_pending = weapon
            self._knife_pending = 0
            self._knife_mode2_sent = False
            self._knife_dll_done_weapons.discard(weapon)
            self._knife_model_done_def = 0
            app_log.info(
                f"Nerv dao arm SetModel-first: 0x{weapon:X} "
                f"def={job.info.target_def_index}",
            )
            return True
        try:
            apply_knife_nerv(
                self.mem, self.off, job.weapon, job.info, steam_id, self.attr_cache,
                dll_mode=False, swap_model=True, inject_attrs=False,
                inventory_item_id=self._soc_item_id(
                    job.info.target_def_index, self.m_last_team,
                ),
            )
            self._bust_def_cache(job.weapon)
            mask = _mesh_mask(job.info.paint_kit, True)
            self._write_mesh_safe(pawn, job.weapon, mask, touch_hud=False)
            self._knife_applied.add(weapon)
            self._held_ok.add(weapon)
            self._last_knife_weapon = weapon
            self._knife_pending = 0
            self._knife_dll_pending = weapon
            self._knife_finish_pending = 0
            self._knife_mode2_sent = False
            # Chỉ discard DONE nếu chưa từng SetModel trên ptr này.
            if weapon not in self._knife_setmodel_done:
                self._knife_dll_done_weapons.discard(weapon)
                self._knife_model_done_def = 0
            app_log.info(
                f"Nerv dao immediate: 0x{weapon:X} "
                f"def={job.info.target_def_index} paint={job.info.paint_kit}",
            )
            return True
        except Exception as exc:  # noqa: BLE001
            app_log.warn(f"Nerv dao immediate lỗi 0x{weapon:X}: {exc}")
            return False

    def _arm_knife_pending(self, weapons: list[int], active_weapon: int) -> None:
        """Sau spawn: tìm entity dao trong inventory để apply ngay khi rút dao."""
        if not self.cfg.enable_knife or not self.cfg.any_knife():
            return
        knife_w = 0
        for w in weapons:
            if _is_knife_def(self._read_def(w), self.knife_defs):
                knife_w = w
                break
        if not knife_w:
            return
        if knife_w in self._knife_applied:
            return
        self._knife_pending = knife_w
        if active_weapon and _is_knife_def(self._read_def(active_weapon), self.knife_defs):
            self._knife_spawn_defer = active_weapon
        app_log.info(
            f"Nerv dao: chờ apply 0x{knife_w:X} "
            f"(cầm={'dao' if (active_weapon == knife_w) else 'súng'})",
        )

    def _mark_spawn_knife(self, active_weapon: int) -> None:
        if (
            active_weapon
            and self.cfg.enable_knife
            and _is_knife_def(self._read_def(active_weapon), self.knife_defs)
        ):
            self._knife_spawn_defer = active_weapon
        else:
            self._knife_spawn_defer = 0

    def _early_held_paint(self, pawn: int, weapon: int, team: int) -> bool:
        """Ghi paint/mesh NGAY khi entity xuất hiện — trước HUD/UpdateSkin.

        Gồm CẢ DAO (log 025045: đổi phe Knife d=42 p=0 CHỜ = flash default).
        """
        if not pawn or not weapon or self._death_locked:
            return False
        if self._gun_dll_memory_only and self._death_locked:
            return False
        def_i = self._read_def(weapon)
        if not def_i:
            return False
        steam = self._steam_id_fast() or self._steam_id()
        # Dao: chỉ dao+găng → SetModel trước (không early paint).
        if _is_knife_def(def_i, self.knife_defs) or def_i in (42, 59):
            if self._knife_glove_only() and weapon not in self._knife_setmodel_done:
                self._knife_dll_pending = weapon
                return False
            if not self._knife_needs_memory(weapon, team):
                return False
            try:
                ok = self._knife_memory_sticky(
                    pawn, weapon, steam, team, active_weapon=weapon,
                )
                if ok:
                    app_log.info(
                        f"Nerv early knife paint: def→"
                        f"{self._read_def(weapon)} 0x{weapon:X}",
                    )
                return bool(ok)
            except Exception:  # noqa: BLE001
                return False
        if not _is_holdable_gun(def_i, self.knife_defs):
            return False
        job = self._job_for_gun(weapon, team)
        if not job:
            return False
        if self._paint_matches(weapon, job.info.paint_kit):
            self._applied.add(weapon)
            return False
        try:
            self._write_gun_memory(
                pawn, job, steam,
                inject_attrs=False, held=True,
            )
            self._applied.add(weapon)
            self._held_ok.add(weapon)
            self._expected_paint[weapon] = job.info.paint_kit
            app_log.info(
                f"Nerv early {'inv-soc' if self._inv_ready() else 'paint'}: "
                f"def={def_i} paint={job.info.paint_kit} "
                f"id={self._soc_item_id(def_i, team)} 0x{weapon:X}",
            )
            return True
        except Exception:  # noqa: BLE001
            return False

    def _knife_memory_sticky(
        self,
        pawn: int,
        weapon: int,
        steam_id: int,
        team: int,
        *,
        active_weapon: int = 0,
    ) -> bool:
        """Chỉ ghi paint/def memory — không arm SetModel trừ khi đang cầm dao.

        Plan B: giống loadout đã gắn; tránh knife_dll_pending → HOT poll + lag.
        """
        if not weapon or not pawn:
            return False
        if not _pawn_alive(self.mem, self.off, pawn):
            return False
        info = self._knife_info(team)
        if not info or info.paint_kit <= 0:
            return False
        # KG: cấm paint/def trước SetModel (paint∩mode1 = crash).
        if (
            self._knife_glove_only()
            and weapon not in self._knife_setmodel_done
        ):
            holding = bool(
                active_weapon
                and (
                    active_weapon == weapon
                    or _is_knife_def(self._read_def(active_weapon), self.knife_defs)
                )
            )
            if holding:
                self._knife_dll_pending = weapon
            return False
        try:
            apply_knife_nerv(
                self.mem, self.off, weapon, info, steam_id, self.attr_cache,
                dll_mode=False, swap_model=True, inject_attrs=False,
                inventory_item_id=self._soc_item_id(info.target_def_index, team),
            )
            self._bust_def_cache(weapon)
            mask = _mesh_mask(info.paint_kit, True)
            self._write_mesh_safe(pawn, weapon, mask, touch_hud=False)
        except Exception:  # noqa: BLE001
            return False
        self._knife_applied.add(weapon)
        self._held_ok.add(weapon)
        holding = bool(
            active_weapon
            and (
                active_weapon == weapon
                or _is_knife_def(self._read_def(active_weapon), self.knife_defs)
            )
        )
        if holding and weapon not in self._knife_setmodel_done:
            self._knife_dll_pending = weapon
        return True

    def _sticky_loadout_paint(
        self, pawn: int, weapons: list[int], active_weapon: int, team: int,
    ) -> int:
        """Plan B ARMED: ghi lại paint kit mỗi tick (0ms) — giống skin loadout đã gắn.

        Game hay reset fallback sau đổi phe / Q / respawn. Không gọi DLL.
        """
        if not pawn or self._death_locked:
            return 0
        # KG hard-idle: không walk bag — chỉ wake path mới paint.
        if self._knife_glove_only() and self._life_settled_at > 0:
            return 0
        steam = self._steam_id_fast() or 0
        n = 0
        seen: set[int] = set()
        guns_on = self._guns_enabled()
        for w in ([active_weapon] if active_weapon else []) + list(weapons or []):
            if not w or w in seen:
                continue
            seen.add(w)
            try:
                def_i = self._read_def(w)
            except Exception:  # noqa: BLE001
                continue
            # Dao mặc định 42/59 vẫn cần sticky dù tag "knife".
            if not def_i and w != active_weapon:
                continue
            if _is_knife_def(def_i, self.knife_defs) or def_i in (42, 59):
                if self._knife_needs_memory(w, team):
                    try:
                        if self._knife_memory_sticky(
                            pawn, w, steam, team, active_weapon=active_weapon,
                        ):
                            n += 1
                    except Exception:  # noqa: BLE001
                        pass
                continue
            if not guns_on:
                continue
            if not def_i or not _is_holdable_gun(def_i, self.knife_defs):
                continue
            job = self._job_for_gun(w, team)
            if not job:
                continue
            if self._paint_matches(w, job.info.paint_kit):
                continue
            try:
                self._write_gun_memory(
                    pawn, job, steam, inject_attrs=False, held=(w == active_weapon),
                )
                self._applied.add(w)
                self._expected_paint[w] = job.info.paint_kit
                n += 1
            except Exception:  # noqa: BLE001
                pass
        return n

    def _soft_bag_fallback_repair(
        self, pawn: int, weapons: list[int], active_weapon: int, team: int,
    ) -> int:
        """Inv quiet: ghi fallback+identity cho súng trong bag nếu paint lệch — không DLL.

        Active do FSN sticky giữ; bag chỉ soft-write thưa (2s) để giảm revert sau round.
        """
        if not pawn or self._death_locked or not weapons:
            return 0
        # Chỉ dao+găng: không soft-repair cả bag (RPM storm khi settled).
        if self._knife_glove_only():
            return 0
        steam = self._steam_id_fast() or 0
        n = 0
        for w in weapons:
            if not w or w == active_weapon:
                continue
            try:
                def_i = self._read_def(w)
            except Exception:  # noqa: BLE001
                continue
            if not def_i:
                continue
            info = None
            if _is_knife_def(def_i, self.knife_defs) or def_i in (42, 59):
                info = self._knife_info(team)
            elif _is_holdable_gun(def_i, self.knife_defs):
                info = self._gun_info(def_i, team)
            if not info or int(info.paint_kit or 0) <= 0:
                continue
            if self._paint_matches(w, info.paint_kit):
                continue
            try:
                from weapon_apply import apply_skin_nerv, apply_knife_nerv
                if _is_knife_def(def_i, self.knife_defs) or def_i in (42, 59):
                    # KG: không paint dao trước SetModel.
                    if (
                        self._knife_glove_only()
                        and w not in self._knife_setmodel_done
                    ):
                        continue
                    apply_knife_nerv(
                        self.mem, self.off, w, info, steam, self.attr_cache,
                        dll_mode=False, swap_model=False, inject_attrs=False,
                        inventory_item_id=self._soc_item_id(
                            int(info.target_def_index or def_i), team,
                        ),
                    )
                else:
                    apply_skin_nerv(
                        self.mem, self.off, w, info, steam, self.attr_cache,
                        dll_mode=False, inject_attrs=False,
                        inventory_item_id=self._soc_item_id(def_i, team),
                    )
                self._expected_paint[w] = info.paint_kit
                n += 1
            except Exception:  # noqa: BLE001
                pass
        return n

    def _spawn_load(
        self, pawn: int, weapons: list[int], steam_id: int, active_weapon: int, team: int,
    ) -> bool:
        if self._busy or self._life_loaded:
            return False
        event_trace.mark("spawn_load")
        event_trace.emit(
            "SPAWN", "load_begin",
            since_mark="match",
            pawn=pawn, weps=len(weapons or []),
            active=int(active_weapon or 0), team=team,
        )
        # Re-Equip: chỉ xếp hàng 1 lần/life — KHÔNG maybe_maintain ở đây
        # (wait_idle + mode 8/10 block tới ~2s → pawn/weapon stale → crash SetModel).
        try:
            inv = getattr(self, "_inv_loadout", None)
            if inv is not None and hasattr(inv, "on_spawn"):
                if not getattr(self, "_spawn_reequip_armed", False):
                    self._spawn_reequip_armed = True
                    inv.on_spawn()
        except Exception as exc:  # noqa: BLE001
            app_log.warn(f"InventoryLoadout on_spawn: {exc}")

        # Active loadout chỉ merge khi THẬT sự đang cầm (services + owner).
        # Trước: merge active sai → jobs=[AWP] dù user cầm súng khác (log 10:14).
        weps = list(weapons) if weapons else []
        if (
            self._guns_enabled()
            and active_weapon
            and active_weapon not in weps
        ):
            try:
                svc = _weapons_from_pawn_services(self.mem, self.off, pawn)
                aw_now = get_active_weapon(self.mem, self.off, pawn)
                if (
                    active_weapon == aw_now
                    and active_weapon in svc
                    and _is_holdable_gun(self._read_def(active_weapon), self.knife_defs)
                ):
                    weps.append(active_weapon)
            except Exception:  # noqa: BLE001
                pass

        scan = (
            "kg"
            if self._knife_glove_only()
            else self._weapon_scan(weps, team)
        )
        jobs = self._collect_gun_jobs(weps, steam_id, team) if self._guns_enabled() else []
        if not jobs:
            grace_age = (
                time.time() - self._spawn_grace_at if self._spawn_grace_at else 0.0
            )
            # Inventory native: SOCache đã Equip từ hub — không chờ túi đủ súng.
            # CS2 load material khi spawn/rút, bind tay cầm ở dưới.
            if (
                self._guns_enabled()
                and not self._inv_ready()
                and self._has_pending_gun_skins(weps, team)
            ):
                if grace_age < _SPAWN_WAIT_GUNS_SEC:
                    if grace_age < 0.5 or int(grace_age * 2) % 4 == 0:
                        app_log.info(
                            f"Nerv spawn scan: {scan} "
                            f"loadout={sorted(self.cfg.gun_defs())} jobs=0",
                        )
                    event_trace.emit_throttled(
                        "spawn_wait",
                        "SPAWN", "wait_guns",
                        every_sec=0.5,
                        scan=scan, grace=round(grace_age, 2),
                    )
                    return False
                app_log.warn(
                    f"Nerv spawn: timeout {grace_age:.1f}s — {scan} "
                    f"(loadout def={sorted(self.cfg.gun_defs())})",
                )
                event_trace.emit(
                    "SPAWN", "wait_timeout", scan=scan, grace=round(grace_age, 2),
                )
            elif self._knife_glove_only():
                app_log.info(
                    f"Nerv spawn: chỉ dao+găng — bỏ wait/apply súng ({scan})",
                )
                event_trace.emit("SPAWN", "knife_glove_only", scan=scan)
                self._purge_gun_pipeline(why="spawn_knife_glove_only")
            elif self._inv_ready():
                app_log.info(
                    f"Nerv spawn: inventory native — bind tay cầm, "
                    f"CS2 load material ({scan})",
                )
                event_trace.emit("SPAWN", "inventory_native", scan=scan)
            else:
                app_log.info(
                    f"Nerv spawn: {scan} — chưa có súng loadout, chờ nhặt/mua",
                )
                event_trace.emit("SPAWN", "no_loadout", scan=scan)
            self._life_loaded = True
            self._awaiting_respawn = False
            self._death_locked = False
            self._post_death_until = 0.0
            self._gun_dll_memory_only = False
            # Rematch: bỏ quiet dài từ leave — găng/SetBodyGroup cần chạy.
            now = time.time()
            if self._dll_quiet_until > now:
                self._dll_quiet_until = now
            if self._regen_blocked_until > now:
                self._regen_blocked_until = now
            if self._render_fail_until > now:
                self._render_fail_until = now
            if self._gun_dll_block_until > now:
                self._gun_dll_block_until = now
            try:
                if self.dll and self.dll.frozen:
                    self.dll.set_freeze(False)
            except Exception:  # noqa: BLE001
                pass
            self._cosmetic_block_until = now + _COSMETIC_AFTER_SPAWN_SEC
            self._life_started_at = now
            # Life mới không loadout: vẫn reset per-life như nhánh jobs —
            # entity slot bị CS2 tái dùng mà giữ cache cũ = skip Attr/UpdateSkin
            # → skin default khi mua/nhặt súng sau đó.
            self._life_serial += 1
            self._respawn_after_death = False
            self._death_streak = 0
            self._rendered_defs.clear()
            self._gun_attr_done_defs.clear()
            self._rendered_weapons.clear()
            self._visual_done_weapons.clear()
            self._dll_skip_weapons.clear()
            self._soft_render_weapons.clear()
            self._entity_by_def.clear()
            self._expected_paint.clear()
            self._render_inflight_weapon = 0
            self._render_inflight_def = 0
            self._inv_render_queue.clear()
            # Giữ attr_cache — respawn cùng ptr mà xóa = mode 4 lại (crash 215438).
            self._def_cache.clear()
            self._reset_held_state()
            self._hud_cache.clear()
            self._hud_cache_miss_at.clear()
            self._knife_hud_ptr.clear()
            self._gun_hud_ptr.clear()
            self._knife_dll_done = False
            self._knife_dll_done_weapons.clear()
            self._knife_setmodel_done.clear()
            self._knife_setmodel_queued = 0
            self._knife_skin_done_defs.clear()
            self._knife_model_done_def = 0
            self._last_knife_weapon = 0
            self._knife_dll_pending = 0
            self._knife_finish_pending = 0
            self._knife_mode2_sent = False
            # Chỉ dao+găng: GĂNG TRƯỚC — dao sau (tránh Body∩SetModel khi rút dao).
            kg = self._knife_glove_only()
            # DM cùng pawn: Body 1× — xóa ok_pawn mỗi chết = mode3 0→1 (crash 031334).
            need_body = not self._glove_body_done_on_pawn(pawn)
            self._force_glove_body_once = bool(need_body)
            self._glove_pawn = pawn
            self._glove_bootstrapped = True
            self._glove_init_done = False
            self._glove_phase = "done"
            self._glove_body_pending = False
            self._glove_team_fresh = need_body
            if need_body:
                self._glove_body_ok = False
                self._glove_body_sends = 0
            self._glove_body_quiet_until = 0.0
            self._kg_gloves_ready = False
            self._schedule_glove_post_load(require_knife=False)
            self._glove_post_load_at = 0.0
            if kg:
                self._kg_complete_gloves_first(pawn, steam_id)
            self._mark_spawn_knife(active_weapon)
            self._arm_knife_pending(weps, active_weapon)
            # Dao chỉ sau găng ready (prep tự skip SetModel nếu chưa / body gate).
            self._prep_knife_on_spawn(pawn, weps, steam_id, active_weapon)
            if self._guns_enabled():
                self._apply_inventory_guns_memory(
                    pawn, weps, steam_id, team, label="spawn-wait",
                )
            if active_weapon:
                try:
                    d_aw = self._read_def(active_weapon) or 0
                    is_k_aw = bool(
                        d_aw
                        and (
                            _is_knife_def(d_aw, self.knife_defs)
                            or d_aw in (42, 59)
                        )
                    )
                    # KG: không paint/SOC-sticky dao lúc spawn (Body vừa bay → crash rút dao).
                    if not (kg and is_k_aw):
                        self._early_held_paint(pawn, active_weapon, team)
                        if self._inv_ready() and not kg:
                            self._publish_andromeda_soc(active_weapon, team)
                except Exception:  # noqa: BLE001
                    pass
            self._arm_life_hold_trigger(
                why="spawn-wait-kg" if kg else "spawn-wait",
            )
            # Fire dao chỉ khi găng ready VÀ hết body gate.
            if (not kg) or (
                self._kg_gloves_ready and not self._glove_body_blocks_knife()
            ):
                self._tick_hold_trigger(
                    pawn, active_weapon, team, steam_id, known_weapons=weps,
                )
            event_trace.emit(
                "SPAWN", "load_partial",
                since_mark="spawn_load", scan=scan, weps=len(weps),
                knife_glove_only=kg,
                kg_gloves_ready=bool(self._kg_gloves_ready),
            )
            return False

        app_log.info(f"Nerv respawn load — {len(jobs)} súng {scan}")
        event_trace.emit("SPAWN", "jobs", n=len(jobs), scan=scan)

        # Freeze chỉ lúc chết. Respawn = entity mới → unfreeze + cho 1× DLL render.
        after_death = bool(self._respawn_after_death)
        self._gun_dll_memory_only = False
        self._death_streak = 0
        self._death_handled = False
        self._death_locked = False
        self._life_serial += 1
        self._life_loaded = True
        self._awaiting_respawn = False
        self._respawn_after_death = False
        self._post_death_until = 0.0
        try:
            if self.dll and self.dll.frozen:
                self.dll.set_freeze(False)
                self._crumb(
                    f"spawn_load unfreeze after_death={int(after_death)} "
                    f"ipc=[{self.dll.ipc_snapshot()}]",
                    also_log=True,
                )
        except Exception as exc:  # noqa: BLE001
            self._crumb(f"unfreeze exc={exc}", also_log=True)

        # Plan B: memory-paint bag ngay sau unfreeze (live AZ reapply ~29ms).
        if after_death and self._preload and self._preload.enabled:
            try:
                self._preload.on_respawn(
                    self,
                    pawn=pawn,
                    weapons=list(weps or weapons or []),
                    team=int(team or 0),
                    active_weapon=int(active_weapon or 0),
                )
            except Exception as exc:  # noqa: BLE001
                app_log.warn(f"Preload on_respawn: {exc}")

        now = time.time()
        self._life_started_at = now
        # Respawn: UpdateSkin tay cầm ngay (0 delay) — tránh mất skin đến settle.
        dll_delay = 0.0
        self._dll_quiet_until = now + dll_delay
        self._gun_dll_block_until = now + dll_delay
        self._render_fail_until = now + dll_delay
        # CRITICAL: clear death knife-lock — trước đây khóa 60s → SetModel không chạy sau respawn.
        self._knife_fail_until = now + dll_delay
        self._pickup_block_until = now + _PICKUP_AFTER_RESPAWN_SEC
        # Găng/SetBodyGroup — không chặn gun render (cosmetic_block=0).
        self._cosmetic_block_until = now + _COSMETIC_AFTER_SPAWN_SEC
        self._last_active_weapon = active_weapon
        self._last_active_def = self._read_def(active_weapon) if active_weapon else 0
        self._reset_held_state()
        self._knife_dll_done = False
        self._knife_dll_done_weapons.clear()
        self._knife_setmodel_done.clear()
        self._knife_skin_done_defs.clear()
        self._knife_dll_pending = 0
        self._knife_finish_pending = 0
        self._knife_mode2_sent = False
        self._knife_setmodel_queued = 0
        self._knife_hud_ptr.clear()
        self._gun_hud_ptr.clear()
        self._hud_cache.clear()
        self._hud_cache_miss_at.clear()
        self._knife_applied.clear()
        self._knife_model_done_def = 0
        self._last_knife_weapon = 0
        self._rendered_defs.clear()  # entity mới — cần UpdateSkin lại
        self._gun_attr_done_defs.clear()
        self._rendered_weapons.clear()
        self._visual_done_weapons.clear()
        self._dll_skip_weapons.clear()
        self._inv_visual_done.clear()
        self._inv_skin_queued.clear()
        self._soft_render_weapons.clear()
        self._render_inflight_weapon = 0
        self._render_inflight_def = 0
        self._entity_by_def.clear()
        self._pending_render_weapon = 0
        self._pending_render_def = 0
        self._pending_render_retries = 0
        self._last_inv_soft_render = 0.0
        self._inv_render_queue.clear()
        self._glove_post_load_pending = False
        self._glove_post_load_at = 0.0
        # Không xóa attr_cache ở đây. DM tái dùng entity; GameAlloc lại = treo FSN.
        self._def_cache.clear()
        # Memory toàn inventory SAU khi reset per-life state — trước đây chạy trước
        # _reset_held_state nên cờ _held_ok vừa set bị xóa ngay.
        self._apply_inventory_guns_memory(pawn, weps, steam_id, team, label="spawn")
        # Reset glove state TRƯỚC complete — tránh wipe _glove_body_pending sau flush.
        if self._knife_glove_only():
            need_body = not self._glove_body_done_on_pawn(pawn)
            self._force_glove_body_once = bool(need_body)
        else:
            need_body = not self._glove_body_done_on_pawn(pawn)
            self._force_glove_body_once = bool(need_body)
        self._glove_pawn = pawn
        self._glove_bootstrapped = True  # mở cổng súng/dao ngay
        self._glove_init_done = False
        self._glove_phase = "done"
        self._glove_body_pending = False
        self._glove_team_sustain_until = 0.0
        self._glove_team_fresh = need_body
        if need_body:
            self._glove_body_ok = False
            self._glove_body_sends = 0
        self._glove_body_quiet_until = 0.0
        self._kg_gloves_ready = False
        self._schedule_glove_post_load(require_knife=False)
        self._glove_post_load_at = 0.0
        # KG: găng/Body TRƯỚC arm/prep dao (mirror spawn-wait).
        if self._knife_glove_only():
            try:
                self._kg_complete_gloves_first(pawn, steam_id)
            except Exception:  # noqa: BLE001
                pass
        self._mark_spawn_knife(active_weapon)
        self._arm_knife_pending(weps, active_weapon)
        self._prep_knife_on_spawn(pawn, weps, steam_id, active_weapon)
        self._inv_render_queue.clear()
        # Active-first: memory + SOC sticky + queue UpdateSkin ngay cho tay cầm.
        if active_weapon:
            try:
                d0 = self._read_def(active_weapon) or 0
                is_k0 = bool(
                    d0 and (_is_knife_def(d0, self.knife_defs) or d0 in (42, 59))
                )
                kg = self._knife_glove_only()
                # KG + dao: không paint/SOC lúc spawn (Body∩SetModel/SOC = crash).
                if not (kg and is_k0):
                    self._early_held_paint(pawn, active_weapon, team)
                    if self._inv_ready() and not (kg and is_k0):
                        self._publish_andromeda_soc(active_weapon, team)
                if (
                    self._guns_enabled()
                    and d0
                    and _is_holdable_gun(d0, self.knife_defs)
                ):
                    if not self._gun_already_visual_ok(active_weapon, team):
                        self._queue_gun_render(active_weapon, d0, delay=0.0)
                        hud0 = self._resolve_hud_weapon(pawn, active_weapon)
                        if hud0:
                            self._flush_pending_render(
                                pawn, team, active_weapon=active_weapon,
                            )
                elif d0 and is_k0:
                    if kg:
                        # Chỉ arm — SetModel sau găng ready / body gate.
                        self._knife_dll_pending = active_weapon
                    elif self._knife_needs_memory(active_weapon, team):
                        self._apply_knife_immediate(
                            pawn, active_weapon, steam_id, team,
                        )
            except Exception as exc:  # noqa: BLE001
                app_log.warn(f"Nerv spawn held restore: {exc}")
        # Active-first: đếm life → fire tay cầm. KG: chỉ sau găng + hết body gate.
        self._arm_life_hold_trigger(why="sau chết" if after_death else "vào trận")
        if (not self._knife_glove_only()) or (
            self._kg_gloves_ready and not self._glove_body_blocks_knife()
        ):
            self._tick_hold_trigger(
                pawn, active_weapon, team, steam_id, known_weapons=weps,
            )
        held = self._hold_confirm_def or self._last_active_def
        event_trace.emit(
            "SPAWN", "load_done",
            since_mark="spawn_load",
            held=int(held or 0), life=self._life_serial,
            epoch=self._life_epoch, after_death=bool(after_death),
        )
        app_log.info(
            f"Nerv respawn xong | cầm {self._weapon_label(held)}(def={held}) | "
            f"life=#{self._life_serial} epoch=#{self._life_epoch} "
            f"active-first {self._held_trigger_sec():.2f}s"
            + (f" | sau chết delay={dll_delay:.2f}s" if after_death else " | first life"),
        )
        return True

    def _apply_active_if_needed(
        self, pawn: int, active_weapon: int, steam_id: int, team: int,
    ) -> bool:
        """Apply on-demand cho súng đang cầm (thay cho pickup nền)."""
        if not active_weapon:
            return False
        if not self._gun_paths_ready() or not self._dll_ops_allowed():
            return False
        now = time.time()
        if now - self._last_active_apply < _ACTIVE_APPLY_GAP_SEC:
            return False
        def_i = self._read_def(active_weapon)
        if not _is_holdable_gun(def_i, self.knife_defs):
            return False
        job = self._job_for_gun(active_weapon, team)
        if not job:
            return False
        if not _pawn_alive(self.mem, self.off, pawn):
            return False
        # Remap ptr trước — rồi mới quyết định skip (FPS soft reconnect).
        self._note_active_entity(active_weapon, def_i)
        if self._gun_already_visual_ok(active_weapon, team, pawn=pawn):
            self._applied.add(active_weapon)
            self._held_ok.add(active_weapon)
            return False
        paint_ok = self._paint_matches(active_weapon, job.info.paint_kit)
        # Đã memory + visual OK — không ghi/queue lại (FPS).
        if active_weapon in self._applied and paint_ok:
            if not self._weapon_needs_visual(active_weapon, def_i, paint_ok):
                return False
            last_r = self._gun_render_at.get(active_weapon, 0.0)
            hud = self._resolve_hud_weapon(pawn, active_weapon)
            hud_stale = bool(
                hud and int(self._gun_hud_ptr.get(active_weapon, 0) or 0) != hud
            )
            if (
                not hud_stale
                and active_weapon in self._visual_done_weapons
                and (time.time() - last_r) < _GUN_RENDER_COOLDOWN_SEC
            ):
                return False
        # Paint OK + attr vector thật sự có → chỉ mark, không GameAlloc.
        if (
            paint_ok
            and self._gun_attrs_ready(active_weapon, job.info.paint_kit)
            and not self._weapon_needs_visual(active_weapon, def_i, paint_ok)
        ):
            self._applied.add(active_weapon)
            self._held_ok.add(active_weapon)
            self._expected_paint[active_weapon] = job.info.paint_kit
            return False
        if not weapon_owned_by_local(
            self.mem, self.off, active_weapon, steam_id, from_inventory=True,
        ):
            self._skipped_foreign.add(active_weapon)
            return False
        need_mem = not (active_weapon in self._applied and paint_ok)
        try:
            if need_mem:
                self._write_job_memory(pawn, job, steam_id, held=True)
        except Exception as exc:  # noqa: BLE001
            app_log.warn(f"Nerv active apply lỗi 0x{active_weapon:X}: {exc}")
            return False
        self._applied.add(active_weapon)
        self._held_ok.add(active_weapon)
        self._expected_paint[active_weapon] = job.info.paint_kit
        self._last_active_apply = now
        if need_mem:
            app_log.info(
                f"Nerv active apply: def={def_i} paint={job.info.paint_kit} 0x{active_weapon:X}",
            )
        if (
            not self._gun_dll_memory_only
            and self._gun_dll_allowed_held()
            and not _DISABLE_GUN_DLL_REBUILD
            and not self._glove_body_blocks_guns()
            and self._weapon_needs_visual(active_weapon, def_i, True)
            and self._pending_render_weapon != active_weapon
            and not self._gun_already_visual_ok(active_weapon, team)
        ):
            self._queue_gun_render(active_weapon, def_i, delay=0.0)
        return True

    def _flush_pending_render(
        self, pawn: int, team: int, *, active_weapon: int = 0,
    ) -> bool:
        if not self._guns_enabled():
            if self._pending_render_weapon:
                self._clear_gun_render_pending()
            return False
        if (
            not self._life_loaded
            or self._busy
            or not self._pending_render_weapon
            or not self._gun_dll_allowed_held()
        ):
            # Memory-only: hủy pending render súng — không bao giờ gọi UpdateSkin.
            if self._gun_dll_memory_only and self._pending_render_weapon:
                self._pending_render_weapon = 0
                self._pending_render_def = 0
                self._pending_render_set_at = 0.0
            return False
        if time.time() < self._spawn_render_at:
            return False
        if time.time() < self._render_fail_until:
            return False
        # IPC thật đang chạy — nếu Body/gun phụ thì yield cho súng cầm tay.
        if self._dll_ipc_busy():
            if active_weapon and active_weapon == self._pending_render_weapon:
                self._yield_ipc_for_held(why="flush_busy")
            if self._dll_ipc_busy():
                return False
        if self._knife_finish_pending and (
            not active_weapon
            or active_weapon == self._knife_finish_pending
            or _is_knife_def(self._read_def(active_weapon), self.knife_defs)
        ):
            return False
        if time.time() - self._last_switch_render < _SWITCH_RENDER_GAP:
            return False
        if not self._dll_safe_for_cmd(cosmetic=False):
            return False

        weapon = self._pending_render_weapon
        def_i = self._pending_render_def or self._read_def(weapon)
        if weapon not in self._applied and weapon not in self._held_ok:
            return False
        if not _weapon_entity_valid(self.mem, self.off, weapon):
            self._pending_render_weapon = 0
            self._pending_render_def = 0
            return False

        # Chỉ render khi đang cầm đúng súng — giữ pending khi cầm dao (không clear).
        if not active_weapon or active_weapon != weapon:
            return False

        job = self._job_for_gun(weapon, team)
        if not job:
            self._pending_render_weapon = 0
            self._pending_render_def = 0
            return False

        paint_ok = self._paint_matches(weapon, job.info.paint_kit)
        if weapon in self._visual_done_weapons and paint_ok:
            self._pending_render_weapon = 0
            self._pending_render_def = 0
            self._pending_render_set_at = 0.0
            self._pending_render_retries = 0
            app_log.debug(
                f"Nerv render skip — {self._weapon_label(def_i)} đã xong 0x{weapon:X}",
            )
            return False

        if self._render_inflight_weapon:
            return False
        # Găng SetBodyGroup đang chờ — nhường ngắn (timeout trong _glove_body_blocks_guns).
        if self._glove_body_blocks_guns():
            self._spawn_render_at = time.time() + _SOFT_HUD_RETRY_SEC
            return False

        hud = self._resolve_hud_weapon(pawn, weapon)
        mask = _gun_mesh_mask(job.info.paint_kit)
        def_ok = def_i if def_i > 0 else self._read_def(weapon)
        if not def_ok:
            # Entity stale (crumb def=0) — hủy pending, tránh UpdateSkin crash.
            self._clear_gun_render_pending()
            return False

        # Soft no-hud: memory + Attr sớm; UpdateSkin chờ HUD (crash hud=0 lịch sử).
        if not hud:
            need_attrs = (
                self._dll_mode()
                and job.info.paint_kit > 0
                and not self._gun_attrs_ready(weapon, job.info.paint_kit)
            )
            if not paint_ok or need_attrs:
                self._write_gun_memory(
                    pawn, job, self._steam_id(),
                    inject_attrs=False, held=True,
                )
                self._expected_paint[weapon] = job.info.paint_kit
            self._spawn_render_at = time.time() + _SOFT_HUD_RETRY_SEC
            return False

        # Có HUD: legacy cần UpdateSkin lần 2 với hud (mask=2 lên VM).
        # Composite đã soft DONE → skip lần 2 (UpdateSkin 2 lần = crash 23:33).
        was_soft = weapon in self._soft_render_weapons
        self._soft_render_weapons.discard(weapon)
        if weapon in self._visual_done_weapons and paint_ok and mask != 2:
            self._clear_gun_render_pending()
            return False
        if weapon in self._visual_done_weapons and paint_ok and mask == 2 and not was_soft:
            # Đã DONE với HUD trước đó — không spam.
            self._clear_gun_render_pending()
            return False

        # Memory paint ngay; Attr+UpdateSkin gộp mode 6 trên FSN (không chờ mode4 riêng).
        if not paint_ok or (
            self._dll_mode()
            and job.info.paint_kit > 0
            and not self._gun_attrs_ready(weapon, job.info.paint_kit)
        ):
            self._write_gun_memory(
                pawn, job, self._steam_id(),
                inject_attrs=False, held=True,
            )
            self._expected_paint[weapon] = job.info.paint_kit

        # HUD vừa tạo: giữ pending, không đốt retry. Mode2 sớm = crash lúc chết.
        _life_age = (
            (time.time() - self._life_started_at) if self._life_started_at else 9.0
        )
        if _life_age < _HUD_MESH_AFTER_LIFE_SEC:
            self._spawn_render_at = time.time() + (_HUD_MESH_AFTER_LIFE_SEC - _life_age)
            return False
        # HUD phải thuộc đúng weapon đang cầm (tránh rebuild entity stale sau respawn).
        if not _pawn_alive(self.mem, self.off, pawn):
            self._spawn_render_at = time.time() + _RENDER_RETRY_GAP_SEC
            return False
        if active_weapon and active_weapon != weapon:
            return False

        # Giữ pending + retries khi fail — chỉ clear khi success / hết retry.
        self._last_active_weapon = weapon
        self._last_active_def = def_i
        self._last_switch_render = time.time()
        self._pending_render_weapon = 0
        self._pending_render_def = 0

        self._busy = True
        try:
            ok = self._dll_render_gun(pawn, job, wait=False, held=True)
            if ok:
                self._pending_render_set_at = 0.0
                self._pending_render_retries = 0
                mask = _gun_mesh_mask(job.info.paint_kit)
                # Andromeda: không sync-wait. Poll inflight → mark DONE khi FSN xong.
                self._begin_render_inflight(weapon, def_i, hud)
                app_log.info(
                    f"Nerv render queue: {self._weapon_label(def_i)} "
                    f"paint={job.info.paint_kit} mask={mask} "
                    f"0x{weapon:X} hud=0x{hud:X}",
                )
            else:
                self._pending_render_retries += 1
                if self._pending_render_retries <= _RENDER_MAX_RETRIES:
                    self._pending_render_weapon = weapon
                    self._pending_render_def = def_i
                    self._pending_render_set_at = time.time()
                    self._spawn_render_at = time.time() + _RENDER_RETRY_GAP_SEC
                    if self._pending_render_retries in (1, 4, 8):
                        app_log.info(
                            f"Nerv render IPC busy def={def_i} "
                            f"(retry {self._pending_render_retries})",
                        )
                else:
                    # KHÔNG gắn R — lần Q/cầm sau sẽ queue lại.
                    self._pending_render_weapon = 0
                    self._pending_render_def = 0
                    self._pending_render_retries = 0
                    app_log.warn(
                        f"Nerv render timeout def={def_i} — giữ memory, thử lại khi rút súng"
                    )
            return ok
        finally:
            self._busy = False
            # Không wait_idle sau async — để game thread tự xử lý.

    def _try_switch_render(self, pawn: int, active_weapon: int, team: int) -> bool:
        """Queue render súng đang cầm — chỉ khi paint lệch hoặc chưa render def này."""
        if (
            not self._life_loaded
            or self._busy
            or not active_weapon
            or active_weapon not in self._applied
            or not self._gun_dll_allowed_held()
        ):
            if active_weapon:
                self._last_active_weapon = active_weapon
            return False
        if time.time() < self._render_fail_until:
            return False
        if time.time() - self._last_switch_render < _SWITCH_RENDER_GAP:
            return False
        if not self._dll_safe_for_cmd(cosmetic=False):
            return False
        if self._pending_render_weapon:
            return False
        # Cooldown chống spam cùng ptr (FPS). HUD mới thì cho 1 lần mesh lại.
        last_r = self._gun_render_at.get(active_weapon, 0.0)
        hud = self._resolve_hud_weapon(pawn, active_weapon)
        hud_stale = bool(
            hud and int(self._gun_hud_ptr.get(active_weapon, 0) or 0) != hud
        )
        if (
            not hud_stale
            and active_weapon in self._visual_done_weapons
            and (time.time() - last_r) < _GUN_RENDER_COOLDOWN_SEC
        ):
            return False

        def_i = self._read_def(active_weapon)
        self._last_active_weapon = active_weapon
        if not _is_holdable_gun(def_i, self.knife_defs):
            self._last_active_def = def_i
            return False

        job = self._job_for_gun(active_weapon, team)
        if not job:
            self._last_active_def = def_i
            return False

        paint_ok = self._paint_matches(active_weapon, job.info.paint_kit)
        self._note_active_entity(active_weapon, def_i)
        block_until = self._hudless_render_block_until.get(def_i, 0.0)
        if paint_ok and block_until > time.time():
            self._last_active_def = def_i
            return False
        if paint_ok and not self._weapon_needs_visual(active_weapon, def_i, paint_ok):
            self._last_active_def = def_i
            return False

        # Paint lệch: ghi lại memory + mesh (không cần DLL).
        if not paint_ok:
            self._write_gun_memory(pawn, job, self._steam_id(), held=True)
            self._expected_paint[active_weapon] = job.info.paint_kit
            self._last_active_def = def_i
            return True

        self._pending_render_weapon = active_weapon
        self._pending_render_def = def_i
        self._pending_render_set_at = time.time()
        self._pending_render_retries = 0
        # Sau chết/respawn gần đây: đợi HUD rất ngắn rồi rebuild.
        delay = _SPAWN_RENDER_DELAY_SEC
        if self._respawn_after_death or (time.time() - self._life_started_at) < 1.5:
            delay = _RESPAWN_RENDER_DELAY_SEC
        self._spawn_render_at = time.time() + delay
        self._last_active_def = def_i
        app_log.info(
            f"Nerv queue render def={def_i} want={job.info.paint_kit} "
            f"got={self._read_paint(active_weapon)}"
            + (f" (sau {delay:.2f}s)" if delay >= 0.08 else ""),
        )
        return True

    def _recover_stuck_freeze(self, pawn: int, hp: int) -> bool:
        """freeze=1 nhưng không death_locked + đang sống = kẹt (live 1747).

        IPC shared memory sống qua restart Python → freeze cũ chặn mode1/2/6/7 mãi,
        skin không bao giờ ra (pawn hp=100, paint=0).
        """
        if not self.dll or not self.dll.frozen:
            return False
        if self._death_locked:
            return False
        # Hub hard-idle: freeze cố ý — đừng watchdog unfreeze.
        if not self._in_match:
            return False
        if not pawn or hp <= 0:
            return False
        try:
            self.dll.set_freeze(False)
            self._gun_dll_memory_only = False
            self._crumb("WATCHDOG unfreeze stuck freeze while alive", also_log=True)
            app_log.warn("Nerv: freeze kẹt khi còn sống — UNFREEZE watchdog")
            event_trace.emit("IPC", "freeze_watchdog", hp=hp, pawn=pawn, mirror=True)
            return True
        except Exception as exc:  # noqa: BLE001
            app_log.warn(f"Nerv freeze watchdog lỗi: {exc}")
            return False

    def _live_side(self, pawn: int) -> int:
        """2 = T, 3 = CT. Pending team thắng pawn trong cutscene đổi phe."""
        from entities import read_side
        try:
            return int(read_side(self.mem, self.off, pawn) or 0)
        except Exception:  # noqa: BLE001
            return 0

    def _poll_session(self, pawn: int) -> None:
        """Sảnh / cutscene / đổi phe cuối round — dump 2026-12-08.

        isBackgroundMap = menu. m_bTeamIntroPeriod = cutscene đội.
        m_bSwitchingTeamsAtRoundReset = đổi phe khi reset round, trước pawn.
        """
        from player_diag import read_background_map, read_rules_flag
        bg = read_background_map(self.mem)
        self._background_map = bg is True
        intro = False
        if not self._background_map:
            try:
                intro = read_rules_flag(
                    self.mem, int(getattr(self.off, "m_bTeamIntroPeriod", 0) or 0),
                ) or read_rules_flag(
                    self.mem,
                    int(getattr(self.off, "m_bSwitchingTeamsAtRoundReset", 0) or 0),
                )
            except Exception:  # noqa: BLE001
                intro = False
        prev = bool(self._team_intro)
        self._team_intro = bool(intro)
        if prev == self._team_intro:
            return
        event_trace.emit(
            "PHASE", "intro" if self._team_intro else "intro_end", pawn=pawn,
        )
        if prev and not self._team_intro and self._in_match and not self._death_locked:
            now_i = time.time()
            # Cùng tick với intro_end mà UpdateSkin = crash đổi phe (191732).
            self._visual_hold_until = now_i + 0.45
            self._life_started_at = now_i
            self._life_settled_at = 0.0
            self._rearm_life_like_team_change(why="intro_end", keep_skin_latch=True)

    def tick(self, pawn: int, weapons: list[int], *, active_weapon: int = 0) -> dict:
        meta = {"burst": False, "did_update": False, "frames_left": 0, "life_loaded": self._life_loaded}
        self._fast_tick_memo_at = 0.0  # state đổi trong tick — bỏ memo cũ (P25)
        self._tick_weapons = list(weapons) if weapons else []
        self._tick_pawn = int(pawn or 0)
        self._tick_active = int(active_weapon or 0)
        self._poll_session(pawn)
        # Map nền + hết phe trận = đã ra sảnh. Không leave khi đang CT/T
        # (cờ nền đọc lệch không được kéo ra khỏi trận thật).
        if self._background_map and self._in_match and not self._death_locked:
            raw_team = 0
            if pawn:
                try:
                    raw_team = int(read_team_num(self.mem, self.off, pawn) or 0)
                except Exception:  # noqa: BLE001
                    raw_team = 0
            if raw_team not in _MATCH_TEAMS:
                if self._request_leave_match(why="background_map", pawn=pawn or 0):
                    meta["hub_idle"] = True
                else:
                    meta["leave_pending"] = True
                return meta

        # === HUB: ngoài trận — prepare inject rồi deep idle; không apply/IPC ===
        if not self._in_match and not self._death_locked:
            entering = False
            t_hub = 0
            if pawn:
                try:
                    t_hub = self._live_side(pawn)
                    entering = t_hub in _MATCH_TEAMS
                except Exception:  # noqa: BLE001
                    entering = False
                    t_hub = 0
            if entering and (weapons or active_weapon):
                # Fall through → into_match / spawn. Seed cache so team block
                # does not reuse stale 0 from leave_match.
                self._tick_team_cache = t_hub
            else:
                if self._hub_phase == "prepare":
                    # Clear quiet sớm để mode8 inject được.
                    now_h = time.time()
                    if self._dll_quiet_until > now_h:
                        self._dll_quiet_until = now_h
                    self._maybe_inject_inventory_ui()
                    inv = getattr(self, "_inv_loadout", None)
                    done = False
                    try:
                        done = bool(
                            inv is None
                            or inv.prepare_done()
                            or self._inventory_ui_injected
                        )
                    except Exception:  # noqa: BLE001
                        # prepare_done() lỗi ≠ prepare xong. Đánh done ở đây là
                        # nhảy thẳng vào deep idle với SOCache rỗng → hub không
                        # có skin và không còn vòng nào inject lại.
                        done = False
                    if not done and self._hub_prepare_since:
                        # Nhưng cũng không kẹt prepare vĩnh viễn: quá hạn thì
                        # nhả về idle để khỏi quét lại mỗi tick cả session.
                        if (now_h - self._hub_prepare_since) >= _HUB_PREPARE_MAX_SEC:
                            app_log.warn(
                                "Nerv: HUB PREPARE quá hạn — chuyển idle",
                            )
                            done = True
                    if done:
                        self._hub_phase = "idle"
                        app_log.info(
                            "Nerv: HUB PREPARE xong — deep idle tới trận mới",
                        )
                        app_log.info("Sẵn sàng để vào trận")
                        event_trace.emit("PHASE", "hub_idle")
                    meta["hub_prepare"] = True
                    return meta
                meta["hub_idle"] = True
                return meta

        # Death-lock: không recover/IPC — chỉ chờ respawn (tránh đụng freeze).
        if self._death_locked and pawn:
            alive = _pawn_alive(self.mem, self.off, pawn)
            if not alive:
                return meta
            # Đã sống lại — nhánh dưới xử lý spawn_load trong lock.

        # Leave debounce đang chạy + pawn đã đổi (thoát→vào trận khác):
        # chặn quiet/knife/Body sớm — đừng đợi tới early_hub (crash 140034).
        if self._in_match and self._leave_candidate_at > 0:
            if not self._leave_same_pawn(pawn):
                self._abort_leave_transition_ops(why="tick_pawn_change")
                if self._request_leave_match(why="tick_leave_hold", pawn=pawn):
                    meta["hub_idle"] = True
                    return meta
                meta["leave_pending"] = True
                return meta

        # Trong trận: tiếp tục SOCache inject + re-Equip (cùng đường hub → người khác thấy).
        if self._in_match and not self._death_locked:
            self._maybe_inject_inventory_ui()
            if self._inv_has_pending_soc():
                meta["soc_maintain"] = True

        # === EARLY QUIET: skin/SetModel xong → bỏ inject/preload warm/sync túi/apply ===
        # Trước đây quiet return nằm cuối tick → vẫn tốn RPM + lag dù đã OK.
        if pawn and self._settled_quiet_eligible():
            hp_q = -1
            try:
                hp_q = int(self.mem.read_i32(pawn + self.off.m_iHealth))
            except Exception:  # noqa: BLE001
                hp_q = -1
            if hp_q != 0:
                if self._run_settled_quiet_tick(
                    pawn, weapons, active_weapon, hp_now=hp_q, meta=meta,
                ):
                    return meta
            # hp=0 hoặc cần wake → fall through full path.

        # KG chờ Q dao: tick nhẹ — chỉ track active + arm khi rút dao.
        if (
            self._knife_glove_only()
            and self._kg_gloves_ready
            and self._life_settled_at <= 0
            and self._kg_knife_work_remaining()
            and not self._knife_dll_pending
            and not self._knife_finish_pending
            and not self._glove_body_pending
            and not self._glove_post_load_pending
            and pawn
            and not self._death_locked
            and self._life_loaded
        ):
            try:
                hp_w = int(self.mem.read_i32(pawn + self.off.m_iHealth))
            except Exception:  # noqa: BLE001
                hp_w = -1
            if hp_w != 0:
                aw0 = int(active_weapon or 0)
                now_w = time.time()
                team_wake = False
                side_w = self._live_side(pawn)
                if (
                    side_w in _MATCH_TEAMS
                    and self.m_last_team in _MATCH_TEAMS
                    and side_w != self.m_last_team
                ):
                    self._kg_invalidate_team_cosmetics(
                        why=f"wait {self.m_last_team}→{side_w}",
                    )
                    team_wake = True
                elif (now_w - self._quiet_team_at) >= 2.0:
                    self._quiet_team_at = now_w
                    try:
                        t = side_w if side_w else int(read_team_num(self.mem, self.off, pawn) or 0)
                    except Exception:  # noqa: BLE001
                        t = 0
                    if t in _MATCH_TEAMS:
                        if not self._try_cancel_leave_candidate(pawn, team=t):
                            if self._leave_candidate_at > 0:
                                if self._request_leave_match(
                                    why="kg_wait_leave_hold", pawn=pawn,
                                ):
                                    meta["hub_idle"] = True
                                    return meta
                                meta["leave_pending"] = True
                                return meta
                        if self.m_last_team in _MATCH_TEAMS and t != self.m_last_team:
                            self._kg_invalidate_team_cosmetics(
                                why=f"wait {self.m_last_team}→{t}",
                            )
                            team_wake = True
                        else:
                            self.m_last_team = t
                    elif self._in_match:
                        if self._request_leave_match(why="kg_wait_team0", pawn=pawn):
                            meta["hub_idle"] = True
                            return meta
                if not team_wake:
                    if aw0:
                        try:
                            d0 = self._read_def(aw0) or 0
                            if d0 and (
                                _is_knife_def(d0, self.knife_defs) or d0 in (42, 59)
                            ):
                                self._knife_dll_pending = aw0
                                self._knife_pending = aw0
                                meta["kg_arm_knife"] = True
                            else:
                                self._last_seen_active = aw0
                                meta["kg_wait_knife"] = True
                                meta["life_loaded"] = self._life_loaded
                                return meta
                        except Exception:  # noqa: BLE001
                            meta["kg_wait_knife"] = True
                            meta["life_loaded"] = self._life_loaded
                            return meta
                    else:
                        meta["kg_wait_knife"] = True
                        meta["life_loaded"] = self._life_loaded
                        return meta

        # Plan B preload — KG sau găng ready + ĐÃ ARMED: tắt hẳn (không bag
        # verify / MEMORY). Trước đây skip cả khi còn ENTER/MEMORY → preload
        # đứng phase cả trận, không bao giờ ARM (audit S14).
        preload = getattr(self, "_preload", None)
        kg_preload_done = bool(
            preload is not None
            and getattr(preload, "armed", False)
            and self._knife_glove_only()
            and self._kg_gloves_ready
        )
        if (
            self._in_match
            and preload is not None
            and preload.enabled
            and not kg_preload_done
        ):
            try:
                if self._life_loaded:
                    self._preload.note_life_loaded()
                pm = self._preload.tick(self)
                meta["preload_phase"] = pm.get("preload_phase")
                meta["preload_armed"] = pm.get("preload_armed")
                if pm.get("did_work"):
                    meta["did_update"] = True
            except Exception as exc:  # noqa: BLE001
                app_log.warn(f"Preload tick: {exc}")

        # IPC treo (SetModel hang) → chỉ log, không cancel.
        if not self._death_locked and self._recover_hung_ipc():
            meta["did_update"] = True

        if not pawn:
            # Mất pawn giữa trận / khi chết: lock death trước (đừng leave_match
            # — log 185619: hp=0 rồi apply súng mode2 + cancel = crash).
            self._pawn_was_missing = True
            if (
                self._in_match
                and not self._background_map
                and not self._death_handled
                and (self._life_loaded or self._last_hp > 0)
            ):
                from entities import pawn_life_dead
                if pawn_life_dead(self.mem, self.off, 0) is False:
                    # m_bPawnIsAlive còn 1 — con trỏ pawn nhấp nháy, chưa chết.
                    meta["pawn_blink"] = True
                    return meta
            if self._in_match and not self._death_handled and (
                self._life_loaded or self._last_hp > 0
            ):
                self._crumb("detect_death pawn=0 (lost)", also_log=True)
                event_trace.emit("DEATH", "pawn_lost", mirror=True, last_hp=self._last_hp)
                self._on_death()
                self._last_hp = 0
                return meta
            if self._in_match and not self._death_locked:
                self._request_leave_match(why="pawn0", pawn=0)
                if self._in_match:
                    # Debounce chưa đủ — đừng death/leave cứng.
                    return meta
                return meta
            # Chết rồi rời trận/vào menu: pawn ở 0 mãi, nhánh trên không chạy
            # (đã death_handled) → _in_match kẹt True, hub prepare không bao giờ
            # tới → trận sau vào không có SOC. Phân biệt "chết đang xem" với
            # "đã ra menu" bằng controller, đừng leave oan khi còn spectate.
            if (
                self._in_match
                and self._death_locked
                and self._death_at
                and (time.time() - self._death_at) >= _DEAD_PAWN0_LEAVE_SEC
                and self._left_match_while_dead()
            ):
                if self._request_leave_match(why="dead_pawn0", pawn=0):
                    meta["hub_idle"] = True
                else:
                    meta["leave_pending"] = True
                return meta

        alive = _pawn_alive(self.mem, self.off, pawn)
        # Đọc hp thô — bắt death kể cả khi readable lệch.
        hp_now = -1
        try:
            hp_now = int(self.mem.read_i32(pawn + self.off.m_iHealth))
        except Exception:  # noqa: BLE001
            hp_now = -1
        if hp_now == 0:
            alive = False
        elif alive and self._in_match and not self._background_map:
            # HP còn >0 nhưng lifeState/controller đã báo chết (field HP trễ).
            from entities import pawn_life_dead
            if pawn_life_dead(self.mem, self.off, pawn) is True:
                alive = False
        # Missed hp=0 tick (DM chết nhanh): last_hp>0 → gap → hp=100.
        if (
            not alive
            or (
                self._pawn_was_missing
                and self._life_loaded
                and not self._death_handled
                and self._last_hp > 0
                and hp_now > 0
            )
        ):
            if not alive:
                if not self._death_handled and (self._life_loaded or self._in_match):
                    self._crumb(
                        f"detect_death pawn=0x{pawn:X} hp={hp_now} life={self._life_loaded} "
                        f"ipc=[{self.dll.ipc_snapshot() if self.dll else 'n/a'}]",
                        also_log=True,
                    )
                    event_trace.emit(
                        "DEATH", "hp0",
                        pawn=pawn, hp=hp_now, life=self._life_loaded, mirror=True,
                    )
                    self._on_death()
                self._last_hp = 0
                return meta
            # Pawn gap rồi sống lại mà chưa death-lock → ép death rồi fall-through unlock.
            if not self._death_handled:
                self._crumb(
                    f"detect_death pawn_gap→alive hp={hp_now} (missed hp0)",
                    also_log=True,
                )
                event_trace.emit(
                    "DEATH", "pawn_gap",
                    pawn=pawn, hp=hp_now, last_hp=self._last_hp, mirror=True,
                )
                self._on_death()
                # Không return — ngay tick này unlock + re-arm.

        self._last_hp = hp_now if hp_now >= 0 else self._last_hp
        self._pawn_was_missing = False

        # Thoát trận: chỉ khi hết team match VÀ hết túi/active.
        # team==0 một mình (flicker) + còn súng → false leave → spawn lại = crash dao.
        if self._in_match and not self._death_locked:
            try:
                team_early = self._live_side(pawn)
            except Exception:  # noqa: BLE001
                team_early = -1
            self._tick_team_cache = team_early  # tái dùng trong cùng tick
            if (
                team_early not in _MATCH_TEAMS
                and not weapons
                and not active_weapon
            ):
                if self._request_leave_match(why="early_hub", pawn=pawn):
                    meta["hub_idle"] = True
                    return meta
                meta["leave_pending"] = True
                return meta  # debounce: không sync/apply
            if team_early in _MATCH_TEAMS:
                if not self._try_cancel_leave_candidate(pawn, team=team_early):
                    if self._leave_candidate_at > 0:
                        # Pawn đổi lúc leave (rematch) — đừng apply dao/găng.
                        if self._request_leave_match(why="early_leave_hold", pawn=pawn):
                            meta["hub_idle"] = True
                            return meta
                        meta["leave_pending"] = True
                        return meta

        # freeze kẹt (không death_locked) — sửa trước mọi apply path.
        if self._recover_stuck_freeze(pawn, hp_now if hp_now >= 0 else 0):
            meta["did_update"] = True

        # Sync pawn/active sang IPC — KG đã hard-cut thì thôi; else throttle.
        try:
            if (
                self.dll
                and self.dll.hook_ok
                and not (
                    self._knife_glove_only() and self._life_settled_at > 0
                )
            ):
                now_sc = time.time()
                sync_gap = (
                    _KG_SYNC_GAP_SEC if self._knife_glove_only() else 0.05
                )
                if self._life_settled_at <= 0 and (
                    now_sc - self._quiet_ipc_at
                ) >= sync_gap:
                    self._quiet_ipc_at = now_sc
                    weps_arg = None
                    if (now_sc - self._quiet_wep_sync_at) >= 1.0:
                        self._quiet_wep_sync_at = now_sc
                        weps_arg = weapons or None
                    self._sync_dll_local(
                        pawn,
                        active_weapon=active_weapon or 0,
                        weapons=weps_arg,
                    )
        except Exception:  # noqa: BLE001
            pass

        # Death-lock: ĐÃ sống lại → UNFREEZE + mở khóa NGAY (đừng chờ weapons).
        # Log 10:22: hp=100 súng=0 nhưng locked+freeze mãi → skin không bao giờ load.
        if self._death_locked:
            if not self._in_match:
                self._in_match = True
            self._death_locked = False
            self._gun_dll_memory_only = False
            now_ul = time.time()
            self._post_death_until = 0.0
            self._dll_quiet_until = min(self._dll_quiet_until, now_ul)
            self._regen_blocked_until = min(self._regen_blocked_until, now_ul)
            self._render_fail_until = min(self._render_fail_until, now_ul)
            self._gun_dll_block_until = min(self._gun_dll_block_until, now_ul)
            self._knife_fail_until = min(self._knife_fail_until, now_ul)
            # Respawn: bắt buộc burst lại — clear visual để súng không skip (185619).
            self._life_loaded = False
            self._clear_life_cosmetic_caches(keep_skin_latch=True)
            # Outer loop có thể đưa bag rỗng lúc locked — refresh ngay khi sống.
            if not weapons:
                try:
                    weapons = get_my_weapons(self.mem, self.off, pawn) or []
                    if active_weapon and active_weapon not in weapons:
                        weapons = list(weapons) + [active_weapon]
                    self._tick_weapons = list(weapons)
                except Exception:  # noqa: BLE001
                    pass
            try:
                if self.dll and self.dll.frozen:
                    self.dll.set_freeze(False)
                    self._crumb("respawn UNFREEZE (alive)", also_log=True)
            except Exception:  # noqa: BLE001
                pass
            event_trace.emit(
                "SPAWN", "respawn_unlock",
                hp=hp_now, pawn=pawn, mirror=True,
            )
            if self._awaiting_respawn and self._spawn_grace_at is None:
                self._spawn_grace_at = now_ul
                delay = _RESPAWN_GRACE_SEC if self._respawn_after_death else _SPAWN_GRACE_SEC
                app_log.info(f"Nerv: respawn — load sau {delay:.1f}s")
            # Chỉ dao+găng: đừng arm dao trước găng — spawn_load làm găng trước.
            if self._knife_glove_only():
                self._kg_gloves_ready = False
                self._life_settled_at = 0.0
                self._knife_after_body_until = 0.0
                self._team_knife_gate_until = 0.0
                self._clear_andromeda_soc()
                self._clear_gun_render_pending()
                self._clear_life_cosmetic_caches(keep_skin_latch=True)
                app_log.info("Nerv re-arm life: respawn-kg (găng trước dao)")
            else:
                self._rearm_life_like_team_change(why="respawn", keep_skin_latch=True)
            # Fall-through sang spawn_load / apply (không return).

        if self._death_handled:
            self._death_handled = False

        if not weapons and active_weapon:
            try:
                svc = _weapons_from_pawn_services(self.mem, self.off, pawn)
                if active_weapon in svc:
                    weapons = [active_weapon]
            except Exception:  # noqa: BLE001
                pass

        if not weapons:
            # Hub/leave: team≠2/3 + hết súng — soft leave debounce (log 113137).
            try:
                team_nw = int(getattr(self, "_tick_team_cache", -999))
                if team_nw == -999:
                    team_nw = self._live_side(pawn)
            except Exception:  # noqa: BLE001
                team_nw = 0
            if self._in_match and team_nw not in _MATCH_TEAMS:
                if self._request_leave_match(why="no_weps_team0", pawn=pawn):
                    meta["hub_idle"] = True
                else:
                    meta["leave_pending"] = True
                return meta
            if not self._try_cancel_leave_candidate(pawn, team=team_nw):
                if self._leave_candidate_at > 0:
                    if self._request_leave_match(why="no_weps_leave_hold", pawn=pawn):
                        meta["hub_idle"] = True
                    else:
                        meta["leave_pending"] = True
                    return meta
            # Chưa có súng: vẫn cho spawn_load timeout/wait path nếu đang awaiting.
            if (
                self._awaiting_respawn
                and not self._life_loaded
                and self._grace_ready()
            ):
                if team_nw in _MATCH_TEAMS:
                    # Early paint nếu đã có active loadout (trước khi list đầy).
                    if active_weapon:
                        self._early_held_paint(pawn, active_weapon, team_nw)
                    steam_id = self._steam_id()
                    if self._spawn_load(pawn, weapons or [], steam_id, active_weapon, team_nw):
                        meta["burst"] = True
                        meta["did_update"] = True
            return meta

        try:
            cached_t = int(getattr(self, "_tick_team_cache", -999))
            # Only reuse team=0 within an in-match tick (early_hub already read it).
            # After leave, cached 0 is stale — must re-read or into_match never fires.
            if cached_t in _MATCH_TEAMS or (cached_t == 0 and self._in_match):
                team = cached_t
            else:
                team = self._live_side(pawn)
                self._tick_team_cache = team
        except Exception:  # noqa: BLE001
            # Đọc team lỗi tạm (RPM fail) KHÔNG phải là rời trận — bật leave
            # debounce ở đây làm leave oan giữa trận rồi reset cả pipeline.
            return meta

        if team not in _MATCH_TEAMS:
            if self._in_match:
                if self._request_leave_match(why="team_not_match", pawn=pawn):
                    meta["hub_idle"] = True
                else:
                    meta["leave_pending"] = True
            return meta
        if not self._try_cancel_leave_candidate(pawn, team=team):
            if self._leave_candidate_at > 0:
                if self._request_leave_match(why="team_leave_hold", pawn=pawn):
                    meta["hub_idle"] = True
                else:
                    meta["leave_pending"] = True
                return meta
        self._tick_team_cache = team

        # Đổi phe CT↔T → entity/loadout và glove team đều có thể đổi.
        if self.m_last_team in _MATCH_TEAMS and team != self.m_last_team:
            now_tc = time.time()
            if now_tc < self._team_change_quiet_until:
                # KHÔNG nhận m_last_team ở đây: swap CT→T→CT trong cùng quiet
                # window sẽ mất hẳn full handler (cache DONE của phe cũ giữ
                # nguyên → sai dao/súng cả round). Để lệch team, hết quiet là
                # full handler chạy.
                # B23: memory sticky trong quiet — không bỏ cả tick (DLL vẫn chặn).
                # Throttle: giữ team lệch nên nhánh này lặp mỗi tick tới hết quiet.
                if (now_tc - self._team_quiet_paint_at) >= _TEAM_QUIET_PAINT_GAP_SEC:
                    self._team_quiet_paint_at = now_tc
                    try:
                        steam_q = self._steam_id_fast()
                        if self._guns_enabled() and weapons:
                            self._apply_inventory_guns_memory(
                                pawn, weapons, steam_q, team, label="team-quiet",
                            )
                        if active_weapon:
                            self._early_held_paint(pawn, active_weapon, team)
                    except Exception:  # noqa: BLE001
                        pass
                return meta
            self._team_quiet_paint_at = 0.0
            prev_team = self.m_last_team
            self._team_change_at = now_tc
            try:
                from entities import invalidate_team_cache, clear_weapon_caches
                invalidate_team_cache(pawn)
                clear_weapon_caches(pawn)
            except Exception:  # noqa: BLE001
                pass
            event_trace.mark("team_change")
            event_trace.emit(
                "TEAM", "change",
                prev=prev_team, cur=team, pawn=pawn,
            )
            app_log.info(
                f"Nerv: đổi phe {prev_team}→{team} — "
                f"súng/dao/găng lại; knife quiet {_TEAM_CHANGE_QUIET_SEC:.1f}s",
            )
            self._team_change_quiet_until = now_tc + _TEAM_CHANGE_QUIET_SEC
            self._team_knife_gate_until = now_tc + _TEAM_CHANGE_QUIET_SEC
            self._team_glove_attr_at = 0.0
            # Chỉ dao+găng: không quiet dao — găng xong trước rồi dao 0 delay.
            if self._knife_glove_only():
                self._team_change_quiet_until = 0.0
                self._team_knife_gate_until = 0.0
                self._kg_gloves_ready = False
            self._clear_dll_sticky()
            self._clear_gun_render_pending()
            preload_armed = bool(
                (
                    getattr(self, "_loadout", None)
                    and getattr(self._loadout, "armed", False)
                )
                or (
                    getattr(self, "_preload", None)
                    and getattr(self._preload, "armed", False)
                )
            )
            try:
                if getattr(self, "_loadout", None):
                    self._loadout.on_team_change()
                if getattr(self, "_preload", None):
                    self._preload.on_team_change()
            except Exception:  # noqa: BLE001
                pass

            if preload_armed:
                # Plan B: đừng wipe sạch — memory sticky ngay (tránh dao p=0 / lag mode4).
                self._team_change_quiet_until = now_tc + 0.15
                self._team_knife_gate_until = now_tc + 0.20
                # KG: không hard-idle ngay — còn SetModel; non-KG quiet poll.
                if self._knife_glove_only():
                    self._life_settled_at = 0.0
                else:
                    self._life_settled_at = now_tc
                self._knife_after_body_until = 0.0
                self._knife_dll_pending = 0
                self._knife_finish_pending = 0
                self._knife_mode2_sent = False
                # Giữ setmodel_done nếu cùng target — chỉ paint lại.
                self._knife_applied.clear()
                self._applied.clear()
                self._held_ok.clear()
                self._hud_cache.clear()
                self._hud_cache_miss_at.clear()
                self._knife_hud_ptr.clear()
                self._gun_hud_ptr.clear()
                self._knife_setmodel_queued = 0
                # Glove đổi phe: memory + một nudge set-1. Không GameAlloc,
                # không giả "body xong" cho phe mới (log 214833 găng không lên).
                self._glove_init_done = False
                self._glove_bootstrapped = True
                self._glove_body_pending = False
                self._glove_team_fresh = True
                self._glove_body_team = 0
                self._glove_post_load_pending = True
                self._glove_post_load_at = now_tc + 0.25
                if pawn:
                    self._pulse_glove_reapply(pawn)
                else:
                    self._glove_body_ok = False
                    self._glove_body_ok_pawn = 0
                    self._glove_init_done = False
                if self._knife_glove_only():
                    # Phải xóa DONE — nếu không hard-idle lại trước SetModel team mới.
                    # Không đánh găng ready ở đây: body phe mới chưa chạy.
                    self._kg_invalidate_team_cosmetics(why="team_plan_b")
                elif self._knife_target_changed(prev_team, team):
                    # Dao CT ≠ dao T: giữ setmodel_done = model phe cũ ở lại cả
                    # round (dao vanilla/sai). Chỉ xóa khi target def khác.
                    self._kg_invalidate_team_cosmetics(why="team_plan_b_knife_def")
                self.m_last_team = team
                try:
                    clear_weapon_caches(pawn)
                except Exception:  # noqa: BLE001
                    pass
                try:
                    active_weapon = get_active_weapon(self.mem, self.off, pawn) or 0
                except Exception:  # noqa: BLE001
                    active_weapon = 0
                steam = self._steam_id_fast() or self._steam_id()
                # Găng memory only (team CT/T có thể khác paint).
                try:
                    ginfo = self._glove_info(team)
                    if ginfo:
                        self._write_glove_def_only(pawn, ginfo, steam)
                except Exception:  # noqa: BLE001
                    pass
                # Paint NGAY toàn túi + dao trước frame vẽ (loadout-sticky).
                try:
                    self._apply_inventory_guns_memory(
                        pawn, weapons or [], steam, team, label="team-sticky",
                    )
                except Exception:  # noqa: BLE001
                    pass
                if active_weapon:
                    try:
                        self._early_held_paint(pawn, active_weapon, team)
                    except Exception:  # noqa: BLE001
                        pass
                for w in (weapons or []):
                    try:
                        d = self._read_def(w)
                        if _is_knife_def(d, self.knife_defs) or d in (42, 59):
                            self._knife_memory_sticky(
                                pawn, w, steam, team, active_weapon=active_weapon,
                            )
                    except Exception:  # noqa: BLE001
                        pass
                try:
                    self._sticky_loadout_paint(
                        pawn, weapons or [], active_weapon or 0, team,
                    )
                except Exception:  # noqa: BLE001
                    pass
                # Không _arm_life_hold_trigger — tránh knife HOT/SetModel storm.
                # Q rút dao vẫn trigger bình thường qua hold path.
                app_log.info(
                    f"Nerv: đổi phe plan-B sticky — memory only "
                    f"(no Attr/Body/life_arm)",
                )
                event_trace.emit(
                    "TEAM", "change_plan_b",
                    prev=prev_team, cur=team, aw=active_weapon,
                )
            else:
                # Legacy full reset.
                self._clear_life_cosmetic_caches()
                self._glove_init_done = False
                self._glove_bootstrapped = True
                self._glove_body_pending = False
                self._glove_team_sustain_until = 0.0
                self._glove_body_retry_left = 0
                self._glove_body_ok = False
                self._glove_body_sends = 0
                self._glove_body_quiet_until = 0.0
                self._last_glove_body_at = 0.0
                self._glove_body_ok_pawn = 0
                self._glove_attr_cache.clear()
                self._glove_attr_fail_until = 0.0
                self._kg_glove_attr_tries = 0
                self._kg_glove_attr_key = None
                self._glove_team_fresh = True
                self._kg_gloves_ready = False
                self._schedule_glove_post_load(require_knife=False)
                self._glove_post_load_at = (
                    0.0 if self._knife_glove_only() else (now_tc + _GLOVE_TEAM_FRESH_SEC)
                )
                self.m_last_team = team
                try:
                    clear_weapon_caches(pawn)
                except Exception:  # noqa: BLE001
                    pass
                try:
                    active_weapon = get_active_weapon(self.mem, self.off, pawn) or 0
                except Exception:  # noqa: BLE001
                    active_weapon = 0
                if self._knife_glove_only():
                    try:
                        steam = self._steam_id()
                        self._kg_complete_gloves_first(pawn, steam)
                    except Exception:  # noqa: BLE001
                        pass
                    if self._kg_gloves_ready:
                        self._arm_life_hold_trigger(why=f"đổi phe {prev_team}→{team}")
                else:
                    self._arm_life_hold_trigger(why=f"đổi phe {prev_team}→{team}")

        self.m_last_team = team

        if not self._in_match:
            self._in_match = True
            now_enter = time.time()
            self._visual_hold_until = now_enter + 0.45
            self._life_started_at = now_enter
            self._awaiting_respawn = True
            self._life_loaded = False
            self._life_settled_at = 0.0
            self._kg_gloves_ready = False
            self._kg_gloves_ready_at = 0.0
            self._knife_after_body_until = 0.0
            self._team_knife_gate_until = 0.0
            self._spawn_grace_at = None
            self._respawn_after_death = False
            self._death_handled = False
            # Trận mới = pawn/arms mới — Body lại 1 lần.
            self._glove_body_ok_pawn = 0
            self._last_glove_body_at = 0.0
            self._glove_body_ok = False
            self._glove_body_sends = 0
            self._force_glove_body_once = True
            self._knife_dll_done_weapons.clear()
            self._knife_setmodel_done.clear()
            self._knife_dll_pending = 0
            self._knife_finish_pending = 0
            self._knife_mode2_sent = False
            self._clear_andromeda_soc()
            # Rematch mượt: disarm UpdateSkin sticky còn sót từ trận cũ —
            # CHỈ khi IPC idle (tránh crash mid-cmd). Match-1 hard-idle cũng vậy.
            try:
                if not self._dll_ipc_busy():
                    self._clear_dll_sticky()
            except Exception:  # noqa: BLE001
                pass
            # Hub freeze → mở lại cho spawn.
            try:
                if self.dll and self.dll.frozen:
                    self.dll.set_freeze(False)
            except Exception:  # noqa: BLE001
                pass
            self._hub_phase = "idle"
            # Reset HOT clocks cho trận mới (đồng bộ leave).
            self._ipc_busy_since = 0.0
            self._quiet_ipc_at = 0.0
            self._quiet_wep_sync_at = 0.0
            self._hold_confirm_at = 0.0
            self._life_alive_at = 0.0
            app_log.info("Nerv: vào trận")
            event_trace.mark("match")
            event_trace.emit("PHASE", "into_match", pawn=pawn)
            try:
                inv = getattr(self, "_inv_loadout", None)
                if inv is not None and hasattr(inv, "on_match_enter"):
                    inv.on_match_enter()
            except Exception as exc:  # noqa: BLE001
                app_log.warn(f"InventoryLoadout on_match_enter: {exc}")
            try:
                if getattr(self, "_loadout", None):
                    self._loadout.on_match_enter()
                if getattr(self, "_preload", None):
                    self._preload.on_match_enter()
            except Exception as exc:  # noqa: BLE001
                app_log.warn(f"Loadout/Preload on_match_enter: {exc}")
            # LoadoutRuntime BIND sẽ paint — early paint chỉ khi chưa có loadout.
            # KG: đừng paint dao ở into_match (paint∩SetModel sau Body = crash).
            if active_weapon:
                try:
                    d0 = self._read_def(active_weapon) or 0
                    is_k = bool(
                        d0 and (_is_knife_def(d0, self.knife_defs) or d0 in (42, 59))
                    )
                    if not (self._knife_glove_only() and is_k):
                        self._early_held_paint(pawn, active_weapon, team)
                except Exception:  # noqa: BLE001
                    pass
            # Trận mới: chỉ reset quiet — găng bootstrap ở spawn_load (tránh Attr sớm = crash 23:40).
            now = time.time()
            if self._dll_quiet_until > now + 0.5:
                self._dll_quiet_until = now + 0.5
                self._regen_blocked_until = min(self._regen_blocked_until, now + 0.5)
                self._render_fail_until = min(self._render_fail_until, now + 0.5)
                self._gun_dll_block_until = min(self._gun_dll_block_until, now + 0.5)
            self._glove_pawn = 0
            self._glove_bootstrapped = False
            self._glove_init_done = False
            self._glove_phase = "idle"
            self._glove_attr_fail_until = 0.0
            self._glove_post_load_pending = False
            self._glove_body_pending = False
            # KHÔNG _force_glove_bootstrap ở đây — spawn_load sẽ schedule sau delay.

        # SteamID: ưu tiên cache/cfg — không chặn paint (live đọc có thể chậm).
        steam_id = self._steam_id_fast()
        if not steam_id:
            steam_id = self._steam_id()

        if self._awaiting_respawn and self._spawn_grace_at is None:
            self._spawn_grace_at = time.time()
            delay = _RESPAWN_GRACE_SEC if self._respawn_after_death else _SPAWN_GRACE_SEC
            app_log.info(f"Nerv: respawn — load sau {delay:.1f}s")

        # Sau chết quiet: vẫn cho spawn_load + memory schedule (không IPC).
        if (
            self._awaiting_respawn
            and not self._life_loaded
            and self._grace_ready()
        ):
            # Paint sớm trước mode6 — entity vừa spawn đã có paint kit (giảm flash).
            if active_weapon:
                self._early_held_paint(pawn, active_weapon, team)
            if self._spawn_load(pawn, weapons, steam_id, active_weapon, team):
                meta["burst"] = True
                meta["did_update"] = True

        # Pawn entity đổi giữa trận (rematch / respawn) — bắt buộc găng lại.
        if self._life_loaded:
            self._ensure_gloves_for_pawn(pawn)

        # Găng: chỉ post_load sau súng/dao — không bootstrap sớm chặn súng.
        if not self.cfg.enable_gloves or not self.cfg.any_glove():
            self._glove_bootstrapped = True
            self._glove_init_done = True

        if not self._life_loaded:
            # Chưa burst: paint dao sớm; súng chỉ khi Áp súng bật.
            if active_weapon:
                self._early_held_paint(pawn, active_weapon, team)
                d0 = self._read_def(active_weapon)
                if (
                    self._guns_enabled()
                    and d0
                    and _is_holdable_gun(d0, self.knife_defs)
                ):
                    if not self._gun_already_visual_ok(active_weapon, team):
                        self._queue_gun_render(active_weapon, d0, delay=0.0)
                        if self._resolve_hud_weapon(pawn, active_weapon):
                            try:
                                self._flush_pending_render(
                                    pawn, team, active_weapon=active_weapon,
                                )
                            except Exception:  # noqa: BLE001
                                pass
                if d0:
                    self._last_seen_active = active_weapon
            self.m_last_team = team
            return meta

        if self._poll_render_inflight():
            meta["did_update"] = True

        # Chỉ dao+găng: quét sạch queue/sticky súng mỗi vài tick (không HUD/UpdateSkin).
        if self._knife_glove_only() and (
            self._pending_render_weapon
            or self._render_inflight_weapon
            or self._inv_skin_queued
        ):
            self._purge_gun_pipeline(why="tick_knife_glove_only")

        # Entity validation — KG hard-cut: bỏ hẳn tới respawn.
        now = time.time()
        if not (self._knife_glove_only() and self._life_settled_at > 0):
            if (now - self._last_stale_validation) >= 1.0:
                self._last_stale_validation = now
                self._invalidate_stale_knife_done(weapons)
                if self._guns_enabled():
                    self._invalidate_stale_gun_done(weapons)

        # Body găng KHÔNG flush ở đây — log 123503: Body trước dao/súng → flash +
        # mode3∩mode7 crash. Flush sau held path (cuối tick / khi dao đã DONE).

        # RAW active trước — paint/memory NGAY; không chốt last_seen khi def=0
        # (log 122604: def=0 → skip switch → last_seen = ptr → miss 3s flash default).
        raw_active = active_weapon
        raw_def = self._read_def(raw_active) if raw_active else 0
        if raw_active and not raw_def:
            self._bust_def_cache(raw_active)
            raw_def = self._read_def(raw_active) or 0
            event_trace.emit_block("switch_def0", aw=raw_active)

        # Debounce handle: CS2 flickers gun↔knife ~25–50ms khi Q (log 144342).
        held = self._stable_active_weapon(raw_active, team, pawn=pawn)
        held_def = self._read_def(held) if held else 0
        if held:
            self._last_seen_active = held
            self._tick_active = held

        # Life đã settle: KG hard-cut chỉ khi dao DONE; sai settle → mở lại.
        if self._life_settled_at > 0:
            if self._knife_glove_only():
                if self._kg_knife_work_remaining():
                    self._life_settled_at = 0.0
                    # fall through full path → SetModel
                else:
                    if held:
                        self._last_seen_active = held
                    self.m_last_team = team
                    meta["life_loaded"] = self._life_loaded
                    meta["kg_hard_idle"] = True
                    return meta
            else:
                aw0 = held
                inv = self._inv_ready()
                # Non-inv: sticky trước wake. Inv: FSN SOC-bind — không RPM.
                if aw0 and not inv:
                    try:
                        self._sticky_loadout_paint(pawn, [], aw0, team)
                    except Exception:  # noqa: BLE001
                        pass
                d0 = held_def or (self._read_def(aw0) if aw0 else 0)
                knife_needs = False
                gun_needs = False
                if aw0 and d0:
                    if _is_knife_def(d0, self.knife_defs):
                        knife_needs = aw0 not in self._knife_dll_done_weapons
                    elif self._guns_enabled() and _is_holdable_gun(d0, self.knife_defs):
                        if inv and (
                            aw0 in self._inv_visual_done
                            or aw0 in self._visual_done_weapons
                        ):
                            gun_needs = False
                        else:
                            gun_needs = not self._gun_already_visual_ok(aw0, team)
                try:
                    from smooth_perf import should_wake_settled
                    need_wake = should_wake_settled(
                        aw0,
                        knife_needs=knife_needs,
                        gun_needs=gun_needs,
                        knife_gate=time.time() < self._knife_after_body_until,
                        body_pending=bool(self._glove_body_pending),
                    )
                except Exception:  # noqa: BLE001
                    need_wake = knife_needs or gun_needs
                if not need_wake:
                    if self._inv_ready() and aw0:
                        self._publish_andromeda_soc(aw0, team)
                    if aw0:
                        self._last_seen_active = aw0
                    self.m_last_team = team
                    meta["life_loaded"] = self._life_loaded
                    return meta
                self._clear_andromeda_soc()
                self._soc_pub_sig = None
                self._life_settled_at = 0.0

        # === ACTIVE-FIRST: confirm tay cầm ổn định → trigger / dao force ===
        if self._tick_hold_trigger(
            pawn, held, team, steam_id, known_weapons=weapons,
        ):
            meta["did_update"] = True

        knife_active = self._resolve_knife_active(pawn, weapons, held or raw_active)
        # Confirm chỉ đè khi khớp held (tránh phantom) — lệch thì tin held.
        confirmed_w = self._hold_confirm_weapon
        confirmed_d = self._hold_confirm_def
        if confirmed_w and confirmed_d and (not held or confirmed_w == held):
            active_weapon = confirmed_w
            aw_def = confirmed_d
        else:
            active_weapon = held
            aw_def = held_def if held_def else (
                self._read_def(held) if held else 0
            )

        # Dao/súng theo tay đã debounce — không ghi đè _last_stable_active.
        if active_weapon and _is_knife_def(aw_def, self.knife_defs):
            holding_knife = True
            holding_gun = False
            knife_active = active_weapon
            active_for_tick = active_weapon
            active_def = aw_def
        elif active_weapon and _is_holdable_gun(aw_def, self.knife_defs):
            if self._guns_enabled():
                holding_gun = True
                holding_knife = False
                active_for_tick = active_weapon
                active_def = aw_def
            else:
                # Chỉ dao+găng: cầm súng = bỏ qua apply — không hủy knife finish / không HUD.
                holding_gun = False
                holding_knife = False
                active_for_tick = 0
                active_def = 0
                # Clear confirm dao cũ — nếu giữ, _flush_glove_body tưởng đang cầm dao → mất Body.
                if self._hold_confirm_weapon:
                    try:
                        cd = self._hold_confirm_def or self._read_def(
                            self._hold_confirm_weapon,
                        )
                        if _is_knife_def(cd, self.knife_defs):
                            self._hold_confirm_weapon = 0
                            self._hold_confirm_def = 0
                    except Exception:  # noqa: BLE001
                        self._hold_confirm_weapon = 0
                        self._hold_confirm_def = 0
                if self._pending_render_weapon:
                    self._purge_gun_pipeline(why="held_gun_ignored")
        else:
            # Không đoán active từ cache — chờ confirm services.
            holding_knife = False
            holding_gun = False
            active_for_tick = 0
            active_def = 0

        # === Chỉ dao+găng: găng xong TRƯỚC — dao 0 delay sau đó, không Body chồng SetModel.
        if self._knife_glove_only() and not self._kg_gloves_ready:
            if self._kg_complete_gloves_first(pawn, steam_id):
                meta["did_update"] = True
            if aw_def:
                self._last_seen_active = active_weapon
            self.m_last_team = team
            return meta

        # === DAO trước: clear queue súng chỉ khi còn việc súng — không preempt storm.
        if holding_knife and knife_active:
            if self._abort_hung_knife_setmodel():
                meta["did_update"] = True
            # mode1 inflight — chỉ arm SetModel, không preempt/trigger lại.
            if self._knife_setmodel_inflight(knife_active):
                if self._knife_needs_memory(knife_active, team):
                    self._apply_knife_immediate(pawn, knife_active, steam_id, team)
                if aw_def:
                    self._last_seen_active = active_weapon
                self.m_last_team = team
                return meta
            # Game có thể reset paint/def sau DONE — Andromeda: re-bind memory only.
            if (
                knife_active in self._knife_dll_done_weapons
                and self._knife_needs_memory(knife_active, team)
            ):
                self._apply_knife_immediate(pawn, knife_active, steam_id, team)
                # Không clear DONE / không SetModel lại — SOC rebind đủ.
            needs_knife_dll = (
                knife_active not in self._knife_dll_done_weapons
                and (
                    self._knife_dll_pending == knife_active
                    or self._knife_finish_pending == knife_active
                    or knife_active not in self._knife_setmodel_done
                )
            )
            gun_queued = bool(
                self._pending_render_weapon or self._render_inflight_weapon
            )
            # Preempt 1 lần khi còn gun queue — không mỗi tick vì needs_knife_dll.
            if gun_queued:
                self._preempt_gun_for_knife(knife_active, reason="clear gun")
            # DONE: không clear sticky mỗi tick (reserved0 wake game-thread).

        if (
            holding_knife
            and knife_active
            and not self._knife_setmodel_inflight(knife_active)
            and self._knife_needs_memory(knife_active, team)
            and self._apply_knife_immediate(pawn, knife_active, steam_id, team)
        ):
            meta["did_update"] = True

        if self._try_knife_dll_once(pawn, active_weapon or 0):
            meta["did_update"] = True

        # Găng: KG xong trước dao — hard-cut CHỈ khi dao DONE; không cắt sớm khi cầm súng.
        if self._knife_glove_only() and self._kg_gloves_ready:
            ka = int(knife_active or 0) if holding_knife else 0
            if holding_knife:
                if (
                    ka
                    and ka in self._knife_dll_done_weapons
                    and not self._knife_finish_pending
                    and not self._knife_setmodel_inflight(ka)
                ):
                    self._force_kg_hard_idle(why="knife_done_held")
                if aw_def:
                    self._last_seen_active = active_weapon
                self.m_last_team = team
                meta["life_loaded"] = self._life_loaded
                return meta
            # Cầm súng: nhớ bag-knife; chỉ settle khi dao đã DONE life này.
            if self._knife_pending and not self._knife_dll_pending:
                # Giữ _knife_pending cho Q — không arm dll_pending khi cầm súng (Body crash).
                pass
            self._mark_life_settled_if_ready()
            if self._life_settled_at > 0:
                if aw_def:
                    self._last_seen_active = active_weapon
                self.m_last_team = team
                meta["kg_hard_idle"] = True
                meta["life_loaded"] = self._life_loaded
                return meta
        else:
            # Guns path: găng song song / sau held.
            if self._tick_glove_post_load(pawn, steam_id):
                meta["did_update"] = True

            if holding_knife:
                if self._glove_body_pending:
                    if self._knife_settled_for_glove_body(knife_active or 0):
                        if self._flush_glove_body(pawn):
                            meta["did_update"] = True
                    else:
                        self._defer_glove_body_for_held()
                if aw_def:
                    self._last_seen_active = active_weapon
                self.m_last_team = team
                return meta

            if self._flush_glove_body(pawn):
                meta["did_update"] = True

        # Đang cầm súng: hủy finish dao treo — KG: KHÔNG xóa nếu dao chưa DONE (mất UpdateSkin).
        if (
            holding_gun
            and self._knife_finish_pending
            and not self._dll_ipc_busy()
            and not self._kg_knife_work_remaining()
        ):
            self._knife_finish_pending = 0
            self._knife_mode2_sent = False

        # === SÚNG: memory + UpdateSkin ngay cùng tick khi cầm ===
        if holding_gun and self._guns_enabled():
            if self._repair_inv_held_gun(pawn, active_for_tick, team):
                meta["did_update"] = True
            if self._apply_active_if_needed(pawn, active_for_tick, steam_id, team):
                meta["did_update"] = True
            gun_ok = self._gun_dll_allowed_held()
            # Chưa có pending nhưng cần visual → queue ngay rồi flush cùng tick.
            if (
                not self._pending_render_weapon
                and not self._gun_dll_memory_only
                and gun_ok
                and not self._glove_body_blocks_guns()
                and not self._gun_already_visual_ok(active_for_tick, team)
                and (active_for_tick in self._applied or active_for_tick in self._held_ok)
            ):
                job_g = self._job_for_gun(active_for_tick, team)
                paint_ok_gun = (
                    self._paint_matches(active_for_tick, job_g.info.paint_kit)
                    if job_g
                    else False
                )
                if self._weapon_needs_visual(active_for_tick, active_def, paint_ok_gun):
                    self._try_switch_render(pawn, active_for_tick, team)
            if (
                self._pending_render_weapon
                and not self._gun_dll_memory_only
                and gun_ok
                and (
                    active_for_tick in self._held_ok
                    or active_for_tick in self._applied
                )
            ):
                # Body/mode3 chiếm IPC → yield rồi flush (đừng chờ Body xong = flash).
                if self._dll_ipc_busy():
                    self._yield_ipc_for_held(why="gun_flush")
                if self._flush_pending_render(
                    pawn, team, active_weapon=active_for_tick,
                ):
                    meta["did_update"] = True
                    # Không return sớm — vẫn cho Body găng cùng tick (crash 184718:
                    # Body miss vì return sau gun → Q dao trước Body).
                    self._last_seen_active = active_for_tick
                    self.m_last_team = team

        # Slot phụ — chỉ memory paint (không UpdateSkin nền; soft = crash).
        if (
            self._guns_enabled()
            and not holding_knife
            and self._tick_inventory_guns(
                pawn, weapons, steam_id, active_for_tick, team,
            )
        ):
            meta["did_update"] = True

        # Găng Body: chỉ khi súng/dao cầm tay không cần IPC (tránh flash + crash).
        # knife_dll_pending từ spawn-prep KHÔNG chặn Body khi đang cầm súng (183830).
        held_needs_ipc = bool(
            self._pending_render_weapon
            or self._render_inflight_weapon
            or self._knife_finish_pending
            or (
                holding_knife
                and (
                    self._knife_dll_pending
                    or (
                        knife_active
                        and knife_active not in self._knife_dll_done_weapons
                    )
                )
            )
            or (
                holding_gun
                and active_for_tick
                and not self._gun_already_visual_ok(active_for_tick, team)
            )
        )
        if not held_needs_ipc:
            if self._flush_glove_body(pawn):
                meta["did_update"] = True
            if self._tick_glove_post_load(pawn, steam_id):
                meta["did_update"] = True
                if self._flush_glove_body(pawn):
                    meta["did_update"] = True
        else:
            # Vẫn cho Attr schedule; Body đợi IPC rảnh.
            if self._tick_glove_post_load(pawn, steam_id):
                meta["did_update"] = True
            self._defer_glove_body_for_held()

        # Chỉ chốt last_seen khi đã có def — tránh miss switch (flash default).
        if active_weapon and aw_def:
            self._last_seen_active = active_weapon
        elif not active_weapon:
            self._last_seen_active = 0
        self.m_last_team = team
        # LoadoutRuntime / Preload ARMED: sticky memory.
        # Settled: chỉ tay cầm (full bag đã verify thưa trong quiet path).
        if (
            self._life_loaded
            and not self._death_locked
            and not (self._knife_glove_only() and self._life_settled_at > 0)
            and (
                (
                    getattr(self, "_loadout", None)
                    and getattr(self._loadout, "armed", False)
                )
                or (
                    getattr(self, "_preload", None)
                    and getattr(self._preload, "armed", False)
                )
            )
        ):
            try:
                sticky_weps = (
                    [] if self._life_settled_at > 0 else (weapons or [])
                )
                n_sticky = self._sticky_loadout_paint(
                    pawn, sticky_weps, active_weapon or 0, team,
                )
                if n_sticky:
                    meta["did_update"] = True
            except Exception:  # noqa: BLE001
                pass
        self._mark_life_settled_if_ready()
        return meta

    def invent_snapshot(self, weapons: list[int], active_weapon: int, team: int) -> str:
        """Chuỗi diag: từng súng tên/Got/Want + trạng thái visual."""
        parts: list[str] = []
        for w in weapons:
            d = self._read_def(w)
            got = self._read_paint(w)
            name = self._weapon_label(d, team)
            info = self._gun_info(d, team)
            want = info.paint_kit if info else -1
            if _is_knife_def(d, self.knife_defs):
                ki = self._knife_info(team)
                kw = ki.paint_kit if ki else -1
                tag = "dao"
                want = kw
                mem_ok = "OK" if (got == want and want > 0) or w in self._knife_applied else "CHỜ"
                vis = "DONE" if w in self._knife_dll_done_weapons else (
                    "IPC" if self._knife_finish_pending == w else "-"
                )
            elif info:
                tag = "loadout"
                mem_ok = "OK" if got == want else f"SAI→{want}"
                vis = self._visual_status(w, d)
            else:
                tag = "pickup?"
                mem_ok = "OK" if got > 0 else "-"
                vis = self._visual_status(w, d)
            hold = "*" if w == active_weapon else ""
            parts.append(f"{hold}{name}(d={d}/{tag}) p={got}[{mem_ok}]vis={vis}")
        pend = ""
        if self._pending_render_def:
            pend = f" pendR={self._weapon_label(self._pending_render_def, team)}"
        if self._render_inflight_weapon:
            pend += f" inflight={self._weapon_label(self._render_inflight_def, team)}"
        return " | ".join(parts) + pend
