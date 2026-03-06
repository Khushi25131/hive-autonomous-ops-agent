from agents.monitor import MonitoringAgent
from agents.diagnose import DiagnosisAgent
from agents.recover import RecoveryAgent
from agents.memory import MemoryAgent
from agents.escalate import EscalationAgent

def run_workflow():
    monitor = MonitoringAgent()
    diagnose = DiagnosisAgent()
    recover = RecoveryAgent()
    memory = MemoryAgent("data/memory.json")
    escalate = EscalationAgent()

    logs = monitor.load_logs("data/logs.json")
    anomalies = monitor.detect_anomalies(logs)

    for anomaly in anomalies:
        for attempt in range(3):  # Max 3 retries
            diagnosis = diagnose.diagnose(anomaly)
            recovery = recover.attempt_recovery(diagnosis)

            memory.store(recovery)

            print(f"Attempt {attempt + 1}")
            print("Diagnosis:", diagnosis)
            print("Recovery:", recovery)

            if recovery["success"]:
                print("Recovery successful.")
                break
            else:
                print("Recovery failed. Retrying...")

        escalation = escalate.escalate(recovery)
        print("Escalation:", escalation)
        print("-" * 40)