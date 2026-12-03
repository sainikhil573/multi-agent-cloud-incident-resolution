from typing import Literal
from pydantic import BaseModel, ConfigDict, Field

Scenario = Literal["memory", "dependency", "cpu", "disk", "database", "unknown"]
Action = Literal["simulate_restart_worker", "observe_only", "escalate"]
class Diagnosis(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    cause: str = Field(min_length=1, max_length=200)
    evidence: list[str]
    confidence: Literal["high", "low"]

class Recommendation(BaseModel):
    action: Action
    risk: Literal["low", "review"]
    rationale: str
