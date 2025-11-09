import capymoa as cp
import random

class DriftManager:
    def __init__(self):
        self.detectors = {
            "ADWIN": cp.drift.ADWINDriftDetector(),
            "DDM": cp.drift.DDMDriftDetector(),
            "PH": cp.drift.PageHinkleyDriftDetector(),
            "HDDMA": cp.drift.HDDMAverageDriftDetector(),
            "HDDMW": cp.drift.HDDMWeightedDriftDetector()
        }
        self.current = self.detectors["ADWIN"]

    def update(self, acc):
        self.current.update(acc)
        if self.current.change_detected:
            self.current = random.choice(list(self.detectors.values()))
            return True
        return False
