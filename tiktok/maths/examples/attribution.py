#!/usr/bin/env python3
"""Worked examples for tiktok/maths/attribution.md (roadmap card T-11). Python 3.9+, standard library only.

  python3 -I tiktok/maths/examples/attribution.py --print          print every computed value and table
  python3 -I tiktok/maths/examples/attribution.py --check [page]   exit 1 if the page and the script disagree
  python3 -I tiktok/maths/examples/attribution.py --write [page]   rewrite the marked values in the page
  python3 -I tiktok/maths/examples/attribution.py --selftest       check the helper code against closed-form cases

[page] is the path of a copy of the page to read (the mutation test passes a doctored copy); it defaults to the real page.

The page marks computed numbers as <!--c:KEY-->value<!--/c--> and whole tables as <!--table:KEY--> ... <!--/table-->.
Every sentence on the page that states a comparison, an order or an overlap (including the words higher, lower, above,
below, fewer, more) is built here from the computed values and asserted, so --check fails if a sentence and the numbers
disagree.

TikTok publishes no attribution formula and no modelling formula. Inputs marked TIKTOK are figures TikTok's pages (or the
one ByteDance-era paper) state; the page names the source. Inputs marked ILLUSTRATIVE are round numbers, not benchmarks and
not TikTok data. The rules applied (a window, last touch, the deduplication timing) are the rules TikTok's pages state, or
a reading of them that the page labels as ours.
"""
import argparse
import datetime
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_PAGE = os.path.join(HERE, "..", "attribution.md")
EPS = 1e-9


def m(x, nd=2):
    return f"{x:,.{nd}f}"


def pct(x, nd=0):
    return f"{100 * x:.{nd}f}%"


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def word(a, b, hi="higher", lo="lower"):
    """Word for 'a is ... than b', decided from the numbers; a tie is refused so no sentence can hide it."""
    assert abs(a - b) > 1e-12, "values tie: the sentence needs rewriting"
    return hi if a > b else lo


def yn(x):
    return "yes" if x else "no"


# ================================================================= inputs
# ---- TIKTOK: developer web setup guide, attribution_value example: a 120 dollar order credited 25 percent under a linear model gives 30.0
ORDER_VALUE, LINEAR_SHARE_STATED, LINEAR_VALUE_STATED = 120.0, 0.25, 30.0
# ---- ILLUSTRATIVE path of one buyer: (label, kind, hours before purchase). kind: view, click, engaged_view
PATH = [("T1", "view", 120), ("T2", "click", 72), ("T3", "engaged_view", 30), ("T4", "view", 5)]
# ---- ILLUSTRATIVE conversions for the window example: (id, kind, hours between the touch and the purchase)
WIN_CONV = [("c1", "click", 2), ("c2", "click", 20), ("c3", "click", 30), ("c4", "click", 100), ("c5", "click", 200),
            ("c6", "click", 400), ("c7", "click", 600), ("c8", "click", 800),
            ("v1", "view", 5), ("v2", "view", 20), ("v3", "view", 30), ("v4", "view", 100),
            ("e1", "engaged_view", 10), ("e2", "engaged_view", 50)]
# window settings as TikTok lists them: (label, click days, view days or None for off, engaged view days or None for not offered)
WIN_SETTINGS = [("1-day click, view-through off", 1, None, None),
                ("7-day click, 1-day view (the default TikTok states for the Lead goal, Seller Center and installs)", 7, 1, None),
                ("7-day click, 1-day view, 1-day engaged view", 7, 1, 1),
                ("28-day click, 7-day view, 7-day engaged view", 28, 7, 7)]
# ---- ILLUSTRATIVE dating example: (conversion id, day of the ad touch, day of the purchase)
DATE_CONV = [("d1", 1, 1), ("d2", 1, 3), ("d3", 1, 4), ("d4", 2, 2), ("d5", 2, 5), ("d6", 3, 3), ("d7", 3, 6)]
PULL_DAYS = [1, 2, 3, 6]
# ---- ILLUSTRATIVE time-zone example: purchase moments in UTC, and account offsets (TikTok supports full-hour and half-hour offsets)
TZ_PURCHASES = [datetime.datetime(2026, 12, 1, 23, 30), datetime.datetime(2026, 12, 2, 1, 15), datetime.datetime(2026, 12, 2, 17, 45),
                datetime.datetime(2026, 12, 2, 20, 10), datetime.datetime(2026, 12, 3, 9, 0)]
