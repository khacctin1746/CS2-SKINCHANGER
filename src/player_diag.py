"""Chẩn đoán vì sao không đọc được local controller / pawn trong CS2."""

from __future__ import annotations

import ctypes
import json
import os
import time
from dataclasses import dataclass, field

import pymem.process

from app_paths import cache_dir
from entities import (
    entity_system_resolve_method,
    find_pawn_for_controller,
    get_entity_by_index,
    get_local_controller,
    get_local_controller_ipc,
    get_local_pawn,
    get_local_pawn_ipc,
    get_my_weapons,
    read_entity_system,
    read_team_num,
    resolve_handle,
)
from memory import Memory
from offsets import Offsets

_M_H_PLAYER_PAWN = 2348  # CCSPlayerController::m_hPlayerPawn (cs2-dumper 14201)
_SIGNON_LABELS = {
    0: "NONE (menu/chưa kết nối)",
    1: "CHALLENGE",
    2: "CONNECTED",
    3: "NEW",
    4: "PRESPAWN",
    5: "SPAWN",
    6: "FULL (trong trận)",
}


@dataclass
class PlayerProbe:
    admin: bool = False
    client_base: int = 0
    client_base_refreshed: int = 0
    client_base_changed: bool = False
    ctrl_ptr_addr: int = 0
    ctrl_ptr_readable: bool = False
    controller: int = 0
    pawn_ptr_addr: int = 0
    pawn_ptr_readable: bool = False
    pawn_direct: int = 0
    pawn_handle: int = 0
    pawn_from_handle: int = 0
    pawn: int = 0
    entity_list_slot: int = 0
    entity_list: int = 0
    entity_list_readable: bool = False
    entity_list_looks_valid: bool = False
    entity_list_method: str = ""
    pawn_from_m_hController: int = 0
    pawn_handle_base: int = 0
    game_rules: int = 0
    global_curtime: float = -1.0
    steam_id_live: int = 0
    steam_id_config: int = 0
    controller_scan: int = 0
    health: int = 0
    team: int = 0
    weapons: int = 0
    ipc_pawn: int = 0
    ipc_controller: int = 0
    engine2_base: int = 0
    engine2_loaded: bool = False
    net_client: int = 0
    signon: int = -1
    signon_label: str = "n/a"
    offsets_cache_age_h: float = -1.0
    offsets_refreshed: bool = False
    in_active_match: bool = False
    read_errors: list[str] = field(default_factory=list)
    hints: list[str] = field(default_factory=list)

    def summary(self) -> str:
        parts = [
            f"admin={'Y' if self.admin else 'N'}",
            f"client=0x{self.client_base:X}",
        ]
        if self.client_base_changed:
            parts.append(f"refresh→0x{self.client_base_refreshed:X}")
        parts.append(f"signon={self.signon}({self.signon_label})")
        if not self.in_active_match and not self.pawn:
            parts.append("menu/loading")
        parts.append(f"ctrl=0x{self.controller:X}")
        if self.controller_scan and not self.controller:
            parts.append(f"scan_ctrl=0x{self.controller_scan:X}")
        parts.append(f"pawn=0x{self.pawn:X}")
        if self.ipc_pawn and not self.pawn:
            parts.append(f"ipc_pawn=0x{self.ipc_pawn:X}")
        if self.pawn and self.health:
            parts.append(f"hp={self.health} team={self.team} súng={self.weapons}")
        if self.steam_id_live:
            parts.append(f"steam={self.steam_id_live}")
        elif self.steam_id_config:
            parts.append(f"steam_cfg={self.steam_id_config}")
        if self.hints:
            parts.append(f"gợi ý: {self.hints[0]}")
        return " | ".join(parts)

    def verbose_lines(self) -> list[str]:
        lines = [
            f"  admin={self.admin} | offsets cache ~{self.offsets_cache_age_h:.1f}h",
            f"  client.dll base=0x{self.client_base:X}"
            + (
                f" → refresh 0x{self.client_base_refreshed:X}"
                if self.client_base_changed
                else ""
            ),
            (
                f"  dwLocalPlayerController @ 0x{self.ctrl_ptr_addr:X}"
                f" readable={self.ctrl_ptr_readable} → ctrl=0x{self.controller:X}"
            ),
            (
                f"  dwLocalPlayerPawn @ 0x{self.pawn_ptr_addr:X}"
                f" readable={self.pawn_ptr_readable} → pawn*=0x{self.pawn_direct:X}"
            ),
            (
                f"  dwEntityList @ 0x{self.entity_list_slot:X}"
                f" → ptr=0x{self.entity_list:X} readable={self.entity_list_readable}"
                f" valid={self.entity_list_looks_valid}"
                + (f" via={self.entity_list_method}" if self.entity_list_method else "")
            ),
            f"  gameRules=0x{self.game_rules:X} global_curtime={self.global_curtime:.3f}",
            (
                f"  engine2 base=0x{self.engine2_base:X} loaded={self.engine2_loaded}"
                f" signon={self.signon} ({self.signon_label}) netClient=0x{self.net_client:X}"
            ),
            f"  IPC (DLL trong game): pawn=0x{self.ipc_pawn:X} ctrl=0x{self.ipc_controller:X}",
        ]
        if self.controller:
            lines.append(
                f"  m_hPlayerPawn handle=0x{self.pawn_handle:X}"
                f" → pawn=0x{self.pawn_from_handle:X}"
            )
            if self.pawn_handle_base and self.pawn_handle_base != self.pawn_handle:
                lines.append(f"  m_hPawn handle=0x{self.pawn_handle_base:X}")
            if self.pawn_from_m_hController:
                lines.append(f"  scan m_hController → pawn=0x{self.pawn_from_m_hController:X}")
            if self.steam_id_live:
                lines.append(f"  SteamID64 live={self.steam_id_live}")
        elif self.controller_scan:
            lines.append(f"  scan entityList: tìm thấy controller=0x{self.controller_scan:X} (offset global sai?)")
        if self.pawn:
            lines.append(f"  pawn hp={self.health} team={self.team} weapons={self.weapons}")
        for err in self.read_errors:
            lines.append(f"  ⚠ {err}")
        for hint in self.hints:
            lines.append(f"  → {hint}")
        return lines


