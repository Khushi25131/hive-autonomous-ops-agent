import json

class MonitoringAgent:
    def __init__(self, threshold=20):
        self.threshold = threshold

    def load_logs(self, path):
        with open(path, "r") as f:
            return json.load(f)

    def detect_anomalies(self, logs):
        anomalies = []
        for log in logs:
            deviation = abs(log["value"] - log["expected"])
            if deviation > self.threshold:
                anomalies.append({
                    "event": log["event"],
                    "metric": log["metric"],
                    "value": log["value"],
                    "expected": log["expected"],
                    "deviation": deviation
                })
        return anomalies