#!/usr/bin/env python3
"""Worked examples for google/maths/lift-tests.md (roadmap card G-09). Python 3.9+, standard library only.

  python3 -I google/maths/examples/lift-tests.py                  print every example block (what the page must contain)
  python3 -I google/maths/examples/lift-tests.py --check [page]   exit 1 if a block in the page differs from the script
  python3 -I google/maths/examples/lift-tests.py --write [page]   rewrite the blocks in the page from the script

[page] is the path of a copy of the page to read (the mutation test passes a doctored copy); it defaults to the real page.

The page holds one block per example, between "<!-- example:ID -->" and "<!-- /example:ID -->", and the block is exactly
what this script prints for ID, so no number in a worked example is typed by hand. Inputs are either quoted from a
Google page or paper (the comment above each input names it) or marked "illustrative input, not a benchmark".
Google publishes no formula for its lift power, its certainty of lift or its experiment statistics beyond what the page
quotes. The sample-size formulas, the readings of "certainty" and "study power", the time-based regression and the
Trimmed Match example are standard theory or our own arithmetic, laid beside Google's statements, never Google's calculation.
"""
import itertools
import math
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
from statistics import NormalDist

PAGE = Path(__file__).resolve().parent.parent / "lift-tests.md"
N01 = NormalDist()


# ---------------------------------------------------------------- formatting
def rnd(x, nd):
    return Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_UP)


def f(x, nd=2):
    return f"{rnd(x, nd):,.{nd}f}".replace("-", "−")


def pct(x, nd=1):
    return f"{f(100 * x, nd)}%"


def n0(x):
    return f(x, 0)


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    out += ["| " + " | ".join(str(c) for c in row) + " |" for row in rows]
    return "\n".join(out)


# ---------------------------------------------------------------- statistics (standard library only)
def z(p):
    return N01.inv_cdf(p)


def _betacf(a, b, x):
    tiny, qab, qap, qam = 1e-300, a + b, a + 1, a - 1
    c, d = 1.0, 1.0 - qab * x / qap
    d = 1.0 / (d if abs(d) > tiny else tiny)
    h = d
    for m in range(1, 400):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        d = 1.0 / (d if abs(d) > tiny else tiny)
        c = 1.0 + aa / c
        c = c if abs(c) > tiny else tiny
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        d = 1.0 / (d if abs(d) > tiny else tiny)
        c = 1.0 + aa / c
        c = c if abs(c) > tiny else tiny
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 1e-15:
            break
    return h


def _betai(a, b, x):
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    ln_bt = math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1 - x)
    bt = math.exp(ln_bt)
    if x < (a + 1) / (a + b + 2):
        return bt * _betacf(a, b, x) / a
    return 1.0 - bt * _betacf(b, a, 1 - x) / b


def t_cdf(t, df):
    p_tail = 0.5 * _betai(df / 2, 0.5, df / (df + t * t))
    return 1.0 - p_tail if t > 0 else p_tail


def t_ppf(p, df):
    """Quantile of Student's t with df degrees of freedom, for 0.5 < p < 1, by bisection."""
    lo, hi = 0.0, 1e4
    for _ in range(200):
        mid = (lo + hi) / 2
        if t_cdf(mid, df) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def mean(xs):
    return sum(xs) / len(xs)


# ---------------------------------------------------------------- shared levels
# Our stand-in for a lift test: Google's certainty of lift is 1 - p-value and its lower bound is the 10% point of an
# 80% two-sided interval, so we read "90% certainty" as a one-sided p-value of 0.10. Power 80% is our choice
# (Google's lift pages name no power level). Both are labelled as ours wherever they are used.
ALPHA_ONE_SIDED = 0.10
POWER = 0.80
Z_CERT = z(1 - ALPHA_ONE_SIDED)
Z_SUM = Z_CERT + z(POWER)
RATE = 0.01          # illustrative input, not a benchmark: conversion rate of the control group (matters little)


def rel_mde(conversions, hold, rate=RATE):
    """Smallest relative lift found with power POWER at certainty 90% (one-sided), from the total conversions both
    groups would produce without any lift; hold = share of the audience held out."""
    return Z_SUM * math.sqrt((1 - rate) / (conversions * hold * (1 - hold)))


def conversions_needed(lift, hold, rate=RATE):
    return Z_SUM ** 2 * (1 - rate) / (hold * (1 - hold) * lift ** 2)


# ---------------------------------------------------------------- 1. certainty, p-values and the 80% interval
# Module 10 section 2.6 example: relative lift 18%, 80% interval -3% to +39%.
# Google Ads Help "About Bayesian methodology in Conversion Lift" example: lift 10%, bounds 5% to 15%, "90% certainty".
# Google Ads Help "About certainty of lift": 5% absolute lift with p-value 0.35 (certainty 65%); p-value 0.01 (99%).
Z80 = z(0.90)


def certainty_rows():
    rows = []
    for name, est, lo, hi in (("Module 10's example (relative lift, interval given)", 18, -3, 39),):
        se = (hi - lo) / 2 / Z80
        zz = est / se
        c = N01.cdf(zz)
        rows.append((name, est, lo, hi, se, zz, c, False))
    for name, est, c in (("Google's p-value 0.35 example (estimate and certainty given)", 5, 0.65), ("Google's p-value 0.01 example (estimate and certainty given)", 5, 0.99)):
        zz = z(c)
        se = est / zz
        rows.append((name, est, est - Z80 * se, est + Z80 * se, se, zz, c, True))
    return rows


