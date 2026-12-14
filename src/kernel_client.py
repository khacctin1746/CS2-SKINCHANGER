"""User-mode client cho SkinHookK.sys (Ring 0 IOCTL).

Bypass hook usermode trên ReadProcessMemory / WriteProcessMemory / VirtualAllocEx
bằng cách đi qua MmCopyVirtualMemory / ZwAllocateVirtualMemory trong kernel.
"""

from __future__ import annotations

import ctypes
import struct
from ctypes import wintypes
from pathlib import Path

import app_log
from app_paths import native_dir

# Mirror native/kernel/shared_ioctl.h
FILE_DEVICE_UNKNOWN = 0x00000022
METHOD_BUFFERED = 0
FILE_ANY_ACCESS = 0


def _ctl_code(device_type: int, function: int, method: int, access: int) -> int:
    return (device_type << 16) | (access << 14) | (function << 2) | method


IOCTL_PING = _ctl_code(FILE_DEVICE_UNKNOWN, 0x8000 + 0, METHOD_BUFFERED, FILE_ANY_ACCESS)
IOCTL_COPY = _ctl_code(FILE_DEVICE_UNKNOWN, 0x8000 + 1, METHOD_BUFFERED, FILE_ANY_ACCESS)
IOCTL_ALLOC = _ctl_code(FILE_DEVICE_UNKNOWN, 0x8000 + 2, METHOD_BUFFERED, FILE_ANY_ACCESS)
IOCTL_FREE = _ctl_code(FILE_DEVICE_UNKNOWN, 0x8000 + 3, METHOD_BUFFERED, FILE_ANY_ACCESS)
IOCTL_PROTECT = _ctl_code(FILE_DEVICE_UNKNOWN, 0x8000 + 4, METHOD_BUFFERED, FILE_ANY_ACCESS)
IOCTL_GET_MODULE = _ctl_code(FILE_DEVICE_UNKNOWN, 0x8000 + 5, METHOD_BUFFERED, FILE_ANY_ACCESS)

SKINHOOKK_MAGIC = 0x534B484B
SKINHOOKK_VERSION = 1
SKINHOOKK_COPY_MAX = 0x10000
USER_PATH = r"\\.\SkinHookK"

GENERIC_READ = 0x80000000
GENERIC_WRITE = 0x40000000
OPEN_EXISTING = 3
FILE_ATTRIBUTE_NORMAL = 0x80
INVALID_HANDLE_VALUE = ctypes.c_void_p(-1).value

PAGE_EXECUTE_READWRITE = 0x40
PAGE_READWRITE = 0x04

_kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
_kernel32.CreateFileW.restype = wintypes.HANDLE
_kernel32.CreateFileW.argtypes = [
    wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, wintypes.LPVOID,
    wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE,
]
_kernel32.DeviceIoControl.restype = wintypes.BOOL
_kernel32.DeviceIoControl.argtypes = [
    wintypes.HANDLE, wintypes.DWORD, wintypes.LPVOID, wintypes.DWORD,
    wintypes.LPVOID, wintypes.DWORD, ctypes.POINTER(wintypes.DWORD), wintypes.LPVOID,
]
_kernel32.CloseHandle.argtypes = [wintypes.HANDLE]


