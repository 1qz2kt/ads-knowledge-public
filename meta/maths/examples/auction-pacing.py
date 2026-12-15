#!/usr/bin/env python3
"""Worked examples for meta/maths/auction-pacing.md. Python 3.9+, standard library only.

  python3 meta/maths/examples/auction-pacing.py            print every example block (what the page must contain)
  python3 meta/maths/examples/auction-pacing.py --check [page]   exit 1 if a block in the page differs from the script
  python3 meta/maths/examples/auction-pacing.py --write [page]   rewrite the blocks in the page from the script

[page] is the path of a copy of the page to read (the mutation test passes a doctored copy); it defaults to the real page.

No number in a worked example of the page is typed by hand: the page holds one block per example, between the
lines "<!-- example:ID -->" and "<!-- /example:ID -->", and the block is exactly what this script prints for ID.
Inputs are either quoted from a source (the comment above each input names it) or marked "illustrative input,
not a benchmark".
"""
import math
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction
from pathlib import Path

PAGE = Path(__file__).resolve().parent.parent / "auction-pacing.md"
ILLUSTRATIVE = "illustrative input, not a benchmark"


# ---------------------------------------------------------------- formatting
def r(x, nd):
    """Round half up to nd decimals (not banker's rounding), as a Decimal."""
    q = Decimal(1).scaleb(-nd)
    return Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP)


def f(x, nd=2, thousands=True):
    d = r(x, nd)
    return f"{d:,.{nd}f}" if thousands else f"{d:.{nd}f}"


def pct(x, nd=2):
    return f"{f(100 * x, nd)}%"


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    out += ["| " + " | ".join(str(c) for c in row) + " |" for row in rows]
    return "\n".join(out)


# ---------------------------------------------------------------- 1. total value
# Illustrative inputs (not a benchmark). Units: bid in USD per purchase, rate as a probability per impression,
# quality in the same unit as bid x rate (USD per impression), which Meta has not published (assumption).
AD_A = dict(bid=40, rate=0.0005, quality=0.002)
AD_B = dict(bid=25, rate=0.0010, quality=0.002)


def total_value(ad):
    return ad["bid"] * ad["rate"] + ad["quality"]


def bid_to_win(ad, rival_total_value):
    """Smallest bid at which ad's total value equals rival_total_value (it wins above this bid)."""
    return (rival_total_value - ad["quality"]) / ad["rate"]


def ex_total_value():
    tv_a, tv_b = total_value(AD_A), total_value(AD_B)
    need_bid = bid_to_win(AD_A, tv_b)
    need_q = tv_b - AD_A["bid"] * AD_A["rate"]
    rows = [
        ["Bid b (USD per purchase)", f(AD_A["bid"], 0), f(AD_B["bid"], 0)],
        ["Estimated action rate r", pct(AD_A["rate"]), pct(AD_B["rate"])],
        ["Advertiser value b × r (USD per impression)", f(AD_A["bid"] * AD_A["rate"], 4), f(AD_B["bid"] * AD_B["rate"], 4)],
        ["Ad quality q (assumed same unit)", f(AD_A["quality"], 4), f(AD_B["quality"], 4)],
        ["**Total value** = b × r + q", f"**{f(tv_a, 4)}**", f"**{f(tv_b, 4)}**"],
    ]
    winner = "B" if tv_b > tv_a else "A"
    lower = 100 * (AD_A["bid"] - AD_B["bid"]) / AD_A["bid"]
    up = 100 * (need_bid - AD_A["bid"]) / AD_A["bid"]
    return "\n".join([
        f"Inputs: {ILLUSTRATIVE}.", "",
        table(["", "Ad A", "Ad B"], rows), "",
        f"- Winner: Ad {winner}, although its bid is {f(lower, 1)}% lower than Ad A's.",
        f"- Bid Ad A would need in order to win, quality unchanged: b > ({f(tv_b, 4)} − {f(AD_A['quality'], 4)}) ÷ "
        f"{f(AD_A['rate'], 4)} = {f(need_bid, 0)}, that is {f(up, 0)}% above its current bid.",
        f"- Quality Ad A would need in order to win at its current bid: q > {f(tv_b, 4)} − "
        f"{f(AD_A['bid'] * AD_A['rate'], 4)} = {f(need_q, 4)}.",
    ])


