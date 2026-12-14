"""Gọi hàm game trên game thread (thread hijack) — ổn định hơn CreateRemoteThread."""

from __future__ import annotations

import ctypes
import struct
import time
from ctypes import wintypes
from typing import Callable

from memory import Memory

_kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)

TH32CS_SNAPTHREAD = 0x00000004
THREAD_ACCESS = 0x0002 | 0x0008 | 0x0010
CONTEXT_AMD64 = 0x00100000
CONTEXT_CONTROL = CONTEXT_AMD64 | 0x00000001


class THREADENTRY32(ctypes.Structure):
    _fields_ = [
        ("dwSize", wintypes.DWORD),
        ("cntUsage", wintypes.DWORD),
        ("th32ThreadID", wintypes.DWORD),
        ("th32OwnerProcessID", wintypes.DWORD),
        ("tpBasePri", ctypes.c_long),
        ("tpDeltaPri", ctypes.c_long),
        ("dwFlags", wintypes.DWORD),
    ]


class CONTEXT(ctypes.Structure):
    _fields_ = [
        ("P1Home", ctypes.c_uint64),
        ("P2Home", ctypes.c_uint64),
        ("P3Home", ctypes.c_uint64),
        ("P4Home", ctypes.c_uint64),
        ("P5Home", ctypes.c_uint64),
        ("P6Home", ctypes.c_uint64),
        ("ContextFlags", wintypes.DWORD),
        ("MxCsr", wintypes.DWORD),
        ("SegCs", wintypes.WORD),
        ("SegDs", wintypes.WORD),
        ("SegEs", wintypes.WORD),
        ("SegFs", wintypes.WORD),
        ("SegGs", wintypes.WORD),
        ("SegSs", wintypes.WORD),
        ("EFlags", wintypes.DWORD),
        ("Dr0", ctypes.c_uint64),
        ("Dr1", ctypes.c_uint64),
        ("Dr2", ctypes.c_uint64),
        ("Dr3", ctypes.c_uint64),
        ("Dr6", ctypes.c_uint64),
        ("Dr7", ctypes.c_uint64),
        ("Rax", ctypes.c_uint64),
        ("Rcx", ctypes.c_uint64),
        ("Rdx", ctypes.c_uint64),
        ("Rbx", ctypes.c_uint64),
        ("Rsp", ctypes.c_uint64),
        ("Rbp", ctypes.c_uint64),
        ("Rsi", ctypes.c_uint64),
        ("Rdi", ctypes.c_uint64),
        ("R8", ctypes.c_uint64),
        ("R9", ctypes.c_uint64),
        ("R10", ctypes.c_uint64),
        ("R11", ctypes.c_uint64),
        ("R12", ctypes.c_uint64),
        ("R13", ctypes.c_uint64),
        ("R14", ctypes.c_uint64),
        ("R15", ctypes.c_uint64),
        ("Rip", ctypes.c_uint64),
        ("FltSave", ctypes.c_byte * 512),
        ("VectorRegister", ctypes.c_uint64 * 26),
        ("VectorControl", ctypes.c_uint64),
        ("DebugControl", ctypes.c_uint64),
        ("LastBranchToRip", ctypes.c_uint64),
        ("LastBranchFromRip", ctypes.c_uint64),
        ("LastExceptionToRip", ctypes.c_uint64),
        ("LastExceptionFromRip", ctypes.c_uint64),
    ]


_kernel32.CreateToolhelp32Snapshot.restype = wintypes.HANDLE
_kernel32.Thread32First.argtypes = [wintypes.HANDLE, ctypes.POINTER(THREADENTRY32)]
_kernel32.Thread32Next.argtypes = [wintypes.HANDLE, ctypes.POINTER(THREADENTRY32)]
_kernel32.OpenThread.restype = wintypes.HANDLE
_kernel32.GetThreadContext.argtypes = [wintypes.HANDLE, ctypes.POINTER(CONTEXT)]
_kernel32.SetThreadContext.argtypes = [wintypes.HANDLE, ctypes.POINTER(CONTEXT)]


def _list_threads(pid: int) -> list[int]:
    snap = _kernel32.CreateToolhelp32Snapshot(TH32CS_SNAPTHREAD, 0)
    if snap == wintypes.HANDLE(-1).value:
        return []
    entry = THREADENTRY32()
    entry.dwSize = ctypes.sizeof(THREADENTRY32)
    tids: list[int] = []
    if _kernel32.Thread32First(snap, ctypes.byref(entry)):
        while True:
            if entry.th32OwnerProcessID == pid:
                tids.append(entry.th32ThreadID)
            if not _kernel32.Thread32Next(snap, ctypes.byref(entry)):
                break
    _kernel32.CloseHandle(snap)
    return tids


