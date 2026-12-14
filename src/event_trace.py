"""Event trace — bắt mọi event/API từ menu → sảnh → tìm trận → spawn.

File: logs/nerv_trace_YYYYMMDD_HHMMSS.jsonl
Mỗi dòng: {"t_ms", "wall", "seq", "cat", "event", "dt_ms"?, ...}

Cats: SESSION, PHASE, ENGINE, PAWN, HOLD, GUN, KNIFE, GLOVE, TEAM, SPAWN,
      DEATH, IPC, API, ATTR, BLOCK, LOOP, INJECT, NERV, PERF, LAG
"""

from __future__ import annotations

import json
import threading
import time
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path
from typing import Any, Iterator

from app_paths import app_root

_lock = threading.Lock()
_enabled = False
_paused = False  # user/master log off — không ghi JSONL / không mirror
_t0 = 0.0
_path: Path | None = None
_fp = None
_seq = 0
_marks: dict[str, float] = {}
_last: dict[str, Any] = {}
_throttle_at: dict[str, float] = {}
_mirror_info = True
_bytes_written = 0
# Session dài (farm cả đêm) ghi JSONL không giới hạn = đầy ổ. Cap file + dọn
# session cũ; vượt cap thì ngừng ghi file (log/mirror vẫn chạy).
_MAX_TRACE_BYTES = 64 * 1024 * 1024
_MAX_TRACE_FILES = 12
_trace_full_warned = False

# Loop timing (skin_changer ghi mỗi vòng).
_loop_last_t = 0.0
_loop_ms_ema = 0.0
_tick_ms_ema = 0.0
_gv_off_cache: int = 0

_MIRROR_CATS = frozenset({
    "HOLD", "GUN", "KNIFE", "GLOVE", "TEAM", "SPAWN", "DEATH", "IPC",
    "BLOCK", "PHASE", "ENGINE", "API", "ATTR", "INJECT", "PAWN", "PERF", "LAG",
    "PRELOAD",
})

_IPC_MODE_NAMES = {
    0: "regen",
    2: "update_skin",
    3: "set_body",
    4: "attr_inject",
    5: "attr_remove",
    6: "gun_instant",
    7: "knife_instant",
    8: "inventory_inject",
    9: "schema_offsets",
    10: "inventory_equip",
}

_SIGNON_LABELS = {
    -1: "unknown",
    0: "NONE",
    1: "CHALLENGE",
    2: "CONNECTED",
    3: "NEW",
    4: "PRESPAWN",
    5: "SPAWN",
    6: "FULL",
    7: "CHANGELEVEL",
}


def _logs_dir() -> Path:
    d = app_root() / "logs"
    d.mkdir(parents=True, exist_ok=True)
    return d


def _prune_old_traces(keep: int = _MAX_TRACE_FILES) -> None:
    try:
        files = sorted(
            _logs_dir().glob("nerv_trace_*.jsonl"),
            key=lambda p: p.stat().st_mtime,
        )
    except Exception:  # noqa: BLE001
        return
    for old in files[:-keep] if keep > 0 else files:
        try:
            old.unlink()
        except Exception:  # noqa: BLE001
            pass


def _write_rec(rec: dict) -> None:
    """Ghi 1 dòng JSONL, dừng khi file chạm cap (giữ lock của caller)."""
    global _bytes_written, _trace_full_warned
    if _fp is None:
        return
    if _bytes_written >= _MAX_TRACE_BYTES:
        if not _trace_full_warned:
            _trace_full_warned = True
            try:
                import app_log
                app_log.warn(
                    f"[EVT] trace đạt cap {_MAX_TRACE_BYTES // (1024 * 1024)}MB — "
                    f"ngừng ghi file (log thường vẫn chạy)",
                )
            except Exception:  # noqa: BLE001
                pass
        return
    line = json.dumps(rec, ensure_ascii=False) + "\n"
    _fp.write(line)
    _bytes_written += len(line)


def is_active() -> bool:
    return _enabled and not _paused


def set_paused(paused: bool) -> None:
    """Tạm dừng ghi file + mirror khi tắt nhật ký (giảm lag)."""
    global _paused
    with _lock:
        _paused = bool(paused)


def is_paused() -> bool:
    with _lock:
        return _paused


def session_path() -> str:
    return str(_path) if _path else ""


def ipc_mode_name(mode: int) -> str:
    return _IPC_MODE_NAMES.get(int(mode), f"mode{mode}")


def signon_label(signon: int) -> str:
    return _SIGNON_LABELS.get(int(signon), f"S{signon}")


