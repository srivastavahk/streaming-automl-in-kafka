import capymoa as cp

class ModelSelector:
    def __init__(self):
        self.learners = {
            "ARF": cp.classifier.meta.AdaptiveRandomForestClassifier(),
            "HAT": cp.classifier.trees.HoeffdingAdaptiveTreeClassifier(),
            "HT": cp.classifier.trees.HoeffdingTreeClassifier(),
            "NB": cp.classifier.bayes.NaiveBayes(),
            "OB": cp.classifier.meta.OnlineBaggingClassifier(),
            "FIMTDD": cp.regressor.trees.FIMTDDRegressor()
        }

    def select_initial_model(self):
        return self.learners["ARF"]

    def select_best_model(self, performance_window):
        avg_acc = {name: perf["accuracy"] for name, perf in performance_window.items()}
        return self.learners[max(avg_acc, key=avg_acc.get)]
