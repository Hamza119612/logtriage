import os
from src.logtriage.parse import parse_log_file

def test_parse_log_file_ids_and_ordering():
    path = os.path.join(os.path.dirname(__file__), "fixtures", "sample.log")
    lines = parse_log_file(path)
    assert all(l.id.startswith("L") and len(l.id) == 7 for l in lines)
    assert [l.id for l in lines] == [f"L{idx:06d}" for idx in range(1, len(lines)+1)]

def test_parse_log_file_timestamps():
    path = os.path.join(os.path.dirname(__file__), "fixtures", "sample.log")
    lines = parse_log_file(path)
    assert any(l.timestamp is not None for l in lines)

def test_parse_log_file_levels():
    path = os.path.join(os.path.dirname(__file__), "fixtures", "sample.log")
    lines = parse_log_file(path)
    assert any(l.level is not None for l in lines)

def test_parse_log_file_total_lines():
    path = os.path.join(os.path.dirname(__file__), "fixtures", "sample.log")
    with open(path, "r", encoding="utf-8") as f:
        expected = sum(1 for _ in f)
    lines = parse_log_file(path)
    assert len(lines) == expected
