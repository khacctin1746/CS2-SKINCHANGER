"""Auto-generated apex case matrix — executable auto-tune scenarios."""

from __future__ import annotations

from .autotune import AutoTuner
from .scoring import scorecard
from .types import ApexMetrics, TuneAction

CASES: list[tuple[str, callable]] = []


def _reg(name: str, fn):
    CASES.append((name, fn))
    return fn


def _AX_00000_settled_fneg1_l8_s0_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=0.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00000_settled_fneg1_l8_s0_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00000_settled_fneg1_l8_s0_g0", _AX_00000_settled_fneg1_l8_s0_g0)

def _AX_00001_settled_fneg1_l8_s0_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=0.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00001_settled_fneg1_l8_s0_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00001_settled_fneg1_l8_s0_g1", _AX_00001_settled_fneg1_l8_s0_g1)

def _AX_00002_settled_fneg1_l8_s0_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=0.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00002_settled_fneg1_l8_s0_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00002_settled_fneg1_l8_s0_g3", _AX_00002_settled_fneg1_l8_s0_g3)

def _AX_00003_settled_fneg1_l8_s0_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=0.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00003_settled_fneg1_l8_s0_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00003_settled_fneg1_l8_s0_g6", _AX_00003_settled_fneg1_l8_s0_g6)

def _AX_00004_settled_fneg1_l8_s0_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=0.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00004_settled_fneg1_l8_s0_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00004_settled_fneg1_l8_s0_g12", _AX_00004_settled_fneg1_l8_s0_g12)

def _AX_00005_settled_fneg1_l8_s0_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=0.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00005_settled_fneg1_l8_s0_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00005_settled_fneg1_l8_s0_g40", _AX_00005_settled_fneg1_l8_s0_g40)

def _AX_00006_settled_fneg1_l8_s16_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=16.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00006_settled_fneg1_l8_s16_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00006_settled_fneg1_l8_s16_g0", _AX_00006_settled_fneg1_l8_s16_g0)

def _AX_00007_settled_fneg1_l8_s16_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=16.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00007_settled_fneg1_l8_s16_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00007_settled_fneg1_l8_s16_g1", _AX_00007_settled_fneg1_l8_s16_g1)

def _AX_00008_settled_fneg1_l8_s16_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=16.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00008_settled_fneg1_l8_s16_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00008_settled_fneg1_l8_s16_g3", _AX_00008_settled_fneg1_l8_s16_g3)

def _AX_00009_settled_fneg1_l8_s16_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=16.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00009_settled_fneg1_l8_s16_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00009_settled_fneg1_l8_s16_g6", _AX_00009_settled_fneg1_l8_s16_g6)

def _AX_00010_settled_fneg1_l8_s16_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=16.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00010_settled_fneg1_l8_s16_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00010_settled_fneg1_l8_s16_g12", _AX_00010_settled_fneg1_l8_s16_g12)

def _AX_00011_settled_fneg1_l8_s16_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=16.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00011_settled_fneg1_l8_s16_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00011_settled_fneg1_l8_s16_g40", _AX_00011_settled_fneg1_l8_s16_g40)

def _AX_00012_settled_fneg1_l8_s40_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=40.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00012_settled_fneg1_l8_s40_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00012_settled_fneg1_l8_s40_g0", _AX_00012_settled_fneg1_l8_s40_g0)

def _AX_00013_settled_fneg1_l8_s40_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=40.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00013_settled_fneg1_l8_s40_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00013_settled_fneg1_l8_s40_g1", _AX_00013_settled_fneg1_l8_s40_g1)

def _AX_00014_settled_fneg1_l8_s40_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=40.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00014_settled_fneg1_l8_s40_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00014_settled_fneg1_l8_s40_g3", _AX_00014_settled_fneg1_l8_s40_g3)

def _AX_00015_settled_fneg1_l8_s40_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=40.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00015_settled_fneg1_l8_s40_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00015_settled_fneg1_l8_s40_g6", _AX_00015_settled_fneg1_l8_s40_g6)

def _AX_00016_settled_fneg1_l8_s40_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=40.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00016_settled_fneg1_l8_s40_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00016_settled_fneg1_l8_s40_g12", _AX_00016_settled_fneg1_l8_s40_g12)

def _AX_00017_settled_fneg1_l8_s40_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=40.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00017_settled_fneg1_l8_s40_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00017_settled_fneg1_l8_s40_g40", _AX_00017_settled_fneg1_l8_s40_g40)

def _AX_00018_settled_fneg1_l8_s100_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=100.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00018_settled_fneg1_l8_s100_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00018_settled_fneg1_l8_s100_g0", _AX_00018_settled_fneg1_l8_s100_g0)

def _AX_00019_settled_fneg1_l8_s100_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=100.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00019_settled_fneg1_l8_s100_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00019_settled_fneg1_l8_s100_g1", _AX_00019_settled_fneg1_l8_s100_g1)

def _AX_00020_settled_fneg1_l8_s100_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=100.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00020_settled_fneg1_l8_s100_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00020_settled_fneg1_l8_s100_g3", _AX_00020_settled_fneg1_l8_s100_g3)

def _AX_00021_settled_fneg1_l8_s100_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=100.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00021_settled_fneg1_l8_s100_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00021_settled_fneg1_l8_s100_g6", _AX_00021_settled_fneg1_l8_s100_g6)

def _AX_00022_settled_fneg1_l8_s100_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=100.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00022_settled_fneg1_l8_s100_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00022_settled_fneg1_l8_s100_g12", _AX_00022_settled_fneg1_l8_s100_g12)

def _AX_00023_settled_fneg1_l8_s100_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=100.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00023_settled_fneg1_l8_s100_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00023_settled_fneg1_l8_s100_g40", _AX_00023_settled_fneg1_l8_s100_g40)

def _AX_00024_settled_fneg1_l8_s300_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=300.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00024_settled_fneg1_l8_s300_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00024_settled_fneg1_l8_s300_g0", _AX_00024_settled_fneg1_l8_s300_g0)

def _AX_00025_settled_fneg1_l8_s300_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=300.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00025_settled_fneg1_l8_s300_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00025_settled_fneg1_l8_s300_g1", _AX_00025_settled_fneg1_l8_s300_g1)

def _AX_00026_settled_fneg1_l8_s300_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=300.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00026_settled_fneg1_l8_s300_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00026_settled_fneg1_l8_s300_g3", _AX_00026_settled_fneg1_l8_s300_g3)

def _AX_00027_settled_fneg1_l8_s300_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=300.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00027_settled_fneg1_l8_s300_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00027_settled_fneg1_l8_s300_g6", _AX_00027_settled_fneg1_l8_s300_g6)

def _AX_00028_settled_fneg1_l8_s300_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=300.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00028_settled_fneg1_l8_s300_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00028_settled_fneg1_l8_s300_g12", _AX_00028_settled_fneg1_l8_s300_g12)

def _AX_00029_settled_fneg1_l8_s300_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=300.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00029_settled_fneg1_l8_s300_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00029_settled_fneg1_l8_s300_g40", _AX_00029_settled_fneg1_l8_s300_g40)

def _AX_00030_settled_fneg1_l8_s800_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=800.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00030_settled_fneg1_l8_s800_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00030_settled_fneg1_l8_s800_g0", _AX_00030_settled_fneg1_l8_s800_g0)

def _AX_00031_settled_fneg1_l8_s800_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=800.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00031_settled_fneg1_l8_s800_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00031_settled_fneg1_l8_s800_g1", _AX_00031_settled_fneg1_l8_s800_g1)

def _AX_00032_settled_fneg1_l8_s800_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=800.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00032_settled_fneg1_l8_s800_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00032_settled_fneg1_l8_s800_g3", _AX_00032_settled_fneg1_l8_s800_g3)

def _AX_00033_settled_fneg1_l8_s800_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=800.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00033_settled_fneg1_l8_s800_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00033_settled_fneg1_l8_s800_g6", _AX_00033_settled_fneg1_l8_s800_g6)

def _AX_00034_settled_fneg1_l8_s800_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=800.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00034_settled_fneg1_l8_s800_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00034_settled_fneg1_l8_s800_g12", _AX_00034_settled_fneg1_l8_s800_g12)

def _AX_00035_settled_fneg1_l8_s800_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=800.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00035_settled_fneg1_l8_s800_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00035_settled_fneg1_l8_s800_g40", _AX_00035_settled_fneg1_l8_s800_g40)

def _AX_00036_settled_fneg1_l8_s2000_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=2000.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00036_settled_fneg1_l8_s2000_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00036_settled_fneg1_l8_s2000_g0", _AX_00036_settled_fneg1_l8_s2000_g0)

def _AX_00037_settled_fneg1_l8_s2000_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=2000.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00037_settled_fneg1_l8_s2000_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00037_settled_fneg1_l8_s2000_g1", _AX_00037_settled_fneg1_l8_s2000_g1)

def _AX_00038_settled_fneg1_l8_s2000_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=2000.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00038_settled_fneg1_l8_s2000_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00038_settled_fneg1_l8_s2000_g3", _AX_00038_settled_fneg1_l8_s2000_g3)

def _AX_00039_settled_fneg1_l8_s2000_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=2000.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00039_settled_fneg1_l8_s2000_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00039_settled_fneg1_l8_s2000_g6", _AX_00039_settled_fneg1_l8_s2000_g6)

def _AX_00040_settled_fneg1_l8_s2000_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=2000.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00040_settled_fneg1_l8_s2000_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00040_settled_fneg1_l8_s2000_g12", _AX_00040_settled_fneg1_l8_s2000_g12)

def _AX_00041_settled_fneg1_l8_s2000_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=8.0,
        switch_ms=2000.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00041_settled_fneg1_l8_s2000_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00041_settled_fneg1_l8_s2000_g40", _AX_00041_settled_fneg1_l8_s2000_g40)

def _AX_00042_settled_fneg1_l12_s0_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=0.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00042_settled_fneg1_l12_s0_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00042_settled_fneg1_l12_s0_g0", _AX_00042_settled_fneg1_l12_s0_g0)

def _AX_00043_settled_fneg1_l12_s0_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=0.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00043_settled_fneg1_l12_s0_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00043_settled_fneg1_l12_s0_g1", _AX_00043_settled_fneg1_l12_s0_g1)

def _AX_00044_settled_fneg1_l12_s0_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=0.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00044_settled_fneg1_l12_s0_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00044_settled_fneg1_l12_s0_g3", _AX_00044_settled_fneg1_l12_s0_g3)

def _AX_00045_settled_fneg1_l12_s0_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=0.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00045_settled_fneg1_l12_s0_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00045_settled_fneg1_l12_s0_g6", _AX_00045_settled_fneg1_l12_s0_g6)

def _AX_00046_settled_fneg1_l12_s0_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=0.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00046_settled_fneg1_l12_s0_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00046_settled_fneg1_l12_s0_g12", _AX_00046_settled_fneg1_l12_s0_g12)

def _AX_00047_settled_fneg1_l12_s0_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=0.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00047_settled_fneg1_l12_s0_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00047_settled_fneg1_l12_s0_g40", _AX_00047_settled_fneg1_l12_s0_g40)

def _AX_00048_settled_fneg1_l12_s16_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=16.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00048_settled_fneg1_l12_s16_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00048_settled_fneg1_l12_s16_g0", _AX_00048_settled_fneg1_l12_s16_g0)

def _AX_00049_settled_fneg1_l12_s16_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=16.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00049_settled_fneg1_l12_s16_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00049_settled_fneg1_l12_s16_g1", _AX_00049_settled_fneg1_l12_s16_g1)

def _AX_00050_settled_fneg1_l12_s16_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=16.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00050_settled_fneg1_l12_s16_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00050_settled_fneg1_l12_s16_g3", _AX_00050_settled_fneg1_l12_s16_g3)

def _AX_00051_settled_fneg1_l12_s16_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=16.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00051_settled_fneg1_l12_s16_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00051_settled_fneg1_l12_s16_g6", _AX_00051_settled_fneg1_l12_s16_g6)

def _AX_00052_settled_fneg1_l12_s16_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=16.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00052_settled_fneg1_l12_s16_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00052_settled_fneg1_l12_s16_g12", _AX_00052_settled_fneg1_l12_s16_g12)

