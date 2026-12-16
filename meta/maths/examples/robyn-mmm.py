#!/usr/bin/env python3
"""Worked examples for meta/maths/robyn-mmm.md. Python standard library only; Robyn is not installed or run.

The formulas are copied from Robyn's R code at commit 5915aa9d (package version 3.12.1); each function names its
source file under R/R/. The page marks each computed number as
    <!--c:KEY-->text<!--/c-->            (one value, inline)
    <!--table:KEY--> ... <!--/table-->   (a whole Markdown table)
and wraps each worked example in <!-- worked:ID --> ... <!-- /worked:ID -->, inside which no other number may be
typed (fact numbers aside).

  python3 robyn-mmm.py --print          show every value and table
  python3 robyn-mmm.py --check [PAGE]   exit 1 if the page differs from what the script computes, if a worked
                                        example holds a hand-typed number, or if the script's own checks fail
  python3 robyn-mmm.py --write [PAGE]   refill the marked values and tables in the page

Inputs are either Robyn's own documented examples and bounds (cited on the page) or plain round numbers labelled
"illustrative input, not a benchmark". Nothing here is a typical value.
"""
import argparse
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_PAGE = os.path.join(HERE, "..", "robyn-mmm.md")

# ---- inputs: Robyn's own documented examples and bounds ------------------------------------------------------
DOC_PULSE_THETA = 0.7                  # demo.R and transformation.R: 100 euro on day 1, theta 0.7
DOC_SERIES = [100] * 5                 # transformation.R: adstock_geometric(rep(100, 5), theta = 0.5)
DOC_SERIES_THETA = 0.5
DOC_WB = (0.5, 0.5)                    # transformation.R: adstock_weibull(rep(100, 5), shape = 0.5, scale = 0.5)
DOC_HILL_X = [100, 150, 170, 190, 200]  # transformation.R: saturation_hill(..., alpha = 3, gamma = 0.5)
DOC_HILL = (3, 0.5)
THETA_RANGES = [("TV", 0.3, 0.8), ("Out-of-home, print, radio", 0.1, 0.4), ("Digital", 0.0, 0.3)]  # features.mdx
ALPHAS = [0.5, 1, 2, 3]                # inside the documented alpha range 0.5 to 3
SPEND_SHARE_DOC = (0.9, 0.1)           # features.mdx: two channels with 90% and 10% of spend
CAL_LIFT = [("facebook_S, 2018-05-01 to 2018-06-10", 40000), ("tv_S, 2018-01-01 to 2018-03-01", 120000)]  # demo.R
RSQ_ROWS_PER_VAR = 10                  # checks.R: check_datadim(rel = 10)

# ---- inputs: illustrative (not benchmarks) -------------------------------------------------------------------
PULSE = [100, 0, 0, 0, 0]
LAG_SHAPE, LAG_SCALE = 3, 0.5
PEAK_SHAPE, PEAK_SCALE = 1.5, 0.01       # inside the documented ranges; used to test where the PDF peak falls
SCALE_FRACTION, LENGTHS = 0.1, (104, 208)   # two data lengths in weeks; 208 is Robyn's sample data set
HILL_POINTS = [25, 50, 100, 200]
HILL_GAMMA, HILL_MAX = 0.5, 200
HILL_ALPHA_EX = 2
TWIN_LAMBDAS = [0, 0.5, 2]
TWIN_SLOPE = 2
ACTUAL = [100, 120, 140, 160]
PREDICTED = [110, 115, 150, 150]
MODEL_SHARES = [("Model P", (0.1, 0.9), SPEND_SHARE_DOC), ("Model Q", (0.7, 0.3), SPEND_SHARE_DOC),
                ("Model R", (1.0, 0.0), SPEND_SHARE_DOC)]
CAL_PRED = [50000, 108000]             # the model's effect for the two studies; illustrative
CANDIDATES = [("A", 0.08, 0.30), ("B", 0.10, 0.20), ("C", 0.14, 0.12), ("D", 0.20, 0.11),
              ("E", 0.12, 0.28), ("F", 0.16, 0.22), ("G", 0.22, 0.25)]   # (name, NRMSE, DECOMP.RSSD)
