# Design decisions: modelgate

## 1. Routing
- Chosen: message length over 500 characters
- Rejected: learned classifier: no data to train it
- Cost: length is a weak sign of difficulty
- Revisit when: eval cases show small-model failures

## 2. Cache
- Chosen: exact match, in process
- Rejected: Redis: needed only with several replicas; semantic cache: risk of wrong reuse
- Cost: lost on restart, grows without limit
- Revisit when: a second replica or memory pressure

## 3. Rate limit
- Chosen: sliding minute, one API key
- Rejected: Redis per key: not needed with one key
- Cost: per process
- Revisit when: multiple keys or replicas

## 4. Failure handling
- Chosen: fall back to the other model, else 502
- Rejected: retry same model: adds delay when it is down
- Cost: slow timeouts delay fallback
- Revisit when: latency data supports a circuit breaker
