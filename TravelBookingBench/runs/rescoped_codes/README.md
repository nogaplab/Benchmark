# Runs of the rescoped tasks (008_new–013_new)

Runs of the new versions of tasks 008–013 (`manual_tasks/task_0xx_new/`), in which every promo code is for a hotel chain, an airline or an attraction type, never a whole city (user, 2026-12-10).

**Attraction codes: 2 of the 4 types.** Each attraction code covers 2 of the 4 attraction types in its city. For every code the first reference used on 3 types, the type it used least was left out, and the reference was built again (user, 2026-12-10: "maybe go down to half", then "I need it to run with the changes"). Details are in `docs/BOOKING_LAYER_PLAN.md`, under "Three quarters is acceptable; half is preferred".

| Run | Task | Agent | Attraction codes | Reference |
|---|---|---|---|---|
| `manual_task_008_new_20261210_231120_opus-medium-sub` | 008_new | Opus, medium effort, subscription, no checker, no joint planner | 2 of 4 types | $26,883.00; run $29,242.29 (+8.8%), 12 of 15 groups passed, finished at step 29 (`docs/RUN_REPORT_TASK_008_NEW_20261211.md`) |

`stopped_by_limit/manual_task_008_new_20261210_172732_opus-medium-sub`: 008_new with 2-type codes, stopped after 16 steps (286 tool calls, $23.90) by the subscription's 5-hour limit ("resets 10pm (Asia/Jerusalem)"). It ended because of a cap, not because the agent finished; it is not graded and is to be run again.

`stopped_by_user/manual_task_008_new_20261210_170839_opus-medium-sub`: the first start of 008_new, on the 3-type version (attraction codes for 3 of the 4 types, easier to use), stopped by the user after about 13 minutes. Only `events.jsonl` was written; it is not graded.
