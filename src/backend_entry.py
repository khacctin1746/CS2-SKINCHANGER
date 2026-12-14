"""Entry point PyInstaller — backend API cho WinUI package."""

from __future__ import annotations

import os
import sys

# Cho phép import khi chạy từ src/
_SRC = os.path.dirname(os.path.abspath(__file__))
if _SRC not in sys.path:
    sys.path.insert(0, _SRC)

from app_paths import setup_runtime


def main() -> None:
    setup_runtime()
    host = os.environ.get("CS2_SKIN_HOST", "127.0.0.1")
    port = int(os.environ.get("CS2_SKIN_PORT", "8787"))
    from web_server import main as run_server
    run_server(host=host, port=port)


if __name__ == "__main__":
    main()
