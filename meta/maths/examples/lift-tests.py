#!/usr/bin/env python3
"""Worked numbers for meta/maths/lift-tests.md (roadmap card M-08), Python standard library only.

    python3 -I meta/maths/examples/lift-tests.py --print
    python3 -I meta/maths/examples/lift-tests.py --selftest
    python3 -I meta/maths/examples/lift-tests.py --write [page]   # put the computed values into the page
    python3 -I meta/maths/examples/lift-tests.py --check [page]   # exit 1 if the page differs from the script

The page marks computed values as <!--c:KEY-->value<!--/c--> and computed tables as <!--table:KEY--> ... <!--/table-->.
A worked example sits between <!-- worked:ID --> and <!-- /worked:ID -->: --check also fails if a number inside one is
typed by hand.

Every input below is either published (the source is named beside it) or an illustrative round number that is not a
benchmark. Nothing here is a typical value.
"""
import argparse
import itertools
import math
import os
import re
import sys
from statistics import NormalDist

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_PAGE = os.path.join(os.path.dirname(HERE), "lift-tests.md")
N01 = NormalDist()

# ---- published inputs ----------------------------------------------------------------------------------------
# Meta Help 195993201043619, "View and understand holdout test results": the page's own example
HOLD_TEST, HOLD_CONTROL = 5000, 2000
HOLD_CONTROL_SHARE_OF_TEST = 0.10          # single-cell holdout test: control is 10% of the test group's size
# Meta Help 4264682973751516, "Best practices to set up a conversion lift test": sample two-cell study
CELL1 = dict(exposed=55900, unexposed=52000, lift=3900, cost=12.04, win=95)
CELL2 = dict(exposed=51900, unexposed=51800, lift=100, cost=56.70)
BP_SPEND, BP_HOLDOUT, BP_CONVERSIONS = 10000, 0.10, 500
# Meta Help 1598740610886911, "How to set up a Conversion Lift test"
SETUP_BUDGET, SETUP_DAYS = 5000, 28
META_POWER, META_CONF = 0.80, 0.90         # Meta Help 539248850228923 / 239549606692303
# Gordon, Zettelmeyer, Bhargava, Chapsky (2019), Study 4 (conversion rates scaled by a constant in the paper)
G_USERS, G_TEST_SHARE = 25.5e6, 0.70
G_RT, G_RC, G_EXPOSED, G_RE = 0.045, 0.033, 0.37, 0.079      # rates in per cent; exposed share of the test group
G_PRINT_ITT_LIFT, G_PRINT_ATT_LIFT = 0.38, 0.73             # as the paper prints them
# Gordon, Moakler, Zettelmeyer, "Close Enough?": median Cohen's d of 663 Facebook experiments, by funnel stage
CE_D = (("lower-funnel", 0.0036), ("middle-funnel", 0.0127), ("upper-funnel", 0.0279))
# Kohavi et al. (2009): conversion rate 5%, detect a 5% relative change
K_P, K_R = 0.05, 0.05

# ---- illustrative inputs (round numbers, not benchmarks) -----------------------------------------------------
ILL_N, ILL_H = 1_000_000, 0.10             # accounts in the test, share held out
ILL_PC, ILL_PT = 0.010, 0.0105             # control and test conversion rates
ALPHA, POWER = 0.10, META_POWER            # 10% two-sided: the level at which a 90% interval excludes zero
ILL_DAILY = 200                            # conversions a day in the whole audience, before any lift
# geo example: weekly sales, thousands; 6 weeks before the campaign, then 2 weeks of the test
GEO_A = [100, 110, 90, 120, 105, 95, 115, 105]
GEO_B = [200, 190, 210, 205, 215, 180, 195, 200]
GEO_TEST = [130, 133, 127, 143, 137, 118, 155, 147]
GEO_PRE = 6
GEO_ALPHA = 0.10                           # GeoLift's default
FAKE_EFFECTS = (0.05, 0.10, 0.15)          # injected into the last 2 pre-weeks
ILL_CPIC = 20                              # cost per incremental unit of sales (thousands), currency units


# ---- formulas ------------------------------------------------------------------------------------------------
def z(p):
    return N01.inv_cdf(p)


