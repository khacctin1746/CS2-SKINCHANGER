"""Tải và cache offsets của CS2 từ dự án cs2-dumper.

Offsets của CS2 thay đổi sau mỗi bản update. Thay vì hard-code (sẽ hỏng nhanh),
module này tự động tải bảng offset mới nhất từ repo cs2-dumper của a2x rồi cache
lại vào ổ đĩa. Nếu offline, nó dùng bản cache gần nhất.

Nguồn:
  - offsets.json     : các offset toàn cục (dwEntityList, dwLocalPlayerPawn, ...)
  - client_dll.json  : offset field của từng class (m_pWeaponServices, m_Item, ...)
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass

import requests

from app_paths import cache_dir

_BASE = "https://raw.githubusercontent.com/a2x/cs2-dumper/main/output"
_OFFSETS_URL = f"{_BASE}/offsets.json"
_CLIENT_DLL_URL = f"{_BASE}/client_dll.json"

_CACHE_DIR = str(cache_dir())
_OFFSETS_CACHE = os.path.join(_CACHE_DIR, "offsets.json")
_CLIENT_DLL_CACHE = os.path.join(_CACHE_DIR, "client_dll.json")


@dataclass
class Offsets:
    """Các offset đã được giải sẵn, cộng dồn thành đường dẫn dùng trực tiếp."""

    # Offset toàn cục trong client.dll
    dwEntityList: int
    dwLocalPlayerPawn: int
    dwLocalPlayerController: int
    m_steamID: int                  # CBasePlayerController::m_steamID
    m_bIsLocalPlayerController: int  # CBasePlayerController — 1 = chính mình
    m_hPlayerPawn: int              # CCSPlayerController::m_hPlayerPawn
    m_hPawn: int                    # CBasePlayerController::m_hPawn
    m_hController: int              # C_BasePlayerPawn::m_hController

    # Field của pawn / weapon services
    m_pWeaponServices: int          # C_BasePlayerPawn
    m_hMyWeapons: int               # CPlayer_WeaponServices (CUtlVector các handle)
    m_hActiveWeapon: int            # CPlayer_WeaponServices

    # Field skin trên weapon (C_EconEntity + C_EconItemView)
    item_definition_index: int      # m_AttributeManager + m_Item + m_iItemDefinitionIndex
    entity_quality: int             # m_AttributeManager + m_Item + m_iEntityQuality
    item_id: int                    # m_AttributeManager + m_Item + m_iItemID
    item_id_high: int               # m_AttributeManager + m_Item + m_iItemIDHigh
    item_id_low: int                # m_AttributeManager + m_Item + m_iItemIDLow
    account_id: int                 # m_AttributeManager + m_Item + m_iAccountID (nếu có)
    item_initialized: int           # m_AttributeManager + m_Item + m_bInitialized
    item_disallow_soc: int          # m_AttributeManager + m_Item + m_bDisallowSOC

    m_nFallbackPaintKit: int        # C_EconEntity
    m_nFallbackSeed: int
    m_flFallbackWear: int
    m_nFallbackStatTrak: int
    m_OriginalOwnerXuidLow: int
    m_OriginalOwnerXuidHigh: int
    m_hViewmodelAttachment: int       # C_EconEntity — handle viewmodel (model tay)
    m_bAttachmentDirty: int           # C_EconEntity — báo engine cập nhật attachment
    m_attribute_manager: int            # C_EconEntity.m_AttributeManager
    m_iReapplyProvisionParity: int    # CAttributeManager — tăng để ép re-apply attrs
    m_hOwnerEntity: int               # C_BaseEntity — owner handle (tìm viewmodel)
    m_bUIWeapon: int                  # C_CSWeaponBase — viewmodel flag
    m_nSubclassID: int                # C_BaseEntity — hash subclass (dao)
    m_iHealth: int                    # C_BaseEntity
    m_iTeamNum: int                   # C_BaseEntity
    m_flLastSpawnTimeIndex: int       # C_CSPlayerPawnBase

    # Vector attribute của C_EconItemView (dùng để "tiêm" paint/seed/wear).
    # = m_AttributeManager + m_Item + m_AttributeList + CAttributeList.m_Attributes
    weapon_attribute_vector: int
    name_description_ptr: int       # legacy C_EconItemView name field

    # ----- Găng tay (gloves) -----
    m_EconGloves: int               # C_CSPlayerPawn (là một C_EconItemView nhúng)
    m_bNeedToReApplyGloves: int     # C_CSPlayerPawn
    m_nEconGlovesChanged: int       # C_CSPlayerPawn
    m_hHudModelArms: int            # C_CSPlayerPawn → C_CS2HudModelArms (viewmodel)
    # Scene / mesh (CSkeletonInstance + CModelState) — dùng cho mask legacy
    m_pGameSceneNode: int           # C_BaseEntity
    m_modelState: int               # CSkeletonInstance
    m_MeshGroupMask: int            # CModelState
    # Field tương đối bên trong một C_EconItemView (áp cho m_EconGloves):
    iv_item_definition_index: int
    iv_entity_quality: int
    iv_item_id: int
    iv_item_id_high: int
    iv_item_id_low: int
    iv_account_id: int
    iv_initialized: int
    iv_attribute_vector: int        # m_AttributeList + CAttributeList.m_Attributes
    # Trạng thái trận — dump 2026-12-08 (build 14201). uint8/bool, không phải int32.
    m_lifeState: int                # C_BaseEntity — 0 sống, 1 đang chết, >=2 chết
    m_iPendingTeamNum: int          # CCSPlayerController — phe sẽ sang, trước pawn
    m_bPawnIsAlive: int             # CCSPlayerController — còn sống kể cả khi pawn nhấp nháy
    m_bTeamIntroPeriod: int         # C_CSGameRules — cutscene intro đội
    m_bSwitchingTeamsAtRoundReset: int  # C_CSGameRules — đổi phe cuối round


def _download(url: str, cache_path: str) -> dict:
    os.makedirs(_CACHE_DIR, exist_ok=True)
    try:
        resp = requests.get(url, timeout=20)
        resp.raise_for_status()
        data = resp.json()
        with open(cache_path, "w", encoding="utf-8") as f:
            json.dump(data, f)
        return data
    except Exception as exc:  # noqa: BLE001
        if os.path.exists(cache_path):
            print(f"[offsets] Không tải được ({exc}); dùng cache: {cache_path}")
            with open(cache_path, "r", encoding="utf-8") as f:
                return json.load(f)
        raise RuntimeError(
            f"Không tải được offset từ {url} và cũng không có cache. Chi tiết: {exc}"
        ) from exc


def _field_or(classes: dict, class_name: str, field: str, fallback: int) -> int:
    """Field dump mới. Cache schema cũ thiếu key thì dùng số dump 2026-12-08."""
    try:
        return int(classes[class_name]["fields"][field])
    except (KeyError, TypeError, ValueError):
        return fallback


def _field(classes: dict, class_name: str, field: str) -> int:
    try:
        return int(classes[class_name]["fields"][field])
    except KeyError as exc:
        raise RuntimeError(
            f"Không tìm thấy field '{field}' trong class '{class_name}'. "
            "Có thể cs2-dumper đã đổi cấu trúc. Xoá thư mục cache và thử lại."
        ) from exc


def load(force_refresh: bool = False) -> Offsets:
    """Trả về bảng Offsets đã giải sẵn.

    force_refresh=True buộc tải lại từ mạng (bỏ qua cache).
    """
    if force_refresh:
        for p in (_OFFSETS_CACHE, _CLIENT_DLL_CACHE):
            if os.path.exists(p):
                os.remove(p)

    off_raw = _download(_OFFSETS_URL, _OFFSETS_CACHE)
    cdll_raw = _download(_CLIENT_DLL_URL, _CLIENT_DLL_CACHE)

    client = off_raw["client.dll"]
    classes = cdll_raw["client.dll"]["classes"]

    # Chuỗi con trỏ tới C_EconItemView (m_Item) nằm bên trong C_AttributeContainer,
    # mà C_AttributeContainer lại là field m_AttributeManager của C_EconEntity.
    econ = classes["C_EconEntity"]["fields"]
    attr_mgr = int(econ["m_AttributeManager"])
    reapply_parity = attr_mgr + int(classes["CAttributeManager"]["fields"]["m_iReapplyProvisionParity"])
    m_item = int(classes["C_AttributeContainer"]["fields"]["m_Item"])
    item_base = attr_mgr + m_item

    iv = classes["C_EconItemView"]["fields"]
    # m_iAccountID không phải lúc nào cũng tồn tại; suy từ m_iItemIDLow nếu thiếu.
    account_id_field = iv.get("m_iAccountID")
    account_id = (
        item_base + int(account_id_field)
        if account_id_field is not None
        else item_base + int(iv["m_iItemIDLow"]) + 4
    )

    # Vector attribute nằm trong CAttributeList (m_AttributeList) của item view.
    attr_list = int(iv["m_AttributeList"])
    attr_m_attributes = int(classes["CAttributeList"]["fields"]["m_Attributes"])
    iv_attr_vector = attr_list + attr_m_attributes

    pawn_cs = classes["C_CSPlayerPawn"]["fields"]

    return Offsets(
        dwEntityList=int(client["dwEntityList"]),
        dwLocalPlayerPawn=int(client["dwLocalPlayerPawn"]),
        dwLocalPlayerController=int(client["dwLocalPlayerController"]),
        m_steamID=_field(classes, "CBasePlayerController", "m_steamID"),
        m_bIsLocalPlayerController=_field(
            classes, "CBasePlayerController", "m_bIsLocalPlayerController",
        ),
        m_hPlayerPawn=_field(classes, "CCSPlayerController", "m_hPlayerPawn"),
        m_hPawn=_field(classes, "CBasePlayerController", "m_hPawn"),
        m_hController=_field(classes, "C_BasePlayerPawn", "m_hController"),
        m_pWeaponServices=_field(classes, "C_BasePlayerPawn", "m_pWeaponServices"),
        m_hMyWeapons=_field(classes, "CPlayer_WeaponServices", "m_hMyWeapons"),
        m_hActiveWeapon=_field(classes, "CPlayer_WeaponServices", "m_hActiveWeapon"),
        item_definition_index=item_base + int(iv["m_iItemDefinitionIndex"]),
        entity_quality=item_base + int(iv["m_iEntityQuality"]),
        item_id=item_base + int(iv["m_iItemID"]),
        item_id_high=item_base + int(iv["m_iItemIDHigh"]),
        item_id_low=item_base + int(iv["m_iItemIDLow"]),
        account_id=account_id,
        item_initialized=item_base + int(iv["m_bInitialized"]),
        item_disallow_soc=item_base + int(iv["m_bDisallowSOC"]),
        m_nFallbackPaintKit=int(econ["m_nFallbackPaintKit"]),
        m_nFallbackSeed=int(econ["m_nFallbackSeed"]),
        m_flFallbackWear=int(econ["m_flFallbackWear"]),
        m_nFallbackStatTrak=int(econ["m_nFallbackStatTrak"]),
        m_OriginalOwnerXuidLow=int(econ["m_OriginalOwnerXuidLow"]),
        m_OriginalOwnerXuidHigh=int(econ["m_OriginalOwnerXuidHigh"]),
        m_hViewmodelAttachment=int(econ["m_hViewmodelAttachment"]),
        m_bAttachmentDirty=int(econ["m_bAttachmentDirty"]),
        m_attribute_manager=attr_mgr,
        m_iReapplyProvisionParity=reapply_parity,
        m_hOwnerEntity=int(classes["C_BaseEntity"]["fields"]["m_hOwnerEntity"]),
        m_bUIWeapon=int(classes["C_CSWeaponBase"]["fields"]["m_bUIWeapon"]),
        m_nSubclassID=int(classes["C_BaseEntity"]["fields"]["m_nSubclassID"]),
        m_iHealth=int(classes["C_BaseEntity"]["fields"]["m_iHealth"]),
        m_iTeamNum=int(classes["C_BaseEntity"]["fields"]["m_iTeamNum"]),
        m_flLastSpawnTimeIndex=int(
            classes["C_CSPlayerPawnBase"]["fields"]["m_flLastSpawnTimeIndex"]
        ),
        weapon_attribute_vector=item_base + iv_attr_vector,
        name_description_ptr=item_base + int(iv.get("m_szCustomName", 760)),
        m_EconGloves=int(pawn_cs["m_EconGloves"]),
        m_bNeedToReApplyGloves=int(pawn_cs["m_bNeedToReApplyGloves"]),
        m_nEconGlovesChanged=int(pawn_cs["m_nEconGlovesChanged"]),
        m_hHudModelArms=int(pawn_cs["m_hHudModelArms"]),
        m_pGameSceneNode=int(classes["C_BaseEntity"]["fields"]["m_pGameSceneNode"]),
        m_modelState=int(classes["CSkeletonInstance"]["fields"]["m_modelState"]),
        m_MeshGroupMask=int(classes["CModelState"]["fields"]["m_MeshGroupMask"]),
        iv_item_definition_index=int(iv["m_iItemDefinitionIndex"]),
        iv_entity_quality=int(iv["m_iEntityQuality"]),
        iv_item_id=int(iv["m_iItemID"]),
        iv_item_id_high=int(iv["m_iItemIDHigh"]),
        iv_item_id_low=int(iv["m_iItemIDLow"]),
        iv_account_id=int(iv.get("m_iAccountID", int(iv["m_iItemIDLow"]) + 4)),
        iv_initialized=int(iv["m_bInitialized"]),
        iv_attribute_vector=iv_attr_vector,
        m_lifeState=_field_or(classes, "C_BaseEntity", "m_lifeState", 0x354),
        m_iPendingTeamNum=_field_or(
            classes, "CCSPlayerController", "m_iPendingTeamNum", 0x850,
        ),
        m_bPawnIsAlive=_field_or(
            classes, "CCSPlayerController", "m_bPawnIsAlive", 0x934,
        ),
        m_bTeamIntroPeriod=_field_or(
            classes, "C_CSGameRules", "m_bTeamIntroPeriod", 0xF0C,
        ),
        m_bSwitchingTeamsAtRoundReset=_field_or(
            classes, "C_CSGameRules", "m_bSwitchingTeamsAtRoundReset", 0xD85,
        ),
    )


if __name__ == "__main__":
    o = load(force_refresh=True)
    for name, val in o.__dict__.items():
        print(f"{name:28} = {val}  (0x{val:X})")