CH_A = dict(coef=1000, alpha=2, gamma=0.5, x_max=200, carry=20)
CH_B = dict(coef=800, alpha=1, gamma=0.5, x_max=160, carry=0)
NOW = (60, 140)                        # current spend per week on channel A and B
CURVE_SPEND = [0, 40, 80, 120, 160]
BOUNDS_DEFAULT = (0.5, 2.0)            # allocator.R: max_response channel_constr_low and _up
CONSTR_MULTIPLIER = 3                  # allocator.R: channel_constr_multiplier
MEDIA_EXAMPLE = 10                     # features.mdx: 10 media variables
DOC_SCALE_MAX = 0.1                    # features.mdx: recommended upper bound of the Weibull scale setting
DOC_DIGITAL_THETA = 0.3                # features.mdx: upper end of the digital theta range (weekly data)
WINDOW_WEEKS = 26                      # half a year


# ---- Robyn's formulas ----------------------------------------------------------------------------------------
def adstock_geometric(x, theta):
    """transformation.R, adstock_geometric: y[t] = x[t] + theta * y[t-1]."""
    out = []
    for i, v in enumerate(x):
        out.append(v if i == 0 else v + theta * out[i - 1])
    return out


def r_quantile_1_to_n(n, p):
    """R's default quantile (type 7) of 1:n."""
    return 1 + (n - 1) * p


def scale_periods(n, scale):
    """transformation.R: scaleTrans <- round(quantile(1:windlen, scale), 0). Python rounds halves as R does."""
    return round(r_quantile_1_to_n(n, scale))


def dweibull(t, shape, scale):
    return shape / scale * (t / scale) ** (shape - 1) * math.exp(-((t / scale) ** shape))


def pweibull(t, shape, scale):
    return 1 - math.exp(-((t / scale) ** shape))


def weibull_weights(n, shape, scale, kind):
    """transformation.R, adstock_weibull: the weight of lag 0, 1, ..., n-1."""
    lam = scale_periods(n, scale)
    if kind == "cdf":
        w, run = [], 1.0
        for i in range(n):
            run *= 1.0 if i == 0 else 1 - pweibull(i, shape, lam)
            w.append(run)
        return w
    d = [dweibull(t, shape, lam) for t in range(1, n + 1)]
    lo, hi = min(d), max(d)
    if hi == lo:
        return [1.0] + [0.0] * (n - 1)
    return [(v - lo) / (hi - lo) for v in d]


def peak_lag(n, shape, scale):
    """The lag (0 = the period of the spend) with the largest Weibull PDF weight."""
    w = weibull_weights(n, shape, scale, "pdf")
    return w.index(max(w))


def convolve(x, w):
    return [sum(x[s] * w[t - s] for s in range(t + 1)) for t in range(len(x))]


def inflexion(x_max, gamma):
    """transformation.R, saturation_hill: inflexion <- max(x) * gamma."""
    return x_max * gamma


def hill(x, alpha, infl):
    """transformation.R, saturation_hill."""
    return 0.0 if x == 0 else x ** alpha / (x ** alpha + infl ** alpha)


def response(spend, ch):
    """allocator.R, fx_objective: coeff * Hill(spend + mean carry-over)."""
    return ch["coef"] * hill(spend + ch["carry"], ch["alpha"], inflexion(ch["x_max"], ch["gamma"]))


def marginal(spend, ch):
    """allocator.R: the response at spend + 1 minus the response at spend."""
    return response(spend + 1, ch) - response(spend, ch)


def nrmse(actual, pred):
    """model.R, model_refit."""
    mse = sum((a - p) ** 2 for a, p in zip(actual, pred)) / len(actual)
    return math.sqrt(mse) / (max(actual) - min(actual))


def decomp_rssd(effect, spend):
    """model.R, robyn_mmm (rssd_zero_penalty = TRUE). Returns (distance, share of zero effects, penalised)."""
    d = math.sqrt(sum((e - s) ** 2 for e, s in zip(effect, spend)))
    zero = sum(1 for e in effect if round(e, 4) == 0) / len(effect)
    return d, zero, d * (1 + zero)


