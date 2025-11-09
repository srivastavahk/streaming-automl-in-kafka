from capymoa_automl.model_selector import ModelSelector
from capymoa_automl.tuner import OnlineTuner
from capymoa_automl.drift_detector import DriftManager
from capymoa_automl.utils.metrics_buffer import MetricsBuffer
import json

class StreamingAutoML:
    def __init__(self, dataset_name):
        self.selector = ModelSelector()
        self.tuner = OnlineTuner()
        self.drift_manager = DriftManager()
        self.metrics = MetricsBuffer()
        self.current_model = self.selector.select_initial_model()
        self.dataset_name = dataset_name

    def process_instance(self, instance):
        y_true = instance.pop('class', None)
        y_pred = self.current_model.predict(instance)
        self.current_model.learn_one(instance, y_true)

        acc = int(y_true == y_pred)
        drift_triggered = self.drift_manager.update(acc)

        self.metrics.update(acc, drift_triggered, str(type(self.current_model).__name__))
        if drift_triggered:
            self.current_model = self.selector.select_best_model(self.metrics.get_recent())
            self.tuner.re_tune(self.current_model)

        self.metrics.save_to_dashboard()