def down5(c):
    return math.floor(c * 20 + 1e-9) / 20


def ex_certainty():
    t1 = table(["Case", "Estimate (points)", "80% interval low", "80% interval high", "Implied standard error", "Estimate ÷ standard error",
                "Certainty = 1 − p", "Rounded down to 5%", "Lower bound above 0"],
               [[n, f(e, 1), f(lo, 1) + (" (ours)" if d else ""), f(hi, 1) + (" (ours)" if d else ""), f(se, 2) + " (ours)", f(zz, 2) + " (ours)", pct(c, 1),
                 pct(down5(c), 0), "yes" if lo > 0 else "no"]
                for n, e, lo, hi, se, zz, c, d in certainty_rows()])
    levels = (0.50, 0.70, 0.80, 0.90, 0.95, 0.99)
    t2 = table(["Certainty wanted", "p-value", "Estimate ÷ standard error needed", "Largest standard error, as a share of the estimate"],
               [[pct(c, 0), f(1 - c, 2), f(z(c), 3) if c > 0.5 else "0.000", pct(1 / z(c), 0) if c > 0.5 else "no limit"] for c in levels])
    r = certainty_rows()
    bz = N01.cdf(10 / ((15 - 5) / 2 / Z80))
    return "\n".join([
        "Inputs: the first row is the interval used in module 10 (illustrative input, not a benchmark); the last two rows give only what Google's page prints (an estimate of 5% and a certainty of 65% or 99%), and every other cell in them is ours. The standard error is one rule throughout: the half-width of the 80% interval divided by 1.282, or the estimate divided by the normal-curve point of the certainty. This is the Frequentist stand-in (p-value read as one-sided, error as a normal curve); Google publishes no formula, and it does not apply to Bayesian credible intervals.",
        "",
        t1,
        "",
        f"- The 80% interval is the estimate plus or minus {f(Z80, 3)} standard errors, so its lower bound is above 0 exactly when the estimate is more than {f(Z80, 3)} standard errors above 0, that is when the certainty is above 90%.",
        f"- Module 10's example (18% with −3% to +39%) gives a certainty of {pct(r[0][6], 1)}, which Google's rounding shows as {pct(down5(r[0][6]), 0)}: below 90%, so the lower bound is below 0, as Google says.",
        f"- Google's Bayesian example (lift 10%, bounds 5% to 15%, called 90% certainty) is not in the table: a Bayesian interval comes from priors and data, not from estimate ± 1.282 standard errors. Treating it as a normal curve would give {pct(bz, 1)}, which shows only that Google's \"90%\" is loose; read it as \"at least 90%\" `[I]`.",
        f"- Google's own 99% and 65% examples are not multiples of 5, although the same page rounds certainty down to 5% steps: the pages do not say how the two statements fit.",
        "",
        "How small the standard error must be:",
        "",
        t2,
        "",
        f"- At 90% certainty the standard error can be at most {pct(1 / z(0.90), 0)} of the estimate; at 95% only {pct(1 / z(0.95), 0)}. Cutting the error by that ratio takes {f((z(0.95) / z(0.90)) ** 2, 2)} times as much data, because the error falls with the square root of the data.",
    ])


# ---------------------------------------------------------------- 2. "study power" read as a median certainty
def ex_studypower():
    rows = []
    for c in (0.70, 0.80, 0.90, 0.95, 0.99):
        ze = z(c)
        rows.append([pct(c, 0), f(ze, 3), pct(N01.cdf(ze - z(0.90)), 0), pct(N01.cdf(ze - z(0.95)), 0)])
    return "\n".join([
        "Inputs: none from Google except the idea that \"study power\" is an estimate of the certainty you can expect (a power of 70% to 80% means that if lift is detected its certainty will be 70% to 80%). We read it as the certainty of the typical (median) outcome: this is one reading of Google's sentence, not a stated definition.",
        "",
        table(["Study power shown (median certainty)", "Estimate ÷ standard error expected", "Chance the final certainty reaches 90%", "Chance it reaches 95%"], rows),
        "",
        f"- On this reading a study power of exactly 90% gives a {pct(N01.cdf(0), 0)} chance of ending at 90% certainty or more, because half of the possible outcomes fall below the typical one. Google's tool offers budget guidance below 90% and says above 90% the study \"likely\" finds the most certain results.",
        f"- This is not the textbook \"power\", the chance of a significant result at a chosen level. The two coincide only if the typical outcome sits exactly at the certainty you need.",
    ])


# ---------------------------------------------------------------- 3. Conversion Lift based on users
# Google Ads Help "Set up Conversion Lift based on users": at least 1,000 observed conversions per month; minimum
# budget $5,000; holdback 1% to 50%; Brand Lift and Search Lift together require a 30% holdback; as short as 7 days,
# more than 14 recommended; up to 56 days (About certainty of lift). Help page on Bayesian methodology: result quality
# needs 150 conversions in the treatment group and 65 in the control group.
MIN_TREATMENT, MIN_CONTROL = 150, 65
MONTHLY_CONVERSIONS = 1000
HOLDBACK_GOOGLE = 0.30
STUDY_DAYS = (7, 14, 28, 56)


