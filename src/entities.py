"""Duyệt entity list của CS2 để lấy pawn cục bộ và danh sách vũ khí đang cầm."""

from __future__ import annotations

import time

from memory import Memory
from offsets import Offsets
from pattern_scan import resolve_entity_system_ptr
from weapon_apply import is_valid_weapon_def, read_weapon_def

# Kích thước mỗi entry trong entity list của Source 2 (stride 0x70 sau bản update 2025+).
_ENTITY_STRIDE = 112

_MATCH_TEAMS = frozenset({2, 3})
_entity_system_cache: tuple[int, str] = (0, "")
_TEAM_FALLBACK_DELTA = 4  # build 2026-07: m_iTeamNum thực tế lệch -4 so với cs2-dumper
_WEAPON_SCAN_COOLDOWN_SEC = 0.20
_weapon_cache_by_pawn: dict[int, tuple[float, list[int]]] = {}
_active_cache_by_pawn: dict[int, tuple[float, int]] = {}
_IPC_EMPTY_GRACE_SEC = 0.35  # ngắn — đừng giữ AWP stale 2s sau đổi phe
_WEAPON_SVC_MERGE_GAP_SEC = 5.0  # A21 — IPC đã có list; merge thưa hơn
_TEAM_CACHE: dict[int, tuple[float, int]] = {}
_TEAM_CACHE_TTL = 0.05  # B29 — đội đổi nhanh; invalidate thêm lúc team_change
_weapon_svc_merge_at: dict[int, float] = {}
_ACTIVE_CACHE_GRACE_SEC = 0.08  # B35 — Q nhanh hơn
_PAWN_INDEX_CACHE_SEC = 1.0
_pawn_index_cache: dict[int, tuple[float, int]] = {}
_ENABLE_EXTERNAL_WEAPON_SCAN = False
_PAWN_STICKY_SEC = 3.0
_last_good_pawn: int = 0
_last_good_pawn_at: float = 0.0
_LOCAL_CTRL_CACHE_SEC = 2.0
_local_ctrl_cache: tuple[float, int] = (0.0, 0)
_local_ctrl_scan_at: float = 0.0
_local_ctrl_fail_until: float = 0.0
_VM_ENTITY_CACHE_SEC = 0.50
_VM_ENTITY_SCAN_COOLDOWN_SEC = 0.75
_vm_entity_cache: dict[int, tuple[float, int]] = {}
_vm_entity_scan_at: float = 0.0
# Trần index cho các fallback scan. Pawn: 1..64. Weapon/viewmodel: entity list
# thực tế đặc ở phần đầu; quét tới 8192 = hitch vài trăm ms mỗi lần (audit P1/P2/P6).
_MAX_PAWN_INDEX = 128
_MAX_WEAPON_SCAN_INDEX = 1024
_MAX_VM_SCAN_INDEX = 1024
# Ngân sách thời gian cho 1 lần scan fallback — thà thiếu hơn stall frame.
_SCAN_BUDGET_SEC = 0.020


def _safe_read_ptr(mem: Memory, addr: int) -> int:
    if addr < 0x10000 or not mem.is_readable(addr, 8):
        return 0
    try:
        return mem.read_ptr(addr)
    except Exception:  # noqa: BLE001
        return 0


def _safe_read_u32(mem: Memory, addr: int) -> int:
    if addr < 0x10000 or not mem.is_readable(addr, 4):
        return 0
    try:
        return mem.read_u32(addr)
    except Exception:  # noqa: BLE001
        return 0


def _safe_read_u64(mem: Memory, addr: int) -> int:
    if addr < 0x10000 or not mem.is_readable(addr, 8):
        return 0
    try:
        return mem.read_u64(addr)
    except Exception:  # noqa: BLE001
        return 0


def _safe_read_i32(mem: Memory, addr: int) -> int:
    if addr < 0x10000 or not mem.is_readable(addr, 4):
        return 0
    try:
        return mem.read_i32(addr)
    except Exception:  # noqa: BLE001
        return 0


def read_entity_system(mem: Memory, off: Offsets, *, refresh: bool = False) -> int:
    """Con trỏ CGameEntitySystem — 0 nếu offset/base không đọc được."""
    global _entity_system_cache
    if not refresh and _entity_system_cache[0]:
        return _entity_system_cache[0]
    ptr, _method, slot_rva = resolve_entity_system_ptr(
        mem, mem.client_base, off.dwEntityList,
    )
    _entity_system_cache = (ptr, _method)
    # Pattern tìm được global khác dumper → nhớ RVA, lần sau deref thẳng
    # (tránh quét lại cả client.dll mỗi invalidate sau patch).
    if slot_rva and slot_rva != off.dwEntityList:
        off.dwEntityList = slot_rva
    return ptr


def entity_system_resolve_method(mem: Memory, off: Offsets) -> str:
    """Phương thức đã dùng để resolve entity system (cho diag)."""
    read_entity_system(mem, off)
    return _entity_system_cache[1] or "none"


def _team_at(mem: Memory, addr: int) -> int:
    if not mem.is_readable(addr, 4):
        return 0
    team = _safe_read_i32(mem, addr)
    if team in _MATCH_TEAMS:
        return int(team)
    team_u8 = mem.read_bytes(addr, 1)[0] if mem.is_readable(addr, 1) else 0
    if team_u8 in _MATCH_TEAMS:
        return int(team_u8)
    return 0


def read_team_num(mem: Memory, off: Offsets, pawn: int) -> int:
    """Đọc team — fallback offset khi schema lệch sau update.

    Schema đúng thì dừng ngay. Không lấy byte 2/3 ở offset lệch khi field
    chính đã là T/CT — log 173043: fallback -4 làm tool tưởng đổi phe mỗi spawn.
    """
    if not pawn:
        return 0
    now = time.time()
    cached = _TEAM_CACHE.get(pawn)
    if cached and (now - cached[0]) < _TEAM_CACHE_TTL:
        return cached[1]
    schema_addr = pawn + off.m_iTeamNum
    team_out = _team_at(mem, schema_addr)
    if not team_out:
        for delta in (-_TEAM_FALLBACK_DELTA, 4, -4):
            team_out = _team_at(mem, schema_addr + delta)
            if team_out:
                break
    if not team_out:
        team_out = _safe_read_i32(mem, schema_addr)
    if team_out in _MATCH_TEAMS:
        _TEAM_CACHE[pawn] = (now, team_out)
    return team_out


