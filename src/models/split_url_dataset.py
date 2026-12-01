from pathlib import Path
import pandas as pd
from sklearn.model_selection import StratifiedGroupKFold

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = PROJECT_ROOT / "data" / "processed" / "url_cleaned.csv"
TRAIN_FILE = PROJECT_ROOT / "data" / "processed" / "url_train.csv"
TEST_FILE = PROJECT_ROOT / "data" / "processed" / "url_test.csv"

df = pd.read_csv(INPUT_FILE)

X = df.drop(columns=["label"])
y = df["label"]
groups = df["hostname"]

splitter = StratifiedGroupKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

train_indices, test_indices = next(
    splitter.split(X, y, groups)
)

train_df = df.iloc[train_indices].copy()
test_df = df.iloc[test_indices].copy()

TRAIN_FILE.parent.mkdir(parents=True, exist_ok=True)

train_df.to_csv(TRAIN_FILE, index=False)
test_df.to_csv(TEST_FILE, index=False)

print("URL TRAIN / TEST SPLIT")
print("======================")

print("\nTraining records:", len(train_df))
print("Testing records:", len(test_df))

print("\nTraining label distribution:")
print(train_df["label"].value_counts().sort_index())

print("\nTesting label distribution:")
print(test_df["label"].value_counts().sort_index())

print("\nTraining class percentages:")
print((train_df["label"].value_counts(normalize=True) * 100).round(2))

print("\nTesting class percentages:")
print((test_df["label"].value_counts(normalize=True) * 100).round(2))

train_hosts = set(train_df["hostname"])
test_hosts = set(test_df["hostname"])

print("\nTraining unique hostnames:", len(train_hosts))
print("Testing unique hostnames:", len(test_hosts))
print("Hostname overlap:", len(train_hosts.intersection(test_hosts)))

print("\nSaved:")
print(TRAIN_FILE)
print(TEST_FILE)
