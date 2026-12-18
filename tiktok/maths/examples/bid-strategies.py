#!/usr/bin/env python3
"""Worked examples for tiktok/maths/bid-strategies.md (roadmap card T-08). Python 3.9+, standard library only.

  python3 -I tiktok/maths/examples/bid-strategies.py --print          print every computed value and table
  python3 -I tiktok/maths/examples/bid-strategies.py --check [page]   exit 1 if the page and the script disagree
  python3 -I tiktok/maths/examples/bid-strategies.py --write [page]   rewrite the marked values in the page
  python3 -I tiktok/maths/examples/bid-strategies.py --selftest       check the search code against closed-form cases

[page] is the path of a copy of the page to read (the mutation test passes a doctored copy); it defaults to the real page.

The page marks computed numbers as <!--c:KEY-->value<!--/c--> and whole tables as <!--table:KEY--> ... <!--/table-->.
Every sentence on the page that states a comparison, an order or an overlap is built here from the computed values and
asserted, so --check fails if a sentence and the numbers disagree. TikTok publishes no formula for any bid strategy.
The toy auctions below are illustrative inputs, not a benchmark and not TikTok data. The optimisation problems are
textbook theory (Aggarwal, Badanidiyuru and Mehta, WINE 2019; Balseiro and co-authors) solved by brute force over every
subset of the eight auctions, so no greedy rule is assumed. Figures marked "TikTok" come from TikTok pages named on the page.
"""
import argparse
import itertools
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_PAGE = os.path.join(HERE, "..", "bid-strategies.md")

# ---- illustrative inputs (round numbers, not benchmarks): name, price to win, expected conversions if won, value of one conversion
AUCTIONS = [("A", 2.00, 0.20, 30), ("B", 2.50, 0.15, 30), ("C", 2.00, 0.10, 90), ("D", 3.00, 0.12, 30),
            ("E", 2.00, 0.06, 120), ("F", 2.50, 0.05, 30), ("G", 3.00, 0.04, 100), ("H", 2.00, 0.02, 30)]
BUDGET = 12.00                    # illustrative budget for the period
CAPS = [15, 20, 40]               # illustrative targets / caps, money per conversion
LAST7_ROAS = 3.0                  # illustrative last-7-day ROAS (module 00 section 2.6 uses the same round number)
ROAS_RULE = 0.80                  # TikTok blog, 26 June 2022: enter a Minimum ROAS bid of about 80% of the last 7 days' ROAS
FLOORS = [None, 2.4, 3.0, 4.5, 6.0]   # 2.4 = 80% of 3.0, computed below; the rest illustrative
# TikTok's bid-change figures (page and date named on the page): (label, step, days between changes or None)
BID_STEPS = [("AEO bid during the learning phase (App event optimization page, August 2026)", 0.10, None),
             ("Smart+ Web bid after the first 7 days (Smart+ Web page, April 2025)", 0.15, 2),
             ("Gross Revenue bid after 3 days (Gross Revenue page, February 2025)", 0.20, 2),
             ("Target Cost per Result, low budget use: raise by at least (bidding best practices, August 2026)", 0.20, None),
             ("AEO later adjustments never above (App event optimization page, August 2026)", 0.50, None)]
# Hybrid Bidding tips (September 2026): switch after at least 5 conversions and 3 days; bid = average CPA of the past 3 days.
# Illustrative three days (spend, conversions); TikTok does not say which average.
HYB_DAYS = [(60.0, 2), (80.0, 4), (90.0, 3)]
HYB_MIN_CONV, HYB_MIN_DAYS = 5, 3
# Bid protection examples TikTok states: (page, bid, spend, conversions, stated credit)
BP_TCPR = [("Smart+ Sales page", 10.0, 500.0, 25, 200.0), ("Smart+ App installs page", 10.0, 500.0, 25, 200.0)]
BP_ROAS = ("Smart+ App installs page", 0.8, 60.0, 100.0, 25.0)       # ROAS bid, conversion value, spend, stated credit
BP_CAP3 = ("Incentive offer page", 10.0, 18.0, 25, 200.0)             # cost cap bid, actual CPA, conversions, stated credit
BP_ROAS3 = ("Incentive offer page", 2.0, 100.0, 80.0, 50.0)           # ROAS bid, value, spend, stated expected spend
BP_BUFFER = 1.2                    # TikTok: eligible when billing ratio is above 1.2 times the bid


