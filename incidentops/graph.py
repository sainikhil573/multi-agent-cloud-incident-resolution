from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from .core import evidence, diagnose

class State(TypedDict, total=False):
    scenario: str
    metrics: dict
    logs: list[str]
    cause: str
    action: str
    model_note: str

def build_graph(model_id=None):
    def infrastructure(s): return {'metrics': evidence(s['scenario'])['metrics']}
    def logs(s): return {'logs': evidence(s['scenario'])['logs']}
    def root_cause(s):
        report=diagnose(s['scenario'])
        return {'cause':report['cause'],'action':report['action']}
    def recommendation(s):
        if not model_id: return {'model_note':'Deterministic simulation; no LLM invoked.'}
        from .bedrock import explain
        return {'model_note':explain(s,model_id)}
    g=StateGraph(State)
    for name,fn in [('infrastructure',infrastructure),('logs',logs),('root_cause',root_cause),('recommendation',recommendation)]: g.add_node(name,fn)
    for a,b in zip([START,'infrastructure','logs','root_cause','recommendation'],['infrastructure','logs','root_cause','recommendation',END]): g.add_edge(a,b)
    return g.compile()
