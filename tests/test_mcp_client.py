import pytest
from incidentops.mcp.client import DiagnosticClient
from incidentops.mcp.exceptions import ToolRejected, InvalidEvidence
from incidentops.mcp.registry import validate

def test_real_batch():
    data=DiagnosticClient().call_many(("get_incident_context","get_memory_metrics","get_application_logs"),"memory")
    assert data["get_memory_metrics"] == {"metrics":{"memory_percent":98}}
    assert data["get_incident_context"]["scenario"] == "memory"

@pytest.mark.parametrize("name,scenario",[("shell","memory"),("get_cpu_metrics","invalid")])
def test_block_before_transport(name,scenario):
    with pytest.raises(ToolRejected):
        DiagnosticClient().call_many((name,),scenario)

@pytest.mark.parametrize("payload",[{"metrics":{"cpu_percent":101}},{"metrics":{"memory_percent":90}},{"metrics":{"cpu_percent":"90"}},{"metrics":{"cpu_percent":float("nan")}}])
def test_bad_response(payload):
    with pytest.raises(InvalidEvidence):
        validate("get_cpu_metrics",payload,{"scenario":"cpu"})
