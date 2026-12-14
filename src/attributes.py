"""Attribute list — GameAlloc qua DLL (temple), KHÔNG VirtualAllocEx.

Temple gắn CUtlVector attrs bằng MemAlloc_AllocFunc (heap CS2).
VirtualAllocEx (heap Windows) → khi chết game GameFree → crash ~3–4s.

inject/remove yêu cầu DLL đã hook. Không có DLL → no-op (fallback/overlay only).
"""

from __future__ import annotations

from typing import Any

import app_log
from memory import Memory

ATTR_SIZE = 0x48

_attr_backend: Any = None
_warned_no_dll = False


def set_backend(dll: Any) -> None:
    """Gọi sau khi inject skinhook — bật GameAlloc attr inject."""
    global _attr_backend
    _attr_backend = dll
    if dll and getattr(dll, "hook_ok", False):
        app_log.info("Attr: GameAlloc qua DLL (mode 4/5) — an toàn khi chết")
    else:
        app_log.warn("Attr: DLL chưa hook — inject attrs tắt")


def _warn_no_dll() -> None:
    global _warned_no_dll
    if not _warned_no_dll:
        _warned_no_dll = True
        app_log.warn(
            "Attr: bỏ qua inject — cần DLL GameAlloc (skin có thể default)",
        )


def remove(mem: Memory, vector_addr: int, cache: dict[int, int]) -> None:
    """GameFree attribute list qua DLL — chỉ khi vector do tool inject trước đó.

    Không zero header từ Python: địa chỉ tái dùng vẫn writable, ghi size/ptr=0
    vào CUtlVector của game = leak attr thật + hỏng heap (cùng class với
    AttrRemove native trước khi chặn sổ sở hữu).
    """
    del mem  # API giữ mem cho caller cũ; mọi ghi đi qua DLL ownership table.
    if not vector_addr:
        return
    owned = vector_addr in cache
    cache.pop(vector_addr, None)
    if not owned:
        return
    dll = _attr_backend
    if not dll or not getattr(dll, "hook_ok", False):
        return
    try:
        import time as _time
        t0 = _time.perf_counter()
        dll.remove_attrs(vector_addr)
        try:
            import event_trace
            event_trace.emit_throttled(
                "attr_remove",
                "ATTR", "remove",
                every_sec=0.3,
                vec=int(vector_addr),
                dur_ms=int((_time.perf_counter() - t0) * 1000),
                mirror=False,
            )
        except Exception:  # noqa: BLE001
            pass
    except Exception as exc:  # noqa: BLE001
        app_log.warn(f"Attr remove lỗi: {exc}")
        try:
            import event_trace
            event_trace.emit("ATTR", "remove_err", vec=int(vector_addr), err=str(exc))
        except Exception:  # noqa: BLE001
            pass


def inject(
    mem: Memory,
    vector_addr: int,
    paint_kit: int,
    seed: int,
    wear: float,
    cache: dict[int, int],
) -> bool:
    """GameAlloc + gắn 3 attrs (paint/seed/wear) qua DLL mode 4. True nếu OK."""
    if paint_kit <= 0 or not vector_addr:
        return False
    # Đã inject đúng paint — KHÔNG remove+GameAlloc lại (spam mode4 = crash).
    if cache.get(vector_addr) == int(paint_kit):
        return True
    dll = _attr_backend
    if not dll or not getattr(dll, "hook_ok", False):
        _warn_no_dll()
        try:
            import event_trace
            event_trace.emit("ATTR", "inject_skip_no_dll", paint=int(paint_kit), mirror=False)
        except Exception:  # noqa: BLE001
            pass
        return False
    # Re-inject khác paint: chỉ GameFree block do tool tạo.
    if vector_addr in cache:
        remove(mem, vector_addr, cache)
    try:
        import time as _time
        t0 = _time.perf_counter()
        ok = dll.inject_attrs(vector_addr, paint_kit, seed, wear)
        dur = (_time.perf_counter() - t0) * 1000
        try:
            import event_trace
            event_trace.emit_throttled(
                "attr_inject",
                "ATTR", "inject",
                every_sec=0.3,
                ok=ok, paint=int(paint_kit), seed=int(seed),
                vec=int(vector_addr), dur_ms=int(dur),
                mirror=not ok or dur >= 50,
            )
            event_trace.api("attr.inject", ok=ok, dur_ms=dur, paint=int(paint_kit))
        except Exception:  # noqa: BLE001
            pass
        if not ok:
            app_log.warn(f"Attr inject fail vec=0x{vector_addr:X} paint={paint_kit}")
            return False
        cache[vector_addr] = int(paint_kit)
        return True
    except Exception as exc:  # noqa: BLE001
        app_log.warn(f"Attr inject lỗi: {exc}")
        try:
            import event_trace
            event_trace.emit("ATTR", "inject_err", paint=int(paint_kit), err=str(exc))
        except Exception:  # noqa: BLE001
            pass
        return False
