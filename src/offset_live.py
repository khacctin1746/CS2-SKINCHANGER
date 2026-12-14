"""Tự tìm offset global client.dll bằng pattern khi cs2-dumper lệch build."""

from __future__ import annotations

import app_log
from memory import Memory
from offsets import Offsets
from pattern_scan import scan_rip_target

# Patterns phổ biến (UC / externals) — RIP-relative → địa chỉ biến global.
_LOCAL_CONTROLLER_PATS = (
    "48 8B 05 ? ? ? ? 48 85 C0 74 ? 8B 88",
    "48 8B 05 ? ? ? ? 48 85 C0 74 4F",
    "48 8B 05 ? ? ? ? 48 85 C0 0F 84",
)
_LOCAL_PAWN_PATS = (
    # lea rax, [rip+disp]; ret — thường gần prediction; +0x138 → dwLocalPlayerPawn (build hay gặp)
    "48 8D 05 ? ? ? ? C3 CC CC CC CC CC CC CC CC 48 83 EC ? 8B 0D",
)
_GAME_RULES_PATS = (
    "48 8B 0D ? ? ? ? 48 85 C9 74 ? 48 8B 01 FF 50",
    "48 8B 0D ? ? ? ? FF 15",
)
_GLOBAL_VARS_PATS = (
    "48 89 0D ? ? ? ? 48 89 41",
)

# Latch "đã scan xong" phải gắn với PHIÊN game, không phải với process Python.
# Trước đây hai cờ trên là module-global: quét trúng một lần rồi thì dù CS2 khởi
# động lại (client.dll đổi base) hay skin_changer gọi offsets.load(force_refresh)
# tạo Offsets mới, hàm vẫn return False ngay ở dòng đầu và giữ RVA của build cũ
# → dwLocalPlayerPawn sai, tick() đọc team lỗi và bỏ nguyên vòng.
_LIVE_OK_ATTR = "_live_scan_ok_base"

# RVA "tốt gần nhất": khởi đầu là bản cs2-dumper, cập nhật mỗi lần scan thành công.
# Dùng làm mốc khôi phục khi một lần scan sau đó thất bại — không được quay về
# bản dumper cũ và vứt bỏ RVA live đã đúng.
# Lưu TRÊN object Offsets: skin_changer gọi offsets.load(force_refresh=True) tạo
# instance mới, baseline ở module sẽ là RVA của build cũ.
_BASELINE_PAWN_ATTR = "_live_baseline_pawn"
_BASELINE_CTRL_ATTR = "_live_baseline_ctrl"


def _baseline_pawn(off: Offsets) -> int:
    val = getattr(off, _BASELINE_PAWN_ATTR, 0)
    if not val:
        val = off.dwLocalPlayerPawn
        setattr(off, _BASELINE_PAWN_ATTR, val)
    return val


def _baseline_ctrl(off: Offsets) -> int:
    val = getattr(off, _BASELINE_CTRL_ATTR, 0)
    if not val:
        val = off.dwLocalPlayerController
        setattr(off, _BASELINE_CTRL_ATTR, val)
    return val

SLOT_OK = "ok"        # slot trỏ tới object hợp lệ
SLOT_NULL = "null"    # slot đọc được nhưng = 0 → menu/chưa spawn, KHÔNG phải lệch build
SLOT_BAD = "bad"      # slot không đọc được → RVA sai thật


def _ptr_ok(mem: Memory, addr: int) -> bool:
    if addr < 0x10000 or not mem.is_readable(addr, 8):
        return False
    try:
        v = mem.read_ptr(addr)
    except Exception:  # noqa: BLE001
        return False
    return bool(v and v >= 0x10000 and mem.is_readable(v, 8))


def _looks_like_pawn(mem: Memory, off: Offsets, pawn: int) -> bool:
    """Hình dạng tối thiểu của C_CSPlayerPawn — dùng để GIỮ slot hiện tại.

    Cố ý lỏng (không xét team): lúc spawn/đổi phe team có thể chưa set, siết ở
    đây sẽ báo nhầm "lệch build" rồi rescan + ghi đè RVA đang đúng.
    """
    if pawn < 0x10000:
        return False
    if not mem.is_readable(pawn + off.m_iHealth, 4):
        return False
    if not mem.is_readable(pawn + off.m_pWeaponServices, 8):
        return False
    try:
        hp = mem.read_i32(pawn + off.m_iHealth)
    except Exception:  # noqa: BLE001
        return False
    return 0 <= hp <= 200


