"""Cài VMT FrameStageNotify — 100% đọc/ghi memory, KHÔNG hijack / CreateThread.

Crash 051404: VMT idx=36 OK rồi chết ~3s → detour chạy nhưng
  (1) VMT shadow quá ngắn, (2) ScanModule trong FSN đầu, (3) manual-map dễ dính return-addr check.
"""

from __future__ import annotations

import ctypes
import struct
from ctypes import wintypes

import pymem
import pymem.process

import app_log
from pattern_scan import scan_module
from pe_manual_map import _module_base, _remote_export, pe_export_rva

_kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
_kernel32.VirtualAllocEx.restype = wintypes.LPVOID
_kernel32.VirtualAllocEx.argtypes = [
    wintypes.HANDLE, wintypes.LPVOID, ctypes.c_size_t, wintypes.DWORD, wintypes.DWORD,
]
_kernel32.VirtualProtectEx.restype = wintypes.BOOL
_kernel32.VirtualProtectEx.argtypes = [
    wintypes.HANDLE, wintypes.LPVOID, ctypes.c_size_t, wintypes.DWORD, wintypes.LPDWORD,
]

MEM_COMMIT = 0x1000
MEM_RESERVE = 0x2000
PAGE_READWRITE = 0x04
PAGE_EXECUTE_READWRITE = 0x40

_FSN_PATTERNS = (
    "48 89 5C 24 ? 48 89 6C 24 ? 57 48 83 EC 40 48 8B F9 33 ED",
    "48 89 5C 24 ? 48 89 6C 24 ? 57 48 83 EC ? 48 8B F9 33 ED",
    "48 89 5C 24 ? 48 89 6C 24 ? 57 48 83 EC 20 48 8B F9 33 ED",
    "48 89 5C 24 ? 48 89 74 24 ? 57 48 83 EC ? 48 8B F9 33 ED",
)

# Source2Client VMT dài — copy 128 → crash khi gọi index cao (051404).
_VMT_COPY = 512
_IFACE_NAME = b"Source2Client002\x00"


def _make_mem(pm: pymem.Pymem):
    from memory import Memory

    mem = Memory.__new__(Memory)
    mem.pm = pm
    mem.client_base = _module_base(pm, "client.dll") or 0
    mem._vq_cache = {}
    return mem


def _u64(pm: pymem.Pymem, addr: int) -> int:
    return int.from_bytes(pm.read_bytes(addr, 8), "little")


def _client_module(pm: pymem.Pymem):
    mod = pymem.process.module_from_name(pm.process_handle, "client.dll")
    if not mod:
        return 0, 0
    return int(mod.lpBaseOfDll), int(mod.SizeOfImage)


def find_frame_stage_notify(pm: pymem.Pymem) -> int:
    mem = _make_mem(pm)
    for pat in _FSN_PATTERNS:
        hit = scan_module(mem, "client.dll", pat)
        if hit:
            app_log.info(f"VMT: FrameStageNotify @ 0x{hit:X}")
            return hit
    app_log.error("VMT: không tìm thấy FrameStageNotify pattern")
    return 0


def _find_bytes(haystack: bytes, needle: bytes, base: int) -> list[int]:
    out: list[int] = []
    start = 0
    while True:
        off = haystack.find(needle, start)
        if off < 0:
            break
        out.append(base + off)
        start = off + 1
    return out


def _try_resolve_create_fn(pm: pymem.Pymem, create_fn: int) -> int:
    """Parse CreateFn → singleton (chỉ memory, không gọi)."""
    try:
        b = pm.read_bytes(create_fn, 64)
    except Exception:  # noqa: BLE001
        return 0
    if b[0] == 0xE9:
        rel = struct.unpack_from("<i", b, 1)[0]
        return _try_resolve_create_fn(pm, create_fn + 5 + rel)
    client_base, client_size = _client_module(pm)
    for i in range(0, min(56, len(b) - 7)):
        if b[i] == 0x48 and b[i + 1] == 0x8D and b[i + 2] == 0x05:
            rel = struct.unpack_from("<i", b, i + 3)[0]
            abs_addr = create_fn + i + 7 + rel
            if abs_addr < 0x10000:
                continue
            try:
                vt = _u64(pm, abs_addr)
            except Exception:  # noqa: BLE001
                continue
            # Object hợp lệ: vptr nằm trong client.dll
            if client_base and client_base <= vt < client_base + client_size:
                return abs_addr
        if b[i] == 0x48 and b[i + 1] == 0x8B and b[i + 2] == 0x05:
            rel = struct.unpack_from("<i", b, i + 3)[0]
            slot = create_fn + i + 7 + rel
            try:
                val = _u64(pm, slot)
                if val < 0x10000:
                    continue
                vt = _u64(pm, val)
                if client_base and client_base <= vt < client_base + client_size:
                    return val
            except Exception:  # noqa: BLE001
                pass
    return 0


