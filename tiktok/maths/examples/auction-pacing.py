#!/usr/bin/env python3
"""Worked examples for tiktok/maths/auction-pacing.md (roadmap card T-06). Python 3.9+, standard library only.

  python3 -I tiktok/maths/examples/auction-pacing.py                  print every example block (what the page must contain)
  python3 -I tiktok/maths/examples/auction-pacing.py --check [page]   exit 1 if a block in the page differs from the script
  python3 -I tiktok/maths/examples/auction-pacing.py --write [page]   rewrite the blocks in the page from the script

[page] is the path of a copy of the page to read (the mutation test passes a doctored copy); it defaults to the real page.

The page holds one block per example, between "<!-- example:ID -->" and "<!-- /example:ID -->", and the block is exactly
what this script prints for ID, so no number in a worked example is typed by hand. Inputs are either quoted from a
TikTok page (the comment above each input names it) or marked "illustrative input, not a benchmark". TikTok publishes
no auction formula and no price rule: the ranking and pacing examples use textbook rules (Varian 2007; Balseiro, Lu and
Mirrokni 2023) and are not TikTok's calculation.
"""
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

PAGE = Path(__file__).resolve().parent.parent / "auction-pacing.md"


# ---------------------------------------------------------------- formatting
def rnd(x, nd):
    return Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_UP)


def f(x, nd=2):
    return f"{rnd(x, nd):,.{nd}f}"


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    out += ["| " + " | ".join(str(c) for c in row) + " |" for row in rows]
    return "\n".join(out)


# ---------------------------------------------------------------- 1. ranking by bid x quality, next-score pricing (theory)
# Illustrative inputs, not a benchmark. TikTok gives no quality scale and no price rule. The rule is Varian (2007),
# International Journal of Industrial Organization 25, section 8 and equation 20: rank by quality x bid; each advertiser
# pays the least bid that keeps its place, q = b(next) x e(next) / e(own).
ADS = [("A", 4.00, 1.0), ("B", 3.00, 1.5), ("C", 2.50, 1.0), ("D", 1.00, 2.0)]  # name, bid, quality index


def varian(ads):
    ranked = sorted(ads, key=lambda a: a[1] * a[2], reverse=True)
    out = []
    for i, (n, b, e) in enumerate(ranked):
        score = b * e
        if i + 1 < len(ranked):
            nn, nb, ne = ranked[i + 1]
            price = nb * ne / e
        else:
            price = None
        out.append((n, b, e, score, price))
    return out


def ex_theory_rank():
    res = varian(ADS)
    rows = []
    for pos, (n, b, e, sc, pr) in enumerate(res, 1):
        rows.append([pos, n, f(b), f(e, 1), f(sc), "none shown (no ad below)" if pr is None else f(pr)])
    bid_order = [a[0] for a in sorted(ADS, key=lambda a: a[1], reverse=True)]
    score_order = [r[0] for r in res]
    a_n, a_b, a_e, a_s, a_p = res[0]
    pos = {r[0]: i for i, r in enumerate(res)}
    d_score, c_score = ADS[3][1] * ADS[3][2], ADS[2][1] * ADS[2][2]
    verb = "above" if pos["D"] < pos["C"] else "below"
    assert (d_score > c_score) == (verb == "above"), "ranking sentence disagrees with the computed order"
    quality_line = (f"- Ad D bids {f(ADS[3][1])}, the lowest bid; its quality index {f(ADS[3][2], 1)} lifts its score to {f(d_score)}, "
                    f"which still ranks {verb} ad C at {f(c_score)}. Quality moves a score, and does not always change the place.")
    return "\n".join([
        "Inputs: illustrative input, not a benchmark. Bids and quality indices are round numbers we chose; TikTok publishes neither a quality scale nor a price rule.", "",
        table(["Place", "Ad", "Bid", "Quality index", "Score (bid × quality)", "Price to keep the place (next score ÷ own quality)"], rows), "",
        f"- Order by bid alone: {', '.join(bid_order)}. Order by score: {', '.join(score_order)}.",
        f"- The top ad bids {f(a_b)} and would pay {f(a_p)}: the second score {f(res[1][3])} divided by its own quality {f(a_e, 1)}.",
        quality_line,
    ])


# ---------------------------------------------------------------- 2. pacing as a price on the budget (theory)
# Illustrative inputs, not a benchmark. Balseiro, Lu and Mirrokni (Operations Research 71(1), 2023; read as arXiv
# 2011.10124v3, section 6.2): in repeated second-price auctions with a budget, bid x = v / (1 + mu), mu >= 0 the price of
# the budget; the winner pays the highest competing bid d.
V = 10.0
COMPETING = [3, 4, 5, 5, 6, 7, 7, 8, 9, 9, 10, 12]  # highest rival bid in each of 12 auctions
BUDGET = 60.0


