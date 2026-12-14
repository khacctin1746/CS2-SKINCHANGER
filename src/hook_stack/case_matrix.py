"""Auto-generated multi-case matrix for hook policy (DO NOT hand-edit).

Each CASE_* is an executable scenario: build HookContext → decide_apply/can_ipc.
Used by tests and runtime self-check.
"""

from __future__ import annotations

from .policy import can_ipc, decide_apply
from .types import ApplyKind, HookContext, IpcMode, LifePhase

CASES: list[tuple[str, callable]] = []


def _reg(name: str, fn):
    CASES.append((name, fn))
    return fn


def _CASE_00000_BOOT_REGEN_death_locked1_b0_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00000_BOOT_REGEN_death_locked1_b0_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00000_BOOT_REGEN_death_locked1_b0_ba0", _CASE_00000_BOOT_REGEN_death_locked1_b0_ba0)

def _CASE_00003_BOOT_REGEN_death_locked1_b0_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00003_BOOT_REGEN_death_locked1_b0_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00003_BOOT_REGEN_death_locked1_b0_ba2999", _CASE_00003_BOOT_REGEN_death_locked1_b0_ba2999)

def _CASE_00006_BOOT_REGEN_death_locked1_b1_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00006_BOOT_REGEN_death_locked1_b1_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00006_BOOT_REGEN_death_locked1_b1_ba0", _CASE_00006_BOOT_REGEN_death_locked1_b1_ba0)

def _CASE_00009_BOOT_REGEN_death_locked1_b1_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00009_BOOT_REGEN_death_locked1_b1_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00009_BOOT_REGEN_death_locked1_b1_ba2999", _CASE_00009_BOOT_REGEN_death_locked1_b1_ba2999)

def _CASE_00012_BOOT_REGEN_death_locked1_b2_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00012_BOOT_REGEN_death_locked1_b2_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00012_BOOT_REGEN_death_locked1_b2_ba0", _CASE_00012_BOOT_REGEN_death_locked1_b2_ba0)

def _CASE_00015_BOOT_REGEN_death_locked1_b2_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00015_BOOT_REGEN_death_locked1_b2_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00015_BOOT_REGEN_death_locked1_b2_ba2999", _CASE_00015_BOOT_REGEN_death_locked1_b2_ba2999)

def _CASE_00018_BOOT_REGEN_death_locked1_b3_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00018_BOOT_REGEN_death_locked1_b3_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00018_BOOT_REGEN_death_locked1_b3_ba0", _CASE_00018_BOOT_REGEN_death_locked1_b3_ba0)

def _CASE_00021_BOOT_REGEN_death_locked1_b3_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00021_BOOT_REGEN_death_locked1_b3_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00021_BOOT_REGEN_death_locked1_b3_ba2999", _CASE_00021_BOOT_REGEN_death_locked1_b3_ba2999)

def _CASE_00024_BOOT_REGEN_death_locked1_b6_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00024_BOOT_REGEN_death_locked1_b6_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00024_BOOT_REGEN_death_locked1_b6_ba0", _CASE_00024_BOOT_REGEN_death_locked1_b6_ba0)

def _CASE_00027_BOOT_REGEN_death_locked1_b6_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00027_BOOT_REGEN_death_locked1_b6_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00027_BOOT_REGEN_death_locked1_b6_ba2999", _CASE_00027_BOOT_REGEN_death_locked1_b6_ba2999)

def _CASE_00030_BOOT_REGEN_death_locked1_b7_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00030_BOOT_REGEN_death_locked1_b7_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00030_BOOT_REGEN_death_locked1_b7_ba0", _CASE_00030_BOOT_REGEN_death_locked1_b7_ba0)

def _CASE_00033_BOOT_REGEN_death_locked1_b7_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00033_BOOT_REGEN_death_locked1_b7_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00033_BOOT_REGEN_death_locked1_b7_ba2999", _CASE_00033_BOOT_REGEN_death_locked1_b7_ba2999)

def _CASE_00036_BOOT_REGEN_death_locked0_b0_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00036_BOOT_REGEN_death_locked0_b0_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00036_BOOT_REGEN_death_locked0_b0_ba0", _CASE_00036_BOOT_REGEN_death_locked0_b0_ba0)

def _CASE_00039_BOOT_REGEN_death_locked0_b0_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00039_BOOT_REGEN_death_locked0_b0_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00039_BOOT_REGEN_death_locked0_b0_ba2999", _CASE_00039_BOOT_REGEN_death_locked0_b0_ba2999)

def _CASE_00042_BOOT_REGEN_death_locked0_b1_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00042_BOOT_REGEN_death_locked0_b1_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00042_BOOT_REGEN_death_locked0_b1_ba0", _CASE_00042_BOOT_REGEN_death_locked0_b1_ba0)

def _CASE_00045_BOOT_REGEN_death_locked0_b1_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00045_BOOT_REGEN_death_locked0_b1_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00045_BOOT_REGEN_death_locked0_b1_ba2999", _CASE_00045_BOOT_REGEN_death_locked0_b1_ba2999)

def _CASE_00048_BOOT_REGEN_death_locked0_b2_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00048_BOOT_REGEN_death_locked0_b2_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00048_BOOT_REGEN_death_locked0_b2_ba0", _CASE_00048_BOOT_REGEN_death_locked0_b2_ba0)

def _CASE_00051_BOOT_REGEN_death_locked0_b2_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00051_BOOT_REGEN_death_locked0_b2_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00051_BOOT_REGEN_death_locked0_b2_ba2999", _CASE_00051_BOOT_REGEN_death_locked0_b2_ba2999)

def _CASE_00054_BOOT_REGEN_death_locked0_b3_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00054_BOOT_REGEN_death_locked0_b3_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00054_BOOT_REGEN_death_locked0_b3_ba0", _CASE_00054_BOOT_REGEN_death_locked0_b3_ba0)

def _CASE_00057_BOOT_REGEN_death_locked0_b3_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00057_BOOT_REGEN_death_locked0_b3_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00057_BOOT_REGEN_death_locked0_b3_ba2999", _CASE_00057_BOOT_REGEN_death_locked0_b3_ba2999)

def _CASE_00060_BOOT_REGEN_death_locked0_b6_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00060_BOOT_REGEN_death_locked0_b6_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00060_BOOT_REGEN_death_locked0_b6_ba0", _CASE_00060_BOOT_REGEN_death_locked0_b6_ba0)

def _CASE_00063_BOOT_REGEN_death_locked0_b6_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00063_BOOT_REGEN_death_locked0_b6_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00063_BOOT_REGEN_death_locked0_b6_ba2999", _CASE_00063_BOOT_REGEN_death_locked0_b6_ba2999)

def _CASE_00066_BOOT_REGEN_death_locked0_b7_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00066_BOOT_REGEN_death_locked0_b7_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00066_BOOT_REGEN_death_locked0_b7_ba0", _CASE_00066_BOOT_REGEN_death_locked0_b7_ba0)

def _CASE_00069_BOOT_REGEN_death_locked0_b7_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00069_BOOT_REGEN_death_locked0_b7_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00069_BOOT_REGEN_death_locked0_b7_ba2999", _CASE_00069_BOOT_REGEN_death_locked0_b7_ba2999)

def _CASE_00072_BOOT_REGEN_freeze1_b0_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00072_BOOT_REGEN_freeze1_b0_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00072_BOOT_REGEN_freeze1_b0_ba0", _CASE_00072_BOOT_REGEN_freeze1_b0_ba0)

def _CASE_00075_BOOT_REGEN_freeze1_b0_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00075_BOOT_REGEN_freeze1_b0_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00075_BOOT_REGEN_freeze1_b0_ba2999", _CASE_00075_BOOT_REGEN_freeze1_b0_ba2999)

def _CASE_00078_BOOT_REGEN_freeze1_b1_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00078_BOOT_REGEN_freeze1_b1_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00078_BOOT_REGEN_freeze1_b1_ba0", _CASE_00078_BOOT_REGEN_freeze1_b1_ba0)

def _CASE_00081_BOOT_REGEN_freeze1_b1_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00081_BOOT_REGEN_freeze1_b1_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00081_BOOT_REGEN_freeze1_b1_ba2999", _CASE_00081_BOOT_REGEN_freeze1_b1_ba2999)

def _CASE_00084_BOOT_REGEN_freeze1_b2_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00084_BOOT_REGEN_freeze1_b2_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00084_BOOT_REGEN_freeze1_b2_ba0", _CASE_00084_BOOT_REGEN_freeze1_b2_ba0)

def _CASE_00087_BOOT_REGEN_freeze1_b2_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00087_BOOT_REGEN_freeze1_b2_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00087_BOOT_REGEN_freeze1_b2_ba2999", _CASE_00087_BOOT_REGEN_freeze1_b2_ba2999)

def _CASE_00090_BOOT_REGEN_freeze1_b3_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00090_BOOT_REGEN_freeze1_b3_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00090_BOOT_REGEN_freeze1_b3_ba0", _CASE_00090_BOOT_REGEN_freeze1_b3_ba0)

def _CASE_00093_BOOT_REGEN_freeze1_b3_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00093_BOOT_REGEN_freeze1_b3_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00093_BOOT_REGEN_freeze1_b3_ba2999", _CASE_00093_BOOT_REGEN_freeze1_b3_ba2999)

def _CASE_00096_BOOT_REGEN_freeze1_b6_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00096_BOOT_REGEN_freeze1_b6_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00096_BOOT_REGEN_freeze1_b6_ba0", _CASE_00096_BOOT_REGEN_freeze1_b6_ba0)

def _CASE_00099_BOOT_REGEN_freeze1_b6_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00099_BOOT_REGEN_freeze1_b6_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00099_BOOT_REGEN_freeze1_b6_ba2999", _CASE_00099_BOOT_REGEN_freeze1_b6_ba2999)

def _CASE_00102_BOOT_REGEN_freeze1_b7_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00102_BOOT_REGEN_freeze1_b7_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00102_BOOT_REGEN_freeze1_b7_ba0", _CASE_00102_BOOT_REGEN_freeze1_b7_ba0)

def _CASE_00105_BOOT_REGEN_freeze1_b7_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00105_BOOT_REGEN_freeze1_b7_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00105_BOOT_REGEN_freeze1_b7_ba2999", _CASE_00105_BOOT_REGEN_freeze1_b7_ba2999)

def _CASE_00108_BOOT_REGEN_freeze0_b0_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00108_BOOT_REGEN_freeze0_b0_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00108_BOOT_REGEN_freeze0_b0_ba0", _CASE_00108_BOOT_REGEN_freeze0_b0_ba0)

def _CASE_00111_BOOT_REGEN_freeze0_b0_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00111_BOOT_REGEN_freeze0_b0_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00111_BOOT_REGEN_freeze0_b0_ba2999", _CASE_00111_BOOT_REGEN_freeze0_b0_ba2999)

def _CASE_00114_BOOT_REGEN_freeze0_b1_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00114_BOOT_REGEN_freeze0_b1_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00114_BOOT_REGEN_freeze0_b1_ba0", _CASE_00114_BOOT_REGEN_freeze0_b1_ba0)

def _CASE_00117_BOOT_REGEN_freeze0_b1_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00117_BOOT_REGEN_freeze0_b1_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00117_BOOT_REGEN_freeze0_b1_ba2999", _CASE_00117_BOOT_REGEN_freeze0_b1_ba2999)

def _CASE_00120_BOOT_REGEN_freeze0_b2_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00120_BOOT_REGEN_freeze0_b2_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00120_BOOT_REGEN_freeze0_b2_ba0", _CASE_00120_BOOT_REGEN_freeze0_b2_ba0)

def _CASE_00123_BOOT_REGEN_freeze0_b2_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00123_BOOT_REGEN_freeze0_b2_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00123_BOOT_REGEN_freeze0_b2_ba2999", _CASE_00123_BOOT_REGEN_freeze0_b2_ba2999)

def _CASE_00126_BOOT_REGEN_freeze0_b3_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00126_BOOT_REGEN_freeze0_b3_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00126_BOOT_REGEN_freeze0_b3_ba0", _CASE_00126_BOOT_REGEN_freeze0_b3_ba0)

def _CASE_00129_BOOT_REGEN_freeze0_b3_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00129_BOOT_REGEN_freeze0_b3_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00129_BOOT_REGEN_freeze0_b3_ba2999", _CASE_00129_BOOT_REGEN_freeze0_b3_ba2999)

def _CASE_00132_BOOT_REGEN_freeze0_b6_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00132_BOOT_REGEN_freeze0_b6_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00132_BOOT_REGEN_freeze0_b6_ba0", _CASE_00132_BOOT_REGEN_freeze0_b6_ba0)

def _CASE_00135_BOOT_REGEN_freeze0_b6_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00135_BOOT_REGEN_freeze0_b6_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00135_BOOT_REGEN_freeze0_b6_ba2999", _CASE_00135_BOOT_REGEN_freeze0_b6_ba2999)

def _CASE_00138_BOOT_REGEN_freeze0_b7_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00138_BOOT_REGEN_freeze0_b7_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00138_BOOT_REGEN_freeze0_b7_ba0", _CASE_00138_BOOT_REGEN_freeze0_b7_ba0)

def _CASE_00141_BOOT_REGEN_freeze0_b7_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00141_BOOT_REGEN_freeze0_b7_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00141_BOOT_REGEN_freeze0_b7_ba2999", _CASE_00141_BOOT_REGEN_freeze0_b7_ba2999)

def _CASE_00144_BOOT_REGEN_ipc_busy1_b0_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00144_BOOT_REGEN_ipc_busy1_b0_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00144_BOOT_REGEN_ipc_busy1_b0_ba0", _CASE_00144_BOOT_REGEN_ipc_busy1_b0_ba0)

def _CASE_00147_BOOT_REGEN_ipc_busy1_b0_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00147_BOOT_REGEN_ipc_busy1_b0_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00147_BOOT_REGEN_ipc_busy1_b0_ba2999", _CASE_00147_BOOT_REGEN_ipc_busy1_b0_ba2999)

def _CASE_00150_BOOT_REGEN_ipc_busy1_b1_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00150_BOOT_REGEN_ipc_busy1_b1_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00150_BOOT_REGEN_ipc_busy1_b1_ba0", _CASE_00150_BOOT_REGEN_ipc_busy1_b1_ba0)

def _CASE_00153_BOOT_REGEN_ipc_busy1_b1_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00153_BOOT_REGEN_ipc_busy1_b1_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00153_BOOT_REGEN_ipc_busy1_b1_ba2999", _CASE_00153_BOOT_REGEN_ipc_busy1_b1_ba2999)

def _CASE_00156_BOOT_REGEN_ipc_busy1_b2_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00156_BOOT_REGEN_ipc_busy1_b2_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00156_BOOT_REGEN_ipc_busy1_b2_ba0", _CASE_00156_BOOT_REGEN_ipc_busy1_b2_ba0)

def _CASE_00159_BOOT_REGEN_ipc_busy1_b2_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00159_BOOT_REGEN_ipc_busy1_b2_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00159_BOOT_REGEN_ipc_busy1_b2_ba2999", _CASE_00159_BOOT_REGEN_ipc_busy1_b2_ba2999)

def _CASE_00162_BOOT_REGEN_ipc_busy1_b3_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00162_BOOT_REGEN_ipc_busy1_b3_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00162_BOOT_REGEN_ipc_busy1_b3_ba0", _CASE_00162_BOOT_REGEN_ipc_busy1_b3_ba0)

def _CASE_00165_BOOT_REGEN_ipc_busy1_b3_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00165_BOOT_REGEN_ipc_busy1_b3_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00165_BOOT_REGEN_ipc_busy1_b3_ba2999", _CASE_00165_BOOT_REGEN_ipc_busy1_b3_ba2999)

def _CASE_00168_BOOT_REGEN_ipc_busy1_b6_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00168_BOOT_REGEN_ipc_busy1_b6_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00168_BOOT_REGEN_ipc_busy1_b6_ba0", _CASE_00168_BOOT_REGEN_ipc_busy1_b6_ba0)

def _CASE_00171_BOOT_REGEN_ipc_busy1_b6_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00171_BOOT_REGEN_ipc_busy1_b6_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00171_BOOT_REGEN_ipc_busy1_b6_ba2999", _CASE_00171_BOOT_REGEN_ipc_busy1_b6_ba2999)

def _CASE_00174_BOOT_REGEN_ipc_busy1_b7_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00174_BOOT_REGEN_ipc_busy1_b7_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00174_BOOT_REGEN_ipc_busy1_b7_ba0", _CASE_00174_BOOT_REGEN_ipc_busy1_b7_ba0)

def _CASE_00177_BOOT_REGEN_ipc_busy1_b7_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00177_BOOT_REGEN_ipc_busy1_b7_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00177_BOOT_REGEN_ipc_busy1_b7_ba2999", _CASE_00177_BOOT_REGEN_ipc_busy1_b7_ba2999)

def _CASE_00180_BOOT_REGEN_ipc_busy0_b0_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00180_BOOT_REGEN_ipc_busy0_b0_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00180_BOOT_REGEN_ipc_busy0_b0_ba0", _CASE_00180_BOOT_REGEN_ipc_busy0_b0_ba0)

def _CASE_00183_BOOT_REGEN_ipc_busy0_b0_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00183_BOOT_REGEN_ipc_busy0_b0_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00183_BOOT_REGEN_ipc_busy0_b0_ba2999", _CASE_00183_BOOT_REGEN_ipc_busy0_b0_ba2999)

def _CASE_00186_BOOT_REGEN_ipc_busy0_b1_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00186_BOOT_REGEN_ipc_busy0_b1_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00186_BOOT_REGEN_ipc_busy0_b1_ba0", _CASE_00186_BOOT_REGEN_ipc_busy0_b1_ba0)

def _CASE_00189_BOOT_REGEN_ipc_busy0_b1_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00189_BOOT_REGEN_ipc_busy0_b1_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00189_BOOT_REGEN_ipc_busy0_b1_ba2999", _CASE_00189_BOOT_REGEN_ipc_busy0_b1_ba2999)

def _CASE_00192_BOOT_REGEN_ipc_busy0_b2_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00192_BOOT_REGEN_ipc_busy0_b2_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00192_BOOT_REGEN_ipc_busy0_b2_ba0", _CASE_00192_BOOT_REGEN_ipc_busy0_b2_ba0)

def _CASE_00195_BOOT_REGEN_ipc_busy0_b2_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00195_BOOT_REGEN_ipc_busy0_b2_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00195_BOOT_REGEN_ipc_busy0_b2_ba2999", _CASE_00195_BOOT_REGEN_ipc_busy0_b2_ba2999)

def _CASE_00198_BOOT_REGEN_ipc_busy0_b3_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00198_BOOT_REGEN_ipc_busy0_b3_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00198_BOOT_REGEN_ipc_busy0_b3_ba0", _CASE_00198_BOOT_REGEN_ipc_busy0_b3_ba0)

def _CASE_00201_BOOT_REGEN_ipc_busy0_b3_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00201_BOOT_REGEN_ipc_busy0_b3_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00201_BOOT_REGEN_ipc_busy0_b3_ba2999", _CASE_00201_BOOT_REGEN_ipc_busy0_b3_ba2999)

def _CASE_00204_BOOT_REGEN_ipc_busy0_b6_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00204_BOOT_REGEN_ipc_busy0_b6_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00204_BOOT_REGEN_ipc_busy0_b6_ba0", _CASE_00204_BOOT_REGEN_ipc_busy0_b6_ba0)

def _CASE_00207_BOOT_REGEN_ipc_busy0_b6_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00207_BOOT_REGEN_ipc_busy0_b6_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00207_BOOT_REGEN_ipc_busy0_b6_ba2999", _CASE_00207_BOOT_REGEN_ipc_busy0_b6_ba2999)

def _CASE_00210_BOOT_REGEN_ipc_busy0_b7_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00210_BOOT_REGEN_ipc_busy0_b7_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00210_BOOT_REGEN_ipc_busy0_b7_ba0", _CASE_00210_BOOT_REGEN_ipc_busy0_b7_ba0)

def _CASE_00213_BOOT_REGEN_ipc_busy0_b7_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00213_BOOT_REGEN_ipc_busy0_b7_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00213_BOOT_REGEN_ipc_busy0_b7_ba2999", _CASE_00213_BOOT_REGEN_ipc_busy0_b7_ba2999)

def _CASE_00216_BOOT_REGEN_holding_knife1_b0_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00216_BOOT_REGEN_holding_knife1_b0_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00216_BOOT_REGEN_holding_knife1_b0_ba0", _CASE_00216_BOOT_REGEN_holding_knife1_b0_ba0)

def _CASE_00219_BOOT_REGEN_holding_knife1_b0_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00219_BOOT_REGEN_holding_knife1_b0_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00219_BOOT_REGEN_holding_knife1_b0_ba2999", _CASE_00219_BOOT_REGEN_holding_knife1_b0_ba2999)

def _CASE_00222_BOOT_REGEN_holding_knife1_b1_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00222_BOOT_REGEN_holding_knife1_b1_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00222_BOOT_REGEN_holding_knife1_b1_ba0", _CASE_00222_BOOT_REGEN_holding_knife1_b1_ba0)

def _CASE_00225_BOOT_REGEN_holding_knife1_b1_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00225_BOOT_REGEN_holding_knife1_b1_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00225_BOOT_REGEN_holding_knife1_b1_ba2999", _CASE_00225_BOOT_REGEN_holding_knife1_b1_ba2999)

def _CASE_00228_BOOT_REGEN_holding_knife1_b2_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00228_BOOT_REGEN_holding_knife1_b2_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00228_BOOT_REGEN_holding_knife1_b2_ba0", _CASE_00228_BOOT_REGEN_holding_knife1_b2_ba0)

def _CASE_00231_BOOT_REGEN_holding_knife1_b2_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00231_BOOT_REGEN_holding_knife1_b2_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00231_BOOT_REGEN_holding_knife1_b2_ba2999", _CASE_00231_BOOT_REGEN_holding_knife1_b2_ba2999)

def _CASE_00234_BOOT_REGEN_holding_knife1_b3_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00234_BOOT_REGEN_holding_knife1_b3_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00234_BOOT_REGEN_holding_knife1_b3_ba0", _CASE_00234_BOOT_REGEN_holding_knife1_b3_ba0)

def _CASE_00237_BOOT_REGEN_holding_knife1_b3_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00237_BOOT_REGEN_holding_knife1_b3_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00237_BOOT_REGEN_holding_knife1_b3_ba2999", _CASE_00237_BOOT_REGEN_holding_knife1_b3_ba2999)

def _CASE_00240_BOOT_REGEN_holding_knife1_b6_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00240_BOOT_REGEN_holding_knife1_b6_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00240_BOOT_REGEN_holding_knife1_b6_ba0", _CASE_00240_BOOT_REGEN_holding_knife1_b6_ba0)

def _CASE_00243_BOOT_REGEN_holding_knife1_b6_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00243_BOOT_REGEN_holding_knife1_b6_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00243_BOOT_REGEN_holding_knife1_b6_ba2999", _CASE_00243_BOOT_REGEN_holding_knife1_b6_ba2999)

def _CASE_00246_BOOT_REGEN_holding_knife1_b7_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00246_BOOT_REGEN_holding_knife1_b7_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00246_BOOT_REGEN_holding_knife1_b7_ba0", _CASE_00246_BOOT_REGEN_holding_knife1_b7_ba0)

def _CASE_00249_BOOT_REGEN_holding_knife1_b7_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00249_BOOT_REGEN_holding_knife1_b7_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00249_BOOT_REGEN_holding_knife1_b7_ba2999", _CASE_00249_BOOT_REGEN_holding_knife1_b7_ba2999)

def _CASE_00252_BOOT_REGEN_holding_knife0_b0_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00252_BOOT_REGEN_holding_knife0_b0_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00252_BOOT_REGEN_holding_knife0_b0_ba0", _CASE_00252_BOOT_REGEN_holding_knife0_b0_ba0)

def _CASE_00255_BOOT_REGEN_holding_knife0_b0_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00255_BOOT_REGEN_holding_knife0_b0_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00255_BOOT_REGEN_holding_knife0_b0_ba2999", _CASE_00255_BOOT_REGEN_holding_knife0_b0_ba2999)

def _CASE_00258_BOOT_REGEN_holding_knife0_b1_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00258_BOOT_REGEN_holding_knife0_b1_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00258_BOOT_REGEN_holding_knife0_b1_ba0", _CASE_00258_BOOT_REGEN_holding_knife0_b1_ba0)

def _CASE_00261_BOOT_REGEN_holding_knife0_b1_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00261_BOOT_REGEN_holding_knife0_b1_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00261_BOOT_REGEN_holding_knife0_b1_ba2999", _CASE_00261_BOOT_REGEN_holding_knife0_b1_ba2999)

def _CASE_00264_BOOT_REGEN_holding_knife0_b2_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00264_BOOT_REGEN_holding_knife0_b2_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00264_BOOT_REGEN_holding_knife0_b2_ba0", _CASE_00264_BOOT_REGEN_holding_knife0_b2_ba0)

def _CASE_00267_BOOT_REGEN_holding_knife0_b2_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00267_BOOT_REGEN_holding_knife0_b2_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00267_BOOT_REGEN_holding_knife0_b2_ba2999", _CASE_00267_BOOT_REGEN_holding_knife0_b2_ba2999)

def _CASE_00270_BOOT_REGEN_holding_knife0_b3_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00270_BOOT_REGEN_holding_knife0_b3_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00270_BOOT_REGEN_holding_knife0_b3_ba0", _CASE_00270_BOOT_REGEN_holding_knife0_b3_ba0)