def _follow_rip_load(pm: pymem.Pymem, fn: int, max_scan: int = 0x120) -> list[int]:
    try:
        b = pm.read_bytes(fn, max_scan)
    except Exception:  # noqa: BLE001
        return []
    hits: list[int] = []
    i = 0
    while i < len(b) - 6:
        if b[i] in (0x48, 0x4C) and b[i + 1] == 0x8B and b[i + 2] in (0x05, 0x0D, 0x1D):
            rel = struct.unpack_from("<i", b, i + 3)[0]
            hits.append(fn + i + 7 + rel)
            i += 7
            continue
        i += 1
    return hits


def get_source2_client_via_interface_reg(pm: pymem.Pymem) -> int:
    """InterfaceRegs walk — không hijack / không gọi CreateFn."""
    client = _module_base(pm, "client.dll")
    if not client:
        return 0
    create = _remote_export(pm, client, "CreateInterface")
    if create:
        for glob_addr in _follow_rip_load(pm, create):
            try:
                head = _u64(pm, glob_addr)
            except Exception:  # noqa: BLE001
                continue
            cur = head
            for _ in range(256):
                if not cur or cur < 0x10000:
                    break
                try:
                    create_fn = _u64(pm, cur)
                    name_ptr = _u64(pm, cur + 8)
                    nxt = _u64(pm, cur + 16)
                    name = pm.read_bytes(name_ptr, 32).split(b"\x00", 1)[0]
                except Exception:  # noqa: BLE001
                    break
                if name == b"Source2Client002":
                    iface = _try_resolve_create_fn(pm, create_fn)
                    if iface:
                        app_log.info(
                            f"VMT: Source2Client002 @ 0x{iface:X} (InterfaceRegs, no call)"
                        )
                        return iface
                    app_log.warn(f"VMT: CreateFn=0x{create_fn:X} chưa parse singleton")
                cur = nxt

    base, size = _client_module(pm)
    if not base:
        return 0
    name_addrs: list[int] = []
    chunk = 0x200000
    for off in range(0, size, chunk):
        n = min(chunk + len(_IFACE_NAME), size - off)
        try:
            blob = pm.read_bytes(base + off, n)
        except Exception:  # noqa: BLE001
            continue
        name_addrs.extend(_find_bytes(blob, _IFACE_NAME, base + off))
    name_set = set(name_addrs)
    for off in range(0, size - 8, 0x100000):
        n = min(0x100000, size - off)
        try:
            blob = pm.read_bytes(base + off, n)
        except Exception:  # noqa: BLE001
            continue
        for i in range(0, len(blob) - 7, 8):
            val = struct.unpack_from("<Q", blob, i)[0]
            if val not in name_set:
                continue
            reg = base + off + i - 8
            if reg < base:
                continue
            try:
                create_fn = _u64(pm, reg)
                name_ptr = _u64(pm, reg + 8)
            except Exception:  # noqa: BLE001
                continue
            if name_ptr not in name_set:
                continue
            iface = _try_resolve_create_fn(pm, create_fn)
            if iface:
                app_log.info(f"VMT: Source2Client002 @ 0x{iface:X} (name scan)")
                return iface
    return 0


def get_source2_client_via_fsn_vtable(pm: pymem.Pymem, fsn: int) -> tuple[int, int]:
    """Tìm object có VMT[index]==FSN — chỉ memory."""
    base, size = _client_module(pm)
    if not base or not fsn:
        return 0, -1

    fsn_b = struct.pack("<Q", fsn)
    slot_hits: list[int] = []
    chunk = 0x200000
    for off in range(0, size, chunk):
        n = min(chunk + 8, size - off)
        try:
            blob = pm.read_bytes(base + off, n)
        except Exception:  # noqa: BLE001
            continue
        start = 0
        while True:
            i = blob.find(fsn_b, start)
            if i < 0:
                break
            if (i % 8) == 0:
                slot_hits.append(base + off + i)
            start = i + 8

    prefer_idx = (36, 37, 31, 35, 38, 39, 40, 34)
    uniq: list[tuple[int, int]] = []
    seen: set[int] = set()
    for slot in slot_hits:
        found = False
        for idx in prefer_idx:
            vtable = slot - idx * 8
            if vtable < base or vtable >= base + size:
                continue
            try:
                if _u64(pm, vtable + idx * 8) != fsn:
                    continue
            except Exception:  # noqa: BLE001
                continue
            if vtable not in seen:
                seen.add(vtable)
                uniq.append((vtable, idx))
            found = True
            break
        if found:
            continue
        for idx in range(80):
            vtable = slot - idx * 8
            if vtable < base:
                break
            try:
                if _u64(pm, vtable + idx * 8) != fsn:
                    continue
            except Exception:  # noqa: BLE001
                break
            if vtable not in seen:
                seen.add(vtable)
                uniq.append((vtable, idx))
            break

    app_log.info(f"VMT: {len(uniq)} vtable ứng viên chứa FSN")
    for vtable, index in uniq:
        vt_b = struct.pack("<Q", vtable)
        for off in range(0, size, chunk):
            n = min(chunk + 8, size - off)
            try:
                blob = pm.read_bytes(base + off, n)
            except Exception:  # noqa: BLE001
                continue
            start = 0
            while True:
                i = blob.find(vt_b, start)
                if i < 0:
                    break
                if (i % 8) == 0:
                    iface = base + off + i
                    try:
                        if _u64(pm, iface) == vtable and _u64(pm, vtable + index * 8) == fsn:
                            app_log.info(
                                f"VMT: Source2Client @ 0x{iface:X} via FSN vt "
                                f"idx={index}"
                            )
                            return iface, index
                    except Exception:  # noqa: BLE001
                        pass
                start = i + 8
    return 0, -1