# ---------------------------------------------------------------- formatting
def m(x, nd=2):
    return f"{x:,.{nd}f}"


def pct(x, nd=0):
    return f"{100 * x:.{nd}f}%"


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def names(sel):
    return ", ".join(a[0] for a in AUCTIONS if a[0] in sel) or "none"


# ---------------------------------------------------------------- the search over every subset of auctions
SUBSETS = []
for mask in range(1 << len(AUCTIONS)):
    chosen = [AUCTIONS[i] for i in range(len(AUCTIONS)) if mask >> i & 1]
    SUBSETS.append((frozenset(a[0] for a in chosen), sum(a[1] for a in chosen), sum(a[2] for a in chosen),
                    sum(a[2] * a[3] for a in chosen)))
EPS = 1e-9


def solve(objective, budget=BUDGET, avg_cost_cap=None, roas_floor=None, per_auction_cap=None):
    """Best subset: most conversions ('conv') or most value ('value') with spend <= budget, optionally average cost per
    conversion <= avg_cost_cap, value/spend >= roas_floor, and every won auction's cost per conversion <= per_auction_cap.
    Ties go to the lower spend, then the smaller set, so the answer is the same on every run."""
    best = None
    for sel, spend, conv, val in SUBSETS:
        if spend > budget + EPS:
            continue
        if avg_cost_cap is not None and spend > avg_cost_cap * conv + EPS:
            continue
        if roas_floor is not None and val + EPS < roas_floor * spend:
            continue
        if per_auction_cap is not None and any(a[1] / a[2] > per_auction_cap + EPS for a in AUCTIONS if a[0] in sel):
            continue
        obj = conv if objective == "conv" else val
        key = (-round(obj, 9), round(spend, 9), len(sel), sorted(sel))
        if best is None or key < best[0]:
            best = (key, sel, spend, conv, val)
    _, sel, spend, conv, val = best
    return {"sel": sel, "spend": spend, "conv": conv, "value": val}


def cpa(a):
    return a[1] / a[2]


def vpd(a):
    return a[2] * a[3] / a[1]


def top_cost(sel):
    cs = [cpa(a) for a in AUCTIONS if a[0] in sel]
    return max(cs) if cs else None


def avg_cost(r):
    return r["spend"] / r["conv"] if r["conv"] else None


def steps_to_double(step):
    n = 0
    x = 1.0
    while x < 2.0 - EPS:
        x *= 1 + step
        n += 1
    return n


