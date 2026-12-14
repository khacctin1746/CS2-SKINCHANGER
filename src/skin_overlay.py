"""Ghi đè file skin CS2: trích từ VPK → cache → copy vào folder game (loose override).

Chế độ overlay-only (khuyên dùng):
  1. Chạy tool TRƯỚC khi mở CS2
  2. Tool trích skin từ VPK + ghi đè file default trong game/csgo/
  3. Mở CS2 bình thường → skin hiện như đã cấu hình (client-side)
"""

from __future__ import annotations

import json
import os
import shutil
from pathlib import Path

from config import ResolvedConfig
from find_paint import find_paint
import app_log
from weapon_catalog import WeaponAsset, build_catalog, paint_vpk_patterns

from app_paths import app_root

_ROOT = app_root()
_CACHE = _ROOT / "cache" / "game_assets"
_FILES = _CACHE / "files"
_BACKUP = _CACHE / "backup"
_MANIFEST = _CACHE / "manifest.json"
_OVERLAY_STATE = _CACHE / "overlay_state.json"
_DEFAULT_GAME = Path(r"D:\Steam\steamapps\common\Counter-Strike Global Offensive\game\csgo")

_SKIN_KEYWORDS = (
    "weapons/paints/",
    "materials/models/weapons/",
    "gloves/paints/",
    "items/assets/paintkits/",
    "characters/models/shared/arms/",
    "weapons/models/knife/",
)

# Cache list_files() — gọi lại mỗi paint = treo hàng phút không log.
_vpk_list_cache: dict[str, list[str]] = {}
_vpk_obj_cache: dict[str, object] = {}


def _game_key(game_csgo: Path) -> str:
    try:
        return str(game_csgo.resolve()).lower()
    except OSError:
        return str(game_csgo).lower()


def _vpk(game_csgo: Path):
    from valve_parsers import VPKFile
    key = _game_key(game_csgo)
    hit = _vpk_obj_cache.get(key)
    if hit is not None:
        return hit
    vpk = VPKFile(str(game_csgo / "pak01_dir.vpk"))
    _vpk_obj_cache[key] = vpk
    return vpk


def _vpk_all_files(game_csgo: Path) -> list[str]:
    key = _game_key(game_csgo)
    cached = _vpk_list_cache.get(key)
    if cached is not None:
        return cached
    app_log.info("Doc danh sach file VPK (lan dau co the 10-40s)...")
    vpk = _vpk(game_csgo)
    files = vpk.list_files()
    _vpk_list_cache[key] = files
    app_log.info(f"VPK san sang: {len(files)} file")
    return files


def clear_vpk_cache() -> None:
    _vpk_list_cache.clear()
    _vpk_obj_cache.clear()


def _match_vpk_files(all_files: list[str], internal_name: str, glove: bool) -> list[str]:
    key = internal_name.lower()
    hits: set[str] = set()
    for f in all_files:
        fl = f.lower().replace("\\", "/")
        if key not in fl:
            continue
        if any(k in fl for k in _SKIN_KEYWORDS):
            hits.add(f)
    for pat in paint_vpk_patterns(internal_name, glove=glove):
        if pat.endswith("/"):
            hits.update(x for x in all_files if pat in x.lower() and key in x.lower())
        else:
            for f in all_files:
                if f.lower().replace("\\", "/").endswith(pat.lower()):
                    hits.add(f)
    return sorted(hits)


def _internal_name(paint_index: int, game_csgo: Path | None = None) -> str:
    from paint_lookup import lookup_paint_internal

    manifest = {}
    if _MANIFEST.exists():
        manifest = json.loads(_MANIFEST.read_text(encoding="utf-8"))
    info = manifest.get("paints", {}).get(str(paint_index))
    if info and info.get("internal_name"):
        return info["internal_name"]
    name = lookup_paint_internal(paint_index)
    if name:
        return name
    hits = find_paint(str(paint_index))
    if hits:
        return hits[0][1]
    return ""