def run_pacing(mu):
    bid = V / (1 + mu)
    spend = sum(d for d in COMPETING if bid >= d)
    wins = sum(1 for d in COMPETING if bid >= d)
    surplus = sum(V - d for d in COMPETING if bid >= d)
    return bid, wins, spend, surplus


def best_mu():
    for k in range(0, 201):
        mu = k / 100
        if run_pacing(mu)[2] <= BUDGET:
            return mu
    return None


def ex_pacing():
    mu_star = best_mu()
    mus = sorted({0.0, 0.25, mu_star, 1.0})
    seen, rows = set(), []
    for mu in mus:
        if mu in seen:
            continue
        seen.add(mu)
        bid, wins, spend, surplus = run_pacing(mu)
        rows.append([f(mu), f(bid), wins, f(spend), "yes" if spend <= BUDGET else "no", f(surplus)])
    b0 = run_pacing(0)
    bs = run_pacing(mu_star)
    return "\n".join([
        f"Inputs: illustrative input, not a benchmark. Value per auction {f(V)}, budget {f(BUDGET)}, {len(COMPETING)} auctions, highest rival bids {', '.join(str(d) for d in COMPETING)}.", "",
        table(["Price of the budget μ", "Bid = value ÷ (1 + μ)", "Auctions won", "Spend", "Within budget", "Value minus price, summed"], rows), "",
        f"- With no budget price (μ = 0) the bid is {f(V)} and the spend is {f(b0[2])}, which is {f(b0[2] - BUDGET)} over the budget of {f(BUDGET)}.",
        f"- The smallest μ on a grid of 0.01 that keeps spend within the budget is {f(mu_star)}: the bid falls to {f(bs[0])}, {bs[1]} auctions are won and spend is {f(bs[2])}.",
        "- The advertiser still pays the rival's bid, never its own: shading the bid changes which auctions are won, not the price of a win.",
    ])


# ---------------------------------------------------------------- 3. dynamic daily budget (TikTok's own example)
# TikTok's dynamic daily budget page: daily budget 50 USD; daily spend can range from 37.50 to 62.50; weekly spend is
# capped at 7 x the daily budget (350 USD); the daily cap is 125% of the daily budget. The developer page says the same
# in the enum for BUDGET_MODE_DYNAMIC_DAILY_BUDGET. The mix of days below is our arithmetic.
D = 50.0
CAP_FACTOR = 1.25
LOW_STATED = 37.50


def ex_dynamic():
    high = D * CAP_FACTOR
    week_cap = 7 * D
    rows = []
    for k in range(0, 8):
        total = k * high + (7 - k) * LOW_STATED
        rows.append([k, 7 - k, f(total), "within" if total <= week_cap else "over"])
    k_max = max(k for k in range(0, 8) if k * high + (7 - k) * LOW_STATED <= week_cap)
    return "\n".join([
        f"Inputs: TikTok's example, a daily budget of {f(D)}; the stated daily range {f(LOW_STATED)} to {f(high)}; the weekly cap of 7 times the daily budget.", "",
        f"- Highest day: {f(D)} × {CAP_FACTOR} = {f(high)}. Weekly cap: 7 × {f(D)} = {f(week_cap)}.",
        f"- The stated lowest day is {f(LOW_STATED)}, which is {f(LOW_STATED / D * 100, 0)}% of the daily budget; the highest day is {f(high / D * 100, 0)}%.", "",
        table(["Days at the highest spend", "Days at the stated lowest spend", "Week total", "Against the weekly cap"], rows), "",
        f"- If every other day were at the stated lowest spend, at most {k_max} days could be at the highest in one week.",
        f"- Seven days at the highest would total {f(7 * high)}, {f(7 * high - week_cap)} over the weekly cap, so the cap and not the daily limit decides.",
    ])


# ---------------------------------------------------------------- 4. lifetime budgets, partial days, hourly shares
# 31 scheduled days x 20 = 620 (TikTok's own example on the budget page); a 1 bid over 30 days x 20 = 600 (suspicious-
# behaviour page example); 3,000 unspent over 30 days counts as 100 a day (same page). The 120, 6 hours and 240, 25%
# inputs are illustrative inputs, not a benchmark; the rules (proportional hours; hourly shares of the daily budget)
# are TikTok's.
MIN_AD_GROUP_DAILY = 20


