#!/usr/bin/env python3
"""Worked examples for meta/maths/ranking-stack.md. Python 3.9+, standard library only.

  python3 meta/maths/examples/ranking-stack.py            print every example block (what the page must contain)
  python3 meta/maths/examples/ranking-stack.py --check [page]   exit 1 if a block in the page differs from the script
  python3 meta/maths/examples/ranking-stack.py --write [page]   rewrite the blocks in the page from the script
  python3 meta/maths/examples/ranking-stack.py --selftest       check the two derived formulas by brute force

[page] is the path of a copy of the page to read (the mutation test passes a doctored copy); it defaults to the real page.

No number in a worked example of the page is typed by hand: the page holds one block per example, between the
lines "<!-- example:ID -->" and "<!-- /example:ID -->", and the block is exactly what this script prints for ID.
Inputs are either Meta's published figures (the comment above each input names the post) or marked
"illustrative input, not a benchmark".
"""
import itertools
import math
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

PAGE = Path(__file__).resolve().parent.parent / "ranking-stack.md"
ILLUSTRATIVE = "illustrative input, not a benchmark"


# ---------------------------------------------------------------- formatting
def r(x, nd):
    """Round half up to nd decimals (not banker's rounding), as a Decimal."""
    q = Decimal(1).scaleb(-nd)
    return Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP)


def f(x, nd=0, thousands=True):
    d = r(x, nd)
    return f"{d:,.{nd}f}" if thousands else f"{d:.{nd}f}"


def pct(x, nd=2):
    return f"{f(100 * x, nd)}%"


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    out += ["| " + " | ".join(str(c) for c in row) + " |" for row in rows]
    return "\n".join(out)


# ---------------------------------------------------------------- 1. the funnel
# Illustrative counts, chosen inside Meta's published words: "tens of millions" of ads in and "a few thousand" out of
# retrieval (Andromeda post, 2024). Meta publishes no count for the early-stage cut.
ELIGIBLE = 20_000_000
AFTER_RETRIEVAL = 4_000
AFTER_EARLY = 400
SHOWN = 1


def mark(block):
    """Tag each line of our own inputs and arithmetic (every non-table line with a number) as [I]."""
    out = []
    for line in block.split("\n"):
        if line and not line.startswith("|") and re.search(r"\d", line):
            line += " `[I]`"
        out.append(line)
    return "\n".join(out)


def ex_funnel():
    steps = [("Retrieval (Andromeda)", ELIGIBLE, AFTER_RETRIEVAL),
             ("Early-stage ranking", AFTER_RETRIEVAL, AFTER_EARLY),
             ("Final ranking and auction", AFTER_EARLY, SHOWN)]
    rows = [[name, f(a), f(b), pct(b / a), f"{f(a / b)} times"] for name, a, b in steps]
    return "\n".join([
        f"Inputs: the counts are {ILLUSTRATIVE}. The first two are chosen inside Meta's words \"tens of millions\" and "
        f"\"a few thousand\"; Meta publishes no count for the early-stage cut.", "",
        table(["Stage", "Ads in", "Ads out", "Share that passes", "Fewer ads than it received"], rows), "",
        f"- Multiplying the three reductions gives {f(ELIGIBLE / AFTER_RETRIEVAL)} × {f(AFTER_RETRIEVAL / AFTER_EARLY)} × "
        f"{f(AFTER_EARLY / SHOWN)} = {f(ELIGIBLE / SHOWN)}, the size of the starting pool, so one ad in "
        f"{f(ELIGIBLE)} is shown ({f(100 * SHOWN / ELIGIBLE, 6)}%).",
        f"- Of every 10,000 eligible ads, {f(10_000 * AFTER_RETRIEVAL / ELIGIBLE)} get past retrieval. "
        f"The other {f(10_000 - 10_000 * AFTER_RETRIEVAL / ELIGIBLE)} are never scored by a ranking model. "
        f"Meta does not say whether the bid plays any part in this first cut.",
        f"- With these illustrative counts the second stage sees {f(ELIGIBLE / AFTER_RETRIEVAL)} times fewer ads than "
        f"the first. Meta's own phrase is three orders of magnitude (about 1,000 times), so read the counts as a shape, "
        f"not a measurement.",
    ])