def extract_paint(
    paint_index: int,
    game_csgo: Path | None = None,
    *,
    glove: bool = False,
    quiet: bool = True,
) -> list[str]:
    """Trích 1 paint kit từ VPK → cache/files. Trả list path local."""
    root = game_csgo or _DEFAULT_GAME
    internal = _internal_name(paint_index, root)
    if not internal:
        if not quiet:
            print(f"[overlay] Không tìm thấy tên nội bộ paint #{paint_index}")
        app_log.warn(f"Paint #{paint_index}: khong co ten noi bo")
        return []

    vpk = _vpk(root)
    all_files = _vpk_all_files(root)
    related = _match_vpk_files(all_files, internal, glove=glove)
    if not related:
        if not quiet:
            print(f"[overlay] Không có file VPK cho {internal}")
        app_log.warn(f"Paint #{paint_index} ({internal}): khong thay file trong VPK")
        return []

    extracted: list[str] = []
    manifest = json.loads(_MANIFEST.read_text(encoding="utf-8")) if _MANIFEST.exists() else {
        "paints": {},
    }
    entry = manifest.setdefault("paints", {}).setdefault(str(paint_index), {})
    entry.update({
        "internal_name": internal,
        "vpk_files": related,
        "extracted": [],
    })

    new_files = 0
    for vpk_path in related:
        dest = _FILES / vpk_path.replace("/", os.sep)
        if dest.exists() and dest.stat().st_size > 0:
            extracted.append(str(dest))
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        try:
            data = vpk.get_file_data(vpk_path)
            if data:
                dest.write_bytes(data)
                extracted.append(str(dest))
                new_files += 1
        except Exception:  # noqa: BLE001
            pass

    entry["extracted"] = list(dict.fromkeys(
        entry.get("extracted", []) + extracted
    ))
    _MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    _MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    if not quiet:
        print(f"[overlay] Trich paint #{paint_index} ({internal}): {len(extracted)} file")
    app_log.info(
        f"Trich paint #{paint_index} ({internal}): {len(extracted)} file"
        + (f" (+{new_files} moi)" if new_files else " (cache)")
    )
    return entry["extracted"]


def _backup_file(game_file: Path, game_csgo: Path) -> None:
    if not game_file.exists():
        return
    try:
        rel = game_file.relative_to(game_csgo)
    except ValueError:
        return
    dest = _BACKUP / rel
    if dest.exists():
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(game_file, dest)


def _seed_backup_from_vpk(
    rel: Path,
    game_csgo: Path,
    vpk_path: str | None = None,
) -> None:
    """Backup bản gốc từ VPK (không tin file trên disk đã bị overlay trước đó)."""
    dest = _BACKUP / rel
    if dest.exists():
        return
    vpk = _vpk(game_csgo)
    candidate = vpk_path or str(rel).replace("\\", "/")
    try:
        data = vpk.get_file_data(candidate)
    except Exception:  # noqa: BLE001
        data = None
    if not data:
        game_file = game_csgo / rel
        if game_file.exists():
            _backup_file(game_file, game_csgo)
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)


def _copy_to_game(src: Path, game_csgo: Path, rel: Path, *, backup: bool) -> bool:
    dest = game_csgo / rel
    if not src.exists():
        return False
    if backup:
        _seed_backup_from_vpk(rel, game_csgo)
        if dest.exists():
            _backup_file(dest, game_csgo)
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size == src.stat().st_size:
        return True
    shutil.copy2(src, dest)
    return True


def _collect_paint_assets(extracted: list[str], paint_internal: str) -> tuple[Path | None, Path | None, list[Path]]:
    paint_vmat = None
    paint_vcomp = None
    paint_vtex: list[Path] = []
    key = paint_internal.lower()
    for p in extracted:
        pl = Path(p)
        pls = str(pl).lower().replace("\\", "/")
        if pls.endswith(f"/{key}.vmat_c"):
            paint_vmat = pl
        elif pls.endswith(f"/{key}.vcompmat_c"):
            paint_vcomp = pl
        elif pls.endswith(".vtex_c") and key in pls:
            paint_vtex.append(pl)
    return paint_vmat, paint_vcomp, paint_vtex


def _extract_vmodels_defaults(
    weapon: WeaponAsset,
    game_csgo: Path,
    *,
    quiet: bool = True,
) -> list[str]:
    """Trích file v_models mặc định từ VPK (backup trước khi ghi đè)."""
    prefix = weapon.vmodels_vpk_prefix()
    if not prefix:
        return []
    vpk = _vpk(game_csgo)
    hits = [f for f in vpk.list_files() if f.lower().replace("\\", "/").startswith(prefix.lower())]
    extracted: list[str] = []
    for vpk_path in hits:
        dest = _FILES / vpk_path.replace("/", os.sep)
        if dest.exists() and dest.stat().st_size > 0:
            extracted.append(str(dest))
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        try:
            data = vpk.get_file_data(vpk_path)
            if data:
                dest.write_bytes(data)
                extracted.append(str(dest))
        except Exception:  # noqa: BLE001
            pass
    if not quiet and extracted:
        app_log.debug(f"  v_models default ({weapon.paint_slot}): {len(extracted)} file")
    return extracted


