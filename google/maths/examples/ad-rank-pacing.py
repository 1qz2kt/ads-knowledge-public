#!/usr/bin/env python3
"""Worked examples for google/maths/ad-rank-pacing.md (roadmap card G-03). Python 3.9+, standard library only.

  python3 -I google/maths/examples/ad-rank-pacing.py                  print every example block (what the page must contain)
  python3 -I google/maths/examples/ad-rank-pacing.py --check [page]   exit 1 if a block in the page differs from the script
  python3 -I google/maths/examples/ad-rank-pacing.py --write [page]   rewrite the blocks in the page from the script

[page] is the path of a copy of the page to read (the mutation test passes a doctored copy); it defaults to the real page.

The page holds one block per example, between "<!-- example:ID -->" and "<!-- /example:ID -->", and the block is exactly
what this script prints for ID, so no number in a worked example is typed by hand. Inputs are either quoted from a
Google page (the comment above each input names it) or marked "illustrative input, not a benchmark". Google publishes
no Ad Rank formula: the money examples use the textbook rule of Varian (2007) and are not Google's calculation.
"""
import re
import sys
from decimal import ROUND_CEILING, ROUND_HALF_UP, Decimal
from pathlib import Path

PAGE = Path(__file__).resolve().parent.parent / "ad-rank-pacing.md"
ILLUSTRATIVE = "illustrative input, not a benchmark"


# ---------------------------------------------------------------- formatting
def rnd(x, nd):
    return Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_UP)


def f(x, nd=2):
    return f"{rnd(x, nd):,.{nd}f}"


def cents_up(x):
    """Round up to the next cent (Google: actual CPC is rounded up to the nearest billable unit, $0.01 in the U.S.)."""
    return Decimal(repr(round(float(x), 9))).quantize(Decimal("0.01"), rounding=ROUND_CEILING)


def usd(x, nd=2):
    return "$" + f(x, nd)


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    out += ["| " + " | ".join(str(c) for c in row) + " |" for row in rows]
    return "\n".join(out)


# ---------------------------------------------------------------- 1. Google's Ad Rank example (About Ad Rank page)
# Inputs quoted from Google's "About Ad Rank" page (read 2026-12-17): Ad Ranks 80, 50, 30, 10, -10, -30, -35;
# minimum Ad Rank to show anywhere 0; minimum for the top location 40. The page calls them illustrative.
G_RANKS = [("A", 80), ("B", 50), ("C", 30), ("D", 10), ("E", -10), ("F", -30), ("G", -35)]
G_MIN_ANY, G_MIN_TOP = 0, 40


def ex_google_rank():
    rows, top_pos, low_pos = [], 0, 0
    for name, ar in G_RANKS:
        if ar < G_MIN_ANY:
            rows.append([name, ar, "no", "none", "not eligible for any position"])
        elif ar >= G_MIN_TOP:
            top_pos += 1
            rows.append([name, ar, "yes", f"top location, position {top_pos}", f"clears {G_MIN_TOP}"])
        else:
            low_pos += 1
            rows.append([name, ar, "yes", f"below the results, position {low_pos}", f"clears {G_MIN_ANY}, misses {G_MIN_TOP}"])
    n_top = top_pos
    return "\n".join([
        f"Inputs: Google's own simplified numbers from the About Ad Rank page, minimum Ad Rank {G_MIN_ANY} to show anywhere and {G_MIN_TOP} for the top location.", "",
        table(["Advertiser", "Ad Rank", "Eligible to show", "Where it can show", "Why"], rows), "",
        f"- Eligible anywhere: {sum(1 for _, a in G_RANKS if a >= G_MIN_ANY)} of {len(G_RANKS)}. Eligible for the top location: {n_top}. Eligible only lower down: {low_pos}.",
        f"- Gap between the two top-location advertisers: {G_RANKS[0][1]} − {G_RANKS[1][1]} = {G_RANKS[0][1] - G_RANKS[1][1]} Ad Rank points. Margin of the lowest top-location advertiser over the threshold: {G_RANKS[1][1]} − {G_MIN_TOP} = {G_RANKS[1][1] - G_MIN_TOP}.",
    ])


# ---------------------------------------------------------------- 2. Google's pricing example (actual CPC page)
# Inputs quoted from the "actual CPC" page (read 2026-12-17): Ad Ranks 80, 50, 30, 10, 5; minimum 40 above the
# results, 8 below. The page gives no money amounts.
P_RANKS = [("A", 80), ("B", 50), ("C", 30), ("D", 10), ("E", 5)]
P_MIN_TOP, P_MIN_LOW = 40, 8


