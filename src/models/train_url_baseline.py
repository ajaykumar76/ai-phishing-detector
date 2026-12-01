from pathlib import Path

import joblib
import pandas as pd

from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

PROJECT_ROOT = Path(__file__).resolve().parents[2]

TRAIN_FILE = PROJECT_ROOT / "data" / "processed" / "url_train.csv"
MODEL_FILE = PROJECT_ROOT / "artifacts" / "models" / "url_baseline.joblib"

EXCLUDED_COLUMNS = [
    "url",
    "dom",
    "tld",
    "hostname",
    "label",
]

df = pd.read_csv(TRAIN_FILE)

X = df.drop(columns=EXCLUDED_COLUMNS)
y = df["label"]

pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", LogisticRegression(
        class_weight="balanced",
        max_iter=2000,
        random_state=42
    ))
])

pipeline.fit(X, y)

train_predictions = pipeline.predict(X)

from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    accuracy_score
)

print("URL PHISHING BASELINE")
print("=====================")

print("\nTraining records:", len(X))
print("Features:", len(X.columns))

print("\nTraining accuracy:")
print(round(accuracy_score(y, train_predictions), 4))

print("\nTraining classification report:")
print(classification_report(
    y,
    train_predictions,
    target_names=["Benign", "Phishing"],
    digits=4
))

print("\nTraining confusion matrix:")
print(confusion_matrix(y, train_predictions))

MODEL_FILE.parent.mkdir(parents=True, exist_ok=True)
joblib.dump(pipeline, MODEL_FILE)

print("\nModel saved:")
print(MODEL_FILE)