def start(*, label: str = "nerv") -> Path:
    """Bắt đầu session trace mới."""
    global _enabled, _t0, _path, _fp, _seq, _marks
    global _bytes_written, _trace_full_warned
    with _lock:
        stop_unlocked()
        _t0 = time.perf_counter()
        _seq = 0
        _marks.clear()
        _last.clear()
        _throttle_at.clear()
        _bytes_written = 0
        _trace_full_warned = False
        _prune_old_traces()
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        _path = _logs_dir() / f"nerv_trace_{stamp}.jsonl"
        _fp = open(_path, "a", encoding="utf-8", buffering=1)
        _enabled = True
        _marks["session"] = _t0
        rec = {
            "t_ms": 0,
            "wall": datetime.now().strftime("%H:%M:%S.%f")[:-3],
            "seq": 0,
            "cat": "SESSION",
            "event": "start",
            "label": label,
            "path": str(_path),
        }
        _write_rec(rec)
    try:
        import app_log
        app_log.info(f"[EVT] session → {_path}")
    except Exception:  # noqa: BLE001
        pass
    return _path


def stop_unlocked() -> None:
    global _enabled, _fp, _path
    if _fp:
        try:
            _fp.close()
        except Exception:  # noqa: BLE001
            pass
    _fp = None
    _enabled = False


def stop() -> None:
    with _lock:
        if _enabled and _fp:
            try:
                rec = {
                    "t_ms": int((time.perf_counter() - _t0) * 1000),
                    "wall": datetime.now().strftime("%H:%M:%S.%f")[:-3],
                    "seq": _seq + 1,
                    "cat": "SESSION",
                    "event": "stop",
                }
                _write_rec(rec)
            except Exception:  # noqa: BLE001
                pass
        stop_unlocked()


def mark(name: str) -> float:
    """Đặt mốc thời gian; trả t_ms hiện tại."""
    if not _enabled or _paused:
        return 0.0
    now = time.perf_counter()
    with _lock:
        if not _enabled or _paused:
            return 0.0
        _marks[name] = now
        return (now - _t0) * 1000.0


def since(name: str) -> float | None:
    """Ms kể từ mark `name`, hoặc None."""
    if not _enabled or _paused:
        return None
    with _lock:
        t = _marks.get(name)
    if t is None:
        return None
    return (time.perf_counter() - t) * 1000.0


