"""Manual-map PE DLL vào cs2.exe — bypass hook LoadLibraryW.

Chỉ map image (relocs + imports). Không DllMain / không CreateThread.
VMT FrameStageNotify do vmt_install.py gắn từ ngoài bằng pattern đúng address.
"""

from __future__ import annotations

import ctypes
import struct
from ctypes import wintypes

import pymem

import app_log

_kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
_kernel32.VirtualAllocEx.restype = wintypes.LPVOID
_kernel32.VirtualAllocEx.argtypes = [
    wintypes.HANDLE, wintypes.LPVOID, ctypes.c_size_t, wintypes.DWORD, wintypes.DWORD,
]
_kernel32.GetModuleHandleW.restype = wintypes.HMODULE
_kernel32.GetModuleHandleW.argtypes = [wintypes.LPCWSTR]
_kernel32.GetProcAddress.restype = wintypes.LPVOID
_kernel32.GetProcAddress.argtypes = [wintypes.HMODULE, wintypes.LPCSTR]
_kernel32.WriteProcessMemory.restype = wintypes.BOOL
_kernel32.WriteProcessMemory.argtypes = [
    wintypes.HANDLE, wintypes.LPVOID, wintypes.LPCVOID, ctypes.c_size_t, ctypes.POINTER(ctypes.c_size_t),
]
_kernel32.VirtualProtectEx.restype = wintypes.BOOL
_kernel32.VirtualProtectEx.argtypes = [
    wintypes.HANDLE, wintypes.LPVOID, ctypes.c_size_t, wintypes.DWORD, wintypes.LPDWORD,
]
_kernel32.VirtualFreeEx.restype = wintypes.BOOL
_kernel32.VirtualFreeEx.argtypes = [wintypes.HANDLE, wintypes.LPVOID, ctypes.c_size_t, wintypes.DWORD]
_kernel32.CreateRemoteThread.restype = wintypes.HANDLE
_kernel32.CreateRemoteThread.argtypes = [
    wintypes.HANDLE, wintypes.LPVOID, ctypes.c_size_t, wintypes.LPVOID,
    wintypes.LPVOID, wintypes.DWORD, wintypes.LPVOID,
]
_kernel32.WaitForSingleObject.argtypes = [wintypes.HANDLE, wintypes.DWORD]
_kernel32.GetExitCodeThread.argtypes = [wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD)]
_kernel32.CloseHandle.argtypes = [wintypes.HANDLE]

MEM_COMMIT = 0x1000
MEM_RESERVE = 0x2000
MEM_RELEASE = 0x8000
PAGE_EXECUTE_READWRITE = 0x40
PAGE_READWRITE = 0x04
IMAGE_REL_BASED_DIR64 = 10
_HOOK_PATCH_LEN = 16


def _u16(b: bytes, o: int) -> int:
    return struct.unpack_from("<H", b, o)[0]


def _u32(b: bytes, o: int) -> int:
    return struct.unpack_from("<I", b, o)[0]


def _u64(b: bytes, o: int) -> int:
    return struct.unpack_from("<Q", b, o)[0]


def _module_base(pm: pymem.Pymem, name: str) -> int:
    for m in pm.list_modules():
        if m.name.lower() == name.lower():
            return int(m.lpBaseOfDll)
    return 0


def _read_remote(pm: pymem.Pymem, addr: int, size: int) -> bytes:
    return pm.read_bytes(addr, size)


def _pe_export_dir(pm: pymem.Pymem, module_base: int) -> tuple[int, int, bytes] | None:
    try:
        dos = _read_remote(pm, module_base, 0x40)
        e_lfanew = _u32(dos, 0x3C)
        nt = _read_remote(pm, module_base + e_lfanew, 0x200)
        export_rva = _u32(nt, 0x88)
        export_sz = _u32(nt, 0x8C)
        if not export_rva:
            return None
        exp = _read_remote(pm, module_base + export_rva, 0x28)
        return export_rva, export_sz, exp
    except Exception:  # noqa: BLE001
        return None


