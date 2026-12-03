from .base import traced, logger
from ..mcp.exceptions import DiagnosticError

def run(s, client):
    try:
        data = client.call_many(("get_application_logs",), s["scenario"])
        return traced(s, "log_analysis", logs=data["get_application_logs"]["logs"],
                      tool_trace=[*s.get("tool_trace", []), *data])
    except DiagnosticError as exc:
        logger.warning("logs MCP failure: %s", type(exc).__name__)
        return traced(s, "log_analysis", logs=[],
                      diagnostic_errors=[*s.get("diagnostic_errors", []), type(exc).__name__])