def z_sum(alpha=ALPHA, power=POWER, two_sided=True):
    return z(1 - alpha / 2 if two_sided else 1 - alpha) + z(power)


def se_diff(p1, n1, p2, n2):
    return math.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)


def se_common(p, n, h):
    """Standard error of the difference when both groups share the rate p; n accounts, share h held out."""
    return math.sqrt(p * (1 - p) / (n * h * (1 - h)))


def mde_rel(p, n, h, alpha=ALPHA, power=POWER, two_sided=True):
    return z_sum(alpha, power, two_sided) * se_common(p, n, h) / p


def n_total(p, r, h, alpha=ALPHA, power=POWER, two_sided=True):
    return z_sum(alpha, power, two_sided) ** 2 * p * (1 - p) / (h * (1 - h) * (p * r) ** 2)


def power_of(p, r, n, h, alpha=ALPHA):
    """Chance that the two-sided test is significant when the true relative lift is r (common-rate spread)."""
    shift = p * r / se_common(p, n, h)
    crit = z(1 - alpha / 2)
    return N01.cdf(shift - crit) + N01.cdf(-shift - crit)


def fit_weight(y, a, b):
    """Weight w on donor a (1 - w on donor b), between 0 and 1, that brings the blend closest to y by least squares.
    All three series are already measured from their own means."""
    num_ = sum((yt - bt) * (at - bt) for yt, at, bt in zip(y, a, b))
    den = sum((at - bt) ** 2 for at, bt in zip(a, b))
    return min(1.0, max(0.0, num_ / den))


def mean(xs):
    return sum(xs) / len(xs)


def synth(test, a, b, fit_periods):
    """Synthetic control with unit fixed effects: weights fitted on the periods listed in fit_periods, each series
    measured from its own mean over those periods. Returns (w, predicted series for every period)."""
    mt, ma, mb = (mean([s[i] for i in fit_periods]) for s in (test, a, b))
    w = fit_weight([test[i] - mt for i in fit_periods], [a[i] - ma for i in fit_periods],
                   [b[i] - mb for i in fit_periods])
    return w, [mt + w * (a[i] - ma) + (1 - w) * (b[i] - mb) for i in range(len(test))]


def conformal(test, a, b, post):
    """Two-sided conformal p-values under 'no effect': refit on all periods, take residuals, and compare the sum of
    absolute residuals in the post periods with (a) every choice of that many periods and (b) every cyclic shift."""
    t = len(test)
    _, pred = synth(test, a, b, range(t))
    u = [test[i] - pred[i] for i in range(t)]
    obs = sum(abs(u[i]) for i in post)
    combos = list(itertools.combinations(range(t), len(post)))
    n_ge = sum(sum(abs(u[i]) for i in c) >= obs - 1e-9 for c in combos)
    shifts = [sum(abs(u[(i + k) % t]) for i in post) for k in range(t)]
    s_ge = sum(s >= obs - 1e-9 for s in shifts)
    return dict(u=u, obs=obs, p_all=n_ge / len(combos), n_all=len(combos), n_all_ge=n_ge,
                p_shift=s_ge / t, n_shift=t, n_shift_ge=s_ge)