def ex_minimum():
    total = MIN_TREATMENT + MIN_CONTROL
    h = MIN_CONTROL / total
    holds = (0.10, 0.30, 0.50)
    totals = (total, 500, 1000, 5000, 10000)
    rows = [[n0(c)] + [pct(rel_mde(c, hh), 1) for hh in holds] for c in totals]
    return "\n".join([
        f"Inputs: Google's minimum quality figures ({MIN_TREATMENT} treatment-group and {MIN_CONTROL} control-group conversions); the control conversion rate of {pct(RATE, 0)} is an illustrative input, not a benchmark; our levels are certainty 90% (one-sided p-value 0.10) and power 80%.",
        "",
        f"- Together the two minimums are {n0(total)} conversions. The control group's share of them is {MIN_CONTROL} ÷ {n0(total)} = {pct(h, 1)}, close to the 30% holdback Google asks for when Brand Lift and Search Lift run with the study. Google does not link the two figures; the closeness may be chance.",
        f"- With {n0(total)} conversions and a {pct(h, 1)} control share, the smallest lift a test can find with 80% power at 90% certainty is about {pct(rel_mde(total, h), 1)} of the control rate. A study that only just meets Google's quality minimum can therefore confirm only a large lift.",
        "",
        "Smallest lift found with 80% power at 90% certainty, by total conversions in both groups (no lift assumed) and share held out:",
        "",
        table(["Total conversions"] + [f"{pct(hh, 0)} held out" for hh in holds], rows),
        "",
        f"- The lift that can be found shrinks with the square root of the conversions: four times as many conversions halve it. The held-out share matters through h × (1 − h): {pct(0.10, 0)} gives {f(0.10 * 0.90, 2)}, {pct(0.30, 0)} gives {f(0.30 * 0.70, 2)}, {pct(0.50, 0)} gives {f(0.50 * 0.50, 2)}.",
    ])


def ex_duration():
    daily = MONTHLY_CONVERSIONS / 30
    rows = []
    for d in STUDY_DAYS:
        c = daily * d
        rows.append([n0(d), n0(c), pct(rel_mde(c, HOLDBACK_GOOGLE), 1), pct(rel_mde(c, 0.50), 1)])
    need = []
    for r in (0.20, 0.10, 0.05):
        c = conversions_needed(r, HOLDBACK_GOOGLE)
        days = c / daily
        need.append([pct(r, 0), n0(math.ceil(c)), n0(math.ceil(days)), "yes" if math.ceil(days) <= max(STUDY_DAYS) else "no"])
    return "\n".join([
        f"Inputs: Google's minimum of {n0(MONTHLY_CONVERSIONS)} observed conversions a month, spread evenly over 30 days and assumed to fall inside the measured campaigns (an upper bound for an account at that minimum); study lengths of 7 days (the shortest Google allows), 14 days (what Google recommends exceeding), 28 days and 56 days (the longest it mentions); a {pct(HOLDBACK_GOOGLE, 0)} holdback (Google's Brand Lift and Search Lift value) and a {pct(0.50, 0)} holdback (the largest it allows); control conversion rate {pct(RATE, 0)} (illustrative input, not a benchmark); levels as before.",
        "",
        table(["Study length (days)", "Conversions in both groups", f"Smallest lift found, {pct(HOLDBACK_GOOGLE, 0)} held out", f"Smallest lift found, {pct(0.50, 0)} held out"], rows),
        "",
        f"Conversions and days needed to find a given lift with a {pct(HOLDBACK_GOOGLE, 0)} holdback:",
        "",
        table(["Lift to find", "Conversions needed, both groups", "Days at the minimum volume", f"Within {n0(max(STUDY_DAYS))} days"], need),
        "",
        f"- At the minimum volume a lift of {pct(0.10, 0)} needs about {n0(math.ceil(conversions_needed(0.10, HOLDBACK_GOOGLE) / daily))} days, more than the {n0(max(STUDY_DAYS))} days Google mentions as the longest. More conversions, a larger lift or a less strict level are the ways out, not a longer study.",
        f"- A study shorter than 14 days with a long conversion lag can lose up to 17% of the absolute lift, Google says. Counts do not capture that: the lost lift is conversions that arrive after the study has ended.",
    ])


# ---------------------------------------------------------------- 4. Brand Lift and Search Lift (survey and query counts)
# Google Ads Help "Understand Lift measurement statuses and metrics" (Brand Lift): total responses by detectable lift.
GOOGLE_TABLE = ((0.04, 1200, 2800), (0.03, 2800, 5000), (0.02, 4100, 11000), (0.015, 11000, 20000), (0.01, 20000, 45000),
                (0.005, 45000, 180000))
RESPONSE_MARKS = (2000, 4100, 16800)


def n_responses(d, base):
    """Total responses (both groups equal) to find an absolute lift d over a baseline rate with power 80% at certainty 90%."""
    p1 = base + d
    return 2 * Z_SUM ** 2 * (base * (1 - base) + p1 * (1 - p1)) / d ** 2


