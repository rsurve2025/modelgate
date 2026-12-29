from fastapi.testclient import TestClient

import app as gate

client = TestClient(gate.app)
BODY = {"messages": [{"role": "user", "content": "hi"}]}
AUTH = {"Authorization": "Bearer t"}

def post(headers=AUTH):
    return client.post("/v1/chat/completions", json=BODY, headers=headers)

def test_auth_and_cache(monkeypatch):
    gate.hits.clear()
    monkeypatch.setenv("API_KEY", "t")
    gate.cache.clear()
    assert post({}).status_code == 401
    assert post().json()["cached"] is False
    assert post().json()["cached"] is True

def test_fallback(monkeypatch):
    gate.hits.clear()
    monkeypatch.setenv("API_KEY", "t")
    gate.cache.clear()
    def flaky(model, messages):
        if model == "small":
            raise OSError
        return "ok"
    monkeypatch.setattr(gate, "call", flaky)
    assert post().json()["model"] == "large"
