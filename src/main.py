"""CLI cho CS2 Skin Changer (chỉ dùng trên server riêng / offline).

Lệnh:
  python src/main.py                     Mở ứng dụng (hoặc chạy run.bat)
  python src/main.py gui                 Mở giao diện desktop (Tkinter)
  python src/main.py gui-web             Giao diện Web (tùy chọn)
  python src/main.py gui-winui           Giao diện WinUI 3 (C#) — đẹp / mượt
  python src/main.py search <từ khoá>   Tìm tên skin để điền vào config.json
  python src/main.py offsets             Tải & in offset mới nhất (kiểm tra kết nối)
  python src/main.py run [config.json]   Chạy skin changer (mặc định đọc config.json)
  python src/main.py diagnose            Chẩn đoán khi skin không hiện
  python src/main.py scan                Quét internal functions (cần CS2 đang chạy)
  python src/main.py textures            Tải toàn bộ ảnh preview skin vào cache/
  python src/main.py assets [từ khoá]    Quét VPK game CS2 xem texture skin có sẵn
  python src/main.py extract [từ khoá]   Trích texture/model skin từ VPK game -> cache/
  python src/main.py overlay [config.json]  Ghi đè file skin từ VPK vào folder game
"""

from __future__ import annotations

import os
import sys

# Console Windows mặc định là cp1252, không in được tiếng Việt -> ép UTF-8.
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")  # type: ignore[attr-defined]
    except (AttributeError, ValueError):
        pass

import offsets as offsets_mod
from config import load as load_config
from memory import Memory
from skin_changer import run as run_changer
from skins import SkinDatabase

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_DEFAULT_CONFIG = os.path.join(_ROOT, "config.json")

_WARNING = """
============================================================
  CẢNH BÁO: Tool này ĐỌC/GHI bộ nhớ tiến trình cs2.exe.
  - CHỈ dùng trên SERVER RIÊNG của bạn hoặc chế độ offline.
  - TUYỆT ĐỐI KHÔNG dùng trên server Valve / matchmaking:
    nguy cơ bị VAC ban vĩnh viễn tài khoản.
  - Nên dùng tài khoản phụ. Bạn tự chịu trách nhiệm.
============================================================
"""


def cmd_search(args: list[str]) -> int:
    if not args:
        print("Cách dùng: python src/main.py search <từ khoá>")
        return 1
    query = " ".join(args)
    db = SkinDatabase()
    results = db.search(query)
    if not results:
        print(f"Không tìm thấy skin nào khớp '{query}'.")
        return 0
    print(f"Tìm thấy {len(results)} kết quả cho '{query}':\n")
    for e in results:
        tag = " [DAO]" if e.is_knife else (" [GĂNG]" if e.is_glove else "")
        print(f"  {e.name}{tag}")
        print(f"      def_index={e.def_index}  paint={e.paint_index}  "
              f"float {e.min_float:.2f}-{e.max_float:.2f}")
    print("\nChép chính xác phần tên (trong dấu ngoặc) vào 'skin' của config.json.")
    return 0


def cmd_offsets(_args: list[str]) -> int:
    o = offsets_mod.load(force_refresh=True)
    print("Đã tải offset mới nhất từ cs2-dumper:\n")
    for name, val in o.__dict__.items():
        print(f"  {name:26} = {val}  (0x{val:X})")
    return 0


def cmd_run(args: list[str]) -> int:
    print(_WARNING)
    config_path = args[0] if args else _DEFAULT_CONFIG

    print("[1/4] Đang tải database skin...")
    db = SkinDatabase()

    print("[2/4] Đang đọc config...")
    cfg = load_config(config_path, db)
    gun_defs = cfg.gun_defs()
    total = (
        len(gun_defs)
        + len(cfg.all_knives())
        + len(cfg.all_gloves())
    )
    if total == 0:
        print("Config không có skin hợp lệ nào. Hãy sửa config.json rồi thử lại.")
        return 1
    extras = []
    if cfg.any_knife():
        extras.append("dao")
    if cfg.any_glove():
        extras.append("găng tay")
    suffix = (" + " + " + ".join(extras)) if extras else ""
    print(f"      Đã nạp {len(gun_defs)} skin súng{suffix}.")
    if cfg.safe_mode:
        print("      Chế độ AN TOÀN — chỉ ghi fallback (texture thường không đổi).")
    else:
        print("      Full render: attribute + mesh + gọi hàm game trên game thread.")
    if cfg.attribute_injection or not cfg.safe_mode:
        if cfg.any_glove():
            print("      Găng tay: bật.")
    elif cfg.any_glove():
        print("      Găng tay: bật checkbox Găng tay trong GUI để áp.")

    print("[3/4] Đang tải offset (cs2-dumper)...")
    off = offsets_mod.load()

    print("[4/4] Đang gắn vào cs2.exe...")
    mem = Memory()
    print(f"      client.dll @ 0x{mem.client_base:X}\n")

    knife_idx = db.knife_def_indexes()
    try:
        run_changer(mem, off, cfg, knife_idx)
    except KeyboardInterrupt:
        print("\n[skin-changer] Đã dừng theo yêu cầu.")
    finally:
        mem.close()
    return 0


def cmd_gui(_args: list[str]) -> int:
    import gui
    gui.main()
    return 0


