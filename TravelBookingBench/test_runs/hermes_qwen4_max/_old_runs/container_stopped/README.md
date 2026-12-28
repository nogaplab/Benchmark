# Runs lost when the container stopped

The traces of 24 runs that were cut off when the cloud container stopped, in four stops on 2026-12-28. They are not results and have no grade: each task was started over. The traces are kept only for analysis (user, 2026-12-28).

`stop_<n>/<task>/` has, for each run:
- `events.jsonl.gz`: every tool call and result, and every reply with its reasoning, up to the stop
- `harness_stream.jsonl.gz`: Hermes's raw output
- `progress.log`: the printed progress (step, cost, time)

Open a `.gz` file with `zcat FILE` or Python's `gzip.open`.
