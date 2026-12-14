"""Ép game dựng lại material của vũ khí qua mesh group mask + tìm view model.

Chỉ ghi m_nFallbackPaintKit rồi gọi RegenerateWeaponSkins là CHƯA đủ trên bản CS2
hiện tại: material tổng hợp (composite) không được dựng lại nên vẫn thấy texture
gốc. Cách các external changer dùng: ghi lại m_MeshGroupMask trên scene node của
CẢ khẩu súng thế giới LẪN view model (model tay), để buộc engine build lại.

Offset lấy từ Offsets (cs2-dumper) — KHÔNG hardcode (AniGraph2 đã lệch).
Fallback chỉ dùng khi Offsets chưa có field (bản cũ).
"""

from __future__ import annotations

from entities import resolve_handle
from memory import Memory
from offsets import Offsets

# Fallback nếu Offsets thiếu field (không nên xảy ra sau load()).
_FB_SCENE_NODE = 816
_FB_MODEL_STATE = 320
_FB_MESH_MASK = 520
_FB_HUD_ARMS = 7640  # C_CSPlayerPawn::m_hHudModelArms (cs2-dumper 14201)
_M_H_OWNER_ENTITY = 1312
_DIRTY_ATTR_PTR = 0xD8  # con trỏ "dirty model data" trong m_modelState
_NODE_RELOAD_HINT = 0x160  # hint reload trên scene node con
_SN_CHILD = 64
_SN_SIBLING = 72
_SN_OWNER = 48
_MS_NAME_OFF = 0xA8  # CModelState::m_ModelName — khớp DLL kModelStateNameOff

# Module-level cache — set bởi bind_offsets() hoặc lần đầu set_mesh/find_vm.
_off: Offsets | None = None


def bind_offsets(off: Offsets) -> None:
    """Gọi 1 lần sau load offsets — tránh hardcode lệch dump."""
    global _off
    _off = off


def _scene_node_off() -> int:
    return int(getattr(_off, "m_pGameSceneNode", _FB_SCENE_NODE) if _off else _FB_SCENE_NODE)


def _model_state_off() -> int:
    return int(getattr(_off, "m_modelState", _FB_MODEL_STATE) if _off else _FB_MODEL_STATE)


def _mesh_mask_off() -> int:
    return int(getattr(_off, "m_MeshGroupMask", _FB_MESH_MASK) if _off else _FB_MESH_MASK)


def _hud_arms_off() -> int:
    return int(getattr(_off, "m_hHudModelArms", _FB_HUD_ARMS) if _off else _FB_HUD_ARMS)


def _write_node_mask(mem: Memory, node: int, mask: int) -> None:
    if not node:
        return
    model_state = node + _model_state_off()
    mesh_off = _mesh_mask_off()
    try:
        dirty = mem.read_ptr(model_state + _DIRTY_ATTR_PTR)
        if dirty and mem.is_writable(dirty + 0x10, 8):
            mem.write_i64(dirty + 0x10, mask)
    except Exception:  # noqa: BLE001
        pass
    if not mem.is_writable(model_state + mesh_off, 8):
        return
    for _ in range(4):
        mem.write_i64(model_state + mesh_off, mask)
    try:
        if mem.is_writable(node + _NODE_RELOAD_HINT, 4):
            mem.write_u32(node + _NODE_RELOAD_HINT, 1)
    except Exception:  # noqa: BLE001
        pass


def refresh_scene_hierarchy(mem: Memory, entity: int, mask: int) -> int:
    """Đi toàn bộ cây scene node và ghi mesh mask (weapon + viewmodel)."""
    if not entity:
        return 0
    root = mem.read_ptr(entity + _scene_node_off())
    if not root:
        return 0

    count = 0
    stack = [root]
    seen: set[int] = set()
    guard = 0
    while stack and guard < 128:
        guard += 1
        node = stack.pop()
        if not node or node in seen:
            continue
        seen.add(node)
        _write_node_mask(mem, node, mask)
        count += 1
        try:
            child = mem.read_ptr(node + _SN_CHILD)
            sibling = mem.read_ptr(node + _SN_SIBLING)
        except Exception:  # noqa: BLE001
            continue
        if sibling:
            stack.append(sibling)
        if child:
            stack.append(child)
    return count


