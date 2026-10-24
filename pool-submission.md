# PandaAI factor pool: what to submit and how

Prepared 2026-10-18. You submit this yourself on the PandaAI website. Nothing here has been
submitted.

## The pool: 6 factors

All six already exist on your account. They were created through `pandaai-cli`, which makes each
one a **workflow** (工作流) on the platform, so they should appear when the pool page asks you to
pick workflows.

| # | Platform name | Factor id | Formula | Direction | Idea |
|---|---|---|---|---|---|
| 1 | `p2-G05` | `6ad478d1812a2a13b96475a2` | `MA(TURNOVER,20)/MA(TURNOVER,120)` | 反向 (lower is better) | Stocks whose turnover suddenly jumps are over-hyped and lag afterwards |
| 2 | `p2-G07` | `6ad479d96ee632ca3f97d603` | `TS_MAX(RETURNS(CLOSE,1),60)` | 反向 | "Lottery" stocks with a huge single-day gain are overpriced |
| 3 | `p2-G08` | `6ad47a5d6ee632ca3f97d61f` | `TS_SKEW(RETURNS(CLOSE,1),60)` | 反向 | Stocks with right-skewed returns are overpriced |
| 4 | `p1-F03` | `6ad472fd812a2a13b96474c9` | `STD(RETURNS(CLOSE,1),20)` | 反向 | Low-volatility stocks do better; mainly flags losers |
| 5 | `p1-F11` | `6ad4776245ce44aed9d184a8` | `BOOK_TO_MARKET_RATIO_LF` | 正向 (higher is better) | Cheap stocks (high book-to-market) do better |
| 6 | `p1-F04` | `6ad47369cd820fa2a40ab233` | `MA(ABS(RETURNS(CLOSE,1))/AMOUNT,20)` | 正向 | Illiquid stocks earn a premium; mostly a small-cap bet |

All six were created with: 5-day rebalance, 10 groups, stock pool 沪深全A, backtest 2021-10-18 to
2026-10-16. The directions were set when they were created, so you shouldn't need to change them.
But **check each one shows the direction in the table** before adding it, because the platform
scores reversed factors by that setting.

### Why 6 and not 5

The pool stops scoring for the month if it has fewer than 5 valid factors. With 6, one factor can
be dropped or ruled invalid without freezing your points.

### How they tested (2021–2026, 5-day rebalance, 0.3% cost per side)

| Factor | Rank IC | p-value | Turnover | Top 10% vs market | After costs | Opposite 10% vs market |
|---|---|---|---|---|---|---|
| G05 | −0.052 | 0.0001 | 21% | +8.4% | +2.1% | −20.5% |
| G07 | −0.064 | 0.0206 | 14% | +5.1% | +1.0% | −10.0% |
| G08 | −0.038 | 0.0005 | 24% | +7.0% | −0.2% | −9.4% |
| F03 | −0.076 | 0.0061 | 26% | −0.1% | −7.9% | −25.2% |
| F11 | +0.057 | 0.0525 | 4% | +4.2% | +3.0% | −16.4% |
| F04 | +0.048 | 0.0000 | 31% | +16.4% | +6.9% | −12.5% |

"Top 10%" means the end the factor buys (the low end for 反向 factors); "opposite 10%" is the end it avoids. Negative IC is expected
for 反向 factors.

### What to expect

- **Score A (20%, history):** should be decent, because every factor's ranking signal (IC) is
  statistically real. New pools are capped at 0.7 on this part for the first 6 months.
- **Score B (35%, after you submit):** unknown until it happens; it only counts results after the
  pool goes live.
- **Score C (45%, buying the combined top 10%):** likely the weak spot. In our tests the combined
  factor's top 10% roughly broke even after trading costs, and its return relied heavily on small
  caps. A small-cap crash would hurt the whole pool at once.
- These are backtests of the past five years, not predictions, and not investment advice.

## Step by step

### Before you start

1. **Real-name verification.** The rules require phone + ID-card verification (实名认证) before you
   can formally compete. If the site asks, complete it first.
2. **Pick a time before 19:00.** Submissions before 19:00 count for that day; later ones count
   for the next trading day.
3. **Change your password** at <https://www.pandaaiquant.com/personalcenter?id=1>, since it was
   posted in a chat earlier. Afterwards, log the CLI in again with the new password.

### Create the pool

4. Open <https://www.pandaaiquant.com/factorhub/fourthFactorCompetition/> and log in.
5. Click **我的因子池** (My factor pool) in the top menu.
6. Create a new pool (创建因子池). You can only have **one** official pool, so do this once.
7. **Set the rebalance cycle (调仓周期) to 5 trading days.** Every test we ran used 5 days.
   This cannot be changed after the pool is submitted.

### Add the factors

8. Add the six workflows from the table: `p2-G05`, `p2-G07`, `p2-G08`, `p1-F03`, `p1-F11`,
   `p1-F04`. If the list is long, match by name or by the factor id.
9. For each one, check that the direction matches the table: 反向 for G05, G07, G08 and F03;
   正向 for F11 and F04.
10. While the pool is still being built (建池期), you can add and remove factors freely.

### Submit

11. Check that the pool shows **6 factors** and a **5-day** cycle, then submit the pool (提交因子池).
12. The pool becomes active. The first month counts as month 1, and points settle at the end of
    each month.

### After submitting

- **Adding** factors: allowed at any time. A new factor joins the combination at the next
  rebalance day.
- **Changing or deleting** factors: only on the **1st–3rd of each month** (因子删改窗口).
- Editing a factor's formula restarts its after-submission (B) history; renaming it does not.
- The pool page shows an estimated score (预估分) that moves daily; only the month-end
  settlement counts.

## If something doesn't match

The pool-page screens weren't visible without logging in, so the button names in steps 5–11 come
from the official rules page rather than the live screen. If the page looks different, the
constraints still apply: one pool, a 5-day cycle that can't be changed later, at least 5 valid
factors, and directions set per factor.

Full research record: [registry.md](registry.md).
