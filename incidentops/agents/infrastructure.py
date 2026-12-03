from .base import traced, logger
from ..mcp.exceptions import DiagnosticError

TOOLS = ("get_incident_context", "get_cpu_metrics", "get_memory_metrics",
         "get_disk_metrics", "get_service_health", "get_database_health", "get_dependency_status")

def run(s, client):
    try:
        data = client.call_many(TOOLS, s["scenario"])
        metrics = {}
        for item in data.values():
            metrics.update(item.get("metrics", {}))
        return traced(s, "infrastructure", metrics=metrics, diagnostic_errors=[],
                      tool_trace=list(data), dependency_status=data["get_dependency_status"]["status"])
    except DiagnosticError as exc:
        logger.warning("infrastructure MCP failure: %s", type(exc).__name__)
        return traced(s, "infrastructure", metrics={}, diagnostic_errors=[type(exc).__name__],
                      tool_trace=[], dependency_status="unknown")