def locate(ranks, min_top, min_low):
    """Split advertisers into the top location, the lower location and those that do not show (Google's example:
    4 positions above the results, all clearing advertisers fit)."""
    top = [(n, a) for n, a in ranks if a >= min_top]
    rest = [(n, a) for n, a in ranks if a < min_top]
    low = [(n, a) for n, a in rest if a >= min_low]
    out = [(n, a) for n, a in rest if a < min_low]
    return top, low, out


def must_beat(group, minimum):
    """For each advertiser in one location: the Ad Rank it needs to hold its position, which is the larger of the
    next advertiser's Ad Rank and the minimum (Google: just enough to beat the one below, or the minimum)."""
    res = []
    for i, (n, a) in enumerate(group):
        below = group[i + 1][1] if i + 1 < len(group) else None
        need = max(below, minimum) if below is not None else minimum
        what = f"advertiser {group[i + 1][0]} ({below})" if below is not None else f"the minimum ({minimum})"
        res.append((n, a, what, need))
    return res


def ex_google_price():
    top, low, out = locate(P_RANKS, P_MIN_TOP, P_MIN_LOW)
    rows = []
    for loc, grp, mn in (("above the results", top, P_MIN_TOP), ("below the results", low, P_MIN_LOW)):
        for n, a, what, need in must_beat(grp, mn):
            rows.append([n, a, loc, what, need, a - need])
    for n, a in out:
        rows.append([n, a, "does not show", f"falls below the minimum ({P_MIN_LOW})", "none", "none"])
    return "\n".join([
        "Inputs: Google's own simplified numbers from the actual CPC page. Google gives no money amounts.", "",
        table(["Advertiser", "Ad Rank", "Location", "Must just beat", "Ad Rank needed to hold the position", "Cushion (Ad Rank − needed)"], rows), "",
        f"- Above the results the minimum is {P_MIN_TOP}, so only {len(top)} of {len(P_RANKS)} advertisers qualify; below the results the minimum is {P_MIN_LOW}, so {len(low)} of the remaining {len(P_RANKS) - len(top)} show and {len(out)} does not.",
        "- The Ad Rank needed to hold a position is a quantity in Ad Rank points. Turning it into a price per click needs a rule that links points to money, which Google does not publish (section 4.3).",
    ])


# ---------------------------------------------------------------- 3. money version under Varian's rule (theory)
# Illustrative: bids in USD per click, a quality index with no published scale, Ad Rank = quality x bid
# (Varian 2007, section 8). Thresholds borrowed from Google's example (40 above, 8 below); all else illustrative.
V_ADS = [("A", 10.0, 8), ("B", 25.0, 2), ("C", 6.0, 5), ("D", 5.0, 2), ("E", 1.0, 5)]


def varian_prices(ads, min_top, min_low):
    ranked = sorted(((n, b, e, b * e) for n, b, e in ads), key=lambda t: -t[3])
    top, low, out = locate([(n, ar) for n, b, e, ar in ranked], min_top, min_low)
    info = {n: (b, e, ar) for n, b, e, ar in ranked}
    rows = []
    for loc, grp, mn in (("above", top, min_top), ("below", low, min_low)):
        for n, a, what, need in must_beat(grp, mn):
            b, e, ar = info[n]
            price = cents_up(need / e)
            rows.append((n, b, e, ar, loc, need, price))
    for n, a in out:
        b, e, ar = info[n]
        rows.append((n, b, e, ar, "none", None, None))
    return rows


