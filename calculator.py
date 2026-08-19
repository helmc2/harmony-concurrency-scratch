# ABOUTME: Calculator CLI exposing add/multiply as argparse subcommands.
# ABOUTME: Persists calculations to a JSON history file and reports --stats.
import argparse
import json
import statistics
from pathlib import Path


def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


DEFAULT_HISTORY_FILE = "calc_history.json"

OPERATIONS = {
    "add": add,
    "multiply": multiply,
}


def load_history(history_file):
    path = Path(history_file)
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def append_history(history_file, operation, a, b, result):
    history = load_history(history_file)
    history.append({"operation": operation, "a": a, "b": b, "result": result})
    with Path(history_file).open("w", encoding="utf-8") as f:
        json.dump(history, f)
    return history


def compute_stats(history):
    results = [entry["result"] for entry in history]
    if not results:
        return {"count": 0, "mean": None, "median": None}
    return {
        "count": len(results),
        "mean": statistics.mean(results),
        "median": statistics.median(results),
    }


def build_parser():
    parser = argparse.ArgumentParser(description="Simple calculator CLI.")
    parser.add_argument("--history-file", default=DEFAULT_HISTORY_FILE,
                        help="Path to JSON history file.")
    parser.add_argument("--stats", action="store_true",
                        help="Report mean and median of past results.")
    subparsers = parser.add_subparsers(dest="operation")
    for name in OPERATIONS:
        sub = subparsers.add_parser(name, help=f"Compute {name}(a, b).")
        sub.add_argument("a", type=float)
        sub.add_argument("b", type=float)
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.stats:
        stats = compute_stats(load_history(args.history_file))
        print(f"count={stats['count']} mean={stats['mean']} median={stats['median']}")
        return 0

    if not args.operation:
        parser.print_help()
        return 1

    result = OPERATIONS[args.operation](args.a, args.b)
    append_history(args.history_file, args.operation, args.a, args.b, result)
    print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
