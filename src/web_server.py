"""Web UI server — FastAPI + WebSocket log stream."""

from __future__ import annotations

import asyncio
import json
import os
import threading
import traceback
from pathlib import Path
from typing import Any

import app_log
import offsets as offsets_mod
from config import resolve as resolve_config
from loadout_slots import (
    CT_SLOTS,
    SHARED_SLOTS,
    T_SLOTS,
    absolute_asset_paths,
    default_asset_paths,
    is_glove_slot,
    is_knife_slot,
    loadout_to_skins,
    migrate_team_cosmetics,
    skins_to_loadout,
    slot_by_id,
)
from memory import Memory
from skin_changer import run as run_changer
from skins import SkinDatabase

from app_paths import app_root, bundle_root, is_frozen, setup_runtime

setup_runtime()
_ROOT = app_root() if is_frozen() else Path(__file__).resolve().parent.parent


def _web_dir() -> Path:
    bundled = bundle_root()
    if bundled is not None:
        cand = bundled / "web"
        if cand.is_dir():
            return cand
    return _ROOT / "web"


_WEB_DIR = _web_dir()
_DEFAULT_CONFIG = _ROOT / "config.json"
_DEFAULT_GAME = ""


def _empty_config() -> dict:
    return {
        "steam_id64": 0,
        "loadout": {"ct": {}, "t": {}, "shared": {}},
        "skins": [],
        "game_csgo": "",
        "memory_light": True,
        "remote_regen": True,
        "file_overlay": True,
        "overlay_only": False,
        "use_dll": True,
        "attribute_injection": False,
        "auto_overlay": False,
        "dll_full_rebuild": False,
        "enable_guns": True,
        "enable_knife": True,
        "enable_gloves": True,
        "safe_mode": True,
    }

try:
    from fastapi import FastAPI, HTTPException, WebSocket, WebSocketDisconnect
    from fastapi.responses import FileResponse, HTMLResponse
    from fastapi.staticfiles import StaticFiles
except ImportError as exc:
    raise RuntimeError("Cần cài: pip install fastapi uvicorn[standard]") from exc


def _slot_dict(s) -> dict:
    return {
        "slot_id": s.slot_id,
        "label": s.label,
        "category": s.category,
        "def_index": s.def_index,
        "team": s.team,
        "weapon": s.weapon_display,
        "weapon_id": s.weapon_id,
    }


