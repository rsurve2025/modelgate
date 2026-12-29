"""Regression gate: exits non-zero if accuracy drops below the baseline. Needs BACKEND_URL."""
import os
import sys

from app import call

CASES = [("What is 2+2? Reply with the number.", "4"), ("Capital of France? One word.", "paris")]

def score(model_call, model: str) -> float:
    return sum(want in model_call(model, [{"role": "user", "content": q}]).lower() for q, want in CASES) / len(CASES)

if __name__ == "__main__":
    if not os.getenv("BACKEND_URL"):
        sys.exit("Set BACKEND_URL: a mock reply cannot be evaluated.")
    result = score(call, os.getenv("SMALL_MODEL", "small"))
    print(f"accuracy={result:.2f}")
    sys.exit(result < float(os.getenv("BASELINE", "1.0")))