def is_admin() -> bool:
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:  # noqa: BLE001
        return False


def _safe_read_ptr(mem: Memory, addr: int) -> int:
    if not mem.is_readable(addr, 8):
        return 0
    try:
        return mem.read_ptr(addr)
    except Exception:  # noqa: BLE001
        return 0


def _safe_read_u32(mem: Memory, addr: int) -> int:
    if not mem.is_readable(addr, 4):
        return 0
    try:
        return mem.read_u32(addr)
    except Exception:  # noqa: BLE001
        return 0


def _safe_read_u64(mem: Memory, addr: int) -> int:
    if not mem.is_readable(addr, 8):
        return 0
    try:
        return mem.read_u64(addr)
    except Exception:  # noqa: BLE001
        return 0


def _safe_read_i32(mem: Memory, addr: int) -> int:
    if not mem.is_readable(addr, 4):
        return 0
    try:
        return mem.read_i32(addr)
    except Exception:  # noqa: BLE001
        return 0


_OFFSETS_JSON_CACHE: dict | None = None
_OFFSETS_JSON_MTIME: float = 0.0


def _load_offsets_json() -> dict:
    """Parse offsets.json một lần — tránh hitch mỗi signon poll."""
    global _OFFSETS_JSON_CACHE, _OFFSETS_JSON_MTIME
    cache_path = os.path.join(str(cache_dir()), "offsets.json")
    try:
        mtime = os.path.getmtime(cache_path)
    except OSError:
        return {}
    if _OFFSETS_JSON_CACHE is not None and mtime == _OFFSETS_JSON_MTIME:
        return _OFFSETS_JSON_CACHE
    try:
        with open(cache_path, encoding="utf-8") as f:
            _OFFSETS_JSON_CACHE = json.load(f)
        _OFFSETS_JSON_MTIME = mtime
        return _OFFSETS_JSON_CACHE or {}
    except Exception:  # noqa: BLE001
        return {}


def _offsets_cache_age_hours() -> float:
    path = os.path.join(str(cache_dir()), "offsets.json")
    if not os.path.isfile(path):
        return -1.0
    return max(0.0, (time.time() - os.path.getmtime(path)) / 3600.0)


def _safe_read_float(mem: Memory, addr: int) -> float:
    if not mem.is_readable(addr, 4):
        return -1.0
    try:
        return mem.read_float(addr)
    except Exception:  # noqa: BLE001
        return -1.0