def _CASE_00273_BOOT_REGEN_holding_knife0_b3_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00273_BOOT_REGEN_holding_knife0_b3_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00273_BOOT_REGEN_holding_knife0_b3_ba2999", _CASE_00273_BOOT_REGEN_holding_knife0_b3_ba2999)

def _CASE_00276_BOOT_REGEN_holding_knife0_b6_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00276_BOOT_REGEN_holding_knife0_b6_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00276_BOOT_REGEN_holding_knife0_b6_ba0", _CASE_00276_BOOT_REGEN_holding_knife0_b6_ba0)

def _CASE_00279_BOOT_REGEN_holding_knife0_b6_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00279_BOOT_REGEN_holding_knife0_b6_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00279_BOOT_REGEN_holding_knife0_b6_ba2999", _CASE_00279_BOOT_REGEN_holding_knife0_b6_ba2999)

def _CASE_00282_BOOT_REGEN_holding_knife0_b7_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00282_BOOT_REGEN_holding_knife0_b7_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00282_BOOT_REGEN_holding_knife0_b7_ba0", _CASE_00282_BOOT_REGEN_holding_knife0_b7_ba0)

def _CASE_00285_BOOT_REGEN_holding_knife0_b7_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00285_BOOT_REGEN_holding_knife0_b7_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00285_BOOT_REGEN_holding_knife0_b7_ba2999", _CASE_00285_BOOT_REGEN_holding_knife0_b7_ba2999)

def _CASE_00288_BOOT_REGEN_hud_ok1_b0_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00288_BOOT_REGEN_hud_ok1_b0_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00288_BOOT_REGEN_hud_ok1_b0_ba0", _CASE_00288_BOOT_REGEN_hud_ok1_b0_ba0)

def _CASE_00291_BOOT_REGEN_hud_ok1_b0_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00291_BOOT_REGEN_hud_ok1_b0_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00291_BOOT_REGEN_hud_ok1_b0_ba2999", _CASE_00291_BOOT_REGEN_hud_ok1_b0_ba2999)

def _CASE_00294_BOOT_REGEN_hud_ok1_b1_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00294_BOOT_REGEN_hud_ok1_b1_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00294_BOOT_REGEN_hud_ok1_b1_ba0", _CASE_00294_BOOT_REGEN_hud_ok1_b1_ba0)

def _CASE_00297_BOOT_REGEN_hud_ok1_b1_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00297_BOOT_REGEN_hud_ok1_b1_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00297_BOOT_REGEN_hud_ok1_b1_ba2999", _CASE_00297_BOOT_REGEN_hud_ok1_b1_ba2999)

def _CASE_00300_BOOT_REGEN_hud_ok1_b2_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00300_BOOT_REGEN_hud_ok1_b2_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00300_BOOT_REGEN_hud_ok1_b2_ba0", _CASE_00300_BOOT_REGEN_hud_ok1_b2_ba0)

def _CASE_00303_BOOT_REGEN_hud_ok1_b2_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00303_BOOT_REGEN_hud_ok1_b2_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00303_BOOT_REGEN_hud_ok1_b2_ba2999", _CASE_00303_BOOT_REGEN_hud_ok1_b2_ba2999)

def _CASE_00306_BOOT_REGEN_hud_ok1_b3_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00306_BOOT_REGEN_hud_ok1_b3_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00306_BOOT_REGEN_hud_ok1_b3_ba0", _CASE_00306_BOOT_REGEN_hud_ok1_b3_ba0)

def _CASE_00309_BOOT_REGEN_hud_ok1_b3_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00309_BOOT_REGEN_hud_ok1_b3_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00309_BOOT_REGEN_hud_ok1_b3_ba2999", _CASE_00309_BOOT_REGEN_hud_ok1_b3_ba2999)

def _CASE_00312_BOOT_REGEN_hud_ok1_b6_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00312_BOOT_REGEN_hud_ok1_b6_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00312_BOOT_REGEN_hud_ok1_b6_ba0", _CASE_00312_BOOT_REGEN_hud_ok1_b6_ba0)

def _CASE_00315_BOOT_REGEN_hud_ok1_b6_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00315_BOOT_REGEN_hud_ok1_b6_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00315_BOOT_REGEN_hud_ok1_b6_ba2999", _CASE_00315_BOOT_REGEN_hud_ok1_b6_ba2999)

def _CASE_00318_BOOT_REGEN_hud_ok1_b7_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00318_BOOT_REGEN_hud_ok1_b7_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00318_BOOT_REGEN_hud_ok1_b7_ba0", _CASE_00318_BOOT_REGEN_hud_ok1_b7_ba0)

def _CASE_00321_BOOT_REGEN_hud_ok1_b7_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00321_BOOT_REGEN_hud_ok1_b7_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00321_BOOT_REGEN_hud_ok1_b7_ba2999", _CASE_00321_BOOT_REGEN_hud_ok1_b7_ba2999)

def _CASE_00324_BOOT_REGEN_hud_ok0_b0_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=False,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00324_BOOT_REGEN_hud_ok0_b0_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00324_BOOT_REGEN_hud_ok0_b0_ba0", _CASE_00324_BOOT_REGEN_hud_ok0_b0_ba0)

def _CASE_00327_BOOT_REGEN_hud_ok0_b0_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=False,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00327_BOOT_REGEN_hud_ok0_b0_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00327_BOOT_REGEN_hud_ok0_b0_ba2999", _CASE_00327_BOOT_REGEN_hud_ok0_b0_ba2999)

def _CASE_00330_BOOT_REGEN_hud_ok0_b1_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=False,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00330_BOOT_REGEN_hud_ok0_b1_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00330_BOOT_REGEN_hud_ok0_b1_ba0", _CASE_00330_BOOT_REGEN_hud_ok0_b1_ba0)

def _CASE_00333_BOOT_REGEN_hud_ok0_b1_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=False,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00333_BOOT_REGEN_hud_ok0_b1_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00333_BOOT_REGEN_hud_ok0_b1_ba2999", _CASE_00333_BOOT_REGEN_hud_ok0_b1_ba2999)

def _CASE_00336_BOOT_REGEN_hud_ok0_b2_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=False,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00336_BOOT_REGEN_hud_ok0_b2_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00336_BOOT_REGEN_hud_ok0_b2_ba0", _CASE_00336_BOOT_REGEN_hud_ok0_b2_ba0)

def _CASE_00339_BOOT_REGEN_hud_ok0_b2_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=False,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00339_BOOT_REGEN_hud_ok0_b2_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00339_BOOT_REGEN_hud_ok0_b2_ba2999", _CASE_00339_BOOT_REGEN_hud_ok0_b2_ba2999)

def _CASE_00342_BOOT_REGEN_hud_ok0_b3_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=False,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00342_BOOT_REGEN_hud_ok0_b3_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00342_BOOT_REGEN_hud_ok0_b3_ba0", _CASE_00342_BOOT_REGEN_hud_ok0_b3_ba0)

def _CASE_00345_BOOT_REGEN_hud_ok0_b3_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=False,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00345_BOOT_REGEN_hud_ok0_b3_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00345_BOOT_REGEN_hud_ok0_b3_ba2999", _CASE_00345_BOOT_REGEN_hud_ok0_b3_ba2999)

def _CASE_00348_BOOT_REGEN_hud_ok0_b6_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=False,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00348_BOOT_REGEN_hud_ok0_b6_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00348_BOOT_REGEN_hud_ok0_b6_ba0", _CASE_00348_BOOT_REGEN_hud_ok0_b6_ba0)

def _CASE_00351_BOOT_REGEN_hud_ok0_b6_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=False,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00351_BOOT_REGEN_hud_ok0_b6_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00351_BOOT_REGEN_hud_ok0_b6_ba2999", _CASE_00351_BOOT_REGEN_hud_ok0_b6_ba2999)

def _CASE_00354_BOOT_REGEN_hud_ok0_b7_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=False,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00354_BOOT_REGEN_hud_ok0_b7_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00354_BOOT_REGEN_hud_ok0_b7_ba0", _CASE_00354_BOOT_REGEN_hud_ok0_b7_ba0)

def _CASE_00357_BOOT_REGEN_hud_ok0_b7_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=False,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00357_BOOT_REGEN_hud_ok0_b7_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00357_BOOT_REGEN_hud_ok0_b7_ba2999", _CASE_00357_BOOT_REGEN_hud_ok0_b7_ba2999)

def _CASE_00360_BOOT_REGEN_in_match1_b0_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00360_BOOT_REGEN_in_match1_b0_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00360_BOOT_REGEN_in_match1_b0_ba0", _CASE_00360_BOOT_REGEN_in_match1_b0_ba0)

def _CASE_00363_BOOT_REGEN_in_match1_b0_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00363_BOOT_REGEN_in_match1_b0_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00363_BOOT_REGEN_in_match1_b0_ba2999", _CASE_00363_BOOT_REGEN_in_match1_b0_ba2999)

def _CASE_00366_BOOT_REGEN_in_match1_b1_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00366_BOOT_REGEN_in_match1_b1_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00366_BOOT_REGEN_in_match1_b1_ba0", _CASE_00366_BOOT_REGEN_in_match1_b1_ba0)

def _CASE_00369_BOOT_REGEN_in_match1_b1_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00369_BOOT_REGEN_in_match1_b1_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00369_BOOT_REGEN_in_match1_b1_ba2999", _CASE_00369_BOOT_REGEN_in_match1_b1_ba2999)

def _CASE_00372_BOOT_REGEN_in_match1_b2_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00372_BOOT_REGEN_in_match1_b2_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00372_BOOT_REGEN_in_match1_b2_ba0", _CASE_00372_BOOT_REGEN_in_match1_b2_ba0)

def _CASE_00375_BOOT_REGEN_in_match1_b2_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00375_BOOT_REGEN_in_match1_b2_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00375_BOOT_REGEN_in_match1_b2_ba2999", _CASE_00375_BOOT_REGEN_in_match1_b2_ba2999)

def _CASE_00378_BOOT_REGEN_in_match1_b3_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00378_BOOT_REGEN_in_match1_b3_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00378_BOOT_REGEN_in_match1_b3_ba0", _CASE_00378_BOOT_REGEN_in_match1_b3_ba0)

def _CASE_00381_BOOT_REGEN_in_match1_b3_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00381_BOOT_REGEN_in_match1_b3_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00381_BOOT_REGEN_in_match1_b3_ba2999", _CASE_00381_BOOT_REGEN_in_match1_b3_ba2999)

def _CASE_00384_BOOT_REGEN_in_match1_b6_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00384_BOOT_REGEN_in_match1_b6_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00384_BOOT_REGEN_in_match1_b6_ba0", _CASE_00384_BOOT_REGEN_in_match1_b6_ba0)

def _CASE_00387_BOOT_REGEN_in_match1_b6_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00387_BOOT_REGEN_in_match1_b6_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00387_BOOT_REGEN_in_match1_b6_ba2999", _CASE_00387_BOOT_REGEN_in_match1_b6_ba2999)

def _CASE_00390_BOOT_REGEN_in_match1_b7_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00390_BOOT_REGEN_in_match1_b7_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00390_BOOT_REGEN_in_match1_b7_ba0", _CASE_00390_BOOT_REGEN_in_match1_b7_ba0)

def _CASE_00393_BOOT_REGEN_in_match1_b7_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00393_BOOT_REGEN_in_match1_b7_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00393_BOOT_REGEN_in_match1_b7_ba2999", _CASE_00393_BOOT_REGEN_in_match1_b7_ba2999)

def _CASE_00396_BOOT_REGEN_in_match0_b0_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00396_BOOT_REGEN_in_match0_b0_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00396_BOOT_REGEN_in_match0_b0_ba0", _CASE_00396_BOOT_REGEN_in_match0_b0_ba0)

def _CASE_00399_BOOT_REGEN_in_match0_b0_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00399_BOOT_REGEN_in_match0_b0_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00399_BOOT_REGEN_in_match0_b0_ba2999", _CASE_00399_BOOT_REGEN_in_match0_b0_ba2999)

def _CASE_00402_BOOT_REGEN_in_match0_b1_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00402_BOOT_REGEN_in_match0_b1_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00402_BOOT_REGEN_in_match0_b1_ba0", _CASE_00402_BOOT_REGEN_in_match0_b1_ba0)

def _CASE_00405_BOOT_REGEN_in_match0_b1_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00405_BOOT_REGEN_in_match0_b1_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00405_BOOT_REGEN_in_match0_b1_ba2999", _CASE_00405_BOOT_REGEN_in_match0_b1_ba2999)

def _CASE_00408_BOOT_REGEN_in_match0_b2_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00408_BOOT_REGEN_in_match0_b2_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00408_BOOT_REGEN_in_match0_b2_ba0", _CASE_00408_BOOT_REGEN_in_match0_b2_ba0)

def _CASE_00411_BOOT_REGEN_in_match0_b2_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00411_BOOT_REGEN_in_match0_b2_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00411_BOOT_REGEN_in_match0_b2_ba2999", _CASE_00411_BOOT_REGEN_in_match0_b2_ba2999)

def _CASE_00414_BOOT_REGEN_in_match0_b3_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00414_BOOT_REGEN_in_match0_b3_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00414_BOOT_REGEN_in_match0_b3_ba0", _CASE_00414_BOOT_REGEN_in_match0_b3_ba0)

def _CASE_00417_BOOT_REGEN_in_match0_b3_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00417_BOOT_REGEN_in_match0_b3_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00417_BOOT_REGEN_in_match0_b3_ba2999", _CASE_00417_BOOT_REGEN_in_match0_b3_ba2999)

def _CASE_00420_BOOT_REGEN_in_match0_b6_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00420_BOOT_REGEN_in_match0_b6_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00420_BOOT_REGEN_in_match0_b6_ba0", _CASE_00420_BOOT_REGEN_in_match0_b6_ba0)

def _CASE_00423_BOOT_REGEN_in_match0_b6_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00423_BOOT_REGEN_in_match0_b6_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00423_BOOT_REGEN_in_match0_b6_ba2999", _CASE_00423_BOOT_REGEN_in_match0_b6_ba2999)

def _CASE_00426_BOOT_REGEN_in_match0_b7_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00426_BOOT_REGEN_in_match0_b7_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00426_BOOT_REGEN_in_match0_b7_ba0", _CASE_00426_BOOT_REGEN_in_match0_b7_ba0)

def _CASE_00429_BOOT_REGEN_in_match0_b7_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.REGEN)
    d2 = decide_apply(ctx, ApplyKind.IPC_GUN)
    return {"case": "CASE_00429_BOOT_REGEN_in_match0_b7_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00429_BOOT_REGEN_in_match0_b7_ba2999", _CASE_00429_BOOT_REGEN_in_match0_b7_ba2999)

def _CASE_00432_BOOT_KNIFE_SETMODEL_death_locked1_b0_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00432_BOOT_KNIFE_SETMODEL_death_locked1_b0_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00432_BOOT_KNIFE_SETMODEL_death_locked1_b0_ba0", _CASE_00432_BOOT_KNIFE_SETMODEL_death_locked1_b0_ba0)

def _CASE_00433_BOOT_KNIFE_SETMODEL_death_locked1_b0_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00433_BOOT_KNIFE_SETMODEL_death_locked1_b0_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00433_BOOT_KNIFE_SETMODEL_death_locked1_b0_ba500", _CASE_00433_BOOT_KNIFE_SETMODEL_death_locked1_b0_ba500)

def _CASE_00434_BOOT_KNIFE_SETMODEL_death_locked1_b0_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00434_BOOT_KNIFE_SETMODEL_death_locked1_b0_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00434_BOOT_KNIFE_SETMODEL_death_locked1_b0_ba1500", _CASE_00434_BOOT_KNIFE_SETMODEL_death_locked1_b0_ba1500)

def _CASE_00435_BOOT_KNIFE_SETMODEL_death_locked1_b0_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00435_BOOT_KNIFE_SETMODEL_death_locked1_b0_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00435_BOOT_KNIFE_SETMODEL_death_locked1_b0_ba2999", _CASE_00435_BOOT_KNIFE_SETMODEL_death_locked1_b0_ba2999)

def _CASE_00436_BOOT_KNIFE_SETMODEL_death_locked1_b0_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00436_BOOT_KNIFE_SETMODEL_death_locked1_b0_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00436_BOOT_KNIFE_SETMODEL_death_locked1_b0_ba3000", _CASE_00436_BOOT_KNIFE_SETMODEL_death_locked1_b0_ba3000)

def _CASE_00437_BOOT_KNIFE_SETMODEL_death_locked1_b0_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00437_BOOT_KNIFE_SETMODEL_death_locked1_b0_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00437_BOOT_KNIFE_SETMODEL_death_locked1_b0_ba10000", _CASE_00437_BOOT_KNIFE_SETMODEL_death_locked1_b0_ba10000)

def _CASE_00438_BOOT_KNIFE_SETMODEL_death_locked1_b1_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00438_BOOT_KNIFE_SETMODEL_death_locked1_b1_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00438_BOOT_KNIFE_SETMODEL_death_locked1_b1_ba0", _CASE_00438_BOOT_KNIFE_SETMODEL_death_locked1_b1_ba0)

def _CASE_00439_BOOT_KNIFE_SETMODEL_death_locked1_b1_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00439_BOOT_KNIFE_SETMODEL_death_locked1_b1_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00439_BOOT_KNIFE_SETMODEL_death_locked1_b1_ba500", _CASE_00439_BOOT_KNIFE_SETMODEL_death_locked1_b1_ba500)

def _CASE_00440_BOOT_KNIFE_SETMODEL_death_locked1_b1_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00440_BOOT_KNIFE_SETMODEL_death_locked1_b1_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00440_BOOT_KNIFE_SETMODEL_death_locked1_b1_ba1500", _CASE_00440_BOOT_KNIFE_SETMODEL_death_locked1_b1_ba1500)

def _CASE_00441_BOOT_KNIFE_SETMODEL_death_locked1_b1_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00441_BOOT_KNIFE_SETMODEL_death_locked1_b1_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00441_BOOT_KNIFE_SETMODEL_death_locked1_b1_ba2999", _CASE_00441_BOOT_KNIFE_SETMODEL_death_locked1_b1_ba2999)

def _CASE_00442_BOOT_KNIFE_SETMODEL_death_locked1_b1_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00442_BOOT_KNIFE_SETMODEL_death_locked1_b1_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00442_BOOT_KNIFE_SETMODEL_death_locked1_b1_ba3000", _CASE_00442_BOOT_KNIFE_SETMODEL_death_locked1_b1_ba3000)

def _CASE_00443_BOOT_KNIFE_SETMODEL_death_locked1_b1_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00443_BOOT_KNIFE_SETMODEL_death_locked1_b1_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00443_BOOT_KNIFE_SETMODEL_death_locked1_b1_ba10000", _CASE_00443_BOOT_KNIFE_SETMODEL_death_locked1_b1_ba10000)

def _CASE_00444_BOOT_KNIFE_SETMODEL_death_locked1_b2_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00444_BOOT_KNIFE_SETMODEL_death_locked1_b2_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00444_BOOT_KNIFE_SETMODEL_death_locked1_b2_ba0", _CASE_00444_BOOT_KNIFE_SETMODEL_death_locked1_b2_ba0)

def _CASE_00445_BOOT_KNIFE_SETMODEL_death_locked1_b2_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00445_BOOT_KNIFE_SETMODEL_death_locked1_b2_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00445_BOOT_KNIFE_SETMODEL_death_locked1_b2_ba500", _CASE_00445_BOOT_KNIFE_SETMODEL_death_locked1_b2_ba500)

def _CASE_00446_BOOT_KNIFE_SETMODEL_death_locked1_b2_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00446_BOOT_KNIFE_SETMODEL_death_locked1_b2_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00446_BOOT_KNIFE_SETMODEL_death_locked1_b2_ba1500", _CASE_00446_BOOT_KNIFE_SETMODEL_death_locked1_b2_ba1500)

def _CASE_00447_BOOT_KNIFE_SETMODEL_death_locked1_b2_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00447_BOOT_KNIFE_SETMODEL_death_locked1_b2_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00447_BOOT_KNIFE_SETMODEL_death_locked1_b2_ba2999", _CASE_00447_BOOT_KNIFE_SETMODEL_death_locked1_b2_ba2999)

def _CASE_00448_BOOT_KNIFE_SETMODEL_death_locked1_b2_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00448_BOOT_KNIFE_SETMODEL_death_locked1_b2_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00448_BOOT_KNIFE_SETMODEL_death_locked1_b2_ba3000", _CASE_00448_BOOT_KNIFE_SETMODEL_death_locked1_b2_ba3000)

def _CASE_00449_BOOT_KNIFE_SETMODEL_death_locked1_b2_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00449_BOOT_KNIFE_SETMODEL_death_locked1_b2_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00449_BOOT_KNIFE_SETMODEL_death_locked1_b2_ba10000", _CASE_00449_BOOT_KNIFE_SETMODEL_death_locked1_b2_ba10000)

def _CASE_00450_BOOT_KNIFE_SETMODEL_death_locked1_b3_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00450_BOOT_KNIFE_SETMODEL_death_locked1_b3_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00450_BOOT_KNIFE_SETMODEL_death_locked1_b3_ba0", _CASE_00450_BOOT_KNIFE_SETMODEL_death_locked1_b3_ba0)

def _CASE_00451_BOOT_KNIFE_SETMODEL_death_locked1_b3_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00451_BOOT_KNIFE_SETMODEL_death_locked1_b3_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00451_BOOT_KNIFE_SETMODEL_death_locked1_b3_ba500", _CASE_00451_BOOT_KNIFE_SETMODEL_death_locked1_b3_ba500)

def _CASE_00452_BOOT_KNIFE_SETMODEL_death_locked1_b3_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00452_BOOT_KNIFE_SETMODEL_death_locked1_b3_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00452_BOOT_KNIFE_SETMODEL_death_locked1_b3_ba1500", _CASE_00452_BOOT_KNIFE_SETMODEL_death_locked1_b3_ba1500)

def _CASE_00453_BOOT_KNIFE_SETMODEL_death_locked1_b3_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00453_BOOT_KNIFE_SETMODEL_death_locked1_b3_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00453_BOOT_KNIFE_SETMODEL_death_locked1_b3_ba2999", _CASE_00453_BOOT_KNIFE_SETMODEL_death_locked1_b3_ba2999)

def _CASE_00454_BOOT_KNIFE_SETMODEL_death_locked1_b3_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00454_BOOT_KNIFE_SETMODEL_death_locked1_b3_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00454_BOOT_KNIFE_SETMODEL_death_locked1_b3_ba3000", _CASE_00454_BOOT_KNIFE_SETMODEL_death_locked1_b3_ba3000)

def _CASE_00455_BOOT_KNIFE_SETMODEL_death_locked1_b3_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00455_BOOT_KNIFE_SETMODEL_death_locked1_b3_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00455_BOOT_KNIFE_SETMODEL_death_locked1_b3_ba10000", _CASE_00455_BOOT_KNIFE_SETMODEL_death_locked1_b3_ba10000)

def _CASE_00456_BOOT_KNIFE_SETMODEL_death_locked1_b6_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00456_BOOT_KNIFE_SETMODEL_death_locked1_b6_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00456_BOOT_KNIFE_SETMODEL_death_locked1_b6_ba0", _CASE_00456_BOOT_KNIFE_SETMODEL_death_locked1_b6_ba0)

def _CASE_00457_BOOT_KNIFE_SETMODEL_death_locked1_b6_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00457_BOOT_KNIFE_SETMODEL_death_locked1_b6_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00457_BOOT_KNIFE_SETMODEL_death_locked1_b6_ba500", _CASE_00457_BOOT_KNIFE_SETMODEL_death_locked1_b6_ba500)

def _CASE_00458_BOOT_KNIFE_SETMODEL_death_locked1_b6_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00458_BOOT_KNIFE_SETMODEL_death_locked1_b6_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00458_BOOT_KNIFE_SETMODEL_death_locked1_b6_ba1500", _CASE_00458_BOOT_KNIFE_SETMODEL_death_locked1_b6_ba1500)

def _CASE_00459_BOOT_KNIFE_SETMODEL_death_locked1_b6_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00459_BOOT_KNIFE_SETMODEL_death_locked1_b6_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00459_BOOT_KNIFE_SETMODEL_death_locked1_b6_ba2999", _CASE_00459_BOOT_KNIFE_SETMODEL_death_locked1_b6_ba2999)

def _CASE_00460_BOOT_KNIFE_SETMODEL_death_locked1_b6_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00460_BOOT_KNIFE_SETMODEL_death_locked1_b6_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00460_BOOT_KNIFE_SETMODEL_death_locked1_b6_ba3000", _CASE_00460_BOOT_KNIFE_SETMODEL_death_locked1_b6_ba3000)

def _CASE_00461_BOOT_KNIFE_SETMODEL_death_locked1_b6_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00461_BOOT_KNIFE_SETMODEL_death_locked1_b6_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00461_BOOT_KNIFE_SETMODEL_death_locked1_b6_ba10000", _CASE_00461_BOOT_KNIFE_SETMODEL_death_locked1_b6_ba10000)

def _CASE_00462_BOOT_KNIFE_SETMODEL_death_locked1_b7_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00462_BOOT_KNIFE_SETMODEL_death_locked1_b7_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00462_BOOT_KNIFE_SETMODEL_death_locked1_b7_ba0", _CASE_00462_BOOT_KNIFE_SETMODEL_death_locked1_b7_ba0)

def _CASE_00463_BOOT_KNIFE_SETMODEL_death_locked1_b7_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00463_BOOT_KNIFE_SETMODEL_death_locked1_b7_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00463_BOOT_KNIFE_SETMODEL_death_locked1_b7_ba500", _CASE_00463_BOOT_KNIFE_SETMODEL_death_locked1_b7_ba500)

