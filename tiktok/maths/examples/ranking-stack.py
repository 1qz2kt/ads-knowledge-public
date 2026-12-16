#!/usr/bin/env python3
"""Worked numbers for tiktok/maths/ranking-stack.md (roadmap card T-13), Python standard library only.

    python3 -I tiktok/maths/examples/ranking-stack.py --print
    python3 -I tiktok/maths/examples/ranking-stack.py --write [page]   # put the computed values into the page
    python3 -I tiktok/maths/examples/ranking-stack.py --check [page]   # exit 1 if the page differs from the script

The page marks computed values as <!--c:KEY-->value<!--/c--> and computed tables as <!--table:KEY--> ... <!--/table-->.

Inputs come in two kinds. Published inputs are numbers a ByteDance paper reports (the paper is named beside each).
Illustrative inputs are plain round numbers, not benchmarks and not TikTok data; no paper gives them.
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_PAGE = os.path.join(os.path.dirname(HERE), "ranking-stack.md")

# ---- illustrative inputs (round numbers, not benchmarks) ---------------------------------------------------------
POOL, K1, K2 = 20_000_000, 4_000, 400          # ads in, after retrieval, after early ranking (no paper gives these)
COST = (1, 50, 1_000)                          # compute units per ad at retrieval, early ranking, final ranking
BASE_AUCS = (0.70, 0.75, 0.80)                 # a model's AUC before the change
BASE_VALUE = 10_000                            # units of "advertiser value" before the change

# ---- published inputs --------------------------------------------------------------------------------------------
ADS_REL_AUC = (("DIN", 0.20), ("MHA", 0.12), ("CAN", 0.14))     # Adaptive Domain Scaling (SIGIR 2025), relative AUC gain in % (AUC minus 0.5)
GAINS = (  # (paper, system the paper names, metric, reported relative change in %)
    ("Adaptive Domain Scaling", "Douyin Advertisement Platform", "ADVV", 1.00),
    ("RankMixer", "an unnamed advertising scenario at Douyin", "ADVV", 3.90),
    ("GEAR", "Douyin Ads platform", "ADVV", 0.658),
    ("GEAR", "Douyin Ads platform", "ADSS", 0.563),
    ("TokenMixer-Large", "Douyin feed advertising", "ADSS", 2.0),
)
RM = dict(p0=15.8e6, p1=1.1e9, f0=107.0, f1=2106.0, fp0=6.8, fp1=1.9, mfu0=4.47, mfu1=44.57, l0=14.5, l1=14.3, fprinted=20.7)  # RankMixer Table 6
DR_BRUTE_MS, DR_MS = 1.064, 0.266               # Deep Retrieval, Amazon Books, ms per instance
SUMMA = (("Hit@10", 4.6, 6.5), ("Hit@100", 18.0, 22.0), ("Relevance AUC", 0.90, 0.96))  # SUMMA Tables 6 and 7
SUMMA_REV, SUMMA_TASKS = 1.5, (0.5, 1.0)        # online ad revenue, and the retrieval and relevance-ranking rows of its Table 8
UG = (("Hongguo feed", 11.5), ("Chuanshanjia Ads", 12.7), ("Qianchuan Ads", 22.0))  # UG-Sep serving latency cuts, %
ADS_TRAIN = (41.3, 42.8)                        # ADS: training hours before and after on Douyin Ads


def num(x, d=0):
    return f"{x:,.{d}f}".replace("-", "−")


def pct(x, d=1):
    return f"{x:.{d}f}%".replace("-", "−")


def spct(x, d=1):
    s = pct(x, d)
    return s if s.startswith("−") else "+" + s


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(out)


def compute():
    V, T = {}, {}
    # --- funnel and cost
    V["pool"], V["k1"], V["k2"] = num(POOL), num(K1), num(K2)
    V["cut1"], V["cut2"], V["cut3"] = num(POOL / K1), num(K1 / K2), num(K2 / 1)
    V["share_out"] = f"{100 * 1 / POOL:.6f}%"
    rows = []
    one = POOL * COST[2]
    two = POOL * COST[0] + K1 * COST[2]
    three = POOL * COST[0] + K1 * COST[1] + K2 * COST[2]
    rows.append(["One stage: the heaviest model scores every ad", f"{num(POOL)} × {num(COST[2])}", num(one), "1"])
    rows.append(["Two stages: cheap on all, heavy on the survivors",
                 f"{num(POOL)} × {num(COST[0])} + {num(K1)} × {num(COST[2])}", num(two), num(one / two)])
    rows.append(["Three stages: cheap, then middle, then heavy",
                 f"{num(POOL)} × {num(COST[0])} + {num(K1)} × {num(COST[1])} + {num(K2)} × {num(COST[2])}", num(three), num(one / three)])
    T["cost"] = table(["Design", "Sum", "Compute units per request", "Times cheaper than one stage"], rows)
    V["after2"], V["after3"] = num(K1 * COST[2]), num(K1 * COST[1] + K2 * COST[2])
    V["after_ratio"] = num((K1 * COST[2]) / (K1 * COST[1] + K2 * COST[2]), 1)
    # --- relative AUC (the ADS paper's measure: AUC minus 0.5)
    rows = []
    for a in BASE_AUCS:
        for name, g in ADS_REL_AUC[:1]:
            new = 0.5 + (a - 0.5) * (1 + g / 100)
            rows.append([f"{a:.2f}", spct(g, 2), f"{new:.4f}", f"{new - a:.4f}", f"{(new - a) * 100:.2f}"])
    T["relauc"] = table(["Base AUC (illustrative)", "Relative gain, measured from 0.5", "New AUC", "Raw AUC change", "Raw change in percentage points"], rows)
    V["rel_can"], V["rel_mha"], V["rel_din"] = pct(ADS_REL_AUC[2][1], 2), pct(ADS_REL_AUC[1][1], 2), pct(ADS_REL_AUC[0][1], 2)
    naive = 0.75 * 1.002
    V["naive"] = f"{naive:.4f}"
    V["naive_gap"] = f"{(naive - (0.5 + 0.25 * 1.002)):.4f}"
    # --- reported gains applied to an illustrative base
    rows = []
    for paper, system, metric, g in GAINS:
        rows.append([paper, system, metric, spct(g, 3).rstrip("0").rstrip(".") + "%" if False else spct(g, 3 if g < 1 else 2),
                     num(BASE_VALUE * (1 + g / 100), 1 if g < 1 else 0)])
    T["gains"] = table(["Paper", "System the paper names", "Metric", "Reported relative change", f"{num(BASE_VALUE)} units would become"], rows)
    # --- scale and hardware use (RankMixer Table 6)
    rows = [
        ["Parameters", "15.8 million", "1.1 billion", f"{RM['p1'] / RM['p0']:.1f} times", "Paper's printed ratio: 70"],
        ["Floating-point operations per request (FLOPs)", "107 G", "2,106 G", f"{RM['f1'] / RM['f0']:.1f} times", f"Paper's printed ratio: {RM['fprinted']}"],
        ["FLOPs per parameter (G per million)", "6.8", "1.9", f"{RM['fp0'] / RM['fp1']:.1f} times lower", "Paper's printed ratio: 3.6 times lower"],
        ["Hardware use (MFU)", "4.47%", "44.57%", f"{RM['mfu1'] / RM['mfu0']:.1f} times", "Paper's printed ratio: 10"],
        ["Latency", "14.5 ms", "14.3 ms", spct(100 * (RM["l1"] / RM["l0"] - 1), 1), "Paper prints no ratio"],
    ]
    T["scale"] = table(["Quantity", "Production model before", "RankMixer-1B", "Ratio we compute", "Note"], rows)
    V["flop_gap"] = f"{RM['fprinted'] - RM['f1'] / RM['f0']:.1f}"
    # --- speed-ups and relative gains from other papers
    rows = [
        ["Deep Retrieval", "Time per instance, Amazon Books (public data)", f"{DR_BRUTE_MS} ms brute force", f"{DR_MS} ms", f"{DR_BRUTE_MS / DR_MS:.1f} times faster"],
    ]
    for name, a, b in SUMMA:
        d = 2 if a < 1 else 1
        rows.append(["SUMMA", f"{name} (offline test set)", f"{a:.{d}f}{'' if a < 1 else '%'} embedding baseline", f"{b:.{d}f}{'' if a < 1 else '%'}",
                     f"{spct(100 * (b / a - 1), 1)} relative"])
    for name, g in UG:
        rows.append(["UG-Sep", f"Serving latency, {name}", "100% of its old latency", f"{100 - g:.1f}%", f"{pct(g, 1)} lower"])
    T["speed"] = table(["Paper", "Quantity", "Before or baseline", "After", "Change we compute"], rows)
    V["ads_train"] = spct(100 * (ADS_TRAIN[1] / ADS_TRAIN[0] - 1), 1)
    V["summa_sum"] = pct(sum(SUMMA_TASKS), 1)
    V["summa_rev"] = pct(SUMMA_REV, 1)
    return V, T


INLINE = re.compile(r"<!--c:([a-z0-9_]+)-->(.*?)<!--/c-->", re.S)
BLOCK = re.compile(r"(<!--table:([a-z0-9_]+)-->\n)(.*?)(\n<!--/table-->)", re.S)


def fill(text, V, T):
    text = INLINE.sub(lambda m: f"<!--c:{m.group(1)}-->{V[m.group(1)]}<!--/c-->", text)
    return BLOCK.sub(lambda m: m.group(1) + T[m.group(2)] + m.group(4), text)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--print", action="store_true")
    ap.add_argument("--check", nargs="?", const=DEFAULT_PAGE, metavar="PAGE")
    ap.add_argument("--write", nargs="?", const=DEFAULT_PAGE, metavar="PAGE")
    o = ap.parse_args()
    if not (o.print or o.check or o.write):
        ap.print_help()
        return 0
    V, T = compute()
    if o.print:
        for k, v in V.items():
            print(f"{k} = {v}")
        for k, v in T.items():
            print(f"\n[{k}]\n{v}")
    if o.write:
        path = os.path.abspath(o.write)
        text = open(path, encoding="utf-8").read()
        new = fill(text, V, T)
        if new != text:
            open(path, "w", encoding="utf-8").write(new)
            print(f"wrote {path}")
        else:
            print("page already up to date")
    if o.check:
        text = open(os.path.abspath(o.check), encoding="utf-8").read()
        keys = {m.group(1) for m in INLINE.finditer(text)} | {m.group(2) for m in BLOCK.finditer(text)}
        missing = sorted(k for k in keys if k not in V and k not in T)
        if missing:
            print("page uses keys the script does not compute:", ", ".join(missing))
            return 1
        n = len(INLINE.findall(text)) + len(BLOCK.findall(text))
        if n < 3:
            print("page marks fewer than 3 computed values")
            return 1
        if fill(text, V, T) != text:
            for m in INLINE.finditer(text):
                if V[m.group(1)] != m.group(2):
                    print(f"c:{m.group(1)}: page has {m.group(2)!r}, script computes {V[m.group(1)]!r}")
            for m in BLOCK.finditer(text):
                if T[m.group(2)] != m.group(3):
                    print(f"table:{m.group(2)}: page differs from the script's table")
            return 1
        print(f"check passed: {n} computed values match")
    return 0


if __name__ == "__main__":
    sys.exit(main())
