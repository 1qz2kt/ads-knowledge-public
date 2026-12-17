#!/usr/bin/env python3
"""Worked numbers for google/maths/ranking-stack.md (roadmap card G-07), Python standard library only.

    python3 -I google/maths/examples/ranking-stack.py --print
    python3 -I google/maths/examples/ranking-stack.py --write [page]   # put the computed values into the page
    python3 -I google/maths/examples/ranking-stack.py --check [page]   # exit 1 if the page differs from the script

The page marks computed values as <!--c:KEY-->value<!--/c--> and computed tables as <!--table:KEY--> ... <!--/table-->.

Inputs come in two kinds. Published inputs are numbers a Google paper or post reports (the source is named beside each).
Illustrative inputs are plain round numbers, not benchmarks and not Google data; no source gives them.
"""
import argparse
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_PAGE = os.path.join(os.path.dirname(HERE), "ranking-stack.md")

# ---- published inputs --------------------------------------------------------------------------------------------
YARN = (15.3, 10.4)                 # Anil et al. 2022: example estimated click-through rates, in %, for two ads on one query
PER_COORD_AUCLOSS = 11.2            # McMahan et al. 2013: AucLoss reduction from per-coordinate learning rates, in %
LARGE_AUCLOSS = 1.0                 # McMahan et al. 2013: an AucLoss reduction of this % is "considered large"
CTR_HIGH, CTR_LOW = 0.50, 0.02      # McMahan et al. 2013: the two click rates the paper contrasts for the best achievable log loss
TABLE1 = (("Deep and Cross Network", 0.18, 3), ("Distributed Shampoo optimizer", 0.44, 10), ("Doubling the network size (baseline)", 0.13, 36))
DISTIL_TABLE, DISTIL_TEXT = 0.46, 0.41  # Anil et al. 2022: distillation gain in Table 1 and in the text, in %
DELAY = (  # Badanidiyuru et al. 2021, Table 2: Poisson log-loss change vs the mature-data baseline, % (all data, long delay, new advertisers)
    ("Naive: short fixed delay (M1)", (6.6, 7.68, 0.32)),
    ("Train on a 7-day delay (M2)", (6.8, 7.97, 0.6)),
    ("Train on a 15-day delay (M2)", (5.9, 7.1, 1.13)),
    ("Proposed without thermometer encoding (M4)", (7.7, 9.13, 0.4)),
    ("Proposed without auxiliary information (M5)", (7.92, 9.3, 1.7)),
    ("Proposed model", (8.6, 10.16, 1.81)),
)
ORACLE = (9.1, 10.87, 2.0)
AI_MAX = (14, 27)                   # Google AI Max post, 6 May 2025: typical uplift in %, the second for mostly exact and phrase campaigns

# ---- illustrative inputs (round numbers, not benchmarks) ---------------------------------------------------------
CPC_BID = 1.00                      # dollars per click
QUERIES, CLICKED, R = 1_000_000, 20_000, 0.1   # sub-sampling: queries, queries with a click, share of no-click queries kept
ROUNDS, COINS = 1_000, 10           # per-coordinate rate: rounds of play, number of coins (the paper's thought experiment)
BASE_AUC = 0.75
M, N, K, C = 1_000, 1_000, 100, 2   # bottleneck layer: input width, output width, inner size, scale factor
Q_COST, U_COST, TREATMENTS = 1_000, 1, 300   # factorised click model: cost units of the quality part, the layout part, and layouts per ad
PD_PAIRS = ((0.10, 0.12), (0.02, 0.02), (0.30, 0.24))   # predictions of two copies of one model on three examples
CONV, CPA = 100, 50                 # AI Max illustration: conversions and cost per conversion before


def num(x, d=0):
    return f"{x:,.{d}f}".replace("-", "−")


def pct(x, d=1):
    return f"{x:.{d}f}%".replace("-", "−")


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(out)


def H(p):
    return -(p * math.log(p) + (1 - p) * math.log(1 - p))


