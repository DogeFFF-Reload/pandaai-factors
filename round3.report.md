# PandaAI Factor Research Report

- Candidates: 2; completed: 2; failed: 0
- Settings: 5-day rebalance, 10 groups, 0.30% one-way cost
- Multiple-testing reference: p < 0.0021
- `long_sharpe`, drawdown, and monthly win rate are direction-selected single-factor diagnostics, not official pool-level C metrics.
- Full CLI payloads are retained at the `raw_result` paths in the CSV.

| name | direction | rank_ic | ic_ir | long_excess_pct | turnover_pct | annual_cost_pct | net_excess_pct | long_sharpe | long_max_drawdown_pct | long_monthly_win_rate_pct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | 1 | 0.0781 | 0.1988 | 3.61% | 19.84% | 6.00% | -2.39% | 0.6622 | 20.82% | 62.30% |
| H2 | 1 | 0.0633 | 0.1125 | -1.09% | 16.95% | 5.13% | -6.22% | 0.4693 | 20.36% | 55.74% |