def _purge_orphan_gun_composite_inputs(weapon: WeaponAsset, game_csgo: Path) -> int:
    """Xóa loose *_composite_inputs.vcompmat_c không có trong VPK (súng only).

    Overlay cũ từng đè paint legacy (~1.4KB) lên composite_inputs — file này KHÔNG
    nằm trong VPK nên restore-write không xóa được. Engine ưu tiên loose → skin default.
    Chỉ xóa file nhỏ (<2KB = legacy junk). Giữ override composite thật (~7KB, AK/Glock).
    Dao/găng: không đụng.
    """
    if weapon.is_knife or weapon.is_glove:
        return 0
    vpk = _vpk(game_csgo)
    candidates: list[Path] = []
    slot = weapon.paint_slot
    folder = weapon.model_folder
    name = weapon._model_basename
    if folder and name:
        candidates.append(
            game_csgo
            / f"weapons/models/{folder}/materials/composite_inputs"
            / f"{name}_composite_inputs.vcompmat_c"
        )
    if slot:
        candidates.append(
            game_csgo
            / f"materials/models/weapons/customization/{slot}"
            / f"{slot}_composite_inputs.vcompmat_c"
        )
    purged = 0
    for dest in candidates:
        if not dest.is_file():
            continue
        # Giữ override composite paint (~7KB). Chỉ xóa junk legacy (~1.4KB).
        if dest.stat().st_size >= 2000:
            continue
        rel = str(dest.relative_to(game_csgo)).replace("\\", "/")
        try:
            in_vpk = bool(vpk.get_file_data(rel))
        except Exception:  # noqa: BLE001
            in_vpk = False
        if in_vpk:
            continue
        try:
            dest.unlink()
            purged += 1
            app_log.debug(f"  xóa orphan composite_inputs: {rel}")
        except OSError:
            pass
    return purged


def _restore_weapon_defaults_from_vpk(weapon: WeaponAsset, game_csgo: Path) -> int:
    """Khôi phục vmat/vtex GỐC từ VPK — KHÔNG ghi paint vmat lên v_models (sai format)."""
    vpk = _vpk(game_csgo)
    prefixes: list[str] = []
    if weapon.vmodels_vpk_prefix():
        prefixes.append(weapon.vmodels_vpk_prefix())
    if weapon.paint_slot:
        prefixes.append(f"materials/models/weapons/customization/{weapon.paint_slot}/")
    if weapon.model_folder:
        prefixes.append(f"weapons/models/{weapon.model_folder}/materials/")
    restored = 0
    seen: set[str] = set()
    for prefix in prefixes:
        pl = prefix.lower()
        for vpk_path in vpk.list_files():
            norm = vpk_path.lower().replace("\\", "/")
            if not norm.startswith(pl) or vpk_path in seen:
                continue
            seen.add(vpk_path)
            rel = Path(vpk_path.replace("/", os.sep))
            dest = game_csgo / rel
            try:
                data = vpk.get_file_data(vpk_path)
            except Exception:  # noqa: BLE001
                continue
            if not data:
                continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
            cache_dest = _FILES / rel
            cache_dest.parent.mkdir(parents=True, exist_ok=True)
            cache_dest.write_bytes(data)
            restored += 1
    # Súng: xóa orphan composite_inputs.vcompmat (không có trong VPK).
    purged = _purge_orphan_gun_composite_inputs(weapon, game_csgo)
    if purged:
        app_log.info(
            f"  xóa orphan composite_inputs: {purged} file "
            f"({weapon.paint_slot or weapon.model_folder})"
        )
        restored += purged
    return restored


def _deploy_viewmodel_override(
    weapon: WeaponAsset,
    paint_internal: str,
    extracted: list[str],
    game_csgo: Path,
    *,
    backup: bool,
) -> int:
    """Chỉ log mục tiêu v_models — KHÔNG restore VPK (tránh xóa paint vừa deploy)."""
    del extracted, backup, game_csgo
    paint_ok = bool(paint_internal)
    if not paint_ok:
        return 0
    for rel_str in weapon.viewmodel_material_paths:
        app_log.info(f"    v_models target: {rel_str}")
    return 0


