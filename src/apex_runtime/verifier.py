"""Skin consistency verifier — detect paint/HUD drift early."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable


@dataclass(slots=True)
class VerifyResult:
    ok: bool
    paint_want: int = 0
    paint_got: int = 0
    hud_ok: bool = True
    reason: str = ""


def verify_paint(
    read_paint: Callable[[int], int],
    weapon: int,
    want: int,
) -> VerifyResult:
    if not weapon or want <= 0:
        return VerifyResult(ok=True, reason="skip")
    try:
        got = int(read_paint(weapon) or 0)
    except Exception as exc:  # noqa: BLE001
        return VerifyResult(ok=False, paint_want=want, reason=f"read_exc:{exc}")
    if got == want:
        return VerifyResult(ok=True, paint_want=want, paint_got=got, reason="match")
    return VerifyResult(
        ok=False, paint_want=want, paint_got=got, reason="mismatch",
    )


def verify_batch(
    items: list[tuple[int, int]],
    read_paint: Callable[[int], int],
) -> list[VerifyResult]:
    return [verify_paint(read_paint, w, want) for w, want in items]


def any_mismatch(results: list[VerifyResult]) -> bool:
    return any(not r.ok and r.reason == "mismatch" for r in results)
