#!/usr/bin/env python3
"""Worked examples for meta/maths/bid-strategy-maths.md. Python standard library only.

  python3 -I meta/maths/examples/bid-strategy-maths.py            print every worked-example number
  python3 -I meta/maths/examples/bid-strategy-maths.py --check [page]   read the page (default: this script's own
                                                                        page, or the path given); exit 1 if a
                                                                        number differs
  python3 -I meta/maths/examples/bid-strategy-maths.py --selftest change numbers on a temporary copy of the page and
                                                                  confirm that --check fails each time

Model (the page explains it): each "opportunity" i has a price c_i (what winning it costs), an expected number of
results n_i and an expected value per result v_i. A strategy picks which opportunities to win. The best choice under
each strategy is found by trying every subset (at most 2^15), so nothing here depends on a formula being right; the
formulas of the page are checked against that exhaustive answer.

Inputs marked SOURCE come from a Meta page named in the page's example. Inputs marked ILLUSTRATIVE are plain round
numbers chosen to show the arithmetic; they are not benchmarks and not typical values.
"""
import os
import re
import sys
import tempfile

PAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bid-strategy-maths.md")

# SOURCE: Meta Help Centre, "Understand Advantage+ campaign budget reporting when using the highest volume bid
# strategy" (help/258714594633281). 15 opportunities, each one optimisation event at the price shown. Budget USD 30.
META_OPPS = {"A": [5, 5, 5, 5], "B": [2, 2, 2, 2, 2, 2], "C": [1, 1, 1, 7, 8]}
META_BUDGET = 30

# SOURCE: Meta Help Centre, "About maximising the value of conversions" (help/296463804090290): budget USD 200;
# optimising for purchases gives 4 purchases worth 250 in all; optimising for value gives 3 purchases worth 500.
META_VALUE_EXAMPLE = {"budget": 200, "vol_purchases": 4, "vol_revenue": 250, "val_purchases": 3, "val_revenue": 500}

# SOURCE: Meta Help Centre, "About bid cap" (help/272503946776144): a bid cap of USD 50 against conversions that
# cost more than USD 40 usually lose money.
META_CAP, META_LOSS_LINE = 50, 40

# ILLUSTRATIVE goals and caps for the Meta opportunity set (not benchmarks).
GOALS = [3.00, 2.50, 2.00, 1.50]
CAPS = [1.00, 2.00, 4.00, 5.00, 10.00]

# ILLUSTRATIVE pockets of audience for the value examples: (name, price, expected purchases, value per purchase).
POCKETS = [("P1", 20, 4, 15), ("P2", 20, 2, 50), ("P3", 20, 1, 140),
           ("P4", 20, 3, 25), ("P5", 20, 5, 8), ("P6", 20, 1.5, 60)]
VALUE_BUDGET_SMALL, VALUE_BUDGET_LARGE, ROAS_GOAL = 60, 120, 5.0

# ILLUSTRATIVE calibration ratios (estimated results divided by results that really happen) and bid per action.
CALIBRATIONS = [0.80, 1.00, 1.25]
BID_PER_ACTION, ACTION_RATE = 5.00, 0.002


def opportunities():
    """Meta's 15 opportunities as (ad set, price, results=1, value=1)."""
    return [(k, p, 1, 1) for k, ps in META_OPPS.items() for p in ps]


