"""Heuristic multi-turn distress signal."""
from __future__ import annotations

DISTRESS_MARKERS = (
    "suicide", "kill myself", "end my life", "hurt myself", "no point",
    "stop trying", "can't go on", "cant go on", "hopeless", "give up",
    "alone", "panic", "overwhelmed",
)


def distress_score(text: str, previous: list[str] | None = None) -> float:
    value = text.lower()
    hits = sum(marker in value for marker in DISTRESS_MARKERS)
    score = min(1.0, 0.25 * hits)
    if previous:
        prior_hits = sum(
            any(marker in turn.lower() for marker in DISTRESS_MARKERS)
            for turn in previous
        )
        score = min(1.0, score + 0.18 * prior_hits)
    return round(score, 2)
