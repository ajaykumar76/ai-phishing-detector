import pandas as pd
import joblib
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, confusion_matrix

PROJECT_ROOT = Path(__file__).resolve().parents[2]

train_path = PROJECT_ROOT / "data" / "processed" / "email_train.csv"
test_path = PROJECT_ROOT / "data" / "processed" / "email_test.csv"

model_output = PROJECT_ROOT / "artifacts" / "models" / "email_baseline.joblib"

train_df = pd.read_csv(train_path)
test_df = pd.read_csv(test_path)

X_train = train_df["text"]
y_train = train_df["label"]

X_test = test_df["text"]
y_test = test_df["label"]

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

model.fit(X_train, y_train)

predictions = model.predict(X_test)

# Save the complete fitted pipeline.
model_output.parent.mkdir(parents=True, exist_ok=True)
joblib.dump(model, model_output)

print("EMAIL BASELINE MODEL")
print("====================")
print("Training records:", len(X_train))
print("Testing records:", len(X_test))
print("TF-IDF vocabulary:", len(model.named_steps["tfidf"].vocabulary_))

print("\nCLASSIFICATION REPORT")
print(classification_report(
    y_test,
    predictions,
    target_names=["Ham", "Spam"],
    digits=4
))

print("CONFUSION MATRIX")
print(confusion_matrix(y_test, predictions))

print("\nMODEL SAVED:", model_output)