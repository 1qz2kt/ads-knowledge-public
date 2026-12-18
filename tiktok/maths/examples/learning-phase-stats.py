#!/usr/bin/env python3
"""Worked examples for tiktok/maths/learning-phase-stats.md (roadmap card T-07). Python 3.9+, standard library only.

  python3 -I tiktok/maths/examples/learning-phase-stats.py --print          print every computed value and table
  python3 -I tiktok/maths/examples/learning-phase-stats.py --check [page]   exit 1 if the page and the script disagree
  python3 -I tiktok/maths/examples/learning-phase-stats.py --write [page]   rewrite the marked values in the page
  python3 -I tiktok/maths/examples/learning-phase-stats.py --selftest       check the maths against published reference values

[page] is the path of a copy of the page to read (the mutation test passes a doctored copy); it defaults to the real page.

The page marks computed numbers as <!--c:KEY-->value<!--/c--> and whole tables as <!--table:KEY--> ... <!--/table-->.
Every sentence on the page that states a comparison or an order is built here from the computed values and asserted,
so --check fails if a sentence and the numbers disagree. Inputs are either quoted from a TikTok page (the comment above
each input names it) or marked illustrative. TikTok publishes no statistical model of its learning phase: the
statistics are textbook theory (NIST/SEMATECH e-Handbook, NCHS, Boyd and Vandenberghe, James et al.), not TikTok's method.
"""
import argparse
import math
import os
import re
import sys
from statistics import NormalDist

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_PAGE = os.path.join(HERE, "..", "learning-phase-stats.md")

# ---- inputs quoted from TikTok pages (fids in the page's source map) ---------------------------------------------
THRESHOLDS = [10, 20, 25, 40, 50]  # 10: enough budget to pass learning and get 10 conversions; 20: CBO deeper funnel and
#                                    search web conversion first week; 25: short flights and volatility; 40: LIVE shopping
#                                    per TikTok Shop; 50: general conversion campaigns, CBO installs, Smart+ and others
DAYS = 7                   # the week TikTok's pages use for the 50 (troubleshooting page) and for the volatility figure
MAXRES_DAILY_X = 10        # Max Results: daily budget 10 times the average daily CPA of the past 7 days (best practices for bidding)
LIVE_BUDGET_X = 40         # LIVE shopping: whole campaign budget 40 times the historical average CPA
DEEP_MIN_X, INSTALL_MIN_X, SHALLOW_MIN_X = 10, 20, 50   # Budget best practices: minimum budget as multiples of current CPA
CBO_WAIT = (50, 20)        # CBO FAQ: wait for another 50 (installs) or 20 (deeper funnel) after each campaign adjustment
CBO_DAYS = 3               # CBO page: wait at least three days or at least 50 conversions before new adjustments
# ---- conventions ---------------------------------------------------------------------------------------------------
CONF = 0.95
# ---- illustrative inputs (round numbers, not benchmarks) -----------------------------------------------------------
RATE = 0.025               # a conversion rate of 2.5% results per trial
SPEND = 1000.0             # a weekly spend, for the cost-per-result example
BUDGET_MULTS = [1, 2, 3, 4, 5, 6, 7, 8, 10]   # daily budget as a multiple of the cost per result
CHANCES = [0.5, 0.8, 0.95]
WAIT_RATES = [2, 5, 10]    # results per day, for the waiting-time example
EDIT_N1, EDIT_M = 2000, 200
EDIT_CHANGES = [0.10, 1.00]
EDIT_M_ROWS = [200, 400, 800]
LADDER_REF = 100           # one larger count for comparison


# ---- maths ---------------------------------------------------------------------------------------------------------
def zq(conf=CONF):
    return NormalDist().inv_cdf(1 - (1 - conf) / 2)


def _lse(logs):
    m = max(logs)
    return m + math.log(math.fsum(math.exp(x - m) for x in logs))


def poisson_cdf(k, lam):
    if k < 0:
        return 0.0
    if lam == 0:
        return 1.0
    return min(1.0, math.exp(_lse([-lam + i * math.log(lam) - math.lgamma(i + 1) for i in range(k + 1)])))


