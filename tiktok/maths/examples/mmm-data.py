#!/usr/bin/env python3
"""Worked examples for tiktok/maths/mmm-data.md (roadmap card T-14). Python 3.9+, standard library only.

  python3 -I tiktok/maths/examples/mmm-data.py --print          print every computed value and table
  python3 -I tiktok/maths/examples/mmm-data.py --check [page]   exit 1 if the page and the script disagree
  python3 -I tiktok/maths/examples/mmm-data.py --write [page]   rewrite the marked values in the page
  python3 -I tiktok/maths/examples/mmm-data.py --selftest       check the helper code against closed-form cases

[page] is the path of a copy of the page to read (the mutation test passes a doctored copy); it defaults to the real page.

The page marks computed numbers as <!--c:KEY-->value<!--/c--> and whole tables as <!--table:KEY--> ... <!--/table-->.
Every sentence on the page that states a comparison, an order or an overlap (the words higher, lower, more, fewer, longer,
shorter, earlier, later) is built here from the computed values and asserted, so --check fails if a sentence and the numbers
disagree.

TikTok publishes a list of column names for its media mix model (MMM) data (a linked sheet) but no definitions, no fill rules and no row counts. Inputs marked TIKTOK are figures
TikTok's pages state (the page names the source). Inputs marked GUIDE are figures Meta's Robyn analyst's guide or Google's
Meridian data-collection page state. Inputs marked ILLUSTRATIVE are round numbers, not benchmarks and not TikTok data.
"""
import argparse
import datetime
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_PAGE = os.path.join(HERE, "..", "mmm-data.md")
D = datetime.date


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


def day(d):
    return f"{d.day} {d.strftime('%B %Y')}"


def add_years(d, n):
    try:
        return d.replace(year=d.year + n)
    except ValueError:  # 29 February
        return d.replace(year=d.year + n, day=28)


def week_start(d, start_weekday):
    """First day of the week containing d, when weeks start on start_weekday (Monday = 0 ... Sunday = 6)."""
    return d - datetime.timedelta(days=(d.weekday() - start_weekday) % 7)


# ================================================================= inputs
# ---- TIKTOK: "Media Mix Modeling" help page (last updated August 2025): paid data (including Pangle) for 4 years, earned since 1 July 2023
HISTORY_YEARS = 4
EARNED_START = D(2023, 7, 1)
# ---- the date this page was written: the history is counted back from here (the pages do not say from which day a request counts)
READ_DATE = D(2026, 12, 18)
# ---- TIKTOK: the blog post (7 October 2025) names these badged MMM partners
PARTNERS = ["Annalect", "Bunker", "Choreograph Nordics", "Choreograph Warsaw", "Data Intelligence Romania", "Kochava", "MetricWorks",
            "Nielsen", "Ovative", "PMG", "Precis", "Sellforte", "Tinuiti", "Uncover", "Yotta"]
# ---- TIKTOK: the help page names three of them as the providers it works with
HELP_PARTNERS = ["Nielsen", "MetricWorks", "Sellforte"]
# ---- TIKTOK: the help page and blog quote 23x higher than last-click (an Ovative Group MMM analysis, 2024)
CLAIM_X = 23
# ---- VENDOR (not TikTok): Adverity's TikTok MMM connector page lists these most-used metrics and dimensions (read 2026-12-18)
VENDOR_METRICS = ["2_sec_video_views", "advertiser_currency_code_cost", "clicks", "impressions", "usd_cost", "video_views", "video_views_100percent"]
VENDOR_DIMS = ["aco_type", "ad_group_id", "ad_group_name", "ad_id", "ad_id_name", "ad_product_position", "advertiser_id", "advertiser_name",
               "advertising_objective", "aeo_type", "brand", "campaign_category", "campaign_id", "campaign_name", "country_code", "country_name",
               "currency_code", "custom_audience", "customer_name", "date", "dma_id", "dma_name", "dpa_local_audience", "impression_type", "is_spark",
               "lookalike_audience", "pricing_type", "sub_brand", "targeted_audience_age", "targeted_audience_gender", "targeted_audience_interest",
               "targeted_audience_language", "targeted_audience_platform_type", "targeted_audience_provinces"]