TZ_OFFSETS = [("UTC+0", 0.0), ("UTC+8", 8.0), ("UTC+5:30", 5.5), ("UTC-5", -5.0)]
# ---- TIKTOK: MMP view-through windows (hours): discrepancy page (April 2025) 1 to 48; View-through page (February 2025) 1 to 24; TikTok recommends 24
MMP_VIEW_PAGE_A, MMP_VIEW_PAGE_B = 48, 24
VIEW_GAPS_H = [3, 10, 20, 26, 40, 47, 60]          # ILLUSTRATIVE hours from view to install
# ---- TIKTOK page dates (month and year as each page prints them) for the three wording differences item 17 of the plan lists
PAGE_MONTH = {"mmp48": (2025, 4), "mmp24": (2025, 2), "evta_more": (2025, 4), "evta_least": (2026, 11), "perf": (2026, 11)}
PERF_JUNE = (2026, 6)
# ---- ILLUSTRATIVE app installs credited in Ads Manager by touch kind
SAN_INSTALLS = {"click": 5, "view": 3, "engaged_view": 4}
# ---- ILLUSTRATIVE: installs TikTok credits, of which some have a later click on another network
CROSS_TOTAL, CROSS_LATER_OTHER = 10, 3
# ---- TIKTOK deduplication (developer page): first kept, later copies within 48 h discarded, a copy within 5 min merged; cookie rule: 5 minutes, Events API copies only, only without event_id
DEDUP_WINDOW_H, DEDUP_MERGE_MIN = 48, 5
# (case label, id of browser copy, id of server copy or None, minutes between the two copies, server copy carries event_id?)
DEDUP_CASES = [("Same event_id, 20 minutes apart (the module 02 order: 50.00 USD)", "order-10482", "order-10482", 20, True),
               ("Same event_id, 2 minutes apart", "order-10483", "order-10483", 2, True),
               ("Different event_id on the two copies", "order-10484", "srv-9931", 20, True),
               ("Same event_id, 49 hours apart (outside the stated window)", "order-10485", "order-10485", 49 * 60, True),
               ("Server copy without event_id, 3 minutes after the browser copy, _ttp cookie sent", "order-10486", None, 3, False),
               ("Server copy without event_id, 30 minutes after the browser copy, _ttp cookie sent", "order-10487", None, 30, False)]
# ---- ILLUSTRATIVE modelled-conversion toy
MOD = dict(observed=80, modelled=12)
# ---- TIKTOK: SKAN conversions can be delayed by a random period of up to 72 hours; ILLUSTRATIVE delays of 12 conversions (hours)
SKAN_DELAYS_H = [0, 6, 12, 24, 30, 40, 48, 55, 60, 66, 70, 72]
SKAN_PULLS_H = [24, 48, 72]
SKAN_MAX_DELAY_H = 72
# ---- ILLUSTRATIVE bridge from shop orders to reported conversions
BRIDGE = dict(orders=200, no_touch=70, outside_window=14, duplicates=9, modelled=10, spend=3000.0, avg_value=50.0, refund_rate=0.10)
# ---- TIKTOK: Net Sales example (gross ROI target 10, refund rate 10% gives 9)
NET_GROSS, NET_REFUND, NET_STATED = 10.0, 0.10, 9.0
# ---- paper (arXiv 2606.26690, ADKDD 2026) Table 1 as printed: error index, error reduction
PAPER = dict(raw=1.00, device=0.31, etdc=0.09, device_red=69.11, etdc_red=91.38, drop_pp=15)
# ---- ILLUSTRATIVE toy for the paper's formulas: channel -> (attributed volume A, measured lift)
CH = [("Channel 1", 100.0, 60.0), ("Channel 2", 80.0, 60.0), ("Channel 3", 50.0, 20.0)]
# ---- ILLUSTRATIVE hierarchy for the allocation step: child -> (attributed volume, propensity weight)
CHILD = [("Child 1", 10.0, 0.5), ("Child 2", 80.0, 0.3), ("Child 3", 50.0, 0.2)]
PARENT_H = 90.0
# ---- TIKTOK LIVE Shopping Ads windows (minutes)
LSA = [("7-day click", 7 * 24 * 60), ("1-day view", 24 * 60), ("30-minute click", 30)]


# ================================================================= rules
def credit_rule(path, rule):
    """Share of one conversion given to each touch. path: [(label, kind, hours_before_purchase)]. Returns {label: share}."""
    labels = [p[0] for p in path]
    ordered = sorted(path, key=lambda p: -p[2])          # oldest first
    if rule == "last":
        pick = [ordered[-1][0]]
    elif rule == "first":
        pick = [ordered[0][0]]
    elif rule == "click_first":                           # clicks take precedence over views, then the most recent
        clicks = [p for p in ordered if p[1] == "click"]
        pick = [(clicks or ordered)[-1][0]]
    elif rule == "linear":
        return {lab: 1.0 / len(path) for lab in labels}
    else:
        raise ValueError(rule)
    return {lab: (1.0 if lab in pick else 0.0) for lab in labels}


def in_window(kind, hours, click_d, view_d, ev_d):
    d = {"click": click_d, "view": view_d, "engaged_view": ev_d}[kind]
    return d is not None and hours <= d * 24


