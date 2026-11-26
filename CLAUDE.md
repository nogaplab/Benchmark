# Working rules for this project

Rules the user has given about how to work here. When the user states a new method or rule, add it to this file in the same turn.

## Folders

- `TravelBookingBench/` is the new benchmark: TREK's data as the base, the multi-user chat idea from GroupTravelBench, and a booking layer on top.
- `TREK/` is the clone of the TREK paper's repository. Keep it untouched as the reference copy; copy what is needed into `TravelBookingBench/`.
- `GroupTravelBench/` is used only as a source of ideas (the user simulators and group chat).
- Inside `TravelBookingBench/` (user, 2026-11-24): every planning and documentation `.md` file goes in `docs/`, and all code goes in `src/` (scripts, tests in `src/tests/`, and their config files: `models.json`, `model_prices.json`, `requirements.txt`, `city_renames.tsv`, `.env`). `data/`, `tasks/`, `tasks_group_count/`, `manual_tasks/`, `runs/` and `runs_old/` stay at the top of `TravelBookingBench/`. The code finds them one folder up (`ROOT`); commands are run from `TravelBookingBench/`, e.g. `python src/run_episode.py tasks/task_001.json`.
- Every change to data, functions or tasks taken from TREK is recorded in `TravelBookingBench/docs/CHANGES_FROM_TREK.md`, marked done or decided. Update it in the same turn as the change or decision.
- Old and new runs are kept apart (user, 2026-11-23). `TravelBookingBench/runs_old/` holds every run and saved task set from before 2026-11-23 (the batches of 2026-11-12 and the task sets `tasks_used_20261112`, `tasks_before_20261119`, `tasks_before_solver_20261119`). New runs go to `TravelBookingBench/runs/` (the default output of `run_episode.py` and `run_batch.py`); they use the current tasks in `TravelBookingBench/tasks/`. Nothing new is written to `runs_old/`.

## Plans and to-dos

- `TravelBookingBench/docs/BOOKING_LAYER_PLAN.md` holds the booking layer action plan and the decisions made so far. Record new decisions there.
- `TravelBookingBench/docs/TODO.md` holds deferred items. When the user defers something, add it there.

## Running agents

- A model run as the benchmark agent must not have access to anything in this repo: it sees only what the benchmark environment gives it (its prompt and the tool results; there are no user simulators or chats since 2026-11-19). On the Claude subscription this is done with `TravelBookingBench/src/llm.py` `ClaudeCodeLLM` (2026-11-12).
