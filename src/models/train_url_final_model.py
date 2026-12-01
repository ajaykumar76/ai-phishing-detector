from pathlib import Path
import json
import joblib
import pandas as pd

from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

ROOT = Path(__file__).resolve().parents[2]

TRAIN_FILE = ROOT / "data" / "processed" / "url_train.csv"
MODEL_FILE = ROOT / "artifacts" / "models" / "url_final_model.joblib"
CONFIG_FILE = ROOT / "config" / "url_model_config.json"

EXCLUDED = ["url", "dom", "tld", "hostname", "label"]
THRESHOLD = 0.80

df = pd.read_csv(TRAIN_FILE)

X = df.drop(columns=EXCLUDED)
y = df["label"]

model = Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", LogisticRegression(
        class_weight="balanced",
        max_iter=2000,
        random_state=42
    ))
])

model.fit(X, y)

MODEL_FILE.parent.mkdir(parents=True, exist_ok=True)
CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)

joblib.dump(model, MODEL_FILE)

config = {
    "model_type": "LogisticRegression",
    "scaling": "StandardScaler",
    "class_weight": "balanced",
    "threshold": THRESHOLD,
    "features": list(X.columns),
    "positive_label": 1,
    "negative_label": 0,
    "dataset": "URL-Phish Mendeley Version 2",
    "training_records": len(df),
    "purpose": "Experimental URL phishing detection"
}

with open(CONFIG_FILE, "w", encoding="utf-8") as f:
    json.dump(config, f, indent=4)

print("FINAL URL MODEL TRAINING")
print("========================")
print("Training records:", len(X))
print("Features:", len(X.columns))
print("Threshold:", THRESHOLD)
print("Model saved:", MODEL_FILE)
print("Configuration saved:", CONFIG_FILE)
