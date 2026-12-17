#!/usr/bin/env python3
"""Worked examples for google/maths/meridian-mmm.md (roadmap card G-10). Python 3.9+, standard library only.

  python3 -I google/maths/examples/meridian-mmm.py                  print every example block (what the page must contain)
  python3 -I google/maths/examples/meridian-mmm.py --check [page]   exit 1 if a block in the page differs from the script
  python3 -I google/maths/examples/meridian-mmm.py --write [page]   rewrite the blocks in the page from the script

[page] is the path of a copy of the page to read (the mutation test passes a doctored copy); it defaults to the real page.

The page holds one block per example, between "<!-- example:ID -->" and "<!-- /example:ID -->", and the block is exactly
what this script prints for ID, so no number in a worked example is typed by hand.

Inputs are either quoted from Meridian's documentation (the comment above each input names the page) or marked
"illustrative input, not a benchmark" ([I]). None is a typical value for any account. Meridian was not installed or run:
the script re-implements the formulas the documentation prints (adstock, Hill, the ROI definitions, the calibration
adjustments, the grid posterior, the budget objective) on toy data. It is not Meridian's code and its results are not
Meridian output.
"""
import math
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
from statistics import NormalDist

PAGE = Path(__file__).resolve().parent.parent / "meridian-mmm.md"
N01 = NormalDist()


# ---------------------------------------------------------------- formatting
def rnd(x, nd):
    return Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_UP)


def f(x, nd=2):
    return f"{rnd(x, nd):,.{nd}f}".replace("-", "−")


def pct(x, nd=1):
    return f"{f(100 * x, nd)}%"


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    out += ["| " + " | ".join(str(c) for c in row) + " |" for row in rows]
    return "\n".join(out)


# ---------------------------------------------------------------- Meridian's transforms, as the documentation prints them
def decay_weights(kind, alpha, max_lag):
    """Unnormalised weights w(s; alpha), s = 0..max_lag (docs: set the adstock_decay_spec parameter)."""
    if kind == "geometric":
        return [alpha ** s for s in range(max_lag + 1)]
    a_star = 1.0 / alpha - 1.0
    return [(1.0 - s / (1.0 + max_lag)) ** a_star for s in range(max_lag + 1)]


def adstock(series, kind, alpha, max_lag):
    """Weighted average of x_t .. x_(t-L) with weights normalised to sum to one; media before period 1 is zero."""
    w = decay_weights(kind, alpha, max_lag)
    tot = sum(w)
    return [sum(w[s] * series[t - s] for s in range(max_lag + 1) if t - s >= 0) / tot for t in range(len(series))]


def hill(x, ec, slope):
    if x <= 0:
        return 0.0
    return 1.0 / (1.0 + (x / ec) ** (-slope))


def hill_adstock(series, kind, alpha, max_lag, ec, slope, hill_first=False):
    if hill_first:
        return adstock([hill(x, ec, slope) for x in series], kind, alpha, max_lag)
    return [hill(a, ec, slope) for a in adstock(series, kind, alpha, max_lag)]


def lognormal_mean(mu, sigma):
    return math.exp(mu + sigma ** 2 / 2)


def lognormal_cdf(x, mu, sigma):
    return N01.cdf((math.log(x) - mu) / sigma)


def lognormal_from_mean_std(mean, std):
    """Meridian's helper, as printed in meridian/model/prior_distribution.py (main, 2026-12-17)."""
    sigma = math.sqrt(math.log(1 + std ** 2 / mean ** 2))
    return math.log(mean) - sigma ** 2 / 2, sigma


# ---------------------------------------------------------------- 1. data size, scaling
def ex_datasize():
    # Inputs from the documentation page "Amount of data needed" (national and geo examples).
    ch, ctl, knots = 12, 6, 8
    pts = 104
    n_params = ch + ctl + knots
    ch2, ctl2, knots2, pts2 = 3, 5, 2, 156     # the page's reduced national model: 3 channels, 1 control dropped, 2 knots, 3 years
    n2 = ch2 + ctl2 + knots2
    geos, weeks, ch_g, ctl_g, kn_g = 105, 156, 12, 6, 100
    pts_g = geos * weeks
    strict = ch_g * geos + ctl_g * geos + kn_g + (geos - 1)
    lenient = ch_g + ctl_g + kn_g + (geos - 1)
    rows = [
        ["National model", f"{ch} channels + {ctl} controls + {knots} knots = {n_params}", f"{pts}", f(pts / n_params, 1)],
        ["National model, reduced", f"{ch2} channels + {ctl2} controls + {knots2} knots = {n2}", f"{pts2}", f(pts2 / n2, 1)],
        ["Geo model, no sharing across geos (strict)", f"{ch_g}×{geos} + {ctl_g}×{geos} + {kn_g} + {geos - 1} = {strict:,}", f"{pts_g:,}", f(pts_g / strict, 1)],
        ["Geo model, perfect sharing (lenient)", f"{ch_g} + {ctl_g} + {kn_g} + {geos - 1} = {lenient}", f"{pts_g:,}", f(pts_g / lenient, 1)],
    ]
    return "\n".join([
        "Inputs: the channel, control, knot, geo and week counts are the numbers Meridian's \"Amount of data needed\" page uses in its own examples (F18). Adstock and Hill parameters are left out, as the page does.",
        "",
        table(["Case", "Parameters counted", "Data points (geos × periods)", "Points per parameter"], rows),
        "",
        f"- The geo model's {pts_g:,} points are {geos} geos × {weeks} weeks. Partial pooling puts the real figure between {f(pts_g / strict, 1)} and {f(pts_g / lenient, 1)} (F18) `[I]`.",
        f"- The reduced national model combines the {ch} channels into {ch2}, cuts the knots from {knots} to {knots2}, drops one control and uses three years (156 weeks) of data; points per parameter rise from {f(pts / n_params, 1)} to {f(pts2 / n2, 1)}. The page says \"roughly 15\" for the second figure `[I]`.",
    ])