# ---------------------------------------------------------------- compute every value and table
def compute():
    V, T = {}, {}
    # --- toy auctions table
    rows = [[a[0], m(a[1]), f"{a[2]:.2f}", f"${a[3]}", m(cpa(a)), m(vpd(a))] for a in AUCTIONS]
    T["auctions"] = table(["Auction", "Price to win", "Expected conversions if won", "Value of a conversion",
                           "Price per conversion (price ÷ conversions)", "Value per money spent"], rows)
    V["budget"] = m(BUDGET)
    V["n_auctions"] = str(len(AUCTIONS))
    total_price = sum(a[1] for a in AUCTIONS)
    V["total_price"] = m(total_price)
    assert total_price > BUDGET, "the budget must bind"

    # --- Maximum Results, Cost Cap (average), Bid Cap (per auction)
    mr = solve("conv")
    cc = {c: solve("conv", avg_cost_cap=c) for c in CAPS}
    bc = {c: solve("conv", per_auction_cap=c) for c in CAPS}
    rows = []

    def row(label, setting, r):
        rows.append([label, setting, names(r["sel"]), m(r["spend"]), m(r["conv"]), m(avg_cost(r)) if r["conv"] else "none",
                     m(top_cost(r["sel"])) if r["sel"] else "none", m(BUDGET - r["spend"])])
    row("Maximum Results", "none", mr)
    for c in CAPS:
        row("Cost Cap (average)", m(c), cc[c])
    for c in CAPS:
        row("Bid Cap (every auction)", m(c), bc[c])
    T["volume"] = table(["Model of the strategy", "Number entered", "Auctions won", "Spend", "Expected conversions",
                         "Average cost per conversion", "Highest price per conversion won", "Budget left unspent"], rows)
    V["mr_conv"], V["mr_spend"], V["mr_avg"] = m(mr["conv"]), m(mr["spend"]), m(avg_cost(mr))
    V["mr_won"] = names(mr["sel"])
    # derived facts used in sentences
    lo, hi = CAPS[0], CAPS[-1]
    # (a) a low average cap binds on average cost and leaves budget unspent
    assert cc[lo]["spend"] < BUDGET - EPS and avg_cost(cc[lo]) <= lo + EPS
    V["cc_lo_cap"], V["cc_lo_unspent"] = m(lo), m(BUDGET - cc[lo]["spend"])
    V["cc_lo_avg"], V["cc_lo_top"] = m(avg_cost(cc[lo])), m(top_cost(cc[lo]["sel"]))
    # (b) the last conversions bought cost more than the cap even though the average does not
    assert top_cost(cc[lo]["sel"]) > lo + EPS
    V["sent_cc_avg"] = (f"With an average cap of {m(lo)} the toy buyer's average cost per conversion is {m(avg_cost(cc[lo]))}, at or below the cap, "
                        f"yet the most expensive conversion it buys costs {m(top_cost(cc[lo]['sel']))}, above the cap: a cap on the average does not cap each purchase.")
    # (c) bid cap versus cost cap at the same number
    for c in CAPS:
        assert bc[c]["conv"] <= cc[c]["conv"] + EPS
        assert top_cost(bc[c]["sel"]) <= c + EPS if bc[c]["sel"] else True
    fewer = [c for c in CAPS if bc[c]["conv"] < cc[c]["conv"] - EPS]
    same = [c for c in CAPS if abs(bc[c]["conv"] - cc[c]["conv"]) <= EPS]
    assert fewer and same, "the toy numbers should show both a gap and no gap"
    c1 = fewer[0]
    V["sent_bc_cc"] = (f"At the same number {m(c1)}, the per-auction cap wins {m(bc[c1]['conv'])} expected conversions and the average cap wins "
                       f"{m(cc[c1]['conv'])}; the per-auction cap never pays more than {m(c1)} for a conversion (its highest is {m(top_cost(bc[c1]['sel']))}), "
                       f"while the average cap's highest is {m(top_cost(cc[c1]['sel']))}.")
    V["bc_gap_cap"] = m(c1)
    sentence_same = (f"At {', '.join(m(c) for c in same)} the two give the same expected conversions.") if len(same) > 1 else \
        f"At {m(same[0])} the two give the same expected conversions."
    V["sent_bc_same"] = sentence_same
    # (d) a cap above the highest price per conversion in the toy set does not bind: same as Maximum Results
    assert set(cc[hi]["sel"]) == set(mr["sel"]) and set(bc[hi]["sel"]) == set(mr["sel"])
    lost_prices = [a[1] for a in AUCTIONS if a[0] not in mr["sel"]]
    assert min(lost_prices) > BUDGET - mr["spend"] + EPS, "the next auction must not fit in the budget left"
    V["sent_nobind"] = (f"At {m(hi)} the won set ({names(cc[hi]['sel'])}) is the same under both caps and under no number at all, "
                        f"because the budget of {m(BUDGET)} runs out first.")
    # (e) the budget order: Maximum Results buys cheaper conversions first
    order = sorted(AUCTIONS, key=cpa)
    V["order_cpa"] = ", ".join(a[0] for a in order)
    won_costs = sorted(cpa(a) for a in AUCTIONS if a[0] in mr["sel"])
    lost_costs = sorted(cpa(a) for a in AUCTIONS if a[0] not in mr["sel"])
    assert max(won_costs) < min(lost_costs), "the budget-only buyer takes the cheapest conversions"
    V["sent_mr_order"] = (f"Maximum Results in this toy buys the auctions with the lowest price per conversion ({names(mr['sel'])}); "
                          f"the highest price per conversion it buys, {m(max(won_costs))}, is below the lowest it leaves ({m(min(lost_costs))}).")
    V["mr_top"] = m(max(won_costs))

    # --- Highest Value and Minimum ROAS
    hv = solve("value")
    rows = []
    res = {}
    for fl in FLOORS:
        r = hv if fl is None else solve("value", roas_floor=fl)
        res[fl] = r
        rows.append(["Highest Value" if fl is None else "Minimum ROAS", "none" if fl is None else m(fl, 1), names(r["sel"]),
                     m(r["spend"]), m(r["value"]), m(r["value"] / r["spend"]) if r["spend"] else "none", m(BUDGET - r["spend"])])
    T["value"] = table(["Model of the strategy", "ROAS entered", "Auctions won", "Spend", "Expected value", "ROAS reached", "Budget left unspent"], rows)
    V["hv_value"], V["hv_spend"], V["hv_roas"] = m(hv["value"]), m(hv["spend"]), m(hv["value"] / hv["spend"])
    V["hv_won"] = names(hv["sel"])
    # order of value across floors
    vals = [res[f]["value"] for f in FLOORS]
    assert all(vals[i] >= vals[i + 1] - EPS for i in range(len(vals) - 1)), "value must not rise as the floor rises"
    spends = [res[f]["spend"] for f in FLOORS]
    assert all(spends[i] >= spends[i + 1] - EPS for i in range(len(spends) - 1)), "spend must not rise as the floor rises"
    assert spends[1] > spends[-1] and vals[1] > vals[-1], "the sentence says both fall"
    V["sent_floor_order"] = (f"As the ROAS entered rises from {m(FLOORS[1], 1)} to {m(FLOORS[-1], 1)}, the expected value falls from {m(res[FLOORS[1]]['value'])} "
                             f"to {m(res[FLOORS[-1]]['value'])} and the spend from {m(res[FLOORS[1]]['spend'])} to {m(res[FLOORS[-1]]['spend'])}; "
                             f"with no floor the value is {m(hv['value'])}, and no row has more.")
    assert all(hv["value"] >= v - EPS for v in vals)
    top = FLOORS[-1]
    assert res[top]["spend"] < EPS, "the highest floor should stop delivery"
    assert max(vpd(a) for a in AUCTIONS) < top, "no auction may reach the highest floor"
    V["sent_stop"] = f"At a floor of {m(top, 1)} no auction in the toy set returns that much, so nothing is bought and the whole budget of {m(BUDGET)} is left."
    # HV differs from MR
    assert hv["value"] > mr["value"] + EPS and mr["conv"] > hv["conv"] - EPS
    V["sent_hv_mr"] = (f"On the same budget, optimising for value gives {m(hv['value'])} of expected value from {m(hv['conv'])} conversions; "
                       f"optimising for conversions gives {m(mr['conv'])} conversions worth {m(mr['value'])}.")
    V["hv_conv"], V["mr_value"] = m(hv["conv"]), m(mr["value"])
    # the 80% rule
    r80 = ROAS_RULE * LAST7_ROAS
    assert abs(r80 - FLOORS[1]) < 1e-9
    a80, a100 = res[FLOORS[1]], res[FLOORS[2]]
    assert a80["value"] >= a100["value"] - EPS
    V["last7"], V["rule80"], V["roas80"] = m(LAST7_ROAS, 1), pct(ROAS_RULE), m(r80, 1)
    if a80["value"] > a100["value"] + EPS:
        V["sent_80"] = (f"A floor of {m(r80, 1)} ({pct(ROAS_RULE)} of {m(LAST7_ROAS, 1)}) buys {m(a80['value'])} of expected value; "
                        f"a floor equal to the last seven days' ROAS, {m(LAST7_ROAS, 1)}, buys {m(a100['value'])}: the lower floor wins more.")
    else:
        V["sent_80"] = (f"A floor of {m(r80, 1)} ({pct(ROAS_RULE)} of {m(LAST7_ROAS, 1)}) and a floor of {m(LAST7_ROAS, 1)} both buy {m(a80['value'])} of expected value in this toy set, "
                        f"so here the 80% rule loses nothing and gains nothing.")
    V["floor_30_value"] = m(a100["value"])

    # --- bid change steps
    rows = []
    n_by = {}
    for label, step, days in BID_STEPS:
        n = steps_to_double(step)
        n_by[step] = n
        rows.append([label, pct(step), str(n), "not stated" if days is None else str(days), "not stated" if days is None else str(n * days)])
    T["steps"] = table(["Rule (TikTok page, date)", "Step", "Steps to at least double the bid", "Days between changes", "Days to at least double (2 days before each change)"], rows)
    d15, d20 = n_by[0.15] * 2, n_by[0.20] * 2
    assert d15 > d20
    V["sent_steps"] = (f"On the stated cadence of one change every 2 days, counting 2 days before each change, doubling a bid takes {d15} days with the Smart+ Web step of 15% and {d20} days with the "
                       f"Gross Revenue step of 20%; the 10% step needs {n_by[0.10]} changes, and a single 50% change does not double a bid but {n_by[0.5]} do.")
    assert n_by[0.5] == 2 and n_by[0.10] > n_by[0.15] > n_by[0.20]
    V["steps10"], V["steps50"] = str(n_by[0.10]), str(n_by[0.5])

    # --- Hybrid Bidding average
    sp = sum(d[0] for d in HYB_DAYS)
    cv = sum(d[1] for d in HYB_DAYS)
    daily = [d[0] / d[1] for d in HYB_DAYS]
    pooled, meand = sp / cv, sum(daily) / len(daily)
    assert cv >= HYB_MIN_CONV and len(HYB_DAYS) >= HYB_MIN_DAYS
    rows = [[f"Day {i + 1}", m(d[0]), str(d[1]), m(d[0] / d[1])] for i, d in enumerate(HYB_DAYS)]
    rows.append(["Three days together", m(sp), str(cv), m(pooled) + " (total spend ÷ total conversions)"])
    T["hybrid"] = table(["Day", "Spend", "Conversions", "CPA"], rows)
    V["hyb_pooled"], V["hyb_mean"], V["hyb_conv"] = m(pooled), m(meand), str(cv)
    assert pooled != meand
    rel = "higher" if meand > pooled else "lower"      # the word describes the mean of daily CPAs against the pooled figure
    diff = meand - pooled
    assert (rel == "higher") == (diff > 0) and abs(abs(diff) - abs(meand - pooled)) < 1e-12
    V["sent_hybrid"] = (f"Total spend over total conversions gives {m(pooled)}; the mean of the three daily CPAs gives {m(meand)}, which is {rel} than the pooled figure by {m(abs(diff))}. "
                        f"TikTok's page does not say which one it means.")

    # --- bid protection examples TikTok states
    rows = []
    for page, bid, spend, conv, stated in BP_TCPR:
        ratio = spend / (bid * conv)
        credit = spend - BP_BUFFER * bid * conv
        assert abs(credit - stated) < 1e-9 and ratio > BP_BUFFER
        rows.append([page, f"Target Cost per Result {m(bid)}; spend {m(spend)}; {conv} conversions", m(ratio, 1), m(credit), m(stated)])
    page, rb, val, spend, stated = BP_ROAS
    exp = val / rb
    credit = spend - exp
    assert abs(credit - stated) < 1e-9
    rows.append([page, f"ROAS bid {m(rb, 1)}; value {m(val)}; spend {m(spend)}", m(spend / exp, 2), m(credit), m(stated)])
    page, bid, cpa_, conv, stated = BP_CAP3
    credit3 = (cpa_ - bid) * conv
    assert abs(credit3 - stated) < 1e-9 and cpa_ > BP_BUFFER * bid
    rows.append([page, f"Cost Cap {m(bid)}; actual CPA {m(cpa_)}; {conv} conversions", m(cpa_ / bid, 1), m(credit3), m(stated)])
    T["protect"] = table(["Page", "TikTok's inputs", "Spend ÷ expected spend", "Credit by our formula", "Credit TikTok states"], rows)
    page, rb, val, spend, exp_stated = BP_ROAS3
    assert abs(val / rb - exp_stated) < 1e-9 and spend > BP_BUFFER * exp_stated
    V["ip_exp"], V["ip_spend"], V["ip_credit"] = m(exp_stated), m(spend), m(spend - exp_stated)
    V["sent_ip"] = (f"In the Incentive offer page's ROAS example (ROAS bid {m(rb, 1)}, conversion value {m(val)}, actual spend {m(spend)}) expected spend is {m(exp_stated)}, "
                    f"which is below actual spend, so 'actual minus expected' gives a credit of {m(spend - exp_stated)}, while the page's own wording 'expected spend minus actual spend' would give a negative amount.")
    V["buffer"] = m(BP_BUFFER, 1)
    V["bp_roas_bid"] = m(BP_ROAS[1], 1)
    V["bp_ratio_round"] = f"{BP_ROAS[3] / (BP_ROAS[2] / BP_ROAS[1]):.1f}"
    assert float(V["bp_ratio_round"]) > BP_BUFFER
    # --- sizes used in section 4 formulas
    V["cap_lo"], V["cap_mid"], V["cap_hi"] = m(CAPS[0]), m(CAPS[1]), m(CAPS[2])
    return V, T


