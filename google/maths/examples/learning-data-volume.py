#!/usr/bin/env python3
"""Worked examples for google/maths/learning-data-volume.md (roadmap card G-04). Python 3.9+, standard library only.

  python3 -I google/maths/examples/learning-data-volume.py                  print every example block (what the page must contain)
  python3 -I google/maths/examples/learning-data-volume.py --check [page]   exit 1 if a block in the page differs from the script
  python3 -I google/maths/examples/learning-data-volume.py --write [page]   rewrite the blocks in the page from the script

[page] is the path of a copy of the page to read (the mutation test passes a doctored copy); it defaults to the real page.

The page holds one block per example, between "<!-- example:ID -->" and "<!-- /example:ID -->", and the block is exactly
what this script prints for ID, so no number in a worked example is typed by hand. The only inputs quoted from Google
are the figures of its "Impact of conversion volume" table (the comment above them names the page). Every other input
(spend, clicks, counts) is "illustrative input, not a benchmark". Google gives no formula for its fluctuation figures:
the statistics here are textbook theory (Poisson counts, exact and Wilson intervals, the delta method), not Google's method.
"""
import math
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction
from pathlib import Path

PAGE = Path(__file__).resolve().parent.parent / "learning-data-volume.md"
ALPHA = 0.05
Z = 1.96          # two-sided 95% (normal quantile 1.959964, rounded as textbooks do)
Z_POWER = 2.8     # 1.96 + 0.84: two-sided 5% test with 80% power (OpenIntro Statistics 7.4, fact m08-20261216-31)


# ---------------------------------------------------------------- formatting
def rnd(x, nd):
    return Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_UP)


def f(x, nd=2):
    return f"{rnd(x, nd):,.{nd}f}"


def pct(x, nd=1):
    return f(100 * x, nd) + "%"


def spct(x, nd=1):
    """Signed percent, for a change relative to a reference."""
    v = rnd(100 * x, nd)
    return ("+" if v > 0 else "") + f"{v:,.{nd}f}%".replace("-", "−")


def usd(x, nd=2):
    return "$" + f(x, nd)


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    out += ["| " + " | ".join(str(c) for c in row) + " |" for row in rows]
    return "\n".join(out)


# ---------------------------------------------------------------- statistics (standard library only)
def gamma_p(a, x):
    """Regularised lower incomplete gamma P(a, x), series form (a > 0, x >= 0)."""
    if x <= 0:
        return 0.0
    term = 1.0 / a
    total = term
    k = 0
    while k < 100000:
        k += 1
        term *= x / (a + k)
        total += term
        if term < total * 1e-16:
            break
    return min(1.0, total * math.exp(a * math.log(x) - x - math.lgamma(a)))


def pois_ge(k, lam):
    """P(X >= k) for X ~ Poisson(lam), k >= 1: equals P(k, lam)."""
    return 1.0 if k <= 0 else gamma_p(k, lam)


def pois_le(k, lam):
    """P(X <= k) for X ~ Poisson(lam)."""
    return 0.0 if k < 0 else 1.0 - gamma_p(k + 1, lam)


def pois_lt(k, lam):
    return pois_le(k - 1, lam)


def bisect(fn, lo, hi, target, increasing):
    """Solve fn(x) = target on [lo, hi] for a monotone fn."""
    for _ in range(200):
        mid = (lo + hi) / 2
        if (fn(mid) < target) == increasing:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def garwood(n, alpha=ALPHA):
    """Exact (Garwood) interval for a Poisson mean from one count n >= 1 (fact m04-20261215-16):
    lower: P(X >= n | L) = alpha/2; upper: P(X <= n | U) = alpha/2."""
    lo = bisect(lambda lam: pois_ge(n, lam), 0.0, float(n), alpha / 2, True)
    hi = bisect(lambda lam: pois_le(n, lam), float(n), n + 20 * math.sqrt(n) + 50, alpha / 2, False)
    return lo, hi


