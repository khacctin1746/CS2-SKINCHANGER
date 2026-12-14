"""Trích xuất texture/model skin từ VPK CS2 + map paintkit ID -> file game.

Output: cache/game_assets/
  - items_game.txt
  - manifest.json  (paint_index -> internal_name -> [file paths])
  - files/         (asset gốc .vtex_c, .vmat_c, composite, vmdl_c, ...)
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

from valve_parsers import VPKFile

try:
    from app_paths import app_root
    _ROOT = app_root()
except Exception:  # noqa: BLE001
    _ROOT = Path(__file__).resolve().parent.parent
_CACHE = _ROOT / "cache" / "game_assets"
_DEFAULT_GAME = Path(r"D:\Steam\steamapps\common\Counter-Strike Global Offensive\game\csgo")

# File VPK liên quan skin vũ khí / găng / dao.
_SKIN_PATH_KEYWORDS = (
    "weapons/paints/",
    "materials/models/weapons/",
    "materials/weapons/",
    "composite_inputs",
    "gloves/",
    "knives/",
)


def _parse_paint_kits(items_game_text: str) -> dict[str, dict]:
    """Parse paint_kits { "282" { "name" "hy_ak47_redline" ... } }."""
    kits: dict[str, dict] = {}
    m = re.search(r'"paint_kits"\s*\{', items_game_text)
    if not m:
        return kits
    start = m.end()
    depth = 1
    i = start
    while i < len(items_game_text) and depth > 0:
        if items_game_text[i] == "{":
            depth += 1
        elif items_game_text[i] == "}":
            depth -= 1
        i += 1
    block = items_game_text[start : i - 1]

    for entry in re.finditer(
        r'"(\d+)"\s*\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}',
        block,
        re.DOTALL,
    ):
        pid, body = entry.group(1), entry.group(2)
        name_m = re.search(r'"name"\s*"([^"]+)"', body)
        desc_m = re.search(r'"description_string"\s*"#([^"]+)"', body)
        kits[pid] = {
            "name": name_m.group(1) if name_m else "",
            "description": desc_m.group(1) if desc_m else "",
        }
    return kits


def _skin_related(path: str) -> bool:
    p = path.lower().replace("\\", "/")
    return any(k in p for k in _SKIN_PATH_KEYWORDS)


def _match_paint_files(all_files: list[str], internal_name: str) -> list[str]:
    if not internal_name:
        return []
    key = internal_name.lower()
    hits = []
    for f in all_files:
        fl = f.lower()
        if key in fl and _skin_related(fl):
            hits.append(f)
    return hits


def extract(
    game_csgo: Path | None = None,
    limit: int = 0,
    query: str = "",
    progress_cb=None,
) -> dict:
    root = game_csgo or _DEFAULT_GAME
    dir_vpk = root / "pak01_dir.vpk"
    if not dir_vpk.exists():
        raise FileNotFoundError(f"Không tìm thấy {dir_vpk}")

    out_dir = _CACHE / "files"
    out_dir.mkdir(parents=True, exist_ok=True)

    vpk = VPKFile(str(dir_vpk))
    all_files = vpk.list_files()
    skin_files = [f for f in all_files if _skin_related(f)]

    # items_game
    items_data = vpk.get_file_data("scripts/items/items_game.txt")
    items_text = items_data.decode("utf-8", errors="replace")
    (_CACHE / "items_game.txt").write_text(items_text, encoding="utf-8")

    paint_kits = _parse_paint_kits(items_text)

    # Nạp paint_index từ ByMykel nếu có
    skins_api = _ROOT / "cache" / "skins.json"
    api_map: dict[int, str] = {}
    if skins_api.exists():
        for item in json.loads(skins_api.read_text(encoding="utf-8")):
            p = item.get("paint_index")
            if p is not None:
                api_map[int(p)] = item.get("name", "")

    manifest: dict = {
        "game_path": str(root),
        "total_vpk_files": len(all_files),
        "skin_related_files": len(skin_files),
        "paint_kits_in_items_game": len(paint_kits),
        "paints": {},
    }

    kit_ids = sorted(paint_kits.keys(), key=lambda x: int(x))
    if query:
        q = query.lower()
        kit_ids = [
            k for k in kit_ids
            if q in paint_kits[k].get("name", "").lower()
            or q in api_map.get(int(k), "").lower()
            or q == k
        ]
    if limit > 0:
        kit_ids = kit_ids[:limit]

    extracted_paths: set[str] = set()
    done = 0
    total = len(kit_ids)

    for pid in kit_ids:
        info = paint_kits[pid]
        internal = info.get("name", "")
        display = api_map.get(int(pid), "")
        related = _match_paint_files(skin_files, internal)
        # fallback: tìm theo từ trong tên (vd redline)
        if not related and display:
            token = display.split("|")[-1].strip().lower().replace(" ", "_")
            related = [f for f in skin_files if token in f.lower()][:40]

        manifest["paints"][pid] = {
            "internal_name": internal,
            "display_name": display,
            "description": info.get("description", ""),
            "vpk_files": related[:80],
            "extracted": [],
        }

        for vpk_path in related[:40]:
            if vpk_path in extracted_paths:
                manifest["paints"][pid]["extracted"].append(
                    str(out_dir / vpk_path.replace("/", os.sep))
                )
                continue
            dest = out_dir / vpk_path.replace("/", os.sep)
            dest.parent.mkdir(parents=True, exist_ok=True)
            try:
                data = vpk.get_file_data(vpk_path)
                if data:
                    dest.write_bytes(data)
                    extracted_paths.add(vpk_path)
                    manifest["paints"][pid]["extracted"].append(str(dest))
            except Exception:  # noqa: BLE001
                pass

        done += 1
        if progress_cb:
            progress_cb(done, total, pid, internal or display)

    manifest["extracted_unique_files"] = len(extracted_paths)
    (_CACHE / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8",
    )
    return manifest


def extract_paint_ids(
    game_csgo: Path | None,
    paint_ids: list[int],
    progress_cb=None,
) -> dict:
    """Trích nhiều paint_index trong MỘT lần mở VPK (nhanh + có progress)."""
    import app_log

    root = game_csgo or _DEFAULT_GAME
    dir_vpk = root / "pak01_dir.vpk"
    if not dir_vpk.exists():
        raise FileNotFoundError(f"Khong tim thay {dir_vpk}")

    out_dir = _CACHE / "files"
    out_dir.mkdir(parents=True, exist_ok=True)

    app_log.info(f"Mo VPK: {dir_vpk}")
    vpk = VPKFile(str(dir_vpk))
    app_log.info("Dang list_files VPK (lan dau co the lau)...")
    all_files = vpk.list_files()
    skin_files = [f for f in all_files if _skin_related(f)]
    app_log.info(f"VPK: {len(all_files)} file, skin-related {len(skin_files)}")

    items_path = _CACHE / "items_game.txt"
    if items_path.exists():
        items_text = items_path.read_text(encoding="utf-8", errors="replace")
    else:
        app_log.info("Doc items_game.txt tu VPK...")
        items_data = vpk.get_file_data("scripts/items/items_game.txt")
        items_text = items_data.decode("utf-8", errors="replace")
        items_path.write_text(items_text, encoding="utf-8")

    paint_kits = _parse_paint_kits(items_text)
    skins_api = _ROOT / "cache" / "skins.json"
    api_map: dict[int, str] = {}
    if skins_api.exists():
        for item in json.loads(skins_api.read_text(encoding="utf-8")):
            p = item.get("paint_index")
            if p is not None:
                api_map[int(p)] = item.get("name", "")

    # reuse previous manifest paints
    prev: dict = {}
    if (_CACHE / "manifest.json").exists():
        try:
            prev = json.loads((_CACHE / "manifest.json").read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001
            prev = {}

    manifest: dict = {
        "game_path": str(root),
        "total_vpk_files": len(all_files),
        "skin_related_files": len(skin_files),
        "paint_kits_in_items_game": len(paint_kits),
        "paints": dict(prev.get("paints") or {}),
    }

    ids = [str(int(x)) for x in paint_ids]
    extracted_paths: set[str] = set()
    total = len(ids)
    for i, pid in enumerate(ids, start=1):
        info = paint_kits.get(pid, {})
        internal = info.get("name", "")
        display = api_map.get(int(pid), "")
        related = _match_paint_files(skin_files, internal)
        if not related and display:
            token = display.split("|")[-1].strip().lower().replace(" ", "_")
            related = [f for f in skin_files if token in f.lower()][:40]

        entry = {
            "internal_name": internal,
            "display_name": display,
            "description": info.get("description", ""),
            "vpk_files": related[:80],
            "extracted": [],
        }
        for vpk_path in related[:40]:
            dest = out_dir / vpk_path.replace("/", os.sep)
            if dest.exists() and dest.stat().st_size > 0:
                entry["extracted"].append(str(dest))
                extracted_paths.add(vpk_path)
                continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            try:
                data = vpk.get_file_data(vpk_path)
                if data:
                    dest.write_bytes(data)
                    extracted_paths.add(vpk_path)
                    entry["extracted"].append(str(dest))
            except Exception:  # noqa: BLE001
                pass

        manifest["paints"][pid] = entry
        if progress_cb:
            progress_cb(i, total, int(pid), internal or display)
        else:
            app_log.info(f"Trich [{i}/{total}] paint #{pid} {internal or display}")

    manifest["extracted_unique_files"] = len(extracted_paths)
    (_CACHE / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8",
    )
    return manifest


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
        except (AttributeError, ValueError):
            pass

    parser = argparse.ArgumentParser(description="Trích xuất skin assets từ VPK CS2")
    parser.add_argument("--game", type=Path, default=None)
    parser.add_argument("--all", action="store_true", help="Trích tất cả paint kit (rất lâu, nhiều GB)")
    parser.add_argument("--limit", type=int, default=50, help="Giới hạn số paint kit (mặc định 50)")
    parser.add_argument("query", nargs="?", default="", help="Lọc theo tên (redline, ak47, ...)")
    args = parser.parse_args(argv)

    limit = 0 if args.all else args.limit

    def progress(done, total, pid, name):
        print(f"\r  {done}/{total} paint #{pid} {name[:40]:<40}", end="", flush=True)

    print(f"Đang mở VPK: {args.game or _DEFAULT_GAME}")
    print(f"Output: {_CACHE}\n")

    try:
        manifest = extract(args.game, limit=limit, query=args.query, progress_cb=progress)
    except FileNotFoundError as exc:
        print(f"LỖI: {exc}")
        return 1

    print(f"\n\nXong:")
    print(f"  paint kits trong items_game : {manifest['paint_kits_in_items_game']}")
    print(f"  đã xử lý                    : {len(manifest['paints'])}")
    print(f"  file trích ra (unique)      : {manifest['extracted_unique_files']}")
    print(f"  manifest                    : {_CACHE / 'manifest.json'}")

    # Demo redline / 282
    for pid in ("282",):
        if pid in manifest["paints"]:
            p = manifest["paints"][pid]
            print(f"\n  Paint #{pid}: {p.get('display_name') or p['internal_name']}")
            print(f"    internal: {p['internal_name']}")
            print(f"    files: {len(p['vpk_files'])} | extracted: {len(p['extracted'])}")
            for f in p["extracted"][:5]:
                print(f"      {f}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
