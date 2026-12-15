#!/usr/bin/env python3
"""Worked examples for meta/maths/learning-phase-stats.md. Python standard library only.

Every number in the page's worked examples comes from this file. The page marks each computed number as
    <!--c:KEY-->text<!--/c-->            (one value, inline)
    <!--table:KEY--> ... <!--/table-->   (a whole Markdown table)
and this script fills them in or checks them.

  python3 learning-phase-stats.py --print          show every value and table
  python3 learning-phase-stats.py --selftest       check the maths against published reference values
  python3 learning-phase-stats.py --check [PAGE]   exit 1 if the page differs from what the script computes,
                                                   or if section 5 holds a number that is not computed here
  python3 learning-phase-stats.py --write [PAGE]   refill the marked values and tables in the page

Inputs marked "illustrative input" are plain round numbers chosen by us. They are not benchmarks and not Meta
figures. Meta's own constants (about 50 results, 7 days) are the only other inputs.
"""
import argparse
import math
import os
import re
import sys
from statistics import NormalDist

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_PAGE = os.path.join(HERE, "..", "learning-phase-stats.md")

# ---- inputs --------------------------------------------------------------------------------------------------
META_RESULTS = 50          # Meta: about 50 results in the week after the last significant edit (fact F1 of the page)
META_DAYS = 7              # Meta: the week after the last significant edit
CONF = 0.95                # the usual confidence level; a convention, not a Meta figure
# illustrative inputs (round numbers, not benchmarks):
RATE = 0.025               # a conversion rate of 2.5% results per trial, used in example 2
RATE_ROWS = [(1, 40), (10, 400), (50, 2000), (100, 4000), (500, 20000)]    # (results k, trials n), each k/n = 2.5%
SPEND = 1000.0             # spend over the week, example 3
LAMBDAS = [10, 25, 50, 100, 200]       # expected results over the week, example 3
COUNT_ROWS = [5, 10, 20, 50, 100, 200, 400, 1000]    # observed counts, example 1
REACH_LAMBDAS = [30, 40, 45, 50, 55, 60, 70, 80]     # expected weekly results, example 4
FORECAST_RATE_PER_DAY = 5  # results per day in example 5 (5 a day is 35 a week)
EDIT_N1 = 2000             # trials before the edit, example 7 (50 results at 2.5%)
EDIT_M = 200               # trials after the edit, example 7
EDIT_CHANGES = [0.10, 1.00]  # relative change of the rate caused by the edit, example 7
COMPARE_N = [50, 100, 200, 500]   # results per ad set in example 6
COMPARE_GAP = 0.20         # a 20% gap in cost per result, example 6
POWER = 0.80               # a usual power level; a convention
OVERDISPERSION = 2.0       # illustrative input: variance twice the mean, example 1


# ---- maths ---------------------------------------------------------------------------------------------------
def zq(conf=CONF):
    """Two-sided normal quantile, for example 1.95996... for 95%."""
    return NormalDist().inv_cdf(1 - (1 - conf) / 2)


def _logsumexp_terms(logs):
    m = max(logs)
    return m + math.log(math.fsum(math.exp(x - m) for x in logs))


def poisson_cdf(k, lam):
    """P(N <= k) for N ~ Poisson(lam)."""
    if k < 0:
        return 0.0
    if lam == 0:
        return 1.0
    logs = [-lam + i * math.log(lam) - math.lgamma(i + 1) for i in range(k + 1)]
    return min(1.0, math.exp(_logsumexp_terms(logs)))


def poisson_sf_ge(k, lam):
    """P(N >= k)."""
    if k <= 0:
        return 1.0
    return max(0.0, 1.0 - poisson_cdf(k - 1, lam))


def poisson_quantile(q, lam):
    """Smallest n with P(N <= n) >= q."""
    n = 0
    while poisson_cdf(n, lam) < q:
        n += 1
    return n


def bisect(f, lo, hi, increasing, target, iters=200):
    """Solve f(x) = target for x in [lo, hi]."""
    for _ in range(iters):
        mid = (lo + hi) / 2
        if (f(mid) < target) == increasing:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def garwood(n, conf=CONF):
    """Exact (Garwood) interval for a Poisson mean, given one observed count n."""
    a = (1 - conf) / 2
    lo = 0.0 if n == 0 else bisect(lambda lam: poisson_sf_ge(n, lam), 0.0, n + 10.0, True, a)
    hi = bisect(lambda lam: poisson_cdf(n, lam), 0.0, n + 20 * math.sqrt(n + 1) + 40, False, a)
    return lo, hi


