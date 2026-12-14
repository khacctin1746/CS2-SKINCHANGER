"""Latency / FPS-adjacent telemetry for hook stack."""

from __future__ import annotations

import time
from collections import deque
from dataclasses import dataclass, field

from .types import LatencySample


@dataclass
class Telemetry:
    max_samples: int = 512
    _samples: deque[LatencySample] = field(default_factory=lambda: deque(maxlen=512))
    _open: dict[str, LatencySample] = field(default_factory=dict)

    def begin(self, name: str, **meta) -> str:
        key = f"{name}:{time.perf_counter_ns()}"
        self._open[key] = LatencySample(name=name, start_ns=time.perf_counter_ns(), meta=dict(meta))
        return key

    def end(self, key: str, *, ok: bool = True, **meta) -> float:
        s = self._open.pop(key, None)
        if s is None:
            return -1.0
        s.end_ns = time.perf_counter_ns()
        s.ok = ok
        s.meta.update(meta)
        self._samples.append(s)
        return s.ms

    def last_ms(self, name: str) -> float | None:
        for s in reversed(self._samples):
            if s.name == name:
                return s.ms
        return None

    def p95_ms(self, name: str) -> float | None:
        vals = sorted(s.ms for s in self._samples if s.name == name and s.end_ns)
        if not vals:
            return None
        return vals[max(0, int(len(vals) * 0.95) - 1)]

    def summary(self) -> dict[str, float]:
        out: dict[str, float] = {}
        names = {s.name for s in self._samples}
        for n in names:
            p = self.p95_ms(n)
            if p is not None:
                out[f"{n}_p95_ms"] = round(p, 3)
        return out


TELEMETRY = Telemetry()