# ---- TIKTOK: header row of the Sample Output tab of the "MMM templated data schema" sheet linked from the developer page (read 2026-12-18);
SHEET_COLS = ["advertiser_id", "campaign_id", "ad_group_id", "ad_id", "custom_audience", "lookalike_audience", "currency_code", "usd_cost",
              "advertiser_currency_code_cost", "impressions", "clicks", "video_views", "2_sec_video_views", "video_views_100percent",
              "targeted_audience_age", "targeted_audience_gender", "targeted_audience_provinces", "targeted_audience_platform_type",
              "targeted_audience_language", "targeted_audience_interest", "advertiser_name", "customer_name", "campaign_name", "ad_group_name",
              "ad_id_name", "country_code", "ad_product_position", "campaign_category", "dpa_local_audience", "advertising_objective", "brand",
              "sub_brand", "aeo_type", "aco_type", "is_spark", "date", "dma_id", "dma_name", "country_name", "impression_type", "product_level1",
              "product_level2", "product_level3", "product_level4", "product_breaker", "pricing_type"]
SHEET_COUNTS = ["usd_cost", "advertiser_currency_code_cost", "impressions", "clicks", "video_views", "2_sec_video_views", "video_views_100percent"]
# ---- TIKTOK: the blog post's Nielsen study covers 7 retail advertisers
NIELSEN_ADVERTISERS = 7
# ---- GUIDE: Robyn analyst's guide: at least two years of weekly data; one variable per ten observations
ROBYN_YEARS, ROBYN_OBS_PER_VAR = 2, 10
# ---- GUIDE: Meridian data-collection page: at least two years of weekly data for a geo model, three for a national model
MER_GEO_YEARS, MER_NAT_YEARS = 2, 3
WEEKS_PER_YEAR = 52
# ---- ILLUSTRATIVE: 14 days of one campaign, starting on a Sunday: (impressions, spend)
TOY_START = D(2026, 11, 29)
TOY_ROWS = [(10000, 100), (12000, 120), (11000, 110), (13000, 130), (12500, 125), (9000, 90), (8000, 80),
            (10500, 105), (11500, 115), (12000, 120), (12500, 125), (13500, 135), (9500, 95), (8500, 85)]
SUNDAY, MONDAY = 6, 0
# ---- ILLUSTRATIVE: last-click return on spend of 1.00
LAST_CLICK_ROI = 1.0


def weekly(start_weekday):
    """{week start: [days, impressions, spend]} for the toy rows."""
    out = {}
    for i, (imp, sp) in enumerate(TOY_ROWS):
        d = TOY_START + datetime.timedelta(days=i)
        w = week_start(d, start_weekday)
        a = out.setdefault(w, [0, 0, 0])
        a[0] += 1
        a[1] += imp
        a[2] += sp
    return dict(sorted(out.items()))