def _ptr_looks_valid(mem: Memory, ptr: int) -> bool:
    return bool(ptr) and ptr >= 0x10000 and mem.is_readable(ptr, 8)


_ENGINE2_BASE_CACHE: int = 0
_ENGINE2_PID_CACHE: int = 0
_SIGNON_OFF_CACHE: tuple[int, int] = (0, 0)  # (nc_off, signon_off)


def _read_engine_signon(mem: Memory) -> tuple[int, bool, int, int]:
    """(engine2_base, engine2_loaded, net_client, signon). signon=0 khi chưa kết nối."""
    global _ENGINE2_BASE_CACHE, _ENGINE2_PID_CACHE, _SIGNON_OFF_CACHE
    try:
        pid = 0
        try:
            pid = int(getattr(mem.pm, "process_id", 0) or 0)
        except Exception:  # noqa: BLE001
            pid = 0
        engine_base = _ENGINE2_BASE_CACHE
        if not engine_base or (pid and pid != _ENGINE2_PID_CACHE):
            mod = pymem.process.module_from_name(mem.pm.process_handle, "engine2.dll")
            if mod is None:
                return 0, False, 0, -1
            engine_base = int(mod.lpBaseOfDll)
            _ENGINE2_BASE_CACHE = engine_base
            _ENGINE2_PID_CACHE = pid
        nc_off, signon_off = _SIGNON_OFF_CACHE
        if not nc_off or not signon_off:
            raw = _load_offsets_json()
            if not raw:
                return engine_base, True, 0, 0
            eng = raw.get("engine2.dll", {})
            nc_off = int(eng.get("dwNetworkGameClient", 0))
            signon_off = int(eng.get("dwNetworkGameClient_signOnState", 0))
            if not nc_off or not signon_off:
                return engine_base, True, 0, 0
            _SIGNON_OFF_CACHE = (nc_off, signon_off)
        nc_addr = engine_base + nc_off
        net_client = _safe_read_ptr(mem, nc_addr)
        if not net_client:
            return engine_base, True, 0, 0
        signon = _safe_read_i32(mem, net_client + signon_off)
        return engine_base, True, net_client, signon
    except Exception:  # noqa: BLE001
        return 0, False, 0, -1


_BG_OFF_CACHE: int = 0


def read_background_map(mem: Memory) -> bool | None:
    """True = map nền (menu / sảnh). None = offset không đọc được, đừng đoán.

    Dump 2026-12-08: engine2 dwNetworkGameClient_isBackgroundMap = 0x2C143F,
    cộng vào NetworkGameClient giống signOnState. Signon FULL một mình
    không phân biệt sảnh với trận — menu cũng là một map.
    """
    global _BG_OFF_CACHE
    try:
        _base, loaded, net_client, _signon = _read_engine_signon(mem)
        if not loaded or not net_client:
            return None
        if not _BG_OFF_CACHE:
            raw = _load_offsets_json()
            if not raw:
                return None
            _BG_OFF_CACHE = int(
                raw.get("engine2.dll", {}).get("dwNetworkGameClient_isBackgroundMap", 0) or 0
            )
        if not _BG_OFF_CACHE:
            return None
        addr = int(net_client) + _BG_OFF_CACHE
        if not mem.is_readable(addr, 1):
            return None
        return mem.read_bytes(addr, 1)[0] != 0
    except Exception:  # noqa: BLE001
        return None


def read_rules_flag(mem: Memory, field_off: int) -> bool:
    """Một bool trên CCSGameRules (intro cutscene, đang đổi phe cuối round)."""
    if not field_off:
        return False
    rules = _read_game_rules(mem)
    if not rules:
        return False
    addr = int(rules) + int(field_off)
    if not mem.is_readable(addr, 1):
        return False
    try:
        return mem.read_bytes(addr, 1)[0] != 0
    except Exception:  # noqa: BLE001
        return False


def read_signon_quick(mem: Memory) -> int:
    """Chỉ signon state — nhẹ, gọi mỗi tick menu→trận."""
    try:
        _base, loaded, _nc, signon = _read_engine_signon(mem)
        if not loaded:
            return -1
        return int(signon)
    except Exception:  # noqa: BLE001
        return -1