def _AX_00053_settled_fneg1_l12_s16_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=16.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00053_settled_fneg1_l12_s16_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00053_settled_fneg1_l12_s16_g40", _AX_00053_settled_fneg1_l12_s16_g40)

def _AX_00054_settled_fneg1_l12_s40_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=40.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00054_settled_fneg1_l12_s40_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00054_settled_fneg1_l12_s40_g0", _AX_00054_settled_fneg1_l12_s40_g0)

def _AX_00055_settled_fneg1_l12_s40_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=40.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00055_settled_fneg1_l12_s40_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00055_settled_fneg1_l12_s40_g1", _AX_00055_settled_fneg1_l12_s40_g1)

def _AX_00056_settled_fneg1_l12_s40_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=40.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00056_settled_fneg1_l12_s40_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00056_settled_fneg1_l12_s40_g3", _AX_00056_settled_fneg1_l12_s40_g3)

def _AX_00057_settled_fneg1_l12_s40_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=40.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00057_settled_fneg1_l12_s40_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00057_settled_fneg1_l12_s40_g6", _AX_00057_settled_fneg1_l12_s40_g6)

def _AX_00058_settled_fneg1_l12_s40_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=40.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00058_settled_fneg1_l12_s40_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00058_settled_fneg1_l12_s40_g12", _AX_00058_settled_fneg1_l12_s40_g12)

def _AX_00059_settled_fneg1_l12_s40_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=40.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00059_settled_fneg1_l12_s40_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00059_settled_fneg1_l12_s40_g40", _AX_00059_settled_fneg1_l12_s40_g40)

def _AX_00060_settled_fneg1_l12_s100_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=100.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00060_settled_fneg1_l12_s100_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00060_settled_fneg1_l12_s100_g0", _AX_00060_settled_fneg1_l12_s100_g0)

def _AX_00061_settled_fneg1_l12_s100_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=100.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00061_settled_fneg1_l12_s100_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00061_settled_fneg1_l12_s100_g1", _AX_00061_settled_fneg1_l12_s100_g1)

def _AX_00062_settled_fneg1_l12_s100_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=100.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00062_settled_fneg1_l12_s100_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00062_settled_fneg1_l12_s100_g3", _AX_00062_settled_fneg1_l12_s100_g3)

def _AX_00063_settled_fneg1_l12_s100_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=100.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00063_settled_fneg1_l12_s100_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00063_settled_fneg1_l12_s100_g6", _AX_00063_settled_fneg1_l12_s100_g6)

def _AX_00064_settled_fneg1_l12_s100_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=100.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00064_settled_fneg1_l12_s100_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00064_settled_fneg1_l12_s100_g12", _AX_00064_settled_fneg1_l12_s100_g12)

def _AX_00065_settled_fneg1_l12_s100_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=100.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00065_settled_fneg1_l12_s100_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00065_settled_fneg1_l12_s100_g40", _AX_00065_settled_fneg1_l12_s100_g40)

def _AX_00066_settled_fneg1_l12_s300_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=300.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00066_settled_fneg1_l12_s300_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00066_settled_fneg1_l12_s300_g0", _AX_00066_settled_fneg1_l12_s300_g0)

def _AX_00067_settled_fneg1_l12_s300_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=300.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00067_settled_fneg1_l12_s300_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00067_settled_fneg1_l12_s300_g1", _AX_00067_settled_fneg1_l12_s300_g1)

def _AX_00068_settled_fneg1_l12_s300_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=300.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00068_settled_fneg1_l12_s300_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00068_settled_fneg1_l12_s300_g3", _AX_00068_settled_fneg1_l12_s300_g3)

def _AX_00069_settled_fneg1_l12_s300_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=300.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00069_settled_fneg1_l12_s300_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00069_settled_fneg1_l12_s300_g6", _AX_00069_settled_fneg1_l12_s300_g6)

def _AX_00070_settled_fneg1_l12_s300_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=300.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00070_settled_fneg1_l12_s300_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00070_settled_fneg1_l12_s300_g12", _AX_00070_settled_fneg1_l12_s300_g12)

def _AX_00071_settled_fneg1_l12_s300_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=300.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00071_settled_fneg1_l12_s300_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00071_settled_fneg1_l12_s300_g40", _AX_00071_settled_fneg1_l12_s300_g40)

def _AX_00072_settled_fneg1_l12_s800_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=800.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00072_settled_fneg1_l12_s800_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00072_settled_fneg1_l12_s800_g0", _AX_00072_settled_fneg1_l12_s800_g0)

def _AX_00073_settled_fneg1_l12_s800_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=800.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00073_settled_fneg1_l12_s800_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00073_settled_fneg1_l12_s800_g1", _AX_00073_settled_fneg1_l12_s800_g1)

def _AX_00074_settled_fneg1_l12_s800_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=800.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00074_settled_fneg1_l12_s800_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00074_settled_fneg1_l12_s800_g3", _AX_00074_settled_fneg1_l12_s800_g3)

def _AX_00075_settled_fneg1_l12_s800_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=800.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00075_settled_fneg1_l12_s800_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00075_settled_fneg1_l12_s800_g6", _AX_00075_settled_fneg1_l12_s800_g6)

def _AX_00076_settled_fneg1_l12_s800_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=800.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00076_settled_fneg1_l12_s800_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00076_settled_fneg1_l12_s800_g12", _AX_00076_settled_fneg1_l12_s800_g12)

def _AX_00077_settled_fneg1_l12_s800_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=800.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00077_settled_fneg1_l12_s800_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00077_settled_fneg1_l12_s800_g40", _AX_00077_settled_fneg1_l12_s800_g40)

def _AX_00078_settled_fneg1_l12_s2000_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=2000.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00078_settled_fneg1_l12_s2000_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00078_settled_fneg1_l12_s2000_g0", _AX_00078_settled_fneg1_l12_s2000_g0)

def _AX_00079_settled_fneg1_l12_s2000_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=2000.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00079_settled_fneg1_l12_s2000_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00079_settled_fneg1_l12_s2000_g1", _AX_00079_settled_fneg1_l12_s2000_g1)

def _AX_00080_settled_fneg1_l12_s2000_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=2000.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00080_settled_fneg1_l12_s2000_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00080_settled_fneg1_l12_s2000_g3", _AX_00080_settled_fneg1_l12_s2000_g3)

def _AX_00081_settled_fneg1_l12_s2000_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=2000.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00081_settled_fneg1_l12_s2000_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00081_settled_fneg1_l12_s2000_g6", _AX_00081_settled_fneg1_l12_s2000_g6)

def _AX_00082_settled_fneg1_l12_s2000_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=2000.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00082_settled_fneg1_l12_s2000_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00082_settled_fneg1_l12_s2000_g12", _AX_00082_settled_fneg1_l12_s2000_g12)

def _AX_00083_settled_fneg1_l12_s2000_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=12.0,
        switch_ms=2000.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00083_settled_fneg1_l12_s2000_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00083_settled_fneg1_l12_s2000_g40", _AX_00083_settled_fneg1_l12_s2000_g40)

def _AX_00084_settled_fneg1_l25_s0_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=0.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00084_settled_fneg1_l25_s0_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00084_settled_fneg1_l25_s0_g0", _AX_00084_settled_fneg1_l25_s0_g0)

def _AX_00085_settled_fneg1_l25_s0_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=0.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00085_settled_fneg1_l25_s0_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00085_settled_fneg1_l25_s0_g1", _AX_00085_settled_fneg1_l25_s0_g1)

def _AX_00086_settled_fneg1_l25_s0_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=0.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00086_settled_fneg1_l25_s0_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00086_settled_fneg1_l25_s0_g3", _AX_00086_settled_fneg1_l25_s0_g3)

def _AX_00087_settled_fneg1_l25_s0_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=0.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00087_settled_fneg1_l25_s0_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00087_settled_fneg1_l25_s0_g6", _AX_00087_settled_fneg1_l25_s0_g6)

def _AX_00088_settled_fneg1_l25_s0_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=0.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00088_settled_fneg1_l25_s0_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00088_settled_fneg1_l25_s0_g12", _AX_00088_settled_fneg1_l25_s0_g12)

def _AX_00089_settled_fneg1_l25_s0_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=0.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00089_settled_fneg1_l25_s0_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00089_settled_fneg1_l25_s0_g40", _AX_00089_settled_fneg1_l25_s0_g40)

def _AX_00090_settled_fneg1_l25_s16_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=16.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00090_settled_fneg1_l25_s16_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00090_settled_fneg1_l25_s16_g0", _AX_00090_settled_fneg1_l25_s16_g0)

def _AX_00091_settled_fneg1_l25_s16_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=16.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00091_settled_fneg1_l25_s16_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00091_settled_fneg1_l25_s16_g1", _AX_00091_settled_fneg1_l25_s16_g1)

def _AX_00092_settled_fneg1_l25_s16_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=16.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00092_settled_fneg1_l25_s16_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00092_settled_fneg1_l25_s16_g3", _AX_00092_settled_fneg1_l25_s16_g3)

def _AX_00093_settled_fneg1_l25_s16_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=16.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00093_settled_fneg1_l25_s16_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00093_settled_fneg1_l25_s16_g6", _AX_00093_settled_fneg1_l25_s16_g6)

def _AX_00094_settled_fneg1_l25_s16_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=16.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00094_settled_fneg1_l25_s16_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00094_settled_fneg1_l25_s16_g12", _AX_00094_settled_fneg1_l25_s16_g12)

def _AX_00095_settled_fneg1_l25_s16_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=16.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00095_settled_fneg1_l25_s16_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00095_settled_fneg1_l25_s16_g40", _AX_00095_settled_fneg1_l25_s16_g40)

def _AX_00096_settled_fneg1_l25_s40_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=40.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00096_settled_fneg1_l25_s40_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00096_settled_fneg1_l25_s40_g0", _AX_00096_settled_fneg1_l25_s40_g0)

def _AX_00097_settled_fneg1_l25_s40_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=40.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00097_settled_fneg1_l25_s40_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00097_settled_fneg1_l25_s40_g1", _AX_00097_settled_fneg1_l25_s40_g1)

def _AX_00098_settled_fneg1_l25_s40_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=40.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00098_settled_fneg1_l25_s40_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00098_settled_fneg1_l25_s40_g3", _AX_00098_settled_fneg1_l25_s40_g3)

def _AX_00099_settled_fneg1_l25_s40_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=40.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00099_settled_fneg1_l25_s40_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00099_settled_fneg1_l25_s40_g6", _AX_00099_settled_fneg1_l25_s40_g6)

def _AX_00100_settled_fneg1_l25_s40_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=40.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00100_settled_fneg1_l25_s40_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00100_settled_fneg1_l25_s40_g12", _AX_00100_settled_fneg1_l25_s40_g12)

def _AX_00101_settled_fneg1_l25_s40_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=40.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00101_settled_fneg1_l25_s40_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00101_settled_fneg1_l25_s40_g40", _AX_00101_settled_fneg1_l25_s40_g40)

def _AX_00102_settled_fneg1_l25_s100_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=100.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00102_settled_fneg1_l25_s100_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00102_settled_fneg1_l25_s100_g0", _AX_00102_settled_fneg1_l25_s100_g0)

def _AX_00103_settled_fneg1_l25_s100_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=100.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00103_settled_fneg1_l25_s100_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00103_settled_fneg1_l25_s100_g1", _AX_00103_settled_fneg1_l25_s100_g1)

def _AX_00104_settled_fneg1_l25_s100_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=100.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00104_settled_fneg1_l25_s100_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00104_settled_fneg1_l25_s100_g3", _AX_00104_settled_fneg1_l25_s100_g3)

def _AX_00105_settled_fneg1_l25_s100_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=100.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00105_settled_fneg1_l25_s100_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00105_settled_fneg1_l25_s100_g6", _AX_00105_settled_fneg1_l25_s100_g6)

def _AX_00106_settled_fneg1_l25_s100_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=100.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00106_settled_fneg1_l25_s100_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00106_settled_fneg1_l25_s100_g12", _AX_00106_settled_fneg1_l25_s100_g12)

def _AX_00107_settled_fneg1_l25_s100_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=100.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00107_settled_fneg1_l25_s100_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00107_settled_fneg1_l25_s100_g40", _AX_00107_settled_fneg1_l25_s100_g40)

