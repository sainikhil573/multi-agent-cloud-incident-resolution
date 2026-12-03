# Local debugging runbook
- API unavailable: check `curl http://127.0.0.1:8000/health` and Uvicorn output.
- Graph failure: run `python -m pytest tests/test_graph.py -v`; inspect traceback and node inputs.
- Duplicate approval: expected HTTP 409; inspect GET incident status and audit.
- Bedrock failure: verify AWS identity, region, model access and IAM permissions. Unset BEDROCK_MODEL_ID to return to deterministic mode. Do not log credentials.
- SQLite locking: inspect concurrent requests; retry only after confirming incident status.
