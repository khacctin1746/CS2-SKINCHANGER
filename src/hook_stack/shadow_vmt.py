"""Pro external shadow-VMT installer — wraps vmt_install with integrity + restore."""

from __future__ import annotations

import struct
from dataclasses import dataclass, field

import app_log
from .policy import technique_allowed
from .telemetry import TELEMETRY
from .types import HookContext, HookTechnique, PolicyDecision


@dataclass
class ShadowVmtState:
    object_ptr: int = 0
    original_vmt: int = 0
    shadow_vmt: int = 0
    slot_count: int = 0
    fsn_index: int = -1
    fsn_original: int = 0
    fsn_detour: int = 0
    installed: bool = False
    crc64: int = 0
    history: list[str] = field(default_factory=list)


def _crc64_bytes(data: bytes) -> int:
    crc = 0xFFFFFFFFFFFFFFFF
    for b in data:
        crc ^= b
        for _ in range(8):
            crc = (crc >> 1) ^ 0xC96C5795D7870F42 if (crc & 1) else (crc >> 1)
    return crc & 0xFFFFFFFFFFFFFFFF


class ShadowVmtEngine:
    """External process shadow VMT — production path for CS2 FSN."""

    MIN_SLOTS = 512  # crash 051404 if shorter

    def __init__(self) -> None:
        self.state = ShadowVmtState()

    def preflight(self, ctx: HookContext) -> PolicyDecision:
        return technique_allowed(HookTechnique.EXTERNAL_SHADOW_VMT, ctx)

    def install(self, pm, dll_base: int, dll_path: str, ctx: HookContext | None = None) -> bool:
        ctx = ctx or HookContext()
        d = self.preflight(ctx)
        if not d.allow:
            app_log.error(f"ShadowVMT blocked: {d.reason}")
            return False
        key = TELEMETRY.begin("shadow_vmt_install")
        try:
            from vmt_install import install_fsn_vmt
            ok = bool(install_fsn_vmt(pm, dll_base, dll_path))
            self.state.installed = ok
            self.state.history.append(f"install={'ok' if ok else 'fail'}")
            TELEMETRY.end(key, ok=ok)
            if ok:
                app_log.info("ShadowVMT: install OK (external, slots>=512)")
            return ok
        except Exception as exc:  # noqa: BLE001
            TELEMETRY.end(key, ok=False, err=str(exc))
            app_log.error(f"ShadowVMT install exc: {exc}")
            return False

    def verify_remote_vmt(self, pm, object_ptr: int, expect_slots: int = 512) -> bool:
        """Read vptr and ensure shadow region still looks like a table."""
        try:
            vmt = int.from_bytes(pm.read_bytes(object_ptr, 8), "little")
            if vmt < 0x10000:
                return False
            sample = pm.read_bytes(vmt, min(expect_slots, 32) * 8)
            if len(sample) < 16:
                return False
            self.state.crc64 = _crc64_bytes(sample)
            self.state.object_ptr = object_ptr
            self.state.shadow_vmt = vmt
            return True
        except Exception:  # noqa: BLE001
            return False

    def note_forbidden_raw_swap(self) -> None:
        app_log.warn("ShadowVMT: RAW_VMT_SWAP without full copy is FORBIDDEN (051404)")


SHADOW_VMT = ShadowVmtEngine()