def pareto_fronts(points):
    """pareto.R, pareto_front: sort by x then y, keep each new running minimum of y, remove, repeat."""
    rest = sorted(points, key=lambda p: (p[1], p[2]))
    fronts = []
    while rest:
        best, front = math.inf, []
        for p in rest:
            if p[2] < best:
                front.append(p)
                best = p[2]
        fronts.append(front)
        rest = [p for p in rest if p not in front]
    return fronts


def error_scores(points):
    """clusters.R, errors_scores with equal weights and no calibration (the calibration error is 0 for all)."""
    def norm(v):
        return [(a - min(v)) / (max(v) - min(v)) for a in v]
    a, b = norm([p[1] for p in points]), norm([p[2] for p in points])
    return {p[0]: math.sqrt((a[i] / 3) ** 2 + (b[i] / 3) ** 2) for i, p in enumerate(points)}


def twin_ridge(lam, slope):
    """Ridge (glmnet objective, alpha = 0) for two identical standardised inputs and y = slope * x:
    minimise (slope - b1 - b2)^2 / 2 + lam * (b1^2 + b2^2) / 2, so b1 = b2 = slope / (2 + lam)."""
    return slope / (2 + lam)


def best_split(total, lo_a, hi_a, lo_b, hi_b, step=0.01):
    """Our exhaustive search, not Robyn's solver: the channel A spend that maximises the summed response."""
    lo, hi = max(lo_a, total - hi_b), min(hi_a, total - lo_b)
    n = int(round((hi - lo) / step))
    a = max((lo + i * step for i in range(n + 1)),
            key=lambda s: response(s, CH_A) + response(total - s, CH_B))
    return a, total - a


def widen(low, up):
    """allocator.R: the second, wider range around the chosen bounds."""
    lo = max(0.0, 1 - (1 - low) * CONSTR_MULTIPLIER)
    hi = 1 + (up - 1) * CONSTR_MULTIPLIER
    return lo, hi


# ---- formatting ------------------------------------------------------------------------------------------------
def f(x, d=0):
    return f"{x:,.{d}f}"