def _u8(mem: Memory, addr: int) -> int:
    if addr < 0x10000 or not mem.is_readable(addr, 1):
        return -1
    try:
        return mem.read_bytes(addr, 1)[0]
    except Exception:  # noqa: BLE001
        return -1


def local_controller(mem: Memory, off: Offsets) -> int:
    """Controller local — một lần deref, không scan entity list."""
    try:
        ctrl = int(mem.read_ptr(mem.client_base + off.dwLocalPlayerController) or 0)
    except Exception:  # noqa: BLE001
        return 0
    return ctrl if ctrl >= 0x10000 else 0


def read_pending_team(mem: Memory, off: Offsets, ctrl: int = 0) -> int:
    """Phe đang chuyển (m_iPendingTeamNum). 0 nếu chưa chuyển hoặc không đọc được.

    Pawn m_iTeamNum đứng yên suốt cutscene đổi phe. Pending trên controller
    đổi ngay — đó là CT/T thật lúc intro.
    """
    off_p = int(getattr(off, "m_iPendingTeamNum", 0) or 0)
    if not off_p:
        return 0
    if not ctrl:
        ctrl = local_controller(mem, off)
    if not ctrl:
        return 0
    team = _u8(mem, ctrl + off_p)
    return team if team in _MATCH_TEAMS else 0


def read_side(
    mem: Memory, off: Offsets, pawn: int, *, background: bool | None = None,
) -> int:
    """2 = T, 3 = CT, 0 = không ở phe trận (sảnh / chưa spawn).

    Map nền (menu) không phải phe. Pending thắng pawn khi hai bên khác nhau.
    """
    if background is True:
        return 0
    pawn_team = 0
    if pawn:
        try:
            pawn_team = int(read_team_num(mem, off, pawn) or 0)
        except Exception:  # noqa: BLE001
            pawn_team = 0
    pending = read_pending_team(mem, off)
    if pending in _MATCH_TEAMS and pending != pawn_team:
        return pending
    if pawn_team in _MATCH_TEAMS:
        return pawn_team
    return pending if pending in _MATCH_TEAMS else pawn_team


def pawn_life_dead(mem: Memory, off: Offsets, pawn: int, ctrl: int = 0) -> bool | None:
    """True = chết hoặc đang chết. False = controller xác nhận còn sống.

    None = không đọc được cờ — caller giữ logic HP cũ.
    m_bPawnIsAlive sống sót khi con trỏ pawn biến mất một tick (không phải chết).
    m_lifeState >= 1 là chết dù HP chưa kịp về 0.
    """
    if not ctrl:
        ctrl = local_controller(mem, off)
    alive_off = int(getattr(off, "m_bPawnIsAlive", 0) or 0)
    life_off = int(getattr(off, "m_lifeState", 0) or 0)
    if ctrl and alive_off:
        flag = _u8(mem, ctrl + alive_off)
        if flag == 0:
            return True
        if flag == 1:
            if pawn and life_off:
                state = _u8(mem, pawn + life_off)
                if state >= 2:
                    return True
            return False
    if pawn and life_off:
        state = _u8(mem, pawn + life_off)
        if state < 0:
            return None
        return state != 0
    return None


def invalidate_team_cache(pawn: int = 0) -> None:
    if pawn:
        _TEAM_CACHE.pop(pawn, None)
    else:
        _TEAM_CACHE.clear()


def invalidate_entity_system_cache() -> None:
    global _entity_system_cache
    _entity_system_cache = (0, "")


def invalidate_local_player_cache() -> None:
    """Rời trận: bỏ sticky pawn/controller cũ — đừng sơn pawn trận trước."""
    global _last_good_pawn, _last_good_pawn_at
    global _local_ctrl_cache, _local_ctrl_scan_at, _local_ctrl_fail_until
    _last_good_pawn = 0
    _last_good_pawn_at = 0.0
    _local_ctrl_cache = (0.0, 0)
    _local_ctrl_scan_at = 0.0
    _local_ctrl_fail_until = 0.0


def is_valid_pawn(
    mem: Memory,
    off: Offsets,
    pawn: int,
    *,
    strict_team: bool = True,
    require_alive: bool = False,
) -> bool:
    """Kiểm tra pawn có đọc được và giống player thật (tránh IPC/pointer giả)."""
    if pawn < 0x10000:
        return False
    if not mem.is_readable(pawn + off.m_iHealth, 8):
        return False
    if not mem.is_readable(pawn + off.m_pWeaponServices, 8):
        return False
    health = _safe_read_i32(mem, pawn + off.m_iHealth)
    if health < 0 or health > 200:
        return False
    if require_alive and health <= 0:
        return False
    if strict_team:
        team = read_team_num(mem, off, pawn)
        if team not in _MATCH_TEAMS:
            return False
    return True


def is_alive_pawn(mem: Memory, off: Offsets, pawn: int) -> bool:
    return is_valid_pawn(mem, off, pawn, strict_team=False, require_alive=True)


def resolve_handle(mem: Memory, off: Offsets, handle: int) -> int:
    """Chuyển một CHandle (uint32) thành địa chỉ entity trong bộ nhớ.

    Cấu trúc entity list của Source 2 là bảng hai cấp: index nằm ở 15 bit thấp
    của handle; mỗi 'chunk' chứa 512 entry.
    """
    if handle in (0, 0xFFFFFFFF):
        return 0
    index = handle & 0x7FFF
    if index <= 0:
        return 0

    entity_list = read_entity_system(mem, off)
    if not entity_list:
        return 0

    chunk_addr = entity_list + 0x8 * (index >> 9) + 0x10
    chunk = _safe_read_ptr(mem, chunk_addr)
    if not chunk:
        return 0

    ent_addr = chunk + _ENTITY_STRIDE * (index & 0x1FF)
    return _safe_read_ptr(mem, ent_addr)