def ex_varian_price():
    rows = varian_prices(V_ADS, P_MIN_TOP, P_MIN_LOW)
    tab = []
    for n, b, e, ar, loc, need, price in rows:
        if price is None:
            tab.append([n, usd(b), e, f(ar, 0), "does not show", f"{usd(P_MIN_LOW / e)} would be needed", "none", "no"])
        else:
            tab.append([n, usd(b), e, f(ar, 0), loc + " the results", f(need, 0), usd(price), "yes" if price <= Decimal(repr(b)) else "NO"])
    qrows = []
    for e in (2, 4, 8, 16):
        qrows.append([e, f(50, 0), usd(cents_up(50 / e)), usd(50 / e, 4)])
    return "\n".join([
        f"Inputs: {ILLUSTRATIVE}. Bids, the quality index and the rule Ad Rank = quality × bid are illustrative or from theory, not Google's numbers; only the minimums 40 and 8 are borrowed from Google's example.", "",
        table(["Advertiser", "Bid (USD per click)", "Quality index", "Ad Rank = quality × bid", "Location", "Ad Rank needed to hold the position", "Price per click = needed ÷ quality, rounded up to the cent", "Price at or below bid"], tab), "",
        f"- Advertiser B bids the most ({usd(25)}) and still ranks second, because its quality index is lower than A's. Advertiser A bids {usd(10)} and ranks first.",
        f"- B pays {usd(rows[1][6])} because the binding requirement above the results is the minimum {P_MIN_TOP}, not an advertiser: {P_MIN_TOP} ÷ {rows[1][2]} = {f(P_MIN_TOP / rows[1][2], 2)}.",
        f"- A pays {usd(rows[0][6])} = {f(rows[0][5], 0)} ÷ {rows[0][2]}: the bid at which its Ad Rank just reaches B's {f(rows[1][3], 0)}.",
        f"- E would need a bid of {P_MIN_LOW} ÷ {V_ADS[4][2]} = {usd(P_MIN_LOW / V_ADS[4][2])} to clear the minimum {P_MIN_LOW} below the results; it bids {usd(V_ADS[4][1])}, so it does not show.", "",
        "The same rival, for different quality. Advertiser A must stay above Ad Rank 50 whatever its quality; the price is 50 ÷ quality:", "",
        table(["Quality index", "Ad Rank to beat", "Price per click, rounded up", "Unrounded"], qrows),
    ])


# ---------------------------------------------------------------- 4. next-bid price against the harm-on-others price
# Illustrative: values per click and click-through rates by position (no quality term, to isolate the pricing rule).
VALUES = [8.0, 5.0, 3.0, 1.0]       # advertisers in rank order; the fourth is the first one left out (3 positions)
CTR = [0.30, 0.20, 0.10, 0.0]       # click-through rate of positions 1 to 3; position 4 does not exist
VALUES_ALT = [8.0, 5.0, 2.0, 1.0]   # the third advertiser's value changes from 3 to 2


def gsp_prices(bids):
    """Varian 2007, section 1: the price per click in slot s is the bid of the advertiser immediately below."""
    return [bids[s + 1] for s in range(len(CTR) - 1)]


def vcg_prices(values):
    """Varian 2007, equations 14 and 15: the payment of the advertiser in slot s is the sum over lower slots t of
    v_t (x_(t-1) - x_t); per click, divide by x_s. Slot index here starts at 0, the first excluded bidder is index 3."""
    out = []
    for s in range(len(CTR) - 1):
        total = sum(values[t] * (CTR[t - 1] - CTR[t]) for t in range(s + 1, len(values)))
        out.append(total / CTR[s])
    return out


def ex_gsp_vcg():
    g0, v0 = gsp_prices(VALUES), vcg_prices(VALUES)
    g1, v1 = gsp_prices(VALUES_ALT), vcg_prices(VALUES_ALT)
    rows = []
    for s in range(3):
        rows.append([f"Position {s + 1}", f(CTR[s], 2), usd(g0[s]), usd(v0[s]), usd(g1[s]), usd(v1[s])])
    first = (VALUES[1] * (CTR[0] - CTR[1]) + VALUES[2] * (CTR[1] - CTR[2]) + VALUES[3] * (CTR[2] - CTR[3])) / CTR[0]
    return "\n".join([
        f"Inputs: {ILLUSTRATIVE}. Four advertisers with values per click {', '.join(usd(v) for v in VALUES)}; three positions with click-through rates {', '.join(f(c, 2) for c in CTR[:3])}; bids equal values; no quality term.", "",
        table(["Position", "Click-through rate", "Next-bid price", "Harm-on-others price", "Next-bid price if the third value is $2.00", "Harm-on-others price if the third value is $2.00"], rows), "",
        f"- Position 1 under the harm-on-others rule: ({usd(VALUES[1])} × ({f(CTR[0], 2)} − {f(CTR[1], 2)}) + {usd(VALUES[2])} × ({f(CTR[1], 2)} − {f(CTR[2], 2)}) + {usd(VALUES[3])} × ({f(CTR[2], 2)} − {f(CTR[3], 2)})) ÷ {f(CTR[0], 2)} = {usd(first)}.",
        f"- Lowering the third advertiser's value moves the position 1 price from {usd(v0[0])} to {usd(v1[0])} under the harm-on-others rule and leaves it at {usd(g0[0])} under the next-bid rule.",
        f"- The harm-on-others price is never above the next-bid price in these inputs: position 1 {usd(v0[0])} against {usd(g0[0])}, position 2 {usd(v0[1])} against {usd(g0[1])}, position 3 {usd(v0[2])} against {usd(g0[2])}.",
    ])