def _strong_pawn(mem: Memory, off: Offsets, pawn: int) -> bool:
    """Siết hơn — chỉ dùng khi NHẬN ứng viên mới từ pattern scan.

    _ptr_ok cũ nhận BẤT KỲ global nào trỏ tới vùng readable → scan bắt nhầm
    biến khác rồi ghi đè dwLocalPlayerPawn đúng bằng RVA rác (log 152535).
    """
    if not _looks_like_pawn(mem, off, pawn):
        return False
    try:
        if not mem.read_ptr(pawn + off.m_pWeaponServices):
            return False
    except Exception:  # noqa: BLE001
        return False
    try:
        team = mem.read_i32(pawn + off.m_iTeamNum) & 0xFF
    except Exception:  # noqa: BLE001
        return False
    return team in (0, 1, 2, 3)


def _pawn_slot_state(mem: Memory, off: Offsets, addr: int, *, strict: bool = False) -> str:
    if addr < 0x10000 or not mem.is_readable(addr, 8):
        return SLOT_BAD
    try:
        v = mem.read_ptr(addr)
    except Exception:  # noqa: BLE001
        return SLOT_BAD
    if not v or v < 0x10000:
        return SLOT_NULL
    ok = _strong_pawn(mem, off, v) if strict else _looks_like_pawn(mem, off, v)
    return SLOT_OK if ok else SLOT_BAD


def _ctrl_slot_state(mem: Memory, off: Offsets, addr: int) -> str:
    if addr < 0x10000 or not mem.is_readable(addr, 8):
        return SLOT_BAD
    try:
        v = mem.read_ptr(addr)
    except Exception:  # noqa: BLE001
        return SLOT_BAD
    if not v or v < 0x10000:
        return SLOT_NULL
    return SLOT_OK if _controller_slot_ok(mem, off, addr) else SLOT_BAD


def _controller_slot_ok(mem: Memory, off: Offsets, slot_addr: int) -> bool:
    """Slot global trỏ tới controller có SteamID hoặc pawn handle hợp lệ."""
    if not _ptr_ok(mem, slot_addr):
        return False
    try:
        ctrl = mem.read_ptr(slot_addr)
    except Exception:  # noqa: BLE001
        return False
    if not ctrl or ctrl < 0x10000:
        return False
    if not mem.is_readable(ctrl + off.m_steamID, 8):
        return False
    if not mem.is_readable(ctrl + off.m_hPlayerPawn, 4):
        return False
    try:
        sid = mem.read_u64(ctrl + off.m_steamID)
    except Exception:  # noqa: BLE001
        sid = 0
    if sid >= 70000000000000000:
        return True
    try:
        h = mem.read_u32(ctrl + off.m_hPlayerPawn)
    except Exception:  # noqa: BLE001
        h = 0
    return bool(h and h != 0xFFFFFFFF)


def _controller_has_pawn(mem: Memory, off: Offsets) -> bool:
    """Controller local đang trỏ tới pawn sống → dwLocalPlayerPawn=0 là bất thường."""
    ctrl_slot = mem.client_base + off.dwLocalPlayerController
    if not _controller_slot_ok(mem, off, ctrl_slot):
        return False
    try:
        ctrl = mem.read_ptr(ctrl_slot)
        h = mem.read_u32(ctrl + off.m_hPlayerPawn)
    except Exception:  # noqa: BLE001
        return False
    if not h or h == 0xFFFFFFFF:
        return False
    try:
        from entities import resolve_handle
        pawn = resolve_handle(mem, off, h)
    except Exception:  # noqa: BLE001
        return False
    if not _looks_like_pawn(mem, off, pawn):
        return False
    # Hub/menu: controller vẫn có pawn preview team=0 trong lúc
    # dwLocalPlayerPawn=0 là ĐÚNG. Coi đó là lệch build → pattern-scan
    # cả client.dll mỗi vài giây = skin load chậm sau patch (log 165428).
    try:
        team = mem.read_i32(pawn + off.m_iTeamNum) & 0xFF
    except Exception:  # noqa: BLE001
        return False
    return team in (2, 3)