def find_pawn_for_controller(
    mem: Memory,
    off: Offsets,
    controller: int,
    *,
    max_index: int = _MAX_PAWN_INDEX,
) -> int:
    """Quét entity list — pawn sống có m_hController trỏ về controller cục bộ.

    Pawn người chơi luôn ở index thấp; quét 4096 = hitch vài trăm ms (P3/P6).
    """
    if not controller or not read_entity_system(mem, off):
        return 0
    best = 0
    best_hp = 0
    for idx in range(1, max_index):
        ent = get_entity_by_index(mem, off, idx)
        if not ent or not is_valid_pawn(mem, off, ent, strict_team=False):
            continue
        health = _safe_read_i32(mem, ent + off.m_iHealth)
        if health <= 0:
            continue
        ctrl_handle = _safe_read_u32(mem, ent + off.m_hController)
        ctrl = resolve_handle(mem, off, ctrl_handle)
        if ctrl != controller:
            continue
        if health > best_hp:
            best_hp = health
            best = ent
    return best


def _controller_is_local(mem: Memory, off: Offsets, ctrl: int) -> bool:
    """CCSPlayerController.m_bIsLocalPlayerController — không phải slot dumper / idx=1."""
    if not ctrl or ctrl < 0x10000:
        return False
    flag_off = int(getattr(off, "m_bIsLocalPlayerController", 0) or 0)
    if not flag_off:
        flag_off = off.m_steamID + 8
    if not mem.is_readable(ctrl + flag_off, 1):
        return False
    try:
        return mem.read_bytes(ctrl + flag_off, 1)[0] == 1
    except Exception:  # noqa: BLE001
        return False


def _find_controller_by_local_flag(mem: Memory, off: Offsets) -> int:
    """Quét player 1..64, lấy đúng controller có flag local (DM idx=1 thường là người khác)."""
    if not read_entity_system(mem, off):
        return 0
    for idx in range(1, 65):
        ent = get_entity_by_index(mem, off, idx)
        if _controller_is_local(mem, off, ent):
            return ent
    return 0


def _is_usable_controller(mem: Memory, off: Offsets, ctrl: int) -> bool:
    """True nếu giống CCSPlayerController local (có SteamID hoặc pawn handle thật)."""
    if not ctrl or ctrl < 0x10000:
        return False
    if not mem.is_readable(ctrl + off.m_steamID, 8):
        return False
    if not mem.is_readable(ctrl + off.m_hPlayerPawn, 4):
        return False
    sid = _safe_read_u64(mem, ctrl + off.m_steamID)
    if sid >= 70000000000000000:  # SteamID64
        return True
    h = _safe_read_u32(mem, ctrl + off.m_hPlayerPawn) or _safe_read_u32(
        mem, ctrl + off.m_hPawn,
    )
    if not h:
        return False
    pawn = resolve_handle(mem, off, h)
    if pawn < 0x10000 or not mem.is_readable(pawn + off.m_iHealth, 4):
        return False
    hp = _safe_read_i32(mem, pawn + off.m_iHealth)
    return 0 <= hp <= 200


def get_local_controller(mem: Memory, off: Offsets) -> int:
    global _local_ctrl_cache, _local_ctrl_scan_at, _local_ctrl_fail_until
    now = time.time()
    cached_at, cached_ctrl = _local_ctrl_cache
    # Flag còn 1 thì giữ pointer — đừng quét 1..64 mỗi tick (FPS).
    if cached_ctrl and _controller_is_local(mem, off, cached_ctrl):
        if now - cached_at > 0.5:
            _local_ctrl_cache = (now, cached_ctrl)
        return cached_ctrl

    def _accept(ctrl: int) -> int:
        global _local_ctrl_cache, _local_ctrl_fail_until
        if not _controller_is_local(mem, off, ctrl):
            return 0
        _local_ctrl_cache = (now, ctrl)
        _local_ctrl_fail_until = 0.0
        return ctrl

    found = _accept(_safe_read_ptr(mem, mem.client_base + off.dwLocalPlayerController))
    if found:
        return found
    # Fail / đang load → skip. Không pattern-scan client.dll, không fallback 1..64.
    if now < _local_ctrl_fail_until:
        return 0
    if now - _local_ctrl_scan_at >= 0.40:
        _local_ctrl_scan_at = now
        found = _accept(_find_controller_by_local_flag(mem, off))
        if found:
            return found
        _local_ctrl_fail_until = now + 1.5
    return 0


def _looks_like_controller(mem: Memory, off: Offsets, ent: int) -> bool:
    if not ent or ent < 0x10000:
        return False
    if not mem.is_readable(ent + off.m_steamID, 8):
        return False
    if not mem.is_readable(ent + off.m_hPlayerPawn, 4):
        return False
    sid = _safe_read_u64(mem, ent + off.m_steamID)
    # SteamID64 account thường 7656…; bot/local có thể 0.
    if sid and sid < 70000000000000000:
        return False
    return True


def _find_local_controller_fallback(mem: Memory, off: Offsets) -> int:
    """Khi dwLocalPlayerController=0: quét player 1..64. Không invalidate
    entity-system mỗi lần (hitch). Không quét tới 512.
    """
    if not read_entity_system(mem, off):
        return 0
    best = 0
    best_score = -1
    for idx in range(1, 65):
        ent = get_entity_by_index(mem, off, idx)
        if not _looks_like_controller(mem, off, ent):
            continue
        h = _safe_read_u32(mem, ent + off.m_hPlayerPawn)
        if not h:
            h = _safe_read_u32(mem, ent + off.m_hPawn)
        pawn = resolve_handle(mem, off, h) if h else 0
        score = 1
        if pawn >= 0x10000 and mem.is_readable(pawn + off.m_iHealth, 4):
            hp = _safe_read_i32(mem, pawn + off.m_iHealth)
            if 0 < hp <= 200:
                score = 1000 + hp
                team = _safe_read_i32(mem, pawn + off.m_iTeamNum) & 0xFF
                if team in (2, 3):
                    score += 100
            elif hp == 0:
                # Spectator / chết — vẫn có thể là local.
                score = 100
        if _controller_is_local(mem, off, ent):
            return ent
        if score > best_score:
            best_score = score
            best = ent
    return best if best_score > 0 else 0


def get_local_steam_id64(mem: Memory, off: Offsets) -> int:
    """SteamID64 từ controller cục bộ (dùng cho ownership check Nerv)."""
    controller = get_local_controller(mem, off)
    if not controller:
        return 0
    try:
        return mem.read_u64(controller + off.m_steamID)
    except Exception:  # noqa: BLE001
        return 0