def ex_lifetime():
    r1 = 31 * MIN_AD_GROUP_DAILY
    r2 = 20 * 1 * 30
    r3 = 3000 / 30
    r4 = 120 * 6 / 24
    r5 = 240 * 0.25
    r6 = 240 - r5
    return "\n".join([
        table(["Rule", "Inputs", "Result", "Inputs from"], [
            ["Lifetime minimum for an ad group: scheduled days × the daily minimum", f"31 days × {MIN_AD_GROUP_DAILY}", f(r1), "TikTok's own example"],
            ["Ad group lifetime budget: 20 × bid × campaign days", "20 × 1 × 30", f(r2), "TikTok's own example"],
            ["Unspent lifetime budget counted per day: unspent ÷ days", "3,000 ÷ 30", f(r3), "TikTok's own example"],
            ["Partial day: daily budget × hours left ÷ 24", "120 × 6 ÷ 24", f(r4), "illustrative input, not a benchmark"],
            ["Hourly share: daily budget × share", "240 × 25%", f(r5), "illustrative input, not a benchmark"],
        ]), "",
        f"- Left for the other hours in the last row: 240 − {f(r5)} = {f(r6)}, which is 75% of the daily budget.",
    ])


# ---------------------------------------------------------------- 5. budget-to-bid ratios the pages state
# Ratios are TikTok's (budget >= 20 x bid at ad group level; Target Cost per Result budget >= 10 x CPA bid; each CBO
# ad group >= 5 x target CPA). The bid and CPA are illustrative inputs, not a benchmark.
def ex_ratios():
    bid, cpa, groups = 2.00, 12.00, 4
    return "\n".join([
        f"Inputs: illustrative input, not a benchmark: a bid of {f(bid)}, a target CPA of {f(cpa)}, {groups} ad groups.", "",
        table(["Rule stated by TikTok", "Arithmetic", "Result"], [
            ["Ad group daily budget at least 20 × the bid", f"20 × {f(bid)}", f(20 * bid)],
            ["Target Cost per Result budget at least 10 × the CPA bid", f"10 × {f(cpa)}", f(10 * cpa)],
            ["Each ad group in a CBO campaign at least 5 × the target CPA", f"5 × {f(cpa)}", f(5 * cpa)],
            ["Campaign budget room for the ad groups in that last row (our sum)", f"{groups} × {f(5 * cpa)}", f(groups * 5 * cpa)],
        ]),
    ])


# ---------------------------------------------------------------- 6. splitting a budget across ad groups (our reasoning)
# Illustrative inputs, not a benchmark. TikTok states no allocation rule. Toy model: results = a x sqrt(spend). Marginal
# results per unit spent = a / (2 sqrt(spend)); equalising it across ad groups gives spend proportional to a squared.
GROUPS = [("Ad group 1", 2.0), ("Ad group 2", 1.0)]
TOTAL = 100.0


def results(a, s):
    return a * s ** 0.5


def ex_cbo():
    tot_a2 = sum(a * a for _, a in GROUPS)
    even = [TOTAL / len(GROUPS)] * len(GROUPS)
    opt = [TOTAL * a * a / tot_a2 for _, a in GROUPS]
    rows = []
    for (n, a), se, so in zip(GROUPS, even, opt):
        rows.append([n, f(a, 1), f(se), f(results(a, se)), f(so), f(results(a, so))])
    r_even = sum(results(a, s) for (_, a), s in zip(GROUPS, even))
    r_opt = sum(results(a, s) for (_, a), s in zip(GROUPS, opt))
    return "\n".join([
        f"Inputs: illustrative input, not a benchmark. Results = a × √spend, a total budget of {f(TOTAL)}, and the two values of a below.", "",
        table(["", "a", "Even split: spend", "Even split: results", "Equal-marginal split: spend", "Equal-marginal split: results"], rows), "",
        f"- Total results: even split {f(r_even)}, equal-marginal split {f(r_opt)}, a gain of {f((r_opt / r_even - 1) * 100, 1)}%.",
        "- The gain exists only because the toy curve says the first ad group turns money into results faster; TikTok states no such curve.",
    ])


EXAMPLES = {
    "theory-rank": ex_theory_rank,
    "pacing": ex_pacing,
    "dynamic": ex_dynamic,
    "lifetime": ex_lifetime,
    "ratios": ex_ratios,
    "cbo": ex_cbo,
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
    for eid in re.findall(r"<!-- example:([a-z0-9-]+) -->", page):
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