# ---- formatting ----------------------------------------------------------------------------------------------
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

    # Meta's own holdout example
    lift = HOLD_TEST - HOLD_CONTROL
    V.update(hold_test=num(HOLD_TEST), hold_control=num(HOLD_CONTROL), hold_lift=num(lift),
             hold_pct=pct(lift / HOLD_CONTROL, 0), hold_share=pct(lift / HOLD_TEST, 0),
             hold_ctrl_size=pct(HOLD_CONTROL_SHARE_OF_TEST, 0), hold_scale=num(1 / HOLD_CONTROL_SHARE_OF_TEST),
             hold_raw=num(HOLD_CONTROL * HOLD_CONTROL_SHARE_OF_TEST))

    # Meta's two-cell sample
    rows = []
    for name, c in (("Cell 1", CELL1), ("Cell 2", CELL2)):
        assert c["exposed"] - c["unexposed"] == c["lift"]
        rows.append([name, num(c["exposed"]), num(c["unexposed"]), num(c["lift"]), pct(c["lift"] / c["unexposed"], 2),
                     f"USD {c['cost']:.2f}", f"USD {num(c['cost'] * c['lift'])}"])
    T["cells"] = table(["Cell (Meta's sample)", "Exposed", "Not exposed", "Conversion lift", "Lift ÷ not exposed (ours)",
                        "Cost per conversion lift", "Spend this implies (ours)"], rows)
    V.update(cell_win=num(CELL1["win"]) + "%", cell_cost_ratio=num(CELL2["cost"] / CELL1["cost"], 1),
             cell_spend_ratio=num(CELL1["cost"] * CELL1["lift"] / (CELL2["cost"] * CELL2["lift"]), 1))

    # Illustrative test: counts, lift, uncertainty
    nc, nt = round(ILL_N * ILL_H), round(ILL_N * (1 - ILL_H))
    xc, xt = round(nc * ILL_PC), round(nt * ILL_PT)
    base = xc * nt / nc
    inc = xt - base
    delta = ILL_PT - ILL_PC
    se = se_diff(ILL_PT, nt, ILL_PC, nc)
    zz = delta / se
    z95, z90 = z(0.975), z(0.95)
    V.update(ill_n=num(ILL_N), ill_h=pct(ILL_H, 0), ill_nt=num(nt), ill_nc=num(nc), ill_xt=num(xt), ill_xc=num(xc),
             ill_pt=pct(ILL_PT, 2), ill_pc=pct(ILL_PC, 2), ill_ratio=num(nt / nc), ill_base=num(base),
             ill_inc=num(inc), ill_lift=pct(inc / base, 1), ill_share=pct(inc / xt, 1),
             ill_total=num(xt + xc), ill_delta=num(100 * delta, 2), ill_se=num(100 * se, 3), ill_z=num(zz, 2),
             z95=num(z95, 2), z90=num(z90, 3), ci95=pct(0.95, 0), ci90=pct(0.90, 0))
    for tag, zc in (("95", z95), ("90", z90)):
        lo, hi = delta - zc * se, delta + zc * se
        V[f"ill_lo{tag}"] = num(lo * nt)
        V[f"ill_hi{tag}"] = num(hi * nt)
        V[f"ill_llo{tag}"] = spct(lo / ILL_PC)
        V[f"ill_lhi{tag}"] = spct(hi / ILL_PC)
    prob = N01.cdf(zz)
    V.update(ill_prob=pct(prob, 1), ill_p1=pct(1 - prob, 1), ill_p2=pct(2 * (1 - prob), 1),
             meta_conf=pct(META_CONF, 0), thr_prob=num(z(META_CONF), 2), thr_int=num(z(0.95), 3),
             thr_int_prob=pct(N01.cdf(z(0.95)), 0))
    cpic_spend = SETUP_BUDGET * 2
    V.update(ill_spend=num(cpic_spend), ill_cpic=num(cpic_spend / inc, 2),
             ill_cpic_lo=num(cpic_spend / ((delta + z90 * se) * nt), 2), ill_cpr=num(cpic_spend / xt, 2))

    # power and MDE
    V.update(alpha=pct(ALPHA, 0), power=pct(POWER, 0), zsum=num(z_sum(), 3), za=num(z(1 - ALPHA / 2), 3),
             zb=num(z(POWER), 3), ill_mde=pct(mde_rel(ILL_PC, ILL_N, ILL_H), 1),
             ill_power=pct(power_of(ILL_PC, ILL_PT / ILL_PC - 1, ILL_N, ILL_H), 0),
             ill_need=num(n_total(ILL_PC, ILL_PT / ILL_PC - 1, ILL_H)), ill_r=pct(ILL_PT / ILL_PC - 1, 0))
    sizes, holds = (250_000, 1_000_000, 4_000_000), (0.10, 0.20, 0.50)
    T["mde"] = table(["Accounts in the test"] + [f"Held out {pct(h, 0)}" for h in holds],
                     [[num(n)] + [pct(mde_rel(ILL_PC, n, h), 1) for h in holds] for n in sizes])
    lifts, rates = (0.20, 0.10, 0.05, 0.02), (0.005, 0.01, 0.02)
    T["need"] = table(["True lift to detect"] + [f"Accounts, control rate {pct(p, 1)}" for p in rates]
                      + [f"Control-group conversions (rate {pct(ILL_PC, 0)})"],
                      [[pct(r, 0)] + [num(n_total(p, r, ILL_H)) for p in rates]
                       + [num(n_total(ILL_PC, r, ILL_H) * ILL_H * ILL_PC)] for r in lifts])
    V.update(need_10=num(n_total(ILL_PC, 0.10, ILL_H)), need_5=num(n_total(ILL_PC, 0.05, ILL_H)),
             halve=num(n_total(ILL_PC, 0.05, ILL_H) / n_total(ILL_PC, 0.10, ILL_H), 0))
    levels = (("5% two-sided (textbook habit)", 0.05, True), ("10% two-sided (our base case)", 0.10, True),
              ("10% one-sided", 0.10, False))
    T["levels"] = table(["Significance level", "Multiplier at 80% power", "Accounts needed, 80% power",
                         "Multiplier at 90% power", "Accounts needed, 90% power"],
                        [[lab, num(z_sum(a, 0.8, two), 2), num(n_total(ILL_PC, 0.05, ILL_H, a, 0.8, two)),
                          num(z_sum(a, 0.9, two), 2), num(n_total(ILL_PC, 0.05, ILL_H, a, 0.9, two))]
                         for lab, a, two in levels])
    T["holdout"] = table(["Held out", "1 ÷ (h(1 − h))", "Accounts needed against a 50/50 split", "Smallest detectable lift against 50/50"],
                         [[pct(h, 0), num(1 / (h * (1 - h)), 2), num(1 / (4 * h * (1 - h)), 2) + "×",
                           num(math.sqrt(1 / (4 * h * (1 - h))), 2) + "×"] for h in (0.10, 0.20, 0.30, 0.50)])

    # Meta's "more than 500 conversions, 10% holdout": what lift is detectable
    totals = (BP_CONVERSIONS, 1000, 5000, 10000, 50000)
    T["floor"] = table(["Conversions in the whole test (both groups)", f"Smallest detectable lift, {pct(BP_HOLDOUT, 0)} held out",
                        "Same, 50% held out"],
                       [[num(c), pct(mde_rel(ILL_PC, c / ILL_PC, BP_HOLDOUT), 1), pct(mde_rel(ILL_PC, c / ILL_PC, 0.5), 1)]
                        for c in totals])
    V.update(bp_spend=num(BP_SPEND), bp_h=pct(BP_HOLDOUT, 0), bp_conv=num(BP_CONVERSIONS),
             bp_mde=pct(mde_rel(ILL_PC, BP_CONVERSIONS / ILL_PC, BP_HOLDOUT), 0),
             bp_ctrl=num(BP_CONVERSIONS * BP_HOLDOUT), rate_ill=pct(ILL_PC, 0))

    # Kohavi's published example
    exact = 2 * z_sum(0.05, 0.80) ** 2 * K_P * (1 - K_P) / (K_P * K_R) ** 2
    rule = 16 * K_P * (1 - K_P) / (K_P * K_R) ** 2
    V.update(k_p=pct(K_P, 0), k_r=pct(K_R, 0), k_rule=num(rule), k_exact=num(exact),
             k_ours=num(n_total(K_P, K_R, 0.5, 0.05, 0.80) / 2), k_const=num(2 * z_sum(0.05, 0.80) ** 2, 1))

    # effect sizes measured in 663 Facebook experiments
    T["cohen"] = table(["Outcome (Meta co-authored study)", "Median effect size d",
                        "Accounts per group, 95% confidence and 80% power (16 ÷ d²)"],
                       [[name, f"{d:.4f}", num(16 / d ** 2)] for name, d in CE_D])
    V.update(ce_low_n=num(16 / CE_D[0][1] ** 2 / 1e6, 1) + " million")

    # Gordon et al. Study 4
    itt = G_RT - G_RC
    att = itt / G_EXPOSED
    V.update(g_users=num(G_USERS / 1e6, 1) + " million", g_tshare=pct(G_TEST_SHARE, 0), g_cshare=pct(1 - G_TEST_SHARE, 0),
             g_rt=f"{G_RT:.3f}%", g_rc=f"{G_RC:.3f}%", g_exp=pct(G_EXPOSED, 0), g_re=f"{G_RE:.3f}%",
             g_itt=f"{itt:.3f}", g_itt_lift=pct(itt / G_RC, 0), g_att=f"{att:.3f}",
             g_att_lift=pct(att / (G_RE - att), 0), g_print_itt=pct(G_PRINT_ITT_LIFT, 0),
             g_print_att=pct(G_PRINT_ATT_LIFT, 0), g_base_exp=f"{G_RE - att:.3f}%",
             dil_whole=num(1 / G_EXPOSED ** 2, 1), dil_ghost=num(1 / G_EXPOSED, 1))

    # duration
    zs2 = z_sum() ** 2
    rows = []
    for r in (0.20, 0.10, 0.05):
        total = zs2 * (1 - ILL_PC) / (ILL_H * (1 - ILL_H) * r ** 2)
        days = math.ceil(total / ILL_DAILY)
        rows.append([pct(r, 0), num(total), num(total * ILL_H), num(days), num(max(days, SETUP_DAYS))])
    T["days"] = table(["True lift to detect", "Conversions needed, both groups", "of which in the control group",
                       "Days at the illustrative rate", "Days to plan, not under Meta's 28"], rows)
    V.update(daily=num(ILL_DAILY), daily_ctrl=num(ILL_DAILY * ILL_H), setup_days=num(SETUP_DAYS),
             setup_budget=num(SETUP_BUDGET))

    # geo example
    pre, post = range(GEO_PRE), range(GEO_PRE, len(GEO_TEST))
    w, pred = synth(GEO_TEST, GEO_A, GEO_B, pre)
    rows = []
    for i in range(len(GEO_TEST)):
        gap = GEO_TEST[i] - pred[i]
        rows.append([f"{i + 1}{' (test)' if i in post else ''}", num(GEO_A[i]), num(GEO_B[i]), num(GEO_TEST[i]),
                     num(pred[i], 1), num(gap, 1)])
    T["geo"] = table(["Week", "Region A", "Region B", "Test region", "Synthetic control", "Gap"], rows)
    actual = sum(GEO_TEST[i] for i in post)
    cf = sum(pred[i] for i in post)
    V.update(geo_w=num(w, 2), geo_w2=num(1 - w, 2), geo_actual=num(actual), geo_cf=num(cf, 1),
             geo_inc=num(actual - cf, 1), geo_att=num((actual - cf) / len(post), 1), geo_lift=pct(actual / cf - 1, 1),
             geo_pre=num(GEO_PRE), geo_post=num(len(post)), geo_t=num(len(GEO_TEST)))
    c = conformal(GEO_TEST, GEO_A, GEO_B, list(post))
    V.update(geo_s=num(c["obs"], 1), geo_pall=pct(c["p_all"], 1), geo_nall=num(c["n_all"]), geo_nallge=num(c["n_all_ge"]),
             geo_pshift=pct(c["p_shift"], 1), geo_nshift=num(c["n_shift"]), geo_nshiftge=num(c["n_shift_ge"]),
             geo_floor=pct(1 / c["n_shift"], 1), geo_alpha=pct(GEO_ALPHA, 0),
             geo_resid=", ".join(num(x, 1) for x in c["u"]))

    # GeoLift-style power run on the pre-period: fake an effect in the last two pre-weeks
    fake = [GEO_PRE - 2, GEO_PRE - 1]
    rows, mde_found = [], None
    for es in FAKE_EFFECTS:
        bumped = [GEO_TEST[i] * (1 + es) if i in fake else GEO_TEST[i] for i in range(GEO_PRE)]
        a_, b_ = GEO_A[:GEO_PRE], GEO_B[:GEO_PRE]
        _, pred_f = synth(bumped, a_, b_, range(GEO_PRE - 2))
        detected = sum(bumped[i] for i in fake) / sum(pred_f[i] for i in fake) - 1
        p = conformal(bumped, a_, b_, fake)["p_all"]
        ok = p < GEO_ALPHA
        if ok and mde_found is None:
            mde_found = es
        invest = ILL_CPIC * sum(GEO_TEST[i] for i in fake) * es
        rows.append([pct(es, 0), spct(detected), pct(p, 1), "yes" if ok else "no", num(invest)])
    assert mde_found is not None
    T["fake"] = table(["Fake effect injected", "Lift the model reports", "p-value", f"Significant at {pct(GEO_ALPHA, 0)}?",
                       "Investment GeoLift would print"], rows)
    V.update(fake_mde=pct(mde_found, 0), cpic=num(ILL_CPIC), fake_pairs=num(math.comb(GEO_PRE, 2)))
    return V, T