# ---- page filling and checking -----------------------------------------------------------------------------------
INLINE = re.compile(r"<!--c:([a-z0-9_]+)-->(.*?)<!--/c-->", re.S)
BLOCK = re.compile(r"(<!--table:([a-z0-9_]+)-->\n)((?:(?!<!--/?table).)*?)(\n<!--/table-->)", re.S)
# TikTok's own constants may stand in the examples section without a marker
ALLOWED = {"1.2", "10%", "15%", "20%", "50%", "80%", "7", "3", "5", "2", "2026", "2025", "2027", "1", "4"}
NUMBER = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?%?")


def fill(text, V, T):
    text = INLINE.sub(lambda mm: f"<!--c:{mm.group(1)}-->{V[mm.group(1)]}<!--/c-->", text)
    return BLOCK.sub(lambda mm: mm.group(1) + T[mm.group(2)] + mm.group(4), text)


def section5(text):
    mm = re.search(r"^## 5\..*?$(.*?)(?=^## 6\.)", text, re.S | re.M)
    return mm.group(1) if mm else ""


def audit_untyped(text):
    s = section5(text)
    s = INLINE.sub("", s)
    s = BLOCK.sub("", s)
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    s = re.sub(r"`[^`]*`", "", s)
    s = re.sub(r"\]\([^)]*\)", "]", s)
    s = re.sub(r"\bF\d+(?:[–-]F?\d+)?\b", "", s)
    s = re.sub(r"\b(?:Example|Step|Table)\s+\d+\b", "", s)
    s = re.sub(r"^#+ .*$", "", s, flags=re.M)
    s = re.sub(r"\b\d\d-[a-z-]+\b|§\s?[\d.]+", "", s)
    s = re.sub(r"\b[Ss]ections?\s+\d+(?:\.\d+)?(?:\s+(?:to|and)\s+\d+(?:\.\d+)?)?", "", s)
    bad = []
    for line in s.splitlines():
        for tok in NUMBER.findall(line):
            if tok not in ALLOWED:
                bad.append((tok, line.strip()[:100]))
    return bad


