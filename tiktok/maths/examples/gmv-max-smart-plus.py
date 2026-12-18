#!/usr/bin/env python3
"""Worked examples for tiktok/maths/gmv-max-smart-plus.md (roadmap card T-09). Python 3.9+, standard library only.

  python3 -I tiktok/maths/examples/gmv-max-smart-plus.py --print          print every computed value and table
  python3 -I tiktok/maths/examples/gmv-max-smart-plus.py --check [page]   exit 1 if the page and the script disagree
  python3 -I tiktok/maths/examples/gmv-max-smart-plus.py --write [page]   rewrite the marked values in the page
  python3 -I tiktok/maths/examples/gmv-max-smart-plus.py --selftest       check the search code against closed-form cases

[page] is the path of a copy of the page to read (the mutation test passes a doctored copy); it defaults to the real page.

The page marks computed numbers as <!--c:KEY-->value<!--/c--> and whole tables as <!--table:KEY--> ... <!--/table-->.
Every sentence on the page that states a comparison, an order or an overlap (including the words higher, lower, above,
below, fewer, more) is built here from the computed values and asserted, so --check fails if a sentence and the numbers
disagree. TikTok publishes no objective function for GMV Max or Smart+. Inputs marked TIKTOK are figures TikTok's pages
state (the page is named on the page); inputs marked ILLUSTRATIVE are round numbers, not benchmarks and not TikTok data.
The ROI-target model is a textbook-style optimisation problem (Aggarwal, Badanidiyuru and Mehta, WINE 2019) solved by
brute force over every subset of eight toy auctions, so no greedy rule is assumed.
"""
import argparse
import datetime
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_PAGE = os.path.join(HERE, "..", "gmv-max-smart-plus.md")

# ---- ILLUSTRATIVE toy auctions: name, price to win, expected orders if won, order value (same shape as the T-08 page)
AUCTIONS = [("A", 2.00, 0.20, 30), ("B", 2.50, 0.15, 30), ("C", 2.00, 0.10, 90), ("D", 3.00, 0.12, 30),
            ("E", 2.00, 0.06, 120), ("F", 2.50, 0.05, 30), ("G", 3.00, 0.04, 100), ("H", 2.00, 0.02, 30)]
BUDGET = 12.00
ROI_TARGETS = [2.4, 3.0, 4.5, 6.0]
# ---- ILLUSTRATIVE return-figure toys
PROD = dict(cost=1000.0, paid=3000.0, organic=2000.0)          # Product GMV Max
LIVE = dict(cost=500.0, ad=1500.0, liveroom=4000.0)            # LIVE: attributed to ads against whole liveroom
# ---- TIKTOK: Net Sales example (Maximize Net Sales / net sales best practices page): gross ROI target 10, refund rate 10% -> net 9
NET_GROSS_TARGET, NET_REFUND_RATE, NET_STATED = 10.0, 0.10, 9.0
# ---- ILLUSTRATIVE history for the recommended ROI and budget (formulas are TikTok's, best practices page, June 2026)
HIST_GMV, HIST_COST = 12000.0, 2000.0
REC_TARGETS = [1.0, 5.0 / 6.0, 2.0 / 3.0]                      # share of the recommended ROI: at it, slightly below, well below
# ---- TIKTOK: GMV Max ROI protection page (December 2026) example: (ROI target, gross revenue, cost) per period
RP_PERIODS = [(10.0, 200.0, 10.0), (5.0, 100.0, 50.0)]
RP_STATED_DAILY, RP_STATED_CREDIT = 7.5, 15.56
RP_FACTOR, RP_ORDERS = 0.9, 20
# ---- ILLUSTRATIVE single-target days for the same formula
RP_DAYS = [("ROI below 90% of target", 5.0, 400.0, 100.0), ("ROI at 90% of target", 5.0, 450.0, 100.0), ("ROI above 90% of target", 5.0, 500.0, 100.0)]
# ---- TIKTOK: Growth autopilot compensation page (August 2026) example
GA = dict(budget=1500.0, gi=100.0, target=5.0, spend=1200.0, gmv=4500.0, stated=100.0)
# (label, spend, GMV, Growth Investment). Only the first row's inputs are TikTok's; the others are ILLUSTRATIVE toy inputs (our assumptions),
# and rows 2 and 3 reuse the Growth Investment of TikTok's example.
GA_VARIANTS = [("TikTok's example (Growth Investment 100)", 1200.0, 4500.0, 100.0),
               ("Toy: spend 1,000, GMV 4,200, Growth Investment 100 (our assumption, the module 04 case)", 1000.0, 4200.0, 100.0),
               ("Toy: spend 1,000, GMV 4,200, Growth Investment 0 (our assumption)", 1000.0, 4200.0, 0.0),
               ("Toy: spend 1,200, GMV 5,400 (exactly 90% of target), Growth Investment 100 (our assumption)", 1200.0, 5400.0, 100.0)]