# ---------------------------------------------------------------- 2. why stages: the cost of scoring
# Illustrative compute units per ad for a cheap, a middle and a heavy model. Meta publishes no such unit costs.
COST_RETRIEVAL = 1
COST_EARLY = 50
COST_FINAL = 1_000


def ex_cost():
    one = ELIGIBLE * COST_FINAL
    two = ELIGIBLE * COST_RETRIEVAL + AFTER_RETRIEVAL * COST_FINAL
    three = ELIGIBLE * COST_RETRIEVAL + AFTER_RETRIEVAL * COST_EARLY + AFTER_EARLY * COST_FINAL
    after_two = AFTER_RETRIEVAL * COST_FINAL
    after_three = AFTER_RETRIEVAL * COST_EARLY + AFTER_EARLY * COST_FINAL
    rows = [
        ["One stage: the heavy model scores every ad", f"{f(ELIGIBLE)} × {f(COST_FINAL)}", f(one), "1"],
        ["Two stages: cheap on all, heavy on the survivors",
         f"{f(ELIGIBLE)} × {f(COST_RETRIEVAL)} + {f(AFTER_RETRIEVAL)} × {f(COST_FINAL)}", f(two), f(one / two)],
        ["Three stages: cheap, then middle, then heavy",
         f"{f(ELIGIBLE)} × {f(COST_RETRIEVAL)} + {f(AFTER_RETRIEVAL)} × {f(COST_EARLY)} + {f(AFTER_EARLY)} × {f(COST_FINAL)}",
         f(three), f(one / three)],
    ]
    return "\n".join([
        f"Inputs: the funnel counts above and compute units per ad of {f(COST_RETRIEVAL)} (retrieval), {f(COST_EARLY)} "
        f"(early stage) and {f(COST_FINAL)} (final stage); all are {ILLUSTRATIVE}.", "",
        table(["Design", "Sum", "Compute units per request", "Times cheaper than one stage"], rows), "",
        f"- The work after retrieval falls from {f(after_two)} units with two stages to {f(after_three)} with three, "
        f"{f(after_two / after_three, 1)} times less, because the heavy model runs on {f(AFTER_EARLY)} ads instead of "
        f"{f(AFTER_RETRIEVAL)}.",
    ])


# ---------------------------------------------------------------- 3. time at Meta's stated speed
# Andromeda post, 2026-10-28: the production pipeline scores every eligible ad at over 1 billion ads per second on one
# GPU server, stated as 100 times the 2024 system. "Over" makes the times below upper limits.
ADS_PER_SECOND = 1_000_000_000
LIFT_OVER_2024 = 100


def ex_time():
    rows = [[f(n), f(1000 * n / ADS_PER_SECOND)] for n in (10_000_000, ELIGIBLE, 50_000_000, 90_000_000)]
    old = ADS_PER_SECOND / LIFT_OVER_2024
    return "\n".join([
        f"Inputs: Meta's \"over {f(ADS_PER_SECOND)} ads per second\" (2026); the pool sizes are {ILLUSTRATIVE}, spread "
        f"across \"tens of millions\".", "",
        table(["Eligible ads in one request", "Time to score them all (milliseconds, at most)"], rows), "",
        f"- At a speed {f(LIFT_OVER_2024)} times lower, {f(old)} ads per second (what \"a {f(LIFT_OVER_2024)}x lift\" "
        f"implies for the 2024 system), scoring {f(ELIGIBLE)} ads one by one would take {f(ELIGIBLE / old)} seconds. "
        f"That is far too slow for a page that is loading.",
    ])