def pct(x, d=0):
    return f"{100 * x:.{d}f}%"


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def compute():
    V, T = {}, {}

    # geometric adstock
    pulse = adstock_geometric(PULSE, DOC_PULSE_THETA)
    series = adstock_geometric(DOC_SERIES, DOC_SERIES_THETA)
    V["pulse_in"], V["pulse_theta"] = f(PULSE[0]), f(DOC_PULSE_THETA, 1)
    V["ser_theta"] = f(DOC_SERIES_THETA, 1)
    V["ser_in"], V["ser_n"] = f(DOC_SERIES[0]), str(len(DOC_SERIES))
    V["theta_w"] = f(DOC_DIGITAL_THETA, 1)
    V["theta_d"] = f(DOC_DIGITAL_THETA ** (1 / 7), 2)
    T["geo"] = table(["Period", "1", "2", "3", "4", "5"], [
        ["One pulse of spend"] + [f(v) for v in PULSE],
        [f"Carried with theta {DOC_PULSE_THETA}"] + [f(v, 1) for v in pulse],
        ["Steady spend"] + [f(v) for v in DOC_SERIES],
        [f"Carried with theta {DOC_SERIES_THETA}"] + [f(v, 2) for v in series],
    ])
    V["ser_sum_in"], V["ser_sum_out"] = f(sum(DOC_SERIES)), f(sum(series), 2)
    V["ser_inflation"] = f(sum(series) / sum(DOC_SERIES), 4)
    V["ser_steady"] = f(DOC_SERIES[0] / (1 - DOC_SERIES_THETA))
    T["thetas"] = table(["Channel group", "theta range", "Long-run multiplier 1/(1 − theta)", "Half-life in periods"], [
        [name, f"{lo:.1f} to {hi:.1f}", f"{1 / (1 - lo):.2f} to {1 / (1 - hi):.2f}",
         (f"{0.0:.2f}" if lo == 0 else f"{math.log(0.5) / math.log(lo):.2f}") + f" to {math.log(0.5) / math.log(hi):.2f}"]
        for name, lo, hi in THETA_RANGES])

    # Weibull
    shape, scale = DOC_WB
    n = len(DOC_SERIES)
    cdf_w, pdf_w = weibull_weights(n, shape, scale, "cdf"), weibull_weights(n, shape, scale, "pdf")
    cdf, pdf = convolve(DOC_SERIES, cdf_w), convolve(DOC_SERIES, pdf_w)
    V["wb_shape"], V["wb_scale"] = f(shape, 1), f(scale, 1)
    V["wb_periods"] = f(scale_periods(n, scale))
    T["weibull"] = table(["Period (lag)", "1 (0)", "2 (1)", "3 (2)", "4 (3)", "5 (4)"], [
        ["Spend"] + [f(v) for v in DOC_SERIES],
        ["CDF weight"] + [f(v, 3) for v in cdf_w],
        ["CDF adstocked"] + [f(v, 1) for v in cdf],
        ["PDF weight"] + [f(v, 3) for v in pdf_w],
        ["PDF adstocked"] + [f(v, 1) for v in pdf],
    ])
    lag_w = weibull_weights(len(PULSE), LAG_SHAPE, LAG_SCALE, "pdf")
    V["lag_shape"], V["lag_scale"] = f(LAG_SHAPE), f(LAG_SCALE, 1)
    V["lag_peak_week"] = str(lag_w.index(max(lag_w)) + 1)
    V["lag_first"] = f(PULSE[0] * lag_w[0], 1)
    V["lag_peak"] = f(PULSE[0] * max(lag_w), 1)
    T["lag"] = table(["Period", "1", "2", "3", "4", "5"], [
        ["One pulse of spend"] + [f(v) for v in PULSE],
        [f"PDF adstocked, shape {LAG_SHAPE}, scale {LAG_SCALE}"] + [f(v, 1) for v in convolve(PULSE, lag_w)],
    ])
    V["scale_max"], V["scale_times"] = f(DOC_SCALE_MAX, 1), f(LAG_SCALE / DOC_SCALE_MAX)
    V["pk_shape"], V["pk_scale"] = f(PEAK_SHAPE, 1), f(PEAK_SCALE, 2)
    V["pk_lam"] = f(scale_periods(LENGTHS[0], PEAK_SCALE))
    V["pk_peak_week"] = str(peak_lag(LENGTHS[0], PEAK_SHAPE, PEAK_SCALE) + 1)
    V["scale_frac"] = f(SCALE_FRACTION, 1)
    V["len_a"], V["len_b"] = f(LENGTHS[0]), f(LENGTHS[1])
    V["lam_a"] = f(scale_periods(LENGTHS[0], SCALE_FRACTION))
    V["lam_b"] = f(scale_periods(LENGTHS[1], SCALE_FRACTION))

    # saturation
    alpha, gamma = DOC_HILL
    infl = inflexion(max(DOC_HILL_X), gamma)
    V["hill_alpha"], V["hill_gamma"] = f(alpha), f(gamma, 1)
    V["hill_max"], V["hill_infl"] = f(max(DOC_HILL_X)), f(infl)
    T["hill_doc"] = table(["Adstocked spend"] + [f(x) for x in DOC_HILL_X], [
        ["Saturated value"] + [f(hill(x, alpha, infl), 3) for x in DOC_HILL_X]])
    infl2 = inflexion(HILL_MAX, HILL_GAMMA)
    V["a_max"], V["a_infl"] = f(HILL_MAX), f(infl2)
    T["hill_alpha"] = table(["alpha"] + [f"at {x}" for x in HILL_POINTS],
                            [[str(a)] + [f(hill(x, a, infl2), 3) for x in HILL_POINTS] for a in ALPHAS])
    half_max = inflexion(HILL_MAX * 2, HILL_GAMMA)
    V["a_max2"], V["a_infl2"] = f(HILL_MAX * 2), f(half_max)
    V["alpha_ex"] = f(HILL_ALPHA_EX)
    V["a_before"] = f(hill(infl2, HILL_ALPHA_EX, infl2), 3)
    V["a_after"] = f(hill(infl2, HILL_ALPHA_EX, half_max), 3)

    # ridge with two identical inputs
    V["twin_slope"] = f(TWIN_SLOPE)
    T["ridge"] = table(["lambda", "Coefficient of each twin", "Sum of the two"], [
        [f"{lam:g}", f(twin_ridge(lam, TWIN_SLOPE), 2), f(2 * twin_ridge(lam, TWIN_SLOPE), 2)]
        for lam in TWIN_LAMBDAS])

    # objectives
    mse = sum((a - p) ** 2 for a, p in zip(ACTUAL, PREDICTED)) / len(ACTUAL)
    T["nrmse"] = table(["Week", "1", "2", "3", "4"], [
        ["Actual sales"] + [f(v) for v in ACTUAL], ["Predicted sales"] + [f(v) for v in PREDICTED],
        ["Error"] + [f(a - p) for a, p in zip(ACTUAL, PREDICTED)]])
    V["rmse"] = f(math.sqrt(mse), 2)
    V["range"] = f(max(ACTUAL) - min(ACTUAL))
    V["nrmse"] = f(nrmse(ACTUAL, PREDICTED), 3)
    rows = []
    for name, effect, spend in MODEL_SHARES:
        d, zero, pen = decomp_rssd(effect, spend)
        rows.append([name, f"{pct(spend[0])} / {pct(spend[1])}", f"{pct(effect[0])} / {pct(effect[1])}",
                     f(d, 3), pct(zero), f(pen, 3)])
    T["rssd"] = table(["Model", "Spend shares", "Effect shares", "Distance", "Zero effects", "DECOMP.RSSD"], rows)

    # calibration
    rows, errs = [], []
    for (name, lift), pred in zip(CAL_LIFT, CAL_PRED):
        e = abs(pred - lift) / lift
        errs.append(e)
        rows.append([name, f(lift), f(pred), pct(e)])
    T["cal"] = table(["Study (Robyn's demo)", "Measured lift (liftAbs)", "Model's effect (illustrative)",
                      "Error"], rows)
    V["mape"] = pct(sum(errs) / len(errs), 1)

    # Pareto fronts
    fronts = pareto_fronts(CANDIDATES)
    scores = error_scores(CANDIDATES)
    which = {p[0]: i + 1 for i, fr in enumerate(fronts) for p in fr}
    T["pareto"] = table(["Model", "NRMSE", "DECOMP.RSSD", "Front", "Error score"], [
        [p[0], f(p[1], 2), f(p[2], 2), str(which[p[0]]), f(scores[p[0]], 3)] for p in CANDIDATES])
    V["front1"] = ", ".join(p[0] for p in fronts[0])
    V["winner"] = min(scores, key=scores.get)
    V["cand_n"] = str(len(CANDIDATES))

    # response curve
    ia, ib = inflexion(CH_A["x_max"], CH_A["gamma"]), inflexion(CH_B["x_max"], CH_B["gamma"])
    for key, ch, inf in (("cha", CH_A, ia), ("chb", CH_B, ib)):
        V[key + "_coef"], V[key + "_alpha"] = f(ch["coef"]), f(ch["alpha"])
        V[key + "_gamma"], V[key + "_max"] = f(ch["gamma"], 1), f(ch["x_max"])
        V[key + "_carry"], V[key + "_infl"] = f(ch["carry"]), f(inf)
    rows = []
    for s in CURVE_SPEND:
        avg = "—" if s == 0 else f((response(s, CH_A) - response(0, CH_A)) / s, 2)
        rows.append([f(s), f(response(s, CH_A), 1), f(marginal(s, CH_A), 2), avg])
    T["curve"] = table(["Spend per week", "Response", "Marginal response (one more unit)",
                        "Average extra response per unit"], rows)
    V["resp0"] = f(response(0, CH_A), 1)

    # allocator
    total = sum(NOW)
    V["now_a"], V["now_b"], V["total"] = f(NOW[0]), f(NOW[1]), f(total)
    lo, hi = BOUNDS_DEFAULT
    wlo, whi = widen(lo, hi)
    V["b_lo"], V["b_hi"], V["w_lo"], V["w_hi"] = f(lo, 1), f(hi), f(wlo), f(whi)
    plans = [("Current split", NOW)]
    plans.append(("Best within the default bounds", best_split(total, NOW[0] * lo, NOW[0] * hi,
                                                                NOW[1] * lo, NOW[1] * hi)))
    plans.append(("Best within the wider bounds", best_split(total, NOW[0] * wlo, NOW[0] * whi,
                                                              NOW[1] * wlo, NOW[1] * whi)))
    rows = []
    for name, (a, b) in plans:
        rows.append([name, f(a, 1), f(b, 1), f(response(a, CH_A) + response(b, CH_B), 1),
                     f(marginal(a, CH_A), 2), f(marginal(b, CH_B), 2)])
    T["alloc"] = table(["Plan", "Spend A", "Spend B", "Total response", "Marginal A", "Marginal B"], rows)
    base = response(NOW[0], CH_A) + response(NOW[1], CH_B)
    for key, (a, b) in (("gain_def", plans[1][1]), ("gain_wide", plans[2][1])):
        V[key] = pct((response(a, CH_A) + response(b, CH_B)) / base - 1, 1)
    V["hi_a"] = f(NOW[0] * hi)
    V["roas_a"] = f(response(NOW[0], CH_A) / NOW[0], 2)
    V["roas_b"] = f(response(NOW[1], CH_B) / NOW[1], 2)
    V["mroas_a"], V["mroas_b"] = f(marginal(NOW[0], CH_A), 2), f(marginal(NOW[1], CH_B), 2)

    # data size
    V["media_n"] = str(MEDIA_EXAMPLE)
    V["hyp_geo"] = str(3 * MEDIA_EXAMPLE + 2)
    V["hyp_wb"] = str(4 * MEDIA_EXAMPLE + 2)
    V["rows_needed"] = str(RSQ_ROWS_PER_VAR * MEDIA_EXAMPLE)
    V["rows_per_var"] = str(RSQ_ROWS_PER_VAR)
    V["rows_years"] = f(RSQ_ROWS_PER_VAR * MEDIA_EXAMPLE / 52, 1)
    V["win_weeks"], V["win_days"] = str(WINDOW_WEEKS), str(WINDOW_WEEKS * 7)
    V["vars_weekly"] = f(WINDOW_WEEKS / RSQ_ROWS_PER_VAR, 1)
    V["vars_daily"] = f(WINDOW_WEEKS * 7 / RSQ_ROWS_PER_VAR, 1)
    return V, T