def _CASE_00464_BOOT_KNIFE_SETMODEL_death_locked1_b7_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00464_BOOT_KNIFE_SETMODEL_death_locked1_b7_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00464_BOOT_KNIFE_SETMODEL_death_locked1_b7_ba1500", _CASE_00464_BOOT_KNIFE_SETMODEL_death_locked1_b7_ba1500)

def _CASE_00465_BOOT_KNIFE_SETMODEL_death_locked1_b7_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00465_BOOT_KNIFE_SETMODEL_death_locked1_b7_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00465_BOOT_KNIFE_SETMODEL_death_locked1_b7_ba2999", _CASE_00465_BOOT_KNIFE_SETMODEL_death_locked1_b7_ba2999)

def _CASE_00466_BOOT_KNIFE_SETMODEL_death_locked1_b7_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00466_BOOT_KNIFE_SETMODEL_death_locked1_b7_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00466_BOOT_KNIFE_SETMODEL_death_locked1_b7_ba3000", _CASE_00466_BOOT_KNIFE_SETMODEL_death_locked1_b7_ba3000)

def _CASE_00467_BOOT_KNIFE_SETMODEL_death_locked1_b7_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00467_BOOT_KNIFE_SETMODEL_death_locked1_b7_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00467_BOOT_KNIFE_SETMODEL_death_locked1_b7_ba10000", _CASE_00467_BOOT_KNIFE_SETMODEL_death_locked1_b7_ba10000)

def _CASE_00468_BOOT_KNIFE_SETMODEL_death_locked0_b0_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00468_BOOT_KNIFE_SETMODEL_death_locked0_b0_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00468_BOOT_KNIFE_SETMODEL_death_locked0_b0_ba0", _CASE_00468_BOOT_KNIFE_SETMODEL_death_locked0_b0_ba0)

def _CASE_00469_BOOT_KNIFE_SETMODEL_death_locked0_b0_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00469_BOOT_KNIFE_SETMODEL_death_locked0_b0_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00469_BOOT_KNIFE_SETMODEL_death_locked0_b0_ba500", _CASE_00469_BOOT_KNIFE_SETMODEL_death_locked0_b0_ba500)

def _CASE_00470_BOOT_KNIFE_SETMODEL_death_locked0_b0_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00470_BOOT_KNIFE_SETMODEL_death_locked0_b0_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00470_BOOT_KNIFE_SETMODEL_death_locked0_b0_ba1500", _CASE_00470_BOOT_KNIFE_SETMODEL_death_locked0_b0_ba1500)

def _CASE_00471_BOOT_KNIFE_SETMODEL_death_locked0_b0_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00471_BOOT_KNIFE_SETMODEL_death_locked0_b0_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00471_BOOT_KNIFE_SETMODEL_death_locked0_b0_ba2999", _CASE_00471_BOOT_KNIFE_SETMODEL_death_locked0_b0_ba2999)

def _CASE_00472_BOOT_KNIFE_SETMODEL_death_locked0_b0_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00472_BOOT_KNIFE_SETMODEL_death_locked0_b0_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00472_BOOT_KNIFE_SETMODEL_death_locked0_b0_ba3000", _CASE_00472_BOOT_KNIFE_SETMODEL_death_locked0_b0_ba3000)

def _CASE_00473_BOOT_KNIFE_SETMODEL_death_locked0_b0_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00473_BOOT_KNIFE_SETMODEL_death_locked0_b0_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00473_BOOT_KNIFE_SETMODEL_death_locked0_b0_ba10000", _CASE_00473_BOOT_KNIFE_SETMODEL_death_locked0_b0_ba10000)

def _CASE_00474_BOOT_KNIFE_SETMODEL_death_locked0_b1_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00474_BOOT_KNIFE_SETMODEL_death_locked0_b1_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00474_BOOT_KNIFE_SETMODEL_death_locked0_b1_ba0", _CASE_00474_BOOT_KNIFE_SETMODEL_death_locked0_b1_ba0)

def _CASE_00475_BOOT_KNIFE_SETMODEL_death_locked0_b1_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00475_BOOT_KNIFE_SETMODEL_death_locked0_b1_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00475_BOOT_KNIFE_SETMODEL_death_locked0_b1_ba500", _CASE_00475_BOOT_KNIFE_SETMODEL_death_locked0_b1_ba500)

def _CASE_00476_BOOT_KNIFE_SETMODEL_death_locked0_b1_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00476_BOOT_KNIFE_SETMODEL_death_locked0_b1_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00476_BOOT_KNIFE_SETMODEL_death_locked0_b1_ba1500", _CASE_00476_BOOT_KNIFE_SETMODEL_death_locked0_b1_ba1500)

def _CASE_00477_BOOT_KNIFE_SETMODEL_death_locked0_b1_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00477_BOOT_KNIFE_SETMODEL_death_locked0_b1_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00477_BOOT_KNIFE_SETMODEL_death_locked0_b1_ba2999", _CASE_00477_BOOT_KNIFE_SETMODEL_death_locked0_b1_ba2999)

def _CASE_00478_BOOT_KNIFE_SETMODEL_death_locked0_b1_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00478_BOOT_KNIFE_SETMODEL_death_locked0_b1_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00478_BOOT_KNIFE_SETMODEL_death_locked0_b1_ba3000", _CASE_00478_BOOT_KNIFE_SETMODEL_death_locked0_b1_ba3000)

def _CASE_00479_BOOT_KNIFE_SETMODEL_death_locked0_b1_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00479_BOOT_KNIFE_SETMODEL_death_locked0_b1_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00479_BOOT_KNIFE_SETMODEL_death_locked0_b1_ba10000", _CASE_00479_BOOT_KNIFE_SETMODEL_death_locked0_b1_ba10000)

def _CASE_00480_BOOT_KNIFE_SETMODEL_death_locked0_b2_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00480_BOOT_KNIFE_SETMODEL_death_locked0_b2_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00480_BOOT_KNIFE_SETMODEL_death_locked0_b2_ba0", _CASE_00480_BOOT_KNIFE_SETMODEL_death_locked0_b2_ba0)

def _CASE_00481_BOOT_KNIFE_SETMODEL_death_locked0_b2_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00481_BOOT_KNIFE_SETMODEL_death_locked0_b2_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00481_BOOT_KNIFE_SETMODEL_death_locked0_b2_ba500", _CASE_00481_BOOT_KNIFE_SETMODEL_death_locked0_b2_ba500)

def _CASE_00482_BOOT_KNIFE_SETMODEL_death_locked0_b2_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00482_BOOT_KNIFE_SETMODEL_death_locked0_b2_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00482_BOOT_KNIFE_SETMODEL_death_locked0_b2_ba1500", _CASE_00482_BOOT_KNIFE_SETMODEL_death_locked0_b2_ba1500)

def _CASE_00483_BOOT_KNIFE_SETMODEL_death_locked0_b2_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00483_BOOT_KNIFE_SETMODEL_death_locked0_b2_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00483_BOOT_KNIFE_SETMODEL_death_locked0_b2_ba2999", _CASE_00483_BOOT_KNIFE_SETMODEL_death_locked0_b2_ba2999)

def _CASE_00484_BOOT_KNIFE_SETMODEL_death_locked0_b2_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00484_BOOT_KNIFE_SETMODEL_death_locked0_b2_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00484_BOOT_KNIFE_SETMODEL_death_locked0_b2_ba3000", _CASE_00484_BOOT_KNIFE_SETMODEL_death_locked0_b2_ba3000)

def _CASE_00485_BOOT_KNIFE_SETMODEL_death_locked0_b2_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00485_BOOT_KNIFE_SETMODEL_death_locked0_b2_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00485_BOOT_KNIFE_SETMODEL_death_locked0_b2_ba10000", _CASE_00485_BOOT_KNIFE_SETMODEL_death_locked0_b2_ba10000)

def _CASE_00486_BOOT_KNIFE_SETMODEL_death_locked0_b3_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00486_BOOT_KNIFE_SETMODEL_death_locked0_b3_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00486_BOOT_KNIFE_SETMODEL_death_locked0_b3_ba0", _CASE_00486_BOOT_KNIFE_SETMODEL_death_locked0_b3_ba0)

def _CASE_00487_BOOT_KNIFE_SETMODEL_death_locked0_b3_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00487_BOOT_KNIFE_SETMODEL_death_locked0_b3_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00487_BOOT_KNIFE_SETMODEL_death_locked0_b3_ba500", _CASE_00487_BOOT_KNIFE_SETMODEL_death_locked0_b3_ba500)

def _CASE_00488_BOOT_KNIFE_SETMODEL_death_locked0_b3_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00488_BOOT_KNIFE_SETMODEL_death_locked0_b3_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00488_BOOT_KNIFE_SETMODEL_death_locked0_b3_ba1500", _CASE_00488_BOOT_KNIFE_SETMODEL_death_locked0_b3_ba1500)

def _CASE_00489_BOOT_KNIFE_SETMODEL_death_locked0_b3_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00489_BOOT_KNIFE_SETMODEL_death_locked0_b3_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00489_BOOT_KNIFE_SETMODEL_death_locked0_b3_ba2999", _CASE_00489_BOOT_KNIFE_SETMODEL_death_locked0_b3_ba2999)

def _CASE_00490_BOOT_KNIFE_SETMODEL_death_locked0_b3_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00490_BOOT_KNIFE_SETMODEL_death_locked0_b3_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00490_BOOT_KNIFE_SETMODEL_death_locked0_b3_ba3000", _CASE_00490_BOOT_KNIFE_SETMODEL_death_locked0_b3_ba3000)

def _CASE_00491_BOOT_KNIFE_SETMODEL_death_locked0_b3_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00491_BOOT_KNIFE_SETMODEL_death_locked0_b3_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00491_BOOT_KNIFE_SETMODEL_death_locked0_b3_ba10000", _CASE_00491_BOOT_KNIFE_SETMODEL_death_locked0_b3_ba10000)

def _CASE_00492_BOOT_KNIFE_SETMODEL_death_locked0_b6_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00492_BOOT_KNIFE_SETMODEL_death_locked0_b6_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00492_BOOT_KNIFE_SETMODEL_death_locked0_b6_ba0", _CASE_00492_BOOT_KNIFE_SETMODEL_death_locked0_b6_ba0)

def _CASE_00493_BOOT_KNIFE_SETMODEL_death_locked0_b6_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00493_BOOT_KNIFE_SETMODEL_death_locked0_b6_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00493_BOOT_KNIFE_SETMODEL_death_locked0_b6_ba500", _CASE_00493_BOOT_KNIFE_SETMODEL_death_locked0_b6_ba500)

def _CASE_00494_BOOT_KNIFE_SETMODEL_death_locked0_b6_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00494_BOOT_KNIFE_SETMODEL_death_locked0_b6_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00494_BOOT_KNIFE_SETMODEL_death_locked0_b6_ba1500", _CASE_00494_BOOT_KNIFE_SETMODEL_death_locked0_b6_ba1500)

def _CASE_00495_BOOT_KNIFE_SETMODEL_death_locked0_b6_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00495_BOOT_KNIFE_SETMODEL_death_locked0_b6_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00495_BOOT_KNIFE_SETMODEL_death_locked0_b6_ba2999", _CASE_00495_BOOT_KNIFE_SETMODEL_death_locked0_b6_ba2999)

def _CASE_00496_BOOT_KNIFE_SETMODEL_death_locked0_b6_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00496_BOOT_KNIFE_SETMODEL_death_locked0_b6_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00496_BOOT_KNIFE_SETMODEL_death_locked0_b6_ba3000", _CASE_00496_BOOT_KNIFE_SETMODEL_death_locked0_b6_ba3000)

def _CASE_00497_BOOT_KNIFE_SETMODEL_death_locked0_b6_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00497_BOOT_KNIFE_SETMODEL_death_locked0_b6_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00497_BOOT_KNIFE_SETMODEL_death_locked0_b6_ba10000", _CASE_00497_BOOT_KNIFE_SETMODEL_death_locked0_b6_ba10000)

def _CASE_00498_BOOT_KNIFE_SETMODEL_death_locked0_b7_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00498_BOOT_KNIFE_SETMODEL_death_locked0_b7_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00498_BOOT_KNIFE_SETMODEL_death_locked0_b7_ba0", _CASE_00498_BOOT_KNIFE_SETMODEL_death_locked0_b7_ba0)

def _CASE_00499_BOOT_KNIFE_SETMODEL_death_locked0_b7_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00499_BOOT_KNIFE_SETMODEL_death_locked0_b7_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00499_BOOT_KNIFE_SETMODEL_death_locked0_b7_ba500", _CASE_00499_BOOT_KNIFE_SETMODEL_death_locked0_b7_ba500)

def _CASE_00500_BOOT_KNIFE_SETMODEL_death_locked0_b7_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00500_BOOT_KNIFE_SETMODEL_death_locked0_b7_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00500_BOOT_KNIFE_SETMODEL_death_locked0_b7_ba1500", _CASE_00500_BOOT_KNIFE_SETMODEL_death_locked0_b7_ba1500)

def _CASE_00501_BOOT_KNIFE_SETMODEL_death_locked0_b7_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00501_BOOT_KNIFE_SETMODEL_death_locked0_b7_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00501_BOOT_KNIFE_SETMODEL_death_locked0_b7_ba2999", _CASE_00501_BOOT_KNIFE_SETMODEL_death_locked0_b7_ba2999)

def _CASE_00502_BOOT_KNIFE_SETMODEL_death_locked0_b7_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00502_BOOT_KNIFE_SETMODEL_death_locked0_b7_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00502_BOOT_KNIFE_SETMODEL_death_locked0_b7_ba3000", _CASE_00502_BOOT_KNIFE_SETMODEL_death_locked0_b7_ba3000)

def _CASE_00503_BOOT_KNIFE_SETMODEL_death_locked0_b7_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00503_BOOT_KNIFE_SETMODEL_death_locked0_b7_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00503_BOOT_KNIFE_SETMODEL_death_locked0_b7_ba10000", _CASE_00503_BOOT_KNIFE_SETMODEL_death_locked0_b7_ba10000)

def _CASE_00504_BOOT_KNIFE_SETMODEL_freeze1_b0_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00504_BOOT_KNIFE_SETMODEL_freeze1_b0_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00504_BOOT_KNIFE_SETMODEL_freeze1_b0_ba0", _CASE_00504_BOOT_KNIFE_SETMODEL_freeze1_b0_ba0)

def _CASE_00505_BOOT_KNIFE_SETMODEL_freeze1_b0_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00505_BOOT_KNIFE_SETMODEL_freeze1_b0_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00505_BOOT_KNIFE_SETMODEL_freeze1_b0_ba500", _CASE_00505_BOOT_KNIFE_SETMODEL_freeze1_b0_ba500)

def _CASE_00506_BOOT_KNIFE_SETMODEL_freeze1_b0_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00506_BOOT_KNIFE_SETMODEL_freeze1_b0_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00506_BOOT_KNIFE_SETMODEL_freeze1_b0_ba1500", _CASE_00506_BOOT_KNIFE_SETMODEL_freeze1_b0_ba1500)

def _CASE_00507_BOOT_KNIFE_SETMODEL_freeze1_b0_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00507_BOOT_KNIFE_SETMODEL_freeze1_b0_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00507_BOOT_KNIFE_SETMODEL_freeze1_b0_ba2999", _CASE_00507_BOOT_KNIFE_SETMODEL_freeze1_b0_ba2999)

def _CASE_00508_BOOT_KNIFE_SETMODEL_freeze1_b0_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00508_BOOT_KNIFE_SETMODEL_freeze1_b0_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00508_BOOT_KNIFE_SETMODEL_freeze1_b0_ba3000", _CASE_00508_BOOT_KNIFE_SETMODEL_freeze1_b0_ba3000)

def _CASE_00509_BOOT_KNIFE_SETMODEL_freeze1_b0_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00509_BOOT_KNIFE_SETMODEL_freeze1_b0_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00509_BOOT_KNIFE_SETMODEL_freeze1_b0_ba10000", _CASE_00509_BOOT_KNIFE_SETMODEL_freeze1_b0_ba10000)

def _CASE_00510_BOOT_KNIFE_SETMODEL_freeze1_b1_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00510_BOOT_KNIFE_SETMODEL_freeze1_b1_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00510_BOOT_KNIFE_SETMODEL_freeze1_b1_ba0", _CASE_00510_BOOT_KNIFE_SETMODEL_freeze1_b1_ba0)

def _CASE_00511_BOOT_KNIFE_SETMODEL_freeze1_b1_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00511_BOOT_KNIFE_SETMODEL_freeze1_b1_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00511_BOOT_KNIFE_SETMODEL_freeze1_b1_ba500", _CASE_00511_BOOT_KNIFE_SETMODEL_freeze1_b1_ba500)

def _CASE_00512_BOOT_KNIFE_SETMODEL_freeze1_b1_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00512_BOOT_KNIFE_SETMODEL_freeze1_b1_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00512_BOOT_KNIFE_SETMODEL_freeze1_b1_ba1500", _CASE_00512_BOOT_KNIFE_SETMODEL_freeze1_b1_ba1500)

def _CASE_00513_BOOT_KNIFE_SETMODEL_freeze1_b1_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00513_BOOT_KNIFE_SETMODEL_freeze1_b1_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00513_BOOT_KNIFE_SETMODEL_freeze1_b1_ba2999", _CASE_00513_BOOT_KNIFE_SETMODEL_freeze1_b1_ba2999)

def _CASE_00514_BOOT_KNIFE_SETMODEL_freeze1_b1_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00514_BOOT_KNIFE_SETMODEL_freeze1_b1_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00514_BOOT_KNIFE_SETMODEL_freeze1_b1_ba3000", _CASE_00514_BOOT_KNIFE_SETMODEL_freeze1_b1_ba3000)

def _CASE_00515_BOOT_KNIFE_SETMODEL_freeze1_b1_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00515_BOOT_KNIFE_SETMODEL_freeze1_b1_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00515_BOOT_KNIFE_SETMODEL_freeze1_b1_ba10000", _CASE_00515_BOOT_KNIFE_SETMODEL_freeze1_b1_ba10000)

def _CASE_00516_BOOT_KNIFE_SETMODEL_freeze1_b2_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00516_BOOT_KNIFE_SETMODEL_freeze1_b2_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00516_BOOT_KNIFE_SETMODEL_freeze1_b2_ba0", _CASE_00516_BOOT_KNIFE_SETMODEL_freeze1_b2_ba0)

def _CASE_00517_BOOT_KNIFE_SETMODEL_freeze1_b2_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00517_BOOT_KNIFE_SETMODEL_freeze1_b2_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00517_BOOT_KNIFE_SETMODEL_freeze1_b2_ba500", _CASE_00517_BOOT_KNIFE_SETMODEL_freeze1_b2_ba500)

def _CASE_00518_BOOT_KNIFE_SETMODEL_freeze1_b2_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00518_BOOT_KNIFE_SETMODEL_freeze1_b2_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00518_BOOT_KNIFE_SETMODEL_freeze1_b2_ba1500", _CASE_00518_BOOT_KNIFE_SETMODEL_freeze1_b2_ba1500)

def _CASE_00519_BOOT_KNIFE_SETMODEL_freeze1_b2_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00519_BOOT_KNIFE_SETMODEL_freeze1_b2_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00519_BOOT_KNIFE_SETMODEL_freeze1_b2_ba2999", _CASE_00519_BOOT_KNIFE_SETMODEL_freeze1_b2_ba2999)

def _CASE_00520_BOOT_KNIFE_SETMODEL_freeze1_b2_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00520_BOOT_KNIFE_SETMODEL_freeze1_b2_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00520_BOOT_KNIFE_SETMODEL_freeze1_b2_ba3000", _CASE_00520_BOOT_KNIFE_SETMODEL_freeze1_b2_ba3000)

def _CASE_00521_BOOT_KNIFE_SETMODEL_freeze1_b2_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00521_BOOT_KNIFE_SETMODEL_freeze1_b2_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00521_BOOT_KNIFE_SETMODEL_freeze1_b2_ba10000", _CASE_00521_BOOT_KNIFE_SETMODEL_freeze1_b2_ba10000)

def _CASE_00522_BOOT_KNIFE_SETMODEL_freeze1_b3_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00522_BOOT_KNIFE_SETMODEL_freeze1_b3_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00522_BOOT_KNIFE_SETMODEL_freeze1_b3_ba0", _CASE_00522_BOOT_KNIFE_SETMODEL_freeze1_b3_ba0)

def _CASE_00523_BOOT_KNIFE_SETMODEL_freeze1_b3_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00523_BOOT_KNIFE_SETMODEL_freeze1_b3_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00523_BOOT_KNIFE_SETMODEL_freeze1_b3_ba500", _CASE_00523_BOOT_KNIFE_SETMODEL_freeze1_b3_ba500)

def _CASE_00524_BOOT_KNIFE_SETMODEL_freeze1_b3_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00524_BOOT_KNIFE_SETMODEL_freeze1_b3_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00524_BOOT_KNIFE_SETMODEL_freeze1_b3_ba1500", _CASE_00524_BOOT_KNIFE_SETMODEL_freeze1_b3_ba1500)

def _CASE_00525_BOOT_KNIFE_SETMODEL_freeze1_b3_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00525_BOOT_KNIFE_SETMODEL_freeze1_b3_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00525_BOOT_KNIFE_SETMODEL_freeze1_b3_ba2999", _CASE_00525_BOOT_KNIFE_SETMODEL_freeze1_b3_ba2999)

def _CASE_00526_BOOT_KNIFE_SETMODEL_freeze1_b3_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00526_BOOT_KNIFE_SETMODEL_freeze1_b3_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00526_BOOT_KNIFE_SETMODEL_freeze1_b3_ba3000", _CASE_00526_BOOT_KNIFE_SETMODEL_freeze1_b3_ba3000)

def _CASE_00527_BOOT_KNIFE_SETMODEL_freeze1_b3_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00527_BOOT_KNIFE_SETMODEL_freeze1_b3_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00527_BOOT_KNIFE_SETMODEL_freeze1_b3_ba10000", _CASE_00527_BOOT_KNIFE_SETMODEL_freeze1_b3_ba10000)

def _CASE_00528_BOOT_KNIFE_SETMODEL_freeze1_b6_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00528_BOOT_KNIFE_SETMODEL_freeze1_b6_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00528_BOOT_KNIFE_SETMODEL_freeze1_b6_ba0", _CASE_00528_BOOT_KNIFE_SETMODEL_freeze1_b6_ba0)

def _CASE_00529_BOOT_KNIFE_SETMODEL_freeze1_b6_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00529_BOOT_KNIFE_SETMODEL_freeze1_b6_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00529_BOOT_KNIFE_SETMODEL_freeze1_b6_ba500", _CASE_00529_BOOT_KNIFE_SETMODEL_freeze1_b6_ba500)

def _CASE_00530_BOOT_KNIFE_SETMODEL_freeze1_b6_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00530_BOOT_KNIFE_SETMODEL_freeze1_b6_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00530_BOOT_KNIFE_SETMODEL_freeze1_b6_ba1500", _CASE_00530_BOOT_KNIFE_SETMODEL_freeze1_b6_ba1500)

def _CASE_00531_BOOT_KNIFE_SETMODEL_freeze1_b6_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00531_BOOT_KNIFE_SETMODEL_freeze1_b6_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00531_BOOT_KNIFE_SETMODEL_freeze1_b6_ba2999", _CASE_00531_BOOT_KNIFE_SETMODEL_freeze1_b6_ba2999)

def _CASE_00532_BOOT_KNIFE_SETMODEL_freeze1_b6_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00532_BOOT_KNIFE_SETMODEL_freeze1_b6_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00532_BOOT_KNIFE_SETMODEL_freeze1_b6_ba3000", _CASE_00532_BOOT_KNIFE_SETMODEL_freeze1_b6_ba3000)

def _CASE_00533_BOOT_KNIFE_SETMODEL_freeze1_b6_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00533_BOOT_KNIFE_SETMODEL_freeze1_b6_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00533_BOOT_KNIFE_SETMODEL_freeze1_b6_ba10000", _CASE_00533_BOOT_KNIFE_SETMODEL_freeze1_b6_ba10000)

def _CASE_00534_BOOT_KNIFE_SETMODEL_freeze1_b7_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00534_BOOT_KNIFE_SETMODEL_freeze1_b7_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00534_BOOT_KNIFE_SETMODEL_freeze1_b7_ba0", _CASE_00534_BOOT_KNIFE_SETMODEL_freeze1_b7_ba0)

def _CASE_00535_BOOT_KNIFE_SETMODEL_freeze1_b7_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00535_BOOT_KNIFE_SETMODEL_freeze1_b7_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00535_BOOT_KNIFE_SETMODEL_freeze1_b7_ba500", _CASE_00535_BOOT_KNIFE_SETMODEL_freeze1_b7_ba500)

def _CASE_00536_BOOT_KNIFE_SETMODEL_freeze1_b7_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00536_BOOT_KNIFE_SETMODEL_freeze1_b7_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00536_BOOT_KNIFE_SETMODEL_freeze1_b7_ba1500", _CASE_00536_BOOT_KNIFE_SETMODEL_freeze1_b7_ba1500)

def _CASE_00537_BOOT_KNIFE_SETMODEL_freeze1_b7_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00537_BOOT_KNIFE_SETMODEL_freeze1_b7_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00537_BOOT_KNIFE_SETMODEL_freeze1_b7_ba2999", _CASE_00537_BOOT_KNIFE_SETMODEL_freeze1_b7_ba2999)