def _read_global_curtime(mem: Memory) -> float:
    try:
        raw = _load_offsets_json()
        gv_off = int(raw.get("client.dll", {}).get("dwGlobalVars", 0))
        if not gv_off:
            return -1.0
        gv = _safe_read_ptr(mem, mem.client_base + gv_off)
        if not gv:
            return -1.0
        return _safe_read_float(mem, gv + 0x10)
    except Exception:  # noqa: BLE001
        return -1.0


def _read_game_rules(mem: Memory) -> int:
    try:
        raw = _load_offsets_json()
        gr_off = int(raw.get("client.dll", {}).get("dwGameRules", 0))
        if not gr_off:
            return 0
        return _safe_read_ptr(mem, mem.client_base + gr_off)
    except Exception:  # noqa: BLE001
        return 0


def _infer_match_state(p: PlayerProbe) -> bool:
    if p.pawn and p.health > 0:
        return True
    if p.controller and p.entity_list_looks_valid:
        return True
    # signon=FULL một mình dễ false-positive (offset engine lệch / menu).
    # Cần thêm gameRules hoặc entityList hợp lệ.
    if p.signon >= 6 and p.game_rules and p.entity_list_looks_valid:
        return True
    if p.game_rules and p.entity_list_looks_valid:
        return True
    return False


def find_controller_by_steam(
    mem: Memory,
    off: Offsets,
    steam_id64: int,
    *,
    max_index: int = 2048,
) -> int:
    """Quét entity list tìm controller có m_steamID khớp (chỉ khi offset global = 0)."""
    if not steam_id64:
        return 0
    entity_list = read_entity_system(mem, off)
    if not entity_list:
        return 0
    steam_off = off.m_steamID
    for idx in range(1, max_index):
        ent = get_entity_by_index(mem, off, idx)
        if ent < 0x10000:
            continue
        sid = _safe_read_u64(mem, ent + steam_off)
        if sid == steam_id64:
            return ent
    return 0


