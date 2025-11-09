import json
import pandas as pd
import time
from pathlib import Path

DASHBOARD_FILE = Path(__file__).parent / "stream_data.json"

class DashboardUpdater:
    """Handles synchronized metric updates between AutoML and Streamlit dashboard."""
    def __init__(self, buffer_size=200):
        self.buffer_size = buffer_size
        self.records = []

    def append(self, acc, drift, model):
        self.records.append({
            "timestamp": time.time(),
            "accuracy": acc,
            "drift": drift,
            "model": model
        })
        if len(self.records) > self.buffer_size:
            self.records.pop(0)
        self.save()

    def save(self):
        df = pd.DataFrame(self.records)
        df.to_json(DASHBOARD_FILE, orient="records", indent=2)

if __name__ == "__main__":
    # Demo run for testing dashboard updates
    updater = DashboardUpdater()
    for i in range(10):
        updater.append(acc=0.8 + i * 0.01, drift=(i % 3 == 0), model="ARF")
        time.sleep(1)
