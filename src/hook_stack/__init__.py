"""Pro hook stack — shadow VMT, APC, hijack(gated), FSN scheduler, 0ms paint.

Production apply path:
  memory paint (0ms) → FSN stage-7 IPC → sticky frames
Never: thread hijack / CRT / inline for SetModel/UpdateSkin/Body.
"""

from .fast_paint import ctx_from_nerv, paint_gun_sync, paint_knife_sync
from .fsn_scheduler import SCHEDULER, FsnScheduler
from .hijack_engine import HIJACK, HijackEngine
from .integrity import WATCH
from .policy import can_ipc, can_memory_paint, decide_apply, production_profile
from .shadow_vmt import SHADOW_VMT, ShadowVmtEngine
from .strategies import install_hooks, plan_production
from .telemetry import TELEMETRY
from .types import (
    ApplyKind,
    HookContext,
    HookTechnique,
    IpcMode,
    LifePhase,
    PolicyDecision,
)

__all__ = [
    "ApplyKind",
    "HookContext",
    "HookTechnique",
    "IpcMode",
    "LifePhase",
    "PolicyDecision",
    "SCHEDULER",
    "FsnScheduler",
    "HIJACK",
    "HijackEngine",
    "SHADOW_VMT",
    "ShadowVmtEngine",
    "TELEMETRY",
    "WATCH",
    "can_ipc",
    "can_memory_paint",
    "ctx_from_nerv",
    "decide_apply",
    "install_hooks",
    "paint_gun_sync",
    "paint_knife_sync",
    "plan_production",
    "production_profile",
]
