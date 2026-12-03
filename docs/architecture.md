# Phase 2: specialist workflow

Six specialist components run in a LangGraph state machine. The supervisor starts an investigation, collects synthetic metrics and logs sequentially, invokes a configurable diagnosis provider, maps the diagnosis to an allowlisted action and validates evidence against explicit rules. It finishes when valid or escalates after two attempts. Trace names are persisted in the incident report; Python logging emits node and attempt metadata.

The mock provider is rule-based; optional Bedrock uses Converse and strict JSON validation, not tool calling. Evidence validation uses a limited rule catalog; it is not a general-purpose incident reasoning system. Escalated incidents cannot be approved. The existing SQLite transaction prevents duplicate decisions. Reviewer identity is still unauthenticated; no infrastructure mutation occurs.

Phase 3 adds read-only stdio MCP transport, tool discovery, allowlisting, validated evidence and bounded transport retries. The latest attempt records tool names and diagnostic errors; failed diagnostics prevent approval. Next phase: advanced Bedrock integration. Later: authenticated approval, live read-only adapters, telemetry, sandbox actions and integration benchmarks.
