"""Apex runtime types — world-class skin apply orchestration."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import IntEnum, IntFlag
from typing import Any


class ApexGoal(IntEnum):
    ZERO_FLASH = 1
    SUB_FRAME_DETECT = 2
    CRASH_FREE = 3
    FPS_NEUTRAL = 4
    INSTANT_PAINT = 5


class ApexSignal(IntFlag):
    NONE = 0
    LOW_FPS = 1 << 0
    HIGH_LOOP = 1 << 1
    LAG_STORM = 1 << 2
    BODY_HOT = 1 << 3
    KNIFE_GATE = 1 << 4
    IPC_BUSY = 1 << 5
    SETTLED = 1 << 6
    SWITCH = 1 << 7
    DEATH = 1 << 8
    TEAM = 1 << 9
    HUD_MISS = 1 << 10
    PAINT_MISS = 1 << 11


class TuneAction(IntEnum):
    KEEP = 0
    SPEED_UP = 1
    SLOW_DOWN = 2
    FORCE_HOT = 3
    FORCE_QUIET = 4
    SKIP_BODY = 5
    PREFER_MEMORY = 6


@dataclass(slots=True)
class ApexMetrics:
    fps: float = -1.0
    frame_ms: float = -1.0
    loop_ms: float = -1.0
    tick_ms: float = -1.0
    lag_count_1s: int = 0
    switch_ms: float = -1.0
    knife_gate_ms: int = 0
    ipc_busy: bool = False
    body_pending: bool = False
    life_settled: bool = False
    death_locked: bool = False
    active_changed: bool = False
    paint_mismatch: bool = False
    hud_ok: bool = True


@dataclass(slots=True)
class ApexDecision:
    action: TuneAction
    poll_ms: int
    signals: ApexSignal
    reasons: list[str] = field(default_factory=list)
    prefer_memory: bool = False
    skip_body: bool = False
    score: float = 0.0  # higher = healthier


@dataclass(slots=True)
class ApexScorecard:
    smoothness: float = 0.0
    stability: float = 0.0
    latency: float = 0.0
    fps_health: float = 0.0
    overall: float = 0.0
    notes: list[str] = field(default_factory=list)


@dataclass
class ApexSample:
    t: float
    metrics: ApexMetrics
    decision: ApexDecision | None = None
    meta: dict[str, Any] = field(default_factory=dict)