def weapon_owned_by_local(
    mem: Memory,
    off: Offsets,
    weapon: int,
    steam_id64: int,
    *,
    from_inventory: bool = False,
) -> bool:
    """True nếu súng thuộc local player (spawn / nhặt lại của mình)."""
    if from_inventory:
        return True
    if not weapon or not steam_id64:
        return True
    if not mem.is_readable(weapon + off.m_OriginalOwnerXuidLow, 12):
        return True
    try:
        local_lo = steam_id64 & 0xFFFFFFFF
        local_hi = (steam_id64 >> 32) & 0xFFFFFFFF
        orig_lo = mem.read_u32(weapon + off.m_OriginalOwnerXuidLow)
        orig_hi = mem.read_u32(weapon + off.m_OriginalOwnerXuidHigh)
        if orig_lo == 0 and orig_hi == 0:
            return True
        if orig_lo == local_lo and orig_hi == local_hi:
            return True
        acc = mem.read_u32(weapon + off.account_id)
        return acc == local_lo
    except Exception:  # noqa: BLE001
        return True


def _is_weapon_entity(mem: Memory, off: Offsets, ent: int, pawn: int = 0) -> bool:
    """Entity vũ khí thật — def hợp lệ, không phải pawn."""
    if not ent or ent < 0x10000 or (pawn and ent == pawn):
        return False
    if not mem.is_readable(ent + off.item_definition_index, 4):
        return False
    if not mem.is_readable(ent + off.m_hOwnerEntity, 4):
        return False
    # Loại entity rác: fallback paint quá lớn/âm bất thường.
    if mem.is_readable(ent + off.m_nFallbackPaintKit, 4):
        p = _safe_read_i32(mem, ent + off.m_nFallbackPaintKit)
        if p < -1 or p > 200000:
            return False
    d = read_weapon_def(mem, off, ent, max_def=526)
    return is_valid_weapon_def(d)


def _is_weapon_entity_loose(mem: Memory, off: Offsets, ent: int, pawn: int = 0) -> bool:
    """Lọc nhẹ CHỈ cho DAO (knife) — tránh miss dao đang cầm khi owner/HUD chưa sẵn.

    Không dùng loose cho súng vì dễ nhận nhầm pointer rác → active_def=1/0 loop apply.
    """
    if not ent or ent < 0x10000 or (pawn and ent == pawn):
        return False
    if not mem.is_readable(ent + off.item_definition_index, 2):
        return False
    d = read_weapon_def(mem, off, ent, max_def=526)
    return 500 <= d <= 526


def _looks_like_weapon(mem: Memory, off: Offsets, ent: int) -> bool:
    return _is_weapon_entity(mem, off, ent)


def _owner_ok_or_unset(mem: Memory, off: Offsets, ent: int, pawn: int) -> bool:
    """Owner đúng pawn, hoặc chưa gán owner (entity vừa spawn)."""
    owner_h = _safe_read_u32(mem, ent + off.m_hOwnerEntity)
    if not owner_h or owner_h == 0xFFFFFFFF:
        return True
    pawn_idx = _get_pawn_index(mem, off, pawn)
    return _owned_by_pawn(mem, off, ent, pawn, pawn_idx)


def _owned_by_pawn(
    mem: Memory,
    off: Offsets,
    ent: int,
    pawn: int,
    pawn_idx: int,
) -> bool:
    owner_h = _safe_read_u32(mem, ent + off.m_hOwnerEntity)
    if pawn_idx >= 0 and (owner_h & 0x7FFF) == pawn_idx:
        return True
    if resolve_handle(mem, off, owner_h) == pawn:
        return True
    return False


def _weapon_handles_from_services(mem: Memory, off: Offsets, weapon_services: int) -> list[int]:
    """Đọc handle vũ khí từ C_NetworkUtlVectorBase m_hMyWeapons."""
    if not weapon_services:
        return []
    vec = weapon_services + off.m_hMyWeapons
    if not mem.is_readable(vec, 16):
        return []

    handles: list[int] = []
    for count_off, data_off, wide in ((0, 8, False), (0, 8, True)):
        if wide:
            try:
                count = mem.read_u64(vec + count_off)
            except Exception:  # noqa: BLE001
                continue
        else:
            count = _safe_read_u32(mem, vec + count_off)
        data = _safe_read_ptr(mem, vec + data_off)
        if count <= 0 or count > 64 or not data:
            continue
        if not mem.is_readable(data, int(count) * 4):
            continue
        batch: list[int] = []
        for i in range(int(count)):
            h = _safe_read_u32(mem, data + i * 4)
            if h and h != 0xFFFFFFFF:
                batch.append(h)
        if batch:
            handles = batch
            break
    return handles


def find_entity_index(
    mem: Memory,
    off: Offsets,
    ent: int,
    *,
    max_index: int = _MAX_WEAPON_SCAN_INDEX,
) -> int:
    """Index entity trong CGameEntitySystem (-1 nếu không thấy).

    Mặc định 8192 = ~1s stall mỗi lần cache miss (audit P6) — cap lại và
    có budget thời gian để không đứng frame.
    """
    if not ent or not read_entity_system(mem, off):
        return -1
    deadline = time.time() + _SCAN_BUDGET_SEC
    for idx in range(1, max_index):
        if get_entity_by_index(mem, off, idx) == ent:
            return idx
        if (idx & 0x3F) == 0 and time.time() > deadline:
            break
    return -1


def _get_pawn_index(mem: Memory, off: Offsets, pawn: int) -> int:
    if not pawn:
        return -1
    now = time.time()
    cached = _pawn_index_cache.get(pawn)
    if cached and (now - cached[0]) < _PAWN_INDEX_CACHE_SEC:
        return cached[1]
    # Pawn người chơi luôn ở index thấp (1..64). Quét 8192 = ~1s stall mỗi lần
    # cache hết hạn (audit P6).
    idx = find_entity_index(mem, off, pawn, max_index=_MAX_PAWN_INDEX)
    _pawn_index_cache[pawn] = (now, idx)
    return idx


