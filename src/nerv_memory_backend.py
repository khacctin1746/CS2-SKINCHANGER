"""Nerv memory backend — CHỈ overlay file, không ghi memory (tránh crash).

Khi overlay đã deploy texture vào game/csgo/, ghi memory (fake item ID,
attributes, scene node) gây crash CS2. Chế độ này chỉ giữ vòng lặp diag.
"""

from __future__ import annotations

import app_log
from memory import Memory


class NervMemoryBackend:
    """Overlay-only — không inject DLL, không ghi memory."""

    supports_knife_model = False
    skip_restore = True
    use_regen = False
    knife_paint_only = True
    overlay_only_memory = True

    def __init__(self, mem: Memory) -> None:
        self.mem = mem
        self.last_error = ""
        app_log.info("Nerv: chỉ overlay file — KHÔNG ghi memory (tránh crash)")

    @property
    def available(self) -> bool:
        return True

    @property
    def hook_ok(self) -> bool:
        return True

    def rebuild_nerv(self, weapon: int, hud_weapon: int, mask: int, **kwargs) -> bool:
        del weapon, hud_weapon, mask, kwargs
        return True

    @property
    def last_status(self) -> int:
        return 0

    def last_apply_ok(self) -> bool:
        return True

    def release_stale_slot(self) -> bool:
        return False

    def request_global_regen(self, *, timeout: float = 3.0) -> bool:
        del timeout
        return False
