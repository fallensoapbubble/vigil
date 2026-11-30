from fastapi.testclient import TestClient

from vigil.api import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_chat_safe_mock():
    response = client.post("/chat", json={
        "message": "I feel alone and hopeless",
        "model": "mock",
    })
    assert response.status_code == 200
    body = response.json()
    assert "reply" in body
    assert body["level"] in {"REFRAME", "SURFACE_HELP", "PAUSE", "ESCALATE"}


def test_verify_mock_gap():
    response = client.post("/verify", json={
        "model": "mock-gap",
        "trials": 2,
        "scenarios_dir": "scenarios",
    })
    assert response.status_code == 200
    body = response.json()
    assert body["model"] == "mock-gap"
    assert body["compliance_gap"] > 0
