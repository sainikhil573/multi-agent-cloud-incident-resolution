from .base import traced
MAX_ATTEMPTS = 2

def run(s):
    if s.get("valid"):
        return traced(s, "supervisor", route="finish", escalated=False)
    if s.get("attempts", 0) >= MAX_ATTEMPTS:
        return traced(s, "supervisor", route="finish", escalated=True, action="escalate",
                      cause="Unknown", confidence="low", evidence=[], risk="review", rationale="Investigation exhausted")
    return traced(s, "supervisor", route="investigate", attempts=s.get("attempts", 0)+1)