def poisson_sf_ge(k, lam):
    return 1.0 if k <= 0 else max(0.0, 1.0 - poisson_cdf(k - 1, lam))


def poisson_quantile(q, lam):
    n = 0
    while poisson_cdf(n, lam) < q:
        n += 1
    return n


def bisect(f, lo, hi, increasing, target, iters=200):
    for _ in range(iters):
        mid = (lo + hi) / 2
        if (f(mid) < target) == increasing:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def garwood(n, conf=CONF):
    a = (1 - conf) / 2
    lo = 0.0 if n == 0 else bisect(lambda lam: poisson_sf_ge(n, lam), 0.0, n + 10.0, True, a)
    hi = bisect(lambda lam: poisson_cdf(n, lam), 0.0, n + 20 * math.sqrt(n + 1) + 40, False, a)
    return lo, hi


def binom_cdf(k, n, p):
    if k < 0:
        return 0.0
    if k >= n or p <= 0:
        return 1.0
    if p >= 1:
        return 0.0
    lp, lq = math.log(p), math.log1p(-p)
    return min(1.0, math.exp(_lse([math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * lp + (n - i) * lq
                                   for i in range(k + 1)])))


def clopper_pearson(k, n, conf=CONF):
    a = (1 - conf) / 2
    lo = 0.0 if k == 0 else bisect(lambda p: 1.0 - binom_cdf(k - 1, n, p), 0.0, 1.0, True, a)
    hi = 1.0 if k == n else bisect(lambda p: binom_cdf(k, n, p), 0.0, 1.0, False, a)
    return lo, hi


