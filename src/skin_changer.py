"""Vòng lặp chính: NervFixed qua DLL inject (100% logic temple)."""

from __future__ import annotations

import time
from dataclasses import replace

import app_log
from config import ResolvedConfig
from entities import (
    get_active_weapon,
    get_local_pawn,
    get_my_weapons,
    read_entity_system,
    read_team_num,
)
from memory import Memory
from offsets import Offsets
from weapon_apply import read_weapon_def

try:
    from dll_backend import DLLRenderBackend
    from injector import is_built as _dll_built
except ImportError:
    DLLRenderBackend = None  # type: ignore[misc, assignment]
    _dll_built = lambda: False  # type: ignore[misc, assignment]


def _runtime_progress(
    *,
    in_match: bool,
    life_loaded: bool,
    preload_phase: str,
    preload_armed: bool,
    dll_ok: bool,
    death_locked: bool = False,
) -> tuple[str, str]:
    """3 bước UI: chờ CS2 → đang load skin → đã load xong."""
    pre = (preload_phase or "").upper()
    if not dll_ok:
        return "wait_cs2", "Chờ CS2…"
    done = (
        in_match
        and life_loaded
        and not death_locked
        and (preload_armed or pre in ("", "ARMED", "IDLE", "FAILED"))
    )
    if done:
        return "done", "Đã load xong skin"
    return "loading", "Đang load skin…"


def _knife_model_path(cfg: ResolvedConfig, info=None) -> str:
    target = info or cfg.knife or (cfg.knife_ct or cfg.knife_t)
    if not target:
        return ""
    try:
        from weapon_catalog import build_catalog
        asset = build_catalog().get(target.target_def_index)
        if asset and asset.model_player:
            return asset.model_player.replace("\\", "/")
    except Exception:  # noqa: BLE001
        pass
    return ""


