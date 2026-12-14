"""Tải và cache ảnh preview skin từ CSGO-API (ByMykel).

Đây là texture/preview thật của skin (PNG từ Steam CDN qua API), KHÔNG phải
file .vtex bên trong game. Dùng để xem skin trong GUI khi in-game texture không
render được từ external memory.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests

from app_paths import cache_dir

_CACHE_DIR = str(cache_dir())
_TEXTURE_DIR = os.path.join(_CACHE_DIR, "textures")
_SKINS_CACHE = os.path.join(_CACHE_DIR, "skins.json")
_SKINS_URL = "https://raw.githubusercontent.com/ByMykel/CSGO-API/main/public/api/en/skins.json"


def _safe_filename(name: str) -> str:
    s = re.sub(r'[<>:"/\\|?*]', "_", name)
    return s[:180] if len(s) > 180 else s


def _image_path(skin_name: str) -> str:
    h = hashlib.md5(skin_name.encode("utf-8")).hexdigest()[:10]
    return os.path.join(_TEXTURE_DIR, f"{_safe_filename(skin_name)}_{h}.png")


_raw_lock = threading.Lock()
_raw_cache: list[dict] | None = None
_by_name_cache: dict[str, dict] | None = None


def load_skins_raw() -> list[dict]:
    """Danh mục thô, parse 1 lần cho cả process.

    Mỗi request /api/skins/texture trước đây mở lại file 5MB và json.load từ
    đầu, rồi quét tuyến tính theo tên.
    """
    global _raw_cache
    with _raw_lock:
        if _raw_cache is not None:
            return _raw_cache
    os.makedirs(_CACHE_DIR, exist_ok=True)
    if os.path.exists(_SKINS_CACHE):
        with open(_SKINS_CACHE, "r", encoding="utf-8") as f:
            data = json.load(f)
    else:
        resp = requests.get(_SKINS_URL, timeout=60)
        resp.raise_for_status()
        data = resp.json()
        with open(_SKINS_CACHE, "w", encoding="utf-8") as f:
            json.dump(data, f)
    with _raw_lock:
        _raw_cache = data
    return data


def download_one(item: dict) -> tuple[str, str | None]:
    """Tải 1 skin. Trả (name, local_path hoặc None)."""
    name = item.get("name", "")
    url = item.get("image") or ""
    if not name or not url:
        return name, None
    path = _image_path(name)
    if os.path.exists(path) and os.path.getsize(path) > 1000:
        return name, path
    try:
        r = requests.get(url, timeout=30)
        r.raise_for_status()
        os.makedirs(_TEXTURE_DIR, exist_ok=True)
        with open(path, "wb") as f:
            f.write(r.content)
        return name, path
    except Exception:  # noqa: BLE001
        return name, None


def download_all(workers: int = 8, progress_cb=None) -> dict[str, str]:
    """Tải toàn bộ ảnh preview skin. Trả map name -> path."""
    items = load_skins_raw()
    with_image = [i for i in items if i.get("image")]
    result: dict[str, str] = {}
    done = 0
    total = len(with_image)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(download_one, it): it for it in with_image}
        for fut in as_completed(futures):
            name, path = fut.result()
            done += 1
            if path:
                result[name] = path
            if progress_cb:
                progress_cb(done, total, name, path is not None)
    return result


def get_texture_path(skin_name: str) -> str | None:
    """Lấy path ảnh đã cache (tải nếu chưa có)."""
    global _by_name_cache
    items = load_skins_raw()
    with _raw_lock:
        index = _by_name_cache
        if index is None:
            index = {}
            for it in items:
                nm = it.get("name")
                if nm:
                    index.setdefault(nm, it)
            _by_name_cache = index
    item = index.get(skin_name)
    if item is None:
        return None
    _, path = download_one(item)
    return path