def dedup_count(copy_a_id, copy_b_id, minutes, b_has_id):
    """Purchases counted for one order whose browser copy arrives first. Developer-page rule: same source, event and event_id,
    later copy within 48 hours is discarded (merged if within 5 minutes). Cookie rule: no event_id on the Events API copy and a
    _ttp cookie: the Events API copy is dropped when it arrives within 5 minutes. Outside the stated windows the pages are silent;
    the toy counts a second purchase there."""
    if b_has_id:
        if copy_b_id == copy_a_id and minutes <= DEDUP_WINDOW_H * 60:
            return 1
        return 2
    return 1 if minutes <= DEDUP_MERGE_MIN else 2


def local_day(ts, offset_h):
    return (ts + datetime.timedelta(hours=offset_h)).date()


def allocate(parent, kids):
    """Split parent between kids by weight with each kid capped at its attributed volume; residual goes to the kids not at a cap,
    in proportion to their weights (our reading of the paper's 'redistributed within the sibling set')."""
    assert parent <= sum(k[1] for k in kids) + EPS
    got = {k[0]: 0.0 for k in kids}
    open_ = list(kids)
    left = parent
    while left > EPS and open_:
        wsum = sum(k[2] for k in open_)
        capped = False
        for k in list(open_):
            room = k[1] - got[k[0]]
            share = left * k[2] / wsum
            if share >= room - EPS:
                got[k[0]] += room
                left -= room
                open_.remove(k)
                capped = True
                break
        if not capped:
            for k in open_:
                got[k[0]] += left * k[2] / wsum
            left = 0.0
    return got


