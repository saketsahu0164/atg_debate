import json
import os
from datetime import datetime

class DebateLogger:
    def __init__(self, log_path="logs/"):
        os.makedirs(log_path, exist_ok=True)
        self.log_file = os.path.join(log_path, f"debate_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")

    def log_event(self, node_name, state_update):
        entry = {
            "timestamp": datetime.now().isoformat(),
            "node": node_name,
            "data": state_update
        }
        with open(self.log_file, "a") as f:
            f.write(json.dumps(entry) + "\n")

# Usage in run_debate.py:
# logger = DebateLogger()
# for event in app.stream(initial_state):
#     logger.log_event(list(event.keys())[0], list(event.values())[0])