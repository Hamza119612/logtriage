import re

UUID_RE = re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.IGNORECASE)
IPV4_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
EMAIL_RE = re.compile(r"\b[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}\b", re.IGNORECASE)
JWT_RE = re.compile(r"\b[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b")
HEX_RE = re.compile(r"\b0x[0-9a-fA-F]+\b|\b[0-9a-fA-F]{16,}\b")
URL_RE = re.compile(r"\bhttps?://[^\s]+", re.IGNORECASE)

WIN_DRIVE_PATH_RE = re.compile(r"\b[a-zA-Z]:\\(?:[^\\\s]+\\)*[^\\\s]+\b")
WIN_UNC_PATH_RE = re.compile(r"\\\\[^\\\s]+\\[^\\\s]+(?:\\[^\\\s]+)*")
UNIX_PATH_RE = re.compile(r"(?<![a-zA-Z0-9])(/(?:[\w\-.]+/)*[\w\-.]+)")

INT_RE = re.compile(r"\b\d+\b")
WS_RE = re.compile(r"\s+")


def normalize_text(s: str) -> str:
    s = s.lower()
    s = UUID_RE.sub("<uuid>", s)
    s = IPV4_RE.sub("<ip>", s)
    s = EMAIL_RE.sub("<email>", s)
    s = JWT_RE.sub("<jwt>", s)
    s = HEX_RE.sub("<hex>", s)
    s = URL_RE.sub("<url>", s)
    # Replace Windows paths, preserving separators
    def win_path_repl(match):
        span = match.span()
        # If not at start, check for preceding space
        before = s[:span[0]]
        after = s[span[1]:]
        # If before or after is not space, add one
        return " <path> " if (before and not before[-1].isspace() and after and not after[:1].isspace()) else "<path>"
    s = WIN_DRIVE_PATH_RE.sub("<path>", s)
    s = WIN_UNC_PATH_RE.sub("<path>", s)
    s = UNIX_PATH_RE.sub("<path>", s)
    s = INT_RE.sub("<num>", s)
    s = WS_RE.sub(" ", s).strip()
    return s
