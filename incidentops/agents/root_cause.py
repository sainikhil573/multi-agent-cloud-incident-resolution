from .base import traced, logger
from ..models.schemas import Diagnosis

def run(s, provider):
    try:
        result = Diagnosis.model_validate(provider.diagnose(s["metrics"], s["logs"]))
        return traced(s, "root_cause", **result.model_dump(), model_note="Provider response validated against schema")
    except Exception as exc:
        logger.warning("diagnosis failed: %s", type(exc).__name__)
        return traced(s, "root_cause", cause="Unknown", evidence=[], confidence="low", model_note="Provider failed; escalation required")
