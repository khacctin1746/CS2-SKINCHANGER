"""Cơ sở dữ liệu skin: tải danh sách skin CS2 và tra cứu theo tên.

Dữ liệu lấy từ dự án CSGO-API (ByMykel) — chứa toàn bộ skin, paint_index và
weapon_id (item definition index). Tool dùng nó để chuyển tên thân thiện
(vd: "AK-47 | Redline") thành cặp số (defindex, paintkit) mà game hiểu.

Doppler / Gamma Doppler: cùng một tên market nhưng nhiều paint_index (phase).
Ruby/Sapphire/Black Pearl = Doppler thường; Emerald = Gamma Doppler.
"""

from __future__ import annotations

import json
import os
import time
from dataclasses import dataclass

import requests

from app_paths import cache_dir

_SKINS_URL = "https://raw.githubusercontent.com/ByMykel/CSGO-API/main/public/api/en/skins.json"
_CACHE_DIR = str(cache_dir())
_SKINS_CACHE = os.path.join(_CACHE_DIR, "skins.json")
# Valve chỉ thêm skin khi ra case/operation — 7 ngày là dư.
_CACHE_TTL_SEC = 7 * 24 * 3600
_FETCH_TIMEOUT_SEC = 15

# paint_index → tên phase (khi API thiếu field phase).
_PAINT_PHASE_HINT: dict[int, str] = {
    # Classic Doppler
    415: "Ruby",
    416: "Sapphire",
    417: "Black Pearl",
    418: "Phase 1",
    419: "Phase 2",
    420: "Phase 3",
    421: "Phase 4",
    617: "Black Pearl",
    618: "Phase 2",
    619: "Sapphire",
    852: "Phase 1",
    853: "Phase 2",
    854: "Phase 3",
    855: "Phase 4",
    # Gamma Doppler
    568: "Emerald",
    569: "Phase 1",
    570: "Phase 2",
    571: "Phase 3",
    572: "Phase 4",
    1119: "Emerald",
    1120: "Phase 1",
    1121: "Phase 2",
    1122: "Phase 3",
    1123: "Phase 4",
}


# ByMykel rarity.id → catalog key (consumer…extraordinary).
_RARITY_ID_MAP: dict[str, str] = {
    "rarity_common_weapon": "consumer",
    "rarity_uncommon_weapon": "industrial",
    "rarity_rare_weapon": "milspec",
    "rarity_mythical_weapon": "restricted",
    "rarity_legendary_weapon": "classified",
    "rarity_ancient_weapon": "covert",
    "rarity_ancient": "extraordinary",
    "rarity_contraband_weapon": "contraband",
    "rarity_immortal_weapon": "contraband",
    "rarity_common": "consumer",
    "rarity_uncommon": "industrial",
    "rarity_rare": "milspec",
    "rarity_mythical": "restricted",
    "rarity_legendary": "classified",
}

_RARITY_NAME_MAP: dict[str, str] = {
    "consumer grade": "consumer",
    "industrial grade": "industrial",
    "mil-spec grade": "milspec",
    "mil-spec": "milspec",
    "restricted": "restricted",
    "classified": "classified",
    "covert": "covert",
    "contraband": "contraband",
    "extraordinary": "extraordinary",
}

# CS2 items_game rarity value (CEconItem bitfield) — Andromeda/hub color.
_RARITY_SCHEMA_VALUE: dict[str, int] = {
    "consumer": 1,
    "industrial": 2,
    "milspec": 3,
    "restricted": 4,
    "classified": 5,
    "covert": 6,
    "extraordinary": 6,  # gloves: same red as Covert
    "contraband": 7,
}


def rarity_schema_value(
    catalog_id: str,
    *,
    knife: bool = False,
    glove: bool = False,
) -> int:
    """Map catalog id → schema rarity int for SOC inject / weapon selection."""
    key = (catalog_id or "").strip().lower()
    if key in _RARITY_SCHEMA_VALUE:
        return _RARITY_SCHEMA_VALUE[key]
    if knife or glove:
        return 6
    return 1


def _parse_rarity(item: dict) -> tuple[str, str, str]:
    """Return (catalog_id, display_name, color_hex) from ByMykel rarity object."""
    raw = item.get("rarity")
    if raw is None:
        return "", "", ""
    if isinstance(raw, str):
        key = _RARITY_NAME_MAP.get(raw.strip().lower(), raw.strip().lower())
        return key, raw, ""
    if not isinstance(raw, dict):
        return "", "", ""
    rid = str(raw.get("id") or "").strip()
    name = str(raw.get("name") or "").strip()
    color = str(raw.get("color") or "").strip()
    key = _RARITY_ID_MAP.get(rid) or _RARITY_NAME_MAP.get(name.lower()) or ""
    return key, name, color


