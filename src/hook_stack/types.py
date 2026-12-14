"""Hook stack types — technique classes, IPC modes, life phases."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import IntEnum, IntFlag
from typing import Any


class HookTechnique(IntFlag):
    """Mỗi bit = một class kỹ thuật. Production chỉ bật tập an toàn."""

    NONE = 0
    EXTERNAL_SHADOW_VMT = 1 << 0
    INPROCESS_SHADOW_VMT = 1 << 1
    RAW_VMT_SWAP = 1 << 2
    SPECIAL_USER_APC = 1 << 3
    THREAD_HIJACK = 1 << 4
    CREATE_REMOTE_THREAD = 1 << 5
    KERNEL_MANUAL_MAP = 1 << 6
    USER_MANUAL_MAP = 1 << 7
    LOADLIBRARY_APC = 1 << 8
    INLINE_TRAMPOLINE = 1 << 9
    VEH_HOOK = 1 << 10
    PRESENT_HOOK = 1 << 11
    FSN_STAGE7_APPLY = 1 << 12
    STICKY_FRAMES = 1 << 13
    GAMEALLOC_ATTR = 1 << 14
    MEMORY_PAINT = 1 << 15


PRODUCTION_TECHNIQUES = (
    HookTechnique.EXTERNAL_SHADOW_VMT
    | HookTechnique.SPECIAL_USER_APC
    | HookTechnique.KERNEL_MANUAL_MAP
    | HookTechnique.USER_MANUAL_MAP
    | HookTechnique.LOADLIBRARY_APC
    | HookTechnique.FSN_STAGE7_APPLY
    | HookTechnique.STICKY_FRAMES
    | HookTechnique.GAMEALLOC_ATTR
    | HookTechnique.MEMORY_PAINT
)

FORBIDDEN_FOR_APPLY = (
    HookTechnique.THREAD_HIJACK
    | HookTechnique.CREATE_REMOTE_THREAD
    | HookTechnique.INLINE_TRAMPOLINE
    | HookTechnique.VEH_HOOK
    | HookTechnique.RAW_VMT_SWAP
)


class IpcMode(IntEnum):
    REGEN = 0
    KNIFE_SETMODEL = 1
    GUN_UPDATE_SKIN = 2
    SET_BODY = 3
    ATTR_INJECT = 4
    ATTR_REMOVE = 5
    GUN_INSTANT = 6
    KNIFE_INSTANT = 7
    SOFT_MESH = 8
    CLEAR_STICKY = 9
    NOP_HEARTBEAT = 10


class LifePhase(IntEnum):
    BOOT = 0
    MENU = 1
    INTO_MATCH = 2
    ALIVE = 3
    DEATH_LOCK = 4
    SPECTATOR = 5
    RESPAWN_UNLOCK = 6
    SPAWN_LOAD = 7
    SETTLED = 8
    TEAM_CHANGE = 9
    LEAVE_MATCH = 10
    FAULT_QUIET = 11


class ApplyKind(IntEnum):
    MEMORY_GUN = 1
    MEMORY_KNIFE = 2
    MEMORY_GLOVE = 3
    IPC_GUN = 4
    IPC_KNIFE = 5
    IPC_BODY = 6
    IPC_ATTR = 7
    STICKY = 8


class RiskLevel(IntEnum):
    SAFE = 0
    CAUTION = 1
    DANGEROUS = 2
    FORBIDDEN = 3


class CrashCaseId(IntEnum):
    C051404_VMT_SHORT_SCAN = 51404
    C034458_KNIFE_SETMODEL_Q = 34458
    C033132_MODE7_SAME_FSN = 33132
    C185619_CANCEL_MODE2 = 185619
    C192905_BODY_KNIFE = 192905
    C183830_BODY_AFTER_MODE7 = 183830
    C184718_TEAM_CHANGE = 184718
    C002340_CLEAR_STICKY_MODE6 = 2340
    C170931_BODY_SPAM_DM = 170931


@dataclass(slots=True)
class HookContext:
    phase: LifePhase = LifePhase.BOOT
    hp: int = 0
    team: int = 0
    in_match: bool = False
    death_locked: bool = False
    freeze: bool = False
    ipc_busy: bool = False
    ipc_mode: int = 0
    holding_knife: bool = False
    hud_ok: bool = False
    pawn: int = 0
    weapon: int = 0
    life_age_ms: int = 0
    body_age_ms: int = 10**9
    knife_after_body_ms: int = 10**9
    dll_ready: int = 0
    techniques_enabled: HookTechnique = PRODUCTION_TECHNIQUES


@dataclass(slots=True)
class PolicyDecision:
    allow: bool
    technique: HookTechnique
    mode: IpcMode | None
    risk: RiskLevel
    reason: str
    case_id: int = 0
    coalesce: bool = False
    prefer_memory: bool = False


@dataclass(slots=True)
class LatencySample:
    name: str
    start_ns: int
    end_ns: int = 0
    ok: bool = True
    meta: dict[str, Any] = field(default_factory=dict)

    @property
    def ms(self) -> float:
        if self.end_ns <= self.start_ns:
            return 0.0
        return (self.end_ns - self.start_ns) / 1_000_000.0