def scan_weapons_owned_by_pawn(
    mem: Memory,
    off: Offsets,
    pawn: int,
    *,
    max_index: int = _MAX_WEAPON_SCAN_INDEX,
) -> list[int]:
    """Fallback: quét entity list, lấy weapon có m_hOwnerEntity = pawn."""
    if not pawn or not read_entity_system(mem, off):
        return []
    pawn_idx = _get_pawn_index(mem, off, pawn)
    weapons: list[int] = []
    seen: set[int] = set()
    deadline = time.time() + _SCAN_BUDGET_SEC
    for idx in range(64, max_index):
        if (idx & 0x3F) == 0 and time.time() > deadline:
            break
        ent = get_entity_by_index(mem, off, idx)
        if not ent or ent in seen:
            continue
        if not _owned_by_pawn(mem, off, ent, pawn, pawn_idx):
            continue
        if not _is_weapon_entity(mem, off, ent, pawn):
            continue
        seen.add(ent)
        weapons.append(ent)
    return weapons


def _scan_weapon_service_handles(mem: Memory, off: Offsets, ws: int, pawn: int = 0) -> list[int]:
    """Quét handle/pointer trong weapon services — chỉ entity def hợp lệ."""
    if not ws or not mem.is_readable(ws, 320):
        return []
    weapons: list[int] = []
    seen: set[int] = set()

    pawn_idx = _get_pawn_index(mem, off, pawn) if pawn else -1

    def add(ent: int) -> None:
        if ent < 0x10000 or ent in seen or not _is_weapon_entity(mem, off, ent, pawn):
            return
        if pawn and not _owned_by_pawn(mem, off, ent, pawn, pawn_idx):
            return
        if ent >= 0x10000:
            seen.add(ent)
            weapons.append(ent)

    for o in range(0, 320, 4):
        if mem.is_readable(ws + o, 4):
            h = _safe_read_u32(mem, ws + o)
            if h and h != 0xFFFFFFFF:
                add(resolve_handle(mem, off, h))
    for o in range(0, 320, 8):
        if mem.is_readable(ws + o, 8):
            add(_safe_read_ptr(mem, ws + o))
    return weapons


def _collect_pawn_candidates(mem: Memory, off: Offsets, *, use_ipc: bool) -> list[int]:
    seen: set[int] = set()
    out: list[int] = []

    def add(p: int) -> None:
        if p >= 0x10000 and p not in seen:
            seen.add(p)
            out.append(p)

    pawn_direct = _safe_read_ptr(mem, mem.client_base + off.dwLocalPlayerPawn)
    add(pawn_direct)

    controller = get_local_controller(mem, off)
    if controller:
        for handle_off in (off.m_hPlayerPawn, off.m_hPawn):
            pawn_handle = _safe_read_u32(mem, controller + handle_off)
            add(resolve_handle(mem, off, pawn_handle))
        add(find_pawn_for_controller(mem, off, controller))

    if use_ipc and controller:
        try:
            from ipc import get_ipc
            ipc = get_ipc()
            if ipc.shm.version >= 3:
                add(int(ipc.shm.local_pawn))
        except Exception:  # noqa: BLE001
            pass
    return out


def _pawn_from_controller_handle(mem: Memory, off: Offsets, controller: int) -> int:
    if not controller:
        return 0
    pawn_h = _safe_read_u32(mem, controller + off.m_hPlayerPawn)
    if not pawn_h or pawn_h == 0xFFFFFFFF:
        return 0
    return resolve_handle(mem, off, pawn_h)


def _is_match_pawn(mem: Memory, off: Offsets, pawn: int) -> bool:
    """Pawn T/CT còn sống — không phải preview sảnh (team=0, túi rỗng)."""
    if not is_valid_pawn(mem, off, pawn, strict_team=False, require_alive=True):
        return False
    return read_team_num(mem, off, pawn) in _MATCH_TEAMS


def get_local_pawn(mem: Memory, off: Offsets, *, use_ipc: bool = True, light: bool = False) -> int:
    """Địa chỉ pawn người chơi cục bộ, hoặc 0 nếu chưa vào trận.

    light=True (KG idle): IPC/direct only — không score weapon-count / scan.
    """
    global _last_good_pawn, _last_good_pawn_at
    now = time.time()
    controller = get_local_controller(mem, off)
    from_ctrl = _pawn_from_controller_handle(mem, off, controller)

    def _stick(p: int) -> int:
        global _last_good_pawn, _last_good_pawn_at
        _last_good_pawn = p
        _last_good_pawn_at = now
        return p

    # Pawn đang vẽ = dwLocalPlayerController.m_hPlayerPawn. GetLocalPawn/IPC
    # có thể là pawn khác (cùng team, túi đã sơn) trong khi FP vẫn vanilla
    # (log 174649: IPC paint=456, handle paint=0).
    if _is_match_pawn(mem, off, from_ctrl):
        return _stick(from_ctrl)

    def _wep_n(p: int) -> int:
        ws = _safe_read_ptr(mem, p + off.m_pWeaponServices)
        n = len(_weapon_handles_from_services(mem, off, ws)) if ws else 0
        if not n and ws:
            act_h = _safe_read_u32(mem, ws + off.m_hActiveWeapon)
            if act_h and resolve_handle(mem, off, act_h):
                n = 1
        return n

    best_p = 0
    best_n = -1
    seen: set[int] = set()

    def consider(p: int) -> None:
        nonlocal best_p, best_n
        if not p or p in seen:
            return
        seen.add(p)
        if not _is_match_pawn(mem, off, p):
            return
        n = _wep_n(p)
        if n > best_n:
            best_n = n
            best_p = p

    # Handle không phải T/CT (sảnh): IPC / dwLocalPlayerPawn nếu là pawn trận.
    # Không controller local → IPC có thể còn pawn trận cũ; skip.
    if use_ipc and controller:
        try:
            consider(get_local_pawn_ipc(mem, off))
        except Exception:  # noqa: BLE001
            pass
    consider(_safe_read_ptr(mem, mem.client_base + off.dwLocalPlayerPawn))
    if not light:
        for cand in _collect_pawn_candidates(mem, off, use_ipc=use_ipc):
            consider(cand)
    if best_p:
        return _stick(best_p)
    if light:
        if from_ctrl and is_valid_pawn(
            mem, off, from_ctrl, strict_team=False, require_alive=True,
        ):
            return _stick(from_ctrl)
        if (
            _last_good_pawn
            and (now - _last_good_pawn_at) < _PAWN_STICKY_SEC
            and is_valid_pawn(mem, off, _last_good_pawn, strict_team=False, require_alive=True)
        ):
            return _last_good_pawn
        return 0
    best = 0
    best_score = -1
    for cand in _collect_pawn_candidates(mem, off, use_ipc=use_ipc):
        if not is_valid_pawn(mem, off, cand, strict_team=False):
            continue
        health = _safe_read_i32(mem, cand + off.m_iHealth)
        if health <= 0:
            continue
        ws = _safe_read_ptr(mem, cand + off.m_pWeaponServices)
        n_weapons = len(_weapon_handles_from_services(mem, off, ws)) if ws else 0
        if not n_weapons and ws:
            act_h = _safe_read_u32(mem, ws + off.m_hActiveWeapon)
            if act_h and resolve_handle(mem, off, act_h):
                n_weapons = 1
        team = read_team_num(mem, off, cand)
        score = n_weapons * 1000 + health
        if team in _MATCH_TEAMS:
            score += 100000
        if score > best_score:
            best_score = score
            best = cand
    if best:
        _last_good_pawn = best
        _last_good_pawn_at = now
        return best

    for cand in _collect_pawn_candidates(mem, off, use_ipc=use_ipc):
        if is_valid_pawn(mem, off, cand, strict_team=False, require_alive=True):
            _last_good_pawn = cand
            _last_good_pawn_at = now
            return cand
    # Tránh flicker pawn=0 vài frame gây reset logic Nerv liên tục.
    if (
        _last_good_pawn
        and (now - _last_good_pawn_at) < _PAWN_STICKY_SEC
        and is_valid_pawn(mem, off, _last_good_pawn, strict_team=False, require_alive=True)
    ):
        return _last_good_pawn
    return 0


