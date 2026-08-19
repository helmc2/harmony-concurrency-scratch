# ABOUTME: Pytest tests for calculator.py's CLI, history persistence, and stats.
# ABOUTME: Uses tmp_path fixture to isolate history file writes from the repo.
import json
import calculator


def test_parse_add_args():
    args = calculator.build_parser().parse_args(["add", "2", "3"])
    assert args.operation == "add"
    assert args.a == 2.0 and args.b == 3.0


def test_parse_stats_flag():
    args = calculator.build_parser().parse_args(["--stats"])
    assert args.stats is True
    assert args.operation is None


def test_append_history_creates_and_appends(tmp_path):
    hist = tmp_path / "h.json"
    calculator.append_history(str(hist), "add", 2, 3, 5)
    calculator.append_history(str(hist), "multiply", 2, 3, 6)
    data = json.loads(hist.read_text())
    assert len(data) == 2
    assert data[0]["result"] == 5 and data[1]["result"] == 6


def test_load_history_missing_returns_empty(tmp_path):
    assert calculator.load_history(str(tmp_path / "nope.json")) == []


def test_compute_stats():
    history = [{"result": 2}, {"result": 4}, {"result": 6}]
    assert calculator.compute_stats(history) == {"count": 3, "mean": 4, "median": 4}


def test_compute_stats_empty():
    assert calculator.compute_stats([]) == {"count": 0, "mean": None, "median": None}


def test_main_add_writes_history(tmp_path):
    hist = tmp_path / "h.json"
    rc = calculator.main(["--history-file", str(hist), "add", "2", "3"])
    assert rc == 0
    data = json.loads(hist.read_text())
    assert data[0]["operation"] == "add" and data[0]["result"] == 5.0


def test_main_no_subcommand_returns_1():
    assert calculator.main([]) == 1