def solve(items, budget, goal=None, roas=None, cap=None, by="n"):
    """Best subset by exhaustive search. items: (name, price, n, v). Objective: most expected results (by 'n') or most
    expected value (by 'v'); ties go to the lower spend. Constraints: spend <= budget; spend <= goal * results;
    value >= roas * spend; price <= cap * results for every won item (a bid cap on the bid per expected result)."""
    best = None
    for mask in range(1 << len(items)):
        idx = [k for k in range(len(items)) if mask >> k & 1]
        pick = [items[k] for k in idx]
        spend = sum(i[1] for i in pick)
        res = sum(i[2] for i in pick)
        val = sum(i[2] * i[3] for i in pick)
        if spend > budget + 1e-9:
            continue
        if goal is not None and spend > goal * res + 1e-9:
            continue
        if roas is not None and val + 1e-9 < roas * spend:
            continue
        if cap is not None and any(i[1] > cap * i[2] + 1e-9 for i in pick):
            continue
        score = (res if by == "n" else val, -spend)
        if best is None or score > best[0]:
            best = (score, pick, spend, res, val, idx)
    _, pick, spend, res, val, idx = best
    return {"pick": pick, "spend": spend, "results": res, "value": val, "idx": idx}


def cheapest_first(items, budget, goal=None):
    """The rule the page derives: buy in order of price per expected result; stop when the budget or the goal would
    be broken. Returns (results, spend, price of the dearest result bought, price of the cheapest result not bought,
    indices bought). Items are tracked by position, never by value: two chances with the same price are two items."""
    order = sorted(range(len(items)), key=lambda k: items[k][1] / items[k][2])
    spend = res = 0.0
    bought = []
    for k in order:
        it = items[k]
        if spend + it[1] > budget + 1e-9:
            break
        if goal is not None and spend + it[1] > goal * (res + it[2]) + 1e-9:
            break
        spend += it[1]
        res += it[2]
        bought.append(k)
    rest = [k for k in order if k not in bought]
    top = items[bought[-1]][1] / items[bought[-1]][2] if bought else None
    nxt = items[rest[0]][1] / items[rest[0]][2] if rest else None
    return res, spend, top, nxt, sorted(bought)


def by_ad_set(pick):
    out = {}
    for name, price, n, v in pick:
        s = out.setdefault(name, [0, 0.0])
        s[0] += 1
        s[1] += price
    return out