def _resolve_forward(pm: pymem.Pymem, module_base: int, func_rva: int, export_rva: int, export_sz: int) -> int:
    if not (export_rva <= func_rva < export_rva + export_sz):
        return module_base + func_rva
    fwd = _read_remote(pm, module_base + func_rva, 128).split(b"\x00", 1)[0].decode("ascii", errors="ignore")
    if "." not in fwd:
        return 0
    dll_name, sym = fwd.split(".", 1)
    if not dll_name.lower().endswith(".dll"):
        dll_name += ".dll"
    target_base = _module_base(pm, dll_name)
    if not target_base:
        return 0
    if sym.startswith("#"):
        try:
            return _remote_export_ordinal(pm, target_base, int(sym[1:]))
        except ValueError:
            return 0
    return _remote_export(pm, target_base, sym)


def _remote_export_ordinal(pm: pymem.Pymem, module_base: int, ordinal: int) -> int:
    info = _pe_export_dir(pm, module_base)
    if not info:
        return 0
    export_rva, export_sz, exp = info
    base_ord = _u32(exp, 0x10)
    num_funcs = _u32(exp, 0x14)
    addr_table = module_base + _u32(exp, 0x1C)
    idx = ordinal - base_ord
    if idx < 0 or idx >= num_funcs:
        return 0
    func_rva = _u32(_read_remote(pm, addr_table + idx * 4, 4), 0)
    return _resolve_forward(pm, module_base, func_rva, export_rva, export_sz)


def _remote_export(pm: pymem.Pymem, module_base: int, export_name: str) -> int:
    info = _pe_export_dir(pm, module_base)
    if not info:
        return 0
    export_rva, export_sz, exp = info
    num_names = _u32(exp, 0x18)
    addr_table = module_base + _u32(exp, 0x1C)
    name_table = module_base + _u32(exp, 0x20)
    ord_table = module_base + _u32(exp, 0x24)
    name_bytes = export_name.encode("ascii")
    try:
        for i in range(num_names):
            name_rva = _u32(_read_remote(pm, name_table + i * 4, 4), 0)
            nm = _read_remote(pm, module_base + name_rva, len(name_bytes) + 1)
            if nm.split(b"\x00", 1)[0] != name_bytes:
                continue
            ord_i = _u16(_read_remote(pm, ord_table + i * 2, 2), 0)
            func_rva = _u32(_read_remote(pm, addr_table + ord_i * 4, 4), 0)
            return _resolve_forward(pm, module_base, func_rva, export_rva, export_sz)
    except Exception:  # noqa: BLE001
        pass
    return 0


def _resolve_module_base(pm: pymem.Pymem, dll_name: str) -> int:
    base = _module_base(pm, dll_name)
    if base:
        return base
    low = dll_name.lower()
    if low.startswith("api-ms-win-crt") or low.startswith("api-ms-win-core"):
        for fb in ("ucrtbase.dll", "msvcrt.dll", "vcruntime140.dll", "vcruntime140_1.dll"):
            base = _module_base(pm, fb)
            if base:
                app_log.info(f"ManualMap: {dll_name} → {fb}")
                return base
    return 0


def _local_sys_export(pm: pymem.Pymem, dll_name: str, fn_name: str) -> int:
    _SYS = frozenset({
        "kernel32.dll", "ntdll.dll", "user32.dll", "msvcrt.dll",
        "advapi32.dll", "ucrtbase.dll",
    })
    low = dll_name.lower()
    if low.startswith("api-ms-win-crt"):
        for fb in ("ucrtbase.dll", "msvcrt.dll"):
            fn = _local_sys_export(pm, fb, fn_name)
            if fn:
                return fn
        return 0
    if low not in _SYS:
        return 0
    remote_base = _module_base(pm, dll_name)
    if not remote_base:
        return 0
    local_mod = _kernel32.GetModuleHandleW(dll_name)
    if not local_mod or int(local_mod) != remote_base:
        return 0
    fn = _kernel32.GetProcAddress(wintypes.HMODULE(local_mod), fn_name.encode("ascii"))
    return int(fn) if fn else 0


