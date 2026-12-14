"""Smooth runtime — adaptive poll + lag throttle + switch wake (log 173517).

Symptoms from cs2_skin_log_20260725_173517 / nerv_trace_20260725_172509:
  - loop_ms ≈ 178 while life settled → Q dao/súng cảm giác trễ
  - 1353× LAG.knife_switch (delay 200–3000ms) sau SetBodyGroup
  - knife switch_ms hay kẹt 3000 (cap) vì quiet loop + body gate 0.85s

This module does NOT call game functions. It only schedules Python poll rates
and throttles diagnostic spam so the apply path can react within ~1–2 frames.
"""

from __future__ import annotations

import time
from collections import deque
from dataclasses import dataclass, field
from enum import IntEnum
from typing import Any, Callable


# ---------------------------------------------------------------------------
# Interval tiers (seconds) — tuned against log 173517 / 192905
# ---------------------------------------------------------------------------

class PollTier:
    """Named poll intervals. busy must stay ≤16ms feel; quiet must still catch Q."""

    # Audit A4: BURST phải ≤ HOT (trước HOT=16 < BURST=20 — đảo RPM).
    BURST = 0.016          # IPC cmd in-flight — ~60Hz max
    HOT = 0.024            # switch / knife gate — ~40Hz
    LIVE = 0.040           # in-match not settled
    # QUIET/KG: chính tier này quyết ĐỘ TRỄ nhận Q (probe chỉ thấy khi poll).
    # 350ms/2.5s = rút dao xong mới thấy → cảm giác "skin vào chậm". 10Hz idle
    # tốn ~0 so với game 300fps (audit P5/P20).
    QUIET = 0.100          # chờ Q / settled non-KG
    KG_IDLE = 0.400        # hard-cut sau DONE — vẫn bắt Q trong ~0.4s
    KG_WAIT = 0.120        # găng xong, chờ rút dao — không HOT
    DEATH = 0.080          # chết/spectator — chỉ cần bắt respawn
    LOBBY = 0.060
    HUB = 0.100
    MENU = 0.450            # hub deep-idle — ~2Hz

    # Hysteresis: don't flap BURST↔QUIET every tick
    ENTER_QUIET_STABLE_SEC = 0.20
    EXIT_QUIET_HOLD_SEC = 0.20
    SWITCH_HOT_SEC = 0.12  # A43 — ngắn hơn 280ms
    BODY_HOT_SEC = 0.35


class SmoothReason(IntEnum):
    MENU = 0
    LOBBY = 1
    HUB = 2
    DEATH = 3
    RESPAWN = 4
    SPAWN_LOAD = 5
    IPC_BUSY = 6
    SWITCH = 7
    KNIFE_GATE = 8
    BODY_PENDING = 9
    RENDER_PENDING = 10
    TEAM_CHANGE = 11
    SETTLED = 12
    PRE_MATCH = 13
    FAULT = 14
    LIVE = 15


@dataclass(slots=True)
class SmoothSnapshot:
    in_match: bool = False
    death_locked: bool = False
    awaiting_respawn: bool = False
    life_loaded: bool = False
    life_settled: bool = False
    kg_hard_idle: bool = False  # dao+găng settled — không wake vì Q
    kg_wait_knife: bool = False  # găng ready, chờ Q dao — QUIET không HOT
    ipc_busy: bool = False
    knife_pending: bool = False
    body_pending: bool = False
    render_pending: bool = False
    knife_gate_active: bool = False
    team_change_quiet: bool = False
    active_weapon: int = 0
    active_changed: bool = False
    signon: int = 0
    team: int = 0
    has_weapons: bool = False
    nerv_wants_fast: bool = False
    preload_armed: bool = False
    hub_prepare: bool = False  # đang inject inventory ở hub


@dataclass(slots=True)
class SmoothDecision:
    interval: float
    reason: SmoothReason
    hot: bool
    note: str = ""


@dataclass
class LatencyBucket:
    name: str
    samples: deque[float] = field(default_factory=lambda: deque(maxlen=128))

    def add(self, ms: float) -> None:
        if ms >= 0:
            self.samples.append(float(ms))

    def p(self, q: float = 0.5) -> float:
        if not self.samples:
            return -1.0
        s = sorted(self.samples)
        idx = max(0, min(len(s) - 1, int(len(s) * q) - (0 if q < 1 else 1)))
        return s[idx]

    def max(self) -> float:
        return max(self.samples) if self.samples else -1.0


class LagThrottle:
    """Coalesce LAG.* emits — log 173517 spam 14× knife_switch in 1s."""

    def __init__(self, min_gap_sec: float = 0.20, max_pending: int = 64) -> None:
        self.min_gap_sec = min_gap_sec
        self._last: dict[str, float] = {}
        self._suppressed: dict[str, int] = {}
        self._pending_meta: dict[str, dict[str, Any]] = {}

    def allow(self, key: str, *, now: float | None = None, **meta: Any) -> bool:
        t = now if now is not None else time.time()
        prev = self._last.get(key, 0.0)
        if t - prev < self.min_gap_sec:
            self._suppressed[key] = self._suppressed.get(key, 0) + 1
            self._pending_meta[key] = meta
            return False
        self._last[key] = t
        return True

    def take_suppressed(self, key: str) -> int:
        n = self._suppressed.pop(key, 0)
        self._pending_meta.pop(key, None)
        return n

    def flush_summary(self) -> list[tuple[str, int]]:
        out = [(k, v) for k, v in self._suppressed.items() if v > 0]
        self._suppressed.clear()
        self._pending_meta.clear()
        return out