def selfcheck():
    bad = []

    def need(cond, msg):
        if not cond:
            bad.append(msg)

    need(adstock_geometric([100, 0, 0], 0.7)[1:] == [70.0, 0.7 * 70.0], "Robyn's 100, 70, 49 example")
    need(abs(hill(100, 3, 100) - 0.5) < 1e-12, "Hill is one half at the inflexion point")
    need(scale_periods(5, 0.5) == 3, "scale 0.5 of 1:5 is period 3")
    need(abs(weibull_weights(5, 0.5, 0.5, "cdf")[1] - math.exp(-((1 / 3) ** 0.5))) < 1e-12, "CDF weight at lag 1")
    need(abs(sum((TWIN_SLOPE - 2 * twin_ridge(0, TWIN_SLOPE),))) < 1e-12, "no penalty reproduces the slope")
    need(peak_lag(LENGTHS[0], PEAK_SHAPE, PEAK_SCALE) == 0 and peak_lag(5, LAG_SHAPE, LAG_SCALE) > 0,
         "a shape above 1 peaks at once with a small scale and later with a large one")
    need(abs((DOC_DIGITAL_THETA ** (1 / 7)) ** 7 - DOC_DIGITAL_THETA) < 1e-12, "seven daily steps give the weekly rate")
    lo, hi = widen(*BOUNDS_DEFAULT)
    a, b = best_split(sum(NOW), NOW[0] * lo, NOW[0] * hi, NOW[1] * lo, NOW[1] * hi)
    need(NOW[0] * lo < a < NOW[0] * hi and abs(marginal(a, CH_A) - marginal(b, CH_B)) < 0.01,
         "the wider-bound optimum is inside the bounds with equal marginal responses")
    need([p[0] for p in pareto_fronts(CANDIDATES)[0]] == ["A", "B", "C", "D"], "first front")
    return bad


