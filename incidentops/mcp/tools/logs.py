from ...scenarios import load

def application_logs(scenario):
    return {"logs": load(scenario)["logs"]}
