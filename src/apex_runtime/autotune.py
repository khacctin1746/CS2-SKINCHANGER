"""FPS-aware auto-tune of poll interval and apply preference."""

from __future__ import annotations

import time
from collections import deque
from dataclasses import dataclass, field

from .scoring import scorecard
from .types import ApexDecision, ApexMetrics, ApexSample, ApexSignal, TuneAction


@dataclass
class AutoTuneConfig:
    target_fps: float = 240.0
    min_poll_ms: int = 16
    max_poll_ms: int = 120
    quiet_poll_ms: int = 80
    hot_poll_ms: int = 24
    burst_poll_ms: int = 16  # A5 — không 10ms/100Hz đè FPS
    lag_storm_threshold: int = 6
    low_fps: float = 180.0  # bảo vệ sớm — đừng chờ tụt xuống 80
    high_loop_ms: float = 100.0


@dataclass
class AutoTuner:
    cfg: AutoTuneConfig = field(default_factory=AutoTuneConfig)
    history: deque[ApexSample] = field(default_factory=lambda: deque(maxlen=256))
    _lag_times: deque[float] = field(default_factory=lambda: deque(maxlen=128))
    _last_poll_ms: int = 40

    def note_lag(self, *, now: float | None = None) -> None:
        self._lag_times.append(now if now is not None else time.time())

    def lag_count_1s(self, *, now: float | None = None) -> int:
        t = now if now is not None else time.time()
        while self._lag_times and t - self._lag_times[0] > 1.0:
            self._lag_times.popleft()
        return len(self._lag_times)

    def decide(self, m: ApexMetrics, *, now: float | None = None) -> ApexDecision:
        t = now if now is not None else time.time()
        m.lag_count_1s = self.lag_count_1s(now=t)
        sc = scorecard(m)
        signals = ApexSignal.NONE
        reasons: list[str] = []
        poll = self.cfg.quiet_poll_ms
        action = TuneAction.KEEP
        prefer_memory = False
        skip_body = False

        if m.death_locked:
            signals |= ApexSignal.DEATH
            poll = self.cfg.quiet_poll_ms  # A5 — death không 100Hz
            action = TuneAction.FORCE_QUIET
            reasons.append("death")
        elif m.active_changed or not m.life_settled:
            if m.active_changed:
                signals |= ApexSignal.SWITCH
            poll = self.cfg.hot_poll_ms
            action = TuneAction.FORCE_HOT
            reasons.append("switch_or_live")
        elif m.ipc_busy:
            signals |= ApexSignal.IPC_BUSY
            poll = self.cfg.burst_poll_ms
            action = TuneAction.FORCE_HOT
            reasons.append("ipc")
        elif m.body_pending:
            signals |= ApexSignal.BODY_HOT
            poll = self.cfg.hot_poll_ms
            action = TuneAction.FORCE_HOT
            reasons.append("body")
        elif m.knife_gate_ms > 0:
            signals |= ApexSignal.KNIFE_GATE
            poll = self.cfg.hot_poll_ms
            action = TuneAction.FORCE_HOT
            reasons.append("knife_gate")
        elif m.life_settled:
            signals |= ApexSignal.SETTLED
            poll = self.cfg.quiet_poll_ms
            action = TuneAction.FORCE_QUIET
            reasons.append("settled")

        # FPS/frame protect removed — skin apply must not throttle on fps telemetry.
        # (was: slow poll + skip_body when fps < 180 / frame_ms >= 8.5)

        if m.loop_ms > self.cfg.high_loop_ms:
            # A47 — overload → chậm poll, không SPEED_UP (feedback dương).
            signals |= ApexSignal.HIGH_LOOP
            poll = max(poll, self.cfg.quiet_poll_ms)
            action = TuneAction.FORCE_QUIET
            reasons.append("loop_high_quiet")

        if m.lag_count_1s >= self.cfg.lag_storm_threshold:
            signals |= ApexSignal.LAG_STORM
            prefer_memory = True
            reasons.append("lag_storm_memory")

        if m.paint_mismatch:
            signals |= ApexSignal.PAINT_MISS
            prefer_memory = True
            poll = min(poll, self.cfg.hot_poll_ms)
            reasons.append("paint_miss")

        if not m.hud_ok:
            signals |= ApexSignal.HUD_MISS
            prefer_memory = True
            reasons.append("hud_miss_memory")

        poll = max(self.cfg.min_poll_ms, min(self.cfg.max_poll_ms, int(poll)))
        self._last_poll_ms = poll
        d = ApexDecision(
            action=action,
            poll_ms=poll,
            signals=signals,
            reasons=reasons,
            prefer_memory=prefer_memory,
            skip_body=skip_body,
            score=sc.overall,
        )
        self.history.append(ApexSample(t=t, metrics=m, decision=d))
        return d

    def summary(self) -> dict:
        if not self.history:
            return {"n": 0, "poll_ms": self._last_poll_ms}
        scores = [s.decision.score for s in self.history if s.decision]
        return {
            "n": len(self.history),
            "poll_ms": self._last_poll_ms,
            "score_avg": round(sum(scores) / max(1, len(scores)), 2),
            "score_last": scores[-1] if scores else 0,
        }


TUNER = AutoTuner()