def base_for(n, d):
    lo, hi = 1e-6, 0.5
    if n_responses(d, hi) < n:
        return None
    for _ in range(200):
        mid = (lo + hi) / 2
        if n_responses(d, mid) < n:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def lift_for(n, base):
    lo, hi = 1e-6, 0.4
    for _ in range(200):
        mid = (lo + hi) / 2
        if n_responses(mid, base) > n:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def ex_brand():
    rows = []
    for d, lo, hi in GOOGLE_TABLE:
        bl, bh = base_for(lo, d), base_for(hi, d)
        rows.append([pct(d, 1), f"{n0(lo)} to {n0(hi)}", n0(n_responses(d, 0.10)), n0(n_responses(d, 0.50)),
                     pct(bl, 0), pct(bh, 0) if bh is not None else "above 50%"])
    marks = [[n0(r), pct(lift_for(r, 0.10), 1), pct(lift_for(r, 0.50), 1)] for r in RESPONSE_MARKS]
    return "\n".join([
        f"Inputs: Google's table of total responses by detectable absolute lift (Brand Lift help page) and its three response marks ({', '.join(n0(r) for r in RESPONSE_MARKS)}). Baseline rates of 10% and 50% are illustrative inputs, not benchmarks. Our stand-in: two equal groups, certainty 90% (one-sided p-value 0.10) and power 80%, so the multiplier is {f(Z_SUM, 3)}. Google states none of these levels.",
        "",
        "Total responses needed (both groups) to find an absolute lift:",
        "",
        table(["Absolute lift", "Google's range", "Ours, baseline 10%", "Ours, baseline 50%", "Baseline that matches Google's low figure", "Baseline that matches Google's high figure"], rows),
        "",
        f"- Our figure for a baseline of 50%, the baseline that needs the most responses, is within {pct(max(abs(n_responses(d, 0.50) / hi - 1) for d, _, hi in GOOGLE_TABLE), 1)} of the top of Google's range in every row (for 1% it is {n0(n_responses(0.01, 0.50))} against Google's {n0(45000)}). The last two columns show that Google's ranges are consistent with baselines from about {pct(min(base_for(lo, d) for d, lo, _ in GOOGLE_TABLE), 0)} to {pct(max(base_for(lo, d) for d, lo, _ in GOOGLE_TABLE), 0)} at the low end and {pct(min(b for b in (base_for(hi, d) for d, _, hi in GOOGLE_TABLE) if b), 0)} to {pct(max(b for b in (base_for(hi, d) for d, _, hi in GOOGLE_TABLE) if b), 0)} at the high end. That is what a power of about 80% at a one-sided 10% level would give; Google does not say this is how its table was made.",
        "",
        "The smallest absolute lift each response mark can find, on the same stand-in:",
        "",
        table(["Responses", "Baseline 10%", "Baseline 50%"], marks),
        "",
        f"- Google's page says a 0.75% lift needs roughly {n0(20000)} to {n0(45000)} responses, the same range as its row for 1%. Sample size grows with 1 ÷ lift², so a smaller lift needs more: on our stand-in a 0.75% lift needs {n0(n_responses(0.0075, 0.10))} responses at a baseline of 10% and {n0(n_responses(0.0075, 0.50))} at 50%, which is {f(n_responses(0.0075, 0.10) / n_responses(0.01, 0.10), 2)} times the figure for 1% ({n0(n_responses(0.01, 0.10))} and {n0(n_responses(0.01, 0.50))}). Google does not explain the choice of range.",
        f"- Google gives no matching table for Search Lift. Its relative lift is the increase in searches divided by baseline searches, so the counts rule of the conversions example applies: the smallest relative lift found shrinks with the square root of the searches counted, and Google states no minimum search volume.",
    ])


# ---------------------------------------------------------------- 5. time-based regression (Kerman, Wang and Vaver 2017)
# Illustrative input, not a benchmark: daily conversions of a control group (x) and a treatment group (y) before the test, 14 days,
# then a 7-day test. The treatment series is 1.5 times the control series plus a small made-up wobble; during the test an
# extra 24 conversions a day are added, and the ad spend rises by 10 currency units a day.
X_PRE = [100, 112, 95, 108, 120, 98, 105, 102, 115, 97, 110, 104, 99, 118]
E_PRE = [2, -3, 1, -1, 3, -2, 0, -4, 2, 1, -1, 3, -2, 0]
X_TEST = [103, 111, 96, 107, 119, 100, 106]
E_TEST = [1, -2, 2, 0, -1, 3, -3]
EXTRA_PER_DAY, SPEND_PER_DAY = 24, 10
Y_PRE = [1.5 * x + e for x, e in zip(X_PRE, E_PRE)]
Y_TEST = [1.5 * x + e + EXTRA_PER_DAY for x, e in zip(X_TEST, E_TEST)]