# ================================================================= computation
def compute():
    V, T = {}, {}

    # ---- Example 1: how long is up to four years, counted in days and weeks
    paid_start = add_years(READ_DATE, -HISTORY_YEARS)
    paid_days = (READ_DATE - paid_start).days
    paid_weeks, paid_rem = divmod(paid_days, 7)
    earned_days = (READ_DATE - EARNED_START).days
    earned_weeks, earned_rem = divmod(earned_days, 7)
    gap = paid_days - earned_days
    assert paid_days > earned_days
    V["paid_start"] = day(paid_start)
    V["read_date"] = day(READ_DATE)
    V["earned_start"] = day(EARNED_START)
    V["paid_days"] = m(paid_days, 0)
    V["paid_weeks"] = m(paid_weeks, 0)
    V["paid_rem"] = m(paid_rem, 0)
    V["earned_days"] = m(earned_days, 0)
    V["earned_weeks"] = m(earned_weeks, 0)
    V["earned_rem"] = m(earned_rem, 0)
    V["gap_days"] = m(gap, 0)
    V["gap_weeks"] = m(gap / 7, 1)
    V["earned_share"] = pct(earned_days / paid_days, 0)
    V["paid_years_check"] = m(paid_days / 365.25, 2)
    V["earned_years"] = m(earned_days / 365.25, 2)
    V["vend_metrics"] = m(len(VENDOR_METRICS), 0)
    V["vend_dims"] = m(len(VENDOR_DIMS), 0)
    assert len(set(VENDOR_DIMS)) == len(VENDOR_DIMS) and len(set(VENDOR_METRICS)) == len(VENDOR_METRICS)
    V["nielsen_n"] = m(NIELSEN_ADVERTISERS, 0)
    # the sheet's columns against the vendor's list
    assert len(set(SHEET_COLS)) == len(SHEET_COLS) and all(c in SHEET_COLS for c in SHEET_COUNTS)
    vend_all = set(VENDOR_METRICS) | set(VENDOR_DIMS)
    shared = [c for c in SHEET_COLS if c in vend_all]
    sheet_only = [c for c in SHEET_COLS if c not in vend_all]
    vend_only = [c for c in vend_all if c not in SHEET_COLS]
    V["sheet_n"] = m(len(SHEET_COLS), 0)
    V["sheet_counts"] = m(len(SHEET_COUNTS), 0)
    V["sheet_other"] = m(len(SHEET_COLS) - len(SHEET_COUNTS), 0)
    V["shared_n"] = m(len(shared), 0)
    V["vend_n"] = m(len(vend_all), 0)
    V["sheet_only_n"] = m(len(sheet_only), 0)
    V["sheet_only_names"] = ", ".join(sheet_only)
    V["vend_only_n"] = m(len(vend_only), 0)
    rate_cols = [c for c in SHEET_COLS if re.search(r"rate|ctr|ratio|share", c)]
    conv_cols = [c for c in SHEET_COLS if re.search(r"conver|sale|revenue|order|purchase|gmv|lead", c)]
    V["rate_cols"] = m(len(rate_cols), 0)
    V["conv_cols"] = m(len(conv_cols), 0)
    assert not rate_cols and not conv_cols, (rate_cols, conv_cols)
    V["sent_sheet"] = (f"The sheet's header row has {m(len(SHEET_COLS), 0)} columns: {m(len(SHEET_COUNTS), 0)} counts or costs and {m(len(SHEET_COLS) - len(SHEET_COUNTS), 0)} others. "
                       f"The vendor's list ({m(len(vend_all), 0)} names) shares {m(len(shared), 0)} names with it, has {m(len(vend_only), 0)} that the sheet lacks, and the sheet has {m(len(sheet_only), 0)} the vendor's list lacks ({', '.join(sheet_only)}); "
                       f"the sheet is {word(len(SHEET_COLS), len(vend_all), 'longer', 'shorter')} than the vendor's list. None of its names is a rate ({m(len(rate_cols), 0)}) and none names a conversion, sale or order ({m(len(conv_cols), 0)}).")
    V["partner_n"] = m(len(PARTNERS), 0)
    V["help_partner_n"] = m(len(HELP_PARTNERS), 0)
    both = [p for p in HELP_PARTNERS if p in PARTNERS]
    V["help_in_blog"] = m(len(both), 0)
    assert len(both) == len(HELP_PARTNERS), "every help-page partner should be in the blog list"
    V["sent_hist"] = (
        f"Counted back from {day(READ_DATE)}, four years of paid history start on {day(paid_start)}: {m(paid_days, 0)} days, "
        f"{m(paid_weeks, 0)} whole weeks and {m(paid_rem, 0)} days over. Earned history starts on {day(EARNED_START)}: {m(earned_days, 0)} days, "
        f"{m(earned_weeks, 0)} whole weeks and {m(earned_rem, 0)} days over. The earned history is {word(earned_days, paid_days, 'longer', 'shorter')} than the paid history, "
        f"by {m(gap, 0)} days ({m(gap / 7, 1)} weeks), and covers {pct(earned_days / paid_days, 0)} of it.")

    # ---- Example 2: against the history the two tools' pages ask for
    r_wk = ROBYN_YEARS * WEEKS_PER_YEAR
    g_wk = MER_GEO_YEARS * WEEKS_PER_YEAR
    n_wk = MER_NAT_YEARS * WEEKS_PER_YEAR
    V["need_robyn"] = m(r_wk, 0)
    V["need_geo"] = m(g_wk, 0)
    V["need_nat"] = m(n_wk, 0)
    V["paid_vs_robyn"] = m(paid_weeks / r_wk, 2)
    V["paid_vs_nat"] = m(paid_weeks / n_wk, 2)
    V["earned_vs_robyn"] = m(earned_weeks / r_wk, 2)
    V["earned_vs_nat"] = m(earned_weeks / n_wk, 2)
    d104 = EARNED_START + datetime.timedelta(days=7 * r_wk)
    d156 = EARNED_START + datetime.timedelta(days=7 * n_wk)
    assert (d156 - EARNED_START).days == 1092 and d104 < d156 <= READ_DATE
    V["earned_104w_date"] = day(d104)
    V["earned_156w_date"] = day(d156)
    V["earned_156w_days_ago"] = m((READ_DATE - d156).days, 0)
    earned_3y = add_years(EARNED_START, MER_NAT_YEARS)
    earned_2y = add_years(EARNED_START, MER_GEO_YEARS)
    V["earned_2y_date"] = day(earned_2y)
    V["earned_3y_date"] = day(earned_3y)
    V["earned_3y_days_ago"] = m((READ_DATE - earned_3y).days, 0)
    V["vars_paid"] = m(paid_weeks / ROBYN_OBS_PER_VAR, 1)
    V["vars_earned"] = m(earned_weeks / ROBYN_OBS_PER_VAR, 1)
    V["rows_per_var"] = m(ROBYN_OBS_PER_VAR, 0)
    V["w_robyn_years"] = m(ROBYN_YEARS, 0)
    V["w_geo_years"] = m(MER_GEO_YEARS, 0)
    V["w_nat_years"] = m(MER_NAT_YEARS, 0)
    for nm, wk, ref, rn in (("paid", paid_weeks, r_wk, "Robyn's two years"), ("paid", paid_weeks, n_wk, "Meridian's three years"),
                            ("earned", earned_weeks, r_wk, "Robyn's two years"), ("earned", earned_weeks, n_wk, "Meridian's three years")):
        assert wk > ref, f"{nm} history must exceed {rn} for the sentence below"
    assert paid_weeks > earned_weeks and earned_weeks > n_wk
    V["sent_need"] = (
        f"In whole weeks, four years of paid history is {m(paid_weeks, 0)} weeks, {m(paid_weeks / r_wk, 2)} times the {m(r_wk, 0)} weeks of Robyn's two-year minimum and "
        f"{m(paid_weeks / n_wk, 2)} times the {m(n_wk, 0)} weeks of Meridian's three-year national rule of thumb. The earned history, {m(earned_weeks, 0)} weeks, is also "
        f"{word(earned_weeks, n_wk, 'more', 'fewer')} than {m(n_wk, 0)} weeks, but only since {day(d156)} ({m((READ_DATE - d156).days, 0)} days before {day(READ_DATE)}); "
        f"before that day it was shorter than {m(n_wk, 0)} weeks. At one variable per {m(ROBYN_OBS_PER_VAR, 0)} observations the paid history can carry about "
        f"{m(paid_weeks / ROBYN_OBS_PER_VAR, 1)} variables and the earned history about {m(earned_weeks / ROBYN_OBS_PER_VAR, 1)}, which is {word(earned_weeks, paid_weeks, 'more', 'fewer')} than the paid history.")

    # ---- Example 3: the same 14 daily rows, weeks starting on a Sunday and on a Monday
    sun, mon = weekly(SUNDAY), weekly(MONDAY)
    assert sum(v[1] for v in sun.values()) == sum(v[1] for v in mon.values()) == sum(r[0] for r in TOY_ROWS)
    assert sum(v[2] for v in sun.values()) == sum(v[2] for v in mon.values()) == sum(r[1] for r in TOY_ROWS)
    tot_imp = sum(r[0] for r in TOY_ROWS)
    tot_sp = sum(r[1] for r in TOY_ROWS)
    rows = []
    for rule, wk in (("Sunday", sun), ("Monday", mon)):
        for w, (n, imp, sp) in wk.items():
            rows.append((rule, day(w) if False else f"{w.day} {w.strftime('%b')}", f"{n} of 7", m(imp, 0), m(sp, 0)))
    T["weekly"] = table(["Weeks start on", "Week begins", "Days present", "Impressions", "Spend"], rows)
    full_sun = [w for w, v in sun.items() if v[0] == 7]
    full_mon = [w for w, v in mon.items() if v[0] == 7]
    assert len(full_sun) == 2 and len(full_mon) == 1
    part_mon = [v for v in mon.values() if v[0] < 7]
    assert len(part_mon) == 2
    V["toy_days"] = m(len(TOY_ROWS), 0)
    V["toy_imp"] = m(tot_imp, 0)
    V["toy_sp"] = m(tot_sp, 0)
    V["sun_full"] = m(len(full_sun), 0)
    V["mon_full"] = m(len(full_mon), 0)
    V["mon_part_days"] = " and ".join(str(v[0]) for v in part_mon)
    s1, s2 = sun[full_sun[0]], sun[full_sun[1]]
    mf = mon[full_mon[0]]
    V["sun_w1_imp"] = m(s1[1], 0)
    V["sun_w2_imp"] = m(s2[1], 0)
    V["mon_full_imp"] = m(mf[1], 0)
    V["mon_full_sp"] = m(mf[2], 0)
    assert s1[1] != mf[1]
    V["sent_weeks"] = (
        f"The {m(len(TOY_ROWS), 0)} daily rows hold {m(tot_imp, 0)} impressions and {m(tot_sp, 0)} spend however they are grouped. Weeks starting on Sunday give {len(full_sun)} whole weeks of "
        f"{m(s1[1], 0)} and {m(s2[1], 0)} impressions. Weeks starting on Monday give {len(full_mon)} whole week ({m(mf[1], 0)} impressions) and two part weeks of {V['mon_part_days']} days. "
        f"The first Sunday week's impressions are {word(s1[1], mf[1], 'higher', 'lower')} than the only whole Monday week's, so the same rows give a different weekly series.")

    # ---- Example 4: what "23x higher" can mean
    as_high = CLAIM_X * LAST_CLICK_ROI
    higher_by = LAST_CLICK_ROI + CLAIM_X * LAST_CLICK_ROI
    V["claim_x"] = m(CLAIM_X, 0)
    V["lc_roi"] = m(LAST_CLICK_ROI, 2)
    V["read_as"] = m(as_high, 2)
    V["read_more"] = m(higher_by, 2)
    V["read_gap"] = m(higher_by - as_high, 2)
    V["sent_claim"] = (
        f"From a last-click return of {m(LAST_CLICK_ROI, 2)} per unit of spend (an illustrative input), \"{m(CLAIM_X, 0)}x as high\" gives {m(as_high, 2)}, while \"{m(CLAIM_X, 0)} times higher\" "
        f"read strictly as an addition of {m(CLAIM_X, 0)} times gives {m(higher_by, 2)}; the second reading is {word(higher_by, as_high, 'higher', 'lower')} than the first by {m(higher_by - as_high, 2)}, "
        f"and TikTok's pages do not say which reading they mean.")

    # ---- the short answers on the page
    V["short_hist"] = (f"Four years back from {day(READ_DATE)} is {m(paid_days, 0)} days, or {m(paid_weeks, 0)} whole weeks; the earned history is {m(earned_days, 0)} days, "
                       f"{word(earned_days, paid_days, 'longer', 'shorter')} than the paid history by {m(gap, 0)} days.")
    V["short_need"] = (f"{m(paid_weeks, 0)} paid weeks are {m(paid_weeks / r_wk, 2)} times Robyn's {m(r_wk, 0)}-week minimum and {m(paid_weeks / n_wk, 2)} times Meridian's {m(n_wk, 0)}-week national rule.")
    V["short_weeks"] = (f"The same {m(len(TOY_ROWS), 0)} toy days give {len(full_sun)} whole weeks when weeks start on Sunday and {len(full_mon)} whole week plus two part weeks when they start on Monday.")
    V["short_sheet"] = V["sent_sheet"]
    return V, T


