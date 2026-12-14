"""Ghi skin lên weapon entity theo NervFixed."""

from __future__ import annotations

from typing import Any

import app_log
import attributes
from config import ApplyInfo
from memory import Memory
from offsets import Offsets

_FAKE_ITEM_ID = 1337
_QUALITY_UNUSUAL = 3  # NervFixed QUALITY_UNUSUAL
_QUALITY_STRANGE = 9  # StatTrak


def _skin_quality(stattrak: int, *, default: int = _QUALITY_UNUSUAL) -> int:
    """StatTrak bật → Strange; không thì Unusual (knife/skin custom)."""
    return _QUALITY_STRANGE if int(stattrak) >= 0 else int(default)


def _write_fallback_skin(
    mem: Memory,
    off: Offsets,
    weapon: int,
    *,
    paint_kit: int,
    seed: int,
    wear: float,
    stattrak: int = -1,
) -> None:
    """Paint/seed/wear/StatTrak — đủ bộ fallback như internal skinchanger."""
    mem.write_i32(weapon + off.m_nFallbackPaintKit, int(paint_kit))
    mem.write_i32(weapon + off.m_nFallbackSeed, int(seed))
    mem.write_float(weapon + off.m_flFallbackWear, float(wear))
    try:
        st_off = int(getattr(off, "m_nFallbackStatTrak", 0) or 0)
        if st_off:
            mem.write_i32(weapon + st_off, int(stattrak))
    except Exception:  # noqa: BLE001
        pass


def _write_econ_identity(
    mem: Memory,
    off: Offsets,
    weapon: int,
    *,
    item_id: int,
    steam_id64: int,
    quality: int = _QUALITY_UNUSUAL,
    soc_bind: bool = False,
) -> None:
    """Inventory-style C_EconItemView identity on a live weapon entity.

    soc_bind=True (Andromeda): real SOCache item_id + DisallowSOC=false so
    the game resolves paint via GetSOCDataForItem.
    soc_bind=False (legacy Nerv): fake id + item_id_high=-1.
    """
    iid = int(item_id)
    if soc_bind and iid > 0:
        # Andromeda: copy m_iItemID / High / Low from loadout SOC item.
        high = (iid >> 32) & 0xFFFFFFFF
        low = iid & 0xFFFFFFFF
        mem.write_u32(weapon + off.item_id_high, high)
        mem.write_u32(weapon + off.item_id_low, low)
        mem.write_i64(weapon + off.item_id, iid)
        try:
            if getattr(off, "item_disallow_soc", 0):
                mem.write_bytes(weapon + off.item_disallow_soc, b"\x00")
        except Exception:  # noqa: BLE001
            pass
    else:
        mem.write_i32(weapon + off.item_id_high, -1)
        mem.write_u32(weapon + off.item_id_low, iid & 0xFFFFFFFF if iid else _FAKE_ITEM_ID)
        mem.write_i64(weapon + off.item_id, iid if iid else _FAKE_ITEM_ID)
        try:
            if getattr(off, "item_disallow_soc", 0):
                mem.write_bytes(weapon + off.item_disallow_soc, b"\x01")
        except Exception:  # noqa: BLE001
            pass
    if steam_id64:
        mem.write_u32(weapon + off.account_id, steam_id64 & 0xFFFFFFFF)
    mem.write_bytes(weapon + off.item_initialized, b"\x01")
    try:
        mem.write_i32(weapon + off.entity_quality, quality)
    except Exception:  # noqa: BLE001
        pass
    # Bump reapply parity so AttributeManager re-reads SOC/attrs.
    try:
        if getattr(off, "m_iReapplyProvisionParity", 0):
            cur = mem.read_i32(weapon + off.m_iReapplyProvisionParity)
            mem.write_i32(weapon + off.m_iReapplyProvisionParity, int(cur) + 1)
    except Exception:  # noqa: BLE001
        pass


