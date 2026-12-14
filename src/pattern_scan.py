"""Quét byte pattern kiểu IDA (vd '48 89 5C 24 ? 57') trong module."""

from __future__ import annotations

import pymem.process

from memory import Memory

# Ảnh module theo (pid, name, base, size). Sau patch CS2, pattern miss + naive
# scan 40MB * N lần = skin load chậm 2–10s (log 165428 loop_ms≈1800, diagnose 9s).
_IMAGE_CACHE: dict[tuple, tuple[int, bytes]] = {}
_IMAGE_CACHE_MAX = 4


def parse_pattern(text: str) -> tuple[bytes, bytes]:
    """Chuyển chuỗi pattern thành (bytes, mask). Mask 1 = so khớp, 0 = wildcard."""
    parts = text.strip().split()
    data = bytearray()
    mask = bytearray()
    for p in parts:
        if p in ("?", "??"):
            data.append(0)
            mask.append(0)
        else:
            data.append(int(p, 16))
            mask.append(1)
    return bytes(data), bytes(mask)


def scan_bytes(haystack: bytes, pattern: bytes, mask: bytes, start: int = 0) -> int:
    """Trả về offset trong haystack, hoặc -1.

    Dùng bytes.find trên byte đầu tiên có mask — vòng Python thuần trên 40MB
    client.dll sau mỗi patch CS2 (pattern miss) mất nhiều giây.
    """
    plen = len(pattern)
    if plen == 0 or plen > len(haystack) or start < 0:
        return -1
    first = next((i for i, m in enumerate(mask) if m), None)
    if first is None:
        return start if start + plen <= len(haystack) else -1
    needle = bytes([pattern[first]])
    pos = start + first
    limit = len(haystack) - plen + first
    while pos <= limit:
        i = haystack.find(needle, pos, limit + 1)
        if i < 0:
            return -1
        off = i - first
        if off >= start and all(
            (not mask[j]) or haystack[off + j] == pattern[j] for j in range(plen)
        ):
            return off
        pos = i + 1
    return -1


def _module_image(mem: Memory, module_name: str) -> tuple[int, bytes] | None:
    try:
        module = pymem.process.module_from_name(mem.pm.process_handle, module_name)
        if module is None:
            return None
        base = int(module.lpBaseOfDll)
        size = int(module.SizeOfImage)
        pid = int(getattr(mem.pm, "process_id", 0) or 0)
        key = (pid, module_name, base, size)
        hit = _IMAGE_CACHE.get(key)
        if hit is not None:
            return hit
        data = mem.pm.read_bytes(base, size)
        if len(_IMAGE_CACHE) >= _IMAGE_CACHE_MAX:
            _IMAGE_CACHE.clear()
        _IMAGE_CACHE[key] = (base, data)
        return base, data
    except Exception:  # noqa: BLE001
        return None


def invalidate_module_cache() -> None:
    _IMAGE_CACHE.clear()


def scan_module(mem: Memory, module_name: str, pattern_text: str) -> int:
    """Trả về địa chỉ tuyệt đối, hoặc 0 nếu không tìm thấy."""
    pattern, mask = parse_pattern(pattern_text)
    img = _module_image(mem, module_name)
    if not img:
        return 0
    base, data = img
    off = scan_bytes(data, pattern, mask)
    return base + off if off >= 0 else 0


def resolve_relative_call(mem: Memory, call_insn_addr: int) -> int:
    """E8 rel32 -> địa chỉ hàm được gọi."""
    rel = mem.read_i32(call_insn_addr + 1)
    return call_insn_addr + 5 + rel


def scan_rip_target(mem: Memory, module_name: str, pattern_text: str, *, disp_offset: int = 3, insn_size: int = 7) -> int:
    """Địa chỉ biến global từ lệnh RIP-relative (vd mov rcx, [rip+disp])."""
    hit = scan_module(mem, module_name, pattern_text)
    if not hit:
        return 0
    try:
        rel = mem.read_i32(hit + disp_offset)
        return hit + insn_size + rel
    except Exception:  # noqa: BLE001
        return 0


_ENTITY_SYSTEM_PATTERNS = (
    "48 8B 0D ? ? ? ? 48 89 7C 24 ? 8B FA C1 EB",  # NervFixed interfaces.cpp
    "48 8B 0D ? ? ? ? 48 89 7C 24 ? 8B FA",        # biến thể ngắn hơn
)


def resolve_entity_system_ptr(
    mem: Memory, client_base: int, dw_entity_list: int,
) -> tuple[int, str, int]:
    """(CGameEntitySystem*, method, slot_rva). slot_rva=0 nếu không biết global."""
    slot = client_base + dw_entity_list

    def _has_chunks(es: int) -> bool:
        if es < 0x10000 or not mem.is_readable(es + 0x10, 8):
            return False
        try:
            chunk = mem.read_ptr(es + 0x10)
        except Exception:  # noqa: BLE001
            return False
        return bool(chunk and chunk >= 0x10000 and mem.is_readable(chunk, 8))

    try:
        ptr = mem.read_ptr(slot)
        if ptr and _has_chunks(ptr):
            return ptr, "deref_dwEntityList", dw_entity_list
    except Exception:  # noqa: BLE001
        pass

    for pat in _ENTITY_SYSTEM_PATTERNS:
        var_addr = scan_rip_target(mem, "client.dll", pat)
        if not var_addr or not mem.is_readable(var_addr, 8):
            continue
        try:
            ptr = mem.read_ptr(var_addr)
        except Exception:  # noqa: BLE001
            ptr = 0
        if ptr and _has_chunks(ptr):
            return ptr, f"pattern:{pat[:24]}", var_addr - client_base

    if _has_chunks(slot):
        return slot, "embed_dwEntityList", dw_entity_list

    try:
        ptr = mem.read_ptr(slot)
        if ptr:
            return ptr, "deref_dwEntityList_weak", dw_entity_list
    except Exception:  # noqa: BLE001
        pass

    for pat in _ENTITY_SYSTEM_PATTERNS:
        var_addr = scan_rip_target(mem, "client.dll", pat)
        if not var_addr or not mem.is_readable(var_addr, 8):
            continue
        try:
            ptr = mem.read_ptr(var_addr)
            if ptr:
                return ptr, f"pattern_weak:{pat[:24]}", var_addr - client_base
        except Exception:  # noqa: BLE001
            pass

    return 0, "none", 0
