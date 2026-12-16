#!/usr/bin/env python3
"""Worked numbers for tiktok/maths/lift-tests.md (roadmap card T-12), Python standard library only.

    python3 -I tiktok/maths/examples/lift-tests.py --print
    python3 -I tiktok/maths/examples/lift-tests.py --selftest
    python3 -I tiktok/maths/examples/lift-tests.py --write [page]   # put the computed values into the page
    python3 -I tiktok/maths/examples/lift-tests.py --check [page]   # exit 1 if the page differs from the script

The page marks computed values as <!--c:KEY-->value<!--/c--> and computed tables as <!--table:KEY--> ... <!--/table-->.
A worked example sits between <!-- worked:ID --> and <!-- /worked:ID -->: --check also fails if a number inside one is
typed by hand.

Published inputs (TikTok pages, named beside each): 90% confidence, 80% power, 7 to 60 days. Every other input is an
illustrative round number, not a benchmark and not TikTok data. TikTok states no minimum spend figure, no minimum
conversion count and no holdout share, so none is used here.
"""
import argparse
import math
import os
import re
import sys
from statistics import NormalDist

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_PAGE = os.path.join(os.path.dirname(HERE), "lift-tests.md")
N01 = NormalDist()

# ---- published inputs (TikTok Help Center pages read 2026-12-17) ------------------------------------------------
TT_CONF = 0.90                    # split-test-results: "(90% confidence level)"
TT_POWER = 0.80                   # split-test-best-practices: budget that gives a power value of at least 80%
TT_MIN_DAYS, TT_MAX_DAYS = 7, 60  # split-test-best-practices: minimum 7 days recommended, maximum 60 days
ALPHA = round(1 - TT_CONF, 10)    # our reading of "90% confidence": significance level 10%
POWER = TT_POWER

# ---- inputs from the library's own module 10 (marked there as invented numbers) ----------------------------------
M10_IMPR, M10_CONV_A, M10_CONV_B, M10_SPEND = 40_000, 200, 230, 2_000

# ---- illustrative inputs (round numbers, not benchmarks) ---------------------------------------------------------
ILL_P = 0.005                     # conversion rate per impression in the comparison group (0.50%, as in module 10)
ILL_DAILY_IMPR = 5_000            # impressions a day in each ad group
ILL_CPA = 10                      # currency units per conversion (module 10's invented $2,000 / 200)
# lift study
LS_N, LS_H = 1_000_000, 0.10      # accounts in the study, share held out
LS_PC, LS_PT = 0.010, 0.0105      # control and test conversion rates
LS_SPEND = 10_000
# Kohavi et al. (2009), Data Mining and Knowledge Discovery 18: conversion rate 5%, detect a 5% relative change
K_P, K_R = 0.05, 0.05


# ---- formulas ----------------------------------------------------------------------------------------------------
def z(p):
    return N01.inv_cdf(p)


def z_sum(alpha=ALPHA, power=POWER, two_sided=True):
    return z(1 - alpha / 2 if two_sided else 1 - alpha) + z(power)


def se_diff(p1, n1, p2, n2):
    return math.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)


def se_equal(p, n):
    """Standard error of the difference when two groups of n each share the rate p."""
    return math.sqrt(2 * p * (1 - p) / n)


def mde_equal(p, n, alpha=ALPHA, power=POWER, two_sided=True):
    """Smallest true relative lift found with the chosen power, n per group, equal groups."""
    return z_sum(alpha, power, two_sided) * se_equal(p, n) / p


def n_equal(p, r, alpha=ALPHA, power=POWER, two_sided=True):
    """Impressions (or accounts) needed in EACH of two equal groups to find a true relative lift r."""
    return z_sum(alpha, power, two_sided) ** 2 * 2 * p * (1 - p) / (p * r) ** 2


def n_equal_sep(p, r, alpha=ALPHA, power=POWER, two_sided=True):
    """Same as n_equal, but with the variance of each group at its own rate (p and p(1 + r))."""
    q = p * (1 + r)
    return z_sum(alpha, power, two_sided) ** 2 * (p * (1 - p) + q * (1 - q)) / (p * r) ** 2