# ---------------------------------------------------------------- 5. ad schedules, daily and monthly limits
# Google's rules (16913225 and 10486637, read 2026-12-17): daily limit 2 x D, monthly limit 30.4 x D, pacing aims at
# 30.4 x D; for n active days the maximum is 2 x D x n when n <= 15 and 30.4 x D when n >= 16.
DAILY_MULT, MONTHLY_DAYS = 2, 30.4


def monthly_max(d, n):
    return DAILY_MULT * d * n if n <= 15 else MONTHLY_DAYS * d


def budget_for(goal, n):
    return goal / (DAILY_MULT * n) if n <= 15 else goal / MONTHLY_DAYS


def ex_schedule():
    assert all(abs(monthly_max(1, n) - min(MONTHLY_DAYS, DAILY_MULT * n)) < 1e-9 for n in range(1, 32))
    cases = [("Google example 1", 100, 20, 2000), ("Google example 2", 100, 10, 1000), ("Google example 3", 200, 10, 2000)]
    rows = []
    for label, d, n, goal in cases:
        pace = MONTHLY_DAYS * d
        mx = monthly_max(d, n)
        rows.append([label, usd(d, 0), n, usd(d * n, 0), usd(pace, 0), usd(mx, 0), "daily limit" if mx < pace else "monthly limit", usd(budget_for(goal, n), 2)])
    sweep = []
    for n in (5, 10, 15, 16, 20, 31):
        mx = monthly_max(100, n)
        sweep.append([n, usd(DAILY_MULT * 100 * n, 0), usd(MONTHLY_DAYS * 100, 0), usd(mx, 0), "daily limit" if DAILY_MULT * 100 * n < MONTHLY_DAYS * 100 else "monthly limit"])
    cross = MONTHLY_DAYS / DAILY_MULT
    return "\n".join([
        "Inputs: Google's three published examples from the June 2026 pacing page (daily budget, active days and goal as Google gives them), then a sweep with a daily budget of $100 that is " + ILLUSTRATIVE + ".", "",
        table(["Case", "Daily budget", "Active days", "Old pacing target (D × n)", "New pacing target (D × 30.4)", "Maximum a month can cost", "What binds", "Daily budget for the goal"], rows), "",
        f"- Daily budget needed for the first goal: {usd(2000)} ÷ {MONTHLY_DAYS} = {usd(budget_for(2000, 20))}, which Google rounds to about $66.",
        f"- The two limits meet where 2 × n = {MONTHLY_DAYS}, that is n = {f(cross, 1)}: with 15 active days the daily limit allows {f(DAILY_MULT * 15, 0)} budget-days, below {MONTHLY_DAYS}; with 16 it allows {f(DAILY_MULT * 16, 0)}, above {MONTHLY_DAYS}. This is why Google's rule switches between 15 and 16 days.", "",
        "Sweep with a daily budget of $100:", "",
        table(["Active days", "Daily limit × days (2 × D × n)", "Monthly limit (30.4 × D)", "Maximum a month can cost", "What binds"], sweep),
    ])


