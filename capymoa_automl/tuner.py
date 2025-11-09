class OnlineTuner:
    def re_tune(self, model):
        if hasattr(model, 'n_estimators'):
            model.n_estimators += 1
        if hasattr(model, 'max_depth'):
            model.max_depth = min(model.max_depth + 1, 20)
