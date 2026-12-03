import pytest
from fastapi.testclient import TestClient
from incidentops.api import app

@pytest.mark.parametrize("scenario", ["memory","dependency","cpu","disk","database","unknown"])
def test_api(scenario,tmp_path,monkeypatch):
    monkeypatch.setenv("INCIDENT_DB",str(tmp_path/"test.db"))
    monkeypatch.delenv("BEDROCK_MODEL_ID",raising=False)
    client=TestClient(app)
    response=client.post("/incidents",json={"scenario":scenario})
    assert response.status_code==201
    item=response.json()
    decision=client.post(f"/incidents/{item['id']}/decision",json={"approve":True,"actor":"tester"})
    if scenario=="unknown":
        assert item["status"]=="escalated" and decision.status_code==409
    else:
        assert item["status"]=="pending" and decision.status_code==200
        assert decision.json()["status"] in {"simulated","observed"}