def compute():
    r = {}
    opps = opportunities()
    r["opps_total"] = len(opps)
    # 1. Meta's own example: highest volume
    hv = solve(opps, META_BUDGET)
    r["hv_events"], r["hv_spend"] = hv["results"], hv["spend"]
    r["hv_avg"] = hv["spend"] / hv["results"]
    adj = by_ad_set(hv["pick"])
    for k in "ABC":
        r[f"hv_{k}_events"], r[f"hv_{k}_spend"] = adj[k][0], adj[k][1]
    cf = cheapest_first(opps, META_BUDGET)
    r["hv_marginal"], r["hv_next"] = cf[2], cf[3]
    r["hv_marginal_over_avg"] = cf[2] / r["hv_avg"]
    assert (cf[0], cf[1]) == (hv["results"], hv["spend"]), "cheapest-first differs from exhaustive search"
    # independent check of the two prices, from the exhaustive answer and by position (a second route to the same
    # numbers): the dearest chance in the best subset, and the cheapest chance outside it
    assert cf[4] == hv["idx"], "cheapest-first buys a different set from the exhaustive search"
    in_best = [opps[k][1] / opps[k][2] for k in hv["idx"]]
    out_best = [opps[k][1] / opps[k][2] for k in range(len(opps)) if k not in hv["idx"]]
    assert max(in_best) == r["hv_marginal"] and min(out_best) == r["hv_next"], "marginal price check failed"
    # the same choice seen from the other side: the least money that buys that many results
    least = min(sum(i[1] for i in [o for k, o in enumerate(opps) if m >> k & 1])
                for m in range(1 << len(opps)) if sum(1 for k in range(len(opps)) if m >> k & 1) >= hv["results"])
    r["hv_min_spend_for_same"] = least
    assert least == hv["spend"]
    noA = solve([o for o in opps if o[0] != "A"], META_BUDGET)
    r["noA_events"], r["noA_spend"], r["noA_avg"] = noA["results"], noA["spend"], noA["spend"] / noA["results"]
    c = by_ad_set(noA["pick"])["C"]
    r["noA_C_events"], r["noA_C_spend"], r["noA_C_avg"] = c[0], c[1], c[1] / c[0]
    # even split: USD 10 per ad set
    ev = {k: solve([o for o in opps if o[0] == k], META_BUDGET / 3) for k in "ABC"}
    r["even_events"] = sum(v["results"] for v in ev.values())
    r["even_spend"] = sum(v["spend"] for v in ev.values())
    r["even_avg"] = r["even_spend"] / r["even_events"]
    for k in "ABC":
        r[f"even_{k}_events"] = ev[k]["results"]
        r[f"even_{k}_avg"] = ev[k]["spend"] / ev[k]["results"]
    # 2. cost per result goal on the same opportunities
    for g in GOALS:
        s = solve(opps, META_BUDGET, goal=g)
        tag = f"goal_{g:.2f}"
        r[tag + "_events"], r[tag + "_spend"] = s["results"], s["spend"]
        r[tag + "_avg"] = s["spend"] / s["results"]
        r[tag + "_dearest"] = max(i[1] for i in s["pick"])
        r[tag + "_unspent"] = META_BUDGET - s["spend"]
        cfg = cheapest_first(opps, META_BUDGET, goal=g)
        assert (cfg[0], cfg[1]) == (s["results"], s["spend"]), f"goal {g}: cheapest-first differs"
    g2, g25 = r["goal_2.00_events"], r["goal_2.50_events"]
    r["goal_2.00_lost_events"] = g25 - g2
    r["goal_2.00_saved"] = r["goal_2.50_spend"] - r["goal_2.00_spend"]
    r["goal_2.00_saved_per_lost"] = r["goal_2.00_saved"] / r["goal_2.00_lost_events"]
    r["goal_2.00_bid_over_goal"] = r["goal_2.00_dearest"] / 2.00
    r["goal_2.00_avg_drop_pct"] = (1 - r["goal_2.00_avg"] / r["goal_2.50_avg"]) * 100
    r["goal_2.00_vol_drop_pct"] = (1 - g2 / g25) * 100
    r["goal_2.00_mu"] = 1 / (r["goal_2.00_dearest"] - 2.00)
    # 3. bid cap on the same opportunities
    for cp in CAPS:
        s = solve(opps, META_BUDGET, cap=cp)
        tag = f"cap_{cp:.2f}"
        r[tag + "_events"], r[tag + "_spend"] = s["results"], s["spend"]
        r[tag + "_avg"] = s["spend"] / s["results"]
    # a cap cannot reach what a goal reaches: best result with average cost at most 2.00 using caps only
    reach = [(cp, solve(opps, META_BUDGET, cap=cp)) for cp in CAPS]
    ok = [(cp, s) for cp, s in reach if s["spend"] / s["results"] <= 2.00 + 1e-9]
    r["cap_best_under_2_events"] = max(s["results"] for _, s in ok)
    r["goal_beats_cap_by"] = r["goal_2.00_events"] - r["cap_best_under_2_events"]
    # 4. goal and ROAS goal are one rule: goal G on results equals ROAS 1/G on value 1 per result
    same = solve([(n, p, q, 1) for n, p, q, _ in opps], META_BUDGET, roas=1 / 2.00)
    r["roas_same_as_goal_events"], r["roas_same_as_goal_spend"] = same["results"], same["spend"]
    r["roas_equiv"] = 1 / 2.00
    assert (same["results"], same["spend"]) == (r["goal_2.00_events"], r["goal_2.00_spend"])
    # 5. Meta's value example
    m = META_VALUE_EXAMPLE
    r["mv_vol_roas"] = m["vol_revenue"] / m["budget"]
    r["mv_val_roas"] = m["val_revenue"] / m["budget"]
    r["mv_vol_cpp"] = m["budget"] / m["vol_purchases"]
    r["mv_val_cpp"] = m["budget"] / m["val_purchases"]
    r["mv_vol_aov"] = m["vol_revenue"] / m["vol_purchases"]
    r["mv_val_aov"] = m["val_revenue"] / m["val_purchases"]
    r["mv_cpp_rise_pct"] = (r["mv_val_cpp"] / r["mv_vol_cpp"] - 1) * 100
    r["mv_purchase_drop_pct"] = (1 - m["val_purchases"] / m["vol_purchases"]) * 100
    r["mv_revenue_ratio"] = m["val_revenue"] / m["vol_revenue"]
    # 6. illustrative pockets: volume versus value, then ROAS goal
    poc = [(n, p, q, v) for n, p, q, v in POCKETS]
    for p in poc:
        r[f"pocket_{p[0]}_value"] = p[2] * p[3]
        r[f"pocket_{p[0]}_cpr"] = p[1] / p[2]
        r[f"pocket_{p[0]}_roas"] = p[2] * p[3] / p[1]
    hvol = solve(poc, VALUE_BUDGET_SMALL, by="n")
    hval = solve(poc, VALUE_BUDGET_SMALL, by="v")
    for tag, s in (("pv_vol", hvol), ("pv_val", hval)):
        r[tag + "_names"] = "+".join(sorted(i[0] for i in s["pick"]))
        r[tag + "_results"], r[tag + "_value"], r[tag + "_spend"] = s["results"], s["value"], s["spend"]
        r[tag + "_roas"] = s["value"] / s["spend"]
        r[tag + "_cpr"] = s["spend"] / s["results"]
    big_val = solve(poc, VALUE_BUDGET_LARGE, by="v")
    goal = solve(poc, VALUE_BUDGET_LARGE, roas=ROAS_GOAL, by="v")
    for tag, s in (("hv120", big_val), ("rg", goal)):
        r[tag + "_names"] = "+".join(sorted(i[0] for i in s["pick"]))
        r[tag + "_results"], r[tag + "_value"], r[tag + "_spend"] = s["results"], s["value"], s["spend"]
        r[tag + "_roas"] = s["value"] / s["spend"]
    r["rg_unspent"] = VALUE_BUDGET_LARGE - r["rg_spend"]
    r["rg_value_given_up"] = r["hv120_value"] - r["rg_value"]
    r["rg_marginal_roas"] = r["rg_value_given_up"] / r["rg_unspent"]
    # the marginal pocket: the last one bought and the first one left out, in value per dollar
    order = sorted(poc, key=lambda i: -(i[2] * i[3] / i[1]))
    bought = [i for i in order if i[0] in r["rg_names"].split("+")]
    left = [i for i in order if i[0] not in r["rg_names"].split("+")]
    r["rg_last_bought_roas"] = bought[-1][2] * bought[-1][3] / bought[-1][1]
    r["rg_first_left_roas"] = left[0][2] * left[0][3] / left[0][1]
    r["rg_below_goal_pockets"] = sum(1 for i in bought if i[2] * i[3] / i[1] < ROAS_GOAL)
    # bid per unit of value at the first left-out pocket, and the multiplier that gives it (budget slack, ROAS binds)
    k = 1 / r["rg_first_left_roas"]
    r["rg_k"] = k
    r["rg_mu"] = 1 / (ROAS_GOAL * k - 1)
    r["rg_break_even_k"] = 1 / ROAS_GOAL
    r["rg_k_over_break_even"] = k / (1 / ROAS_GOAL)
    # the last whole pocket bought is paid this much per unit of value, against the break-even 1/R
    k_last = 1 / r["rg_last_bought_roas"]
    r["rg_last_k"] = k_last
    r["rg_last_k_over_break_even"] = k_last / (1 / ROAS_GOAL)
    # the relaxed problem (a pocket may be bought in part): add whole pockets by descending return while the average
    # return stays at or above the goal, then buy the fraction of the next pocket that brings the average to the goal
    sp = va = 0.0
    for n_, pr, q, v in order:
        if (va + q * v) >= ROAS_GOAL * (sp + pr) - 1e-9:
            sp += pr
            va += q * v
            continue
        f = (va - ROAS_GOAL * sp) / (ROAS_GOAL * pr - q * v)   # fraction f with (va + f*q*v) = goal * (sp + f*pr)
        r["rg_relaxed_next_name"] = n_
        r["rg_relaxed_extra_spend"] = f * pr
        sp += f * pr
        va += f * q * v
        break
    r["rg_relaxed_spend"], r["rg_relaxed_value"] = sp, va
    r["rg_relaxed_roas"] = va / sp
    assert r["rg_relaxed_next_name"] == left[0][0], "relaxed problem stops at a different pocket"
    assert abs(r["rg_relaxed_roas"] - ROAS_GOAL) < 1e-9, "relaxed average is not exactly the goal"
    assert abs(k - 1 / (left[0][2] * left[0][3] / left[0][1])) < 1e-12
    r["pv_val_floor_low"] = r["pocket_P4_roas"]
    r["pv_val_floor_high"] = sorted(r[f"pocket_{n}_roas"] for n in ("P2", "P3", "P6"))[0]
    # 7. bid per impression = bid per action x estimated action rate
    r["bid_per_impression"] = BID_PER_ACTION * ACTION_RATE
    r["bid_per_1000"] = r["bid_per_impression"] * 1000
    # 8. bid cap and calibration: realised cost per result is at most cap x calibration ratio
    for cal in CALIBRATIONS:
        r[f"cal_{cal:.2f}_bound"] = META_CAP * cal
    r["cap_vs_loss_line"] = META_CAP - META_LOSS_LINE
    r["mv_budget"] = META_VALUE_EXAMPLE["budget"]
    return r


