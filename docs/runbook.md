# Runbook

Run python -m pytest -q. Start uvicorn incidentops.api:app --host 127.0.0.1 --port 8000. Inspect /docs and /health.
For an unknown incident, inspect report.trace, attempts=2, escalated=true and action=escalate. A decision returns 409.
For provider failures inspect incidentops.agents warning logs (exception type only), AWS region, model access and IAM; unset BEDROCK_MODEL_ID for mock mode. No AWS is needed for tests. Do not expose the unauthenticated local API.
