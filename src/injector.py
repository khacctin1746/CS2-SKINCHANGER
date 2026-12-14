"""Inject skinhook — không CreateThread / không SuspendThread hijack.

Tuân thủ:
- Manual-map HOẶC LoadLibrary + tạm unhook loader hooks của cs2
- Không tạo thread mới (Special APC trên thread có sẵn)
- Không inline hook game — chỉ VMT FrameStageNotify

Crash 051404: VMT gắn xong → chết trong FSN (scan nặng + shadow ngắn + manual-map).
"""

from __future__ import annotations

import ctypes
import os
import time
from ctypes import wintypes

import pymem

import app_log
from app_paths import native_dir

_kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
_ntdll = ctypes.WinDLL("ntdll", use_last_error=True)

_kernel32.GetExitCodeProcess.restype = wintypes.BOOL
_kernel32.GetExitCodeProcess.argtypes = [wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD)]
_kernel32.VirtualAllocEx.restype = wintypes.LPVOID
_kernel32.VirtualAllocEx.argtypes = [
    wintypes.HANDLE, wintypes.LPVOID, ctypes.c_size_t, wintypes.DWORD, wintypes.DWORD,
]
_kernel32.WriteProcessMemory.restype = wintypes.BOOL
_kernel32.WriteProcessMemory.argtypes = [
    wintypes.HANDLE, wintypes.LPVOID, wintypes.LPCVOID, ctypes.c_size_t, ctypes.POINTER(ctypes.c_size_t),
]
_kernel32.OpenThread.restype = wintypes.HANDLE
_kernel32.OpenThread.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
_kernel32.CloseHandle.argtypes = [wintypes.HANDLE]

# Special user APC — chạy cả khi thread không alertable (Win10+), không CreateThread.
_QUEUE_USER_APC_FLAGS_SPECIAL_USER_APC = 0x1
_THREAD_ALL_ACCESS = 0x1F03FF

_STILL_ACTIVE = 259
MEM_COMMIT = 0x1000
MEM_RESERVE = 0x2000
PAGE_READWRITE = 0x04

DLL_NAMES = (
    "skinhook_v4_new.dll",  # build when v4.dll is locked by live inject
    "skinhook_v4.dll",
    "skinhook_v5.dll",
    "skinhook_v6.dll",
    "skinhook.dll",
)


def _process_alive(pm: pymem.Pymem) -> bool:
    code = wintypes.DWORD(0)
    if not _kernel32.GetExitCodeProcess(pm.process_handle, ctypes.byref(code)):
        return False
    return int(code.value) == _STILL_ACTIVE


def _dll_candidates() -> list[str]:
    bin_dir = native_dir() / "bin"
    found: list[tuple[float, str]] = []
    for name in DLL_NAMES:
        p = bin_dir / name
        if p.is_file() and p.stat().st_size > 1000:
            found.append((p.stat().st_mtime, str(p)))
    # Prefer newest build (v4 may be locked while v4_new/v5 is written).
    found.sort(key=lambda x: x[0], reverse=True)
    return [p for _, p in found]


def _dll_path() -> str:
    cands = _dll_candidates()
    if cands:
        return cands[0]
    return str(native_dir() / "bin" / DLL_NAMES[0])


def is_built() -> bool:
    p = _dll_path()
    return os.path.exists(p) and os.path.getsize(p) > 1000


def _ipc_ready() -> int:
    try:
        from ipc import get_ipc
        return get_ipc().dll_ready
    except Exception:  # noqa: BLE001
        return 0


def _module_base(pm: pymem.Pymem, name: str) -> int:
    try:
        for m in pm.list_modules():
            if m.name.lower() == name.lower():
                return int(m.lpBaseOfDll)
    except Exception:  # noqa: BLE001
        pass
    return 0


def is_loaded(pm: pymem.Pymem) -> bool:
    if not _process_alive(pm):
        return False
    st = _ipc_ready()
    # 1 = FSN ready
    return st == 1 or st >= 3