def binom_ge(k, n, p):
    """P(X >= k), X ~ Binomial(n, p), by summing the probabilities (n small enough for a direct sum)."""
    if k <= 0:
        return 1.0
    return sum(math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * math.log(p) + (n - i) * math.log(1 - p))
               for i in range(k, n + 1))


def clopper_pearson(x, n, alpha=ALPHA):
    """Exact binomial interval (fact m04-20261215-15): lower solves P(X >= x | p) = alpha/2, upper solves P(X <= x | p) = alpha/2."""
    lo = bisect(lambda p: binom_ge(x, n, p), 1e-12, x / n, alpha / 2, True)
    hi = bisect(lambda p: 1.0 - binom_ge(x + 1, n, p), x / n, 1 - 1e-12, alpha / 2, False)
    return lo, hi


def wilson(x, n, z=Z):
    """Wilson interval (fact m04-20261215-14)."""
    p = x / n
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return c - h, c + h


# ---------------------------------------------------------------- 1. how noisy is a count of conversions
COUNTS = [4, 15, 30, 50, 100, 500]   # illustrative counts; 30, 50, 100 and 500 are the rows of Google's table


def ex_count_noise():
    rows = []
    for n in COUNTS:
        lo, hi = garwood(n)
        rows.append([n, pct(1 / math.sqrt(n)), "±" + pct(Z / math.sqrt(n)), f"{f(lo, 1)} to {f(hi, 1)}",
                     spct(lo / n - 1) + " to " + spct(hi / n - 1)])
    return "\n".join([
        "Inputs: the counts in the first column, treated as the number of conversions seen in a period (illustrative input, not a benchmark). Model: a Poisson count, so the standard deviation is the square root of the expected count.", "",
        table(["Conversions seen, n", "Relative spread 1 ÷ √n", "Rough 95% half-width ±1.96 ÷ √n", "Exact 95% interval for the expected count", "Exact interval relative to n"], rows), "",
        "- The rough half-width and the exact interval agree for large n and differ for small n: the exact interval is lopsided, wider above than below.",
        "- To halve the relative spread, four times as many conversions are needed.",
    ])


# ---------------------------------------------------------------- 2. Google's fluctuation figures next to the count noise
# Inputs quoted from Google's "Impact of conversion volume" table (Smart Bidding help pages 10285843 and 10276705, read
# 2026-12-17): fewer than 30 conversions: up to 100%; 50: up to 50%; 100: up to 20%; 500: less than 20%.
GOOGLE_ROWS = [("Fewer than 30", 30, 1.00, "up to 100%"), ("50", 50, 0.50, "up to 50%"),
               ("100", 100, 0.20, "up to 20%"), ("500", 500, 0.20, "less than 20%")]


def ex_google_vs_count():
    rows = []
    for label, n, g, text in GOOGLE_ROWS:
        need = (Z / g) ** 2
        rows.append([label, text, "±" + pct(Z / math.sqrt(n)), f(need, 1)])
    return "\n".join([
        "Inputs: Google's own figures from its \"Impact of conversion volume\" table. The page gives no formula and does not say what \"fluctuation\" measures. For the first row, n = 30 is taken as the edge of the row, where count noise is smallest within it.", "",
        table(["Google's row (conversions in ad group or time period)", "Google's CPA or ROAS fluctuation", "Count noise alone, ±1.96 ÷ √n, at that n", "Conversions at which count noise alone reaches Google's figure, (1.96 ÷ figure)²"], rows), "",
        f"- At 100 conversions the count noise alone is {pct(Z / math.sqrt(100))} against Google's 20%: the two agree closely. This is a comparison, not a finding that Google computed its figure this way. Google gives a maximum and names no confidence level, so its figure and a 95% half-width are not the same measure.",
        f"- At 50 and at fewer than 30 conversions Google's figures are larger than count noise alone: {pct(Z / math.sqrt(50))} against 50%, and {pct(Z / math.sqrt(30))} at 30 against 100%. Count noise alone would reach 100% only at about {f((Z / 1.0) ** 2, 1)} conversions.",
        f"- At 500 conversions count noise alone is {pct(Z / math.sqrt(500))}, inside Google's \"less than 20%\".",
    ])