# ---- TIKTOK: Smart+ Bid Protection pages (August to October 2026)
BP = dict(bid=10.0, spend=500.0, conv=25, stated=200.0, buffer=1.2)                  # Sales, Lead and App pages, Target Cost per Result
ROAS_EX = dict(bid=0.8, value=60.0, spend=100.0, app_stated=25.0, iaa_stated=10.0)   # App page and IAA tROAS page
IP = dict(bid=2.0, value=100.0, spend=80.0, stated=30.0)                             # Incentive offer page (T-08 fact -019)
CAP3 = dict(bid=10.0, cpa=18.0, conv=25, stated=200.0)                               # Incentive offer page, Cost Cap
SBB = dict(base=1000.0, increase=500.0, spends=[1300.0, 900.0])                      # Safe Budget Boost page (September 2026)
BID_MID = dict(cpa_old=10.0, cpa_new=20.0, roas_old=0.8, roas_new=1.0, roas_low=0.5)  # App page 10 -> 20; roas_new is ILLUSTRATIVE
# conversions per day required: (programme, page, per-day minimum, wording)
MIN_CONV = [("Smart+ Bid Protection, Sales", "Sales page, August 2026", 5, "conversions daily in the ad group"),
            ("Smart+ Bid Protection, app installs and retargeting", "App page, August 2026", 5, "conversions daily in the ad group"),
            ("Smart+ Bid Protection, lead generation", "Lead page, August 2026", 2, "conversions daily in the ad group"),
            ("Smart Bid Protection, IAA tROAS", "IAA tROAS page, October 2026", 50, "active conversions per calendar day")]
# bid-change rules by programme (TIKTOK statements): programme, page, bid change named as negative op (None = not listed), manual changes allowed in a day or window (None = no number)
DAY_RULES = [
    ("Smart+ Bid Protection, Sales", "Sales page, August 2026", "named", None, "manual bid modifications void the day; no number given"),
    ("Smart+ Bid Protection, lead generation", "Lead page, August 2026", "not listed", None, "bid changes not in the list of negative operations"),
    ("Smart+ Bid Protection, app installs and retargeting", "App page, August 2026", "not listed", None, "a mid-flight bid change uses the new, less strict bid; no count"),
    ("Smart+ Bid Protection, app promotion Minis", "Minis page, read 2026-12-05", "named", 2, "more than 2 manual bid changes make a negative operation"),
    ("Smart Bid Protection, IAA tROAS", "IAA tROAS page, October 2026", "named", 0, "any bid or targeting change from T to T+3 voids the lifecycle; from T+4 voids that day; mid-flight uses the higher bid"),
    ("GMV Max ROI protection, Product", "ROI protection page, December 2026", "named", 1, "raising the Target ROI manually voids the day; lowering it once is allowed, more than once voids it"),
    ("GMV Max ROI protection, LIVE", "ROI protection page, December 2026", "named", 2, "more than 2 manual Target ROI adjustments void the day"),
    ("GMV Max Growth autopilot", "Compensation rules page, August 2026", "named", 0, "changing the 7-day ROI target voids the cycle; one budget change on day one is exempt"),
]
# TIKTOK developer dates (breaking-changes page, read 2026-12-18)
READ_DATE = datetime.date(2026, 12, 18)
DATES = [("Legacy Manual Flow creation and copy APIs stop (Sales, App Promotion, Lead Generation)", datetime.date(2027, 1, 1)),
         ("Campaign-level customized posts end for GMV Max endpoints", datetime.date(2027, 1, 15)),
         ("Legacy campaign status endpoint stops handling GMV Max", datetime.date(2027, 2, 28))]
# budget auto-increase: GMV Max (Help Center, adds 50% of the daily budget each time, up to 10 times), Upgraded Smart+ (developer page, 20%, up to 10 times)
AUTO = dict(gmv_step=0.50, sp_step=0.20, times=10)
EPS = 1e-9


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


def word(a, b, hi="higher", lo="lower"):
    """Word for 'a is ... than b', decided from the numbers; equal is refused so no sentence can hide a tie."""
    assert abs(a - b) > 1e-12, "values tie: the sentence needs rewriting"
    return hi if a > b else lo


# ---------------------------------------------------------------- brute-force ROI-target model
SUBSETS = []
for mask in range(1 << len(AUCTIONS)):
    ch = [AUCTIONS[i] for i in range(len(AUCTIONS)) if mask >> i & 1]
    SUBSETS.append((frozenset(a[0] for a in ch), sum(a[1] for a in ch), sum(a[2] * a[3] for a in ch)))


def solve(roi_floor=None, budget=BUDGET):
    """Most expected GMV with spend <= budget and (if given) GMV / spend >= roi_floor. Ties: lower spend, smaller set."""
    best = None
    for sel, spend, gmv in SUBSETS:
        if spend > budget + EPS:
            continue
        if roi_floor is not None and gmv + EPS < roi_floor * spend:
            continue
        key = (-round(gmv, 9), round(spend, 9), len(sel), sorted(sel))
        if best is None or key < best[0]:
            best = (key, sel, spend, gmv)
    _, sel, spend, gmv = best
    return {"sel": sel, "spend": spend, "gmv": gmv}


def roas(r):
    return r["gmv"] / r["spend"] if r["spend"] > EPS else None


