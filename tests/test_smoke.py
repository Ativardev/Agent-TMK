"""Smoke + integration tests for agent-tmk."""
import os
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)
RUN_LIVE = os.getenv("RUN_LIVE_CHAT", "1") == "1"


def test_root_ok():
    r = client.get("/")
    assert r.status_code == 200
    assert r.json()["status"] == "success"


def test_chat_get_ok():
    r = client.get("/chat")
    assert r.status_code == 200
    assert r.json()["status"] == "success"


def test_chat_post_validation_empty():
    r = client.post("/chat", json={"content": "", "user": "test@example.com"})
    assert r.status_code == 400


def test_chat_post_validation_missing_user():
    r = client.post("/chat", json={"content": "hola"})
    assert r.status_code == 400


def test_openapi_has_chat():
    r = client.get("/openapi.json")
    assert r.status_code == 200
    assert "/chat" in r.json()["paths"]


def _extract_assistant_text(body: dict) -> str:
    data = body.get("data")
    if isinstance(data, dict):
        msg = data.get("message")
        if isinstance(msg, dict):
            return str(msg.get("message") or msg)
        return str(msg)
    return str(data)


@pytest.mark.skipif(not RUN_LIVE, reason="Set RUN_LIVE_CHAT=1 to call OpenAI")
def test_chat_post_live_openai_works():
    r = client.post(
        "/chat",
        json={"content": "Responde solo con la palabra OK", "user": "smoke-test@local"},
    )
    assert r.status_code == 200, r.text
    body = r.json()
    assert body["status"] == "success"
    text = _extract_assistant_text(body)
    assert text and len(text) > 0
    lowered = text.lower()
    assert "error code: 401" not in lowered, f"OpenAI key/org inválida: {text[:300]}"
    assert "invalid_organization" not in lowered, f"OpenAI org inválida: {text[:300]}"
    assert "error while processing" not in lowered, f"Chat devolvió error: {text[:300]}"