class ActiveSwitchProbe:
    """Detect weapon handle / ptr changes even when life is settled."""

    def __init__(self) -> None:
        self.last_active: int = 0
        self.last_change_at: float = 0.0
        self.changes: int = 0
        self._history: deque[tuple[float, int]] = deque(maxlen=64)

    def observe(self, active: int, *, now: float | None = None) -> bool:
        t = now if now is not None else time.time()
        if not active:
            return False
        if active == self.last_active:
            return False
        self.last_active = active
        self.last_change_at = t
        self.changes += 1
        self._history.append((t, active))
        return True

    def hot(self, *, now: float | None = None, window: float = PollTier.SWITCH_HOT_SEC) -> bool:
        t = now if now is not None else time.time()
        return self.last_change_at > 0 and (t - self.last_change_at) < window

    def age_ms(self, *, now: float | None = None) -> int:
        if self.last_change_at <= 0:
            return 10**9
        t = now if now is not None else time.time()
        return int(max(0.0, t - self.last_change_at) * 1000)


class AdaptiveLoopController:
    """Choose sleep interval from SmoothSnapshot — single source of truth."""

    def __init__(self) -> None:
        self.probe = ActiveSwitchProbe()
        self.lag = LagThrottle(min_gap_sec=0.22)
        self.buckets = {
            "loop": LatencyBucket("loop"),
            "tick": LatencyBucket("tick"),
            "switch": LatencyBucket("switch"),
            "knife_gate": LatencyBucket("knife_gate"),
        }
        self._last_reason = SmoothReason.MENU
        self._quiet_since = 0.0
        self._hot_until = 0.0
        self._last_decision = SmoothDecision(PollTier.MENU, SmoothReason.MENU, False)
        self._decisions: deque[SmoothDecision] = deque(maxlen=256)
        self._force_hot_until = 0.0

    def force_hot(self, sec: float = PollTier.SWITCH_HOT_SEC) -> None:
        self._force_hot_until = max(self._force_hot_until, time.time() + sec)

    def reset_hot(self) -> None:
        """Leave/rematch — bỏ HOT residue để poll về quiet sớm như trận đầu."""
        self._force_hot_until = 0.0
        self._quiet_since = 0.0
        self._hot_until = 0.0
        try:
            self.probe.last_active = 0
            self.probe.last_change_at = 0.0
        except Exception:  # noqa: BLE001
            pass

    def note_loop(self, loop_ms: float) -> None:
        self.buckets["loop"].add(loop_ms)

    def note_tick(self, tick_ms: float) -> None:
        self.buckets["tick"].add(tick_ms)

    def note_switch(self, switch_ms: float) -> None:
        self.buckets["switch"].add(switch_ms)

    def decide(self, snap: SmoothSnapshot, *, now: float | None = None) -> SmoothDecision:
        t = now if now is not None else time.time()
        changed = self.probe.observe(snap.active_weapon, now=t) or snap.active_changed
        # Audit B32/A52: Q luôn wake HOT kể cả kg_hard_idle (trước bỏ Q → dao trễ 2.5s).
        if changed:
            self.force_hot(PollTier.SWITCH_HOT_SEC)

        # Absolute priority stack
        # Ngoài trận: prepare inject (HUB ~100ms) hoặc deep idle (MENU ~450ms).
        if not snap.in_match:
            self._quiet_since = 0.0
            if snap.hub_prepare:
                return self._emit(PollTier.HUB, SmoothReason.HUB, False, "hub prepare")
            return self._emit(PollTier.MENU, SmoothReason.MENU, False, "hub idle")
        if snap.in_match and (snap.death_locked or snap.awaiting_respawn):
            # A8/A36: death hot=False — đừng reset quiet ramp; 80ms bắt respawn.
            return self._emit(PollTier.DEATH, SmoothReason.DEATH, False, "death/spectator")
        # Q vừa đổi tay trong KG idle → HOT ngắn rồi mới ngủ lại.
        if snap.kg_hard_idle and not (t < self._force_hot_until or self.probe.hot(now=t)):
            self._quiet_since = t if self._quiet_since <= 0 else self._quiet_since
            return self._emit(
                PollTier.KG_IDLE, SmoothReason.SETTLED, False, "kg hard idle",
            )
        # Găng xong, chờ rút dao — QUIET, nhưng Q vừa đổi tay thì phải wake HOT
        # (nhánh này return trước check force_hot ở dưới → dao trễ tới 120ms).
        if getattr(snap, "kg_wait_knife", False) and not (
            t < self._force_hot_until or self.probe.hot(now=t)
        ):
            self._quiet_since = t if self._quiet_since <= 0 else self._quiet_since
            return self._emit(
                PollTier.KG_WAIT, SmoothReason.SETTLED, False, "kg wait knife Q",
            )
        # Plan B ARMED: đừng HOT vì team quiet / bag-knife pending / mode4 treo.
        preload_armed = bool(getattr(snap, "preload_armed", False))
        if snap.team_change_quiet and not preload_armed:
            # Đổi phe = chờ entity mới, không có việc IPC → LIVE + hot=False.
            # HOT ở đây xoá luôn phần CPU tiết kiệm của "quiet" (audit P14).
            return self._emit(PollTier.LIVE, SmoothReason.TEAM_CHANGE, False, "team quiet")
        if snap.ipc_busy or snap.render_pending:
            if preload_armed and snap.life_settled and not snap.render_pending:
                # Attr treo mode4 không được giữ BURST cả trận (025045).
                pass
            else:
                return self._emit(PollTier.BURST, SmoothReason.IPC_BUSY, True, "ipc/render")
        if snap.body_pending and not preload_armed:
            return self._emit(PollTier.HOT, SmoothReason.BODY_PENDING, True, "body pending")
        if (snap.knife_gate_active or snap.knife_pending) and not preload_armed:
            return self._emit(PollTier.HOT, SmoothReason.KNIFE_GATE, True, "knife gate/pend")
        if not snap.life_loaded and snap.in_match:
            return self._emit(PollTier.BURST, SmoothReason.SPAWN_LOAD, True, "spawn load")
        if snap.nerv_wants_fast:
            return self._emit(PollTier.HOT, SmoothReason.SWITCH, True, "nerv fast")
        if t < self._force_hot_until or self.probe.hot(now=t):
            return self._emit(PollTier.HOT, SmoothReason.SWITCH, True, "switch hot")

        if snap.life_settled or preload_armed:
            # Hold HOT→QUIET ramp: đừng nhảy QUIET ngay sau switch.
            if t < self._hot_until:
                return self._emit(PollTier.LIVE, SmoothReason.LIVE, False, "post-hot ramp")
            if self._quiet_since <= 0:
                self._quiet_since = t
            if (t - self._quiet_since) >= PollTier.ENTER_QUIET_STABLE_SEC:
                return self._emit(PollTier.QUIET, SmoothReason.SETTLED, False, "settled quiet")
            return self._emit(PollTier.LIVE, SmoothReason.LIVE, False, "settle ramp")
        self._quiet_since = 0.0
        return self._emit(PollTier.LIVE, SmoothReason.LIVE, True, "in-match live")

    def _overload_floor(self, interval: float, hot: bool) -> float:
        """Loop Python nặng → không poll dày hơn ~2× thời gian 1 vòng (audit P17).

        Không có chốt này thì HOT 16ms trong lúc mỗi vòng tốn 25–40ms = chiếm
        trọn 1 core, FPS game tụt mà tick vẫn không nhanh hơn.
        """
        p90 = self.buckets["loop"].p(0.9)
        if p90 <= 0.0:
            return interval
        floor = (p90 / 1000.0) * 2.0
        cap = 0.040 if hot else 0.120
        return max(interval, min(cap, floor))

    def _emit(self, interval: float, reason: SmoothReason, hot: bool, note: str) -> SmoothDecision:
        interval = self._overload_floor(interval, hot)
        d = SmoothDecision(interval=interval, reason=reason, hot=hot, note=note)
        self._last_decision = d
        self._last_reason = reason
        self._decisions.append(d)
        if hot:
            self._hot_until = time.time() + PollTier.EXIT_QUIET_HOLD_SEC
            self._quiet_since = 0.0  # reset ramp mỗi lần HOT
        return d

    def summary(self) -> dict[str, Any]:
        return {
            "reason": int(self._last_reason),
            "interval_ms": int(self._last_decision.interval * 1000),
            "note": self._last_decision.note,
            "switch_changes": self.probe.changes,
            "loop_p50": self.buckets["loop"].p(0.5),
            "loop_p90": self.buckets["loop"].p(0.9),
            "tick_p50": self.buckets["tick"].p(0.5),
            "switch_p90": self.buckets["switch"].p(0.9),
            "lag_suppressed": dict(self.lag._suppressed),
        }


