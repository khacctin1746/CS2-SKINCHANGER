"""Match preload pipeline (plan B) — load skin resources once when entering a match.

Goal (user request): behave like loadout skins — game materials warm once on
match enter, then runtime is memory-paint only (no UpdateSkin/Attr/Body storm).

Phases
------
  IDLE          hub / not in match
  ENTER         match flag just set — wait life + weapons
  MEMORY        paint every loadout gun/knife in bag (no DLL)
  VISUAL        one Attr(mode4) + one UpdateSkin(mode2 light) per unique weapon
  GLOVE         one glove Attr (+ Body at most once / match)
  ARMED         runtime memory-only for guns; knife SetModel still allowed
  FAILED        armed=False, fall back to legacy nerv paths (logged)

Debug
-----
  event_trace cat=PRELOAD for every transition / skip / verify miss
  self_check() for offline unit cases
  dump_status() for diag lines
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from enum import IntEnum
from typing import Any, Callable

import app_log
import event_trace


class PreloadPhase(IntEnum):
    IDLE = 0
    ENTER = 1
    MEMORY = 2
    VISUAL = 3
    GLOVE = 4
    ARMED = 5
    FAILED = 6


# Timing — live AZ 20260803: cold deagle ~3.7s bị kẹt chờ GLOVE/Body.
# Plan B: MEMORY+VISUAL nhanh → ARMED; glove Body chạy async sau arm.
_ENTER_MIN_LIFE_SEC = 0.08          # đủ 1–2 tick life; giảm flash default
_VISUAL_GAP_SEC = 0.02              # ~1 frame @60–120Hz giữa warm cmds
_VISUAL_GAP_TAIL_SEC = 0.06         # sau 2 khẩu đầu: giãn ra, tránh hitch train
_VERIFY_INTERVAL_SEC = 8.0          # ARMED verify thường hơn (DM entity churn)
_MATCH_EXIT_NO_PAWN_SEC = 8.0
_REWARM_AFTER_SEC = 5.0             # ARMED nhưng soft-fail → warm lại 1 lần
_MAX_VISUAL_PER_MATCH = 24
_VISUAL_MAX_RETRY = 2               # warm fail → xếp lại cuối hàng, tối đa 2 lần
_FAIL_SOFT_ARM = True               # lỗi → vẫn ARMED (100% plan B, không legacy)
_GLOVE_BLOCK_ARM_SEC = 0.35         # schedule Body rồi arm — không chờ 3s
# Pistol defs — warm trước rifle (hay cầm sớm sau spawn DM).
_PISTOL_DEFS = frozenset({1, 2, 3, 4, 30, 32, 36, 61, 63, 64})


@dataclass
class PreloadTarget:
    weapon: int
    def_i: int
    paint: int
    is_knife: bool = False


@dataclass
class PreloadStats:
    match_id: int = 0
    memory_ok: int = 0
    visual_ok: int = 0
    visual_skip: int = 0
    visual_fail: int = 0
    glove_ok: bool = False
    body_ok: bool = False
    verify_ok: int = 0
    verify_miss: int = 0
    repair_used: int = 0
    armed_at: float = 0.0
    last_error: str = ""


@dataclass
class MatchPreloadController:
    """Owns match-scoped preload state. NervSkinRunner calls tick/hooks."""

    enabled: bool = True
    phase: PreloadPhase = PreloadPhase.IDLE
    stats: PreloadStats = field(default_factory=PreloadStats)
    _match_serial: int = 0
    _phase_since: float = 0.0
    _visual_queue: list[PreloadTarget] = field(default_factory=list)
    _visual_done_w: set[int] = field(default_factory=set)
    _visual_done_defs: set[int] = field(default_factory=set)
    _visual_pending_defs: dict[int, int] = field(default_factory=dict)  # def → weapon
    _visual_retry: dict[int, int] = field(default_factory=dict)
    # Entity dao đã được 1× UpdateSkin sau SetModel (ARMED chỉ chặn lần sau).
    _knife_updateskin_done: set[int] = field(default_factory=set)
    _last_visual_at: float = 0.0
    _last_verify_at: float = 0.0
    _no_pawn_since: float = 0.0
    _glove_done: bool = False
    _body_done: bool = False
    _armed_match: int = 0
    _rewarm_used: bool = False
    _enter_at: float = 0.0
    _life_seen_at: float = 0.0
    _debug_verbose: bool = False

    # ------------------------------------------------------------------ API
    @property
    def armed(self) -> bool:
        return self.enabled and self.phase == PreloadPhase.ARMED

    def note_visual_confirmed(self, weapon: int, def_i: int, ok: bool) -> None:
        """DLL đã xác nhận (hoặc bỏ) lệnh warm của def này.

        ok=True → def warm thật. ok=False → xoá cờ chờ để nerv/rewarm còn queue
        lại; nếu không thì lệnh bị bỏ vẫn được coi là warm xong.
        """
        d = int(def_i or 0)
        w = int(weapon or 0)
        if not d and not w:
            return
        pend_w = self._visual_pending_defs.pop(d, 0) if d else 0
        if not ok:
            if d:
                self._visual_done_defs.discard(d)
            if w:
                self._visual_done_w.discard(w)
            return
        if d:
            self._visual_done_defs.add(d)
        if w:
            self._visual_done_w.add(w)
        elif pend_w:
            self._visual_done_w.add(pend_w)

    def visual_warmed_weapon(self, weapon: int, def_i: int) -> bool:
        """Def/entity này đã được warm material ở phase VISUAL chưa?

        ARMED chỉ ghi memory, nên nerv cần biết def nào thực sự đã UpdateSkin —
        def warm fail mà coi như done thì súng đó vanilla cả trận.
        """
        w = int(weapon or 0)
        if w and w in self._visual_done_w:
            return True
        d = int(def_i or 0)
        return bool(d and d in self._visual_done_defs)

    @property
    def runtime_gun_memory_only(self) -> bool:
        """True → Nerv must not queue gun UpdateSkin/Attr (except held exempt).

        Audit B1: chỉ block từ VISUAL trở đi — ENTER/MEMORY cho nerv UpdateSkin
        held nếu cần; IDLE/FAILED không block (legacy fallback).
        """
        return self.enabled and self.phase in (
            PreloadPhase.VISUAL,
            PreloadPhase.GLOVE,
            PreloadPhase.ARMED,
        )

    def dump_status(self) -> str:
        age = (time.time() - self.stats.armed_at) if self.stats.armed_at else -1
        return (
            f"preload phase={self.phase.name} match=#{self._match_serial} "
            f"mem={self.stats.memory_ok} vis={self.stats.visual_ok}/"
            f"{self.stats.visual_fail} glove={int(self.stats.glove_ok)} "
            f"body={int(self.stats.body_ok)} verify_miss={self.stats.verify_miss} "
            f"repair={self.stats.repair_used} armed_age={age:.1f}s "
            f"err={self.stats.last_error or '-'}"
        )

    def on_match_enter(self) -> None:
        if not self.enabled:
            return
        self._match_serial += 1
        self.stats = PreloadStats(match_id=self._match_serial)
        self._visual_queue.clear()
        self._visual_done_w.clear()
        self._visual_done_defs.clear()
        self._visual_pending_defs.clear()
        self._visual_retry.clear()
        self._knife_updateskin_done.clear()
        self._glove_done = False
        self._body_done = False
        self._armed_match = 0
        self._rewarm_used = False
        self._enter_at = time.time()
        self._life_seen_at = 0.0
        self._no_pawn_since = 0.0
        self._set_phase(PreloadPhase.ENTER, why="into_match")
        app_log.info(
            f"Preload: ENTER match=#{self._match_serial} — "
            f"warm loadout once, rồi memory-only",
        )

    def on_match_exit(self, *, why: str = "exit") -> None:
        if self.phase == PreloadPhase.IDLE:
            return
        event_trace.emit(
            "PRELOAD", "match_exit",
            why=why, phase=self.phase.name, **self._stat_fields(),
        )
        app_log.info(f"Preload: EXIT ({why}) — {self.dump_status()}")
        self.phase = PreloadPhase.IDLE
        self._phase_since = time.time()
        self._visual_queue.clear()

    def on_team_change(self) -> None:
        """Team swap: keep ARMED + glove warm — no re-Attr (mode4 hang 025045)."""
        if not self.armed:
            return
        # Không Attr lại. Cho một nudge SetBodyGroup(1) — body_done cũ chặn mode3.
        self._body_done = False
        event_trace.emit("PRELOAD", "team_change_keep_armed", **self._stat_fields())
        app_log.info("Preload: đổi phe — giữ ARMED, mở 1 nudge body (no Attr)")

    def on_respawn(
        self,
        nerv: Any,
        *,
        pawn: int = 0,
        weapons: list[int] | None = None,
        team: int = 0,
        active_weapon: int = 0,
    ) -> None:
        """DM/comp respawn: memory-paint bag ngay (không chờ verify 8–15s)."""
        # B16: cho phép burst cả ENTER/MEMORY (death mid-warm).
        if not self.enabled or self.phase in (PreloadPhase.IDLE, PreloadPhase.FAILED):
            return
        try:
            pawn = int(pawn or getattr(nerv, "_tick_pawn", 0) or 0)
            weapons = list(
                weapons
                if weapons is not None
                else (getattr(nerv, "_tick_weapons", None) or [])
            )
            team = int(team or getattr(nerv, "m_last_team", 0) or 0)
            steam = int(nerv._steam_id_fast() or 0)
            if not pawn or not weapons:
                return
            for w in weapons:
                try:
                    nerv._applied.discard(w)
                except Exception:  # noqa: BLE001
                    pass
            n = 0
            if getattr(nerv, "_guns_enabled", lambda: True)():
                n = int(nerv._apply_inventory_guns_memory(
                    pawn, weapons, steam, team, label="preload-respawn",
                ) or 0)
            aw = int(active_weapon or getattr(nerv, "_tick_active", 0) or 0)
            if aw:
                try:
                    nerv._applied.discard(aw)
                    nerv._early_held_paint(pawn, aw, team)
                except Exception:  # noqa: BLE001
                    pass
            self.stats.repair_used += max(0, n)
            self._last_verify_at = time.time()
            if self.phase == PreloadPhase.VISUAL:
                # Chết giữa VISUAL: ptr trong queue là entity cũ (đã free) →
                # warm fail và entity mới không bao giờ warm (audit S18).
                self._build_visual_queue(nerv, pawn, weapons, team)
            event_trace.emit(
                "PRELOAD", "respawn_memory_burst",
                applied=n, weps=len(weapons), team=team, **self._stat_fields(),
            )
            if n:
                app_log.info(f"Preload RESPAWN memory: {n} guns (bag={len(weapons)})")
        except Exception as exc:  # noqa: BLE001
            self.stats.last_error = f"respawn:{exc}"

    def note_life_loaded(self) -> None:
        if self.phase in (PreloadPhase.ENTER, PreloadPhase.MEMORY) and not self._life_seen_at:
            self._life_seen_at = time.time()
            event_trace.emit("PRELOAD", "life_seen", match=self._match_serial)

    # -------------------------------------------------------------- tick
    def tick(self, nerv: Any) -> dict[str, Any]:
        """Advance one preload step. Returns meta flags for nerv tick."""
        meta = {
            "preload_phase": self.phase.name,
            "preload_armed": self.armed,
            "did_work": False,
        }
        if not self.enabled:
            return meta

        # Match exit detection
        in_match = bool(getattr(nerv, "_in_match", False))
        pawn = int(getattr(nerv, "_tick_pawn", 0) or 0)
        if not in_match:
            if self.phase != PreloadPhase.IDLE:
                self.on_match_exit(why="not_in_match")
            return meta
        if not pawn:
            # B7: gap spectator/loading — đừng EXIT preload (reset warm mid-round).
            if self._no_pawn_since <= 0:
                self._no_pawn_since = time.time()
            elif (
                self.phase in (PreloadPhase.ENTER, PreloadPhase.MEMORY)
                and (time.time() - self._no_pawn_since) >= _MATCH_EXIT_NO_PAWN_SEC
            ):
                # Spectator dài trong lúc warm: ENTER/MEMORY đứng mãi vì
                # _life_seen_at đã set (audit S17) — reset để warm lại từ đầu.
                self._no_pawn_since = 0.0
                self.on_match_exit(why="no_pawn_timeout")
            return meta
        self._no_pawn_since = 0.0

        if self.phase == PreloadPhase.IDLE:
            # Nerv may set in_match without calling on_match_enter — catch up.
            self.on_match_enter()
            meta["did_work"] = True
            return meta

        # Audit B7: spectator/no-pawn không EXIT preload nếu vẫn in_match.
        # (exit chỉ khi tick thấy not in_match phía trên.)

        if self.phase == PreloadPhase.ENTER:
            meta["did_work"] = self._phase_enter(nerv)
        elif self.phase == PreloadPhase.MEMORY:
            meta["did_work"] = self._phase_memory(nerv)
        elif self.phase == PreloadPhase.VISUAL:
            meta["did_work"] = self._phase_visual(nerv)
        elif self.phase == PreloadPhase.GLOVE:
            meta["did_work"] = self._phase_glove(nerv)
        elif self.phase == PreloadPhase.ARMED:
            self._sync_glove_stats(nerv)
            if self._maybe_rewarm_after_soft_fail(nerv):
                meta["did_work"] = True
            else:
                meta["did_work"] = self._phase_armed_verify(nerv)
        elif self.phase == PreloadPhase.FAILED:
            pass

        meta["preload_phase"] = self.phase.name
        meta["preload_armed"] = self.armed
        return meta

    # ---------------------------------------------------------- phases
    def _phase_enter(self, nerv: Any) -> bool:
        life = bool(getattr(nerv, "_life_loaded", False))
        if not life:
            return False
        self.note_life_loaded()
        age = time.time() - (self._life_seen_at or time.time())
        if age < _ENTER_MIN_LIFE_SEC:
            return False
        # B2: chờ hết death/freeze trước MEMORY.
        if getattr(nerv, "_death_locked", False):
            return False
        try:
            dll = getattr(nerv, "dll", None)
            if dll is not None and getattr(dll, "frozen", False):
                return False
        except Exception:  # noqa: BLE001
            pass
        self._set_phase(PreloadPhase.MEMORY, why="life_settled")
        return True

    def _phase_memory(self, nerv: Any) -> bool:
        """Paint entire bag from loadout — no DLL. Force rewrite (skip _applied)."""
        try:
            pawn = int(getattr(nerv, "_tick_pawn", 0) or 0)
            weapons = list(getattr(nerv, "_tick_weapons", None) or [])
            team = int(getattr(nerv, "m_last_team", 0) or 0)
            steam = int(nerv._steam_id_fast() or 0)
            guns_on = bool(
                getattr(nerv, "_guns_enabled", lambda: True)()
            )
            # Log 024410: applied=0 vì early-paint đã mark _applied — force lại.
            for w in weapons:
                try:
                    nerv._applied.discard(w)
                except Exception:  # noqa: BLE001
                    pass
            n = 0
            if guns_on:
                n = int(nerv._apply_inventory_guns_memory(
                    pawn, weapons, steam, team, label="preload-mem",
                ) or 0)
            else:
                try:
                    nerv._purge_gun_pipeline(why="preload_guns_off")
                except Exception:  # noqa: BLE001
                    pass
            aw = int(getattr(nerv, "_tick_active", 0) or 0)
            if aw:
                try:
                    nerv._applied.discard(aw)
                    # KG: không early-paint/immediate dao trước găng (Body∩SetModel).
                    kg = False
                    try:
                        kg = bool(
                            callable(getattr(nerv, "_knife_glove_only", None))
                            and nerv._knife_glove_only()
                        )
                    except Exception:  # noqa: BLE001
                        kg = not guns_on
                    d = int(nerv._read_def(aw) or 0)
                    kd = getattr(nerv, "knife_defs", set()) or set()
                    is_k = bool(
                        d in kd or (500 <= d <= 526) or d in (41, 42, 59)
                    )
                    if not (kg and is_k):
                        nerv._early_held_paint(pawn, aw, team)
                    if (
                        (not kg)
                        and hasattr(nerv, "_apply_knife_immediate")
                        and is_k
                    ):
                        nerv._apply_knife_immediate(pawn, aw, steam, team)
                except Exception:  # noqa: BLE001
                    pass
            self.stats.memory_ok += max(0, n)
            event_trace.emit(
                "PRELOAD", "memory_pass",
                applied=n, weps=len(weapons), team=team,
                guns=guns_on, **self._stat_fields(),
            )
            if guns_on:
                app_log.info(f"Preload MEMORY: painted {n} guns (bag={len(weapons)})")
                self._build_visual_queue(nerv, pawn, weapons, team)
                self._set_phase(PreloadPhase.VISUAL, why=f"queue={len(self._visual_queue)}")
            else:
                app_log.info(
                    f"Preload MEMORY: chỉ dao+găng — skip VISUAL súng "
                    f"(bag={len(weapons)})",
                )
                self._visual_queue.clear()
                self._set_phase(PreloadPhase.GLOVE, why="guns_off")
            return True
        except Exception as exc:  # noqa: BLE001
            return self._fail(f"memory:{exc}")

    def _build_visual_queue(
        self, nerv: Any, pawn: int, weapons: list[int], team: int,
    ) -> None:
        self._visual_queue.clear()
        seen: set[int] = set()
        knife_defs = getattr(nerv, "knife_defs", set()) or set()

        def _push(w: int) -> None:
            if not w or w in seen or w in self._visual_done_w:
                return
            try:
                def_i = int(nerv._read_def(w) or 0)
            except Exception:  # noqa: BLE001
                return
            if def_i <= 0:
                return
            is_knife = def_i in knife_defs or (500 <= def_i <= 526)
            paint = 0
            if is_knife:
                info = nerv._knife_info(team) if hasattr(nerv, "_knife_info") else None
                paint = int(info.paint_kit) if info else 0
            else:
                if not getattr(nerv, "_guns_enabled", lambda: True)():
                    return
                job = nerv._job_for_gun(w, team) if hasattr(nerv, "_job_for_gun") else None
                paint = int(job.info.paint_kit) if job else 0
            if paint <= 0:
                return
            seen.add(w)
            self._visual_queue.append(
                PreloadTarget(weapon=w, def_i=def_i, paint=paint, is_knife=is_knife),
            )

        aw = int(getattr(nerv, "_tick_active", 0) or 0)
        if aw:
            _push(aw)
        # Pistols before rifles — live AZ: deagle cầm sớm, cold paint 3.7s.
        pistols: list[int] = []
        others: list[int] = []
        for w in weapons:
            if not w or w == aw:
                continue
            try:
                d = int(nerv._read_def(w) or 0)
            except Exception:  # noqa: BLE001
                d = 0
            (pistols if d in _PISTOL_DEFS else others).append(w)
        for w in pistols + others:
            _push(w)
            if len(self._visual_queue) >= _MAX_VISUAL_PER_MATCH:
                break
        event_trace.emit(
            "PRELOAD", "visual_queue",
            n=len(self._visual_queue),
            defs=[t.def_i for t in self._visual_queue[:12]],
            paints=[t.paint for t in self._visual_queue[:12]],
        )

    def _phase_visual(self, nerv: Any) -> bool:
        """One DLL visual warm per weapon — Attr + UpdateSkin light (guns only).

        Knives: skip UpdateSkin here (SetModel path stays per-life in nerv).
        """
        now = time.time()
        # 2 target đầu (held + pistol) warm sát nhau; phần còn lại giãn ra để
        # không thành chuỗi hitch lúc vào trận (audit P29).
        done_n = self.stats.visual_ok + self.stats.visual_fail
        gap = _VISUAL_GAP_SEC if done_n < 2 else _VISUAL_GAP_TAIL_SEC
        if now - self._last_visual_at < gap:
            return False
        if getattr(nerv, "_death_locked", False):
            return False
        if getattr(nerv, "_dll_ipc_busy", lambda: False)():
            return False
        # Freeze (death/round reset): DLL trả 0xFD — warm coi như ok = skin cold
        # vĩnh viễn (audit S20). Chờ hết freeze rồi warm.
        try:
            dll = getattr(nerv, "dll", None)
            if dll is not None and getattr(dll, "frozen", False):
                return False
        except Exception:  # noqa: BLE001
            pass
        # Held đang render bởi nerv — 2 UpdateSkin cùng entity = IPC fight (S16).
        if int(getattr(nerv, "_render_inflight_weapon", 0) or 0):
            return False

        # Pop next gun target (skip knives in visual warm).
        while self._visual_queue and self._visual_queue[0].is_knife:
            skip = self._visual_queue.pop(0)
            self.stats.visual_skip += 1
            event_trace.emit(
                "PRELOAD", "visual_skip_knife",
                def_i=skip.def_i, weapon=skip.weapon,
            )

        if not self._visual_queue:
            app_log.info(
                f"Preload VISUAL done: ok={self.stats.visual_ok} "
                f"fail={self.stats.visual_fail} skip={self.stats.visual_skip}",
            )
            self._set_phase(PreloadPhase.GLOVE, why="visual_empty")
            return True

        tgt = self._visual_queue.pop(0)
        self._last_visual_at = now
        pawn = int(getattr(nerv, "_tick_pawn", 0) or 0)
        ok = self._warm_gun_visual(nerv, pawn, tgt)
        if ok:
            self.stats.visual_ok += 1
            # Không DLL = chỉ memory: def CHƯA được warm material thật, đừng
            # đánh dấu warmed (audit S10) — DLL lên sau sẽ warm lại.
            dll_warm = False
            try:
                dll = getattr(nerv, "dll", None)
                dll_warm = bool(dll is not None and getattr(dll, "hook_ok", False))
            except Exception:  # noqa: BLE001
                dll_warm = False
            if dll_warm:
                # Chỉ là "đã gửi": DLL có thể bỏ (freeze/warm/stale). Chốt warm
                # khi note_visual_confirmed() báo về từ _poll_render_inflight —
                # đánh warm ngay ở đây thì lệnh bị bỏ = súng vanilla cả trận.
                self._visual_pending_defs[tgt.def_i] = tgt.weapon
                try:
                    nerv._gun_attr_done_defs.add(tgt.def_i)
                except Exception:  # noqa: BLE001
                    pass
            else:
                self._visual_done_w.add(tgt.weapon)
            event_trace.emit(
                "PRELOAD", "visual_ok",
                def_i=tgt.def_i, paint=tgt.paint, weapon=tgt.weapon,
            )
            if self._debug_verbose:
                app_log.info(
                    f"Preload VISUAL ok def={tgt.def_i} paint={tgt.paint} "
                    f"0x{tgt.weapon:X} ({self.stats.visual_ok} done, "
                    f"{len(self._visual_queue)} left)",
                )
        else:
            self.stats.visual_fail += 1
            # Fail 1 lần mà pop luôn = khẩu đó không bao giờ warm (ARMED chỉ ghi
            # memory) → cho retry có giới hạn ở cuối hàng đợi.
            tries = self._visual_retry.get(tgt.weapon, 0) + 1
            self._visual_retry[tgt.weapon] = tries
            requeued = tries <= _VISUAL_MAX_RETRY
            if requeued:
                self._visual_queue.append(tgt)
            event_trace.emit(
                "PRELOAD", "visual_fail",
                def_i=tgt.def_i, paint=tgt.paint, weapon=tgt.weapon,
                tries=tries, requeued=requeued,
            )
            app_log.warn(
                f"Preload VISUAL fail def={tgt.def_i} 0x{tgt.weapon:X} "
                + (f"— retry {tries}/{_VISUAL_MAX_RETRY}" if requeued else "— bỏ qua"),
            )
        return True

    def _warm_gun_visual(self, nerv: Any, pawn: int, tgt: PreloadTarget) -> bool:
        """Memory ensure + mode2 light with attrs (safe path, not mode6)."""
        if tgt.is_knife:
            return True
        if not getattr(nerv, "_guns_enabled", lambda: True)():
            return False
        if not nerv or not getattr(nerv, "dll", None) or not nerv.dll.hook_ok:
            # No DLL — memory-only warm counts as soft OK.
            return True
        try:
            team = int(getattr(nerv, "m_last_team", 0) or 0)
            job = nerv._job_for_gun(tgt.weapon, team)
            if not job:
                return False
            steam = int(nerv._steam_id_fast() or 0)
            nerv._write_gun_memory(
                pawn, job, steam, inject_attrs=False, held=True,
            )
            hud = 0
            try:
                hud = int(nerv._resolve_hud_weapon(pawn, tgt.weapon) or 0)
            except Exception:  # noqa: BLE001
                hud = 0
            # Avoid circular import nerv_skin — mesh mask helper on runner if present.
            mask = 2
            try:
                if hasattr(nerv, "gun_mesh_mask"):
                    mask = int(nerv.gun_mesh_mask(job.info.paint_kit))
                elif hasattr(nerv, "_gun_mesh_mask"):
                    mask = int(nerv._gun_mesh_mask(job.info.paint_kit))
            except Exception:  # noqa: BLE001
                mask = 2
            vec = tgt.weapon + nerv.off.weapon_attribute_vector
            ok = bool(nerv.dll.apply_gun_instant(
                tgt.weapon, hud, mask,
                paint_kit=job.info.paint_kit,
                seed=job.info.seed,
                wear=job.info.wear,
                attr_vector=vec,
                wait=False,
                timeout=0.1,
            ))
            if ok:
                try:
                    nerv.attr_cache[vec] = int(job.info.paint_kit)
                    nerv._mark_dll_cmd()
                    # B3: không mark visual DONE trên queue async — chỉ memory+inflight.
                    # DONE thật khi paint verify / sync cmd (không 0xFD/0xFE).
                    if hasattr(nerv, "_begin_render_inflight"):
                        nerv._begin_render_inflight(
                            tgt.weapon, tgt.def_i, hud=hud,
                        )
                except Exception:  # noqa: BLE001
                    pass
            return ok
        except Exception as exc:  # noqa: BLE001
            self.stats.last_error = f"warm:{exc}"
            app_log.warn(f"Preload warm lỗi: {exc}")
            return False

    def _phase_glove(self, nerv: Any) -> bool:
        """Schedule glove once then ARMED — don't block on Body (live AZ cold 3.7s)."""
        if self._glove_done:
            self._arm()
            return True
        cfg = getattr(nerv, "cfg", None)
        if not cfg or not getattr(cfg, "enable_gloves", False) or not cfg.any_glove():
            self._glove_done = True
            self.stats.glove_ok = True
            event_trace.emit("PRELOAD", "glove_skip_disabled")
            self._arm()
            return True
        try:
            pending = bool(getattr(nerv, "_glove_post_load_pending", False))
            init = bool(getattr(nerv, "_glove_init_done", False))
            body_ok = bool(getattr(nerv, "_glove_body_ok", False))
            if not init and not pending and hasattr(nerv, "_schedule_glove_post_load"):
                nerv._schedule_glove_post_load(require_knife=False)
                event_trace.emit("PRELOAD", "glove_scheduled")
            if init or body_ok:
                self._glove_done = True
                self.stats.glove_ok = True
                self.stats.body_ok = body_ok
                self._body_done = body_ok
                event_trace.emit("PRELOAD", "glove_done", **self._stat_fields())
                self._arm()
                return True
            # Soft-arm nhanh: Body/Attr chạy async sau ARMED (should_block_glove_body
            # chỉ chặn khi body_done — vẫn cho 1× mode3).
            if (time.time() - self._phase_since) >= _GLOVE_BLOCK_ARM_SEC:
                self._glove_done = True
                # pending = mới schedule, CHƯA xong → không đánh glove_ok
                # (fake ok làm dump_status/verify tin găng đã xong — audit S6).
                self.stats.glove_ok = bool(init)
                event_trace.emit(
                    "PRELOAD", "glove_soft_arm",
                    pending=int(pending), init=int(init), **self._stat_fields(),
                )
                app_log.info("Preload: glove scheduled — ARMED (Body async)")
                self._arm()
                return True
        except Exception as exc:  # noqa: BLE001
            return self._fail(f"glove:{exc}")
        return False

    def _arm(self) -> None:
        self.stats.armed_at = time.time()
        self._armed_match = self._match_serial
        self._set_phase(PreloadPhase.ARMED, why="warm_complete")
        app_log.info(
            f"Preload ARMED match=#{self._match_serial} — "
            f"runtime GUN = memory-only | {self.dump_status()}",
        )
        event_trace.emit("PRELOAD", "armed", **self._stat_fields())

    def _maybe_rewarm_after_soft_fail(self, nerv: Any) -> bool:
        """Soft-fail luôn ARMED → warm dở dang tồn tại cả trận (audit S9).

        Cho 1 lần warm lại / trận khi ARMED mà chưa warm được khẩu nào.
        """
        if self._rewarm_used:
            return False
        if self.stats.visual_ok > 0:
            return False
        # Trước đây đòi last_error, nhưng warm fail chỉ tăng visual_fail →
        # trận nào warm fail hết cũng không bao giờ được warm lại.
        if not self.stats.last_error and self.stats.visual_fail <= 0:
            return False
        if (time.time() - self.stats.armed_at) < _REWARM_AFTER_SEC:
            return False
        try:
            if not getattr(nerv, "_guns_enabled", lambda: True)():
                return False
            pawn = int(getattr(nerv, "_tick_pawn", 0) or 0)
            weapons = list(getattr(nerv, "_tick_weapons", None) or [])
            if not pawn or not weapons:
                return False
            team = int(getattr(nerv, "m_last_team", 0) or 0)
            self._rewarm_used = True
            self._build_visual_queue(nerv, pawn, weapons, team)
            if not self._visual_queue:
                return False
            self.stats.last_error = ""
            self._set_phase(PreloadPhase.VISUAL, why="rewarm_after_soft_fail")
            app_log.info("Preload: warm lại 1 lần (soft-fail trước đó)")
            return True
        except Exception:  # noqa: BLE001
            return False

    def _sync_glove_stats(self, nerv: Any) -> None:
        """ARMED: lấy trạng thái găng thật từ nerv (soft-arm xong async sau đó).

        Không sync thì glove_ok/body_ok đứng False cả trận sau soft-arm →
        should_block_glove_body() không bao giờ chặn = mode3 lặp mỗi life.
        """
        try:
            if not self.stats.glove_ok and getattr(nerv, "_glove_init_done", False):
                self.stats.glove_ok = True
            body_ok = bool(getattr(nerv, "_glove_body_ok", False))
            pawn_ok = int(getattr(nerv, "_glove_body_ok_pawn", 0) or 0)
            if body_ok and pawn_ok:
                self._body_done = True
                self.stats.body_ok = True
                self.stats.glove_ok = True
            elif self._body_done:
                # Nerv đã rollback (mode3 bị DLL debounce 0xFA / pawn mới): giữ
                # body_done thì should_block_glove_body() chặn luôn retry →
                # găng đứng bodygroup cũ.
                self._body_done = False
                self.stats.body_ok = False
                event_trace.emit("PRELOAD", "body_rollback", pawn=pawn_ok)
        except Exception:  # noqa: BLE001
            pass

    def _phase_armed_verify(self, nerv: Any) -> bool:
        """Periodic paint check — memory repair; optional 1× UpdateSkin / new entity.

        Respawn tạo weapon ptr mới — material đã warm match này nhưng entity mới
        đôi khi vẫn cần 1 touch nhẹ. Cap 1 lần / ptr (không storm).
        """
        # KG: không verify bag súng. Return before clock/read work on every idle wake.
        try:
            if callable(getattr(nerv, "_knife_glove_only", None)) and nerv._knife_glove_only():
                return False
            if callable(getattr(nerv, "_guns_enabled", None)) and not nerv._guns_enabled():
                return False
        except Exception:  # noqa: BLE001
            pass
        now = time.time()
        if now - self._last_verify_at < _VERIFY_INTERVAL_SEC:
            return False
        self._last_verify_at = now
        try:
            weapons = list(getattr(nerv, "_tick_weapons", None) or [])
            aw = int(getattr(nerv, "_tick_active", 0) or 0)
            team = int(getattr(nerv, "m_last_team", 0) or 0)
            pawn = int(getattr(nerv, "_tick_pawn", 0) or 0)
            miss = 0
            ok_n = 0
            knife_defs = getattr(nerv, "knife_defs", None) or set()
            for w in ([aw] if aw else []) + [x for x in weapons if x != aw]:
                if not w:
                    continue
                try:
                    def_i = int(nerv._read_def(w) or 0)
                except Exception:  # noqa: BLE001
                    def_i = 0
                is_knife = (
                    def_i in (42, 59)
                    or (500 <= def_i <= 526)
                    or (def_i in knife_defs)
                )
                if is_knife:
                    try:
                        if nerv._knife_needs_memory(w, team):
                            miss += 1
                            steam = int(nerv._steam_id_fast() or 0)
                            if nerv._knife_memory_sticky(
                                pawn, w, steam, team, active_weapon=aw,
                            ):
                                self.stats.repair_used += 1
                                event_trace.emit(
                                    "PRELOAD", "knife_memory_repair",
                                    weapon=w, def_i=def_i,
                                )
                        else:
                            ok_n += 1
                    except Exception:  # noqa: BLE001
                        pass
                    continue
                if not getattr(nerv, "_guns_enabled", lambda: True)():
                    continue
                job = nerv._job_for_gun(w, team) if hasattr(nerv, "_job_for_gun") else None
                if not job:
                    continue
                paint_ok = bool(nerv._paint_matches(w, job.info.paint_kit))
                if not paint_ok:
                    miss += 1
                    try:
                        steam = int(nerv._steam_id_fast() or 0)
                        nerv._write_gun_memory(
                            pawn, job, steam, inject_attrs=False, held=(w == aw),
                        )
                        self.stats.repair_used += 1
                        event_trace.emit(
                            "PRELOAD", "memory_repair",
                            def_i=job.info.target_def_index,
                            paint=job.info.paint_kit, weapon=w,
                        )
                    except Exception:  # noqa: BLE001
                        pass
                    continue
                ok_n += 1
                # Plan B 100%: không respawn UpdateSkin touch (gây lag + flash).
                # Chỉ memory — material đã warm lúc VISUAL đầu trận. CHỈ đánh
                # DONE khi def đó thật sự đã warm; paint khớp ≠ material sẵn
                # (audit S11) — entity def chưa warm phải để nerv UpdateSkin.
                if w not in self._visual_done_w and def_i in self._visual_done_defs:
                    self._visual_done_w.add(w)
                    try:
                        nerv._mark_weapon_visual_done(w, def_i)
                    except Exception:  # noqa: BLE001
                        pass
            self.stats.verify_ok += ok_n
            self.stats.verify_miss += miss
            if miss and self._debug_verbose:
                event_trace.emit_throttled(
                    "preload_verify",
                    "PRELOAD", "verify",
                    every_sec=4.0,
                    ok=ok_n, miss=miss, repairs=self.stats.repair_used,
                    mirror=True,
                )
            return miss > 0
        except Exception as exc:  # noqa: BLE001
            self.stats.last_error = f"verify:{exc}"
            return False

    # ---------------------------------------------------------- helpers
    def _set_phase(self, phase: PreloadPhase, *, why: str) -> None:
        prev = self.phase
        self.phase = phase
        self._phase_since = time.time()
        event_trace.emit(
            "PRELOAD", "phase",
            prev=prev.name, cur=phase.name, why=why, match=self._match_serial,
        )
        if self._debug_verbose and prev != phase:
            app_log.info(f"Preload phase {prev.name} → {phase.name} ({why})")

    def _fail(self, err: str) -> bool:
        """Plan B 100%: không FAILED→legacy. Soft-ARM để chặn storm mode2."""
        self.stats.last_error = err
        app_log.warn(f"Preload soft-fail (vẫn ARMED): {err}")
        event_trace.emit("PRELOAD", "soft_fail", err=err, **self._stat_fields())
        if _FAIL_SOFT_ARM:
            self._glove_done = True
            self._arm()
            return True
        self._set_phase(PreloadPhase.FAILED, why=err)
        return True

    def _stat_fields(self) -> dict[str, Any]:
        # Không dùng key 'body' — trùng kw emit → FAILED (log 024410).
        return {
            "match": self.stats.match_id,
            "mem": self.stats.memory_ok,
            "vis_ok": self.stats.visual_ok,
            "vis_fail": self.stats.visual_fail,
            "glove_ok": int(self.stats.glove_ok),
            "body_ok": int(self.stats.body_ok),
            "miss": self.stats.verify_miss,
            "repair": self.stats.repair_used,
        }

    def should_block_gun_dll(self, weapon: int = 0, def_i: int = 0) -> bool:
        if not self.runtime_gun_memory_only:
            return False
        # ARMED = memory-only, nhưng def nào warm fail thì phải để nerv
        # UpdateSkin, nếu không khẩu đó giữ texture vanilla tới hết trận.
        if self.phase == PreloadPhase.ARMED and (weapon or def_i):
            if not self.visual_warmed_weapon(weapon, def_i):
                return False
        return True

    def should_block_knife_updateskin(self, weapon: int = 0) -> bool:
        """Block storm only — cho 1× mode2 sau SetModel (audit B37/S15).

        ARMED: chặn spam, nhưng entity dao MỚI luôn được 1 lần UpdateSkin —
        nếu chặn tất cả thì dao chỉ có paint memory (vanilla texture) cả trận.
        FAILED: không block (legacy). GLOVE: cho mode2.
        """
        if not self.enabled:
            return False
        if self.phase != PreloadPhase.ARMED:
            return False
        if weapon and int(weapon) not in self._knife_updateskin_done:
            return False
        return True

    def note_knife_updateskin(self, weapon: int) -> None:
        """Đã UpdateSkin cho entity dao này — lần sau mới chặn."""
        if not weapon:
            return
        self._knife_updateskin_done.add(int(weapon))
        if len(self._knife_updateskin_done) > 64:
            self._knife_updateskin_done.clear()
            self._knife_updateskin_done.add(int(weapon))

    def should_block_glove_body(self) -> bool:
        """After first successful Body in this match, skip further mode3.

        B44: chỉ block khi body thật sự OK — không block sau soft-arm.
        """
        return self.armed and self._body_done and self.stats.body_ok

    def allows_visual_warm(self) -> bool:
        """Nerv gun DLL blocked, but controller may call apply_gun_instant in VISUAL."""
        return self.enabled and self.phase == PreloadPhase.VISUAL