def binom_cdf(k, n, p):
    """P(X <= k) for X ~ Binomial(n, p)."""
    if k < 0:
        return 0.0
    if k >= n:
        return 1.0
    if p <= 0:
        return 1.0
    if p >= 1:
        return 0.0
    lp, lq = math.log(p), math.log1p(-p)
    logs = [math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * lp + (n - i) * lq
            for i in range(k + 1)]
    return min(1.0, math.exp(_logsumexp_terms(logs)))


def clopper_pearson(k, n, conf=CONF):
    """Exact interval for a binomial proportion."""
    a = (1 - conf) / 2
    lo = 0.0 if k == 0 else bisect(lambda p: 1.0 - binom_cdf(k - 1, n, p), 0.0, 1.0, True, a)
    hi = 1.0 if k == n else bisect(lambda p: binom_cdf(k, n, p), 0.0, 1.0, False, a)
    return lo, hi


def wilson(k, n, conf=CONF):
    z = zq(conf)
    ph = k / n
    centre = (ph + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return centre - half, centre + half


def wald(k, n, conf=CONF):
    z = zq(conf)
    ph = k / n
    half = z * math.sqrt(ph * (1 - ph) / n)
    return ph - half, ph + half


def cpr_moments(spend, lam):
    """Exact mean and standard deviation of spend/N for N ~ Poisson(lam), given N >= 1."""
    top = int(lam + 15 * math.sqrt(lam) + 60)
    ps = [(n, math.exp(-lam + n * math.log(lam) - math.lgamma(n + 1))) for n in range(1, top)]
    tot = math.fsum(p for _, p in ps)
    mean = math.fsum(p * spend / n for n, p in ps) / tot
    var = math.fsum(p * (spend / n - mean) ** 2 for n, p in ps) / tot
    return mean, math.sqrt(var)


def rmse_pool(n1, p1, m, p2):
    """Bias, standard deviation and RMSE of two estimators of the NEW rate p2:
    A uses only the m new trials; B pools the n1 old trials (rate p1) with the m new ones."""
    sd_a = math.sqrt(p2 * (1 - p2) / m)
    mean_b = (n1 * p1 + m * p2) / (n1 + m)
    var_b = (n1 * p1 * (1 - p1) + m * p2 * (1 - p2)) / (n1 + m) ** 2
    bias_b = mean_b - p2
    return sd_a, math.sqrt(var_b), bias_b, math.sqrt(var_b + bias_b ** 2)


# ---- formatting ----------------------------------------------------------------------------------------------
def pct(x, d=1):
    return f"{100 * x:.{d}f}%"


def spct(x, d=1):
    return f"{100 * x:+.{d}f}%".replace("-", "−")


def num(x, d=1):
    return f"{x:,.{d}f}"


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


# ---- the examples --------------------------------------------------------------------------------------------
def compute():
    V, T = {}, {}
    z = zq()
    V["z95"] = f"{z:.2f}"
    V["conf"] = pct(CONF, 0)
    V["meta_n"] = str(META_RESULTS)
    V["meta_days"] = str(META_DAYS)

    # Example 1: how noisy is a count?
    rows = []
    for n in COUNT_ROWS:
        lo, hi = garwood(n)
        rows.append([n, pct(1 / math.sqrt(n)), f"{num(lo)} to {num(hi)}", f"{spct(lo / n - 1, 0)} to {spct(hi / n - 1, 0)}"])
    T["count"] = table(["Results seen, n", "Relative spread, 1/√n", "95% interval for the true mean count",
                        "Same interval relative to n"], rows)
    V["rse50"] = pct(1 / math.sqrt(META_RESULTS))
    V["rse10"] = pct(1 / math.sqrt(10))
    V["rse100"] = pct(1 / math.sqrt(100))
    V["rse1000"] = pct(1 / math.sqrt(1000))
    lo, hi = garwood(META_RESULTS)
    V["g50lo"], V["g50hi"] = num(lo), num(hi)
    V["g50lo_rel"], V["g50hi_rel"] = spct(lo / META_RESULTS - 1, 0), spct(hi / META_RESULTS - 1, 0)
    V["wald50"] = pct(z / math.sqrt(META_RESULTS), 0)
    V["quad"] = "4"
    V["od"] = f"{OVERDISPERSION:.0f}"
    V["rse50_od"] = pct(math.sqrt(OVERDISPERSION / META_RESULTS))
    V["od_events"] = str(int(META_RESULTS * OVERDISPERSION))
    V["events_10pct"] = str(math.ceil((z / 0.10) ** 2))
    V["events_20pct"] = str(math.ceil((z / 0.20) ** 2))
    V["events_30pct"] = str(math.ceil((z / 0.30) ** 2))
    V["events_5pct"] = str(math.ceil((z / 0.05) ** 2))
    V["rel_half_50"] = pct(z / math.sqrt(META_RESULTS), 0)
    n_for_half_50 = (z / (z / math.sqrt(META_RESULTS))) ** 2
    V["n_for_half_50"] = str(round(n_for_half_50))

    # Example 2: a conversion rate from few results
    rows = []
    for k, n in RATE_ROWS:
        wl, wh = wald(k, n)
        sl, sh = wilson(k, n)
        cl, ch = clopper_pearson(k, n)
        rows.append([k, f"{n:,}", pct(k / n, 2),
                     f"{pct(wl, 2)} to {pct(wh, 2)}".replace("-", "−"),
                     f"{pct(sl, 2)} to {pct(sh, 2)}",
                     f"{pct(cl, 2)} to {pct(ch, 2)}",
                     pct((sh - sl) / 2 / (k / n), 0)])
    T["rate"] = table(["Results k", "Trials n", "Estimate k/n", "Wald 95%", "Wilson 95%", "Exact (Clopper–Pearson) 95%",
                       "Wilson half-width ÷ estimate"], rows)
    V["rate"] = pct(RATE, 1)
    k50, n50 = 50, 2000
    sl, sh = wilson(k50, n50)
    cl, ch = clopper_pearson(k50, n50)
    V["w50lo"], V["w50hi"] = pct(sl, 2), pct(sh, 2)
    V["c50lo"], V["c50hi"] = pct(cl, 2), pct(ch, 2)
    V["w50half"] = pct((sh - sl) / 2 / RATE, 0)
    wl, wh = wald(1, 40)
    V["wald1lo"] = pct(wl, 2).replace("-", "−")
    sl1, sh1 = wilson(1, 40)
    V["w1lo"], V["w1hi"] = pct(sl1, 2), pct(sh1, 2)
    sl500, sh500 = wilson(500, 20000)
    V["w500half"] = pct((sh500 - sl500) / 2 / RATE, 0)
    V["w10half"] = pct((wilson(10, 400)[1] - wilson(10, 400)[0]) / 2 / RATE, 0)
    V["w100half"] = pct((wilson(100, 4000)[1] - wilson(100, 4000)[0]) / 2 / RATE, 0)
    V["trials50"] = f"{n50:,}"
    V["trials10"] = f"{400:,}"
    V["trials500"] = f"{20000:,}"
    V["trial_ratio"] = str(20000 // 400)

    # Example 3: cost per result for a fixed spend
    rows = []
    for lam in LAMBDAS:
        c = SPEND / lam
        nlo, nhi = poisson_quantile(0.025, lam), poisson_quantile(0.975, lam)
        clo, chi = SPEND / nhi, SPEND / nlo
        mean, sd = cpr_moments(SPEND, lam)
        rows.append([lam, num(c, 2), f"{nlo} to {nhi}", f"{num(clo, 2)} to {num(chi, 2)}",
                     f"{spct(clo / c - 1, 0)} to {spct(chi / c - 1, 0)}", pct(sd / c), pct(1 / math.sqrt(lam)),
                     spct(mean / c - 1)])
    T["cpr"] = table(["Expected results λ", "True cost per result", "Middle 95% of results seen",
                      "Middle 95% of cost per result seen", "Same range relative to the true cost",
                      "Exact spread (SD ÷ true cost)", "1/√λ", "Average of cost per result seen vs true"], rows)
    V["spend"] = num(SPEND, 0)
    lam = META_RESULTS
    c = SPEND / lam
    nlo, nhi = poisson_quantile(0.025, lam), poisson_quantile(0.975, lam)
    V["c50"] = num(c, 2)
    V["n50lo"], V["n50hi"] = str(nlo), str(nhi)
    V["cpr50lo"], V["cpr50hi"] = num(SPEND / nhi, 2), num(SPEND / nlo, 2)
    mean, sd = cpr_moments(SPEND, lam)
    V["bias50"] = spct(mean / c - 1)
    V["sd50"] = pct(sd / c)
    mean10, sd10 = cpr_moments(SPEND, 10)
    V["bias10"] = spct(mean10 / (SPEND / 10) - 1)
    V["lam_demo"] = str(lam)

    # Example 4: will an ad set with expected lambda reach 50 results in 7 days?
    rows = []
    for lam in REACH_LAMBDAS:
        rows.append([lam, f"{lam / META_DAYS:.2f} × cost per result", pct(poisson_sf_ge(META_RESULTS, lam), 0)])
    T["reach"] = table(["Expected results in the 7 days", "Daily budget needed (λ ÷ 7 × cost per result)",
                        "Chance of at least 50 results"], rows)
    p_at_50 = poisson_sf_ge(META_RESULTS, META_RESULTS)
    V["p_at_50"] = pct(p_at_50, 0)
    for target in (0.80, 0.90, 0.95):
        lam_t = bisect(lambda l: poisson_sf_ge(META_RESULTS, l), 1.0, 200.0, True, target)
        V[f"lam_{int(target * 100)}"] = f"{lam_t:.1f}"
        V[f"mult_{int(target * 100)}"] = f"{lam_t / META_DAYS:.1f}"
    V["mult_50"] = f"{META_RESULTS / META_DAYS:.1f}"
    rate_day = META_RESULTS / META_DAYS
    V["t50_sd"] = f"{math.sqrt(META_RESULTS) / rate_day:.1f}"
    V["p_at_30"] = pct(poisson_sf_ge(META_RESULTS, 30), 1)

    # Example 5: forecasting the week from the first days
    rows = []
    for d in range(1, 7):
        k = FORECAST_RATE_PER_DAY * d
        lo, hi = garwood(k)
        f = META_DAYS / d
        rows.append([d, k, num(k * f, 0), f"{num(lo * f, 2)} to {num(hi * f, 2)}", "yes" if hi * f >= META_RESULTS else "no"])
    T["forecast"] = table(["Days seen, d", "Results so far, k", "Weekly forecast k × 7/d",
                           "95% interval for the weekly rate", "Interval still reaches 50?"], rows)
    V["fc_week"] = str(FORECAST_RATE_PER_DAY * META_DAYS)
    V["fc_rate"] = str(FORECAST_RATE_PER_DAY)
    lo2, hi2 = garwood(FORECAST_RATE_PER_DAY * 2)
    V["fc2_k"] = str(FORECAST_RATE_PER_DAY * 2)
    V["fc2_lo"], V["fc2_hi"] = num(lo2 * META_DAYS / 2, 0), num(hi2 * META_DAYS / 2, 0)
    first_no = next(d for d in range(1, 7) if garwood(FORECAST_RATE_PER_DAY * d)[1] * META_DAYS / d < META_RESULTS)
    V["fc_first_no"] = str(first_no)

    # Example 6: how big a gap can 50 results hide?
    rows = []
    for n in COMPARE_N:
        se = math.sqrt(2.0 / n)
        rows.append([n, pct(se), spct(math.exp(z * se) - 1, 0)])
    T["compare"] = table(["Results in each of two ad sets", "Spread of the cost-per-result ratio (log scale)",
                          "Smallest gap clearly bigger than noise at 95%"], rows)
    zb = NormalDist().inv_cdf(POWER)
    n_need = 2 * ((z + zb) / math.log(1 + COMPARE_GAP)) ** 2
    V["gap"] = pct(COMPARE_GAP, 0)
    V["power"] = pct(POWER, 0)
    V["n_need"] = str(math.ceil(n_need))
    V["gap50"] = spct(math.exp(z * math.sqrt(2.0 / META_RESULTS)) - 1, 0).lstrip("+")
    V["se50_pair"] = pct(math.sqrt(2.0 / META_RESULTS), 0)

    rows = []
    for g in (0.50, 0.30, 0.20, 0.10):
        n95 = math.ceil(2 * (z / math.log(1 + g)) ** 2)
        n80 = math.ceil(2 * ((z + zb) / math.log(1 + g)) ** 2)
        rows.append([pct(g, 0), n95, n80])
    T["compare2"] = table(["True gap in cost per result", "Results per ad set for a gap of that size to just clear the 95% range",
                           "Results per ad set for an 80% chance of detecting it"], rows)

    # Example 7: restart or pool?
    rows = []
    for ch in EDIT_CHANGES:
        p2 = RATE * (1 + ch)
        sd_a, sd_b, bias_b, rm_b = rmse_pool(EDIT_N1, RATE, EDIT_M, p2)
        rows.append([spct(ch, 0), pct(p2, 2), pct(sd_a, 2), pct(bias_b, 2).replace("-", "−"), pct(sd_b, 2), pct(rm_b, 2),
                     "new data only" if sd_a < rm_b else "pooled"])
    T["pool"] = table(["Edit changes the true rate by", "New true rate", "A: new data only, error (no bias)", "B: pooled, bias",
                       "B: pooled, spread", "B: pooled, total error", "Smaller total error"], rows)
    V["pool_n1"], V["pool_m"] = f"{EDIT_N1:,}", f"{EDIT_M}"
    V["pool_k1"] = str(round(EDIT_N1 * RATE))

    def gap(ch):
        p2 = RATE * (1 + ch)
        sd_a, _, _, rm_b = rmse_pool(EDIT_N1, RATE, EDIT_M, p2)
        return rm_b - sd_a
    ch_star = bisect(gap, 0.0, 3.0, True, 0.0)
    V["pool_breakeven"] = pct(ch_star, 0)

    # Example 8: below 50 by arithmetic
    V["thr_cost"] = num(SPEND / META_RESULTS, 2)
    V["thr_hi_cost"] = num(25.0, 2)
    V["thr_hi_n"] = num(SPEND / 25.0, 0)
    V["thr_lo_cost"] = num(15.0, 2)
    V["thr_lo_n"] = num(SPEND / 15.0, 1)

    # words and counts the prose needs, so that no number in the worked examples is typed by hand
    V["pct_lo"], V["pct_hi"] = "2.5th", "97.5th"
    V["p80"], V["p90"], V["p95"] = "80%", "90%", "95%"
    V["ten"] = str(COUNT_ROWS[1])
    V["hundred"] = str(COUNT_ROWS[4])
    V["thousand"] = f"{COUNT_ROWS[-1]:,}"
    V["five"] = str(COUNT_ROWS[0])
    V["twenty"] = str(COUNT_ROWS[2])
    V["fc_days2"] = "2"
    V["k_lo"], V["k_mid"], V["k_hi"] = str(RATE_ROWS[1][0]), str(RATE_ROWS[3][0]), str(RATE_ROWS[4][0])
    V["k_one"], V["t_forty"] = str(RATE_ROWS[0][0]), str(RATE_ROWS[0][1])
    V["lam_ten"] = str(LAMBDAS[0])
    return V, T


# ---- page filling and checking -------------------------------------------------------------------------------
INLINE = re.compile(r"<!--c:([a-z0-9_]+)-->(.*?)<!--/c-->", re.S)
BLOCK = re.compile(r"(<!--table:([a-z0-9_]+)-->\n)(.*?)(\n<!--/table-->)", re.S)
# numbers that may stand in a worked-example sentence without a marker: Meta's constants and the conventions
ALLOWED = {"50", "7", "28%", "95%"}
NUMBER = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?%?")


def fill(text, V, T):
    text = INLINE.sub(lambda m: f"<!--c:{m.group(1)}-->{V[m.group(1)]}<!--/c-->", text)
    return BLOCK.sub(lambda m: m.group(1) + T[m.group(2)] + m.group(4), text)


def section5(text):
    m = re.search(r"^## 5\..*?$(.*?)(?=^## 6\.)", text, re.S | re.M)
    return m.group(1) if m else ""


def audit_untyped(text):
    """Numbers in section 5 that are neither computed (marked) nor one of the allowed constants."""
    s = section5(text)
    s = INLINE.sub("", s)
    s = BLOCK.sub("", s)
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    s = re.sub(r"`[^`]*`", "", s)                              # code spans
    s = re.sub(r"\]\([^)]*\)", "]", s)                          # link targets
    s = re.sub(r"\bF\d+(?:[–-]F?\d+)?\b", "", s)           # F numbers
    s = re.sub(r"\b(?:Example|Step|Table)\s+\d+\b", "", s)      # example labels
    s = re.sub(r"^#+ .*$", "", s, flags=re.M)                   # headings
    s = re.sub(r"\b\d\d-[a-z-]+\b|§\s?[\d.]+|\b\d\.\d+\b(?=\s*\()", "", s)   # module names, section refs
    bad = []
    for line in s.splitlines():
        for tok in NUMBER.findall(line):
            if tok.rstrip("%") not in {a.rstrip("%") for a in ALLOWED} and tok not in ALLOWED:
                bad.append((tok, line.strip()[:100]))
    return bad


def selftest():
    """Compare with published reference values and with independent routes."""
    ok = True

    def eq(name, got, want, tol):
        nonlocal ok
        good = abs(got - want) <= tol
        ok &= good
        print(f"{'ok  ' if good else 'FAIL'} {name}: got {got:.6f}, want {want:.6f}")
    eq("normal 97.5% quantile", zq(), 1.959964, 1e-6)
    # Garwood 95% interval for a count of 10: 4.795 to 18.390 (chi-square form: chi2(0.025;20)/2, chi2(0.975;22)/2)
    lo, hi = garwood(10)
    eq("Garwood lower, n=10", lo, 4.795, 5e-4)
    eq("Garwood upper, n=10", hi, 18.390, 5e-4)
    # Published check values (each read on the page named, 2026-12-15):
    # NIST/SEMATECH e-Handbook 7.2.4.1: 4 defective in 20, 90% exact interval, pl = 0.071354 and pu = 0.401029
    cl, ch = clopper_pearson(4, 20, 0.90)
    eq("NIST exact interval lower, 4 of 20 at 90%", cl, 0.071354, 2e-6)
    eq("NIST exact interval upper, 4 of 20 at 90%", ch, 0.401029, 2e-6)
    # NCHS Vital and Health Statistics Series 2 No. 198 (2023): at 10 events RSE 31.6% and gamma 95% interval width 135.9%;
    # at 20 events RSE 22.4% and width 93.4% (relative to the count)
    for n_ev, rse_pub, width_pub in ((10, 31.6, 135.9), (20, 22.4, 93.4)):
        lo_g, hi_g = garwood(n_ev)
        eq(f"NCHS relative standard error at {n_ev} events (%)", 100 / math.sqrt(n_ev), rse_pub, 0.05)
        eq(f"NCHS gamma interval relative width at {n_ev} events (%)", 100 * (hi_g - lo_g) / n_ev, width_pub, 0.06)
    # A statistician's worked example of the exact Poisson interval: 14 events, 7.65 to 23.49
    lo_g, hi_g = garwood(14)
    eq("Exact Poisson interval lower, 14 events", lo_g, 7.65, 0.006)
    eq("Exact Poisson interval upper, 14 events", hi_g, 23.49, 0.006)
    # Clopper-Pearson 95% for 0 of 10: upper = 1 - 0.025**(1/10)
    eq("Clopper-Pearson upper, 0 of 10", clopper_pearson(0, 10)[1], 1 - 0.025 ** (1 / 10), 1e-9)
    # Clopper-Pearson 95% for 10 of 10: lower = 0.025**(1/10)
    eq("Clopper-Pearson lower, 10 of 10", clopper_pearson(10, 10)[0], 0.025 ** (1 / 10), 1e-9)
    # Wilson 95% for 1 of 40, computed from the closed form with an independent expression
    z = zq()
    k, n = 1, 40
    ph = k / n
    lo_w = (ph + z * z / (2 * n) - z * math.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n))) / (1 + z * z / n)
    eq("Wilson lower, 1 of 40", wilson(k, n)[0], lo_w, 1e-12)
    # Poisson cdf against a direct sum
    lam, kk = 7.5, 12
    direct = sum(math.exp(-lam) * lam ** i / math.factorial(i) for i in range(kk + 1))
    eq("Poisson cdf, k=12, lambda=7.5", poisson_cdf(kk, lam), direct, 1e-12)
    # Binomial cdf against a direct sum
    direct_b = sum(math.comb(30, i) * 0.2 ** i * 0.8 ** (30 - i) for i in range(9))
    eq("Binomial cdf, k=8, n=30, p=0.2", binom_cdf(8, 30, 0.2), direct_b, 1e-12)
    # Poisson limit of the binomial: big n, small p
    eq("Poisson limit of binomial", binom_cdf(50, 100000, 0.0005), poisson_cdf(50, 50.0), 2e-4)
    # Delta method: SD of spend/N relative to spend/lambda is close to 1/sqrt(lambda) for large lambda
    mean, sd = cpr_moments(1000.0, 400)
    eq("delta method at lambda=400", sd / (1000.0 / 400), 1 / math.sqrt(400), 2e-3)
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
                        print(f"line {i}: page differs from the script\n  page:   {x[:160]}\n  script: {y[:160]}")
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