def tcpr_credit(bid, spend, conv, buffer=BP["buffer"]):
    return spend - buffer * bid * conv


def roas_expected(value, bid):
    return value / bid


def daily_target(periods):
    """TikTok: total gross revenue divided by the sum of (gross revenue / ROI target)."""
    return sum(p[1] for p in periods) / sum(p[1] / p[0] for p in periods)


def rp_credit(target, gr, cost):
    return cost - gr / (target * RP_FACTOR)


def ga_comp(spend, gmv, target, gi):
    return max(0.0, spend - gmv / (target * 0.9) - gi)


def compute():
    V, T = {}, {}
    # ------------------------------------------------ 1. which orders the ROI counts (illustrative toys)
    all_roi = (PROD["paid"] + PROD["organic"]) / PROD["cost"]
    paid_roi = PROD["paid"] / PROD["cost"]
    V["p_cost"], V["p_paid"], V["p_org"] = m(PROD["cost"], 0), m(PROD["paid"], 0), m(PROD["organic"], 0)
    V["p_all_roi"], V["p_paid_roi"] = m(all_roi, 1), m(paid_roi, 1)
    V["p_share_org"] = pct(PROD["organic"] / (PROD["paid"] + PROD["organic"]))
    V["sent_prod_roi"] = (f"With the toy figures the ROI that counts paid and organic orders is {m(all_roi, 1)} and the ROI that counts paid orders only is {m(paid_roi, 1)}; "
                          f"the all-orders figure is {word(all_roi, paid_roi)} by {m(abs(all_roi - paid_roi), 1)}, and {pct(PROD['organic'] / (PROD['paid'] + PROD['organic']))} of its revenue is organic.")
    assert all_roi > paid_roi
    live_roi = LIVE["liveroom"] / LIVE["cost"]
    live_ad_roi = LIVE["ad"] / LIVE["cost"]
    V["l_cost"], V["l_ad"], V["l_room"] = m(LIVE["cost"], 0), m(LIVE["ad"], 0), m(LIVE["liveroom"], 0)
    V["l_roi"], V["l_ad_roi"] = m(live_roi, 1), m(live_ad_roi, 1)
    V["sent_live_roi"] = (f"With the toy figures the LIVE GMV Max style ROI (whole liveroom revenue over ad cost) is {m(live_roi, 1)} and the LIVE Shopping Ads style ROI (revenue attributed to ads over ad cost) is {m(live_ad_roi, 1)}; "
                          f"the liveroom figure is {word(live_roi, live_ad_roi)}, because its numerator is the larger of the two revenues.")
    assert LIVE["liveroom"] > LIVE["ad"] and live_roi > live_ad_roi
    T["roi_defs"] = table(["Campaign type", "ROI as TikTok defines it", "Toy numerator", "Toy cost", "Toy ROI"],
                          [["Product GMV Max", "Gross revenue of all attributed orders, paid and organic, divided by cost", m(PROD["paid"] + PROD["organic"], 0), m(PROD["cost"], 0), m(all_roi, 1)],
                           ["Same toy, paid orders only (not a GMV Max figure)", "Our comparison only", m(PROD["paid"], 0), m(PROD["cost"], 0), m(paid_roi, 1)],
                           ["LIVE GMV Max", "Total liveroom gross revenue divided by ad cost", m(LIVE["liveroom"], 0), m(LIVE["cost"], 0), m(live_roi, 1)],
                           ["LIVE Shopping Ads", "Ad gross revenue divided by ad cost", m(LIVE["ad"], 0), m(LIVE["cost"], 0), m(live_ad_roi, 1)]])
    # net sales
    net = NET_GROSS_TARGET * (1 - NET_REFUND_RATE)
    assert abs(net - NET_STATED) < 1e-9
    V["net_gross"], V["net_rate"], V["net_target"] = m(NET_GROSS_TARGET, 0), pct(NET_REFUND_RATE), m(net, 0)
    V["sent_net"] = (f"TikTok's example, a gross ROI target of {m(NET_GROSS_TARGET, 0)} with a {pct(NET_REFUND_RATE)} refund rate, suggests a Net Sales ROI target of {m(NET_STATED, 0)}; "
                     f"the net target is {word(NET_STATED, NET_GROSS_TARGET)} than the gross one, and {m(NET_GROSS_TARGET, 0)} times (1 minus {m(NET_REFUND_RATE)}) gives {m(net, 0)}.")

    # ------------------------------------------------ 2. recommended ROI and budget (TikTok formulas, illustrative history)
    rec_roi = HIST_GMV / HIST_COST
    V["h_gmv"], V["h_cost"], V["rec_roi"] = m(HIST_GMV, 0), m(HIST_COST, 0), m(rec_roi, 1)
    rows, buds = [], []
    for sh in REC_TARGETS:
        tg = rec_roi * sh
        bud = 2 * HIST_GMV / tg
        buds.append((tg, bud))
        rows.append([m(tg, 1), pct(sh), m(bud, 0)])
    T["rec"] = table(["ROI target entered", "Share of the recommended ROI", "Recommended budget (2 × historical non-LIVE GMV ÷ target)"], rows)
    assert buds[0][1] < buds[1][1] < buds[2][1] and buds[0][0] > buds[1][0] > buds[2][0]
    V["rec_b0"], V["rec_b1"], V["rec_b2"] = m(buds[0][1], 0), m(buds[1][1], 0), m(buds[2][1], 0)
    V["rec_t1"], V["rec_t2"] = m(buds[1][0], 1), m(buds[2][0], 1)
    V["sent_rec"] = (f"Lowering the ROI target from {m(buds[0][0], 1)} to {m(buds[1][0], 1)} and then {m(buds[2][0], 1)} raises the recommended budget from {m(buds[0][1], 0)} to {m(buds[1][1], 0)} and {m(buds[2][1], 0)}: "
                     f"a {word(buds[2][0], buds[0][0])} target gives a {word(buds[2][1], buds[0][1])} budget, because the target is in the denominator.")

    # ------------------------------------------------ 3. what an ROI target does to delivery (model)
    md = solve(None)
    rows = [["Max delivery (no ROI constraint)", "none", names(md["sel"]), m(md["spend"]), m(md["gmv"]), m(roas(md)), m(BUDGET - md["spend"])]]
    res = {}
    for t in ROI_TARGETS:
        r = solve(t)
        res[t] = r
        rows.append(["Target ROI (ROI constraint)", m(t, 1), names(r["sel"]), m(r["spend"]), m(r["gmv"]), m(roas(r)) if r["spend"] > EPS else "none", m(BUDGET - r["spend"])])
    T["roi_model"] = table(["Model", "ROI target", "Auctions won", "Spend", "Expected GMV", "ROI reached", "Budget left unspent"], rows)
    V["budget"] = m(BUDGET)
    V["md_spend"], V["md_gmv"], V["md_roi"] = m(md["spend"]), m(md["gmv"]), m(roas(md))
    gm = [res[t]["gmv"] for t in ROI_TARGETS]
    sp = [res[t]["spend"] for t in ROI_TARGETS]
    assert all(gm[i] >= gm[i + 1] - EPS for i in range(3)) and all(sp[i] >= sp[i + 1] - EPS for i in range(3))
    assert gm[0] > gm[-1] and sp[0] > sp[-1]
    assert all(md["gmv"] >= g - EPS for g in gm)
    V["rt_lo"], V["rt_hi"] = m(ROI_TARGETS[0], 1), m(ROI_TARGETS[-1], 1)
    V["rt_lo_spend"], V["rt_hi_spend"] = m(sp[0]), m(sp[-1])
    V["rt_lo_gmv"], V["rt_hi_gmv"] = m(gm[0]), m(gm[-1])
    V["sent_rt"] = (f"As the ROI target rises from {m(ROI_TARGETS[0], 1)} to {m(ROI_TARGETS[-1], 1)}, the toy campaign's spend {word(sp[-1], sp[0], 'rises', 'falls')} from {m(sp[0])} to {m(sp[-1])} "
                    f"and its expected GMV {word(gm[-1], gm[0], 'rises', 'falls')} from {m(gm[0])} to {m(gm[-1])}; with no ROI constraint the expected GMV is {m(md['gmv'])}, and no row with a target has more.")
    top = ROI_TARGETS[-1]
    best_ratio = max(a[2] * a[3] / a[1] for a in AUCTIONS)
    assert res[top]["spend"] < EPS and best_ratio < top
    V["best_ratio"] = m(best_ratio)
    V["sent_stop"] = f"At a target of {m(top, 1)} no auction in the toy set returns that much GMV per money spent (the best returns {m(best_ratio)}), so nothing is bought and the whole budget of {m(BUDGET)} is left."
    md_left = BUDGET - md["spend"]
    more = [t for t in ROI_TARGETS if BUDGET - res[t]["spend"] > md_left + EPS]
    assert md_left > EPS and more and len(more) < len(ROI_TARGETS)
    V["md_left"] = m(md_left)
    V["rt_more"] = ", ".join(m(t, 1) for t in more)
    V["rt_more_n"] = str(len(more))
    V["rt_n"] = str(len(ROI_TARGETS))
    V["sent_under"] = (f"With no ROI constraint the toy campaign still leaves {m(md_left)} of the budget of {m(BUDGET)} unspent, because the next auction does not fit; under {len(more)} of the {len(ROI_TARGETS)} targets ({', '.join(m(t, 1) for t in more)}) "
                       f"it leaves more than that, which agrees with TikTok saying a GMV Max campaign spends its full budget only if the ROI target is met.")
    assert md["spend"] <= BUDGET + EPS
    assert roas(md) < roas(res[ROI_TARGETS[1]]) and md["gmv"] > res[ROI_TARGETS[1]]["gmv"]
    V["md_vs"] = (f"The Max delivery row reaches an ROI of {m(roas(md))}, {word(roas(md), roas(res[ROI_TARGETS[1]]))} than the {m(roas(res[ROI_TARGETS[1]]))} reached under a target of {m(ROI_TARGETS[1], 1)}, "
                  f"and its expected GMV is {word(md['gmv'], res[ROI_TARGETS[1]]['gmv'])} ({m(md['gmv'])} against {m(res[ROI_TARGETS[1]]['gmv'])}); this fits TikTok describing Max delivery as spending the entire budget while ROI may fluctuate.")

    # ------------------------------------------------ 4. ROI protection (daily) recomputed
    dt = daily_target(RP_PERIODS)
    gr = sum(p[1] for p in RP_PERIODS)
    cost = sum(p[2] for p in RP_PERIODS)
    thr = dt * RP_FACTOR
    credit = rp_credit(dt, gr, cost)
    assert abs(dt - RP_STATED_DAILY) < 1e-9 and abs(round(credit, 2) - RP_STATED_CREDIT) < 1e-9
    day_roi = gr / cost
    assert day_roi < thr
    V["rp_gr"], V["rp_cost"], V["rp_dt"], V["rp_thr"], V["rp_credit"], V["rp_roi"] = m(gr, 0), m(cost, 0), m(dt, 1), m(thr, 2), m(credit), m(day_roi, 1)
    V["rp_den"] = m(sum(p[1] / p[0] for p in RP_PERIODS), 0)
    V["rp_paid_back"] = m(gr / thr)
    after = gr / (cost - credit)
    assert abs(after - thr) < 1e-9
    V["rp_after"] = m(after, 2)
    V["sent_rp"] = (f"In TikTok's example the day's ROI is {m(day_roi, 1)}, {word(day_roi, thr, 'above', 'below')} the threshold {m(thr, 2)} (90% of the daily ROI target {m(dt, 1)}), so the page's formula pays {m(credit)}; "
                    f"after the credit the cost is {m(cost - credit)} and the ROI is {m(after, 2)}, exactly the threshold.")
    rows = []
    for label, tg, g, c in RP_DAYS:
        roi = g / c
        th = tg * RP_FACTOR
        cr = rp_credit(tg, g, c)
        elig = roi < th - 1e-12
        rows.append([label, m(tg, 1), m(g, 0), m(c, 0), m(roi, 2), m(th, 2), "yes" if elig else "no", m(cr) if elig else "0.00"])
    T["rp_days"] = table(["Toy day (single target)", "ROI target", "Gross revenue", "Cost", "Day's ROI", "Threshold (90% of target)", "ROI below threshold", "Credit"], rows)
    assert [r[6] for r in rows] == ["yes", "no", "no"]
    T["rp_periods"] = table(["Period", "ROI target", "Gross revenue", "Cost", "Period's ROI"],
                            [[f"Period {i + 1}", m(p[0], 0), m(p[1], 0), m(p[2], 0), m(p[1] / p[2], 1)] for i, p in enumerate(RP_PERIODS)])
    V["rp_orders"] = str(RP_ORDERS)
    # ------------------------------------------------ 5. Growth autopilot compensation
    ga = GA
    thr7 = ga["target"] * 0.9
    roi7 = ga["gmv"] / ga["spend"]
    comp = ga_comp(ga["spend"], ga["gmv"], ga["target"], ga["gi"])
    assert abs(comp - ga["stated"]) < 1e-9 and roi7 < thr7
    comp0 = ga_comp(ga["spend"], ga["gmv"], ga["target"], 0.0)
    V["ga_thr"], V["ga_roi"], V["ga_comp"], V["ga_comp0"], V["ga_gi"] = m(thr7, 1), m(roi7, 2), m(comp, 0), m(comp0, 0), m(ga["gi"], 0)
    V["ga_spend"], V["ga_gmv"], V["ga_target"], V["ga_budget"] = m(ga["spend"], 0), m(ga["gmv"], 0), m(ga["target"], 0), m(ga["budget"], 0)
    V["ga_exp"] = m(ga["gmv"] / thr7, 0)
    assert comp < comp0
    V["sent_ga"] = (f"In TikTok's example the 7-day ROI is {m(roi7, 2)}, {word(roi7, thr7, 'above', 'below')} the threshold {m(thr7, 1)}; spend {m(ga['spend'], 0)} minus GMV over the threshold ({m(ga['gmv'] / thr7, 0)}) minus Growth Investment {m(ga['gi'], 0)} gives {m(comp, 0)}, "
                    f"which is {word(comp, comp0)} than the {m(comp0, 0)} it would be without the Growth Investment deduction.")
    rows = []
    for label, sp_, g, gi in GA_VARIANTS:
        r = g / sp_
        c = ga_comp(sp_, g, ga["target"], gi)
        rows.append([label, m(sp_, 0), m(g, 0), m(gi, 0), m(r, 2), "yes" if r < thr7 - 1e-12 else "no", m(c, 2)])
    T["ga_cases"] = table(["Case", "7-day spend", "7-day GMV", "Growth Investment", "7-day ROI", "ROI below 4.5 (90% of target 5)", "Compensation"], rows)
    assert [r[5] for r in rows] == ["yes", "yes", "yes", "no"] and rows[1][6] == "0.00" and float(rows[2][6]) > 0
    V["ga_toy_noGI"] = rows[2][6]
    v1 = GA_VARIANTS[1]
    V["sent_ga2"] = (f"In the toy case of spend {m(v1[1], 0)} and GMV {m(v1[2], 0)} the ROI is {rows[1][4]}, {word(float(rows[1][4]), thr7, 'above', 'below')} the threshold {m(thr7, 1)}, yet with a Growth Investment of {m(v1[3], 0)} the compensation is {rows[1][6]}; "
                     f"with no Growth Investment it would be {rows[2][6]}, which is {word(float(rows[2][6]), float(rows[1][6]))} (the Growth Investment is subtracted before anything is paid).")
    # ------------------------------------------------ 6. Smart+ bid protection formulas recomputed
    c1 = tcpr_credit(BP["bid"], BP["spend"], BP["conv"])
    ratio1 = BP["spend"] / (BP["bid"] * BP["conv"])
    assert abs(c1 - BP["stated"]) < 1e-9 and ratio1 > BP["buffer"]
    exp = roas_expected(ROAS_EX["value"], ROAS_EX["bid"])
    app_credit = ROAS_EX["spend"] - exp
    iaa_credit = ROAS_EX["spend"] - BP["buffer"] * exp
    assert abs(app_credit - ROAS_EX["app_stated"]) < 1e-9 and abs(iaa_credit - ROAS_EX["iaa_stated"]) < 1e-9
    ratio2 = ROAS_EX["spend"] / exp
    assert round(ratio2, 1) == 1.3, "TikTok prints 1.3 for this example"
    assert ratio2 > BP["buffer"]
    ip_exp = roas_expected(IP["value"], IP["bid"])
    ip_credit = IP["spend"] - ip_exp
    assert abs(ip_credit - IP["stated"]) < 1e-9
    c3 = (CAP3["cpa"] - CAP3["bid"]) * CAP3["conv"]
    assert abs(c3 - CAP3["stated"]) < 1e-9
    nobuf = tcpr_credit(BP["bid"], BP["spend"], BP["conv"], buffer=1.0)
    rows = [["Smart+ Sales, lead and app pages", f"Target Cost per Result {m(BP['bid'])}; spend {m(BP['spend'])}; {BP['conv']} conversions", m(ratio1, 1), "spend − 1.2 × bid × conversions", m(c1), m(BP["stated"])],
            ["Smart+ app page, ROAS", f"ROAS bid {m(ROAS_EX['bid'], 1)}; value {m(ROAS_EX['value'])}; spend {m(ROAS_EX['spend'])}", f"{m(ratio2, 2)} (the page prints {m(round(ratio2, 1), 1)})", "spend − value ÷ ROAS bid", m(app_credit), m(ROAS_EX["app_stated"])],
            ["IAA tROAS page, ROAS", f"ROAS bid {m(ROAS_EX['bid'], 1)}; value {m(ROAS_EX['value'])}; spend {m(ROAS_EX['spend'])}", m(ratio2, 2), "spend − 1.2 × value ÷ ROAS bid", m(iaa_credit), m(ROAS_EX["iaa_stated"])],
            ["Incentive offer page, ROAS", f"ROAS bid {m(IP['bid'], 1)}; value {m(IP['value'])}; spend {m(IP['spend'])}", m(IP["spend"] / ip_exp, 2), "spend − value ÷ ROAS bid", m(ip_credit), m(IP["stated"])],
            ["Incentive offer page, Cost Cap", f"Cost Cap {m(CAP3['bid'])}; actual CPA {m(CAP3['cpa'])}; {CAP3['conv']} conversions", m(CAP3["cpa"] / CAP3["bid"], 1), "(CPA − bid) × conversions", m(c3), m(CAP3["stated"])]]
    T["bp"] = table(["Page", "TikTok's inputs", "Spend ÷ expected spend", "Credit formula as the page words it", "Credit by our formula", "Credit TikTok states"], rows)
    V["bp_ratio1"], V["bp_ratio2"] = m(ratio1, 1), m(ratio2, 2)
    V["bp_exp"], V["bp_nobuf"], V["bp_c1"] = m(exp), m(nobuf), m(c1)
    V["bp_app"], V["bp_iaa"] = m(app_credit), m(iaa_credit)
    V["sent_bp_roas"] = (f"For the same ROAS inputs (bid {m(ROAS_EX['bid'], 1)}, value {m(ROAS_EX['value'])}, spend {m(ROAS_EX['spend'])}) the app page's formula pays {m(app_credit)} and the IAA tROAS page's formula pays {m(iaa_credit)}; "
                         f"the IAA credit is {word(iaa_credit, app_credit)} by {m(abs(app_credit - iaa_credit))}, which is 0.2 × expected spend of {m(exp)}.")
    assert abs(abs(app_credit - iaa_credit) - 0.2 * exp) < 1e-9 and iaa_credit < app_credit
    V["sent_bp_buffer"] = (f"In the Target Cost per Result example the credit is {m(c1)} with the 1.2 buffer; without the buffer it would be {m(nobuf)}, which is {word(c1, nobuf)} by {m(abs(nobuf - c1))} (0.2 × bid × conversions).")
    assert nobuf > c1 and abs((nobuf - c1) - 0.2 * BP["bid"] * BP["conv"]) < 1e-9
    V["ip_exp"], V["ip_credit"] = m(ip_exp), m(ip_credit)
    # thresholds
    mc = sorted(MIN_CONV, key=lambda r: r[2])
    T["minconv"] = table(["Programme", "Page", "Minimum per day"], [[r[0], r[1], str(r[2])] for r in mc])
    lowest, highest = mc[0], mc[-1]
    assert lowest[0].endswith("lead generation") and highest[0].endswith("IAA tROAS")
    ratio_iaa = highest[2] / MIN_CONV[0][2]
    V["mc_lo"], V["mc_hi"], V["mc_ratio"] = str(lowest[2]), str(highest[2]), m(ratio_iaa, 0)
    same = [r[0] for r in MIN_CONV if r[2] == MIN_CONV[0][2]]
    assert len(same) == 2
    V["sent_mc"] = (f"Lead generation asks for the fewest conversions a day ({lowest[2]}), Sales and the app page ask for {MIN_CONV[0][2]}, and IAA tROAS asks for the most ({highest[2]}), {m(ratio_iaa, 0)} times the Sales figure.")
    # safe budget boost
    rows = []
    for s in SBB["spends"]:
        used = max(0.0, s - SBB["base"])
        rows.append([m(s, 0), m(used, 0), "yes" if used > 0 else "no", m(s, 0) if used > 0 else "0"])
    T["sbb"] = table(["Spend", "Spend from the increased budget (spend − base)", "Uses the increased budget", "Spend the incentive covers"], rows)
    assert rows[0][2] == "yes" and rows[1][2] == "no"
    V["sbb_base"], V["sbb_inc"] = m(SBB["base"], 0), m(SBB["increase"], 0)
    V["sbb_s1"], V["sbb_s2"], V["sbb_used"] = m(SBB["spends"][0], 0), m(SBB["spends"][1], 0), m(SBB["spends"][0] - SBB["base"], 0)
    assert SBB["spends"][0] <= SBB["base"] + SBB["increase"] and SBB["spends"][1] < SBB["base"]
    V["sent_sbb"] = (f"A spend of {m(SBB['spends'][0], 0)} is {word(SBB['spends'][0], SBB['base'], 'above', 'below')} the base budget of {m(SBB['base'], 0)} and within base plus increase ({m(SBB['base'] + SBB['increase'], 0)}), so it uses {m(SBB['spends'][0] - SBB['base'], 0)} of the increase; "
                     f"a spend of {m(SBB['spends'][1], 0)} is {word(SBB['spends'][1], SBB['base'], 'above', 'below')} the base and uses none.")
    # bid change mid-flight
    cr_old = tcpr_credit(BP["bid"], BP["spend"], BP["conv"])
    cr_new = tcpr_credit(BID_MID["cpa_new"], BP["spend"], BP["conv"])
    ro, rn, rl = (ROAS_EX["spend"] - ROAS_EX["value"] / b for b in (BID_MID["roas_old"], BID_MID["roas_new"], BID_MID["roas_low"]))
    V["bm_old"], V["bm_new"] = m(BID_MID["cpa_old"]), m(BID_MID["cpa_new"])
    V["bm_cr_old"], V["bm_cr_new"] = m(cr_old), m(max(cr_new, 0.0))
    V["bm_neg"] = m(cr_new)
    V["bm_r_old"], V["bm_r_new"], V["bm_r_low"] = m(BID_MID["roas_old"], 1), m(BID_MID["roas_new"], 1), m(BID_MID["roas_low"], 1)
    V["bm_c_old"], V["bm_c_new"], V["bm_c_low"] = m(ro), m(rn), m(max(rl, 0.0))
    assert cr_new < cr_old and cr_new < 0 and rn > ro and rl < 0 < ro
    V["sent_bm_cpa"] = (f"Raising a cost bid from {m(BID_MID['cpa_old'])} to {m(BID_MID['cpa_new'])} (the app page's example) changes the credit in the toy case from {m(cr_old)} to none (the formula gives {m(cr_new)}), a {word(cr_new, cr_old)} credit: the higher cost bid is the less strict one.")
    V["sent_bm_roas"] = (f"For a ROAS bid the direction reverses: raising it from {m(BID_MID['roas_old'], 1)} to {m(BID_MID['roas_new'], 1)} moves the app-page credit in the toy case from {m(ro)} to {m(rn)}, a {word(rn, ro)} credit, "
                         f"and lowering it to {m(BID_MID['roas_low'], 1)} gives none ({m(rl)}). A rule that uses 'the higher bid' (IAA tROAS) and a rule that uses 'the less strict bid' (app page) therefore pick the same bid for a cost target but opposite bids for a ROAS target.")
    # ------------------------------------------------ 7. day rules across programmes
    n = len(DAY_RULES)
    named = [r for r in DAY_RULES if r[2] == "named"]
    notl = [r for r in DAY_RULES if r[2] == "not listed"]
    counted = [r for r in DAY_RULES if r[3] is not None]
    nums = sorted(set(r[3] for r in counted))
    assert len(named) + len(notl) == n and len(counted) == 5 and len(nums) > 1
    T["dayrules"] = table(["Programme", "Page", "Bid change named as voiding", "Manual changes allowed before it voids", "What the page says"],
                          [[r[0], r[1], r[2], "not stated" if r[3] is None else str(r[3]), r[4]] for r in DAY_RULES])
    V["dr_n"], V["dr_named"], V["dr_notl"], V["dr_counted"] = str(n), str(len(named)), str(len(notl)), str(len(counted))
    V["dr_nums"] = ", ".join(str(x) for x in nums)
    V["dr_distinct"] = str(len(nums))
    V["sent_dr"] = (f"Of the {n} programmes in the table, {len(named)} name a manual bid or ROI-target change as something that voids a day or a cycle and {len(notl)} do not list it; "
                    f"{len(counted)} give a number of changes allowed and the numbers are not the same ({', '.join(str(x) for x in nums)}), so the day rules do not agree across programmes.")
    # ------------------------------------------------ 8. dates
    rows = []
    days = []
    for label, d in DATES:
        k = (d - READ_DATE).days
        days.append(k)
        rows.append([label, d.isoformat(), str(k)])
    T["dates"] = table(["Change (developer breaking-changes page)", "Date", f"Days after the reading date {READ_DATE.isoformat()}"], rows)
    assert days == sorted(days) and days[0] > 0
    V["d_read"] = READ_DATE.isoformat()
    V["d0"], V["d1"], V["d2"] = str(days[0]), str(days[1]), str(days[2])
    gap = (DATES[2][1] - DATES[1][1]).days
    V["d_gap"] = str(gap)
    V["sent_dates"] = (f"On {READ_DATE.isoformat()} the three developer changes are {days[0]}, {days[1]} and {days[2]} days away; the legacy status endpoint change comes {gap} days {word(days[2], days[1], 'after', 'before')} the campaign-level customized posts change.")
    # ------------------------------------------------ 9. auto budget increase
    g = AUTO["gmv_step"]
    s = AUTO["sp_step"]
    k = AUTO["times"]
    gmv_add = 1 + k * g
    sp_add = 1 + k * s
    sp_comp = (1 + s) ** k
    gmv_comp = (1 + g) ** k
    rows = [["GMV Max, adds 50% of the daily budget each time (Help Center page)", pct(g), str(k), m(gmv_add, 2), m(gmv_comp, 2)],
            ["Upgraded Smart+, raises by 20% (developer page); adds or compounds not stated", pct(s), str(k), m(sp_add, 2), m(sp_comp, 2)]]
    T["auto"] = table(["Rule", "Step", "Times a day at most", "Ceiling if each step adds a share of the original budget", "Ceiling if each step compounds on the last"], rows)
    assert sp_add < gmv_add < sp_comp < gmv_comp
    V["auto_gmv"], V["auto_sp_add"], V["auto_sp_comp"], V["auto_k"] = m(gmv_add, 2), m(sp_add, 2), m(sp_comp, 2), str(k)
    V["sent_auto"] = (f"The GMV Max rule adds 50% of the daily budget each time, so its ceiling is {m(gmv_add, 2)} times the budget; the Smart+ page does not say whether its 20% steps add or compound, "
                      f"and the two readings give {m(sp_add, 2)} (adding, {word(sp_add, gmv_add)} than the GMV Max ceiling) or {m(sp_comp, 2)} (compounding, {word(sp_comp, gmv_add)} than the GMV Max ceiling).")
    return V, T


