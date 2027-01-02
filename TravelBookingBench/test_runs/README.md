# Test runs

Runs of models on the test tasks (`test_tasks/`). One folder per model, one folder per run inside it.

```
test_runs/
  README.md                     this file
  <model>_<effort>/             one model, e.g. claude_opus_5.5_high
    summary.md                  the model's scores: one row per task (passed or failed, what failed, price difference)
    summary.csv                 the same table as data
    summary_full.md / .csv      one row per group (optional detail)
    batch.json                  how the runs were made: model entry of src/models.json, caps, start time, tasks
    <task>/                     one run, e.g. k00000_3
      grade.md, grade.json      the grade: pass or fail with what failed, and the price difference
      run_report.md             the longer report of the run (the eight points: codes, give-ups, cancellations, how it ended, time, clashes, cost)
      grade_full.md / .json     every group and requirement
      codes.md                  each promo code against the reference's planned uses
      cancellations.md          each provider cancellation and how it was handled
      log.md                    the whole episode, step by step, with the agent's text
      events.jsonl              every tool call and result
      timeline.csv              the simulated clock
      result.json               the raw result everything above is computed from
      replies.jsonl             every reply of the model, saved as it came: a stopped run goes on from it (since 2026-12-27)
```

- `<model>/_old_runs/` holds runs that are not results and are not in `summary.md`. In `claude_opus_5.5_high`: `prompt_before_20261227/` (`k00000_3`, `k11111_3`, `k00001_3` of 2026-12-21/22 with their score tables and run reports, made before the prompt stated the goal of the lowest total cost and before the same-hotel sentence said "arrive on the same day"), and `interrupted_k11111_3_20261221_usage_limit/` (stopped at step 47 by the subscription's 5-hour limit; since 2026-12-22 a run waits for the limit to reset and goes on).
  In `hermes_glm_5.4`: `practice_demo_001/` (the practice task of 2026-12-28) and `k00000_3_stopped_at_step_11_cap80/` (stopped by us to start again without the step limit); `k00000_3_`, `k00001_3_` and `k00010_3_stopped_reply_cap_32768/` (stopped by us because our cap of 32,768 tokens per reply cut off GLM's thinking; it is now 131,072). The five `*_stopped_machine_restart_20261229/` (`k00000_3`, `k00010_3`, `k00011_3`, `k00100_3`, `k00101_3`, at steps 37 to 91) were stopped when the cloud machine restarted on 2026-12-29 and started again from the beginning on 2027-01-02, without the cost cap.
- A run with a harness (Hermes) has `harness_stream.jsonl` instead of `replies.jsonl`: the harness's own raw stream, with every message, its reasoning text, its tool calls, tokens and seconds.
- The grade and every file except `run_report.md` are written by code (`src/grade.py`, `src/run_batch.py`), with no model involved. `run_report.md` is written afterwards from those files.
- Going on with a stopped run (`--resume`) needs the solver versions it was started with, because `plan_trip` may pick another of several plans of the same price with another version: the runs started on 2026-12-27 in the cloud use Python 3.13, highspy 1.16.1, scipy 1.18.1 on Linux. With others, the run stops with "saved run differs" and its saved replies are kept.
- To run a model on tasks into its folder (from `TravelBookingBench/`):
  `python src/run_batch.py --agent NAME --tasks test_tasks/<task>/<task>.json ... --resume test_runs/<model folder> --full`
  Running it again with more tasks keeps the runs already there; list every task so that `summary.md` covers them all.
- Several models one after another, each into its own folder here (the folder is the model's name in `src/models.json` with `-` turned to `_`, or its `folder` there):
  `python src/run_lineup.py --models glm-5.4 kimi-k3 --tasks test_tasks/<task>/<task>.json ... --test-runs --full --max-cost N`
- Every run is capped at 80 agent steps (user, 2026-12-21; the default of `run_batch.py`). The runs in `hermes_glm_5.4` have no step limit (user, 2026-12-28) and, from the seventh task on, no cost cap (user, 2026-12-29); the first six have a cap of $50. The first two Opus runs were made before that, with a cap of 150.

| Folder | Model in `src/models.json` | What it is |
|---|---|---|
| `claude_opus_5.5_high` | `opus-high-sub` | Claude Opus 5.5, high effort, on the subscription (`ClaudeCodeLLM`: only the prompt and the tool results) |
| `hermes_glm_5.4` | `hermes-glm-5.4-plan` | GLM 5.4 in Hermes Agent, on Z.AI's GLM Coding Plan; thinking at the maker's default. Costs are estimates at pay-as-you-go prices |
