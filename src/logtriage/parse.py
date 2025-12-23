import re
from datetime import datetime, timezone
from typing import List, Optional
from zoneinfo import ZoneInfo

from dateutil import parser as date_parser
from .models import LogLine

TIMESTAMP_PATTERNS = [
    r"^\[?(?P<ts>\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:Z|[+-]\d{2}:\d{2})?)\]?\s*",
    r"^\[?(?P<ts>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\]?\s*",
]

LOCAL_TZ = ZoneInfo("Europe/Berlin")

def normalize_dt(dt: datetime) -> datetime:
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=LOCAL_TZ)
    return dt.astimezone(timezone.utc)

LEVEL_PATTERN = re.compile(r"\b(DEBUG|INFO|WARN|WARNING|ERROR)\b", re.IGNORECASE)

def parse_timestamp(line: str) -> Optional[datetime]:
    for pat in TIMESTAMP_PATTERNS:
        m = re.match(pat, line)
        if m:
            ts = m.group("ts")
            try:
                dt = date_parser.parse(ts)
                return normalize_dt(dt)
            except Exception:
                continue
    return None

def extract_level(line: str) -> Optional[str]:
    m = LEVEL_PATTERN.search(line)
    if m:
        return m.group(1).upper()
    return None

def strip_timestamp(line: str) -> str:
    for pat in TIMESTAMP_PATTERNS:
        m = re.match(pat, line)
        if m:
            return line[m.end():].lstrip()
    return line

def parse_log_file(path: str) -> List[LogLine]:
    lines: List[LogLine] = []
    with open(path, "r", encoding="utf-8") as f:
        for idx, raw in enumerate(f, 1):
            raw = raw.rstrip("\n")
            ts = parse_timestamp(raw)  # already normalized to UTC-aware
            level = extract_level(raw)
            msg = strip_timestamp(raw)
            id_ = f"L{idx:06d}"
            lines.append(LogLine(id=id_, raw=raw, timestamp=ts, level=level, message=msg))
    return lines