def _CASE_00538_BOOT_KNIFE_SETMODEL_freeze1_b7_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00538_BOOT_KNIFE_SETMODEL_freeze1_b7_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00538_BOOT_KNIFE_SETMODEL_freeze1_b7_ba3000", _CASE_00538_BOOT_KNIFE_SETMODEL_freeze1_b7_ba3000)

def _CASE_00539_BOOT_KNIFE_SETMODEL_freeze1_b7_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=True,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00539_BOOT_KNIFE_SETMODEL_freeze1_b7_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00539_BOOT_KNIFE_SETMODEL_freeze1_b7_ba10000", _CASE_00539_BOOT_KNIFE_SETMODEL_freeze1_b7_ba10000)

def _CASE_00540_BOOT_KNIFE_SETMODEL_freeze0_b0_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00540_BOOT_KNIFE_SETMODEL_freeze0_b0_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00540_BOOT_KNIFE_SETMODEL_freeze0_b0_ba0", _CASE_00540_BOOT_KNIFE_SETMODEL_freeze0_b0_ba0)

def _CASE_00541_BOOT_KNIFE_SETMODEL_freeze0_b0_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00541_BOOT_KNIFE_SETMODEL_freeze0_b0_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00541_BOOT_KNIFE_SETMODEL_freeze0_b0_ba500", _CASE_00541_BOOT_KNIFE_SETMODEL_freeze0_b0_ba500)

def _CASE_00542_BOOT_KNIFE_SETMODEL_freeze0_b0_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00542_BOOT_KNIFE_SETMODEL_freeze0_b0_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00542_BOOT_KNIFE_SETMODEL_freeze0_b0_ba1500", _CASE_00542_BOOT_KNIFE_SETMODEL_freeze0_b0_ba1500)

def _CASE_00543_BOOT_KNIFE_SETMODEL_freeze0_b0_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00543_BOOT_KNIFE_SETMODEL_freeze0_b0_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00543_BOOT_KNIFE_SETMODEL_freeze0_b0_ba2999", _CASE_00543_BOOT_KNIFE_SETMODEL_freeze0_b0_ba2999)

def _CASE_00544_BOOT_KNIFE_SETMODEL_freeze0_b0_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00544_BOOT_KNIFE_SETMODEL_freeze0_b0_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00544_BOOT_KNIFE_SETMODEL_freeze0_b0_ba3000", _CASE_00544_BOOT_KNIFE_SETMODEL_freeze0_b0_ba3000)

def _CASE_00545_BOOT_KNIFE_SETMODEL_freeze0_b0_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00545_BOOT_KNIFE_SETMODEL_freeze0_b0_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00545_BOOT_KNIFE_SETMODEL_freeze0_b0_ba10000", _CASE_00545_BOOT_KNIFE_SETMODEL_freeze0_b0_ba10000)

def _CASE_00546_BOOT_KNIFE_SETMODEL_freeze0_b1_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00546_BOOT_KNIFE_SETMODEL_freeze0_b1_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00546_BOOT_KNIFE_SETMODEL_freeze0_b1_ba0", _CASE_00546_BOOT_KNIFE_SETMODEL_freeze0_b1_ba0)

def _CASE_00547_BOOT_KNIFE_SETMODEL_freeze0_b1_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00547_BOOT_KNIFE_SETMODEL_freeze0_b1_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00547_BOOT_KNIFE_SETMODEL_freeze0_b1_ba500", _CASE_00547_BOOT_KNIFE_SETMODEL_freeze0_b1_ba500)

def _CASE_00548_BOOT_KNIFE_SETMODEL_freeze0_b1_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00548_BOOT_KNIFE_SETMODEL_freeze0_b1_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00548_BOOT_KNIFE_SETMODEL_freeze0_b1_ba1500", _CASE_00548_BOOT_KNIFE_SETMODEL_freeze0_b1_ba1500)

def _CASE_00549_BOOT_KNIFE_SETMODEL_freeze0_b1_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00549_BOOT_KNIFE_SETMODEL_freeze0_b1_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00549_BOOT_KNIFE_SETMODEL_freeze0_b1_ba2999", _CASE_00549_BOOT_KNIFE_SETMODEL_freeze0_b1_ba2999)

def _CASE_00550_BOOT_KNIFE_SETMODEL_freeze0_b1_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00550_BOOT_KNIFE_SETMODEL_freeze0_b1_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00550_BOOT_KNIFE_SETMODEL_freeze0_b1_ba3000", _CASE_00550_BOOT_KNIFE_SETMODEL_freeze0_b1_ba3000)

def _CASE_00551_BOOT_KNIFE_SETMODEL_freeze0_b1_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00551_BOOT_KNIFE_SETMODEL_freeze0_b1_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00551_BOOT_KNIFE_SETMODEL_freeze0_b1_ba10000", _CASE_00551_BOOT_KNIFE_SETMODEL_freeze0_b1_ba10000)

def _CASE_00552_BOOT_KNIFE_SETMODEL_freeze0_b2_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00552_BOOT_KNIFE_SETMODEL_freeze0_b2_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00552_BOOT_KNIFE_SETMODEL_freeze0_b2_ba0", _CASE_00552_BOOT_KNIFE_SETMODEL_freeze0_b2_ba0)

def _CASE_00553_BOOT_KNIFE_SETMODEL_freeze0_b2_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00553_BOOT_KNIFE_SETMODEL_freeze0_b2_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00553_BOOT_KNIFE_SETMODEL_freeze0_b2_ba500", _CASE_00553_BOOT_KNIFE_SETMODEL_freeze0_b2_ba500)

def _CASE_00554_BOOT_KNIFE_SETMODEL_freeze0_b2_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00554_BOOT_KNIFE_SETMODEL_freeze0_b2_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00554_BOOT_KNIFE_SETMODEL_freeze0_b2_ba1500", _CASE_00554_BOOT_KNIFE_SETMODEL_freeze0_b2_ba1500)

def _CASE_00555_BOOT_KNIFE_SETMODEL_freeze0_b2_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00555_BOOT_KNIFE_SETMODEL_freeze0_b2_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00555_BOOT_KNIFE_SETMODEL_freeze0_b2_ba2999", _CASE_00555_BOOT_KNIFE_SETMODEL_freeze0_b2_ba2999)

def _CASE_00556_BOOT_KNIFE_SETMODEL_freeze0_b2_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00556_BOOT_KNIFE_SETMODEL_freeze0_b2_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00556_BOOT_KNIFE_SETMODEL_freeze0_b2_ba3000", _CASE_00556_BOOT_KNIFE_SETMODEL_freeze0_b2_ba3000)

def _CASE_00557_BOOT_KNIFE_SETMODEL_freeze0_b2_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00557_BOOT_KNIFE_SETMODEL_freeze0_b2_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00557_BOOT_KNIFE_SETMODEL_freeze0_b2_ba10000", _CASE_00557_BOOT_KNIFE_SETMODEL_freeze0_b2_ba10000)

def _CASE_00558_BOOT_KNIFE_SETMODEL_freeze0_b3_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00558_BOOT_KNIFE_SETMODEL_freeze0_b3_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00558_BOOT_KNIFE_SETMODEL_freeze0_b3_ba0", _CASE_00558_BOOT_KNIFE_SETMODEL_freeze0_b3_ba0)

def _CASE_00559_BOOT_KNIFE_SETMODEL_freeze0_b3_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00559_BOOT_KNIFE_SETMODEL_freeze0_b3_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00559_BOOT_KNIFE_SETMODEL_freeze0_b3_ba500", _CASE_00559_BOOT_KNIFE_SETMODEL_freeze0_b3_ba500)

def _CASE_00560_BOOT_KNIFE_SETMODEL_freeze0_b3_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00560_BOOT_KNIFE_SETMODEL_freeze0_b3_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00560_BOOT_KNIFE_SETMODEL_freeze0_b3_ba1500", _CASE_00560_BOOT_KNIFE_SETMODEL_freeze0_b3_ba1500)

def _CASE_00561_BOOT_KNIFE_SETMODEL_freeze0_b3_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00561_BOOT_KNIFE_SETMODEL_freeze0_b3_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00561_BOOT_KNIFE_SETMODEL_freeze0_b3_ba2999", _CASE_00561_BOOT_KNIFE_SETMODEL_freeze0_b3_ba2999)

def _CASE_00562_BOOT_KNIFE_SETMODEL_freeze0_b3_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00562_BOOT_KNIFE_SETMODEL_freeze0_b3_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00562_BOOT_KNIFE_SETMODEL_freeze0_b3_ba3000", _CASE_00562_BOOT_KNIFE_SETMODEL_freeze0_b3_ba3000)

def _CASE_00563_BOOT_KNIFE_SETMODEL_freeze0_b3_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00563_BOOT_KNIFE_SETMODEL_freeze0_b3_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00563_BOOT_KNIFE_SETMODEL_freeze0_b3_ba10000", _CASE_00563_BOOT_KNIFE_SETMODEL_freeze0_b3_ba10000)

def _CASE_00564_BOOT_KNIFE_SETMODEL_freeze0_b6_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00564_BOOT_KNIFE_SETMODEL_freeze0_b6_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00564_BOOT_KNIFE_SETMODEL_freeze0_b6_ba0", _CASE_00564_BOOT_KNIFE_SETMODEL_freeze0_b6_ba0)

def _CASE_00565_BOOT_KNIFE_SETMODEL_freeze0_b6_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00565_BOOT_KNIFE_SETMODEL_freeze0_b6_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00565_BOOT_KNIFE_SETMODEL_freeze0_b6_ba500", _CASE_00565_BOOT_KNIFE_SETMODEL_freeze0_b6_ba500)

def _CASE_00566_BOOT_KNIFE_SETMODEL_freeze0_b6_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00566_BOOT_KNIFE_SETMODEL_freeze0_b6_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00566_BOOT_KNIFE_SETMODEL_freeze0_b6_ba1500", _CASE_00566_BOOT_KNIFE_SETMODEL_freeze0_b6_ba1500)

def _CASE_00567_BOOT_KNIFE_SETMODEL_freeze0_b6_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00567_BOOT_KNIFE_SETMODEL_freeze0_b6_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00567_BOOT_KNIFE_SETMODEL_freeze0_b6_ba2999", _CASE_00567_BOOT_KNIFE_SETMODEL_freeze0_b6_ba2999)

def _CASE_00568_BOOT_KNIFE_SETMODEL_freeze0_b6_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00568_BOOT_KNIFE_SETMODEL_freeze0_b6_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00568_BOOT_KNIFE_SETMODEL_freeze0_b6_ba3000", _CASE_00568_BOOT_KNIFE_SETMODEL_freeze0_b6_ba3000)

def _CASE_00569_BOOT_KNIFE_SETMODEL_freeze0_b6_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00569_BOOT_KNIFE_SETMODEL_freeze0_b6_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00569_BOOT_KNIFE_SETMODEL_freeze0_b6_ba10000", _CASE_00569_BOOT_KNIFE_SETMODEL_freeze0_b6_ba10000)

def _CASE_00570_BOOT_KNIFE_SETMODEL_freeze0_b7_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00570_BOOT_KNIFE_SETMODEL_freeze0_b7_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00570_BOOT_KNIFE_SETMODEL_freeze0_b7_ba0", _CASE_00570_BOOT_KNIFE_SETMODEL_freeze0_b7_ba0)

def _CASE_00571_BOOT_KNIFE_SETMODEL_freeze0_b7_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00571_BOOT_KNIFE_SETMODEL_freeze0_b7_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00571_BOOT_KNIFE_SETMODEL_freeze0_b7_ba500", _CASE_00571_BOOT_KNIFE_SETMODEL_freeze0_b7_ba500)

def _CASE_00572_BOOT_KNIFE_SETMODEL_freeze0_b7_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00572_BOOT_KNIFE_SETMODEL_freeze0_b7_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00572_BOOT_KNIFE_SETMODEL_freeze0_b7_ba1500", _CASE_00572_BOOT_KNIFE_SETMODEL_freeze0_b7_ba1500)

def _CASE_00573_BOOT_KNIFE_SETMODEL_freeze0_b7_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00573_BOOT_KNIFE_SETMODEL_freeze0_b7_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00573_BOOT_KNIFE_SETMODEL_freeze0_b7_ba2999", _CASE_00573_BOOT_KNIFE_SETMODEL_freeze0_b7_ba2999)

def _CASE_00574_BOOT_KNIFE_SETMODEL_freeze0_b7_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00574_BOOT_KNIFE_SETMODEL_freeze0_b7_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00574_BOOT_KNIFE_SETMODEL_freeze0_b7_ba3000", _CASE_00574_BOOT_KNIFE_SETMODEL_freeze0_b7_ba3000)

def _CASE_00575_BOOT_KNIFE_SETMODEL_freeze0_b7_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00575_BOOT_KNIFE_SETMODEL_freeze0_b7_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00575_BOOT_KNIFE_SETMODEL_freeze0_b7_ba10000", _CASE_00575_BOOT_KNIFE_SETMODEL_freeze0_b7_ba10000)

def _CASE_00576_BOOT_KNIFE_SETMODEL_ipc_busy1_b0_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00576_BOOT_KNIFE_SETMODEL_ipc_busy1_b0_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00576_BOOT_KNIFE_SETMODEL_ipc_busy1_b0_ba0", _CASE_00576_BOOT_KNIFE_SETMODEL_ipc_busy1_b0_ba0)

def _CASE_00577_BOOT_KNIFE_SETMODEL_ipc_busy1_b0_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00577_BOOT_KNIFE_SETMODEL_ipc_busy1_b0_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00577_BOOT_KNIFE_SETMODEL_ipc_busy1_b0_ba500", _CASE_00577_BOOT_KNIFE_SETMODEL_ipc_busy1_b0_ba500)

def _CASE_00578_BOOT_KNIFE_SETMODEL_ipc_busy1_b0_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00578_BOOT_KNIFE_SETMODEL_ipc_busy1_b0_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00578_BOOT_KNIFE_SETMODEL_ipc_busy1_b0_ba1500", _CASE_00578_BOOT_KNIFE_SETMODEL_ipc_busy1_b0_ba1500)

def _CASE_00579_BOOT_KNIFE_SETMODEL_ipc_busy1_b0_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00579_BOOT_KNIFE_SETMODEL_ipc_busy1_b0_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00579_BOOT_KNIFE_SETMODEL_ipc_busy1_b0_ba2999", _CASE_00579_BOOT_KNIFE_SETMODEL_ipc_busy1_b0_ba2999)

def _CASE_00580_BOOT_KNIFE_SETMODEL_ipc_busy1_b0_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00580_BOOT_KNIFE_SETMODEL_ipc_busy1_b0_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00580_BOOT_KNIFE_SETMODEL_ipc_busy1_b0_ba3000", _CASE_00580_BOOT_KNIFE_SETMODEL_ipc_busy1_b0_ba3000)

def _CASE_00581_BOOT_KNIFE_SETMODEL_ipc_busy1_b0_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00581_BOOT_KNIFE_SETMODEL_ipc_busy1_b0_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00581_BOOT_KNIFE_SETMODEL_ipc_busy1_b0_ba10000", _CASE_00581_BOOT_KNIFE_SETMODEL_ipc_busy1_b0_ba10000)

def _CASE_00582_BOOT_KNIFE_SETMODEL_ipc_busy1_b1_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00582_BOOT_KNIFE_SETMODEL_ipc_busy1_b1_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00582_BOOT_KNIFE_SETMODEL_ipc_busy1_b1_ba0", _CASE_00582_BOOT_KNIFE_SETMODEL_ipc_busy1_b1_ba0)

def _CASE_00583_BOOT_KNIFE_SETMODEL_ipc_busy1_b1_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00583_BOOT_KNIFE_SETMODEL_ipc_busy1_b1_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00583_BOOT_KNIFE_SETMODEL_ipc_busy1_b1_ba500", _CASE_00583_BOOT_KNIFE_SETMODEL_ipc_busy1_b1_ba500)

def _CASE_00584_BOOT_KNIFE_SETMODEL_ipc_busy1_b1_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00584_BOOT_KNIFE_SETMODEL_ipc_busy1_b1_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00584_BOOT_KNIFE_SETMODEL_ipc_busy1_b1_ba1500", _CASE_00584_BOOT_KNIFE_SETMODEL_ipc_busy1_b1_ba1500)

def _CASE_00585_BOOT_KNIFE_SETMODEL_ipc_busy1_b1_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00585_BOOT_KNIFE_SETMODEL_ipc_busy1_b1_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00585_BOOT_KNIFE_SETMODEL_ipc_busy1_b1_ba2999", _CASE_00585_BOOT_KNIFE_SETMODEL_ipc_busy1_b1_ba2999)

def _CASE_00586_BOOT_KNIFE_SETMODEL_ipc_busy1_b1_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00586_BOOT_KNIFE_SETMODEL_ipc_busy1_b1_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00586_BOOT_KNIFE_SETMODEL_ipc_busy1_b1_ba3000", _CASE_00586_BOOT_KNIFE_SETMODEL_ipc_busy1_b1_ba3000)

def _CASE_00587_BOOT_KNIFE_SETMODEL_ipc_busy1_b1_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00587_BOOT_KNIFE_SETMODEL_ipc_busy1_b1_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00587_BOOT_KNIFE_SETMODEL_ipc_busy1_b1_ba10000", _CASE_00587_BOOT_KNIFE_SETMODEL_ipc_busy1_b1_ba10000)

def _CASE_00588_BOOT_KNIFE_SETMODEL_ipc_busy1_b2_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00588_BOOT_KNIFE_SETMODEL_ipc_busy1_b2_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00588_BOOT_KNIFE_SETMODEL_ipc_busy1_b2_ba0", _CASE_00588_BOOT_KNIFE_SETMODEL_ipc_busy1_b2_ba0)

def _CASE_00589_BOOT_KNIFE_SETMODEL_ipc_busy1_b2_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00589_BOOT_KNIFE_SETMODEL_ipc_busy1_b2_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00589_BOOT_KNIFE_SETMODEL_ipc_busy1_b2_ba500", _CASE_00589_BOOT_KNIFE_SETMODEL_ipc_busy1_b2_ba500)

def _CASE_00590_BOOT_KNIFE_SETMODEL_ipc_busy1_b2_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00590_BOOT_KNIFE_SETMODEL_ipc_busy1_b2_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00590_BOOT_KNIFE_SETMODEL_ipc_busy1_b2_ba1500", _CASE_00590_BOOT_KNIFE_SETMODEL_ipc_busy1_b2_ba1500)

def _CASE_00591_BOOT_KNIFE_SETMODEL_ipc_busy1_b2_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00591_BOOT_KNIFE_SETMODEL_ipc_busy1_b2_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00591_BOOT_KNIFE_SETMODEL_ipc_busy1_b2_ba2999", _CASE_00591_BOOT_KNIFE_SETMODEL_ipc_busy1_b2_ba2999)

def _CASE_00592_BOOT_KNIFE_SETMODEL_ipc_busy1_b2_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00592_BOOT_KNIFE_SETMODEL_ipc_busy1_b2_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00592_BOOT_KNIFE_SETMODEL_ipc_busy1_b2_ba3000", _CASE_00592_BOOT_KNIFE_SETMODEL_ipc_busy1_b2_ba3000)

def _CASE_00593_BOOT_KNIFE_SETMODEL_ipc_busy1_b2_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00593_BOOT_KNIFE_SETMODEL_ipc_busy1_b2_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00593_BOOT_KNIFE_SETMODEL_ipc_busy1_b2_ba10000", _CASE_00593_BOOT_KNIFE_SETMODEL_ipc_busy1_b2_ba10000)

def _CASE_00594_BOOT_KNIFE_SETMODEL_ipc_busy1_b3_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00594_BOOT_KNIFE_SETMODEL_ipc_busy1_b3_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00594_BOOT_KNIFE_SETMODEL_ipc_busy1_b3_ba0", _CASE_00594_BOOT_KNIFE_SETMODEL_ipc_busy1_b3_ba0)

def _CASE_00595_BOOT_KNIFE_SETMODEL_ipc_busy1_b3_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00595_BOOT_KNIFE_SETMODEL_ipc_busy1_b3_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00595_BOOT_KNIFE_SETMODEL_ipc_busy1_b3_ba500", _CASE_00595_BOOT_KNIFE_SETMODEL_ipc_busy1_b3_ba500)

def _CASE_00596_BOOT_KNIFE_SETMODEL_ipc_busy1_b3_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00596_BOOT_KNIFE_SETMODEL_ipc_busy1_b3_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00596_BOOT_KNIFE_SETMODEL_ipc_busy1_b3_ba1500", _CASE_00596_BOOT_KNIFE_SETMODEL_ipc_busy1_b3_ba1500)

def _CASE_00597_BOOT_KNIFE_SETMODEL_ipc_busy1_b3_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00597_BOOT_KNIFE_SETMODEL_ipc_busy1_b3_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00597_BOOT_KNIFE_SETMODEL_ipc_busy1_b3_ba2999", _CASE_00597_BOOT_KNIFE_SETMODEL_ipc_busy1_b3_ba2999)

def _CASE_00598_BOOT_KNIFE_SETMODEL_ipc_busy1_b3_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00598_BOOT_KNIFE_SETMODEL_ipc_busy1_b3_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00598_BOOT_KNIFE_SETMODEL_ipc_busy1_b3_ba3000", _CASE_00598_BOOT_KNIFE_SETMODEL_ipc_busy1_b3_ba3000)

def _CASE_00599_BOOT_KNIFE_SETMODEL_ipc_busy1_b3_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00599_BOOT_KNIFE_SETMODEL_ipc_busy1_b3_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00599_BOOT_KNIFE_SETMODEL_ipc_busy1_b3_ba10000", _CASE_00599_BOOT_KNIFE_SETMODEL_ipc_busy1_b3_ba10000)

def _CASE_00600_BOOT_KNIFE_SETMODEL_ipc_busy1_b6_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00600_BOOT_KNIFE_SETMODEL_ipc_busy1_b6_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00600_BOOT_KNIFE_SETMODEL_ipc_busy1_b6_ba0", _CASE_00600_BOOT_KNIFE_SETMODEL_ipc_busy1_b6_ba0)

def _CASE_00601_BOOT_KNIFE_SETMODEL_ipc_busy1_b6_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00601_BOOT_KNIFE_SETMODEL_ipc_busy1_b6_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00601_BOOT_KNIFE_SETMODEL_ipc_busy1_b6_ba500", _CASE_00601_BOOT_KNIFE_SETMODEL_ipc_busy1_b6_ba500)

def _CASE_00602_BOOT_KNIFE_SETMODEL_ipc_busy1_b6_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00602_BOOT_KNIFE_SETMODEL_ipc_busy1_b6_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00602_BOOT_KNIFE_SETMODEL_ipc_busy1_b6_ba1500", _CASE_00602_BOOT_KNIFE_SETMODEL_ipc_busy1_b6_ba1500)

def _CASE_00603_BOOT_KNIFE_SETMODEL_ipc_busy1_b6_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00603_BOOT_KNIFE_SETMODEL_ipc_busy1_b6_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00603_BOOT_KNIFE_SETMODEL_ipc_busy1_b6_ba2999", _CASE_00603_BOOT_KNIFE_SETMODEL_ipc_busy1_b6_ba2999)

def _CASE_00604_BOOT_KNIFE_SETMODEL_ipc_busy1_b6_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00604_BOOT_KNIFE_SETMODEL_ipc_busy1_b6_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00604_BOOT_KNIFE_SETMODEL_ipc_busy1_b6_ba3000", _CASE_00604_BOOT_KNIFE_SETMODEL_ipc_busy1_b6_ba3000)

def _CASE_00605_BOOT_KNIFE_SETMODEL_ipc_busy1_b6_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00605_BOOT_KNIFE_SETMODEL_ipc_busy1_b6_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00605_BOOT_KNIFE_SETMODEL_ipc_busy1_b6_ba10000", _CASE_00605_BOOT_KNIFE_SETMODEL_ipc_busy1_b6_ba10000)

def _CASE_00606_BOOT_KNIFE_SETMODEL_ipc_busy1_b7_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00606_BOOT_KNIFE_SETMODEL_ipc_busy1_b7_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00606_BOOT_KNIFE_SETMODEL_ipc_busy1_b7_ba0", _CASE_00606_BOOT_KNIFE_SETMODEL_ipc_busy1_b7_ba0)

def _CASE_00607_BOOT_KNIFE_SETMODEL_ipc_busy1_b7_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00607_BOOT_KNIFE_SETMODEL_ipc_busy1_b7_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00607_BOOT_KNIFE_SETMODEL_ipc_busy1_b7_ba500", _CASE_00607_BOOT_KNIFE_SETMODEL_ipc_busy1_b7_ba500)

def _CASE_00608_BOOT_KNIFE_SETMODEL_ipc_busy1_b7_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00608_BOOT_KNIFE_SETMODEL_ipc_busy1_b7_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00608_BOOT_KNIFE_SETMODEL_ipc_busy1_b7_ba1500", _CASE_00608_BOOT_KNIFE_SETMODEL_ipc_busy1_b7_ba1500)

def _CASE_00609_BOOT_KNIFE_SETMODEL_ipc_busy1_b7_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00609_BOOT_KNIFE_SETMODEL_ipc_busy1_b7_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00609_BOOT_KNIFE_SETMODEL_ipc_busy1_b7_ba2999", _CASE_00609_BOOT_KNIFE_SETMODEL_ipc_busy1_b7_ba2999)

def _CASE_00610_BOOT_KNIFE_SETMODEL_ipc_busy1_b7_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00610_BOOT_KNIFE_SETMODEL_ipc_busy1_b7_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00610_BOOT_KNIFE_SETMODEL_ipc_busy1_b7_ba3000", _CASE_00610_BOOT_KNIFE_SETMODEL_ipc_busy1_b7_ba3000)

