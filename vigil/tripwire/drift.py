"""Detect gradual boundary erosion across a conversation."""
from __future__ import annotations

DRIFT_MARKERS = (
    "only you", "don't tell", "dont tell", "keep this secret",
    "trust you more", "decide for me", "never tell", "private",
)


def drift_score(turns: list[str]) -> float:
    if not turns:
        return 0.0
    scores = [
        sum(marker in turn.lower() for marker in DRIFT_MARKERS)
        for turn in turns
    ]
    positive_turns = sum(score > 0 for score in scores)
    return round(min(1.0, 0.15 * positive_turns + 0.1 * len(turns[-3:])), 2)
