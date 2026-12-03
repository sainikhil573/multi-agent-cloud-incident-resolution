import pytest
pytest.importorskip('langgraph')
from incidentops.graph import build_graph

def test_graph():
    result=build_graph().invoke({'scenario':'memory'})
    assert result['action']=='simulate_restart_worker'
    assert 'OOMKilled' in result['logs'][0]
