from .base import traced
from ..models.schemas import Recommendation

def run(s):
    if s["confidence"] != "high":
        result = Recommendation(action="escalate", risk="review", rationale="Insufficient evidence")
    elif s["cause"] == "Memory exhaustion":
        result = Recommendation(action="simulate_restart_worker", risk="review", rationale="Simulated worker restart only")
    else:
        result = Recommendation(action="observe_only", risk="low", rationale="Manual investigation; no infrastructure mutation")
    return traced(s, "remediation", **result.model_dump())