def _build_image(file_data: bytes) -> tuple[bytearray, int, int, int]:
    if file_data[:2] != b"MZ":
        raise ValueError("Not a PE file")
    e_lfanew = _u32(file_data, 0x3C)
    if file_data[e_lfanew:e_lfanew + 4] != b"PE\x00\x00":
        raise ValueError("Invalid PE signature")
    opt = e_lfanew + 0x18
    magic = _u16(file_data, opt)
    if magic != 0x20B:
        raise ValueError("Only PE32+ supported")
    size_of_image = _u32(file_data, opt + 0x38)
    headers_size = _u32(file_data, opt + 0x3C)
    entry_rva = _u32(file_data, opt + 0x10)
    image_base = _u64(file_data, opt + 0x18)
    num_sections = _u16(file_data, e_lfanew + 0x6)
    size_opt = _u16(file_data, e_lfanew + 0x14)
    sec_off = e_lfanew + 0x18 + size_opt

    image = bytearray(size_of_image)
    image[:headers_size] = file_data[:headers_size]
    for i in range(num_sections):
        sh = sec_off + i * 0x28
        virt_addr = _u32(file_data, sh + 0x0C)
        raw_size = _u32(file_data, sh + 0x10)
        raw_ptr = _u32(file_data, sh + 0x14)
        if raw_size:
            chunk = file_data[raw_ptr:raw_ptr + raw_size]
            image[virt_addr:virt_addr + len(chunk)] = chunk
    return image, size_of_image, entry_rva, image_base


def _apply_relocs(image: bytearray, opt_off: int, delta: int) -> None:
    reloc_rva = _u32(image, opt_off + 0x70 + 5 * 8)
    reloc_sz = _u32(image, opt_off + 0x70 + 5 * 8 + 4)
    if not reloc_rva or not reloc_sz:
        return
    off = reloc_rva
    end = reloc_rva + reloc_sz
    while off < end:
        page_rva = _u32(image, off)
        block_sz = _u32(image, off + 4)
        if block_sz == 0:
            break
        count = (block_sz - 8) // 2
        for i in range(count):
            entry = _u16(image, off + 8 + i * 2)
            typ = entry >> 12
            rel_off = entry & 0xFFF
            if typ == IMAGE_REL_BASED_DIR64:
                patch = page_rva + rel_off
                val = _u64(image, patch)
                struct.pack_into("<Q", image, patch, (val + delta) & 0xFFFFFFFFFFFFFFFF)
        off += block_sz


def _resolve_imports(pm: pymem.Pymem, image: bytearray, opt_off: int, remote_base: int) -> bool:
    del remote_base
    import_rva = _u32(image, opt_off + 0x70 + 1 * 8)
    import_sz = _u32(image, opt_off + 0x70 + 1 * 8 + 4)
    if not import_rva or not import_sz:
        return True
    off = import_rva
    while True:
        orig_thunk = _u32(image, off + 0x0)
        name_rva = _u32(image, off + 0xC)
        first_thunk = _u32(image, off + 0x10)
        if orig_thunk == 0 and name_rva == 0 and first_thunk == 0:
            break
        dll_name = bytes(image[name_rva:name_rva + 64]).split(b"\x00", 1)[0].decode("ascii", errors="ignore")
        mod_base = _resolve_module_base(pm, dll_name)
        if not mod_base:
            app_log.warn(f"ManualMap: module {dll_name} chưa load trong cs2")
            return False
        lookup = orig_thunk if orig_thunk else first_thunk
        thunk_i = 0
        while True:
            thunk_off = lookup + thunk_i * 8
            entry = _u64(image, thunk_off)
            if entry == 0:
                break
            if entry & (1 << 63):
                ord_val = entry & 0xFFFF
                fn = _remote_export_ordinal(pm, mod_base, ord_val)
                fn_name = f"#{ord_val}"
            else:
                hint_name_off = entry + 2
                fn_name = bytes(image[hint_name_off:hint_name_off + 64]).split(b"\x00", 1)[0].decode("ascii")
                fn = _remote_export(pm, mod_base, fn_name)
                if not fn:
                    fn = _local_sys_export(pm, dll_name, fn_name)
                if not fn and dll_name.lower().startswith("api-ms-win-crt"):
                    for fb in ("ucrtbase.dll", "msvcrt.dll"):
                        fb_base = _module_base(pm, fb)
                        if fb_base:
                            fn = _remote_export(pm, fb_base, fn_name)
                            if fn:
                                break
            if not fn:
                app_log.warn(f"ManualMap: export fail {dll_name}!{fn_name if not entry & (1 << 63) else entry}")
                return False
            iat_off = first_thunk + thunk_i * 8
            struct.pack_into("<Q", image, iat_off, fn)
            thunk_i += 1
        off += 0x14
    return True