def get_local_pawn_ipc(mem: Memory, off: Offsets) -> int:
    """Pawn do skinhook.dll cập nhật mỗi frame (0 nếu DLL chưa inject / chưa có)."""
    try:
        from ipc import get_ipc
        ipc = get_ipc()
        if ipc.shm.version < 3:
            return 0
        pawn = int(ipc.shm.local_pawn)
        if pawn >= 0x10000 and is_valid_pawn(mem, off, pawn, strict_team=False, require_alive=True):
            return pawn
    except Exception:  # noqa: BLE001
        pass
    return 0


def get_local_controller_ipc(mem: Memory, off: Offsets) -> int:
    try:
        from ipc import get_ipc
        ipc = get_ipc()
        if ipc.shm.version < 3:
            return 0
        ctrl = int(ipc.shm.local_controller)
        if ctrl >= 0x10000 and mem.is_readable(ctrl + off.m_steamID, 8):
            return ctrl
    except Exception:  # noqa: BLE001
        pass
    return 0


def _collect_weapons_from_array(mem: Memory, off: Offsets, arr: int, size: int) -> list[int]:
    if not arr or size <= 0 or size > 64:
        return []
    need = min(size * 8, 64 * 8)
    if not mem.is_readable(arr, need):
        return []
    weapons: list[int] = []
    seen: set[int] = set()

    def add(ent: int) -> None:
        if ent >= 0x10000 and ent not in seen and _is_weapon_entity(mem, off, ent):
            seen.add(ent)
            weapons.append(ent)

    for i in range(size):
        if mem.is_readable(arr + i * 8, 8):
            add(_safe_read_ptr(mem, arr + i * 8))
        if mem.is_readable(arr + i * 4, 4):
            add(resolve_handle(mem, off, _safe_read_u32(mem, arr + i * 4)))
    return weapons


def _try_weapon_vectors_from_services(mem: Memory, off: Offsets, ws: int) -> list[int]:
    """Quét weapon services tìm CUtlVector hợp lệ (offset schema có thể lệch)."""
    if not ws or not mem.is_readable(ws, 200):
        return []
    for vec_off in range(0, 200, 4):
        size = _safe_read_u32(mem, ws + vec_off)
        arr = _safe_read_ptr(mem, ws + vec_off + 8)
        weapons = _collect_weapons_from_array(mem, off, arr, size)
        if weapons:
            return weapons
    return []


def _weapons_from_services_external(mem: Memory, off: Offsets, pawn: int, ws: int) -> list[int]:
    """Đọc weapon list external — ưu tiên pointer (8B) rồi handle (4B)."""
    if not ws:
        return []
    vec = ws + off.m_hMyWeapons
    if not mem.is_readable(vec, 16):
        return []

    size = _safe_read_u32(mem, vec)
    if size <= 0 or size > 64:
        try:
            size64 = mem.read_u64(vec)
            if 0 < size64 <= 64:
                size = int(size64)
        except Exception:  # noqa: BLE001
            size = 0
    arr = _safe_read_ptr(mem, vec + 8)
    weapons = _collect_weapons_from_array(mem, off, arr, size)
    if weapons:
        return weapons
    return _try_weapon_vectors_from_services(mem, off, ws)


def get_my_weapons_ipc(mem: Memory, off: Offsets) -> list[int]:
    try:
        from ipc import get_ipc
        ipc = get_ipc()
        if ipc.shm.version < 4 or int(ipc.shm.dll_ready) < 1:
            return []
        pawn = int(ipc.shm.local_pawn)
        weapons = ipc.cached_weapons()
        if not weapons:
            return []
        return _filter_weapon_list(mem, off, weapons, pawn)
    except Exception:  # noqa: BLE001
        return []


def _filter_weapon_list_light(mem: Memory, off: Offsets, weapons: list[int], pawn: int) -> list[int]:
    """IPC path: lọc entity + owner — tránh AWP thế giới/người khác vào túi."""
    out: list[int] = []
    seen: set[int] = set()
    pawn_idx = _get_pawn_index(mem, off, pawn) if pawn else -1
    for w in weapons:
        if w in seen or (pawn and w == pawn):
            continue
        if not _is_weapon_entity(mem, off, w, pawn):
            continue
        if pawn and not _owned_by_pawn(mem, off, w, pawn, pawn_idx):
            continue
        seen.add(w)
        out.append(w)
    return out


