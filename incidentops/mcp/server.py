from mcp.server.fastmcp import FastMCP
from ..models.schemas import Scenario
from .tools import metrics, logs, health, dependencies

server = FastMCP("incident-diagnostics")

@server.tool()
def get_cpu_metrics(scenario: Scenario) -> dict:
    """Read synthetic CPU utilization."""
    return metrics.cpu(scenario)

@server.tool()
def get_memory_metrics(scenario: Scenario) -> dict:
    """Read synthetic memory utilization."""
    return metrics.memory(scenario)

@server.tool()
def get_disk_metrics(scenario: Scenario) -> dict:
    """Read synthetic disk utilization."""
    return metrics.disk(scenario)

@server.tool()
def get_application_logs(scenario: Scenario) -> dict:
    """Read synthetic application logs."""
    return logs.application_logs(scenario)

@server.tool()
def get_service_health(scenario: Scenario) -> dict:
    """Read synthetic HTTP failure percentage."""
    return health.service(scenario)

@server.tool()
def get_database_health(scenario: Scenario) -> dict:
    """Read synthetic connection pool utilization."""
    return health.database(scenario)

@server.tool()
def get_incident_context(scenario: Scenario) -> dict:
    """Return synthetic incident identity."""
    return health.context(scenario)

@server.tool()
def get_dependency_status(scenario: Scenario) -> dict:
    """Return synthetic dependency status, unknown if not evidenced."""
    return dependencies.status(scenario)

if __name__ == "__main__":
    server.run(transport="stdio")