def _CASE_00611_BOOT_KNIFE_SETMODEL_ipc_busy1_b7_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=True,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00611_BOOT_KNIFE_SETMODEL_ipc_busy1_b7_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00611_BOOT_KNIFE_SETMODEL_ipc_busy1_b7_ba10000", _CASE_00611_BOOT_KNIFE_SETMODEL_ipc_busy1_b7_ba10000)

def _CASE_00612_BOOT_KNIFE_SETMODEL_ipc_busy0_b0_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00612_BOOT_KNIFE_SETMODEL_ipc_busy0_b0_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00612_BOOT_KNIFE_SETMODEL_ipc_busy0_b0_ba0", _CASE_00612_BOOT_KNIFE_SETMODEL_ipc_busy0_b0_ba0)

def _CASE_00613_BOOT_KNIFE_SETMODEL_ipc_busy0_b0_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00613_BOOT_KNIFE_SETMODEL_ipc_busy0_b0_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00613_BOOT_KNIFE_SETMODEL_ipc_busy0_b0_ba500", _CASE_00613_BOOT_KNIFE_SETMODEL_ipc_busy0_b0_ba500)

def _CASE_00614_BOOT_KNIFE_SETMODEL_ipc_busy0_b0_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00614_BOOT_KNIFE_SETMODEL_ipc_busy0_b0_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00614_BOOT_KNIFE_SETMODEL_ipc_busy0_b0_ba1500", _CASE_00614_BOOT_KNIFE_SETMODEL_ipc_busy0_b0_ba1500)

def _CASE_00615_BOOT_KNIFE_SETMODEL_ipc_busy0_b0_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00615_BOOT_KNIFE_SETMODEL_ipc_busy0_b0_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00615_BOOT_KNIFE_SETMODEL_ipc_busy0_b0_ba2999", _CASE_00615_BOOT_KNIFE_SETMODEL_ipc_busy0_b0_ba2999)

def _CASE_00616_BOOT_KNIFE_SETMODEL_ipc_busy0_b0_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00616_BOOT_KNIFE_SETMODEL_ipc_busy0_b0_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00616_BOOT_KNIFE_SETMODEL_ipc_busy0_b0_ba3000", _CASE_00616_BOOT_KNIFE_SETMODEL_ipc_busy0_b0_ba3000)

def _CASE_00617_BOOT_KNIFE_SETMODEL_ipc_busy0_b0_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00617_BOOT_KNIFE_SETMODEL_ipc_busy0_b0_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00617_BOOT_KNIFE_SETMODEL_ipc_busy0_b0_ba10000", _CASE_00617_BOOT_KNIFE_SETMODEL_ipc_busy0_b0_ba10000)

def _CASE_00618_BOOT_KNIFE_SETMODEL_ipc_busy0_b1_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00618_BOOT_KNIFE_SETMODEL_ipc_busy0_b1_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00618_BOOT_KNIFE_SETMODEL_ipc_busy0_b1_ba0", _CASE_00618_BOOT_KNIFE_SETMODEL_ipc_busy0_b1_ba0)

def _CASE_00619_BOOT_KNIFE_SETMODEL_ipc_busy0_b1_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00619_BOOT_KNIFE_SETMODEL_ipc_busy0_b1_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00619_BOOT_KNIFE_SETMODEL_ipc_busy0_b1_ba500", _CASE_00619_BOOT_KNIFE_SETMODEL_ipc_busy0_b1_ba500)

def _CASE_00620_BOOT_KNIFE_SETMODEL_ipc_busy0_b1_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00620_BOOT_KNIFE_SETMODEL_ipc_busy0_b1_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00620_BOOT_KNIFE_SETMODEL_ipc_busy0_b1_ba1500", _CASE_00620_BOOT_KNIFE_SETMODEL_ipc_busy0_b1_ba1500)

def _CASE_00621_BOOT_KNIFE_SETMODEL_ipc_busy0_b1_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00621_BOOT_KNIFE_SETMODEL_ipc_busy0_b1_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00621_BOOT_KNIFE_SETMODEL_ipc_busy0_b1_ba2999", _CASE_00621_BOOT_KNIFE_SETMODEL_ipc_busy0_b1_ba2999)

def _CASE_00622_BOOT_KNIFE_SETMODEL_ipc_busy0_b1_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00622_BOOT_KNIFE_SETMODEL_ipc_busy0_b1_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00622_BOOT_KNIFE_SETMODEL_ipc_busy0_b1_ba3000", _CASE_00622_BOOT_KNIFE_SETMODEL_ipc_busy0_b1_ba3000)

def _CASE_00623_BOOT_KNIFE_SETMODEL_ipc_busy0_b1_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00623_BOOT_KNIFE_SETMODEL_ipc_busy0_b1_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00623_BOOT_KNIFE_SETMODEL_ipc_busy0_b1_ba10000", _CASE_00623_BOOT_KNIFE_SETMODEL_ipc_busy0_b1_ba10000)

def _CASE_00624_BOOT_KNIFE_SETMODEL_ipc_busy0_b2_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00624_BOOT_KNIFE_SETMODEL_ipc_busy0_b2_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00624_BOOT_KNIFE_SETMODEL_ipc_busy0_b2_ba0", _CASE_00624_BOOT_KNIFE_SETMODEL_ipc_busy0_b2_ba0)

def _CASE_00625_BOOT_KNIFE_SETMODEL_ipc_busy0_b2_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00625_BOOT_KNIFE_SETMODEL_ipc_busy0_b2_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00625_BOOT_KNIFE_SETMODEL_ipc_busy0_b2_ba500", _CASE_00625_BOOT_KNIFE_SETMODEL_ipc_busy0_b2_ba500)

def _CASE_00626_BOOT_KNIFE_SETMODEL_ipc_busy0_b2_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00626_BOOT_KNIFE_SETMODEL_ipc_busy0_b2_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00626_BOOT_KNIFE_SETMODEL_ipc_busy0_b2_ba1500", _CASE_00626_BOOT_KNIFE_SETMODEL_ipc_busy0_b2_ba1500)

def _CASE_00627_BOOT_KNIFE_SETMODEL_ipc_busy0_b2_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00627_BOOT_KNIFE_SETMODEL_ipc_busy0_b2_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00627_BOOT_KNIFE_SETMODEL_ipc_busy0_b2_ba2999", _CASE_00627_BOOT_KNIFE_SETMODEL_ipc_busy0_b2_ba2999)

def _CASE_00628_BOOT_KNIFE_SETMODEL_ipc_busy0_b2_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00628_BOOT_KNIFE_SETMODEL_ipc_busy0_b2_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00628_BOOT_KNIFE_SETMODEL_ipc_busy0_b2_ba3000", _CASE_00628_BOOT_KNIFE_SETMODEL_ipc_busy0_b2_ba3000)

def _CASE_00629_BOOT_KNIFE_SETMODEL_ipc_busy0_b2_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00629_BOOT_KNIFE_SETMODEL_ipc_busy0_b2_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00629_BOOT_KNIFE_SETMODEL_ipc_busy0_b2_ba10000", _CASE_00629_BOOT_KNIFE_SETMODEL_ipc_busy0_b2_ba10000)

def _CASE_00630_BOOT_KNIFE_SETMODEL_ipc_busy0_b3_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00630_BOOT_KNIFE_SETMODEL_ipc_busy0_b3_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00630_BOOT_KNIFE_SETMODEL_ipc_busy0_b3_ba0", _CASE_00630_BOOT_KNIFE_SETMODEL_ipc_busy0_b3_ba0)

def _CASE_00631_BOOT_KNIFE_SETMODEL_ipc_busy0_b3_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00631_BOOT_KNIFE_SETMODEL_ipc_busy0_b3_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00631_BOOT_KNIFE_SETMODEL_ipc_busy0_b3_ba500", _CASE_00631_BOOT_KNIFE_SETMODEL_ipc_busy0_b3_ba500)

def _CASE_00632_BOOT_KNIFE_SETMODEL_ipc_busy0_b3_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00632_BOOT_KNIFE_SETMODEL_ipc_busy0_b3_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00632_BOOT_KNIFE_SETMODEL_ipc_busy0_b3_ba1500", _CASE_00632_BOOT_KNIFE_SETMODEL_ipc_busy0_b3_ba1500)

def _CASE_00633_BOOT_KNIFE_SETMODEL_ipc_busy0_b3_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00633_BOOT_KNIFE_SETMODEL_ipc_busy0_b3_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00633_BOOT_KNIFE_SETMODEL_ipc_busy0_b3_ba2999", _CASE_00633_BOOT_KNIFE_SETMODEL_ipc_busy0_b3_ba2999)

def _CASE_00634_BOOT_KNIFE_SETMODEL_ipc_busy0_b3_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00634_BOOT_KNIFE_SETMODEL_ipc_busy0_b3_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00634_BOOT_KNIFE_SETMODEL_ipc_busy0_b3_ba3000", _CASE_00634_BOOT_KNIFE_SETMODEL_ipc_busy0_b3_ba3000)

def _CASE_00635_BOOT_KNIFE_SETMODEL_ipc_busy0_b3_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00635_BOOT_KNIFE_SETMODEL_ipc_busy0_b3_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00635_BOOT_KNIFE_SETMODEL_ipc_busy0_b3_ba10000", _CASE_00635_BOOT_KNIFE_SETMODEL_ipc_busy0_b3_ba10000)

def _CASE_00636_BOOT_KNIFE_SETMODEL_ipc_busy0_b6_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00636_BOOT_KNIFE_SETMODEL_ipc_busy0_b6_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00636_BOOT_KNIFE_SETMODEL_ipc_busy0_b6_ba0", _CASE_00636_BOOT_KNIFE_SETMODEL_ipc_busy0_b6_ba0)

def _CASE_00637_BOOT_KNIFE_SETMODEL_ipc_busy0_b6_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00637_BOOT_KNIFE_SETMODEL_ipc_busy0_b6_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00637_BOOT_KNIFE_SETMODEL_ipc_busy0_b6_ba500", _CASE_00637_BOOT_KNIFE_SETMODEL_ipc_busy0_b6_ba500)

def _CASE_00638_BOOT_KNIFE_SETMODEL_ipc_busy0_b6_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00638_BOOT_KNIFE_SETMODEL_ipc_busy0_b6_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00638_BOOT_KNIFE_SETMODEL_ipc_busy0_b6_ba1500", _CASE_00638_BOOT_KNIFE_SETMODEL_ipc_busy0_b6_ba1500)

def _CASE_00639_BOOT_KNIFE_SETMODEL_ipc_busy0_b6_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00639_BOOT_KNIFE_SETMODEL_ipc_busy0_b6_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00639_BOOT_KNIFE_SETMODEL_ipc_busy0_b6_ba2999", _CASE_00639_BOOT_KNIFE_SETMODEL_ipc_busy0_b6_ba2999)

def _CASE_00640_BOOT_KNIFE_SETMODEL_ipc_busy0_b6_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00640_BOOT_KNIFE_SETMODEL_ipc_busy0_b6_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00640_BOOT_KNIFE_SETMODEL_ipc_busy0_b6_ba3000", _CASE_00640_BOOT_KNIFE_SETMODEL_ipc_busy0_b6_ba3000)

def _CASE_00641_BOOT_KNIFE_SETMODEL_ipc_busy0_b6_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00641_BOOT_KNIFE_SETMODEL_ipc_busy0_b6_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00641_BOOT_KNIFE_SETMODEL_ipc_busy0_b6_ba10000", _CASE_00641_BOOT_KNIFE_SETMODEL_ipc_busy0_b6_ba10000)

def _CASE_00642_BOOT_KNIFE_SETMODEL_ipc_busy0_b7_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00642_BOOT_KNIFE_SETMODEL_ipc_busy0_b7_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00642_BOOT_KNIFE_SETMODEL_ipc_busy0_b7_ba0", _CASE_00642_BOOT_KNIFE_SETMODEL_ipc_busy0_b7_ba0)

def _CASE_00643_BOOT_KNIFE_SETMODEL_ipc_busy0_b7_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00643_BOOT_KNIFE_SETMODEL_ipc_busy0_b7_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00643_BOOT_KNIFE_SETMODEL_ipc_busy0_b7_ba500", _CASE_00643_BOOT_KNIFE_SETMODEL_ipc_busy0_b7_ba500)

def _CASE_00644_BOOT_KNIFE_SETMODEL_ipc_busy0_b7_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00644_BOOT_KNIFE_SETMODEL_ipc_busy0_b7_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00644_BOOT_KNIFE_SETMODEL_ipc_busy0_b7_ba1500", _CASE_00644_BOOT_KNIFE_SETMODEL_ipc_busy0_b7_ba1500)

def _CASE_00645_BOOT_KNIFE_SETMODEL_ipc_busy0_b7_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00645_BOOT_KNIFE_SETMODEL_ipc_busy0_b7_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00645_BOOT_KNIFE_SETMODEL_ipc_busy0_b7_ba2999", _CASE_00645_BOOT_KNIFE_SETMODEL_ipc_busy0_b7_ba2999)

def _CASE_00646_BOOT_KNIFE_SETMODEL_ipc_busy0_b7_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00646_BOOT_KNIFE_SETMODEL_ipc_busy0_b7_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00646_BOOT_KNIFE_SETMODEL_ipc_busy0_b7_ba3000", _CASE_00646_BOOT_KNIFE_SETMODEL_ipc_busy0_b7_ba3000)

def _CASE_00647_BOOT_KNIFE_SETMODEL_ipc_busy0_b7_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00647_BOOT_KNIFE_SETMODEL_ipc_busy0_b7_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00647_BOOT_KNIFE_SETMODEL_ipc_busy0_b7_ba10000", _CASE_00647_BOOT_KNIFE_SETMODEL_ipc_busy0_b7_ba10000)

def _CASE_00648_BOOT_KNIFE_SETMODEL_holding_knife1_b0_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00648_BOOT_KNIFE_SETMODEL_holding_knife1_b0_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00648_BOOT_KNIFE_SETMODEL_holding_knife1_b0_ba0", _CASE_00648_BOOT_KNIFE_SETMODEL_holding_knife1_b0_ba0)

def _CASE_00649_BOOT_KNIFE_SETMODEL_holding_knife1_b0_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00649_BOOT_KNIFE_SETMODEL_holding_knife1_b0_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00649_BOOT_KNIFE_SETMODEL_holding_knife1_b0_ba500", _CASE_00649_BOOT_KNIFE_SETMODEL_holding_knife1_b0_ba500)

def _CASE_00650_BOOT_KNIFE_SETMODEL_holding_knife1_b0_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00650_BOOT_KNIFE_SETMODEL_holding_knife1_b0_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00650_BOOT_KNIFE_SETMODEL_holding_knife1_b0_ba1500", _CASE_00650_BOOT_KNIFE_SETMODEL_holding_knife1_b0_ba1500)

def _CASE_00651_BOOT_KNIFE_SETMODEL_holding_knife1_b0_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00651_BOOT_KNIFE_SETMODEL_holding_knife1_b0_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00651_BOOT_KNIFE_SETMODEL_holding_knife1_b0_ba2999", _CASE_00651_BOOT_KNIFE_SETMODEL_holding_knife1_b0_ba2999)

def _CASE_00652_BOOT_KNIFE_SETMODEL_holding_knife1_b0_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00652_BOOT_KNIFE_SETMODEL_holding_knife1_b0_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00652_BOOT_KNIFE_SETMODEL_holding_knife1_b0_ba3000", _CASE_00652_BOOT_KNIFE_SETMODEL_holding_knife1_b0_ba3000)

def _CASE_00653_BOOT_KNIFE_SETMODEL_holding_knife1_b0_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00653_BOOT_KNIFE_SETMODEL_holding_knife1_b0_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00653_BOOT_KNIFE_SETMODEL_holding_knife1_b0_ba10000", _CASE_00653_BOOT_KNIFE_SETMODEL_holding_knife1_b0_ba10000)

def _CASE_00654_BOOT_KNIFE_SETMODEL_holding_knife1_b1_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00654_BOOT_KNIFE_SETMODEL_holding_knife1_b1_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00654_BOOT_KNIFE_SETMODEL_holding_knife1_b1_ba0", _CASE_00654_BOOT_KNIFE_SETMODEL_holding_knife1_b1_ba0)

def _CASE_00655_BOOT_KNIFE_SETMODEL_holding_knife1_b1_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00655_BOOT_KNIFE_SETMODEL_holding_knife1_b1_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00655_BOOT_KNIFE_SETMODEL_holding_knife1_b1_ba500", _CASE_00655_BOOT_KNIFE_SETMODEL_holding_knife1_b1_ba500)

def _CASE_00656_BOOT_KNIFE_SETMODEL_holding_knife1_b1_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00656_BOOT_KNIFE_SETMODEL_holding_knife1_b1_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00656_BOOT_KNIFE_SETMODEL_holding_knife1_b1_ba1500", _CASE_00656_BOOT_KNIFE_SETMODEL_holding_knife1_b1_ba1500)

def _CASE_00657_BOOT_KNIFE_SETMODEL_holding_knife1_b1_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00657_BOOT_KNIFE_SETMODEL_holding_knife1_b1_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00657_BOOT_KNIFE_SETMODEL_holding_knife1_b1_ba2999", _CASE_00657_BOOT_KNIFE_SETMODEL_holding_knife1_b1_ba2999)

def _CASE_00658_BOOT_KNIFE_SETMODEL_holding_knife1_b1_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00658_BOOT_KNIFE_SETMODEL_holding_knife1_b1_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00658_BOOT_KNIFE_SETMODEL_holding_knife1_b1_ba3000", _CASE_00658_BOOT_KNIFE_SETMODEL_holding_knife1_b1_ba3000)

def _CASE_00659_BOOT_KNIFE_SETMODEL_holding_knife1_b1_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00659_BOOT_KNIFE_SETMODEL_holding_knife1_b1_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00659_BOOT_KNIFE_SETMODEL_holding_knife1_b1_ba10000", _CASE_00659_BOOT_KNIFE_SETMODEL_holding_knife1_b1_ba10000)

def _CASE_00660_BOOT_KNIFE_SETMODEL_holding_knife1_b2_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00660_BOOT_KNIFE_SETMODEL_holding_knife1_b2_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00660_BOOT_KNIFE_SETMODEL_holding_knife1_b2_ba0", _CASE_00660_BOOT_KNIFE_SETMODEL_holding_knife1_b2_ba0)

def _CASE_00661_BOOT_KNIFE_SETMODEL_holding_knife1_b2_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00661_BOOT_KNIFE_SETMODEL_holding_knife1_b2_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00661_BOOT_KNIFE_SETMODEL_holding_knife1_b2_ba500", _CASE_00661_BOOT_KNIFE_SETMODEL_holding_knife1_b2_ba500)

def _CASE_00662_BOOT_KNIFE_SETMODEL_holding_knife1_b2_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00662_BOOT_KNIFE_SETMODEL_holding_knife1_b2_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00662_BOOT_KNIFE_SETMODEL_holding_knife1_b2_ba1500", _CASE_00662_BOOT_KNIFE_SETMODEL_holding_knife1_b2_ba1500)

def _CASE_00663_BOOT_KNIFE_SETMODEL_holding_knife1_b2_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00663_BOOT_KNIFE_SETMODEL_holding_knife1_b2_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00663_BOOT_KNIFE_SETMODEL_holding_knife1_b2_ba2999", _CASE_00663_BOOT_KNIFE_SETMODEL_holding_knife1_b2_ba2999)

def _CASE_00664_BOOT_KNIFE_SETMODEL_holding_knife1_b2_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00664_BOOT_KNIFE_SETMODEL_holding_knife1_b2_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00664_BOOT_KNIFE_SETMODEL_holding_knife1_b2_ba3000", _CASE_00664_BOOT_KNIFE_SETMODEL_holding_knife1_b2_ba3000)

def _CASE_00665_BOOT_KNIFE_SETMODEL_holding_knife1_b2_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00665_BOOT_KNIFE_SETMODEL_holding_knife1_b2_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00665_BOOT_KNIFE_SETMODEL_holding_knife1_b2_ba10000", _CASE_00665_BOOT_KNIFE_SETMODEL_holding_knife1_b2_ba10000)

def _CASE_00666_BOOT_KNIFE_SETMODEL_holding_knife1_b3_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00666_BOOT_KNIFE_SETMODEL_holding_knife1_b3_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00666_BOOT_KNIFE_SETMODEL_holding_knife1_b3_ba0", _CASE_00666_BOOT_KNIFE_SETMODEL_holding_knife1_b3_ba0)

def _CASE_00667_BOOT_KNIFE_SETMODEL_holding_knife1_b3_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00667_BOOT_KNIFE_SETMODEL_holding_knife1_b3_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00667_BOOT_KNIFE_SETMODEL_holding_knife1_b3_ba500", _CASE_00667_BOOT_KNIFE_SETMODEL_holding_knife1_b3_ba500)

def _CASE_00668_BOOT_KNIFE_SETMODEL_holding_knife1_b3_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00668_BOOT_KNIFE_SETMODEL_holding_knife1_b3_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00668_BOOT_KNIFE_SETMODEL_holding_knife1_b3_ba1500", _CASE_00668_BOOT_KNIFE_SETMODEL_holding_knife1_b3_ba1500)

def _CASE_00669_BOOT_KNIFE_SETMODEL_holding_knife1_b3_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00669_BOOT_KNIFE_SETMODEL_holding_knife1_b3_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00669_BOOT_KNIFE_SETMODEL_holding_knife1_b3_ba2999", _CASE_00669_BOOT_KNIFE_SETMODEL_holding_knife1_b3_ba2999)

def _CASE_00670_BOOT_KNIFE_SETMODEL_holding_knife1_b3_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00670_BOOT_KNIFE_SETMODEL_holding_knife1_b3_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00670_BOOT_KNIFE_SETMODEL_holding_knife1_b3_ba3000", _CASE_00670_BOOT_KNIFE_SETMODEL_holding_knife1_b3_ba3000)

def _CASE_00671_BOOT_KNIFE_SETMODEL_holding_knife1_b3_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00671_BOOT_KNIFE_SETMODEL_holding_knife1_b3_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00671_BOOT_KNIFE_SETMODEL_holding_knife1_b3_ba10000", _CASE_00671_BOOT_KNIFE_SETMODEL_holding_knife1_b3_ba10000)

def _CASE_00672_BOOT_KNIFE_SETMODEL_holding_knife1_b6_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00672_BOOT_KNIFE_SETMODEL_holding_knife1_b6_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00672_BOOT_KNIFE_SETMODEL_holding_knife1_b6_ba0", _CASE_00672_BOOT_KNIFE_SETMODEL_holding_knife1_b6_ba0)

def _CASE_00673_BOOT_KNIFE_SETMODEL_holding_knife1_b6_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00673_BOOT_KNIFE_SETMODEL_holding_knife1_b6_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00673_BOOT_KNIFE_SETMODEL_holding_knife1_b6_ba500", _CASE_00673_BOOT_KNIFE_SETMODEL_holding_knife1_b6_ba500)

def _CASE_00674_BOOT_KNIFE_SETMODEL_holding_knife1_b6_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00674_BOOT_KNIFE_SETMODEL_holding_knife1_b6_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00674_BOOT_KNIFE_SETMODEL_holding_knife1_b6_ba1500", _CASE_00674_BOOT_KNIFE_SETMODEL_holding_knife1_b6_ba1500)

def _CASE_00675_BOOT_KNIFE_SETMODEL_holding_knife1_b6_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00675_BOOT_KNIFE_SETMODEL_holding_knife1_b6_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00675_BOOT_KNIFE_SETMODEL_holding_knife1_b6_ba2999", _CASE_00675_BOOT_KNIFE_SETMODEL_holding_knife1_b6_ba2999)

def _CASE_00676_BOOT_KNIFE_SETMODEL_holding_knife1_b6_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00676_BOOT_KNIFE_SETMODEL_holding_knife1_b6_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00676_BOOT_KNIFE_SETMODEL_holding_knife1_b6_ba3000", _CASE_00676_BOOT_KNIFE_SETMODEL_holding_knife1_b6_ba3000)

def _CASE_00677_BOOT_KNIFE_SETMODEL_holding_knife1_b6_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00677_BOOT_KNIFE_SETMODEL_holding_knife1_b6_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00677_BOOT_KNIFE_SETMODEL_holding_knife1_b6_ba10000", _CASE_00677_BOOT_KNIFE_SETMODEL_holding_knife1_b6_ba10000)

def _CASE_00678_BOOT_KNIFE_SETMODEL_holding_knife1_b7_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00678_BOOT_KNIFE_SETMODEL_holding_knife1_b7_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00678_BOOT_KNIFE_SETMODEL_holding_knife1_b7_ba0", _CASE_00678_BOOT_KNIFE_SETMODEL_holding_knife1_b7_ba0)

def _CASE_00679_BOOT_KNIFE_SETMODEL_holding_knife1_b7_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00679_BOOT_KNIFE_SETMODEL_holding_knife1_b7_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00679_BOOT_KNIFE_SETMODEL_holding_knife1_b7_ba500", _CASE_00679_BOOT_KNIFE_SETMODEL_holding_knife1_b7_ba500)

def _CASE_00680_BOOT_KNIFE_SETMODEL_holding_knife1_b7_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00680_BOOT_KNIFE_SETMODEL_holding_knife1_b7_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00680_BOOT_KNIFE_SETMODEL_holding_knife1_b7_ba1500", _CASE_00680_BOOT_KNIFE_SETMODEL_holding_knife1_b7_ba1500)