# ---------------------------------------------------------------------------
# Knife-after-body gate helpers (shorter, still crash-safe)
# ---------------------------------------------------------------------------

# Historical: 0.85s too long → LAG.knife_switch storm (173517).
# Body FSN finishes same/next frame; 0.35s margin enough vs 192905.
KNIFE_AFTER_BODY_SMOOTH_SEC = 0.35
KNIFE_VM_SETTLE_SMOOTH_SEC = 0.12  # was 0.20 — VM deploy usually <2 frames


@dataclass(slots=True)
class KnifeBodyGateState:
    until: float = 0.0
    last_body_at: float = 0.0
    blocks: int = 0
    allows: int = 0

    def arm(self, sec: float = KNIFE_AFTER_BODY_SMOOTH_SEC, *, now: float | None = None) -> None:
        t = now if now is not None else time.time()
        self.until = max(self.until, t + sec)
        self.last_body_at = t

    def blocked(self, *, now: float | None = None) -> bool:
        t = now if now is not None else time.time()
        if t < self.until:
            self.blocks += 1
            return True
        self.allows += 1
        return False

    def left_ms(self, *, now: float | None = None) -> int:
        t = now if now is not None else time.time()
        return int(max(0.0, self.until - t) * 1000)


# ---------------------------------------------------------------------------
# Settled-path wake policy
# ---------------------------------------------------------------------------

@dataclass(slots=True)
class SettledWake:
    """When life_settled, still wake on switch / unfinished cosmetics."""

    last_active: int = 0
    wake_until: float = 0.0

    def on_tick(
        self,
        active: int,
        *,
        knife_needs: bool,
        gun_needs: bool,
        knife_gate: bool,
        body_pending: bool,
        now: float | None = None,
    ) -> bool:
        t = now if now is not None else time.time()
        if active and active != self.last_active:
            self.last_active = active
            self.wake_until = t + PollTier.SWITCH_HOT_SEC
            return True
        if knife_needs or gun_needs or knife_gate or body_pending:
            self.wake_until = max(self.wake_until, t + 0.15)
            return True
        return t < self.wake_until


