# harmony-concurrency-scratch

Disposable scratch repo used to validate strataharmony PR #99 (configurable
agent replicas + concurrency safety) with real local planner/engineer runs.

Safe to delete once validation is done.

## Usage

```
python3 calculator.py add 2 3
python3 calculator.py multiply 2 3
python3 calculator.py --stats
python3 calculator.py --history-file path/to/history.json add 1 1
```

Calculations are appended to a local JSON history file (`calc_history.json` by
default). `--stats` reports the mean and median of past results.