# ---------------------------------------------------------------- 2. calibration
# Illustrative: Ad B's true rate (unobservable in practice) and a prediction that is 2 times too high.
B_TRUE_RATE = 0.0007
OVERPREDICTION = 2
# From He et al. 2014 (ADKDD): average click-through rate 0.1% and negative downsampling rate 0.01.
HE_BASE_CTR = 0.001
HE_DOWNSAMPLE = 0.01


def recalibrate(p, w):
    """He et al. 2014, section 6.3: q = p / (p + (1 - p) / w), p in the downsampled space, w the sampling rate."""
    return p / (p + (1 - p) / w)


def ex_calibration():
    tv_a = total_value(AD_A)
    b_true = dict(AD_B, rate=B_TRUE_RATE)
    b_over = dict(AD_B, rate=B_TRUE_RATE * OVERPREDICTION)
    b_fixed = dict(AD_B, rate=B_TRUE_RATE * OVERPREDICTION * 1 / OVERPREDICTION)
    rows = []
    for label, ad in (("true rate", b_true), ("rate predicted 2 times too high", b_over), ("after the fix, a multiplier of 0.5", b_fixed)):
        tv = total_value(ad)
        rows.append([label, pct(ad["rate"]), f(ad["bid"] * ad["rate"], 4), f(tv, 4), "Ad A" if tv_a > tv else "Ad B"])
    ds = HE_BASE_CTR / (HE_BASE_CTR + (1 - HE_BASE_CTR) * HE_DOWNSAMPLE)
    back = recalibrate(ds, HE_DOWNSAMPLE)
    return "\n".join([
        f"Inputs: Ad A as in the first example; Ad B's true rate and the size of the error are {ILLUSTRATIVE}.", "",
        table(["Ad B's rate used in the auction", "r", "b × r", "Ad B total value", "Wins against Ad A (total value " + f(tv_a, 4) + ")"], rows), "",
        f"- With the right rate Ad B's total value is {f(total_value(b_true), 4)}, below Ad A's {f(tv_a, 4)}, so Ad A should win. "
        f"With the rate {OVERPREDICTION} times too high Ad B's total value is {f(total_value(b_over), 4)} and Ad B takes the impression.", "",
        f"Re-calibration after negative downsampling (inputs from He et al. 2014: average click-through rate {pct(HE_BASE_CTR, 1)}, "
        f"negative downsampling rate {f(HE_DOWNSAMPLE, 2)}):", "",
        f"- Click-through rate in the downsampled data: {f(HE_BASE_CTR, 3)} ÷ ({f(HE_BASE_CTR, 3)} + {f(1 - HE_BASE_CTR, 3)} × "
        f"{f(HE_DOWNSAMPLE, 2)}) = {pct(ds, 1)} (the paper says \"roughly 10%\").",
        f"- Mapped back with q = p ÷ (p + (1 − p) ÷ w): {pct(back, 1)}.",
    ])


# ---------------------------------------------------------------- 3. price under a VCG-type rule
def ex_price():
    tv_a = total_value(AD_A)
    min_bid = bid_to_win(AD_B, tv_a)
    price_per_impression = tv_a - AD_B["quality"]
    rows = []
    for bid in (19, 20, 21, AD_B["bid"], 40, 100):
        ad = dict(AD_B, bid=bid)
        tv = total_value(ad)
        outcome = "loses" if tv < tv_a else ("tie" if math.isclose(tv, tv_a) else "wins")
        pays = f(price_per_impression, 4) if outcome == "wins" else "—"
        rows.append([f(bid, 0), f(tv, 4), outcome, pays])
    return "\n".join([
        f"Inputs: Ad A and Ad B as in the first example; the rule itself is the standard VCG payment rule, not a Meta statement.", "",
        f"- Smallest bid at which Ad B still wins: b* = ({f(tv_a, 4)} − {f(AD_B['quality'], 4)}) ÷ {f(AD_B['rate'], 4)} = {f(min_bid, 0)}.",
        f"- Price per impression if Ad B wins = b* × r = {f(min_bid * AD_B['rate'], 4)}. The same number is Ad A's total value "
        f"{f(tv_a, 4)} minus Ad B's quality {f(AD_B['quality'], 4)} = {f(price_per_impression, 4)}. "
        f"At its own bid of {f(AD_B['bid'], 0)} the advertiser value would be {f(AD_B['bid'] * AD_B['rate'], 4)}, so the price is lower.", "",
        table(["Ad B's bid (USD)", "Ad B total value", "Result", "Price per impression (USD)"], rows),
    ])


