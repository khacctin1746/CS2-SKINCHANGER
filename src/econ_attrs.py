"""Resolve CEconItem paint attribute definitions from client.dll (external).

Must NOT run inside the game thread — full-module scans hang FSN (crash 040157).
Python resolves once via RPM; DLL receives pointers packed into IPC model_path.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass
from typing import Any

import app_log

_ATTR_NAMES = (
    "set item texture prefab",
    "set item texture seed",
    "set item texture wear",
)


@dataclass
class EconAttrDefs:
    paint: int = 0
    seed: int = 0
    wear: int = 0

    @property
    def ok(self) -> bool:
        return bool(self.paint and self.seed and self.wear)

    def pack(self) -> bytes:
        """3× uint64 for SkinIPC.model_path (88 bytes capacity)."""
        return struct.pack("<QQQ", self.paint, self.seed, self.wear) + b"\x00"


_cached: EconAttrDefs | None = None


def _find_ascii(mem: Any, needle: bytes) -> int:
    base = mem.client_base
    mod = next(x for x in mem.pm.list_modules() if x.name.lower() == "client.dll")
    size = mod.SizeOfImage
    chunk = 0x100000
    n = needle + b"\x00"
    for off in range(0, size, chunk):
        try:
            data = mem.pm.read_bytes(base + off, min(chunk + len(n), size - off))
        except Exception:
            continue
        i = data.find(n)
        if i >= 0:
            return base + off + i
    return 0


def _find_def_for_string(mem: Any, str_addr: int) -> int:
    """Globals layout: { const char* name; CEconItemAttributeDefinition* def; }

    Only accept def pointers inside client.dll — heap xrefs crash SetDynAttr (042153).
    """
    base = mem.client_base
    mod = next(x for x in mem.pm.list_modules() if x.name.lower() == "client.dll")
    size = mod.SizeOfImage
    mod_lo, mod_hi = base, base + size
    want = struct.pack("<Q", str_addr)
    chunk = 0x100000
    best = 0
    for off in range(0, size, chunk):
        try:
            data = mem.pm.read_bytes(base + off, min(chunk + 16, size - off))
        except Exception:
            continue
        i = 0
        while True:
            j = data.find(want, i)
            if j < 0:
                break
            if j % 8 == 0 and j + 16 <= len(data):
                def_ptr = struct.unpack_from("<Q", data, j + 8)[0]
                if mod_lo <= def_ptr < mod_hi:
                    return def_ptr
                # Prefer module-resident; ignore heap false positives.
            i = j + 8
    return best


def resolve_econ_attr_defs(mem: Any | None = None, *, force: bool = False) -> EconAttrDefs:
    global _cached
    if _cached is not None and _cached.ok and not force:
        return _cached
    if mem is None:
        from memory import Memory
        mem = Memory()
    out = EconAttrDefs()
    for name in _ATTR_NAMES:
        s = _find_ascii(mem, name.encode("ascii"))
        if not s:
            app_log.warn(f"econ_attrs: string not found: {name}")
            continue
        d = _find_def_for_string(mem, s)
        if not d:
            app_log.warn(f"econ_attrs: def not found for: {name}")
            continue
        if name.endswith("prefab"):
            out.paint = d
        elif name.endswith("seed"):
            out.seed = d
        elif name.endswith("wear"):
            out.wear = d
    if out.ok:
        app_log.info(
            f"econ_attrs: paint={hex(out.paint)} seed={hex(out.seed)} "
            f"wear={hex(out.wear)}",
        )
        _cached = out
    else:
        app_log.warn(
            f"econ_attrs: incomplete paint={hex(out.paint)} "
            f"seed={hex(out.seed)} wear={hex(out.wear)}",
        )
    return out