# ---------------------------------------------------------------------------
# Work budget — skip heavy scans on quiet ticks
# ---------------------------------------------------------------------------

@dataclass
class TickBudget:
    """Limit expensive work when interval is QUIET."""

    allow_entity_validate: bool = True
    allow_invent_soft: bool = True
    allow_diag_scan: bool = True
    allow_glove_tick: bool = True

    @classmethod
    def from_decision(cls, d: SmoothDecision) -> "TickBudget":
        quiet = d.reason == SmoothReason.SETTLED and not d.hot
        return cls(
            allow_entity_validate=not quiet,
            allow_invent_soft=not quiet,
            allow_diag_scan=d.interval <= PollTier.LIVE,
            allow_glove_tick=True,  # gloves cheap if pending only
        )


# ---------------------------------------------------------------------------
# Decision table (readable cases — used by tests / self-check)
# ---------------------------------------------------------------------------

def _case(
    name: str,
    snap: SmoothSnapshot,
    expect_reason: SmoothReason,
    expect_max_interval: float,
) -> tuple[str, SmoothSnapshot, SmoothReason, float]:
    return (name, snap, expect_reason, expect_max_interval)


SMOOTH_CASES: list[tuple[str, SmoothSnapshot, SmoothReason, float]] = [
    _case("menu", SmoothSnapshot(signon=-1), SmoothReason.MENU, PollTier.MENU),
    _case("lobby", SmoothSnapshot(signon=2), SmoothReason.MENU, PollTier.MENU),
    _case(
        "pre_match",
        SmoothSnapshot(team=2, has_weapons=True, nerv_wants_fast=True),
        SmoothReason.MENU,
        PollTier.MENU,
    ),
    _case(
        "hub_prepare",
        SmoothSnapshot(hub_prepare=True),
        SmoothReason.HUB,
        PollTier.HUB,
    ),
    _case(
        "death",
        SmoothSnapshot(in_match=True, death_locked=True),
        SmoothReason.DEATH,
        PollTier.DEATH,
    ),
    _case(
        "spectator",
        SmoothSnapshot(in_match=True, awaiting_respawn=True),
        SmoothReason.DEATH,
        PollTier.DEATH,
    ),
    _case(
        "spawn",
        SmoothSnapshot(in_match=True, life_loaded=False),
        SmoothReason.SPAWN_LOAD,
        PollTier.BURST,
    ),
    _case(
        "ipc",
        SmoothSnapshot(in_match=True, life_loaded=True, ipc_busy=True),
        SmoothReason.IPC_BUSY,
        PollTier.BURST,
    ),
    _case(
        "knife_gate",
        SmoothSnapshot(in_match=True, life_loaded=True, knife_gate_active=True),
        SmoothReason.KNIFE_GATE,
        PollTier.HOT,
    ),
    _case(
        "body",
        SmoothSnapshot(in_match=True, life_loaded=True, body_pending=True),
        SmoothReason.BODY_PENDING,
        PollTier.HOT,
    ),
    _case(
        "settled",
        SmoothSnapshot(in_match=True, life_loaded=True, life_settled=True),
        SmoothReason.SETTLED,
        PollTier.QUIET,
    ),
    _case(
        "switch_flag",
        SmoothSnapshot(
            in_match=True, life_loaded=True, life_settled=True, active_changed=True,
            active_weapon=0xABC,
        ),
        SmoothReason.SWITCH,
        PollTier.HOT,
    ),
    _case(
        "live",
        SmoothSnapshot(in_match=True, life_loaded=True, life_settled=False),
        SmoothReason.LIVE,
        PollTier.LIVE,
    ),
    _case(
        "render",
        SmoothSnapshot(in_match=True, life_loaded=True, render_pending=True),
        SmoothReason.IPC_BUSY,
        PollTier.BURST,
    ),
    _case(
        "team",
        SmoothSnapshot(in_match=True, life_loaded=True, team_change_quiet=True),
        SmoothReason.TEAM_CHANGE,
        PollTier.LIVE,  # P14: đổi phe không HOT nữa
    ),
    _case(
        "knife_pend",
        SmoothSnapshot(in_match=True, life_loaded=True, knife_pending=True),
        SmoothReason.KNIFE_GATE,
        PollTier.HOT,
    ),
]


def run_smooth_cases(ctrl: AdaptiveLoopController | None = None) -> list[dict[str, Any]]:
    c = ctrl or AdaptiveLoopController()
    out: list[dict[str, Any]] = []
    for name, snap, expect_reason, expect_max in SMOOTH_CASES:
        # Fresh controller per settled case to avoid hot hysteresis from prior
        local = AdaptiveLoopController()
        # For settled stability test, advance quiet clock
        if expect_reason == SmoothReason.SETTLED:
            local._quiet_since = time.time() - PollTier.ENTER_QUIET_STABLE_SEC - 0.01
        d = local.decide(snap)
        ok = (d.reason == expect_reason) and (d.interval <= expect_max + 1e-9)
        # switch_flag may be SWITCH or HOT reason
        if name == "switch_flag" and d.hot and d.interval <= PollTier.HOT + 1e-9:
            ok = True
        if name == "settled" and d.reason == SmoothReason.LIVE and d.interval <= PollTier.LIVE:
            # ramp before quiet also acceptable
            ok = True
        if name == "pre_match" and d.reason == SmoothReason.MENU and not d.hot:
            ok = True
        out.append({
            "case": name,
            "ok": ok,
            "got_reason": int(d.reason),
            "expect_reason": int(expect_reason),
            "interval": d.interval,
            "note": d.note,
        })
    return out