def pooled_z(xa, na, xb, nb):
    p = (xa + xb) / (na + nb)
    return (xb / nb - xa / na) / math.sqrt(p * (1 - p) * (1 / na + 1 / nb))


def power_equal(p, r, n, alpha=ALPHA):
    shift = p * r / se_equal(p, n)
    crit = z(1 - alpha / 2)
    return N01.cdf(shift - crit) + N01.cdf(-shift - crit)


def se_common(p, n, h):
    """Standard error when n accounts are split with share h held out and both groups share the rate p."""
    return math.sqrt(p * (1 - p) / (n * h * (1 - h)))


def mde_rel(p, n, h, alpha=ALPHA, power=POWER, two_sided=True):
    return z_sum(alpha, power, two_sided) * se_common(p, n, h) / p


def n_total(p, r, h, alpha=ALPHA, power=POWER, two_sided=True):
    return z_sum(alpha, power, two_sided) ** 2 * p * (1 - p) / (h * (1 - h) * (p * r) ** 2)


# ---- formatting --------------------------------------------------------------------------------------------------
def num(x, d=0):
    return f"{x:,.{d}f}".replace("-", "−")


def pct(x, d=1):
    return f"{100 * x:.{d}f}%".replace("-", "−")


def spct(x, d=1):
    s = pct(x, d)
    return s if s.startswith("−") else "+" + s


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(out)