def apply_loadout_item(
    mem: Memory,
    off: Offsets,
    weapon: int,
    item: Any,
    steam_id64: int,
    *,
    swap_model: bool = False,
    inject_attrs: bool = False,
    attr_cache: dict[int, int] | None = None,
) -> None:
    """Bind weapon entity to a VirtualItem / SOCache inventory identity."""
    if weapon < 0x10000 or not mem.is_readable(weapon + off.item_id_high, 16):
        return
    item_id = int(getattr(item, "item_id", 0) or _FAKE_ITEM_ID)
    paint = int(getattr(item, "paint_kit", 0) or 0)
    seed = int(getattr(item, "seed", 0) or 0)
    wear = float(getattr(item, "wear", 0.001) or 0.001)
    raw_st = getattr(item, "stattrak", -1)
    if raw_st is True:
        st = 0
    elif raw_st is False or raw_st is None:
        st = -1
    else:
        try:
            st = int(raw_st)
        except (TypeError, ValueError):
            st = -1
    def_i = int(getattr(item, "def_index", 0) or 0)
    soc = bool(item_id and item_id != _FAKE_ITEM_ID and (item_id & 0xF000000000000000) == 0)

    _write_econ_identity(
        mem, off, weapon,
        item_id=item_id, steam_id64=steam_id64,
        quality=_skin_quality(st),
        soc_bind=soc,
    )
    _write_fallback_skin(
        mem, off, weapon,
        paint_kit=paint, seed=seed, wear=wear, stattrak=st,
    )

    if swap_model and def_i > 0:
        mem.write_i32(weapon + off.item_definition_index, def_i)

    if inject_attrs and paint > 0:
        attributes.inject(
            mem, weapon + off.weapon_attribute_vector,
            paint, seed, wear, attr_cache if attr_cache is not None else {},
        )


def apply_loadout_glove_memory(
    mem: Memory,
    off: Offsets,
    pawn: int,
    item: Any,
    steam_id64: int,
) -> None:
    """Glove C_EconItemView on pawn — identity + def, no Attr/GameAlloc."""
    if not pawn or pawn < 0x10000:
        return
    g = pawn + off.m_EconGloves
    if not mem.is_readable(g + off.iv_item_definition_index, 32):
        return
    def_i = int(getattr(item, "def_index", 0) or 0)
    paint = int(getattr(item, "paint_kit", 0) or 0)
    item_id = int(getattr(item, "item_id", 0) or paint or _FAKE_ITEM_ID)
    soc = bool(item_id and item_id != _FAKE_ITEM_ID and (item_id & 0xF000000000000000) == 0)
    mem.write_bytes(
        g + off.iv_item_definition_index,
        int(def_i & 0xFFFF).to_bytes(2, "little"),
    )
    mem.write_i32(g + off.iv_entity_quality, _QUALITY_UNUSUAL)
    try:
        if soc:
            mem.write_u32(g + off.iv_item_id_high, (item_id >> 32) & 0xFFFFFFFF)
            mem.write_u32(g + off.iv_item_id_low, item_id & 0xFFFFFFFF)
            mem.write_i64(g + off.iv_item_id, item_id)
        else:
            mem.write_i32(g + off.iv_item_id_high, -1)
            mem.write_i32(g + off.iv_item_id_low, item_id & 0xFFFFFFFF)
            mem.write_i64(g + off.iv_item_id, item_id)
    except Exception:  # noqa: BLE001
        pass
    if steam_id64:
        mem.write_u32(g + off.iv_account_id, steam_id64 & 0xFFFFFFFF)
    mem.write_bytes(g + off.iv_initialized, b"\x01")
    # SOC glove: cho phép GetSOCDataForItem; legacy fake-id: chặn SOC.
    try:
        dsoc = int(getattr(off, "iv_disallow_soc", 0) or 0)
        if not dsoc:
            # C_EconItemView: m_bDisallowSOC thường ngay sau m_bInitialized.
            init_off = int(getattr(off, "iv_initialized", 0) or 0)
            if init_off:
                dsoc = init_off + 1
        if dsoc:
            mem.write_bytes(g + dsoc, b"\x00" if soc else b"\x01")
    except Exception:  # noqa: BLE001
        pass
    try:
        mem.write_bytes(pawn + off.m_bNeedToReApplyGloves, b"\x01")
        changed = mem.read_i32(pawn + off.m_nEconGlovesChanged)
        mem.write_i32(pawn + off.m_nEconGlovesChanged, changed + 1)
    except Exception:  # noqa: BLE001
        pass


