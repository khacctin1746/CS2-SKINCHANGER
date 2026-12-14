"""Parse items_game.txt — map vũ khí / dao / găng → đường dẫn asset game."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from app_paths import app_root

_ROOT = app_root()
_ITEMS = _ROOT / "cache" / "game_assets" / "items_game.txt"
_DEFAULT_GAME = Path(r"D:\Steam\steamapps\common\Counter-Strike Global Offensive\game\csgo")


@dataclass
class WeaponAsset:
    def_index: int
    item_class: str
    paint_slot: str
    orig_mat: str
    model_player: str
    is_knife: bool = False
    is_glove: bool = False

    @property
    def model_folder(self) -> str:
        mp = self.model_player.replace("\\", "/")
        m = re.search(r"weapons/models/(.+?)/[^/]+\.vmdl", mp)
        return m.group(1) if m else ""

    @property
    def _model_basename(self) -> str:
        if not self.model_player:
            return ""
        base = self.model_player.replace(".vmdl", "").replace("\\", "/")
        return base.rsplit("/", 1)[-1]

    @property
    def viewmodel_material_paths(self) -> list[str]:
        """Material first-person (model trên tay) — ưu tiên ghi đè overlay."""
        paths: list[str] = []
        slot = self.paint_slot
        orig = self.orig_mat
        folder = self.model_folder
        name = self._model_basename
        if slot and not self.is_knife:
            # OrigMat trống (Galil/USP) → dùng tên slot; có OrigMat → chỉ dùng orig.
            if orig:
                paths.append(f"materials/models/weapons/v_models/{slot}/{orig}.vmat_c")
            else:
                paths.append(f"materials/models/weapons/v_models/{slot}/{slot}.vmat_c")
        if self.is_knife and folder and name:
            paths.append(f"weapons/models/{folder}/materials/{name}.vmat_c")
            short = folder.rsplit("/", 1)[-1]
            paths.append(
                f"weapons/models/{folder}/materials/composite_inputs/{short}_composite_inputs.vmat_c"
            )
        return list(dict.fromkeys(paths))

    @property
    def default_material_paths(self) -> list[str]:
        """File material mặc định có thể ghi đè (relative to csgo/)."""
        paths: list[str] = list(self.viewmodel_material_paths)
        slot = self.paint_slot
        folder = self.model_folder
        name = self._model_basename
        if folder and name and not self.is_knife:
            paths.append(f"weapons/models/{folder}/materials/{name}.vmat_c")
            paths.append(
                f"weapons/models/{folder}/materials/composite_inputs/{name}_composite_inputs.vmat_c"
            )
        if slot:
            paths.append(f"materials/models/weapons/customization/{slot}/{slot}_composite_inputs.vmat_c")
        return list(dict.fromkeys(paths))

    def base_vmat_paths(self) -> list[str]:
        """Đường dẫn .vmat_c mesh chính (KHÔNG composite_inputs) — legacy overlay cần đè."""
        out: list[str] = []
        for p in self.default_material_paths:
            pl = p.lower().replace("\\", "/")
            if not pl.endswith(".vmat_c"):
                continue
            if "composite" in pl:
                continue
            out.append(p)
        return out

    def vmodels_vpk_prefix(self) -> str:
        """Prefix VPK cho texture v_models (vd. materials/models/weapons/v_models/rif_ak47/)."""
        if self.paint_slot:
            return f"materials/models/weapons/v_models/{self.paint_slot}/"
        return ""


def _items_game_text(game_csgo: Path | None = None) -> str:
    cached = _ITEMS
    if cached.exists():
        return cached.read_text(encoding="utf-8", errors="replace")
    root = game_csgo or _DEFAULT_GAME
    vpk_items = root / "pak01_dir.vpk"
    if not vpk_items.exists():
        return ""
    from valve_parsers import VPKFile
    data = VPKFile(str(vpk_items)).get_file_data("scripts/items/items_game.txt")
    text = data.decode("utf-8", errors="replace")
    cached.parent.mkdir(parents=True, exist_ok=True)
    cached.write_text(text, encoding="utf-8")
    return text


def _parse_items_def_map(text: str) -> dict[str, int]:
    """item name (weapon_ak47) -> def_index."""
    out: dict[str, int] = {}
    m = re.search(r'"items"\s*\{', text)
    if not m:
        return out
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
    for entry in re.finditer(r'"(\d+)"\s*\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}', block, re.DOTALL):
        did, body = entry.group(1), entry.group(2)
        name_m = re.search(r'"name"\s*"([^"]+)"', body)
        if name_m:
            out[name_m.group(1)] = int(did)
    return out


def _parse_prefabs(text: str) -> dict[str, WeaponAsset]:
    """prefab / anim_class / item_class → WeaponAsset (def_index filled later)."""
    out: dict[str, WeaponAsset] = {}
    for m in re.finditer(
        r'"(weapon_[^"]+_prefab)"\s*\{([^{}]*(?:\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}[^{}]*)*)\}',
        text,
        re.DOTALL,
    ):
        prefab_key = m.group(1)
        body = m.group(2)
        cls_m = re.search(r'"item_class"\s*"([^"]+)"', body)
        model_m = re.search(r'"model_player"\s*"([^"]+)"', body)
        if not cls_m or not model_m:
            continue
        item_class = cls_m.group(1)
        anim_m = re.search(r'"anim_class"\s*"([^"]+)"', body)
        anim_class = anim_m.group(1) if anim_m else ""
        slot_m = re.search(r'"PaintableMaterial0"\s*\{[^}]*"Name"\s*"([^"]+)"', body, re.DOTALL)
        orig_m = re.search(r'"PaintableMaterial0"\s*\{[^}]*"OrigMat"\s*"([^"]+)"', body, re.DOTALL)
        is_knife = "knife" in prefab_key or "knife" in item_class or "/knife/" in model_m.group(1)
        asset = WeaponAsset(
            def_index=0,
            item_class=item_class,
            paint_slot=slot_m.group(1) if slot_m else "",
            orig_mat=orig_m.group(1) if orig_m else "",
            model_player=model_m.group(1),
            is_knife=is_knife,
        )
        for key in (prefab_key, item_class, anim_class):
            if key:
                out[key] = asset
    return out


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


def _parse_item_entries(text: str) -> dict[int, dict[str, str]]:
    """def_index → fields parsed from items block."""
    out: dict[int, dict[str, str]] = {}
    m = re.search(r'"items"\s*\{', text)
    if not m:
        return out
    block = _extract_brace_block(text, m.end() - 1)
    for entry in re.finditer(r'"(\d+)"\s*\{', block):
        did = int(entry.group(1))
        body = _extract_brace_block(block, entry.end() - 1)
        fields: dict[str, str] = {}
        for key in ("name", "item_class", "model_player", "prefab"):
            km = re.search(rf'"{key}"\s*"([^"]+)"', body)
            if km:
                fields[key] = km.group(1)
        slot_m = None
        orig_m = None
        pm = re.search(r'"PaintableMaterial0"\s*\{', body)
        if pm:
            paint_body = _extract_brace_block(body, pm.end() - 1)
            slot_m = re.search(r'"Name"\s*"([^"]+)"', paint_body)
            orig_m = re.search(r'"OrigMat"\s*"([^"]+)"', paint_body)
        if slot_m:
            fields["paint_slot"] = slot_m.group(1)
        if orig_m:
            fields["orig_mat"] = orig_m.group(1)
        out[did] = fields
    return out


def build_catalog(game_csgo: Path | None = None) -> dict[int, WeaponAsset]:
    text = _items_game_text(game_csgo)
    if not text:
        return {}
    def_map = _parse_items_def_map(text)
    prefabs = _parse_prefabs(text)
    items = _parse_item_entries(text)
    catalog: dict[int, WeaponAsset] = {}

    def _asset_from_prefab(name: str, prefab_ref: str) -> WeaponAsset | None:
        for key in (prefab_ref, name, f"{name}_prefab"):
            hit = prefabs.get(key)
            if hit:
                return hit
        return None

    for did, fields in items.items():
        name = fields.get("name", "")
        if not name.startswith("weapon_"):
            continue
        prefab_ref = fields.get("prefab", "")
        base = _asset_from_prefab(name, prefab_ref)
        model = fields.get("model_player", "") or (base.model_player if base else "")
        if not base and not model:
            continue
        is_knife = name.startswith("weapon_knife")
        catalog[did] = WeaponAsset(
            def_index=did,
            item_class=name,
            paint_slot=fields.get("paint_slot", "") or (base.paint_slot if base else ""),
            orig_mat=fields.get("orig_mat", "") or (base.orig_mat if base else ""),
            model_player=model or (base.model_player if base else ""),
            is_knife=is_knife,
        )

    for item_class, asset in prefabs.items():
        if item_class.endswith("_prefab"):
            continue
        did = def_map.get(item_class)
        if did is None or did in catalog:
            continue
        catalog[did] = WeaponAsset(
            def_index=did,
            item_class=item_class,
            paint_slot=asset.paint_slot,
            orig_mat=asset.orig_mat,
            model_player=asset.model_player,
            is_knife=asset.is_knife,
        )
    return catalog


def paint_vpk_patterns(internal_name: str, *, glove: bool = False) -> list[str]:
    key = internal_name.lower()
    if glove:
        return [
            f"gloves/paints/{key}.vcompmat_c",
            f"gloves/paints/{key}.vmat_c",
            f"materials/models/weapons/customization/paints_gloves/{key}.vmat_c",
        ]
    return [
        f"weapons/paints/legacy/{key}.vcompmat_c",
        f"weapons/paints/legacy/{key}",
        f"weapons/paints/community/{key}.vcompmat_c",
        f"weapons/paints/community/{key}",
        f"weapons/paints/gunsmith/{key}.vcompmat_c",
        f"weapons/paints/gunsmith/{key}",
        f"materials/models/weapons/customization/paints/vmats/{key}.vmat_c",
        f"materials/models/weapons/customization/paints/vmats/{key}",
        f"materials/models/weapons/customization/paints/gunsmith/",
        f"materials/models/weapons/customization/paints/custom/",
        f"weapons/paints/community/",
        f"items/assets/paintkits/{key}",
        f"items/assets/paintkits/",
    ]