def set_mesh_group_mask(mem: Memory, entity: int, mask: int) -> bool:
    """Ghi mesh group mask cho một entity có model (súng hoặc view model)."""
    if not entity or entity < 0x10000:
        return False
    sn = _scene_node_off()
    if not mem.is_readable(entity + sn, 8):
        return False
    try:
        node = mem.read_ptr(entity + sn)
    except Exception:  # noqa: BLE001
        return False
    if not node or node < 0x10000 or not mem.is_readable(node, 16):
        return False
    _write_node_mask(mem, node, mask)
    return True


def hud_owner_entity(mem: Memory, off: Offsets, hud: int) -> int:
    """m_hOwnerEntity của viewmodel — 0 nếu chưa ghi / không đọc được."""
    if not hud or not off:
        return 0
    try:
        owner_off = int(getattr(off, "m_hOwnerEntity", _M_H_OWNER_ENTITY) or _M_H_OWNER_ENTITY)
        owner_h = mem.read_u32(hud + owner_off)
        return int(resolve_handle(mem, off, owner_h) or 0)
    except Exception:  # noqa: BLE001
        return 0


def hud_owned_by_weapon(mem: Memory, off: Offsets, hud: int, weapon: int) -> bool:
    """True nếu HUD thuộc `weapon`. Owner=0 (đang deploy) không bác — chỉ bác owner khác."""
    if not hud or not weapon:
        return False
    owner = hud_owner_entity(mem, off, hud)
    if not owner:
        return True
    return owner == weapon


def model_path_matches(mem: Memory, entity: int, want_path: str) -> bool:
    """So m_ModelName với vmdl (hoa/thường, slash) — khớp DLL ModelPathAlready."""
    if not entity or not want_path:
        return False
    try:
        node = mem.read_ptr(entity + _scene_node_off())
        if not node:
            return False
        name_ptr = mem.read_ptr(node + _model_state_off() + _MS_NAME_OFF)
        if not name_ptr:
            return False
        raw = mem.read_bytes(name_ptr, 96)
        got = raw.split(b"\x00", 1)[0].decode("ascii", errors="ignore")
    except Exception:  # noqa: BLE001
        return False
    if not got:
        return False
    a = got.replace("\\", "/").lower()
    b = want_path.replace("\\", "/").lower()
    return a == b


def find_view_model_weapon(mem: Memory, off: Offsets, pawn: int, weapon: int) -> int:
    """Tìm entity view model tương ứng với `weapon` (model tay first-person).

    Thứ tự CS2-dev: m_hViewmodelAttachment → HudModelArms graph.
    KHÔNG quét full entity list trên hot path (64..4096 × VirtualQuery = stall 2–3s/tick).
    Attachment chỉ nhận khi owner == weapon — VM súng cũ lúc Q dao = HUD sai.
    """
    global _off
    if off is not None:
        _off = off

    if weapon:
        try:
            vm_handle = mem.read_u32(weapon + off.m_hViewmodelAttachment)
            vm = resolve_handle(mem, off, vm_handle)
            if vm and hud_owner_entity(mem, off, vm) == weapon:
                return vm
        except Exception:  # noqa: BLE001
            pass

    if not pawn:
        return 0

    arms_handle = mem.read_u32(pawn + _hud_arms_off())
    arms = resolve_handle(mem, off, arms_handle)
    if not arms:
        return 0
    root = mem.read_ptr(arms + _scene_node_off())
    if not root:
        return 0

    stack = [root]
    seen: set[int] = set()
    guard = 0
    while stack and guard < 96:
        guard += 1
        node = stack.pop()
        if not node or node in seen:
            continue
        seen.add(node)
        try:
            owner_ent = mem.read_ptr(node + _SN_OWNER)
            if owner_ent:
                owner_handle = mem.read_u32(owner_ent + _M_H_OWNER_ENTITY)
                if resolve_handle(mem, off, owner_handle) == weapon:
                    return owner_ent
            child = mem.read_ptr(node + _SN_CHILD)
            sibling = mem.read_ptr(node + _SN_SIBLING)
        except Exception:  # noqa: BLE001
            continue
        if sibling:
            stack.append(sibling)
        if child:
            stack.append(child)
    return 0
