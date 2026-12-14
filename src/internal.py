"""Resolve và gọi internal CS2 client functions (UpdateSubclass, UpdateSkin, ...)."""

from __future__ import annotations

import ctypes
import struct
from ctypes import wintypes

from memory import Memory
from pattern_scan import resolve_relative_call, scan_module

_kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
_kernel32.CreateRemoteThread.restype = wintypes.HANDLE
_kernel32.CreateRemoteThread.argtypes = [
    wintypes.HANDLE, wintypes.LPVOID, ctypes.c_size_t, wintypes.LPVOID,
    wintypes.LPVOID, wintypes.DWORD, wintypes.LPVOID,
]
_kernel32.WaitForSingleObject.argtypes = [wintypes.HANDLE, wintypes.DWORD]
_kernel32.CloseHandle.argtypes = [wintypes.HANDLE]

# Shellcode x64: gọi hàm game với ctx = { func, rcx, rdx } (Windows fastcall).
_CALL2_STUB = bytes([
    0x53,                         # push rbx
    0x48, 0x83, 0xEC, 0x28,       # sub rsp, 0x28
    0x48, 0x89, 0xCB,             # mov rbx, rcx
    0x48, 0x8B, 0x4B, 0x08,       # mov rcx, [rbx+8]
    0x48, 0x8B, 0x53, 0x10,       # mov rdx, [rbx+16]
    0x48, 0x8B, 0x03,             # mov rax, [rbx]
    0xFF, 0xD0,                   # call rax
    0x48, 0x83, 0xC4, 0x28,       # add rsp, 0x28
    0x5B,                         # pop rbx
    0x33, 0xC0,                   # xor eax, eax
    0xC3,                         # ret
])

# Hàm cần 2 tham số (this, bool) hoặc (this, const char*).
_TWO_ARG_FUNCS = frozenset({
    "UpdateSkin", "UpdateCompositeMaterial", "SetMeshGroupMask", "SetModel",
})
_PATTERN_SETS: dict[str, list[str]] = {
    "UpdateSubclass": [
        "4C 8B DC 53 48 81 EC ? ? ? ? 48 8B 41",
        "40 53 48 83 EC 30 48 8B 41 10 48 8B D9 8B 50 30",
        "40 53 48 83 EC 30 48 8B D9 E8 ? ? ? ? 48 8B 03",
        "4C 8B DC 53 48 81 EC ? ? ? ? 48 8B 41",
        "40 53 48 83 EC ? 48 8B D9 4C 8B C2 48 8B 0D ? ? ? ? 48 8D 54 24",
    ],
    "UpdateSkin": [
        # Pattern sau patch 2026-09-10 (bản cũ 5C/74/10 miss → quét full module).
        "48 89 5C 24 08 57 48 83 EC 20 8B DA 48 8B F9 E8 ? ? ? ? F6 C3 01 74 0A",
        "48 89 5C 24 08 48 89 74 24 10 57 48 83 EC 20 8B DA 48 8B F9 E8",
    ],
    "UpdateCompositeMaterial": [
        "E8 ? ? ? ? 48 8D 8B ? ? ? ? 48 89 BC 24",
        "E8 ? ? ? ? 48 8D 8B 78 13 00 00 48 89 BC 24 F0 00 00 00",
    ],
    "UpdateCompositeMaterialSet": [
        "40 55 53 41 57 48 8D AC 24 00 FE",
        "40 55 53 41 57 48 8D AC 24 ? ? ? ? 48 81 EC",
    ],
    "SetMeshGroupMask": [
        "48 89 5C 24 ? 48 89 74 24 ? 57 48 83 EC ? 48 8D 99 ? ? ? ? 48 8B 71",
    ],
    "RegenerateWeaponSkins": [
        "48 83 EC ? E8 ? ? ? ? 48 85 C0 0F 84 ? ? ? ? 48 8B 10",
        "40 55 53 41 57 48 8D AC 24 ? ? ? ? 48 81 EC",
    ],
    "SetModel": [
        "40 53 48 83 EC ? 48 8B D9 4C 8B C2 48 8B 0D ? ? ? ? 48 8D 54 24 40",
    ],
}


