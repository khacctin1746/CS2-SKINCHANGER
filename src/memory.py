"""Lớp bọc thao tác bộ nhớ tiến trình cs2.exe dựa trên pymem."""

from __future__ import annotations

import ctypes
import struct
import time
from ctypes import wintypes

import pymem
import pymem.process

_kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)

# Cache VirtualQueryEx theo vùng — hot path gọi is_readable hàng nghìn lần/tick
# nếu quét entity list; mỗi syscall ~0.05–0.2ms → stall 2–3s/loop.
_VQ_CACHE_TTL_SEC = 3.0
_VQ_CACHE_MAX = 768
_kernel32.VirtualAllocEx.restype = wintypes.LPVOID
_kernel32.VirtualAllocEx.argtypes = [
    wintypes.HANDLE, wintypes.LPVOID, ctypes.c_size_t, wintypes.DWORD, wintypes.DWORD,
]
_kernel32.VirtualProtectEx.restype = wintypes.BOOL
_kernel32.VirtualProtectEx.argtypes = [
    wintypes.HANDLE, wintypes.LPVOID, ctypes.c_size_t, wintypes.DWORD, wintypes.LPDWORD,
]

_MEM_COMMIT = 0x1000
_MEM_RESERVE = 0x2000
_PAGE_EXECUTE_READWRITE = 0x40
_STILL_ACTIVE = 259


class _MEMORY_BASIC_INFORMATION(ctypes.Structure):
    _fields_ = [
        ("BaseAddress", ctypes.c_void_p),
        ("AllocationBase", ctypes.c_void_p),
        ("AllocationProtect", wintypes.DWORD),
        ("RegionSize", ctypes.c_size_t),
        ("State", wintypes.DWORD),
        ("Protect", wintypes.DWORD),
        ("Type", wintypes.DWORD),
    ]


_kernel32.VirtualQueryEx.restype = ctypes.c_size_t
_kernel32.VirtualQueryEx.argtypes = [
    wintypes.HANDLE, wintypes.LPCVOID, ctypes.POINTER(_MEMORY_BASIC_INFORMATION), ctypes.c_size_t,
]
_kernel32.GetExitCodeProcess.restype = wintypes.BOOL
_kernel32.GetExitCodeProcess.argtypes = [wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD)]


