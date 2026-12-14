"""Tự động tìm thư mục CS2 .../game/csgo từ Steam / ổ đĩa."""

from __future__ import annotations

import os
import re
import winreg
from pathlib import Path


_CSGO_TAIL = Path("steamapps") / "common" / "Counter-Strike Global Offensive" / "game" / "csgo"
_VPK = "pak01_dir.vpk"


def _is_valid_csgo(path: Path) -> bool:
    try:
        return path.is_dir() and (path / _VPK).is_file()
    except OSError:
        return False


def _steam_roots_from_registry() -> list[Path]:
    roots: list[Path] = []
    keys = [
        (winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam"),
        (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\WOW6432Node\Valve\Steam"),
        (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Valve\Steam"),
    ]
    for hive, sub in keys:
        try:
            with winreg.OpenKey(hive, sub) as key:
                val, _ = winreg.QueryValueEx(key, "SteamPath")
                p = Path(str(val).replace("/", "\\"))
                if p.is_dir():
                    roots.append(p)
        except OSError:
            continue
        try:
            with winreg.OpenKey(hive, sub) as key:
                val, _ = winreg.QueryValueEx(key, "InstallPath")
                p = Path(str(val).replace("/", "\\"))
                if p.is_dir():
                    roots.append(p)
        except OSError:
            continue
    return roots


def _parse_library_folders(steam_root: Path) -> list[Path]:
    out: list[Path] = [steam_root]
    vdf = steam_root / "steamapps" / "libraryfolders.vdf"
    if not vdf.is_file():
        return out
    try:
        text = vdf.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return out
    for m in re.finditer(r'"path"\s*"([^"]+)"', text, re.IGNORECASE):
        raw = m.group(1).replace("\\\\", "\\")
        p = Path(raw)
        if p.is_dir():
            out.append(p)
    return out


def _candidate_csgo_paths() -> list[Path]:
    seen: set[str] = set()
    ordered: list[Path] = []

    def add(p: Path) -> None:
        try:
            key = str(p.resolve()).lower()
        except OSError:
            key = str(p).lower()
        if key in seen:
            return
        seen.add(key)
        ordered.append(p)

    for root in _steam_roots_from_registry():
        for lib in _parse_library_folders(root):
            add(lib / _CSGO_TAIL)

    env_steam = os.environ.get("STEAM_PATH") or os.environ.get("SteamPath")
    if env_steam:
        add(Path(env_steam) / _CSGO_TAIL)

    for drive in "CDEFGHIJKLMNOPQRSTUVWXYZ":
        base = Path(f"{drive}:/")
        if not base.exists():
            continue
        for mid in (
            Path("Program Files (x86)") / "Steam",
            Path("Program Files") / "Steam",
            Path("Steam"),
            Path("SteamLibrary"),
            Path("Games") / "Steam",
        ):
            add(base / mid / _CSGO_TAIL)

    # Đường dẫn người dùng đã từng dùng / mặc định cũ
    add(Path(r"D:\Steam") / _CSGO_TAIL)
    add(Path(r"C:\Steam") / _CSGO_TAIL)

    return ordered


def detect_game_csgo(prefer: str | Path | None = None) -> dict:
    """
    Trả về:
      ok, path, source, candidates (list path hợp lệ)
    """
    valid: list[dict] = []
    if prefer:
        p = Path(str(prefer).strip())
        if _is_valid_csgo(p):
            return {
                "ok": True,
                "path": str(p),
                "source": "prefer",
                "candidates": [str(p)],
            }

    for cand in _candidate_csgo_paths():
        if _is_valid_csgo(cand):
            valid.append({"path": str(cand), "source": "scan"})

    if not valid:
        return {"ok": False, "path": "", "source": "", "candidates": [], "error": "Không tìm thấy CS2 (pak01_dir.vpk)"}

    best = valid[0]
    return {
        "ok": True,
        "path": best["path"],
        "source": best["source"],
        "candidates": [v["path"] for v in valid],
    }


def resolve_game_csgo(configured: str | None = None) -> str:
    """Ưu tiên config nếu còn hợp lệ, không thì auto-detect."""
    if configured and _is_valid_csgo(Path(configured)):
        return str(Path(configured))
    hit = detect_game_csgo()
    if hit.get("ok") and hit.get("path"):
        return str(hit["path"])
    return configured or ""