# ================================================================= compute
def compute():
    V, T = {}, {}

    # ---------- 4.1 credit
    rules = [("Last touch (TikTok's reporting rule)", "last"), ("First touch", "first"), ("Linear (even weight)", "linear"),
             ("Most recent click if any click exists (the Shop Ads page: clicks take precedence over views)", "click_first")]
    shares = {r: credit_rule(PATH, r) for _, r in rules}
    rows = []
    for name, r in rules:
        s = shares[r]
        assert abs(sum(s.values()) - 1.0) < EPS
        rows.append([name] + [m(ORDER_VALUE * s[p[0]], 2) for p in PATH] + [m(ORDER_VALUE * sum(s.values()), 2)])
    T["credit"] = table(["Rule"] + [f"{p[0]} ({p[1].replace('_', ' ')}, {p[2]} h before)" for p in PATH] + ["Total"], rows)
    lin = ORDER_VALUE * shares["linear"]["T1"]
    assert abs(shares["linear"]["T1"] - LINEAR_SHARE_STATED) < EPS and abs(lin - LINEAR_VALUE_STATED) < EPS
    V["order"] = m(ORDER_VALUE, 2)
    V["lin_share"] = pct(LINEAR_SHARE_STATED)
    V["lin_value"] = m(lin, 1)
    last_lab = [k for k, v in shares["last"].items() if v == 1.0][0]
    click_lab = [k for k, v in shares["click_first"].items() if v == 1.0][0]
    last_kind = [p[1] for p in PATH if p[0] == last_lab][0]
    click_kind = [p[1] for p in PATH if p[0] == click_lab][0]
    assert last_lab != click_lab
    V["last_touch"] = last_lab
    V["click_touch"] = click_lab
    V["sent_credit"] = (f"On this four-touch path the last-touch rule gives all {m(ORDER_VALUE, 2)} to {last_lab} (a {last_kind.replace('_', ' ')}), "
                        f"while the rule that lets a click outrank a view gives all of it to {click_lab} (a {click_kind.replace('_', ' ')}); "
                        f"the two rules credit different touches, and every rule's credits add to {m(ORDER_VALUE, 2)}, so the rules change who is credited and not how much.")

    # ---------- 4.2 windows
    cnt = []
    rows = []
    for lab, cd, vd, ed in WIN_SETTINGS:
        ok = [c for c in WIN_CONV if in_window(c[1], c[2], cd, vd, ed)]
        by = {k: sum(1 for c in ok if c[1] == k) for k in ("click", "view", "engaged_view")}
        cnt.append(len(ok))
        rows.append([lab, by["click"], by["view"], by["engaged_view"], len(ok), len(WIN_CONV) - len(ok)])
    T["windows"] = table(["Setting", "Click conversions credited", "View conversions credited", "Engaged-view conversions credited", "All credited", "Not credited"], rows)
    assert cnt == sorted(cnt) and len(set(cnt)) == len(cnt), "toy windows should widen strictly"
    V["n_conv"] = str(len(WIN_CONV))
    V["win_counts"] = ", ".join(str(c) for c in cnt)
    V["win_min"], V["win_max"] = str(cnt[0]), str(cnt[-1])
    V["sent_win"] = (f"Of the {len(WIN_CONV)} toy conversions the four settings credit {cnt[0]}, {cnt[1]}, {cnt[2]} and {cnt[3]}; each wider setting credits "
                     f"{'more' if cnt[1] > cnt[0] and cnt[2] > cnt[1] and cnt[3] > cnt[2] else 'not more'}, and the widest credits {cnt[3] - cnt[0]} more than the narrowest "
                     f"with the same {len(WIN_CONV)} purchases behind them.")
    assert cnt[1] > cnt[0] and cnt[2] > cnt[1] and cnt[3] > cnt[2]
    # LIVE Shopping Ads windows
    longest = max(LSA, key=lambda x: x[1])
    shortest = min(LSA, key=lambda x: x[1])
    ratio = longest[1] // shortest[1]
    assert longest[1] % shortest[1] == 0
    V["lsa_min"] = f"{longest[1]:,}"
    V["lsa_ratio"] = str(ratio)
    V["sent_lsa"] = (f"Of TikTok's three LIVE Shopping Ads windows the {longest[0]} window is the longest ({longest[1]:,} minutes) and the {shortest[0]} window the shortest "
                     f"({shortest[1]} minutes); the longest is {ratio} times the shortest.")

    # ---------- 4.3 dating
    rows = []
    totals_by_touch = {}
    totals_by_conv = {}
    for d, tday, cday in DATE_CONV:
        totals_by_touch[tday] = totals_by_touch.get(tday, 0) + 1
        totals_by_conv[cday] = totals_by_conv.get(cday, 0) + 1
    days = sorted(set(totals_by_touch) | set(totals_by_conv) | set(PULL_DAYS))
    for day in days:
        row = [f"Day {day}", totals_by_touch.get(day, 0), totals_by_conv.get(day, 0)]
        row += [sum(1 for _, t, c in DATE_CONV if t == day and c <= p) if p >= day else "-" for p in PULL_DAYS]
        rows.append(row)
    n = len(DATE_CONV)
    assert sum(totals_by_touch.values()) == n == sum(totals_by_conv.values())
    rows.append(["Total", n, n] + [sum(1 for _, t, c in DATE_CONV if c <= p) for p in PULL_DAYS])
    T["dating"] = table(["Day", "Conversions dated by the ad touch (impression time)", "Conversions dated by the purchase (conversion time)"]
                        + [f"Dated by touch, as pulled on day {p}" for p in PULL_DAYS], rows)
    d1 = totals_by_touch[1]
    d1_pull = [sum(1 for _, t, c in DATE_CONV if t == 1 and c <= p) for p in PULL_DAYS]
    assert d1_pull == sorted(d1_pull) and d1_pull[0] < d1_pull[-1] == d1
    V["date_total"] = str(n)
    V["day1_touch"] = str(d1)
    V["day1_conv"] = str(totals_by_conv.get(1, 0))
    V["day1_first_pull"], V["day1_last_pull"] = str(d1_pull[0]), str(d1_pull[-1])
    V["sent_date"] = (f"Both ways of dating total {n} conversions. Day 1 shows {d1} by touch date and {totals_by_conv.get(1, 0)} by purchase date, "
                      f"which is {word(d1, totals_by_conv.get(1, 0))} by touch date; and the day-1 figure dated by touch grows from {d1_pull[0]} on a day-1 pull to {d1_pull[-1]} on a day-{PULL_DAYS[-1]} pull, "
                      f"so a recent day dated by the touch is {'smaller' if d1_pull[0] < d1_pull[-1] else 'larger'} when pulled early than when pulled late.")
    # time zones
    rows = []
    zone_counts = {}
    for zn, off in TZ_OFFSETS:
        c = {}
        for ts in TZ_PURCHASES:
            d = local_day(ts, off)
            c[d] = c.get(d, 0) + 1
        zone_counts[zn] = c
        assert sum(c.values()) == len(TZ_PURCHASES)
        rows.append([zn] + [c.get(datetime.date(2026, 12, dd), 0) for dd in (1, 2, 3)] + [sum(c.values())])
    T["zones"] = table(["Account time zone", "Purchases on 1 December", "Purchases on 2 December", "Purchases on 3 December", "Total"], rows)
    d2 = {zn: zone_counts[zn].get(datetime.date(2026, 12, 2), 0) for zn, _ in TZ_OFFSETS}
    hi = max(d2, key=d2.get)
    lo = min(d2, key=d2.get)
    assert d2[hi] > d2[lo]
    V["tz_hi"], V["tz_lo"] = f"{hi} ({d2[hi]})", f"{lo} ({d2[lo]})"
    V["sent_tz"] = (f"The same {len(TZ_PURCHASES)} purchases show {d2[hi]} on 2 December in a {hi} account and {d2[lo]} in a {lo} account, "
                    f"so a time-zone mismatch moves purchases between days; each zone still totals {len(TZ_PURCHASES)}.")

    # ---------- 4.4 MMP
    a = sum(1 for g in VIEW_GAPS_H if g <= MMP_VIEW_PAGE_B)
    b = sum(1 for g in VIEW_GAPS_H if g <= MMP_VIEW_PAGE_A)
    assert b > a
    rows = [[f"{g} h", yn(g <= MMP_VIEW_PAGE_B), yn(g <= MMP_VIEW_PAGE_A)] for g in VIEW_GAPS_H]
    rows.append(["Credited", a, b])
    T["mmpview"] = table(["Hours from the ad view to the install", f"Credited with a {MMP_VIEW_PAGE_B}-hour MMP window", f"Credited with a {MMP_VIEW_PAGE_A}-hour MMP window"], rows)
    V["view_a"], V["view_b"] = str(a), str(b)
    V["n_view"] = str(len(VIEW_GAPS_H))
    V["sent_mmpview"] = (f"Of {len(VIEW_GAPS_H)} toy view-then-install gaps a {MMP_VIEW_PAGE_B}-hour MMP view window credits {a} and a {MMP_VIEW_PAGE_A}-hour window credits {b}, "
                         f"which is {b - a} {'more' if b > a else 'fewer'}; the two TikTok pages name different upper limits, so which one applies changes the count.")
    def months(a, b):
        return (b[0] - a[0]) * 12 + (b[1] - a[1])
    gap48 = months(PAGE_MONTH["mmp24"], PAGE_MONTH["mmp48"])
    gap6 = months(PAGE_MONTH["evta_more"], PAGE_MONTH["evta_least"])
    assert gap48 > 0 and gap6 > 0
    V["gap48"], V["gap6"] = str(gap48), str(gap6)
    V["sent_page_mmp"] = (f"The page that gives MMP view-through windows of 1 to {MMP_VIEW_PAGE_A} hours is dated {gap48} months {word(gap48, 0, 'later', 'earlier')} than the page that says most MMPs offer 1 to {MMP_VIEW_PAGE_B} hours, "
                          f"so the {MMP_VIEW_PAGE_A}-hour page is the newer of the two, though neither says it replaces the other.")
    V["sent_page_evta"] = (f"The page that says engaged view means more than six seconds (April 2025) is dated {gap6} months {word(gap6, 0, 'earlier', 'later')} than the page that says at least 6 seconds (November 2026), "
                           f"so the 'at least' wording is on the newer page.")
    jun26 = months(PERF_JUNE, PAGE_MONTH["perf"])
    jun27 = months(PAGE_MONTH["perf"], (PERF_JUNE[0] + 1, PERF_JUNE[1]))
    assert jun26 > 0 and jun27 > 0
    V["jun26"], V["jun27"] = str(jun26), str(jun27)
    V["sent_page_june"] = (f"The Performance Comparison page is dated November 2026; a June 2 in 2026 would be {jun26} months before that date and a June 2 in 2027 would be {jun27} months after it, "
                           f"so the {'earlier' if jun26 < jun27 else 'later'} reading is the nearer one, but the page gives no year and the page cannot settle it.")
    ads = dict(SAN_INSTALLS)
    mmp = {"click": ads["click"] + ads["engaged_view"], "view": ads["view"], "engaged_view": 0}
    assert sum(ads.values()) == sum(mmp.values())
    rows = [["Click-through", ads["click"], mmp["click"]], ["View-through", ads["view"], mmp["view"]], ["Engaged view-through", ads["engaged_view"], mmp["engaged_view"]],
            ["Total", sum(ads.values()), sum(mmp.values())]]
    T["evta"] = table(["Touch kind", "Ads Manager split", "MMP split (engaged views shown as clicks)"], rows)
    V["san_total"] = str(sum(ads.values()))
    V["san_ads_click"], V["san_mmp_click"] = str(ads["click"]), str(mmp["click"])
    V["sent_evta"] = (f"For {sum(ads.values())} toy installs the MMP shows {mmp['click']} click-through installs against {ads['click']} in Ads Manager, "
                      f"{word(mmp['click'], ads['click'])} by {mmp['click'] - ads['click']}, because engaged views are shown as clicks; the totals are equal.")
    mmp_tt = CROSS_TOTAL - CROSS_LATER_OTHER
    V["cross_total"], V["cross_mmp"], V["cross_other"] = str(CROSS_TOTAL), str(mmp_tt), str(CROSS_LATER_OTHER)
    assert CROSS_TOTAL > mmp_tt
    V["sent_cross"] = (f"If TikTok credits {CROSS_TOTAL} installs and {CROSS_LATER_OTHER} of them have a later click on another network, a last-click MMP credits TikTok with {mmp_tt}, "
                       f"{CROSS_LATER_OTHER} fewer than TikTok's own count.")

    # ---------- 4.5 deduplication
    rows = []
    n_in = n_out = n_off = 0
    for lab, ida, idb, mins, has in DEDUP_CASES:
        c = dedup_count(ida, idb, mins, has)
        rows.append([lab, f"{mins:,}" + " min", "event_id" if has else "no event_id", c])
        n_in += 2
        n_out += c
    T["dedup"] = table(["Case (browser copy first)", "Gap between the copies", "Server copy carries", "Purchases counted"], rows)
    n_cases = len(DEDUP_CASES)
    over = n_in - n_out
    V["dd_cases"], V["dd_in"], V["dd_out"], V["dd_over"] = str(n_cases), str(n_in), str(n_out), str(over)
    V["sent_dedup"] = (f"The {n_cases} cases carry {n_in} records of {n_cases} real orders; with the stated rules {n_out} purchases are counted, "
                       f"{'more' if n_out > n_cases else 'not more'} than the {n_cases} real orders, because {n_out - n_cases} of the cases fall outside a rule that matches the copies; "
                       f"with no deduplication at all {n_in} would be counted, {n_in - n_out} more than with the stated rules.")
    assert n_out > n_cases and n_in > n_out

    # ---------- 4.6 modelled
    rep = MOD["observed"] + MOD["modelled"]
    share = MOD["modelled"] / rep
    V["mod_obs"], V["mod_mod"], V["mod_rep"], V["mod_share"] = str(MOD["observed"]), str(MOD["modelled"]), str(rep), pct(share, 1)
    V["sent_mod"] = (f"With {MOD['observed']} observed and {MOD['modelled']} modelled conversions the reported figure is {rep}, {rep - MOD['observed']} {word(rep, MOD['observed'], 'more', 'fewer')} than the observed count, "
                     f"and modelled conversions are {pct(share, 1)} of the reported figure; TikTok's page states no such share and does not say how the two are told apart in reporting.")
    vis = [sum(1 for d in SKAN_DELAYS_H if d <= p) for p in SKAN_PULLS_H]
    assert vis == sorted(vis) and vis[0] < vis[-1] == len(SKAN_DELAYS_H) and max(SKAN_DELAYS_H) <= SKAN_MAX_DELAY_H
    rows = [[f"{p} h", v, len(SKAN_DELAYS_H) - v] for p, v in zip(SKAN_PULLS_H, vis)]
    T["skan"] = table(["Hours after the installs", "Conversions visible", "Conversions not yet reported"], rows)
    V["skan_n"], V["skan_v0"], V["skan_vlast"], V["skan_p0"], V["skan_plast"] = str(len(SKAN_DELAYS_H)), str(vis[0]), str(vis[-1]), str(SKAN_PULLS_H[0]), str(SKAN_PULLS_H[-1])
    V["sent_skan"] = (f"With delays of up to {SKAN_MAX_DELAY_H} hours, a report pulled at {SKAN_PULLS_H[0]} hours shows {vis[0]} of {len(SKAN_DELAYS_H)} toy conversions "
                      f"and one pulled at {SKAN_PULLS_H[-1]} hours shows {vis[-1]}, {vis[-1] - vis[0]} {word(vis[-1], vis[0], 'more', 'fewer')}.")

    # ---------- 4.7 bridge
    B = BRIDGE
    step2 = B["orders"] - B["no_touch"]
    step3 = step2 - B["outside_window"]
    recv = step3 + B["duplicates"]
    counted = step3
    reported = counted + B["modelled"]
    rev_rep = reported * B["avg_value"]
    rev_net = rev_rep * (1 - B["refund_rate"])
    roi_g = rev_rep / B["spend"]
    roi_n = rev_net / B["spend"]
    rows = [["1", "Orders in the shop for the week", f"{B['orders']}", f"{B['orders']}"],
            ["2", "Remove orders with no TikTok ad touch at all", f"- {B['no_touch']}", f"{step2}"],
            ["3", "Remove orders whose touch is outside the window", f"- {B['outside_window']}", f"{step3}"],
            ["4", "Events received if the same orders arrive from Pixel and Events API with no event_id match", f"+ {B['duplicates']}", f"{recv}"],
            ["5", "Deduplication keeps one record per order", f"- {B['duplicates']}", f"{counted}"],
            ["6", "Add modelled conversions (our assumed size)", f"+ {B['modelled']}", f"{reported}"]]
    T["bridge"] = table(["Step", "What happens", "Working", "Conversions"], rows)
    assert reported < B["orders"] and recv > counted
    V["br_orders"], V["br_reported"], V["br_diff"] = str(B["orders"]), str(reported), str(B["orders"] - reported)
    V["br_pct"] = pct(reported / B["orders"], 0)
    assert abs(reported / B["orders"] - round(reported / B["orders"], 2)) < 0.005 and reported < B["orders"]
    V["br_obs"], V["br_recv"] = str(counted), str(recv)
    cpr_rep, cpr_real = B["spend"] / reported, B["spend"] / B["orders"]
    V["br_cpr"], V["br_cpo"] = m(cpr_rep, 2), m(cpr_real, 2)
    V["sent_bridge"] = (f"The shop has {B['orders']} orders and the reported count is {reported}, {B['orders'] - reported} {word(reported, B['orders'], 'more', 'fewer')} than the shop count "
                        f"and equal to {pct(reported / B['orders'])} of the shop count; spend of {m(B['spend'], 2)} gives {m(cpr_rep, 2)} per reported conversion against {m(cpr_real, 2)} per shop order, "
                        f"so the first is {word(cpr_rep, cpr_real)} than the second although both use the same spend.")
    V["rev_rep"], V["rev_net"] = m(rev_rep, 2), m(rev_net, 2)
    V["roi_g"], V["roi_n"] = m(roi_g, 2), m(roi_n, 2)
    V["refund_rate"] = pct(B["refund_rate"])
    V["sent_refund"] = (f"If the reported revenue ({m(rev_rep, 2)}) is gross of refunds, a {pct(B['refund_rate'])} refund rate leaves {m(rev_net, 2)} net, "
                        f"so a return of {m(roi_g, 2)} on gross revenue is {m(roi_n, 2)} on net revenue, {word(roi_n, roi_g)} by {m(abs(roi_g - roi_n), 2)}; "
                        f"TikTok's pages read do not say whether the Product GMV Max ROI is gross of refunds.")
    net_t = NET_GROSS * (1 - NET_REFUND)
    assert abs(net_t - NET_STATED) < EPS
    V["net_example"] = f"{m(NET_GROSS, 0)} and a {pct(NET_REFUND)} refund rate give {m(net_t, 0)}"

    # ---------- 4.8 paper
    rows = []
    totA = totL = 0.0
    for name, A, L in CH:
        C = 1 - L / A
        H = A * C
        I = A * (1 - C)
        assert abs(I - L) < EPS and abs(H - (A - L)) < EPS
        totA += A
        totL += L
        rows.append([name, m(A, 1), m(L, 1), m(C, 2), m(H, 1), m(I, 1)])
    Ct = 1 - totL / totA
    rows.append(["All three", m(totA, 1), m(totL, 1), m(Ct, 3), m(totA - totL, 1), m(totL, 1)])
    T["cannib"] = table(["Channel", "Attributed volume A", "Measured lift", "Cannibalization rate C = 1 - lift / A", "Non-incremental part H = A x C", "Corrected volume A x (1 - C)"], rows)
    cs = [(1 - L / A, name) for name, A, L in CH]
    top = max(cs)
    low = min(cs)
    V["can_total_A"], V["can_total_L"], V["can_total_C"] = m(totA, 1), m(totL, 1), m(Ct, 3)
    V["can_hi"], V["can_lo"] = f"{top[1]} ({m(top[0], 2)})", f"{low[1]} ({m(low[0], 2)})"
    V["sent_cannib"] = (f"On the toy figures the overall cannibalization rate is {m(Ct, 3)}; {top[1]} has the highest rate ({m(top[0], 2)}) and {low[1]} the lowest ({m(low[0], 2)}), "
                        f"so one overall rate would be {'too high' if top[0] > Ct else 'too low'} for {low[1]} and {'too low' if low[0] < Ct else 'too high'} for {top[1]}.")
    assert top[0] > Ct > low[0]
    got = allocate(PARENT_H, CHILD)
    assert abs(sum(got.values()) - PARENT_H) < 1e-6 and all(got[k[0]] <= k[1] + 1e-9 for k in CHILD)
    raw = {k[0]: PARENT_H * k[2] / sum(c[2] for c in CHILD) for k in CHILD}
    rows = [[k[0], m(k[1], 1), m(k[2], 1), m(raw[k[0]], 1), m(got[k[0]], 1), yn(raw[k[0]] > k[1] + EPS)] for k in CHILD]
    rows.append(["Total", m(sum(k[1] for k in CHILD), 1), m(sum(k[2] for k in CHILD), 1), m(sum(raw.values()), 1), m(sum(got.values()), 1), ""])
    T["alloc"] = table(["Child", "Attributed volume (cap)", "Weight", "Share by weight alone", "Share with the cap and redistribution", "Weight alone exceeds the cap"], rows)
    c1 = CHILD[0][0]
    V["alloc_parent"] = m(PARENT_H, 1)
    V["alloc_c1_raw"], V["alloc_c1_got"], V["alloc_c1_cap"] = m(raw[c1], 1), m(got[c1], 1), m(CHILD[0][1], 1)
    assert raw[c1] > CHILD[0][1]
    V["sent_alloc"] = (f"By weight alone {c1} would take {m(raw[c1], 1)}, {word(raw[c1], CHILD[0][1], 'more', 'less')} than its attributed volume of {m(CHILD[0][1], 1)}; "
                       f"the cap holds it to {m(got[c1], 1)} and the other {m(PARENT_H - got[c1], 1)} goes to its siblings, so the children still add to {m(sum(got.values()), 1)}.")
    # paper's printed numbers
    d_red = 100 * (1 - PAPER["device"] / PAPER["raw"])
    e_red = 100 * (1 - PAPER["etdc"] / PAPER["raw"])
    assert abs(d_red - PAPER["device_red"]) <= 0.5 and abs(e_red - PAPER["etdc_red"]) <= 0.5
    V["p_dev_calc"], V["p_etdc_calc"] = m(d_red, 2), m(e_red, 2)
    V["p_dev"], V["p_etdc"] = m(PAPER["device_red"], 2), m(PAPER["etdc_red"], 2)
    V["p_gap"] = m(abs(e_red - PAPER["etdc_red"]), 2)
    V["sent_paper"] = (f"From the printed indexes 1.00, {m(PAPER['device'], 2)} and {m(PAPER['etdc'], 2)} the reductions work out at {m(d_red, 2)}% and {m(e_red, 2)}%, "
                       f"against the printed {m(PAPER['device_red'], 2)}% and {m(PAPER['etdc_red'], 2)}%; the gaps ({m(abs(d_red - PAPER['device_red']), 2)} and {m(abs(e_red - PAPER['etdc_red']), 2)} points) "
                       f"are within what rounding an index to two decimals allows (up to half a point), so the table is internally consistent.")
    V["p_drop"] = str(PAPER["drop_pp"])
    return V, T


