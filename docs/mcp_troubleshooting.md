# MCP troubleshooting

- Run python -m pytest tests/test_mcp_server.py tests/test_mcp_client.py -v to isolate session and tool failures.
- Run python -m pytest tests/test_mcp_integration.py tests/test_mcp_failures.py -v for graph integration and escalation.
- Run python -m pip show mcp to verify the installed v1 SDK. Run from repository root using the same interpreter as the API.
- Inspect incident report diagnostic_errors, tool_trace, attempts and escalated. Empty evidence after a transport failure is deliberate, not proof that resources are healthy.
- Set Python logging to INFO in the host process to inspect incidentops.mcp tool durations and incidentops.agents failures. Avoid logging raw application logs or credentials.
- Timeouts are per session batch (10 seconds by default), not an overall incident SLA; cleanup and retries add time. Transport retry limit is two by default and supervisor attempts are separately capped at two.