def compute():
    V, T = {}, {}

    # published figures
    V.update(tt_conf=pct(TT_CONF, 0), tt_power=pct(TT_POWER, 0), tt_min=num(TT_MIN_DAYS), tt_max=num(TT_MAX_DAYS),
             alpha=pct(ALPHA, 0), power=pct(POWER, 0), za=num(z(1 - ALPHA / 2), 3), zb=num(z(POWER), 3),
             zsum=num(z_sum(), 3), za1=num(z(1 - ALPHA), 3), zsum1=num(z_sum(two_sided=False), 3),
             z95=num(z(0.975), 2), z90=num(z(0.95), 3))

    # Example 1: module 10's two campaigns
    pa, pb = M10_CONV_A / M10_IMPR, M10_CONV_B / M10_IMPR
    delta = pb - pa
    se = se_diff(pb, M10_IMPR, pa, M10_IMPR)
    zz = delta / se
    p2 = 2 * (1 - N01.cdf(zz))
    z90 = z(0.95)
    V.update(m_impr=num(M10_IMPR), m_ca=num(M10_CONV_A), m_cb=num(M10_CONV_B), m_pa=pct(pa, 3), m_pb=pct(pb, 3),
             m_lift=pct(delta / pa, 0), m_delta=num(100 * delta, 3), m_se=num(100 * se, 3), m_z=num(zz, 2),
             m_p2=pct(p2, 1), m_p1=pct(p2 / 2, 1),
             m_lo=spct((delta - z90 * se) / pa), m_hi=spct((delta + z90 * se) / pa),
             m_cpa_a=num(M10_SPEND / M10_CONV_A, 2), m_cpa_b=num(M10_SPEND / M10_CONV_B, 2))

    # Example 2: what that design could see, and what the lift would need
    V.update(p_ill=pct(ILL_P, 2), mde40=pct(mde_equal(ILL_P, M10_IMPR), 1),
             pow15=pct(power_equal(ILL_P, delta / pa, M10_IMPR), 0),
             n15=num(n_equal(ILL_P, delta / pa)), c15=num(n_equal(ILL_P, delta / pa) * ILL_P),
             x15=num(n_equal(ILL_P, delta / pa) / M10_IMPR, 1),
             spend15=num(2 * n_equal(ILL_P, delta / pa) * ILL_P * ILL_CPA), cpa=num(ILL_CPA))

    # tables: smallest detectable lift and size needed
    sizes, rates = (10_000, 40_000, 160_000, 640_000), (0.005, 0.01, 0.02)
    T["mde"] = table(["Impressions in each ad group"] + [f"Rate {pct(p, 1)}" for p in rates],
                     [[num(n)] + [pct(mde_equal(p, n), 1) for p in rates] for n in sizes])
    lifts = (0.30, 0.20, 0.10, 0.05)
    T["need"] = table(["True lift to detect"] + [f"Per group, rate {pct(p, 1)}" for p in rates]
                      + [f"Conversions per group (rate {pct(ILL_P, 1)})"],
                      [[pct(r, 0)] + [num(n_equal(p, r)) for p in rates] + [num(n_equal(ILL_P, r) * ILL_P)]
                       for r in lifts])
    levels = (("90% confidence, two-sided (our base case)", ALPHA, True), ("90% confidence, one-sided", ALPHA, False),
              ("95% confidence, two-sided (textbook habit)", 0.05, True))
    T["levels"] = table(["Reading of the test", "Multiplier at 80% power", "Per group, 20% lift",
                         "Multiplier at 90% power", "Per group, 20% lift, 90% power"],
                        [[lab, num(z_sum(a, 0.8, two), 2), num(n_equal(ILL_P, 0.20, a, 0.8, two)),
                          num(z_sum(a, 0.9, two), 2), num(n_equal(ILL_P, 0.20, a, 0.9, two))]
                         for lab, a, two in levels])
    zp1 = pooled_z(M10_CONV_A, M10_IMPR, M10_CONV_B, M10_IMPR)
    zp2 = pooled_z(round(LS_N * LS_H * LS_PC), round(LS_N * LS_H), round(LS_N * (1 - LS_H) * LS_PT), round(LS_N * (1 - LS_H)))
    V.update(k_conf=pct(0.95, 0), k_pow=pct(0.80, 0))
    V.update(m_zpool=num(zp1, 2), ls_zpool=num(zp2, 2), ls_p2pool=pct(2 * (1 - N01.cdf(zp2)), 1))
    V.update(n15_sep=num(n_equal_sep(ILL_P, delta / pa)),
             sep_lo=pct(n_equal_sep(ILL_P, 0.05) / n_equal(ILL_P, 0.05) - 1, 0),
             sep_mid=pct(n_equal_sep(ILL_P, 0.15) / n_equal(ILL_P, 0.15) - 1, 0),
             sep_hi=pct(n_equal_sep(ILL_P, 0.30) / n_equal(ILL_P, 0.30) - 1, 0),
             sep_big=pct(n_equal_sep(0.02, 0.50) / n_equal(0.02, 0.50) - 1, 0))
    V.update(halve=num(n_equal(ILL_P, 0.10) / n_equal(ILL_P, 0.20), 0), lift_ill=pct(0.20, 0))

    # Example 3: days and budget
    perday_conv = ILL_DAILY_IMPR * ILL_P
    rows = []
    for r in (0.30, 0.20, 0.15, 0.10):
        n = n_equal(ILL_P, r)
        days = math.ceil(n / ILL_DAILY_IMPR)
        status = ("under 7: run 7" if days < TT_MIN_DAYS else
                  "over 60: out of reach" if days > TT_MAX_DAYS else "inside 7 to 60")
        rows.append([pct(r, 0), num(n), num(days), status, num(n * ILL_P), num(2 * n * ILL_P * ILL_CPA)])
    T["days"] = table(["True lift to detect", "Impressions per group", "Days at the illustrative rate",
                       "Against TikTok's 7 to 60", "Conversions per group", "Spend, both groups"], rows)
    T["window"] = table(["Run length", "Impressions per group", "Smallest detectable lift"],
                        [[f"{d} days", num(d * ILL_DAILY_IMPR), pct(mde_equal(ILL_P, d * ILL_DAILY_IMPR), 1)]
                         for d in (TT_MIN_DAYS, 14, 28, TT_MAX_DAYS)])
    V.update(daily_impr=num(ILL_DAILY_IMPR), daily_conv=num(perday_conv, 1))

    # Example 4: Kohavi's published example
    exact = 2 * z_sum(0.05, 0.80) ** 2 * K_P * (1 - K_P) / (K_P * K_R) ** 2
    rule = 16 * K_P * (1 - K_P) / (K_P * K_R) ** 2
    V.update(k_p=pct(K_P, 0), k_r=pct(K_R, 0), k_rule=num(rule), k_exact=num(exact),
             k_ours=num(n_equal(K_P, K_R, 0.05, 0.80)), k_const=num(2 * z_sum(0.05, 0.80) ** 2, 2))

    # Example 5: a lift study read
    nc, nt = round(LS_N * LS_H), round(LS_N * (1 - LS_H))
    xc, xt = round(nc * LS_PC), round(nt * LS_PT)
    base = xc * nt / nc
    inc = xt - base
    d2 = LS_PT - LS_PC
    se2 = se_diff(LS_PT, nt, LS_PC, nc)
    z2 = d2 / se2
    V.update(ls_n=num(LS_N), ls_h=pct(LS_H, 0), ls_pc=pct(LS_PC, 2), ls_pt=pct(LS_PT, 2), ls_nt=num(nt), ls_nc=num(nc),
             ls_xt=num(xt), ls_xc=num(xc), ls_ratio=num(nt / nc), ls_base=num(base), ls_inc=num(inc),
             ls_lift=pct(inc / base, 1), ls_se=num(100 * se2, 3), ls_z=num(z2, 2),
             ls_lo=num((d2 - z90 * se2) * nt), ls_hi=num((d2 + z90 * se2) * nt),
             ls_p2=pct(2 * (1 - N01.cdf(z2)), 1), ls_p1=pct(1 - N01.cdf(z2), 1),
             ls_spend=num(LS_SPEND), ls_cpic=num(LS_SPEND / inc, 2), ls_total=num(xt + xc),
             ls_mde=pct(mde_rel(LS_PC, LS_N, LS_H), 1), ls_power=pct(power_equal_h(LS_PC, LS_PT / LS_PC - 1, LS_N, LS_H), 0),
             ls_need=num(n_total(LS_PC, LS_PT / LS_PC - 1, LS_H)), ls_r=pct(LS_PT / LS_PC - 1, 0))
    totals = (500, 1_000, 5_000, 10_000, 50_000)
    T["floor"] = table(["Conversions in the whole study (both groups)", "Smallest detectable lift, 10% held out",
                        "Same, 50% held out"],
                       [[num(c), pct(mde_rel(LS_PC, c / LS_PC, 0.10), 1), pct(mde_rel(LS_PC, c / LS_PC, 0.50), 1)]
                        for c in totals])
    T["holdout"] = table(["Held out", "1 ÷ (h(1 − h))", "Accounts needed against a 50/50 split",
                          "Smallest detectable lift against 50/50"],
                         [[pct(h, 0), num(1 / (h * (1 - h)), 2), num(1 / (4 * h * (1 - h)), 2) + "×",
                           num(math.sqrt(1 / (4 * h * (1 - h))), 2) + "×"] for h in (0.10, 0.20, 0.30, 0.50)])
    V.update(dil_half=num(1 / 0.5 ** 2, 0), dil_quarter=num(1 / 0.25 ** 2, 0), e_half=pct(0.5, 0), e_quarter=pct(0.25, 0))
    return V, T


