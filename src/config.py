"""Đọc file config của người dùng và giải tên skin thành các con số game hiểu."""

from __future__ import annotations

import json
import os
from dataclasses import dataclass

from skins import SkinDatabase


@dataclass
class ApplyInfo:
    """Thông tin cần ghi vào một entity vũ khí để hiển thị skin mong muốn."""

    target_def_index: int   # def_index đích (bằng def_index gốc với súng; đổi với dao)
    paint_kit: int
    wear: float
    seed: int
    stattrak: int           # -1 = không dùng StatTrak, >=0 = số kill hiển thị


@dataclass
class ResolvedConfig:
    steam_id64: int
    # Ánh xạ def_index vũ khí đang cầm -> skin cần áp (dùng cho súng).
    gun_map: dict[int, ApplyInfo]
    gun_map_ct: dict[int, ApplyInfo]
    gun_map_t: dict[int, ApplyInfo]
    # Dao/găng theo phe (CS team: 2=T, 3=CT). `knife`/`glove` = fallback chung.
    knife: ApplyInfo | None
    knife_ct: ApplyInfo | None
    knife_t: ApplyInfo | None
    glove: ApplyInfo | None
    glove_ct: ApplyInfo | None
    glove_t: ApplyInfo | None
    enable_knife: bool
    enable_gloves: bool
    enable_guns: bool
    # True = "chế độ nâng cao": bắt buộc cho găng tay (fallback không đủ).
    attribute_injection: bool
    # True = chỉ ghi fallback, không gọi hàm game / attribute (dễ fail texture).
    safe_mode: bool
    # True = inject skinhook.dll, rebuild texture trên game thread (khuyên dùng).
    use_dll: bool
    # True = trích + ghi đè file skin vào folder game CS2 (overlay client-side).
    file_overlay: bool
    # True = chỉ overlay file, không memory/DLL.
    overlay_only: bool
    # True = overlay + ghi paint_kit trong trận (khuyên dùng, client-side).
    memory_light: bool
    # True = plan B: warm loadout 1 lần khi vào trận, runtime gun memory-only.
    match_preload: bool
    # True = gọi RegenerateWeaponSkins qua remote thread (không DLL, khuyên dùng).
    remote_regen: bool
    # True = DLL gọi UpdateSkin/Composite (texture đủ hơn nhưng DỄ CRASH CS2).
    dll_full_rebuild: bool

    def knife_for_team(self, team: int) -> ApplyInfo | None:
        """team CS2: 2=T, 3=CT."""
        if team == 3:
            return self.knife_ct or self.knife
        if team == 2:
            return self.knife_t or self.knife
        return self.knife or self.knife_ct or self.knife_t

    def glove_for_team(self, team: int) -> ApplyInfo | None:
        if team == 3:
            return self.glove_ct or self.glove
        if team == 2:
            return self.glove_t or self.glove
        return self.glove or self.glove_ct or self.glove_t

    def gun_for_team(self, def_index: int, team: int) -> ApplyInfo | None:
        """Skin súng theo phe, fallback dùng chung như dao/găng (audit S13).

        team=0 (chưa đọc được phe) mà chỉ có loadout riêng CT/T thì súng không
        được paint → dùng bất kỳ phe nào có sẵn.
        """
        d = int(def_index)
        if team == 3:
            return self.gun_map_ct.get(d) or self.gun_map.get(d)
        if team == 2:
            return self.gun_map_t.get(d) or self.gun_map.get(d)
        return (
            self.gun_map.get(d)
            or self.gun_map_ct.get(d)
            or self.gun_map_t.get(d)
        )

    def any_knife(self) -> bool:
        return bool(self.knife or self.knife_ct or self.knife_t)

    def any_glove(self) -> bool:
        return bool(self.glove or self.glove_ct or self.glove_t)

    def guns_active(self) -> bool:
        """True khi Áp súng bật và có ít nhất 1 skin súng trong loadout."""
        return bool(
            self.enable_guns
            and (self.gun_map or self.gun_map_ct or self.gun_map_t)
        )

    def gun_defs(self) -> set[int]:
        """def_index súng có skin — gộp cả loadout riêng CT/T.

        gun_map (dùng chung) có thể RỖNG khi người dùng chỉ gán theo phe; đếm
        theo gun_map là báo "Loadout trống" dù đã chọn skin (audit S5).
        """
        out: set[int] = set()
        for src in (self.gun_map, self.gun_map_ct, self.gun_map_t):
            if src:
                out.update(int(k) for k in src)
        return out

    def has_loadout(self) -> bool:
        """Có ít nhất 1 skin (súng bất kỳ phe / dao / găng)."""
        return bool(self.gun_defs() or self.any_knife() or self.any_glove())

    def all_knives(self) -> list[ApplyInfo]:
        out: list[ApplyInfo] = []
        seen: set[tuple[int, int]] = set()
        for info in (self.knife_ct, self.knife_t, self.knife):
            if not info:
                continue
            key = (info.target_def_index, info.paint_kit)
            if key in seen:
                continue
            seen.add(key)
            out.append(info)
        return out

    def all_gloves(self) -> list[ApplyInfo]:
        out: list[ApplyInfo] = []
        seen: set[tuple[int, int]] = set()
        for info in (self.glove_ct, self.glove_t, self.glove):
            if not info:
                continue
            key = (info.target_def_index, info.paint_kit)
            if key in seen:
                continue
            seen.add(key)
            out.append(info)
        return out


def _parse_stattrak(value) -> int:
    """true -> 0 (bật, 0 kill); số nguyên -> số kill hiển thị; còn lại -> -1 (tắt)."""
    if value is True:
        return 0
    if isinstance(value, int) and not isinstance(value, bool):
        return max(0, value)
    return -1