def _deploy_customization_assets(
    weapon: WeaponAsset,
    paint_internal: str,
    extracted: list[str],
    game_csgo: Path,
    *,
    backup: bool,
) -> int:
    """Copy paint vmat/vcompmat + texture vào slot customization (không đè default)."""
    paint_vmat, paint_vcomp, paint_vtex = _collect_paint_assets(extracted, paint_internal)
    copied = 0
    slot = weapon.paint_slot
    key = paint_internal.lower()

    if paint_vcomp and slot:
        custom_vcomp = Path(f"materials/models/weapons/customization/{slot}/{key}.vcompmat_c")
        if _copy_to_game(paint_vcomp, game_csgo, custom_vcomp, backup=backup):
            copied += 1
        custom_vmat = Path(f"materials/models/weapons/customization/{slot}/{key}.vmat_c")
        if paint_vmat and _copy_to_game(paint_vmat, game_csgo, custom_vmat, backup=backup):
            copied += 1

    if slot and paint_vtex:
        for vtex in paint_vtex[:12]:
            dest = Path(f"materials/models/weapons/customization/{slot}") / vtex.name
            if _copy_to_game(vtex, game_csgo, dest, backup=backup):
                copied += 1

    folder = weapon.model_folder
    if weapon.is_knife and folder and paint_vcomp:
        knife_vcomp = Path(f"weapons/models/{folder}/materials/{key}.vcompmat_c")
        if _copy_to_game(paint_vcomp, game_csgo, knife_vcomp, backup=backup):
            copied += 1
        if paint_vmat:
            knife_vmat = Path(f"weapons/models/{folder}/materials/{key}.vmat_c")
            if _copy_to_game(paint_vmat, game_csgo, knife_vmat, backup=backup):
                copied += 1

    return copied


def _paint_is_legacy_asset(extracted: list[str], paint_internal: str) -> bool:
    """Legacy paint = weapons/paints/legacy/*.vcompmat — KHÔNG được đè composite_inputs."""
    key = paint_internal.lower()
    for p in extracted:
        pls = str(p).lower().replace("\\", "/")
        if f"/weapons/paints/legacy/{key}.vcompmat_c" in pls:
            return True
        if "/weapons/paints/legacy/" in pls and key in pls and pls.endswith(".vcompmat_c"):
            return True
    return False


def _deploy_default_override(
    weapon: WeaponAsset,
    paint_internal: str,
    extracted: list[str],
    game_csgo: Path,
    *,
    backup: bool,
) -> int:
    """Ghi đè material mặc định theo loại paint.

    Composite (AK/Glock): đè composite_inputs bằng paint vcompmat + textures.
    Legacy súng (Galil/USP): KHÔNG đè weapon/v_models .vmat — paint vmat ≠ weapon
    mesh vmat (4005 vs 6308) → skin mặc định dù UpdateSkin DONE.
    Legacy chỉ cần file ở đường VPK tự nhiên (bulk copy) + Attr + mask=2.
    Dao: giữ đè base vmat (đã ổn — không đổi).
    """
    paint_vmat, paint_vcomp, paint_vtex = _collect_paint_assets(extracted, paint_internal)
    key = paint_internal.lower()
    copied = 0
    slot = weapon.paint_slot
    folder = weapon.model_folder
    legacy = _paint_is_legacy_asset(extracted, paint_internal)

    # 1) Material mặc định
    if legacy and not weapon.is_knife:
        # Súng legacy: chỉ customization slot bên dưới — giữ VPK gốc cho mesh.
        app_log.debug(
            f"  legacy gun {key}: giữ weapon/v_models VPK "
            f"(Attr+mask=2+UpdateSkin; không đè base vmat)",
        )
    elif legacy and weapon.is_knife:
        # Dao legacy đã ổn với base vmat override — giữ nguyên.
        for rel_str in weapon.base_vmat_paths():
            if not paint_vmat:
                break
            rel = Path(rel_str)
            if _copy_to_game(paint_vmat, game_csgo, rel, backup=backup):
                copied += 1
                app_log.debug(f"  legacy knife vmat → {rel}")
        app_log.debug(
            f"  legacy knife {key}: giữ composite_inputs VPK",
        )
    else:
        # Composite (AK/Glock): CHỈ đè *_composite_inputs.vcompmat — không đè mesh .vmat.
        for rel_str in weapon.default_material_paths:
            if not paint_vcomp or "composite" not in rel_str.lower():
                continue
            dest_rel = Path(rel_str).with_suffix(".vcompmat_c")
            if _copy_to_game(paint_vcomp, game_csgo, dest_rel, backup=backup):
                copied += 1
                app_log.debug(f"  default vcompmat → {dest_rel}")

    # 2) Paint vào slot customization (tên paint — không đè *_composite_inputs)
    if paint_vcomp and slot:
        custom_vcomp = Path(f"materials/models/weapons/customization/{slot}/{key}.vcompmat_c")
        if _copy_to_game(paint_vcomp, game_csgo, custom_vcomp, backup=backup):
            copied += 1
        custom_vmat = Path(f"materials/models/weapons/customization/{slot}/{key}.vmat_c")
        if paint_vmat and _copy_to_game(paint_vmat, game_csgo, custom_vmat, backup=backup):
            copied += 1

    # 3) Texture paintkit → thư mục customization của vũ khí
    if slot and paint_vtex:
        for vtex in paint_vtex[:8]:
            dest = Path(f"materials/models/weapons/customization/{slot}") / vtex.name
            if _copy_to_game(vtex, game_csgo, dest, backup=backup):
                copied += 1

    # 4) Knife: thư mục model knife
    if weapon.is_knife and folder and paint_vcomp:
        knife_vcomp = Path(f"weapons/models/{folder}/materials/{key}.vcompmat_c")
        if _copy_to_game(paint_vcomp, game_csgo, knife_vcomp, backup=backup):
            copied += 1
        if paint_vmat:
            knife_vmat = Path(f"weapons/models/{folder}/materials/{key}.vmat_c")
            if _copy_to_game(paint_vmat, game_csgo, knife_vmat, backup=backup):
                copied += 1

    return copied


