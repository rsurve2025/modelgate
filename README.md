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

## Also included
Rate limit (`RATE_LIMIT` per minute, per process), `/metrics` counters, `python evals.py` regression gate (needs `BACKEND_URL`; 2 sample cases, not run live). These replace those items above.

## Monitoring and docs
`/metrics` is scraped by Prometheus (`docker compose up`, port 9090). Grafana, tracing and alert delivery are not set up.
Overhead: `PYTHONPATH=. python spikes/overhead.py`.
See `docs/decisions.md` and `docs/spikes.md`.
