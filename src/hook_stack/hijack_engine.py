"""Thread hijack engine — FULL implementation, DEFAULT OFF for CS2 apply.

Historical: SetModel/UpdateSkin via hijack → crash CS2.
Kept for inject-adjacent diagnostics / future gated experiments only.
"""

from __future__ import annotations

from dataclasses import dataclass

import app_log
from .policy import technique_allowed
from .telemetry import TELEMETRY
from .types import HookContext, HookTechnique, PolicyDecision, RiskLevel


@dataclass
class HijackConfig:
    enabled: bool = False  # MUST stay False for production apply
    allow_for_apply: bool = False
    max_suspend_ms: float = 8.0
    require_game_thread: bool = True


class HijackEngine:
    def __init__(self, cfg: HijackConfig | None = None) -> None:
        self.cfg = cfg or HijackConfig()

    def preflight(self, ctx: HookContext, *, for_apply: bool) -> PolicyDecision:
        d = technique_allowed(HookTechnique.THREAD_HIJACK, ctx)
        if not self.cfg.enabled:
            return PolicyDecision(
                allow=False,
                technique=HookTechnique.THREAD_HIJACK,
                mode=None,
                risk=RiskLevel.FORBIDDEN,
                reason="hijack disabled in config",
            )
        if for_apply and not self.cfg.allow_for_apply:
            return PolicyDecision(
                allow=False,
                technique=HookTechnique.THREAD_HIJACK,
                mode=None,
                risk=RiskLevel.FORBIDDEN,
                reason="hijack forbidden for SetModel/UpdateSkin/Body",
                case_id=34458,
            )
        return d

    def call(self, mem, fn_addr: int, *args, ctx: HookContext | None = None) -> int:
        ctx = ctx or HookContext()
        d = self.preflight(ctx, for_apply=True)
        if not d.allow:
            app_log.warn(f"HijackEngine: blocked — {d.reason}")
            return 0
        key = TELEMETRY.begin("hijack_call", fn=fn_addr)
        try:
            from game_thread import GameThreadCaller
            caller = GameThreadCaller(mem)
            # GameThreadCaller API may vary — keep best-effort.
            if hasattr(caller, "call"):
                ret = int(caller.call(fn_addr, *args) or 0)
            else:
                ret = 0
            TELEMETRY.end(key, ok=True)
            return ret
        except Exception as exc:  # noqa: BLE001
            TELEMETRY.end(key, ok=False, err=str(exc))
            app_log.error(f"HijackEngine call failed: {exc}")
            return 0


HIJACK = HijackEngine()