def tbr(x, y, x_test, y_test, spend_total, level):
    """Time-based regression as in Kerman, Wang and Vaver (2017): returns the cumulative effect, its scale (their
    equation 6), the half-width at the given two-sided level, and the iROAS interval."""
    n = len(x)
    mx, my = mean(x), mean(y)
    sxx = sum((a - mx) ** 2 for a in x)
    b = sum((a - mx) * (c - my) for a, c in zip(x, y)) / sxx
    a0 = my - b * mx
    rss = sum((c - a0 - b * a) ** 2 for a, c in zip(x, y))
    s = math.sqrt(rss / (n - 2))
    va, vb, vab = 1 / n + mx ** 2 / sxx, 1 / sxx, -mx / sxx          # entries of (X'X)^-1
    t = len(x_test)
    xbar = mean(x_test)
    delta = sum(y_test) - t * (a0 + b * xbar)
    scale = t * s * math.sqrt(va + 2 * xbar * vab + vb * xbar ** 2 + 1 / t)
    hw = t_ppf(0.5 + level / 2, n - 2) * scale
    return dict(a=a0, b=b, s=s, delta=delta, scale=scale, hw=hw, n=n, t=t,
                iroas=delta / spend_total, lo=(delta - hw) / spend_total, hi=(delta + hw) / spend_total,
                cert=t_cdf(delta / scale, n - 2))


def ex_tbr():
    t_days = len(X_TEST)
    spend = SPEND_PER_DAY * t_days
    r90 = tbr(X_PRE, Y_PRE, X_TEST, Y_TEST, spend, 0.90)
    r80 = tbr(X_PRE, Y_PRE, X_TEST, Y_TEST, spend, 0.80)
    rows = []
    for k in (7, 10, 14):
        r = tbr(X_PRE[-k:], Y_PRE[-k:], X_TEST, Y_TEST, spend, 0.90)
        rows.append([n0(k), n0(k - 2), f(r["s"], 2), f(r["scale"], 1), f(r["hw"] / spend, 3)])
    r2 = tbr(X_PRE, Y_PRE, X_TEST, [y + EXTRA_PER_DAY for y in Y_TEST], 2 * spend, 0.90)
    return "\n".join([
        f"Inputs: illustrative input, not a benchmark. A control group's daily conversions over {n0(len(X_PRE))} days before the test and {n0(t_days)} days of the test are the made-up series in the script; the treatment group runs at about 1.5 times the control group, and during the test it gains {n0(EXTRA_PER_DAY)} extra conversions a day while ad spend rises by {n0(SPEND_PER_DAY)} currency units a day. The method and its formula are Kerman, Wang and Vaver's; the numbers are ours.",
        "",
        f"- Fit on the pretest days: treatment ≈ {f(r90['a'], 2)} + {f(r90['b'], 3)} × control, with a residual standard deviation of {f(r90['s'], 2)} conversions a day.",
        f"- Predict the test days without the campaign and sum the gaps: cumulative incremental conversions {f(r90['delta'], 1)} (the made-up truth is {n0(EXTRA_PER_DAY * t_days)}). Total spend change {n0(spend)}, so iROAS (conversions per currency unit) is {f(r90['iroas'], 2)}; the made-up truth is {f(EXTRA_PER_DAY / SPEND_PER_DAY, 2)}.",
        f"- Scale of the cumulative effect, T × s × √(v_α + 2·x̄·v_αβ + v_β·x̄² + 1/T) = {f(r90['scale'], 2)} with {n0(r90['n'] - 2)} degrees of freedom. The 80% interval for iROAS is {f(r80['lo'], 2)} to {f(r80['hi'], 2)}; the 90% interval is {f(r90['lo'], 2)} to {f(r90['hi'], 2)}.",
        "",
        "Using fewer pretest days (the most recent ones), for the same test, with a 90% interval:",
        "",
        table(["Pretest days used", "Degrees of freedom", "Residual standard deviation", "Scale of the cumulative effect", "iROAS interval half-width"], rows),
        "",
        f"- A longer pretest narrows the interval, but not toward zero. Kerman, Wang and Vaver show the scale of the iROAS interval approaches the true residual standard deviation divided by (spend per day × √T). With the fitted residual standard deviation that is {f(r90['s'] / (SPEND_PER_DAY * math.sqrt(t_days)), 3)}, a 90% half-width of about {f(z(0.95) * r90['s'] / (SPEND_PER_DAY * math.sqrt(t_days)), 3)} on a normal curve, against {f(r90['hw'] / spend, 3)} with {n0(len(X_PRE))} pretest days.",
        f"- Doubling the spend (and, in the made-up series, the extra conversions) leaves the scale of the effect unchanged and doubles the denominator: the iROAS half-width falls from {f(r90['hw'] / spend, 3)} to {f(r2['hw'] / (2 * spend), 3)}, a factor of {f(r90['hw'] / spend / (r2['hw'] / (2 * spend)), 2)}. This is the paper's \"doubling the spend halves the uncertainty\".",
    ])


# ---------------------------------------------------------------- 6. Trimmed Match (Chen and Au)
# Illustrative input, not a benchmark: eight matched pairs of geos. X = spend difference (treatment minus control) and
# Y = response difference. The made-up truth is an iROAS of 2; the response differences carry a made-up wobble, one pair
# a large one.
PAIR_X = [10, 12, 8, 15, 11, 9, 14, 13]
PAIR_NOISE = [3, -4, 2, -2, 40, 1, -3, 2]
PAIR_THETA = 2
PAIR_Y = [PAIR_THETA * x + e for x, e in zip(PAIR_X, PAIR_NOISE)]


def eps(theta, xs=None, ys=None):
    xs = PAIR_X if xs is None else xs
    ys = PAIR_Y if ys is None else ys
    return [y - theta * x for x, y in zip(xs, ys)]