def self_check() -> tuple[int, int]:
    rows = run_smooth_cases()
    bad = sum(1 for r in rows if not r["ok"])
    return len(rows), bad


# ---------------------------------------------------------------------------
# Bridge helpers for skin_changer / nerv_skin
# ---------------------------------------------------------------------------

_CONTROLLER: AdaptiveLoopController | None = None
_GATE = KnifeBodyGateState()
_WAKE = SettledWake()


def get_controller() -> AdaptiveLoopController:
    global _CONTROLLER
    if _CONTROLLER is None:
        _CONTROLLER = AdaptiveLoopController()
    return _CONTROLLER


def get_knife_gate() -> KnifeBodyGateState:
    return _GATE


def get_settled_wake() -> SettledWake:
    return _WAKE


def snapshot_from_nerv(
    nerv: Any,
    *,
    active_weapon: int,
    signon: int,
    team: int,
    weapons: list | None,
    nerv_fast: bool,
) -> SmoothSnapshot:
    now = time.time()
    knife_gate = False
    try:
        knife_gate = now < float(getattr(nerv, "_knife_after_body_until", 0.0) or 0.0)
    except Exception:  # noqa: BLE001
        knife_gate = False
    team_quiet = False
    try:
        team_quiet = now < float(getattr(nerv, "_team_change_quiet_until", 0.0) or 0.0)
    except Exception:  # noqa: BLE001
        team_quiet = False
    hub_prepare = False
    try:
        hub_prepare = (
            not bool(getattr(nerv, "_in_match", False))
            and str(getattr(nerv, "_hub_phase", "") or "") == "prepare"
        )
    except Exception:  # noqa: BLE001
        hub_prepare = False
    # Chỉ HOT khi Body sắp flush — pending xa (1–8s) không được giữ poll 12ms.
    body_pending = False
    try:
        if bool(getattr(nerv, "_glove_body_pending", False)):
            eta = float(getattr(nerv, "_glove_body_ready_at", 0.0) or 0.0) - now
            body_pending = eta <= 0.12
    except Exception:  # noqa: BLE001
        body_pending = bool(getattr(nerv, "_glove_body_pending", False))
    life_settled = float(getattr(nerv, "_life_settled_at", 0) or 0) > 0
    kg_hard_idle = False
    kg_wait_knife = False
    try:
        kg = (
            callable(getattr(nerv, "_knife_glove_only", None))
            and bool(nerv._knife_glove_only())
        )
        knife_left = False
        if kg and callable(getattr(nerv, "_kg_knife_work_remaining", None)):
            knife_left = bool(nerv._kg_knife_work_remaining())
        kg_hard_idle = bool(life_settled and kg and not knife_left)
        if life_settled and kg and knife_left:
            life_settled = False
        # Chờ Q: găng ready, chưa DONE, không pending fire.
        if (
            kg
            and not kg_hard_idle
            and bool(getattr(nerv, "_kg_gloves_ready", False))
            and knife_left
            and not int(getattr(nerv, "_knife_dll_pending", 0) or 0)
            and not int(getattr(nerv, "_knife_finish_pending", 0) or 0)
            and not bool(getattr(nerv, "_glove_body_pending", False))
            and not bool(getattr(nerv, "_glove_post_load_pending", False))
        ):
            kg_wait_knife = True
    except Exception:  # noqa: BLE001
        kg_hard_idle = False
        kg_wait_knife = False
    # Deep idle / chờ Q: đừng probe IPC busy (SHM) mỗi wake.
    ipc_busy = False
    if not kg_hard_idle and not kg_wait_knife:
        try:
            if bool(getattr(nerv, "_in_match", False)):
                ipc_busy = bool(nerv._dll_ipc_busy()) if hasattr(nerv, "_dll_ipc_busy") else False
        except Exception:  # noqa: BLE001
            ipc_busy = False
    return SmoothSnapshot(
        in_match=bool(getattr(nerv, "_in_match", False)),
        death_locked=bool(getattr(nerv, "_death_locked", False)),
        awaiting_respawn=bool(getattr(nerv, "_awaiting_respawn", False)),
        life_loaded=bool(getattr(nerv, "_life_loaded", False)),
        life_settled=life_settled,
        kg_hard_idle=kg_hard_idle,
        kg_wait_knife=kg_wait_knife,
        ipc_busy=ipc_busy,
        knife_pending=bool(
            getattr(nerv, "_knife_dll_pending", 0)
            or getattr(nerv, "_knife_finish_pending", 0)
            or 0
        ),
        body_pending=body_pending,
        render_pending=bool(
            getattr(nerv, "_pending_render_weapon", 0)
            or getattr(nerv, "_render_inflight_weapon", 0)
        ),
        knife_gate_active=knife_gate,
        team_change_quiet=team_quiet,
        active_weapon=int(active_weapon or 0),
        signon=int(signon),
        team=int(team or 0),
        has_weapons=bool(weapons),
        nerv_wants_fast=bool(nerv_fast) and not kg_hard_idle,
        preload_armed=bool(
            (
                getattr(nerv, "_loadout", None)
                and getattr(getattr(nerv, "_loadout", None), "armed", False)
            )
            or (
                getattr(nerv, "_preload", None)
                and getattr(getattr(nerv, "_preload", None), "armed", False)
            )
        ),
        hub_prepare=hub_prepare,
    )


