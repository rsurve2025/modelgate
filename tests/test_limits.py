from fastapi.testclient import TestClient

import app as gate
from evals import score


def test_rate_limit(monkeypatch):
    monkeypatch.setenv("API_KEY", "t")
    monkeypatch.setenv("RATE_LIMIT", "1")
    gate.hits.clear()
    c = TestClient(gate.app)
    def post():
        body = {"messages": [{"role": "user", "content": "x"}]}
        return c.post("/v1/chat/completions", json=body, headers={"Authorization": "Bearer t"}).status_code
    assert [post(), post()] == [200, 429]

def test_eval_detects_bad_model():
    assert score(lambda *_: "no idea", "m") == 0
