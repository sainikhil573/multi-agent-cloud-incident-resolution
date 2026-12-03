from ...scenarios import load

def metric(scenario, key):
    values = load(scenario)["metrics"]
    return {"metrics": {key: values[key]} if key in values else {}}

def cpu(scenario): return metric(scenario, "cpu_percent")
def memory(scenario): return metric(scenario, "memory_percent")
def disk(scenario): return metric(scenario, "disk_percent")
