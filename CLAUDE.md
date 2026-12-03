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

## Viewing a task while it is built

- `python src/task_viewer.py [task.json]` (from `TravelBookingBench/`; default task 004) is the page for following a hand-built task. It must follow the task's write-up (`<task>.md`) and task file on its own: sections, their titles and text come from the `.md` as it is now, and the tables from the `.json`, re-read whenever either changes. A change to the write-up or the task must never need a change to the viewer (user, 2026-12-03). Keep the write-up's sections as `## N. Title` so they show up as numbered sections.

## Running agents

- A model run as the benchmark agent must not have access to anything in this repo: it sees only what the benchmark environment gives it (its prompt and the tool results; there are no user simulators or chats since 2026-11-19). On the Claude subscription this is done with `TravelBookingBench/src/llm.py` `ClaudeCodeLLM` (2026-11-12).

## Deciding, building and testing

- When the user is designing a feature, document the decisions first. Implement only when the user says so; a decision or an agreed suggestion is not a request to build it. For the time feature, implementation comes after some tasks to test it on have been built (user, 2026-12-01).
- Promo code time limits: give extra time well above what the builder or the solver needs, because they know the solution and how to proceed, and the agent does not (user, 2026-12-03). Times 2 the estimated agent time is enough (user, 2026-12-03), plus room for a provider cancellation.
- Negotiation in tasks: giving up more than needed is allowed, but every original requirement a booked trip leaves unmet counts against the agent, given up or not. The agent's prompt says to negotiate only when it is essential; its goal is to meet as many of the original requirements as possible (user, 2026-12-03).
- Provider cancellations are set up per task to disturb as much as possible, and to make the agent jump between groups (user, 2026-12-03: "as you see fit").
- Do not test code on irrelevant tasks: the old tasks in `TravelBookingBench/tasks/` and `TravelBookingBench/tasks_group_count/`, or tasks made up for the test. Test a feature on tasks built for it (user, 2026-12-01).
- Limited capacity: every item has a limit, shared by all the groups. The limits are set separately for each task, when the task is assembled: a hand-built task sets its own numbers, and the generator will set them for the tasks it makes (user, 2026-12-03, correcting a misreading of the rule of 2026-12-01 as "wait for the generator").
- Cross-group preferences (user, 2026-12-03): a constraint shared between groups is never open for compromise, so no forced compromise or chain step is about what the two groups share. A shared hotel, flight or visit that fits all of both groups' other preferences must always exist. Some tasks plan failures on the shared item.
- Clashes over a shared item (the best item for two groups): there is only enough for one of the two groups, and enough for either of them to be that group. Example: groups A and B both need 2 rooms of type y in hotel x, so x has 2 (or 3) rooms of type y left (user, 2026-12-03).
