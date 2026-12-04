import json
from functools import lru_cache
from pathlib import Path
import pandas as pd
import joblib
import numpy as np

ROOT = Path(__file__).resolve().parents[2]

MODEL_PATH = (
    ROOT / "models" / "water_prediction"
    / "water_requirement_model.joblib"
)

META_PATH = (
    ROOT / "dashboard" / "models" / "water_meta.json"
)


@lru_cache(maxsize=1)
def _load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Water model not found: {MODEL_PATH}")

    bundle = joblib.load(MODEL_PATH)

    required = {"model", "features"}
    missing = required - bundle.keys()

    if missing:
        raise ValueError(f"Model bundle is missing keys: {missing}")

    return bundle


@lru_cache(maxsize=1)
def _load_metadata():
    if not META_PATH.exists():
        raise FileNotFoundError(f"Water metadata not found: {META_PATH}")

    return json.loads(META_PATH.read_text(encoding="utf-8"))


def feature_names():
    """Return the exact feature order expected by the trained model."""
    return list(_load_model()["features"])


def predict(row):
    """Predict irrigation requirement in mm/day for one feature row."""
    bundle = _load_model()
    features = bundle["features"]

    values = np.asarray(row, dtype=float).reshape(1, -1)

    if values.shape[1] != len(features):
        raise ValueError(
            f"Expected {len(features)} features, got {values.shape[1]}"
        )

    X = pd.DataFrame(values, columns=features)
    prediction = float(bundle["model"].predict(X)[0])
    return max(prediction, 0.0)


def explain(row, crop):
    """Return prediction and grouped effects using training-set averages."""
    bundle = _load_model()
    meta = _load_metadata()

    features = bundle["features"]
    groups = meta["groups"]
    train_means = meta["train_means"]

    if crop not in train_means:
        raise ValueError(f"No training averages available for crop: {crop}")

    values = np.asarray(row, dtype=float).reshape(-1)

    if len(values) != len(features):
        raise ValueError(
            f"Expected {len(features)} features, got {len(values)}"
        )

    columns = {name: i for i, name in enumerate(features)}

    variants = [values.copy()]

    for label, names in groups.items():
        changed = values.copy()

        for name in names:
            if name not in columns:
                raise ValueError(f"Unknown explanation feature: {name}")

            changed[columns[name]] = train_means[crop][name]

        variants.append(changed)

    X = pd.DataFrame(variants, columns=features)

    predictions = np.maximum(
        bundle["model"].predict(X),
        0.0
    )

    baseline = float(predictions[0])

    effects = [
        (label, float(baseline - value))
        for label, value in zip(groups, predictions[1:])
    ]

    return baseline, effects


def evaluation_metrics():
    """Return evaluation metrics from the actual cached model bundle."""
    bundle = _load_model()

    return {
        "model": bundle.get("selected_model", "unknown"),
        "feature_count": len(bundle["features"]),
        "target": bundle.get("target"),
        "target_unit": bundle.get("target_unit"),
        "validation": dict(bundle.get("validation_metrics", {})),
        "test": dict(bundle.get("test_metrics", {})),
    }