# ---- page handling ---------------------------------------------------------------------------------------------
INLINE = re.compile(r"<!--c:([a-z0-9_]+)-->(.*?)<!--/c-->", re.S)
# A table region never runs into another table's marker, so an empty region cannot swallow the text after it.
BLOCK = re.compile(r"(<!--table:([a-z0-9_]+)-->\n)((?:(?!<!--/?table).)*?)(\n?<!--/table-->)", re.S)
WORKED = re.compile(r"<!-- worked:([a-z0-9-]+) -->(.*?)<!-- /worked:\1 -->", re.S)
NUMBER = re.compile(r"\d[\d,]*(?:\.\d+)?%?")


def fill(text, V, T):
    text = INLINE.sub(lambda m: f"<!--c:{m.group(1)}-->{V[m.group(1)]}<!--/c-->", text)
    return BLOCK.sub(lambda m: m.group(1) + T[m.group(2)] + "\n<!--/table-->", text)


def audit_untyped(text):
    """Numbers typed by hand inside a worked example."""
    bad = []
    for m in WORKED.finditer(text):
        s = INLINE.sub("", m.group(2))
        s = BLOCK.sub("", s)
        s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
        s = re.sub(r"`[^`]*`", "", s)                            # code spans
        s = re.sub(r"\]\([^)]*\)", "]", s)                       # link targets
        s = re.sub(r"\bF\d+(?:[–-]F?\d+)?\b", "", s)             # fact numbers
        s = re.sub(r"\b(?i:example|step)\s+\d+\b", "", s)
        for line in s.splitlines():
            bad += [(m.group(1), tok, line.strip()[:100]) for tok in NUMBER.findall(line)]
    return bad