# ---------------------------------------------------------------- 3b. the price rule in a Meta patent application
# Inputs are the application's own example (US 2018/0150886, FIG. 6): threshold, bids, total bids, organic bid, probability.
PATENT2_THRESHOLD = Fraction(83)
PATENT2_BIDS = {1: Fraction(84), 2: Fraction(92), 3: Fraction(81), 4: Fraction(78), 5: Fraction(101)}
PATENT2_TOTALS = {1: Fraction("-2.1"), 2: Fraction("0.8"), 5: Fraction("-0.5")}   # given for the items that clear the threshold
PATENT2_ORGANIC_WIN = Fraction("-8.5")
PATENT2_PROB_WIN = Fraction("0.1")


def ex_patent_price():
    t = PATENT2_THRESHOLD
    clear = [i for i, b in PATENT2_BIDS.items() if b >= t]
    out = [i for i in PATENT2_BIDS if i not in clear]
    order = sorted(clear, key=lambda i: PATENT2_TOTALS[i], reverse=True)
    win, second = order[0], order[1]
    t_second = PATENT2_TOTALS[second]
    raw = (t_second - PATENT2_ORGANIC_WIN) / PATENT2_PROB_WIN
    charge = max(raw, t)
    num = lambda x: f(float(x), 1, thousands=False) if x.denominator != 1 else f(float(x), 0, thousands=False)
    return "\n".join([
        f"Inputs: the application's own example (threshold {num(t)}; bids "
        + ", ".join(f"A{i} = {num(b)}" for i, b in PATENT2_BIDS.items())
        + f"; total bids of the items that clear the threshold: " + ", ".join(f"T{i} = {num(PATENT2_TOTALS[i])}" for i in sorted(clear))
        + f"; organic bid of the winner {num(PATENT2_ORGANIC_WIN)}; its probability of conversion {num(PATENT2_PROB_WIN)}).", "",
        f"- Items at or above the threshold: {', '.join(str(i) for i in clear)}. Items below it ({', '.join(str(i) for i in out)}) cannot win.",
        f"- Highest total bid among them: item {win} ({num(PATENT2_TOTALS[win])}), so it wins. The second place is item {second} ({num(t_second)}).",
        f"- (T second − organic bid of the winner) ÷ probability = ({num(t_second)} − ({num(PATENT2_ORGANIC_WIN)})) ÷ {num(PATENT2_PROB_WIN)} = {num(raw)}.",
        f"- Charge = larger of that and the threshold = max({num(raw)}, {num(t)}) = {num(charge)}. "
        f"The charge is set by the threshold, not by the second-place total.",
    ])


# ---------------------------------------------------------------- 4. pacing as a bid multiplier
# Illustrative inputs, not a benchmark. Each row is a block of 1,000 impressions that the ad could win:
# (value to the advertiser, price needed to win), both in USD, listed in the order they arrive.
BLOCKS = [(3, 2.5), (2, 1.8), (5, 4), (4, 3), (6, 3), (8, 4), (9, 3), (10, 2)]
DAY_BUDGET = 12


def run_day(alpha, blocks=BLOCKS, budget=DAY_BUDGET):
    """Enter a block only if alpha x value >= price and the money left covers the price."""
    left, wins = budget, []
    for i, (v, p) in enumerate(blocks, 1):
        if alpha * v >= p and left >= p:
            left -= p
            wins.append(i)
    spend = budget - left
    value = sum(blocks[i - 1][0] for i in wins)
    return wins, spend, value


