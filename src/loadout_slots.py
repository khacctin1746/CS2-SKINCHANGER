"""Loadout CS2 — slot CT/T, def_index, đường dẫn material default trong game/csgo/."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from weapon_catalog import WeaponAsset, build_catalog

_DEFAULT_GAME = Path(r"D:\Steam\steamapps\common\Counter-Strike Global Offensive\game\csgo")

# def_index → tên hiển thị (theo loadout CS2)
_WEAPON_NAMES: dict[int, str] = {
    1: "Desert Eagle", 2: "Dual Berettas", 3: "Five-SeveN", 4: "Glock-18",
    7: "AK-47", 8: "AUG", 9: "AWP", 10: "FAMAS", 11: "G3SG1", 13: "Galil AR",
    14: "M249", 16: "M4A4", 17: "MAC-10", 19: "P90", 23: "MP5-SD", 24: "UMP-45",
    25: "XM1014", 26: "PP-Bizon", 27: "MAG-7", 28: "Negev", 29: "Sawed-Off",
    30: "Tec-9", 31: "Zeus x27", 32: "P2000", 33: "MP7", 34: "MP9", 35: "Nova",
    36: "P250", 38: "SCAR-20", 39: "SG 553", 40: "SSG 08", 60: "M4A1-S",
    61: "USP-S", 63: "CZ75-Auto", 64: "R8 Revolver",
    42: "Knife (CT default)", 59: "Knife (T default)",
    500: "Bayonet", 503: "Classic Knife", 505: "Flip Knife", 506: "Gut Knife",
    507: "Karambit", 508: "M9 Bayonet", 509: "Huntsman", 512: "Falchion",
    514: "Bowie", 515: "Butterfly", 516: "Shadow Daggers", 517: "Paracord",
    518: "Survival", 519: "Ursus", 520: "Navaja", 521: "Nomad", 522: "Stiletto",
    523: "Talon", 525: "Skeleton", 526: "Kukri",
}

# Dao / găng mặc định khi không có trong catalog prefab
_FALLBACK_PATHS: dict[int, list[str]] = {
    42: [
        "weapons/models/knife/knife_default_ct/materials/knife_default_ct.vmat_c",
        "weapons/models/knife/knife_default_ct/materials/composite_inputs/knife_default_ct_composite_inputs.vmat_c",
        "materials/models/weapons/v_models/knife/knife_default_ct/knife_default_ct.vmat_c",
    ],
    59: [
        "weapons/models/knife/knife_default_t/materials/knife_default_t.vmat_c",
        "weapons/models/knife/knife_default_t/materials/composite_inputs/knife_default_t_composite_inputs.vmat_c",
        "materials/models/weapons/v_models/knife/knife_default_t/knife_default_t.vmat_c",
    ],
}

_GLOVE_DEFAULT_PATHS = {
    "ct": [
        "materials/models/weapons/v_models/arms/glove_hardknuckle/glove_hardknuckle.vmat_c",
        "materials/models/weapons/customization/gloves/glove_hardknuckle/glove_hardknuckle.vmat_c",
    ],
    "t": [
        "materials/models/weapons/v_models/arms/glove_bloodhound/glove_bloodhound.vmat_c",
        "materials/models/weapons/customization/gloves/glove_bloodhound/glove_bloodhound.vmat_c",
    ],
    "both": [
        "materials/models/weapons/customization/gloves/glove_sporty/glove_sporty.vmat_c",
    ],
}


@dataclass
class LoadoutSlot:
    slot_id: str
    label: str
    category: str
    def_index: int
    team: str  # "ct" | "t" | "shared"
    weapon_id: str = ""

    @property
    def weapon_display(self) -> str:
        return _WEAPON_NAMES.get(self.def_index, f"def {self.def_index}")


# Slot theo bố cục loadout CS2 (giống menu in-game)
CT_SLOTS: list[LoadoutSlot] = [
    LoadoutSlot("ct_start", "Starting Pistol", "Pistols", 61, "ct", "weapon_usp_silencer"),
    LoadoutSlot("ct_deagle", "Desert Eagle", "Pistols", 1, "ct", "weapon_deagle"),
    LoadoutSlot("ct_p250", "P250", "Pistols", 36, "ct", "weapon_p250"),
    LoadoutSlot("ct_fiveseven", "Five-SeveN", "Pistols", 3, "ct", "weapon_fiveseven"),
    LoadoutSlot("ct_mp9", "MP9", "SMG", 34, "ct", "weapon_mp9"),
    LoadoutSlot("ct_mp7", "MP7", "SMG", 33, "ct", "weapon_mp7"),
    LoadoutSlot("ct_ump", "UMP-45", "SMG", 24, "ct", "weapon_ump45"),
    LoadoutSlot("ct_p90", "P90", "SMG", 19, "ct", "weapon_p90"),
    LoadoutSlot("ct_famas", "FAMAS", "Rifles", 10, "ct", "weapon_famas"),
    LoadoutSlot("ct_m4a4", "M4A4", "Rifles", 16, "ct", "weapon_m4a1"),
    LoadoutSlot("ct_m4a1s", "M4A1-S", "Rifles", 60, "ct", "weapon_m4a1_silencer"),
    LoadoutSlot("ct_aug", "AUG", "Rifles", 8, "ct", "weapon_aug"),
    LoadoutSlot("ct_awp", "AWP", "Rifles", 9, "ct", "weapon_awp"),
    LoadoutSlot("ct_ssg", "SSG 08", "Rifles", 40, "ct", "weapon_ssg08"),
    LoadoutSlot("ct_scar", "SCAR-20", "Rifles", 38, "ct", "weapon_scar20"),
    LoadoutSlot("ct_nova", "Nova", "Heavy", 35, "ct", "weapon_nova"),
    LoadoutSlot("ct_xm", "XM1014", "Heavy", 25, "ct", "weapon_xm1014"),
    LoadoutSlot("ct_m249", "M249", "Heavy", 14, "ct", "weapon_m249"),
    LoadoutSlot("ct_zeus", "Zeus x27", "Gear", 31, "ct", "weapon_taser"),
    LoadoutSlot("ct_knife", "Knife (CT)", "Melee", 42, "ct", "weapon_knife"),
    LoadoutSlot("ct_gloves", "Gloves (CT)", "Gloves", 0, "ct", "studded_bloodhound_gloves"),
]

T_SLOTS: list[LoadoutSlot] = [
    LoadoutSlot("t_start", "Starting Pistol", "Pistols", 4, "t", "weapon_glock"),
    LoadoutSlot("t_deagle", "Desert Eagle", "Pistols", 1, "t", "weapon_deagle"),
    LoadoutSlot("t_tec9", "Tec-9", "Pistols", 30, "t", "weapon_tec9"),
    LoadoutSlot("t_glock", "Glock-18", "Pistols", 4, "t", "weapon_glock"),
    LoadoutSlot("t_mac10", "MAC-10", "SMG", 17, "t", "weapon_mac10"),
    LoadoutSlot("t_mp5", "MP5-SD", "SMG", 23, "t", "weapon_mp5sd"),
    LoadoutSlot("t_ump", "UMP-45", "SMG", 24, "t", "weapon_ump45"),
    LoadoutSlot("t_p90", "P90", "SMG", 19, "t", "weapon_p90"),
    LoadoutSlot("t_bizon", "PP-Bizon", "SMG", 26, "t", "weapon_bizon"),
    LoadoutSlot("t_galil", "Galil AR", "Rifles", 13, "t", "weapon_galilar"),
    LoadoutSlot("t_ak47", "AK-47", "Rifles", 7, "t", "weapon_ak47"),
    LoadoutSlot("t_sg553", "SG 553", "Rifles", 39, "t", "weapon_sg556"),
    LoadoutSlot("t_awp", "AWP", "Rifles", 9, "t", "weapon_awp"),
    LoadoutSlot("t_ssg", "SSG 08", "Rifles", 40, "t", "weapon_ssg08"),
    LoadoutSlot("t_g3sg1", "G3SG1", "Rifles", 11, "t", "weapon_g3sg1"),
    LoadoutSlot("t_sawedoff", "Sawed-Off", "Heavy", 29, "t", "weapon_sawedoff"),
    LoadoutSlot("t_mag7", "MAG-7", "Heavy", 27, "t", "weapon_mag7"),
    LoadoutSlot("t_negev", "Negev", "Heavy", 28, "t", "weapon_negev"),
    LoadoutSlot("t_zeus", "Zeus x27", "Gear", 31, "t", "weapon_taser"),
    LoadoutSlot("t_knife", "Knife (T)", "Melee", 59, "t", "weapon_knife_t"),
    LoadoutSlot("t_gloves", "Gloves (T)", "Gloves", 0, "t", "studded_bloodhound_gloves"),
]

# Fallback cũ (config trước khi tách CT/T) — vẫn dùng nếu CT/T trống.
SHARED_SLOTS: list[LoadoutSlot] = [
    LoadoutSlot("knife", "Knife (chung)", "Melee", 507, "shared", "weapon_knife"),
    LoadoutSlot("gloves", "Gloves (chung)", "Gloves", 0, "shared", "studded_bloodhound_gloves"),
]

_KNIFE_SLOT_IDS = frozenset({"knife", "ct_knife", "t_knife"})
_GLOVE_SLOT_IDS = frozenset({"gloves", "ct_gloves", "t_gloves"})


def is_knife_slot(slot_id: str) -> bool:
    return slot_id in _KNIFE_SLOT_IDS


def is_glove_slot(slot_id: str) -> bool:
    return slot_id in _GLOVE_SLOT_IDS


def canonical_team_for_slot(slot_id: str) -> str:
    """Suy ra team chuẩn từ slot_id."""
    sid = str(slot_id or "").lower()
    if sid.startswith("ct_"):
        return "ct"
    if sid.startswith("t_"):
        return "t"
    if sid in ("knife", "gloves"):
        return "shared"
    slot = slot_by_id(sid)
    return slot.team if slot else "shared"


def normalize_loadout_team_slots(loadout: dict) -> dict:
    """Dọn dữ liệu lỗi: slot CT/T bị lưu nhầm team."""
    out = {
        "ct": dict(loadout.get("ct") or {}),
        "t": dict(loadout.get("t") or {}),
        "shared": dict(loadout.get("shared") or {}),
    }
    moved: dict[str, dict] = {"ct": {}, "t": {}, "shared": {}}
    for team_key in ("ct", "t", "shared"):
        bucket = out[team_key]
        for slot_id, item in list(bucket.items()):
            canonical = canonical_team_for_slot(slot_id)
            if canonical == team_key:
                continue
            moved[canonical][slot_id] = item
            bucket.pop(slot_id, None)
    for team_key in ("ct", "t", "shared"):
        for slot_id, item in moved[team_key].items():
            # Không đè slot hợp lệ đã có sẵn trong đúng team.
            out[team_key].setdefault(slot_id, item)
    return out


def migrate_team_cosmetics(loadout: dict) -> dict:
    """Copy dao/găng shared → CT/T nếu slot phe còn trống (config cũ)."""
    loadout = normalize_loadout_team_slots(loadout)
    shared = loadout["shared"]
    if shared.get("knife"):
        loadout["ct"].setdefault("ct_knife", dict(shared["knife"]))
        loadout["t"].setdefault("t_knife", dict(shared["knife"]))
    if shared.get("gloves"):
        loadout["ct"].setdefault("ct_gloves", dict(shared["gloves"]))
        loadout["t"].setdefault("t_gloves", dict(shared["gloves"]))
    return loadout


def all_slots() -> list[LoadoutSlot]:
    return CT_SLOTS + T_SLOTS + SHARED_SLOTS


def slot_by_id(slot_id: str) -> LoadoutSlot | None:
    for s in all_slots():
        if s.slot_id == slot_id:
            return s
    return None


def default_asset_paths(
    slot: LoadoutSlot,
    game_csgo: Path | None = None,
    *,
    team_hint: str = "ct",
) -> list[str]:
    """Đường dẫn relative (trong game/csgo/) tới material default của slot."""
    root = game_csgo or _DEFAULT_GAME
    rel_paths: list[str] = []

    if is_glove_slot(slot.slot_id):
        hint = slot.team if slot.team in ("ct", "t") else team_hint
        rel_paths.extend(_GLOVE_DEFAULT_PATHS.get(hint, []))
        rel_paths.extend(_GLOVE_DEFAULT_PATHS["both"])
        return rel_paths

    if is_knife_slot(slot.slot_id):
        catalog = build_catalog(root)
        asset = catalog.get(slot.def_index)
        if asset:
            rel_paths.extend(asset.default_material_paths)
        for did in (42, 59):
            rel_paths.extend(_FALLBACK_PATHS.get(did, []))
        return list(dict.fromkeys(rel_paths))

    catalog = build_catalog(root)
    asset: WeaponAsset | None = catalog.get(slot.def_index)
    if asset:
        rel_paths.extend(asset.default_material_paths)
        if asset.model_player:
            rel_paths.append(asset.model_player.replace("\\", "/"))
    if slot.def_index in _FALLBACK_PATHS:
        rel_paths.extend(_FALLBACK_PATHS[slot.def_index])
    return list(dict.fromkeys(rel_paths))


def absolute_asset_paths(slot: LoadoutSlot, game_csgo: Path | None = None, *, team_hint: str = "ct") -> list[str]:
    root = game_csgo or _DEFAULT_GAME
    return [str(root / p.replace("/", "\\")) for p in default_asset_paths(slot, root, team_hint=team_hint)]


def loadout_to_skins(loadout: dict) -> list[dict]:
    """Chuyển loadout {ct,t,shared} → list skins cho config cũ."""
    loadout = normalize_loadout_team_slots(loadout)
    out: list[dict] = []
    seen: set[str] = set()
    for team_key in ("ct", "t", "shared"):
        for slot_id, item in (loadout.get(team_key) or {}).items():
            if not item or not item.get("skin"):
                continue
            name = item["skin"]
            phase = str(item.get("phase") or "").strip()
            paint = item.get("paint_kit")
            # Giữ riêng từng slot (CT dao ≠ T dao dù cùng skin).
            key = f"{team_key}:{slot_id}:{name}|{phase}|{paint}"
            if key in seen:
                continue
            seen.add(key)
            row = {
                "skin": name,
                "wear": item.get("wear", 0.01),
                "seed": item.get("seed", 0),
                "stattrak": item.get("stattrak", False),
                "slot": slot_id,
                "team": team_key,
            }
            if phase:
                row["phase"] = phase
            if paint not in (None, ""):
                try:
                    row["paint_kit"] = int(paint)
                except (TypeError, ValueError):
                    pass
            out.append(row)
    return out


def skins_to_loadout(skins: list[dict]) -> dict:
    """Nâng cấp config skins cũ → loadout (gán vào slot phù hợp nếu có)."""
    loadout: dict = {"ct": {}, "t": {}, "shared": {}}
    catalog = {s.def_index: s for s in all_slots()}
    by_def: dict[int, LoadoutSlot] = {}
    for s in all_slots():
        if s.def_index and s.def_index not in by_def:
            by_def[s.def_index] = s

    for item in skins:
        name = item.get("skin", "")
        if not name:
            continue
        slot_id = item.get("slot")
        team = item.get("team", "shared")
        entry = {
            "skin": name,
            "wear": item.get("wear", 0.01),
            "seed": item.get("seed", 0),
            "stattrak": item.get("stattrak", False),
        }
        if item.get("phase"):
            entry["phase"] = item.get("phase")
        if item.get("paint_kit") not in (None, ""):
            try:
                entry["paint_kit"] = int(item["paint_kit"])
            except (TypeError, ValueError):
                pass
        if slot_id and team in loadout:
            team_fixed = canonical_team_for_slot(slot_id)
            if team_fixed not in loadout:
                team_fixed = team
            loadout[team_fixed][slot_id] = entry
            continue
        # Thử map theo tên vũ khí trong skin string
        low = name.lower()
        placed = False
        for s in all_slots():
            wn = s.weapon_display.lower().replace("-", "")
            if wn in low.replace("-", "").replace(" ", ""):
                key = "shared" if s.team == "shared" else s.team
                loadout[key][s.slot_id] = entry
                placed = True
                break
        if not placed and ("knife" in low or "karambit" in low or "bayonet" in low):
            # Gán cả CT/T + shared để config cũ vẫn chạy hai phe.
            loadout["ct"]["ct_knife"] = dict(entry)
            loadout["t"]["t_knife"] = dict(entry)
            loadout["shared"]["knife"] = entry
        elif not placed and "glove" in low:
            loadout["ct"]["ct_gloves"] = dict(entry)
            loadout["t"]["t_gloves"] = dict(entry)
            loadout["shared"]["gloves"] = entry

    return loadout
