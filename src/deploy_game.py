"""Copy asset skin đã trích vào thư mục game CS2 (override filesystem).

CHỈ dùng offline / server riêng. Game ưu tiên file ngoài VPK nếu trùng path.
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

_DEFAULT_GAME = Path(r"D:\Steam\steamapps\common\Counter-Strike Global Offensive\game\csgo")
_CACHE = Path(__file__).resolve().parent.parent / "cache" / "game_assets"


def deploy_paint(paint_index: int | str, game_csgo: Path | None = None, dry_run: bool = False,
                 quiet: bool = False) -> int:
    game = game_csgo or _DEFAULT_GAME
    manifest_path = _CACHE / "manifest.json"
    if not manifest_path.exists():
        if not quiet:
            print("Chưa có manifest. Chạy: py src/main.py extract --all")
        return 1

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    info = manifest.get("paints", {}).get(str(paint_index))
    if not info:
        if not quiet:
            print(f"Paint #{paint_index} chưa trích.")
        return 1

    files = info.get("extracted") or []
    if not files:
        if not quiet:
            print(f"Paint #{paint_index} không có file đã trích.")
        return 1

    copied = 0
    for src in files:
        src_path = Path(src)
        if not src_path.exists():
            continue
        try:
            rel = src_path.relative_to(_CACHE / "files")
        except ValueError:
            continue
        dest = game / rel
        if dry_run:
            if not quiet:
                print(f"  [dry] {rel}")
            copied += 1
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists() and dest.stat().st_size == src_path.stat().st_size:
            copied += 1
            continue
        shutil.copy2(src_path, dest)
        if not quiet:
            print(f"  + {rel}")
        copied += 1

    if copied and not quiet and not dry_run:
        print(f"Đã copy {copied} file vào game.")
    return 0 if copied else 1


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass
    p = argparse.ArgumentParser(description="Copy skin assets vào folder game CS2")
    p.add_argument("paint_index", type=int, help="Paint kit ID (vd 282 = AK Redline)")
    p.add_argument("--game", type=Path, default=None)
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args(argv)
    manifest = json.loads((_CACHE / "manifest.json").read_text(encoding="utf-8"))
    info = manifest.get("paints", {}).get(str(args.paint_index), {})
    print(f"Deploy paint #{args.paint_index} ({info.get('display_name') or info.get('internal_name', '?')})")
    print(f"  -> {args.game or _DEFAULT_GAME}\n")
    rc = deploy_paint(args.paint_index, args.game, args.dry_run)
    if rc == 0:
        print("\nMở CS2 bình thường và vào server riêng / offline để thử.")
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
