"""Legacy memory loop (không Nerv/DLL)."""

from __future__ import annotations

import app_log
from config import ResolvedConfig
from memory import Memory
from offsets import Offsets
from weapon_apply import apply_weapon_pair

_STATE: dict[int, tuple] = {}
_ATTRS: dict[int, int] = {}


def tick_legacy(
    mem: Memory,
    off: Offsets,
    cfg: ResolvedConfig,
    knife_defs: set[int],
    pawn: int,
    weapons: list[int],
    *,
    active_weapon: int = 0,
) -> int:
    applied = 0
    inject = cfg.attribute_injection and not cfg.safe_mode

    for weapon in weapons:
        try:
            cur_def = mem.read_i32(weapon + off.item_definition_index)
        except Exception:  # noqa: BLE001
            continue

        if cfg.knife and cur_def in knife_defs:
            info, change_model = cfg.knife, True
        else:
            info = cfg.gun_for_team(cur_def, 0)
            if info is None:
                continue
            change_model = False

        applied += 1
        sig = (info.target_def_index, info.paint_kit, info.seed, round(info.wear, 4))
        if _STATE.get(weapon) != sig:
            apply_weapon_pair(
                mem, off, pawn, weapon, info, cfg.steam_id64, _ATTRS,
                inject_attrs=inject, change_model=change_model,
                log_vm=(weapon == active_weapon),
            )
            _STATE[weapon] = sig
            app_log.info(f"Legacy ghi: def={cur_def} paint={info.paint_kit}")

    return applied
