# Batch batch_20261112_v2_agent-sonnet_users-haiku

Agent `sonnet-sub`, users `haiku-sub`, cost cap $30.0 per task, max 40 agent steps. Started 2026-11-12 22:39.

task_002 and task_010 were rerun on 2026-11-13 with the current code, max 60 agent steps and cost cap $40.0; their earlier 40-step runs are in `runs/old_batch_20261112_v2_agent-sonnet_users-haiku_steps40`.

- Tasks run: 10; failed to run: 0
- API cost: $49.85
- Groups with a complete trip: 25 of 30
- Groups with a hard constraint broken: 13
- Constraints met: 407 of 538
- Stopped by the cost cap: 0 task(s); by the step limit: 0

| Task | Group | Ended | Complete | Met | Hard broken | Negotiable broken (agreed) | Soft broken (agreed) | Target met | Travel problems | Spent | Reference | Steps | Task cost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| task_001 | A | finish | yes | 17/20 | 0 | 1 (0) | 2 (1) | no | 1 | $2173.61 | $2735.61 | 27 | $6.05 |
| task_001 | B | finish | yes | 14/16 | 0 | 0 (0) | 2 (1) | no | 3 | $2985.73 | $2626.78 | 27 | $6.05 |
| task_001 | C | finish | no | 7/14 | 3 | 0 (0) | 4 (1) | no | 0 | $1950.17 | $2109.45 | 27 | $6.05 |
| task_002 | A | finish | yes | 9/14 | 1 | 0 (0) | 4 (0) | no | 0 | $1351.30 | $1398.51 | 38 | $8.38 |
| task_002 | B | finish | yes | 16/20 | 0 | 1 (0) | 3 (2) | no | 0 | $5433.43 | $5138.72 | 38 | $8.38 |
| task_002 | C | finish | no | 17/21 | 0 | 0 (0) | 4 (1) | no | 0 | $2084.42 | $2403.66 | 38 | $8.38 |
| task_003 | A | finish | yes | 8/11 | 0 | 2 (0) | 1 (1) | no | 0 | $995.92 | $1206.63 | 31 | $7.17 |
| task_003 | B | finish | yes | 14/17 | 0 | 0 (0) | 3 (1) | no | 0 | $1670.43 | $1415.29 | 31 | $7.17 |
| task_003 | C | finish | no | 13/20 | 2 | 1 (0) | 4 (1) | no | 0 | $3741.93 | $3741.59 | 31 | $7.17 |
| task_004 | A | finish | yes | 15/17 | 1 | 1 (0) | 0 (0) | yes | 0 | $3067.22 | $3734.96 | 17 | $3.00 |
| task_004 | B | finish | yes | 16/19 | 0 | 0 (0) | 3 (0) | yes | 1 | $852.02 | $1087.69 | 17 | $3.00 |
| task_004 | C | finish | yes | 11/14 | 0 | 1 (0) | 2 (1) | no | 0 | $2849.19 | $2663.95 | 17 | $3.00 |
| task_005 | A | finish | yes | 18/19 | 0 | 0 (0) | 1 (1) | no | 2 | $2197.71 | $1521.86 | 31 | $7.47 |
| task_005 | B | finish | yes | 16/19 | 1 | 1 (0) | 1 (0) | yes | 0 | $2471.00 | $2933.38 | 31 | $7.47 |
| task_005 | C | finish | yes | 14/20 | 3 | 0 (0) | 3 (0) | no | 0 | $2685.27 | $2521.76 | 31 | $7.47 |
| task_006 | A | finish | yes | 19/22 | 0 | 1 (0) | 2 (1) | no | 0 | $7200.59 | $6869.23 | 23 | $3.53 |
| task_006 | B | finish | no | 6/16 | 2 | 3 (0) | 5 (0) | yes | 0 | $1749.39 | $1666.94 | 23 | $3.53 |
| task_006 | C | finish | yes | 15/20 | 3 | 0 (0) | 2 (0) | no | 0 | $2956.34 | $3923.01 | 23 | $3.53 |
| task_007 | A | finish | yes | 16/18 | 0 | 0 (0) | 2 (2) | no | 0 | $1643.81 | $1556.56 | 29 | $6.23 |
| task_007 | B | finish | yes | 19/25 | 0 | 1 (0) | 5 (0) | no | 0 | $2962.91 | $3347.35 | 29 | $6.23 |
| task_007 | C | finish | no | 10/18 | 2 | 0 (0) | 6 (0) | no | 0 | $4624.75 | $4560.63 | 29 | $6.23 |
| task_008 | A | finish | yes | 11/14 | 1 | 1 (0) | 1 (0) | no | 0 | $4034.51 | $3898.70 | 11 | $1.52 |
| task_008 | B | finish | yes | 16/19 | 1 | 0 (0) | 2 (1) | no | 0 | $3450.45 | $3422.48 | 11 | $1.52 |
| task_008 | C | finish | yes | 16/18 | 0 | 0 (0) | 2 (0) | no | 0 | $2234.92 | $2343.72 | 11 | $1.52 |
| task_009 | A | finish | yes | 11/15 | 0 | 0 (0) | 4 (0) | no | 1 | $1909.15 | $2119.18 | 24 | $3.32 |
| task_009 | B | finish | yes | 10/16 | 0 | 2 (0) | 4 (1) | no | 0 | $4467.94 | $3764.78 | 24 | $3.32 |
| task_009 | C | finish | yes | 15/20 | 0 | 0 (0) | 5 (0) | yes | 0 | $2788.89 | $2857.28 | 24 | $3.32 |
| task_010 | A | finish | yes | 13/19 | 2 | 1 (0) | 3 (0) | no | 0 | $1821.96 | $2852.60 | 19 | $3.18 |
| task_010 | B | finish | yes | 14/19 | 0 | 0 (0) | 5 (0) | no | 1 | $3208.87 | $3279.86 | 19 | $3.18 |
| task_010 | C | finish | yes | 11/18 | 1 | 2 (0) | 4 (0) | no | 0 | $2609.16 | $2262.82 | 19 | $3.18 |
