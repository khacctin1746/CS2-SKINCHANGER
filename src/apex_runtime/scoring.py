"""Score smoothness / stability / latency — single number for auto-tune."""

from __future__ import annotations

from .types import ApexMetrics, ApexScorecard


def _clamp(x: float, lo: float = 0.0, hi: float = 100.0) -> float:
    return lo if x < lo else hi if x > hi else x


def score_fps(fps: float) -> float:
    if fps < 0:
        return 50.0
    if fps >= 240:
        return 100.0
    if fps >= 144:
        return 92.0
    if fps >= 100:
        return 80.0
    if fps >= 60:
        return 55.0
    if fps >= 30:
        return 25.0
    return 5.0


def score_loop(loop_ms: float) -> float:
    if loop_ms < 0:
        return 50.0
    if loop_ms <= 12:
        return 100.0
    if loop_ms <= 25:
        return 92.0
    if loop_ms <= 40:
        return 80.0
    if loop_ms <= 80:
        return 55.0
    if loop_ms <= 120:
        return 30.0
    return 10.0


def score_switch(switch_ms: float) -> float:
    if switch_ms < 0:
        return 70.0
    if switch_ms <= 16:
        return 100.0
    if switch_ms <= 40:
        return 90.0
    if switch_ms <= 100:
        return 70.0
    if switch_ms <= 300:
        return 40.0
    if switch_ms <= 800:
        return 15.0
    return 5.0


def score_lag_storm(lag_1s: int) -> float:
    if lag_1s <= 0:
        return 100.0
    if lag_1s <= 2:
        return 80.0
    if lag_1s <= 5:
        return 50.0
    if lag_1s <= 15:
        return 20.0
    return 5.0


def scorecard(m: ApexMetrics) -> ApexScorecard:
    fps_h = score_fps(m.fps)
    smooth = score_loop(m.loop_ms) * 0.55 + score_switch(m.switch_ms) * 0.45
    latency = score_switch(m.switch_ms) * 0.7 + score_loop(m.loop_ms) * 0.3
    stability = score_lag_storm(m.lag_count_1s)
    if m.death_locked:
        stability = min(stability, 60.0)
    if m.paint_mismatch:
        smooth = min(smooth, 40.0)
        latency = min(latency, 40.0)
    overall = fps_h * 0.25 + smooth * 0.35 + latency * 0.25 + stability * 0.15
    notes: list[str] = []
    if fps_h < 50:
        notes.append("fps_low")
    if m.loop_ms > 80:
        notes.append("loop_high")
    if m.switch_ms > 200:
        notes.append("switch_slow")
    if m.lag_count_1s > 5:
        notes.append("lag_storm")
    if m.paint_mismatch:
        notes.append("paint_miss")
    return ApexScorecard(
        smoothness=_clamp(smooth),
        stability=_clamp(stability),
        latency=_clamp(latency),
        fps_health=_clamp(fps_h),
        overall=_clamp(overall),
        notes=notes,
    )