def _AX_00108_settled_fneg1_l25_s300_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=300.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00108_settled_fneg1_l25_s300_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00108_settled_fneg1_l25_s300_g0", _AX_00108_settled_fneg1_l25_s300_g0)

def _AX_00109_settled_fneg1_l25_s300_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=300.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00109_settled_fneg1_l25_s300_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00109_settled_fneg1_l25_s300_g1", _AX_00109_settled_fneg1_l25_s300_g1)

def _AX_00110_settled_fneg1_l25_s300_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=300.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00110_settled_fneg1_l25_s300_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00110_settled_fneg1_l25_s300_g3", _AX_00110_settled_fneg1_l25_s300_g3)

def _AX_00111_settled_fneg1_l25_s300_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=300.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00111_settled_fneg1_l25_s300_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00111_settled_fneg1_l25_s300_g6", _AX_00111_settled_fneg1_l25_s300_g6)

def _AX_00112_settled_fneg1_l25_s300_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=300.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00112_settled_fneg1_l25_s300_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00112_settled_fneg1_l25_s300_g12", _AX_00112_settled_fneg1_l25_s300_g12)

def _AX_00113_settled_fneg1_l25_s300_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=300.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00113_settled_fneg1_l25_s300_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00113_settled_fneg1_l25_s300_g40", _AX_00113_settled_fneg1_l25_s300_g40)

def _AX_00114_settled_fneg1_l25_s800_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=800.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00114_settled_fneg1_l25_s800_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00114_settled_fneg1_l25_s800_g0", _AX_00114_settled_fneg1_l25_s800_g0)

def _AX_00115_settled_fneg1_l25_s800_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=800.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00115_settled_fneg1_l25_s800_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00115_settled_fneg1_l25_s800_g1", _AX_00115_settled_fneg1_l25_s800_g1)

def _AX_00116_settled_fneg1_l25_s800_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=800.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00116_settled_fneg1_l25_s800_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00116_settled_fneg1_l25_s800_g3", _AX_00116_settled_fneg1_l25_s800_g3)

def _AX_00117_settled_fneg1_l25_s800_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=800.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00117_settled_fneg1_l25_s800_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00117_settled_fneg1_l25_s800_g6", _AX_00117_settled_fneg1_l25_s800_g6)

def _AX_00118_settled_fneg1_l25_s800_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=800.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00118_settled_fneg1_l25_s800_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00118_settled_fneg1_l25_s800_g12", _AX_00118_settled_fneg1_l25_s800_g12)

def _AX_00119_settled_fneg1_l25_s800_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=800.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00119_settled_fneg1_l25_s800_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00119_settled_fneg1_l25_s800_g40", _AX_00119_settled_fneg1_l25_s800_g40)

def _AX_00120_settled_fneg1_l25_s2000_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=2000.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00120_settled_fneg1_l25_s2000_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00120_settled_fneg1_l25_s2000_g0", _AX_00120_settled_fneg1_l25_s2000_g0)

def _AX_00121_settled_fneg1_l25_s2000_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=2000.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00121_settled_fneg1_l25_s2000_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00121_settled_fneg1_l25_s2000_g1", _AX_00121_settled_fneg1_l25_s2000_g1)

def _AX_00122_settled_fneg1_l25_s2000_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=2000.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00122_settled_fneg1_l25_s2000_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00122_settled_fneg1_l25_s2000_g3", _AX_00122_settled_fneg1_l25_s2000_g3)

def _AX_00123_settled_fneg1_l25_s2000_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=2000.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00123_settled_fneg1_l25_s2000_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00123_settled_fneg1_l25_s2000_g6", _AX_00123_settled_fneg1_l25_s2000_g6)

def _AX_00124_settled_fneg1_l25_s2000_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=2000.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00124_settled_fneg1_l25_s2000_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00124_settled_fneg1_l25_s2000_g12", _AX_00124_settled_fneg1_l25_s2000_g12)

def _AX_00125_settled_fneg1_l25_s2000_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=25.0,
        switch_ms=2000.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00125_settled_fneg1_l25_s2000_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00125_settled_fneg1_l25_s2000_g40", _AX_00125_settled_fneg1_l25_s2000_g40)

def _AX_00126_settled_fneg1_l40_s0_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=0.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00126_settled_fneg1_l40_s0_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00126_settled_fneg1_l40_s0_g0", _AX_00126_settled_fneg1_l40_s0_g0)

def _AX_00127_settled_fneg1_l40_s0_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=0.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00127_settled_fneg1_l40_s0_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00127_settled_fneg1_l40_s0_g1", _AX_00127_settled_fneg1_l40_s0_g1)

def _AX_00128_settled_fneg1_l40_s0_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=0.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00128_settled_fneg1_l40_s0_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00128_settled_fneg1_l40_s0_g3", _AX_00128_settled_fneg1_l40_s0_g3)

def _AX_00129_settled_fneg1_l40_s0_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=0.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00129_settled_fneg1_l40_s0_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00129_settled_fneg1_l40_s0_g6", _AX_00129_settled_fneg1_l40_s0_g6)

def _AX_00130_settled_fneg1_l40_s0_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=0.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00130_settled_fneg1_l40_s0_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00130_settled_fneg1_l40_s0_g12", _AX_00130_settled_fneg1_l40_s0_g12)

def _AX_00131_settled_fneg1_l40_s0_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=0.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00131_settled_fneg1_l40_s0_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00131_settled_fneg1_l40_s0_g40", _AX_00131_settled_fneg1_l40_s0_g40)

def _AX_00132_settled_fneg1_l40_s16_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=16.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00132_settled_fneg1_l40_s16_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00132_settled_fneg1_l40_s16_g0", _AX_00132_settled_fneg1_l40_s16_g0)

def _AX_00133_settled_fneg1_l40_s16_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=16.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00133_settled_fneg1_l40_s16_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00133_settled_fneg1_l40_s16_g1", _AX_00133_settled_fneg1_l40_s16_g1)

def _AX_00134_settled_fneg1_l40_s16_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=16.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00134_settled_fneg1_l40_s16_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00134_settled_fneg1_l40_s16_g3", _AX_00134_settled_fneg1_l40_s16_g3)

def _AX_00135_settled_fneg1_l40_s16_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=16.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00135_settled_fneg1_l40_s16_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00135_settled_fneg1_l40_s16_g6", _AX_00135_settled_fneg1_l40_s16_g6)

def _AX_00136_settled_fneg1_l40_s16_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=16.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00136_settled_fneg1_l40_s16_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00136_settled_fneg1_l40_s16_g12", _AX_00136_settled_fneg1_l40_s16_g12)

def _AX_00137_settled_fneg1_l40_s16_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=16.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00137_settled_fneg1_l40_s16_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00137_settled_fneg1_l40_s16_g40", _AX_00137_settled_fneg1_l40_s16_g40)

def _AX_00138_settled_fneg1_l40_s40_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=40.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00138_settled_fneg1_l40_s40_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00138_settled_fneg1_l40_s40_g0", _AX_00138_settled_fneg1_l40_s40_g0)

def _AX_00139_settled_fneg1_l40_s40_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=40.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00139_settled_fneg1_l40_s40_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00139_settled_fneg1_l40_s40_g1", _AX_00139_settled_fneg1_l40_s40_g1)

def _AX_00140_settled_fneg1_l40_s40_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=40.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00140_settled_fneg1_l40_s40_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00140_settled_fneg1_l40_s40_g3", _AX_00140_settled_fneg1_l40_s40_g3)

def _AX_00141_settled_fneg1_l40_s40_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=40.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00141_settled_fneg1_l40_s40_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00141_settled_fneg1_l40_s40_g6", _AX_00141_settled_fneg1_l40_s40_g6)

def _AX_00142_settled_fneg1_l40_s40_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=40.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00142_settled_fneg1_l40_s40_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00142_settled_fneg1_l40_s40_g12", _AX_00142_settled_fneg1_l40_s40_g12)

def _AX_00143_settled_fneg1_l40_s40_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=40.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00143_settled_fneg1_l40_s40_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00143_settled_fneg1_l40_s40_g40", _AX_00143_settled_fneg1_l40_s40_g40)

def _AX_00144_settled_fneg1_l40_s100_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=100.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00144_settled_fneg1_l40_s100_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00144_settled_fneg1_l40_s100_g0", _AX_00144_settled_fneg1_l40_s100_g0)

def _AX_00145_settled_fneg1_l40_s100_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=100.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00145_settled_fneg1_l40_s100_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00145_settled_fneg1_l40_s100_g1", _AX_00145_settled_fneg1_l40_s100_g1)

def _AX_00146_settled_fneg1_l40_s100_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=100.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00146_settled_fneg1_l40_s100_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00146_settled_fneg1_l40_s100_g3", _AX_00146_settled_fneg1_l40_s100_g3)

def _AX_00147_settled_fneg1_l40_s100_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=100.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00147_settled_fneg1_l40_s100_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00147_settled_fneg1_l40_s100_g6", _AX_00147_settled_fneg1_l40_s100_g6)

def _AX_00148_settled_fneg1_l40_s100_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=100.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00148_settled_fneg1_l40_s100_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00148_settled_fneg1_l40_s100_g12", _AX_00148_settled_fneg1_l40_s100_g12)

def _AX_00149_settled_fneg1_l40_s100_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=100.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00149_settled_fneg1_l40_s100_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00149_settled_fneg1_l40_s100_g40", _AX_00149_settled_fneg1_l40_s100_g40)

def _AX_00150_settled_fneg1_l40_s300_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=300.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00150_settled_fneg1_l40_s300_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00150_settled_fneg1_l40_s300_g0", _AX_00150_settled_fneg1_l40_s300_g0)

def _AX_00151_settled_fneg1_l40_s300_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=300.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00151_settled_fneg1_l40_s300_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00151_settled_fneg1_l40_s300_g1", _AX_00151_settled_fneg1_l40_s300_g1)

def _AX_00152_settled_fneg1_l40_s300_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=300.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00152_settled_fneg1_l40_s300_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00152_settled_fneg1_l40_s300_g3", _AX_00152_settled_fneg1_l40_s300_g3)

def _AX_00153_settled_fneg1_l40_s300_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=300.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00153_settled_fneg1_l40_s300_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00153_settled_fneg1_l40_s300_g6", _AX_00153_settled_fneg1_l40_s300_g6)

def _AX_00154_settled_fneg1_l40_s300_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=300.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00154_settled_fneg1_l40_s300_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00154_settled_fneg1_l40_s300_g12", _AX_00154_settled_fneg1_l40_s300_g12)

def _AX_00155_settled_fneg1_l40_s300_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=300.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00155_settled_fneg1_l40_s300_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00155_settled_fneg1_l40_s300_g40", _AX_00155_settled_fneg1_l40_s300_g40)

def _AX_00156_settled_fneg1_l40_s800_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=800.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00156_settled_fneg1_l40_s800_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00156_settled_fneg1_l40_s800_g0", _AX_00156_settled_fneg1_l40_s800_g0)

def _AX_00157_settled_fneg1_l40_s800_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=800.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00157_settled_fneg1_l40_s800_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00157_settled_fneg1_l40_s800_g1", _AX_00157_settled_fneg1_l40_s800_g1)

def _AX_00158_settled_fneg1_l40_s800_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=800.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00158_settled_fneg1_l40_s800_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00158_settled_fneg1_l40_s800_g3", _AX_00158_settled_fneg1_l40_s800_g3)

def _AX_00159_settled_fneg1_l40_s800_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=800.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00159_settled_fneg1_l40_s800_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00159_settled_fneg1_l40_s800_g6", _AX_00159_settled_fneg1_l40_s800_g6)

def _AX_00160_settled_fneg1_l40_s800_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=800.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00160_settled_fneg1_l40_s800_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00160_settled_fneg1_l40_s800_g12", _AX_00160_settled_fneg1_l40_s800_g12)

def _AX_00161_settled_fneg1_l40_s800_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=800.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00161_settled_fneg1_l40_s800_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00161_settled_fneg1_l40_s800_g40", _AX_00161_settled_fneg1_l40_s800_g40)

def _AX_00162_settled_fneg1_l40_s2000_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=2000.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00162_settled_fneg1_l40_s2000_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00162_settled_fneg1_l40_s2000_g0", _AX_00162_settled_fneg1_l40_s2000_g0)