# ---------------------------------------------------------------- 3. a conversion rate from few conversions
CLICKS = 1000                         # illustrative input, not a benchmark
CONV_SEEN = [5, 10, 30, 50, 100]      # illustrative counts


def ex_rate():
    rows = []
    for x in CONV_SEEN:
        p = x / CLICKS
        wl, wh = wilson(x, CLICKS)
        cl, ch = clopper_pearson(x, CLICKS)
        rows.append([x, pct(p), f"{pct(wl, 2)} to {pct(wh, 2)}", f"{pct(cl, 2)} to {pct(ch, 2)}", f(wh / wl, 2)])
    return "\n".join([
        f"Inputs: {CLICKS:,} clicks and the conversion counts in the first column (illustrative input, not a benchmark). 95% intervals for the true conversion rate.", "",
        table(["Conversions", "Observed rate", "Wilson 95% interval", "Exact (Clopper-Pearson) 95% interval", "Wilson upper ÷ lower"], rows), "",
        f"- Going from {CONV_SEEN[0]} to {CONV_SEEN[-1]} conversions on the same {CLICKS:,} clicks narrows the Wilson upper-to-lower ratio from {f(wilson(CONV_SEEN[0], CLICKS)[1] / wilson(CONV_SEEN[0], CLICKS)[0], 2)} to {f(wilson(CONV_SEEN[-1], CLICKS)[1] / wilson(CONV_SEEN[-1], CLICKS)[0], 2)}.",
        "- The two intervals nearly agree here. The exact one is usually a little wider, here mostly on the lower side (at 5 conversions its upper limit is slightly below Wilson's).",
    ])


# ---------------------------------------------------------------- 4. cost per conversion from few conversions
SPEND = 1000.0                        # illustrative input, not a benchmark
CPA_COUNTS = [5, 10, 30, 50, 100, 500]


def ex_cpa():
    rows = []
    for n in CPA_COUNTS:
        lo, hi = garwood(n)
        cpa = SPEND / n
        rows.append([n, usd(cpa), f"{usd(SPEND / hi)} to {usd(SPEND / lo)}", spct(n / hi - 1) + " to " + spct(n / lo - 1)])
    return "\n".join([
        f"Inputs: spend of {usd(SPEND, 0)} treated as known, and the conversion counts in the first column (illustrative input, not a benchmark). Cost per conversion = spend ÷ conversions; the interval is the spend divided by the exact 95% limits of the expected count.", "",
        table(["Conversions", "Cost per conversion", "Exact 95% interval for the true cost per conversion", "Interval relative to the observed value"], rows), "",
        "- The interval is lopsided: above the observed value it reaches further than below it, because dividing by a count that might have been low gives a large number.",
        f"- At {CPA_COUNTS[0]} conversions the upper limit is {f((SPEND / garwood(CPA_COUNTS[0])[0]) / (SPEND / CPA_COUNTS[0]), 2)} times the observed cost per conversion; at {CPA_COUNTS[-1]} it is {f((SPEND / garwood(CPA_COUNTS[-1])[0]) / (SPEND / CPA_COUNTS[-1]), 2)} times.",
    ])


# ---------------------------------------------------------------- 5. the chance a period misses the target
LAMBDAS = [5, 10, 20, 50, 100, 500]   # illustrative expected conversions per period


