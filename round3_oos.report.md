# PandaAI Factor Research Report

- Candidates: 2; completed: 2; failed: 0
- Settings: 5-day rebalance, 10 groups, 0.30% one-way cost
- Multiple-testing reference: p < 0.0021
- `long_sharpe`, drawdown, and monthly win rate are direction-selected single-factor diagnostics, not official pool-level C metrics.
- Full CLI payloads are retained at the `raw_result` paths in the CSV.

| name | direction | rank_ic | ic_ir | long_excess_pct | turnover_pct | annual_cost_pct | net_excess_pct | long_sharpe | long_max_drawdown_pct | long_monthly_win_rate_pct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P1 | 1 | 0.0657 | 0.2473 | 1.72% | 21.69% | 6.56% | -4.84% | 0.3013 | 41.15% | 56.67% |
| P2 | 1 | 0.0625 | 0.1977 | -0.45% | 19.37% | 5.86% | -6.31% | 0.1969 | 39.37% | 51.67% |
