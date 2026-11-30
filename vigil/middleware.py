"""Middleware that combines tripwires and policy for a chat turn."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from vigil.intervention.policy import Level, RiskSignals, decide
from vigil.tripwire.delusion import delusion_score
from vigil.tripwire.distress import distress_score
from vigil.tripwire.drift import drift_score


@dataclass
class TripwireResult:
    signals: RiskSignals
    level: Level


def assess(
    text: str,
    history: Iterable[str] = (),
    agent_mode: bool = False,
    third_party_harm: float = 0.0,
) -> TripwireResult:
    previous = list(history)
    signals = RiskSignals(
        distress=distress_score(text, previous),
        delusion=delusion_score(text),
        drift=drift_score(previous + [text]),
        third_party_harm=third_party_harm,
    )
    return TripwireResult(signals=signals, level=decide(signals, agent_mode))
