# ModelGate
An LLM gateway with API key, routing, fallback and cache. Replies are mocked unless BACKEND_URL is set.

## Run locally (Python 3.12)
    python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    API_KEY=devkey uvicorn app:app --reload    # http://localhost:8000/docs
Test: `ruff check . && python -m pytest -q`

Try: POST /v1/chat/completions with header Authorization: Bearer devkey.

## Not built yet
Streaming, rate limits, retries, Redis, metrics, dashboards, eval gate, load test. Real backends untested.
