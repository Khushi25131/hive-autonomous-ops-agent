import json
import os

class MemoryAgent:
    def __init__(self, memory_path):
        self.memory_path = memory_path
        if not os.path.exists(memory_path):
            with open(memory_path, "w") as f:
                json.dump([], f)

    def store(self, record):
        with open(self.memory_path, "r") as f:
            data = json.load(f)

        data.append(record)

        with open(self.memory_path, "w") as f:
            json.dump(data, f, indent=2)

    def retrieve_all(self):
        with open(self.memory_path, "r") as f:
            return json.load(f)