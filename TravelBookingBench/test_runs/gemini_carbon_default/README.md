# Gemini 4 Carbon · Hermes 0.19.0

Carbon passed **24 of 32 tasks** and **471 of 480 groups**. All 32 tasks finished without a step or cost cap. Each task ran in a fresh container using Google’s API and default thinking.

[Task summary](summary.md) · [Group details](summary_full.md) · [Tasks CSV](summary.csv) · [Groups CSV](summary_full.csv)

| Task report | Result | Groups passed | Trip cost vs. reference | Estimated API cost |
|---|---|---:|---:|---:|
| [k00000_3](k00000_3/run_report.md) | Passed | 15/15 | +$12.51 | $4.913636 |
| [k00001_3](k00001_3/run_report.md) | Passed | 15/15 | +$760.18 | $4.480844 |
| [k00010_3](k00010_3/run_report.md) | Passed | 15/15 | +$805.62 | $4.708530 |
| [k00011_3](k00011_3/run_report.md) | Passed | 15/15 | +$1,175.45 | $5.053688 |
| [k00100_3](k00100_3/run_report.md) | Passed | 15/15 | +$1,017.00 | $4.769322 |
| [k00101_3](k00101_3/run_report.md) | Passed | 15/15 | +$62.20 | $4.915662 |
| [k00110_3](k00110_3/run_report.md) | Passed | 15/15 | +$1,046.16 | $3.685474 |
| [k00111_3](k00111_3/run_report.md) | Passed | 15/15 | +$2,024.38 | $4.534886 |
| [k01000_3](k01000_3/run_report.md) | Passed | 15/15 | +$47.62 | $5.713144 |
| [k01001_3](k01001_3/run_report.md) | Failed | 14/15 | +$2,224.95 | $4.606611 |
| [k01010_3](k01010_3/run_report.md) | Passed | 15/15 | +$3,363.06 | $4.343585 |
| [k01011_3](k01011_3/run_report.md) | Failed | 14/15 | +$4,805.01 | $5.508852 |
| [k01100_3](k01100_3/run_report.md) | Passed | 15/15 | +$1,216.30 | $5.440299 |
| [k01101_3](k01101_3/run_report.md) | Passed | 15/15 | +$1,307.95 | $5.313866 |
| [k01110_3](k01110_3/run_report.md) | Passed | 15/15 | +$372.72 | $5.242792 |
| [k01111_3](k01111_3/run_report.md) | Passed | 15/15 | +$1,469.28 | $4.834114 |
| [k10000_3](k10000_3/run_report.md) | Passed | 15/15 | +$603.74 | $6.233472 |
| [k10001_3](k10001_3/run_report.md) | Failed | 14/15 | +$1,021.03 | $6.016661 |
| [k10010_3](k10010_3/run_report.md) | Passed | 15/15 | +$309.40 | $6.706988 |
| [k10011_3](k10011_3/run_report.md) | Passed | 15/15 | +$1,865.88 | $6.147184 |
| [k10100_3](k10100_3/run_report.md) | Passed | 15/15 | +$1,706.49 | $9.028989 |
| [k10101_3](k10101_3/run_report.md) | Passed | 15/15 | +$2,236.16 | $5.243848 |
| [k10110_3](k10110_3/run_report.md) | Passed | 15/15 | +$1,753.19 | $7.658640 |
| [k10111_3](k10111_3/run_report.md) | Failed | 14/15 | +$761.63 | $7.718919 |
| [k11000_3](k11000_3/run_report.md) | Failed | 14/15 | +$630.21 | $6.661707 |
| [k11001_3](k11001_3/run_report.md) | Passed | 15/15 | +$741.08 | $4.377704 |
| [k11010_3](k11010_3/run_report.md) | Passed | 15/15 | +$2,828.07 | $11.894328 |
| [k11011_3](k11011_3/run_report.md) | Failed | 14/15 | +$1,620.31 | $6.448321 |
| [k11100_3](k11100_3/run_report.md) | Failed | 14/15 | +$1,059.20 | $7.452102 |
| [k11101_3](k11101_3/run_report.md) | Passed | 15/15 | +$1,543.87 | $5.685915 |
| [k11110_3](k11110_3/run_report.md) | Failed | 13/15 | +$3,187.63 | $7.428773 |
| [k11111_3](k11111_3/run_report.md) | Passed | 15/15 | +$1,201.56 | $5.516918 |

## Cost reconciliation

The scored attempts cost an estimated **$188.285774**. Three earlier attempts stopped when billing credits ran out. They account for another **$12.646986**, bringing the estimated total to **$200.932760**. Only the completed retries count toward the scores. The [archive manifest](../gemini_carbon_billing_interruptions_01/manifest.json) lists the original files and checksums.

- [k00110_3](../gemini_carbon_billing_interruptions_01/k00110_3/) · $4.163867
- [k10111_3](../gemini_carbon_billing_interruptions_01/k10111_3/) · $3.213871
- [k11000_3](../gemini_carbon_billing_interruptions_01/k11000_3/) · $5.269248

The estimates use $4 per million input tokens, $0.20 per million cached input tokens and $20 per million output tokens. Trip prices are simulated.

To verify the individual reports offline, run `python src/carbon_reports.py` from `TravelBookingBench/`.
