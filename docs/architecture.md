# Architecture
Request -> key check -> per-key cache -> length rule picks model -> fallback to the other.

## Operations
Prometheus scrapes `/metrics`; alerts fire on 5xx ratio and downtime. State is in memory and lost on restart.