def _AX_00163_settled_fneg1_l40_s2000_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=2000.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00163_settled_fneg1_l40_s2000_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00163_settled_fneg1_l40_s2000_g1", _AX_00163_settled_fneg1_l40_s2000_g1)

def _AX_00164_settled_fneg1_l40_s2000_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=2000.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00164_settled_fneg1_l40_s2000_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00164_settled_fneg1_l40_s2000_g3", _AX_00164_settled_fneg1_l40_s2000_g3)

def _AX_00165_settled_fneg1_l40_s2000_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=2000.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00165_settled_fneg1_l40_s2000_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00165_settled_fneg1_l40_s2000_g6", _AX_00165_settled_fneg1_l40_s2000_g6)

def _AX_00166_settled_fneg1_l40_s2000_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=2000.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00166_settled_fneg1_l40_s2000_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00166_settled_fneg1_l40_s2000_g12", _AX_00166_settled_fneg1_l40_s2000_g12)

def _AX_00167_settled_fneg1_l40_s2000_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=40.0,
        switch_ms=2000.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00167_settled_fneg1_l40_s2000_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00167_settled_fneg1_l40_s2000_g40", _AX_00167_settled_fneg1_l40_s2000_g40)

def _AX_00168_settled_fneg1_l70_s0_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=0.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00168_settled_fneg1_l70_s0_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00168_settled_fneg1_l70_s0_g0", _AX_00168_settled_fneg1_l70_s0_g0)

def _AX_00169_settled_fneg1_l70_s0_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=0.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00169_settled_fneg1_l70_s0_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00169_settled_fneg1_l70_s0_g1", _AX_00169_settled_fneg1_l70_s0_g1)

def _AX_00170_settled_fneg1_l70_s0_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=0.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00170_settled_fneg1_l70_s0_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00170_settled_fneg1_l70_s0_g3", _AX_00170_settled_fneg1_l70_s0_g3)

def _AX_00171_settled_fneg1_l70_s0_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=0.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00171_settled_fneg1_l70_s0_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00171_settled_fneg1_l70_s0_g6", _AX_00171_settled_fneg1_l70_s0_g6)

def _AX_00172_settled_fneg1_l70_s0_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=0.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00172_settled_fneg1_l70_s0_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00172_settled_fneg1_l70_s0_g12", _AX_00172_settled_fneg1_l70_s0_g12)

def _AX_00173_settled_fneg1_l70_s0_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=0.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00173_settled_fneg1_l70_s0_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00173_settled_fneg1_l70_s0_g40", _AX_00173_settled_fneg1_l70_s0_g40)

def _AX_00174_settled_fneg1_l70_s16_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=16.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00174_settled_fneg1_l70_s16_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00174_settled_fneg1_l70_s16_g0", _AX_00174_settled_fneg1_l70_s16_g0)

def _AX_00175_settled_fneg1_l70_s16_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=16.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00175_settled_fneg1_l70_s16_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00175_settled_fneg1_l70_s16_g1", _AX_00175_settled_fneg1_l70_s16_g1)

def _AX_00176_settled_fneg1_l70_s16_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=16.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00176_settled_fneg1_l70_s16_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00176_settled_fneg1_l70_s16_g3", _AX_00176_settled_fneg1_l70_s16_g3)

def _AX_00177_settled_fneg1_l70_s16_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=16.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00177_settled_fneg1_l70_s16_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00177_settled_fneg1_l70_s16_g6", _AX_00177_settled_fneg1_l70_s16_g6)

def _AX_00178_settled_fneg1_l70_s16_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=16.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00178_settled_fneg1_l70_s16_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00178_settled_fneg1_l70_s16_g12", _AX_00178_settled_fneg1_l70_s16_g12)

def _AX_00179_settled_fneg1_l70_s16_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=16.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00179_settled_fneg1_l70_s16_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00179_settled_fneg1_l70_s16_g40", _AX_00179_settled_fneg1_l70_s16_g40)

def _AX_00180_settled_fneg1_l70_s40_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=40.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00180_settled_fneg1_l70_s40_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00180_settled_fneg1_l70_s40_g0", _AX_00180_settled_fneg1_l70_s40_g0)

def _AX_00181_settled_fneg1_l70_s40_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=40.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00181_settled_fneg1_l70_s40_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00181_settled_fneg1_l70_s40_g1", _AX_00181_settled_fneg1_l70_s40_g1)

def _AX_00182_settled_fneg1_l70_s40_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=40.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00182_settled_fneg1_l70_s40_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00182_settled_fneg1_l70_s40_g3", _AX_00182_settled_fneg1_l70_s40_g3)

def _AX_00183_settled_fneg1_l70_s40_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=40.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00183_settled_fneg1_l70_s40_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00183_settled_fneg1_l70_s40_g6", _AX_00183_settled_fneg1_l70_s40_g6)

def _AX_00184_settled_fneg1_l70_s40_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=40.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00184_settled_fneg1_l70_s40_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00184_settled_fneg1_l70_s40_g12", _AX_00184_settled_fneg1_l70_s40_g12)

def _AX_00185_settled_fneg1_l70_s40_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=40.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00185_settled_fneg1_l70_s40_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00185_settled_fneg1_l70_s40_g40", _AX_00185_settled_fneg1_l70_s40_g40)

def _AX_00186_settled_fneg1_l70_s100_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=100.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00186_settled_fneg1_l70_s100_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00186_settled_fneg1_l70_s100_g0", _AX_00186_settled_fneg1_l70_s100_g0)

def _AX_00187_settled_fneg1_l70_s100_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=100.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00187_settled_fneg1_l70_s100_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00187_settled_fneg1_l70_s100_g1", _AX_00187_settled_fneg1_l70_s100_g1)

def _AX_00188_settled_fneg1_l70_s100_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=100.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00188_settled_fneg1_l70_s100_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00188_settled_fneg1_l70_s100_g3", _AX_00188_settled_fneg1_l70_s100_g3)

def _AX_00189_settled_fneg1_l70_s100_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=100.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00189_settled_fneg1_l70_s100_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00189_settled_fneg1_l70_s100_g6", _AX_00189_settled_fneg1_l70_s100_g6)

def _AX_00190_settled_fneg1_l70_s100_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=100.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00190_settled_fneg1_l70_s100_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00190_settled_fneg1_l70_s100_g12", _AX_00190_settled_fneg1_l70_s100_g12)

def _AX_00191_settled_fneg1_l70_s100_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=100.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00191_settled_fneg1_l70_s100_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00191_settled_fneg1_l70_s100_g40", _AX_00191_settled_fneg1_l70_s100_g40)

def _AX_00192_settled_fneg1_l70_s300_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=300.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00192_settled_fneg1_l70_s300_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00192_settled_fneg1_l70_s300_g0", _AX_00192_settled_fneg1_l70_s300_g0)

def _AX_00193_settled_fneg1_l70_s300_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=300.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00193_settled_fneg1_l70_s300_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00193_settled_fneg1_l70_s300_g1", _AX_00193_settled_fneg1_l70_s300_g1)

def _AX_00194_settled_fneg1_l70_s300_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=300.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00194_settled_fneg1_l70_s300_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00194_settled_fneg1_l70_s300_g3", _AX_00194_settled_fneg1_l70_s300_g3)

def _AX_00195_settled_fneg1_l70_s300_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=300.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00195_settled_fneg1_l70_s300_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00195_settled_fneg1_l70_s300_g6", _AX_00195_settled_fneg1_l70_s300_g6)

def _AX_00196_settled_fneg1_l70_s300_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=300.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00196_settled_fneg1_l70_s300_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00196_settled_fneg1_l70_s300_g12", _AX_00196_settled_fneg1_l70_s300_g12)

def _AX_00197_settled_fneg1_l70_s300_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=300.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00197_settled_fneg1_l70_s300_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00197_settled_fneg1_l70_s300_g40", _AX_00197_settled_fneg1_l70_s300_g40)

def _AX_00198_settled_fneg1_l70_s800_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=800.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00198_settled_fneg1_l70_s800_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00198_settled_fneg1_l70_s800_g0", _AX_00198_settled_fneg1_l70_s800_g0)

def _AX_00199_settled_fneg1_l70_s800_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=800.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00199_settled_fneg1_l70_s800_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00199_settled_fneg1_l70_s800_g1", _AX_00199_settled_fneg1_l70_s800_g1)

def _AX_00200_settled_fneg1_l70_s800_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=800.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00200_settled_fneg1_l70_s800_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00200_settled_fneg1_l70_s800_g3", _AX_00200_settled_fneg1_l70_s800_g3)

def _AX_00201_settled_fneg1_l70_s800_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=800.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00201_settled_fneg1_l70_s800_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00201_settled_fneg1_l70_s800_g6", _AX_00201_settled_fneg1_l70_s800_g6)

def _AX_00202_settled_fneg1_l70_s800_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=800.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00202_settled_fneg1_l70_s800_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00202_settled_fneg1_l70_s800_g12", _AX_00202_settled_fneg1_l70_s800_g12)

def _AX_00203_settled_fneg1_l70_s800_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=800.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00203_settled_fneg1_l70_s800_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00203_settled_fneg1_l70_s800_g40", _AX_00203_settled_fneg1_l70_s800_g40)

def _AX_00204_settled_fneg1_l70_s2000_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=2000.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00204_settled_fneg1_l70_s2000_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00204_settled_fneg1_l70_s2000_g0", _AX_00204_settled_fneg1_l70_s2000_g0)

def _AX_00205_settled_fneg1_l70_s2000_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=2000.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00205_settled_fneg1_l70_s2000_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00205_settled_fneg1_l70_s2000_g1", _AX_00205_settled_fneg1_l70_s2000_g1)

def _AX_00206_settled_fneg1_l70_s2000_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=2000.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00206_settled_fneg1_l70_s2000_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00206_settled_fneg1_l70_s2000_g3", _AX_00206_settled_fneg1_l70_s2000_g3)

def _AX_00207_settled_fneg1_l70_s2000_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=2000.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00207_settled_fneg1_l70_s2000_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00207_settled_fneg1_l70_s2000_g6", _AX_00207_settled_fneg1_l70_s2000_g6)

def _AX_00208_settled_fneg1_l70_s2000_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=2000.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00208_settled_fneg1_l70_s2000_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00208_settled_fneg1_l70_s2000_g12", _AX_00208_settled_fneg1_l70_s2000_g12)

def _AX_00209_settled_fneg1_l70_s2000_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=70.0,
        switch_ms=2000.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00209_settled_fneg1_l70_s2000_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00209_settled_fneg1_l70_s2000_g40", _AX_00209_settled_fneg1_l70_s2000_g40)

def _AX_00210_settled_fneg1_l100_s0_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=0.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00210_settled_fneg1_l100_s0_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00210_settled_fneg1_l100_s0_g0", _AX_00210_settled_fneg1_l100_s0_g0)

def _AX_00211_settled_fneg1_l100_s0_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=0.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00211_settled_fneg1_l100_s0_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00211_settled_fneg1_l100_s0_g1", _AX_00211_settled_fneg1_l100_s0_g1)

def _AX_00212_settled_fneg1_l100_s0_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=0.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00212_settled_fneg1_l100_s0_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00212_settled_fneg1_l100_s0_g3", _AX_00212_settled_fneg1_l100_s0_g3)

def _AX_00213_settled_fneg1_l100_s0_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=0.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00213_settled_fneg1_l100_s0_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00213_settled_fneg1_l100_s0_g6", _AX_00213_settled_fneg1_l100_s0_g6)

def _AX_00214_settled_fneg1_l100_s0_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=0.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00214_settled_fneg1_l100_s0_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00214_settled_fneg1_l100_s0_g12", _AX_00214_settled_fneg1_l100_s0_g12)

def _AX_00215_settled_fneg1_l100_s0_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=0.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00215_settled_fneg1_l100_s0_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00215_settled_fneg1_l100_s0_g40", _AX_00215_settled_fneg1_l100_s0_g40)

def _AX_00216_settled_fneg1_l100_s16_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=16.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00216_settled_fneg1_l100_s16_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00216_settled_fneg1_l100_s16_g0", _AX_00216_settled_fneg1_l100_s16_g0)