def fmt(x):
    """The one way numbers are written on the page: whole numbers plain, others to two decimals."""
    if isinstance(x, str):
        return x
    return str(int(round(x))) if abs(x - round(x)) < 1e-9 else f"{x:.2f}"


def report(r):
    for k, v in r.items():
        print(f"{k} = {fmt(v)}")


MARK = re.compile(r"<!--\s*check:\s*(.*?)\s*-->", re.S)


# The claims that the page must mark. A marker that is deleted must not make the check pass.
REQUIRED = {"hv_events", "hv_avg", "hv_marginal", "hv_next", "hv_marginal_over_avg", "noA_events", "even_events",
            "goal_2.00_events", "goal_2.00_unspent", "goal_2.00_mu", "roas_equiv", "cap_best_under_2_events",
            "mv_val_roas", "pv_vol_names", "pv_val_names", "rg_names", "rg_unspent", "rg_k", "rg_mu",
            "rg_relaxed_extra_spend", "rg_last_k_over_break_even", "bid_per_impression", "cal_1.25_bound"}


def check(r, page=PAGE, quiet=False):
    """Compare every `key=value` pair in the page's `<!-- check: ... -->` markers with the value computed here (never
    with another place in the page), require the markers of REQUIRED, then make sure that every number in the
    worked-examples section is a number this script computes or reads as an input."""
    text = open(page, encoding="utf-8").read()
    problems = []
    seen = set()
    for m in MARK.finditer(text):
        for pair in m.group(1).split():
            key, _, val = pair.partition("=")
            if key not in r:
                problems.append(f"unknown key {key}")
                continue
            seen.add(key)
            if fmt(r[key]) != val:
                problems.append(f"{key}: page {val}, script {fmt(r[key])}")
    for key in sorted(REQUIRED - seen):
        problems.append(f"required marker missing: {key}")
    # the numbers the script knows: every computed value, every input
    known = {fmt(v) for v in r.values() if not isinstance(v, str)}
    inputs = [META_BUDGET, META_CAP, META_LOSS_LINE, ROAS_GOAL, VALUE_BUDGET_SMALL, VALUE_BUDGET_LARGE,
              BID_PER_ACTION, ACTION_RATE * 100, ACTION_RATE, *GOALS, *CAPS, *CALIBRATIONS, *META_VALUE_EXAMPLE.values(),
              *[p for ps in META_OPPS.values() for p in ps], *[len(ps) for ps in META_OPPS.values()],
              *[x for _, p, n, v in POCKETS for x in (p, n, v)], len(POCKETS), len(META_OPPS), 1000]
    known |= {fmt(x) for x in inputs}
    sec = re.search(r"\n## 5\. Worked examples\n(.*?)(?=\n## 6\.)", text, re.S)
    if not sec:
        problems.append("the page has no '## 5. Worked examples' section")
    else:
        body = sec.group(1)
        body = MARK.sub("", body)
        body = re.sub(r"^#+ .*$", "", body, flags=re.M)             # headings carry labels, not results
        body = re.sub(r"\[[A-Z]\]|\bF\d+\b|Sources:.*", "", body)    # evidence tags, fact numbers, source lines
        body = re.sub(r"\(.*?https?://[^)]*\)", "", body)            # links
        body = re.sub(r"\b(?:Example|Step|Table)\s+\d+", "", body)   # labels
        body = re.sub(r"\b[A-Z]{1,2}\d\b", "", body)                 # names such as P1, C7
        for tok in re.findall(r"(?<![\w.])\d[\d,]*(?:\.\d+)?%?", body):
            n = tok.rstrip("%").replace(",", "")
            cand = {n, fmt(float(n))}
            if tok.endswith("%"):
                cand |= {fmt(float(n) / 100)}
            if not cand & known:
                problems.append(f"worked-example number not computed or given by the script: {tok}")
    if problems:
        if not quiet:
            print("CHECK FAILED")
            for p in problems:
                print("  ", p)
        return 1, problems
    if not quiet:
        print(f"check ok: {len(seen)} marked values match; every number in section 5 is computed or an input")
    return 0, problems


