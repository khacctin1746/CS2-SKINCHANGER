"""Runtime self-check for hook_stack."""

from __future__ import annotations

import app_log
from .case_matrix import self_check
from .strategies import plan_production
from .types import HookTechnique


def run() -> bool:
    plan = plan_production()
    app_log.info(
        "hook_stack: inject="
        + ",".join(t.name for t in plan.inject_order if isinstance(t, HookTechnique))
    )
    n, err = self_check(limit=300)
    app_log.info(f"hook_stack self_check: ran={n} errors={err}")
    return err == 0