# ---- page filling and checking -------------------------------------------------------------------------------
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
    # Duflo, Glennerster, Kremer: t for 80% power is 0.84
    eq("z for 80% power", z(0.80), 0.84, 0.005)
    # OpenIntro 7.4 example: standard deviation 12, difference 3, 80% power, 5% two-sided: 251 per group
    eq("OpenIntro 7.4, per group", math.ceil(z_sum(0.05, 0.80) ** 2 * (12 ** 2 + 12 ** 2) / 3 ** 2), 251, 1)
    # Kohavi et al.: 16 and 21 are rounded values of 2(z_a + z_b)^2 at 80% and 90% power
    eq("Kohavi 16", 2 * z_sum(0.05, 0.80) ** 2, 16, 0.4)
    eq("Kohavi 21", 2 * z_sum(0.05, 0.90) ** 2, 21, 0.05)
    # Kohavi's running-time factor 1/(4p(1-p)) is the ratio of our sample sizes
    eq("99/1 against 50/50", n_total(0.05, 0.05, 0.01) / n_total(0.05, 0.05, 0.5), 25, 0.3)
    # the sample size gives back the power it was computed for
    for r_ in (0.20, 0.05):
        eq(f"power at the computed size, lift {r_}", power_of(ILL_PC, r_, n_total(ILL_PC, r_, ILL_H), ILL_H), POWER, 1e-3)
    # the MDE and the sample size are inverses
    eq("MDE and size are inverses", mde_rel(ILL_PC, n_total(ILL_PC, 0.07, 0.2), 0.2), 0.07, 1e-12)
    # equal rates and known groups: the two standard-error forms agree
    eq("standard error forms", se_common(0.01, 1e6, 0.1), se_diff(0.01, 9e5, 0.01, 1e5), 1e-15)
    # Gordon et al.: recomputed lifts are within rounding of the printed ones
    eq("Gordon ITT lift from rounded rates", (G_RT - G_RC) / G_RC, G_PRINT_ITT_LIFT, 0.02)
    att = (G_RT - G_RC) / G_EXPOSED
    # wider tolerance: the paper prints 73%, the three rounded inputs give about 70%
    eq("Gordon lift on the exposed from rounded rates", att / (G_RE - att), G_PRINT_ATT_LIFT, 0.04)
    # synthetic-control weight: closed form against a grid search
    m = [mean(s[:GEO_PRE]) for s in (GEO_TEST, GEO_A, GEO_B)]
    y, a, b = ([s[i] - m[k] for i in range(GEO_PRE)] for k, s in enumerate((GEO_TEST, GEO_A, GEO_B)))
    grid = min((sum((yt - (g / 10000) * at - (1 - g / 10000) * bt) ** 2 for yt, at, bt in zip(y, a, b)), g / 10000)
               for g in range(10001))[1]
    eq("weight, formula against grid", fit_weight(y, a, b), grid, 1e-4)
    # conformal p-value with all choices of two periods, counted a second way
    c = conformal(GEO_TEST, GEO_A, GEO_B, [6, 7])
    au = [abs(x) for x in c["u"]]
    again = sum(au[i] + au[j] >= c["obs"] - 1e-9 for i in range(8) for j in range(i + 1, 8)) / 28
    eq("conformal p, all pairs", c["p_all"], again, 1e-12)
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
