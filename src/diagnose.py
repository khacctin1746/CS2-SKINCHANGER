"""Chẩn đoán: chạy MỘT lần, in ra từng bước để tìm chỗ hỏng khi đổi skin."""

from __future__ import annotations

import sys

sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]

import offsets as offsets_mod
from entities import get_local_pawn, get_my_weapons, resolve_handle
from memory import Memory
from player_diag import is_admin, probe_player_state


def main() -> int:
    print("=== CHẨN ĐOÁN CS2 SKIN CHANGER ===\n")
    print(f"[*] Quyền Administrator: {is_admin()}")
    if not is_admin():
        print("    ⚠ Chưa chạy bằng Administrator -> đọc/ghi bộ nhớ có thể thất bại.")

    print("[*] Tải offset...")
    off = offsets_mod.load()
    print(f"    dwLocalPlayerController = 0x{off.dwLocalPlayerController:X}")
    print(f"    dwLocalPlayerPawn       = 0x{off.dwLocalPlayerPawn:X}")
    print(f"    dwEntityList            = 0x{off.dwEntityList:X}")

    print("[*] Gắn vào cs2.exe...")
    mem = Memory()
    print(f"    client.dll @ 0x{mem.client_base:X}")

    print("[*] Probe player state (refresh base + engine signon)...")
    probe = probe_player_state(mem, off, refresh_base=True)
    for line in probe.verbose_lines():
        print(f"    {line}")

    pawn = probe.pawn or get_local_pawn(mem, off)
    print(f"\n[*] pawn kết luận = 0x{pawn:X}")
    if not pawn:
        print("    ✗ Không đọc được pawn.")
        if probe.hints:
            print(f"    → {probe.hints[0]}")
        print("      Chạy lại khi đã spawn trong Deathmatch/Practice (signon=FULL).")
        mem.close()
        return 1

    print("[*] Đọc weapon services + danh sách vũ khí...")
    ws = mem.read_ptr(pawn + off.m_pWeaponServices)
    print(f"    weaponServices = 0x{ws:X}")
    weapons = get_my_weapons(mem, off, pawn)
    print(f"    số vũ khí tìm thấy: {len(weapons)}")

    active = mem.read_u32(ws + off.m_hActiveWeapon) if ws else 0
    active_addr = resolve_handle(mem, off, active) if active else 0
    print(f"    vũ khí đang cầm @ 0x{active_addr:X}")

    for i, w in enumerate(weapons):
        try:
            def_idx = mem.read_i32(w + off.item_definition_index)
            paint = mem.read_i32(w + off.m_nFallbackPaintKit)
            id_high = mem.read_i32(w + off.item_id_high)
            marker = " <== đang cầm" if w == active_addr else ""
            print(f"      [{i}] 0x{w:X} def_index={def_idx} paint={paint} "
                  f"itemIDHigh={id_high}{marker}")
        except Exception as exc:  # noqa: BLE001
            print(f"      [{i}] 0x{w:X} ĐỌC LỖI: {exc}")

    if not weapons:
        print("    ✗ Không thấy vũ khí (túi đồ trống).")
        print("      Đây thường là lý do skin không hiện: bạn chưa cầm súng nào.")
        print("      => Mua/nhặt súng (mở bảng mua bằng phím B ở khu an toàn),")
        print("         hoặc bật bot_add / cấp súng trong map workshop, rồi rút súng ra.")

    print("[*] Kiểm tra găng tay (m_EconGloves)...")
    glove_def = mem.read_i32(pawn + off.m_EconGloves + off.iv_item_definition_index)
    print(f"    glove def_index hiện tại = {glove_def}")

    print("\n[*] Thử GHI test lên vũ khí đầu tiên (nếu có)...")
    if weapons:
        w = weapons[0]
        try:
            before = mem.read_i32(w + off.m_nFallbackPaintKit)
            mem.write_i32(w + off.m_nFallbackPaintKit, before)  # ghi lại chính nó
            print("    ✓ Ghi bộ nhớ THÀNH CÔNG (có quyền ghi).")
        except Exception as exc:  # noqa: BLE001
            print(f"    ✗ Ghi bộ nhớ THẤT BẠI: {exc}")
            print("      => Gần như chắc chắn do thiếu quyền Administrator.")

    mem.close()
    print("\n=== KẾT THÚC CHẨN ĐOÁN ===")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
