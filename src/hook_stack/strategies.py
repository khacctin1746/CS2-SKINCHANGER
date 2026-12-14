"""Strategy facade — pick inject/apply technique class."""

from __future__ import annotations

from dataclasses import dataclass

from .apc_engine import APC
from .hijack_engine import HIJACK
from .shadow_vmt import SHADOW_VMT
from .types import HookContext, HookTechnique


@dataclass
class StrategyPlan:
    inject_order: list[HookTechnique]
    apply_order: list[HookTechnique]
    notes: list[str]


def plan_production() -> StrategyPlan:
    return StrategyPlan(
        inject_order=[
            HookTechnique.KERNEL_MANUAL_MAP,
            HookTechnique.LOADLIBRARY_APC,
            HookTechnique.USER_MANUAL_MAP,
            HookTechnique.EXTERNAL_SHADOW_VMT,
        ],
        apply_order=[
            HookTechnique.MEMORY_PAINT,       # 0ms
            HookTechnique.FSN_STAGE7_APPLY,   # next frame visual
            HookTechnique.STICKY_FRAMES,
            HookTechnique.GAMEALLOC_ATTR,
        ],
        notes=[
            "THREAD_HIJACK off for apply",
            "INLINE/VEH unsupported",
            "Shadow VMT slots >= 512",
            "Body debounced 3s DM",
        ],
    )


def install_hooks(pm, dll_base: int, dll_path: str, ctx: HookContext | None = None) -> bool:
    ctx = ctx or HookContext()
    APC.note_inject_path()
    # Hijack preflight will deny — intentional
    _ = HIJACK.preflight(ctx, for_apply=True)
    return SHADOW_VMT.install(pm, dll_base, dll_path, ctx)
