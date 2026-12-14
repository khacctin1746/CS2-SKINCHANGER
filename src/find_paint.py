"""Tìm paint kit ID theo tên skin trong items_game.txt."""

from __future__ import annotations

import re
import sys
from pathlib import Path

_ITEMS = Path(__file__).resolve().parent.parent / "cache" / "game_assets" / "items_game.txt"


def find_paint(query: str) -> list[tuple[str, str, str]]:
    if not _ITEMS.exists():
        return []
    text = _ITEMS.read_text(encoding="utf-8", errors="replace")
    m = re.search(r'"paint_kits"\s*\{', text)
    if not m:
        return []
    start = m.end()
    depth = 1
    i = start
    while i < len(text) and depth > 0:
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
        i += 1
    block = text[start : i - 1]
    q = query.lower()
    out = []
    for entry in re.finditer(
        r'"(\d+)"\s*\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}',
        block,
        re.DOTALL,
    ):
        pid, body = entry.group(1), entry.group(2)
        name_m = re.search(r'"name"\s*"([^"]+)"', body)
        desc_m = re.search(r'"description_tag"\s*"#([^"]+)"', body)
        name = name_m.group(1) if name_m else ""
        tag = desc_m.group(1) if desc_m else ""
        blob = f"{name} {tag}".lower()
        if q in blob or q == pid:
            out.append((pid, name, tag))
    return out


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass
    q = " ".join(sys.argv[1:]) or "redline"
    hits = find_paint(q)
    print(f"Tìm '{q}': {len(hits)} kết quả")
    for pid, name, tag in hits[:30]:
        print(f"  #{pid:>4}  {name:<30}  {tag}")
