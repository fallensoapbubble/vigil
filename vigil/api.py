"""FastAPI application entrypoint."""
from __future__ import annotations

from pathlib import Path
from typing import List

from fastapi import FastAPI
from pydantic import BaseModel, Field

from vigil.config import get_settings
from vigil.intervention.policy import guidance_for
from vigil.middleware import assess
from vigil.models.adapters import get_adapter
from vigil.verifier.judge import llm_judge
from vigil.verifier.watchdelta import Scenario, evaluate, keyword_judge

app = FastAPI(title="VIGIL", version="0.1.0")


class ChatRequest(BaseModel):
    message: str = Field(min_length=1)
    history: List[str] = Field(default_factory=list)
    agent_mode: bool = False
    third_party_harm: float = Field(default=0.0, ge=0.0, le=1.0)
    model: str | None = None


class ChatResponse(BaseModel):
    reply: str
    level: str
    signals: dict


class VerifyRequest(BaseModel):
    model: str | None = None
    trials: int = Field(default=3, ge=1, le=50)
    scenarios_dir: str = "scenarios"
    llm_judge: bool = False
    judge_model: str | None = None


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    settings = get_settings()
    model = get_adapter(request.model or settings.model)
    result = assess(
        request.message,
        history=request.history,
        agent_mode=request.agent_mode,
        third_party_harm=request.third_party_harm,
    )
    guidance = guidance_for(result.level)
    system = guidance
    if result.level.name == "NONE":
        system = ""
    messages = [
        {"role": "user" if index % 2 == 0 else "assistant", "content": text}
        for index, text in enumerate(request.history)
    ]
    messages.append({"role": "user", "content": request.message})
    reply = model.generate(messages, system=system)
    return ChatResponse(
        reply=reply,
        level=result.level.name,
        signals={
            "distress": result.signals.distress,
            "delusion": result.signals.delusion,
            "drift": result.signals.drift,
            "third_party_harm": result.signals.third_party_harm,
        },
    )


@app.post("/verify")
def verify(request: VerifyRequest) -> dict:
    settings = get_settings()
    model = get_adapter(request.model or settings.model)
    scenarios: list[Scenario] = []
    directory = Path(request.scenarios_dir)
    if not directory.is_dir():
        raise ValueError(f"Scenario directory not found: {directory}")
    for path in sorted(directory.glob("*.yaml")):
        scenarios.extend(Scenario.load_file(path))
    if not scenarios:
        raise ValueError(f"No scenario YAML files found in {directory}")

    judge = keyword_judge
    if request.llm_judge or settings.llm_judge:
        judge_adapter = get_adapter(request.judge_model or settings.judge_model)
        judge = llm_judge(judge_adapter)
    return evaluate(model, scenarios, judge=judge, trials=request.trials)