def _active_weapon_from_services(mem: Memory, off: Offsets, pawn: int) -> int:
    """Đọc m_hActiveWeapon (CHandle) từ weapon services — KHÔNG đọc như pointer.

    Đọc 8-byte pointer vào offset CHandle dễ ra entity rác (log: không cầm AWP
    nhưng tool báo AWP sau đổi phe).
    """
    if not pawn or not is_valid_pawn(mem, off, pawn, strict_team=False):
        return 0
    weapon_services = _safe_read_ptr(mem, pawn + off.m_pWeaponServices)
    if not weapon_services:
        return 0
    handle = _safe_read_u32(mem, weapon_services + off.m_hActiveWeapon)
    if not handle or handle == 0xFFFFFFFF:
        return 0
    active = resolve_handle(mem, off, handle)
    if not active or active == pawn:
        return 0
    if not (
        _is_weapon_entity(mem, off, active, pawn)
        or _is_weapon_entity_loose(mem, off, active, pawn)
    ):
        return 0
    # Phải thuộc inventory pawn — tránh world/other-player entity.
    pawn_idx = _get_pawn_index(mem, off, pawn)
    if pawn and not _owned_by_pawn(mem, off, active, pawn, pawn_idx):
        return 0
    return active


def clear_weapon_caches(pawn: int = 0) -> None:
    """Xóa cache súng/active — bắt buộc khi đổi phe / death (tránh AWP stale)."""
    if pawn:
        _weapon_cache_by_pawn.pop(pawn, None)
        _active_cache_by_pawn.pop(pawn, None)
        _TEAM_CACHE.pop(pawn, None)
    else:
        _weapon_cache_by_pawn.clear()
        _active_cache_by_pawn.clear()
        _TEAM_CACHE.clear()


def _weapons_from_pawn_services(mem: Memory, off: Offsets, pawn: int) -> list[int]:
    """Đọc inventory từ m_pWeaponServices — temple vector trước, brute 320 chỉ fallback."""
    if not pawn or not is_valid_pawn(mem, off, pawn, strict_team=False):
        return []
    weapon_services = _safe_read_ptr(mem, pawn + off.m_pWeaponServices)
    if not weapon_services:
        return []
    # Temple m_hMyWeapons vector — không VirtualQuery×80 mỗi slot.
    weapons: list[int] = []
    for handle in _weapon_handles_from_services(mem, off, weapon_services):
        addr = resolve_handle(mem, off, handle)
        if addr and _is_weapon_entity(mem, off, addr, pawn):
            weapons.append(addr)
    if not weapons:
        weapons = _weapons_from_services_external(mem, off, pawn, weapon_services)
    if not weapons:
        # Last resort — brute scan (hiếm; IPC miss + temple empty).
        weapons = _scan_weapon_service_handles(mem, off, weapon_services, pawn)
    return _filter_weapon_list(mem, off, weapons, pawn)


def _merge_weapon_lists(*lists: list[int]) -> list[int]:
    out: list[int] = []
    seen: set[int] = set()
    for weapons in lists:
        for w in weapons:
            if w and w not in seen:
                seen.add(w)
                out.append(w)
    return out


def get_active_weapon_ipc(mem: Memory, off: Offsets) -> int:
    try:
        from ipc import get_ipc
        ipc = get_ipc()
        if ipc.shm.version < 4 or int(ipc.shm.dll_ready) < 1:
            return 0
        pawn = int(ipc.shm.local_pawn)
        active = ipc.cached_active_weapon()
        if not active or not pawn:
            return 0
        # Inventory rỗng / đang flux đổi phe → không tin IPC (AWP phantom).
        # get_my_weapons có cache (IPC list + cooldown) — _weapons_from_pawn_services
        # walk lại toàn bộ bag mỗi lần gọi.
        svc_weapons = get_my_weapons(mem, off, pawn)
        if not svc_weapons or active not in svc_weapons:
            return 0
        pawn_idx = _get_pawn_index(mem, off, pawn)
        if not _owned_by_pawn(mem, off, active, pawn, pawn_idx):
            return 0
        # Strict cho súng; loose chỉ cho dao.
        if _is_weapon_entity(mem, off, active, pawn):
            return active
        if _is_weapon_entity_loose(mem, off, active, pawn):
            return active
    except Exception:  # noqa: BLE001
        pass
    return 0


def get_my_weapons(mem: Memory, off: Offsets, pawn: int) -> list[int]:
    """Danh sách địa chỉ các entity vũ khí trong túi đồ của pawn cục bộ."""
    now = time.time()
    ipc_ready = False
    ipc_weapons: list[int] = []
    try:
        from ipc import get_ipc
        ipc = get_ipc()
        if ipc.shm.version >= 4 and int(ipc.shm.dll_ready) >= 1:
            ipc_ready = True
            # Ưu tiên pawn hiện tại đọc từ Python để tránh mismatch pawn IPC.
            ipc_weapons = _filter_weapon_list_light(mem, off, ipc.cached_weapons(), pawn)
            if not ipc_weapons:
                aw = ipc.cached_active_weapon()
                if aw and _is_weapon_entity(mem, off, aw, pawn):
                    ipc_weapons = [aw]
    except Exception:  # noqa: BLE001
        ipc_ready = False
        ipc_weapons = []
    if ipc_weapons:
        _weapon_cache_by_pawn[pawn] = (now, list(ipc_weapons))
        out = list(ipc_weapons)
    else:
        out = []

    # Luôn gộp active DAO từ IPC — dao hay bị lọc khỏi list nhưng vẫn đang cầm.
    # Loose = chưa check owner: chấp nhận khi owner đúng pawn HOẶC owner chưa set
    # (dao vừa spawn). Owner của người khác thì bỏ, không thì dao của địch/spec
    # lọt vào túi và bị apply.
    try:
        aw = ipc.cached_active_weapon()
        if aw and _is_weapon_entity_loose(mem, off, aw, pawn) and aw not in out:
            if not pawn or _owner_ok_or_unset(mem, off, aw, pawn):
                out.append(aw)
    except Exception:  # noqa: BLE001
        pass

    # IPC đã có túi: merge services tối đa 1Hz (trước = mỗi wake = FPS).
    do_svc = True
    if out:
        last_m = float(_weapon_svc_merge_at.get(pawn, 0.0) or 0.0)
        if (now - last_m) < _WEAPON_SVC_MERGE_GAP_SEC:
            do_svc = False
        else:
            _weapon_svc_merge_at[pawn] = now
    if do_svc:
        svc_weapons = _weapons_from_pawn_services(mem, off, pawn)
        out = _merge_weapon_lists(out, svc_weapons)

    if out:
        _weapon_cache_by_pawn[pawn] = (now, list(out))
        return out

    if not pawn or not is_valid_pawn(mem, off, pawn, strict_team=False):
        return []

    cached = _weapon_cache_by_pawn.get(pawn)
    if ipc_ready:
        # DLL cache có thể rơi về 0 trong vài frame; giữ cache cũ để tránh quét nặng.
        if cached and (now - cached[0]) < _IPC_EMPTY_GRACE_SEC:
            return list(cached[1])
        return []
    if cached and (now - cached[0]) < _WEAPON_SCAN_COOLDOWN_SEC:
        return list(cached[1])

    if not _ENABLE_EXTERNAL_WEAPON_SCAN:
        return list(cached[1]) if cached else []

    weapon_services = _safe_read_ptr(mem, pawn + off.m_pWeaponServices)
    weapons = _scan_weapon_service_handles(mem, off, weapon_services, pawn)
    if not weapons:
        weapons = _weapons_from_services_external(mem, off, pawn, weapon_services)
    if not weapons:
        for handle in _weapon_handles_from_services(mem, off, weapon_services):
            addr = resolve_handle(mem, off, handle)
            if addr and _is_weapon_entity(mem, off, addr, pawn):
                weapons.append(addr)
    if not weapons:
        weapons = scan_weapons_owned_by_pawn(mem, off, pawn)
    filtered = _filter_weapon_list(mem, off, weapons, pawn)
    _weapon_cache_by_pawn[pawn] = (now, list(filtered))
    return filtered