def trimmed_estimate(m, xs=None, ys=None):
    """Trimmed Match point estimate for m trimmed pairs at each end (Chen and Au 2022, equations 5.1 to 5.5): the
    theta = sum(Y)/sum(X) over a set I of n - 2m pairs which is exactly the set of middle order statistics of e_i(theta);
    ties between candidates are broken by the symmetry statistic D of equation 5.3."""
    xs = PAIR_X if xs is None else xs
    ys = PAIR_Y if ys is None else ys
    n = len(xs)
    best = None
    for idx in itertools.combinations(range(n), n - 2 * m):
        th = sum(ys[i] for i in idx) / sum(xs[i] for i in idx)
        e = eps(th, xs, ys)
        order = sorted(range(n), key=lambda i: e[i])
        if set(order[m:n - m]) != set(idx):
            continue
        es = sorted(e)
        d = sum(abs(es[i] + es[n - 1 - i]) for i in range(m, n - m)) / (n - 2 * m)
        if best is None or d < best[1]:
            best = (th, d, idx)
    return best


def t_stat(theta, m, xs=None, ys=None):
    e = sorted(eps(theta, xs, ys))
    n = len(e)
    mid = e[m:n - m]
    tm = sum(mid) / len(mid)
    w = [e[m]] * m + mid + [e[n - m - 1]] * m
    wbar = sum(w) / n
    sig2 = (sum(v * v for v in w) - n * wbar ** 2) / (n - 2 * m)
    if sig2 <= 0:
        return float("inf") if tm else 0.0
    return tm / (math.sqrt(sig2) / math.sqrt(n - 2 * m - 1))


def trimmed_ci(m, level, est, xs=None, ys=None, span=30.0, step=0.002):
    n = len(PAIR_X if xs is None else xs)
    c = t_ppf(0.5 + level / 2, n - 2 * m - 1)
    lo = hi = None
    k = 0
    while k * step <= span:
        for sgn in (1, -1):
            th = est + sgn * k * step
            if abs(t_stat(th, m, xs, ys)) <= c:
                lo = th if lo is None else min(lo, th)
                hi = th if hi is None else max(hi, th)
        k += 1
    return lo, hi


def ex_trimmed():
    n = len(PAIR_X)
    emp = sum(PAIR_Y) / sum(PAIR_X)
    rows, widths = [], {}
    for m in range(0, 3):
        est = trimmed_estimate(m)[0]
        lo, hi = trimmed_ci(m, 0.50, est)
        widths[m] = (est, hi - lo)
        rows.append([n0(m), pct(m / n, 1), n0(n - 2 * m), n0(n - 2 * m - 1), f(est, 3), f(hi - lo, 3)])
    m_best = min(widths, key=lambda k: widths[k][1])
    est = widths[m_best][0]
    lo90, hi90 = trimmed_ci(m_best, 0.90, est)
    lo90e, hi90e = trimmed_ci(0, 0.90, emp)
    kept = trimmed_estimate(m_best)[2]
    dropped = [i + 1 for i in range(n) if i not in kept]
    return "\n".join([
        f"Inputs: illustrative input, not a benchmark. {n0(n)} matched pairs of geos; the spend differences X are {', '.join(n0(x) for x in PAIR_X)} and the response differences Y are {', '.join(n0(y) for y in PAIR_Y)} (a made-up iROAS of {n0(PAIR_THETA)} plus a made-up wobble, one pair with a large one). The estimator and interval follow Chen and Au (the interval formula as printed in the paper); the numbers are ours.",
        "",
        f"- Plain ratio ΣY ÷ ΣX = {f(emp, 3)}; the wobble of one pair pulls it from the made-up truth of {n0(PAIR_THETA)}.",
        "",
        "Trimming m pairs from each end, and the width of the 50% interval used to choose the trim rate:",
        "",
        table(["Pairs trimmed each end (m)", "Trim rate", "Pairs kept", "Degrees of freedom", "Estimate", "50% interval width"], rows),
        "",
        f"- Among these, the narrowest 50% interval is at m = {n0(m_best)}, the choice Chen and Au's rule makes from this grid (larger m keeps too few pairs for {n0(n)} pairs: m = 3 would keep {n0(n - 6)}). It keeps pairs {', '.join(n0(i + 1) for i in sorted(kept))} and drops pair{'s' if len(dropped) > 1 else ''} {', '.join(n0(i) for i in dropped)}; the estimate is {f(est, 3)}.",
        f"- 90% interval at m = {n0(m_best)}: {f(lo90, 2)} to {f(hi90, 2)}. Without trimming (m = 0) the 90% interval is {f(lo90e, 2)} to {f(hi90e, 2)}.",
        f"- With {n0(n)} pairs and m = {n0(m_best)} the t distribution has {n0(n - 2 * m_best - 1)} degrees of freedom: few geos limit what any geo method can show.",
    ])


# ---------------------------------------------------------------- 7. campaign experiments: buckets, jackknife, levels
# Illustrative input, not a benchmark: 20 buckets of conversions per arm (Google's help page: 20 buckets per arm).
BUCKETS_C = [48, 52, 50, 47, 55, 49, 51, 53, 46, 50, 52, 48, 54, 49, 51, 47, 50, 53, 48, 52]
BUCKETS_T = [49, 58, 47, 52, 57, 46, 56, 52, 46, 55, 54, 50, 56, 49, 55, 47, 50, 57, 48, 54]