# ================================================================= page filling and checking
INLINE = re.compile(r"<!--c:([a-z0-9_]+)-->(.*?)<!--/c-->", re.S)
BLOCK = re.compile(r"(<!--table:([a-z0-9_]+)-->\n)((?:(?!<!--/?table).)*?)(\n<!--/table-->)", re.S)
# figures TikTok's pages state or that name a date, a count of pages or an ordinal; they may be typed in the "what is stated" section
ALLOWED = {"1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "12", "14", "15", "18", "20", "23", "24", "25", "34", "2020", "2021", "2022", "2023", "2024", "2025", "2026", "2027", "0", "100", "0.7", "2.5", "1.4", "30", "60", "45"}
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
    eq("four calendar years across one leap day", (D(2026, 12, 18) - add_years(D(2026, 12, 18), -4)).days, 1461)
    eq("four years back from a 29 February", add_years(D(2024, 2, 29), -4).day, 29)
    eq("one year back from 29 February moves to the 28th", add_years(D(2024, 2, 29), -1).day, 28)
    eq("a Sunday starts its own week under a Sunday rule", (week_start(D(2026, 11, 29), SUNDAY) - D(2026, 11, 29)).days, 0)
    eq("a Sunday belongs to the previous Monday's week", (D(2026, 11, 29) - week_start(D(2026, 11, 29), MONDAY)).days, 6)
    eq("a Wednesday is two days after its Monday", (D(2026, 12, 2) - week_start(D(2026, 12, 2), MONDAY)).days, 2)
    eq("the toy start day is a Sunday", float(TOY_START.weekday()), 6.0)
    eq("weekly sums keep the total", float(sum(v[1] for v in weekly(MONDAY).values())), float(sum(r[0] for r in TOY_ROWS)))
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
