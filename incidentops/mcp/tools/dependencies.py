from ...scenarios import load

def status(scenario):
    logs = load(scenario)["logs"]
    return {"status": "degraded" if any("Upstream dependency unavailable" in x for x in logs) else "unknown"}
