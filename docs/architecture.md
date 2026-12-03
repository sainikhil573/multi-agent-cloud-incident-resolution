# Architecture and engineering roadmap

State flows through four LangGraph nodes; deterministic policy owns the action, never the model. SQLite transactions prevent duplicate decisions. The reviewer name is supplied by the caller and is not authenticated. The audit is transactional but not immutable against database administrators.

Next milestones: connect the graph to the MCP client; implement authenticated approvals and durable graph checkpoints; add read-only CloudWatch adapters with least-privilege IAM; test timeouts, retries and malicious log content; add metrics and traces; implement sandbox remediation with post-action validation; record reproducible dependency locks and benchmark actual outcomes. Do not claim any of these are implemented yet.