def power_equal_h(p, r, n, h, alpha=ALPHA):
    shift = p * r / se_common(p, n, h)
    crit = z(1 - alpha / 2)
    return N01.cdf(shift - crit) + N01.cdf(-shift - crit)


# ---- page filling and checking -----------------------------------------------------------------------------------
INLINE = re.compile(r"<!--c:([a-z0-9_]+)-->(.*?)<!--/c-->", re.S)
BLOCK = re.compile(r"(<!--table:([a-z0-9_]+)-->\n)((?:(?!<!--/?table).)*?)(\n<!--/table-->)", re.S)
WORKED = re.compile(r"<!-- worked:([a-z0-9-]+) -->(.*?)<!-- /worked:\1 -->", re.S)
NUMBER = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?%?")


def fill(text, V, T):
    text = INLINE.sub(lambda m: f"<!--c:{m.group(1)}-->{V[m.group(1)]}<!--/c-->", text)
    return BLOCK.sub(lambda m: m.group(1) + T[m.group(2)] + m.group(4), text)


def audit_untyped(text):
    """Numbers typed by hand inside a worked example (F numbers, labels, section numbers and links aside)."""
    bad, blocks = [], 0
    for m in WORKED.finditer(text):
        blocks += 1
        s = INLINE.sub("", m.group(2))
        s = BLOCK.sub("", s)
        s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
        s = re.sub(r"`[^`]*`", "", s)
        s = re.sub(r"\]\([^)]*\)", "]", s)
        s = re.sub(r"\bF\d+(?:[–-]F?\d+)?\b", "", s)
        s = re.sub(r"\b(?:Example|Step|Table|Cell|Study)s?\s+\d+\b", "", s)
        for line in s.splitlines():
            bad.extend((tok, line.strip()[:100]) for tok in NUMBER.findall(line))
    return bad, blocks


