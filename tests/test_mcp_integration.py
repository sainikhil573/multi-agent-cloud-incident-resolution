from incidentops.graph import build_graph
from incidentops.mcp.registry import TOOLS

def test_actual_protocol_workflow():
    result=build_graph().invoke({"scenario":"memory"})
    assert result["valid"] and result["action"]=="simulate_restart_worker"
    assert set(result["tool_trace"])==TOOLS
    assert not result["diagnostic_errors"]
