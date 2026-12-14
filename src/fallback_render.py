"""Remote regen — CHỈ RegenerateWeaponSkins (an toàn, không gọi Update* qua remote thread)."""

from __future__ import annotations

import time

import app_log
from memory import Memory
from offsets import Offsets
from regenerate import Regenerator
from scenenode import find_view_model_weapon
from weapon_apply import refresh_weapon_render


class FallbackRenderBackend:
    """Gọi RegenerateWeaponSkins trên viewmodel (ưu tiên) hoặc world weapon."""

    def __init__(self, mem: Memory) -> None:
        self.mem = mem
        self.regen = Regenerator(mem)
        self._last: dict[int, float] = {}
        self._cooldown = 5.0

    @property
    def available(self) -> bool:
        return self.regen.available

    @property
    def composite_ok(self) -> bool:
        # Composite/subclass CHỈ qua DLL game-thread — không remote.
        return False

    def refresh_mesh(
        self, mem: Memory, off: Offsets, pawn: int, weapon: int, mask: int,
    ) -> None:
        try:
            vm = find_view_model_weapon(mem, off, pawn, weapon) if pawn else 0
            refresh_weapon_render(mem, off, pawn, weapon, vm, mask)
        except Exception as exc:  # noqa: BLE001
            app_log.debug(f"refresh_mesh: {exc}")

    def rebuild_weapon(
        self,
        weapon: int,
        *,
        pawn: int = 0,
        off: Offsets | None = None,
        change_model: bool = False,
        full_chain: bool = False,
        force: bool = False,
    ) -> bool:
        if not weapon or not self.regen.available:
            return False
        now = time.time()
        if not force and now - self._last.get(weapon, 0.0) < self._cooldown:
            return False
        self._last[weapon] = now

        vm = 0
        if pawn and off:
            vm = find_view_model_weapon(self.mem, off, pawn, weapon)

        # Chỉ regen 1 entity — viewmodel cho góc nhìn first-person.
        target = vm or weapon
        label = "viewmodel" if vm else "weapon"
        app_log.info(f"Regen: RegenerateWeaponSkins {label}=0x{target:X}")
        return self.regen.regenerate(target, timeout_ms=500)

    def rebuild_weapon_pair(
        self,
        mem: Memory,
        off: Offsets,
        pawn: int,
        weapon: int,
        mask: int,
        *,
        change_model: bool = False,
        full_chain: bool = False,
        force: bool = False,
    ) -> bool:
        self.refresh_mesh(mem, off, pawn, weapon, mask)
        return self.rebuild_weapon(
            weapon, pawn=pawn, off=off,
            change_model=change_model, full_chain=full_chain, force=force,
        )