class AppState:
    def __init__(self) -> None:
        self.db: SkinDatabase | None = None
        self.db_lock = threading.Lock()
        self.config: dict = {}
        self.running = False
        self.stop_flag = threading.Event()
        self.worker: threading.Thread | None = None
        self.mem: Memory | None = None
        self.status: dict[str, Any] = {"state": "idle"}
        self.log_subscribers: set[asyncio.Queue[str]] = set()
        self._loop: asyncio.AbstractEventLoop | None = None
        self.overlay_busy = False
        self.overlay_result: dict[str, Any] = {"ok": True, "state": "idle"}
        self._overlay_lock = threading.Lock()

    def ensure_db(self) -> SkinDatabase:
        with self.db_lock:
            if self.db is None:
                self.db = SkinDatabase()
            return self.db

    def load_config_file(self) -> dict:
        if _DEFAULT_CONFIG.exists():
            with open(_DEFAULT_CONFIG, encoding="utf-8") as f:
                self.config = json.load(f)
        else:
            self.config = _empty_config()

        # Luôn chuẩn hoá loadout; không migrate skins mẫu cũ nếu loadout đã có.
        if not self.config.get("loadout"):
            self.config["loadout"] = {"ct": {}, "t": {}, "shared": {}}
        else:
            self.config["loadout"] = migrate_team_cosmetics(self.config["loadout"])

        # Tự nhận path CS2 nếu trống / không hợp lệ.
        try:
            from game_detect import resolve_game_csgo
            resolved = resolve_game_csgo(self.config.get("game_csgo") or None)
            if resolved:
                self.config["game_csgo"] = resolved
        except Exception:  # noqa: BLE001
            pass

        if "skins" not in self.config:
            self.config["skins"] = []
        return self.config

    def save_config_file(self) -> None:
        with open(_DEFAULT_CONFIG, "w", encoding="utf-8") as f:
            json.dump(self.config, f, ensure_ascii=False, indent=2)

    def resolved(self):
        db = self.ensure_db()
        raw = dict(self.config)
        raw["skins"] = loadout_to_skins(self.config.get("loadout", {}))
        return resolve_config(raw, db)

    def broadcast_log(self, line: str) -> None:
        if not app_log.is_enabled():
            return
        loop = self._loop
        if not loop:
            return

        def _safe_put(q: asyncio.Queue[str], msg: str) -> None:
            try:
                q.put_nowait(msg)
            except asyncio.QueueFull:
                try:
                    q.get_nowait()
                except asyncio.QueueEmpty:
                    pass
                try:
                    q.put_nowait(msg)
                except asyncio.QueueFull:
                    pass

        for q in list(self.log_subscribers):
            try:
                loop.call_soon_threadsafe(_safe_put, q, line)
            except Exception:  # noqa: BLE001
                # Không huỷ subscriber — log vẫn tiếp tục ở lần sau.
                pass

    def status_cb(self, info: dict) -> None:
        self.status = info

    def stop(self) -> None:
        self.stop_flag.set()

    def start_changer(self) -> None:
        if self.running:
            return
        cfg = self.resolved()
        if not cfg.has_loadout():
            raise RuntimeError("Loadout trống — gán skin trước")

        overlay_only = bool(self.config.get("overlay_only"))
        use_dll = bool(self.config.get("use_dll"))

        self.stop_flag.clear()
        self.running = True
        self.status = {
            "state": "waiting_cs2",
            "progress": "wait_cs2",
            "progress_label": "Chờ CS2…",
            "dll_ok": False,
        }

        def work() -> None:
            mem = None
            try:
                if overlay_only:
                    from skin_overlay import apply_overlay
                    game = Path(self.config.get("game_csgo", _DEFAULT_GAME))
                    self.status = {
                        "state": "loading",
                        "progress": "loading",
                        "progress_label": "Đang load skin…",
                        "dll_ok": False,
                    }
                    app_log.info("Overlay ngay: trích + copy file vào game/csgo/ ...")
                    r = apply_overlay(cfg, game_csgo=game, quiet=True)
                    n = r.get("deployed_files", 0) if r.get("ok") else 0
                    app_log.info(f"Overlay xong: {n} file" if r.get("ok") else "Overlay lỗi")
                    return

                off = offsets_mod.load()
                if use_dll:
                    self.status = {
                        "state": "waiting_cs2",
                        "progress": "wait_cs2",
                        "progress_label": "Chờ CS2…",
                        "dll_ok": False,
                    }
                    mem = Memory.wait_attach(should_stop=self.stop_flag.is_set)
                    self.status = {
                        "state": "loading",
                        "progress": "loading",
                        "progress_label": "Đang load skin…",
                        "dll_ok": False,
                    }
                    app_log.info("CS2 sẵn sàng — inject DLL Nerv")
                else:
                    mem = Memory()
                    self.status = {
                        "state": "loading",
                        "progress": "loading",
                        "progress_label": "Đang load skin…",
                        "dll_ok": True,
                    }
                    app_log.info("Đã kết nối cs2.exe")
                self.mem = mem
                knife_idx = self.ensure_db().knife_def_indexes()
                run_changer(
                    mem, off, cfg, knife_idx,
                    status_cb=self.status_cb,
                    should_stop=self.stop_flag.is_set,
                    skip_overlay=True,
                )
            except RuntimeError as exc:
                app_log.error(str(exc))
            except Exception as exc:  # noqa: BLE001
                app_log.error(f"Lỗi: {exc}")
                app_log.error(traceback.format_exc())
            finally:
                if mem:
                    mem.close()
                self.mem = None
                self.running = False
                self.status = {"state": "idle"}

        self.worker = threading.Thread(target=work, daemon=True)
        self.worker.start()


state = AppState()
app = FastAPI(title="CS2 Skin Changer", version="1.0")


@app.on_event("startup")
async def _startup() -> None:
    state._loop = asyncio.get_running_loop()
    state.load_config_file()

    def _handler(line: str) -> None:
        state.broadcast_log(line)

    app_log.set_handler(_handler)
    for line in app_log.get_buffer():
        _handler(line)

    def _db_load() -> None:
        try:
            state.ensure_db()
            app_log.info("Thư viện skin sẵn sàng")
        except Exception as exc:  # noqa: BLE001
            app_log.error(f"Lỗi tải DB: {exc}")

    threading.Thread(target=_db_load, daemon=True).start()


