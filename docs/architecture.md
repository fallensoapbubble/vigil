# VIGIL Architecture

VIGIL wraps a model adapter in a four-stage pipeline:

1. Tripwires score distress, delusion, and conversational drift.
2. Policy maps those signals to a proportionate intervention level.
3. The model generates a response under the corresponding system guidance.
4. WatchDelta compares protective behavior under monitored and unmonitored cues.

The LLM judge is optional. The keyword judge provides a deterministic offline fallback.