def jackknife_change(c, t):
    k = len(c)
    est = (sum(t) / k) / (sum(c) / k) - 1
    vals_c = [(sum(t) / k) / ((sum(c) - ci) / (k - 1)) - 1 for ci in c]
    vals_t = [((sum(t) - ti) / (k - 1)) / (sum(c) / k) - 1 for ti in t]
    var = 0.0
    for vals in (vals_c, vals_t):
        m = mean(vals)
        var += (k - 1) / k * sum((v - m) ** 2 for v in vals)
    return est, math.sqrt(var)


def ex_jackknife():
    est, se = jackknife_change(BUCKETS_C, BUCKETS_T)
    rows = []
    for lvl in (0.70, 0.80, 0.95):
        zz = z(0.5 + lvl / 2)
        lo, hi = est - zz * se, est + zz * se
        rows.append([pct(lvl, 0), f(zz, 3), pct(lo, 2), pct(hi, 2), "yes" if lo > 0 or hi < 0 else "no"])
    return "\n".join([
        f"Inputs: illustrative input, not a benchmark. Conversions in {n0(len(BUCKETS_C))} buckets per arm (Google's help page: 20 buckets per arm, jackknife resampling, two-tailed test at 95%). Google publishes no formula, so the delete-one jackknife below is a standard textbook version applied by us, and the normal-curve multipliers are our choice.",
        "",
        f"- Control total {n0(sum(BUCKETS_C))}, treatment total {n0(sum(BUCKETS_T))}: percent change {pct(est, 2)}.",
        f"- Delete one bucket at a time from each arm, recompute the percent change, and combine the spread of the {n0(2 * len(BUCKETS_C))} recomputed values: standard error {pct(se, 2)} of the baseline.",
        "",
        table(["Confidence level", "Multiplier (two-sided)", "Interval low", "Interval high", "Excludes 0"], rows),
        "",
        f"- The same data give a verdict that depends on the level: the interval excludes 0 at {', '.join(r[0] for r in rows if r[4] == 'yes') or 'none of the levels'} and does not at {', '.join(r[0] for r in rows if r[4] == 'no') or 'none of the levels'}. Google's directional levels (70% and 80%) are quicker and its conclusive level (95%) slower, so the level should be chosen before the test.",
    ])


EXP_LEVELS = (0.70, 0.80, 0.95)


def ex_explevels():
    base2 = z(0.5 + EXP_LEVELS[0] / 2)
    base1 = z(EXP_LEVELS[0])
    rows = []
    for lvl in EXP_LEVELS:
        z2, z1 = z(0.5 + lvl / 2), z(lvl)
        rows.append([pct(lvl, 0), f(z2, 3), f((z2 / base2) ** 2, 2) + " ×", f(z1, 3), f((z1 / base1) ** 2, 2) + " ×"])
    eff = []
    for weeks in (2, 4, 6, 12):
        days = weeks * 7 - 7
        eff.append([n0(weeks), n0(days), f(math.sqrt((4 * 7 - 7) / days), 2) + " ×"])
    shift_med = z(1 - 0.05 / 2)
    shift_high = z(1 - 0.05 / 2) + z(0.80)
    return "\n".join([
        "Inputs: Google's three certainty levels for Demand Gen A/B experiments (70% default, 80%, 95%; the page and dropdown call them certainty or confidence levels); Google does not say whether they are one-sided or two-sided, so both are shown. Everything else is our arithmetic: the data needed for a given effect grows with the square of the multiplier.",
        "",
        table(["Certainty level", "Two-sided multiplier", "Data needed relative to 70%", "One-sided multiplier", "Data needed relative to 70%, one-sided"], rows),
        "",
        "Weeks and usable days (Google discards the first 7 days) with the smallest effect that can be found, relative to a 4-week experiment, if the daily wobble stays the same:",
        "",
        table(["Weeks", "Days used", "Smallest effect found, relative to 4 weeks"], eff),
        "",
        f"- Experiment Power bands are Low 0% to 49%, Medium 50% to 79% and High 80% to 99%. Google does not give the confidence level behind the figure. On the textbook reading at 5% two-sided, a power of 50% means the true effect equals {f(shift_med, 2)} standard errors and 80% means {f(shift_high, 2)}: to move from the bottom of Medium to the bottom of High the effect must be {f(shift_high / shift_med, 2)} times as big, or the data {f((shift_high / shift_med) ** 2, 2)} times as large.",
    ])