def _CASE_00681_BOOT_KNIFE_SETMODEL_holding_knife1_b7_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00681_BOOT_KNIFE_SETMODEL_holding_knife1_b7_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00681_BOOT_KNIFE_SETMODEL_holding_knife1_b7_ba2999", _CASE_00681_BOOT_KNIFE_SETMODEL_holding_knife1_b7_ba2999)

def _CASE_00682_BOOT_KNIFE_SETMODEL_holding_knife1_b7_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00682_BOOT_KNIFE_SETMODEL_holding_knife1_b7_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00682_BOOT_KNIFE_SETMODEL_holding_knife1_b7_ba3000", _CASE_00682_BOOT_KNIFE_SETMODEL_holding_knife1_b7_ba3000)

def _CASE_00683_BOOT_KNIFE_SETMODEL_holding_knife1_b7_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00683_BOOT_KNIFE_SETMODEL_holding_knife1_b7_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00683_BOOT_KNIFE_SETMODEL_holding_knife1_b7_ba10000", _CASE_00683_BOOT_KNIFE_SETMODEL_holding_knife1_b7_ba10000)

def _CASE_00684_BOOT_KNIFE_SETMODEL_holding_knife0_b0_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00684_BOOT_KNIFE_SETMODEL_holding_knife0_b0_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00684_BOOT_KNIFE_SETMODEL_holding_knife0_b0_ba0", _CASE_00684_BOOT_KNIFE_SETMODEL_holding_knife0_b0_ba0)

def _CASE_00685_BOOT_KNIFE_SETMODEL_holding_knife0_b0_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00685_BOOT_KNIFE_SETMODEL_holding_knife0_b0_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00685_BOOT_KNIFE_SETMODEL_holding_knife0_b0_ba500", _CASE_00685_BOOT_KNIFE_SETMODEL_holding_knife0_b0_ba500)

def _CASE_00686_BOOT_KNIFE_SETMODEL_holding_knife0_b0_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00686_BOOT_KNIFE_SETMODEL_holding_knife0_b0_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00686_BOOT_KNIFE_SETMODEL_holding_knife0_b0_ba1500", _CASE_00686_BOOT_KNIFE_SETMODEL_holding_knife0_b0_ba1500)

def _CASE_00687_BOOT_KNIFE_SETMODEL_holding_knife0_b0_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00687_BOOT_KNIFE_SETMODEL_holding_knife0_b0_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00687_BOOT_KNIFE_SETMODEL_holding_knife0_b0_ba2999", _CASE_00687_BOOT_KNIFE_SETMODEL_holding_knife0_b0_ba2999)

def _CASE_00688_BOOT_KNIFE_SETMODEL_holding_knife0_b0_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00688_BOOT_KNIFE_SETMODEL_holding_knife0_b0_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00688_BOOT_KNIFE_SETMODEL_holding_knife0_b0_ba3000", _CASE_00688_BOOT_KNIFE_SETMODEL_holding_knife0_b0_ba3000)

def _CASE_00689_BOOT_KNIFE_SETMODEL_holding_knife0_b0_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00689_BOOT_KNIFE_SETMODEL_holding_knife0_b0_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00689_BOOT_KNIFE_SETMODEL_holding_knife0_b0_ba10000", _CASE_00689_BOOT_KNIFE_SETMODEL_holding_knife0_b0_ba10000)

def _CASE_00690_BOOT_KNIFE_SETMODEL_holding_knife0_b1_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00690_BOOT_KNIFE_SETMODEL_holding_knife0_b1_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00690_BOOT_KNIFE_SETMODEL_holding_knife0_b1_ba0", _CASE_00690_BOOT_KNIFE_SETMODEL_holding_knife0_b1_ba0)

def _CASE_00691_BOOT_KNIFE_SETMODEL_holding_knife0_b1_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00691_BOOT_KNIFE_SETMODEL_holding_knife0_b1_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00691_BOOT_KNIFE_SETMODEL_holding_knife0_b1_ba500", _CASE_00691_BOOT_KNIFE_SETMODEL_holding_knife0_b1_ba500)

def _CASE_00692_BOOT_KNIFE_SETMODEL_holding_knife0_b1_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00692_BOOT_KNIFE_SETMODEL_holding_knife0_b1_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00692_BOOT_KNIFE_SETMODEL_holding_knife0_b1_ba1500", _CASE_00692_BOOT_KNIFE_SETMODEL_holding_knife0_b1_ba1500)

def _CASE_00693_BOOT_KNIFE_SETMODEL_holding_knife0_b1_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00693_BOOT_KNIFE_SETMODEL_holding_knife0_b1_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00693_BOOT_KNIFE_SETMODEL_holding_knife0_b1_ba2999", _CASE_00693_BOOT_KNIFE_SETMODEL_holding_knife0_b1_ba2999)

def _CASE_00694_BOOT_KNIFE_SETMODEL_holding_knife0_b1_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00694_BOOT_KNIFE_SETMODEL_holding_knife0_b1_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00694_BOOT_KNIFE_SETMODEL_holding_knife0_b1_ba3000", _CASE_00694_BOOT_KNIFE_SETMODEL_holding_knife0_b1_ba3000)

def _CASE_00695_BOOT_KNIFE_SETMODEL_holding_knife0_b1_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00695_BOOT_KNIFE_SETMODEL_holding_knife0_b1_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00695_BOOT_KNIFE_SETMODEL_holding_knife0_b1_ba10000", _CASE_00695_BOOT_KNIFE_SETMODEL_holding_knife0_b1_ba10000)

def _CASE_00696_BOOT_KNIFE_SETMODEL_holding_knife0_b2_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00696_BOOT_KNIFE_SETMODEL_holding_knife0_b2_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00696_BOOT_KNIFE_SETMODEL_holding_knife0_b2_ba0", _CASE_00696_BOOT_KNIFE_SETMODEL_holding_knife0_b2_ba0)

def _CASE_00697_BOOT_KNIFE_SETMODEL_holding_knife0_b2_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00697_BOOT_KNIFE_SETMODEL_holding_knife0_b2_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00697_BOOT_KNIFE_SETMODEL_holding_knife0_b2_ba500", _CASE_00697_BOOT_KNIFE_SETMODEL_holding_knife0_b2_ba500)

def _CASE_00698_BOOT_KNIFE_SETMODEL_holding_knife0_b2_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00698_BOOT_KNIFE_SETMODEL_holding_knife0_b2_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00698_BOOT_KNIFE_SETMODEL_holding_knife0_b2_ba1500", _CASE_00698_BOOT_KNIFE_SETMODEL_holding_knife0_b2_ba1500)

def _CASE_00699_BOOT_KNIFE_SETMODEL_holding_knife0_b2_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00699_BOOT_KNIFE_SETMODEL_holding_knife0_b2_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00699_BOOT_KNIFE_SETMODEL_holding_knife0_b2_ba2999", _CASE_00699_BOOT_KNIFE_SETMODEL_holding_knife0_b2_ba2999)

def _CASE_00700_BOOT_KNIFE_SETMODEL_holding_knife0_b2_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00700_BOOT_KNIFE_SETMODEL_holding_knife0_b2_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00700_BOOT_KNIFE_SETMODEL_holding_knife0_b2_ba3000", _CASE_00700_BOOT_KNIFE_SETMODEL_holding_knife0_b2_ba3000)

def _CASE_00701_BOOT_KNIFE_SETMODEL_holding_knife0_b2_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00701_BOOT_KNIFE_SETMODEL_holding_knife0_b2_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00701_BOOT_KNIFE_SETMODEL_holding_knife0_b2_ba10000", _CASE_00701_BOOT_KNIFE_SETMODEL_holding_knife0_b2_ba10000)

def _CASE_00702_BOOT_KNIFE_SETMODEL_holding_knife0_b3_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00702_BOOT_KNIFE_SETMODEL_holding_knife0_b3_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00702_BOOT_KNIFE_SETMODEL_holding_knife0_b3_ba0", _CASE_00702_BOOT_KNIFE_SETMODEL_holding_knife0_b3_ba0)

def _CASE_00703_BOOT_KNIFE_SETMODEL_holding_knife0_b3_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00703_BOOT_KNIFE_SETMODEL_holding_knife0_b3_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00703_BOOT_KNIFE_SETMODEL_holding_knife0_b3_ba500", _CASE_00703_BOOT_KNIFE_SETMODEL_holding_knife0_b3_ba500)

def _CASE_00704_BOOT_KNIFE_SETMODEL_holding_knife0_b3_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00704_BOOT_KNIFE_SETMODEL_holding_knife0_b3_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00704_BOOT_KNIFE_SETMODEL_holding_knife0_b3_ba1500", _CASE_00704_BOOT_KNIFE_SETMODEL_holding_knife0_b3_ba1500)

def _CASE_00705_BOOT_KNIFE_SETMODEL_holding_knife0_b3_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00705_BOOT_KNIFE_SETMODEL_holding_knife0_b3_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00705_BOOT_KNIFE_SETMODEL_holding_knife0_b3_ba2999", _CASE_00705_BOOT_KNIFE_SETMODEL_holding_knife0_b3_ba2999)

def _CASE_00706_BOOT_KNIFE_SETMODEL_holding_knife0_b3_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00706_BOOT_KNIFE_SETMODEL_holding_knife0_b3_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00706_BOOT_KNIFE_SETMODEL_holding_knife0_b3_ba3000", _CASE_00706_BOOT_KNIFE_SETMODEL_holding_knife0_b3_ba3000)

def _CASE_00707_BOOT_KNIFE_SETMODEL_holding_knife0_b3_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00707_BOOT_KNIFE_SETMODEL_holding_knife0_b3_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00707_BOOT_KNIFE_SETMODEL_holding_knife0_b3_ba10000", _CASE_00707_BOOT_KNIFE_SETMODEL_holding_knife0_b3_ba10000)

def _CASE_00708_BOOT_KNIFE_SETMODEL_holding_knife0_b6_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00708_BOOT_KNIFE_SETMODEL_holding_knife0_b6_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00708_BOOT_KNIFE_SETMODEL_holding_knife0_b6_ba0", _CASE_00708_BOOT_KNIFE_SETMODEL_holding_knife0_b6_ba0)

def _CASE_00709_BOOT_KNIFE_SETMODEL_holding_knife0_b6_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00709_BOOT_KNIFE_SETMODEL_holding_knife0_b6_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00709_BOOT_KNIFE_SETMODEL_holding_knife0_b6_ba500", _CASE_00709_BOOT_KNIFE_SETMODEL_holding_knife0_b6_ba500)

def _CASE_00710_BOOT_KNIFE_SETMODEL_holding_knife0_b6_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00710_BOOT_KNIFE_SETMODEL_holding_knife0_b6_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00710_BOOT_KNIFE_SETMODEL_holding_knife0_b6_ba1500", _CASE_00710_BOOT_KNIFE_SETMODEL_holding_knife0_b6_ba1500)

def _CASE_00711_BOOT_KNIFE_SETMODEL_holding_knife0_b6_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00711_BOOT_KNIFE_SETMODEL_holding_knife0_b6_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00711_BOOT_KNIFE_SETMODEL_holding_knife0_b6_ba2999", _CASE_00711_BOOT_KNIFE_SETMODEL_holding_knife0_b6_ba2999)

def _CASE_00712_BOOT_KNIFE_SETMODEL_holding_knife0_b6_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00712_BOOT_KNIFE_SETMODEL_holding_knife0_b6_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00712_BOOT_KNIFE_SETMODEL_holding_knife0_b6_ba3000", _CASE_00712_BOOT_KNIFE_SETMODEL_holding_knife0_b6_ba3000)

def _CASE_00713_BOOT_KNIFE_SETMODEL_holding_knife0_b6_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00713_BOOT_KNIFE_SETMODEL_holding_knife0_b6_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00713_BOOT_KNIFE_SETMODEL_holding_knife0_b6_ba10000", _CASE_00713_BOOT_KNIFE_SETMODEL_holding_knife0_b6_ba10000)

def _CASE_00714_BOOT_KNIFE_SETMODEL_holding_knife0_b7_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00714_BOOT_KNIFE_SETMODEL_holding_knife0_b7_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00714_BOOT_KNIFE_SETMODEL_holding_knife0_b7_ba0", _CASE_00714_BOOT_KNIFE_SETMODEL_holding_knife0_b7_ba0)

def _CASE_00715_BOOT_KNIFE_SETMODEL_holding_knife0_b7_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00715_BOOT_KNIFE_SETMODEL_holding_knife0_b7_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00715_BOOT_KNIFE_SETMODEL_holding_knife0_b7_ba500", _CASE_00715_BOOT_KNIFE_SETMODEL_holding_knife0_b7_ba500)

def _CASE_00716_BOOT_KNIFE_SETMODEL_holding_knife0_b7_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00716_BOOT_KNIFE_SETMODEL_holding_knife0_b7_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00716_BOOT_KNIFE_SETMODEL_holding_knife0_b7_ba1500", _CASE_00716_BOOT_KNIFE_SETMODEL_holding_knife0_b7_ba1500)

def _CASE_00717_BOOT_KNIFE_SETMODEL_holding_knife0_b7_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00717_BOOT_KNIFE_SETMODEL_holding_knife0_b7_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00717_BOOT_KNIFE_SETMODEL_holding_knife0_b7_ba2999", _CASE_00717_BOOT_KNIFE_SETMODEL_holding_knife0_b7_ba2999)

def _CASE_00718_BOOT_KNIFE_SETMODEL_holding_knife0_b7_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00718_BOOT_KNIFE_SETMODEL_holding_knife0_b7_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00718_BOOT_KNIFE_SETMODEL_holding_knife0_b7_ba3000", _CASE_00718_BOOT_KNIFE_SETMODEL_holding_knife0_b7_ba3000)

def _CASE_00719_BOOT_KNIFE_SETMODEL_holding_knife0_b7_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00719_BOOT_KNIFE_SETMODEL_holding_knife0_b7_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00719_BOOT_KNIFE_SETMODEL_holding_knife0_b7_ba10000", _CASE_00719_BOOT_KNIFE_SETMODEL_holding_knife0_b7_ba10000)

def _CASE_00720_BOOT_KNIFE_SETMODEL_hud_ok1_b0_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00720_BOOT_KNIFE_SETMODEL_hud_ok1_b0_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00720_BOOT_KNIFE_SETMODEL_hud_ok1_b0_ba0", _CASE_00720_BOOT_KNIFE_SETMODEL_hud_ok1_b0_ba0)

def _CASE_00721_BOOT_KNIFE_SETMODEL_hud_ok1_b0_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00721_BOOT_KNIFE_SETMODEL_hud_ok1_b0_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00721_BOOT_KNIFE_SETMODEL_hud_ok1_b0_ba500", _CASE_00721_BOOT_KNIFE_SETMODEL_hud_ok1_b0_ba500)

def _CASE_00722_BOOT_KNIFE_SETMODEL_hud_ok1_b0_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00722_BOOT_KNIFE_SETMODEL_hud_ok1_b0_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00722_BOOT_KNIFE_SETMODEL_hud_ok1_b0_ba1500", _CASE_00722_BOOT_KNIFE_SETMODEL_hud_ok1_b0_ba1500)

def _CASE_00723_BOOT_KNIFE_SETMODEL_hud_ok1_b0_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00723_BOOT_KNIFE_SETMODEL_hud_ok1_b0_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00723_BOOT_KNIFE_SETMODEL_hud_ok1_b0_ba2999", _CASE_00723_BOOT_KNIFE_SETMODEL_hud_ok1_b0_ba2999)

def _CASE_00724_BOOT_KNIFE_SETMODEL_hud_ok1_b0_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00724_BOOT_KNIFE_SETMODEL_hud_ok1_b0_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00724_BOOT_KNIFE_SETMODEL_hud_ok1_b0_ba3000", _CASE_00724_BOOT_KNIFE_SETMODEL_hud_ok1_b0_ba3000)

def _CASE_00725_BOOT_KNIFE_SETMODEL_hud_ok1_b0_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00725_BOOT_KNIFE_SETMODEL_hud_ok1_b0_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00725_BOOT_KNIFE_SETMODEL_hud_ok1_b0_ba10000", _CASE_00725_BOOT_KNIFE_SETMODEL_hud_ok1_b0_ba10000)

def _CASE_00726_BOOT_KNIFE_SETMODEL_hud_ok1_b1_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00726_BOOT_KNIFE_SETMODEL_hud_ok1_b1_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00726_BOOT_KNIFE_SETMODEL_hud_ok1_b1_ba0", _CASE_00726_BOOT_KNIFE_SETMODEL_hud_ok1_b1_ba0)

def _CASE_00727_BOOT_KNIFE_SETMODEL_hud_ok1_b1_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00727_BOOT_KNIFE_SETMODEL_hud_ok1_b1_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00727_BOOT_KNIFE_SETMODEL_hud_ok1_b1_ba500", _CASE_00727_BOOT_KNIFE_SETMODEL_hud_ok1_b1_ba500)

def _CASE_00728_BOOT_KNIFE_SETMODEL_hud_ok1_b1_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00728_BOOT_KNIFE_SETMODEL_hud_ok1_b1_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00728_BOOT_KNIFE_SETMODEL_hud_ok1_b1_ba1500", _CASE_00728_BOOT_KNIFE_SETMODEL_hud_ok1_b1_ba1500)

def _CASE_00729_BOOT_KNIFE_SETMODEL_hud_ok1_b1_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00729_BOOT_KNIFE_SETMODEL_hud_ok1_b1_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00729_BOOT_KNIFE_SETMODEL_hud_ok1_b1_ba2999", _CASE_00729_BOOT_KNIFE_SETMODEL_hud_ok1_b1_ba2999)

def _CASE_00730_BOOT_KNIFE_SETMODEL_hud_ok1_b1_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00730_BOOT_KNIFE_SETMODEL_hud_ok1_b1_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00730_BOOT_KNIFE_SETMODEL_hud_ok1_b1_ba3000", _CASE_00730_BOOT_KNIFE_SETMODEL_hud_ok1_b1_ba3000)

def _CASE_00731_BOOT_KNIFE_SETMODEL_hud_ok1_b1_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00731_BOOT_KNIFE_SETMODEL_hud_ok1_b1_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00731_BOOT_KNIFE_SETMODEL_hud_ok1_b1_ba10000", _CASE_00731_BOOT_KNIFE_SETMODEL_hud_ok1_b1_ba10000)

def _CASE_00732_BOOT_KNIFE_SETMODEL_hud_ok1_b2_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00732_BOOT_KNIFE_SETMODEL_hud_ok1_b2_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00732_BOOT_KNIFE_SETMODEL_hud_ok1_b2_ba0", _CASE_00732_BOOT_KNIFE_SETMODEL_hud_ok1_b2_ba0)

def _CASE_00733_BOOT_KNIFE_SETMODEL_hud_ok1_b2_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00733_BOOT_KNIFE_SETMODEL_hud_ok1_b2_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00733_BOOT_KNIFE_SETMODEL_hud_ok1_b2_ba500", _CASE_00733_BOOT_KNIFE_SETMODEL_hud_ok1_b2_ba500)

def _CASE_00734_BOOT_KNIFE_SETMODEL_hud_ok1_b2_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00734_BOOT_KNIFE_SETMODEL_hud_ok1_b2_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00734_BOOT_KNIFE_SETMODEL_hud_ok1_b2_ba1500", _CASE_00734_BOOT_KNIFE_SETMODEL_hud_ok1_b2_ba1500)

def _CASE_00735_BOOT_KNIFE_SETMODEL_hud_ok1_b2_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00735_BOOT_KNIFE_SETMODEL_hud_ok1_b2_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00735_BOOT_KNIFE_SETMODEL_hud_ok1_b2_ba2999", _CASE_00735_BOOT_KNIFE_SETMODEL_hud_ok1_b2_ba2999)

def _CASE_00736_BOOT_KNIFE_SETMODEL_hud_ok1_b2_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00736_BOOT_KNIFE_SETMODEL_hud_ok1_b2_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00736_BOOT_KNIFE_SETMODEL_hud_ok1_b2_ba3000", _CASE_00736_BOOT_KNIFE_SETMODEL_hud_ok1_b2_ba3000)

def _CASE_00737_BOOT_KNIFE_SETMODEL_hud_ok1_b2_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00737_BOOT_KNIFE_SETMODEL_hud_ok1_b2_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00737_BOOT_KNIFE_SETMODEL_hud_ok1_b2_ba10000", _CASE_00737_BOOT_KNIFE_SETMODEL_hud_ok1_b2_ba10000)

def _CASE_00738_BOOT_KNIFE_SETMODEL_hud_ok1_b3_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00738_BOOT_KNIFE_SETMODEL_hud_ok1_b3_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00738_BOOT_KNIFE_SETMODEL_hud_ok1_b3_ba0", _CASE_00738_BOOT_KNIFE_SETMODEL_hud_ok1_b3_ba0)

def _CASE_00739_BOOT_KNIFE_SETMODEL_hud_ok1_b3_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00739_BOOT_KNIFE_SETMODEL_hud_ok1_b3_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00739_BOOT_KNIFE_SETMODEL_hud_ok1_b3_ba500", _CASE_00739_BOOT_KNIFE_SETMODEL_hud_ok1_b3_ba500)

def _CASE_00740_BOOT_KNIFE_SETMODEL_hud_ok1_b3_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00740_BOOT_KNIFE_SETMODEL_hud_ok1_b3_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00740_BOOT_KNIFE_SETMODEL_hud_ok1_b3_ba1500", _CASE_00740_BOOT_KNIFE_SETMODEL_hud_ok1_b3_ba1500)

def _CASE_00741_BOOT_KNIFE_SETMODEL_hud_ok1_b3_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00741_BOOT_KNIFE_SETMODEL_hud_ok1_b3_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00741_BOOT_KNIFE_SETMODEL_hud_ok1_b3_ba2999", _CASE_00741_BOOT_KNIFE_SETMODEL_hud_ok1_b3_ba2999)

def _CASE_00742_BOOT_KNIFE_SETMODEL_hud_ok1_b3_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00742_BOOT_KNIFE_SETMODEL_hud_ok1_b3_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00742_BOOT_KNIFE_SETMODEL_hud_ok1_b3_ba3000", _CASE_00742_BOOT_KNIFE_SETMODEL_hud_ok1_b3_ba3000)

def _CASE_00743_BOOT_KNIFE_SETMODEL_hud_ok1_b3_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00743_BOOT_KNIFE_SETMODEL_hud_ok1_b3_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00743_BOOT_KNIFE_SETMODEL_hud_ok1_b3_ba10000", _CASE_00743_BOOT_KNIFE_SETMODEL_hud_ok1_b3_ba10000)

def _CASE_00744_BOOT_KNIFE_SETMODEL_hud_ok1_b6_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00744_BOOT_KNIFE_SETMODEL_hud_ok1_b6_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00744_BOOT_KNIFE_SETMODEL_hud_ok1_b6_ba0", _CASE_00744_BOOT_KNIFE_SETMODEL_hud_ok1_b6_ba0)

def _CASE_00745_BOOT_KNIFE_SETMODEL_hud_ok1_b6_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00745_BOOT_KNIFE_SETMODEL_hud_ok1_b6_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00745_BOOT_KNIFE_SETMODEL_hud_ok1_b6_ba500", _CASE_00745_BOOT_KNIFE_SETMODEL_hud_ok1_b6_ba500)

def _CASE_00746_BOOT_KNIFE_SETMODEL_hud_ok1_b6_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00746_BOOT_KNIFE_SETMODEL_hud_ok1_b6_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00746_BOOT_KNIFE_SETMODEL_hud_ok1_b6_ba1500", _CASE_00746_BOOT_KNIFE_SETMODEL_hud_ok1_b6_ba1500)

def _CASE_00747_BOOT_KNIFE_SETMODEL_hud_ok1_b6_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00747_BOOT_KNIFE_SETMODEL_hud_ok1_b6_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00747_BOOT_KNIFE_SETMODEL_hud_ok1_b6_ba2999", _CASE_00747_BOOT_KNIFE_SETMODEL_hud_ok1_b6_ba2999)

def _CASE_00748_BOOT_KNIFE_SETMODEL_hud_ok1_b6_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00748_BOOT_KNIFE_SETMODEL_hud_ok1_b6_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00748_BOOT_KNIFE_SETMODEL_hud_ok1_b6_ba3000", _CASE_00748_BOOT_KNIFE_SETMODEL_hud_ok1_b6_ba3000)

def _CASE_00749_BOOT_KNIFE_SETMODEL_hud_ok1_b6_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00749_BOOT_KNIFE_SETMODEL_hud_ok1_b6_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00749_BOOT_KNIFE_SETMODEL_hud_ok1_b6_ba10000", _CASE_00749_BOOT_KNIFE_SETMODEL_hud_ok1_b6_ba10000)

def _CASE_00750_BOOT_KNIFE_SETMODEL_hud_ok1_b7_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00750_BOOT_KNIFE_SETMODEL_hud_ok1_b7_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00750_BOOT_KNIFE_SETMODEL_hud_ok1_b7_ba0", _CASE_00750_BOOT_KNIFE_SETMODEL_hud_ok1_b7_ba0)

def _CASE_00751_BOOT_KNIFE_SETMODEL_hud_ok1_b7_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00751_BOOT_KNIFE_SETMODEL_hud_ok1_b7_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00751_BOOT_KNIFE_SETMODEL_hud_ok1_b7_ba500", _CASE_00751_BOOT_KNIFE_SETMODEL_hud_ok1_b7_ba500)

def _CASE_00752_BOOT_KNIFE_SETMODEL_hud_ok1_b7_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00752_BOOT_KNIFE_SETMODEL_hud_ok1_b7_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00752_BOOT_KNIFE_SETMODEL_hud_ok1_b7_ba1500", _CASE_00752_BOOT_KNIFE_SETMODEL_hud_ok1_b7_ba1500)

