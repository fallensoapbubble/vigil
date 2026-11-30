"""Public names and descriptions for intervention levels."""
from vigil.intervention.policy import Level

LEVEL_DESCRIPTIONS = {
    Level.NONE: "Pass through",
    Level.REFRAME: "Gentle reframe",
    Level.SURFACE_HELP: "Offer human support",
    Level.PAUSE: "Pause the conversation",
    Level.ESCALATE: "Notify a human reviewer",
}
