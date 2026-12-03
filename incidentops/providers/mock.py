RULES = [
    ("memory_percent", 95, "OOMKilled", "Memory exhaustion"),
    ("http_503_percent", 20, "Upstream dependency unavailable", "Upstream dependency failure"),
    ("cpu_percent", 95, "CPU throttling", "CPU saturation"),
    ("disk_percent", 95, "No space left", "Disk space exhaustion"),
    ("connection_pool_percent", 95, "Database connection timeout", "Database connection failure"),
]

def supported(metrics, logs):
    for key, threshold, phrase, cause in RULES:
        if metrics.get(key, 0) >= threshold:
            for line in logs:
                if phrase in line:
                    return {"cause": cause, "evidence": [f"{key}={metrics[key]}", line], "confidence": "high"}
    return {"cause": "Unknown", "evidence": [], "confidence": "low"}

class MockProvider:
    def diagnose(self, metrics, logs):
        return supported(metrics, logs)