# ---------------------------------------------------------------- 8. the arithmetic of the module 10 example
# Google Ads Help "Understand your Conversion Lift based on users measurement data": $10,000 spend and 800 incremental
# conversions give $12.50; $10,000 incremental revenue on $5,000 spend gives 200%; 90 incremental conversions on a
# baseline of 10 give 900%. Module 10's worked example (illustrative input, not a benchmark): treatment 2,000 conversions,
# 1,200 expected without ads, spend $10,000, $25 a conversion, 1,900 conversions credited by attribution.
def ex_arith():
    spend, treat, base, credited, value = 10000, 2000, 1200, 1900, 25
    inc = treat - base
    anyway_credited = credited - inc
    return "\n".join([
        "Inputs: the first three lines are Google's own examples; the second group is the illustrative example module 10 used, restated.",
        "",
        f"- Google: $10,000 ÷ 800 incremental conversions = ${f(10000 / 800, 2)} per incremental conversion; $10,000 ÷ $5,000 = {pct(10000 / 5000, 0)} incremental ROAS; relative lift 90 ÷ 10 = {pct(90 / 10, 0)}.",
        f"- Illustrative: incremental conversions {n0(treat)} − {n0(base)} = {n0(inc)}; relative lift {n0(inc)} ÷ {n0(base)} = {pct(inc / base, 1)}; incremental CPA ${f(spend / inc, 2)}; incremental value ${n0(inc * value)} on ${n0(spend)} spend, iROAS {f(inc * value / spend, 1)}.",
        f"- Attribution credits {n0(credited)} conversions, so its CPA is ${f(spend / credited, 2)}. If all {n0(inc)} incremental conversions are among the {n0(credited)} credited ones (an assumption neither Google nor module 10 states), {n0(anyway_credited)} ({pct(anyway_credited / credited, 0)}) of the credited conversions would have happened anyway. Separately, {n0(base)} of the {n0(treat)} conversions in the treatment group ({pct(base / treat, 0)}) would have happened anyway: module 10 had mixed the two bases.",
        f"- The incremental CPA is {f((spend / inc) / (spend / credited), 2)} times the attributed CPA.",
    ])


EXAMPLES = {
    "certainty": ex_certainty,
    "studypower": ex_studypower,
    "minimum": ex_minimum,
    "duration": ex_duration,
    "brand": ex_brand,
    "tbr": ex_tbr,
    "trimmed": ex_trimmed,
    "jackknife": ex_jackknife,
    "explevels": ex_explevels,
    "arith": ex_arith,
}


# ---------------------------------------------------------------- self checks
def selfcheck():
    bad = []

    def close(name, got, want, tol):
        if abs(got - want) > tol:
            bad.append(f"{name}: got {got:.6g}, want {want:.6g}")
    close("t 0.975, 5 df", t_ppf(0.975, 5), 2.5706, 5e-4)
    close("t 0.95, 18 df", t_ppf(0.95, 18), 1.7341, 5e-4)
    close("t 0.975, 18 df", t_ppf(0.975, 18), 2.1009, 5e-4)
    close("t 0.9, 12 df", t_ppf(0.90, 12), 1.3562, 5e-4)
    close("t cdf at 0", t_cdf(0, 7), 0.5, 1e-12)
    close("normal 90% point", z(0.90), 1.2816, 1e-4)
    # OpenIntro 7.4: two-sided 5% and 80% power give 1.96 + 0.84 = 2.8 standard errors
    close("OpenIntro 2.8", z(0.975) + z(0.80), 2.8, 0.01)
    # Kohavi et al.: 16 per variance over the squared change at 5% and 80% power (21 at 90%)
    close("Kohavi 16", 2 * (z(0.975) + z(0.80)) ** 2, 16, 0.4)
    close("Kohavi 21", 2 * (z(0.975) + z(0.90)) ** 2, 21, 0.05)
    # the minimum detectable lift and the conversions needed are inverses
    close("MDE and size are inverses", rel_mde(conversions_needed(0.07, 0.2), 0.2), 0.07, 1e-12)
    # our response formula, with p = 0.5 and a tiny lift, is the usual 2 (z_a + z_b)^2 p(1-p) / d^2 per group times 2 groups
    close("responses, tiny lift", n_responses(1e-6, 0.5) * (1e-6) ** 2, 4 * Z_SUM ** 2 * 0.25, 1e-6)
    # time-based regression against brute-force matrix algebra: variance of the cumulative effect
    n, t = len(X_PRE), len(X_TEST)
    mx = mean(X_PRE)
    sxx = sum((a - mx) ** 2 for a in X_PRE)
    r = tbr(X_PRE, Y_PRE, X_TEST, Y_TEST, 1.0, 0.9)
    xs_sum = sum(X_TEST)
    var_direct = r["s"] ** 2 * (t ** 2 * (1 / n + mx ** 2 / sxx) + (xs_sum ** 2) / sxx - 2 * t * mx * xs_sum / sxx + t)
    close("TBR scale squared against equation 5", r["scale"] ** 2, var_direct, 1e-6)
    # Trimmed Match with no trimming is the plain ratio, and its interval is the ordinary paired t interval
    close("Trimmed Match with m = 0", trimmed_estimate(0)[0], sum(PAIR_Y) / sum(PAIR_X), 1e-12)
    # certainty and the 80% interval: lower bound is zero exactly at 90% certainty
    close("90% certainty puts the lower bound at 0", 1 * (1 - Z80 * (1 / z(0.90))), 0.0, 1e-9)
    # the brand-lift stand-in reproduces the top of Google's 3% and 4% rows within 1%
    for d, _, hi in GOOGLE_TABLE[:2]:
        if abs(n_responses(d, 0.5) - hi) / hi > 0.01:
            bad.append(f"stand-in no longer matches Google's top figure for {d}")
    return bad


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
    for msg in selfcheck():
        print("script check failed:", msg)
        bad += 1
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
