import json
import os
import re
from dataclasses import asdict
from typing import Optional

from .parse import parse_log_file
from .normalize import normalize_text

HTTP_5XX_RE = re.compile(r"\b5\d\d\b", re.IGNORECASE)
ERROR_KEYWORDS = ("error", "exception", "fail", "timeout")


def is_errorish(text: str) -> bool:
    t = text.lower()
    return any(k in t for k in ERROR_KEYWORDS) or bool(HTTP_5XX_RE.search(t))


def run_pipeline(
    input_path: str,
    output_dir: str = "./out",
    service: Optional[str] = None,
    env: Optional[str] = None,
    since: Optional[str] = None,
    until: Optional[str] = None,
    llm_provider: str = "none",
    ollama_model: str = "llama3",
    max_clusters: int = 8,
    max_samples: int = 5,
) -> None:
    os.makedirs(output_dir, exist_ok=True)

    log_lines = parse_log_file(input_path)
    total_lines = len(log_lines)

    timestamps = [l.timestamp for l in log_lines if l.timestamp is not None]
    first_ts = min(timestamps) if timestamps else None
    last_ts = max(timestamps) if timestamps else None

    error_count = sum(1 for l in log_lines if is_errorish(l.raw))

    example_line = next((l for l in log_lines if is_errorish(l.raw)), None) or (log_lines[0] if log_lines else None)
    normalized_example = normalize_text(example_line.message) if example_line else None

    report = {
        "metadata": {
            "service": service,
            "env": env,
            "since": since,
            "until": until,
            "llm_provider": llm_provider,
            "ollama_model": ollama_model,
            "max_clusters": max_clusters,
            "max_samples": max_samples,
        },
        "summary": {
            "total_lines": total_lines,
            "first_timestamp": first_ts.isoformat() if first_ts else None,
            "last_timestamp": last_ts.isoformat() if last_ts else None,
            "error_lines": error_count,
            "normalized_example": normalized_example,
        },
    }

    out_path = os.path.join(output_dir, "report.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
