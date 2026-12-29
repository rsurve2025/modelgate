# Spikes: modelgate

## 1. What overhead does the gateway add?
- Status: Done
- Method: spikes/overhead.py, 500 requests each, mock backend, in process
- Result: miss p50 1.83 ms, p95 1.96 ms. hit p50 1.86 ms, p95 1.99 ms.
- Decision: Overhead is about 2 ms here. A mock cannot show cache benefit. Network and concurrency untested.

## 2. Is length routing good enough?
- Status: Blocked: needs two models
- Method: quality per route on 100 cases
- Result: none
- Decision: Keep as placeholder.

## 3. Capacity and fallback time?
- Status: Blocked: needs real backends
- Method: load test, then stop a backend
- Result: none
- Decision: No capacity claim.