def _free_remote(pm: pymem.Pymem, addr: int) -> None:
    if addr:
        _kernel32.VirtualFreeEx(pm.process_handle, ctypes.c_void_p(addr), 0, MEM_RELEASE)


def _protect_write(pm: pymem.Pymem, addr: int, data: bytes) -> bool:
    proc = pm.process_handle
    old = wintypes.DWORD(0)
    if not _kernel32.VirtualProtectEx(
        proc, ctypes.c_void_p(addr), len(data), PAGE_EXECUTE_READWRITE, ctypes.byref(old),
    ):
        return False
    try:
        pm.write_bytes(addr, data, len(data))
        return True
    finally:
        _kernel32.VirtualProtectEx(
            proc, ctypes.c_void_p(addr), len(data), old.value, ctypes.byref(old),
        )


def _clean_export_bytes(remote_mod: int, mod_name: str, export_name: str) -> bytes | None:
    local_mod = int(_kernel32.GetModuleHandleW(mod_name) or 0)
    if not local_mod or local_mod != remote_mod:
        return None
    local_fn = int(
        _kernel32.GetProcAddress(wintypes.HMODULE(local_mod), export_name.encode("ascii")) or 0
    )
    if not local_fn:
        return None
    return bytes(ctypes.string_at(local_fn, _HOOK_PATCH_LEN))


class _TempUnhook:
    """Tạm restore bytes sạch trên API bị cs2 inline-hook, rồi trả lại."""

    def __init__(self, pm: pymem.Pymem, targets: list[tuple[str, str]]) -> None:
        self.pm = pm
        self.targets = targets
        self.applied: list[tuple[str, int, bytes]] = []

    def __enter__(self) -> "_TempUnhook":
        for mod_name, export in self.targets:
            base = _module_base(self.pm, mod_name)
            if not base:
                continue
            addr = _remote_export(self.pm, base, export)
            if not addr:
                continue
            hooked = self.pm.read_bytes(addr, _HOOK_PATCH_LEN)
            clean = _clean_export_bytes(base, mod_name, export)
            if clean is None or clean == hooked:
                continue
            app_log.info(f"ManualMap: tạm unhook {mod_name}!{export}")
            if not _protect_write(self.pm, addr, clean):
                raise RuntimeError(f"unhook fail {export}")
            self.applied.append((export, addr, hooked))
        return self

    def __exit__(self, *exc: object) -> None:
        for export, addr, hooked in reversed(self.applied):
            if _protect_write(self.pm, addr, hooked):
                app_log.info(f"ManualMap: restore hook {export}")
            else:
                app_log.warn(f"ManualMap: restore hook {export} thất bại")


def _make_mem_adapter(pm: pymem.Pymem):
    from memory import Memory

    mem = Memory.__new__(Memory)
    mem.pm = pm
    mem.client_base = _module_base(pm, "client.dll") or 0
    mem._vq_cache = {}
    return mem


def _call_dllmain_hijack(pm: pymem.Pymem, entry: int, module_base: int, timeout: float = 15.0) -> bool:
    """DllMain trên game thread có sẵn — không tạo thread mới."""
    from game_thread import GameThreadCaller

    if not entry or not module_base:
        return False
    app_log.info("ManualMap: DllMain via game-thread hijack (no CreateThread)")
    caller = GameThreadCaller(_make_mem_adapter(pm))
    return caller.call_3(entry, module_base, 1, 0, timeout=timeout)


