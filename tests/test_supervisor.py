from incidentops.graph import build_graph

def test_bounded():
    s=build_graph().invoke({"scenario":"unknown"})
    assert s["attempts"] == 2 and s["escalated"]
    assert s["trace"].count("validator") == 2

def test_success_route():
    s=build_graph().invoke({"scenario":"cpu"})
    assert s["attempts"] == 1 and s["valid"]
    assert s["trace"] == ["supervisor","infrastructure","log_analysis","root_cause","remediation","validator","supervisor"]