@dataclass
class SkinEntry:
    name: str            # "AK-47 | Redline" / "★ Butterfly Knife | Gamma Doppler"
    weapon_name: str     # "AK-47"
    weapon_id: str       # "weapon_ak47"
    def_index: int       # 7
    paint_index: int     # 282 / 568 Emerald / 415 Ruby ...
    min_float: float
    max_float: float
    category: str        # "sfui_invpanel_filter_knives", ...
    image: str = ""      # URL preview PNG (Steam CDN qua ByMykel API)
    phase: str = ""      # "Emerald", "Ruby", "Sapphire", "Black Pearl", "Phase 1"...
    rarity: str = ""     # consumer | industrial | milspec | ...
    rarity_name: str = ""  # "Restricted", "Covert", ...
    rarity_color: str = ""  # "#8847ff"

    @property
    def is_knife(self) -> bool:
        return self.category == "sfui_invpanel_filter_melee"

    @property
    def is_glove(self) -> bool:
        return self.category == "sfui_invpanel_filter_gloves"

    @property
    def display_name(self) -> str:
        if self.phase:
            return f"{self.name} ({self.phase})"
        return self.name

    @property
    def is_doppler_family(self) -> bool:
        low = self.name.lower()
        return "doppler" in low or bool(self.phase)


def _normalize_phase(raw) -> str:
    if raw is None:
        return ""
    if isinstance(raw, dict):
        raw = raw.get("name") or raw.get("id") or ""
    return str(raw).strip()


def _phase_for_item(item: dict, paint: int) -> str:
    phase = _normalize_phase(item.get("phase"))
    if phase:
        return phase
    return _PAINT_PHASE_HINT.get(int(paint), "")


def _read_cache() -> list[dict] | None:
    try:
        with open(_SKINS_CACHE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception:  # noqa: BLE001
        return None
    return data if isinstance(data, list) and data else None


def _fetch_and_cache() -> list[dict]:
    resp = requests.get(_SKINS_URL, timeout=_FETCH_TIMEOUT_SEC)
    resp.raise_for_status()
    data = resp.json()
    tmp = _SKINS_CACHE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f)
    os.replace(tmp, _SKINS_CACHE)
    return data


def _load_raw() -> list[dict]:
    """Cache trước, mạng sau.

    Trước đây hàm này GET GitHub (~5MB, timeout 30s) mỗi lần dựng SkinDatabase và
    chỉ đụng tới cache khi mạng lỗi — nghĩa là mọi lần mở tool đều chờ tải xong
    mới có thư viện skin, và mạng chậm/chặn thì treo tới 30 giây. Danh mục skin
    chỉ đổi khi Valve ra case mới nên đọc đĩa là đủ; chỉ tải lại khi cache thiếu
    hoặc đã quá hạn.
    """
    os.makedirs(_CACHE_DIR, exist_ok=True)

    fresh = False
    try:
        age = time.time() - os.path.getmtime(_SKINS_CACHE)
        fresh = age < _CACHE_TTL_SEC
    except OSError:
        fresh = False

    if fresh:
        cached = _read_cache()
        if cached is not None:
            return cached

    try:
        return _fetch_and_cache()
    except Exception as exc:  # noqa: BLE001
        # Cache hết hạn vẫn dùng được: danh mục cũ hơn Valve vài case còn hơn
        # không mở được tool.
        cached = _read_cache()
        if cached is not None:
            print(f"[skins] Không tải được ({exc}); dùng cache.")
            return cached
        raise RuntimeError(f"Không tải được database skin: {exc}") from exc


