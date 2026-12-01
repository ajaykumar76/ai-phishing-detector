from pathlib import Path
import pandas as pd
from sklearn.model_selection import StratifiedGroupKFold

ROOT = Path(__file__).resolve().parents[2]

INPUT = ROOT / "data" / "processed" / "url_train.csv"
TRAIN_OUT = ROOT / "data" / "processed" / "url_model_train.csv"
VAL_OUT = ROOT / "data" / "processed" / "url_validation.csv"

df = pd.read_csv(INPUT)

splitter = StratifiedGroupKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

train_idx, val_idx = next(
    splitter.split(
        df.drop(columns=["label"]),
        df["label"],
        groups=df["hostname"]
    )
)

model_train = df.iloc[train_idx].copy()
validation = df.iloc[val_idx].copy()

model_train.to_csv(TRAIN_OUT, index=False)
validation.to_csv(VAL_OUT, index=False)

print("INTERNAL VALIDATION SPLIT")
print("=========================")

print("\nModel training records:", len(model_train))
print("Validation records:", len(validation))

print("\nModel training labels:")
print(model_train["label"].value_counts().sort_index())

print("\nValidation labels:")
print(validation["label"].value_counts().sort_index())

overlap = (
    set(model_train["hostname"])
    .intersection(set(validation["hostname"]))
)

print("\nHostname overlap:", len(overlap))
print("URL overlap:", len(set(model_train["url"]).intersection(validation["url"])))

print("\nSaved:")
print(TRAIN_OUT)
print(VAL_OUT)