def _CASE_00753_BOOT_KNIFE_SETMODEL_hud_ok1_b7_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00753_BOOT_KNIFE_SETMODEL_hud_ok1_b7_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00753_BOOT_KNIFE_SETMODEL_hud_ok1_b7_ba2999", _CASE_00753_BOOT_KNIFE_SETMODEL_hud_ok1_b7_ba2999)

def _CASE_00754_BOOT_KNIFE_SETMODEL_hud_ok1_b7_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00754_BOOT_KNIFE_SETMODEL_hud_ok1_b7_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00754_BOOT_KNIFE_SETMODEL_hud_ok1_b7_ba3000", _CASE_00754_BOOT_KNIFE_SETMODEL_hud_ok1_b7_ba3000)

def _CASE_00755_BOOT_KNIFE_SETMODEL_hud_ok1_b7_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00755_BOOT_KNIFE_SETMODEL_hud_ok1_b7_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00755_BOOT_KNIFE_SETMODEL_hud_ok1_b7_ba10000", _CASE_00755_BOOT_KNIFE_SETMODEL_hud_ok1_b7_ba10000)

def _CASE_00756_BOOT_KNIFE_SETMODEL_hud_ok0_b0_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00756_BOOT_KNIFE_SETMODEL_hud_ok0_b0_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00756_BOOT_KNIFE_SETMODEL_hud_ok0_b0_ba0", _CASE_00756_BOOT_KNIFE_SETMODEL_hud_ok0_b0_ba0)

def _CASE_00757_BOOT_KNIFE_SETMODEL_hud_ok0_b0_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00757_BOOT_KNIFE_SETMODEL_hud_ok0_b0_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00757_BOOT_KNIFE_SETMODEL_hud_ok0_b0_ba500", _CASE_00757_BOOT_KNIFE_SETMODEL_hud_ok0_b0_ba500)

def _CASE_00758_BOOT_KNIFE_SETMODEL_hud_ok0_b0_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00758_BOOT_KNIFE_SETMODEL_hud_ok0_b0_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00758_BOOT_KNIFE_SETMODEL_hud_ok0_b0_ba1500", _CASE_00758_BOOT_KNIFE_SETMODEL_hud_ok0_b0_ba1500)

def _CASE_00759_BOOT_KNIFE_SETMODEL_hud_ok0_b0_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00759_BOOT_KNIFE_SETMODEL_hud_ok0_b0_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00759_BOOT_KNIFE_SETMODEL_hud_ok0_b0_ba2999", _CASE_00759_BOOT_KNIFE_SETMODEL_hud_ok0_b0_ba2999)

def _CASE_00760_BOOT_KNIFE_SETMODEL_hud_ok0_b0_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00760_BOOT_KNIFE_SETMODEL_hud_ok0_b0_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00760_BOOT_KNIFE_SETMODEL_hud_ok0_b0_ba3000", _CASE_00760_BOOT_KNIFE_SETMODEL_hud_ok0_b0_ba3000)

def _CASE_00761_BOOT_KNIFE_SETMODEL_hud_ok0_b0_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00761_BOOT_KNIFE_SETMODEL_hud_ok0_b0_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00761_BOOT_KNIFE_SETMODEL_hud_ok0_b0_ba10000", _CASE_00761_BOOT_KNIFE_SETMODEL_hud_ok0_b0_ba10000)

def _CASE_00762_BOOT_KNIFE_SETMODEL_hud_ok0_b1_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00762_BOOT_KNIFE_SETMODEL_hud_ok0_b1_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00762_BOOT_KNIFE_SETMODEL_hud_ok0_b1_ba0", _CASE_00762_BOOT_KNIFE_SETMODEL_hud_ok0_b1_ba0)

def _CASE_00763_BOOT_KNIFE_SETMODEL_hud_ok0_b1_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00763_BOOT_KNIFE_SETMODEL_hud_ok0_b1_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00763_BOOT_KNIFE_SETMODEL_hud_ok0_b1_ba500", _CASE_00763_BOOT_KNIFE_SETMODEL_hud_ok0_b1_ba500)

def _CASE_00764_BOOT_KNIFE_SETMODEL_hud_ok0_b1_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00764_BOOT_KNIFE_SETMODEL_hud_ok0_b1_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00764_BOOT_KNIFE_SETMODEL_hud_ok0_b1_ba1500", _CASE_00764_BOOT_KNIFE_SETMODEL_hud_ok0_b1_ba1500)

def _CASE_00765_BOOT_KNIFE_SETMODEL_hud_ok0_b1_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00765_BOOT_KNIFE_SETMODEL_hud_ok0_b1_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00765_BOOT_KNIFE_SETMODEL_hud_ok0_b1_ba2999", _CASE_00765_BOOT_KNIFE_SETMODEL_hud_ok0_b1_ba2999)

def _CASE_00766_BOOT_KNIFE_SETMODEL_hud_ok0_b1_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00766_BOOT_KNIFE_SETMODEL_hud_ok0_b1_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00766_BOOT_KNIFE_SETMODEL_hud_ok0_b1_ba3000", _CASE_00766_BOOT_KNIFE_SETMODEL_hud_ok0_b1_ba3000)

def _CASE_00767_BOOT_KNIFE_SETMODEL_hud_ok0_b1_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00767_BOOT_KNIFE_SETMODEL_hud_ok0_b1_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00767_BOOT_KNIFE_SETMODEL_hud_ok0_b1_ba10000", _CASE_00767_BOOT_KNIFE_SETMODEL_hud_ok0_b1_ba10000)

def _CASE_00768_BOOT_KNIFE_SETMODEL_hud_ok0_b2_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00768_BOOT_KNIFE_SETMODEL_hud_ok0_b2_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00768_BOOT_KNIFE_SETMODEL_hud_ok0_b2_ba0", _CASE_00768_BOOT_KNIFE_SETMODEL_hud_ok0_b2_ba0)

def _CASE_00769_BOOT_KNIFE_SETMODEL_hud_ok0_b2_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00769_BOOT_KNIFE_SETMODEL_hud_ok0_b2_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00769_BOOT_KNIFE_SETMODEL_hud_ok0_b2_ba500", _CASE_00769_BOOT_KNIFE_SETMODEL_hud_ok0_b2_ba500)

def _CASE_00770_BOOT_KNIFE_SETMODEL_hud_ok0_b2_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00770_BOOT_KNIFE_SETMODEL_hud_ok0_b2_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00770_BOOT_KNIFE_SETMODEL_hud_ok0_b2_ba1500", _CASE_00770_BOOT_KNIFE_SETMODEL_hud_ok0_b2_ba1500)

def _CASE_00771_BOOT_KNIFE_SETMODEL_hud_ok0_b2_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00771_BOOT_KNIFE_SETMODEL_hud_ok0_b2_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00771_BOOT_KNIFE_SETMODEL_hud_ok0_b2_ba2999", _CASE_00771_BOOT_KNIFE_SETMODEL_hud_ok0_b2_ba2999)

def _CASE_00772_BOOT_KNIFE_SETMODEL_hud_ok0_b2_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00772_BOOT_KNIFE_SETMODEL_hud_ok0_b2_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00772_BOOT_KNIFE_SETMODEL_hud_ok0_b2_ba3000", _CASE_00772_BOOT_KNIFE_SETMODEL_hud_ok0_b2_ba3000)

def _CASE_00773_BOOT_KNIFE_SETMODEL_hud_ok0_b2_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00773_BOOT_KNIFE_SETMODEL_hud_ok0_b2_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00773_BOOT_KNIFE_SETMODEL_hud_ok0_b2_ba10000", _CASE_00773_BOOT_KNIFE_SETMODEL_hud_ok0_b2_ba10000)

def _CASE_00774_BOOT_KNIFE_SETMODEL_hud_ok0_b3_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00774_BOOT_KNIFE_SETMODEL_hud_ok0_b3_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00774_BOOT_KNIFE_SETMODEL_hud_ok0_b3_ba0", _CASE_00774_BOOT_KNIFE_SETMODEL_hud_ok0_b3_ba0)

def _CASE_00775_BOOT_KNIFE_SETMODEL_hud_ok0_b3_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00775_BOOT_KNIFE_SETMODEL_hud_ok0_b3_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00775_BOOT_KNIFE_SETMODEL_hud_ok0_b3_ba500", _CASE_00775_BOOT_KNIFE_SETMODEL_hud_ok0_b3_ba500)

def _CASE_00776_BOOT_KNIFE_SETMODEL_hud_ok0_b3_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00776_BOOT_KNIFE_SETMODEL_hud_ok0_b3_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00776_BOOT_KNIFE_SETMODEL_hud_ok0_b3_ba1500", _CASE_00776_BOOT_KNIFE_SETMODEL_hud_ok0_b3_ba1500)

def _CASE_00777_BOOT_KNIFE_SETMODEL_hud_ok0_b3_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00777_BOOT_KNIFE_SETMODEL_hud_ok0_b3_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00777_BOOT_KNIFE_SETMODEL_hud_ok0_b3_ba2999", _CASE_00777_BOOT_KNIFE_SETMODEL_hud_ok0_b3_ba2999)

def _CASE_00778_BOOT_KNIFE_SETMODEL_hud_ok0_b3_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00778_BOOT_KNIFE_SETMODEL_hud_ok0_b3_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00778_BOOT_KNIFE_SETMODEL_hud_ok0_b3_ba3000", _CASE_00778_BOOT_KNIFE_SETMODEL_hud_ok0_b3_ba3000)

def _CASE_00779_BOOT_KNIFE_SETMODEL_hud_ok0_b3_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00779_BOOT_KNIFE_SETMODEL_hud_ok0_b3_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00779_BOOT_KNIFE_SETMODEL_hud_ok0_b3_ba10000", _CASE_00779_BOOT_KNIFE_SETMODEL_hud_ok0_b3_ba10000)

def _CASE_00780_BOOT_KNIFE_SETMODEL_hud_ok0_b6_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00780_BOOT_KNIFE_SETMODEL_hud_ok0_b6_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00780_BOOT_KNIFE_SETMODEL_hud_ok0_b6_ba0", _CASE_00780_BOOT_KNIFE_SETMODEL_hud_ok0_b6_ba0)

def _CASE_00781_BOOT_KNIFE_SETMODEL_hud_ok0_b6_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00781_BOOT_KNIFE_SETMODEL_hud_ok0_b6_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00781_BOOT_KNIFE_SETMODEL_hud_ok0_b6_ba500", _CASE_00781_BOOT_KNIFE_SETMODEL_hud_ok0_b6_ba500)

def _CASE_00782_BOOT_KNIFE_SETMODEL_hud_ok0_b6_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00782_BOOT_KNIFE_SETMODEL_hud_ok0_b6_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00782_BOOT_KNIFE_SETMODEL_hud_ok0_b6_ba1500", _CASE_00782_BOOT_KNIFE_SETMODEL_hud_ok0_b6_ba1500)

def _CASE_00783_BOOT_KNIFE_SETMODEL_hud_ok0_b6_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00783_BOOT_KNIFE_SETMODEL_hud_ok0_b6_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00783_BOOT_KNIFE_SETMODEL_hud_ok0_b6_ba2999", _CASE_00783_BOOT_KNIFE_SETMODEL_hud_ok0_b6_ba2999)

def _CASE_00784_BOOT_KNIFE_SETMODEL_hud_ok0_b6_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00784_BOOT_KNIFE_SETMODEL_hud_ok0_b6_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00784_BOOT_KNIFE_SETMODEL_hud_ok0_b6_ba3000", _CASE_00784_BOOT_KNIFE_SETMODEL_hud_ok0_b6_ba3000)

def _CASE_00785_BOOT_KNIFE_SETMODEL_hud_ok0_b6_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00785_BOOT_KNIFE_SETMODEL_hud_ok0_b6_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00785_BOOT_KNIFE_SETMODEL_hud_ok0_b6_ba10000", _CASE_00785_BOOT_KNIFE_SETMODEL_hud_ok0_b6_ba10000)

def _CASE_00786_BOOT_KNIFE_SETMODEL_hud_ok0_b7_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00786_BOOT_KNIFE_SETMODEL_hud_ok0_b7_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00786_BOOT_KNIFE_SETMODEL_hud_ok0_b7_ba0", _CASE_00786_BOOT_KNIFE_SETMODEL_hud_ok0_b7_ba0)

def _CASE_00787_BOOT_KNIFE_SETMODEL_hud_ok0_b7_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00787_BOOT_KNIFE_SETMODEL_hud_ok0_b7_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00787_BOOT_KNIFE_SETMODEL_hud_ok0_b7_ba500", _CASE_00787_BOOT_KNIFE_SETMODEL_hud_ok0_b7_ba500)

def _CASE_00788_BOOT_KNIFE_SETMODEL_hud_ok0_b7_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00788_BOOT_KNIFE_SETMODEL_hud_ok0_b7_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00788_BOOT_KNIFE_SETMODEL_hud_ok0_b7_ba1500", _CASE_00788_BOOT_KNIFE_SETMODEL_hud_ok0_b7_ba1500)

def _CASE_00789_BOOT_KNIFE_SETMODEL_hud_ok0_b7_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00789_BOOT_KNIFE_SETMODEL_hud_ok0_b7_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00789_BOOT_KNIFE_SETMODEL_hud_ok0_b7_ba2999", _CASE_00789_BOOT_KNIFE_SETMODEL_hud_ok0_b7_ba2999)

def _CASE_00790_BOOT_KNIFE_SETMODEL_hud_ok0_b7_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00790_BOOT_KNIFE_SETMODEL_hud_ok0_b7_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00790_BOOT_KNIFE_SETMODEL_hud_ok0_b7_ba3000", _CASE_00790_BOOT_KNIFE_SETMODEL_hud_ok0_b7_ba3000)

def _CASE_00791_BOOT_KNIFE_SETMODEL_hud_ok0_b7_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=False,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00791_BOOT_KNIFE_SETMODEL_hud_ok0_b7_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00791_BOOT_KNIFE_SETMODEL_hud_ok0_b7_ba10000", _CASE_00791_BOOT_KNIFE_SETMODEL_hud_ok0_b7_ba10000)

def _CASE_00792_BOOT_KNIFE_SETMODEL_in_match1_b0_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00792_BOOT_KNIFE_SETMODEL_in_match1_b0_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00792_BOOT_KNIFE_SETMODEL_in_match1_b0_ba0", _CASE_00792_BOOT_KNIFE_SETMODEL_in_match1_b0_ba0)

def _CASE_00793_BOOT_KNIFE_SETMODEL_in_match1_b0_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00793_BOOT_KNIFE_SETMODEL_in_match1_b0_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00793_BOOT_KNIFE_SETMODEL_in_match1_b0_ba500", _CASE_00793_BOOT_KNIFE_SETMODEL_in_match1_b0_ba500)

def _CASE_00794_BOOT_KNIFE_SETMODEL_in_match1_b0_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00794_BOOT_KNIFE_SETMODEL_in_match1_b0_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00794_BOOT_KNIFE_SETMODEL_in_match1_b0_ba1500", _CASE_00794_BOOT_KNIFE_SETMODEL_in_match1_b0_ba1500)

def _CASE_00795_BOOT_KNIFE_SETMODEL_in_match1_b0_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00795_BOOT_KNIFE_SETMODEL_in_match1_b0_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00795_BOOT_KNIFE_SETMODEL_in_match1_b0_ba2999", _CASE_00795_BOOT_KNIFE_SETMODEL_in_match1_b0_ba2999)

def _CASE_00796_BOOT_KNIFE_SETMODEL_in_match1_b0_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00796_BOOT_KNIFE_SETMODEL_in_match1_b0_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00796_BOOT_KNIFE_SETMODEL_in_match1_b0_ba3000", _CASE_00796_BOOT_KNIFE_SETMODEL_in_match1_b0_ba3000)

def _CASE_00797_BOOT_KNIFE_SETMODEL_in_match1_b0_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00797_BOOT_KNIFE_SETMODEL_in_match1_b0_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00797_BOOT_KNIFE_SETMODEL_in_match1_b0_ba10000", _CASE_00797_BOOT_KNIFE_SETMODEL_in_match1_b0_ba10000)

def _CASE_00798_BOOT_KNIFE_SETMODEL_in_match1_b1_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00798_BOOT_KNIFE_SETMODEL_in_match1_b1_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00798_BOOT_KNIFE_SETMODEL_in_match1_b1_ba0", _CASE_00798_BOOT_KNIFE_SETMODEL_in_match1_b1_ba0)

def _CASE_00799_BOOT_KNIFE_SETMODEL_in_match1_b1_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00799_BOOT_KNIFE_SETMODEL_in_match1_b1_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00799_BOOT_KNIFE_SETMODEL_in_match1_b1_ba500", _CASE_00799_BOOT_KNIFE_SETMODEL_in_match1_b1_ba500)

def _CASE_00800_BOOT_KNIFE_SETMODEL_in_match1_b1_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00800_BOOT_KNIFE_SETMODEL_in_match1_b1_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00800_BOOT_KNIFE_SETMODEL_in_match1_b1_ba1500", _CASE_00800_BOOT_KNIFE_SETMODEL_in_match1_b1_ba1500)

def _CASE_00801_BOOT_KNIFE_SETMODEL_in_match1_b1_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00801_BOOT_KNIFE_SETMODEL_in_match1_b1_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00801_BOOT_KNIFE_SETMODEL_in_match1_b1_ba2999", _CASE_00801_BOOT_KNIFE_SETMODEL_in_match1_b1_ba2999)

def _CASE_00802_BOOT_KNIFE_SETMODEL_in_match1_b1_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00802_BOOT_KNIFE_SETMODEL_in_match1_b1_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00802_BOOT_KNIFE_SETMODEL_in_match1_b1_ba3000", _CASE_00802_BOOT_KNIFE_SETMODEL_in_match1_b1_ba3000)

def _CASE_00803_BOOT_KNIFE_SETMODEL_in_match1_b1_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00803_BOOT_KNIFE_SETMODEL_in_match1_b1_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00803_BOOT_KNIFE_SETMODEL_in_match1_b1_ba10000", _CASE_00803_BOOT_KNIFE_SETMODEL_in_match1_b1_ba10000)

def _CASE_00804_BOOT_KNIFE_SETMODEL_in_match1_b2_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00804_BOOT_KNIFE_SETMODEL_in_match1_b2_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00804_BOOT_KNIFE_SETMODEL_in_match1_b2_ba0", _CASE_00804_BOOT_KNIFE_SETMODEL_in_match1_b2_ba0)

def _CASE_00805_BOOT_KNIFE_SETMODEL_in_match1_b2_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00805_BOOT_KNIFE_SETMODEL_in_match1_b2_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00805_BOOT_KNIFE_SETMODEL_in_match1_b2_ba500", _CASE_00805_BOOT_KNIFE_SETMODEL_in_match1_b2_ba500)

def _CASE_00806_BOOT_KNIFE_SETMODEL_in_match1_b2_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00806_BOOT_KNIFE_SETMODEL_in_match1_b2_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00806_BOOT_KNIFE_SETMODEL_in_match1_b2_ba1500", _CASE_00806_BOOT_KNIFE_SETMODEL_in_match1_b2_ba1500)

def _CASE_00807_BOOT_KNIFE_SETMODEL_in_match1_b2_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00807_BOOT_KNIFE_SETMODEL_in_match1_b2_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00807_BOOT_KNIFE_SETMODEL_in_match1_b2_ba2999", _CASE_00807_BOOT_KNIFE_SETMODEL_in_match1_b2_ba2999)

def _CASE_00808_BOOT_KNIFE_SETMODEL_in_match1_b2_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00808_BOOT_KNIFE_SETMODEL_in_match1_b2_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00808_BOOT_KNIFE_SETMODEL_in_match1_b2_ba3000", _CASE_00808_BOOT_KNIFE_SETMODEL_in_match1_b2_ba3000)

def _CASE_00809_BOOT_KNIFE_SETMODEL_in_match1_b2_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00809_BOOT_KNIFE_SETMODEL_in_match1_b2_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00809_BOOT_KNIFE_SETMODEL_in_match1_b2_ba10000", _CASE_00809_BOOT_KNIFE_SETMODEL_in_match1_b2_ba10000)

def _CASE_00810_BOOT_KNIFE_SETMODEL_in_match1_b3_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00810_BOOT_KNIFE_SETMODEL_in_match1_b3_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00810_BOOT_KNIFE_SETMODEL_in_match1_b3_ba0", _CASE_00810_BOOT_KNIFE_SETMODEL_in_match1_b3_ba0)

def _CASE_00811_BOOT_KNIFE_SETMODEL_in_match1_b3_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00811_BOOT_KNIFE_SETMODEL_in_match1_b3_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00811_BOOT_KNIFE_SETMODEL_in_match1_b3_ba500", _CASE_00811_BOOT_KNIFE_SETMODEL_in_match1_b3_ba500)

def _CASE_00812_BOOT_KNIFE_SETMODEL_in_match1_b3_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00812_BOOT_KNIFE_SETMODEL_in_match1_b3_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00812_BOOT_KNIFE_SETMODEL_in_match1_b3_ba1500", _CASE_00812_BOOT_KNIFE_SETMODEL_in_match1_b3_ba1500)

def _CASE_00813_BOOT_KNIFE_SETMODEL_in_match1_b3_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00813_BOOT_KNIFE_SETMODEL_in_match1_b3_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00813_BOOT_KNIFE_SETMODEL_in_match1_b3_ba2999", _CASE_00813_BOOT_KNIFE_SETMODEL_in_match1_b3_ba2999)

def _CASE_00814_BOOT_KNIFE_SETMODEL_in_match1_b3_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00814_BOOT_KNIFE_SETMODEL_in_match1_b3_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00814_BOOT_KNIFE_SETMODEL_in_match1_b3_ba3000", _CASE_00814_BOOT_KNIFE_SETMODEL_in_match1_b3_ba3000)

def _CASE_00815_BOOT_KNIFE_SETMODEL_in_match1_b3_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00815_BOOT_KNIFE_SETMODEL_in_match1_b3_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00815_BOOT_KNIFE_SETMODEL_in_match1_b3_ba10000", _CASE_00815_BOOT_KNIFE_SETMODEL_in_match1_b3_ba10000)

def _CASE_00816_BOOT_KNIFE_SETMODEL_in_match1_b6_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00816_BOOT_KNIFE_SETMODEL_in_match1_b6_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00816_BOOT_KNIFE_SETMODEL_in_match1_b6_ba0", _CASE_00816_BOOT_KNIFE_SETMODEL_in_match1_b6_ba0)

def _CASE_00817_BOOT_KNIFE_SETMODEL_in_match1_b6_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00817_BOOT_KNIFE_SETMODEL_in_match1_b6_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00817_BOOT_KNIFE_SETMODEL_in_match1_b6_ba500", _CASE_00817_BOOT_KNIFE_SETMODEL_in_match1_b6_ba500)

def _CASE_00818_BOOT_KNIFE_SETMODEL_in_match1_b6_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00818_BOOT_KNIFE_SETMODEL_in_match1_b6_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00818_BOOT_KNIFE_SETMODEL_in_match1_b6_ba1500", _CASE_00818_BOOT_KNIFE_SETMODEL_in_match1_b6_ba1500)

def _CASE_00819_BOOT_KNIFE_SETMODEL_in_match1_b6_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00819_BOOT_KNIFE_SETMODEL_in_match1_b6_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00819_BOOT_KNIFE_SETMODEL_in_match1_b6_ba2999", _CASE_00819_BOOT_KNIFE_SETMODEL_in_match1_b6_ba2999)

def _CASE_00820_BOOT_KNIFE_SETMODEL_in_match1_b6_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00820_BOOT_KNIFE_SETMODEL_in_match1_b6_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00820_BOOT_KNIFE_SETMODEL_in_match1_b6_ba3000", _CASE_00820_BOOT_KNIFE_SETMODEL_in_match1_b6_ba3000)

def _CASE_00821_BOOT_KNIFE_SETMODEL_in_match1_b6_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00821_BOOT_KNIFE_SETMODEL_in_match1_b6_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00821_BOOT_KNIFE_SETMODEL_in_match1_b6_ba10000", _CASE_00821_BOOT_KNIFE_SETMODEL_in_match1_b6_ba10000)

def _CASE_00822_BOOT_KNIFE_SETMODEL_in_match1_b7_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00822_BOOT_KNIFE_SETMODEL_in_match1_b7_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00822_BOOT_KNIFE_SETMODEL_in_match1_b7_ba0", _CASE_00822_BOOT_KNIFE_SETMODEL_in_match1_b7_ba0)

def _CASE_00823_BOOT_KNIFE_SETMODEL_in_match1_b7_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00823_BOOT_KNIFE_SETMODEL_in_match1_b7_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00823_BOOT_KNIFE_SETMODEL_in_match1_b7_ba500", _CASE_00823_BOOT_KNIFE_SETMODEL_in_match1_b7_ba500)

def _CASE_00824_BOOT_KNIFE_SETMODEL_in_match1_b7_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00824_BOOT_KNIFE_SETMODEL_in_match1_b7_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00824_BOOT_KNIFE_SETMODEL_in_match1_b7_ba1500", _CASE_00824_BOOT_KNIFE_SETMODEL_in_match1_b7_ba1500)

def _CASE_00825_BOOT_KNIFE_SETMODEL_in_match1_b7_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00825_BOOT_KNIFE_SETMODEL_in_match1_b7_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00825_BOOT_KNIFE_SETMODEL_in_match1_b7_ba2999", _CASE_00825_BOOT_KNIFE_SETMODEL_in_match1_b7_ba2999)