# ---------------------------------------------------------------- 4. what an early cut can lose
# Illustrative scores, in USD of total value per impression: what the final stage would give each ad, and what the
# early stage estimates for it. Neither is a Meta number.
ADS = "ABCDEFGH"
FINAL = [0.030, 0.027, 0.025, 0.022, 0.018, 0.015, 0.012, 0.010]
EARLY = [0.019, 0.028, 0.016, 0.024, 0.026, 0.011, 0.009, 0.013]
TOP = 3


def ranking(scores):
    """Ad indices from the highest score to the lowest (scores here are all different)."""
    return sorted(range(len(scores)), key=lambda i: -scores[i])


def early_cut(keep, final=FINAL, early=EARLY, top=TOP):
    survivors = ranking(early)[:keep]
    best = set(ranking(final)[:top])
    recall = len(best & set(survivors)) / top
    winner = max(survivors, key=lambda i: final[i])
    return survivors, recall, winner


def ex_recall():
    first = table(["Ad"] + list(ADS),
                  [["Final-stage score"] + [f(x, 3) for x in FINAL],
                   ["Early-stage score"] + [f(x, 3) for x in EARLY]])
    best = max(FINAL)
    rows = []
    for keep in (3, 4, 5):
        survivors, recall, winner = early_cut(keep)
        short = (best - FINAL[winner]) / best
        rows.append([f(keep), " ".join(ADS[i] for i in survivors), pct(recall, 1), ADS[winner], f(FINAL[winner], 3),
                     pct(short, 1)])
    top = " ".join(ADS[i] for i in ranking(FINAL)[:TOP])
    return "\n".join([
        f"Inputs: eight ads with scores in USD of total value per impression, {ILLUSTRATIVE}. The final stage's own "
        f"best {TOP} are {top}.", "", first, "",
        table(["Ads kept by the early stage", "Which (early order)", f"Recall of the final stage's best {TOP}",
               "Ad the final stage picks", "Its total value", "Short of the best ad by"], rows),
    ])


# ---------------------------------------------------------------- 5. why the top pick is over-estimated
# Illustrative: n ads with the same true action rate; each prediction is the true rate minus the error, the true rate,
# or plus the error, each with probability one third (so each prediction is right on average).
TRUE_RATE = 0.010
ERROR = 0.002


def winner_prediction(n, true=TRUE_RATE, error=ERROR):
    """Expected prediction of the highest-predicted ad among n: true + error × (P(max is +error) − P(max is −error))."""
    p_high = 1 - (2 / 3) ** n
    p_low = (1 / 3) ** n
    return true + error * (p_high - p_low)


def winner_prediction_brute(n, true=TRUE_RATE, error=ERROR):
    outcomes = list(itertools.product((true - error, true, true + error), repeat=n))
    return sum(max(o) for o in outcomes) / len(outcomes)


def ex_selection():
    rows = []
    for n in (1, 3, 10, 100):
        p = winner_prediction(n)
        rows.append([f(n), pct(p, 3), pct(TRUE_RATE, 3), pct(p / TRUE_RATE - 1, 1)])
    return "\n".join([
        f"Inputs: {ILLUSTRATIVE}. Every ad's true action rate is {pct(TRUE_RATE, 1)}; each prediction is "
        f"{pct(TRUE_RATE - ERROR, 1)}, {pct(TRUE_RATE, 1)} or {pct(TRUE_RATE + ERROR, 1)} with equal chance, so it is "
        f"right on average. The system picks the highest prediction.", "",
        table(["Ads to choose from", "Predicted rate of the chosen ad (average)", "Its true rate",
               "Over-estimate"], rows),
    ])


# ---------------------------------------------------------------- 6. distillation: what the calibration figures mean
# UKDSL paper (arXiv 2502.06834), Table 1: calibration ratio (predicted ÷ observed) of the early-stage model.
CAL_UNSHOWN = (1.27, 1.12)
CAL_SHOWN = (1.01, 1.03)
PER = 1_000


