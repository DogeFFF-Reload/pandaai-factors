# PandaAI Factor Research Report

- Candidates: 11; completed: 11; failed: 0
- Settings: 5-day rebalance, 10 groups, 0.30% one-way cost
- Multiple-testing reference: p < 0.0045
- `long_sharpe`, drawdown, and monthly win rate are direction-selected single-factor diagnostics, not official pool-level C metrics.
- Full CLI payloads are retained at the `raw_result` paths in the CSV.

| name | direction | rank_ic | ic_ir | long_excess_pct | turnover_pct | annual_cost_pct | net_excess_pct | long_sharpe | long_max_drawdown_pct | long_monthly_win_rate_pct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F04 | 1 | 0.0482 | 0.2996 | 16.35% | 31.14% | 9.42% | 6.93% | 0.8752 | 39.67% | 65.57% |
| F11 | 1 | 0.0573 | 0.1253 | 4.23% | 4.09% | 1.24% | 2.99% | 0.6772 | 18.80% | 62.30% |
| F05 | 0 | -0.0503 | -0.3477 | 9.06% | 44.95% | 13.59% | -4.53% | 0.6518 | 37.65% | 60.66% |
| F07 | 0 | -0.0754 | -0.2332 | 3.66% | 35.13% | 10.62% | -6.96% | 0.6604 | 21.07% | 60.66% |
| F06 | 0 | -0.0531 | -0.3013 | 8.37% | 50.71% | 15.33% | -6.96% | 0.6883 | 34.43% | 63.93% |
| F03 | 0 | -0.0755 | -0.1779 | -0.13% | 25.68% | 7.77% | -7.90% | 0.5719 | 20.51% | 59.02% |
| F08 | 0 | -0.0339 | -0.2394 | 6.59% | 49.39% | 14.94% | -8.35% | 0.6129 | 26.91% | 57.38% |
| F10 | 0 | -0.0718 | -0.1337 | -0.65% | 26.17% | 7.91% | -8.56% | 0.4924 | 21.16% | 60.66% |
| F02 | 1 | -0.0097 | -0.0273 | -7.08% | 14.71% | 4.45% | -11.53% | 0.1502 | 53.50% | 48.08% |
| F09 | 0 | 0.0218 | 0.1552 | -15.86% | 34.62% | 10.47% | -26.33% | -0.2311 | 70.04% | 52.46% |
| F01 | 0 | -0.0203 | -0.1720 | -6.10% | 86.37% | 26.12% | -32.22% | 0.0862 | 57.36% | 59.02% |
