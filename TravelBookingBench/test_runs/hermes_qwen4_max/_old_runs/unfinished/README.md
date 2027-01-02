# Runs cut off before they finished

The traces of 36 runs of 2026-12-28 to 2027-01-02 that were cut off. They are not results and have no grade: each task was started over. The traces are kept only for analysis (user, 2026-12-28).

| Folder | Runs | Why they were cut off (times in UTC) |
|---|---|---|
| `1_container_0331` | 4 | the cloud container stopped at about 03:31 |
| `2_cap_removed_1458` | 4 | stopped on purpose at 14:58, to start again without the step cap |
| `3_container_1526` | 8 | the cloud container stopped at about 15:26 |
| `4_container_2147` | 8 | the cloud container stopped at about 21:47 |
| `5_container_0825` | 8 | the plan's monthly credits ran out at about 01:00 on 2026-12-29; the runs waited, and the cloud container stopped at about 08:25 |
| `6_container_1330` | 3 | the cloud container stopped at about 13:30 on 2026-12-29 |
| `7_restarted_0102` | 1 | stopped on purpose after 7 minutes on 2027-01-02, to start again with saving and resuming |

`<folder>/<task>/` has, for each run:
- `events.jsonl.gz`: every tool call and result, and every reply with its reasoning, up to the stop
- `harness_stream.jsonl.gz`: Hermes's raw output
- `progress.log`: the printed progress (step, cost, time)

Open a `.gz` file with `zcat FILE` or Python's `gzip.open`.