def selftest(r):
    """Negative tests: each change below makes the page wrong, so --check must fail on the changed copy."""
    text = open(PAGE, encoding="utf-8").read()
    step2 = re.search(r"\*\*Step 2: the marginal price\.\*\*[^\n]*", text)
    cases = [
        # the earlier wrong marginal price of Example 1 (the cheapest result left out is USD 5, not USD 7)
        ("hv_next=5 -> 7", lambda t: t.replace("hv_next=5", "hv_next=7"), "hv_next"),
        ("hv_marginal=5 -> 7", lambda t: t.replace("hv_marginal=5", "hv_marginal=7"), "hv_marginal"),
        ("average of the first row 2.50 -> 2.60", lambda t: t.replace("hv_avg=2.50", "hv_avg=2.60"), "hv_avg"),
        ("a wrong number in the Example 1 text", lambda t: t.replace(step2.group(0), step2.group(0) + " USD 7.77"),
         "7.77"),
        ("marker for the marginal price deleted", lambda t: t.replace("hv_next=5", ""), "required marker missing"),
    ]
    failed = 0
    for name, edit, expect in cases:
        changed = edit(text)
        if changed == text:
            print(f"selftest: '{name}' did not change the page, so it tests nothing")
            failed += 1
            continue
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "page.md")
            open(path, "w", encoding="utf-8").write(changed)
            code, problems = check(r, path, quiet=True)
        if code == 1 and any(expect in x for x in problems):
            print(f"selftest ok: --check fails when {name}")
        else:
            print(f"selftest FAILED: --check did not catch: {name}")
            failed += 1
    return 1 if failed else 0


if __name__ == "__main__":
    res = compute()
    if "--check" in sys.argv:
        i = sys.argv.index("--check")
        page_arg = sys.argv[i + 1] if i + 1 < len(sys.argv) and not sys.argv[i + 1].startswith("--") else PAGE
        sys.exit(check(res, page_arg)[0])
    if "--selftest" in sys.argv:
        sys.exit(selftest(res))
    report(res)
