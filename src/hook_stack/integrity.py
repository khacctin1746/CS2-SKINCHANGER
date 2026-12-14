"""Hook integrity watchdog — detect VMT restore / dll unload."""

from __future__ import annotations

import time
from dataclasses import dataclass, field

import app_log


@dataclass
class IntegrityReport:
    ok: bool
    dll_ready: int = 0
    notes: list[str] = field(default_factory=list)


class IntegrityWatch:
    def __init__(self) -> None:
        self._last_ok = 0.0
        self._fail_streak = 0

    def check(self, ipc) -> IntegrityReport:
        notes: list[str] = []
        try:
            ready = int(getattr(ipc, "dll_ready", 0) or 0)
        except Exception:  # noqa: BLE001
            return IntegrityReport(ok=False, notes=["ipc read fail"])
        if ready != 1:
            self._fail_streak += 1
            notes.append(f"dll_ready={ready}")
            return IntegrityReport(ok=False, dll_ready=ready, notes=notes)
        self._fail_streak = 0
        self._last_ok = time.time()
        return IntegrityReport(ok=True, dll_ready=ready, notes=notes)

    def warn_if_bad(self, ipc) -> bool:
        r = self.check(ipc)
        if not r.ok and self._fail_streak in (1, 5, 20):
            app_log.warn(f"IntegrityWatch: {', '.join(r.notes)} streak={self._fail_streak}")
        return r.ok


WATCH = IntegrityWatch()