def clear_name_description(mem: Memory, off: Offsets, weapon: int) -> None:
    """Legacy no-op — giữ import cũ."""
    del mem, off, weapon


def restore_item_high(
    mem: Memory,
    off: Offsets,
    weapon: int,
    orig_high: int,
    attr_cache: dict[int, int],
    *,
    dll_mode: bool = False,
) -> None:
    """Nerv restore sau regenerate: khôi phục itemIDHigh (không đụng attrs)."""
    del dll_mode, attr_cache
    try:
        mem.write_i32(weapon + off.item_id_high, orig_high)
    except Exception:  # noqa: BLE001
        pass


def apply_skin_nerv(
    mem: Memory,
    off: Offsets,
    weapon: int,
    info: ApplyInfo,
    steam_id64: int,
    attr_cache: dict[int, int],
    *,
    dll_mode: bool = False,
    inject_attrs: bool = True,
    inventory_item_id: int = 0,
) -> None:
    """NervFixed apply_skin — SOC-bind when inventory_item_id set (Andromeda)."""
    del dll_mode
    if weapon < 0x10000 or not mem.is_readable(weapon + off.item_id_high, 16):
        return

    soc_id = int(inventory_item_id or 0)
    quality = _skin_quality(int(info.stattrak))
    if soc_id > 0 and (soc_id & 0xF000000000000000) == 0:
        _write_econ_identity(
            mem, off, weapon,
            item_id=soc_id, steam_id64=steam_id64,
            quality=quality, soc_bind=True,
        )
    else:
        _write_econ_identity(
            mem, off, weapon,
            item_id=_FAKE_ITEM_ID, steam_id64=steam_id64,
            quality=quality, soc_bind=False,
        )

    _write_fallback_skin(
        mem, off, weapon,
        paint_kit=info.paint_kit,
        seed=info.seed,
        wear=info.wear,
        stattrak=int(info.stattrak),
    )

    if info.paint_kit > 0 and inject_attrs:
        attributes.inject(
            mem, weapon + off.weapon_attribute_vector,
            info.paint_kit, info.seed, info.wear, attr_cache,
        )


def apply_knife_nerv(
    mem: Memory,
    off: Offsets,
    weapon: int,
    info: ApplyInfo,
    steam_id64: int,
    attr_cache: dict[int, int],
    *,
    dll_mode: bool = False,
    swap_model: bool = True,
    inject_attrs: bool = True,
    inventory_item_id: int = 0,
) -> None:
    """NervFixed process_knife — SOC-bind when inventory_item_id set."""
    del dll_mode
    if weapon < 0x10000 or not mem.is_readable(weapon + off.item_definition_index, 8):
        return

    soc_id = int(inventory_item_id or 0)
    quality = _skin_quality(int(info.stattrak), default=_QUALITY_UNUSUAL)
    if soc_id > 0 and (soc_id & 0xF000000000000000) == 0:
        _write_econ_identity(
            mem, off, weapon,
            item_id=soc_id, steam_id64=steam_id64,
            quality=quality, soc_bind=True,
        )
    else:
        _write_econ_identity(
            mem, off, weapon,
            item_id=_FAKE_ITEM_ID, steam_id64=steam_id64,
            quality=quality, soc_bind=False,
        )

    _write_fallback_skin(
        mem, off, weapon,
        paint_kit=info.paint_kit,
        seed=info.seed,
        wear=info.wear,
        stattrak=int(info.stattrak),
    )

    # Quality luôn ghi — không phụ thuộc swap_model (bag repair cũng cần).
    try:
        mem.write_i32(weapon + off.entity_quality, quality)
    except Exception:  # noqa: BLE001
        pass

    if swap_model:
        mem.write_i32(weapon + off.item_definition_index, info.target_def_index)

    # Temple: SetModel trước, create attrs sau. Đừng inject trước SetModel.
    if info.paint_kit > 0 and inject_attrs:
        attributes.inject(
            mem, weapon + off.weapon_attribute_vector,
            info.paint_kit, info.seed, info.wear, attr_cache,
        )

    if steam_id64 and not (soc_id > 0):
        mem.write_u32(weapon + off.account_id, steam_id64 & 0xFFFFFFFF)


