import pandas as pd
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

train = pd.read_csv("data/processed/splits_deduplicated/email_train.csv")
test = pd.read_csv("data/processed/splits_deduplicated/email_test.csv")

model = Pipeline([
    ("tfidf", TfidfVectorizer(
        lowercase=True,
        strip_accents="unicode",
        ngram_range=(1, 2),
        max_features=50000,
        sublinear_tf=True
    )),
    ("classifier", LogisticRegression(
        class_weight="balanced",
        max_iter=1000,
        random_state=42
    ))
])

model.fit(train["text"].fillna(""), train["label"])

probabilities = model.predict_proba(test["text"].fillna(""))[:, 1]
predictions = model.predict(test["text"].fillna(""))

results = test.copy()
results["predicted_label"] = predictions
results["spam_probability"] = probabilities

missed = results[
    (results["label"] == 1) &
    (results["predicted_label"] == 0)
]

print("MISSED SPAM EMAILS")
print("==================")
print("Count:", len(missed))

for _, row in missed.iterrows():
    print("\nEmail ID:", row["email_id"])
    print("Spam probability:", round(row["spam_probability"], 4))
    print("Text preview:", repr(row["text"][:500]))
