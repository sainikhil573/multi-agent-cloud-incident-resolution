# IncidentOps — Multi-Agent Cloud Incident Resolution

Portfolio prototype for cloud incident investigation, evidence collection, recommendation, approval and auditing. **Simulation only:** no real infrastructure changes. Synthetic scenarios and deterministic diagnosis; optional Bedrock explanation is advisory, not an action selector.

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
Open http://127.0.0.1:8000/docs. POST `/incidents` with `{"scenario":"memory"}` (or `dependency`). Copy the returned ID. POST `/incidents/{id}/decision` with `{"approve":true,"actor":"local-reviewer"}`. GET the incident to inspect the audit trail. Approval records a simulated outcome only.

## Architecture
```mermaid
flowchart TD
 A[FastAPI intake] --> B[LangGraph infrastructure node]
 B --> C[Log analysis node]
 C --> D[Deterministic diagnosis]
 D --> E[Optional Bedrock explanation]
 E --> F[SQLite pending incident]
 F --> G[Human decision endpoint]
 G --> H[Allowlist and simulated outcome]
 H --> I[Audit trail]
```
The graph is a sequential specialist workflow, not an autonomous supervisor. The MCP server exposes the same synthetic diagnostic functions independently; the graph currently calls them directly, not through an MCP client.

## MCP and AWS
Run `python -m incidentops.mcp_server` in an MCP-capable stdio client. Tools: `get_metrics`, `get_logs`. For optional Bedrock reasoning, configure AWS credentials via the normal AWS SDK chain, region (`AWS_DEFAULT_REGION`) and `BEDROCK_MODEL_ID` with an accessible Converse-capable model. AWS calls may incur charges. Never commit credentials.

## Docker
`docker build -t incidentops .` then `docker run --rm -p 127.0.0.1:8000:8000 -v incidentops-data:/data incidentops`.

## Scope and limitations
Local demo only; no authentication, trusted reviewer identity, production RBAC, live monitoring, real remediation, or tamper-resistant audit. Do not expose this API publicly. Model failures currently abort intake. Dependency ranges are not a reproducible lockfile. See docs for next milestones.