# ================================================================= page filling and checking
INLINE = re.compile(r"<!--c:([a-z0-9_]+)-->(.*?)<!--/c-->", re.S)
BLOCK = re.compile(r"(<!--table:([a-z0-9_]+)-->\n)((?:(?!<!--/?table).)*?)(\n<!--/table-->)", re.S)
# figures TikTok's pages or the paper state; they may be typed in the "what is stated" section
ALLOWED = {"1", "2", "3", "5", "6", "7", "14", "24", "28", "30", "35", "48", "72", "90", "60", "2025", "2026", "2027", "0", "100", "18", "8", "15", "10", "4", "9", "120", "25", "64", "180", "32", "50", "20"}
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
    s = re.sub(r"\bF\d+(?:[-–]F?\d+)?\b", "", s)
    s = re.sub(r"\b(?:Example|Step|Table)\s+\d+\b", "", s)
    s = re.sub(r"^#+ .*$", "", s, flags=re.M)
    s = re.sub(r"\b\d\d-[a-z-]+\b|§\s?[\d.]+", "", s)
    s = re.sub(r"\b[Ss]ections?\s+\d+(?:\.\d+)?(?:\s+(?:to|and)\s+\d+(?:\.\d+)?)?", "", s)
    bad = []
    for line in s.splitlines():
        for tok in NUMBER.findall(line):
            if tok.rstrip("%") not in ALLOWED and tok not in ALLOWED:
                bad.append((tok, line.strip()[:100]))
    return bad


