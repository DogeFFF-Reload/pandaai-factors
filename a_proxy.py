"""比赛 A 分代理：从本地保存的 factor_run 原始结果里读 IC / RankIC 序列，不调用 CLI、不花算力。

S_A = |RankIC 均值| × |IC 均值 / IC 样本标准差| × 方向胜率（IC 超过 ±0.02 的比例）
满分门槛是池内平均 S_A 达到 0.08（rawA / 0.08，封顶 1）。

CLI 的 IC 序列图本身就是每 5 个交易日一个点（5 年约 242 个），与 5 日调仓的统一调仓日一致。
结果只是代理：平台还会做 1%-99% 去极值和 Z-score，并剔除 ST / 停牌 / 一字板。

用法：python a_proxy.py            打印全部已完成候选的 A 代理排名
"""

import json
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def series(chart):
    """取图表里第一条 y 序列（逐期 IC），丢掉空值。"""
    ys = chart["y"][0]["data"]
    return [float(v) for v in ys if v not in (None, "", "nan", "NaN")]


def analysis_of(raw_path):
    """factor_run 把分析放在 results.factor_analysis；免费补取的 factor_result 放在顶层。"""
    payload = json.loads(raw_path.read_text(encoding="utf-8"))
    return (payload.get("results") or {}).get("factor_analysis") or payload.get("factor_analysis") or payload


def score(raw_path):
    fa = analysis_of(raw_path)
    ric = series(fa["query_rank_ic_sequence_chart"])
    # CLI 0.1.7 有时 IC（Pearson）序列图返回 null，只剩 RankIC 序列。
    # 这时用 RankIC 序列代替算 ICIR 和胜率，并在结果里标星号——不是严格口径。
    proxy = not fa.get("query_ic_sequence_chart")
    ic = ric if proxy else series(fa["query_ic_sequence_chart"])
    mean_ic = statistics.fmean(ic)
    icir = mean_ic / statistics.stdev(ic)
    sign = 1 if mean_ic > 0 else -1
    win = sum(1 for v in ic if v * sign > 0.02) / len(ic)
    rank_ic = statistics.fmean(ric)
    return {
        "n": len(ic),
        "rank_ic": rank_ic,
        "icir": icir,
        "win": win,
        "s_a": abs(rank_ic) * abs(icir) * win,
        "ic": ic,
        "proxy": proxy,
    }


def main():
    rows = []
    for state in sorted(HERE.glob("*.txt.state.json")):
        batch = state.name.removesuffix(".txt.state.json")
        for name, entry in json.loads(state.read_text(encoding="utf-8")).items():
            run_id = entry.get("run_id")
            if not run_id:
                continue
            # 运行详情获取失败时，batch.py 会把免费补取的结果另存为 <run_id>.result.json，优先用它
            folder = HERE / f"{batch}.results"
            raw = folder / f"{run_id}.result.json"
            if not raw.exists():
                raw = folder / f"{run_id}.json"
            if not raw.exists():
                continue
            try:
                rows.append((batch, name, score(raw)))
            except (KeyError, TypeError, statistics.StatisticsError) as exc:
                print(f"skip {batch}/{name}: {exc}", file=sys.stderr)

    rows.sort(key=lambda r: -r[2]["s_a"])
    print(f"{'batch':<12}{'name':<6}{'n':>5}{'RankIC':>9}{'ICIR':>8}{'win':>7}{'S_A':>9}{'S_A/0.08':>10}")
    for batch, name, s in rows:
        print(f"{batch:<12}{name:<6}{s['n']:>5}{s['rank_ic']:>9.4f}{s['icir']:>8.3f}"
              f"{s['win']:>7.2f}{s['s_a']:>9.4f}{s['s_a'] / 0.08:>10.2f}{'  *' if s['proxy'] else ''}")
    print("\n* IC 序列缺失，ICIR 和胜率用 RankIC 序列代替（偏乐观，仅供参考）")


if __name__ == "__main__":
    main()