def _shellcode_1arg_ret(
    func: int, rcx: int, result_addr: int, done_addr: int, resume_rip: int, code_base: int,
) -> bytes:
    """Gọi func(rcx), lưu RAX → result_addr, set done=1, resume."""
    code = bytearray()
    code += b"\x48\x83\xEC\x28"
    code += b"\x48\xB9" + struct.pack("<Q", rcx)
    code += b"\x48\xB8" + struct.pack("<Q", func)
    code += b"\xFF\xD0"
    code += b"\x48\x83\xC4\x28"
    # mov [rip+rel], rax  — dùng abs: mov rcx, result; mov [rcx], rax
    code += b"\x48\xB9" + struct.pack("<Q", result_addr)
    code += b"\x48\x89\x01"  # mov [rcx], rax
    mov_off = len(code)
    code += b"\xC7\x05" + struct.pack("<i", 0) + struct.pack("<I", 1)
    struct.pack_into("<i", code, mov_off + 2, done_addr - (code_base + mov_off + 6))
    code += b"\x48\xB8" + struct.pack("<Q", resume_rip)
    code += b"\xFF\xE0"
    return bytes(code)


def _shellcode_1arg(func: int, rcx: int, done_addr: int, resume_rip: int, code_base: int) -> bytes:
    code = bytearray()
    code += b"\x48\x83\xEC\x28"
    code += b"\x48\xB9" + struct.pack("<Q", rcx)
    code += b"\x48\xB8" + struct.pack("<Q", func)
    code += b"\xFF\xD0"
    code += b"\x48\x83\xC4\x28"
    mov_off = len(code)
    code += b"\xC7\x05" + struct.pack("<i", 0) + struct.pack("<I", 1)
    struct.pack_into("<i", code, mov_off + 2, done_addr - (code_base + mov_off + 6))
    code += b"\x48\xB8" + struct.pack("<Q", resume_rip)
    code += b"\xFF\xE0"
    return bytes(code)


def _shellcode_2arg_ret(
    func: int, rcx: int, rdx: int, result_addr: int, done_addr: int, resume_rip: int, code_base: int,
) -> bytes:
    code = bytearray()
    code += b"\x48\x83\xEC\x28"
    code += b"\x48\xB9" + struct.pack("<Q", rcx)
    code += b"\x48\xBA" + struct.pack("<Q", rdx)
    code += b"\x48\xB8" + struct.pack("<Q", func)
    code += b"\xFF\xD0"
    code += b"\x48\x83\xC4\x28"
    code += b"\x48\xB9" + struct.pack("<Q", result_addr)
    code += b"\x48\x89\x01"
    mov_off = len(code)
    code += b"\xC7\x05" + struct.pack("<i", 0) + struct.pack("<I", 1)
    struct.pack_into("<i", code, mov_off + 2, done_addr - (code_base + mov_off + 6))
    code += b"\x48\xB8" + struct.pack("<Q", resume_rip)
    code += b"\xFF\xE0"
    return bytes(code)


def _shellcode_2arg(func: int, rcx: int, rdx: int, done_addr: int, resume_rip: int, code_base: int) -> bytes:
    code = bytearray()
    code += b"\x48\x83\xEC\x28"
    code += b"\x48\xB9" + struct.pack("<Q", rcx)
    code += b"\x48\xBA" + struct.pack("<Q", rdx)
    code += b"\x48\xB8" + struct.pack("<Q", func)
    code += b"\xFF\xD0"
    code += b"\x48\x83\xC4\x28"
    mov_off = len(code)
    code += b"\xC7\x05" + struct.pack("<i", 0) + struct.pack("<I", 1)
    struct.pack_into("<i", code, mov_off + 2, done_addr - (code_base + mov_off + 6))
    code += b"\x48\xB8" + struct.pack("<Q", resume_rip)
    code += b"\xFF\xE0"
    return bytes(code)


def _shellcode_3arg(
    func: int, rcx: int, rdx: int, r8: int, done_addr: int, resume_rip: int, code_base: int,
) -> bytes:
    code = bytearray()
    code += b"\x48\x83\xEC\x28"
    code += b"\x48\xB9" + struct.pack("<Q", rcx)
    code += b"\xBA" + struct.pack("<I", rdx & 0xFFFFFFFF)
    code += b"\x41\xB8" + struct.pack("<I", r8 & 0xFFFFFFFF)
    code += b"\x48\xB8" + struct.pack("<Q", func)
    code += b"\xFF\xD0"
    code += b"\x48\x83\xC4\x28"
    mov_off = len(code)
    code += b"\xC7\x05" + struct.pack("<i", 0) + struct.pack("<I", 1)
    struct.pack_into("<i", code, mov_off + 2, done_addr - (code_base + mov_off + 6))
    code += b"\x48\xB8" + struct.pack("<Q", resume_rip)
    code += b"\xFF\xE0"
    return bytes(code)


