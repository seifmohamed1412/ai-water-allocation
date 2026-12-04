"""The water requirement model: Extra Trees stored as plain arrays (built by tools/build_data.py)."""
import json
from pathlib import Path

import numpy as np

MODEL_DIR = Path(__file__).resolve().parents[1] / "models"
META = json.loads((MODEL_DIR / "water_meta.json").read_text(encoding="utf-8"))


class Forest:
    """Same result as scikit-learn's predict(), clipped at zero, without needing scikit-learn."""

    def __init__(self, path):
        with np.load(path) as z:
            self.feature, self.threshold = z["feature"], z["threshold"]
            self.left, self.right = z["left"], z["right"]
            self.value, self.roots, self.depth = z["value"], z["roots"], int(z["depth"])

    def predict(self, rows):
        x = np.asarray(rows, dtype=np.float32)
        index = np.arange(len(x))[:, None]
        node = np.tile(self.roots, (len(x), 1))
        for _ in range(self.depth):  # leaves point to themselves
            go_left = x[index, self.feature[node]] <= self.threshold[node]
            node = np.where(go_left, self.left[node], self.right[node])
        return np.maximum(self.value[node].mean(axis=1), 0.0)


_forest = None


def forest():
    global _forest
    if _forest is None:
        _forest = Forest(MODEL_DIR / "water_model.npz")
    return _forest


def explain(row, crop):
    """Prediction and, per factor group, its change when the group is set to the crop's training average."""
    columns = {name: i for i, name in enumerate(META["features"])}
    variants = [row]
    for names in META["groups"].values():
        changed = np.array(row, dtype=float)
        for name in names:
            changed[columns[name]] = META["train_means"][crop][name]
        variants.append(changed)
    out = forest().predict(variants)
    return float(out[0]), [(label, float(out[0] - v)) for label, v in zip(META["groups"], out[1:])]
