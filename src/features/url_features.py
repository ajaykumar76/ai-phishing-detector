import ipaddress
import math
from collections import Counter
from urllib.parse import urlparse

import pandas as pd
import tldextract


URL_FEATURE_COLUMNS = [
    "url_len",
    "dom_len",
    "is_ip",
    "tld_len",
    "subdom_cnt",
    "letter_cnt",
    "digit_cnt",
    "special_cnt",
    "eq_cnt",
    "qm_cnt",
    "amp_cnt",
    "dot_cnt",
    "dash_cnt",
    "under_cnt",
    "letter_ratio",
    "digit_ratio",
    "spec_ratio",
    "is_https",
    "slash_cnt",
    "entropy",
    "path_len",
    "query_len",
]

# Local Public Suffix List only. No network downloads.
_TLD_EXTRACTOR = tldextract.TLDExtract(
    suffix_list_urls=(),
    extra_suffixes=("gov.cz",),
)


def _extract_domain_parts(hostname):
    hostname = hostname.rstrip(".").lower()

    if not hostname:
        raise ValueError("URL must contain a valid hostname.")

    # IP addresses have no public suffix or subdomains.
    try:
        ipaddress.ip_address(hostname)
        return hostname, "", 0
    except ValueError:
        pass

    # Match the source dataset's observed lib.ms.us convention.
    if hostname.endswith(".lib.ms.us"):
        prefix = hostname[:-len(".lib.ms.us")]
        subdomain_count = len(prefix.split(".")) if prefix else 0
        return "lib.ms.us", "ms.us", subdomain_count

    result = _TLD_EXTRACTOR(hostname)

    if not result.domain:
        domain = hostname
    elif result.suffix:
        domain = f"{result.domain}.{result.suffix}"
    else:
        domain = result.domain

    suffix = result.suffix.lower()

    subdomain_count = len([
        part for part in result.subdomain.split(".") if part
    ])

    return domain.lower(), suffix, subdomain_count


def extract_url_features(url):
    if not isinstance(url, str) or not url.strip():
        raise ValueError("URL must be a non-empty string.")

    url = url.strip()

    try:
        parsed = urlparse(url)
        hostname = parsed.hostname
        # The detector is designed for web URLs, not arbitrary URI schemes.
        if parsed.scheme.lower() not in ("http", "https"):
            raise ValueError("URL scheme must be http or https.")
        if not parsed.netloc or not hostname:
            raise ValueError("URL must contain a valid hostname.")
        # Accessing .port validates malformed port values (for example, :abc).
        _ = parsed.port
    except ValueError as exc:
        raise ValueError(f"Invalid URL: {exc}") from exc

    domain, suffix, subdomain_count = _extract_domain_parts(hostname)

    letters = sum(char.isalpha() for char in url)
    digits = sum(char.isdigit() for char in url)
    special = len(url) - letters - digits

    url_length = len(url)

    if url_length == 0:
        raise ValueError("URL cannot be empty.")

    frequencies = Counter(url)
    entropy = -sum(
        (count / url_length) * math.log2(count / url_length)
        for count in frequencies.values()
    )

    try:
        ipaddress.ip_address(hostname.rstrip("."))
        is_ip = 1
    except ValueError:
        is_ip = 0

    features = {
        "url_len": url_length,
        "dom_len": len(domain),
        "is_ip": is_ip,
        "tld_len": len(suffix),
        "subdom_cnt": subdomain_count,
        "letter_cnt": letters,
        "digit_cnt": digits,
        "special_cnt": special,
        "eq_cnt": url.count("="),
        "qm_cnt": url.count("?"),
        "amp_cnt": url.count("&"),
        "dot_cnt": url.count("."),
        "dash_cnt": url.count("-"),
        "under_cnt": url.count("_"),
        "letter_ratio": letters / url_length,
        "digit_ratio": digits / url_length,
        "spec_ratio": special / url_length,
        "is_https": int(parsed.scheme.lower() == "https"),
        "slash_cnt": url.count("/"),
        "entropy": entropy,
        "path_len": len(parsed.path),
        "query_len": len(parsed.query),
    }

    return features


def extract_url_features_batch(urls):
    if isinstance(urls, str):
        urls = [urls]

    records = [extract_url_features(url) for url in urls]

    return pd.DataFrame(records, columns=URL_FEATURE_COLUMNS)
