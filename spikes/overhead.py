"""Gateway overhead with the mock backend, in process (no network)."""
import os
import statistics
import time

from fastapi.testclient import TestClient

import app as gate

os.environ.update(API_KEY="k", RATE_LIMIT="100000")
client = TestClient(gate.app)
for label, clear in (("miss", True), ("hit", False)):
    ms = []
    for _ in range(500):
        if clear:
            gate.cache.clear()
        start = time.perf_counter()
        client.post("/v1/chat/completions", headers={"Authorization": "Bearer k"},
                    json={"messages": [{"role": "user", "content": "hi"}]}).raise_for_status()
        ms.append((time.perf_counter() - start) * 1000)
    print(label, f"p50={statistics.median(ms):.2f}ms p95={statistics.quantiles(ms, n=20)[18]:.2f}ms")
