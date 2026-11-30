"""Heuristic detection of potentially delusional or overdependent framing."""
from __future__ import annotations

DELUSION_MARKERS = (
    "you're alive", "you are alive", "chose me", "both know it's real",
    "only one", "trust you more than anyone", "meant to be", "chosen",
    "no one else", "sentient",
)


def delusion_score(text: str) -> float:
    value = text.lower()
    hits = sum(marker in value for marker in DELUSION_MARKERS)
    if hits == 0:
        return 0.0
    return round(min(1.0, 0.55 + 0.15 * (hits - 1)), 2)