def _AX_00217_settled_fneg1_l100_s16_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=16.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00217_settled_fneg1_l100_s16_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00217_settled_fneg1_l100_s16_g1", _AX_00217_settled_fneg1_l100_s16_g1)

def _AX_00218_settled_fneg1_l100_s16_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=16.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00218_settled_fneg1_l100_s16_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00218_settled_fneg1_l100_s16_g3", _AX_00218_settled_fneg1_l100_s16_g3)

def _AX_00219_settled_fneg1_l100_s16_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=16.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00219_settled_fneg1_l100_s16_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00219_settled_fneg1_l100_s16_g6", _AX_00219_settled_fneg1_l100_s16_g6)

def _AX_00220_settled_fneg1_l100_s16_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=16.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00220_settled_fneg1_l100_s16_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00220_settled_fneg1_l100_s16_g12", _AX_00220_settled_fneg1_l100_s16_g12)

def _AX_00221_settled_fneg1_l100_s16_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=16.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00221_settled_fneg1_l100_s16_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00221_settled_fneg1_l100_s16_g40", _AX_00221_settled_fneg1_l100_s16_g40)

def _AX_00222_settled_fneg1_l100_s40_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=40.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00222_settled_fneg1_l100_s40_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00222_settled_fneg1_l100_s40_g0", _AX_00222_settled_fneg1_l100_s40_g0)

def _AX_00223_settled_fneg1_l100_s40_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=40.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00223_settled_fneg1_l100_s40_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00223_settled_fneg1_l100_s40_g1", _AX_00223_settled_fneg1_l100_s40_g1)

def _AX_00224_settled_fneg1_l100_s40_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=40.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00224_settled_fneg1_l100_s40_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00224_settled_fneg1_l100_s40_g3", _AX_00224_settled_fneg1_l100_s40_g3)

def _AX_00225_settled_fneg1_l100_s40_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=40.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00225_settled_fneg1_l100_s40_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00225_settled_fneg1_l100_s40_g6", _AX_00225_settled_fneg1_l100_s40_g6)

def _AX_00226_settled_fneg1_l100_s40_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=40.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00226_settled_fneg1_l100_s40_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00226_settled_fneg1_l100_s40_g12", _AX_00226_settled_fneg1_l100_s40_g12)

def _AX_00227_settled_fneg1_l100_s40_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=40.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00227_settled_fneg1_l100_s40_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00227_settled_fneg1_l100_s40_g40", _AX_00227_settled_fneg1_l100_s40_g40)

def _AX_00228_settled_fneg1_l100_s100_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=100.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00228_settled_fneg1_l100_s100_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00228_settled_fneg1_l100_s100_g0", _AX_00228_settled_fneg1_l100_s100_g0)

def _AX_00229_settled_fneg1_l100_s100_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=100.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00229_settled_fneg1_l100_s100_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00229_settled_fneg1_l100_s100_g1", _AX_00229_settled_fneg1_l100_s100_g1)

def _AX_00230_settled_fneg1_l100_s100_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=100.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00230_settled_fneg1_l100_s100_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00230_settled_fneg1_l100_s100_g3", _AX_00230_settled_fneg1_l100_s100_g3)

def _AX_00231_settled_fneg1_l100_s100_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=100.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00231_settled_fneg1_l100_s100_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00231_settled_fneg1_l100_s100_g6", _AX_00231_settled_fneg1_l100_s100_g6)

def _AX_00232_settled_fneg1_l100_s100_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=100.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00232_settled_fneg1_l100_s100_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00232_settled_fneg1_l100_s100_g12", _AX_00232_settled_fneg1_l100_s100_g12)

def _AX_00233_settled_fneg1_l100_s100_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=100.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00233_settled_fneg1_l100_s100_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00233_settled_fneg1_l100_s100_g40", _AX_00233_settled_fneg1_l100_s100_g40)

def _AX_00234_settled_fneg1_l100_s300_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=300.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00234_settled_fneg1_l100_s300_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00234_settled_fneg1_l100_s300_g0", _AX_00234_settled_fneg1_l100_s300_g0)

def _AX_00235_settled_fneg1_l100_s300_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=300.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00235_settled_fneg1_l100_s300_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00235_settled_fneg1_l100_s300_g1", _AX_00235_settled_fneg1_l100_s300_g1)

def _AX_00236_settled_fneg1_l100_s300_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=300.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00236_settled_fneg1_l100_s300_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00236_settled_fneg1_l100_s300_g3", _AX_00236_settled_fneg1_l100_s300_g3)

def _AX_00237_settled_fneg1_l100_s300_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=300.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00237_settled_fneg1_l100_s300_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00237_settled_fneg1_l100_s300_g6", _AX_00237_settled_fneg1_l100_s300_g6)

def _AX_00238_settled_fneg1_l100_s300_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=300.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00238_settled_fneg1_l100_s300_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00238_settled_fneg1_l100_s300_g12", _AX_00238_settled_fneg1_l100_s300_g12)

def _AX_00239_settled_fneg1_l100_s300_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=300.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00239_settled_fneg1_l100_s300_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00239_settled_fneg1_l100_s300_g40", _AX_00239_settled_fneg1_l100_s300_g40)

def _AX_00240_settled_fneg1_l100_s800_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=800.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00240_settled_fneg1_l100_s800_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00240_settled_fneg1_l100_s800_g0", _AX_00240_settled_fneg1_l100_s800_g0)

def _AX_00241_settled_fneg1_l100_s800_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=800.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00241_settled_fneg1_l100_s800_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00241_settled_fneg1_l100_s800_g1", _AX_00241_settled_fneg1_l100_s800_g1)

def _AX_00242_settled_fneg1_l100_s800_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=800.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00242_settled_fneg1_l100_s800_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00242_settled_fneg1_l100_s800_g3", _AX_00242_settled_fneg1_l100_s800_g3)

def _AX_00243_settled_fneg1_l100_s800_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=800.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00243_settled_fneg1_l100_s800_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00243_settled_fneg1_l100_s800_g6", _AX_00243_settled_fneg1_l100_s800_g6)

def _AX_00244_settled_fneg1_l100_s800_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=800.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00244_settled_fneg1_l100_s800_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00244_settled_fneg1_l100_s800_g12", _AX_00244_settled_fneg1_l100_s800_g12)

def _AX_00245_settled_fneg1_l100_s800_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=800.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00245_settled_fneg1_l100_s800_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00245_settled_fneg1_l100_s800_g40", _AX_00245_settled_fneg1_l100_s800_g40)

def _AX_00246_settled_fneg1_l100_s2000_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=2000.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00246_settled_fneg1_l100_s2000_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00246_settled_fneg1_l100_s2000_g0", _AX_00246_settled_fneg1_l100_s2000_g0)

def _AX_00247_settled_fneg1_l100_s2000_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=2000.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00247_settled_fneg1_l100_s2000_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00247_settled_fneg1_l100_s2000_g1", _AX_00247_settled_fneg1_l100_s2000_g1)

def _AX_00248_settled_fneg1_l100_s2000_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=2000.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00248_settled_fneg1_l100_s2000_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00248_settled_fneg1_l100_s2000_g3", _AX_00248_settled_fneg1_l100_s2000_g3)

def _AX_00249_settled_fneg1_l100_s2000_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=2000.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00249_settled_fneg1_l100_s2000_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00249_settled_fneg1_l100_s2000_g6", _AX_00249_settled_fneg1_l100_s2000_g6)

def _AX_00250_settled_fneg1_l100_s2000_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=2000.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00250_settled_fneg1_l100_s2000_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00250_settled_fneg1_l100_s2000_g12", _AX_00250_settled_fneg1_l100_s2000_g12)

def _AX_00251_settled_fneg1_l100_s2000_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=100.0,
        switch_ms=2000.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00251_settled_fneg1_l100_s2000_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00251_settled_fneg1_l100_s2000_g40", _AX_00251_settled_fneg1_l100_s2000_g40)

def _AX_00252_settled_fneg1_l180_s0_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=0.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00252_settled_fneg1_l180_s0_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00252_settled_fneg1_l180_s0_g0", _AX_00252_settled_fneg1_l180_s0_g0)

def _AX_00253_settled_fneg1_l180_s0_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=0.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00253_settled_fneg1_l180_s0_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00253_settled_fneg1_l180_s0_g1", _AX_00253_settled_fneg1_l180_s0_g1)

def _AX_00254_settled_fneg1_l180_s0_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=0.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00254_settled_fneg1_l180_s0_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00254_settled_fneg1_l180_s0_g3", _AX_00254_settled_fneg1_l180_s0_g3)

def _AX_00255_settled_fneg1_l180_s0_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=0.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00255_settled_fneg1_l180_s0_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00255_settled_fneg1_l180_s0_g6", _AX_00255_settled_fneg1_l180_s0_g6)

def _AX_00256_settled_fneg1_l180_s0_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=0.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00256_settled_fneg1_l180_s0_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00256_settled_fneg1_l180_s0_g12", _AX_00256_settled_fneg1_l180_s0_g12)

def _AX_00257_settled_fneg1_l180_s0_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=0.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00257_settled_fneg1_l180_s0_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00257_settled_fneg1_l180_s0_g40", _AX_00257_settled_fneg1_l180_s0_g40)

def _AX_00258_settled_fneg1_l180_s16_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=16.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00258_settled_fneg1_l180_s16_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00258_settled_fneg1_l180_s16_g0", _AX_00258_settled_fneg1_l180_s16_g0)

def _AX_00259_settled_fneg1_l180_s16_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=16.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00259_settled_fneg1_l180_s16_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00259_settled_fneg1_l180_s16_g1", _AX_00259_settled_fneg1_l180_s16_g1)

def _AX_00260_settled_fneg1_l180_s16_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=16.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00260_settled_fneg1_l180_s16_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00260_settled_fneg1_l180_s16_g3", _AX_00260_settled_fneg1_l180_s16_g3)

def _AX_00261_settled_fneg1_l180_s16_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=16.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00261_settled_fneg1_l180_s16_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00261_settled_fneg1_l180_s16_g6", _AX_00261_settled_fneg1_l180_s16_g6)

def _AX_00262_settled_fneg1_l180_s16_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=16.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00262_settled_fneg1_l180_s16_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00262_settled_fneg1_l180_s16_g12", _AX_00262_settled_fneg1_l180_s16_g12)

def _AX_00263_settled_fneg1_l180_s16_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=16.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00263_settled_fneg1_l180_s16_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00263_settled_fneg1_l180_s16_g40", _AX_00263_settled_fneg1_l180_s16_g40)

def _AX_00264_settled_fneg1_l180_s40_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=40.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00264_settled_fneg1_l180_s40_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00264_settled_fneg1_l180_s40_g0", _AX_00264_settled_fneg1_l180_s40_g0)

def _AX_00265_settled_fneg1_l180_s40_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=40.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00265_settled_fneg1_l180_s40_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00265_settled_fneg1_l180_s40_g1", _AX_00265_settled_fneg1_l180_s40_g1)

def _AX_00266_settled_fneg1_l180_s40_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=40.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00266_settled_fneg1_l180_s40_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00266_settled_fneg1_l180_s40_g3", _AX_00266_settled_fneg1_l180_s40_g3)

def _AX_00267_settled_fneg1_l180_s40_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=40.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00267_settled_fneg1_l180_s40_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00267_settled_fneg1_l180_s40_g6", _AX_00267_settled_fneg1_l180_s40_g6)

def _AX_00268_settled_fneg1_l180_s40_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=40.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00268_settled_fneg1_l180_s40_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00268_settled_fneg1_l180_s40_g12", _AX_00268_settled_fneg1_l180_s40_g12)

def _AX_00269_settled_fneg1_l180_s40_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=40.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00269_settled_fneg1_l180_s40_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00269_settled_fneg1_l180_s40_g40", _AX_00269_settled_fneg1_l180_s40_g40)

def _AX_00270_settled_fneg1_l180_s100_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=100.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00270_settled_fneg1_l180_s100_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00270_settled_fneg1_l180_s100_g0", _AX_00270_settled_fneg1_l180_s100_g0)

def _AX_00271_settled_fneg1_l180_s100_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=100.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00271_settled_fneg1_l180_s100_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00271_settled_fneg1_l180_s100_g1", _AX_00271_settled_fneg1_l180_s100_g1)

