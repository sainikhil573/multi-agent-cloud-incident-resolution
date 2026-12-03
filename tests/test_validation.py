import pytest
from incidentops.graph import build_graph

class BadProvider:
    def __init__(self, value): self.value=value
    def diagnose(self, metrics, logs):
        if isinstance(self.value, Exception): raise self.value
        return self.value

@pytest.mark.parametrize("value", [{}, {"cause":"Memory exhaustion","evidence":["invented"],"confidence":"high"}, RuntimeError("timeout")])
def test_invalid_provider(value):
    s=build_graph(provider=BadProvider(value)).invoke({"scenario":"memory"})
    assert s["escalated"] and s["action"]=="escalate"