# ---- page filling and checking -----------------------------------------------------------------------------------
INLINE = re.compile(r"<!--c:([a-z0-9_]+)-->(.*?)<!--/c-->", re.S)
BLOCK = re.compile(r"(<!--table:([a-z0-9_]+)-->\n)((?:(?!<!--/?table).)*?)(\n<!--/table-->)", re.S)
ALLOWED = {"1.2", "10%", "15%", "20%", "50%", "90%", "0.9", "7", "3", "5", "2", "2026", "2025", "2027", "1", "4", "10", "30", "100", "0"}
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
    r = solve(None, budget=1e9)
    eq("no limit: all auctions won", len(r["sel"]), len(AUCTIONS))
    r = solve(1e9)
    eq("impossible ROI target: nothing won", len(r["sel"]), 0)
    eq("daily target of one period is its own target", daily_target([(8.0, 100.0, 5.0)]), 8.0)
    eq("daily target with equal targets", daily_target([(4.0, 10.0, 1.0), (4.0, 90.0, 1.0)]), 4.0)
    eq("credit is zero at the threshold", rp_credit(5.0, 450.0, 100.0), 0.0)
    eq("compensation never negative", ga_comp(1000.0, 4200.0, 5.0, 100.0), 0.0)
    eq("target credit with buffer 1 is spend minus bid times conversions", tcpr_credit(10.0, 500.0, 25, 1.0), 250.0)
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
