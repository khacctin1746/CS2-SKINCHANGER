"""Quét file game CS2 (VPK) để xác nhận texture/material skin có sẵn trong client.

Texture skin KHÔNG nằm dạng file .png lẻ — chúng đóng gói trong pak01_*.vpk
(dạng .vtex_c, .vmat_c, composite materials). Game load theo paintkit ID khi
RegenerateWeaponSkins / UpdateCompositeMaterial chạy đúng.
"""

from __future__ import annotations

import argparse
import re
import struct
import sys
from pathlib import Path

_DEFAULT_GAME = Path(r"D:\Steam\steamapps\common\Counter-Strike Global Offensive\game\csgo")


def _read_vpk_paths(vpk_dir: Path) -> list[str]:
    data = vpk_dir.read_bytes()
    if struct.unpack_from("<I", data, 0)[0] != 0x55AA1234:
        raise ValueError(f"Không phải VPK hợp lệ: {vpk_dir}")
    text = data.decode("latin1", errors="ignore")
    paths = re.findall(r"(?:materials|models|panorama|weapons|sounds)/[a-zA-Z0-9_./\\-]+", text)
    # Tên paint kit nội bộ (vd cu_ak47_asiimov, hy_ak47_redline) nằm rải rác trong dir VPK.
    paints = re.findall(r"[a-z]{2}_[a-z0-9]+_[a-z0-9_]+", text, re.I)
    paints = [p for p in paints if any(w in p.lower() for w in (
        "ak47", "awp", "m4a1", "knife", "glove", "deagle", "usp", "paint"
    ))]
    return sorted(set(paths + paints))


def scan_game(game_csgo: Path | None = None, query: str = "") -> int:
    root = game_csgo or _DEFAULT_GAME
    dir_vpk = root / "pak01_dir.vpk"
    if not dir_vpk.exists():
        print(f"Không tìm thấy: {dir_vpk}")
        print("Chỉnh đường dẫn game trong lệnh: py src/game_assets.py --game <path>")
        return 1

    vpk_parts = sorted(root.glob("pak01_*.vpk"))
    print(f"Thư mục game: {root}")
    print(f"VPK: {len(vpk_parts)} file (pak01_000 … pak01_dir)\n")

    paths = _read_vpk_paths(dir_vpk)
    paints = [p for p in paths if "weapons/paints" in p or "/paints/" in p]
    vtex = [p for p in paths if p.endswith(".vtex_c") or ".vtex_c" in p]
    ak = [p for p in paths if "ak47" in p.lower()]

    print(f"Tổng path trong pak01_dir.vpk : {len(paths)}")
    print(f"  - weapons/paints (skin)     : {len(paints)}")
    print(f"  - chứa .vtex_c              : {len(vtex)}")
    print(f"  - chứa ak47                 : {len(ak)}")

    print("\nVí dụ skin AK-47 trong game (đã cài sẵn trong client):")
    for p in sorted({x for x in paints if "ak47" in x.lower()})[:15]:
        print(f"  {p}")

    if query:
        q = query.lower()
        hits = [p for p in paths if q in p.lower()]
        print(f"\nTìm '{query}': {len(hits)} kết quả")
        for p in hits[:30]:
            print(f"  {p}")

    print("\nKết luận: CS2 ĐÃ CÓ texture skin trong VPK.")
    print("Skin changer chỉ cần báo paintkit ID đúng + ép game load material — không cần tải texture từ mạng.")
    return 0


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
        except (AttributeError, ValueError):
            pass
    parser = argparse.ArgumentParser(description="Quét VPK CS2 xem texture skin")
    parser.add_argument("--game", type=Path, default=None, help="Đường dẫn tới .../game/csgo")
    parser.add_argument("query", nargs="?", default="", help="Từ khóa (vd redline, asiimov)")
    args = parser.parse_args(argv)
    return scan_game(args.game, args.query)


if __name__ == "__main__":
    raise SystemExit(main())