def run(
    mem: Memory,
    off: Offsets,
    cfg: ResolvedConfig,
    knife_def_indexes: set[int],
    interval: float = 0.5,
    status_cb=None,
    should_stop=None,
    skip_overlay: bool = False,
) -> None:
    prefer_nerv = bool(cfg.use_dll and not cfg.overlay_only)
    nerv_runner = None
    dll_render = None
    dll_ok = False
    dll_error = ""

    if prefer_nerv:
        cfg = replace(
            cfg,
            attribute_injection=True,
            safe_mode=False,
            use_dll=True,
            overlay_only=False,
            memory_light=True,
            match_preload=bool(getattr(cfg, "match_preload", True)),
            remote_regen=False,
            dll_full_rebuild=False,
        )
        if cfg.file_overlay:
            app_log.info("Chế độ: NervFixed (DLL + overlay texture)")
        else:
            app_log.info("Chế độ: NervFixed (DLL — không overlay)")
        if not cfg.guns_active():
            parts = []
            if cfg.enable_knife and cfg.any_knife():
                parts.append("dao")
            if cfg.enable_gloves and cfg.any_glove():
                parts.append("găng")
            label = "+".join(parts) if parts else "trống"
            app_log.info(f"Áp súng tắt — chỉ áp {label} (bỏ pipeline súng)")

    printing = status_cb is None
    overlay_files = 0

    if cfg.file_overlay and not cfg.overlay_only and not skip_overlay:
        try:
            from skin_overlay import apply_overlay
            ov = apply_overlay(cfg, quiet=True)
            overlay_files = ov.get("deployed_files", 0)
        except Exception as exc:  # noqa: BLE001
            app_log.error(f"File overlay lỗi: {exc}")
    elif cfg.overlay_only:
        app_log.info("overlay_only: bỏ qua memory loop")
        return

    if prefer_nerv and DLLRenderBackend and _dll_built():
        dll_render = DLLRenderBackend(mem)
        app_log.info("DLL: inject skinhook (manual-map bypass)...")
        dll_ok = dll_render.ensure_injected()
        dll_error = dll_render.last_error
        if dll_ok and dll_render.hook_ok:
            # Đồng bộ lại bằng Offsets session hiện tại (tránh load() lần 2 lệch cache).
            try:
                dll_render._sync_schema_offsets(off)
            except Exception:  # noqa: BLE001
                pass
        try:
            import attributes as _attrs
            _attrs.set_backend(dll_render if dll_ok else None)
        except Exception as exc:  # noqa: BLE001
            app_log.warn(f"Attr backend: {exc}")
        from nerv_skin import NervSkinRunner
        nerv_runner = NervSkinRunner(
            mem, off, cfg, knife_def_indexes, dll_render,
            knife_model_path=_knife_model_path(cfg),
        )
        if dll_ok and dll_render.hook_ok:
            app_log.info("Nerv: DLL hooked — stage7 write-on-change + schema sync")
        elif dll_ok:
            app_log.warn("DLL hook thất bại — vẫn ghi memory Nerv")
        else:
            app_log.warn(f"Inject DLL thất bại: {dll_error}")
        if dll_ok:
            old_base = mem.client_base
            if mem.refresh_client_base() and mem.client_base != old_base:
                app_log.info(
                    f"client.dll base sau inject: 0x{old_base:X} → 0x{mem.client_base:X}",
                )
            else:
                app_log.info(f"client.dll base sau inject: 0x{mem.client_base:X}")

    if printing:
        print("[skin-changer] Đang chạy. Nhấn Ctrl+C để dừng.")
        if nerv_runner and dll_ok:
            print("[skin-changer] NervFixed — vào trận, đổi súng (Q) để refresh.\n")

    last_status = 0.0
    last_diag = 0.0
    last_death_hb = 0.0
    last_signon_poll = 0.0
    last_engine_signon = -999
    # Menu/hub nhanh hơn để bắt signon CONNECTED→FULL→pawn (trace rebuild).
    # QUIET=80ms khi settled — 40ms RPM quá dày (log 175717 FPS 240→100).
    loop_menu = 0.20 if nerv_runner else interval
    loop_lobby = 0.05 if nerv_runner else interval  # signon>=2 đang vào server
    loop_hub = 0.08 if nerv_runner else interval
    loop_idle = 0.028 if nerv_runner else interval
    loop_busy = 0.016 if nerv_runner else interval
    loop_quiet = 0.08 if nerv_runner else interval
    loop_interval = loop_menu
    _smooth = None
    if nerv_runner:
        try:
            from smooth_perf import get_controller, PollTier
            _smooth = get_controller()
            loop_quiet = PollTier.QUIET
            loop_busy = PollTier.HOT
            import app_log as _al
            n, bad = __import__("smooth_perf").self_check()
            _al.info(f"smooth_perf: cases={n} fail={bad} quiet={int(loop_quiet*1000)}ms")
        except Exception:  # noqa: BLE001
            _smooth = None
    last_active_weapon = 0
    switch_cand = 0
    switch_cand_at = 0.0
    _ACTIVE_STABLE_SEC = 0.032  # ~2 frame — flicker Q không force_hot/JSONL
    last_pawn_probe = 0.0
    pawn_probe_verbose_left = 2
    had_pawn = False
    offsets_refreshed = False
    # Diag đọc def/paint — throttle (không quét viewmodel).
    last_diag_probe = 0.0
    last_status_push = 0.0
    diag_def = diag_paint = diag_vm = 0
    last_phase = ""
    # Settled: cache túi súng — active vẫn đọc mỗi tick (Q).
    cached_match_weapons: list[int] = []
    last_weapons_scan = 0.0
    last_alive_check = 0.0
    prev_in_match = False
    _WEAPONS_SCAN_QUIET_SEC = 2.0
    _WEAPONS_SCAN_KG_IDLE_SEC = 8.0  # legacy; KG hard-idle skips bag entirely

    # Trace chỉ khi Log Live bật — tránh JSONL/heartbeat tốn CPU trong trận.
    event_trace = None  # type: ignore
    try:
        if app_log.is_enabled():
            import event_trace as _et
            _et.start(label="skin_changer")
            _et.emit("SESSION", "run_begin", prefer_nerv=prefer_nerv, dll_ok=dll_ok)
            event_trace = _et
    except Exception:  # noqa: BLE001
        event_trace = None  # type: ignore

    while True:
        if should_stop is not None and should_stop():
            break
        # GetExitCodeProcess mỗi vòng = syscall vô ích — throttle 1.5s.
        now_alive = time.time()
        if (now_alive - last_alive_check) >= 1.5:
            last_alive_check = now_alive
            if not mem.alive():
                app_log.error("cs2.exe đã thoát / crash — dừng vòng lặp")
                if event_trace:
                    try:
                        event_trace.emit("SESSION", "cs2_exit")
                        event_trace.stop()
                    except Exception:  # noqa: BLE001
                        pass
                if nerv_runner:
                    try:
                        nerv_runner.crash_dump("cs2_exit")
                    except Exception as exc:  # noqa: BLE001
                        app_log.error(f"[CRASH-DUMP] fail: {exc}")
                break

        pawn = 0
        weapons: list[int] = []
        active_weapon = 0
        team = 0
        hp = 0
        in_match = bool(nerv_runner and getattr(nerv_runner, "_in_match", False))
        # Leave→hub / rematch: đừng tái dùng pointer túi trận cũ (giật settle).
        if prev_in_match and not in_match:
            cached_match_weapons = []
            last_weapons_scan = 0.0
            last_active_weapon = 0
            switch_cand = 0
            switch_cand_at = 0.0
        elif in_match and not prev_in_match:
            cached_match_weapons = []
            last_weapons_scan = 0.0
        prev_in_match = in_match
        signon = last_engine_signon
        try:
            kg_hard_idle_early = False
            if nerv_runner and in_match:
                try:
                    kg_hard_idle_early = bool(
                        float(getattr(nerv_runner, "_life_settled_at", 0) or 0) > 0
                        and callable(getattr(nerv_runner, "_knife_glove_only", None))
                        and nerv_runner._knife_glove_only()
                        and not (
                            callable(getattr(nerv_runner, "_kg_knife_work_remaining", None))
                            and nerv_runner._kg_knife_work_remaining()
                        )
                    )
                except Exception:  # noqa: BLE001
                    kg_hard_idle_early = False
            # Poll signon luôn (không phụ thuộc Log Live) — sai interval hub khi log tắt.
            now_poll = time.time()
            # In-match: thưa hơn (2.5s) — signon hầu như không đổi khi đang chơi.
            # Menu/lobby: 0.5s để bắt CONNECTED→FULL.
            signon_gap = 0.5 if not in_match else 2.5
            if in_match and nerv_runner:
                try:
                    if float(getattr(nerv_runner, "_life_settled_at", 0) or 0) > 0:
                        signon_gap = 5.0
                except Exception:  # noqa: BLE001
                    pass
            # KG hard-cut is only reachable after knife DONE; pawn/team/hp still detect leave/death.
            need_signon = (
                not kg_hard_idle_early
                and now_poll - last_signon_poll >= signon_gap
            )
            if need_signon:
                last_signon_poll = now_poll
                try:
                    from player_diag import read_signon_quick
                    signon = read_signon_quick(mem)
                    last_engine_signon = signon
                except Exception:  # noqa: BLE001
                    signon = last_engine_signon
            # Menu: probe thưa hơn — refresh entity/offset dày = giật hub.
            # Đang vào server (signon 2..5): probe dày hơn để bắt pawn sớm.
            if signon >= 2 and signon < 6 and not in_match:
                probe_gap = 0.5
            else:
                probe_gap = 4.0 if not in_match else 2.0
            # KG hard-idle / wait: pawn light (IPC) — không score bag mỗi wake.
            kg_light_pawn = False
            if nerv_runner and in_match:
                try:
                    kg_light_pawn = bool(
                        callable(getattr(nerv_runner, "_knife_glove_only", None))
                        and nerv_runner._knife_glove_only()
                        and (
                            float(getattr(nerv_runner, "_life_settled_at", 0) or 0) > 0
                            or bool(getattr(nerv_runner, "_kg_gloves_ready", False))
                        )
                    )
                except Exception:  # noqa: BLE001
                    kg_light_pawn = False
            pawn = get_local_pawn(mem, off, light=kg_light_pawn)
            if not pawn and time.time() - last_pawn_probe >= probe_gap:
                last_pawn_probe = time.time()
                mem.refresh_client_base()
                # Fail / đang load → skip. Không pattern-scan client.dll mỗi 0.5s.
                pawn = get_local_pawn(mem, off)
            if pawn and in_match:
                # Chỉ skip full bag khi THẬT sự chết (hp=0). Respawn (hp>0) phải scan súng.
                death_locked = False
                hp_peek = -1
                if nerv_runner:
                    try:
                        death_locked = bool(getattr(nerv_runner, "_death_locked", False))
                    except Exception:  # noqa: BLE001
                        death_locked = False
                if death_locked:
                    try:
                        hp_peek = int(mem.read_i32(pawn + off.m_iHealth))
                    except Exception:  # noqa: BLE001
                        hp_peek = 0
                if death_locked and hp_peek <= 0:
                    # Chết: không cần active/bag — giảm RPM + VirtualQuery.
                    active_weapon = 0
                    weapons = []
                    hp = hp_peek
                    team = int(getattr(nerv_runner, "m_last_team", 0) or 0)
                else:
                    now_w = time.time()
                    settled_quiet = False
                    kg_hard_idle = False
                    if nerv_runner:
                        try:
                            settled_quiet = (
                                float(getattr(nerv_runner, "_life_settled_at", 0) or 0) > 0
                                and not bool(nerv_runner.needs_fast_tick())
                            )
                            kg_hard_idle = bool(
                                settled_quiet
                                and callable(getattr(nerv_runner, "_knife_glove_only", None))
                                and nerv_runner._knife_glove_only()
                                and not (
                                    callable(getattr(nerv_runner, "_kg_knife_work_remaining", None))
                                    and nerv_runner._kg_knife_work_remaining()
                                )
                            )
                        except Exception:  # noqa: BLE001
                            settled_quiet = False
                            kg_hard_idle = False
                    # KG hard-cut: bỏ get_active_weapon + bag scan — chỉ team/hp thưa.
                    if kg_hard_idle:
                        active_weapon = int(
                            getattr(nerv_runner, "_last_seen_active", 0) or 0
                        )
                        weapons = list(cached_match_weapons) if cached_match_weapons else (
                            [active_weapon] if active_weapon else []
                        )
                        team = int(getattr(nerv_runner, "m_last_team", 0) or 0)
                        # Team/hp mỗi ~2 wake (~2s với KG_IDLE 1.1s) — bắt chết/leave.
                        if not hasattr(nerv_runner, "_kg_outer_peek_at"):
                            nerv_runner._kg_outer_peek_at = 0.0
                        if (now_w - float(nerv_runner._kg_outer_peek_at or 0)) >= 5.0:
                            nerv_runner._kg_outer_peek_at = now_w
                            try:
                                team = read_team_num(mem, off, pawn) or team
                                hp = mem.read_i32(pawn + off.m_iHealth)
                            except Exception:  # noqa: BLE001
                                pass
                        else:
                            hp = int(getattr(nerv_runner, "_last_hp", 100) or 100)
                    else:
                        active_weapon = get_active_weapon(mem, off, pawn) or 0
                        scan_weps = True
                        awaiting = False
                        if nerv_runner:
                            try:
                                awaiting = bool(
                                    getattr(nerv_runner, "_awaiting_respawn", False)
                                )
                            except Exception:  # noqa: BLE001
                                awaiting = False
                        wep_gap = _WEAPONS_SCAN_QUIET_SEC
                        if awaiting:
                            scan_weps = True
                        elif (
                            settled_quiet
                            and cached_match_weapons
                            and (now_w - last_weapons_scan) < wep_gap
                        ):
                            weapons = list(cached_match_weapons)
                            scan_weps = False
                        if scan_weps:
                            weapons = get_my_weapons(mem, off, pawn)
                            cached_match_weapons = list(weapons)
                            last_weapons_scan = now_w
                        if active_weapon and active_weapon not in weapons:
                            from entities import _is_weapon_entity_loose
                            if _is_weapon_entity_loose(mem, off, active_weapon, pawn):
                                weapons = list(weapons) + [active_weapon]
                        if not weapons and active_weapon:
                            weapons = [active_weapon]
                        try:
                            team = read_team_num(mem, off, pawn) or 0
                            hp = mem.read_i32(pawn + off.m_iHealth)
                        except Exception:  # noqa: BLE001
                            pass
            elif pawn and not in_match:
                # Hub hard-idle: chỉ đọc team — không scan túi / không active IPC.
                # Có team trận → lấy bag nhẹ để nerv vào into_match.
                try:
                    team = read_team_num(mem, off, pawn) or 0
                    hp = mem.read_i32(pawn + off.m_iHealth)
                except Exception:  # noqa: BLE001
                    pass
                if team in (2, 3):
                    try:
                        active_weapon = get_active_weapon(mem, off, pawn) or 0
                    except Exception:  # noqa: BLE001
                        active_weapon = 0
                    try:
                        weapons = get_my_weapons(mem, off, pawn) or []
                        if active_weapon and active_weapon not in weapons:
                            weapons = list(weapons) + [active_weapon]
                    except Exception:  # noqa: BLE001
                        if active_weapon:
                            weapons = [active_weapon]
            if pawn and not had_pawn:
                had_pawn = True
                ent_ok = bool(read_entity_system(mem, off))
                app_log.info(
                    f"Đã nhận pawn 0x{pawn:X} — bắt đầu apply skin "
                    f"({len(weapons)} súng, entityList={'OK' if ent_ok else 'lỗi'})",
                )
                if event_trace:
                    event_trace.mark("pawn_first")
                    event_trace.emit(
                        "PAWN", "acquired",
                        pawn=pawn, weps=len(weapons), ent_ok=ent_ok,
                        in_match=in_match, signon=signon, team=team, hp=hp,
                    )
            elif not pawn:
                if had_pawn and event_trace:
                    event_trace.emit("PAWN", "lost", signon=signon)
                had_pawn = False
        except Exception as exc:  # noqa: BLE001
            app_log.warn(f"Đọc memory lỗi: {exc}")
            if event_trace:
                event_trace.emit("PAWN", "read_error", err=str(exc))
            if nerv_runner:
                try:
                    nerv_runner._crumb(f"mem_read_exc={exc}")
                except Exception:  # noqa: BLE001
                    pass
            time.sleep(loop_interval)
            continue

        applied = 0
        nerv_meta = {}
        # Debounce Q cho log/force_hot — nerv.tick vẫn nhận raw (debounce riêng).
        now_sw = time.time()
        if active_weapon != switch_cand:
            switch_cand = active_weapon
            switch_cand_at = now_sw
        hold_stable = last_active_weapon
        if active_weapon and (now_sw - switch_cand_at) >= _ACTIVE_STABLE_SEC:
            hold_stable = active_weapon
        active_just_changed = bool(hold_stable and hold_stable != last_active_weapon)
        if active_just_changed and _smooth is not None:
            # Chỉ dao+găng hard-idle SAU dao DONE: Q không force HOT.
            # Dao chưa DONE → vẫn force_hot để SetModel kịp.
            kg_idle = False
            try:
                kg_idle = bool(
                    nerv_runner
                    and callable(getattr(nerv_runner, "_knife_glove_only", None))
                    and nerv_runner._knife_glove_only()
                    and float(getattr(nerv_runner, "_life_settled_at", 0) or 0) > 0
                    and not (
                        callable(getattr(nerv_runner, "_kg_knife_work_remaining", None))
                        and nerv_runner._kg_knife_work_remaining()
                    )
                )
            except Exception:  # noqa: BLE001
                kg_idle = False
            if not kg_idle:
                try:
                    _smooth.force_hot()
                except Exception:  # noqa: BLE001
                    pass
        if hold_stable != last_active_weapon:
            if event_trace and (in_match or hold_stable or last_active_weapon):
                # mark switch_raw — đừng đè hold_change (confirm/trigger dùng mark đó).
                event_trace.mark("switch_raw")
                event_trace.emit_throttled(
                    "hold_active_changed",
                    "HOLD", "active_changed",
                    every_sec=0.25,
                    since_mark="switch_raw",
                    prev=last_active_weapon, cur=hold_stable,
                    weps=len(weapons), in_match=in_match, signon=signon,
                    mirror=False,
                )
            last_active_weapon = hold_stable

        # PHASE: map nền = sảnh dù signon FULL. Intro = cutscene đội.
        bg_map = False
        team_intro = False
        try:
            from player_diag import read_background_map
            bg_map = read_background_map(mem) is True
        except Exception:  # noqa: BLE001
            bg_map = False
        if nerv_runner is not None:
            team_intro = bool(getattr(nerv_runner, "_team_intro", False))
        if bg_map and not in_match:
            phase = "lobby"
        elif in_match and team_intro:
            phase = "intro"
        elif in_match:
            phase = "match"
        elif pawn and signon >= 6:
            phase = "hub"
        elif signon >= 5:
            phase = "spawning"
        elif signon >= 3:
            phase = "loading"
        elif signon >= 2:
            phase = "connected"
        elif pawn:
            phase = "hub"
        else:
            phase = "menu"
        if phase != last_phase:
            if event_trace:
                event_trace.mark(f"phase_{phase}")
                event_trace.emit(
                    "PHASE", phase,
                    prev=last_phase or "init",
                    signon=signon,
                    pawn=bool(pawn),
                    since_mark="session",
                )
            last_phase = phase

        if event_trace:
            try:
                # KG hard-cut: bỏ note_game_state / heartbeat dày (disk stall).
                kg_skip_trace = False
                try:
                    kg_skip_trace = bool(
                        nerv_runner
                        and callable(getattr(nerv_runner, "_knife_glove_only", None))
                        and nerv_runner._knife_glove_only()
                        and float(getattr(nerv_runner, "_life_settled_at", 0) or 0) > 0
                        and not (
                            callable(getattr(nerv_runner, "_kg_knife_work_remaining", None))
                            and nerv_runner._kg_knife_work_remaining()
                        )
                    )
                except Exception:  # noqa: BLE001
                    kg_skip_trace = False
                if not kg_skip_trace:
                    ipc_busy = None
                    freeze = None
                    dll_ready = None
                    read_dll = bool(in_match) or (
                        nerv_runner
                        and str(getattr(nerv_runner, "_hub_phase", "") or "") == "prepare"
                    )
                    if dll_render and read_dll:
                        try:
                            ipc_busy = bool(dll_render.ipc_busy)
                            freeze = bool(dll_render.frozen)
                            dll_ready = 1 if dll_render.hook_ok else 0
                        except Exception:  # noqa: BLE001
                            pass
                    event_trace.note_game_state(
                        signon=signon if signon != -999 else None,
                        pawn=pawn, team=team, hp=hp,
                        weps=len(weapons), active=hold_stable,
                        in_match=in_match,
                        dll_ready=dll_ready, ipc_busy=ipc_busy, freeze=freeze,
                    )
                event_trace.emit_throttled(
                    "hb",
                    "LOOP", "heartbeat",
                    every_sec=8.0 if kg_skip_trace else (5.0 if not in_match else 2.0),
                    phase=phase, signon=signon,
                    pawn=bool(pawn), weps=len(weapons),
                    team=team, hp=hp, in_match=in_match,
                    loop_ms=int(loop_interval * 1000),
                )
            except Exception:  # noqa: BLE001
                pass

        if nerv_runner and pawn:
            try:
                t_tick0 = time.perf_counter()
                nerv_meta = nerv_runner.tick(pawn, weapons, active_weapon=active_weapon)
                tick_ms = (time.perf_counter() - t_tick0) * 1000.0
                if _smooth is not None:
                    try:
                        _smooth.note_tick(tick_ms)
                    except Exception:  # noqa: BLE001
                        pass
                if event_trace:
                    try:
                        event_trace.note_loop_timing(tick_ms=tick_ms)
                    except Exception:  # noqa: BLE001
                        pass
            except Exception as exc:  # noqa: BLE001
                import traceback
                app_log.warn(f"Nerv tick lỗi: {exc}")
                app_log.warn(f"Nerv tick tb:\n{traceback.format_exc()}")
                if event_trace:
                    event_trace.emit("NERV", "tick_error", err=str(exc))
                try:
                    nerv_runner._crumb(f"tick_exc={exc}", also_log=True)
                except Exception:  # noqa: BLE001
                    pass
            in_match = bool(getattr(nerv_runner, "_in_match", False))
            try:
                # A7: needs_fast_tick một lần / loop.
                try:
                    need_fast = bool(nerv_runner.needs_fast_tick())
                except Exception:  # noqa: BLE001
                    need_fast = False
                # smooth_perf AdaptiveLoop — HOT khi Q/body/knife; QUIET khi settled.
                if _smooth is not None:
                    from smooth_perf import snapshot_from_nerv
                    snap = snapshot_from_nerv(
                        nerv_runner,
                        active_weapon=active_weapon or 0,
                        signon=signon if signon != -999 else 0,
                        team=team,
                        weapons=weapons,
                        nerv_fast=need_fast,
                    )
                    if active_just_changed:
                        snap.active_changed = True
                    dec = _smooth.decide(snap)
                    loop_interval = dec.interval
                    if event_trace and dec.hot:
                        try:
                            event_trace.emit_throttled(
                                "smooth_hot",
                                "PERF", "smooth",
                                every_sec=2.0,
                                interval_ms=int(loop_interval * 1000),
                                reason=int(dec.reason),
                                note=dec.note,
                                mirror=False,
                            )
                        except Exception:  # noqa: BLE001
                            pass
                else:
                    pre_match_busy = (
                        not in_match
                        and team in (2, 3)
                        and (weapons or active_weapon)
                    )
                    if need_fast or pre_match_busy:
                        loop_interval = loop_busy
                    elif in_match:
                        loop_interval = loop_quiet
                    elif signon >= 2:
                        loop_interval = loop_lobby
                    else:
                        loop_interval = loop_hub
            except Exception:  # noqa: BLE001
                loop_interval = loop_busy if in_match else loop_hub
            applied = len(weapons)
            if (
                event_trace
                and app_log.is_enabled()
                and not (
                    nerv_runner
                    and callable(getattr(nerv_runner, "_knife_glove_only", None))
                    and nerv_runner._knife_glove_only()
                    and float(getattr(nerv_runner, "_life_settled_at", 0) or 0) > 0
                )
            ):
                try:
                    event_trace.emit_perf(
                        mem=mem,
                        hp=hp,
                        team=team,
                        weps=len(weapons),
                        active=active_weapon,
                        in_match=in_match,
                        ipc="",
                        life=bool(getattr(nerv_runner, "_life_loaded", False)),
                        pend_r=int(getattr(nerv_runner, "_pending_render_weapon", 0) or 0),
                        knife_pend=int(getattr(nerv_runner, "_knife_dll_pending", 0) or 0),
                        body_pend=bool(getattr(nerv_runner, "_glove_body_pending", False)),
                        every_sec=2.0 if in_match else 4.0,
                        mirror=False,
                    )
                except Exception:  # noqa: BLE001
                    pass
            # Death-heartbeat chỉ khi log bật (tránh ipc_snapshot mỗi 2.5s).
            if app_log.is_enabled() and getattr(nerv_runner, "_death_locked", False):
                now_hb = time.time()
                if now_hb - last_death_hb >= 2.5:
                    last_death_hb = now_hb
                    try:
                        nerv_runner.death_heartbeat()
                    except Exception as exc:  # noqa: BLE001
                        app_log.warn(f"death-hb lỗi: {exc}")
        elif nerv_runner and not pawn:
            # Log 192013: PAWN.lost nhưng không gọi tick → bỏ DEATH → respawn
            # giữ vis=DONE cũ → súng không load. Luôn tick(0) khi đang trận/chết.
            try:
                if (
                    getattr(nerv_runner, "_in_match", False)
                    or getattr(nerv_runner, "_life_loaded", False)
                    or getattr(nerv_runner, "_death_locked", False)
                    or getattr(nerv_runner, "_awaiting_respawn", False)
                ):
                    t_tick0 = time.perf_counter()
                    nerv_meta = nerv_runner.tick(0, [], active_weapon=0)
                    tick_ms = (time.perf_counter() - t_tick0) * 1000.0
                    if event_trace:
                        try:
                            event_trace.note_loop_timing(tick_ms=tick_ms)
                        except Exception:  # noqa: BLE001
                            pass
                in_match = bool(getattr(nerv_runner, "_in_match", False))
                if getattr(nerv_runner, "_death_locked", False) or getattr(
                    nerv_runner, "_awaiting_respawn", False,
                ):
                    loop_interval = loop_busy
                elif signon >= 2:
                    loop_interval = loop_lobby
                else:
                    loop_interval = loop_menu
                if app_log.is_enabled() and getattr(nerv_runner, "_death_locked", False):
                    now_hb = time.time()
                    if now_hb - last_death_hb >= 2.5:
                        last_death_hb = now_hb
                        try:
                            nerv_runner.death_heartbeat()
                        except Exception as exc:  # noqa: BLE001
                            app_log.warn(f"death-hb lỗi: {exc}")
            except Exception as exc:  # noqa: BLE001
                app_log.warn(f"Nerv tick(0) lỗi: {exc}")
                if signon >= 2:
                    loop_interval = loop_lobby
                else:
                    loop_interval = loop_menu
        elif pawn and not prefer_nerv:
            loop_interval = loop_idle
            from skin_changer_legacy import tick_legacy
            applied = tick_legacy(
                mem, off, cfg, knife_def_indexes, pawn, weapons,
                active_weapon=active_weapon,
            )
        else:
            # Main menu / không pawn — nhanh hơn khi đang CONNECTED (tìm trận).
            if signon >= 2:
                loop_interval = loop_lobby
            else:
                loop_interval = loop_menu

        state = "in_game" if pawn else "menu"
        now = time.time()
        # Active def rẻ (không quét viewmodel) — đủ cho UI loadout.
        if not active_weapon or not in_match:
            diag_def = diag_paint = diag_vm = 0
        elif now - last_diag_probe >= 1.0:
            last_diag_probe = now
            diag_def = diag_paint = diag_vm = 0
            try:
                diag_def = read_weapon_def(mem, off, active_weapon, max_def=526)
                if 0 < diag_def < 600 or diag_def in knife_def_indexes or (500 <= diag_def <= 526):
                    diag_paint = mem.read_i32(active_weapon + off.m_nFallbackPaintKit)
                else:
                    diag_def = 0
            except Exception:  # noqa: BLE001
                pass
        # Probe/diag nặng chỉ khi Log Live.
        if app_log.is_enabled() and not pawn and now - last_diag >= 12.0:
            last_diag = now
            from player_diag import log_player_probe, probe_player_state

            verbose = pawn_probe_verbose_left > 0
            if verbose:
                pawn_probe_verbose_left -= 1
            probe = probe_player_state(
                mem,
                off,
                steam_id_config=cfg.steam_id64,
                refresh_base=verbose,
            )
            if (
                not offsets_refreshed
                and not probe.pawn
                and not probe.entity_list_looks_valid
            ):
                offsets_refreshed = True
                try:
                    import offsets as offsets_mod
                    off = offsets_mod.load(force_refresh=True)
                    app_log.info("Offset stale — đã tải lại từ cs2-dumper")
                    probe = probe_player_state(
                        mem, off, steam_id_config=cfg.steam_id64, refresh_base=True,
                    )
                except Exception as exc:  # noqa: BLE001
                    app_log.warn(f"Refresh offset lỗi: {exc}")
            log_player_probe(probe, verbose=verbose)

        if status_cb is not None and (now - last_status_push >= 1.5):
            last_status_push = now
            life_loaded = bool(nerv_meta.get("life_loaded", False))
            preload_phase = str(nerv_meta.get("preload_phase") or "")
            preload_armed = bool(nerv_meta.get("preload_armed", False))
            if not preload_phase and nerv_runner:
                try:
                    p = getattr(nerv_runner, "_preload", None)
                    if p is not None:
                        preload_phase = getattr(getattr(p, "phase", None), "name", "") or ""
                        preload_armed = bool(getattr(p, "armed", False))
                except Exception:  # noqa: BLE001
                    pass

            active_label = ""
            if nerv_runner and diag_def:
                try:
                    tnum = int(team) if team else int(getattr(nerv_runner, "m_last_team", 0) or 0)
                    active_label = str(nerv_runner._weapon_label(diag_def, tnum) or "")
                except Exception:  # noqa: BLE001
                    active_label = ""

            progress, progress_label = _runtime_progress(
                in_match=in_match,
                life_loaded=life_loaded,
                preload_phase=preload_phase,
                preload_armed=preload_armed,
                dll_ok=dll_ok,
                death_locked=bool(getattr(nerv_runner, "_death_locked", False)) if nerv_runner else False,
            )
            hub_phase = ""
            inv_ready = False
            if nerv_runner:
                try:
                    hub_phase = str(getattr(nerv_runner, "_hub_phase", "") or "")
                    inv = getattr(nerv_runner, "_inv_loadout", None)
                    if inv is None:
                        inv_ready = hub_phase == "idle" and not in_match
                    else:
                        inv_ready = bool(inv.prepare_done())
                except Exception:  # noqa: BLE001
                    hub_phase = ""
                    inv_ready = False
            status_cb({
                "state": state,
                "phase": phase,
                "weapons": len(weapons),
                "dll_ok": dll_ok,
                "dll_error": dll_error,
                "active_def": diag_def,
                "active_paint": diag_paint,
                "active_label": active_label,
                "life_loaded": life_loaded,
                "preload_phase": preload_phase,
                "preload_armed": preload_armed,
                "progress": progress,
                "progress_label": progress_label,
                "hub_phase": hub_phase,
                "inv_ready": inv_ready,
            })
        elif status_cb is None and now - last_status >= 5.0:
            label = "trong trận" if pawn else "menu"
            print(f"\r[skin-changer] {label} | vũ khí: {len(weapons)} | nerv   ",
                  end="", flush=True)
            last_status = now

        time.sleep(loop_interval)
