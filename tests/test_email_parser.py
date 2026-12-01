from pathlib import Path
from email import policy
from email.parser import BytesParser

from src.data.email_parser import decode_part, extract_email


def parse_message(raw):
    return BytesParser(policy=policy.default).parsebytes(raw)


def test_parent_charset_fallback():
    raw = (
        b'MIME-Version: 1.0\r\n'
        b'Content-Type: multipart/mixed; boundary="test"; charset="gb2312"\r\n'
        b'\r\n'
        b'--test\r\n'
        b'Content-Type: text/plain\r\n'
        b'Content-Transfer-Encoding: 7bit\r\n'
        b'\r\n'
        b'\xb5\xda\xca\xae\xd2\xbb\r\n'
        b'--test--\r\n'
    )

    message = parse_message(raw)
    child = next(
        part for part in message.walk()
        if part.get_content_type() == "text/plain"
    )

    result = decode_part(
        child,
        parent_charset=message.get_content_charset()
    )

    assert result == "第十一"


def test_child_charset_takes_precedence():
    raw = (
        b'MIME-Version: 1.0\r\n'
        b'Content-Type: multipart/mixed; boundary="test"; charset="gb2312"\r\n'
        b'\r\n'
        b'--test\r\n'
        b'Content-Type: text/plain; charset="iso-8859-1"\r\n'
        b'Content-Transfer-Encoding: 8bit\r\n'
        b'\r\n'
        b'caf\xe9\r\n'
        b'--test--\r\n'
    )

    message = parse_message(raw)
    child = next(
        part for part in message.walk()
        if part.get_content_type() == "text/plain"
    )

    result = decode_part(
        child,
        parent_charset=message.get_content_charset()
    )

    assert result == "café"


def test_recover_genuine_embedded_mime():
    path = (
        Path("data/processed/spamassassin/spam")
        / "00481.5c95b526e965fa325044123c4ce29c1f"
    )

    assert path.exists(), "SpamAssassin test email is missing"

    subject, body, body_type = extract_email(path)

    assert body_type == "plain"

    # Confirm that the actual embedded message text is recovered.
    assert "\u7b2c\u5341\u4e00\u5c4a\u4e2d\u56fd\u56fd\u9645\u7535\u5b50\u8bbe\u5907" in body

    # Embedded MIME headers and attachment data must not leak into the body.
    assert len(body) < 10_000
    assert "Content-Transfer-Encoding: base64" not in body
    assert "--=_NextPart_2rfkindysadvnqw3nerasdf" not in body

def test_do_not_reparse_quoted_mime_example():
    path = (
        Path("data/processed/spamassassin/easy_ham")
        / "01423.d12eaa7e292c15107171b0eb39ea40df"
    )

    assert path.exists(), "SpamAssassin test email is missing"

    subject, body, body_type = extract_email(path)

    assert "A snippet, hopefully not enough to trigger the spam-filters." in body
    assert "Tim Peters wrote" in body




def test_recover_turkish_text_before_binary_contamination():
    path = (
        Path("data/processed/spamassassin/spam")
        / "00116.29e39a0064e2714681726ac28ff3fdef"
    )

    assert path.exists(), "Turkish test email is missing"

    subject, body, body_type = extract_email(path)

    assert body_type == "plain"
    assert "Art\u0131k t\u00fcm haberleri" in body
    assert "www.haberdar.com" in body
    assert "\ufffd" not in body
    assert "\x00" not in body
    assert "\xff" not in body
    assert len(body) < 500
def test_japanese_iso2022jp_messages_remain_decodable():
    root = Path("data/processed/spamassassin/spam")

    filenames = [
        "00325.58d1a52f435030dc38568bc12a3d76a2",
        "00326.5ec68244bb085cb140deb79563abd7b3",
        "00327.7f21bc8575786a0e00341a6407b9f286",
    ]

    for filename in filenames:
        path = root / filename

        assert path.exists(), f"Japanese test email missing: {filename}"

        subject, body, body_type = extract_email(path)

        assert body_type == "plain"
        assert len(body) == 538
        assert any("\u3040" <= ch <= "\u30ff" for ch in body)
        assert "\ufffd" not in body
