"""Tìm và gọi hàm CS2 RegenerateWeaponSkins để game vẽ lại skin ngay lập tức.

Cách "fallback" (ghi m_nFallbackPaintKit...) chỉ hiển thị khi game tự tính lại
skin — thường là lúc rút lại vũ khí. Để skin hiện NGAY mà không phải đổi súng,
ta gọi thẳng hàm nội bộ RegenerateWeaponSkins(weapon) của client.dll bằng một
remote thread (CreateRemoteThread).

Địa chỉ hàm được tìm bằng pattern scan nên vẫn đúng sau khi CS2 update.
"""

from __future__ import annotations

import ctypes
from ctypes import wintypes

from memory import Memory
from pattern_scan import scan_module

# Pattern mở đầu RegenerateWeaponSkins (1 tham số = con trỏ vũ khí).
_PATTERNS = [
    "48 83 EC ? E8 ? ? ? ? 48 85 C0 0F 84 ? ? ? ? 48 8B 10",
    "48 83 EC 28 48 8B 05 ? ? ? ? 48 85 C0 74 52",
    "40 53 48 83 EC 20 48 8B D9 E8 ? ? ? ? 84 C0",
]

_kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
_kernel32.CreateRemoteThread.restype = wintypes.HANDLE
_kernel32.CreateRemoteThread.argtypes = [
    wintypes.HANDLE, wintypes.LPVOID, ctypes.c_size_t, wintypes.LPVOID,
    wintypes.LPVOID, wintypes.DWORD, wintypes.LPVOID,
]
_kernel32.WaitForSingleObject.argtypes = [wintypes.HANDLE, wintypes.DWORD]
_kernel32.CloseHandle.argtypes = [wintypes.HANDLE]


class Regenerator:
    """Định vị hàm RegenerateWeaponSkins và gọi nó cho từng vũ khí."""

    def __init__(self, mem: Memory) -> None:
        self.mem = mem
        self.addr = self._find()

    @property
    def available(self) -> bool:
        return self.addr != 0

    def _find(self) -> int:
        for pat in _PATTERNS:
            addr = scan_module(self.mem, "client.dll", pat)
            if addr:
                return addr
        return 0

    def regenerate(self, weapon_addr: int, timeout_ms: int = 800) -> bool:
        """Gọi RegenerateWeaponSkins(weapon_addr) trong tiến trình game."""
        if not self.addr or not weapon_addr:
            return False
        try:
            thread = _kernel32.CreateRemoteThread(
                self.mem.pm.process_handle, None, 0,
                ctypes.c_void_p(self.addr), ctypes.c_void_p(weapon_addr), 0, None,
            )
            if not thread:
                return False
            _kernel32.WaitForSingleObject(thread, timeout_ms)
            _kernel32.CloseHandle(thread)
            return True
        except Exception:  # noqa: BLE001
            return False

    def regenerate_global(self, timeout_ms: int = 800) -> bool:
        """Gọi RegenerateWeaponSkins() không tham số — NervFixed c_hud::regenerate_skins."""
        if not self.addr:
            return False
        try:
            thread = _kernel32.CreateRemoteThread(
                self.mem.pm.process_handle, None, 0,
                ctypes.c_void_p(self.addr), None, 0, None,
            )
            if not thread:
                return False
            _kernel32.WaitForSingleObject(thread, timeout_ms)
            _kernel32.CloseHandle(thread)
            return True
        except Exception:  # noqa: BLE001
            return False
