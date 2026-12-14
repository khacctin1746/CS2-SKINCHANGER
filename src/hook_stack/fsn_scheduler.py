"""FSN command scheduler — coalesce IPC so apply lands next stage-7 frame (~0 wait)."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable

from .policy import can_ipc, decide_apply
from .telemetry import TELEMETRY
from .types import ApplyKind, HookContext, IpcMode, PolicyDecision


@dataclass(order=True)
class ScheduledCmd:
    priority: int
    seq: int
    mode: IpcMode = field(compare=False)
    payload: dict[str, Any] = field(compare=False, default_factory=dict)
    kind: ApplyKind = field(compare=False, default=ApplyKind.IPC_GUN)


class FsnScheduler:
    """Priority queue in Python; DLL still executes one cmd/FSN (ABI safe)."""

    # Higher priority first (lower number)
    PRIORITY = {
        ApplyKind.IPC_ATTR: 10,
        ApplyKind.IPC_GUN: 20,
        ApplyKind.IPC_KNIFE: 30,
        ApplyKind.IPC_BODY: 80,  # body last — heavy / crashy if spammed
        ApplyKind.STICKY: 90,
    }

    def __init__(self) -> None:
        self._q: list[ScheduledCmd] = []
        self._seq = 0
        self._last_submit_ns = 0

    def clear(self) -> None:
        self._q.clear()

    def enqueue(self, ctx: HookContext, kind: ApplyKind, mode: IpcMode, **payload) -> PolicyDecision:
        d = decide_apply(ctx, kind)
        if not d.allow and not d.coalesce:
            return d
        # Coalesce: replace same mode+weapon
        weapon = int(payload.get("weapon", 0) or 0)
        self._q = [
            c for c in self._q
            if not (c.mode == mode and int(c.payload.get("weapon", 0) or 0) == weapon)
        ]
        self._seq += 1
        pri = self.PRIORITY.get(kind, 50)
        self._q.append(ScheduledCmd(priority=pri, seq=self._seq, mode=mode, payload=payload, kind=kind))
        self._q.sort()
        return d if d.allow else PolicyDecision(
            allow=True,
            technique=d.technique,
            mode=mode,
            risk=d.risk,
            reason="coalesced for next FSN",
            coalesce=True,
        )

    def pop_ready(self, ctx: HookContext) -> ScheduledCmd | None:
        while self._q:
            cmd = self._q[0]
            d = can_ipc(ctx, cmd.mode)
            if d.allow:
                self._q.pop(0)
                return cmd
            if d.coalesce:
                return None
            # Drop forbidden permanently
            self._q.pop(0)
        return None

    def flush_one(self, ctx: HookContext, submit: Callable[[ScheduledCmd], bool]) -> bool:
        cmd = self.pop_ready(ctx)
        if not cmd:
            return False
        key = TELEMETRY.begin("fsn_submit", mode=int(cmd.mode))
        ok = False
        try:
            ok = bool(submit(cmd))
        finally:
            TELEMETRY.end(key, ok=ok)
        return ok


SCHEDULER = FsnScheduler()
