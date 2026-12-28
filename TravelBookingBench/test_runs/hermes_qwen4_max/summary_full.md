# Batch hermes_qwen4_max

Agent `hermes-qwen4-max`, scripted travellers, cost cap $250.0 per task, max 80 agent steps. Started 2026-12-28 02:48.

- Tasks run: 2; failed to run: 0
- API cost: $23.58
- Groups with a complete trip: 28 of 30
- Groups judged (complete trips only): 28; with a hard constraint broken: 14
- Constraints met, in the judged groups: 928 of 1064
- Groups with bookings that should have been cancelled: 7; not checked: 2
- Tasks failed by a preference that links two groups: 0 of the 2 that have one
- Stopped by the cost cap: 0 task(s); by the step limit: 1

| Task | Group | Ended | Complete | Met | Hard broken | Negotiable broken (agreed) | In return broken | Target met | Travel problems | Spent | Reference | Steps | Task cost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| k00001_3 | A | max_steps | yes | 36/38 | 0 | 2 (0) | 2 | yes | 0 | $1090.28 | $1097.40 | 80 | $12.47 |
| k00001_3 | B | max_steps | no | not judged | — | — | — | — | — | — | — | 80 | $12.47 |
| k00001_3 | C | max_steps | yes | 36/38 | 0 | 2 (0) | 2 | yes | 0 | $1655.85 | $1509.20 | 80 | $12.47 |
| k00001_3 | D | max_steps | yes | 36/39 | 0 | 3 (0) | 3 | no | 0 | $1852.48 | $1746.11 | 80 | $12.47 |
| k00001_3 | E | max_steps | yes | 37/38 | 0 | 1 (0) | 1 | yes | 0 | $2126.45 | $2397.90 | 80 | $12.47 |
| k00001_3 | F | max_steps | yes | 32/38 | 4 | 2 (0) | 1 | yes | 0 | $1472.85 | $1224.27 | 80 | $12.47 |
| k00001_3 | G | max_steps | yes | 37/38 | 0 | 1 (0) | 0 | yes | 0 | $1967.71 | $1668.25 | 80 | $12.47 |
| k00001_3 | H | max_steps | yes | 36/39 | 0 | 3 (3) | 0 | yes | 0 | $1270.32 | $999.35 | 80 | $12.47 |
| k00001_3 | I | max_steps | yes | 29/37 | 4 | 4 (3) | 1 | no | 0 | $1603.39 | $1191.83 | 80 | $12.47 |
| k00001_3 | J | max_steps | yes | 30/37 | 4 | 3 (0) | 3 | no | 0 | $1434.39 | $1361.94 | 80 | $12.47 |
| k00001_3 | K | max_steps | yes | 35/37 | 0 | 2 (0) | 2 | yes | 0 | $1412.17 | $1343.04 | 80 | $12.47 |
| k00001_3 | L | max_steps | yes | 35/38 | 0 | 3 (3) | 0 | no | 0 | $1486.31 | $1293.97 | 80 | $12.47 |
| k00001_3 | M | max_steps | yes | 38/39 | 0 | 1 (0) | 1 | yes | 0 | $2710.21 | $2247.75 | 80 | $12.47 |
| k00001_3 | N | max_steps | yes | 36/39 | 0 | 3 (2) | 1 | no | 1 | $3742.70 | $3388.30 | 80 | $12.47 |
| k00001_3 | O | max_steps | yes | 36/37 | 0 | 1 (0) | 0 | no | 0 | $1849.16 | $1286.67 | 80 | $12.47 |
| k00011_3 | A | finish | yes | 36/39 | 0 | 3 (2) | 1 | no | 0 | $1595.57 | $1409.52 | 53 | $11.11 |
| k00011_3 | B | finish | yes | 30/37 | 4 | 3 (2) | 1 | no | 0 | $1401.66 | $1045.70 | 53 | $11.11 |
| k00011_3 | C | finish | yes | 31/38 | 4 | 3 (2) | 0 | no | 1 | $1581.86 | $1521.75 | 53 | $11.11 |
| k00011_3 | D | finish | yes | 31/38 | 4 | 3 (2) | 0 | yes | 2 | $1890.29 | $1556.06 | 53 | $11.11 |
| k00011_3 | E | finish | yes | 30/37 | 4 | 3 (3) | 0 | no | 0 | $1694.08 | $1566.93 | 53 | $11.11 |
| k00011_3 | F | finish | no | not judged | — | — | — | — | — | — | — | 53 | $11.11 |
| k00011_3 | G | finish | yes | 31/39 | 4 | 4 (3) | 0 | no | 4 | $1465.03 | $1313.66 | 53 | $11.11 |
| k00011_3 | H | finish | yes | 35/38 | 0 | 3 (3) | 0 | no | 0 | $1325.10 | $1295.46 | 53 | $11.11 |
| k00011_3 | I | finish | yes | 31/38 | 4 | 3 (2) | 0 | yes | 2 | $1020.36 | $821.32 | 53 | $11.11 |
| k00011_3 | J | finish | yes | 29/38 | 5 | 4 (2) | 1 | no | 0 | $2365.92 | $1343.65 | 53 | $11.11 |
| k00011_3 | K | finish | yes | 34/38 | 0 | 4 (1) | 0 | yes | 3 | $1133.62 | $1118.87 | 53 | $11.11 |
| k00011_3 | L | finish | yes | 31/38 | 5 | 2 (0) | 1 | no | 0 | $2121.10 | $1407.87 | 53 | $11.11 |
| k00011_3 | M | finish | yes | 30/38 | 5 | 3 (1) | 1 | no | 0 | $1727.37 | $1141.93 | 53 | $11.11 |
| k00011_3 | N | finish | yes | 31/38 | 4 | 3 (1) | 1 | no | 0 | $1803.96 | $1658.70 | 53 | $11.11 |
| k00011_3 | O | finish | yes | 29/38 | 5 | 4 (2) | 1 | yes | 2 | $2031.91 | $1743.65 | 53 | $11.11 |
