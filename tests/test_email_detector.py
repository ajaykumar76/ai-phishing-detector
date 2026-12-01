import pytest

from src.detection.email_detector import predict_email


def test_prediction_returns_expected_fields():
    result = predict_email(
        "Congratulations! You have won a prize. Click here to claim your reward."
    )

    assert set(result.keys()) == {
        "prediction",
        "spam_probability",
        "ham_probability",
        "model_type",
        "purpose"
    }


def test_prediction_label_is_valid():
    result = predict_email("Hello, please find the meeting notes attached.")

    assert result["prediction"] in ["Ham", "Spam"]


def test_probabilities_are_between_zero_and_one():
    result = predict_email("Your account requires immediate verification.")

    assert 0.0 <= result["spam_probability"] <= 1.0
    assert 0.0 <= result["ham_probability"] <= 1.0


def test_probabilities_sum_to_one():
    result = predict_email("Your account requires immediate verification.")

    assert result["spam_probability"] + result["ham_probability"] == pytest.approx(1.0)


def test_empty_email_is_rejected():
    with pytest.raises(ValueError):
        predict_email("")


def test_whitespace_email_is_rejected():
    with pytest.raises(ValueError):
        predict_email("   ")


def test_non_string_email_is_rejected():
    with pytest.raises(ValueError):
        predict_email(None)