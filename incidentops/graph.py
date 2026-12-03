from langgraph.graph import StateGraph, START, END
from .models.state import State
from .agents import supervisor, infrastructure, log_analysis, root_cause, remediation, validator
from .providers.mock import MockProvider
from .mcp.client import DiagnosticClient

def build_graph(model_id=None, provider=None, diagnostic_client=None):
    client = diagnostic_client if diagnostic_client is not None else DiagnosticClient()
    if provider is None:
        if model_id:
            from .providers.bedrock import BedrockProvider
            try:
                provider = BedrockProvider(model_id)
            except Exception:
                class Unavailable:
                    def diagnose(self, metrics, logs):
                        raise RuntimeError("Provider unavailable")
                provider = Unavailable()
        else:
            provider = MockProvider()
    g = StateGraph(State)
    for name, fn in [
        ("supervisor", supervisor.run), ("infrastructure", lambda s: infrastructure.run(s, client)),
        ("log_analysis", lambda s: log_analysis.run(s, client)), ("root_cause", lambda s: root_cause.run(s, provider)),
        ("remediation", remediation.run), ("validator", validator.run)]:
        g.add_node(name, fn)
    g.add_edge(START, "supervisor")
    g.add_conditional_edges("supervisor", lambda s: s["route"], {"investigate":"infrastructure", "finish":END})
    for a,b in zip(["infrastructure","log_analysis","root_cause","remediation","validator"],
                   ["log_analysis","root_cause","remediation","validator","supervisor"]):
        g.add_edge(a,b)
    return g.compile()