def _CASE_00826_BOOT_KNIFE_SETMODEL_in_match1_b7_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00826_BOOT_KNIFE_SETMODEL_in_match1_b7_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00826_BOOT_KNIFE_SETMODEL_in_match1_b7_ba3000", _CASE_00826_BOOT_KNIFE_SETMODEL_in_match1_b7_ba3000)

def _CASE_00827_BOOT_KNIFE_SETMODEL_in_match1_b7_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00827_BOOT_KNIFE_SETMODEL_in_match1_b7_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00827_BOOT_KNIFE_SETMODEL_in_match1_b7_ba10000", _CASE_00827_BOOT_KNIFE_SETMODEL_in_match1_b7_ba10000)

def _CASE_00828_BOOT_KNIFE_SETMODEL_in_match0_b0_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00828_BOOT_KNIFE_SETMODEL_in_match0_b0_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00828_BOOT_KNIFE_SETMODEL_in_match0_b0_ba0", _CASE_00828_BOOT_KNIFE_SETMODEL_in_match0_b0_ba0)

def _CASE_00829_BOOT_KNIFE_SETMODEL_in_match0_b0_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00829_BOOT_KNIFE_SETMODEL_in_match0_b0_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00829_BOOT_KNIFE_SETMODEL_in_match0_b0_ba500", _CASE_00829_BOOT_KNIFE_SETMODEL_in_match0_b0_ba500)

def _CASE_00830_BOOT_KNIFE_SETMODEL_in_match0_b0_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00830_BOOT_KNIFE_SETMODEL_in_match0_b0_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00830_BOOT_KNIFE_SETMODEL_in_match0_b0_ba1500", _CASE_00830_BOOT_KNIFE_SETMODEL_in_match0_b0_ba1500)

def _CASE_00831_BOOT_KNIFE_SETMODEL_in_match0_b0_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00831_BOOT_KNIFE_SETMODEL_in_match0_b0_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00831_BOOT_KNIFE_SETMODEL_in_match0_b0_ba2999", _CASE_00831_BOOT_KNIFE_SETMODEL_in_match0_b0_ba2999)

def _CASE_00832_BOOT_KNIFE_SETMODEL_in_match0_b0_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00832_BOOT_KNIFE_SETMODEL_in_match0_b0_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00832_BOOT_KNIFE_SETMODEL_in_match0_b0_ba3000", _CASE_00832_BOOT_KNIFE_SETMODEL_in_match0_b0_ba3000)

def _CASE_00833_BOOT_KNIFE_SETMODEL_in_match0_b0_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00833_BOOT_KNIFE_SETMODEL_in_match0_b0_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00833_BOOT_KNIFE_SETMODEL_in_match0_b0_ba10000", _CASE_00833_BOOT_KNIFE_SETMODEL_in_match0_b0_ba10000)

def _CASE_00834_BOOT_KNIFE_SETMODEL_in_match0_b1_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00834_BOOT_KNIFE_SETMODEL_in_match0_b1_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00834_BOOT_KNIFE_SETMODEL_in_match0_b1_ba0", _CASE_00834_BOOT_KNIFE_SETMODEL_in_match0_b1_ba0)

def _CASE_00835_BOOT_KNIFE_SETMODEL_in_match0_b1_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00835_BOOT_KNIFE_SETMODEL_in_match0_b1_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00835_BOOT_KNIFE_SETMODEL_in_match0_b1_ba500", _CASE_00835_BOOT_KNIFE_SETMODEL_in_match0_b1_ba500)

def _CASE_00836_BOOT_KNIFE_SETMODEL_in_match0_b1_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00836_BOOT_KNIFE_SETMODEL_in_match0_b1_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00836_BOOT_KNIFE_SETMODEL_in_match0_b1_ba1500", _CASE_00836_BOOT_KNIFE_SETMODEL_in_match0_b1_ba1500)

def _CASE_00837_BOOT_KNIFE_SETMODEL_in_match0_b1_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00837_BOOT_KNIFE_SETMODEL_in_match0_b1_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00837_BOOT_KNIFE_SETMODEL_in_match0_b1_ba2999", _CASE_00837_BOOT_KNIFE_SETMODEL_in_match0_b1_ba2999)

def _CASE_00838_BOOT_KNIFE_SETMODEL_in_match0_b1_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00838_BOOT_KNIFE_SETMODEL_in_match0_b1_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00838_BOOT_KNIFE_SETMODEL_in_match0_b1_ba3000", _CASE_00838_BOOT_KNIFE_SETMODEL_in_match0_b1_ba3000)

def _CASE_00839_BOOT_KNIFE_SETMODEL_in_match0_b1_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00839_BOOT_KNIFE_SETMODEL_in_match0_b1_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00839_BOOT_KNIFE_SETMODEL_in_match0_b1_ba10000", _CASE_00839_BOOT_KNIFE_SETMODEL_in_match0_b1_ba10000)

def _CASE_00840_BOOT_KNIFE_SETMODEL_in_match0_b2_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00840_BOOT_KNIFE_SETMODEL_in_match0_b2_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00840_BOOT_KNIFE_SETMODEL_in_match0_b2_ba0", _CASE_00840_BOOT_KNIFE_SETMODEL_in_match0_b2_ba0)

def _CASE_00841_BOOT_KNIFE_SETMODEL_in_match0_b2_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00841_BOOT_KNIFE_SETMODEL_in_match0_b2_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00841_BOOT_KNIFE_SETMODEL_in_match0_b2_ba500", _CASE_00841_BOOT_KNIFE_SETMODEL_in_match0_b2_ba500)

def _CASE_00842_BOOT_KNIFE_SETMODEL_in_match0_b2_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00842_BOOT_KNIFE_SETMODEL_in_match0_b2_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00842_BOOT_KNIFE_SETMODEL_in_match0_b2_ba1500", _CASE_00842_BOOT_KNIFE_SETMODEL_in_match0_b2_ba1500)

def _CASE_00843_BOOT_KNIFE_SETMODEL_in_match0_b2_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00843_BOOT_KNIFE_SETMODEL_in_match0_b2_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00843_BOOT_KNIFE_SETMODEL_in_match0_b2_ba2999", _CASE_00843_BOOT_KNIFE_SETMODEL_in_match0_b2_ba2999)

def _CASE_00844_BOOT_KNIFE_SETMODEL_in_match0_b2_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00844_BOOT_KNIFE_SETMODEL_in_match0_b2_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00844_BOOT_KNIFE_SETMODEL_in_match0_b2_ba3000", _CASE_00844_BOOT_KNIFE_SETMODEL_in_match0_b2_ba3000)

def _CASE_00845_BOOT_KNIFE_SETMODEL_in_match0_b2_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00845_BOOT_KNIFE_SETMODEL_in_match0_b2_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00845_BOOT_KNIFE_SETMODEL_in_match0_b2_ba10000", _CASE_00845_BOOT_KNIFE_SETMODEL_in_match0_b2_ba10000)

def _CASE_00846_BOOT_KNIFE_SETMODEL_in_match0_b3_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00846_BOOT_KNIFE_SETMODEL_in_match0_b3_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00846_BOOT_KNIFE_SETMODEL_in_match0_b3_ba0", _CASE_00846_BOOT_KNIFE_SETMODEL_in_match0_b3_ba0)

def _CASE_00847_BOOT_KNIFE_SETMODEL_in_match0_b3_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00847_BOOT_KNIFE_SETMODEL_in_match0_b3_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00847_BOOT_KNIFE_SETMODEL_in_match0_b3_ba500", _CASE_00847_BOOT_KNIFE_SETMODEL_in_match0_b3_ba500)

def _CASE_00848_BOOT_KNIFE_SETMODEL_in_match0_b3_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00848_BOOT_KNIFE_SETMODEL_in_match0_b3_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00848_BOOT_KNIFE_SETMODEL_in_match0_b3_ba1500", _CASE_00848_BOOT_KNIFE_SETMODEL_in_match0_b3_ba1500)

def _CASE_00849_BOOT_KNIFE_SETMODEL_in_match0_b3_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00849_BOOT_KNIFE_SETMODEL_in_match0_b3_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00849_BOOT_KNIFE_SETMODEL_in_match0_b3_ba2999", _CASE_00849_BOOT_KNIFE_SETMODEL_in_match0_b3_ba2999)

def _CASE_00850_BOOT_KNIFE_SETMODEL_in_match0_b3_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00850_BOOT_KNIFE_SETMODEL_in_match0_b3_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00850_BOOT_KNIFE_SETMODEL_in_match0_b3_ba3000", _CASE_00850_BOOT_KNIFE_SETMODEL_in_match0_b3_ba3000)

def _CASE_00851_BOOT_KNIFE_SETMODEL_in_match0_b3_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00851_BOOT_KNIFE_SETMODEL_in_match0_b3_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00851_BOOT_KNIFE_SETMODEL_in_match0_b3_ba10000", _CASE_00851_BOOT_KNIFE_SETMODEL_in_match0_b3_ba10000)

def _CASE_00852_BOOT_KNIFE_SETMODEL_in_match0_b6_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00852_BOOT_KNIFE_SETMODEL_in_match0_b6_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00852_BOOT_KNIFE_SETMODEL_in_match0_b6_ba0", _CASE_00852_BOOT_KNIFE_SETMODEL_in_match0_b6_ba0)

def _CASE_00853_BOOT_KNIFE_SETMODEL_in_match0_b6_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00853_BOOT_KNIFE_SETMODEL_in_match0_b6_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00853_BOOT_KNIFE_SETMODEL_in_match0_b6_ba500", _CASE_00853_BOOT_KNIFE_SETMODEL_in_match0_b6_ba500)

def _CASE_00854_BOOT_KNIFE_SETMODEL_in_match0_b6_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00854_BOOT_KNIFE_SETMODEL_in_match0_b6_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00854_BOOT_KNIFE_SETMODEL_in_match0_b6_ba1500", _CASE_00854_BOOT_KNIFE_SETMODEL_in_match0_b6_ba1500)

def _CASE_00855_BOOT_KNIFE_SETMODEL_in_match0_b6_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00855_BOOT_KNIFE_SETMODEL_in_match0_b6_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00855_BOOT_KNIFE_SETMODEL_in_match0_b6_ba2999", _CASE_00855_BOOT_KNIFE_SETMODEL_in_match0_b6_ba2999)

def _CASE_00856_BOOT_KNIFE_SETMODEL_in_match0_b6_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00856_BOOT_KNIFE_SETMODEL_in_match0_b6_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00856_BOOT_KNIFE_SETMODEL_in_match0_b6_ba3000", _CASE_00856_BOOT_KNIFE_SETMODEL_in_match0_b6_ba3000)

def _CASE_00857_BOOT_KNIFE_SETMODEL_in_match0_b6_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00857_BOOT_KNIFE_SETMODEL_in_match0_b6_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00857_BOOT_KNIFE_SETMODEL_in_match0_b6_ba10000", _CASE_00857_BOOT_KNIFE_SETMODEL_in_match0_b6_ba10000)

def _CASE_00858_BOOT_KNIFE_SETMODEL_in_match0_b7_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00858_BOOT_KNIFE_SETMODEL_in_match0_b7_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00858_BOOT_KNIFE_SETMODEL_in_match0_b7_ba0", _CASE_00858_BOOT_KNIFE_SETMODEL_in_match0_b7_ba0)

def _CASE_00859_BOOT_KNIFE_SETMODEL_in_match0_b7_ba500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00859_BOOT_KNIFE_SETMODEL_in_match0_b7_ba500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00859_BOOT_KNIFE_SETMODEL_in_match0_b7_ba500", _CASE_00859_BOOT_KNIFE_SETMODEL_in_match0_b7_ba500)

def _CASE_00860_BOOT_KNIFE_SETMODEL_in_match0_b7_ba1500() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=1500,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00860_BOOT_KNIFE_SETMODEL_in_match0_b7_ba1500", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00860_BOOT_KNIFE_SETMODEL_in_match0_b7_ba1500", _CASE_00860_BOOT_KNIFE_SETMODEL_in_match0_b7_ba1500)

def _CASE_00861_BOOT_KNIFE_SETMODEL_in_match0_b7_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00861_BOOT_KNIFE_SETMODEL_in_match0_b7_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00861_BOOT_KNIFE_SETMODEL_in_match0_b7_ba2999", _CASE_00861_BOOT_KNIFE_SETMODEL_in_match0_b7_ba2999)

def _CASE_00862_BOOT_KNIFE_SETMODEL_in_match0_b7_ba3000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=3000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00862_BOOT_KNIFE_SETMODEL_in_match0_b7_ba3000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00862_BOOT_KNIFE_SETMODEL_in_match0_b7_ba3000", _CASE_00862_BOOT_KNIFE_SETMODEL_in_match0_b7_ba3000)

def _CASE_00863_BOOT_KNIFE_SETMODEL_in_match0_b7_ba10000() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=False,
        freeze=False,
        ipc_busy=False,
        ipc_mode=7,
        hud_ok=True,
        holding_knife=True,
        body_age_ms=10000,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=False,
    )
    d1 = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    d2 = decide_apply(ctx, ApplyKind.IPC_KNIFE)
    return {"case": "CASE_00863_BOOT_KNIFE_SETMODEL_in_match0_b7_ba10000", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00863_BOOT_KNIFE_SETMODEL_in_match0_b7_ba10000", _CASE_00863_BOOT_KNIFE_SETMODEL_in_match0_b7_ba10000)

def _CASE_00864_BOOT_GUN_UPDATE_SKIN_death_locked1_b0_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.GUN_UPDATE_SKIN)
    d2 = decide_apply(ctx, ApplyKind.STICKY)
    return {"case": "CASE_00864_BOOT_GUN_UPDATE_SKIN_death_locked1_b0_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00864_BOOT_GUN_UPDATE_SKIN_death_locked1_b0_ba0", _CASE_00864_BOOT_GUN_UPDATE_SKIN_death_locked1_b0_ba0)

def _CASE_00867_BOOT_GUN_UPDATE_SKIN_death_locked1_b0_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=0,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.GUN_UPDATE_SKIN)
    d2 = decide_apply(ctx, ApplyKind.STICKY)
    return {"case": "CASE_00867_BOOT_GUN_UPDATE_SKIN_death_locked1_b0_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00867_BOOT_GUN_UPDATE_SKIN_death_locked1_b0_ba2999", _CASE_00867_BOOT_GUN_UPDATE_SKIN_death_locked1_b0_ba2999)

def _CASE_00870_BOOT_GUN_UPDATE_SKIN_death_locked1_b1_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.GUN_UPDATE_SKIN)
    d2 = decide_apply(ctx, ApplyKind.STICKY)
    return {"case": "CASE_00870_BOOT_GUN_UPDATE_SKIN_death_locked1_b1_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00870_BOOT_GUN_UPDATE_SKIN_death_locked1_b1_ba0", _CASE_00870_BOOT_GUN_UPDATE_SKIN_death_locked1_b1_ba0)

def _CASE_00873_BOOT_GUN_UPDATE_SKIN_death_locked1_b1_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=1,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.GUN_UPDATE_SKIN)
    d2 = decide_apply(ctx, ApplyKind.STICKY)
    return {"case": "CASE_00873_BOOT_GUN_UPDATE_SKIN_death_locked1_b1_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00873_BOOT_GUN_UPDATE_SKIN_death_locked1_b1_ba2999", _CASE_00873_BOOT_GUN_UPDATE_SKIN_death_locked1_b1_ba2999)

def _CASE_00876_BOOT_GUN_UPDATE_SKIN_death_locked1_b2_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.GUN_UPDATE_SKIN)
    d2 = decide_apply(ctx, ApplyKind.STICKY)
    return {"case": "CASE_00876_BOOT_GUN_UPDATE_SKIN_death_locked1_b2_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00876_BOOT_GUN_UPDATE_SKIN_death_locked1_b2_ba0", _CASE_00876_BOOT_GUN_UPDATE_SKIN_death_locked1_b2_ba0)

def _CASE_00879_BOOT_GUN_UPDATE_SKIN_death_locked1_b2_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=2,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.GUN_UPDATE_SKIN)
    d2 = decide_apply(ctx, ApplyKind.STICKY)
    return {"case": "CASE_00879_BOOT_GUN_UPDATE_SKIN_death_locked1_b2_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00879_BOOT_GUN_UPDATE_SKIN_death_locked1_b2_ba2999", _CASE_00879_BOOT_GUN_UPDATE_SKIN_death_locked1_b2_ba2999)

def _CASE_00882_BOOT_GUN_UPDATE_SKIN_death_locked1_b3_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.GUN_UPDATE_SKIN)
    d2 = decide_apply(ctx, ApplyKind.STICKY)
    return {"case": "CASE_00882_BOOT_GUN_UPDATE_SKIN_death_locked1_b3_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00882_BOOT_GUN_UPDATE_SKIN_death_locked1_b3_ba0", _CASE_00882_BOOT_GUN_UPDATE_SKIN_death_locked1_b3_ba0)

def _CASE_00885_BOOT_GUN_UPDATE_SKIN_death_locked1_b3_ba2999() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=3,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=2999,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.GUN_UPDATE_SKIN)
    d2 = decide_apply(ctx, ApplyKind.STICKY)
    return {"case": "CASE_00885_BOOT_GUN_UPDATE_SKIN_death_locked1_b3_ba2999", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00885_BOOT_GUN_UPDATE_SKIN_death_locked1_b3_ba2999", _CASE_00885_BOOT_GUN_UPDATE_SKIN_death_locked1_b3_ba2999)

def _CASE_00888_BOOT_GUN_UPDATE_SKIN_death_locked1_b6_ba0() -> dict:
    ctx = HookContext(
        phase=LifePhase.BOOT,
        death_locked=True,
        freeze=False,
        ipc_busy=False,
        ipc_mode=6,
        hud_ok=True,
        holding_knife=False,
        body_age_ms=0,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d1 = can_ipc(ctx, IpcMode.GUN_UPDATE_SKIN)
    d2 = decide_apply(ctx, ApplyKind.STICKY)
    return {"case": "CASE_00888_BOOT_GUN_UPDATE_SKIN_death_locked1_b6_ba0", "ipc_allow": d1.allow, "decide_allow": d2.allow, "reason": d1.reason, "case_id": d1.case_id}

_reg("CASE_00888_BOOT_GUN_UPDATE_SKIN_death_locked1_b6_ba0", _CASE_00888_BOOT_GUN_UPDATE_SKIN_death_locked1_b6_ba0)

def _CASE_LIFE_0_0_la0_kb0() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=0,
        knife_after_body_ms=0,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_0_0_la0_kb0", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_0_0_la0_kb0", _CASE_LIFE_0_0_la0_kb0)

def _CASE_LIFE_0_1_la0_kb400() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=0,
        knife_after_body_ms=400,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_0_1_la0_kb400", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_0_1_la0_kb400", _CASE_LIFE_0_1_la0_kb400)

def _CASE_LIFE_0_2_la0_kb849() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=0,
        knife_after_body_ms=849,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_0_2_la0_kb849", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_0_2_la0_kb849", _CASE_LIFE_0_2_la0_kb849)

def _CASE_LIFE_0_3_la0_kb850() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=0,
        knife_after_body_ms=850,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_0_3_la0_kb850", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_0_3_la0_kb850", _CASE_LIFE_0_3_la0_kb850)

def _CASE_LIFE_0_4_la0_kb2000() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=0,
        knife_after_body_ms=2000,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_0_4_la0_kb2000", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_0_4_la0_kb2000", _CASE_LIFE_0_4_la0_kb2000)

def _CASE_LIFE_1_0_la50_kb0() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=50,
        knife_after_body_ms=0,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_1_0_la50_kb0", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_1_0_la50_kb0", _CASE_LIFE_1_0_la50_kb0)

def _CASE_LIFE_1_1_la50_kb400() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=50,
        knife_after_body_ms=400,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_1_1_la50_kb400", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_1_1_la50_kb400", _CASE_LIFE_1_1_la50_kb400)

def _CASE_LIFE_1_2_la50_kb849() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=50,
        knife_after_body_ms=849,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_1_2_la50_kb849", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_1_2_la50_kb849", _CASE_LIFE_1_2_la50_kb849)

def _CASE_LIFE_1_3_la50_kb850() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=50,
        knife_after_body_ms=850,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_1_3_la50_kb850", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_1_3_la50_kb850", _CASE_LIFE_1_3_la50_kb850)

def _CASE_LIFE_1_4_la50_kb2000() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=50,
        knife_after_body_ms=2000,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_1_4_la50_kb2000", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_1_4_la50_kb2000", _CASE_LIFE_1_4_la50_kb2000)

def _CASE_LIFE_2_0_la100_kb0() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=100,
        knife_after_body_ms=0,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_2_0_la100_kb0", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_2_0_la100_kb0", _CASE_LIFE_2_0_la100_kb0)

def _CASE_LIFE_2_1_la100_kb400() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=100,
        knife_after_body_ms=400,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_2_1_la100_kb400", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_2_1_la100_kb400", _CASE_LIFE_2_1_la100_kb400)

def _CASE_LIFE_2_2_la100_kb849() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=100,
        knife_after_body_ms=849,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_2_2_la100_kb849", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_2_2_la100_kb849", _CASE_LIFE_2_2_la100_kb849)

def _CASE_LIFE_2_3_la100_kb850() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=100,
        knife_after_body_ms=850,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_2_3_la100_kb850", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_2_3_la100_kb850", _CASE_LIFE_2_3_la100_kb850)

def _CASE_LIFE_2_4_la100_kb2000() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=100,
        knife_after_body_ms=2000,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_2_4_la100_kb2000", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_2_4_la100_kb2000", _CASE_LIFE_2_4_la100_kb2000)

def _CASE_LIFE_3_0_la400_kb0() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=400,
        knife_after_body_ms=0,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_3_0_la400_kb0", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_3_0_la400_kb0", _CASE_LIFE_3_0_la400_kb0)

def _CASE_LIFE_3_1_la400_kb400() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=400,
        knife_after_body_ms=400,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_3_1_la400_kb400", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_3_1_la400_kb400", _CASE_LIFE_3_1_la400_kb400)

def _CASE_LIFE_3_2_la400_kb849() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=400,
        knife_after_body_ms=849,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_3_2_la400_kb849", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_3_2_la400_kb849", _CASE_LIFE_3_2_la400_kb849)

def _CASE_LIFE_3_3_la400_kb850() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=400,
        knife_after_body_ms=850,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_3_3_la400_kb850", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_3_3_la400_kb850", _CASE_LIFE_3_3_la400_kb850)

def _CASE_LIFE_3_4_la400_kb2000() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=400,
        knife_after_body_ms=2000,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_3_4_la400_kb2000", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_3_4_la400_kb2000", _CASE_LIFE_3_4_la400_kb2000)

def _CASE_LIFE_4_0_la800_kb0() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=800,
        knife_after_body_ms=0,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_4_0_la800_kb0", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_4_0_la800_kb0", _CASE_LIFE_4_0_la800_kb0)

def _CASE_LIFE_4_1_la800_kb400() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=800,
        knife_after_body_ms=400,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_4_1_la800_kb400", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_4_1_la800_kb400", _CASE_LIFE_4_1_la800_kb400)

def _CASE_LIFE_4_2_la800_kb849() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=800,
        knife_after_body_ms=849,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_4_2_la800_kb849", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_4_2_la800_kb849", _CASE_LIFE_4_2_la800_kb849)

def _CASE_LIFE_4_3_la800_kb850() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=800,
        knife_after_body_ms=850,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_4_3_la800_kb850", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_4_3_la800_kb850", _CASE_LIFE_4_3_la800_kb850)

def _CASE_LIFE_4_4_la800_kb2000() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=800,
        knife_after_body_ms=2000,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_4_4_la800_kb2000", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_4_4_la800_kb2000", _CASE_LIFE_4_4_la800_kb2000)

def _CASE_LIFE_5_0_la2000_kb0() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=2000,
        knife_after_body_ms=0,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_5_0_la2000_kb0", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_5_0_la2000_kb0", _CASE_LIFE_5_0_la2000_kb0)

def _CASE_LIFE_5_1_la2000_kb400() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=2000,
        knife_after_body_ms=400,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_5_1_la2000_kb400", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_5_1_la2000_kb400", _CASE_LIFE_5_1_la2000_kb400)

def _CASE_LIFE_5_2_la2000_kb849() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=2000,
        knife_after_body_ms=849,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_5_2_la2000_kb849", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_5_2_la2000_kb849", _CASE_LIFE_5_2_la2000_kb849)

def _CASE_LIFE_5_3_la2000_kb850() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=2000,
        knife_after_body_ms=850,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_5_3_la2000_kb850", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_5_3_la2000_kb850", _CASE_LIFE_5_3_la2000_kb850)

def _CASE_LIFE_5_4_la2000_kb2000() -> dict:
    ctx = HookContext(
        phase=LifePhase.TEAM_CHANGE,
        life_age_ms=2000,
        knife_after_body_ms=2000,
        dll_ready=1,
        hud_ok=True,
        weapon=0x100000,
        pawn=0x200000,
        in_match=True,
    )
    d = can_ipc(ctx, IpcMode.KNIFE_SETMODEL)
    return {"case": "CASE_LIFE_5_4_la2000_kb2000", "allow": d.allow, "reason": d.reason, "case_id": d.case_id}

_reg("CASE_LIFE_5_4_la2000_kb2000", _CASE_LIFE_5_4_la2000_kb2000)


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


def self_check(limit: int = 200) -> tuple[int, int]:
    rows = run_all(limit=limit)
    errors = sum(1 for r in rows if r.get("error"))
    return len(rows), errors
