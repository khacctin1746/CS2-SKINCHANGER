"""Đường dẫn khi chạy .exe (PyInstaller) hoặc dev (python src/gui.py)."""

from __future__ import annotations

import os
import shutil
import sys
from pathlib import Path


def is_frozen() -> bool:
    return bool(getattr(sys, "frozen", False))


def app_root() -> Path:
    """Thư mục ghi config/cache — cạnh file .exe hoặc thư mục project."""
    if is_frozen():
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent.parent


def bundle_root() -> Path | None:
    if is_frozen() and hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS)
    return None


def cache_dir() -> Path:
    dest = app_root() / "cache"
    dest.mkdir(parents=True, exist_ok=True)
    bundled = bundle_root()
    if bundled:
        src = bundled / "cache"
        if src.is_dir():
            for name in ("skins.json", "offsets.json", "client_dll.json"):
                s, d = src / name, dest / name
                if s.is_file() and not d.is_file():
                    shutil.copy2(s, d)
    return dest


def config_path(name: str = "config.json") -> Path:
    return app_root() / name


def native_dir() -> Path:
    return app_root() / "native"


def setup_runtime() -> None:
    """Gọi đầu app: cwd = thư mục exe, đảm bảo cache tồn tại."""
    root = app_root()
    os.chdir(root)
    cache_dir()
    # Windows console (cp1252) crash khi print ký tự Unicode (→, …).
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")  # type: ignore[attr-defined]
        except Exception:  # noqa: BLE001
            pass
    os.environ.setdefault("PYTHONIOENCODING", "utf-8")
    os.environ.setdefault("PYTHONUTF8", "1")