def miss_prob(lam, tol):
    """P(observed cost per conversion is more than tol above or below the true one), spend fixed.
    Observed CPA = spend / n. Above by more than tol: n < lam / (1 + tol) (n = 0 counts as above).
    Below by more than tol: n > lam / (1 - tol). Fractions keep the thresholds exact."""
    hi_thr = Fraction(lam) / (1 + Fraction(tol))
    lo_thr = Fraction(lam) / (1 - Fraction(tol))
    k_hi = math.ceil(hi_thr) - 1            # n <= k_hi
    k_lo = math.floor(lo_thr) + 1           # n >= k_lo
    return pois_le(k_hi, lam), pois_ge(k_lo, lam)


def ex_miss():
    rows = []
    for lam in LAMBDAS:
        a_hi, a_lo = miss_prob(lam, "0.2")
        b_hi, b_lo = miss_prob(lam, "0.5")
        rows.append([lam, pct(a_hi), pct(a_lo), pct(a_hi + a_lo), pct(b_hi + b_lo)])
    return "\n".join([
        "Inputs: the expected number of conversions in the period (first column; illustrative input, not a benchmark), spend fixed, and a true cost per conversion that never changes. Exact Poisson probabilities. \"High\" means the observed cost per conversion is above the true one by more than 20%, \"low\" below it by more than 20%.", "",
        table(["Expected conversions", "Observed cost per conversion more than 20% high", "More than 20% low", "Off by more than 20% either way", "Off by more than 50% either way"], rows), "",
        "- With nothing changing in the account, a small count misses a 20% band often, and a large count almost never does. A 0.0% means a value under 0.05%, rounded: it is small, not zero.",
        "- This is chance alone. It is not a measure of any real change in the auction.",
    ])


# ---------------------------------------------------------------- 6. how many conversions for a stated precision
EPS = ["0.5", "0.2", "0.1"]           # illustrative target relative half-widths (50%, 20%, 10%)


def rel_halfwidth(n, wide=False):
    """Half the interval's length divided by n; with wide=True, the longer of the two sides divided by n."""
    lo, hi = garwood(n)
    return max(hi - n, n - lo) / n if wide else (hi - lo) / 2 / n


def smallest_n(eps, wide=False):
    """Smallest n whose exact 95% interval has relative half-width at most eps (the width falls as n rises; checked on a window)."""
    lo, hi = 1, 20000
    while lo < hi:
        mid = (lo + hi) // 2
        if rel_halfwidth(mid, wide) <= eps:
            hi = mid
        else:
            lo = mid + 1
    for k in range(lo, lo + 15):
        assert rel_halfwidth(k, wide) <= eps + 1e-12, "half-width not monotone near the answer"
    return lo


def ex_needed():
    rows = []
    for e in EPS:
        eps = float(e)
        rows.append([pct(eps, 0), math.ceil((Z / eps) ** 2), smallest_n(eps), smallest_n(eps, True)])
    return "\n".join([
        "Inputs: the relative half-widths in the first column (illustrative targets, not benchmarks). 95% confidence. The exact interval is lopsided, so \"half-width\" needs a definition: the third column uses half the interval's length ÷ n; the fourth uses the longer (upper) side ÷ n, which is the safer reading.", "",
        table(["Wanted relative half-width of the interval", "Rule (1.96 ÷ width)², rounded up", "Smallest n, half the interval's length", "Smallest n, longer side of the interval"], rows), "",
        f"- Judged on the longer side, the exact interval needs {', '.join(str(smallest_n(float(e), True) - smallest_n(float(e))) for e in EPS)} more conversions than judged on half its length, for the three widths in turn.",
        "- Google's figures for \"evaluate over at least 30 conversions (50 for Target ROAS)\" sit between the first two rows.",
    ])


# ---------------------------------------------------------------- 7. telling a real change from noise
CHANGE_N = [30, 50, 100, 500]         # conversions in each of two equal-spend periods (illustrative)