def ex_distil():
    rows = []
    for label, (before, after) in (("Candidates that were not shown", CAL_UNSHOWN), ("Ads that were shown", CAL_SHOWN)):
        rows.append([label, f(before, 2), f(before * PER), f(after, 2), f(after * PER)])
    cut = 1 - (CAL_UNSHOWN[1] - 1) / (CAL_UNSHOWN[0] - 1)
    return "\n".join([
        f"Inputs: the paper's calibration ratios; the scale of {f(PER)} true actions is {ILLUSTRATIVE}.", "",
        table(["Where it is measured", "Ratio before", f"Predicted per {f(PER)} true actions before", "Ratio after",
               f"Predicted per {f(PER)} true actions after"], rows), "",
        f"- On candidates that were not shown, the over-prediction fell from {pct(CAL_UNSHOWN[0] - 1, 0)} to "
        f"{pct(CAL_UNSHOWN[1] - 1, 0)}, a cut of {pct(cut, 0)}. On shown ads it rose slightly, from "
        f"{pct(CAL_SHOWN[0] - 1, 0)} to {pct(CAL_SHOWN[1] - 1, 0)}.",
    ])


# ---------------------------------------------------------------- 7. what Meta's percentages mean in counts
BASE = 10_000   # conversions before the change: illustrative input, not a benchmark
# Meta's figures, as published. Sources are listed in the page.
GAINS = [
    ("Andromeda", "Facebook, since 2025", 0.024),
    ("Andromeda", "Facebook, Q3 2026", 0.0137),
    ("GEM", "Facebook, targeted users, past year", 0.058),
    ("GEM", "Instagram, targeted users, past year", 0.041),
    ("Sequence learning, low end", "select segments, 2024", 0.02),
    ("Sequence learning, high end", "select segments, 2024", 0.04),
    ("Lattice (\"up to\")", "2025 announcement", 0.06),
    ("Adaptive Ranking Model", "Instagram, targeted users", 0.03),
    ("GenRecs Tokenization with GEM and Adaptive Ranking", "across surfaces", 0.0035),
]
CTR_GAIN = 0.05          # Adaptive Ranking Model: +5% click-through rate, targeted users
CTR_BASE = 0.01          # illustrative
STACKED = (0.024, 0.058, 0.03)   # three of the figures above, to show why they are not added
SMALL = 100              # conversions on a small ad set, illustrative
SMALL_GAIN = 0.024


def cost_change(g):
    """At the same spend, conversions × (1 + g) change cost per result by 1 / (1 + g) − 1."""
    return 1 / (1 + g) - 1


def ex_gains():
    rows = [[name, scope, f"+{pct(g, 2)}", f(BASE * (1 + g)), pct(cost_change(g), 2).replace("-", "−")]
            for name, scope, g in GAINS]
    added = sum(STACKED)
    compounded = math.prod(1 + g for g in STACKED) - 1
    spread = math.sqrt(SMALL)
    equal_at = 1 / SMALL_GAIN ** 2
    parts = " + ".join(pct(g, 1) for g in STACKED)
    factors = " × ".join(f(1 + g, 3) for g in STACKED)
    return "\n".join([
        f"Inputs: Meta's percentages; a starting count of {f(BASE)} conversions that is {ILLUSTRATIVE}. Meta states the "
        f"figures for whole surfaces or for \"targeted users\", not for one account.", "",
        table(["System", "Where Meta says it applies", "Meta's figure (conversions)",
               f"{f(BASE)} conversions would become", "Cost per result at the same spend"], rows), "",
        f"- A percentage of a rate is not percentage points. A click-through rate of {pct(CTR_BASE, 2)} "
        f"({ILLUSTRATIVE}) raised by {pct(CTR_GAIN, 0)} is {pct(CTR_BASE * (1 + CTR_GAIN), 2)}, "
        f"not {pct(CTR_BASE + CTR_GAIN, 2)}.",
        f"- Adding three of the figures gives {parts} = {pct(added, 1)}; compounding them gives {factors} − 1 = "
        f"{pct(compounded, 2)}. Neither is a forecast: the three have different periods, surfaces and user groups, "
        f"and they may overlap.",
        f"- On an ad set with {f(SMALL)} conversions, +{pct(SMALL_GAIN, 1)} is {f(SMALL * SMALL_GAIN, 1)} conversions, "
        f"while the random spread of a count of {f(SMALL)} is about {f(spread)} (its square root). The gain is as large "
        f"as that spread only at about {f(equal_at)} conversions.",
    ])