def apply_overlay(
    cfg: ResolvedConfig,
    game_csgo: Path | None = None,
    *,
    quiet: bool = False,
) -> dict:
    """Deploy paint kit + khôi phục vmat gốc + copy paint vào customization/."""
    app_log.info("Overlay: trích + copy paint kit vào game/csgo/ ...")
    app_log.info("Khôi phục vmat gốc + deploy paint (cần DLL composite hoặc overlay file)")
    result = sync_config(
        cfg, game_csgo,
        replace_viewmodel=True,
        quiet=quiet,
    )
    if result.get("ok"):
        app_log.info(
            f"Overlay xong: {result['deployed_files']} file → {result['game_path']}"
        )
        app_log.info("Mở CS2 (hoặc restart nếu đang mở) để texture skin load đúng.")
    else:
        app_log.error(f"Overlay thất bại: {result.get('error', 'không rõ')}")
    return result


def deploy_paint(
    paint_index: int,
    game_csgo: Path | None = None,
    *,
    glove: bool = False,
    weapon: WeaponAsset | None = None,
    replace_default: bool = False,
    replace_viewmodel: bool = False,
    backup: bool = True,
    quiet: bool = True,
) -> int:
    root = game_csgo or _DEFAULT_GAME
    extracted = extract_paint(paint_index, root, glove=glove, quiet=quiet)
    if not extracted:
        return 0

    # Restore VPK TRƯỚC khi ghi paint — không gọi lại sau (tránh xóa override).
    if (replace_viewmodel or replace_default) and weapon and not glove:
        n = _restore_weapon_defaults_from_vpk(weapon, root)
        if n:
            app_log.info(
                f"  ↺ VPK gốc: {n} file ({weapon.paint_slot or weapon.model_folder})"
            )

    copied = 0
    for src_s in extracted:
        src = Path(src_s)
        try:
            rel = src.relative_to(_FILES)
        except ValueError:
            continue
        if _copy_to_game(src, root, rel, backup=backup):
            copied += 1

    internal = _internal_name(paint_index, root)
    if weapon and internal:
        copied += _deploy_customization_assets(
            weapon, internal, extracted, root, backup=backup,
        )

    if replace_default and weapon and internal:
        copied += _deploy_default_override(weapon, internal, extracted, root, backup=backup)

    if replace_viewmodel and weapon and internal:
        copied += _deploy_viewmodel_override(weapon, internal, extracted, root, backup=backup)

    if not quiet and copied:
        print(f"[overlay] Deploy paint #{paint_index}: {copied} file -> {root}")
    if copied:
        app_log.debug(f"Overlay deploy paint #{paint_index}: {copied} file")
    return copied


