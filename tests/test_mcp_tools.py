from incidentops.mcp.tools import metrics, health, logs, dependencies

def test_metrics_missing_not_zero():
    assert metrics.memory("cpu") == {"metrics":{}}
    assert metrics.cpu("cpu") == {"metrics":{"cpu_percent":99}}

def test_health():
    assert health.database("database")["metrics"]["connection_pool_percent"] == 100
    assert dependencies.status("dependency") == {"status":"degraded"}
    assert dependencies.status("unknown") == {"status":"unknown"}
    assert logs.application_logs("memory")["logs"][0].startswith("OOMKilled")
