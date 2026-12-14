"""Launcher Web UI — cửa sổ native (pywebview) hoặc trình duyệt."""

from __future__ import annotations

import argparse
import sys
import threading
import time
import webbrowser

from app_paths import setup_runtime

_DEFAULT_PORT = 8787


def _run_server(host: str, port: int) -> None:
    import uvicorn
    from web_server import app

    uvicorn.run(app, host=host, port=port, log_level="warning")


def launch(
    *,
    host: str = "127.0.0.1",
    port: int = _DEFAULT_PORT,
    browser_only: bool = False,
) -> int:
    setup_runtime()
    url = f"http://{host}:{port}"

    thread = threading.Thread(target=_run_server, args=(host, port), daemon=True)
    thread.start()

    for _ in range(40):
        try:
            import urllib.request
            urllib.request.urlopen(f"{url}/api/health", timeout=0.4)
            break
        except Exception:  # noqa: BLE001
            time.sleep(0.1)
    else:
        print(f"[LOI] Server không phản hồi tại {url}")
        return 1

    if not browser_only:
        try:
            import webview

            webview.create_window(
                "CS2 Skin Changer",
                url,
                width=1600,
                height=960,
                min_size=(1280, 800),
                background_color="#06080c",
            )
            webview.start()
            return 0
        except ImportError:
            pass

    print(f"\n  CS2 Skin Changer Web UI")
    print(f"  -> {url}\n")
    webbrowser.open(url)
    try:
        while thread.is_alive():
            time.sleep(0.5)
    except KeyboardInterrupt:
        pass
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="CS2 Skin Changer — Web UI")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=_DEFAULT_PORT)
    parser.add_argument("--browser", action="store_true", help="Mở trình duyệt thay vì cửa sổ native")
    args = parser.parse_args(argv)
    return launch(host=args.host, port=args.port, browser_only=args.browser)


if __name__ == "__main__":
    sys.exit(main())