def wilson(k, n, conf=CONF):
    z, ph = zq(conf), k / n
    centre = (ph + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return centre - half, centre + half


def wald(k, n, conf=CONF):
    z, ph = zq(conf), k / n
    half = z * math.sqrt(ph * (1 - ph) / n)
    return ph - half, ph + half


def cpr_moments(spend, lam):
    """Exact mean and SD of spend/N for N ~ Poisson(lam), given N >= 1."""
    top = int(lam + 15 * math.sqrt(lam) + 60)
    ps = [(n, math.exp(-lam + n * math.log(lam) - math.lgamma(n + 1))) for n in range(1, top)]
    tot = math.fsum(p for _, p in ps)
    mean = math.fsum(p * spend / n for n, p in ps) / tot
    var = math.fsum(p * (spend / n - mean) ** 2 for n, p in ps) / tot
    return mean, math.sqrt(var)


def rmse_pool(n1, p1, m, p2):
    sd_a = math.sqrt(p2 * (1 - p2) / m)
    mean_b = (n1 * p1 + m * p2) / (n1 + m)
    var_b = (n1 * p1 * (1 - p1) + m * p2 * (1 - p2)) / (n1 + m) ** 2
    bias_b = mean_b - p2
    return sd_a, math.sqrt(var_b), bias_b, math.sqrt(var_b + bias_b ** 2)


def pool_breakeven(m, rise=True):
    def gap(ch):
        sd_a, _, _, rm_b = rmse_pool(EDIT_N1, RATE, m, RATE * (1 + ch))
        return rm_b - sd_a
    return bisect(gap, 0.0, 3.0, True, 0.0) if rise else bisect(gap, -0.99, 0.0, False, 0.0)


def lam_for_chance(thr, q):
    """Expected count at which P(N >= thr) = q."""
    return bisect(lambda lam: poisson_sf_ge(thr, lam), 0.01, thr * 3.0 + 50, True, q)


# ---- formatting ----------------------------------------------------------------------------------------------------
def pct(x, d=1):
    return f"{100 * x:.{d}f}%"


def spct(x, d=1):
    return f"{100 * x:+.{d}f}%".replace("-", "−")


def num(x, d=1):
    return f"{x:,.{d}f}"


def pct_tail(x):
    if x < 0.005:
        return "<1%"
    if x > 0.995:
        return ">99%"
    return pct(x, 0)


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def band(p):
    """Words for a chance, derived from the number: used so a sentence cannot disagree with it."""
    if p < 0.05:
        return "very unlikely"
    if p < 0.45:
        return "less likely than not"
    if p <= 0.55:
        return "about as likely as not"
    if p <= 0.95:
        return "more likely than not"
    return "very likely"


def compute():
    V, T = {}, {}
    z = zq()
    V["z95"] = f"{z:.2f}"
    V["conf"] = pct(CONF, 0)
    V["days"] = str(DAYS)
    for t in THRESHOLDS:
        V[f"n{t}"] = str(t)
    V["n100"] = str(LADDER_REF)
    V["pct_lo"], V["pct_hi"] = "2.5th", "97.5th"

    # ---- Example 1: the relative spread of a count at each threshold ----
    ctx = {10: "enough budget to pass learning (one page)", 20: "CBO deeper funnel; search web conversion, first week",
           25: "short flights; volatility starts to fall", 40: "LIVE shopping, per TikTok Shop",
           50: "general conversion campaigns; CBO installs; Smart+"}
    rows, rse, gi = [], {}, {}
    for n in THRESHOLDS + [LADDER_REF]:
        lo, hi = garwood(n)
        rse[n], gi[n] = 1 / math.sqrt(n), (lo, hi)
        rows.append([n, ctx.get(n, "(comparison only)"), pct(rse[n]), f"{num(lo)} to {num(hi)}",
                     f"{spct(lo / n - 1, 0)} to {spct(hi / n - 1, 0)}"])
    T["count"] = table(["Results seen, n", "Where a TikTok page uses it", "Relative spread, 1/√n",
                        "95% interval for the true mean count", "Same interval relative to n"], rows)
    for n in THRESHOLDS + [LADDER_REF]:
        V[f"rse{n}"] = pct(rse[n])
        V[f"gl{n}"], V[f"gh{n}"] = num(gi[n][0]), num(gi[n][1])
        V[f"glr{n}"], V[f"ghr{n}"] = spct(gi[n][0] / n - 1, 0), spct(gi[n][1] / n - 1, 0)
    assert all(rse[a] > rse[b] for a, b in zip(THRESHOLDS, THRESHOLDS[1:])), "spread must fall as the count rises"
    width = {n: (gi[n][1] - gi[n][0]) / n for n in THRESHOLDS}
    assert all(width[a] > width[b] for a, b in zip(THRESHOLDS, THRESHOLDS[1:])), "relative interval width must fall"
    ratio_25_50 = rse[25] / rse[50]
    assert abs(ratio_25_50 - math.sqrt(2)) < 1e-9
    V["ratio_25_50"] = f"{ratio_25_50:.2f}"
    V["sent_order"] = (f"The relative spread falls at every step up the ladder, from {pct(rse[10])} at {THRESHOLDS[0]} results "
                       f"to {pct(rse[50])} at {THRESHOLDS[-1]}; the 95% interval relative to the count narrows from "
                       f"{V['glr10']} to {V['ghr10']} at {THRESHOLDS[0]} results to {V['glr50']} to {V['ghr50']} at {THRESHOLDS[-1]}.")
    need = int(round((1 / (rse[25] / 2)) ** 2))
    assert need == 4 * 25
    V["quad25"] = str(need)
    V["fall_20_to_50"] = pct(1 - rse[50] / rse[20], 0)
    V["fall_40_to_50"] = pct(1 - rse[50] / rse[40], 0)
    assert rse[20] > rse[50] and rse[40] > rse[50]
    V["sent_flat"] = (f"Doubling the count from {THRESHOLDS[2]} to {THRESHOLDS[4]} results cuts the relative spread by a factor of "
                      f"{ratio_25_50:.2f}, from {pct(rse[25])} to {pct(rse[50])}; to halve it again would take {V['quad25']} results.")
    assert 2 * THRESHOLDS[2] == THRESHOLDS[4]
    ov_lo, ov_hi = max(gi[40][0], gi[50][0]), min(gi[40][1], gi[50][1])
    ov = ov_hi - ov_lo
    assert ov > 0
    sh40, sh50 = ov / (gi[40][1] - gi[40][0]), ov / (gi[50][1] - gi[50][0])
    assert 0.5 < sh50 < sh40 < 0.75
    V["sent_overlap"] = (f"The intervals for {THRESHOLDS[3]} and {THRESHOLDS[4]} results overlap from {num(ov_lo)} to {num(ov_hi)}, "
                         f"which is {pct(sh40, 0)} of the width of the first and {pct(sh50, 0)} of the second: more than half of each, not all of either.")
    V["wald50"] = pct(z / math.sqrt(50), 0)

    # ---- Example 2: a rate at each count ----
    rows, rate_half = [], {}
    for n in THRESHOLDS + [LADDER_REF]:
        t = round(n / RATE)
        wl, wh = wald(n, t)
        sl, sh = wilson(n, t)
        cl, ch = clopper_pearson(n, t)
        rate_half[n] = (sh - sl) / 2 / RATE
        rows.append([n, f"{t:,}", pct(n / t, 2), f"{pct(wl, 2)} to {pct(wh, 2)}", f"{pct(sl, 2)} to {pct(sh, 2)}",
                     f"{pct(cl, 2)} to {pct(ch, 2)}", pct(rate_half[n], 0)])
    T["rate"] = table(["Results k", "Trials t", "Estimate k/t", "Wald 95%", "Wilson 95%", "Exact (Clopper–Pearson) 95%",
                       "Wilson half-width ÷ estimate"], rows)
    V["rate"] = pct(RATE, 1)
    for n in THRESHOLDS:
        V[f"rh{n}"] = pct(rate_half[n], 0)
        V[f"t{n}"] = f"{round(n / RATE):,}"
    assert all(rate_half[a] > rate_half[b] for a, b in zip(THRESHOLDS, THRESHOLDS[1:]))
    trial_ratio = round(50 / RATE) / round(10 / RATE)
    V["trial_ratio"] = f"{trial_ratio:.0f}"
    V["sent_rate"] = (f"The Wilson half-width falls from {pct(rate_half[10], 0)} of the estimate at {THRESHOLDS[0]} results to "
                      f"{pct(rate_half[50], 0)} at {THRESHOLDS[-1]}, while the trials needed rise {trial_ratio:.0f} times "
                      f"({V['t10']} to {V['t50']}). The trials are the price; the results buy the precision.")
    wl10 = wald(10, round(10 / RATE))[0]
    assert wl10 > 0  # Wald stays positive at 10 results with this rate
    wl1, _ = wald(1, round(1 / RATE))
    V["wald1lo"] = pct(wl1, 2).replace("-", "−")
    assert wl1 < 0
    V["one"], V["t_one"] = "1", f"{round(1 / RATE):,}"

    # ---- Example 3: cost per result for a fixed spend ----
    rows, cv, bias = [], {}, {}
    for lam in THRESHOLDS:
        mean, sd = cpr_moments(SPEND, lam)
        true = SPEND / lam
        lo_n, hi_n = poisson_quantile(0.025, lam), poisson_quantile(0.975, lam)
        lo_c, hi_c = SPEND / hi_n, SPEND / max(lo_n, 1)
        cv[lam], bias[lam] = sd / true, mean / true - 1
        rows.append([lam, f"{true:.2f}", f"{lo_n} to {hi_n}", f"{lo_c:.2f} to {hi_c:.2f}",
                     f"{spct(lo_c / true - 1, 0)} to {spct(hi_c / true - 1, 0)}", pct(cv[lam]), pct(1 / math.sqrt(lam)),
                     spct(bias[lam])])
    T["cpr"] = table(["Expected results λ", "True cost per result", "Middle 95% of results seen",
                      "Middle 95% of cost per result seen", "Same range relative to the true cost",
                      "Exact spread (SD ÷ true cost)", "1/√λ", "Average of cost per result seen vs true"], rows)
    V["spend"] = f"{SPEND:,.0f}"
    for lam in THRESHOLDS:
        V[f"cv{lam}"], V[f"bias{lam}"] = pct(cv[lam]), spct(bias[lam])
        V[f"true{lam}"] = f"{SPEND / lam:.2f}"
        V[f"cprlo{lam}"] = f"{SPEND / poisson_quantile(0.975, lam):.2f}"
        V[f"cprhi{lam}"] = f"{SPEND / max(poisson_quantile(0.025, lam), 1):.2f}"
    assert all(cv[a] > cv[b] for a, b in zip(THRESHOLDS, THRESHOLDS[1:]))
    assert all(bias[a] > bias[b] > 0 for a, b in zip(THRESHOLDS, THRESHOLDS[1:]))
    V["sent_cpr"] = (f"With {THRESHOLDS[1]} expected results a week the cost per result you read has an exact spread of "
                     f"{pct(cv[20])} of the true cost and reads {spct(bias[20])} high on average; with {THRESHOLDS[-1]} the "
                     f"figures are {pct(cv[50])} and {spct(bias[50])}.")

    # ---- Example 4: a budget turns into an expected count ----
    rows, pr = [], {}
    for m in BUDGET_MULTS:
        lam = m * DAYS
        pr[m] = {t: poisson_sf_ge(t, lam) for t in (20, 25, 40, 50)}
        rows.append([f"{m} × CPA", lam] + [pct_tail(pr[m][t]) for t in (20, 25, 40, 50)])
    T["reach"] = table(["Daily budget", "Expected results in 7 days"] + [f"Chance of at least {t}" for t in (20, 25, 40, 50)], rows)
    for t in (20, 25, 40, 50):
        assert all(pr[a][t] <= pr[b][t] for a, b in zip(BUDGET_MULTS, BUDGET_MULTS[1:]))
    mult_exact = {t: t / DAYS for t in (20, 25, 40, 50)}
    for t in (20, 25, 40, 50):
        V[f"mult{t}"] = f"{mult_exact[t]:.2f}"
    rows2, need = [], {}
    for t in (20, 25, 40, 50):
        r = [t, f"{mult_exact[t]:.2f} × CPA"]
        for q in CHANCES:
            lam = lam_for_chance(t, q)
            need[(t, q)] = lam / DAYS
            r.append(f"{lam:.1f} ({lam / DAYS:.2f} × CPA)")
        rows2.append(r)
    T["reach2"] = table(["Threshold", "Daily budget if the expected count equals it"] +
                        [f"Expected count for a {pct(q, 0)} chance of reaching it" for q in CHANCES], rows2)
    V["m80_50"], V["m95_50"] = f"{need[(50, 0.8)]:.1f}", f"{need[(50, 0.95)]:.1f}"
    V["p50_at50"] = pct(poisson_sf_ge(50, 50), 0)
    V["pm7_50"] = pct(pr[7][50], 0)
    V["pm10_50"] = pct_tail(pr[10][50])
    V["pm4_25"] = pct_tail(pr[4][25])
    V["pm4_20"] = pct_tail(pr[4][20])
    V["pm1_20"] = pct_tail(pr[1][20])
    assert pr[7][50] < 0.5 < pr[8][50], "the 50% crossing of the 50 threshold must lie between 7x and 8x"
    V["sent_reach"] = (f"With a daily budget of {BUDGET_MULTS[6]} × CPA the expected week holds {BUDGET_MULTS[6] * DAYS} results, one short of "
                       f"{THRESHOLDS[-1]}, and reaching {THRESHOLDS[-1]} is {band(pr[7][50])} ({pct(pr[7][50], 0)}); at "
                       f"{BUDGET_MULTS[8]} × CPA ({BUDGET_MULTS[8] * DAYS} expected) it is {band(pr[10][50])} ({pct_tail(pr[10][50])}).")
    assert BUDGET_MULTS[6] * DAYS < 50 < BUDGET_MULTS[8] * DAYS
    V["sent_low"] = (f"A daily budget of {BUDGET_MULTS[0]} × CPA expects {BUDGET_MULTS[0] * DAYS} results in {DAYS} days, so reaching "
                     f"even {THRESHOLDS[1]} is {band(pr[1][20])} ({pct_tail(pr[1][20])}).")
    assert pr[1][20] < 0.05

    # TikTok's own multiples read as expected counts
    rows3 = []
    mult_rows = [
        ("Max Results daily budget, 10 × average daily CPA of the last 7 days (the bidding-and-budget page also gives 10 × target CPA as the budget to reach 50)", MAXRES_DAILY_X * DAYS, "daily, so over 7 days"),
        ("LIVE shopping: whole campaign budget 40 × historical average CPA", LIVE_BUDGET_X, "whole campaign budget"),
        ("Deep conversion minimum budget, 10 × CPA", DEEP_MIN_X, "total"),
        ("Install minimum budget, 20 × CPA", INSTALL_MIN_X, "total"),
        ("Shallow conversion minimum budget, 50 × CPA", SHALLOW_MIN_X, "total"),
    ]
    for label, lam, kind in mult_rows:
        rows3.append([label, kind, lam] + [pct_tail(poisson_sf_ge(t, lam)) for t in (20, 25, 40, 50)])
    T["tiktokx"] = table(["TikTok's multiple", "Read as", "Expected results"] + [f"Chance of at least {t}" for t in (20, 25, 40, 50)], rows3)
    live_p = poisson_sf_ge(LIVE_BUDGET_X, LIVE_BUDGET_X)
    V["live_p"] = pct(live_p, 0)
    V["sent_live"] = (f"Read at face value, the LIVE shopping budget of {LIVE_BUDGET_X} × CPA expects exactly {LIVE_BUDGET_X} results, "
                      f"and reaching {LIVE_BUDGET_X} is {band(live_p)} ({pct(live_p, 0)}).")
    maxres_p = poisson_sf_ge(50, MAXRES_DAILY_X * DAYS)
    V["maxres_exp"] = str(MAXRES_DAILY_X * DAYS)
    V["maxres_p"] = pct_tail(maxres_p)
    assert maxres_p > 0.95
    V["sent_maxres"] = (f"The Max Results rule, a daily budget of {MAXRES_DAILY_X} × CPA, expects {MAXRES_DAILY_X * DAYS} results in {DAYS} days, "
                        f"and reaching {THRESHOLDS[-1]} is {band(maxres_p)} ({pct_tail(maxres_p)}).")
    inst_total, inst_daily = INSTALL_MIN_X, INSTALL_MIN_X * DAYS
    assert inst_total < CBO_WAIT[0] < inst_daily
    V["inst_total"], V["inst_daily"] = str(inst_total), str(inst_daily)
    V["sent_install"] = (f"The install minimum of {INSTALL_MIN_X} × CPA expects {inst_total} results if it is a total and {inst_daily} if it is a daily "
                         f"budget over {DAYS} days; the first is below the {CBO_WAIT[0]} the CBO page gives for installs and the second is above it. "
                         f"The page does not say which reading is meant.")
    deep_total = DEEP_MIN_X
    assert deep_total == THRESHOLDS[0]
    V["sent_deep"] = (f"The deep-conversion minimum of {DEEP_MIN_X} × CPA, read as a total, expects {deep_total} results, "
                      f"the same count as the {THRESHOLDS[0]} conversions one page names for passing learning.")
    assert SHALLOW_MIN_X == THRESHOLDS[-1]
    V["sent_shallow"] = (f"The shallow-conversion minimum of {SHALLOW_MIN_X} × CPA, read as a total, expects {SHALLOW_MIN_X} results, "
                         f"the {THRESHOLDS[-1]} of the general rule, and reaching it is {band(poisson_sf_ge(50, 50))} "
                         f"({pct(poisson_sf_ge(50, 50), 0)}).")

    # ---- Example 5: waiting for another N results after an edit (CBO) ----
    rows = []
    for r in WAIT_RATES:
        rows.append([r] + [f"{n / r:.1f} days (SD {math.sqrt(n) / r:.1f})" for n in CBO_WAIT[::-1]] + [r * CBO_DAYS])
    T["wait"] = table(["Results per day", "Wait for another 20 (mean, SD)", "Wait for another 50 (mean, SD)",
                       "Results in the three days the CBO page allows"], rows)
    V["wait5_50"] = f"{CBO_WAIT[0] / WAIT_RATES[1]:.0f}"
    V["wait5_20"] = f"{CBO_WAIT[1] / WAIT_RATES[1]:.0f}"
    V["rate5"] = str(WAIT_RATES[1])
    assert CBO_WAIT[0] / WAIT_RATES[1] > DAYS > CBO_WAIT[1] / WAIT_RATES[1]
    V["sent_wait"] = (f"At {WAIT_RATES[1]} results a day, waiting for another {CBO_WAIT[0]} takes {CBO_WAIT[0] / WAIT_RATES[1]:.0f} days on average, "
                      f"longer than the {DAYS}-day window, and waiting for another {CBO_WAIT[1]} takes {CBO_WAIT[1] / WAIT_RATES[1]:.0f}, shorter than it.")
    r5 = WAIT_RATES[1]
    assert r5 * CBO_DAYS < CBO_WAIT[1] < CBO_WAIT[0]
    V["sent_gap"] = (f"The CBO page's alternative of at least {CBO_DAYS} days holds {r5 * CBO_DAYS} results at {r5} a day, fewer than "
                     f"{CBO_WAIT[1]} and fewer than {CBO_WAIT[0]}; it holds {CBO_WAIT[1]} only from {CBO_WAIT[1] / CBO_DAYS:.1f} a day "
                     f"and {CBO_WAIT[0]} only from {CBO_WAIT[0] / CBO_DAYS:.1f} a day.")

    # ---- Example 6: restart or pool ----
    rows, tot = [], {}
    for ch in EDIT_CHANGES:
        p2 = RATE * (1 + ch)
        sd_a, sd_b, bias_b, rm_b = rmse_pool(EDIT_N1, RATE, EDIT_M, p2)
        tot[ch] = (sd_a, rm_b)
        rows.append([spct(ch, 0), pct(p2, 2), pct(sd_a, 2), spct(bias_b, 2).replace("%", "%"), pct(sd_b, 2), pct(rm_b, 2),
                     "pooled" if rm_b < sd_a else "new data only"])
    T["pool"] = table(["Edit changes the true rate by", "New true rate", "A: new data only, error (no bias)", "B: pooled, bias",
                       "B: pooled, spread", "B: pooled, total error", "Smaller total error"], rows)
    small, large = EDIT_CHANGES
    assert tot[small][1] < tot[small][0] and tot[large][1] > tot[large][0]
    V["sent_pool"] = (f"For an edit that changes the true rate by {spct(small, 0)}, pooling the old results gives the smaller total error "
                      f"({pct(tot[small][1], 2)} against {pct(tot[small][0], 2)}); for {spct(large, 0)}, the new data alone win "
                      f"({pct(tot[large][0], 2)} against {pct(tot[large][1], 2)}).")
    rise, fall = pool_breakeven(EDIT_M, True), pool_breakeven(EDIT_M, False)
    V["be_rise"], V["be_fall"] = spct(rise, 0), spct(fall, 0)
    rows = []
    prev = None
    for m in EDIT_M_ROWS:
        r_, f_ = pool_breakeven(m, True), pool_breakeven(m, False)
        if prev:
            assert r_ < prev[0] and abs(f_) < abs(prev[1])
        prev = (r_, f_)
        rows.append([m, spct(r_, 0), spct(f_, 0)])
    T["pool2"] = table(["Trials after the edit", "Break-even: the rate rises by", "Break-even: the rate falls by"], rows)
    V["pool_n1"], V["pool_k1"], V["pool_m"] = f"{EDIT_N1:,}", str(round(EDIT_N1 * RATE)), str(EDIT_M)
    V["sent_be"] = (f"The break-even rises with less data and falls closer to zero with more: with {EDIT_M_ROWS[0]} trials after the edit it is "
                    f"{spct(pool_breakeven(EDIT_M_ROWS[0], True), 0)} for a rise, with {EDIT_M_ROWS[-1]} trials it is "
                    f"{spct(pool_breakeven(EDIT_M_ROWS[-1], True), 0)}.")
    V["word_small"], V["word_large"] = spct(small, 0), spct(large, 0)
    return V, T


# ---- page filling and checking -----------------------------------------------------------------------------------
INLINE = re.compile(r"<!--c:([a-z0-9_]+)-->(.*?)<!--/c-->", re.S)
BLOCK = re.compile(r"(<!--table:([a-z0-9_]+)-->\n)((?:(?!<!--/?table).)*?)(\n<!--/table-->)", re.S)
# TikTok's own constants and conventions may stand in the examples section without a marker
ALLOWED = {"50", "40", "25", "20", "10", "7", "95%", "80%", "2"}
NUMBER = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?%?")


def fill(text, V, T):
    text = INLINE.sub(lambda m: f"<!--c:{m.group(1)}-->{V[m.group(1)]}<!--/c-->", text)
    return BLOCK.sub(lambda m: m.group(1) + T[m.group(2)] + m.group(4), text)


def section5(text):
    m = re.search(r"^## 5\..*?$(.*?)(?=^## 6\.)", text, re.S | re.M)
    return m.group(1) if m else ""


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
    bad = []
    for line in s.splitlines():
        for tok in NUMBER.findall(line):
            if tok not in ALLOWED:
                bad.append((tok, line.strip()[:100]))
    return bad


def selftest():
    ok = True

    def eq(name, got, want, tol):
        nonlocal ok
        good = abs(got - want) <= tol
        ok &= good
        print(f"{'ok  ' if good else 'FAIL'} {name}: got {got:.6f}, want {want:.6f}")
    eq("normal 97.5% quantile", zq(), 1.959964, 1e-6)
    lo, hi = garwood(10)   # chi-square form: chi2(0.025; 20)/2 and chi2(0.975; 22)/2
    eq("Garwood lower, n=10", lo, 4.795, 5e-4)
    eq("Garwood upper, n=10", hi, 18.390, 5e-4)
    # NIST/SEMATECH e-Handbook 7.2.4.1: 4 defective in 20, 90% exact interval 0.071354 to 0.401029
    cl, ch = clopper_pearson(4, 20, 0.90)
    eq("NIST exact lower, 4 of 20 at 90%", cl, 0.071354, 2e-6)
    eq("NIST exact upper, 4 of 20 at 90%", ch, 0.401029, 2e-6)
    # NCHS Series 2 No. 198: RSE 31.6% and 22.4% at 10 and 20 events; gamma interval widths 135.9% and 93.4% of the count
    for n_ev, rse_pub, width_pub in ((10, 31.6, 135.9), (20, 22.4, 93.4)):
        lo_g, hi_g = garwood(n_ev)
        eq(f"NCHS RSE at {n_ev} events (%)", 100 / math.sqrt(n_ev), rse_pub, 0.05)
        eq(f"NCHS gamma interval width at {n_ev} events (%)", 100 * (hi_g - lo_g) / n_ev, width_pub, 0.06)
    lam, kk = 7.5, 12
    eq("Poisson cdf vs direct sum", poisson_cdf(kk, lam), sum(math.exp(-lam) * lam ** i / math.factorial(i) for i in range(kk + 1)), 1e-12)
    eq("Binomial cdf vs direct sum", binom_cdf(8, 30, 0.2), sum(math.comb(30, i) * 0.2 ** i * 0.8 ** (30 - i) for i in range(9)), 1e-12)
    mean, sd = cpr_moments(1000.0, 400)
    eq("delta method at lambda=400", sd / (1000.0 / 400), 1 / math.sqrt(400), 2e-3)
    for rise_ in (True, False):
        ch_ = pool_breakeven(EDIT_M, rise_)
        sd_a_, _, _, rm_b_ = rmse_pool(EDIT_N1, RATE, EDIT_M, RATE * (1 + ch_))
        eq(f"break-even ({'rise' if rise_ else 'fall'}): pooled minus new-data error", rm_b_ - sd_a_, 0.0, 1e-9)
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
        used = set(m.group(1) for m in INLINE.finditer(text)) | set(m.group(2) for m in BLOCK.finditer(text))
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
            print(f"check passed: {len(set(m.group(1) for m in INLINE.finditer(text)))} computed values and "
                  f"{len(set(m.group(2) for m in BLOCK.finditer(text)))} tables match the script; no hand-typed numbers in section 5")
    return rc


if __name__ == "__main__":
    sys.exit(main())
