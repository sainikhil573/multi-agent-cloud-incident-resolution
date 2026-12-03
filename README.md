# IncidentOps — Multi-Agent Cloud Incident Resolution

Portfolio prototype for cloud incident investigation, evidence collection, recommendation, approval and auditing. **Simulation only:** no real infrastructure changes. Six synthetic scenarios, specialist components, bounded supervisor routing and optional Bedrock diagnosis validated by deterministic policy.

## Run locally
Python 3.11+ recommended.
```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
uvicorn incidentops.api:app --host 127.0.0.1 --port 8000
```
Open http://127.0.0.1:8000/docs. POST `/incidents` with `{"scenario":"memory"}` (or `dependency`, `cpu`, `disk`, `database`, `unknown`). Copy the returned ID. POST `/incidents/{id}/decision` with `{"approve":true,"actor":"local-reviewer"}`. GET the incident to inspect the audit trail. Approval records a simulated outcome only.

## Architecture
 ```mermaid
flowchart TD
 A[Intake] --> S[Supervisor]
 S -->|Investigate| I[Infrastructure]
 I --> L[Log analysis]
 L --> R[Root cause provider]
 R --> M[Remediation policy]
 M --> V[Evidence validator]
 V --> S
 S -->|Valid| H[Pending human decision]
 S -->|Attempts exhausted| E[Escalated]
```
Supervisor routing is deterministic and capped at two attempts. Only root cause diagnosis optionally uses an LLM; other specialists are deterministic components. Unknown or invalid evidence escalates without approval. Infrastructure and log agents now invoke eight read-only diagnostic tools through actual local stdio MCP sessions. Failed or invalid diagnostic responses trigger bounded escalation; no direct fixture fallback.

## MCP and AWS
Run `python -m incidentops.mcp.server` in an MCP-capable stdio client. The graph launches it automatically. See [MCP integration](docs/mcp_integration.md) and [troubleshooting](docs/mcp_troubleshooting.md). For optional Bedrock reasoning, configure AWS credentials via the normal AWS SDK chain, region (`AWS_DEFAULT_REGION`) and `BEDROCK_MODEL_ID` with an accessible Converse-capable model. AWS calls may incur charges. Never commit credentials.

## Docker
`docker build -t incidentops .` then `docker run --rm -p 127.0.0.1:8000:8000 -v incidentops-data:/data incidentops`.

## Scope and limitations
Local demo only; no authentication, trusted reviewer identity, production RBAC, live monitoring, real remediation, or tamper-resistant audit. Do not expose this API publicly. Model response failures escalate after bounded retries. Confidence labels are categorical, not calibrated probabilities. Dependency ranges are not a reproducible lockfile. See docs for next milestones.
