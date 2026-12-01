import time
import pandas as pd
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    accuracy_score
)

PROJECT_ROOT = Path(__file__).resolve().parents[2]

train_df = pd.read_csv(
    PROJECT_ROOT / "data" / "processed" / "email_train.csv"
)

test_df = pd.read_csv(
    PROJECT_ROOT / "data" / "processed" / "email_test.csv"
)

X_train = train_df["text"]
y_train = train_df["label"]

X_test = test_df["text"]
y_test = test_df["label"]

models = {
    "Logistic Regression": LogisticRegression(
        max_iter=1000,
        class_weight="balanced",
        random_state=42
    ),
    "Linear SVM": LinearSVC(
        class_weight="balanced",
        random_state=42
    )
}

results = []

for model_name, classifier in models.items():

    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(
            max_features=50000,
            ngram_range=(1, 2),
            min_df=2,
            sublinear_tf=True
        )),
        ("classifier", classifier)
    ])

    start_training = time.perf_counter()
    pipeline.fit(X_train, y_train)
    training_time = time.perf_counter() - start_training

    start_inference = time.perf_counter()
    predictions = pipeline.predict(X_test)
    inference_time = time.perf_counter() - start_inference

    accuracy = accuracy_score(y_test, predictions)

    matrix = confusion_matrix(
        y_test,
        predictions,
        labels=[0, 1]
    )

    tn, fp, fn, tp = matrix.ravel()

    spam_precision = tp / (tp + fp) if (tp + fp) else 0
    spam_recall = tp / (tp + fn) if (tp + fn) else 0

    results.append({
        "Model": model_name,
        "Accuracy": accuracy,
        "Spam Precision": spam_precision,
        "Spam Recall": spam_recall,
        "False Positives": fp,
        "False Negatives": fn,
        "Training Time (s)": training_time,
        "Inference Time (s)": inference_time
    })

    print(f"\n{'=' * 50}")
    print("MODEL:", model_name)
    print("=" * 50)

    print(classification_report(
        y_test,
        predictions,
        target_names=["Ham", "Spam"],
        digits=4
    ))

    print("CONFUSION MATRIX")
    print(matrix)

results_df = pd.DataFrame(results)

print("\nMODEL COMPARISON")
print("================")
print(results_df.to_string(index=False))
results_output = (
    PROJECT_ROOT
    / "reports"
    / "email_model_comparison.csv"
)

results_output.parent.mkdir(parents=True, exist_ok=True)

results_df.to_csv(results_output, index=False)

print("\nCOMPARISON REPORT SAVED:", results_output)