def selftest():
    ok = True

    def eq(name, got, want, tol=1e-9):
        nonlocal ok
        good = abs(got - want) <= tol
        ok &= good
        print(("ok   " if good else "FAIL ") + f"{name}: {got} (expected {want})")
    p = [("a", "click", 10), ("b", "view", 1)]
    eq("last touch picks the newest", credit_rule(p, "last")["b"], 1.0)
    eq("first touch picks the oldest", credit_rule(p, "first")["a"], 1.0)
    eq("click precedence picks the click over a newer view", credit_rule(p, "click_first")["a"], 1.0)
    eq("linear shares add to one", sum(credit_rule(p, "linear").values()), 1.0)
    eq("window edge is inclusive", 1.0 if in_window("click", 24, 1, None, None) else 0.0, 1.0)
    eq("view off credits nothing", 1.0 if in_window("view", 1, 7, None, None) else 0.0, 0.0)
    eq("same id inside the window counts once", dedup_count("x", "x", 10, True), 1)
    eq("different ids count twice", dedup_count("x", "y", 10, True), 2)
    g = allocate(10.0, [("a", 3.0, 0.5), ("b", 20.0, 0.5)])
    eq("allocation respects a cap", g["a"], 3.0)
    eq("allocation adds to the parent", g["a"] + g["b"], 10.0)
    eq("a day shifts across a zone boundary", float(local_day(datetime.datetime(2026, 12, 1, 23, 30), 8.0).day), 2.0)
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