def check(path, V, T):
    text = open(path, encoding="utf-8").read()
    used = [m.group(1) for m in INLINE.finditer(text)] + [m.group(2) for m in BLOCK.finditer(text)]
    if not used:
        print("page holds no computed values")
        return 1
    missing = sorted({k for k in used if k not in V and k not in T})
    if missing:
        print("page uses keys the script does not compute:", ", ".join(missing))
        return 1
    rc = 0
    new = fill(text, V, T)
    if new != text:
        diff = [(i, a, b) for i, (a, b) in enumerate(zip(text.splitlines(), new.splitlines()), 1) if a != b]
        for i, a, b in diff[:10]:
            print(f"line {i}: page differs from the script\n  page:   {a[:160]}\n  script: {b[:160]}")
        if not diff:
            print("page differs from the script (line count changed)")
        rc = 1
    for ident, tok, line in audit_untyped(text):
        print(f"worked example '{ident}': number '{tok}' is typed by hand, not computed: {line}")
        rc = 1
    for msg in selfcheck():
        print("script check failed:", msg)
        rc = 1
    if rc == 0:
        print(f"check passed: {len(INLINE.findall(text))} computed values and {len(BLOCK.findall(text))} tables "
              f"match the script; {len(WORKED.findall(text))} worked examples hold no hand-typed number")
    return rc


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--print", action="store_true")
    ap.add_argument("--check", nargs="?", const=DEFAULT_PAGE, metavar="PAGE")
    ap.add_argument("--write", nargs="?", const=DEFAULT_PAGE, metavar="PAGE")
    o = ap.parse_args()
    V, T = compute()
    if o.check:
        return check(os.path.abspath(o.check), V, T)
    if o.write:
        path = os.path.abspath(o.write)
        text = open(path, encoding="utf-8").read()
        new = fill(text, V, T)
        if new != text:
            open(path, "w", encoding="utf-8").write(new)
            print(f"wrote {path}")
        else:
            print("page already up to date")
        return 0
    for k, v in V.items():
        print(f"{k} = {v}")
    for k, v in T.items():
        print(f"\n[{k}]\n{v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
