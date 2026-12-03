# MCP integration

Default graph diagnostics now use the MCP Python SDK v1 stdio transport. Each investigation opens two subprocess sessions: one for seven context/metric/dependency tools and one for application logs. Each initializes, discovers tools, calls an allowlisted batch, validates response shape and exits. No network or AWS credentials are required. Run from the repository root.

The eight tools use typed scenario inputs and synthetic read-only fixtures. Absent metrics are omitted, not zero-filled. Dependency status is unknown unless evidenced. The client validates values, exact metric keys and incident context. A failed batch discards partial results; no direct fixture fallback exists. Transport failures retry at most twice by default; tool rejection and invalid evidence are not retried within a batch. The supervisor may start a second investigation, then escalates. Tool names are recorded for the latest attempt; timing and failures are logged, not yet exported as metrics.

Run the server with python -m incidentops.mcp.server. It speaks JSON-RPC on stdin/stdout; do not type arbitrary commands into it. The legacy module incidentops.mcp_server additionally exposes its previous aggregate tools, which the graph does not allowlist.

Trade-off: subprocess startup per batch is simple and isolated but adds overhead. Session pooling, remote transport and authentication are deferred. This is not live cloud diagnosis or LLM-selected tool calling.
