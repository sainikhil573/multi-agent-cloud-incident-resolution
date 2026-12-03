import logging
logger = logging.getLogger("incidentops.agents")

def traced(state, name, **updates):
    logger.info("agent=%s attempt=%s", name, state.get("attempts", 0))
    return {**updates, "trace": [*state.get("trace", []), name]}