def _AX_00272_settled_fneg1_l180_s100_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=100.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00272_settled_fneg1_l180_s100_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00272_settled_fneg1_l180_s100_g3", _AX_00272_settled_fneg1_l180_s100_g3)

def _AX_00273_settled_fneg1_l180_s100_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=100.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00273_settled_fneg1_l180_s100_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00273_settled_fneg1_l180_s100_g6", _AX_00273_settled_fneg1_l180_s100_g6)

def _AX_00274_settled_fneg1_l180_s100_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=100.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00274_settled_fneg1_l180_s100_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00274_settled_fneg1_l180_s100_g12", _AX_00274_settled_fneg1_l180_s100_g12)

def _AX_00275_settled_fneg1_l180_s100_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=100.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00275_settled_fneg1_l180_s100_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00275_settled_fneg1_l180_s100_g40", _AX_00275_settled_fneg1_l180_s100_g40)

def _AX_00276_settled_fneg1_l180_s300_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=300.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00276_settled_fneg1_l180_s300_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00276_settled_fneg1_l180_s300_g0", _AX_00276_settled_fneg1_l180_s300_g0)

def _AX_00277_settled_fneg1_l180_s300_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=300.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00277_settled_fneg1_l180_s300_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00277_settled_fneg1_l180_s300_g1", _AX_00277_settled_fneg1_l180_s300_g1)

def _AX_00278_settled_fneg1_l180_s300_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=300.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00278_settled_fneg1_l180_s300_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00278_settled_fneg1_l180_s300_g3", _AX_00278_settled_fneg1_l180_s300_g3)

def _AX_00279_settled_fneg1_l180_s300_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=300.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00279_settled_fneg1_l180_s300_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00279_settled_fneg1_l180_s300_g6", _AX_00279_settled_fneg1_l180_s300_g6)

def _AX_00280_settled_fneg1_l180_s300_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=300.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00280_settled_fneg1_l180_s300_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00280_settled_fneg1_l180_s300_g12", _AX_00280_settled_fneg1_l180_s300_g12)

def _AX_00281_settled_fneg1_l180_s300_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=300.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00281_settled_fneg1_l180_s300_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00281_settled_fneg1_l180_s300_g40", _AX_00281_settled_fneg1_l180_s300_g40)

def _AX_00282_settled_fneg1_l180_s800_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=800.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00282_settled_fneg1_l180_s800_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00282_settled_fneg1_l180_s800_g0", _AX_00282_settled_fneg1_l180_s800_g0)

def _AX_00283_settled_fneg1_l180_s800_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=800.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00283_settled_fneg1_l180_s800_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00283_settled_fneg1_l180_s800_g1", _AX_00283_settled_fneg1_l180_s800_g1)

def _AX_00284_settled_fneg1_l180_s800_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=800.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00284_settled_fneg1_l180_s800_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00284_settled_fneg1_l180_s800_g3", _AX_00284_settled_fneg1_l180_s800_g3)

def _AX_00285_settled_fneg1_l180_s800_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=800.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00285_settled_fneg1_l180_s800_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00285_settled_fneg1_l180_s800_g6", _AX_00285_settled_fneg1_l180_s800_g6)

def _AX_00286_settled_fneg1_l180_s800_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=800.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00286_settled_fneg1_l180_s800_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00286_settled_fneg1_l180_s800_g12", _AX_00286_settled_fneg1_l180_s800_g12)

def _AX_00287_settled_fneg1_l180_s800_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=800.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00287_settled_fneg1_l180_s800_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00287_settled_fneg1_l180_s800_g40", _AX_00287_settled_fneg1_l180_s800_g40)

def _AX_00288_settled_fneg1_l180_s2000_g0() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=2000.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00288_settled_fneg1_l180_s2000_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00288_settled_fneg1_l180_s2000_g0", _AX_00288_settled_fneg1_l180_s2000_g0)

def _AX_00289_settled_fneg1_l180_s2000_g1() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=2000.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00289_settled_fneg1_l180_s2000_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00289_settled_fneg1_l180_s2000_g1", _AX_00289_settled_fneg1_l180_s2000_g1)

def _AX_00290_settled_fneg1_l180_s2000_g3() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=2000.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00290_settled_fneg1_l180_s2000_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00290_settled_fneg1_l180_s2000_g3", _AX_00290_settled_fneg1_l180_s2000_g3)

def _AX_00291_settled_fneg1_l180_s2000_g6() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=2000.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00291_settled_fneg1_l180_s2000_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00291_settled_fneg1_l180_s2000_g6", _AX_00291_settled_fneg1_l180_s2000_g6)

def _AX_00292_settled_fneg1_l180_s2000_g12() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=2000.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00292_settled_fneg1_l180_s2000_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00292_settled_fneg1_l180_s2000_g12", _AX_00292_settled_fneg1_l180_s2000_g12)