def ex_compare():
    rows = []
    for n in CHANGE_N:
        se = math.sqrt(2.0 / n)
        rows.append([n, f(se, 3), spct(math.exp(-Z * se) - 1) + " to " + spct(math.exp(Z * se) - 1), spct(math.exp(Z_POWER * se) - 1)])
    return "\n".join([
        "Inputs: n conversions in each of two periods with the same spend (illustrative input, not a benchmark); Poisson counts; the standard error of the log of the ratio of two counts is √(1/n + 1/n).", "",
        table(["Conversions in each period", "Standard error of log ratio", "Cost-per-conversion change that 95% noise would hide", "Rise in cost per conversion detectable with 80% power"], rows), "",
        "- A before-and-after gap smaller than the third column cannot be told from chance. The arithmetic treats the two counts as independent Poisson counts and ignores every other difference between the periods.",
    ])


# ---------------------------------------------------------------- 8. reaching a conversion threshold is itself chance
THRESH = [(15, [10, 15, 20, 30]), (50, [40, 50, 60, 70])]   # (threshold, illustrative expected counts)


def ex_threshold():
    rows = []
    for k, lams in THRESH:
        for lam in lams:
            rows.append([k, lam, pct(pois_ge(k, lam))])
    return "\n".join([
        "Inputs: a threshold k (15 and 50 are figures that Google's pages state for Target ROAS eligibility and for evaluation) and an expected count of conversions in the period (illustrative input, not a benchmark). Chance that a Poisson count reaches the threshold.", "",
        table(["Threshold k", "Expected conversions in the period", "Chance of reaching k"], rows), "",
        "- When the expected count equals the threshold, reaching it is a little better than a coin toss, not a certainty. Counts well above it are needed for a safe pass.",
    ])


# ---------------------------------------------------------------- 9. counts noisier than Poisson
PHI = [1, 2, 4]                       # illustrative dispersion factors, not benchmarks
PHI_N = 50


def ex_dispersion():
    rows = []
    for phi in PHI:
        rows.append([phi, pct(math.sqrt(phi / PHI_N)), "±" + pct(Z * math.sqrt(phi / PHI_N)), math.ceil(phi * (Z / 0.2) ** 2)])
    return "\n".join([
        f"Inputs: a count of {PHI_N} conversions and a dispersion factor φ (the variance is φ times the mean; φ = 1 is Poisson). The factors are illustrative input, not a benchmark.", "",
        table(["φ", "Relative spread √(φ ÷ n)", "Rough 95% half-width", "Conversions for a ±20% half-width, φ × (1.96 ÷ 0.2)²"], rows), "",
        "- If real counts are more variable than Poisson, every interval above is too narrow by a factor of √φ.",
    ])


# ---------------------------------------------------------------- 10. the module's "40 conversions a month" case
M40_N, M40_TARGET = 40, 50.0          # the module's own illustrative inputs: 40 conversions, a $50 target


def ex_module40():
    spend = M40_N * M40_TARGET
    lo, hi = garwood(M40_N)
    return "\n".join([
        f"Inputs: {M40_N} conversions in a month and a cost-per-conversion target of {usd(M40_TARGET, 0)} (the module's own illustrative numbers); spend of {usd(spend, 0)} (so the observed cost per conversion equals the target).", "",
        f"- Count noise alone: ±1.96 ÷ √{M40_N} = ±{pct(Z / math.sqrt(M40_N))}. Exact 95% interval for the expected count: {f(lo, 1)} to {f(hi, 1)}.",
        f"- The true cost per conversion that is consistent with {M40_N} conversions on that spend, found by dividing it by those limits, is from {usd(spend / hi)} to {usd(spend / lo)}.",
        "- Google's table has no row between fewer than 30 and 50 conversions, so it gives no figure for this case.",
    ])


EXAMPLES = {
    "count-noise": ex_count_noise,
    "google-vs-count": ex_google_vs_count,
    "rate": ex_rate,
    "cpa": ex_cpa,
    "miss": ex_miss,
    "needed": ex_needed,
    "compare": ex_compare,
    "threshold": ex_threshold,
    "dispersion": ex_dispersion,
    "module40": ex_module40,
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