class KernelClient:
    def __init__(self) -> None:
        self._h: int | None = None

    @staticmethod
    def sys_path() -> Path:
        return native_dir() / "bin" / "SkinHookK.sys"

    def available(self) -> bool:
        return self.sys_path().is_file() or self.ping()

    def open(self) -> bool:
        if self._h:
            return True
        h = _kernel32.CreateFileW(
            USER_PATH, GENERIC_READ | GENERIC_WRITE, 0, None,
            OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, None,
        )
        if h == INVALID_HANDLE_VALUE or not h:
            return False
        self._h = int(h)
        return True

    def close(self) -> None:
        if self._h:
            _kernel32.CloseHandle(wintypes.HANDLE(self._h))
            self._h = None

    def _ioctl(self, code: int, buf: ctypes.Array | ctypes.Structure) -> bool:
        if not self._h and not self.open():
            return False
        ret = wintypes.DWORD(0)
        ok = _kernel32.DeviceIoControl(
            wintypes.HANDLE(self._h), code,
            ctypes.byref(buf), ctypes.sizeof(buf),
            ctypes.byref(buf), ctypes.sizeof(buf),
            ctypes.byref(ret), None,
        )
        return bool(ok)

    def ping(self) -> bool:
        class Ping(ctypes.Structure):
            _fields_ = [("magic", ctypes.c_uint32), ("version", ctypes.c_uint32)]

        if not self.open():
            return False
        p = Ping(0, 0)
        if not self._ioctl(IOCTL_PING, p):
            return False
        return int(p.magic) == SKINHOOKK_MAGIC

    def copy(self, pid: int, address: int, data: bytes, write: bool) -> bytes | bool:
        n = len(data)
        if n == 0 or n > SKINHOOKK_COPY_MAX:
            return b"" if not write else False
        # SKINHOOKK_COPY: pid,u64 addr,u64 size,u32 write,u32 status, pad?, data@32
        hdr = struct.pack("<QQQII", pid & 0xFFFFFFFFFFFFFFFF, address & 0xFFFFFFFFFFFFFFFF, n, 1 if write else 0, 0)
        # Ensure data starts at offset 32 (pack 8 on two trailing uint32 — already 32).
        assert len(hdr) == 32
        raw = bytearray(hdr + data)
        buf = (ctypes.c_ubyte * len(raw)).from_buffer(raw)
        if not self._h and not self.open():
            return b"" if not write else False
        ret = wintypes.DWORD(0)
        ok = _kernel32.DeviceIoControl(
            wintypes.HANDLE(self._h), IOCTL_COPY,
            buf, len(raw), buf, len(raw), ctypes.byref(ret), None,
        )
        if not ok:
            return b"" if not write else False
        status = struct.unpack_from("<I", raw, 28)[0]
        if status != 0:
            app_log.warn(f"Kernel: COPY status=0x{status:X}")
            return b"" if not write else False
        if write:
            return True
        return bytes(raw[32:32 + n])

    def read(self, pid: int, address: int, size: int) -> bytes:
        return self.copy(pid, address, b"\x00" * size, write=False)  # type: ignore[return-value]

    def write(self, pid: int, address: int, data: bytes) -> bool:
        return bool(self.copy(pid, address, data, write=True))

    def alloc(self, pid: int, size: int, protect: int = PAGE_EXECUTE_READWRITE) -> int:
        class Alloc(ctypes.Structure):
            _fields_ = [
                ("pid", ctypes.c_uint64),
                ("size", ctypes.c_uint64),
                ("protect", ctypes.c_uint64),
                ("address", ctypes.c_uint64),
                ("status", ctypes.c_uint32),
                ("reserved", ctypes.c_uint32),
            ]

        req = Alloc(pid, size, protect, 0, 0, 0)
        if not self._ioctl(IOCTL_ALLOC, req):
            return 0
        if req.status != 0:
            app_log.warn(f"Kernel: ALLOC status=0x{req.status:X}")
            return 0
        return int(req.address)

    def protect(self, pid: int, address: int, size: int, new_protect: int) -> int:
        class Prot(ctypes.Structure):
            _fields_ = [
                ("pid", ctypes.c_uint64),
                ("address", ctypes.c_uint64),
                ("size", ctypes.c_uint64),
                ("new_protect", ctypes.c_uint64),
                ("old_protect", ctypes.c_uint64),
                ("status", ctypes.c_uint32),
                ("reserved", ctypes.c_uint32),
            ]

        req = Prot(pid, address, size, new_protect, 0, 0, 0)
        if not self._ioctl(IOCTL_PROTECT, req) or req.status != 0:
            return 0
        return int(req.old_protect)

    def get_module(self, pid: int, name: str) -> tuple[int, int]:
        class Mod(ctypes.Structure):
            _fields_ = [
                ("pid", ctypes.c_uint64),
                ("name", ctypes.c_wchar * 260),
                ("base", ctypes.c_uint64),
                ("size", ctypes.c_uint64),
                ("status", ctypes.c_uint32),
                ("reserved", ctypes.c_uint32),
            ]

        req = Mod()
        req.pid = pid
        req.name = name[:259]
        if not self._ioctl(IOCTL_GET_MODULE, req) or req.status != 0:
            return 0, 0
        return int(req.base), int(req.size)


_singleton: KernelClient | None = None


def get_kernel() -> KernelClient:
    global _singleton
    if _singleton is None:
        _singleton = KernelClient()
    return _singleton


def kernel_ready() -> bool:
    k = get_kernel()
    try:
        return k.ping()
    except Exception:  # noqa: BLE001
        return False
