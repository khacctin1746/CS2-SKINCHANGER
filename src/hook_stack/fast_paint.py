"""0ms memory paint path — no sleep, no IPC wait, pointer-validated writes."""

from __future__ import annotations

from typing import Any

from .policy import can_memory_paint
from .telemetry import TELEMETRY
from .types import HookContext, LifePhase


def paint_gun_sync(
    apply_fn,
    *,
    ctx: HookContext,
    mem: Any,
    off: Any,
    weapon: int,
    info: Any,
    steam_id: int,
    attr_cache: dict,
    inject_attrs: bool = True,
) -> bool:
    """Synchronous memory paint. Returns True if write attempted."""
    ctx.weapon = weapon
    d = can_memory_paint(ctx)
    if not d.allow:
        return False
    key = TELEMETRY.begin("fast_paint_gun", weapon=weapon, paint=getattr(info, "paint_kit", 0))
    try:
        apply_fn(
            mem, off, weapon, info, steam_id, attr_cache,
            inject_attrs=inject_attrs,
        )
        TELEMETRY.end(key, ok=True)
        return True
    except Exception:  # noqa: BLE001
        TELEMETRY.end(key, ok=False)
        return False


def paint_knife_sync(
    apply_fn,
    *,
    ctx: HookContext,
    mem: Any,
    off: Any,
    weapon: int,
    info: Any,
    steam_id: int,
    attr_cache: dict,
) -> bool:
    ctx.weapon = weapon
    d = can_memory_paint(ctx)
    if not d.allow:
        return False
    key = TELEMETRY.begin("fast_paint_knife", weapon=weapon)
    try:
        apply_fn(mem, off, weapon, info, steam_id, attr_cache)
        TELEMETRY.end(key, ok=True)
        return True
    except Exception:  # noqa: BLE001
        TELEMETRY.end(key, ok=False)
        return False


def ctx_from_nerv(runner) -> HookContext:
    """Best-effort snapshot from NervSkinRunner for policy."""
    now_life = 0
    if getattr(runner, "_life_started_at", 0):
        import time
        now_life = int((time.time() - runner._life_started_at) * 1000)
    body_age = 10**9
    if getattr(runner, "_last_glove_body_at", 0):
        import time
        body_age = int((time.time() - runner._last_glove_body_at) * 1000)
    knife_body = 10**9
    if getattr(runner, "_knife_after_body_until", 0):
        import time
        left = runner._knife_after_body_until - time.time()
        knife_body = int(max(0.0, left) * 1000)
    phase = LifePhase.ALIVE
    if getattr(runner, "_death_locked", False):
        phase = LifePhase.DEATH_LOCK
    elif getattr(runner, "_awaiting_respawn", False):
        phase = LifePhase.SPECTATOR
    elif not getattr(runner, "_life_loaded", False):
        phase = LifePhase.SPAWN_LOAD
    dll_ready = 0
    try:
        if runner.dll and runner.dll.hook_ok:
            dll_ready = 1
    except Exception:  # noqa: BLE001
        pass
    freeze = False
    ipc_busy = False
    ipc_mode = 0
    try:
        if runner.dll:
            freeze = bool(getattr(runner.dll, "frozen", False))
            ipc_busy = bool(getattr(runner.dll, "ipc_busy", False))
    except Exception:  # noqa: BLE001
        pass
    return HookContext(
        phase=phase,
        death_locked=bool(getattr(runner, "_death_locked", False)),
        freeze=freeze,
        ipc_busy=ipc_busy,
        ipc_mode=ipc_mode,
        life_age_ms=now_life,
        body_age_ms=body_age,
        knife_after_body_ms=knife_body,
        dll_ready=dll_ready,
        in_match=bool(getattr(runner, "_in_match", False)),
        team=int(getattr(runner, "m_last_team", 0) or 0),
    )
