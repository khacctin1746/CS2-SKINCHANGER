"""Bridge apex_runtime → smooth_perf / nerv_skin / skin_changer."""

from __future__ import annotations

import time
from typing import Any

from .autotune import TUNER, AutoTuner
from .scoring import scorecard
from .types import ApexMetrics
from .verifier import verify_paint


def _nerv_ipc_busy(nerv: Any) -> bool:
    if nerv is None:
        return False
    try:
        fn = getattr(nerv, "_dll_ipc_busy", None)
        if callable(fn):
            return bool(fn())
    except Exception:  # noqa: BLE001
        return False
    return False


def metrics_from_runtime(
    *,
    fps: float = -1.0,
    frame_ms: float = -1.0,
    loop_ms: float = -1.0,
    tick_ms: float = -1.0,
    switch_ms: float = -1.0,
    nerv: Any = None,
    active_changed: bool = False,
    hud_ok: bool = True,
    paint_mismatch: bool = False,
) -> ApexMetrics:
    knife_gate_ms = 0
    if nerv is not None:
        try:
            left = float(getattr(nerv, "_knife_after_body_until", 0.0) or 0.0) - time.time()
            knife_gate_ms = int(max(0.0, left) * 1000)
        except Exception:  # noqa: BLE001
            knife_gate_ms = 0
    body_pending = False
    if nerv is not None:
        try:
            if bool(getattr(nerv, "_glove_body_pending", False)):
                eta = float(getattr(nerv, "_glove_body_ready_at", 0.0) or 0.0) - time.time()
                body_pending = eta <= 0.12
        except Exception:  # noqa: BLE001
            body_pending = bool(getattr(nerv, "_glove_body_pending", False))
    return ApexMetrics(
        fps=fps,
        frame_ms=frame_ms,
        loop_ms=loop_ms,
        tick_ms=tick_ms,
        switch_ms=switch_ms,
        knife_gate_ms=knife_gate_ms,
        ipc_busy=_nerv_ipc_busy(nerv),
        body_pending=body_pending,
        life_settled=float(getattr(nerv, "_life_settled_at", 0) or 0) > 0 if nerv else False,
        death_locked=bool(getattr(nerv, "_death_locked", False)) if nerv else False,
        active_changed=active_changed,
        paint_mismatch=paint_mismatch,
        hud_ok=hud_ok,
    )


def tune_poll_ms(
    *,
    fps: float = -1.0,
    loop_ms: float = -1.0,
    nerv: Any = None,
    active_changed: bool = False,
    tuner: AutoTuner | None = None,
) -> int:
    t = tuner or TUNER
    m = metrics_from_runtime(
        fps=fps, loop_ms=loop_ms, nerv=nerv, active_changed=active_changed,
    )
    return t.decide(m).poll_ms


def maybe_reclaim_paint(
    nerv: Any,
    weapon: int,
    want: int,
    read_paint,
    reclaim_fn,
) -> bool:
    """If paint drifted, reclaim via memory path immediately."""
    r = verify_paint(read_paint, weapon, want)
    if r.ok:
        return False
    try:
        reclaim_fn(weapon)
        TUNER.note_lag()
        return True
    except Exception:  # noqa: BLE001
        return False


def health_summary(nerv: Any = None, **kwargs) -> dict:
    m = metrics_from_runtime(nerv=nerv, **kwargs)
    d = TUNER.decide(m)
    sc = scorecard(m)
    return {
        "score": sc.overall,
        "smoothness": sc.smoothness,
        "fps_health": sc.fps_health,
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "reasons": d.reasons,
        "notes": sc.notes,
        "tuner": TUNER.summary(),
    }
