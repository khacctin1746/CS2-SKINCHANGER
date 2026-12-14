"""Debug theo dõi: ghim giá trị skin liên tục trong ~12s và log vũ khí đang cầm.

Mục đích: kiểm tra xem skin có render khi RÚT LẠI VŨ KHÍ hay không (đây là cách
pure-external đáng tin cậy nhất). Trong lúc script chạy:
  1. Cầm một khẩu SÚNG (vd AK-47).
  2. Bấm phím Q vài lần để đổi qua lại vũ khí.
  3. Nhìn xem skin có hiện lúc rút súng ra không.

TẮT GUI trước khi chạy để tránh ghi chồng.
"""

from __future__ import annotations

import sys
import time

sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]

import json
import os

import attributes
import offsets as offsets_mod
from config import resolve as resolve_config
from entities import get_local_pawn, get_my_weapons, resolve_handle
from memory import Memory
from regenerate import Regenerator
from skins import SkinDatabase

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main() -> int:
    db = SkinDatabase()
    off = offsets_mod.load()
    mem = Memory()
    regen = Regenerator(mem)

    raw = json.load(open(os.path.join(_ROOT, "config.json"), encoding="utf-8"))
    cfg = resolve_config(raw, db)
    knife_idx = db.knife_def_indexes()
    print(f"regen available={regen.available} | súng cấu hình def={sorted(cfg.gun_defs())} "
          f"| có dao={cfg.knife is not None}")
    print(">>> HÃY CẦM KHẨU AK-47 (def=7) và bấm Q vài lần trong 45s tới <<<\n")

    # Skin dự phòng cho MỌI def (để test dù bạn cầm súng gì): lấy skin đầu tiên có.
    fallback_paint = {}
    for e in db.entries:
        if e.paint_index > 0 and e.def_index not in fallback_paint:
            fallback_paint[e.def_index] = e.paint_index

    class _T:
        def __init__(self, p, w=0.01, s=0):
            self.paint_kit, self.wear, self.seed, self.stattrak = p, w, s, -1

    def target_for(cur_def):
        if cfg.knife is not None and cur_def in knife_idx:
            return cfg.knife, True
        gi = cfg.gun_for_team(cur_def, 0)
        if gi is not None:
            return gi, False
        # Không cấu hình -> áp skin test bất kỳ để kiểm tra render.
        if cur_def in fallback_paint:
            return _T(fallback_paint[cur_def]), False
        return None, False

    end = time.time() + 45
    last_log = 0.0
    last_regen = 0.0
    while time.time() < end:
        pawn = get_local_pawn(mem, off)
        if not pawn:
            time.sleep(0.15)
            continue
        weapons = get_my_weapons(mem, off, pawn)

        ws_ptr = mem.read_ptr(pawn + off.m_pWeaponServices)
        active_h = mem.read_u32(ws_ptr + off.m_hActiveWeapon) if ws_ptr else 0
        active = resolve_handle(mem, off, active_h) if active_h else 0

        now = time.time()
        do_regen = now - last_regen >= 0.5
        attr_cache: dict = {}
        for w in weapons:
            cur_def = mem.read_i32(w + off.item_definition_index)
            info, _cm = target_for(cur_def)
            if info is None:
                continue
            mem.write_bytes(w + off.item_initialized, b"\x00")
            mem.write_i32(w + off.item_id_high, -1)
            mem.write_i32(w + off.item_id_low, -1)
            mem.write_bytes(w + off.item_disallow_soc, b"\x01")
            mem.write_i32(w + off.m_nFallbackPaintKit, info.paint_kit)
            mem.write_float(w + off.m_flFallbackWear, info.wear)
            mem.write_i32(w + off.m_nFallbackSeed, info.seed)
            mem.write_i32(w + off.m_nFallbackStatTrak, -1)
            mem.write_bytes(w + off.item_initialized, b"\x01")
            # QUAN TRỌNG: tiêm attribute list — đường render đọc paint từ đây.
            attributes.inject(mem, w + off.weapon_attribute_vector,
                              info.paint_kit, info.seed, info.wear, attr_cache)
            if do_regen and regen.available:
                regen.regenerate(w)
        if do_regen:
            last_regen = now

        if now - last_log >= 1.0:
            defs = [mem.read_i32(w + off.item_definition_index) for w in weapons]
            if active:
                ad = mem.read_i32(active + off.item_definition_index)
                ap = mem.read_i32(active + off.m_nFallbackPaintKit)
                info, _ = target_for(ad)
                tgt = info.paint_kit if info else "(không cấu hình)"
                kind = "DAO" if ad in knife_idx else "SÚNG"
                print(f"  [{now:.0f}] cầm {kind} def={ad} paint_ghi={ap} paint_muốn={tgt} "
                      f"| tất cả def={defs}")
            else:
                print(f"  [{now:.0f}] chưa rút vũ khí | def={defs}")
            last_log = now
        time.sleep(0.12)

    print("\nHẾT 12s. Trong lúc nãy bạn có thấy skin đổi khi rút súng không?")
    mem.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