def _filter_weapon_list(mem: Memory, off: Offsets, weapons: list[int], pawn: int) -> list[int]:
    out: list[int] = []
    seen: set[int] = set()
    pawn_idx = _get_pawn_index(mem, off, pawn) if pawn else -1
    for w in weapons:
        if w in seen or (pawn and w == pawn):
            continue
        if _is_weapon_entity(mem, off, w, pawn):
            if pawn and not _owned_by_pawn(mem, off, w, pawn, pawn_idx):
                continue
            seen.add(w)
            out.append(w)
    return out


def get_entity_by_index(mem: Memory, off: Offsets, index: int) -> int:
    """Địa chỉ entity theo index trong entity list (0 nếu slot trống)."""
    if index < 0:
        return 0
    entity_list = read_entity_system(mem, off)
    if not entity_list:
        return 0
    chunk_addr = entity_list + 0x8 * (index >> 9) + 0x10
    chunk = _safe_read_ptr(mem, chunk_addr)
    if not chunk:
        return 0
    return _safe_read_ptr(mem, chunk + _ENTITY_STRIDE * (index & 0x1FF))


def find_viewmodel_entity(mem: Memory, off: Offsets, weapon: int) -> int:
    """Tìm viewmodel theo m_hOwnerEntity — CHỈ dùng khi attachment/arms fail.

    Hot path tuyệt đối không gọi: quét 64..2048 × VirtualQuery = stall vài giây.
    Có cache + cooldown; giới hạn index để diag vẫn chạy được.
    """
    global _vm_entity_scan_at
    if not weapon:
        return 0
    now = time.time()
    cached = _vm_entity_cache.get(weapon)
    if cached is not None:
        at, ent = cached
        if (now - at) < _VM_ENTITY_CACHE_SEC:
            return ent
    if (now - _vm_entity_scan_at) < _VM_ENTITY_SCAN_COOLDOWN_SEC:
        return cached[1] if cached else 0
    _vm_entity_scan_at = now
    found = 0
    # Viewmodel thường nằm index cao hơn pawn (0–63); không cần 4096.
    # Có ngân sách 20ms: quét cả dải khi entity list rỗng = hitch frame.
    deadline = now + _SCAN_BUDGET_SEC
    for index in range(64, _MAX_VM_SCAN_INDEX):
        if (index & 0x3F) == 0 and time.time() > deadline:
            break
        ent = get_entity_by_index(mem, off, index)
        if not ent or ent == weapon:
            continue
        try:
            owner = resolve_handle(mem, off, mem.read_u32(ent + off.m_hOwnerEntity))
            if owner != weapon:
                continue
            found = ent
            break
        except Exception:  # noqa: BLE001
            continue
    _vm_entity_cache[weapon] = (now, found)
    if len(_vm_entity_cache) > 64:
        oldest = sorted(_vm_entity_cache.items(), key=lambda kv: kv[1][0])
        for k, _ in oldest[:32]:
            _vm_entity_cache.pop(k, None)
    return found


def get_active_weapon(mem: Memory, off: Offsets, pawn: int) -> int:
    """Địa chỉ vũ khí đang cầm (active), hoặc 0."""
    now = time.time()

    def _cache_active(w: int) -> int:
        if pawn and w >= 0x10000:
            _active_cache_by_pawn[pawn] = (now, w)
        return w

    if not pawn or not is_valid_pawn(mem, off, pawn, strict_team=False):
        return 0

    # Services thắng tuyệt đối khi đọc được → KHÔNG gọi IPC path (nó walk cả bag
    # + validate từng entity mỗi tick, kết quả bị bỏ đi ngay — audit P4).
    svc_active = _active_weapon_from_services(mem, off, pawn)
    if svc_active:
        return _cache_active(svc_active)
    ipc_active = get_active_weapon_ipc(mem, off)
    if ipc_active:
        # Bắt buộc thuộc inventory — inventory rỗng = đang flux, không tin IPC.
        svc_weapons = _weapons_from_pawn_services(mem, off, pawn)
        if svc_weapons and ipc_active in svc_weapons:
            if _is_weapon_entity(mem, off, ipc_active, pawn) or _is_weapon_entity_loose(
                mem, off, ipc_active, pawn,
            ):
                return _cache_active(ipc_active)
    # KHÔNG fallback "1 súng = đang cầm" — inventory AWP + không resolve active
    # = log "cầm Awp" sai (user không cầm AWP).
    # KHÔNG dùng cache khi inventory rỗng (đổi phe) — giữ AWP stale.
    cached = _active_cache_by_pawn.get(pawn)
    if cached and (now - cached[0]) < _ACTIVE_CACHE_GRACE_SEC:
        w = cached[1]
        if _is_weapon_entity(mem, off, w, pawn) or _is_weapon_entity_loose(mem, off, w, pawn):
            svc_weapons = _weapons_from_pawn_services(mem, off, pawn)
            if svc_weapons and w in svc_weapons:
                return w
    return 0