def cmd_gui_web(_args: list[str]) -> int:
    import gui_web
    return gui_web.main()


def cmd_gui_winui(_args: list[str]) -> int:
    """Build (nếu cần) và mở WinUI 3 shell — backend vẫn là Python FastAPI."""
    import subprocess
    from pathlib import Path

    root = Path(_ROOT)
    bat = root / "run_winui.bat"
    if bat.exists():
        return subprocess.call(["cmd", "/c", str(bat)], cwd=str(root))
    print("Thiếu run_winui.bat — mở ui/Cs2SkinChanger.UI bằng Visual Studio / dotnet.")
    return 1


def cmd_diagnose(_args: list[str]) -> int:
    import diagnose
    return diagnose.main()


def cmd_scan(_args: list[str]) -> int:
    from internal import InternalFunctions
    from regenerate import Regenerator

    print("Đang gắn vào cs2.exe và quét pattern trong client.dll...\n")
    mem = Memory()
    print(f"client.dll @ 0x{mem.client_base:X}\n")

    regen = Regenerator(mem)
    if regen.available:
        print(f"  RegenerateWeaponSkins     @ 0x{regen.addr:X}")
    else:
        print("  RegenerateWeaponSkins     NOT FOUND")

    internals = InternalFunctions(mem, quiet=True, enable_calls=False)
    for name, addr in internals.addresses().items():
        if name == "RegenerateWeaponSkins":
            continue
        if addr:
            print(f"  {name:28} @ 0x{addr:X}")
        else:
            print(f"  {name:28} NOT FOUND")

    found = sum(1 for a in internals.addresses().values() if a)
    print(f"\nTìm thấy {found} hàm. Texture in-game cần ít nhất UpdateSkin + UpdateCompositeMaterial.")
    mem.close()
    return 0


def cmd_build(_args: list[str]) -> int:
    import subprocess
    script = os.path.join(os.path.dirname(os.path.dirname(__file__)), "native", "build.ps1")
    print("Đang build skinhook.dll...")
    r = subprocess.run(
        ["powershell", "-ExecutionPolicy", "Bypass", "-File", script],
        cwd=os.path.dirname(script),
    )
    return r.returncode


def cmd_inject(_args: list[str]) -> int:
    from injector import inject, is_built
    from ipc import get_ipc
    if not is_built():
        print("Chưa có DLL. Chạy: py src/main.py build")
        return 1
    get_ipc()  # tạo shared memory trước
    print("Đang inject skinhook.dll vào cs2.exe...")
    if inject():
        print("Inject OK. Chờ vài giây rồi chạy GUI.")
        return 0
    print("Inject thất bại. Chạy tool với quyền Admin?")
    return 1


def cmd_overlay(args: list[str]) -> int:
    config_path = args[0] if args else _DEFAULT_CONFIG
    db = SkinDatabase()
    cfg = load_config(config_path, db)
    from skin_overlay import apply_overlay
    print("Áp overlay client-side vào game/csgo/ (chạy TRƯỚC khi mở CS2)\n")
    result = apply_overlay(cfg, quiet=False)
    return 0 if result.get("ok") else 1


def cmd_deploy(args: list[str]) -> int:
    if not args:
        print("Cách dùng: py src/main.py deploy <paint_index>  (vd 282 = AK Redline)")
        return 1
    from deploy_game import main as deploy_main
    return deploy_main([args[0]])


def cmd_extract(args: list[str]) -> int:
    from extract_game import main as extract_main
    return extract_main(args)


def cmd_assets(args: list[str]) -> int:
    from game_assets import main as assets_main
    return assets_main(args)


def cmd_textures(args: list[str]) -> int:
    from textures import download_all, load_skins_raw

    items = load_skins_raw()
    with_img = sum(1 for i in items if i.get("image"))
    print(f"Database: {len(items)} skin, {with_img} có URL ảnh preview.\n")

    if args and args[0] == "--info":
        print("Chạy không có --info để tải toàn bộ vào cache/textures/")
        return 0

    ok = 0

    def progress(done, total, name, success):
        nonlocal ok
        if success:
            ok += 1
        if done % 50 == 0 or done == total:
            print(f"\r  {done}/{total} ({ok} OK) — {name[:50]:<50}", end="", flush=True)

    print("Đang tải texture preview (ByMykel API -> cache/textures/)...")
    download_all(progress_cb=progress)
    print(f"\n\nXong: {ok}/{with_img} ảnh đã cache.")
    return 0


def main() -> int:
    if len(sys.argv) < 2:
        return cmd_gui([])
    cmd, rest = sys.argv[1], sys.argv[2:]
    handlers = {
        "search": cmd_search,
        "offsets": cmd_offsets,
        "run": cmd_run,
        "gui": cmd_gui,
        "gui-web": cmd_gui_web,
        "gui-winui": cmd_gui_winui,
        "diagnose": cmd_diagnose,
        "scan": cmd_scan,
        "textures": cmd_textures,
        "assets": cmd_assets,
        "extract": cmd_extract,
        "overlay": cmd_overlay,
        "deploy": cmd_deploy,
        "build": cmd_build,
        "inject": cmd_inject,
    }
    handler = handlers.get(cmd)
    if handler is None:
        print(__doc__)
        return 1
    try:
        return handler(rest)
    except RuntimeError as exc:
        print(f"\nLỖI: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