# ---------------------------------------------------------------- 6. served cost, billed cost, a changed budget
# Google's examples (spending-limit page and billing page): $10 daily budget, $23 served on a day, $310 served in a
# month. The 314 example is the one module 01 section 2.4 uses (illustrative input, not a benchmark).
def ex_limits():
    d = 10
    daily, monthly = DAILY_MULT * d, MONTHLY_DAYS * d
    served_day, served_month = 23, 310
    high_days, high_spend, quiet_days, quiet_spend = 4, 20, 26, 9
    served = high_days * high_spend + quiet_days * quiet_spend
    spent, new_d, left = 103, 10, 7
    return "\n".join([
        f"Inputs: the $10 daily budget, the $23 and $310 served, and the $103 spent with {left} days left at $10 a day are Google's own examples; the month of {high_days} busy and {quiet_days} quiet days is {ILLUSTRATIVE} (it is the one used in module 01).", "",
        table(["Quantity", "Working", "Result"], [
            ["Daily spending limit", f"{usd(d, 0)} × {DAILY_MULT}", usd(daily, 0)],
            ["Monthly spending limit", f"{usd(d, 0)} × {MONTHLY_DAYS}", usd(monthly, 0)],
            ["Billed on the $23 day", f"smaller of {usd(served_day, 0)} and {usd(daily, 0)}", usd(min(served_day, daily), 0)],
            ["Google covers on that day", f"{usd(served_day, 0)} − {usd(daily, 0)}", usd(served_day - daily, 0)],
            ["Billed on the $310 month", f"smaller of {usd(served_month, 0)} and {usd(monthly, 0)}", usd(min(served_month, monthly), 0)],
            ["Google covers over that month", f"{usd(served_month, 0)} − {usd(monthly, 0)}", usd(served_month - monthly, 0)],
            [f"Served in a month with {high_days} days at {usd(high_spend, 0)} and {quiet_days} at {usd(quiet_spend, 0)}", f"{high_days} × {high_spend} + {quiet_days} × {quiet_spend}", usd(served, 0)],
            ["Billed in that month", f"smaller of {usd(served, 0)} and {usd(monthly, 0)}", usd(min(served, monthly), 0)],
            ["Monthly limit after a mid-month change", f"{usd(spent, 0)} + {usd(new_d, 0)} × {left}", usd(spent + new_d * left, 0)],
        ]), "",
        f"- Every day in that month stayed at or below the daily limit of {usd(daily, 0)}, so no single day broke a rule; the month as a whole was {usd(served - monthly, 0)} over the monthly limit, and that part is not billed.",
    ])


# ---------------------------------------------------------------- 7. pacing as a price on the budget (theory)
# Illustrative: ten auctions, each with a value v to the advertiser and the price d it would pay if it won.
PACE_V = [12, 10, 9, 8, 8, 6, 5, 4, 3, 2]
PACE_D = [4, 5, 3, 2, 6, 2, 4, 1, 2, 1]
PACE_BUDGET = 18


def spend_at(mu):
    return sum(d for v, d in zip(PACE_V, PACE_D) if v / (1 + mu) >= d)


def best_mu():
    """Smallest breakpoint mu = v/d - 1 (or 0) whose spend fits the budget, as in Balseiro, Lu and Mirrokni section 6.2."""
    cands = sorted({0.0} | {v / d - 1 for v, d in zip(PACE_V, PACE_D)})
    return next(m for m in cands if spend_at(m) <= PACE_BUDGET)


def ex_pacing():
    mu = best_mu()
    cands = sorted({0.0} | {v / d - 1 for v, d in zip(PACE_V, PACE_D)})
    lower = [m for m in cands if m < mu]
    rows = []
    for i, (v, d) in enumerate(zip(PACE_V, PACE_D), 1):
        bid = v / (1 + mu)
        rows.append([i, v, d, f(v / d, 2), f(bid, 2), "win" if bid >= d else "lose"])
    wins = [(v, d) for v, d in zip(PACE_V, PACE_D) if v / (1 + mu) >= d]
    free = [(v, d) for v, d in zip(PACE_V, PACE_D)]
    return "\n".join([
        f"Inputs: {ILLUSTRATIVE}. Ten auctions, values v and prices d as listed, and a budget of {PACE_BUDGET}; all in the same made-up money unit.", "",
        table(["Auction", "Value v", "Price d if won", "v ÷ d", f"Bid v ÷ (1 + μ), μ = {f(mu, 2)}", "Result"], rows), "",
        f"- Without a budget, bidding v wins all {len(free)} auctions, spends {sum(d for _, d in free)} and gains {sum(v - d for v, d in free)} (the sum of v − d).",
        f"- With the budget of {PACE_BUDGET}, μ = {f(mu, 2)} is the largest multiplier that still wins the same auctions: any μ above {f(lower[-1], 2)} up to {f(mu, 2)} gives {len(wins)} wins, spend {sum(d for _, d in wins)} and gain {sum(v - d for v, d in wins)}.",
        f"- At μ = {f(lower[-1], 2)} the tie at v ÷ d = {f(1 + lower[-1], 2)} is won (ties go to the advertiser, as in the paper) and the spend is {spend_at(lower[-1])}, above the budget. The auctions lost at μ = {f(mu, 2)} are those with v ÷ d below {f(1 + mu, 2)}.",
    ])


EXAMPLES = {
    "google-rank": ex_google_rank,
    "google-price": ex_google_price,
    "varian-price": ex_varian_price,
    "gsp-vcg": ex_gsp_vcg,
    "schedule": ex_schedule,
    "limits": ex_limits,
    "pacing": ex_pacing,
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
