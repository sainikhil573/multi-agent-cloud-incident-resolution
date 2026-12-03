from .base import traced
from ..providers.mock import supported

def run(s):
    expected = supported(s["metrics"], s["logs"])
    action = "simulate_restart_worker" if expected["cause"] == "Memory exhaustion" else "observe_only"
    valid = (not s.get("diagnostic_errors") and expected["confidence"] == "high" and s["confidence"] == "high"
        and s["cause"] == expected["cause"] and set(s["evidence"]) == set(expected["evidence"])
        and s["action"] == action)
    return traced(s, "validator", valid=valid)