EXAMPLES = {
    "funnel": ex_funnel,
    "cost": ex_cost,
    "time": ex_time,
    "recall": ex_recall,
    "selection": ex_selection,
    "distil": ex_distil,
    "gains": ex_gains,
}
EXAMPLES = {name: (lambda make=make: mark(make())) for name, make in EXAMPLES.items()}


def block_re(name):
    return re.compile(rf"<!-- example:{name} -->\n(.*?)\n<!-- /example:{name} -->", re.S)


def check(path):
    text = path.read_text(encoding="utf-8")
    bad = []
    found = set(re.findall(r"<!-- example:([a-z0-9-]+) -->", text))
    for name in sorted(found - set(EXAMPLES)):
        bad.append(f"{name}: block on the page that the script does not produce")
    for name, make in EXAMPLES.items():
        blocks = block_re(name).findall(text)
        if len(blocks) != 1:
            bad.append(f"{name}: expected one block on the page, found {len(blocks)}")
        elif blocks[0] != make():
            want, got = make().splitlines(), blocks[0].splitlines()
            line = next((i for i, (a, b) in enumerate(zip(want, got)) if a != b), min(len(want), len(got)))
            bad.append(f"{name}: differs at block line {line + 1}: page {got[line:line + 1]} script {want[line:line + 1]}")
    for msg in bad:
        print(msg)
    if not bad:
        print(f"ok: {len(EXAMPLES)} example blocks match")
    return 1 if bad else 0


def write(path):
    text = path.read_text(encoding="utf-8")
    for name, make in EXAMPLES.items():
        block = f"<!-- example:{name} -->\n{make()}\n<!-- /example:{name} -->"
        pattern = re.compile(rf"<!-- example:{name} -->.*?<!-- /example:{name} -->", re.S)
        if not pattern.search(text):
            print(f"{name}: no block on the page")
            return 1
        text = pattern.sub(lambda _m: block, text)
    path.write_text(text, encoding="utf-8")
    print(f"wrote {len(EXAMPLES)} blocks")
    return 0


def selftest():
    for n in (1, 2, 3, 6):
        assert math.isclose(winner_prediction(n), winner_prediction_brute(n)), n
    assert ELIGIBLE / SHOWN == (ELIGIBLE / AFTER_RETRIEVAL) * (AFTER_RETRIEVAL / AFTER_EARLY) * (AFTER_EARLY / SHOWN)
    for keep in range(1, len(ADS) + 1):
        survivors, recall, winner = early_cut(keep)
        brute = max(itertools.combinations(range(len(ADS)), keep), key=lambda c: sum(EARLY[i] for i in c))
        assert set(survivors) == set(brute) and winner == max(brute, key=lambda i: FINAL[i])
    print("selftest ok")
    return 0


def main(argv):
    if not argv:
        for name, make in EXAMPLES.items():
            print(f"<!-- example:{name} -->\n{make()}\n<!-- /example:{name} -->\n")
        return 0
    path = Path(argv[1]) if len(argv) > 1 else PAGE
    if argv[0] == "--check":
        return check(path)
    if argv[0] == "--write":
        return write(path)
    if argv[0] == "--selftest":
        return selftest()
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
