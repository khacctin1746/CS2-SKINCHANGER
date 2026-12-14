"""Debug sâu: áp skin cho vũ khí đang cầm, đọc ngược lại từng bước để tìm lỗi.

Chạy khi ĐANG cầm súng trong trận (nên TẮT GUI trước để tránh ghi chồng).
"""

from __future__ import annotations

import sys
import time

sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]

import attributes
import offsets as offsets_mod
from entities import get_local_pawn, get_my_weapons
from memory import Memory
from regenerate import Regenerator
from skins import SkinDatabase


def dump_weapon(mem: Memory, off, w: int, label: str) -> None:
    d = mem.read_i32(w + off.item_definition_index)
    paint = mem.read_i32(w + off.m_nFallbackPaintKit)
    seed = mem.read_i32(w + off.m_nFallbackSeed)
    wear = mem.read_float(w + off.m_flFallbackWear)
    hi = mem.read_i32(w + off.item_id_high)
    lo = mem.read_i32(w + off.item_id_low)
    init = mem.read_bytes(w + off.item_initialized, 1)[0]
    soc = mem.read_bytes(w + off.item_disallow_soc, 1)[0]
    acc = mem.read_u32(w + off.account_id)
    print(f"    [{label}] def={d} paint={paint} seed={seed} wear={wear:.3f} "
          f"idHigh={hi} idLow={lo} init={init} disallowSOC={soc} acc={acc}")


def main() -> int:
    print("=== DEBUG APPLY ===\n")
    db = SkinDatabase()
    off = offsets_mod.load()
    mem = Memory()
    print(f"client.dll @ 0x{mem.client_base:X}")

    regen = Regenerator(mem)
    print(f"RegenerateWeaponSkins: available={regen.available} "
          f"addr={'0x%X' % regen.addr if regen.addr else 'N/A'}\n")

    pawn = get_local_pawn(mem, off)
    print(f"pawn = 0x{pawn:X}")
    weapons = get_my_weapons(mem, off, pawn) if pawn else []
    print(f"weapons found = {len(weapons)}\n")
    if not weapons:
        print("Không có vũ khí. Hãy cầm súng rồi chạy lại.")
        mem.close()
        return 1

    # Skin thử nghiệm: AK-47 | Redline (paint 282) áp cho def 7; với vũ khí khác
    # thì thử một skin phổ biến cho chính def đó nếu có.
    for i, w in enumerate(weapons):
        cur_def = mem.read_i32(w + off.item_definition_index)
        # Chọn 1 skin bất kỳ khớp def hiện tại từ DB để test.
        match = next((e for e in db.entries if e.def_index == cur_def and e.paint_index > 0), None)
        print(f"--- Vũ khí #{i} @0x{w:X} def={cur_def} "
              f"({'có skin test: '+match.name if match else 'KHÔNG có skin cho def này trong DB'}) ---")
        dump_weapon(mem, off, w, "TRƯỚC")
        if not match:
            continue

        target_paint = match.paint_index
        # Ghi giống hệt skin_changer._apply_to_weapon (không đổi model).
        mem.write_bytes(w + off.item_initialized, b"\x00")
        mem.write_i32(w + off.item_id_high, -1)
        mem.write_i32(w + off.item_id_low, -1)
        mem.write_bytes(w + off.item_disallow_soc, b"\x01")
        mem.write_i32(w + off.m_nFallbackPaintKit, target_paint)
        mem.write_i32(w + off.m_nFallbackSeed, 0)
        mem.write_float(w + off.m_flFallbackWear, 0.01)
        mem.write_i32(w + off.m_nFallbackStatTrak, -1)
        mem.write_bytes(w + off.item_initialized, b"\x01")
        dump_weapon(mem, off, w, "SAU GHI")

        # Đọc attribute vector trước khi tiêm.
        av = w + off.weapon_attribute_vector
        print(f"    attr vector: size={mem.read_i64(av)} ptr=0x{mem.read_ptr(av + 8):X}")
        cache: dict[int, int] = {}
        attributes.inject(mem, av, target_paint, 0, 0.01, cache)
        print(f"    -> sau khi tiêm: size={mem.read_i64(av)} ptr=0x{mem.read_ptr(av + 8):X}")

        ok = regen.regenerate(w)
        print(f"    regenerate() returned {ok}")
        dump_weapon(mem, off, w, "SAU REGEN")

    print("\n... đợi 1.5s xem game có ghi đè lại không ...")
    time.sleep(1.5)
    for i, w in enumerate(weapons):
        dump_weapon(mem, off, w, f"SAU 1.5s #{i}")

    print("\nHãy nhìn vào game NGAY BÂY GIỜ: skin đã đổi chưa?")
    mem.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