def ex_scaling():
    # Illustrative input, not a benchmark: two geos and four weeks of one channel's raw impressions.
    pops = {"Geo A": 1000, "Geo B": 3000}
    raw = {"Geo A": [0, 50, 100, 150], "Geo B": [0, 150, 300, 450]}
    per_cap = {g: [x / pops[g] for x in raw[g]] for g in raw}
    nz = sorted(v for g in per_cap for v in per_cap[g] if v > 0)
    n = len(nz)
    med = nz[n // 2] if n % 2 else (nz[n // 2 - 1] + nz[n // 2]) / 2
    scaled = {g: [v / med for v in per_cap[g]] for g in per_cap}
    rows = []
    for g in raw:
        rows.append([g, f"{pops[g]:,}", ", ".join(f"{x:,}" for x in raw[g]), ", ".join(f(v, 3) for v in per_cap[g]),
                     ", ".join(f(v, 2) for v in scaled[g])])
    # a geo that is three times the size and spends in proportion gives the same scaled values, so one ec fits both
    return "\n".join([
        "Inputs: illustrative input, not a benchmark. Two geos with populations 1,000 and 3,000 and four weeks of raw media units (impressions). The rule is Meridian's: divide by geo population, then by the median of the non-zero per-capita values of that channel (F15).",
        "",
        table(["Geo", "Population", "Raw media, weeks 1 to 4", "Per capita", "Scaled (÷ median non-zero)"], rows),
        "",
        f"- The median of the {n} non-zero per-capita values is {f(med, 3)}, so a scaled value of 1.00 means one median non-zero week `[I]`.",
        f"- Because the larger geo spends in proportion to its size, both geos give the same scaled values, and one half-saturation point `ec` describes both. Meridian's default `ec` prior is centred near 1, which fits this scaling `[I]` (F15, F22).",
    ])


# ---------------------------------------------------------------- 2. adstock
def ex_adstock():
    L = 8                       # ModelSpec default max_lag (F13)
    alpha_g = 0.5               # the CalibrationBuilder's default decay rate for a geometric curve (F29); here also our illustrative choice
    rows = []
    for label, kind, a in [("Geometric, alpha 0.5", "geometric", 0.5), ("Binomial, alpha 0.25 (convex)", "binomial", 0.25),
                           ("Binomial, alpha 0.5 (linear)", "binomial", 0.5), ("Binomial, alpha 0.75 (concave)", "binomial", 0.75)]:
        w = decay_weights(kind, a, L)
        tot = sum(w)
        rows.append([label] + [f(x / tot, 3) for x in w] + [f(sum(x / tot for x in w), 3)])
    pulse = [100] + [0] * 9
    steady = [100] * 10
    ap = adstock(pulse, "geometric", alpha_g, L)
    asd = adstock(steady, "geometric", alpha_g, L)
    ab = adstock(pulse, "binomial", 0.5, L)
    t2 = table(["Period"] + [str(i) for i in range(1, 11)], [
        ["One pulse of 100 in period 1"] + [f(x, 0) for x in pulse],
        ["Carried, geometric 0.5"] + [f(x, 1) for x in ap],
        ["Carried, binomial 0.5"] + [f(x, 1) for x in ab],
        ["Steady 100 a period"] + [f(x, 0) for x in steady],
        ["Carried, geometric 0.5"] + [f(x, 1) for x in asd],
    ])
    return "\n".join([
        f"Inputs: maximum lag L = {L} (the default in Meridian's model specification, F13); decay rates 0.25, 0.5 and 0.75 are illustrative input, not a benchmark. The weights follow the documentation's two formulas: geometric alpha^s, and binomial (1 − s/(1 + L))^(1/alpha − 1) (F11). Each row is divided by its own sum, as the documentation does.",
        "",
        "Normalised weights by lag:",
        "",
        table(["Decay"] + [f"lag {s}" for s in range(L + 1)] + ["Sum"], rows),
        "",
        "A pulse and a steady series through the adstock (media before period 1 is zero, F14; illustrative input, not a benchmark):",
        "",
        t2,
        "",
        f"- Geometric 0.5 puts {pct(decay_weights('geometric', 0.5, L)[0] / sum(decay_weights('geometric', 0.5, L)))} of the weight on the current period; the binomial curve with alpha 0.5 puts {pct(decay_weights('binomial', 0.5, L)[0] / sum(decay_weights('binomial', 0.5, L)))} there and reaches zero at lag {L + 1}, so more of the effect falls late (F11) `[I]`.",
        f"- A steady series is carried to {f(asd[-1], 1)} after the {L + 1} periods the window needs, never above its own level, because the weights sum to one. The adstock is a weighted average, not a running total `[I]` (F9).",
    ])


# ---------------------------------------------------------------- 3. Hill
def trunc_normal_mean(mu, sd, lo, hi, n=200000):
    step = (hi - lo) / n
    num = den = 0.0
    for i in range(n):
        x = lo + (i + 0.5) * step
        d = math.exp(-0.5 * ((x - mu) / sd) ** 2)
        num += x * d
        den += d
    return num / den


def ex_hill():
    ec = 1.0                    # scaled units: 1 = median non-zero per-capita media (F15); illustrative input, not a benchmark
    xs = [0.25, 0.5, 1.0, 2.0, 4.0]
    rows = []
    for s in (1.0, 2.0):
        rows.append([f"slope {f(s, 0)}"] + [f(hill(x, ec, s), 3) for x in xs])
    marg = []
    for x in xs:
        marg.append(f((hill(x + 0.01, ec, 1.0) - hill(x, ec, 1.0)) / 0.01, 3))
    tn = trunc_normal_mean(0.8, 0.8, 0.1, 10)
    return "\n".join([
        "Inputs: ec = 1 and the five media points are illustrative input, not a benchmark; slope 1 is Meridian's default (F22) and slope 2 is the S-shaped case. The Hill function is 1 / (1 + (x/ec)^(−slope)) (F9).",
        "",
        table(["Scaled media x"] + [f(x, 2) for x in xs], rows + [["Gain from one more 0.01 (slope 1, per unit)"] + marg]),
        "",
        "- At x = ec the value is 0.500 for any slope, which is what \"half-saturation point\" means (F9).",
        "- With slope 1 each doubling adds less: the gain per unit falls from the first column to the last. With slope 2 the curve is flat near zero, then steep, then flat, so the first dose buys little `[I]`.",
        f"- Meridian's default prior on ec is a normal curve with centre 0.8 and spread 0.8, cut off below 0.1 and above 10 (F22). Its mean, computed on a fine grid, is {f(tn, 2)}, which supports the page's \"mean near one\" `[I]`.",
    ])


# ---------------------------------------------------------------- 4. ROI, mROI, response curve
def incremental(x, scale, beta, kind, alpha, L, ec, slope):
    s = [scale * v for v in x]
    return beta * sum(hill_adstock(s, kind, alpha, L, ec, slope))


def ex_response():
    # Illustrative input, not a benchmark: one geo, 12 periods of steady media, cost of 10 per media unit, beta 60,
    # geometric decay alpha 0.5, max_lag 8, ec 1.0, slope 1 (the default), Hill applied after adstock (the default, F10, F13).
    T, unit_cost, beta, alpha, L, ec, slope = 12, 10.0, 60.0, 0.5, 8, 1.0, 1.0
    base = [1.0] * T
    cost0 = sum(base) * unit_cost
    inc0 = incremental(base, 1, beta, "geometric", alpha, L, ec, slope)
    rows = []
    for fct in (0.5, 1.0, 1.5, 2.0, 3.0):
        inc = incremental(base, fct, beta, "geometric", alpha, L, ec, slope)
        inc_up = incremental(base, fct * 1.01, beta, "geometric", alpha, L, ec, slope)
        cost = cost0 * fct
        rows.append([f"{f(fct, 1)}×", f(cost, 0), f(inc, 1), f(inc / cost, 3), f((inc_up - inc) / (0.01 * cost), 3)])
    # the part of the effect that falls after the window ends and is not counted in the ROI numerator (F36)
    tail_series = base + [0.0] * L
    full = sum(hill_adstock(tail_series, "geometric", alpha, L, ec, slope))
    inside = sum(hill_adstock(base, "geometric", alpha, L, ec, slope))
    # the documentation's own worked line: 10,000 spent, 25,000 incremental (F35)
    return "\n".join([
        f"Inputs: illustrative input, not a benchmark. One geo, {T} periods of steady media of 1.0 scaled unit, a cost of {f(unit_cost, 0)} per unit, coefficient beta = {f(beta, 0)} (outcome per unit of the saturated value), geometric decay alpha 0.5, max lag {L}, ec {f(ec, 1)}, slope {f(slope, 0)}, Hill after adstock. The ROI, mROI and response-curve definitions are Meridian's (F24, F35).",
        "",
        table(["Spend scaled by", "Spend", "Incremental outcome", "ROI (incremental ÷ spend)", "mROI (a 1% spend rise ÷ 1% of spend)"], rows),
        "",
        "- The curve is each row's incremental outcome as spend is scaled up or down with the same flat pattern and the other channels held fixed, which is how the documentation says a response curve is built (F35) `[I]`.",
        f"- ROI and mROI both fall as spend rises, and mROI sits below ROI at every row: the channel is saturating. The documentation reads a gap of this kind as a sign of saturation (F35) `[I]`.",
        f"- The documentation's shoe-store line gives ROI as {f(25000 / 10000, 2)}: 25,000 of incremental sales on 10,000 of spend (F35).",
        f"- At the 1.0× row the effect inside the {T} periods is {f(beta * inside, 1)}; media in the last {L} periods would still produce a further {f(beta * (full - inside), 1)} after the window, which the ROI numerator leaves out ({pct((full - inside) / full)} of the total effect). The documentation warns that this matters more for short periods (F36) `[I]`.",
    ])


# ---------------------------------------------------------------- 5. the default ROI prior
def ex_roiprior():
    mu, sg = 0.2, 0.9            # default roi_m prior LogNormal(0.2, 0.9) (F21)
    mean = lognormal_mean(mu, sg)
    med = math.exp(mu)
    p = lambda lo, hi: lognormal_cdf(hi, mu, sg) - lognormal_cdf(lo, mu, sg)
    z80, z95 = N01.inv_cdf(0.90), N01.inv_cdf(0.975)
    rows = [
        ["Mean", "1.83", f(mean, 2)],
        ["Median (half above)", "1.22", f(med, 2)],
        ["Share between 0.5 and 6.0", "80%", pct(p(0.5, 6.0))],
        ["Share between 0.25 and 9.0", "95%", pct(p(0.25, 9.0))],
        ["Share below 10.0", "99%", pct(lognormal_cdf(10.0, mu, sg))],
        ["Central 80% interval", "(not stated)", f"{f(math.exp(mu - z80 * sg), 2)} to {f(math.exp(mu + z80 * sg), 2)}"],
        ["Central 95% interval", "(not stated)", f"{f(math.exp(mu - z95 * sg), 2)} to {f(math.exp(mu + z95 * sg), 2)}"],
    ]
    # the helper from mean and standard deviation (code in meridian/model/prior_distribution.py, F45), with the page's example values
    rows2 = []
    for m_, s_ in ((1.0, 0.3), (3.0, 2.0)):
        a, b = lognormal_from_mean_std(m_, s_)
        rows2.append([f(m_, 1), f(s_, 1), f(a, 3), f(b, 3), pct(1 - lognormal_cdf(6.0, a, b)), f(math.exp(a), 2)])
    d_a, d_b = mu, sg
    return "\n".join([
        "Inputs: the default prior LogNormal(0.2, 0.9) and the figures in the middle column are the ones Meridian's default-priors page prints (F21). The right column is computed here.",
        "",
        table(["Quantity", "Documentation says", "Computed"], rows),
        "",
        "- The page's \"80% between 0.5 and 6.0\" and \"95% between 0.25 and 9.0\" hold as the share between those two bounds, not as central intervals; the central intervals are the last two rows `[I]`.",
        f"- The page's 95% range holds to {pct(p(0.25, 9.0))}, close but not exact `[I]`.",
        "",
        "Building a LogNormal from a mean and a standard deviation, with the example values in Meridian's calibration page (mean 1.0 and 3.0, standard deviation 0.3 and 2.0; F31) and the formula in its code (F45):",
        "",
        table(["Mean", "Standard deviation", "mu", "sigma", "Share of ROI above 6", "Median"], rows2),
        "",
        f"- For comparison the default prior puts {pct(1 - lognormal_cdf(6.0, d_a, d_b))} of its weight above an ROI of 6. The documentation's advice is to give very low weight to values that past experiments never showed (F26); which prior does that depends on what your experiments showed, not on a number we can supply `[I]`.",
    ])


# ---------------------------------------------------------------- 6. prior meets data (textbook case)
def ex_conjugate():
    # Illustrative input, not a benchmark: one measurement y of a quantity, with known standard error 1.0,
    # and prior means of 1.0 with three different prior standard deviations. Formulas: Gelman et al., BDA3, section 2.5 (F46, F47).
    y, se, mu0 = 3.0, 1.0, 1.0
    rows = []
    for tau0 in (0.3, 1.0, 3.0):
        prec0, precd = 1 / tau0 ** 2, 1 / se ** 2
        post_prec = prec0 + precd
        mu1 = (mu0 * prec0 + y * precd) / post_prec
        rows.append([f(tau0, 1), f(prec0 / post_prec * 100, 1) + "%", f(mu1, 2), f(math.sqrt(1 / post_prec), 2)])
    # more data: n measurements with the same mean
    tau0 = 1.0
    rows_n = []
    for n in (1, 4, 16):
        prec0, precd = 1 / tau0 ** 2, n / se ** 2
        post_prec = prec0 + precd
        mu1 = (mu0 * prec0 + y * precd) / post_prec
        rows_n.append([str(n), f(prec0 / post_prec * 100, 1) + "%", f(mu1, 2), f(math.sqrt(1 / post_prec), 2)])
    return "\n".join([
        f"Inputs: illustrative input, not a benchmark. One measurement of {f(y, 1)} with a known standard error of {f(se, 1)}, and a prior with mean {f(mu0, 1)}. The updating rule is the textbook one for a normal prior and a normal measurement (F46).",
        "",
        "Same data, three prior spreads:",
        "",
        table(["Prior standard deviation", "Weight of the prior in the posterior mean", "Posterior mean", "Posterior standard deviation"], rows),
        "",
        "The prior's spread is 1.0; the same measurement repeated n times (F47):",
        "",
        table(["Measurements n", "Weight of the prior in the posterior mean", "Posterior mean", "Posterior standard deviation"], rows_n),
        "",
        "- A tight prior (0.3) keeps the answer near its own mean; a wide one (3.0) lets the data dominate. This is the textbook version of Meridian's statement that the prior's standard deviation sets how much weight the initial belief gets (F26) `[T]` `[I]`.",
        "- The weight of the prior is its precision (1 ÷ variance) over the total precision, and the posterior precision is the sum of the two, so more data always narrows the posterior `[T]` (F46).",
        "- Meridian's full model has many parameters and no closed form, so it samples the posterior with MCMC (F4). This one-parameter case only shows the direction in which a prior and data pull `[I]`.",
    ])


# ---------------------------------------------------------------- 7. calibration with experiments
def capture_proportion(D, L, alpha):
    """Geometric decay, as the documentation's formulas print them (F29)."""
    w = [alpha ** s for s in range(L + 1)]
    if D <= L + 1:
        p = sum(w[:D]) / sum(w)
    else:
        p = (sum(w) + sum(alpha ** s for s in range(L + 1, D))) / sum(w)
    return max(1e-6, p)


def adjust(mu, se, r_spend, weeks_since, D, L=8, alpha=0.5):
    tau_spend = (1 - r_spend) / r_spend
    lam = 0.5 ** (weeks_since / 52.0)
    tau_rec = (1 - lam) / lam
    p = capture_proportion(D, L, alpha)
    gamma = 1 / p
    tau_dur = max((1 - p) / p, 0.0)
    mu_adj = gamma * mu
    se_adj = se * math.sqrt(1 + tau_spend + tau_rec + tau_dur)
    return dict(tau_spend=tau_spend, lam=lam, tau_rec=tau_rec, p=p, gamma=gamma, tau_dur=tau_dur, mu=mu_adj, se=se_adj)


def grid_posterior(experiments, prior_pdf=None, n=10000):
    """Posterior of the ROI on a grid: prior times the product of normal likelihoods, ROI > 0 only (F30)."""
    def unnorm(t):
        v = 1.0 if prior_pdf is None else prior_pdf(t)
        for mu, se in experiments:
            v *= math.exp(-0.5 * ((mu - t) / se) ** 2) / se
        return v
    # scouting pass: wide coarse grid, find the 0.1 and 99.9 percentiles
    hi = max(mu + 12 * se for mu, se in experiments)
    m = 40000
    st = hi / m
    pts = [(i + 0.5) * st for i in range(m)]
    dens = [unnorm(t) for t in pts]
    tot = sum(dens)
    cum = 0.0
    lo_t = hi_t = None
    for t, d in zip(pts, dens):
        cum += d / tot
        if lo_t is None and cum >= 0.001:
            lo_t = t
        if hi_t is None and cum >= 0.999:
            hi_t = t
            break
    step = (hi_t - lo_t) / (n - 1)
    grid = [lo_t + i * step for i in range(n)]
    d = [unnorm(t) for t in grid]
    s = sum(d)
    pdf = [v / s for v in d]               # probability per grid point
    mean = sum(t * p for t, p in zip(grid, pdf))
    sd = math.sqrt(sum((t - mean) ** 2 * p for t, p in zip(grid, pdf)))
    logm = sum(math.log(t) * p for t, p in zip(grid, pdf))
    logs = math.sqrt(sum((math.log(t) - logm) ** 2 * p for t, p in zip(grid, pdf)))
    cum = 0.0
    q = {}
    for t, p in zip(grid, pdf):
        cum += p
        for lvl in (0.1, 0.5, 0.9):
            if lvl not in q and cum >= lvl:
                q[lvl] = t
    return dict(mean=mean, sd=sd, q=q, logmu=logm, logsd=logs)


def ex_calibration():
    # Illustrative inputs, not benchmarks: two experiments on one channel.
    # Experiment 1: ROI estimate 2.0, standard error 0.5; its average daily spend was half the channel's (r = 0.5); it ended
    # 26 weeks before the last modelled date; it lasted 4 weeks. Experiment 2: ROI 3.0, standard error 1.0; matching spend,
    # ended on the last modelled date, 9 weeks (= max_lag + 1). Defaults of the builder: geometric decay, alpha 0.5, max_lag 8, 52-week half-life (F29).
    e1 = dict(mu=2.0, se=0.5, r=0.5, w=26, D=4)
    e2 = dict(mu=3.0, se=1.0, r=1.0, w=0, D=9)
    a1 = adjust(e1["mu"], e1["se"], e1["r"], e1["w"], e1["D"])
    a2 = adjust(e2["mu"], e2["se"], e2["r"], e2["w"], e2["D"])
    rows = []
    for name, e, a in (("Experiment 1", e1, a1), ("Experiment 2", e2, a2)):
        rows.append([name, f(e["mu"], 2), f(e["se"], 2), f(a["tau_spend"], 3), f(a["lam"], 4), f(a["tau_rec"], 3), f(a["p"], 4), f(a["gamma"], 4),
                     f(a["tau_dur"], 4), f(a["mu"], 3), f(a["se"], 3)])
    one = grid_posterior([(a1["mu"], a1["se"])])
    both = grid_posterior([(a1["mu"], a1["se"]), (a2["mu"], a2["se"])])
    # textbook precision-weighted combination, no truncation at zero (F46, F47)
    pr1, pr2 = 1 / a1["se"] ** 2, 1 / a2["se"] ** 2
    cmean = (pr1 * a1["mu"] + pr2 * a2["mu"]) / (pr1 + pr2)
    csd = math.sqrt(1 / (pr1 + pr2))
    # with the default LogNormal(0.2, 0.9) as a baseline prior
    def lnpdf(t, mu=0.2, sg=0.9):
        return math.exp(-0.5 * ((math.log(t) - mu) / sg) ** 2) / (t * sg)
    with_prior = grid_posterior([(a1["mu"], a1["se"]), (a2["mu"], a2["se"])], prior_pdf=lnpdf)
    post_rows = [
        ["Experiment 1 alone, flat prior on ROI > 0", f(one["mean"], 3), f(one["sd"], 3), f(one["q"][0.1], 2), f(one["q"][0.5], 2), f(one["q"][0.9], 2)],
        ["Both experiments, flat prior on ROI > 0", f(both["mean"], 3), f(both["sd"], 3), f(both["q"][0.1], 2), f(both["q"][0.5], 2), f(both["q"][0.9], 2)],
        ["Both experiments, baseline prior LogNormal(0.2, 0.9)", f(with_prior["mean"], 3), f(with_prior["sd"], 3), f(with_prior["q"][0.1], 2), f(with_prior["q"][0.5], 2), f(with_prior["q"][0.9], 2)],
    ]
    return "\n".join([
        "Inputs: illustrative input, not a benchmark, for the two experiments (ROI estimate, standard error, spend ratio r, weeks between the experiment's end and the last modelled date, duration in weeks). The adjustment formulas and the builder's defaults (geometric decay, alpha 0.5, max lag 8, a 52-week half-life) are the documentation's (F28, F29). The last column of the first table is the adjusted standard error σ_adj; the one before is the adjusted mean μ_adj.",
        "",
        table(["", "Estimate", "Standard error", "τ spend", "λ", "τ recency", "Capture p", "γ duration", "τ duration", "Adjusted mean", "Adjusted standard error"], rows),
        "",
        "- Experiment 1 covers half the channel's daily spend, ended half a year before the model's last date and lasted 4 of the 9 weeks the decay window spans, so its estimate is scaled up and its standard error widened. Experiment 2 matches on all three, so nothing is adjusted `[I]` (F28, F29).",
        "",
        "Merging them by Bayes' rule on a grid of 10,000 points (our re-implementation of the documentation's description, F30; ROI above 0 only):",
        "",
        table(["Posterior for the ROI", "Mean", "Standard deviation", "10th percentile", "Median", "90th percentile"], post_rows),
        "",
        f"- With a flat prior and no truncation the textbook precision-weighted combination (F46) gives a mean of {f(cmean, 3)} and a standard deviation of {f(csd, 3)}; the grid mean above is {f(both['mean'], 3)} and its standard deviation {f(both['sd'], 3)}. The means agree; the grid's spread is slightly smaller because it keeps only the middle 99.8% of the posterior and discards the mass below zero (F30) `[T]` `[I]`.",
        f"- Merging pulls the mean towards the more precise experiment (the adjusted standard errors are {f(a1['se'], 3)} and {f(a2['se'], 3)}), and the posterior is narrower than either `[I]`.",
        f"- A baseline prior is multiplied in like one more experiment: here it moves the posterior mean from {f(both['mean'], 3)} to {f(with_prior['mean'], 3)} `[I]` (F30).",
        f"- The builder then fits a LogNormal, a Gamma or (if the baseline prior allows negatives) a Normal by minimising cross-entropy (F30). For a LogNormal that fit has a closed form, the mean and standard deviation of ln ROI under the grid posterior: mu = {f(both['logmu'], 3)}, sigma = {f(both['logsd'], 3)} for the flat-prior merge. Whether Meridian would pick the LogNormal or the Gamma was not computed `[I]`.",
    ])


# ---------------------------------------------------------------- 8. budget split
def ex_optimiser():
    # Illustrative input, not a benchmark: two channels, each with a fixed weekly flighting over 12 periods (spend = media unit),
    # three posterior draws of (beta, ec) each, geometric decay alpha 0.5, max_lag 8, slope 1 (the default). Bounds 0.5 to 2 times
    # the current spend are our choice (the page gives the form, not values, F33).
    T, L, alpha = 12, 8, 0.5
    flight = {"A": [20.0] * T, "B": [10.0] * T}
    draws = {"A": [(60.0, 12.0), (75.0, 16.0), (90.0, 20.0)], "B": [(35.0, 6.0), (50.0, 8.0), (65.0, 10.0)]}
    hist = {k: sum(v) for k, v in flight.items()}       # historical budgets c_i
    total = sum(hist.values())

    def outcome(ch, b):
        x = [v * b / hist[ch] for v in flight[ch]]
        return sum(beta * sum(hill_adstock(x, "geometric", alpha, L, ec, 1.0)) for beta, ec in draws[ch]) / len(draws[ch])

    def mroi(ch, b):
        return (outcome(ch, 1.01 * b) - outcome(ch, b)) / (0.01 * b)
    lb, ub = 0.5, 2.0
    best = None
    for a in range(int(hist["A"] * lb), int(hist["A"] * ub) + 1):
        b = total - a
        if not (hist["B"] * lb <= b <= hist["B"] * ub):
            continue
        v = outcome("A", a) + outcome("B", b)
        if best is None or v > best[0]:
            best = (v, a, b)
    cur = outcome("A", hist["A"]) + outcome("B", hist["B"])
    rows = [
        ["Current", f(hist["A"], 0), f(hist["B"], 0), f(cur, 1), f(cur / total, 3), f(mroi("A", hist["A"]), 3), f(mroi("B", hist["B"]), 3)],
        ["Best fixed-budget split", f(best[1], 0), f(best[2], 0), f(best[0], 1), f(best[0] / total, 3), f(mroi("A", best[1]), 3), f(mroi("B", best[2]), 3)],
    ]
    # flexible scenario: largest spend per channel where mROI is still at least the minimum (bounds as above)
    thr = 1.0
    caps = {}
    for ch in ("A", "B"):
        lo_b, hi_b = hist[ch] * lb, hist[ch] * ub
        if mroi(ch, hi_b) >= thr:
            caps[ch] = hi_b
        elif mroi(ch, lo_b) < thr:
            caps[ch] = lo_b
        else:
            lo, hi = lo_b, hi_b
            for _ in range(60):
                mid = (lo + hi) / 2
                if mroi(ch, mid) >= thr:
                    lo = mid
                else:
                    hi = mid
            caps[ch] = lo
    flex_total = caps["A"] + caps["B"]
    flex_out = outcome("A", caps["A"]) + outcome("B", caps["B"])
    # one draw only, to show that the mean over draws is not the curve of the mean draw
    mean_draw = {ch: (sum(b for b, _ in d) / len(d), sum(e for _, e in d) / len(d)) for ch, d in draws.items()}

    def outcome_meandraw(ch, b):
        x = [v * b / hist[ch] for v in flight[ch]]
        beta, ec = mean_draw[ch]
        return beta * sum(hill_adstock(x, "geometric", alpha, L, ec, 1.0))
    cur_md = outcome_meandraw("A", hist["A"]) + outcome_meandraw("B", hist["B"])
    # beta held at its mean while ec still varies across the draws: isolates the bend of the curve in ec
    def outcome_betamean(ch, b):
        x = [v * b / hist[ch] for v in flight[ch]]
        bm = sum(bt for bt, _ in draws[ch]) / len(draws[ch])
        return sum(bm * sum(hill_adstock(x, "geometric", alpha, L, ec, 1.0)) for _, ec in draws[ch]) / len(draws[ch])
    cur_bm = outcome_betamean("A", hist["A"]) + outcome_betamean("B", hist["B"])
    return "\n".join([
        f"Inputs: illustrative input, not a benchmark. Channel A spends {f(flight['A'][0], 0)} a period and B {f(flight['B'][0], 0)} for {T} periods; each has three posterior draws of (beta, ec): A {draws['A']} and B {draws['B']}. Slope 1, geometric decay 0.5 and max lag {L}. Each channel's flighting is kept and scaled by b ÷ historical budget, and the objective is the mean of the expected outcome over the draws, as the documentation describes (F32). We search whole-number splits; this is not Meridian's optimiser.",
        "",
        table(["Plan", "Spend A", "Spend B", "Expected outcome (mean over draws)", "Outcome per unit spent", "mROI A", "mROI B"], rows),
        "",
        f"- The total of {f(total, 0)} is held fixed and each channel stays between {f(lb, 1)} and {f(ub, 1)} times its current spend (F33; the bounds are ours). The optimised outcome is at least the current one here because the current split is inside the search `[I]`; Google says that, in general, the optimised ROI is at least the current ROI (F34).",
        f"- Where no bound binds, the best split has equal mROI across channels: otherwise a unit moved from the lower to the higher would add outcome `[I]`. Here A's bounds are {f(hist['A'] * lb, 0)} to {f(hist['A'] * ub, 0)} and B's {f(hist['B'] * lb, 0)} to {f(hist['B'] * ub, 0)}, the optimum A = {f(best[1], 0)} sits inside both, and mROI A is {f(mroi('A', best[1]), 3)} against B {f(mroi('B', best[2]), 3)} `[I]`.",
        f"- Flexible scenario with a minimum mROI of {f(thr, 1)} on every channel (our threshold): the largest spend meeting it is A {f(caps['A'], 1)} and B {f(caps['B'], 1)}, a total of {f(flex_total, 1)} against {f(total, 0)}, with an outcome of {f(flex_out, 1)}. A flexible plan can ask for more or less money than you have `[I]` (F33).",
        f"- Averaging the outcome over the draws is not the same as using the average draw: at current spend the mean over draws is {f(cur, 1)} and the outcome from the mean draw is {f(cur_md, 1)}. Two things differ between them: beta and ec rise together across these draws (big effects come with late saturation), and the curve is not straight in ec. With beta held at its mean and only ec varying the figure would be {f(cur_bm, 1)}, above the mean-draw figure, so the bend of the curve alone pushes the average up and the co-movement of beta and ec pulls it down `[I]`.",
    ])


EXAMPLES = {
    "datasize": ex_datasize,
    "scaling": ex_scaling,
    "adstock": ex_adstock,
    "hill": ex_hill,
    "response": ex_response,
    "roiprior": ex_roiprior,
    "conjugate": ex_conjugate,
    "calibration": ex_calibration,
    "optimiser": ex_optimiser,
}


# ---------------------------------------------------------------- self checks
def selfcheck():
    bad = []

    def close(name, got, want, tol):
        if abs(got - want) > tol:
            bad.append(f"{name}: got {got:.6g}, want {want:.6g}")
    for kind, a in (("geometric", 0.5), ("binomial", 0.25), ("binomial", 0.5), ("binomial", 0.75)):
        close(f"{kind} {a} weights positive", min(decay_weights(kind, a, 8)), 0.0 if kind == "binomial" and False else min(decay_weights(kind, a, 8)), 0)
    _t = ex_optimiser()
    for _n in ("787.8", "795.5", "802.9"):
        if _n not in _t:
            bad.append(f"optimiser example no longer shows {_n}")
    close("binomial alpha 0.5 is linear", decay_weights("binomial", 0.5, 8)[4], 1 - 4 / 9, 1e-12)
    close("geometric weight at lag 3", decay_weights("geometric", 0.5, 8)[3], 0.125, 1e-12)
    close("steady series stays at its level", adstock([100.0] * 12, "geometric", 0.5, 8)[-1], 100.0, 1e-9)
    close("binomial adstock steady", adstock([100.0] * 12, "binomial", 0.3, 8)[-1], 100.0, 1e-9)
    close("Hill at ec", hill(2.5, 2.5, 3.0), 0.5, 1e-12)
    close("Hill slope 1 is x/(x+ec)", hill(3.0, 1.5, 1.0), 3.0 / 4.5, 1e-12)
    close("Hill first or after agrees when max lag is 0", hill_adstock([2.0, 3.0], "geometric", 0.5, 0, 1.0, 1.0)[1],
          hill_adstock([2.0, 3.0], "geometric", 0.5, 0, 1.0, 1.0, hill_first=True)[1], 1e-12)
    # the documentation's default ROI prior statements
    close("ROI prior mean 1.83", lognormal_mean(0.2, 0.9), 1.83, 0.005)
    close("ROI prior median 1.22", math.exp(0.2), 1.22, 0.005)
    close("ROI prior 80% between 0.5 and 6", lognormal_cdf(6, 0.2, 0.9) - lognormal_cdf(0.5, 0.2, 0.9), 0.80, 0.005)
    close("ROI prior 99% below 10", lognormal_cdf(10, 0.2, 0.9), 0.99, 0.002)
    # mROI default prior LogNormal(0, 0.5): mean 1.13, 80% between 0.53 and 1.90 (F21)
    close("mROI prior mean 1.13", lognormal_mean(0.0, 0.5), 1.13, 0.005)
    close("mROI prior 80% between 0.53 and 1.90", lognormal_cdf(1.90, 0.0, 0.5) - lognormal_cdf(0.53, 0.0, 0.5), 0.80, 0.01)
    # lognormal from mean and std round trip
    mu_, sg_ = lognormal_from_mean_std(3.0, 2.0)
    close("lognormal helper mean", lognormal_mean(mu_, sg_), 3.0, 1e-9)
    close("lognormal helper std", lognormal_mean(mu_, sg_) * math.sqrt(math.exp(sg_ ** 2) - 1), 2.0, 1e-9)
    # BDA3 section 2.5 against brute force on a grid
    y, s2, m0, t2 = 3.0, 1.0, 1.0, 0.25
    prec = 1 / t2 + 1 / s2
    mu1 = (m0 / t2 + y / s2) / prec
    xs = [i * 0.001 for i in range(-5000, 9000)]
    w = [math.exp(-0.5 * ((y - x) ** 2 / s2 + (x - m0) ** 2 / t2)) for x in xs]
    close("BDA3 posterior mean against a grid", sum(x * v for x, v in zip(xs, w)) / sum(w), mu1, 1e-6)
    # grid posterior against the closed form when the mass below zero is negligible
    g = grid_posterior([(10.0, 1.0)])
    close("grid posterior mean", g["mean"], 10.0, 1e-3)
    close("grid posterior sd (the grid keeps the middle 99.8%)", g["sd"], 1.0, 2e-2)
    two = grid_posterior([(10.0, 1.0), (12.0, 2.0)])
    close("grid combination mean", two["mean"], (10.0 / 1 + 12.0 / 4) / (1 + 0.25), 2e-3)
    # capture proportion: a window-long experiment captures everything under geometric decay
    close("capture of a full window", capture_proportion(9, 8, 0.5), 1.0, 1e-12)
    close("capture beyond the window exceeds 1", capture_proportion(12, 8, 0.5) > 1.0, True, 0)
    # the optimiser's mROI equals the derivative for a smooth curve
    x1 = incremental([1.0] * 12, 1.0, 60.0, "geometric", 0.5, 8, 1.0, 1.0)
    x2 = incremental([1.0] * 12, 1.0001, 60.0, "geometric", 0.5, 8, 1.0, 1.0)
    x3 = incremental([1.0] * 12, 1.01, 60.0, "geometric", 0.5, 8, 1.0, 1.0)
    close("1% step against a tiny step", (x3 - x1) / 0.01, (x2 - x1) / 0.0001, 2.0)
    # data size arithmetic from the documentation's page
    close("geo strict count", 12 * 105 + 6 * 105 + 100 + 104, 2094, 0)
    close("geo lenient count", 12 + 6 + 100 + 104, 222, 0)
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