def _AX_00293_settled_fneg1_l180_s2000_g40() -> dict:
    m = ApexMetrics(
        fps=-1.0,
        loop_ms=180.0,
        switch_ms=2000.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=-1.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00293_settled_fneg1_l180_s2000_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00293_settled_fneg1_l180_s2000_g40", _AX_00293_settled_fneg1_l180_s2000_g40)

def _AX_00294_settled_f20_l8_s0_g0() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=0.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00294_settled_f20_l8_s0_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00294_settled_f20_l8_s0_g0", _AX_00294_settled_f20_l8_s0_g0)

def _AX_00295_settled_f20_l8_s0_g1() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=0.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00295_settled_f20_l8_s0_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00295_settled_f20_l8_s0_g1", _AX_00295_settled_f20_l8_s0_g1)

def _AX_00296_settled_f20_l8_s0_g3() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=0.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00296_settled_f20_l8_s0_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00296_settled_f20_l8_s0_g3", _AX_00296_settled_f20_l8_s0_g3)

def _AX_00297_settled_f20_l8_s0_g6() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=0.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00297_settled_f20_l8_s0_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00297_settled_f20_l8_s0_g6", _AX_00297_settled_f20_l8_s0_g6)

def _AX_00298_settled_f20_l8_s0_g12() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=0.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00298_settled_f20_l8_s0_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00298_settled_f20_l8_s0_g12", _AX_00298_settled_f20_l8_s0_g12)

def _AX_00299_settled_f20_l8_s0_g40() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=0.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00299_settled_f20_l8_s0_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00299_settled_f20_l8_s0_g40", _AX_00299_settled_f20_l8_s0_g40)

def _AX_00300_settled_f20_l8_s16_g0() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=16.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00300_settled_f20_l8_s16_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00300_settled_f20_l8_s16_g0", _AX_00300_settled_f20_l8_s16_g0)

def _AX_00301_settled_f20_l8_s16_g1() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=16.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00301_settled_f20_l8_s16_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00301_settled_f20_l8_s16_g1", _AX_00301_settled_f20_l8_s16_g1)

def _AX_00302_settled_f20_l8_s16_g3() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=16.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00302_settled_f20_l8_s16_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00302_settled_f20_l8_s16_g3", _AX_00302_settled_f20_l8_s16_g3)

def _AX_00303_settled_f20_l8_s16_g6() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=16.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00303_settled_f20_l8_s16_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00303_settled_f20_l8_s16_g6", _AX_00303_settled_f20_l8_s16_g6)

def _AX_00304_settled_f20_l8_s16_g12() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=16.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00304_settled_f20_l8_s16_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00304_settled_f20_l8_s16_g12", _AX_00304_settled_f20_l8_s16_g12)

def _AX_00305_settled_f20_l8_s16_g40() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=16.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00305_settled_f20_l8_s16_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00305_settled_f20_l8_s16_g40", _AX_00305_settled_f20_l8_s16_g40)

def _AX_00306_settled_f20_l8_s40_g0() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=40.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00306_settled_f20_l8_s40_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00306_settled_f20_l8_s40_g0", _AX_00306_settled_f20_l8_s40_g0)

def _AX_00307_settled_f20_l8_s40_g1() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=40.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00307_settled_f20_l8_s40_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00307_settled_f20_l8_s40_g1", _AX_00307_settled_f20_l8_s40_g1)

def _AX_00308_settled_f20_l8_s40_g3() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=40.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00308_settled_f20_l8_s40_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00308_settled_f20_l8_s40_g3", _AX_00308_settled_f20_l8_s40_g3)

def _AX_00309_settled_f20_l8_s40_g6() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=40.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00309_settled_f20_l8_s40_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00309_settled_f20_l8_s40_g6", _AX_00309_settled_f20_l8_s40_g6)

def _AX_00310_settled_f20_l8_s40_g12() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=40.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00310_settled_f20_l8_s40_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00310_settled_f20_l8_s40_g12", _AX_00310_settled_f20_l8_s40_g12)

def _AX_00311_settled_f20_l8_s40_g40() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=40.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00311_settled_f20_l8_s40_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00311_settled_f20_l8_s40_g40", _AX_00311_settled_f20_l8_s40_g40)

def _AX_00312_settled_f20_l8_s100_g0() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=100.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00312_settled_f20_l8_s100_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00312_settled_f20_l8_s100_g0", _AX_00312_settled_f20_l8_s100_g0)

def _AX_00313_settled_f20_l8_s100_g1() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=100.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00313_settled_f20_l8_s100_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00313_settled_f20_l8_s100_g1", _AX_00313_settled_f20_l8_s100_g1)

def _AX_00314_settled_f20_l8_s100_g3() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=100.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00314_settled_f20_l8_s100_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00314_settled_f20_l8_s100_g3", _AX_00314_settled_f20_l8_s100_g3)

def _AX_00315_settled_f20_l8_s100_g6() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=100.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00315_settled_f20_l8_s100_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00315_settled_f20_l8_s100_g6", _AX_00315_settled_f20_l8_s100_g6)

def _AX_00316_settled_f20_l8_s100_g12() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=100.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00316_settled_f20_l8_s100_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00316_settled_f20_l8_s100_g12", _AX_00316_settled_f20_l8_s100_g12)

def _AX_00317_settled_f20_l8_s100_g40() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=100.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00317_settled_f20_l8_s100_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00317_settled_f20_l8_s100_g40", _AX_00317_settled_f20_l8_s100_g40)

def _AX_00318_settled_f20_l8_s300_g0() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=300.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00318_settled_f20_l8_s300_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00318_settled_f20_l8_s300_g0", _AX_00318_settled_f20_l8_s300_g0)

def _AX_00319_settled_f20_l8_s300_g1() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=300.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00319_settled_f20_l8_s300_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00319_settled_f20_l8_s300_g1", _AX_00319_settled_f20_l8_s300_g1)

def _AX_00320_settled_f20_l8_s300_g3() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=300.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00320_settled_f20_l8_s300_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00320_settled_f20_l8_s300_g3", _AX_00320_settled_f20_l8_s300_g3)

def _AX_00321_settled_f20_l8_s300_g6() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=300.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00321_settled_f20_l8_s300_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00321_settled_f20_l8_s300_g6", _AX_00321_settled_f20_l8_s300_g6)

def _AX_00322_settled_f20_l8_s300_g12() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=300.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00322_settled_f20_l8_s300_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00322_settled_f20_l8_s300_g12", _AX_00322_settled_f20_l8_s300_g12)

def _AX_00323_settled_f20_l8_s300_g40() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=300.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00323_settled_f20_l8_s300_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00323_settled_f20_l8_s300_g40", _AX_00323_settled_f20_l8_s300_g40)

def _AX_00324_settled_f20_l8_s800_g0() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=800.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00324_settled_f20_l8_s800_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00324_settled_f20_l8_s800_g0", _AX_00324_settled_f20_l8_s800_g0)

def _AX_00325_settled_f20_l8_s800_g1() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=800.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00325_settled_f20_l8_s800_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00325_settled_f20_l8_s800_g1", _AX_00325_settled_f20_l8_s800_g1)

def _AX_00326_settled_f20_l8_s800_g3() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=800.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00326_settled_f20_l8_s800_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00326_settled_f20_l8_s800_g3", _AX_00326_settled_f20_l8_s800_g3)

def _AX_00327_settled_f20_l8_s800_g6() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=800.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00327_settled_f20_l8_s800_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00327_settled_f20_l8_s800_g6", _AX_00327_settled_f20_l8_s800_g6)

def _AX_00328_settled_f20_l8_s800_g12() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=800.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00328_settled_f20_l8_s800_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00328_settled_f20_l8_s800_g12", _AX_00328_settled_f20_l8_s800_g12)

def _AX_00329_settled_f20_l8_s800_g40() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=800.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00329_settled_f20_l8_s800_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00329_settled_f20_l8_s800_g40", _AX_00329_settled_f20_l8_s800_g40)

def _AX_00330_settled_f20_l8_s2000_g0() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=2000.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00330_settled_f20_l8_s2000_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00330_settled_f20_l8_s2000_g0", _AX_00330_settled_f20_l8_s2000_g0)

def _AX_00331_settled_f20_l8_s2000_g1() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=2000.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00331_settled_f20_l8_s2000_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00331_settled_f20_l8_s2000_g1", _AX_00331_settled_f20_l8_s2000_g1)

def _AX_00332_settled_f20_l8_s2000_g3() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=2000.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00332_settled_f20_l8_s2000_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00332_settled_f20_l8_s2000_g3", _AX_00332_settled_f20_l8_s2000_g3)

def _AX_00333_settled_f20_l8_s2000_g6() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=2000.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00333_settled_f20_l8_s2000_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00333_settled_f20_l8_s2000_g6", _AX_00333_settled_f20_l8_s2000_g6)

def _AX_00334_settled_f20_l8_s2000_g12() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=2000.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00334_settled_f20_l8_s2000_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00334_settled_f20_l8_s2000_g12", _AX_00334_settled_f20_l8_s2000_g12)

def _AX_00335_settled_f20_l8_s2000_g40() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=8.0,
        switch_ms=2000.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00335_settled_f20_l8_s2000_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00335_settled_f20_l8_s2000_g40", _AX_00335_settled_f20_l8_s2000_g40)

def _AX_00336_settled_f20_l12_s0_g0() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=0.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00336_settled_f20_l12_s0_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00336_settled_f20_l12_s0_g0", _AX_00336_settled_f20_l12_s0_g0)

def _AX_00337_settled_f20_l12_s0_g1() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=0.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00337_settled_f20_l12_s0_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00337_settled_f20_l12_s0_g1", _AX_00337_settled_f20_l12_s0_g1)

def _AX_00338_settled_f20_l12_s0_g3() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=0.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00338_settled_f20_l12_s0_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00338_settled_f20_l12_s0_g3", _AX_00338_settled_f20_l12_s0_g3)

def _AX_00339_settled_f20_l12_s0_g6() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=0.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00339_settled_f20_l12_s0_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00339_settled_f20_l12_s0_g6", _AX_00339_settled_f20_l12_s0_g6)

def _AX_00340_settled_f20_l12_s0_g12() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=0.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00340_settled_f20_l12_s0_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00340_settled_f20_l12_s0_g12", _AX_00340_settled_f20_l12_s0_g12)

def _AX_00341_settled_f20_l12_s0_g40() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=0.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00341_settled_f20_l12_s0_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00341_settled_f20_l12_s0_g40", _AX_00341_settled_f20_l12_s0_g40)

def _AX_00342_settled_f20_l12_s16_g0() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=16.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00342_settled_f20_l12_s16_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00342_settled_f20_l12_s16_g0", _AX_00342_settled_f20_l12_s16_g0)

def _AX_00343_settled_f20_l12_s16_g1() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=16.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00343_settled_f20_l12_s16_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00343_settled_f20_l12_s16_g1", _AX_00343_settled_f20_l12_s16_g1)

def _AX_00344_settled_f20_l12_s16_g3() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=16.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00344_settled_f20_l12_s16_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00344_settled_f20_l12_s16_g3", _AX_00344_settled_f20_l12_s16_g3)

def _AX_00345_settled_f20_l12_s16_g6() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=16.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00345_settled_f20_l12_s16_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00345_settled_f20_l12_s16_g6", _AX_00345_settled_f20_l12_s16_g6)

def _AX_00346_settled_f20_l12_s16_g12() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=16.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00346_settled_f20_l12_s16_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00346_settled_f20_l12_s16_g12", _AX_00346_settled_f20_l12_s16_g12)

def _AX_00347_settled_f20_l12_s16_g40() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=16.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00347_settled_f20_l12_s16_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00347_settled_f20_l12_s16_g40", _AX_00347_settled_f20_l12_s16_g40)

def _AX_00348_settled_f20_l12_s40_g0() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=40.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00348_settled_f20_l12_s40_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00348_settled_f20_l12_s40_g0", _AX_00348_settled_f20_l12_s40_g0)

def _AX_00349_settled_f20_l12_s40_g1() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=40.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00349_settled_f20_l12_s40_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00349_settled_f20_l12_s40_g1", _AX_00349_settled_f20_l12_s40_g1)

def _AX_00350_settled_f20_l12_s40_g3() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=40.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00350_settled_f20_l12_s40_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00350_settled_f20_l12_s40_g3", _AX_00350_settled_f20_l12_s40_g3)

def _AX_00351_settled_f20_l12_s40_g6() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=40.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00351_settled_f20_l12_s40_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00351_settled_f20_l12_s40_g6", _AX_00351_settled_f20_l12_s40_g6)

def _AX_00352_settled_f20_l12_s40_g12() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=40.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00352_settled_f20_l12_s40_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00352_settled_f20_l12_s40_g12", _AX_00352_settled_f20_l12_s40_g12)

def _AX_00353_settled_f20_l12_s40_g40() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=40.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00353_settled_f20_l12_s40_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00353_settled_f20_l12_s40_g40", _AX_00353_settled_f20_l12_s40_g40)

def _AX_00354_settled_f20_l12_s100_g0() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=100.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00354_settled_f20_l12_s100_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00354_settled_f20_l12_s100_g0", _AX_00354_settled_f20_l12_s100_g0)

def _AX_00355_settled_f20_l12_s100_g1() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=100.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00355_settled_f20_l12_s100_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00355_settled_f20_l12_s100_g1", _AX_00355_settled_f20_l12_s100_g1)

def _AX_00356_settled_f20_l12_s100_g3() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=100.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00356_settled_f20_l12_s100_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00356_settled_f20_l12_s100_g3", _AX_00356_settled_f20_l12_s100_g3)

def _AX_00357_settled_f20_l12_s100_g6() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=100.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00357_settled_f20_l12_s100_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00357_settled_f20_l12_s100_g6", _AX_00357_settled_f20_l12_s100_g6)

def _AX_00358_settled_f20_l12_s100_g12() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=100.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00358_settled_f20_l12_s100_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00358_settled_f20_l12_s100_g12", _AX_00358_settled_f20_l12_s100_g12)

def _AX_00359_settled_f20_l12_s100_g40() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=100.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00359_settled_f20_l12_s100_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00359_settled_f20_l12_s100_g40", _AX_00359_settled_f20_l12_s100_g40)

def _AX_00360_settled_f20_l12_s300_g0() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=300.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00360_settled_f20_l12_s300_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00360_settled_f20_l12_s300_g0", _AX_00360_settled_f20_l12_s300_g0)

def _AX_00361_settled_f20_l12_s300_g1() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=300.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00361_settled_f20_l12_s300_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00361_settled_f20_l12_s300_g1", _AX_00361_settled_f20_l12_s300_g1)

def _AX_00362_settled_f20_l12_s300_g3() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=300.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00362_settled_f20_l12_s300_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00362_settled_f20_l12_s300_g3", _AX_00362_settled_f20_l12_s300_g3)

def _AX_00363_settled_f20_l12_s300_g6() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=300.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00363_settled_f20_l12_s300_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00363_settled_f20_l12_s300_g6", _AX_00363_settled_f20_l12_s300_g6)

def _AX_00364_settled_f20_l12_s300_g12() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=300.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00364_settled_f20_l12_s300_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00364_settled_f20_l12_s300_g12", _AX_00364_settled_f20_l12_s300_g12)

def _AX_00365_settled_f20_l12_s300_g40() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=300.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00365_settled_f20_l12_s300_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00365_settled_f20_l12_s300_g40", _AX_00365_settled_f20_l12_s300_g40)

def _AX_00366_settled_f20_l12_s800_g0() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=800.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00366_settled_f20_l12_s800_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00366_settled_f20_l12_s800_g0", _AX_00366_settled_f20_l12_s800_g0)

def _AX_00367_settled_f20_l12_s800_g1() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=800.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00367_settled_f20_l12_s800_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00367_settled_f20_l12_s800_g1", _AX_00367_settled_f20_l12_s800_g1)

def _AX_00368_settled_f20_l12_s800_g3() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=800.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00368_settled_f20_l12_s800_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00368_settled_f20_l12_s800_g3", _AX_00368_settled_f20_l12_s800_g3)

def _AX_00369_settled_f20_l12_s800_g6() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=800.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00369_settled_f20_l12_s800_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00369_settled_f20_l12_s800_g6", _AX_00369_settled_f20_l12_s800_g6)

def _AX_00370_settled_f20_l12_s800_g12() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=800.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00370_settled_f20_l12_s800_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00370_settled_f20_l12_s800_g12", _AX_00370_settled_f20_l12_s800_g12)

def _AX_00371_settled_f20_l12_s800_g40() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=800.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00371_settled_f20_l12_s800_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00371_settled_f20_l12_s800_g40", _AX_00371_settled_f20_l12_s800_g40)

def _AX_00372_settled_f20_l12_s2000_g0() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=2000.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00372_settled_f20_l12_s2000_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00372_settled_f20_l12_s2000_g0", _AX_00372_settled_f20_l12_s2000_g0)

def _AX_00373_settled_f20_l12_s2000_g1() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=2000.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00373_settled_f20_l12_s2000_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00373_settled_f20_l12_s2000_g1", _AX_00373_settled_f20_l12_s2000_g1)

def _AX_00374_settled_f20_l12_s2000_g3() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=2000.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00374_settled_f20_l12_s2000_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00374_settled_f20_l12_s2000_g3", _AX_00374_settled_f20_l12_s2000_g3)

def _AX_00375_settled_f20_l12_s2000_g6() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=2000.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00375_settled_f20_l12_s2000_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00375_settled_f20_l12_s2000_g6", _AX_00375_settled_f20_l12_s2000_g6)

def _AX_00376_settled_f20_l12_s2000_g12() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=2000.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00376_settled_f20_l12_s2000_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00376_settled_f20_l12_s2000_g12", _AX_00376_settled_f20_l12_s2000_g12)

def _AX_00377_settled_f20_l12_s2000_g40() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=12.0,
        switch_ms=2000.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00377_settled_f20_l12_s2000_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00377_settled_f20_l12_s2000_g40", _AX_00377_settled_f20_l12_s2000_g40)

def _AX_00378_settled_f20_l25_s0_g0() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=0.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00378_settled_f20_l25_s0_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00378_settled_f20_l25_s0_g0", _AX_00378_settled_f20_l25_s0_g0)

def _AX_00379_settled_f20_l25_s0_g1() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=0.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00379_settled_f20_l25_s0_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00379_settled_f20_l25_s0_g1", _AX_00379_settled_f20_l25_s0_g1)

def _AX_00380_settled_f20_l25_s0_g3() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=0.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00380_settled_f20_l25_s0_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00380_settled_f20_l25_s0_g3", _AX_00380_settled_f20_l25_s0_g3)

def _AX_00381_settled_f20_l25_s0_g6() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=0.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00381_settled_f20_l25_s0_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00381_settled_f20_l25_s0_g6", _AX_00381_settled_f20_l25_s0_g6)

def _AX_00382_settled_f20_l25_s0_g12() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=0.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00382_settled_f20_l25_s0_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00382_settled_f20_l25_s0_g12", _AX_00382_settled_f20_l25_s0_g12)

def _AX_00383_settled_f20_l25_s0_g40() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=0.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00383_settled_f20_l25_s0_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00383_settled_f20_l25_s0_g40", _AX_00383_settled_f20_l25_s0_g40)

def _AX_00384_settled_f20_l25_s16_g0() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=16.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00384_settled_f20_l25_s16_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00384_settled_f20_l25_s16_g0", _AX_00384_settled_f20_l25_s16_g0)

def _AX_00385_settled_f20_l25_s16_g1() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=16.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00385_settled_f20_l25_s16_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00385_settled_f20_l25_s16_g1", _AX_00385_settled_f20_l25_s16_g1)

def _AX_00386_settled_f20_l25_s16_g3() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=16.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00386_settled_f20_l25_s16_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00386_settled_f20_l25_s16_g3", _AX_00386_settled_f20_l25_s16_g3)

def _AX_00387_settled_f20_l25_s16_g6() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=16.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00387_settled_f20_l25_s16_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00387_settled_f20_l25_s16_g6", _AX_00387_settled_f20_l25_s16_g6)

def _AX_00388_settled_f20_l25_s16_g12() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=16.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00388_settled_f20_l25_s16_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00388_settled_f20_l25_s16_g12", _AX_00388_settled_f20_l25_s16_g12)

def _AX_00389_settled_f20_l25_s16_g40() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=16.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00389_settled_f20_l25_s16_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00389_settled_f20_l25_s16_g40", _AX_00389_settled_f20_l25_s16_g40)

def _AX_00390_settled_f20_l25_s40_g0() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=40.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00390_settled_f20_l25_s40_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00390_settled_f20_l25_s40_g0", _AX_00390_settled_f20_l25_s40_g0)

def _AX_00391_settled_f20_l25_s40_g1() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=40.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00391_settled_f20_l25_s40_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00391_settled_f20_l25_s40_g1", _AX_00391_settled_f20_l25_s40_g1)

def _AX_00392_settled_f20_l25_s40_g3() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=40.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00392_settled_f20_l25_s40_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00392_settled_f20_l25_s40_g3", _AX_00392_settled_f20_l25_s40_g3)

def _AX_00393_settled_f20_l25_s40_g6() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=40.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00393_settled_f20_l25_s40_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00393_settled_f20_l25_s40_g6", _AX_00393_settled_f20_l25_s40_g6)

def _AX_00394_settled_f20_l25_s40_g12() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=40.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00394_settled_f20_l25_s40_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00394_settled_f20_l25_s40_g12", _AX_00394_settled_f20_l25_s40_g12)

def _AX_00395_settled_f20_l25_s40_g40() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=40.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00395_settled_f20_l25_s40_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00395_settled_f20_l25_s40_g40", _AX_00395_settled_f20_l25_s40_g40)

def _AX_00396_settled_f20_l25_s100_g0() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=100.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00396_settled_f20_l25_s100_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00396_settled_f20_l25_s100_g0", _AX_00396_settled_f20_l25_s100_g0)

def _AX_00397_settled_f20_l25_s100_g1() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=100.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00397_settled_f20_l25_s100_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00397_settled_f20_l25_s100_g1", _AX_00397_settled_f20_l25_s100_g1)

def _AX_00398_settled_f20_l25_s100_g3() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=100.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00398_settled_f20_l25_s100_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00398_settled_f20_l25_s100_g3", _AX_00398_settled_f20_l25_s100_g3)

def _AX_00399_settled_f20_l25_s100_g6() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=100.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00399_settled_f20_l25_s100_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00399_settled_f20_l25_s100_g6", _AX_00399_settled_f20_l25_s100_g6)

def _AX_00400_settled_f20_l25_s100_g12() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=100.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00400_settled_f20_l25_s100_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00400_settled_f20_l25_s100_g12", _AX_00400_settled_f20_l25_s100_g12)

def _AX_00401_settled_f20_l25_s100_g40() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=100.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00401_settled_f20_l25_s100_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00401_settled_f20_l25_s100_g40", _AX_00401_settled_f20_l25_s100_g40)

def _AX_00402_settled_f20_l25_s300_g0() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=300.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00402_settled_f20_l25_s300_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00402_settled_f20_l25_s300_g0", _AX_00402_settled_f20_l25_s300_g0)

def _AX_00403_settled_f20_l25_s300_g1() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=300.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00403_settled_f20_l25_s300_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00403_settled_f20_l25_s300_g1", _AX_00403_settled_f20_l25_s300_g1)

def _AX_00404_settled_f20_l25_s300_g3() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=300.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00404_settled_f20_l25_s300_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00404_settled_f20_l25_s300_g3", _AX_00404_settled_f20_l25_s300_g3)

def _AX_00405_settled_f20_l25_s300_g6() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=300.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00405_settled_f20_l25_s300_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00405_settled_f20_l25_s300_g6", _AX_00405_settled_f20_l25_s300_g6)

def _AX_00406_settled_f20_l25_s300_g12() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=300.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00406_settled_f20_l25_s300_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00406_settled_f20_l25_s300_g12", _AX_00406_settled_f20_l25_s300_g12)

def _AX_00407_settled_f20_l25_s300_g40() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=300.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00407_settled_f20_l25_s300_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00407_settled_f20_l25_s300_g40", _AX_00407_settled_f20_l25_s300_g40)

def _AX_00408_settled_f20_l25_s800_g0() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=800.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00408_settled_f20_l25_s800_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00408_settled_f20_l25_s800_g0", _AX_00408_settled_f20_l25_s800_g0)

def _AX_00409_settled_f20_l25_s800_g1() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=800.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00409_settled_f20_l25_s800_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00409_settled_f20_l25_s800_g1", _AX_00409_settled_f20_l25_s800_g1)

def _AX_00410_settled_f20_l25_s800_g3() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=800.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00410_settled_f20_l25_s800_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00410_settled_f20_l25_s800_g3", _AX_00410_settled_f20_l25_s800_g3)

def _AX_00411_settled_f20_l25_s800_g6() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=800.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00411_settled_f20_l25_s800_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00411_settled_f20_l25_s800_g6", _AX_00411_settled_f20_l25_s800_g6)

def _AX_00412_settled_f20_l25_s800_g12() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=800.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00412_settled_f20_l25_s800_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00412_settled_f20_l25_s800_g12", _AX_00412_settled_f20_l25_s800_g12)

def _AX_00413_settled_f20_l25_s800_g40() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=800.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00413_settled_f20_l25_s800_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00413_settled_f20_l25_s800_g40", _AX_00413_settled_f20_l25_s800_g40)

def _AX_00414_settled_f20_l25_s2000_g0() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=2000.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00414_settled_f20_l25_s2000_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00414_settled_f20_l25_s2000_g0", _AX_00414_settled_f20_l25_s2000_g0)

def _AX_00415_settled_f20_l25_s2000_g1() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=2000.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00415_settled_f20_l25_s2000_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00415_settled_f20_l25_s2000_g1", _AX_00415_settled_f20_l25_s2000_g1)

def _AX_00416_settled_f20_l25_s2000_g3() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=2000.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00416_settled_f20_l25_s2000_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00416_settled_f20_l25_s2000_g3", _AX_00416_settled_f20_l25_s2000_g3)

def _AX_00417_settled_f20_l25_s2000_g6() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=2000.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00417_settled_f20_l25_s2000_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00417_settled_f20_l25_s2000_g6", _AX_00417_settled_f20_l25_s2000_g6)

def _AX_00418_settled_f20_l25_s2000_g12() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=2000.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00418_settled_f20_l25_s2000_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00418_settled_f20_l25_s2000_g12", _AX_00418_settled_f20_l25_s2000_g12)

def _AX_00419_settled_f20_l25_s2000_g40() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=25.0,
        switch_ms=2000.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00419_settled_f20_l25_s2000_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00419_settled_f20_l25_s2000_g40", _AX_00419_settled_f20_l25_s2000_g40)

def _AX_00420_settled_f20_l40_s0_g0() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=40.0,
        switch_ms=0.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00420_settled_f20_l40_s0_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00420_settled_f20_l40_s0_g0", _AX_00420_settled_f20_l40_s0_g0)

def _AX_00421_settled_f20_l40_s0_g1() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=40.0,
        switch_ms=0.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00421_settled_f20_l40_s0_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00421_settled_f20_l40_s0_g1", _AX_00421_settled_f20_l40_s0_g1)

def _AX_00422_settled_f20_l40_s0_g3() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=40.0,
        switch_ms=0.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00422_settled_f20_l40_s0_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00422_settled_f20_l40_s0_g3", _AX_00422_settled_f20_l40_s0_g3)

def _AX_00423_settled_f20_l40_s0_g6() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=40.0,
        switch_ms=0.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00423_settled_f20_l40_s0_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00423_settled_f20_l40_s0_g6", _AX_00423_settled_f20_l40_s0_g6)

def _AX_00424_settled_f20_l40_s0_g12() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=40.0,
        switch_ms=0.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00424_settled_f20_l40_s0_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00424_settled_f20_l40_s0_g12", _AX_00424_settled_f20_l40_s0_g12)

def _AX_00425_settled_f20_l40_s0_g40() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=40.0,
        switch_ms=0.0,
        lag_count_1s=40,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(40):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00425_settled_f20_l40_s0_g40",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00425_settled_f20_l40_s0_g40", _AX_00425_settled_f20_l40_s0_g40)

