# PandaAI Factor Research Report

- Candidates: 6; completed: 4; failed: 2
- Settings: 5-day rebalance, 10 groups, 0.30% one-way cost
- Multiple-testing reference: p < 0.0017
- `long_sharpe`, drawdown, and monthly win rate are direction-selected single-factor diagnostics, not official pool-level C metrics.
- Full CLI payloads are retained at the `raw_result` paths in the CSV.

| name | direction | rank_ic | ic_ir | long_excess_pct | turnover_pct | annual_cost_pct | net_excess_pct | long_sharpe | long_max_drawdown_pct | long_monthly_win_rate_pct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Q5 | 1 | -0.0063 | -0.0710 | -3.66% | 2.94% | 0.89% | -4.55% | 0.2070 | 53.01% | 54.10% |
| Q2 | 1 | -0.0075 | -0.0918 | -4.92% | 0.79% | 0.24% | -5.16% | 0.1732 | 38.54% | 55.74% |
| Q4 | 1 | -0.0036 | -0.0453 | -4.27% | 3.80% | 1.15% | -5.42% | 0.1611 | 42.57% | 52.46% |
| Q1 | 1 | -0.0043 | -0.1186 | -11.58% | 1.78% | 0.54% | -12.12% | -0.1061 | 51.51% | 45.90% |

## Failures

- `Q3`: run: 因子分析执行失败（无详细错误信息）
- `Q6`: run: 因子分析执行失败（无详细错误信息）