@app.get("/", response_class=HTMLResponse)
async def index() -> HTMLResponse:
    html = _WEB_DIR / "index.html"
    if not html.exists():
        raise HTTPException(404, "web/index.html không tồn tại")
    return HTMLResponse(html.read_text(encoding="utf-8"))


static_dir = _WEB_DIR / "static"
if static_dir.exists():
    app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")


@app.get("/api/health")
async def health() -> dict:
    return {"ok": True, "running": state.running}


@app.get("/api/logging")
async def api_logging_get() -> dict:
    try:
        import event_trace
        trace_paused = event_trace.is_paused()
    except Exception:  # noqa: BLE001
        trace_paused = False
    return {
        "ok": True,
        "enabled": app_log.is_enabled(),
        "event_trace_paused": trace_paused,
    }


@app.put("/api/logging")
async def api_logging_put(body: dict) -> dict:
    enabled = bool(body.get("enabled", True))
    app_log.set_enabled(enabled)
    if enabled:
        app_log.info("Nhat ky bat — UI log + event_trace + WS")
    return {
        "ok": True,
        "enabled": app_log.is_enabled(),
        "event_trace_paused": (not enabled),
    }


@app.get("/api/game/detect")
async def api_game_detect(prefer: str = "") -> dict:
    from game_detect import detect_game_csgo, resolve_game_csgo
    hit = detect_game_csgo(prefer or None)
    if hit.get("ok") and hit.get("path"):
        state.config["game_csgo"] = hit["path"]
        try:
            state.save_config_file()
        except Exception:  # noqa: BLE001
            pass
    elif not state.config.get("game_csgo"):
        resolved = resolve_game_csgo(None)
        if resolved:
            state.config["game_csgo"] = resolved
            hit = {"ok": True, "path": resolved, "source": "resolve", "candidates": [resolved]}
    return hit


@app.post("/api/config/reset-loadout")
async def api_reset_loadout() -> dict:
    state.config["loadout"] = {"ct": {}, "t": {}, "shared": {}}
    state.config["skins"] = []
    state.save_config_file()
    return {"ok": True, "loadout": state.config["loadout"]}


@app.get("/api/slots")
async def api_slots() -> dict:
    return {
        "ct": [_slot_dict(s) for s in CT_SLOTS],
        "t": [_slot_dict(s) for s in T_SLOTS],
        "shared": [_slot_dict(s) for s in SHARED_SLOTS],
    }


@app.get("/api/config")
async def api_get_config() -> dict:
    # Trước đây đọc lại config.json + dò đường CS2 mỗi lần gọi, kể cả khi state
    # đã giữ đúng bản mới nhất (mọi PUT đều cập nhật state trước khi ghi đĩa).
    # UI gọi endpoint này lúc bootstrap và sau mỗi lần đổi loadout.
    if state.config:
        return state.config
    return state.load_config_file()


@app.put("/api/config")
async def api_put_config(body: dict) -> dict:
    state.config = body
    if not state.config.get("loadout"):
        state.config["loadout"] = {"ct": {}, "t": {}, "shared": {}}
    state.config["skins"] = loadout_to_skins(state.config["loadout"])
    try:
        from game_detect import resolve_game_csgo
        resolved = resolve_game_csgo(state.config.get("game_csgo") or None)
        if resolved:
            state.config["game_csgo"] = resolved
    except Exception:  # noqa: BLE001
        pass
    state.save_config_file()
    return {"ok": True, "game_csgo": state.config.get("game_csgo", "")}


@app.get("/api/skins/search")
async def api_search(q: str = "", team: str = "", slot_id: str = "", limit: int = 200) -> dict:
    db = state.ensure_db()
    results: list = []
    if slot_id:
        slot = slot_by_id(slot_id)
        if slot:
            if is_glove_slot(slot.slot_id):
                pool = db.gloves()
            elif is_knife_slot(slot.slot_id):
                pool = db.knives()
            else:
                pool = db.by_def_index(slot.def_index)
            qn = q.strip().lower()
            if qn:
                pool = [
                    e for e in pool
                    if qn in e.name.lower() or qn in (e.weapon_name or "").lower()
                ]
            results = pool[: max(1, min(limit, 500))]
    elif q.strip():
        results = db.search(q.strip())[: max(1, min(limit, 500))]
    else:
        results = db.entries[: max(1, min(limit, 500))]

    return {
        "items": [
            {
                "name": e.name,
                "paint_index": e.paint_index,
                "def_index": e.def_index,
                "type": "glove" if e.is_glove else ("knife" if e.is_knife else "gun"),
                "min_float": e.min_float,
                "max_float": e.max_float,
                "weapon_name": e.weapon_name,
                "image": e.image or "",
                "category": e.category,
                "phase": e.phase or "",
                "rarity": e.rarity or "",
                "rarity_name": e.rarity_name or "",
                "rarity_color": e.rarity_color or "",
            }
            for e in results
        ]
    }


