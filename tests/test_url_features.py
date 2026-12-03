import pytest

from src.features.url_features import (
    URL_FEATURE_COLUMNS,
    extract_url_features,
    extract_url_features_batch,
)


def test_feature_columns_count():
    assert len(URL_FEATURE_COLUMNS) == 22


def test_https_url():
    result = extract_url_features("https://www.example.com/login")

    assert result["is_https"] == 1
    assert result["dom_len"] == len("example.com")
    assert result["tld_len"] == 3
    assert result["subdom_cnt"] == 1


def test_ip_address():
    result = extract_url_features("http://192.168.1.10/login")

    assert result["is_ip"] == 1
    assert result["dom_len"] == len("192.168.1.10")
    assert result["tld_len"] == 0
    assert result["subdom_cnt"] == 0


def test_query_features():
    result = extract_url_features(
        "https://example.com/login?user=test&id=10"
    )

    assert result["qm_cnt"] == 1
    assert result["eq_cnt"] == 2
    assert result["amp_cnt"] == 1
    assert result["query_len"] == len("user=test&id=10")


def test_batch_extraction():
    urls = [
        "https://example.com",
        "http://192.168.1.10/login",
    ]

    result = extract_url_features_batch(urls)

    assert len(result) == 2
    assert list(result.columns) == URL_FEATURE_COLUMNS


def test_empty_url_rejected():
    with pytest.raises(ValueError):
        extract_url_features("")


def test_missing_hostname_rejected():
    with pytest.raises(ValueError):
        extract_url_features("/login")

@pytest.mark.parametrize(
    "url",
    [
        "ftp://example.com/file",
        "javascript:alert(1)",
        "https:///missing-host",
        "https://example.com:invalid/",
        "example.com/login",
    ],
)
def test_non_web_or_malformed_urls_rejected(url):
    with pytest.raises(ValueError):
        extract_url_features(url)