def sync_config(
    cfg: ResolvedConfig,
    game_csgo: Path | None = None,
    *,
    replace_default: bool = True,
    replace_viewmodel: bool = True,
    quiet: bool = True,
) -> dict:
    """Trích + deploy toàn bộ skin trong config. Gọi trước khi vào game."""
    root = game_csgo or _DEFAULT_GAME
    if not (root / "pak01_dir.vpk").exists():
        return {"ok": False, "error": f"Không tìm thấy game: {root}", "deployed": 0}

    # replace_viewmodel: khôi phục từ VPK trong deploy_paint (backup cũ có thể đã sai).
    if not replace_viewmodel:
        restored = restore_backup(root)
        if restored:
            app_log.info(f"Overlay: khôi phục {restored} file backup")
    else:
        app_log.info("Overlay: khôi phục vmat gốc từ VPK (bỏ qua backup cũ)")

    catalog = build_catalog(root)
    # Dao TRƯỚC, súng SAU: paint chung (vd Fade #38 dao+Glock) không bị dao đè texture súng.
    deploy_tasks: list[tuple[int, int, WeaponAsset | None, bool, str]] = []

    if cfg.knife or cfg.knife_ct or cfg.knife_t:
        for info in cfg.all_knives():
            knife_asset = catalog.get(info.target_def_index)
            if knife_asset is None:
                for asset in catalog.values():
                    if asset.is_knife:
                        knife_asset = asset
                        break
            deploy_tasks.append(
                (
                    info.paint_kit,
                    info.target_def_index,
                    knife_asset,
                    False,
                    "knife",
                ),
            )

    seen_paint: set[tuple[int, int]] = set()
    if getattr(cfg, "enable_guns", True):
        for src in (cfg.gun_map_ct, cfg.gun_map_t, cfg.gun_map):
            for def_idx, info in src.items():
                key = (info.paint_kit, info.target_def_index)
                if key in seen_paint:
                    continue
                seen_paint.add(key)
                deploy_tasks.append(
                    (
                        info.paint_kit,
                        info.target_def_index,
                        catalog.get(def_idx),
                        False,
                        "gun",
                    ),
                )
    for info in cfg.all_gloves():
        deploy_tasks.append((info.paint_kit, 0, None, True, "glove"))

    total = 0
    details: list[dict] = []
    seen: set[tuple[int, int]] = set()
    # Warm VPK file list once before loop (logs progress).
    try:
        _vpk_all_files(root)
    except Exception as exc:  # noqa: BLE001
        app_log.error(f"Khong mo duoc VPK: {exc}")
        return {"ok": False, "error": str(exc), "deployed_files": 0, "game_path": str(root)}

    task_list = []
    for paint_index, def_idx, weapon, is_glove, kind in deploy_tasks:
        key = (paint_index, def_idx)
        if key in seen:
            continue
        seen.add(key)
        task_list.append((paint_index, def_idx, weapon, is_glove, kind))

    app_log.info(f"Overlay: {len(task_list)} paint kit can deploy")
    for i, (paint_index, def_idx, weapon, is_glove, kind) in enumerate(task_list, start=1):
        app_log.info(f"[{i}/{len(task_list)}] Deploy paint #{paint_index} ({kind})...")
        n = deploy_paint(
            paint_index,
            root,
            glove=is_glove,
            weapon=weapon,
            replace_default=replace_default,
            replace_viewmodel=replace_viewmodel,
            quiet=quiet,
        )
        total += n
        if kind == "knife":
            label = (weapon.item_class if weapon else "knife") + " [dao truoc]"
        else:
            label = weapon.item_class if weapon else ("glove" if is_glove else "shared")
        if n:
            app_log.info(f"  OK paint #{paint_index} ({label}): {n} file")
            if weapon and replace_viewmodel:
                for p in weapon.viewmodel_material_paths:
                    app_log.info(f"    v_models target: {p}")
        elif weapon:
            app_log.warn(f"  paint #{paint_index} ({label}): 0 file — thieu VPK/texture")
        details.append({
            "paint_index": paint_index,
            "def_index": def_idx,
            "files": n,
            "weapon": (
                weapon.item_class if weapon
                else ("glove" if is_glove else "paint_only")
            ),
        })

    state = {
        "ok": total > 0,
        "deployed_files": total,
        "paints": details,
        "game_path": str(root),
        "replace_default": replace_default,
        "replace_viewmodel": replace_viewmodel,
    }
    _OVERLAY_STATE.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
    return state


def restore_backup(game_csgo: Path | None = None) -> int:
    """Khôi phục file game từ backup (nếu có)."""
    root = game_csgo or _DEFAULT_GAME
    if not _BACKUP.exists():
        return 0
    restored = 0
    for src in _BACKUP.rglob("*"):
        if not src.is_file():
            continue
        rel = src.relative_to(_BACKUP)
        dest = root / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)
        restored += 1
    return restored