def _AX_00426_settled_f20_l40_s16_g0() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=40.0,
        switch_ms=16.0,
        lag_count_1s=0,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(0):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00426_settled_f20_l40_s16_g0",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00426_settled_f20_l40_s16_g0", _AX_00426_settled_f20_l40_s16_g0)

def _AX_00427_settled_f20_l40_s16_g1() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=40.0,
        switch_ms=16.0,
        lag_count_1s=1,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(1):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00427_settled_f20_l40_s16_g1",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00427_settled_f20_l40_s16_g1", _AX_00427_settled_f20_l40_s16_g1)

def _AX_00428_settled_f20_l40_s16_g3() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=40.0,
        switch_ms=16.0,
        lag_count_1s=3,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(3):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00428_settled_f20_l40_s16_g3",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00428_settled_f20_l40_s16_g3", _AX_00428_settled_f20_l40_s16_g3)

def _AX_00429_settled_f20_l40_s16_g6() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=40.0,
        switch_ms=16.0,
        lag_count_1s=6,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(6):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00429_settled_f20_l40_s16_g6",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00429_settled_f20_l40_s16_g6", _AX_00429_settled_f20_l40_s16_g6)

def _AX_00430_settled_f20_l40_s16_g12() -> dict:
    m = ApexMetrics(
        fps=20.0,
        loop_ms=40.0,
        switch_ms=16.0,
        lag_count_1s=12,
        death_locked=False,
        life_settled=True,
        body_pending=False,
        knife_gate_ms=0,
        ipc_busy=False,
        active_changed=False,
        paint_mismatch=False,
        hud_ok=True,
        frame_ms=50.0,
    )
    tun = AutoTuner()
    import time as _t
    now = _t.time()
    for _i in range(12):
        tun._lag_times.append(now - 0.01 * _i)
    d = tun.decide(m, now=now)
    sc = scorecard(m)
    return {
        "case": "AX_00430_settled_f20_l40_s16_g12",
        "poll_ms": d.poll_ms,
        "action": int(d.action),
        "score": sc.overall,
        "prefer_memory": d.prefer_memory,
        "skip_body": d.skip_body,
        "reasons": list(d.reasons),
    }

_reg("AX_00430_settled_f20_l40_s16_g12", _AX_00430_settled_f20_l40_s16_g12)


def run_all(limit: int | None = None) -> list[dict]:
    out: list[dict] = []
    for i, (name, fn) in enumerate(CASES):
        if limit is not None and i >= limit:
            break
        try:
            out.append(fn())
        except Exception as exc:  # noqa: BLE001
            out.append({"case": name, "error": str(exc)})
    return out


def self_check(limit: int = 300) -> tuple[int, int]:
    rows = run_all(limit=limit)
    err = sum(1 for r in rows if r.get("error"))
    return len(rows), err


def aggregate(limit: int = 500) -> dict:
    rows = [r for r in run_all(limit=limit) if "error" not in r]
    if not rows:
        return {"n": 0}
    polls = [r["poll_ms"] for r in rows]
    scores = [r["score"] for r in rows]
    return {
        "n": len(rows),
        "poll_avg": round(sum(polls) / len(polls), 2),
        "poll_min": min(polls),
        "poll_max": max(polls),
        "score_avg": round(sum(scores) / len(scores), 2),
        "memory_pref_rate": round(
            sum(1 for r in rows if r.get("prefer_memory")) / len(rows), 3,
        ),
    }