class GameThreadCaller:
    def __init__(self, mem: Memory) -> None:
        self.mem = mem
        self._tids = _list_threads(mem.pm.process_id)
        self._page = mem.allocate_executable(0x200)
        self._done_addr = self._page
        self._code_base = self._page + 0x40

    def _hijack(self, tid: int, build: Callable[[int], bytes], timeout: float = 1.5) -> bool:
        th = _kernel32.OpenThread(THREAD_ACCESS, False, tid)
        if not th:
            return False
        try:
            if _kernel32.SuspendThread(th) == wintypes.DWORD(-1).value:
                return False
            ctx = CONTEXT()
            ctx.ContextFlags = CONTEXT_CONTROL
            if not _kernel32.GetThreadContext(th, ctypes.byref(ctx)):
                _kernel32.ResumeThread(th)
                return False
            orig_rip = ctx.Rip
            sc = build(orig_rip)
            self.mem.write_bytes(self._done_addr, b"\x00\x00\x00\x00")
            self.mem.write_bytes(self._code_base, sc)
            ctx.Rip = self._code_base
            if not _kernel32.SetThreadContext(th, ctypes.byref(ctx)):
                _kernel32.ResumeThread(th)
                return False
            _kernel32.ResumeThread(th)
            deadline = time.time() + timeout
            while time.time() < deadline:
                try:
                    if self.mem.read_bytes(self._done_addr, 1)[0] == 1:
                        return True
                except Exception:  # noqa: BLE001
                    # Process chết / memory invalidate (crash mid-hijack).
                    return False
                time.sleep(0.002)
            return False
        finally:
            _kernel32.CloseHandle(th)

    def call_1(self, func: int, rcx: int, timeout: float = 1.5) -> bool:
        if not func or not rcx:
            return False
        for tid in self._tids[:24]:
            ok = self._hijack(
                tid,
                lambda rip: _shellcode_1arg(func, rcx, self._done_addr, rip, self._code_base),
                timeout=timeout,
            )
            if ok:
                return True
        return False

    def call_1_ret(self, func: int, rcx: int, timeout: float = 5.0) -> int:
        """Gọi func(rcx), trả về RAX (0 nếu fail)."""
        if not func:
            return 0
        result_addr = self._page + 8
        self.mem.write_bytes(result_addr, b"\x00" * 8)
        for tid in self._tids[:24]:
            ok = self._hijack(
                tid,
                lambda rip: _shellcode_1arg_ret(
                    func, rcx, result_addr, self._done_addr, rip, self._code_base,
                ),
                timeout=timeout,
            )
            if ok:
                raw = self.mem.read_bytes(result_addr, 8)
                return int.from_bytes(raw, "little")
        return 0

    def call_2(self, func: int, rcx: int, rdx: int, timeout: float = 1.5) -> bool:
        if not func or not rcx:
            return False
        for tid in self._tids[:24]:
            ok = self._hijack(
                tid,
                lambda rip: _shellcode_2arg(func, rcx, rdx, self._done_addr, rip, self._code_base),
                timeout=timeout,
            )
            if ok:
                return True
        return False

    def call_2_ret(self, func: int, rcx: int, rdx: int = 0, timeout: float = 5.0) -> int:
        if not func:
            return 0
        result_addr = self._page + 8
        self.mem.write_bytes(result_addr, b"\x00" * 8)
        for tid in self._tids[:24]:
            ok = self._hijack(
                tid,
                lambda rip: _shellcode_2arg_ret(
                    func, rcx, rdx, result_addr, self._done_addr, rip, self._code_base,
                ),
                timeout=timeout,
            )
            if ok:
                raw = self.mem.read_bytes(result_addr, 8)
                return int.from_bytes(raw, "little")
        return 0

    def call_3(self, func: int, rcx: int, rdx: int, r8: int, timeout: float = 1.5) -> bool:
        if not func:
            return False
        for tid in self._tids[:24]:
            ok = self._hijack(
                tid,
                lambda rip: _shellcode_3arg(
                    func, rcx, rdx, r8, self._done_addr, rip, self._code_base,
                ),
                timeout=timeout,
            )
            if ok:
                return True
        return False