def _apply_from_entry(db_entry, item: dict) -> ApplyInfo:
    wear = float(item.get("wear", db_entry.min_float))
    # Kẹp wear trong khoảng hợp lệ của skin để tránh hiển thị lỗi.
    wear = max(db_entry.min_float, min(db_entry.max_float, wear))
    # Doppler/Gamma: paint_kit = phase (Emerald=568, Ruby=415…). seed chỉ là pattern phụ.
    paint = int(item["paint_kit"]) if item.get("paint_kit") not in (None, "") else db_entry.paint_index
    return ApplyInfo(
        target_def_index=db_entry.def_index,
        paint_kit=paint,
        wear=wear,
        seed=int(item.get("seed", 0)),
        stattrak=_parse_stattrak(item.get("stattrak")),
    )


def _team_from_item(item: dict) -> str:
    """ct | t | shared — ưu tiên slot_id, rồi field team."""
    slot = str(item.get("slot") or "").lower()
    if slot.startswith("ct_") or slot in ("ct_knife", "ct_gloves"):
        return "ct"
    if slot.startswith("t_") or slot in ("t_knife", "t_gloves"):
        return "t"
    if slot in ("knife", "gloves"):
        return "shared"
    team = str(item.get("team") or "").lower()
    if team in ("ct", "t", "shared"):
        return team
    return "shared"


def load(path: str, db: SkinDatabase) -> ResolvedConfig:
    if not os.path.exists(path):
        raise RuntimeError(f"Không tìm thấy file config: {path}")

    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)
    return resolve(raw, db)


def resolve(raw: dict, db: SkinDatabase) -> ResolvedConfig:
    """Giải một dict config (đã đọc từ file hoặc dựng từ GUI) thành ResolvedConfig."""
    gun_map: dict[int, ApplyInfo] = {}
    gun_map_ct: dict[int, ApplyInfo] = {}
    gun_map_t: dict[int, ApplyInfo] = {}
    knife: ApplyInfo | None = None
    knife_ct: ApplyInfo | None = None
    knife_t: ApplyInfo | None = None
    glove: ApplyInfo | None = None
    glove_ct: ApplyInfo | None = None
    glove_t: ApplyInfo | None = None
    # Thiếu key = bật: có dao/găng trong loadout mà mặc định False thì skin bị
    # bỏ âm thầm (config tay / payload thiếu field). Tắt phải là chủ ý.
    enable_knife = bool(raw.get("enable_knife", True))
    enable_gloves = bool(raw.get("enable_gloves", True))
    enable_guns = bool(raw.get("enable_guns", True))

    items = list(raw.get("skins") or [])
    if not items and raw.get("loadout"):
        # CLI đọc file do Web/GUI ghi: skins có thể rỗng, nguồn thật là loadout.
        try:
            from loadout_slots import loadout_to_skins
            items = loadout_to_skins(raw["loadout"])
        except Exception:  # noqa: BLE001
            items = []

    for item in items:
        name = item.get("skin", "")
        paint_override = item.get("paint_kit")
        try:
            paint_kit = int(paint_override) if paint_override not in (None, "") else None
        except (TypeError, ValueError):
            paint_kit = None
        phase = str(item.get("phase") or "").strip() or None
        entry = db.find(name, phase=phase, paint_kit=paint_kit)
        if entry is None:
            msg = f"Bỏ qua skin không tìm thấy: '{name}'"
            if phase:
                msg += f" phase={phase}"
            try:
                import app_log
                app_log.warn(msg)
            except ImportError:
                print(f"[config] {msg}")
            continue

        info = _apply_from_entry(entry, item)
        team = _team_from_item(item)

        if entry.is_glove:
            if not enable_gloves:
                continue
            if team == "ct":
                glove_ct = info
            elif team == "t":
                glove_t = info
            else:
                glove = info
        elif entry.is_knife:
            if not enable_knife:
                continue
            if team == "ct":
                knife_ct = info
            elif team == "t":
                knife_t = info
            else:
                knife = info
        else:
            if not enable_guns:
                continue
            # B45: team kits chỉ vào map phe — không mirror sang shared (đè kit).
            if team == "ct":
                gun_map_ct[entry.def_index] = info
            elif team == "t":
                gun_map_t[entry.def_index] = info
            else:
                gun_map[entry.def_index] = info

    # Fallback: shared rỗng → dùng CT hoặc T (config cũ chỉ 1 slot).
    if knife is None:
        knife = knife_ct or knife_t
    if glove is None:
        glove = glove_ct or glove_t
    if knife_ct is None:
        knife_ct = knife
    if knife_t is None:
        knife_t = knife
    if glove_ct is None:
        glove_ct = glove
    if glove_t is None:
        glove_t = glove

    return ResolvedConfig(
        steam_id64=int(raw.get("steam_id64", 0) or 0),
        gun_map=gun_map,
        gun_map_ct=gun_map_ct,
        gun_map_t=gun_map_t,
        knife=knife,
        knife_ct=knife_ct,
        knife_t=knife_t,
        glove=glove,
        glove_ct=glove_ct,
        glove_t=glove_t,
        enable_knife=enable_knife,
        enable_gloves=enable_gloves,
        enable_guns=enable_guns,
        attribute_injection=bool(raw.get("attribute_injection", False)),
        safe_mode=bool(raw.get("safe_mode", False)),
        use_dll=bool(raw.get("use_dll", False)),
        file_overlay=bool(raw.get("file_overlay", True)),
        overlay_only=bool(raw.get("overlay_only", False)),
        memory_light=bool(raw.get("memory_light", True)),
        match_preload=bool(raw.get("match_preload", True)),
        remote_regen=bool(raw.get("remote_regen", True)),
        dll_full_rebuild=bool(raw.get("dll_full_rebuild", False)),
    )