def ex_pacing():
    rows_in = [[i, f(v, 0), f(p, 1), f(v / p, 2)] for i, (v, p) in enumerate(BLOCKS, 1)]
    rows = []
    for alpha in (1.0, 0.76, 0.6, 0.4):
        wins, spend, value = run_day(alpha)
        rows.append([f(alpha, 2), f(1 / alpha, 2), ", ".join(map(str, wins)), f(spend, 1), f(DAY_BUDGET - spend, 1), f(value, 0)])
    # Range of alpha for which the four best blocks (ratio >= 2) are won and nothing else, by hindsight.
    ratios = sorted((v / p for v, p in BLOCKS), reverse=True)
    top4 = ratios[3]
    nxt = ratios[4]
    return "\n".join([
        f"Inputs: {ILLUSTRATIVE}. Each row is a block of 1,000 impressions that the ad could win, in arrival order; "
        f"the daily budget is USD {f(DAY_BUDGET, 0)}.", "",
        table(["Block", "Value v (USD)", "Price to win p (USD)", "v ÷ p"], rows_in), "",
        table(["Pacing multiplier α", "Smallest v ÷ p entered (1 ÷ α)", "Blocks won", "Spend (USD)", "Budget left (USD)", "Value won (USD)"], rows), "",
        f"- With hindsight, any α strictly between {f(1 / top4, 2)} and {f(1 / nxt, 2)} enters exactly the blocks whose "
        f"v ÷ p is {f(top4, 2)} or more and spends the whole budget on them.",
    ])


# ---------------------------------------------------------------- 4b. the patent's scaling filter
PATENT_OBJECTIVE, PATENT_DAYS = 1_000_000, 10    # the patent's own example: 1 million impressions over 10 days
PATENT_PREDICTED_WINS = 400_000                  # illustrative input, not a benchmark: past-day auctions the ad would have won
PATENT_OPPORTUNITIES = 1_000                     # illustrative input, not a benchmark
PATENT_FILTER_EXAMPLE = 0.2                      # the patent's own example: a filter of 0.2 is a 20% chance of inclusion


def ex_patent():
    per_day = PATENT_OBJECTIVE / PATENT_DAYS
    flt = per_day / PATENT_PREDICTED_WINS
    return "\n".join([
        f"Inputs: the patent's own example (an objective of {f(PATENT_OBJECTIVE, 0)} impressions over {PATENT_DAYS} days). "
        f"The predicted count below is {ILLUSTRATIVE}.", "",
        f"- Even pacing: {f(PATENT_OBJECTIVE, 0)} ÷ {PATENT_DAYS} days = {f(per_day, 0)} impressions a day (the interval objective).",
        f"- Scaling filter = interval objective ÷ predicted auctions the ad would have won in the interval = "
        f"{f(per_day, 0)} ÷ {f(PATENT_PREDICTED_WINS, 0)} = {f(flt, 2)}.",
        f"- So the campaign is included in {pct(flt, 0)} of auctions, and the expected impressions are "
        f"{f(flt, 2)} × {f(PATENT_PREDICTED_WINS, 0)} = {f(flt * PATENT_PREDICTED_WINS, 0)}, the interval objective.",
        f"- The patent's own example filter of {f(PATENT_FILTER_EXAMPLE, 1)} means a {pct(PATENT_FILTER_EXAMPLE, 0)} chance of entering "
        f"each auction: of {f(PATENT_OPPORTUNITIES, 0)} opportunities ({ILLUSTRATIVE}) about "
        f"{f(PATENT_FILTER_EXAMPLE * PATENT_OPPORTUNITIES, 0)} would include the ad.",
    ])


# ---------------------------------------------------------------- 5. daily flexibility
FLEX = 0.75          # Meta: up to 75% above the daily budget on one day
WEEK_DAYS = 7        # Meta: not more than 7 x the daily budget in a week
SHARE = 0.20         # Meta: ad set budget sharing, up to 20% of the daily budget
DAILY = 100          # Meta's own example (daily budget page): USD 100
PRORATE_MARGIN = 0.25   # Meta: mid-week change, rest-of-week spend may rise up to 25% of the daily budget
PRORATE_OLD, PRORATE_NEW, PRORATE_DAYS_LEFT = 100, 50, 4   # Meta's example: USD 100 changed to USD 50 at 00:00 Wednesday
WEEK_EXAMPLE = [("Sunday", 70), ("Monday", 175), ("Tuesday", 90), ("Wednesday", 120), ("Thursday", 60), ("Friday", 130), ("Saturday", 55)]  # illustrative input, not a benchmark


def day_max(d, share=0.0):
    return (d + share * d) * (1 + FLEX)


def week_max(d, share=0.0):
    return (d + share * d) * WEEK_DAYS