_DEFAULT_GLOVE_DEFS = frozenset({0, 5028, 5029})
_MAX_WEAPON_DEF = 80  # súng CS2; dao 500–526 xử lý riêng


def is_valid_weapon_def(def_index: int) -> bool:
    """def_index hợp lệ — loại rác memory (634, v.v.)."""
    if def_index <= 0:
        return False
    if 500 <= def_index <= 526:
        return True
    return def_index <= _MAX_WEAPON_DEF


def read_weapon_def(mem: Memory, off: Offsets, weapon: int, *, max_def: int = _MAX_WEAPON_DEF) -> int:
    """def_index vũ khí — Source 2 lưu uint16; thử lệch ±2 byte nếu schema lệch."""
    if not weapon or weapon < 0x10000:
        return 0

    def _ok(v: int) -> bool:
        if not is_valid_weapon_def(v):
            return False
        if 500 <= v <= 526:
            return True
        return v <= max_def

    # A25: hot path chỉ offset 0; ±2 chỉ khi miss (schema lệch).
    for delta in (0, -2, 2):
        addr = weapon + off.item_definition_index + delta
        if not mem.is_readable(addr, 2):
            if delta == 0:
                continue
            break
        try:
            raw = mem.read_bytes(addr, 4)
            v16 = int.from_bytes(raw[:2], "little") & 0xFFFF
            if _ok(v16):
                return v16
            v32 = int.from_bytes(raw[:4], "little", signed=True)
            if _ok(v32):
                return v32
            if delta == 0:
                continue  # thử ±2
            break
        except Exception:  # noqa: BLE001
            if delta == 0:
                continue
            break
    return 0


def read_weapon_def_wide(mem: Memory, off: Offsets, weapon: int) -> int:
    """def_index — thử rộng quanh vùng econ item (build lệch schema)."""
    d = read_weapon_def(mem, off, weapon)
    if d:
        return d
    if not weapon or weapon < 0x10000:
        return 0
    base = weapon + off.item_definition_index
    for delta in range(-40, 41, 2):
        addr = base + delta
        if not mem.is_readable(addr, 2):
            continue
        try:
            v = int.from_bytes(mem.read_bytes(addr, 2), "little") & 0xFFFF
            if is_valid_weapon_def(v):
                return v
        except Exception:  # noqa: BLE001
            continue
    return 0


def read_glove_def(mem: Memory, off: Offsets, pawn: int) -> int:
    if not pawn or pawn < 0x10000:
        return 0
    g = pawn + off.m_EconGloves
    try:
        raw = mem.read_bytes(g + off.iv_item_definition_index, 2)
        return int.from_bytes(raw, "little") & 0xFFFF
    except Exception:  # noqa: BLE001
        return 0


def clear_glove_nerv(
    mem: Memory,
    off: Offsets,
    pawn: int,
    attr_cache: dict[int, int],
) -> None:
    """NervFixed clear — reset glove + GameFree attrs nếu có."""
    if not pawn or pawn < 0x10000:
        return
    g = pawn + off.m_EconGloves
    if not mem.is_readable(g + off.iv_item_definition_index, 16):
        return
    attributes.remove(mem, g + off.iv_attribute_vector, attr_cache)
    mem.write_bytes(g + off.iv_item_definition_index, b"\x00\x00")
    mem.write_bytes(g + off.iv_initialized, b"\x00")
    try:
        mem.write_bytes(pawn + off.m_bNeedToReApplyGloves, b"\x01")
    except Exception:  # noqa: BLE001
        pass


