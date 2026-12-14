"""Apex runtime self-test."""

from __future__ import annotations

import app_log
from .case_matrix import aggregate, self_check
from .scoring import scorecard
from .types import ApexMetrics


def run() -> bool:
    m = ApexMetrics(fps=200, loop_ms=40, switch_ms=20, life_settled=True)
    sc = scorecard(m)
    n, err = self_check(200)
    agg = aggregate(200)
    app_log.info(
        f"apex_runtime: score={sc.overall:.1f} cases={n}/{err} "
        f"poll_avg={agg.get('poll_avg')} score_avg={agg.get('score_avg')}"
    )
    return err == 0
