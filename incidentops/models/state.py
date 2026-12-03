from typing import TypedDict

class State(TypedDict, total=False):
    scenario: str
    metrics: dict
    logs: list[str]
    cause: str
    evidence: list[str]
    confidence: str
    action: str
    risk: str
    rationale: str
    model_note: str
    attempts: int
    route: str
    valid: bool
    escalated: bool
    trace: list[str]
    diagnostic_errors: list[str]
    tool_trace: list[str]
    dependency_status: str
