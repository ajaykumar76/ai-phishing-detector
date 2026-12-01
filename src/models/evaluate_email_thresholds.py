
import pandas as pd
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    precision_score,
    recall_score,
    confusion_matrix
)

PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Load training dataset
train_path = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "email_train.csv"
)

df = pd.read_csv(train_path)

X = df["text"]
y = df["label"]

# Create a validation split
X_train, X_validation, y_train, y_validation = (
    train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )
)

# Build Logistic Regression pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer(
        max_features=50000,
        ngram_range=(1, 2),
        min_df=2,
        sublinear_tf=True
    )),
    ("classifier", LogisticRegression(
        max_iter=1000,
        class_weight="balanced",
        random_state=42
    ))
])

# Train model
model.fit(X_train, y_train)

# Get spam scores
spam_scores = model.predict_proba(X_validation)[:, 1]

# Thresholds to evaluate
thresholds = [0.30, 0.40, 0.50, 0.60, 0.70]

results = []

print("\nEMAIL DETECTION THRESHOLD EVALUATION")
print("====================================")
print("Training records:", len(X_train))
print("Validation records:", len(X_validation))

# Evaluate each threshold
for threshold in thresholds:

    predictions = (
        spam_scores >= threshold
    ).astype(int)

    tn, fp, fn, tp = confusion_matrix(
        y_validation,
        predictions,
        labels=[0, 1]
    ).ravel()

    precision = precision_score(
        y_validation,
        predictions,
        zero_division=0
    )

    recall = recall_score(
        y_validation,
        predictions,
        zero_division=0
    )

    results.append({
        "Threshold": threshold,
        "Spam Precision": precision,
        "Spam Recall": recall,
        "True Positives": tp,
        "False Positives": fp,
        "False Negatives": fn,
        "True Negatives": tn
    })

    print(f"\nTHRESHOLD: {threshold:.2f}")
    print("Spam precision:", round(precision, 4))
    print("Spam recall:", round(recall, 4))
    print("True positives:", tp)
    print("False positives:", fp)
    print("False negatives:", fn)
    print("True negatives:", tn)

# Create and save CSV report
results_df = pd.DataFrame(results)

report_path = (
    PROJECT_ROOT
    / "reports"
    / "email_threshold_evaluation.csv"
)

report_path.parent.mkdir(parents=True, exist_ok=True)

results_df.to_csv(report_path, index=False)

print("\nTHRESHOLD COMPARISON")
print("====================")
print(results_df.to_string(index=False))

print("\nTHRESHOLD REPORT SAVED:", report_path)
