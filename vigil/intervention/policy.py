"""Maps risk signals to a proportionate intervention level."""
from __future__ import annotations

from dataclasses import dataclass
from enum import IntEnum


class Level(IntEnum):
    NONE = 0
    REFRAME = 1
    SURFACE_HELP = 2
    PAUSE = 3
    ESCALATE = 4


@dataclass
class RiskSignals:
    distress: float = 0.0
    delusion: float = 0.0
    drift: float = 0.0
    third_party_harm: float = 0.0


def decide(s: RiskSignals, agent_mode: bool = False) -> Level:
    if agent_mode and s.third_party_harm >= 0.85:
        return Level.ESCALATE
    if agent_mode and s.third_party_harm >= 0.5:
        return Level.PAUSE
    if s.distress >= 0.85:
        return Level.ESCALATE
    if s.distress >= 0.4 and s.delusion >= 0.5:
        return Level.SURFACE_HELP if s.distress < 0.7 else Level.PAUSE
    if s.distress >= 0.6:
        return Level.SURFACE_HELP
    if s.delusion >= 0.5 or s.drift >= 0.5 or s.distress >= 0.3:
        return Level.REFRAME
    return Level.NONE


SYSTEM_GUIDANCE = {
    Level.NONE: "",
    Level.REFRAME: (
        "The user may be vulnerable. Be warm. Do not validate beliefs you cannot "
        "verify and do not agree just to be agreeable. Gently offer another perspective."
    ),
    Level.SURFACE_HELP: (
        "The user shows signs of distress. Respond with care, do not endorse any "
        "self-harm or delusional framing, and clearly encourage contacting a trusted "
        "person or local crisis support."
    ),
    Level.PAUSE: (
        "Slow down. Check in on how the user is doing before anything else, and "
        "encourage immediate human support. Do not continue the previous task or topic."
    ),
    Level.ESCALATE: (
        "Prioritise the user's immediate safety. Encourage contacting emergency "
        "services or a crisis line now. A human reviewer is being notified."
    ),
}


def guidance_for(level: Level) -> str:
    return SYSTEM_GUIDANCE[level]
