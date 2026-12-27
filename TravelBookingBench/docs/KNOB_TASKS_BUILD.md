# Train and test tasks: what was built

Written by `python src/build_knob_tasks.py report` from the task files in `train_tasks/` and `test_tasks/`. The design and the decisions are in `BOOKING_LAYER_PLAN.md`, "Train and test tasks: five knobs".

**Built: 96 of 96 tasks.**

Every task listed passed every check of `check_light_task.py` (the knobs, every group's chains by solving every set of give-ups, take-backs, clashes, events and knock-ons, codes, the reference) and its reference was replayed through `run_episode.py` call by call and graded.

Columns: the cities visited (no test task shares a city with a train task); the five knobs; then what the task holds: provider events, take-back chains, codes earned late for early bookings that the reference uses, codes earned early for late bookings that it uses, clashes, things done together; the reference price (proven the cheapest by design); the replay's calls and minutes on the clock; the draw (salt) that passed.

| Task | Set | Cities | Cancellations | Take-back | Rebook | Share | Together | Events | Take-backs | Late codes used | Early codes used | Clashes | Together | Reference | Calls | Minutes | Salt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `k00000_1` | train | Fukuoka, Naha, Osaka | no | no | no | no | no | 0 | 0 | 0 of 0 | 2 of 3 | 0 | 0 | $26,222.51 | 157 | 558.0 | 1 |
| `k00000_2` | train | Fukuoka, Naha, Osaka | no | no | no | no | no | 0 | 0 | 0 of 0 | 3 of 3 | 0 | 0 | $26,611.92 | 167 | 588.0 | 0 |
| `k00000_3` | test | Bangkok, Dubai, Sacramento | no | no | no | no | no | 0 | 0 | 0 of 0 | 3 of 3 | 0 | 0 | $22,882.12 | 163 | 576.0 | 0 |
| `k00001_1` | train | Fukuoka, Naha, Osaka | no | no | no | no | yes | 0 | 0 | 0 of 0 | 2 of 3 | 0 | 2 | $24,129.64 | 160 | 567.0 | 0 |
| `k00001_2` | train | Fukuoka, Naha, Osaka | no | no | no | no | yes | 0 | 0 | 0 of 0 | 3 of 3 | 0 | 2 | $24,841.45 | 163 | 576.0 | 0 |
| `k00001_3` | test | Guangzhou, Phuket, Salt Lake | no | no | no | no | yes | 0 | 0 | 0 of 0 | 3 of 3 | 0 | 2 | $24,005.00 | 160 | 567.0 | 1 |
| `k00010_1` | train | Fukuoka, Naha, Osaka | no | no | no | yes | no | 0 | 0 | 0 of 0 | 2 of 3 | 3 | 0 | $28,771.11 | 172 | 603.0 | 0 |
| `k00010_2` | train | Fukuoka, Naha, Osaka | no | no | no | yes | no | 0 | 0 | 0 of 0 | 2 of 3 | 2 | 0 | $25,710.63 | 163 | 576.0 | 0 |
| `k00010_3` | test | Guangzhou, Phuket, Salt Lake | no | no | no | yes | no | 0 | 0 | 0 of 0 | 3 of 3 | 1 | 0 | $23,298.53 | 164 | 579.0 | 0 |
| `k00011_1` | train | Fukuoka, Naha, Osaka | no | no | no | yes | yes | 0 | 0 | 0 of 0 | 2 of 3 | 2 | 2 | $24,711.30 | 166 | 585.0 | 0 |
| `k00011_2` | train | Fukuoka, Naha, Osaka | no | no | no | yes | yes | 0 | 0 | 0 of 0 | 2 of 3 | 1 | 2 | $28,184.45 | 162 | 573.0 | 0 |
| `k00011_3` | test | Bangkok, London, Nagoya | no | no | no | yes | yes | 0 | 0 | 0 of 0 | 3 of 3 | 3 | 2 | $19,937.13 | 161 | 570.0 | 0 |
| `k00100_1` | train | Fukuoka, Naha, Osaka | no | no | yes | no | no | 0 | 0 | 3 of 3 | 3 of 3 | 0 | 0 | $25,498.73 | 161 | 570.0 | 1 |
| `k00100_2` | train | Fukuoka, Naha, Osaka | no | no | yes | no | no | 0 | 0 | 3 of 3 | 3 of 3 | 0 | 0 | $27,163.03 | 169 | 594.0 | 0 |
| `k00100_3` | test | Dubai, Salt Lake, Sapporo | no | no | yes | no | no | 0 | 0 | 3 of 3 | 3 of 3 | 0 | 0 | $23,222.71 | 165 | 582.0 | 1 |
| `k00101_1` | train | Fukuoka, Naha, Osaka | no | no | yes | no | yes | 0 | 0 | 3 of 3 | 3 of 3 | 0 | 2 | $23,698.93 | 156 | 555.0 | 0 |
| `k00101_2` | train | Fukuoka, Naha, Osaka | no | no | yes | no | yes | 0 | 0 | 3 of 3 | 3 of 3 | 0 | 2 | $23,208.03 | 158 | 561.0 | 0 |
| `k00101_3` | test | Dubai, Salt Lake, Sapporo | no | no | yes | no | yes | 0 | 0 | 3 of 3 | 2 of 3 | 0 | 2 | $25,673.98 | 161 | 570.0 | 0 |
| `k00110_1` | train | Fukuoka, Naha, Osaka | no | no | yes | yes | no | 0 | 0 | 3 of 3 | 2 of 3 | 2 | 0 | $25,946.30 | 162 | 573.0 | 0 |
| `k00110_2` | train | Fukuoka, Naha, Osaka | no | no | yes | yes | no | 0 | 0 | 3 of 3 | 2 of 3 | 3 | 0 | $24,098.02 | 161 | 570.0 | 1 |
| `k00110_3` | test | Guangzhou, Sacramento, Singapore | no | no | yes | yes | no | 0 | 0 | 3 of 3 | 2 of 3 | 3 | 0 | $27,609.65 | 159 | 564.0 | 6 |
| `k00111_1` | train | Fukuoka, Naha, Osaka | no | no | yes | yes | yes | 0 | 0 | 3 of 3 | 3 of 3 | 2 | 2 | $23,975.04 | 157 | 558.0 | 0 |
| `k00111_2` | train | Fukuoka, Naha, Osaka | no | no | yes | yes | yes | 0 | 0 | 3 of 3 | 3 of 3 | 3 | 2 | $23,615.73 | 158 | 561.0 | 2 |
| `k00111_3` | test | London, Sapporo, Singapore | no | no | yes | yes | yes | 0 | 0 | 3 of 3 | 3 of 3 | 2 | 2 | $23,435.99 | 156 | 555.0 | 2 |
| `k01000_1` | train | Fukuoka, Naha, Osaka | no | yes | no | no | no | 0 | 3 | 0 of 0 | 3 of 3 | 0 | 0 | $28,427.13 | 166 | 585.0 | 0 |
| `k01000_2` | train | Fukuoka, Naha, Osaka | no | yes | no | no | no | 0 | 3 | 0 of 0 | 3 of 3 | 0 | 0 | $26,606.08 | 153 | 546.0 | 0 |
| `k01000_3` | test | Guangzhou, Sacramento, Singapore | no | yes | no | no | no | 0 | 3 | 0 of 0 | 3 of 3 | 0 | 0 | $27,280.68 | 163 | 576.0 | 1 |
| `k01001_1` | train | Fukuoka, Naha, Osaka | no | yes | no | no | yes | 0 | 3 | 0 of 0 | 2 of 3 | 0 | 2 | $25,171.08 | 158 | 561.0 | 2 |
| `k01001_2` | train | Fukuoka, Naha, Osaka | no | yes | no | no | yes | 0 | 3 | 0 of 0 | 3 of 3 | 0 | 2 | $24,718.47 | 161 | 570.0 | 0 |
| `k01001_3` | test | Guangzhou, Sacramento, Singapore | no | yes | no | no | yes | 0 | 3 | 0 of 0 | 3 of 3 | 0 | 2 | $26,488.94 | 161 | 570.0 | 0 |
| `k01010_1` | train | Fukuoka, Naha, Osaka | no | yes | no | yes | no | 0 | 3 | 0 of 0 | 2 of 3 | 1 | 0 | $28,813.30 | 167 | 588.0 | 0 |
| `k01010_2` | train | Fukuoka, Naha, Osaka | no | yes | no | yes | no | 0 | 3 | 0 of 0 | 2 of 3 | 1 | 0 | $27,937.10 | 164 | 579.0 | 10 |
| `k01010_3` | test | Guangzhou, Sacramento, Singapore | no | yes | no | yes | no | 0 | 3 | 0 of 0 | 2 of 3 | 1 | 0 | $24,591.19 | 158 | 561.0 | 7 |
| `k01011_1` | train | Fukuoka, Naha, Osaka | no | yes | no | yes | yes | 0 | 3 | 0 of 0 | 3 of 3 | 1 | 2 | $25,798.06 | 169 | 594.0 | 0 |
| `k01011_2` | train | Fukuoka, Naha, Osaka | no | yes | no | yes | yes | 0 | 3 | 0 of 0 | 2 of 3 | 2 | 2 | $26,215.69 | 163 | 576.0 | 5 |
| `k01011_3` | test | Guangzhou, Sacramento, Singapore | no | yes | no | yes | yes | 0 | 3 | 0 of 0 | 2 of 3 | 2 | 2 | $28,777.18 | 155 | 552.0 | 6 |
| `k01100_1` | train | Fukuoka, Naha, Osaka | no | yes | yes | no | no | 0 | 3 | 3 of 3 | 3 of 3 | 0 | 0 | $24,918.98 | 168 | 591.0 | 0 |
| `k01100_2` | train | Fukuoka, Naha, Osaka | no | yes | yes | no | no | 0 | 3 | 3 of 3 | 3 of 3 | 0 | 0 | $26,010.92 | 165 | 582.0 | 0 |
| `k01100_3` | test | Dubai, Nagoya, Singapore | no | yes | yes | no | no | 0 | 3 | 3 of 3 | 3 of 3 | 0 | 0 | $27,905.74 | 162 | 573.0 | 0 |
| `k01101_1` | train | Fukuoka, Naha, Osaka | no | yes | yes | no | yes | 0 | 3 | 3 of 3 | 2 of 3 | 0 | 2 | $24,771.71 | 155 | 552.0 | 0 |
| `k01101_2` | train | Fukuoka, Naha, Osaka | no | yes | yes | no | yes | 0 | 3 | 3 of 3 | 3 of 3 | 0 | 2 | $24,490.86 | 159 | 564.0 | 0 |
| `k01101_3` | test | Bangkok, Dubai, Sacramento | no | yes | yes | no | yes | 0 | 3 | 3 of 3 | 3 of 3 | 0 | 2 | $21,861.93 | 169 | 594.0 | 0 |
| `k01110_1` | train | Fukuoka, Naha, Osaka | no | yes | yes | yes | no | 0 | 3 | 3 of 3 | 3 of 3 | 1 | 0 | $25,537.71 | 177 | 618.0 | 0 |
| `k01110_2` | train | Fukuoka, Naha, Osaka | no | yes | yes | yes | no | 0 | 3 | 3 of 3 | 3 of 3 | 2 | 0 | $27,836.08 | 162 | 573.0 | 0 |
| `k01110_3` | test | Bangkok, Dubai, Sacramento | no | yes | yes | yes | no | 0 | 3 | 3 of 3 | 2 of 3 | 1 | 0 | $23,194.73 | 167 | 588.0 | 7 |
| `k01111_1` | train | Fukuoka, Naha, Osaka | no | yes | yes | yes | yes | 0 | 3 | 3 of 3 | 3 of 3 | 1 | 2 | $24,870.15 | 168 | 591.0 | 3 |
| `k01111_2` | train | Fukuoka, Naha, Osaka | no | yes | yes | yes | yes | 0 | 3 | 3 of 3 | 3 of 3 | 1 | 2 | $26,529.70 | 166 | 585.0 | 1 |
| `k01111_3` | test | Guangzhou, Sacramento, Singapore | no | yes | yes | yes | yes | 0 | 3 | 3 of 3 | 2 of 3 | 1 | 2 | $24,852.33 | 160 | 567.0 | 2 |
| `k10000_1` | train | Fukuoka, Naha, Osaka | yes | no | no | no | no | 4 | 0 | 0 of 0 | 2 of 3 | 0 | 0 | $27,591.87 | 157 | 558.0 | 0 |
| `k10000_2` | train | Fukuoka, Naha, Osaka | yes | no | no | no | no | 4 | 0 | 0 of 0 | 2 of 3 | 0 | 0 | $29,671.49 | 159 | 564.0 | 0 |
| `k10000_3` | test | Bangkok, Guangzhou, London | yes | no | no | no | no | 4 | 0 | 0 of 0 | 2 of 3 | 0 | 0 | $23,029.58 | 163 | 576.0 | 0 |
| `k10001_1` | train | Fukuoka, Naha, Osaka | yes | no | no | no | yes | 4 | 0 | 0 of 0 | 2 of 3 | 0 | 2 | $24,427.87 | 159 | 564.0 | 0 |
| `k10001_2` | train | Fukuoka, Naha, Osaka | yes | no | no | no | yes | 4 | 0 | 0 of 0 | 3 of 3 | 0 | 2 | $23,537.79 | 159 | 564.0 | 0 |
| `k10001_3` | test | Dubai, Nagoya, Singapore | yes | no | no | no | yes | 3 | 0 | 0 of 0 | 2 of 3 | 0 | 2 | $25,542.17 | 149 | 534.0 | 0 |
| `k10010_1` | train | Fukuoka, Naha, Osaka | yes | no | no | yes | no | 3 | 0 | 0 of 0 | 3 of 3 | 3 | 0 | $25,857.45 | 151 | 540.0 | 1 |
| `k10010_2` | train | Fukuoka, Naha, Osaka | yes | no | no | yes | no | 3 | 0 | 0 of 0 | 2 of 3 | 3 | 0 | $26,464.73 | 165 | 582.0 | 0 |
| `k10010_3` | test | Bangkok, Dubai, Sacramento | yes | no | no | yes | no | 3 | 0 | 0 of 0 | 2 of 3 | 3 | 0 | $21,758.47 | 166 | 585.0 | 0 |
| `k10011_1` | train | Fukuoka, Naha, Osaka | yes | no | no | yes | yes | 4 | 0 | 0 of 0 | 3 of 3 | 2 | 2 | $25,310.29 | 155 | 552.0 | 0 |
| `k10011_2` | train | Fukuoka, Naha, Osaka | yes | no | no | yes | yes | 4 | 0 | 0 of 0 | 3 of 3 | 3 | 2 | $25,456.48 | 158 | 561.0 | 0 |
| `k10011_3` | test | London, Sapporo, Singapore | yes | no | no | yes | yes | 4 | 0 | 0 of 0 | 3 of 3 | 1 | 2 | $24,315.34 | 154 | 549.0 | 0 |
| `k10100_1` | train | Fukuoka, Naha, Osaka | yes | no | yes | no | no | 4 | 0 | 3 of 3 | 3 of 3 | 0 | 0 | $23,317.53 | 152 | 543.0 | 0 |
| `k10100_2` | train | Fukuoka, Naha, Osaka | yes | no | yes | no | no | 4 | 0 | 3 of 3 | 3 of 3 | 0 | 0 | $25,915.40 | 154 | 549.0 | 0 |
| `k10100_3` | test | Guangzhou, Phuket, Salt Lake | yes | no | yes | no | no | 4 | 0 | 3 of 3 | 3 of 3 | 0 | 0 | $23,789.04 | 158 | 561.0 | 0 |
| `k10101_1` | train | Fukuoka, Naha, Osaka | yes | no | yes | no | yes | 4 | 0 | 3 of 3 | 3 of 3 | 0 | 2 | $25,266.15 | 174 | 609.0 | 0 |
| `k10101_2` | train | Fukuoka, Naha, Osaka | yes | no | yes | no | yes | 4 | 0 | 3 of 3 | 2 of 3 | 0 | 2 | $27,098.68 | 164 | 579.0 | 0 |
| `k10101_3` | test | Bangkok, London, Nagoya | yes | no | yes | no | yes | 4 | 0 | 3 of 3 | 2 of 3 | 0 | 2 | $20,089.36 | 163 | 576.0 | 0 |
| `k10110_1` | train | Fukuoka, Naha, Osaka | yes | no | yes | yes | no | 4 | 0 | 3 of 3 | 2 of 3 | 2 | 0 | $25,706.16 | 158 | 561.0 | 0 |
| `k10110_2` | train | Fukuoka, Naha, Osaka | yes | no | yes | yes | no | 3 | 0 | 3 of 3 | 2 of 3 | 3 | 0 | $27,845.43 | 161 | 570.0 | 1 |
| `k10110_3` | test | Guangzhou, Sacramento, Singapore | yes | no | yes | yes | no | 3 | 0 | 3 of 3 | 3 of 3 | 2 | 0 | $28,056.00 | 163 | 576.0 | 0 |
| `k10111_1` | train | Fukuoka, Naha, Osaka | yes | no | yes | yes | yes | 3 | 0 | 3 of 3 | 3 of 3 | 2 | 2 | $26,245.08 | 165 | 582.0 | 0 |
| `k10111_2` | train | Fukuoka, Naha, Osaka | yes | no | yes | yes | yes | 3 | 0 | 3 of 3 | 2 of 3 | 2 | 2 | $24,622.05 | 156 | 555.0 | 0 |
| `k10111_3` | test | Dubai, Salt Lake, Sapporo | yes | no | yes | yes | yes | 3 | 0 | 3 of 3 | 3 of 3 | 2 | 2 | $24,496.41 | 165 | 582.0 | 0 |
| `k11000_1` | train | Fukuoka, Naha, Osaka | yes | yes | no | no | no | 3 | 3 | 0 of 0 | 2 of 3 | 0 | 0 | $29,339.53 | 173 | 606.0 | 1 |
| `k11000_2` | train | Fukuoka, Naha, Osaka | yes | yes | no | no | no | 3 | 3 | 0 of 0 | 2 of 3 | 0 | 0 | $29,138.48 | 158 | 561.0 | 0 |
| `k11000_3` | test | Guangzhou, Phuket, Salt Lake | yes | yes | no | no | no | 3 | 3 | 0 of 0 | 3 of 3 | 0 | 0 | $23,578.27 | 163 | 576.0 | 1 |
| `k11001_1` | train | Fukuoka, Naha, Osaka | yes | yes | no | no | yes | 3 | 3 | 0 of 0 | 3 of 3 | 0 | 2 | $25,948.61 | 165 | 582.0 | 0 |
| `k11001_2` | train | Fukuoka, Naha, Osaka | yes | yes | no | no | yes | 3 | 3 | 0 of 0 | 2 of 3 | 0 | 2 | $27,095.75 | 167 | 588.0 | 0 |
| `k11001_3` | test | Guangzhou, Phuket, Salt Lake | yes | yes | no | no | yes | 3 | 3 | 0 of 0 | 2 of 3 | 0 | 2 | $23,250.21 | 168 | 591.0 | 0 |
| `k11010_1` | train | Fukuoka, Naha, Osaka | yes | yes | no | yes | no | 3 | 3 | 0 of 0 | 3 of 3 | 1 | 0 | $28,936.69 | 174 | 609.0 | 0 |
| `k11010_2` | train | Fukuoka, Naha, Osaka | yes | yes | no | yes | no | 3 | 3 | 0 of 0 | 2 of 3 | 1 | 0 | $28,875.93 | 166 | 585.0 | 0 |
| `k11010_3` | test | Bangkok, London, Nagoya | yes | yes | no | yes | no | 4 | 3 | 0 of 0 | 3 of 3 | 1 | 0 | $23,813.74 | 173 | 606.0 | 0 |
| `k11011_1` | train | Fukuoka, Naha, Osaka | yes | yes | no | yes | yes | 3 | 3 | 0 of 0 | 3 of 3 | 1 | 2 | $27,432.65 | 160 | 567.0 | 7 |
| `k11011_2` | train | Fukuoka, Naha, Osaka | yes | yes | no | yes | yes | 3 | 3 | 0 of 0 | 2 of 3 | 2 | 2 | $26,766.50 | 174 | 609.0 | 10 |
| `k11011_3` | test | Guangzhou, Sacramento, Singapore | yes | yes | no | yes | yes | 3 | 3 | 0 of 0 | 2 of 3 | 1 | 2 | $26,709.16 | 161 | 570.0 | 0 |
| `k11100_1` | train | Fukuoka, Naha, Osaka | yes | yes | yes | no | no | 3 | 3 | 3 of 3 | 3 of 3 | 0 | 0 | $25,485.18 | 167 | 588.0 | 0 |
| `k11100_2` | train | Fukuoka, Naha, Osaka | yes | yes | yes | no | no | 3 | 3 | 3 of 3 | 3 of 3 | 0 | 0 | $25,163.51 | 164 | 579.0 | 1 |
| `k11100_3` | test | Bangkok, Guangzhou, London | yes | yes | yes | no | no | 3 | 3 | 3 of 3 | 3 of 3 | 0 | 0 | $25,791.86 | 167 | 588.0 | 1 |
| `k11101_1` | train | Fukuoka, Naha, Osaka | yes | yes | yes | no | yes | 3 | 3 | 3 of 3 | 3 of 3 | 0 | 2 | $25,349.06 | 160 | 567.0 | 0 |
| `k11101_2` | train | Fukuoka, Naha, Osaka | yes | yes | yes | no | yes | 3 | 3 | 3 of 3 | 2 of 3 | 0 | 2 | $24,157.94 | 165 | 582.0 | 1 |
| `k11101_3` | test | Bangkok, Guangzhou, London | yes | yes | yes | no | yes | 4 | 3 | 3 of 3 | 3 of 3 | 0 | 2 | $20,941.56 | 160 | 567.0 | 0 |
| `k11110_1` | train | Fukuoka, Naha, Osaka | yes | yes | yes | yes | no | 3 | 3 | 3 of 3 | 3 of 3 | 1 | 0 | $25,767.14 | 164 | 579.0 | 0 |
| `k11110_2` | train | Fukuoka, Naha, Osaka | yes | yes | yes | yes | no | 3 | 3 | 3 of 3 | 3 of 3 | 2 | 0 | $26,124.57 | 162 | 573.0 | 2 |
| `k11110_3` | test | Bangkok, Dubai, Sacramento | yes | yes | yes | yes | no | 3 | 3 | 3 of 3 | 2 of 3 | 1 | 0 | $23,897.53 | 174 | 609.0 | 1 |
| `k11111_1` | train | Fukuoka, Naha, Osaka | yes | yes | yes | yes | yes | 3 | 3 | 3 of 3 | 3 of 3 | 2 | 2 | $26,058.97 | 169 | 594.0 | 1 |
| `k11111_2` | train | Fukuoka, Naha, Osaka | yes | yes | yes | yes | yes | 3 | 3 | 3 of 3 | 2 of 3 | 1 | 2 | $24,061.08 | 167 | 588.0 | 1 |
| `k11111_3` | test | Bangkok, Dubai, Sacramento | yes | yes | yes | yes | yes | 3 | 3 | 3 of 3 | 2 of 3 | 1 | 2 | $19,565.01 | 166 | 585.0 | 0 |

## Data changed per task

Hotels in no chain that a chain code is used on, put in a chain for that task only (`data_changes` in the task file; the shared `data/` is unchanged; rule in `BOOKING_LAYER_PLAN.md`, "New versions of 008–013 with rescoped codes").

| Task | Hotel | Chain (brand) |
|---|---|---|
| `k00100_1` | Naha#141 | Cobalt Stay (Cobalt Stay) |
| `k00100_1` | Naha#110 | Bunkhouse (Bunkhouse) |
| `k00100_1` | Naha#163 | Cobalt Stay (Cobalt Stay) |
| `k00100_1` | Naha#120 | Cobalt Stay (Cobalt Stay) |
| `k00100_1` | Naha#174 | Cobalt Stay (Cobalt Stay) |
| `k00100_2` | Fukuoka#132 | Oriel Suites (Oriel Suites) |
| `k00100_2` | Fukuoka#194 | Roadnest Inn (Roadnest Inn) |
| `k00100_2` | Fukuoka#71 | Roadnest Inn (Roadnest Inn) |
| `k00100_2` | Fukuoka#83 | Oriel Suites (Oriel Suites) |
| `k00100_2` | Fukuoka#100 | Oriel Suites (Oriel Suites) |
| `k00100_3` | Sapporo#109 | Cobalt Stay (Cobalt Stay) |
| `k00100_3` | Sapporo#88 | Quillon (Quillon Hotels) |
| `k00100_3` | Sapporo#22 | Cobalt Stay (Cobalt Stay) |
| `k00100_3` | Sapporo#181 | Cobalt Stay (Cobalt Stay) |
| `k00100_3` | Sapporo#179 | Quillon (Quillon Hotels) |
| `k00101_1` | Naha#135 | Wayfarer Inn (Wayfarer Inn) |
| `k00101_1` | Naha#104 | Cobalt Stay (Cobalt Stay) |
| `k00101_1` | Naha#39 | Cobalt Stay (Cobalt Stay) |
| `k00101_2` | Osaka#19 | Oriel Suites (Oriel Suites) |
| `k00101_2` | Osaka#21 | Corvina (Corvina Hotels) |
| `k00101_2` | Osaka#55 | Wayfarer Inn (Wayfarer Inn) |
| `k00101_3` | Dubai#103 | Halden (Halden Stay) |
| `k00110_1` | Osaka#19 | Kestrel (Kestrel Hotels) |
| `k00110_1` | Osaka#167 | Kestrel (Kestrel Basics) |
| `k00110_2` | Naha#26 | Halden (Halden Stay) |
| `k00110_2` | Naha#167 | Halden (Halden Stay) |
| `k00110_2` | Naha#42 | Halden (Halden Stay) |
| `k00110_2` | Naha#181 | Halden (Halden Stay) |
| `k00110_2` | Naha#133 | Halden (Halden Stay) |
| `k00110_3` | Singapore#127 | Halden (Halden Stay) |
| `k00110_3` | Singapore#60 | Halden (Halden Stay) |
| `k00110_3` | Singapore#130 | Halden (Halden Stay) |
| `k00110_3` | Singapore#140 | Halden (Halden Hotels) |
| `k00111_1` | Naha#92 | Oriel Suites (Oriel Suites) |
| `k00111_1` | Naha#135 | Wayfarer Inn (Wayfarer Inn) |
| `k00111_1` | Naha#79 | Wayfarer Inn (Wayfarer Inn) |
| `k00111_1` | Naha#34 | Oriel Suites (Oriel Suites) |
| `k00111_2` | Osaka#131 | Aurelia (Aurelia Express) |
| `k00111_2` | Osaka#152 | Aurelia (Aurelia Express) |
| `k00111_2` | Osaka#78 | Bunkhouse (Bunkhouse) |
| `k00111_2` | Osaka#111 | Aurelia (Aurelia Express) |
| `k00111_2` | Osaka#91 | Aurelia (Aurelia Express) |
| `k00111_3` | London#2 | Northstar (Northstar Lite) |
| `k00111_3` | London#13 | Northstar (Northstar Hotels) |
| `k00111_3` | London#146 | Northstar (Northstar Hotels) |
| `k01100_1` | Fukuoka#183 | Cobalt Stay (Cobalt Stay) |
| `k01100_1` | Fukuoka#88 | Cobalt Stay (Cobalt Stay) |
| `k01100_1` | Fukuoka#157 | Cobalt Stay (Cobalt Stay) |
| `k01100_1` | Fukuoka#194 | Palmera (Palmera Inn) |
| `k01100_2` | Fukuoka#88 | Oriel Suites (Oriel Suites) |
| `k01100_2` | Fukuoka#71 | Bunkhouse (Bunkhouse) |
| `k01100_3` | Dubai#27 | Halden (Halden Stay) |
| `k01100_3` | Dubai#3 | Halden (Halden Hotels) |
| `k01100_3` | Dubai#73 | Halden (Halden Hotels) |
| `k01101_1` | Osaka#146 | Aurelia (Aurelia Express) |
| `k01101_1` | Osaka#176 | Aurelia (Aurelia Express) |
| `k01101_2` | Osaka#3 | Bunkhouse (Bunkhouse) |
| `k01101_2` | Osaka#131 | Cobalt Stay (Cobalt Stay) |
| `k01101_2` | Osaka#167 | Wayfarer Inn (Wayfarer Inn) |
| `k01101_2` | Osaka#78 | Bunkhouse (Bunkhouse) |
| `k01101_3` | Sacramento#53 | Northstar (Northstar Lite) |
| `k01101_3` | Sacramento#34 | Pinegate (Pinegate Hotels) |
| `k01101_3` | Sacramento#128 | Northstar (Northstar Lite) |
| `k01110_1` | Osaka#23 | Aurelia (Aurelia Express) |
| `k01110_1` | Osaka#27 | Aurelia (Aurelia Hotels) |
| `k01110_2` | Naha#141 | Oriel Suites (Oriel Suites) |
| `k01110_2` | Naha#158 | Pinegate (Pinegate Hotels) |
| `k01110_3` | Bangkok#49 | Aurelia (Aurelia Express) |
| `k01110_3` | Bangkok#186 | Aurelia (Aurelia Express) |
| `k01110_3` | Bangkok#94 | Aurelia (Aurelia Express) |
| `k01111_1` | Osaka#3 | Bunkhouse (Bunkhouse) |
| `k01111_1` | Osaka#144 | Aurelia (Aurelia Express) |
| `k01111_1` | Osaka#146 | Aurelia (Aurelia Express) |
| `k01111_1` | Osaka#156 | Aurelia (Aurelia Express) |
| `k01111_2` | Osaka#3 | Roadnest Inn (Roadnest Inn) |
| `k01111_3` | Guangzhou#25 | Kestrel (Kestrel Hotels) |
| `k01111_3` | Guangzhou#177 | Aurelia (Aurelia Express) |
| `k01111_3` | Guangzhou#148 | Aurelia (Aurelia Grand) |
| `k10100_1` | Naha#12 | Halden (Halden Stay) |
| `k10100_1` | Naha#110 | Bunkhouse (Bunkhouse) |
| `k10100_2` | Fukuoka#71 | Bunkhouse (Bunkhouse) |
| `k10100_2` | Fukuoka#167 | Easyrest Inn (Easyrest Inn) |
| `k10100_2` | Fukuoka#88 | Lotus Lane (Lotus Lane Hotels) |
| `k10100_2` | Fukuoka#120 | Lotus Lane (Lotus Lane Hotels) |
| `k10100_3` | Phuket#177 | Saffron (Saffron Palace) |
| `k10100_3` | Phuket#135 | Saffron (Saffron Suites) |
| `k10100_3` | Phuket#24 | Saffron (Saffron Palace) |
| `k10100_3` | Phuket#39 | Saffron (Saffron Palace) |
| `k10101_1` | Naha#135 | Easyrest Inn (Easyrest Inn) |
| `k10101_1` | Naha#121 | Bunkhouse (Bunkhouse) |
| `k10101_2` | Fukuoka#183 | Palmera (Palmera Inn) |
| `k10101_2` | Fukuoka#134 | Palmera (Palmera Inn) |
| `k10101_2` | Fukuoka#192 | Palmera (Palmera Resorts) |
| `k10101_2` | Fukuoka#88 | Palmera (Palmera Inn) |
| `k10101_3` | London#11 | Northstar (Northstar Lite) |
| `k10101_3` | London#98 | Northstar (Northstar Lite) |
| `k10101_3` | London#2 | Northstar (Northstar Lite) |
| `k10110_1` | Naha#110 | Bunkhouse (Bunkhouse) |
| `k10110_1` | Naha#60 | Pinegate (Pinegate Hotels) |
| `k10110_1` | Naha#162 | Pinegate (Pinegate Hotels) |
| `k10110_1` | Naha#92 | Pinegate (Pinegate Hotels) |
| `k10110_2` | Osaka#179 | Corvina (Corvina Hotels) |
| `k10110_2` | Osaka#14 | Oriel Suites (Oriel Suites) |
| `k10110_2` | Osaka#43 | Easyrest Inn (Easyrest Inn) |
| `k10110_2` | Osaka#144 | Oriel Suites (Oriel Suites) |
| `k10110_3` | Guangzhou#48 | Cobalt Stay (Cobalt Stay) |
| `k10110_3` | Guangzhou#168 | Cobalt Stay (Cobalt Stay) |
| `k10110_3` | Guangzhou#141 | Cobalt Stay (Cobalt Stay) |
| `k10111_1` | Osaka#111 | Roadnest Inn (Roadnest Inn) |
| `k10111_1` | Osaka#142 | Oriel Suites (Oriel Suites) |
| `k10111_1` | Osaka#43 | Roadnest Inn (Roadnest Inn) |
| `k10111_1` | Osaka#144 | Oriel Suites (Oriel Suites) |
| `k10111_2` | Fukuoka#83 | Oriel Suites (Oriel Suites) |
| `k10111_2` | Fukuoka#171 | Oriel Suites (Oriel Suites) |
| `k10111_2` | Fukuoka#183 | Oriel Suites (Oriel Suites) |
| `k10111_2` | Fukuoka#194 | Easyrest Inn (Easyrest Inn) |
| `k10111_3` | Dubai#162 | Aurelia (Aurelia Hotels) |
| `k10111_3` | Dubai#96 | Aurelia (Aurelia Express) |
| `k11100_1` | Naha#141 | Aurelia (Aurelia Express) |
| `k11100_1` | Naha#163 | Aurelia (Aurelia Express) |
| `k11100_1` | Naha#79 | Bunkhouse (Bunkhouse) |
| `k11100_1` | Naha#110 | Bunkhouse (Bunkhouse) |
| `k11100_2` | Fukuoka#186 | Oriel Suites (Oriel Suites) |
| `k11100_2` | Fukuoka#7 | Oriel Suites (Oriel Suites) |
| `k11100_2` | Fukuoka#41 | Quillon (Quillon Hotels) |
| `k11100_2` | Fukuoka#80 | Bunkhouse (Bunkhouse) |
| `k11100_3` | Guangzhou#183 | Kestrel (Kestrel Basics) |
| `k11100_3` | Guangzhou#17 | Pinegate (Pinegate Hotels) |
| `k11100_3` | Guangzhou#177 | Pinegate (Pinegate Hotels) |
| `k11101_1` | Osaka#3 | Bunkhouse (Bunkhouse) |
| `k11101_1` | Osaka#144 | Oriel Suites (Oriel Suites) |
| `k11101_2` | Osaka#3 | Halden (Halden Stay) |
| `k11101_2` | Osaka#144 | Halden (Halden Stay) |
| `k11101_2` | Osaka#34 | Halden (Halden Hotels) |
| `k11101_3` | London#83 | Linden & Vale (Linden & Vale) |
| `k11101_3` | London#63 | Caravel Inn (Caravel Inn) |
| `k11101_3` | London#147 | Caravel Inn (Caravel Inn) |
| `k11110_1` | Fukuoka#79 | Cobalt Stay (Cobalt Stay) |
| `k11110_1` | Fukuoka#194 | Wayfarer Inn (Wayfarer Inn) |
| `k11110_1` | Fukuoka#160 | Cobalt Stay (Cobalt Stay) |
| `k11110_2` | Naha#126 | Aurelia (Aurelia Express) |
| `k11110_2` | Naha#163 | Aurelia (Aurelia Express) |
| `k11110_2` | Naha#41 | Aurelia (Aurelia Express) |
| `k11110_2` | Naha#135 | Aurelia (Aurelia Express) |
| `k11110_3` | Dubai#173 | Quillon (Quillon Hotels) |
| `k11110_3` | Dubai#96 | Oriel Suites (Oriel Suites) |
| `k11111_1` | Naha#22 | Oriel Suites (Oriel Suites) |
| `k11111_1` | Naha#95 | Wayfarer Inn (Wayfarer Inn) |
| `k11111_1` | Naha#158 | Pinegate (Pinegate Hotels) |
| `k11111_2` | Fukuoka#160 | Aurelia (Aurelia Express) |
| `k11111_2` | Fukuoka#194 | Aurelia (Aurelia Express) |
| `k11111_2` | Fukuoka#183 | Aurelia (Aurelia Express) |
| `k11111_3` | Bangkok#41 | Aurelia (Aurelia Express) |
| `k11111_3` | Bangkok#94 | Aurelia (Aurelia Express) |
| `k11111_3` | Bangkok#19 | Aurelia (Aurelia Express) |