def apply_glove_nerv(
    mem: Memory,
    off: Offsets,
    pawn: int,
    info: ApplyInfo,
    steam_id64: int,
    attr_cache: dict[int, int],
    *,
    inventory_item_id: int = 0,
) -> bool:
    """NervFixed glove — SOC-bind when inventory_item_id set (Andromeda hands)."""
    if not pawn or pawn < 0x10000:
        return False
    g = pawn + off.m_EconGloves
    if not mem.is_readable(g + off.iv_item_definition_index, 32):
        return False

    mem.write_bytes(
        g + off.iv_item_definition_index,
        int(info.target_def_index & 0xFFFF).to_bytes(2, "little"),
    )
    mem.write_i32(g + off.iv_entity_quality, _QUALITY_UNUSUAL)
    soc_id = int(inventory_item_id or 0)
    if soc_id > 0 and (soc_id & 0xF000000000000000) == 0:
        high = (soc_id >> 32) & 0xFFFFFFFF
        low = soc_id & 0xFFFFFFFF
        try:
            mem.write_u32(g + off.iv_item_id_high, high)
            mem.write_u32(g + off.iv_item_id_low, low)
            mem.write_i64(g + off.iv_item_id, soc_id)
        except Exception:  # noqa: BLE001
            pass
    else:
        # UC/Andromeda fallback: ItemID theo paint khi chưa có SOC.
        fake_id = int(info.paint_kit) if info.paint_kit > 0 else _FAKE_ITEM_ID
        try:
            mem.write_i32(g + off.iv_item_id_high, -1)
            mem.write_i32(g + off.iv_item_id_low, fake_id)
            mem.write_i64(g + off.iv_item_id, fake_id)
        except Exception:  # noqa: BLE001
            pass
    if steam_id64:
        mem.write_u32(g + off.iv_account_id, steam_id64 & 0xFFFFFFFF)

    attrs_ok = True
    # SOC item không điền attr vector trên m_EconGloves — thiếu inject = găng trần.
    if info.paint_kit > 0:
        attrs_ok = attributes.inject(
            mem, g + off.iv_attribute_vector,
            info.paint_kit, info.seed, info.wear, attr_cache,
        )

    mem.write_bytes(g + off.iv_initialized, b"\x01")
    try:
        dsoc = int(getattr(off, "iv_disallow_soc", 0) or 0)
        if not dsoc:
            init_off = int(getattr(off, "iv_initialized", 0) or 0)
            if init_off:
                dsoc = init_off + 1
        if dsoc:
            mem.write_bytes(
                g + dsoc,
                b"\x00" if (soc_id > 0 and (soc_id & 0xF000000000000000) == 0) else b"\x01",
            )
    except Exception:  # noqa: BLE001
        pass
    try:
        mem.write_bytes(pawn + off.m_bNeedToReApplyGloves, b"\x01")
        changed = mem.read_i32(pawn + off.m_nEconGlovesChanged)
        mem.write_i32(pawn + off.m_nEconGlovesChanged, changed + 1)
    except Exception:  # noqa: BLE001
        pass
    return attrs_ok


def apply_weapon_pair(
    mem: Memory,
    off: Offsets,
    pawn: int,
    weapon: int,
    info: ApplyInfo,
    steam_id64: int,
    attr_cache: dict[int, int],
    *,
    inject_attrs: bool,
    change_model: bool,
    log_vm: bool = True,
) -> int:
    """Legacy path — giữ cho chế độ không-Nerv."""
    from scenenode import find_view_model_weapon

    if change_model:
        mem.write_i32(weapon + off.item_definition_index, info.target_def_index)

    apply_skin_nerv(mem, off, weapon, info, steam_id64, attr_cache)

    if not inject_attrs:
        attributes.remove(mem, weapon + off.weapon_attribute_vector, attr_cache)

    vm = find_view_model_weapon(mem, off, pawn, weapon) if pawn else 0
    if log_vm and pawn and not vm:
        app_log.warn(f"  → không tìm thấy viewmodel cho weapon 0x{weapon:X}")
    return vm


def refresh_weapon_render(
    mem: Memory,
    off: Offsets,
    pawn: int,
    weapon: int,
    vm: int,
    mask: int,
) -> tuple[int, int]:
    from scenenode import find_view_model_weapon, refresh_scene_hierarchy

    w_nodes = refresh_scene_hierarchy(mem, weapon, mask)
    if not vm and pawn:
        vm = find_view_model_weapon(mem, off, pawn, weapon)
    v_nodes = refresh_scene_hierarchy(mem, vm, mask) if vm else 0
    return w_nodes, v_nodes