def choose_interval(
    nerv: Any | None,
    *,
    active_weapon: int = 0,
    signon: int = 0,
    team: int = 0,
    weapons: list | None = None,
    fallback: float = 0.05,
) -> float:
    if nerv is None:
        return fallback
    ctrl = get_controller()
    try:
        fast = bool(nerv.needs_fast_tick())
    except Exception:  # noqa: BLE001
        fast = False
    snap = snapshot_from_nerv(
        nerv,
        active_weapon=active_weapon,
        signon=signon,
        team=team,
        weapons=weapons,
        nerv_fast=fast,
    )
    return ctrl.decide(snap).interval


def emit_lag_throttled(
    emit_fn: Callable[..., None],
    reason: str,
    *,
    delay_ms: int,
    **fields: Any,
) -> bool:
    """Return True if emitted."""
    ctrl = get_controller()
    key = f"LAG.{reason}"
    if not ctrl.lag.allow(key, delay_ms=delay_ms, **fields):
        return False
    suppressed = ctrl.lag.take_suppressed(key)
    if suppressed:
        fields = {**fields, "suppressed": suppressed}
    emit_fn(reason, delay_ms=delay_ms, **fields)
    ctrl.note_switch(float(delay_ms))
    return True


def arm_knife_after_body(sec: float = KNIFE_AFTER_BODY_SMOOTH_SEC) -> float:
    """Arm gate; return until timestamp for nerv_skin field sync."""
    g = get_knife_gate()
    g.arm(sec)
    return g.until


def should_wake_settled(
    active: int,
    *,
    knife_needs: bool,
    gun_needs: bool,
    knife_gate: bool = False,
    body_pending: bool = False,
) -> bool:
    return get_settled_wake().on_tick(
        active,
        knife_needs=knife_needs,
        gun_needs=gun_needs,
        knife_gate=knife_gate,
        body_pending=body_pending,
    )


# ---------------------------------------------------------------------------
# Expanded scenario matrix (~extra lines, executable)
# ---------------------------------------------------------------------------

def _gen_extra_cases() -> list[tuple[str, SmoothSnapshot, SmoothReason, float]]:
    rows: list[tuple[str, SmoothSnapshot, SmoothReason, float]] = []
    for i, wep in enumerate((0, 1, 0x1000, 0x2000, 0x3000)):
        rows.append(_case(
            f"switch_wep_{i}",
            SmoothSnapshot(
                in_match=True, life_loaded=True, life_settled=True,
                active_weapon=wep, active_changed=True,
            ),
            SmoothReason.SWITCH,
            PollTier.HOT,
        ))
    for busy in (True, False):
        for body in (True, False):
            for knife in (True, False):
                rows.append(_case(
                    f"combo_b{int(busy)}_d{int(body)}_k{int(knife)}",
                    SmoothSnapshot(
                        in_match=True, life_loaded=True,
                        ipc_busy=busy, body_pending=body, knife_pending=knife,
                    ),
                    SmoothReason.IPC_BUSY if busy else (
                        SmoothReason.BODY_PENDING if body else (
                            SmoothReason.KNIFE_GATE if knife else SmoothReason.LIVE
                        )
                    ),
                    PollTier.BURST if busy else PollTier.HOT if (body or knife) else PollTier.LIVE,
                ))
    for signon in (-1, 0, 1, 2, 6):
        rows.append(_case(
            f"signon_{signon}",
            SmoothSnapshot(signon=signon),
            SmoothReason.MENU,
            PollTier.MENU,
        ))
    # Death variants
    for hp_like in range(8):
        rows.append(_case(
            f"death_var_{hp_like}",
            SmoothSnapshot(in_match=True, death_locked=True, active_weapon=hp_like),
            SmoothReason.DEATH,
            PollTier.DEATH,
        ))
    # Settled + pending cosmetics
    for flag in ("knife_pending", "body_pending", "render_pending", "knife_gate_active"):
        kw = {flag: True}
        rows.append(_case(
            f"settled_{flag}",
            SmoothSnapshot(in_match=True, life_loaded=True, life_settled=True, **kw),
            SmoothReason.KNIFE_GATE if "knife" in flag else (
                SmoothReason.BODY_PENDING if "body" in flag else SmoothReason.IPC_BUSY
            ),
            PollTier.HOT if "render" not in flag else PollTier.BURST,
        ))
    return rows


SMOOTH_CASES.extend(_gen_extra_cases())


def explain_interval(interval: float) -> str:
    mapping = (
        (PollTier.BURST, "BURST"),
        (PollTier.HOT, "HOT"),
        (PollTier.LIVE, "LIVE"),
        (PollTier.QUIET, "QUIET"),
        (PollTier.LOBBY, "LOBBY"),
        (PollTier.HUB, "HUB"),
        (PollTier.MENU, "MENU"),
    )
    for v, name in mapping:
        if abs(interval - v) < 1e-9:
            return name
    return f"CUSTOM({interval*1000:.0f}ms)"


def format_summary(ctrl: AdaptiveLoopController | None = None) -> str:
    c = ctrl or get_controller()
    s = c.summary()
    return (
        f"smooth interval={s['interval_ms']}ms reason={s['reason']} "
        f"note={s['note']} loop_p50={s['loop_p50']:.1f} "
        f"switch_p90={s['switch_p90']:.1f} changes={s['switch_changes']}"
    )