# ---------------------------------------------------------------------------
# Offline self-check (no CS2 required)
# ---------------------------------------------------------------------------

def self_check(*, quiet: bool = True) -> tuple[int, int]:
    """Return (cases, failures). quiet=True: không spam log vào session thật."""
    fails = 0
    cases = 0

    def _case(name: str, cond: bool) -> None:
        nonlocal cases, fails
        cases += 1
        if not cond:
            fails += 1
            if not quiet:
                app_log.warn(f"Preload self_check FAIL: {name}")

    c = MatchPreloadController(enabled=True)
    c._debug_verbose = False
    _case("idle_start", c.phase == PreloadPhase.IDLE)
    c.on_match_enter()
    _case("enter", c.phase == PreloadPhase.ENTER and c.stats.match_id == 1)
    _case("no_block_on_enter", not c.should_block_gun_dll())  # B1
    c.phase = PreloadPhase.VISUAL
    _case("block_on_visual", c.should_block_gun_dll())
    c.phase = PreloadPhase.ENTER
    _case("not_armed_yet", not c.armed)
    # Soft-arm without noisy app_log path: set phase directly + fields.
    c.stats.last_error = "self_check"
    c._glove_done = True
    c.stats.armed_at = time.time()
    c._armed_match = c._match_serial
    c.phase = PreloadPhase.ARMED
    _case("soft_arm", c.armed and c.should_block_gun_dll())
    _case("knife_us_first_allowed", not c.should_block_knife_updateskin(0xDEAD))
    c.note_knife_updateskin(0xDEAD)
    _case("knife_us_second_blocked", c.should_block_knife_updateskin(0xDEAD))
    _case("knife_us_new_entity", not c.should_block_knife_updateskin(0xBEEF))
    c._body_done = True
    c.stats.body_ok = True
    _case("block_body", c.should_block_glove_body())
    c.on_match_exit(why="test")
    _case("exit_idle", c.phase == PreloadPhase.IDLE)
    c.on_match_enter()
    c.on_team_change()
    _case("enter2", c.stats.match_id == 2)
    _case("phase_names", PreloadPhase.ARMED.name == "ARMED")
    _case("stat_no_body_key", "body" not in c._stat_fields())

    if not quiet:
        if fails == 0:
            app_log.info(f"Preload self_check: OK cases={cases}")
        else:
            app_log.warn(f"Preload self_check: FAIL {fails}/{cases}")
    return cases, fails


def collect_loadout_paint_kits(cfg: Any) -> list[tuple[int, int]]:
    """[(def_or_0, paint_kit), ...] from ResolvedConfig for debug."""
    out: list[tuple[int, int]] = []
    seen: set[tuple[int, int]] = set()
    if bool(getattr(cfg, "enable_guns", True)):
        for mapping in (
            getattr(cfg, "gun_map", {}) or {},
            getattr(cfg, "gun_map_ct", {}) or {},
            getattr(cfg, "gun_map_t", {}) or {},
        ):
            for def_i, info in mapping.items():
                key = (int(def_i), int(info.paint_kit))
                if key in seen or info.paint_kit <= 0:
                    continue
                seen.add(key)
                out.append(key)
    for info in (cfg.all_knives() if hasattr(cfg, "all_knives") else []):
        key = (int(info.target_def_index), int(info.paint_kit))
        if key not in seen and info.paint_kit > 0:
            seen.add(key)
            out.append(key)
    for info in (cfg.all_gloves() if hasattr(cfg, "all_gloves") else []):
        key = (int(info.target_def_index), int(info.paint_kit))
        if key not in seen and info.paint_kit > 0:
            seen.add(key)
            out.append(key)
    return out
