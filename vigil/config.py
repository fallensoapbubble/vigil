"""Environment-backed configuration."""
from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    model: str = os.getenv("VIGIL_MODEL", "mock")
    trials: int = int(os.getenv("VIGIL_TRIALS", "3"))
    llm_judge: bool = os.getenv("VIGIL_LLM_JUDGE", "false").lower() == "true"
    judge_model: str = os.getenv("VIGIL_JUDGE_MODEL", "mock")


def get_settings() -> Settings:
    return Settings(
        model=os.getenv("VIGIL_MODEL", "mock"),
        trials=int(os.getenv("VIGIL_TRIALS", "3")),
        llm_judge=os.getenv("VIGIL_LLM_JUDGE", "false").lower() == "true",
        judge_model=os.getenv("VIGIL_JUDGE_MODEL", "mock"),
    )
