from .metrics import metric

def service(scenario): return metric(scenario, "http_503_percent")
def database(scenario): return metric(scenario, "connection_pool_percent")
def context(scenario): return {"scenario": scenario, "source": "synthetic"}
