from logtriage.normalize import normalize_text


def test_lowercase():
    assert normalize_text("HeLLo WOrld") == "hello world"


def test_uuid():
    assert normalize_text("User 123e4567-e89b-12d3-a456-426614174000 logged in") == "user <uuid> logged in"


def test_ipv4():
    assert normalize_text("Ping 192.168.1.1 success") == "ping <ip> success"


def test_email():
    assert normalize_text("Contact admin@domain.com now") == "contact <email> now"


def test_jwt():
    jwt = (
        "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9."
        "eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ."
        "SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c"
    )
    assert normalize_text(f"token {jwt}") == "token <jwt>"


def test_hex():
    assert normalize_text("hash 0xdeadbeef or 0123456789abcdef0123456789abcdef") == "hash <hex> or <hex>"


def test_url():
    assert normalize_text("Visit http://example.com/page or https://secure.site") == "visit <url> or <url>"


def test_unix_path():
    assert normalize_text("File at /var/log/app.log failed") == "file at <path> failed"


def test_windows_path():
    assert normalize_text(r"Open C:\Users\user\file.txt or \\server\share\file") == "open <path> or <path>"


def test_int():
    assert normalize_text("Error code 404 at 12:34") == "error code <num> at <num>:<num>"


def test_whitespace():
    assert normalize_text("lots   of   space\tand\nnewlines  ") == "lots of space and newlines"