def _call_dllmain_crt_unhook(pm: pymem.Pymem, entry: int, module_base: int, timeout_ms: int = 30000) -> bool:
    """CreateRemoteThread one-shot + tạm bypass hook NtCreateThreadEx / thread notify."""
    proc = pm.process_handle
    sc = _kernel32.VirtualAllocEx(
        proc, None, 0x100, MEM_COMMIT | MEM_RESERVE, PAGE_EXECUTE_READWRITE,
    )
    if not sc:
        app_log.error("ManualMap: alloc shellcode fail")
        return False
    sc = int(sc)

    code = bytearray()
    code += b"\x48\x83\xEC\x28"
    code += b"\x48\xB9" + struct.pack("<Q", module_base)
    code += b"\xBA\x01\x00\x00\x00"
    code += b"\x4D\x31\xC0"
    code += b"\x48\xB8" + struct.pack("<Q", entry)
    code += b"\xFF\xD0"
    code += b"\x48\x83\xC4\x28"
    code += b"\xC3"

    pm.write_bytes(sc, bytes(code), len(code))
    app_log.info("ManualMap: DllMain via CRT + unhook NtCreateThreadEx")
    try:
        with _TempUnhook(pm, [
            ("ntdll.dll", "NtCreateThreadEx"),
            ("ntdll.dll", "NtCreateThread"),
            ("kernel32.dll", "CreateRemoteThread"),
            ("kernel32.dll", "CreateRemoteThreadEx"),
        ]):
            th = _kernel32.CreateRemoteThread(proc, None, 0, ctypes.c_void_p(sc), None, 0, None)
            if not th:
                app_log.error("ManualMap: CreateRemoteThread fail")
                return False
            wait = _kernel32.WaitForSingleObject(th, timeout_ms)
            _kernel32.CloseHandle(th)
            if wait != 0:
                app_log.warn("ManualMap: CRT DllMain timeout — giữ image")
                return False
            return True
    except Exception as exc:  # noqa: BLE001
        app_log.error(f"ManualMap: CRT+unhook lỗi: {exc}")
        return False
    finally:
        _free_remote(pm, sc)


def _map_image(pm: pymem.Pymem, dll_path: str) -> tuple[int, int]:
    """Map PE vào cs2. Trả (remote_base, entry) hoặc (0, 0). Không gọi DllMain."""
    with open(dll_path, "rb") as f:
        data = f.read()

    image, size, entry_rva, preferred = _build_image(data)
    e_lfanew = _u32(data, 0x3C)
    opt_off = e_lfanew + 0x18

    proc = pm.process_handle
    remote_base = _kernel32.VirtualAllocEx(
        proc, None, size, MEM_COMMIT | MEM_RESERVE, PAGE_EXECUTE_READWRITE,
    )
    if not remote_base:
        app_log.error("ManualMap: VirtualAllocEx fail")
        return 0, 0
    remote_base = int(remote_base)
    delta = remote_base - preferred
    if delta:
        _apply_relocs(image, opt_off, delta)
    struct.pack_into("<Q", image, opt_off + 0x18, remote_base)

    if not _resolve_imports(pm, image, opt_off, remote_base):
        _free_remote(pm, remote_base)
        return 0, 0

    written = ctypes.c_size_t(0)
    if not _kernel32.WriteProcessMemory(
        proc, ctypes.c_void_p(remote_base), bytes(image), len(image), ctypes.byref(written),
    ):
        app_log.error("ManualMap: WriteProcessMemory fail")
        _free_remote(pm, remote_base)
        return 0, 0

    return remote_base, remote_base + entry_rva