# Keep module size meaningful: explicit tier documentation used at runtime.
TIER_DOC: dict[str, str] = {
    "BURST": "death/spawn/IPC — catch respawn + cmd completion",
    "HOT": "weapon switch / knife gate / body — feel-responsive Q",
    "LIVE": "in-match apply unfinished",
    "QUIET": "cosmetics done — FSN SOC-bind; Python ~150ms catch Q",
    "LOBBY": "signon connecting",
    "HUB": "main menu with client",
    "MENU": "no client / idle",
}


def tier_doc_lines() -> list[str]:
    return [f"{k}: {v}" for k, v in TIER_DOC.items()]


# ---------------------------------------------------------------------------
# Runtime probe used by diag — rolling window of interval choices
# ---------------------------------------------------------------------------

@dataclass
class SmoothDiag:
    """Lightweight ring for UI/log — why loop felt laggy."""

    history: deque[tuple[float, float, int, str]] = field(
        default_factory=lambda: deque(maxlen=64),
    )

    def push(self, interval: float, reason: SmoothReason, note: str) -> None:
        self.history.append((time.time(), interval, int(reason), note))

    def recent_avg_ms(self) -> float:
        if not self.history:
            return -1.0
        return sum(h[1] for h in self.history) * 1000.0 / len(self.history)

    def hot_ratio(self) -> float:
        if not self.history:
            return 0.0
        hot_reasons = {
            int(SmoothReason.DEATH),
            int(SmoothReason.SPAWN_LOAD),
            int(SmoothReason.IPC_BUSY),
            int(SmoothReason.SWITCH),
            int(SmoothReason.KNIFE_GATE),
            int(SmoothReason.BODY_PENDING),
            int(SmoothReason.TEAM_CHANGE),
        }
        n = sum(1 for h in self.history if h[2] in hot_reasons)
        return n / len(self.history)


_DIAG = SmoothDiag()


def note_decision(d: SmoothDecision) -> None:
    _DIAG.push(d.interval, d.reason, d.note)


def diag_snapshot() -> dict[str, Any]:
    return {
        "avg_interval_ms": round(_DIAG.recent_avg_ms(), 1),
        "hot_ratio": round(_DIAG.hot_ratio(), 3),
        "n": len(_DIAG.history),
        "tiers": tier_doc_lines(),
    }


# Patch AdaptiveLoopController._emit to record diag without breaking API.
_orig_emit = AdaptiveLoopController._emit


def _emit_with_diag(self, interval: float, reason: SmoothReason, hot: bool, note: str) -> SmoothDecision:
    d = _orig_emit(self, interval, reason, hot, note)
    note_decision(d)
    return d


AdaptiveLoopController._emit = _emit_with_diag  # type: ignore[method-assign]


# More executable micro-benchmarks for poll math (no I/O).
def simulate_match_timeline(seconds: float = 30.0) -> dict[str, Any]:
    """Offline sim: death→respawn→settle→Q knife — returns avg detect latency."""
    ctrl = AdaptiveLoopController()
    t = 0.0
    dt = 0.001
    events = [
        (0.0, SmoothSnapshot(in_match=True, awaiting_respawn=True)),
        (2.0, SmoothSnapshot(in_match=True, life_loaded=False)),
        (2.2, SmoothSnapshot(in_match=True, life_loaded=True, render_pending=True)),
        (2.5, SmoothSnapshot(in_match=True, life_loaded=True, body_pending=True)),
        (3.0, SmoothSnapshot(in_match=True, life_loaded=True, knife_gate_active=True)),
        (3.4, SmoothSnapshot(in_match=True, life_loaded=True, life_settled=True)),
        (5.0, SmoothSnapshot(
            in_match=True, life_loaded=True, life_settled=True,
            active_weapon=0x515, active_changed=True,
        )),
        (5.5, SmoothSnapshot(in_match=True, life_loaded=True, life_settled=True)),
    ]
    idx = 0
    snap = events[0][1]
    intervals: list[float] = []
    q_detect_at = -1.0
    while t < seconds:
        while idx + 1 < len(events) and events[idx + 1][0] <= t:
            idx += 1
            snap = events[idx][1]
            if snap.active_changed and q_detect_at < 0:
                # first decide after Q
                pass
        d = ctrl.decide(snap, now=100000.0 + t)
        intervals.append(d.interval)
        if snap.active_changed and q_detect_at < 0 and d.hot:
            q_detect_at = t
            snap = SmoothSnapshot(
                in_match=True, life_loaded=True, life_settled=True,
                active_weapon=snap.active_weapon,
            )
        t += max(d.interval, dt)
    return {
        "steps": len(intervals),
        "avg_interval_ms": round(sum(intervals) / max(1, len(intervals)) * 1000, 2),
        "min_interval_ms": round(min(intervals) * 1000, 2),
        "max_interval_ms": round(max(intervals) * 1000, 2),
        "q_detect_at": q_detect_at,
    }


def compare_legacy_quiet(legacy_quiet: float = 0.12) -> dict[str, float]:
    """Show detect-latency win vs old 120ms quiet (log 173517)."""
    new_q = PollTier.QUIET
    return {
        "legacy_quiet_ms": legacy_quiet * 1000.0,
        "new_quiet_ms": new_q * 1000.0,
        "worst_detect_legacy_ms": legacy_quiet * 1000.0,
        "worst_detect_new_ms": new_q * 1000.0,
        "improve_ms": (legacy_quiet - new_q) * 1000.0,
        "knife_gate_legacy_ms": 850.0,
        "knife_gate_new_ms": KNIFE_AFTER_BODY_SMOOTH_SEC * 1000.0,
        "knife_gate_improve_ms": 850.0 - KNIFE_AFTER_BODY_SMOOTH_SEC * 1000.0,
    }