def refresh_live_globals(mem: Memory, off: Offsets, *, force: bool = False) -> bool:
    """Pattern-scan + ghi đè RVA trong Offsets nếu global hiện tại trả về 0.

    Trả về True nếu đã cập nhật ít nhất một offset.
    """
    if not mem.client_base:
        return False
    # Chỉ bỏ qua khi scan trước đã thành công CHO ĐÚNG base đang chạy.
    if not force and getattr(off, _LIVE_OK_ATTR, 0) == mem.client_base:
        return False

    changed = False
    base = mem.client_base
    _baseline_pawn(off)
    _baseline_ctrl(off)

    ctrl_state = _ctrl_slot_state(mem, off, base + off.dwLocalPlayerController)
    if ctrl_state == SLOT_BAD:
        for pat in _LOCAL_CONTROLLER_PATS:
            var = scan_rip_target(mem, "client.dll", pat)
            if not var or not _controller_slot_ok(mem, off, var):
                continue
            new_rva = var - base
            app_log.info(
                f"Offset live: dwLocalPlayerController "
                f"0x{off.dwLocalPlayerController:X} → 0x{new_rva:X} (pattern)",
            )
            off.dwLocalPlayerController = new_rva
            setattr(off, _BASELINE_CTRL_ATTR, new_rva)
            changed = True
            break

    # Menu/chưa spawn: slot = 0 là ĐÚNG — rescan lúc này sẽ bắt nhầm global khác
    # và ghi đè RVA đúng bằng rác cả session (crash/def=0 về sau).
    # Chỉ coi slot=0 là lệch build khi controller đã có pawn thật.
    pawn_state = _pawn_slot_state(mem, off, base + off.dwLocalPlayerPawn)
    if pawn_state == SLOT_NULL and _controller_has_pawn(mem, off):
        pawn_state = SLOT_BAD
    if pawn_state == SLOT_BAD:
        pawn_fixed = False
        hit = scan_rip_target(mem, "client.dll", _LOCAL_PAWN_PATS[0])
        if hit:
            for add in (0, 0x138, 0x128, 0x148, 312, 0x180):
                cand = hit + add
                # Chỉ nhận nếu trỏ tới object THẬT SỰ giống player pawn.
                if _pawn_slot_state(mem, off, cand, strict=True) != SLOT_OK:
                    continue
                new_rva = cand - base
                app_log.info(
                    f"Offset live: dwLocalPlayerPawn "
                    f"0x{off.dwLocalPlayerPawn:X} → 0x{new_rva:X} (+{add:#x})",
                )
                off.dwLocalPlayerPawn = new_rva
                # RVA live đã xác thực → thành mốc tốt mới, đừng khôi phục về
                # bản dumper cũ ở lần refresh sau.
                setattr(off, _BASELINE_PAWN_ATTR, new_rva)
                changed = True
                pawn_fixed = True
                break
        baseline = _baseline_pawn(off)
        if not pawn_fixed and off.dwLocalPlayerPawn != baseline:
            # Scan hỏng → quay về RVA tốt gần nhất, không giữ giá trị đoán sai.
            app_log.info(
                f"Offset live: dwLocalPlayerPawn khôi phục 0x{baseline:X}",
            )
            off.dwLocalPlayerPawn = baseline
            changed = True

    if changed:
        setattr(off, _LIVE_OK_ATTR, mem.client_base)
        try:
            from entities import invalidate_entity_system_cache
            invalidate_entity_system_cache()
        except Exception:  # noqa: BLE001
            pass
    return changed


def read_controller_via_pattern(mem: Memory, off: Offsets) -> int:
    """Đọc controller: static RVA → pattern refresh → đọc lại (đã validate)."""
    refresh_live_globals(mem, off)
    try:
        if mem.is_readable(mem.client_base + off.dwLocalPlayerController, 8):
            ctrl = mem.read_ptr(mem.client_base + off.dwLocalPlayerController)
            if ctrl and ctrl >= 0x10000:
                return ctrl
    except Exception:  # noqa: BLE001
        pass
    return 0