def selftest():
    ok = True

    def eq(name, got, want, tol=1e-9):
        nonlocal ok
        good = abs(got - want) <= tol
        ok &= good
        print(("ok   " if good else "FAIL ") + f"{name}: {got} (expected {want})")
    # one auction, budget large: both objectives buy it; a floor above its value per money buys nothing
    eq("steps to double at 100%", steps_to_double(1.0), 1)
    eq("steps to double at 50%", steps_to_double(0.5), 2)
    eq("steps to double at 10%", steps_to_double(0.10), 8)
    eq("1.1^8 >= 2 and 1.1^7 < 2", float(1.1 ** 8 >= 2 and 1.1 ** 7 < 2), 1.0)
    r = solve("conv", budget=1e9)
    eq("no limit: all auctions won", len(r["sel"]), len(AUCTIONS))
    r = solve("value", roas_floor=1e9)
    eq("impossible floor: nothing won", len(r["sel"]), 0)
    # cross-check the subset search against a direct fractional greedy upper bound on conversions
    order = sorted(AUCTIONS, key=cpa)
    left, conv = BUDGET, 0.0
    for a in order:
        take = min(1.0, left / a[1])
        conv += take * a[2]
        left -= take * a[1]
        if left <= EPS:
            break
    got = solve("conv")["conv"]
    eq("integer optimum is at most the fractional optimum", float(got <= conv + 1e-9), 1.0)
    print("selftest:", "passed" if ok else "FAILED")
    return ok


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--print", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--check", nargs="?", const=DEFAULT_PAGE, metavar="PAGE")
    ap.add_argument("--write", nargs="?", const=DEFAULT_PAGE, metavar="PAGE")
    o = ap.parse_args()
    if not (o.print or o.selftest or o.check or o.write):
        ap.print_help()
        return 0
    V, T = compute()
    rc = 0
    if o.print:
        for k, v in V.items():
            print(f"{k} = {v}")
        for k, v in T.items():
            print(f"\n[{k}]\n{v}")
    if o.selftest and not selftest():
        rc = 1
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
        path = os.path.abspath(o.check)
        text = open(path, encoding="utf-8").read()
        used = set(mm.group(1) for mm in INLINE.finditer(text)) | set(mm.group(2) for mm in BLOCK.finditer(text))
        missing = sorted(k for k in used if k not in V and k not in T)
        if missing:
            print("page uses keys the script does not compute:", ", ".join(missing))
            rc = 1
        else:
            new = fill(text, V, T)
            if new != text:
                a, b = text.splitlines(), new.splitlines()
                n = 0
                for i, (x, y) in enumerate(zip(a, b), 1):
                    if x != y:
                        print(f"line {i}: page differs from the script\n  page:   {x[:200]}\n  script: {y[:200]}")
                        n += 1
                        if n >= 10:
                            break
                rc = 1
        bad = audit_untyped(text)
        for tok, line in bad:
            print(f"section 5: number '{tok}' is typed by hand, not computed: {line}")
        if bad:
            rc = 1
        if not used:
            print("page holds no computed values")
            rc = 1
        if rc == 0:
            print(f"check passed: {len(set(mm.group(1) for mm in INLINE.finditer(text)))} computed values and "
                  f"{len(set(mm.group(2) for mm in BLOCK.finditer(text)))} tables match the script; no hand-typed numbers in section 5")
    return rc


if __name__ == "__main__":
    sys.exit(main())