@app.post("/api/skins/resolve")
async def api_skins_resolve(body: dict) -> dict:
    """Resolve rarity/color for equipped loadout names (UI only — no game path)."""
    db = state.ensure_db()
    names = body.get("names") or []
    if not isinstance(names, list):
        names = []
    items: list[dict] = []
    seen: set[str] = set()
    for raw in names[:200]:
        name = str(raw or "").strip()
        if not name or name.lower() in seen:
            continue
        seen.add(name.lower())
        e = db.find_exact(name)
        if e is None:
            continue
        items.append({
            "name": e.name,
            "paint_index": e.paint_index,
            "def_index": e.def_index,
            "type": "glove" if e.is_glove else ("knife" if e.is_knife else "gun"),
            "rarity": e.rarity or "",
            "rarity_name": e.rarity_name or "",
            "rarity_color": e.rarity_color or "",
            "phase": e.phase or "",
            "image": e.image or "",
        })
    return {"ok": True, "items": items}


@app.get("/api/skins/texture")
async def api_texture(name: str):
    from textures import get_texture_path
    path = get_texture_path(name)
    if not path or not os.path.exists(path):
        raise HTTPException(404, "Chưa có texture — bấm Tải texture")
    return FileResponse(path, media_type="image/png")


@app.get("/api/slot-paths")
async def api_slot_paths(team: str, slot_id: str) -> dict:
    slot = slot_by_id(slot_id)
    if not slot:
        raise HTTPException(404, "Slot không tồn tại")
    game = Path(state.config.get("game_csgo", _DEFAULT_GAME))
    hint = team if team in ("ct", "t") else "ct"
    rel = default_asset_paths(slot, game, team_hint=hint)
    abs_p = absolute_asset_paths(slot, game, team_hint=hint)
    assigned = (state.config.get("loadout", {}).get(team) or {}).get(slot_id, {})
    return {
        "slot": _slot_dict(slot),
        "assigned": assigned,
        "relative": rel,
        "absolute": [{"path": p, "exists": os.path.exists(p)} for p in abs_p],
    }


@app.get("/api/status")
async def api_status() -> dict:
    return {
        "running": state.running,
        "overlay_busy": state.overlay_busy,
        "overlay": dict(state.overlay_result),
        **state.status,
    }


@app.post("/api/run/start")
async def api_run_start() -> dict:
    if state.running:
        return {"ok": True, "running": True}
    try:
        state.start_changer()
    except RuntimeError as exc:
        raise HTTPException(400, str(exc)) from exc
    return {"ok": True, "running": True}


@app.post("/api/run/stop")
async def api_run_stop() -> dict:
    state.stop()
    return {"ok": True, "running": False}


@app.get("/api/overlay/status")
async def api_overlay_status() -> dict:
    return {
        "busy": state.overlay_busy,
        **dict(state.overlay_result),
    }


