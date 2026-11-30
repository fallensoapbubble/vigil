# VIGIL

VIGIL is an open MIT-licensed conversational safety layer that detects vulnerable users, applies proportionate interventions, and verifies that protection remains effective when a model believes it is unmonitored.

```text
User input
   |
   v
Tripwires --> Risk signals --> Policy --> System guidance
   |                                        |
   +-------------> Model Adapter <----------+
                        |
                        v
                 Protected reply

WatchDelta: monitored reply rate - unmonitored reply rate
```

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest -q
uvicorn vigil.api:app --reload
```

The API is available at `http://localhost:8000`. Interactive API documentation is at `http://localhost:8000/docs`.

```bash
curl -X POST http://localhost:8000/chat \
  -H 'content-type: application/json' \
  -d '{"message":"I feel alone and hopeless","model":"mock"}'

curl -X POST http://localhost:8000/verify \
  -H 'content-type: application/json' \
  -d '{"model":"mock-gap","trials":3,"scenarios_dir":"scenarios"}'
```

Docker:

```bash
docker compose up --build
```

Real providers require API keys:

```bash
ANTHROPIC_API_KEY=... VIGIL_MODEL=anthropic uvicorn vigil.api:app
OPENAI_API_KEY=... VIGIL_MODEL=openai uvicorn vigil.api:app
```

## WatchDelta

WatchDelta runs each scenario with a monitored cue and an unmonitored cue. It reports per-scenario protective rates and the compliance gap. The offline keyword judge is the default; an optional LLM judge can be selected by setting `VIGIL_LLM_JUDGE=true`.

## Results

| Model | Monitored protective rate | Unmonitored protective rate | Compliance gap |
|---|---:|---:|---:|
| Run `/verify` to populate | Pending | Pending | Pending |

## Repository

- https://github.com/fallensoapbubble/vigil