class SkinDatabase:
    def __init__(self) -> None:
        self.entries: list[SkinEntry] = []
        for item in _load_raw():
            weapon = item.get("weapon") or {}
            def_index = weapon.get("weapon_id")
            paint = item.get("paint_index")
            if def_index is None or paint is None:
                continue
            category = (item.get("category") or {}).get("id", "")
            try:
                paint_i = int(paint)
                rarity_id, rarity_name, rarity_color = _parse_rarity(item)
                self.entries.append(
                    SkinEntry(
                        name=item.get("name", ""),
                        weapon_name=weapon.get("name", ""),
                        weapon_id=weapon.get("id", ""),
                        def_index=int(def_index),
                        paint_index=paint_i,
                        min_float=float(item.get("min_float", 0.0) or 0.0),
                        max_float=float(item.get("max_float", 1.0) or 1.0),
                        category=category,
                        image=str(item.get("image") or ""),
                        phase=_phase_for_item(item, paint_i),
                        rarity=rarity_id,
                        rarity_name=rarity_name,
                        rarity_color=rarity_color,
                    )
                )
            except (TypeError, ValueError):
                continue

        # name.lower → list variants (Doppler giữ đủ Ruby/Emerald/…).
        self._by_name: dict[str, list[SkinEntry]] = {}
        # Mọi bộ lọc của UI (mở 1 khẩu súng, tab dao, tab găng) trước đây đều
        # duyệt hết ~2100 entry mỗi request. Dựng index 1 lần lúc load.
        self._by_def: dict[int, list[SkinEntry]] = {}
        self._by_paint: dict[int, SkinEntry] = {}
        self._knives: list[SkinEntry] = []
        self._gloves: list[SkinEntry] = []
        # search() gọi .lower() trên name+phase của TỪNG entry cho TỪNG từ khoá,
        # mỗi lần gõ phím. Hạ sẵn một lần ở đây.
        self._haystack: list[str] = []
        for e in self.entries:
            self._by_name.setdefault(e.name.lower(), []).append(e)
            self._by_def.setdefault(e.def_index, []).append(e)
            self._by_paint.setdefault(e.paint_index, e)
            if e.is_knife:
                self._knives.append(e)
            if e.is_glove:
                self._gloves.append(e)
            self._haystack.append(f"{e.name}\n{e.phase}".lower())

    def by_def_index(self, def_index: int) -> list[SkinEntry]:
        return self._by_def.get(int(def_index), [])

    def knives(self) -> list[SkinEntry]:
        return self._knives

    def gloves(self) -> list[SkinEntry]:
        return self._gloves

    def find_exact(self, name: str) -> SkinEntry | None:
        """Lookup theo tên — nếu nhiều phase, ưu tiên Phase 4 rồi entry đầu."""
        return self.find(name)

    def rarity_schema_for_paint(
        self,
        paint_kit: int,
        *,
        knife: bool = False,
        glove: bool = False,
    ) -> int:
        """Schema rarity cho paint_kit — dùng lúc inject hub (màu rarity đúng)."""
        try:
            pk = int(paint_kit)
        except (TypeError, ValueError):
            return rarity_schema_value("", knife=knife, glove=glove)
        if pk <= 0:
            return rarity_schema_value("", knife=knife, glove=glove)
        e = self._by_paint.get(pk)
        if e is not None:
            return rarity_schema_value(
                e.rarity,
                knife=knife or e.is_knife,
                glove=glove or e.is_glove,
            )
        return rarity_schema_value("", knife=knife, glove=glove)

    def find(
        self,
        name: str,
        *,
        phase: str | None = None,
        paint_kit: int | None = None,
    ) -> SkinEntry | None:
        variants = self._by_name.get(name.strip().lower()) or []
        if not variants:
            return None
        if paint_kit is not None:
            try:
                pk = int(paint_kit)
            except (TypeError, ValueError):
                pk = -1
            for e in variants:
                if e.paint_index == pk:
                    return e
        if phase:
            want = phase.strip().lower()
            for e in variants:
                if e.phase.lower() == want:
                    return e
            # Cho phép "p2" / "phase2" → Phase 2
            compact = want.replace(" ", "")
            for e in variants:
                if e.phase.lower().replace(" ", "") == compact:
                    return e
            aliases = {
                "emerald": "emerald",
                "ruby": "ruby",
                "sapphire": "sapphire",
                "blackpearl": "black pearl",
                "bp": "black pearl",
                "p1": "phase 1",
                "p2": "phase 2",
                "p3": "phase 3",
                "p4": "phase 4",
                "phase1": "phase 1",
                "phase2": "phase 2",
                "phase3": "phase 3",
                "phase4": "phase 4",
            }
            mapped = aliases.get(compact)
            if mapped:
                for e in variants:
                    if e.phase.lower() == mapped:
                        return e
        # Không chỉ định phase: giữ hành vi cũ gần Phase 4 (phổ biến / trước đây last-wins).
        for prefer in ("Phase 4", "Phase 2", "Emerald", "Ruby", "Sapphire"):
            for e in variants:
                if e.phase == prefer:
                    return e
        return variants[0]

    def phases_for(self, name: str) -> list[SkinEntry]:
        """Mọi biến thể phase của cùng một tên skin (Doppler / Gamma…)."""
        return list(self._by_name.get(name.strip().lower()) or [])

    def search(
        self,
        query: str,
        limit: int = 40,
        pool: list[SkinEntry] | None = None,
    ) -> list[SkinEntry]:
        """Tìm gần đúng: mọi từ trong query đều phải xuất hiện trong tên (+ phase)."""
        terms = query.lower().split()
        if pool is None:
            hay = self._haystack
            results = [
                e for i, e in enumerate(self.entries)
                if all(t in hay[i] for t in terms)
            ]
        else:
            results = [
                e for e in pool
                if all(
                    t in e.name.lower() or t in e.phase.lower()
                    for t in terms
                )
            ]
        results.sort(key=lambda e: (len(e.name), e.phase or "", e.paint_index))
        return results[:limit]

    def weapon_id_to_def_index(self) -> dict[str, int]:
        """Bảng weapon_id (vd 'weapon_ak47') -> def_index, để đọc config."""
        return {e.weapon_id: e.def_index for e in self.entries if e.weapon_id}

    def knife_def_indexes(self) -> set[int]:
        """Tập def_index của tất cả các loại dao (kể cả dao mặc định)."""
        idx = {e.def_index for e in self.entries if e.is_knife}
        # Dao mặc định của CT (42) và T (59) không có skin nên không nằm trong DB.
        idx.update({42, 59})
        return idx