class InternalFunctions:
    def __init__(self, mem: Memory, quiet: bool = False, enable_calls: bool = True) -> None:
        self.mem = mem
        self._quiet = quiet
        self._enable_calls = enable_calls
        self._addrs: dict[str, int] = {}
        self._stub = 0
        self._ctx = 0
        if enable_calls:
            try:
                self._stub = mem.allocate_executable(len(_CALL2_STUB))
                mem.write_bytes(self._stub, _CALL2_STUB)
                self._ctx = mem.allocate(24)
            except Exception:  # noqa: BLE001
                self._stub = 0
                self._ctx = 0
        self._scan_all()

    def _log(self, msg: str) -> None:
        if not self._quiet:
            print(msg)

    def _find(self, name: str, resolve_call: bool = False) -> int:
        for pat in _PATTERN_SETS.get(name, []):
            addr = scan_module(self.mem, "client.dll", pat)
            if not addr:
                continue
            if resolve_call and pat.strip().startswith("E8"):
                try:
                    addr = resolve_relative_call(self.mem, addr)
                except Exception:  # noqa: BLE001
                    continue
            return addr
        return 0

    def _scan_all(self) -> None:
        for name in _PATTERN_SETS:
            resolve = name == "UpdateCompositeMaterial"
            addr = self._find(name, resolve_call=resolve)
            self._addrs[name] = addr
            if addr:
                self._log(f"[internal] {name} @ 0x{addr:X}")
            else:
                self._log(f"[internal] {name} NOT FOUND")

    @property
    def available(self) -> bool:
        return any(self._addrs.get(k) for k in ("UpdateSubclass", "UpdateSkin", "UpdateCompositeMaterial"))

    def addresses(self) -> dict[str, int]:
        return dict(self._addrs)

    def _remote_call(self, func_addr: int, arg: int, timeout_ms: int = 3000,
                     second_arg: int = 0, use_two_arg: bool = False) -> bool:
        if not func_addr:
            return False
        if use_two_arg and self._stub and self._ctx:
            self.mem.write_bytes(self._ctx, struct.pack("<QQQ", func_addr, arg, second_arg))
            entry = self._stub
            param = self._ctx
        else:
            entry = func_addr
            param = arg
        thread = _kernel32.CreateRemoteThread(
            self.mem.pm.process_handle, None, 0,
            ctypes.c_void_p(entry), ctypes.c_void_p(param), 0, None,
        )
        if not thread:
            return False
        _kernel32.WaitForSingleObject(thread, timeout_ms)
        _kernel32.CloseHandle(thread)
        return True

    def _call(self, name: str, arg: int, second_arg: int = 1) -> bool:
        addr = self._addrs.get(name, 0)
        return self._remote_call(
            addr, arg, second_arg=second_arg, use_two_arg=name in _TWO_ARG_FUNCS,
        )

    def update_subclass(self, weapon: int) -> bool:
        return self._call("UpdateSubclass", weapon)

    def update_skin(self, weapon: int) -> bool:
        return self._call("UpdateSkin", weapon, 1)

    def update_composite_material(self, owner: int) -> bool:
        return self._call("UpdateCompositeMaterial", owner, 1)

    def update_composite_material_set(self, weapon: int) -> bool:
        return self._call("UpdateCompositeMaterialSet", weapon)

    def force_rebuild(self, weapon: int, composite_owner: int | None = None) -> None:
        if not self._enable_calls or not weapon:
            return
        owner = composite_owner or weapon
        if self._addrs.get("UpdateSubclass"):
            self.update_subclass(weapon)
        if self._addrs.get("UpdateCompositeMaterial"):
            self.update_composite_material(owner)
        if self._addrs.get("UpdateCompositeMaterialSet"):
            self.update_composite_material_set(weapon)
        if self._addrs.get("UpdateSkin"):
            self.update_skin(weapon)

    def set_model(self, entity: int, path: str) -> bool:
        addr = self._addrs.get("SetModel", 0)
        if not addr or not entity or not path:
            return False
        path_bytes = path.replace("\\", "/").encode("utf-8") + b"\x00"
        try:
            remote = self.mem.allocate(len(path_bytes))
            self.mem.write_bytes(remote, path_bytes)
            return self._remote_call(addr, entity, second_arg=remote, use_two_arg=True)
        except Exception:  # noqa: BLE001
            return False

    def set_mesh_group_mask(self, entity: int, mask: int) -> bool:
        if not entity or not mask:
            return False
        scene_node = self.mem.read_ptr(entity + 816)
        if not scene_node:
            return False
        return self._call("SetMeshGroupMask", scene_node, mask)

    def update_weapon_data(self, weapon: int) -> bool:
        if not weapon:
            return False
        try:
            vtable = self.mem.read_ptr(weapon)
            if not vtable:
                return False
            fn = self.mem.read_ptr(vtable + 195 * 8)
            if not fn:
                return False
            return self._remote_call(fn, weapon)
        except Exception:  # noqa: BLE001
            return False

    @staticmethod
    def subclass_hash(def_index: int) -> int:
        """MurmurHash2 token — giống skinhook StringTokenHash."""
        s = str(def_index).encode("ascii")
        m = 0x5BD1E995
        length = len(s)
        h = (0x31415926 ^ length) & 0xFFFFFFFF
        i = 0
        while length >= 4:
            k = int.from_bytes(s[i:i + 4], "little")
            k = (k * m) & 0xFFFFFFFF
            k ^= k >> 24
            k = (k * m) & 0xFFFFFFFF
            h = (h * m) & 0xFFFFFFFF
            h ^= k
            i += 4
            length -= 4
        if length == 3:
            h ^= s[i + 2] << 16
        if length >= 2:
            h ^= s[i + 1] << 8
        if length >= 1:
            h ^= s[i]
            h = (h * m) & 0xFFFFFFFF
        h ^= h >> 13
        h = (h * m) & 0xFFFFFFFF
        h ^= h >> 15
        return h & 0xFFFFFFFF

    def write_subclass_id(self, weapon: int, def_index: int) -> None:
        if not weapon or not def_index:
            return
        try:
            self.mem.write_u32(weapon + 896, self.subclass_hash(def_index))
        except Exception:  # noqa: BLE001
            pass

    def nerv_rebuild(
        self,
        weapon: int,
        hud_weapon: int,
        mask: int,
        *,
        rebuild_mode: int = 2,
        subclass_def: int = 0,
        model_path: str = "",
    ) -> bool:
        """Chuỗi rebuild NervFixed — không cần DLL inject."""
        if not weapon:
            return False

        if rebuild_mode == 1:
            if model_path:
                self.set_model(weapon, model_path)
                if hud_weapon:
                    self.set_model(hud_weapon, model_path)
            if subclass_def:
                self.write_subclass_id(weapon, subclass_def)
                self.update_subclass(weapon)

        if mask:
            self.set_mesh_group_mask(weapon, mask)
            if hud_weapon:
                self.set_mesh_group_mask(hud_weapon, mask)

        self.force_rebuild(weapon, composite_owner=hud_weapon or weapon)
        self.update_weapon_data(weapon)
        return True