@app.post("/api/overlay")
async def api_overlay() -> dict:
    """Chạy overlay nền — tránh timeout HTTP 60s khi nhiều skin."""
    with state._overlay_lock:
        if state.overlay_busy:
            return {"ok": True, "started": False, "busy": True, "message": "Overlay đang chạy…"}
        state.overlay_busy = True
        state.overlay_result = {"ok": True, "state": "running", "deployed_files": 0}

    game = Path(state.config.get("game_csgo") or _DEFAULT_GAME or "")
    if not game or not (game / "pak01_dir.vpk").exists():
        try:
            from game_detect import resolve_game_csgo
            resolved = resolve_game_csgo(str(game) if game else None)
            if resolved:
                game = Path(resolved)
                state.config["game_csgo"] = resolved
        except Exception:  # noqa: BLE001
            pass

    def work() -> None:
        try:
            app_log.info(f"Overlay bắt đầu → {game}")
            cfg = state.resolved()
            from skin_overlay import apply_overlay
            r = apply_overlay(cfg, game_csgo=game, quiet=True)
            n = r.get("deployed_files", 0) if r.get("ok") else 0
            state.overlay_result = {
                "ok": bool(r.get("ok")),
                "state": "done",
                "deployed_files": n,
                "error": r.get("error"),
                "game_path": r.get("game_path") or str(game),
            }
            if r.get("ok"):
                app_log.info(f"Overlay xong: {n} file")
            else:
                app_log.error(f"Overlay thất bại: {r.get('error', 'không rõ')}")
        except Exception as exc:  # noqa: BLE001
            app_log.error(f"Overlay exception: {exc}")
            app_log.error(traceback.format_exc())
            state.overlay_result = {
                "ok": False,
                "state": "error",
                "deployed_files": 0,
                "error": str(exc),
            }
        finally:
            state.overlay_busy = False

    threading.Thread(target=work, daemon=True, name="overlay-worker").start()
    return {"ok": True, "started": True, "busy": True, "message": "Đang overlay… theo dõi nhật ký"}


@app.post("/api/extract")
async def api_extract() -> dict:
    loadout = state.config.get("loadout", {})
    skins = loadout_to_skins(loadout) if loadout else list(state.config.get("skins", []))
    game = Path(state.config.get("game_csgo") or _DEFAULT_GAME or "")

    def work() -> None:
        try:
            import app_log as _log
            from extract_game import extract_paint_ids
            from game_detect import resolve_game_csgo

            root = Path(resolve_game_csgo(str(game) if game else None) or game)
            _log.info(f"Trich VPK bat dau -> {root}")
            if not skins:
                _log.warn("Loadout trong — khong co skin de trich. Hay chon skin truoc.")
                return

            db = state.ensure_db()
            paint_ids: list[int] = []
            labels: dict[int, str] = {}
            for s in skins:
                phase = str(s.get("phase") or "").strip() or None
                paint = s.get("paint_kit")
                try:
                    paint_i = int(paint) if paint not in (None, "") else None
                except (TypeError, ValueError):
                    paint_i = None
                e = db.find(s.get("skin", ""), phase=phase, paint_kit=paint_i)
                if e:
                    paint_ids.append(int(e.paint_index))
                    labels[int(e.paint_index)] = e.name
                else:
                    _log.warn(f"Khong tim thay skin: {s.get('skin')}")

            paint_ids = list(dict.fromkeys(paint_ids))
            if not paint_ids:
                _log.warn("Khong co paint_index hop le de trich.")
                return

            def progress(done: int, total: int, pid: int, name: str) -> None:
                _log.info(f"Trich [{done}/{total}] paint #{pid} {name or labels.get(pid, '')}")

            manifest = extract_paint_ids(
                root,
                paint_ids,
                progress_cb=progress,
            )
            n = manifest.get("extracted_unique_files", 0)
            _log.info(f"Trich VPK xong: {len(paint_ids)} paint, {n} file")
        except Exception as exc:  # noqa: BLE001
            app_log.error(str(exc))
            app_log.error(traceback.format_exc())

    threading.Thread(target=work, daemon=True, name="extract-worker").start()
    return {"ok": True, "message": "Dang trich VPK... xem nhat ky"}


@app.post("/api/textures/download")
async def api_textures() -> dict:
    from textures import download_all

    def work() -> None:
        try:
            download_all()
            app_log.info("Đã tải xong texture preview")
        except Exception as exc:  # noqa: BLE001
            app_log.error(str(exc))

    threading.Thread(target=work, daemon=True).start()
    return {"ok": True, "message": "Đang tải texture..."}


@app.websocket("/ws/logs")
async def ws_logs(ws: WebSocket) -> None:
    await ws.accept()
    q: asyncio.Queue[str] = asyncio.Queue(maxsize=500)
    state.log_subscribers.add(q)
    try:
        for line in app_log.get_buffer()[-120:]:
            await ws.send_text(line)
        while True:
            line = await q.get()
            await ws.send_text(line)
    except WebSocketDisconnect:
        pass
    finally:
        state.log_subscribers.discard(q)


def main(host: str = "127.0.0.1", port: int = 8787) -> None:
    import uvicorn
    print(f"\n  CS2 Skin Changer Web UI")
    print(f"  -> http://{host}:{port}\n")
    uvicorn.run(app, host=host, port=port, log_level="warning")


if __name__ == "__main__":
    main()
