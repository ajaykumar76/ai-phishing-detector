import json
from pathlib import Path

import joblib
import pandas as pd

from src.features.url_features import (
    extract_url_features,
    URL_FEATURE_COLUMNS,
)


PROJECT_ROOT = Path(__file__).resolve().parents[2]

MODEL_PATH = PROJECT_ROOT / "artifacts" / "models" / "url_final_model.joblib"
CONFIG_PATH = PROJECT_ROOT / "config" / "url_model_config.json"

_MODEL = None
_CONFIG = None


def load_url_detector():
    global _MODEL, _CONFIG

    if _MODEL is None or _CONFIG is None:
        if not MODEL_PATH.exists():
            raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

        if not CONFIG_PATH.exists():
            raise FileNotFoundError(f"Configuration not found: {CONFIG_PATH}")

        _MODEL = joblib.load(MODEL_PATH)

        with open(CONFIG_PATH, "r", encoding="utf-8-sig") as file:
            _CONFIG = json.load(file)

        if _CONFIG["features"] != URL_FEATURE_COLUMNS:
            raise ValueError(
                "Feature order in model configuration does not match "
                "the URL feature extractor."
            )

        if 1 not in _MODEL.classes_:
            raise ValueError("The loaded model does not contain phishing class 1.")

        if not hasattr(_MODEL, "predict_proba"):
            raise TypeError("The loaded model does not support probability predictions.")

    return _MODEL, _CONFIG


def predict_url(url):
    model, config = load_url_detector()

    features = extract_url_features(url)

    input_data = pd.DataFrame(
        [[features[column] for column in config["features"]]],
        columns=config["features"],
    )

    probabilities = model.predict_proba(input_data)[0]

    phishing_class_index = list(model.classes_).index(
        config["positive_label"]
    )

    phishing_probability = float(probabilities[phishing_class_index])
    threshold = float(config["threshold"])

    is_phishing = phishing_probability >= threshold

    return {
        "url": url,
        "prediction": "Phishing" if is_phishing else "Benign",
        "is_phishing": is_phishing,
        "phishing_probability": phishing_probability,
        "threshold": threshold,
        "model_type": config["model_type"],
        "purpose": config["purpose"],
    }
