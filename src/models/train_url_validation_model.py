from pathlib import Path

import joblib
import pandas as pd

from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

ROOT = Path(__file__).resolve().parents[2]

TRAIN_FILE = ROOT / "data" / "processed" / "url_model_train.csv"
VAL_FILE = ROOT / "data" / "processed" / "url_validation.csv"

MODEL_FILE = ROOT / "artifacts" / "models" / "url_validation_model.joblib"
PROB_FILE = ROOT / "data" / "processed" / "url_validation_probabilities.csv"

EXCLUDED = ["url", "dom", "tld", "hostname", "label"]

train = pd.read_csv(TRAIN_FILE)
validation = pd.read_csv(VAL_FILE)

X_train = train.drop(columns=EXCLUDED)
y_train = train["label"]

X_val = validation.drop(columns=EXCLUDED)
y_val = validation["label"]

model = Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", LogisticRegression(
        class_weight="balanced",
        max_iter=2000,
        random_state=42
    ))
])

model.fit(X_train, y_train)

phishing_probabilities = model.predict_proba(X_val)[:, 1]

results = pd.DataFrame({
    "url": validation["url"],
    "hostname": validation["hostname"],
    "actual_label": y_val,
    "phishing_probability": phishing_probabilities
})

MODEL_FILE.parent.mkdir(parents=True, exist_ok=True)
PROB_FILE.parent.mkdir(parents=True, exist_ok=True)

joblib.dump(model, MODEL_FILE)
results.to_csv(PROB_FILE, index=False)

print("VALIDATION MODEL TRAINING")
print("=========================")
print("Training records:", len(X_train))
print("Validation records:", len(X_val))
print("Features:", len(X_train.columns))
print("Probability range:",
      round(phishing_probabilities.min(), 6),
      "to",
      round(phishing_probabilities.max(), 6))

print("\nModel saved:", MODEL_FILE)
print("Validation probabilities saved:", PROB_FILE)