def _wait_ipc_pm(pm: pymem.Pymem, timeout: float = 45.0) -> int:
    deadline = time.time() + timeout
    last = -1
    while time.time() < deadline:
        if not _process_alive(pm):
            app_log.error("Inject: cs2.exe đã thoát trong lúc chờ IPC")
            return -1
        state = _ipc_ready()
        if state != last:
            app_log.info(f"Inject: dll_ready={state}")
            last = state
        if state == 1 or state >= 3:
            return state
        if state == 2:
            return 2
        time.sleep(0.15)
    return _ipc_ready() if _process_alive(pm) else -1


def _list_tids(pid: int) -> list[int]:
    from game_thread import _list_threads
    return _list_threads(pid)


def _queue_special_apc(pm: pymem.Pymem, routine: int, arg1: int) -> bool:
    """NtQueueApcThreadEx2 SPECIAL — không tạo thread, không SuspendThread."""
    NtQueueApcThreadEx2 = getattr(_ntdll, "NtQueueApcThreadEx2", None)
    if NtQueueApcThreadEx2 is None:
        app_log.warn("Inject: NtQueueApcThreadEx2 không có trên OS này")
        return False

    NtQueueApcThreadEx2.restype = ctypes.c_long
    NtQueueApcThreadEx2.argtypes = [
        wintypes.HANDLE, wintypes.HANDLE, ctypes.c_ulong,
        ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p,
    ]

    for tid in _list_tids(pm.process_id)[:16]:
        th = _kernel32.OpenThread(_THREAD_ALL_ACCESS, False, tid)
        if not th:
            continue
        try:
            status = int(NtQueueApcThreadEx2(
                th,
                None,
                _QUEUE_USER_APC_FLAGS_SPECIAL_USER_APC,
                ctypes.c_void_p(routine),
                ctypes.c_void_p(arg1),
                None,
                None,
            ))
            if status == 0:
                app_log.info(f"Inject: Special APC queued on tid={tid}")
                return True
        except Exception as exc:  # noqa: BLE001
            app_log.warn(f"Inject: APC tid={tid} err={exc}")
        finally:
            _kernel32.CloseHandle(th)
    return False


def _load_library_apc_unhook(pm: pymem.Pymem, dll: str) -> int:
    """LoadLibraryW qua Special APC + tạm bypass hook loader cs2. Trả module base."""
    from pe_manual_map import _TempUnhook, _remote_export

    dll_name = os.path.basename(dll)
    if _module_base(pm, dll_name):
        return _module_base(pm, dll_name)

    k32 = _module_base(pm, "kernel32.dll")
    load_w = _remote_export(pm, k32, "LoadLibraryW") if k32 else 0
    if not load_w:
        app_log.warn("Inject: LoadLibraryW không resolve")
        return 0

    path_w = os.path.abspath(dll).encode("utf-16le") + b"\x00\x00"
    remote = _kernel32.VirtualAllocEx(
        pm.process_handle, None, len(path_w), MEM_COMMIT | MEM_RESERVE, PAGE_READWRITE,
    )
    if not remote:
        return 0
    remote = int(remote)
    written = ctypes.c_size_t(0)
    buf = ctypes.create_string_buffer(path_w)
    if not _kernel32.WriteProcessMemory(
        pm.process_handle, ctypes.c_void_p(remote), buf, len(path_w), ctypes.byref(written),
    ):
        return 0

    app_log.info("Inject: LoadLibraryW + unhook tạm + Special APC (no CreateThread)")
    try:
        with _TempUnhook(pm, [
            ("kernel32.dll", "LoadLibraryW"),
            ("kernel32.dll", "LoadLibraryExW"),
            ("ntdll.dll", "LdrLoadDll"),
        ]):
            if not _queue_special_apc(pm, load_w, remote):
                app_log.warn("Inject: Special APC fail")
                return 0
            deadline = time.time() + 15.0
            while time.time() < deadline:
                if not _process_alive(pm):
                    return 0
                base = _module_base(pm, dll_name)
                if base:
                    app_log.info(f"Inject: LoadLibrary OK base=0x{base:X}")
                    return base
                time.sleep(0.2)
    except Exception as exc:  # noqa: BLE001
        app_log.error(f"Inject: LoadLibrary+APC lỗi: {exc}")
        return 0

    app_log.warn("Inject: LoadLibrary APC timeout")
    return 0