def probe_player_state(
    mem: Memory,
    off: Offsets,
    *,
    steam_id_config: int = 0,
    refresh_base: bool = False,
) -> PlayerProbe:
    """Thu thập trạng thái đọc pawn/controller — không ghi memory."""
    p = PlayerProbe(
        admin=is_admin(),
        client_base=mem.client_base,
        steam_id_config=int(steam_id_config or 0),
        offsets_cache_age_h=_offsets_cache_age_hours(),
    )

    if refresh_base:
        old = mem.client_base
        if mem.refresh_client_base():
            p.client_base_refreshed = mem.client_base
            p.client_base_changed = mem.client_base != old
            p.client_base = mem.client_base

    p.ctrl_ptr_addr = mem.client_base + off.dwLocalPlayerController
    p.pawn_ptr_addr = mem.client_base + off.dwLocalPlayerPawn
    p.ctrl_ptr_readable = mem.is_readable(p.ctrl_ptr_addr, 8)
    p.pawn_ptr_readable = mem.is_readable(p.pawn_ptr_addr, 8)

    p.controller = _safe_read_ptr(mem, p.ctrl_ptr_addr) if p.ctrl_ptr_readable else 0
    p.pawn_direct = _safe_read_ptr(mem, p.pawn_ptr_addr) if p.pawn_ptr_readable else 0
    if not p.controller:
        # Fallback quét entity (dwLocalPlayerController đôi khi =0 dù đã spawn).
        from entities import get_local_controller
        p.controller = get_local_controller(mem, off)
        if p.controller:
            p.controller_scan = p.controller
    p.entity_list = read_entity_system(mem, off, refresh=True)
    p.entity_list_slot = mem.client_base + off.dwEntityList
    p.entity_list_method = entity_system_resolve_method(mem, off)
    p.entity_list_readable = bool(p.entity_list)
    p.entity_list_looks_valid = p.entity_list_readable and bool(
        _safe_read_ptr(mem, p.entity_list + 0x10) if p.entity_list else 0,
    )
    p.game_rules = _read_game_rules(mem)
    p.global_curtime = _read_global_curtime(mem)

    p.engine2_base, p.engine2_loaded, p.net_client, p.signon = _read_engine_signon(mem)
    p.signon_label = _SIGNON_LABELS.get(p.signon, f"unknown({p.signon})")

    if p.controller:
        p.pawn_handle = _safe_read_u32(mem, p.controller + off.m_hPlayerPawn)
        p.pawn_handle_base = _safe_read_u32(mem, p.controller + off.m_hPawn)
        p.pawn_from_handle = resolve_handle(mem, off, p.pawn_handle) if p.pawn_handle else 0
        if not p.pawn_from_handle and p.pawn_handle_base:
            p.pawn_from_handle = resolve_handle(mem, off, p.pawn_handle_base)
        p.pawn_from_m_hController = find_pawn_for_controller(mem, off, p.controller)
        p.steam_id_live = _safe_read_u64(mem, p.controller + off.m_steamID)

    p.pawn = get_local_pawn(mem, off)
    p.ipc_pawn = get_local_pawn_ipc(mem, off)
    p.ipc_controller = get_local_controller_ipc(mem, off)
    if not p.pawn and p.ipc_pawn:
        p.pawn = p.ipc_pawn
    if not p.controller and p.ipc_controller:
        p.controller = p.ipc_controller

    if not p.controller and p.steam_id_config and p.entity_list_readable:
        p.controller_scan = find_controller_by_steam(mem, off, p.steam_id_config)

    if p.pawn:
        p.health = _safe_read_i32(mem, p.pawn + off.m_iHealth)
        p.team = read_team_num(mem, off, p.pawn)
        try:
            p.weapons = len(get_my_weapons(mem, off, p.pawn))
        except Exception as exc:  # noqa: BLE001
            p.read_errors.append(f"get_my_weapons: {exc}")

    p.in_active_match = _infer_match_state(p)

    if not p.admin:
        p.hints.append("Chạy tool bằng Run as Administrator")

    if not p.engine2_loaded:
        p.hints.append("Không tìm thấy engine2.dll — CS2 chưa load xong?")

    if p.ipc_pawn and not p.entity_list_looks_valid:
        p.hints.insert(
            0,
            "External memory ctrl=0 nhưng DLL thấy pawn — dùng IPC pawn (cần skinhook_v4 mới)",
        )

    if not p.in_active_match and not p.pawn:
        p.hints.append(
            "CS2 đang menu/loading (ctrl=0, entityList không hợp lệ). "
            "Play → Deathmatch → spawn — tool tự nhận pawn, không cần CHẠY lại",
        )
    elif p.signon >= 6 and not p.controller and not p.pawn:
        p.hints.append(
            "signon=FULL nhưng ctrl/pawn=0 — offset client lệch build. "
            "Tool đang tự pattern-scan; restart tool sau khi spawn. "
            "Hoặc chạy cs2-dumper local rồi copy offsets.json vào cache/",
        )
    elif p.in_active_match and not p.controller and not p.controller_scan:
        p.hints.append("Trong trận nhưng ctrl=0 — chạy: python src/main.py offsets")

    if p.signon in (0, 1, 2, 3, 4) and not p.pawn:
        if not any("menu/loading" in h for h in p.hints):
            p.hints.append("Signon chưa FULL — đợi map load xong rồi spawn")

    if not p.entity_list_looks_valid and not p.pawn and p.signon < 0:
        p.hints.append("Không đọc được engine signon — kiểm tra mạng / cập nhật offset")

    if p.controller_scan and not p.controller:
        p.hints.append(
            "Tìm thấy controller qua SteamID nhưng dwLocalPlayerController=0 — offset global lỗi",
        )

    if p.controller and not p.pawn and p.pawn_handle in (0, 0xFFFFFFFF):
        if p.pawn_from_m_hController:
            p.hints.append(
                "m_hPlayerPawn=0 nhưng tìm được pawn qua m_hController — offset handle có thể lệch",
            )
        else:
            p.hints.append("Controller OK nhưng chưa có pawn — đợi spawn hoặc đang spectator")

    if p.client_base_changed and p.pawn:
        p.hints.insert(0, "Refresh client.dll base đã sửa — pawn đọc được")

    if not p.hints and not p.pawn:
        p.hints.append("Vào DM/Practice, spawn có súng")

    return p


def log_player_probe(
    probe: PlayerProbe,
    *,
    verbose: bool = False,
    prefix: str = "[diag]",
) -> None:
    import app_log

    if verbose:
        app_log.info(f"{prefix} player state:")
        for line in probe.verbose_lines():
            app_log.info(line)
    else:
        app_log.info(f"{prefix} {probe.summary()}")