def selftest():
    """Compare with published check values and with independent routes."""
    ok = True

    def eq(name, got, want, tol):
        nonlocal ok
        good = abs(got - want) <= tol
        ok &= good
        print(f"{'ok  ' if good else 'FAIL'} {name}: got {got:.6g}, want {want:.6g}")
    eq("normal 97.5% quantile", z(0.975), 1.959964, 1e-6)
    eq("z for 80% power (Duflo et al.: 0.84)", z(0.80), 0.84, 0.005)
    # OpenIntro 7.4: standard deviation 12, difference 3, 80% power, 5% two-sided: 251 per group
    eq("OpenIntro 7.4, per group", math.ceil(z_sum(0.05, 0.80) ** 2 * (12 ** 2 + 12 ** 2) / 3 ** 2), 251, 1)
    eq("Kohavi 16", 2 * z_sum(0.05, 0.80) ** 2, 16, 0.4)
    eq("Kohavi 21", 2 * z_sum(0.05, 0.90) ** 2, 21, 0.05)
    eq("99/1 against 50/50", n_total(0.05, 0.05, 0.01) / n_total(0.05, 0.05, 0.5), 25, 0.3)
    # the size gives back the power it was computed for
    for r_ in (0.30, 0.10):
        eq(f"power at the computed size, lift {r_}", power_equal(ILL_P, r_, n_equal(ILL_P, r_)), POWER, 1e-3)
    eq("MDE and size are inverses", mde_equal(ILL_P, n_equal(ILL_P, 0.07)), 0.07, 1e-12)
    # equal groups: n per group from the split formula equals half of n_total at h = 0.5
    eq("equal groups against h = 0.5", n_equal(ILL_P, 0.2), n_total(ILL_P, 0.2, 0.5) / 2, 1e-6)
    eq("standard error forms", se_common(0.01, 1e6, 0.1), se_diff(0.01, 9e5, 0.01, 1e5), 1e-15)
    # unpooled and pooled z agree to two decimals in both examples
    eq("pooled z, Example 1", round(pooled_z(M10_CONV_A, M10_IMPR, M10_CONV_B, M10_IMPR), 2), 1.45, 1e-9)
    eq("pooled z, lift study", round(pooled_z(1000, 100_000, 9450, 900_000), 2), 1.50, 0.03)
    eq("TikTok confidence 90% is alpha 10%", ALPHA, 0.10, 1e-12)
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
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        new = fill(text, V, T)
        if new != text:
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(new)
            print(f"wrote {path}")
        else:
            print("page already up to date")
    if o.check:
        if not selftest():
            rc = 1
        with open(os.path.abspath(o.check), encoding="utf-8") as fh:
            text = fh.read()
        inline = [m.group(1) for m in INLINE.finditer(text)]
        blocks = [m.group(2) for m in BLOCK.finditer(text)]
        missing = sorted({k for k in inline if k not in V} | {k for k in blocks if k not in T})
        if missing:
            print("page uses keys the script does not compute:", ", ".join(missing))
            rc = 1
        else:
            new = fill(text, V, T)
            if new != text:
                shown = 0
                for i, (x, y) in enumerate(zip(text.splitlines(), new.splitlines()), 1):
                    if x != y:
                        print(f"line {i}: page differs from the script\n  page:   {x[:160]}\n  script: {y[:160]}")
                        shown += 1
                        if shown >= 10:
                            break
                rc = 1
        bad, n_worked = audit_untyped(text)
        for tok, line in bad:
            print(f"worked example: number '{tok}' is typed by hand, not computed: {line}")
        if bad:
            rc = 1
        if not inline or not n_worked:
            print("page holds no computed values or no worked example")
            rc = 1
        if rc == 0:
            print(f"check passed: {len(inline)} computed values and {len(blocks)} tables match the script; "
                  f"{n_worked} worked examples hold no hand-typed number")
    return rc


if __name__ == "__main__":
    sys.exit(main())
