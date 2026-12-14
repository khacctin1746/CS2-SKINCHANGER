"""Log tập trung — hiển thị trên panel GUI (thread-safe)."""

from __future__ import annotations

import threading
from datetime import datetime
from typing import Callable

_lock = threading.Lock()
_handler: Callable[[str], None] | None = None
_buffer: list[str] = []
_MAX_BUFFER = 500
_enabled = True


def set_handler(fn: Callable[[str], None] | None) -> None:
    global _handler
    with _lock:
        _handler = fn
        if fn and _buffer:
            for line in _buffer:
                try:
                    fn(line)
                except Exception:  # noqa: BLE001
                    pass


def set_enabled(enabled: bool) -> None:
    """Master switch: UI log + buffer + event_trace disk I/O."""
    global _enabled
    on = bool(enabled)
    with _lock:
        _enabled = on
        if not on:
            _buffer.clear()
    try:
        import event_trace
        event_trace.set_paused(not on)
    except Exception:  # noqa: BLE001
        pass


def is_enabled() -> bool:
    with _lock:
        return _enabled


def clear_buffer() -> None:
    with _lock:
        _buffer.clear()


def get_buffer() -> list[str]:
    with _lock:
        return list(_buffer)


def _emit(level: str, msg: str) -> None:
    with _lock:
        if not _enabled:
            return
    # ASCII-safe so Windows consoles / IPC never choke mid-log
    safe = str(msg).replace("→", "->").replace("←", "<-").replace("…", "...")
    line = f"[{datetime.now().strftime('%H:%M:%S')}] [{level}] {safe}"
    with _lock:
        if not _enabled:
            return
        _buffer.append(line)
        if len(_buffer) > _MAX_BUFFER:
            _buffer.pop(0)
        handler = _handler
    if handler:
        try:
            handler(line)
        except Exception:  # noqa: BLE001
            pass


def info(msg: str) -> None:
    _emit("INFO", msg)


def warn(msg: str) -> None:
    _emit("WARN", msg)


def error(msg: str) -> None:
    _emit("ERROR", msg)


def debug(msg: str) -> None:
    _emit("DEBUG", msg)
