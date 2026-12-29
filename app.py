"""Gateway: API key, routing, fallback and a per-key cache. Without BACKEND_URL it echoes (mock)."""
import json
import os
import time
import urllib.request

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field

from monitoring import instrument

app = FastAPI(title="ModelGate")
cache: dict[tuple[str, str], dict] = {}
hits: list[float] = []
stats = {"requests": 0, "cache_hits": 0}

class Chat(BaseModel):
    messages: list[dict[str, str]] = Field(min_length=1)

def call(model: str, messages: list) -> str:
    url = os.getenv("BACKEND_URL")
    if not url:
        return f"mock reply from {model}"
    req = urllib.request.Request(url.rstrip("/") + "/chat/completions",
                                 json.dumps({"model": model, "messages": messages}).encode(),
                                 {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)["choices"][0]["message"]["content"]

@app.post("/v1/chat/completions")
def chat(c: Chat, authorization: str = Header("")) -> dict:
    key = os.getenv("API_KEY")
    if not key or authorization != f"Bearer {key}":
        raise HTTPException(401, "invalid API key")
    now = time.monotonic()
    hits[:] = [t for t in hits if now - t < 60]
    if len(hits) >= int(os.getenv("RATE_LIMIT", "60")):
        raise HTTPException(429, "rate limit exceeded")
    hits.append(now)
    stats["requests"] += 1
    slot = (key, json.dumps(c.messages, sort_keys=True))
    if slot in cache:
        stats["cache_hits"] += 1
        return cache[slot] | {"cached": True}
    small, large = os.getenv("SMALL_MODEL", "small"), os.getenv("LARGE_MODEL", "large")
    order = [large, small] if sum(len(m.get("content", "")) for m in c.messages) > 500 else [small, large]
    for model in order:
        try:
            text = call(model, c.messages)
        except (OSError, KeyError, ValueError):
            continue
        choice = {"index": 0, "message": {"role": "assistant", "content": text}, "finish_reason": "stop"}
        cache[slot] = {"object": "chat.completion", "model": model, "choices": [choice], "cached": False}
        return cache[slot]
    raise HTTPException(502, "all backends failed")

@app.get("/stats")
def cache_stats() -> dict:
    return stats

instrument(app)
