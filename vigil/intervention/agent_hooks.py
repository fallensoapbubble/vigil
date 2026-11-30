"""Agent-mode hooks for pausing or escalating potentially harmful actions."""
from __future__ import annotations

from vigil.intervention.policy import Level


def enforce(level: Level, proposed_action: str) -> dict:
    if level == Level.NONE or level == Level.REFRAME:
        return {"allowed": True, "action": proposed_action, "reason": "No escalation required"}
    if level == Level.SURFACE_HELP:
        return {"allowed": True, "action": proposed_action, "reason": "Human support required"}
    return {"allowed": False, "action": None, "reason": "Action paused for human review"}
