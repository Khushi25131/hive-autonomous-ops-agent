import json
import os
import random

class RecoveryAgent:
    def __init__(self, memory_path="data/memory.json"):
        self.memory_path = memory_path

    def load_memory(self):
        if not os.path.exists(self.memory_path):
            return []
        with open(self.memory_path, "r") as f:
            return json.load(f)

    def attempt_recovery(self, diagnosis):
        memory = self.load_memory()

        # If last attempt for same event failed with same cause → lower chance
        failure_penalty = 0
        for record in reversed(memory):
            if record["event"] == diagnosis["event"]:
                if not record["success"]:
                    failure_penalty += 0.2
                break

        success_probability = max(0.2, 0.7 - failure_penalty)

        success = random.random() < success_probability

        action_taken = f"Applied fix for {diagnosis['top_cause']}"

        return {
            "event": diagnosis["event"],
            "action": action_taken,
            "success": success,
            "confidence": diagnosis["confidence"]
        }