def ex_flex():
    d = DAILY
    rows = [[name, f(x, 0), pct(x / d, 0), "yes" if x <= day_max(d) else "no"] for name, x in WEEK_EXAMPLE]
    total = sum(x for _, x in WEEK_EXAMPLE)
    full_days = int(week_max(d) // day_max(d))
    rest = week_max(d) - full_days * day_max(d)
    return "\n".join([
        f"Daily budget D = USD {f(d, 0)} (the figure in Meta's own example). The week below is {ILLUSTRATIVE}.", "",
        f"- Most spend allowed on one day: D × (1 + {f(FLEX, 2)}) = {f(day_max(d), 0)}.",
        f"- Most spend allowed in a Sunday-to-Saturday week: {WEEK_DAYS} × D = {f(week_max(d), 0)}.",
        f"- Days at the daily maximum that the weekly cap allows: {f(week_max(d), 0)} ÷ {f(day_max(d), 0)} = "
        f"{f(week_max(d) / day_max(d), 2)}, so at most {full_days} (and then {f(rest, 0)} is left for the other days).", "",
        table(["Day", "Spend (USD)", "Share of D", "Within the daily maximum?"], rows
              + [["**Week**", f"**{f(total, 0)}**", pct(total / week_max(d), 0) + " of 7 × D", "yes" if total <= week_max(d) else "no"]]), "",
        f"- Campaign shorter than a week: with a duration of 3 days the total cannot exceed D × 3 = {f(d * 3, 0)}.",
        f"- Mid-week change (Meta's example): the daily budget goes from USD {f(PRORATE_OLD, 0)} to USD {f(PRORATE_NEW, 0)} at 00:00 on Wednesday, "
        f"so {PRORATE_DAYS_LEFT} days are left (Wednesday to Saturday). Cap for those days: {PRORATE_DAYS_LEFT} × {f(PRORATE_NEW, 0)} + "
        f"{pct(PRORATE_MARGIN, 0)} × {f(PRORATE_NEW, 0)} = USD {f(PRORATE_DAYS_LEFT * PRORATE_NEW + PRORATE_MARGIN * PRORATE_NEW, 2)}, "
        "plus what was spent from Sunday to Tuesday (Meta's wording).", "",
        f"With ad set budget sharing (share s = {pct(SHARE, 0)} of D, so the ad set works with D × (1 + s)):", "",
        table(["Daily budget D (USD)", "Shared per day", "Most on one day", "Most in a week", "Source of the inputs"],
              [[f(x, 0), f(SHARE * x, 0), f(day_max(x, SHARE), 0), f(week_max(x, SHARE), 0), src]
               for x, src in ((100, "Meta daily budget page"), (10, "Meta developer page"), (20, "Meta developer page"))]),
    ])


# ---------------------------------------------------------------- 6. Meta's own campaign budget example
META_BUDGET = 30          # Meta Help Centre example: campaign budget USD 30, 15 opportunities, three ad sets
META_EVENTS_ACB = 12      # 12 optimisation events for USD 30 with Advantage+ campaign budget
META_AVG_ACB = 2.50       # stated average cost per optimisation event
META_AVG_A_OFF = 2.73     # stated average cost with ad set A turned off


def ex_meta_acb():
    avg = META_BUDGET / META_EVENTS_ACB
    implied = META_BUDGET / META_AVG_A_OFF
    n_off = round(implied)
    return "\n".join([
        "Inputs: Meta's Help Centre example (budget, events and the two averages are Meta's).", "",
        table(["Step", "Calculation", "Result"], [
            ["Average cost with the campaign budget on", f"{f(META_BUDGET, 0)} ÷ {f(META_EVENTS_ACB, 0)}", f"{f(avg, 2)}"],
            ["Events implied by Meta's average with ad set A off", f"{f(META_BUDGET, 0)} ÷ {f(META_AVG_A_OFF, 2)} = {f(implied, 2)}, the whole number nearest", f"{f(n_off, 0)}"],
            ["Average cost with ad set A off, from that count", f"{f(META_BUDGET, 0)} ÷ {f(n_off, 0)}", f"{f(META_BUDGET / n_off, 2)}"],
            ["Results lost by turning ad set A off", f"{f(META_EVENTS_ACB, 0)} − {f(n_off, 0)}", f"{f(META_EVENTS_ACB - n_off, 0)}"],
        ]),
    ])


# ---------------------------------------------------------------- 7. equal marginal cost across ad sets
# Illustrative inputs, not a benchmark: the cost of the next result in ad set s is a + b x, where x is how many
# results the ad set has already delivered (cost rises as the cheap opportunities are used up).
ADSETS = {"A": (2.0, 0.10), "B": (1.0, 0.30), "C": (1.5, 0.20)}
CAMPAIGN_BUDGET = 180


def spend_for(a, b, x):
    return a * x + b * x * x / 2


def results_for(a, b, s):
    """Results bought with spend s when the cost of the next result is a + b x."""
    return (-a + math.sqrt(a * a + 2 * b * s)) / b


def solve_marginal(sets, budget):
    """Highest-volume allocation: buy every result whose cost is at most lam; find lam that uses the budget."""
    lo, hi = 0.0, 1000.0
    for _ in range(200):
        lam = (lo + hi) / 2
        s = sum(spend_for(a, b, max(0.0, (lam - a) / b)) for a, b in sets.values())
        lo, hi = (lam, hi) if s < budget else (lo, lam)
    lam = (lo + hi) / 2
    return lam, {k: max(0.0, (lam - a) / b) for k, (a, b) in sets.items()}


def ex_allocation():
    lam, x = solve_marginal(ADSETS, CAMPAIGN_BUDGET)
    rows = []
    for k, (a, b) in ADSETS.items():
        sp = spend_for(a, b, x[k])
        rows.append([k, f(a, 2), f(b, 2), f(x[k], 1), f(sp, 1), f(sp / x[k], 2), f(a + b * x[k], 2)])
    tot = sum(x.values())
    rows.append(["**All**", "", "", f"**{f(tot, 1)}**", f"**{f(CAMPAIGN_BUDGET, 1)}**", f"**{f(CAMPAIGN_BUDGET / tot, 2)}**", ""])
    even = {k: results_for(a, b, CAMPAIGN_BUDGET / len(ADSETS)) for k, (a, b) in ADSETS.items()}
    avg_cost = {k: spend_for(*ADSETS[k], x[k]) / x[k] for k in ADSETS}
    worst = max(avg_cost, key=avg_cost.get)
    rest = {k: v for k, v in ADSETS.items() if k != worst}
    lam2, x2 = solve_marginal(rest, CAMPAIGN_BUDGET)
    return "\n".join([
        f"Inputs: {ILLUSTRATIVE}. The cost of the next result in ad set s is a + b × x, with x the results already delivered. "
        f"Campaign budget USD {f(CAMPAIGN_BUDGET, 0)}.", "",
        table(["Ad set", "a (USD)", "b (USD)", "Results x", "Spend (USD)", "Average cost per result (USD)", "Cost of the last result (USD)"], rows), "",
        f"- Common price of the last result, λ: {f(lam, 2)}. Every ad set stops where its next result would cost λ.",
        f"- Splitting the budget evenly ({f(CAMPAIGN_BUDGET / len(ADSETS), 0)} each) buys {f(sum(even.values()), 1)} results, "
        f"against {f(tot, 1)} when the budget follows the equal-price rule.",
        f"- The ad set with the highest average cost is {worst} ({f(avg_cost[worst], 2)}). Turning it off leaves "
        f"{f(sum(x2.values()), 1)} results for the same budget, {f(tot - sum(x2.values()), 1)} fewer, and the campaign "
        f"average cost per result rises from {f(CAMPAIGN_BUDGET / tot, 2)} to {f(CAMPAIGN_BUDGET / sum(x2.values()), 2)}.",
    ])


# ---------------------------------------------------------------- 8. Meta's breakdown-effect example
# Meta Help Centre example (simplified by Meta): final cost per result and spend of two placements.
BREAKDOWN = {"Facebook Stories": (1.10, 50), "Instagram Stories": (1.46, 450)}
DAY_ONE = {"Facebook Stories": 0.35, "Instagram Stories": 0.72}


def ex_breakdown():
    rows, res, spend = [], 0.0, 0.0
    for k, (cpa, sp) in BREAKDOWN.items():
        n = sp / cpa
        res += n
        spend += sp
        rows.append([k, f(DAY_ONE[k], 2), f(cpa, 2), f(sp, 0), f(n, 1)])
    shares = {k: sp / spend for k, (_, sp) in BREAKDOWN.items()}
    return "\n".join([
        "Inputs: Meta's Help Centre example (the cost per result on day one, the final cost per result and the spend are Meta's).", "",
        table(["Placement", "Day-one cost per result (USD)", "Final cost per result (USD)", "Spend (USD)", "Results = spend ÷ cost"], rows), "",
        f"- Together: {f(spend, 0)} buys {f(res, 1)} results, a blended cost per result of {f(spend / res, 2)}.",
        f"- Share of the spend: Instagram Stories {pct(shares['Instagram Stories'], 0)}, Facebook Stories {pct(shares['Facebook Stories'], 0)}.",
    ])


# ---------------------------------------------------------------- 9. ad set spend limits (Meta's example)
LIMIT_CAMPAIGN, LIMIT_SETS, LIMIT_EACH = 50, 5, 10   # Meta Help Centre example


def ex_limits():
    total = LIMIT_SETS * LIMIT_EACH
    after = (LIMIT_SETS - 1) * LIMIT_EACH
    return "\n".join([
        "Inputs: Meta's Help Centre example.", "",
        table(["Case", "Calculation", "Sum of the ad set maximums (USD)"], [
            ["Five ad sets", f"{LIMIT_SETS} × {f(LIMIT_EACH, 0)}", f(total, 0)],
            ["One ad set paused", f"{LIMIT_SETS - 1} × {f(LIMIT_EACH, 0)}", f(after, 0)],
        ]), "",
        f"- With a campaign budget of {f(LIMIT_CAMPAIGN, 0)}, the sum of the maximums falls to {f(after, 0)} after the pause, "
        f"so {f(LIMIT_CAMPAIGN - after, 0)} of the budget cannot be spent unless the other maximums are raised.",
    ])


EXAMPLES = {
    "total-value": ex_total_value,
    "calibration": ex_calibration,
    "price": ex_price,
    "patent-price": ex_patent_price,
    "pacing": ex_pacing,
    "patent": ex_patent,
    "flex": ex_flex,
    "meta-acb": ex_meta_acb,
    "allocation": ex_allocation,
    "breakdown": ex_breakdown,
    "limits": ex_limits,
}


# ---------------------------------------------------------------- page handling
def block_re(eid):
    return re.compile(rf"(<!-- example:{re.escape(eid)} -->)(.*?)(<!-- /example:{re.escape(eid)} -->)", re.S)


def norm(s):
    return "\n".join(line.rstrip() for line in s.strip().splitlines())


def main(argv):
    mode = argv[1] if len(argv) > 1 else ""
    rendered = {eid: fn() for eid, fn in EXAMPLES.items()}
    if mode == "":
        for eid, text in rendered.items():
            print(f"<!-- example:{eid} -->\n{text}\n<!-- /example:{eid} -->\n")
        return 0
    if mode not in ("--check", "--write"):
        print(__doc__)
        return 2
    target = Path(argv[2]) if len(argv) > 2 else PAGE
    if not target.exists():
        print(f"page not found: {target}")
        return 1
    page = target.read_text(encoding="utf-8")
    bad = 0
    for eid, text in rendered.items():
        m = block_re(eid).search(page)
        if not m:
            print(f"MISSING block: example:{eid}")
            bad += 1
            continue
        if mode == "--write":
            page = page[:m.start(2)] + "\n" + text + "\n" + page[m.end(2):]
        elif norm(m.group(2)) != norm(text):
            bad += 1
            old, new = norm(m.group(2)).splitlines(), norm(text).splitlines()
            for i in range(max(len(old), len(new))):
                a = old[i] if i < len(old) else "(nothing)"
                b = new[i] if i < len(new) else "(nothing)"
                if a != b:
                    print(f"DIFFERS example:{eid} line {i + 1}\n  page:   {a}\n  script: {b}")
                    break
    stray = re.findall(r"<!-- example:([a-z0-9-]+) -->", page)
    for eid in stray:
        if eid not in EXAMPLES:
            print(f"page has a block the script does not compute: example:{eid}")
            bad += 1
    if mode == "--write":
        target.write_text(page, encoding="utf-8")
        print(f"wrote {len(rendered) - bad} block(s) into {target.name}")
        return 1 if bad else 0
    print("OK: every worked-example block matches the script" if not bad else f"{bad} problem(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