class Memory:
    """Gắn vào cs2.exe và cung cấp read/write cùng địa chỉ base của client.dll."""

    PROCESS_NAME = "cs2.exe"
    CLIENT_MODULE = "client.dll"

    def __init__(self) -> None:
        try:
            self.pm = pymem.Pymem(self.PROCESS_NAME)
        except pymem.exception.ProcessNotFound as exc:
            raise RuntimeError(
                "Không tìm thấy tiến trình cs2.exe. Hãy mở CS2 trước khi chạy tool."
            ) from exc

        module = pymem.process.module_from_name(
            self.pm.process_handle, self.CLIENT_MODULE
        )
        if module is None:
            raise RuntimeError(
                "Không tìm thấy client.dll. Đợi vào tới menu chính của CS2 rồi thử lại."
            )
        self.client_base: int = module.lpBaseOfDll
        # (base, end, protect, cached_at) — invalidate khi process/module đổi.
        self._vq_cache: dict[int, tuple[int, int, int, float]] = {}

    def refresh_client_base(self) -> bool:
        """Cập nhật lại base client.dll (sau inject / map load base có thể đổi)."""
        module = pymem.process.module_from_name(
            self.pm.process_handle, self.CLIENT_MODULE,
        )
        if module is None:
            return False
        self.client_base = int(module.lpBaseOfDll)
        self._vq_cache.clear()
        return True

    def _query_region(self, addr: int) -> tuple[int, int, int] | None:
        """Trả (base, end, protect) của vùng chứa addr; cache ngắn theo BaseAddress."""
        now = time.time()
        cached = self._vq_cache.get(addr & ~0xFFF)
        if cached is not None:
            base, end, prot, at = cached
            if (now - at) < _VQ_CACHE_TTL_SEC and base <= addr < end:
                return base, end, prot
        # Hit theo region base 64KB (allocation granularity) — trước đây quét
        # linear cả cache mỗi lần miss = O(n) trên hot path (audit P9).
        gran = self._vq_cache.get(addr & ~0xFFFF)
        if gran is not None:
            base, end, prot, at = gran
            if (now - at) < _VQ_CACHE_TTL_SEC and base <= addr < end:
                self._vq_cache[addr & ~0xFFF] = (base, end, prot, now)
                return base, end, prot
        mbi = _MEMORY_BASIC_INFORMATION()
        if _kernel32.VirtualQueryEx(
            self.pm.process_handle,
            ctypes.c_void_p(addr),
            ctypes.byref(mbi),
            ctypes.sizeof(mbi),
        ) == 0:
            return None
        base = int(mbi.BaseAddress or 0)
        end = base + int(mbi.RegionSize)
        prot = int(mbi.Protect) & 0xFF
        state = int(mbi.State)
        if state != 0x1000:  # MEM_COMMIT
            # Cache negative ngắn để tránh spam syscall trên slot trống.
            self._vq_cache[addr & ~0xFFF] = (addr & ~0xFFF, (addr & ~0xFFF) + 0x1000, 0, now)
            return None
        if len(self._vq_cache) >= _VQ_CACHE_MAX:
            # Drop nửa cũ nhất theo timestamp.
            items = sorted(self._vq_cache.items(), key=lambda kv: kv[1][3])
            for k, _ in items[: len(items) // 2]:
                self._vq_cache.pop(k, None)
        self._vq_cache[addr & ~0xFFF] = (base, end, prot, now)
        if base:
            self._vq_cache[base] = (base, end, prot, now)
            # Seed khóa 64KB để lần sau trong cùng region hit ngay, không VQ.
            self._vq_cache[addr & ~0xFFFF] = (base, end, prot, now)
        return base, end, prot

    @classmethod
    def wait_attach(
        cls,
        timeout_sec: float = 180.0,
        poll_sec: float = 2.0,
        should_stop=None,
    ) -> "Memory":
        """Chờ cs2.exe + client.dll (overlay có thể chạy khi game chưa mở)."""
        import time
        import app_log

        deadline = time.time() + timeout_sec
        app_log.info("Chờ cs2.exe — mở CS2 (vào menu chính)...")
        while time.time() < deadline:
            if should_stop is not None and should_stop():
                raise RuntimeError("Đã hủy chờ cs2.exe")
            try:
                mem = cls()
                app_log.info("Đã kết nối cs2.exe")
                return mem
            except RuntimeError:
                time.sleep(poll_sec)
        raise RuntimeError(
            "Không tìm thấy cs2.exe sau khi chờ. Mở CS2 rồi bấm CHẠY lại."
        )

    # ------- đọc -------
    def read_i32(self, addr: int) -> int:
        return self.pm.read_int(addr)

    def read_u32(self, addr: int) -> int:
        return self.pm.read_uint(addr)

    def read_i64(self, addr: int) -> int:
        return self.pm.read_longlong(addr)

    def read_u64(self, addr: int) -> int:
        return self.pm.read_ulonglong(addr)

    def read_ptr(self, addr: int) -> int:
        return self.pm.read_ulonglong(addr)

    def read_float(self, addr: int) -> float:
        return self.pm.read_float(addr)

    # ------- ghi -------
    def write_i32(self, addr: int, value: int) -> None:
        self.pm.write_int(addr, value)

    def write_u32(self, addr: int, value: int) -> None:
        # pymem write_uint không nhận giá trị âm; ép về dạng unsigned.
        self.pm.write_bytes(addr, struct.pack("<I", value & 0xFFFFFFFF), 4)

    def write_i64(self, addr: int, value: int) -> None:
        self.pm.write_longlong(addr, value)

    def write_float(self, addr: int, value: float) -> None:
        self.pm.write_float(addr, value)

    def write_bytes(self, addr: int, data: bytes) -> None:
        self.pm.write_bytes(addr, data, len(data))

    def read_bytes(self, addr: int, length: int) -> bytes:
        return self.pm.read_bytes(addr, length)

    def allocate(self, size: int) -> int:
        """Cấp phát vùng nhớ RW trong tiến trình cs2.exe, trả về địa chỉ."""
        return self.pm.allocate(size)

    def allocate_executable(self, size: int) -> int:
        """Cấp phát RWX (cho shellcode stub gọi hàm game)."""
        addr = _kernel32.VirtualAllocEx(
            self.pm.process_handle, None, size, _MEM_COMMIT | _MEM_RESERVE, _PAGE_EXECUTE_READWRITE,
        )
        if not addr:
            raise RuntimeError("VirtualAllocEx failed for executable memory")
        return int(addr)

    def close(self) -> None:
        try:
            self.pm.close_process()
        except Exception:  # noqa: BLE001
            pass

    def alive(self) -> bool:
        """True nếu tiến trình cs2.exe vẫn đang chạy (thử lại để tránh false positive)."""
        import time
        for _ in range(3):
            try:
                code = wintypes.DWORD(0)
                if not _kernel32.GetExitCodeProcess(self.pm.process_handle, ctypes.byref(code)):
                    time.sleep(0.05)
                    continue
                if int(code.value) == _STILL_ACTIVE:
                    return True
                return False
            except Exception:  # noqa: BLE001
                time.sleep(0.05)
        return False

    def is_readable(self, addr: int, size: int = 1) -> bool:
        """Kiểm tra vùng nhớ có đọc được không (tránh ACCESS_DENIED)."""
        if addr < 0x10000:
            return False
        region = self._query_region(addr)
        if region is None:
            return False
        base, end, prot = region
        if prot == 0:
            return False
        readable = {0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80}
        if prot not in readable:
            return False
        return addr + size <= end

    def is_writable(self, addr: int, size: int = 4) -> bool:
        """Kiểm tra vùng nhớ có ghi được không."""
        if addr < 0x10000:
            return False
        region = self._query_region(addr)
        if region is None:
            return False
        base, end, prot = region
        if prot == 0:
            return False
        writable = {0x04, 0x08, 0x40, 0x80}  # RW, WC, ERW, EWC
        if prot not in writable:
            return False
        return addr + size <= end
