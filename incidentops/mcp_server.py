"""Legacy module entrypoint for the Phase 3 diagnostic server."""
from .mcp.server import server
from .core import evidence
from .models.schemas import Scenario

@server.tool()
def get_metrics(scenario: Scenario) -> dict:
    return evidence(scenario)["metrics"]

@server.tool()
def get_logs(scenario: Scenario) -> list[str]:
    return evidence(scenario)["logs"]

if __name__ == "__main__":
    server.run(transport="stdio")
