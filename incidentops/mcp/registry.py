from pydantic import BaseModel, ConfigDict, Field, ValidationError
from typing import Annotated
from ..models.schemas import Scenario
from .exceptions import ToolRejected, InvalidEvidence

TOOLS = frozenset({
    "get_cpu_metrics", "get_memory_metrics", "get_disk_metrics",
    "get_application_logs", "get_service_health", "get_database_health",
    "get_incident_context", "get_dependency_status",
})
METRIC_KEYS = {
    "get_cpu_metrics": "cpu_percent", "get_memory_metrics": "memory_percent",
    "get_disk_metrics": "disk_percent", "get_service_health": "http_503_percent",
    "get_database_health": "connection_pool_percent",
}
class Arguments(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    scenario: Scenario

class Metrics(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    metrics: dict[str, Annotated[float, Field(ge=0, le=100, allow_inf_nan=False)]]

class Logs(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    logs: list[Annotated[str, Field(max_length=4096)]] = Field(max_length=100)

class Context(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    scenario: Scenario
    source: Annotated[str, Field(pattern="^synthetic$")]

class Dependency(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    status: Annotated[str, Field(pattern="^(degraded|unknown)$")]

def arguments(name, args):
    if name not in TOOLS:
        raise ToolRejected("Tool is not allowlisted")
    try:
        return Arguments.model_validate(args).model_dump()
    except ValidationError:
        raise ToolRejected("Invalid tool arguments") from None

def validate(name, payload, args):
    try:
        if name in METRIC_KEYS:
            data = Metrics.model_validate(payload).model_dump()
            if set(data["metrics"]) - {METRIC_KEYS[name]}:
                raise ValueError("Unexpected metric key")
            # Preserve integer formatting used in exact diagnostic evidence.
            data["metrics"] = {k: int(v) if v.is_integer() else v for k,v in data["metrics"].items()}
            return data
        if name == "get_application_logs":
            return Logs.model_validate(payload).model_dump()
        if name == "get_incident_context":
            data = Context.model_validate(payload).model_dump()
            if data["scenario"] != args["scenario"]:
                raise ValueError("Scenario mismatch")
            return data
        if name == "get_dependency_status":
            return Dependency.model_validate(payload).model_dump()
        raise ValueError("Unknown tool")
    except (ValidationError, ValueError, TypeError):
        raise InvalidEvidence("Invalid diagnostic response") from None