def get_source2_client(pm: pymem.Pymem, fsn: int = 0) -> tuple[int, int]:
    iface = get_source2_client_via_interface_reg(pm)
    if iface:
        return iface, -1
    if fsn:
        return get_source2_client_via_fsn_vtable(pm, fsn)
    app_log.error("VMT: không lấy được Source2Client002 (no hijack)")
    return 0, -1


def find_vmt_index(pm: pymem.Pymem, iface: int, fn_addr: int) -> int:
    vtable = _u64(pm, iface)
    if not vtable:
        return -1
    for i in range(_VMT_COPY):
        try:
            if _u64(pm, vtable + i * 8) == fn_addr:
                app_log.info(f"VMT: FrameStageNotify index={i}")
                return i
        except Exception:  # noqa: BLE001
            break
    app_log.error("VMT: FSN không có trong VMT")
    return -1


def _count_vmt(pm: pymem.Pymem, vtable: int) -> int:
    """Đếm slot đến khi pointer không còn trong module thực thi hợp lệ."""
    client_base, client_size = _client_module(pm)
    n = 0
    for i in range(_VMT_COPY):
        try:
            fn = _u64(pm, vtable + i * 8)
        except Exception:  # noqa: BLE001
            break
        if not fn:
            break
        if client_base and not (client_base <= fn < client_base + client_size):
            # Một số slot có thể trỏ module khác — vẫn giữ nếu > 0x10000
            if fn < 0x10000:
                break
        n = i + 1
    return max(n, 64)


def install_fsn_vmt(pm: pymem.Pymem, dll_base: int, dll_path: str) -> bool:
    if not dll_base:
        return False

    detour_rva = pe_export_rva(dll_path, "SkinHook_FrameStageNotify")
    orig_rva = pe_export_rva(dll_path, "g_export_fsn_orig")
    if not detour_rva or not orig_rva:
        app_log.error("VMT: thiếu export — rebuild skinhook_v4.dll")
        return False

    detour = dll_base + detour_rva
    # Sanity: detour phải đọc được
    try:
        pro = pm.read_bytes(detour, 4)
    except Exception as exc:  # noqa: BLE001
        app_log.error(f"VMT: detour không đọc được: {exc}")
        return False
    app_log.info(f"VMT: detour bytes {pro.hex()}")

    fsn = find_frame_stage_notify(pm)
    if not fsn:
        return False

    iface, idx_hint = get_source2_client(pm, fsn)
    if not iface:
        return False

    index = idx_hint if idx_hint >= 0 else find_vmt_index(pm, iface, fsn)
    if index < 0:
        index = find_vmt_index(pm, iface, fsn)
    if index < 0:
        return False

    vtable = _u64(pm, iface)
    if _u64(pm, vtable + index * 8) != fsn:
        app_log.error("VMT: slot không khớp FSN")
        return False

    count = _count_vmt(pm, vtable)
    count = min(max(count, index + 8), _VMT_COPY)
    app_log.info(f"VMT: copy {count} slots (idx={index})")

    raw = pm.read_bytes(vtable, count * 8)
    shadow_local = bytearray(raw)
    struct.pack_into("<Q", shadow_local, index * 8, detour)

    shadow = _kernel32.VirtualAllocEx(
        pm.process_handle, None, len(shadow_local), MEM_COMMIT | MEM_RESERVE, PAGE_READWRITE,
    )
    if not shadow:
        app_log.error("VMT: VirtualAllocEx shadow fail")
        return False
    shadow = int(shadow)
    pm.write_bytes(shadow, bytes(shadow_local), len(shadow_local))
    pm.write_bytes(dll_base + orig_rva, struct.pack("<Q", fsn), 8)

    # Verify orig slot
    got = _u64(pm, dll_base + orig_rva)
    if got != fsn:
        app_log.error(f"VMT: ghi g_export_fsn_orig fail got=0x{got:X}")
        return False

    old = wintypes.DWORD(0)
    _kernel32.VirtualProtectEx(
        pm.process_handle, ctypes.c_void_p(iface), 8, PAGE_EXECUTE_READWRITE, ctypes.byref(old),
    )
    pm.write_bytes(iface, struct.pack("<Q", shadow), 8)
    _kernel32.VirtualProtectEx(
        pm.process_handle, ctypes.c_void_p(iface), 8, old.value, ctypes.byref(old),
    )

    if _u64(pm, iface) != shadow:
        app_log.error("VMT: swap vptr fail")
        return False

    app_log.info(
        f"VMT: OK idx={index} detour=0x{detour:X} orig=0x{fsn:X} "
        f"shadow=0x{shadow:X} iface=0x{iface:X} slots={count}"
    )
    return True