def _sanitize(fields: dict[str, Any]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for k, v in fields.items():
        if v is None:
            continue
        if isinstance(v, (bool, int, float, str)):
            if isinstance(v, int) and v > 0xFFFF and (
                k.endswith(("weapon", "pawn", "hud", "ptr", "addr", "vec", "ctrl"))
                or k in ("weapon", "pawn", "hud", "ptr", "addr", "vec", "ctrl", "aw", "cur", "prev")
            ):
                out[k] = f"0x{v:X}"
            else:
                out[k] = v
        elif isinstance(v, (list, tuple)) and len(v) <= 8 and all(
            isinstance(x, (bool, int, float, str)) for x in v
        ):
            out[k] = list(v)
        else:
            try:
                json.dumps(v)
                out[k] = v
            except TypeError:
                out[k] = str(v)
    return out


def emit(
    cat: str,
    event: str,
    *,
    since_mark: str | None = None,
    mirror: bool | None = None,
    **fields: Any,
) -> None:
    """Ghi 1 event. since_mark → thêm dt_ms từ mốc đó."""
    global _seq
    if not _enabled or _paused:
        return
    now = time.perf_counter()
    with _lock:
        if not _enabled or _paused or not _fp:
            return
        _seq += 1
        t_ms = int((now - _t0) * 1000)
        rec: dict[str, Any] = {
            "t_ms": t_ms,
            "wall": datetime.now().strftime("%H:%M:%S.%f")[:-3],
            "seq": _seq,
            "cat": cat,
            "event": event,
        }
        if since_mark and since_mark in _marks:
            rec["dt_ms"] = int((now - _marks[since_mark]) * 1000)
            rec["since"] = since_mark
        rec.update(_sanitize(fields))
        try:
            _write_rec(rec)
        except Exception:  # noqa: BLE001
            return
        do_mirror = _mirror_info if mirror is None else mirror
        mirror_ok = do_mirror and cat in _MIRROR_CATS
    if mirror_ok:
        try:
            import app_log
            dt = f" Δ{rec['dt_ms']}ms" if "dt_ms" in rec else ""
            extras = " ".join(
                f"{k}={rec[k]}" for k in rec
                if k not in ("t_ms", "wall", "seq", "cat", "event", "dt_ms", "since")
            )
            app_log.info(f"[EVT +{t_ms}ms] {cat}.{event}{dt} {extras}".rstrip())
        except Exception:  # noqa: BLE001
            pass


def emit_block(reason: str, **fields: Any) -> None:
    """Log lý do bị chặn — throttle 0.5s/reason (tránh JSONL storm)."""
    emit_throttled(f"block:{reason}", "BLOCK", reason, every_sec=0.5, mirror=False, **fields)


def emit_if_changed(
    key: str,
    value: Any,
    cat: str,
    event: str,
    *,
    mirror: bool | None = None,
    since_mark: str | None = None,
    **fields: Any,
) -> bool:
    """Chỉ emit khi `value` đổi so với lần trước (theo key). Trả True nếu đã ghi."""
    if not _enabled or _paused:
        return False
    with _lock:
        prev = _last.get(key, _MISSING)
        if prev is not _MISSING and prev == value:
            return False
        _last[key] = value
    fields = dict(fields)
    if prev is not _MISSING:
        fields.setdefault("prev", prev)
    fields.setdefault("cur", value)
    emit(cat, event, since_mark=since_mark, mirror=mirror, **fields)
    return True


_MISSING = object()


def emit_throttled(
    key: str,
    cat: str,
    event: str,
    *,
    every_sec: float = 1.0,
    mirror: bool = False,
    **fields: Any,
) -> bool:
    """Heartbeat — tối đa 1 lần / every_sec theo key."""
    if not _enabled or _paused:
        return False
    now = time.perf_counter()
    with _lock:
        last = _throttle_at.get(key, 0.0)
        if now - last < every_sec:
            return False
        _throttle_at[key] = now
    emit(cat, event, mirror=mirror, **fields)
    return True


def api(
    name: str,
    *,
    ok: bool | None = None,
    dur_ms: float | None = None,
    mirror: bool | None = None,
    **fields: Any,
) -> None:
    """Log 1 lời gọi API (DLL/IPC/Attr/memory helper)."""
    if dur_ms is not None:
        fields["dur_ms"] = int(dur_ms) if dur_ms >= 1 else round(dur_ms, 2)
    if ok is not None:
        fields["ok"] = ok
    # API quan trọng mirror; spam (wait_idle fail) tắt bằng mirror=False.
    if mirror is None:
        mirror = ok is False or (dur_ms is not None and dur_ms >= 50)
    emit("API", name, mirror=mirror, **fields)


@contextmanager
def api_span(name: str, *, mirror: bool | None = None, **fields: Any) -> Iterator[dict[str, Any]]:
    """Đo thời gian 1 API call: with api_span('inject') as s: ...; s['ok']=True."""
    state: dict[str, Any] = {"ok": None}
    t0 = time.perf_counter()
    try:
        yield state
    except Exception as exc:  # noqa: BLE001
        state["ok"] = False
        state["err"] = str(exc)
        raise
    finally:
        dur = (time.perf_counter() - t0) * 1000.0
        merged = dict(fields)
        merged.update({k: v for k, v in state.items() if k != "ok" and v is not None})
        api(name, ok=state.get("ok"), dur_ms=dur, mirror=mirror, **merged)


def note_game_state(
    *,
    signon: int | None = None,
    pawn: int = 0,
    ctrl: int = 0,
    team: int = 0,
    hp: int = 0,
    weps: int = 0,
    active: int = 0,
    in_match: bool = False,
    dll_ready: int | None = None,
    ipc_busy: bool | None = None,
    freeze: bool | None = None,
) -> None:
    """Ghi mọi thay đổi engine/pawn quan trọng (menu→FULL→spawn)."""
    if not _enabled or _paused:
        return
    if signon is not None:
        if emit_if_changed(
            "signon",
            int(signon),
            "ENGINE",
            "signon",
            label=signon_label(signon),
            since_mark="session",
            mirror=True,
        ):
            mark(f"signon_{int(signon)}")
            if int(signon) >= 2:
                mark("connected")
            if int(signon) >= 6:
                mark("signon_full")
    emit_if_changed("pawn_ptr", int(pawn or 0), "PAWN", "ptr", mirror=True)
    emit_if_changed("ctrl_ptr", int(ctrl or 0), "ENGINE", "controller", mirror=False)
    if team:
        emit_if_changed("team", int(team), "TEAM", "num", mirror=True)
    if hp or pawn:
        # hp=0 luôn mirror — bắt miss death-lock (185619).
        emit_if_changed(
            "hp", int(hp), "PAWN", "hp",
            mirror=(int(hp) <= 0),
        )
    emit_if_changed("weps_n", int(weps), "PAWN", "weps", mirror=False)
    emit_if_changed("active_ptr", int(active or 0), "HOLD", "active_ptr", mirror=False)
    emit_if_changed("in_match", bool(in_match), "PHASE", "in_match_flag", mirror=True)
    if dll_ready is not None:
        emit_if_changed("dll_ready", int(dll_ready), "IPC", "dll_ready", mirror=True)
    if ipc_busy is not None:
        emit_if_changed("ipc_busy", bool(ipc_busy), "IPC", "busy", mirror=False)
    if freeze is not None:
        emit_if_changed("ipc_freeze", bool(freeze), "IPC", "freeze", mirror=True)


def note_loop_timing(*, tick_ms: float = 0.0, sleep_ms: float = 0.0) -> None:
    """Cập nhật EMA vòng loop Python (gọi mỗi tick skin_changer)."""
    global _loop_last_t, _loop_ms_ema, _tick_ms_ema
    now = time.perf_counter()
    with _lock:
        if _loop_last_t > 0:
            dt_ms = (now - _loop_last_t) * 1000.0
            if _loop_ms_ema <= 0:
                _loop_ms_ema = dt_ms
            else:
                _loop_ms_ema = _loop_ms_ema * 0.85 + dt_ms * 0.15
        _loop_last_t = now
        if tick_ms > 0:
            if _tick_ms_ema <= 0:
                _tick_ms_ema = tick_ms
            else:
                _tick_ms_ema = _tick_ms_ema * 0.85 + tick_ms * 0.15
        # sleep_ms chỉ để trace khi cần
        _ = sleep_ms


def read_global_vars(mem: Any) -> dict[str, float]:
    """Đọc CS2 GlobalVars: curtime / frametime → FPS ước lượng."""
    out = {"curtime": -1.0, "frametime_ms": -1.0, "fps": -1.0, "realtime": -1.0}
    global _gv_off_cache
    try:
        if _gv_off_cache <= 0:
            import json as _json
            import os
            from app_paths import cache_dir
            cache_path = os.path.join(str(cache_dir()), "offsets.json")
            with open(cache_path, encoding="utf-8") as f:
                raw = _json.load(f)
            _gv_off_cache = int(raw.get("client.dll", {}).get("dwGlobalVars", 0))
        gv_off = _gv_off_cache
        if not gv_off or not getattr(mem, "client_base", 0):
            return out
        gv = mem.read_ptr(mem.client_base + gv_off)
        if not gv or gv < 0x10000:
            return out
        # CGlobalVarsBase (Source2): realtime@0, framecount@4, absoluteframetime@8,
        # curtime@0x10, frametime@0x14 (layout phổ biến; sai offset → fps=-1).
        realtime = mem.read_float(gv + 0x00)
        abs_ft = mem.read_float(gv + 0x08)
        curtime = mem.read_float(gv + 0x10)
        frametime = mem.read_float(gv + 0x14)
        ft = abs_ft if 0.0005 < abs_ft < 0.25 else frametime
        out["realtime"] = float(realtime) if realtime == realtime else -1.0
        out["curtime"] = float(curtime) if curtime == curtime else -1.0
        if 0.0005 < ft < 0.25:
            out["frametime_ms"] = round(ft * 1000.0, 2)
            out["fps"] = round(1.0 / ft, 1)
    except Exception:  # noqa: BLE001
        pass
    return out


def emit_perf(
    *,
    mem: Any = None,
    hp: int = 0,
    team: int = 0,
    weps: int = 0,
    active: int = 0,
    in_match: bool = False,
    ipc: str = "",
    nerv: str = "",
    pend_r: int = 0,
    knife_pend: int = 0,
    body_pend: bool = False,
    life: bool = False,
    every_sec: float = 1.0,
    mirror: bool = True,
) -> None:
    """Heartbeat PERF: FPS game + loop_ms Python + trạng thái skin."""
    if not _enabled or _paused:
        return
    gv = read_global_vars(mem) if mem is not None else {}
    with _lock:
        loop_ms = round(_loop_ms_ema, 1)
        tick_ms = round(_tick_ms_ema, 1)
    emit_throttled(
        "perf_hb",
        "PERF",
        "sample",
        every_sec=every_sec,
        mirror=mirror,
        fps=gv.get("fps", -1),
        frame_ms=gv.get("frametime_ms", -1),
        curtime=round(gv.get("curtime", -1) or -1, 2),
        loop_ms=loop_ms,
        tick_ms=tick_ms,
        hp=hp,
        team=team,
        weps=weps,
        active=active,
        in_match=in_match,
        life=life,
        pend_r=pend_r,
        knife_pend=knife_pend,
        body_pend=int(body_pend),
        ipc=ipc or None,
        nerv=nerv or None,
    )


def emit_lag(reason: str, *, delay_ms: int, **fields: Any) -> None:
    """Ghi độ trễ skin đáng chú ý (mirror khi ≥150ms)."""
    emit(
        "LAG",
        reason,
        delay_ms=int(delay_ms),
        mirror=delay_ms >= 150,
        **fields,
    )
