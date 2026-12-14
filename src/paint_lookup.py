"""Tra cứu tên nội bộ paint kit (cu_ak_...) theo paint_index."""

from __future__ import annotations

import json
import re
from pathlib import Path

_ITEMS = Path(__file__).resolve().parent.parent / "cache" / "game_assets" / "items_game.txt"
_SKINS = Path(__file__).resolve().parent.parent / "cache" / "skins.json"


def _extract_brace_block(text: str, open_brace_pos: int) -> str:
    depth = 0
    i = open_brace_pos
    while i < len(text):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return text[open_brace_pos + 1 : i]
        i += 1
    return ""


def _from_items_game(paint_id: int) -> str:
    if not _ITEMS.exists():
        return ""
    text = _ITEMS.read_text(encoding="utf-8", errors="replace")
    pid = str(paint_id)
    for m in re.finditer(r'"paint_kits"\s*\{', text):
        block = _extract_brace_block(text, m.end() - 1)
        entry_m = re.search(rf'"{re.escape(pid)}"\s*\{{', block)
        if not entry_m:
            continue
        body = _extract_brace_block(block, entry_m.end() - 1)
        name_m = re.search(r'"name"\s*"([^"]+)"', body)
        if not name_m:
            continue
        name = name_m.group(1)
        if name.startswith("placeholder_"):
            continue
        return name
    return ""


def _from_skins_json(paint_id: int) -> str:
    if not _SKINS.exists():
        return ""
    try:
        data = json.loads(_SKINS.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001
        return ""
    for item in data:
        try:
            if int(item.get("paint_index", -1)) != paint_id:
                continue
        except (TypeError, ValueError):
            continue
        pattern = item.get("pattern") or {}
        pid = pattern.get("id") if isinstance(pattern, dict) else None
        if pid:
            return str(pid)
    return ""


def lookup_paint_internal(paint_id: int) -> str:
    """Tên nội bộ paint kit — dùng cho trích VPK."""
    name = _from_items_game(paint_id)
    if name:
        return name
    return _from_skins_json(paint_id)


_LEGACY_CACHE: dict[int, bool] = {}


def paint_uses_legacy_model(paint_id: int) -> bool:
    """CS2 use_legacy_model — quyết định mesh group mask (1 vs 2)."""
    if paint_id <= 0:
        return False
    if paint_id in _LEGACY_CACHE:
        return _LEGACY_CACHE[paint_id]
    result = False
    if not _ITEMS.exists():
        result = paint_id < 1000
        _LEGACY_CACHE[paint_id] = result
        return result
    text = _ITEMS.read_text(encoding="utf-8", errors="replace")
    pid = str(paint_id)
    found = False
    for m in re.finditer(r'"paint_kits"\s*\{', text):
        block = _extract_brace_block(text, m.end() - 1)
        entry_m = re.search(rf'"{re.escape(pid)}"\s*\{{', block)
        if not entry_m:
            continue
        body = _extract_brace_block(block, entry_m.end() - 1)
        if re.search(r'"name"\s*"placeholder_', body):
            continue
        found = True
        legacy = re.search(r'"use_legacy_model"\s*"(\d+)"', body)
        if legacy:
            result = legacy.group(1) != "0"
        else:
            result = False
        break
    if not found:
        result = paint_id < 1000
    _LEGACY_CACHE[paint_id] = result
    return result
