import joblib
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]

MODEL_PATH = (
    PROJECT_ROOT
    / "artifacts"
    / "models"
    / "email_final_model.joblib"
)


def load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Email model not found: {MODEL_PATH}"
        )

    return joblib.load(MODEL_PATH)


def predict_email(text, model=None):
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Email text must be a non-empty string.")

    if model is None:
        model = load_model()

    if not hasattr(model, "predict_proba"):
        raise TypeError("Email model does not support probability predictions.")

    prediction = int(model.predict([text])[0])
    probabilities = model.predict_proba([text])[0]

    if not hasattr(model, "classes_"):
        raise TypeError("Email model does not expose class labels.")

    classes = list(model.classes_)
    if 1 not in classes or 0 not in classes:
        raise ValueError("Email model must contain both spam (1) and ham (0) classes.")

    if len(probabilities) != len(classes):
        raise ValueError("Email model returned an unexpected probability vector.")

    spam_index = classes.index(1)
    ham_index = classes.index(0)

    return {
        "prediction": "Spam" if prediction == 1 else "Ham",
        "spam_probability": float(probabilities[spam_index]),
        "ham_probability": float(probabilities[ham_index]),
        "model_type": "LogisticRegression",
        "purpose": "Experimental email spam detection"
    }
