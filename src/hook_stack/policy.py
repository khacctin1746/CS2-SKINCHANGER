"""Policy engine — technique/mode gates, crash-case aware."""

from __future__ import annotations

from .types import (
    PRODUCTION_TECHNIQUES,
    ApplyKind,
    CrashCaseId,
    HookContext,
    HookTechnique,
    IpcMode,
    LifePhase,
    PolicyDecision,
    RiskLevel,
)


def _deny(
    reason: str,
    *,
    case: CrashCaseId | int = 0,
    tech: HookTechnique = HookTechnique.NONE,
    prefer_memory: bool = False,
    coalesce: bool = False,
) -> PolicyDecision:
    return PolicyDecision(
        allow=False,
        technique=tech,
        mode=None,
        risk=RiskLevel.FORBIDDEN,
        reason=reason,
        case_id=int(case),
        prefer_memory=prefer_memory,
        coalesce=coalesce,
    )


def _allow(
    tech: HookTechnique,
    mode: IpcMode | None,
    reason: str,
    *,
    risk: RiskLevel = RiskLevel.SAFE,
    prefer_memory: bool = False,
    coalesce: bool = False,
) -> PolicyDecision:
    return PolicyDecision(
        allow=True,
        technique=tech,
        mode=mode,
        risk=risk,
        reason=reason,
        prefer_memory=prefer_memory,
        coalesce=coalesce,
    )


def technique_allowed(tech: HookTechnique, ctx: HookContext) -> PolicyDecision:
    if tech & (
        HookTechnique.THREAD_HIJACK
        | HookTechnique.CREATE_REMOTE_THREAD
        | HookTechnique.INLINE_TRAMPOLINE
        | HookTechnique.VEH_HOOK
        | HookTechnique.RAW_VMT_SWAP
    ):
        return _deny(
            f"technique {int(tech)} forbidden for apply",
            case=CrashCaseId.C034458_KNIFE_SETMODEL_Q,
            tech=tech,
        )
    if not (ctx.techniques_enabled & tech):
        return _deny(f"technique disabled in profile", tech=tech)
    return _allow(tech, None, "technique ok")


def can_memory_paint(ctx: HookContext) -> PolicyDecision:
    if not ctx.weapon and not ctx.pawn:
        return _deny("no target for memory paint")
    if ctx.phase == LifePhase.LEAVE_MATCH:
        return _deny("leave match — no paint")
    return _allow(
        HookTechnique.MEMORY_PAINT,
        None,
        "memory paint 0ms",
        prefer_memory=True,
    )


def can_ipc(ctx: HookContext, mode: IpcMode) -> PolicyDecision:
    if ctx.dll_ready != 1:
        return _deny("dll not ready", prefer_memory=True)

    if ctx.freeze and mode not in (IpcMode.ATTR_INJECT, IpcMode.ATTR_REMOVE):
        return _deny("freeze blocks mode", case=CrashCaseId.C183830_BODY_AFTER_MODE7)

    if ctx.death_locked and mode not in (IpcMode.ATTR_INJECT, IpcMode.ATTR_REMOVE):
        return _deny("death lock", case=CrashCaseId.C183830_BODY_AFTER_MODE7)

    if ctx.ipc_busy:
        if ctx.ipc_mode in (1, 2, 6, 7) and mode != IpcMode.CLEAR_STICKY:
            return _deny(
                "ipc busy non-preemptable",
                case=CrashCaseId.C185619_CANCEL_MODE2,
                coalesce=True,
                prefer_memory=True,
            )
        if ctx.ipc_mode == 3 and mode in (IpcMode.KNIFE_SETMODEL, IpcMode.KNIFE_INSTANT):
            return _deny("body∩knife", case=CrashCaseId.C192905_BODY_KNIFE)

    if mode == IpcMode.KNIFE_INSTANT:
        return _deny("mode7 disabled", case=CrashCaseId.C033132_MODE7_SAME_FSN)

    if mode in (IpcMode.GUN_UPDATE_SKIN, IpcMode.GUN_INSTANT) and not ctx.hud_ok:
        return _deny("UpdateSkin requires HUD", prefer_memory=True)

    if mode == IpcMode.KNIFE_SETMODEL and ctx.holding_knife and not ctx.hud_ok:
        return _deny(
            "knife SetModel needs HUD when held",
            case=CrashCaseId.C034458_KNIFE_SETMODEL_Q,
        )

    if mode == IpcMode.SET_BODY:
        if ctx.holding_knife:
            return _deny("body while holding knife", case=CrashCaseId.C192905_BODY_KNIFE)
        if ctx.body_age_ms < 3000 and ctx.phase in (
            LifePhase.RESPAWN_UNLOCK,
            LifePhase.SPAWN_LOAD,
            LifePhase.ALIVE,
        ):
            return _deny(
                "body debounce DM",
                case=CrashCaseId.C170931_BODY_SPAM_DM,
                prefer_memory=True,
            )
        if ctx.knife_after_body_ms < 850:
            return _deny("knife quiet after body", case=CrashCaseId.C192905_BODY_KNIFE)

    if ctx.phase == LifePhase.TEAM_CHANGE and mode in (
        IpcMode.KNIFE_SETMODEL,
        IpcMode.KNIFE_INSTANT,
    ):
        if ctx.life_age_ms < 800:
            return _deny("team-change knife quiet", case=CrashCaseId.C184718_TEAM_CHANGE)

    return _allow(HookTechnique.FSN_STAGE7_APPLY, mode, f"ipc mode {int(mode)} ok")


def decide_apply(ctx: HookContext, kind: ApplyKind) -> PolicyDecision:
    mem = can_memory_paint(ctx)
    if kind in (ApplyKind.MEMORY_GUN, ApplyKind.MEMORY_KNIFE, ApplyKind.MEMORY_GLOVE):
        return mem

    mode_map = {
        ApplyKind.IPC_GUN: IpcMode.GUN_INSTANT,
        ApplyKind.IPC_KNIFE: IpcMode.KNIFE_SETMODEL,
        ApplyKind.IPC_BODY: IpcMode.SET_BODY,
        ApplyKind.IPC_ATTR: IpcMode.ATTR_INJECT,
        ApplyKind.STICKY: IpcMode.GUN_UPDATE_SKIN,
    }
    mode = mode_map.get(kind)
    if mode is None:
        return _deny(f"unknown kind {kind}")

    ipc = can_ipc(ctx, mode)
    if not ipc.allow and mem.allow:
        return _allow(
            HookTechnique.MEMORY_PAINT,
            None,
            f"fallback memory ({ipc.reason})",
            prefer_memory=True,
            risk=RiskLevel.CAUTION,
        )
    return ipc


def production_profile() -> HookTechnique:
    return PRODUCTION_TECHNIQUES