def compute():
    V, T = {}, {}
    # --- example 1: from a click estimate to a value per impression
    a, b = YARN
    rows = []
    for name, p in (("First site's ad", a), ("Second site's ad", b)):
        rows.append([name, pct(p), num(p * 10), f"${CPC_BID * p / 100:.3f}"])
    T["yarn"] = table(["Ad", "Estimated click-through rate (paper's example)", "Expected clicks per 1,000 impressions", f"Expected click value per impression at ${CPC_BID:.2f} a click"], rows)
    V["yarn_gap"] = f"{a - b:.1f}"
    V["yarn_ratio"] = f"{a / b:.2f}"
    V["tie_bid"] = f"${CPC_BID * a / b:.2f}"
    # --- example 2: sub-sampling and importance weights
    noclick = QUERIES - CLICKED
    kept_noclick = round(noclick * R)
    w = round(1 / R)
    kept = CLICKED + kept_noclick
    T["sub"] = table(["Group", "Queries", "Kept", "Weight of each kept one", "Weighted count"], [
        ["With at least one click", num(CLICKED), num(CLICKED), "1", num(CLICKED)],
        ["With no click", num(noclick), num(kept_noclick), num(w), num(kept_noclick * w)],
        ["Total", num(QUERIES), num(kept), "", num(CLICKED + kept_noclick * w)]])
    V["sub_kept"] = num(kept)
    V["sub_share"] = pct(100 * kept / QUERIES)
    V["sub_w"] = num(w)
    # --- example 3: per-coordinate learning rate
    per = ROUNDS // COINS
    V["rounds"], V["coins"], V["per_coin"] = num(ROUNDS), num(COINS), num(per)
    V["rate_global"] = f"{1 / math.sqrt(ROUNDS):.4f}"
    V["rate_coin"] = f"{1 / math.sqrt(per):.4f}"
    V["rate_ratio"] = f"{math.sqrt(ROUNDS / per):.2f}"
    # --- example 4: reading a relative change in AucLoss
    loss0 = 1 - BASE_AUC
    rows = []
    for label, red in (("An AucLoss reduction the paper calls large", LARGE_AUCLOSS), ("Per-coordinate learning rates", PER_COORD_AUCLOSS)):
        loss = loss0 * (1 - red / 100)
        rows.append([label, pct(red), f"{loss:.4f}", f"{1 - loss:.4f}", f"{(loss0 - loss):.4f}"])
    T["aucloss"] = table(["Change", "Relative cut in AucLoss", "AucLoss after", "AUC after", "AUC points gained"], rows)
    V["loss0"], V["auc0"] = f"{loss0:.2f}", f"{BASE_AUC:.2f}"
    # --- example 5: why absolute log loss is misleading
    V["h_high"], V["h_low"] = f"{H(CTR_HIGH):.3f}", f"{H(CTR_LOW):.3f}"
    V["h_ratio"] = f"{H(CTR_HIGH) / H(CTR_LOW):.1f}"
    # --- example 6: gain per cost in the 2022 table
    rows = [[n, pct(g, 2), pct(c, 0), f"{g / c:.4f}"] for n, g, c in TABLE1]
    T["tbl1"] = table(["Technique", "Accuracy gain (PerQueryAUC)", "Training-cost increase", "Gain per percentage point of training cost"], rows)
    V["distil_gap"] = f"{DISTIL_TABLE - DISTIL_TEXT:.2f}"
    # --- example 7: bottleneck layer
    full, bott = M * N, M * K + K * N
    full2, bott2 = (C * M) * (C * N), (C * M) * K + K * (C * N)
    T["bott"] = table(["Layer", "Multiply-adds per input row, widths 1,000 × 1,000", "Widths doubled to 2,000 × 2,000"], [
        ["Full weight matrix, m × n", num(full), num(full2)],
        ["Bottleneck, m × k + k × n, with k = 100", num(bott), num(bott2)]])
    V["bott_ratio"] = f"{full / bott:.1f}"
    V["full_growth"] = f"{full2 / full:.0f}"
    V["bott_growth"] = f"{bott2 / bott:.0f}"
    # --- example 8: factorised click model
    fac = Q_COST + TREATMENTS * U_COST
    unfac = TREATMENTS * Q_COST
    V["fac"], V["unfac"], V["fac_ratio"] = num(fac), num(unfac), f"{unfac / fac:.0f}"
    # --- example 9: relative prediction difference
    diffs = [abs(x - y) / ((x + y) / 2) for x, y in PD_PAIRS]
    rows = [[f"{x:.2f}", f"{y:.2f}", f"{d:.4f}"] for (x, y), d in zip(PD_PAIRS, diffs)]
    T["pd"] = table(["Prediction, copy 1", "Prediction, copy 2", "Difference ÷ average of the two"], rows)
    V["pd_mean"] = pct(100 * sum(diffs) / len(diffs))
    # --- example 10: share of the oracle's improvement captured
    rows = []
    for name, vals in DELAY:
        rows.append([name] + [pct(100 * v / o) for v, o in zip(vals, ORACLE)])
    T["oracle"] = table(["Model", "All data", "Long-delay advertisers", "New advertisers"], rows)
    V["prop_all"] = pct(100 * DELAY[-1][1][0] / ORACLE[0])
    V["naive_all"] = pct(100 * DELAY[0][1][0] / ORACLE[0])
    # --- example 11: AI Max uplift in units
    spend = CONV * CPA
    rows = [["Before", num(CONV), f"${num(CPA)}", f"${num(spend)}"]]
    for up in AI_MAX:
        c2 = CONV * (1 + up / 100)
        rows.append([f"+{up}% conversions", num(c2), f"${num(CPA)}", f"${num(c2 * CPA)}"])
    T["aimax"] = table(["Case", "Conversions", "Cost per conversion", "Spend implied"], rows)
    V["aimax_extra"] = f"${num(CONV * AI_MAX[0] / 100 * CPA)}"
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
