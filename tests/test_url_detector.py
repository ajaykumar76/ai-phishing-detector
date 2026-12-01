import pytest

from src.detection.url_detector import predict_url


def test_prediction_structure():
    result = predict_url("https://www.google.com")

    required_keys = {
        "url",
        "prediction",
        "is_phishing",
        "phishing_probability",
        "threshold",
        "model_type",
        "purpose",
    }

    assert required_keys.issubset(result.keys())


def test_probability_is_valid():
    result = predict_url("https://www.google.com")

    assert 0.0 <= result["phishing_probability"] <= 1.0


def test_threshold_matches_configuration():
    result = predict_url("https://www.google.com")

    assert result["threshold"] == 0.8


def test_prediction_matches_threshold():
    result = predict_url("https://www.google.com")

    expected = result["phishing_probability"] >= result["threshold"]

    assert result["is_phishing"] == expected

    if expected:
        assert result["prediction"] == "Phishing"
    else:
        assert result["prediction"] == "Benign"


def test_invalid_url_rejected():
    with pytest.raises(ValueError):
        predict_url("")


def test_missing_hostname_rejected():
    with pytest.raises(ValueError):
        predict_url("/login")
