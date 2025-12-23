from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class LogLine:
    id: str
    raw: str
    timestamp: Optional[datetime]
    level: Optional[str]
    message: str

@dataclass
class Cluster:
    id: str
    lines: list