def inject(pm: pymem.Pymem | None = None) -> bool:
    candidates = _dll_candidates()
    if not candidates:
        raise FileNotFoundError(
            "Chưa có skinhook.dll. Chạy: powershell -ExecutionPolicy Bypass -File native\\build.ps1"
        )
    if pm is None:
        pm = pymem.Pymem("cs2.exe")

    if is_loaded(pm):
        app_log.info("Inject: skinhook đã active (IPC OK)")
        return True

    try:
        from ipc import get_ipc
        get_ipc().reset()
    except Exception:  # noqa: BLE001
        pass

    from pe_manual_map import manual_map, manual_map_kernel
    from kernel_client import kernel_ready

    try:
        from hook_stack import install_hooks, plan_production
        from hook_stack.types import HookContext
        _plan = plan_production()
        app_log.info(
            "Inject: hook_stack plan — "
            + " > ".join(t.name for t in _plan.inject_order)
        )
    except Exception:  # noqa: BLE001
        install_hooks = None  # type: ignore[assignment]
        HookContext = None  # type: ignore[assignment]
        from vmt_install import install_fsn_vmt as _legacy_vmt

        def install_hooks(pm, base, dll, ctx=None):  # type: ignore[misc]
            return _legacy_vmt(pm, base, dll)

    ring0 = kernel_ready()
    if ring0:
        app_log.info("Inject: SkinHookK.sys ONLINE — Ring 0 path")
    else:
        app_log.warn(
            "Inject: SkinHookK.sys offline — fallback usermode. "
            "Build/load: native\\kernel\\build_driver.ps1 + load_driver.ps1"
        )

    for dll in candidates[:1]:
        dll_name = os.path.basename(dll)
        base = 0

        if ring0:
            # Ring 0 manual-map: không CreateThread, bypass WPM/VAE usermode hooks.
            app_log.info(f"Inject: kernel manual-map {dll_name}")
            base = manual_map_kernel(pm, dll)

        if not base and _process_alive(pm):
            # Usermode: LoadLibrary+unhook+APC rồi manual-map.
            base = _load_library_apc_unhook(pm, dll)
        if not base and _process_alive(pm):
            app_log.info(f"Inject: fallback manual-map {dll_name}")
            base = manual_map(pm, dll)

        if not base:
            app_log.error("Inject: không load được DLL")
            return False
        if not _process_alive(pm):
            app_log.error("Inject: cs2 chết sau load DLL")
            return False

        # DllMain rỗng — shadow VMT gắn từ ngoài (pro hook_stack).
        app_log.info("Inject: install FrameStageNotify shadow-VMT (no inline / no CreateThread / no hijack-apply)")
        ctx = HookContext() if HookContext is not None else None
        if not install_hooks(pm, base, dll, ctx):
            app_log.error("Inject: VMT install fail")
            return False
        if not _process_alive(pm):
            app_log.error("Inject: cs2 chết ngay sau VMT")
            return False

        app_log.info("Inject: chờ FSN → dll_ready=1 ...")
        state = _wait_ipc_pm(pm, 20.0)
        if state == 1 and _process_alive(pm):
            app_log.info("Inject: OK — shadow-VMT FSN + dll_ready=1")
            try:
                from hook_stack.selftest import run as _hs_selftest
                _hs_selftest()
            except Exception:  # noqa: BLE001
                pass
            return True
        if state == -1 or not _process_alive(pm):
            app_log.error("Inject: cs2 crash — dừng")
            return False
        app_log.warn(f"Inject: VMT OK nhưng IPC={state}")

    app_log.warn("Inject: thất bại")
    return False


def eject(pm: pymem.Pymem) -> bool:
    time.sleep(0.3)
    return not is_loaded(pm)


def _free_remote_module(pm: pymem.Pymem, base: int) -> bool:
    del pm, base
    return False
