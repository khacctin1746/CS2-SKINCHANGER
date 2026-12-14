"""Special User APC engine — inject-time only (LoadLibrary), not skin apply."""

from __future__ import annotations

from dataclasses import dataclass

import app_log
from .policy import technique_allowed
from .telemetry import TELEMETRY
from .types import HookContext, HookTechnique


@dataclass
class ApcConfig:
    enabled: bool = True
    for_apply: bool = False  # never queue UpdateSkin via APC


class ApcEngine:
    def __init__(self, cfg: ApcConfig | None = None) -> None:
        self.cfg = cfg or ApcConfig()

    def allowed(self, ctx: HookContext, *, for_apply: bool = False) -> bool:
        if for_apply or self.cfg.for_apply:
            return False
        d = technique_allowed(HookTechnique.SPECIAL_USER_APC, ctx)
        return d.allow and self.cfg.enabled

    def note_inject_path(self) -> None:
        app_log.info("ApcEngine: Special User APC path available for LoadLibrary inject")


APC = ApcEngine()
