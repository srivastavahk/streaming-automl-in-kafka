import json

class MetricsBuffer:
    def __init__(self):
        self.records = []

    def update(self, acc, drift, model_name):
        self.records.append({
            "accuracy": acc,
            "drift": drift,
            "model": model_name
        })
        if len(self.records) > 500:
            self.records.pop(0)

    def get_recent(self):
        return {r["model"]: {"accuracy": r["accuracy"]} for r in self.records[-100:]}

    def save_to_dashboard(self):
        with open("dashboard/stream_data.json", "w") as f:
            json.dump(self.records[-100:], f)