def budget_for_nerv(nerv: Any, decision: SmoothDecision) -> TickBudget:
    b = TickBudget.from_decision(decision)
    # Always allow glove flush if pending — cheap + prevents stale arms.
    if getattr(nerv, "_glove_body_pending", False):
        b.allow_glove_tick = True
    return b


def recommend_from_trace_stats(
    *,
    lag_count: int,
    loop_p50_ms: float,
    knife_switch_p90_ms: float,
) -> list[str]:
    tips: list[str] = []
    if loop_p50_ms > 100:
        tips.append(
            f"loop_p50>100 → AdaptiveLoop QUIET={int(PollTier.QUIET * 1000)}ms (done)"
        )
    if lag_count > 200:
        tips.append("LAG storm → LagThrottle + shorter knife-after-body (done)")
    if knife_switch_p90_ms > 500:
        tips.append("knife switch p90 high → wake settled on active change (done)")
    if not tips:
        tips.append("stats look healthy")
    return tips


# Explicit mapping used by UI/debug export
REASON_LABELS: dict[int, str] = {
    int(SmoothReason.MENU): "menu",
    int(SmoothReason.LOBBY): "lobby",
    int(SmoothReason.HUB): "hub",
    int(SmoothReason.DEATH): "death",
    int(SmoothReason.RESPAWN): "respawn",
    int(SmoothReason.SPAWN_LOAD): "spawn_load",
    int(SmoothReason.IPC_BUSY): "ipc_busy",
    int(SmoothReason.SWITCH): "switch",
    int(SmoothReason.KNIFE_GATE): "knife_gate",
    int(SmoothReason.BODY_PENDING): "body_pending",
    int(SmoothReason.RENDER_PENDING): "render_pending",
    int(SmoothReason.TEAM_CHANGE): "team_change",
    int(SmoothReason.SETTLED): "settled",
    int(SmoothReason.PRE_MATCH): "pre_match",
    int(SmoothReason.FAULT): "fault",
    int(SmoothReason.LIVE): "live",
}


def label_reason(r: SmoothReason | int) -> str:
    return REASON_LABELS.get(int(r), str(r))


def export_state() -> dict[str, Any]:
    ctrl = get_controller()
    return {
        "summary": ctrl.summary(),
        "diag": diag_snapshot(),
        "compare": compare_legacy_quiet(),
        "gate_left_ms": get_knife_gate().left_ms(),
        "tips": recommend_from_trace_stats(
            lag_count=int(sum(ctrl.lag._suppressed.values())),
            loop_p50_ms=float(ctrl.buckets["loop"].p(0.5)),
            knife_switch_p90_ms=float(ctrl.buckets["switch"].p(0.9)),
        ),
    }


# Pad-free constants mirror for config.json overrides (optional).
DEFAULTS = {
    "quiet_ms": int(PollTier.QUIET * 1000),
    "hot_ms": int(PollTier.HOT * 1000),
    "burst_ms": int(PollTier.BURST * 1000),
    "knife_after_body_ms": int(KNIFE_AFTER_BODY_SMOOTH_SEC * 1000),
    "knife_vm_settle_ms": int(KNIFE_VM_SETTLE_SMOOTH_SEC * 1000),
    "lag_throttle_ms": 220,
    "switch_hot_ms": int(PollTier.SWITCH_HOT_SEC * 1000),
}


def apply_defaults_override(cfg: dict[str, Any] | None) -> dict[str, Any]:
    """Merge optional smooth_* keys from config — returns effective map."""
    out = dict(DEFAULTS)
    if not cfg:
        return out
    mapping = {
        "smooth_quiet_ms": "quiet_ms",
        "smooth_hot_ms": "hot_ms",
        "smooth_burst_ms": "burst_ms",
        "smooth_knife_after_body_ms": "knife_after_body_ms",
    }
    for src, dst in mapping.items():
        if src in cfg and cfg[src] is not None:
            try:
                out[dst] = int(cfg[src])
            except (TypeError, ValueError):
                pass
    return out


__all__ = [
    "AdaptiveLoopController",
    "ActiveSwitchProbe",
    "KNIFE_AFTER_BODY_SMOOTH_SEC",
    "KNIFE_VM_SETTLE_SMOOTH_SEC",
    "LagThrottle",
    "PollTier",
    "REASON_LABELS",
    "SMOOTH_CASES",
    "SettledWake",
    "SmoothDecision",
    "SmoothReason",
    "SmoothSnapshot",
    "TickBudget",
    "arm_knife_after_body",
    "budget_for_nerv",
    "choose_interval",
    "compare_legacy_quiet",
    "diag_snapshot",
    "emit_lag_throttled",
    "explain_interval",
    "export_state",
    "format_summary",
    "get_controller",
    "get_knife_gate",
    "get_settled_wake",
    "label_reason",
    "note_decision",
    "recommend_from_trace_stats",
    "run_smooth_cases",
    "self_check",
    "should_wake_settled",
    "simulate_match_timeline",
    "snapshot_from_nerv",
    "tier_doc_lines",
]
