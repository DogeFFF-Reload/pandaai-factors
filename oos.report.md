# PandaAI Factor Research Report

- Candidates: 2; completed: 2; failed: 0
- Settings: 5-day rebalance, 10 groups, 0.30% one-way cost
- Multiple-testing reference: p < 0.0026
- `long_sharpe`, drawdown, and monthly win rate are direction-selected single-factor diagnostics, not official pool-level C metrics.
- Full CLI payloads are retained at the `raw_result` paths in the CSV.

| name | direction | rank_ic | ic_ir | long_excess_pct | turnover_pct | annual_cost_pct | net_excess_pct | long_sharpe | long_max_drawdown_pct | long_monthly_win_rate_pct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| O11 | 1 | 0.0308 | 0.0811 | 2.05% | 4.60% | 1.39% | 0.66% | 0.2437 | 38.87% | 52.63% |
| O04 | 1 | 0.0231 | 0.1397 | 4.70% | 29.30% | 8.86% | -4.16% | 0.3558 | 44.05% | 61.67% |