def _rva_to_off(data: bytes, rva: int) -> int:
    """PE RVA → file offset."""
    e_lfanew = _u32(data, 0x3C)
    num_sections = _u16(data, e_lfanew + 0x6)
    size_opt = _u16(data, e_lfanew + 0x14)
    sec_off = e_lfanew + 0x18 + size_opt
    for i in range(num_sections):
        sh = sec_off + i * 0x28
        virt = _u32(data, sh + 0x0C)
        vsz = _u32(data, sh + 0x08)
        raw_sz = _u32(data, sh + 0x10)
        raw_ptr = _u32(data, sh + 0x14)
        span = max(vsz, raw_sz)
        if virt <= rva < virt + span:
            return raw_ptr + (rva - virt)
    return 0


def pe_export_rva(dll_path: str, export_name: str) -> int:
    """RVA của export từ file PE trên disk (không cần load)."""
    with open(dll_path, "rb") as f:
        data = f.read()
    if data[:2] != b"MZ":
        return 0
    e_lfanew = _u32(data, 0x3C)
    export_rva = _u32(data, e_lfanew + 0x18 + 0x70)
    if not export_rva:
        return 0
    exp_off = _rva_to_off(data, export_rva)
    if not exp_off:
        return 0
    num_names = _u32(data, exp_off + 0x18)
    addr_table_rva = _u32(data, exp_off + 0x1C)
    name_table_rva = _u32(data, exp_off + 0x20)
    ord_table_rva = _u32(data, exp_off + 0x24)
    addr_table = _rva_to_off(data, addr_table_rva)
    name_table = _rva_to_off(data, name_table_rva)
    ord_table = _rva_to_off(data, ord_table_rva)
    if not addr_table or not name_table or not ord_table:
        return 0
    want = export_name.encode("ascii")
    for i in range(num_names):
        name_rva = _u32(data, name_table + i * 4)
        name_off = _rva_to_off(data, name_rva)
        if not name_off:
            continue
        end = data.find(b"\x00", name_off, name_off + 128)
        nm = data[name_off:end if end >= 0 else name_off + 64]
        if nm != want:
            continue
        ord_i = _u16(data, ord_table + i * 2)
        return _u32(data, addr_table + ord_i * 4)
    return 0


def manual_map(pm: pymem.Pymem, dll_path: str) -> int:
    """Chỉ map PE vào cs2 — KHÔNG gọi DllMain / KHÔNG tạo thread.

    VMT FrameStageNotify do vmt_install.install_fsn_vmt gắn từ ngoài (pattern đúng).
    """
    remote_base, entry = _map_image(pm, dll_path)
    del entry
    if not remote_base:
        return 0
    app_log.info(f"ManualMap: image OK base=0x{remote_base:X} (no DllMain / no thread)")
    return remote_base


def manual_map_kernel(pm: pymem.Pymem, dll_path: str) -> int:
    """Manual-map qua SkinHookK.sys (Ring 0 alloc/write) — bypass hook usermode WPM/VAE."""
    from kernel_client import SKINHOOKK_COPY_MAX, get_kernel, kernel_ready

    if not kernel_ready():
        return 0

    k = get_kernel()
    pid = int(pm.process_id)

    with open(dll_path, "rb") as f:
        data = f.read()
    image, size, entry_rva, preferred = _build_image(data)
    e_lfanew = _u32(data, 0x3C)
    opt_off = e_lfanew + 0x18

    remote_base = k.alloc(pid, size, PAGE_EXECUTE_READWRITE)
    if not remote_base:
        app_log.error("ManualMapK: kernel alloc fail")
        return 0

    delta = remote_base - preferred
    if delta:
        _apply_relocs(image, opt_off, delta)
    struct.pack_into("<Q", image, opt_off + 0x18, remote_base)

    if not _resolve_imports(pm, image, opt_off, remote_base):
        k_free = getattr(k, "free", None)
        app_log.error("ManualMapK: imports fail")
        return 0

    blob = bytes(image)
    off = 0
    while off < len(blob):
        chunk = blob[off:off + SKINHOOKK_COPY_MAX]
        if not k.write(pid, remote_base + off, chunk):
            app_log.error(f"ManualMapK: write fail @+0x{off:X}")
            return 0
        off += len(chunk)

    del entry_rva
    app_log.info(f"ManualMapK: OK base=0x{remote_base:X} (Ring 0, no CreateThread)")
    return remote_base
