
import time
import pandas as pd
import joblib

from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

PROJECT_ROOT = Path(__file__).resolve().parents[2]

# File paths
train_path = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "email_train.csv"
)

test_path = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "email_test.csv"
)

model_output = (
    PROJECT_ROOT
    / "artifacts"
    / "models"
    / "email_final_model.joblib"
)

report_output = (
    PROJECT_ROOT
    / "reports"
    / "email_final_evaluation.csv"
)

# Selected validation threshold
THRESHOLD = 0.50

# Load datasets
train_df = pd.read_csv(train_path)
test_df = pd.read_csv(test_path)

X_train = train_df["text"]
y_train = train_df["label"]

X_test = test_df["text"]
y_test = test_df["label"]

# Build model pipeline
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
print("Training final email model...")

start_time = time.perf_counter()
model.fit(X_train, y_train)
training_time = time.perf_counter() - start_time

# Predict spam scores
spam_scores = model.predict_proba(X_test)[:, 1]

# Apply selected threshold
predictions = (
    spam_scores >= THRESHOLD
).astype(int)

# Calculate metrics
accuracy = accuracy_score(y_test, predictions)

precision = precision_score(
    y_test,
    predictions,
    zero_division=0
)

recall = recall_score(
    y_test,
    predictions,
    zero_division=0
)

f1 = f1_score(
    y_test,
    predictions,
    zero_division=0
)

tn, fp, fn, tp = confusion_matrix(
    y_test,
    predictions,
    labels=[0, 1]
).ravel()

# Print results
print("\nFINAL EMAIL MODEL EVALUATION")
print("============================")
print("Training records:", len(X_train))
print("Testing records:", len(X_test))
print("Selected threshold:", THRESHOLD)
print("Training time:", round(training_time, 4), "seconds")

print("\nCLASSIFICATION REPORT")
print(
    classification_report(
        y_test,
        predictions,
        target_names=["Ham", "Spam"],
        digits=4
    )
)

print("CONFUSION MATRIX")
print(confusion_matrix(
    y_test,
    predictions,
    labels=[0, 1]
))

print("\nSPAM DETECTION METRICS")
print("======================")
print("Accuracy:", round(accuracy, 4))
print("Spam precision:", round(precision, 4))
print("Spam recall:", round(recall, 4))
print("Spam F1-score:", round(f1, 4))
print("True positives:", tp)
print("False positives:", fp)
print("False negatives:", fn)
print("True negatives:", tn)

# Save final model
model_output.parent.mkdir(
    parents=True,
    exist_ok=True
)

joblib.dump(model, model_output)

# Save evaluation report
results = pd.DataFrame([{
    "Model": "Logistic Regression",
    "Threshold": THRESHOLD,
    "Training Records": len(X_train),
    "Testing Records": len(X_test),
    "Accuracy": accuracy,
    "Spam Precision": precision,
    "Spam Recall": recall,
    "Spam F1": f1,
    "True Positives": tp,
    "False Positives": fp,
    "False Negatives": fn,
    "True Negatives": tn,
    "Training Time (s)": training_time
}])

report_output.parent.mkdir(
    parents=True,
    exist_ok=True
)

results.to_csv(report_output, index=False)

print("\nFINAL MODEL SAVED:", model_output)
print("FINAL REPORT SAVED:", report_output)
