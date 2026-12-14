"""Backend render: memory mesh refresh + regen (KHÔNG thread hijack — gây crash CS2)."""

from __future__ import annotations

import time

from internal import InternalFunctions
from memory import Memory
from offsets import Offsets
from regenerate import Regenerator
from scenenode import find_view_model_weapon, refresh_scene_hierarchy, set_mesh_group_mask


class RenderBackend:
    """Ép rebuild material qua memory + RegenerateWeaponSkins (remote thread, có try/except)."""

    def __init__(self, mem: Memory, quiet: bool = False) -> None:
        self.mem = mem
        self._quiet = quiet
        self.regen = Regenerator(mem)
        self.internals = InternalFunctions(mem, quiet=quiet, enable_calls=False)
        self._last_rebuild: dict[int, float] = {}
        self._hijack_disabled = True  # thread hijack làm crash CS2 — tắt vĩnh viễn

    @property
    def regen_ok(self) -> bool:
        return self.regen.available

    @property
    def internal_ok(self) -> bool:
        return self.internals.available

    def _throttle(self, weapon: int, min_interval: float = 0.5) -> bool:
        now = time.time()
        last = self._last_rebuild.get(weapon, 0.0)
        if now - last < min_interval:
            return False
        self._last_rebuild[weapon] = now
        return True

    def refresh_mesh(self, mem: Memory, off: Offsets, pawn: int, weapon: int, mask: int) -> None:
        try:
            set_mesh_group_mask(mem, weapon, mask)
            refresh_scene_hierarchy(mem, weapon, mask)
            if pawn:
                vm = find_view_model_weapon(mem, off, pawn, weapon)
                if vm:
                    set_mesh_group_mask(mem, vm, mask)
                    refresh_scene_hierarchy(mem, vm, mask)
        except Exception:  # noqa: BLE001
            pass

    def rebuild_weapon(self, weapon: int, pawn: int | None = None) -> None:
        """Gọi RegenerateWeaponSkins — caller truyền cả viewmodel addr nếu cần."""
        if not weapon or not self._throttle(weapon):
            return
        if not self.regen.available:
            return
        try:
            self.regen.regenerate(weapon, timeout_ms=800)
        except Exception:  # noqa: BLE001
            pass
