"""Catalog đầy đủ các class kỹ thuật inject/hook/apply — trạng thái production.

Mỗi entry mô tả: khi nào dùng, rủi ro crash, thay thế an toàn.
"""

from __future__ import annotations

from dataclasses import dataclass

from .types import CrashCaseId, HookTechnique, RiskLevel


@dataclass(frozen=True, slots=True)
class TechniqueEntry:
    tech: HookTechnique
    title: str
    production: bool
    for_inject: bool
    for_apply: bool
    risk: RiskLevel
    crash_refs: tuple[int, ...]
    notes: str
    replacement: str


CATALOG: tuple[TechniqueEntry, ...] = (
    TechniqueEntry(
        HookTechnique.EXTERNAL_SHADOW_VMT,
        "External Shadow VMT (FSN)",
        True,
        True,
        False,
        RiskLevel.SAFE,
        (CrashCaseId.C051404_VMT_SHORT_SCAN,),
        "Copy >=512 slots, install từ ngoài process, DllMain rỗng.",
        "n/a — production hook",
    ),
    TechniqueEntry(
        HookTechnique.INPROCESS_SHADOW_VMT,
        "In-process Shadow VMT",
        False,
        True,
        False,
        RiskLevel.CAUTION,
        (CrashCaseId.C051404_VMT_SHORT_SCAN,),
        "Cài trong DllMain/thread = rủi ro thread-notify. Không dùng.",
        "EXTERNAL_SHADOW_VMT",
    ),
    TechniqueEntry(
        HookTechnique.RAW_VMT_SWAP,
        "Raw VMT pointer swap (no full copy)",
        False,
        True,
        False,
        RiskLevel.FORBIDDEN,
        (CrashCaseId.C051404_VMT_SHORT_SCAN,),
        "Swap vptr mà không shadow đủ slot → crash index cao.",
        "EXTERNAL_SHADOW_VMT 512+",
    ),
    TechniqueEntry(
        HookTechnique.SPECIAL_USER_APC,
        "Special User APC LoadLibrary",
        True,
        True,
        False,
        RiskLevel.SAFE,
        (),
        "Inject-time only. Không alertable wait. Không dùng cho SetModel.",
        "n/a",
    ),
    TechniqueEntry(
        HookTechnique.THREAD_HIJACK,
        "Thread hijack (Suspend+CONTEXT)",
        False,
        False,
        False,
        RiskLevel.FORBIDDEN,
        (CrashCaseId.C034458_KNIFE_SETMODEL_Q,),
        "Hijack để gọi game fn = crash CS2 trên apply path. Engine giữ để nghiên cứu.",
        "FSN_STAGE7_APPLY",
    ),
    TechniqueEntry(
        HookTechnique.CREATE_REMOTE_THREAD,
        "CreateRemoteThread",
        False,
        False,
        False,
        RiskLevel.FORBIDDEN,
        (),
        "Legacy. Thread mới + loader notify. Không Nerv.",
        "SPECIAL_USER_APC / KERNEL_MANUAL_MAP",
    ),
    TechniqueEntry(
        HookTechnique.KERNEL_MANUAL_MAP,
        "Kernel manual-map (SkinHookK)",
        True,
        True,
        False,
        RiskLevel.SAFE,
        (),
        "Ưu tiên nếu driver online. Chỉ map image, không VMT từ kernel.",
        "USER_MANUAL_MAP",
    ),
    TechniqueEntry(
        HookTechnique.USER_MANUAL_MAP,
        "Usermode manual-map",
        True,
        True,
        False,
        RiskLevel.CAUTION,
        (CrashCaseId.C051404_VMT_SHORT_SCAN,),
        "Fallback khi không APC/kernel. Không gọi DllMain.",
        "KERNEL_MANUAL_MAP",
    ),
    TechniqueEntry(
        HookTechnique.LOADLIBRARY_APC,
        "LoadLibraryW via APC + temp unhook",
        True,
        True,
        False,
        RiskLevel.SAFE,
        (),
        "Unhook loader hooks tạm, APC LoadLibrary, restore.",
        "KERNEL_MANUAL_MAP",
    ),
    TechniqueEntry(
        HookTechnique.INLINE_TRAMPOLINE,
        "Inline trampoline / Mid-function hook",
        False,
        False,
        False,
        RiskLevel.FORBIDDEN,
        (),
        "Không dùng — integrity + crash surface lớn trên CS2.",
        "EXTERNAL_SHADOW_VMT",
    ),
    TechniqueEntry(
        HookTechnique.VEH_HOOK,
        "VEH / PAGE_GUARD hook",
        False,
        False,
        False,
        RiskLevel.FORBIDDEN,
        (),
        "Không dùng cho apply. Chậm + dễ detect/crash.",
        "EXTERNAL_SHADOW_VMT",
    ),
    TechniqueEntry(
        HookTechnique.PRESENT_HOOK,
        "IDXGI/Present hook",
        False,
        False,
        False,
        RiskLevel.DANGEROUS,
        (),
        "Overlay path — không thuộc Nerv skin apply.",
        "External WinUI overlay",
    ),
    TechniqueEntry(
        HookTechnique.FSN_STAGE7_APPLY,
        "FrameStageNotify stage-7 ProcessRebuild",
        True,
        False,
        True,
        RiskLevel.SAFE,
        (
            CrashCaseId.C185619_CANCEL_MODE2,
            CrashCaseId.C033132_MODE7_SAME_FSN,
            CrashCaseId.C192905_BODY_KNIFE,
        ),
        "Temple order trước original FSN. Freeze chặn visual modes.",
        "n/a — production apply",
    ),
    TechniqueEntry(
        HookTechnique.STICKY_FRAMES,
        "Sticky UpdateSkin frames",
        True,
        False,
        True,
        RiskLevel.CAUTION,
        (CrashCaseId.C192905_BODY_KNIFE, CrashCaseId.C002340_CLEAR_STICKY_MODE6),
        "kStickySkinFrames=2. Clear khi đổi tay / freeze.",
        "single UpdateSkin",
    ),
    TechniqueEntry(
        HookTechnique.GAMEALLOC_ATTR,
        "GameAlloc attribute inject (mode4/5)",
        True,
        False,
        True,
        RiskLevel.CAUTION,
        (),
        "Cho phép dưới freeze. Không VirtualAllocEx vào CUtlVector.",
        "n/a",
    ),
    TechniqueEntry(
        HookTechnique.MEMORY_PAINT,
        "Memory paint 0ms (fallback fields)",
        True,
        False,
        True,
        RiskLevel.SAFE,
        (),
        "Ghi paint/seed/wear/def ngay — không chờ FSN. Visual cần UpdateSkin sau.",
        "n/a — fastest path",
    ),
)


def production_techniques() -> list[TechniqueEntry]:
    return [e for e in CATALOG if e.production]


def forbidden_for_apply() -> list[TechniqueEntry]:
    return [e for e in CATALOG if not e.for_apply and e.tech != HookTechnique.EXTERNAL_SHADOW_VMT]


def describe(tech: HookTechnique) -> TechniqueEntry | None:
    for e in CATALOG:
        if e.tech == tech:
            return e
    return None
