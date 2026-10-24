# PandaAI Factor Research Report

- Candidates: 6; completed: 6; failed: 0
- Settings: 5-day rebalance, 10 groups, 0.30% one-way cost
- Multiple-testing reference: p < 0.0026
- `long_sharpe`, drawdown, and monthly win rate are direction-selected single-factor diagnostics, not official pool-level C metrics.
- Full CLI payloads are retained at the `raw_result` paths in the CSV.

| name | direction | rank_ic | ic_ir | long_excess_pct | turnover_pct | annual_cost_pct | net_excess_pct | long_sharpe | long_max_drawdown_pct | long_monthly_win_rate_pct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| G12 | 0 | -0.0439 | -0.1309 | 25.01% | 5.95% | 1.80% | 23.21% | 1.0505 | 47.38% | 65.57% |
| G05 | 0 | -0.0515 | -0.2676 | 8.41% | 20.88% | 6.31% | 2.10% | 0.6390 | 29.78% | 62.07% |
| G13 | 1 | 0.0974 | 0.2939 | 12.46% | 34.77% | 10.51% | 1.95% | 0.9639 | 24.03% | 67.21% |
| G07 | 0 | -0.0640 | -0.1497 | 5.12% | 13.76% | 4.16% | 0.96% | 0.8183 | 19.72% | 65.57% |
| G08 | 0 | -0.0382 | -0.2274 | 6.95% | 23.66% | 7.15% | -0.20% | 0.6278 | 30.63% | 60.66% |
| G06 | 0 | -0.0436 | -0.2029 | 5.42% | 37.65% | 11.39% | -5.97% | 0.6041 | 32.89% | 60.66% |
