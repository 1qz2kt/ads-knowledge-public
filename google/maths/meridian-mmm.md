# Media mix modelling with Meridian: how weekly, geo-level totals become channel returns

Verified on: 2026-12-17 (Google's Meridian documentation pages, the `google/meridian` and `google/lightweight_mmm` repositories on GitHub, and the textbook section read on 2026-12-17) · Card G-10 · Meridian read: documentation on developers.google.com/meridian and code at `google/meridian` main, package version 2.3.0 (F42) · Review: pending (the writer of this page is not its reviewer) · Tags: `[M]` Google's own documentation pages, `[E]` Google's own code and repositories, `[T]` cited textbook or peer-reviewed theory (read, venue named), `[I]` our own inference or arithmetic (full list in the [evidence tags](../README.md#evidence-tags)).

This page explains **Meridian**, Google's open-source **media mix model** (MMM): which questions it answers, what goes into it, what its model does step by step (geo levels, priors, carry-over, saturation, calibration with experiments, budget optimisation), and how to read what comes out. Formulas, defaults and thresholds come from Meridian's documentation `[M]` and its code `[E]`. Meridian was not installed or run for this page, so nothing here is an observed result: every worked example is our re-implementation of a printed formula on toy numbers, computed by [`examples/meridian-mmm.py`](examples/meridian-mmm.py), whose `--check` fails if the page and the script disagree. Meridian changes between versions (its changelog dates version 2.3.0 to 15 December 2026, F42): check the version you run `[I]`.

**Read this first.** Meridian's documentation prints most of its model as equations, its default priors with their distributions, its calibration adjustments and its optimiser objective (F6, F21, F28–F30, F32). It publishes no figure for how accurate Meridian is against experiments, and its worked numbers are illustrative: the page's own examples are hypothetical (a shoe store, a 262-million to 267-million revenue chart) `[M]` (F35, F34). Every input in our examples is either a number quoted from a documentation page (the page is named) or a plain round number marked "illustrative input, not a benchmark", never a typical value for any account `[I]`.

Sources: F1, F2, F3, F42.

## 1. The question

1. A business spends money on several media channels each week, in several regions, and knows what it sold in each region each week. How much of those sales did each channel cause, how does each channel's return change as spend changes, and how should the next budget be split? This is the question Google says Meridian is built for (F1).
2. What data does Meridian need, in what shape, and how much of it?
3. What is the model: how do geo levels, a baseline over time, carry-over (adstock), saturation (the Hill function) and prior beliefs fit together?
4. How do incrementality experiments (lift tests, geo experiments) become priors, and what does Meridian adjust before it uses them (experiment calibration)?
5. How do you read the outputs: ROI, marginal ROI, response curves, credible intervals, and Meridian's health checks?
6. What does the budget optimiser maximise, under which assumptions?
7. Which lines of modules 10, 14 and 15 were wrong or stale, and what replaced them?

## 2. The picture in plain words

**The diary.** Imagine a table with one row for each region and week: what you spent on each channel, what else was going on (price, promotion, search interest) and what you sold. You want to know what each channel did. Two things spoil a simple comparison `[I]`:

1. **An ad keeps working after its week.** This week's spend still moves sales next week. Meridian calls this the **lagged effect**, and models it with an **adstock** function (F9).
2. **Money has shrinking returns.** The first part of a budget reaches new people; later parts mostly reach the same people again. Meridian calls this **saturation** and models it with a **Hill function** (F9).

**Many regions help.** Regions share one model but are allowed to differ a little in how strongly each channel works. Those small differences are drawn from a common distribution, which lets the regions lend each other strength; this is what "hierarchical" means `[I]` (F5, F8; Google's default-priors page says the spread prior "encourages pooling across geos", F22). Google says geo-level data therefore gives more reliable estimates and tighter credible intervals than one national series, provided the regions respond alike (F19).

**Beliefs first, then data.** Meridian is Bayesian. Before it sees the data, every unknown (a channel's ROI, how fast its effect fades, where it saturates) has a **prior**: a curve that says which values you think are plausible. The data then reshape each prior into a **posterior**, which is the answer, with its uncertainty built in (F4). Google's default priors are "moderately informative", and the page on calibration says to set channel priors from experiments and domain knowledge where you can (F25).

**Experiments steer the model.** A model fitted on history alone can credit the wrong channel when spends move together or when ads follow demand `[I]`. A good experiment measures one channel's effect directly. Meridian turns experiment results into ROI priors, widening them for the ways an experiment differs from the model (how much was spent, how long ago, for how long) (F27, F28).

**You still choose.** The output is a distribution, not one number. The health checks tell you when not to trust it, and the budget optimiser works on the posterior's mean (F32, F37, F38).

**Words used on this page.**

- **KPI**: the result the model explains, such as revenue or conversions. **Incremental outcome**: the part of the KPI a channel caused, measured against a world with no activity in that channel (F35).
- **ROI**: incremental outcome divided by spend. **mROI** (marginal ROI): what one more small step of spend adds, per unit of that step. **Contribution**: a channel's incremental outcome as a share of the total observed outcome (F24).
- **Prior, likelihood, posterior**: belief before the data, how probable the data are for each parameter value, and belief after (F4).
- **MCMC** (Markov chain Monte Carlo): a sampling method that draws many sets of parameter values from the posterior (F4).
- **Credible interval**: a range holding the stated share of the posterior, for example the middle 80% `[I]` (F2).
- **Geo**: one region (state, city, designated market area). **Flighting pattern**: how a channel's media is spread across regions and periods (F32).
- **Knot**: a time point where the baseline (trend and season) is allowed to bend (F7).

## 3. Notation

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| g, t | Geo and time period | index | `[M]` (F6) |
| y_{g,t} | The KPI in geo g and period t, after scaling | scaled KPI | `[M]` (F6, F15) |
| μ_t, τ_g | Time-varying intercept (from knots) and geo effect (zero for one baseline geo) | scaled KPI | `[M]` (F6, F7) |
| z, γ | A control variable and its coefficient | as KPI per unit | `[M]` (F6, F8) |
| x, L | Media execution in a period and the maximum lag | media unit; periods | `[M]` (F6, F9) |
| β_{g,i} | Coefficient of channel i in geo g; log-normal or normal around a channel mean, with spread η_i | KPI per saturated unit | `[M]` (F8) |
| α | Decay parameter of the adstock | 0 to 1 | `[M]` (F9, F11) |
| w(s; α) | Adstock weight for a lag of s periods | none | `[M]` (F11) |
| ec, slope | Hill half-saturation point and shape | scaled media; none | `[M]` (F9) |
| σ_g | Residual standard deviation (one shared σ by default) | scaled KPI | `[M]` (F6) |
| ROI, mROI | Incremental outcome per unit of spend, in total and for a 1% rise | outcome per money | `[M]` (F24, F35) |
| μ_exp, σ_exp | An experiment's point estimate and standard error | as ROI | `[M]` (F28) |
| τ_spend, τ_recency, τ_duration, γ_duration | The calibration adjustments to variance and mean | none | `[M]` (F28, F29) |
| r, λ, p | Spend ratio, recency weight, capture proportion | 0 to 1 | `[M]` (F28, F29) |
| b_i, c_i | A channel's budget and its historical budget | money | `[M]` (F32) |
| μ₀, τ₀, σ, μ₁, τ₁ | Textbook normal updating: prior mean and spread, measurement spread, posterior mean and spread | any | `[T]` (F46) |

## 4. The derivation, step by step

### 4.1 What Meridian is, and what it sits beside

**Google states `[M]`.** Meridian is an open-source MMM built by Google, free to use, whose code can be inspected and modified (F1). Its pages describe three stages: pre-modeling (prepare data), modeling (fit the Bayesian model, whose main output is a posterior distribution) and post-modeling (read fit, contribution and ROI, then optimise a budget) (F3). The Meridian home page says it can take campaign data from Google Ads and Display & Video 360 through Google's MMM Data Platform, offers reach and frequency modelling for video and a search-query-volume input for paid search, and that Meridian GeoX turns experiment results into priors (F49, F50).

**Code status `[E]`, read from GitHub on 2026-12-17.** `google/meridian` is under the Apache-2.0 licence, not archived, last pushed on 16 December 2026, at package version 2.3.0 (F42). Its README describes a Bayesian causal-inference framework for in-house models, samples with the No U-Turn Sampler (a standard MCMC method) and recommends a GPU. It says Python 3.11 to 3.13 is required, while `pyproject.toml` says 3.10 or later: two statements in the same repository (F43). The older **`google/lightweight_mmm` repository is archived** (last commit 17 June 2025) and its README says it is no longer supported and points to Meridian (F44). Google's migration page calls Meridian the official evolution of LightweightMMM, both built on Google's Bayesian MMM research since 2017 (F41).

**Three tools, three questions `[I]`.**

| Tool | Question it answers | What it uses | Where to read |
|---|---|---|---|
| Attribution | Which ad gets the credit for this counted conversion? | Events tied to contacts with ads | [Attribution and modelled conversions](attribution.md) |
| Lift test, geo experiment | Did this campaign cause extra results? | A comparison with a group or regions held back | [Lift tests and experiments](lift-tests.md) |
| Media mix model | How much of total sales does each channel explain, and how does each respond to money? | Totals over time, by channel and region | this page |

A mix model sees totals, never who saw which ad, so on its own it shows association; Google says Meridian is "designed for causal inference" and builds that on assumptions it asks you to state, and its page on incremental outcome warns that if those assumptions fail the estimates can be severely biased (F2, F36) `[M]` `[I]`.

Sources: F1, F2, F3, F36, F41, F42, F43, F44, F49, F50.

### 4.2 What goes in

**Required and optional data `[M]`.** Meridian needs two arrays, the KPI and paid media, and takes organic media, non-media treatments (a price change, a promotion), controls and reach and frequency as options (F14). The collection page lists the data types: media exposure by channel, geo and period (an "intervenable" unit such as spend, impressions or clicks); media spend with the same dimensions (it is the denominator of ROI); controls; a KPI that can be summed across geos and periods; optionally revenue per KPI and geo population (F16). Reach is unique people in the period and frequency is impressions divided by reach (F16, F39).

**Granularity and length `[M]`.** Best practice is geo-level and weekly data. Daily data can run long; monthly data can fail to converge or give wide credible intervals (F17). As a rule of thumb Google asks for at least two years of weekly data for a geo-level model, three years for a national one, and three years if only monthly data exist; channels with little spend should be combined with others (F17). The documentation does not recommend campaign-level modelling, because hard starts and stops lose the adstock's memory (F18). For US designated market areas a rough guideline is the top 50 to 100 by population, and the smallest geos by KPI are dropped first (F19).

**How much data is enough `[M]`.** Google says the guidance is rough and the best test is how wide the credible intervals come out. It gives two counting examples, which worked example 1 reproduces: a national model with 26 parameters and 104 weekly points has 4 points per parameter, too few; a geo model's real figure lies between a strict count (no sharing across geos) and a lenient one (perfect sharing), because partial pooling sits in between, so no single minimum ratio is given (F18).

**Worked example 1.**

<!-- example:datasize -->
Inputs: the channel, control, knot, geo and week counts are the numbers Meridian's "Amount of data needed" page uses in its own examples (F18). Adstock and Hill parameters are left out, as the page does.

| Case | Parameters counted | Data points (geos × periods) | Points per parameter |
|---|---|---|---|
| National model | 12 channels + 6 controls + 8 knots = 26 | 104 | 4.0 |
| National model, reduced | 3 channels + 5 controls + 2 knots = 10 | 156 | 15.6 |
| Geo model, no sharing across geos (strict) | 12×105 + 6×105 + 100 + 104 = 2,094 | 16,380 | 7.8 |
| Geo model, perfect sharing (lenient) | 12 + 6 + 100 + 104 = 222 | 16,380 | 73.8 |

- The geo model's 16,380 points are 105 geos × 156 weeks. Partial pooling puts the real figure between 7.8 and 73.8 (F18) `[I]`.
- The reduced national model combines the 12 channels into 3, cuts the knots from 8 to 2, drops one control and uses three years (156 weeks) of data; points per parameter rise from 4.0 to 15.6. The page says "roughly 15" for the second figure `[I]`.
<!-- /example:datasize -->

**Scaling `[M]`.** Meridian scales inputs itself. The KPI is divided by geo population, then centred and set to standard deviation 1. Media is divided by geo population and then by the median of its non-zero values, so a scaled value of 1 is one typical non-zero week, and `ec = 1` puts half-saturation there. Controls are standardised, and are population-scaled only if you name them (F15). The scaling functions are linear, which keeps the ROI arithmetic simple (F15). Media before the first period may be supplied so the first lagged effects are right; otherwise it is taken as zero (F14).

**Worked example 2.**

<!-- example:scaling -->
Inputs: illustrative input, not a benchmark. Two geos with populations 1,000 and 3,000 and four weeks of raw media units (impressions). The rule is Meridian's: divide by geo population, then by the median of the non-zero per-capita values of that channel (F15).

| Geo | Population | Raw media, weeks 1 to 4 | Per capita | Scaled (÷ median non-zero) |
|---|---|---|---|---|
| Geo A | 1,000 | 0, 50, 100, 150 | 0.000, 0.050, 0.100, 0.150 | 0.00, 0.50, 1.00, 1.50 |
| Geo B | 3,000 | 0, 150, 300, 450 | 0.000, 0.050, 0.100, 0.150 | 0.00, 0.50, 1.00, 1.50 |

- The median of the 6 non-zero per-capita values is 0.100, so a scaled value of 1.00 means one median non-zero week `[I]`.
- Because the larger geo spends in proportion to its size, both geos give the same scaled values, and one half-saturation point `ec` describes both. Meridian's default `ec` prior is centred near 1, which fits this scaling `[I]` (F15, F22).
<!-- /example:scaling -->

**National data `[M]`.** A national model is the geo model with one geo: no separate class, the geo spreads (η, ξ) are set to zero, and one σ is shared (F20). Google recommends geo-level data wherever possible, and suggests that if geo data exist for most channels but not all, the national ones can be imputed to the geo level and a geo model run (F19).

Sources: F14, F15, F16, F17, F18, F19, F20, F39.

### 4.3 The model: geo levels, a baseline over time, and channel effects

**Google states `[M]`.** The standard model is a geo-level hierarchical model with non-linear transformations of media; random coefficients absorb differences between geos (F5). For geo g and period t the KPI is a sum of parts (F6):

```
y_{g,t} = μ_t + τ_g
        + Σ_controls  γ_{g,i} · z_{g,t,i}
        + Σ_non-media γ_{g,i} · x_{g,t,i}
        + Σ_paid media    β_{g,i} · HillAdstock( x_{g,t,i}, x_{g,t-1,i}, …, x_{g,t-L,i} ; α_i, ec_i, slope_i )
        + Σ_organic media β_{g,i} · HillAdstock( … )
        + Σ_reach-and-frequency channels  β_{g,i} · Adstock( r · Hill(f) over the lags ; α_i )
        + ε_{g,t},        ε_{g,t} ~ Normal(0, σ_g)
```

The pieces `[M]` (F6, F7, F8):

- **Baseline over time, μ_t.** Built from knot values: each period takes a weighted average of its two nearest knots. With several geos the default is one knot per period; with one geo it is a single knot, a flat baseline. Knot values carry a prior.
- **Geo effect τ_g.** Differences between geos in the level of the KPI, set to zero for one baseline geo so the model is identified.
- **Channel effects.** The geo-level media coefficient β_{g,i} is drawn from a log-normal distribution (by default) or a normal one around a channel-level value, with spread η_i. Control and non-media coefficients are normal around γ_i with spread ξ_i. A small spread pools the geos together; a large one lets them differ (F8, F22).
- **Noise.** One residual standard deviation for all geos, by default (F6, F13).

**Defaults `[M]`.** The documented default specification is a log-normal media-effect distribution, Hill applied after adstock, maximum lag 8, one shared σ, ROI priors for paid channels, contribution priors for organic media and non-media treatments, geometric decay, and a negative aggregate baseline allowed (F13).

**Our reading `[I]`.** The model is a sum of a baseline, controls and channel effects, each channel effect being a coefficient times a curve of that channel's own media. It is the same shape as Robyn's regression (see section 5.4), with two differences that matter: every parameter, including the curve parameters, gets a prior and a posterior, and the geos are modelled together instead of being summed up first.

Sources: F5, F6, F7, F8, F13, F22.

### 4.4 Carry-over: the adstock function

**Google states `[M]`.** The adstock of a channel in period t is a weighted average of its media in periods t, t−1, …, t−L, with weights w(s; α) for a lag of s periods, divided by the sum of the weights, where α is between 0 and 1 and L is the maximum lag (F9). Two weight shapes exist (F11):

```
geometric:  w(s) = α^s
binomial:   w(s) = (1 − s/(1 + L))^(α*),   α* = 1/α − 1
```

The binomial curve is convex when α is below 0.5, a straight line at 0.5 and concave above 0.5, and always reaches zero at lag L + 1. For both shapes α = 0 means no lagged effect and α = 1 weights every period in the window equally; the default prior on α is uniform from 0 to 1 (F11, F22). Google advises the binomial shape when much of a channel's effect arrives in the latter half of the window, the geometric one otherwise, and gives its max-lag advice as 2 to 10 periods for geometric and 4 to 20 for binomial or a mix (F11, F12). A smaller maximum lag speeds sampling and helps convergence; effects beyond it are cut off; a larger one does not necessarily raise ROI (F12). The default maximum lag is 8 (F13).

**Our reading `[I]`.** Because the weights sum to one, the adstock is an average: a steady series stays at its own level and never piles up. The carry-over therefore changes when an effect arrives, not how large the whole effect is; size is carried by β and the Hill curve `[I]`.

**Worked example 3.**

<!-- example:adstock -->
Inputs: maximum lag L = 8 (the default in Meridian's model specification, F13); decay rates 0.25, 0.5 and 0.75 are illustrative input, not a benchmark. The weights follow the documentation's two formulas: geometric alpha^s, and binomial (1 − s/(1 + L))^(1/alpha − 1) (F11). Each row is divided by its own sum, as the documentation does.

Normalised weights by lag:

| Decay | lag 0 | lag 1 | lag 2 | lag 3 | lag 4 | lag 5 | lag 6 | lag 7 | lag 8 | Sum |
|---|---|---|---|---|---|---|---|---|---|---|
| Geometric, alpha 0.5 | 0.501 | 0.250 | 0.125 | 0.063 | 0.031 | 0.016 | 0.008 | 0.004 | 0.002 | 1.000 |
| Binomial, alpha 0.25 (convex) | 0.360 | 0.253 | 0.169 | 0.107 | 0.062 | 0.032 | 0.013 | 0.004 | 0.000 | 1.000 |
| Binomial, alpha 0.5 (linear) | 0.200 | 0.178 | 0.156 | 0.133 | 0.111 | 0.089 | 0.067 | 0.044 | 0.022 | 1.000 |
| Binomial, alpha 0.75 (concave) | 0.140 | 0.135 | 0.129 | 0.123 | 0.115 | 0.107 | 0.097 | 0.085 | 0.068 | 1.000 |

A pulse and a steady series through the adstock (media before period 1 is zero, F14; illustrative input, not a benchmark):

| Period | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| One pulse of 100 in period 1 | 100 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Carried, geometric 0.5 | 50.1 | 25.0 | 12.5 | 6.3 | 3.1 | 1.6 | 0.8 | 0.4 | 0.2 | 0.0 |
| Carried, binomial 0.5 | 20.0 | 17.8 | 15.6 | 13.3 | 11.1 | 8.9 | 6.7 | 4.4 | 2.2 | 0.0 |
| Steady 100 a period | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 | 100 |
| Carried, geometric 0.5 | 50.1 | 75.1 | 87.7 | 93.9 | 97.1 | 98.6 | 99.4 | 99.8 | 100.0 | 100.0 |

- Geometric 0.5 puts 50.1% of the weight on the current period; the binomial curve with alpha 0.5 puts 20.0% there and reaches zero at lag 9, so more of the effect falls late (F11) `[I]`.
- A steady series is carried to 100.0 after the 9 periods the window needs, never above its own level, because the weights sum to one. The adstock is a weighted average, not a running total `[I]` (F9).
<!-- /example:adstock -->

Sources: F9, F11, F12, F13, F22.

### 4.5 Shrinking returns: the Hill function

**Google states `[M]`.** The saturation curve is the Hill function (F9):

```
Hill(x; ec, slope) = 1 / (1 + (x / ec)^(−slope))
```

Here `ec` is the half-saturation point (the Hill value is 0.5 at x = ec). A slope at or below 1 gives a concave curve; above 1 an S shape, convex below `ec` and concave above it (F9). By default Hill is applied to the adstock, so a channel's effect is β times Hill(Adstock(x)); `hill_before_adstock` reverses the order, and the reach-and-frequency model always applies Hill first (F10, F41). The default slope is fixed at 1: Google says it is hard to learn, that S-shaped curves can cause optimisation and convergence trouble, and that the optimiser only reaches a global optimum for concave curves (F10, F22). The Hill parameters are estimated from the range of media actually seen, so a curve read beyond that range is extrapolation (F10).

**Worked example 4.**

<!-- example:hill -->
Inputs: ec = 1 and the five media points are illustrative input, not a benchmark; slope 1 is Meridian's default (F22) and slope 2 is the S-shaped case. The Hill function is 1 / (1 + (x/ec)^(−slope)) (F9).

| Scaled media x | 0.25 | 0.50 | 1.00 | 2.00 | 4.00 |
|---|---|---|---|---|---|
| slope 1 | 0.200 | 0.333 | 0.500 | 0.667 | 0.800 |
| slope 2 | 0.059 | 0.200 | 0.500 | 0.800 | 0.941 |
| Gain from one more 0.01 (slope 1, per unit) | 0.635 | 0.442 | 0.249 | 0.111 | 0.040 |

- At x = ec the value is 0.500 for any slope, which is what "half-saturation point" means (F9).
- With slope 1 each doubling adds less: the gain per unit falls from the first column to the last. With slope 2 the curve is flat near zero, then steep, then flat, so the first dose buys little `[I]`.
- Meridian's default prior on ec is a normal curve with centre 0.8 and spread 0.8, cut off below 0.1 and above 10 (F22). Its mean, computed on a fine grid, is 1.07, which supports the page's "mean near one" `[I]`.
<!-- /example:hill -->

Sources: F9, F10, F22, F41.

### 4.6 Priors, and the choice of ROI as the parameter

**Google states `[M]`.** Priors are given for each parameter and the default joint prior treats them as independent (F21). The page prints the defaults: Normal(0, 5) for knot values, geo effects and control coefficients; HalfNormal for the media coefficient, η, ξ and σ; Uniform(0, 1) for α; a truncated normal for `ec` with a mean "near one"; a fixed slope of 1 (F22). For channels with reach and frequency data, `ec` has a LogNormal(0.7, 0.4) prior shifted up by 1 and `slope` a LogNormal(0.7, 0.4) prior, chosen together so the prior optimal frequency has a mean of 2.1 and a 90% interval of 1.0 to 4.4 (F23). When the KPI is not revenue and revenue per KPI is unknown, one ROI prior is shared so the paid-media share of the KPI has a prior mean of 40% and a standard deviation of 20% (F23).

**ROI as the parameter `[M]`.** Meridian can be re-parameterised so that a channel's ROI, marginal ROI or contribution is itself a parameter with a prior. ROI is the channel's incremental outcome, summed over geos and periods, divided by its spend; the contribution prior differs only by dividing by the total observed outcome; mROI is the effect of a 1% spend increase divided by 1% of spend. Putting the same prior on every channel's ROI treats channels equally, and a common mROI prior also regularises the budget shifts the optimiser recommends (F24). The default for paid media is a ROI prior of LogNormal(0.2, 0.9) (F21). Setting a prior on ROI induces a prior on β that is no longer independent of α, slope and `ec`, but any prior on ROI can be used (F24).

**Reading the default `[I]`.** Worked example 5 computes what the default ROI prior says, and finds that the page's two stated ranges ("80% between 0.5 and 6.0", "95% between 0.25 and 9.0") are shares between the two bounds, not central intervals.

**Worked example 5.**

<!-- example:roiprior -->
Inputs: the default prior LogNormal(0.2, 0.9) and the figures in the middle column are the ones Meridian's default-priors page prints (F21). The right column is computed here.

| Quantity | Documentation says | Computed |
|---|---|---|
| Mean | 1.83 | 1.83 |
| Median (half above) | 1.22 | 1.22 |
| Share between 0.5 and 6.0 | 80% | 80.1% |
| Share between 0.25 and 9.0 | 95% | 94.8% |
| Share below 10.0 | 99% | 99.0% |
| Central 80% interval | (not stated) | 0.39 to 3.87 |
| Central 95% interval | (not stated) | 0.21 to 7.13 |

- The page's "80% between 0.5 and 6.0" and "95% between 0.25 and 9.0" hold as the share between those two bounds, not as central intervals; the central intervals are the last two rows `[I]`.
- The page's 95% range holds to 94.8%, close but not exact `[I]`.

Building a LogNormal from a mean and a standard deviation, with the example values in Meridian's calibration page (mean 1.0 and 3.0, standard deviation 0.3 and 2.0; F31) and the formula in its code (F45):

| Mean | Standard deviation | mu | sigma | Share of ROI above 6 | Median |
|---|---|---|---|---|---|
| 1.0 | 0.3 | −0.043 | 0.294 | 0.0% | 0.96 |
| 3.0 | 2.0 | 0.915 | 0.606 | 7.4% | 2.50 |

- For comparison the default prior puts 3.8% of its weight above an ROI of 6. The documentation's advice is to give very low weight to values that past experiments never showed (F26); which prior does that depends on what your experiments showed, not on a number we can supply `[I]`.
<!-- /example:roiprior -->

Sources: F21, F22, F23, F24, F31, F45.

### 4.7 From prior to posterior

**Google states `[M]`.** Meridian is a Bayesian regression: the prior encodes belief before the data, the likelihood (the model above) says how probable the data are for each parameter value, and the posterior combines them. All coefficients and curve parameters are estimated together by MCMC, and the uncertainty of every parameter flows into the credible intervals for ROI and other results (F4). Informative priors need a lot of data to overturn; uninformative ones have little influence (F4).

**Standard theory `[T]`.** For the simplest case, one unknown mean with a normal prior and a normal measurement of known spread, the posterior is also normal (Gelman, Carlin, Stern, Dunson, Vehtari and Rubin, *Bayesian Data Analysis*, 3rd edition, CRC Press, 2013, section 2.5) (F46). Its precision (one over the variance) is the prior's precision plus the data's, and its mean is the precision-weighted average of the prior mean and the data:

```
1/τ₁² = 1/τ₀² + 1/σ²
μ₁    = (μ₀/τ₀² + y/σ²) / (1/τ₀² + 1/σ²)
```

With n independent measurements, 1/σ² becomes n/σ², and the posterior depends on the data only through their average (F47). When there is no closed form, the same book approximates the posterior on a grid of values by multiplying prior and likelihood at each point and normalising, with a warning that a grid too coarse distorts the answer (F48).

**Meridian and the textbook case `[I]`.** Meridian's whole model has no closed form, so it samples. But the textbook case shows what to expect: a tight prior (small τ₀) keeps the answer near the prior; a loose one lets the data decide; and more data always narrows the posterior. Google says the same in words: the prior's standard deviation sets how much weight the initial belief gets against the data, and strong data will overrule a prior (F26).

**Worked example 6.**

<!-- example:conjugate -->
Inputs: illustrative input, not a benchmark. One measurement of 3.0 with a known standard error of 1.0, and a prior with mean 1.0. The updating rule is the textbook one for a normal prior and a normal measurement (F46).

Same data, three prior spreads:

| Prior standard deviation | Weight of the prior in the posterior mean | Posterior mean | Posterior standard deviation |
|---|---|---|---|
| 0.3 | 91.7% | 1.17 | 0.29 |
| 1.0 | 50.0% | 2.00 | 0.71 |
| 3.0 | 10.0% | 2.80 | 0.95 |

The prior's spread is 1.0; the same measurement repeated n times (F47):

| Measurements n | Weight of the prior in the posterior mean | Posterior mean | Posterior standard deviation |
|---|---|---|---|
| 1 | 50.0% | 2.00 | 0.71 |
| 4 | 20.0% | 2.60 | 0.45 |
| 16 | 5.9% | 2.88 | 0.24 |

- A tight prior (0.3) keeps the answer near its own mean; a wide one (3.0) lets the data dominate. This is the textbook version of Meridian's statement that the prior's standard deviation sets how much weight the initial belief gets (F26) `[T]` `[I]`.
- The weight of the prior is its precision (1 ÷ variance) over the total precision, and the posterior precision is the sum of the two, so more data always narrows the posterior `[T]` (F46).
- Meridian's full model has many parameters and no closed form, so it samples the posterior with MCMC (F4). This one-parameter case only shows the direction in which a prior and data pull `[I]`.
<!-- /example:conjugate -->

Sources: F4, F26, F46, F47, F48.

### 4.8 Calibration with experiments

**The idea `[M]`.** Calibration means using experiment results and other domain knowledge to set channel-specific priors; a calibrated prior acts as a "guardrail", and Google warns that flat priors can let a low-spend channel appear to drive large revenue (F25). It also says there is no single formula that turns an experiment into a prior, and that an experiment and the model measure slightly different things: the model's counterfactual is zero spend, an experiment may compare against another level, and translating one into the other adds uncertainty beyond the experiment's standard error (F25). Before using an experiment, ask about its recency, duration, media granularity, population, complexity (a mix of channels is hard to read) and estimand (F26). Google's advice on strength: set a weak prior when intuition is weak, a tight one when you have several consistent experiments, and plot the prior and check its percentiles (F25, F26).

**The CalibrationBuilder `[M]`.** To automate this, Meridian provides a `CalibrationBuilder`. It works in four steps: register each experiment (a Meridian GeoX result, from which the point estimate, standard error, spend and dates are read, or a generic experiment entered by hand), adjust it for spend, recency and duration, merge the adjusted experiments with Bayes' rule, and fit a LogNormal, Gamma or Normal distribution to the result as the channel's ROI prior (F27). It is meant for lift experiments against a zero-spend counterfactual; Google does not recommend entering marginal-lift experiments (F27).

**The adjustments `[M]`.** For one experiment, with point estimate μ_exp and standard error σ_exp (F28, F29):

```
μ_adj = (γ_duration + γ_user) · μ_exp
σ_adj = σ_exp · sqrt( 1 + τ_spend + τ_recency + τ_duration + τ_user )

spend:     τ_spend   = (1 − r) / r,   r = min(experiment's daily spend, channel's daily spend) / max(…)
recency:   λ = 0.5^(w / 52),  τ_recency = (1 − λ) / λ,   w = weeks from the experiment's end to the model's last date
duration:  p = share of the decay weights falling in the experiment's D weeks (over a window of L + 1)
           γ_duration = 1 / p,   τ_duration = max((1 − p)/p, 0)
```

The user terms default to zero. The builder's defaults are geometric decay, α = 0.5 and L = 8, and recency uses a 52-week half-life; if the model ends before the experiment there is no recency adjustment (F28, F29). For a geometric decay and an experiment longer than the window, the tail of the geometric series is added to p, so γ_duration falls below 1 (F29).

**Merging `[M]`.** Each adjusted experiment is treated as a noisy observation of the true ROI: μ_adj ~ Normal(ROI, σ_adj²). The posterior is proportional to a baseline prior times the product of these normal likelihoods. If no baseline prior is given, an improper flat prior on ROI above zero is used and the mass below zero is discarded, which pushes the posterior mean upwards when an estimate is small or noisy; the builder computes the posterior on a grid of 10,000 points and then fits a distribution family by minimising cross-entropy (F30). The default LogNormal(0.2, 0.9) is used only for channels given no custom prior (F30).

**The geo part.** If the experiment is a geo experiment, how its estimate and standard error arise (geo-based regression, time-based regression, Trimmed Match, Meridian GeoX) is on the [lift-test page, section 4.5](lift-tests.md#45-geo-experiments-regions-not-people); Meridian GeoX is Google's open-source tool for designing and analysing geo experiments, whose results can be turned into priors, and its documentation gives no numeric rules (F51, F52, F53).

**Worked example 7.**

<!-- example:calibration -->
Inputs: illustrative input, not a benchmark, for the two experiments (ROI estimate, standard error, spend ratio r, weeks between the experiment's end and the last modelled date, duration in weeks). The adjustment formulas and the builder's defaults (geometric decay, alpha 0.5, max lag 8, a 52-week half-life) are the documentation's (F28, F29). The last column of the first table is the adjusted standard error σ_adj; the one before is the adjusted mean μ_adj.

|  | Estimate | Standard error | τ spend | λ | τ recency | Capture p | γ duration | τ duration | Adjusted mean | Adjusted standard error |
|---|---|---|---|---|---|---|---|---|---|---|
| Experiment 1 | 2.00 | 0.50 | 1.000 | 0.7071 | 0.414 | 0.9393 | 1.0646 | 0.0646 | 2.129 | 0.787 |
| Experiment 2 | 3.00 | 1.00 | 0.000 | 1.0000 | 0.000 | 1.0000 | 1.0000 | 0.0000 | 3.000 | 1.000 |

- Experiment 1 covers half the channel's daily spend, ended half a year before the model's last date and lasted 4 of the 9 weeks the decay window spans, so its estimate is scaled up and its standard error widened. Experiment 2 matches on all three, so nothing is adjusted `[I]` (F28, F29).

Merging them by Bayes' rule on a grid of 10,000 points (our re-implementation of the documentation's description, F30; ROI above 0 only):

| Posterior for the ROI | Mean | Standard deviation | 10th percentile | Median | 90th percentile |
|---|---|---|---|---|---|
| Experiment 1 alone, flat prior on ROI > 0 | 2.137 | 0.769 | 1.14 | 2.13 | 3.14 |
| Both experiments, flat prior on ROI > 0 | 2.462 | 0.612 | 1.67 | 2.46 | 3.25 |
| Both experiments, baseline prior LogNormal(0.2, 0.9) | 2.169 | 0.615 | 1.37 | 2.17 | 2.97 |

- With a flat prior and no truncation the textbook precision-weighted combination (F46) gives a mean of 2.462 and a standard deviation of 0.619; the grid mean above is 2.462 and its standard deviation 0.612. The means agree; the grid's spread is slightly smaller because it keeps only the middle 99.8% of the posterior and discards the mass below zero (F30) `[T]` `[I]`.
- Merging pulls the mean towards the more precise experiment (the adjusted standard errors are 0.787 and 1.000), and the posterior is narrower than either `[I]`.
- A baseline prior is multiplied in like one more experiment: here it moves the posterior mean from 2.462 to 2.169 `[I]` (F30).
- The builder then fits a LogNormal, a Gamma or (if the baseline prior allows negatives) a Normal by minimising cross-entropy (F30). For a LogNormal that fit has a closed form, the mean and standard deviation of ln ROI under the grid posterior: mu = 0.867, sigma = 0.272 for the flat-prior merge. Whether Meridian would pick the LogNormal or the Gamma was not computed `[I]`.
<!-- /example:calibration -->

**What the builder cannot do `[I]`.** A prior built from experiments is only as good as the experiment and its fit to the model's window and channel definition. The flat-prior merge in the example gives a posterior mean above the first experiment's own estimate once the second, larger one is added: this is Bayes' rule at work, not a sign of error. And because a calibrated prior is set on the whole modelling window, Google recommends using `roi_calibration`, which limits the prior to a sub-period, only in special cases, noting it "does not necessarily improve estimation of the overall ROI" (F25, F26).

Sources: F24, F25, F26, F27, F28, F29, F30, F46, F47, F51, F52, F53.

### 4.9 Reading the outputs

**Incremental outcome, ROI, mROI and response curves `[M]`.** Incremental outcome is what a channel caused, against a counterfactual of no activity. ROI is the incremental outcome at historical spend divided by spend; mROI is the return on the next unit of spend above the historical level; a response curve scales a channel's historical spend up or down by a factor, keeps its flighting pattern and holds the other channels fixed. Google's rule of thumb: use ROI to judge past performance, response curves to plan future budgets, and mROI to judge saturation, a much lower mROI than ROI meaning the channel is saturating at its historical level (F35). Two cautions: the ROI numerator includes lagged effects of media before the period but excludes the later effect of media inside it (this matters more for short periods), and the zero-spend counterfactual and any point beyond historical spend are extrapolation, riskier the further out (F36).

**Worked example 8.**

<!-- example:response -->
Inputs: illustrative input, not a benchmark. One geo, 12 periods of steady media of 1.0 scaled unit, a cost of 10 per unit, coefficient beta = 60 (outcome per unit of the saturated value), geometric decay alpha 0.5, max lag 8, ec 1.0, slope 1, Hill after adstock. The ROI, mROI and response-curve definitions are Meridian's (F24, F35).

| Spend scaled by | Spend | Incremental outcome | ROI (incremental ÷ spend) | mROI (a 1% spend rise ÷ 1% of spend) |
|---|---|---|---|---|
| 0.5× | 60 | 225.2 | 3.753 | 2.554 |
| 1.0× | 120 | 342.1 | 2.851 | 1.476 |
| 1.5× | 180 | 414.0 | 2.300 | 0.963 |
| 2.0× | 240 | 462.7 | 1.928 | 0.678 |
| 3.0× | 360 | 524.8 | 1.458 | 0.389 |

- The curve is each row's incremental outcome as spend is scaled up or down with the same flat pattern and the other channels held fixed, which is how the documentation says a response curve is built (F35) `[I]`.
- ROI and mROI both fall as spend rises, and mROI sits below ROI at every row: the channel is saturating. The documentation reads a gap of this kind as a sign of saturation (F35) `[I]`.
- The documentation's shoe-store line gives ROI as 2.50: 25,000 of incremental sales on 10,000 of spend (F35).
- At the 1.0× row the effect inside the 12 periods is 342.1; media in the last 8 periods would still produce a further 44.9 after the window, which the ROI numerator leaves out (11.6% of the total effect). The documentation warns that this matters more for short periods (F36) `[I]`.
<!-- /example:response -->

**The health checks `[M]`.** Meridian's reviewer returns PASS, REVIEW or FAIL for each check (F37, F38):

| Check | PASS | REVIEW | FAIL | What it says |
|---|---|---|---|---|
| Convergence (largest R-hat over all parameters; Gelman and Rubin 1992) | below 1.2 | none | 1.2 or more | Whether the chains agree |
| Negative baseline (posterior probability that the aggregate baseline is negative) | below 0.2 | 0.2 to 0.8 | above 0.8 | A failing value suggests the model over-credits treatments |
| Posterior predictive p-value (on the total outcome) | 0.05 or more | none | below 0.05 | Whether the data look like a draw from the model |
| R-squared | above 0 | 0 or below | none | Fit for comparison; REVIEW often means an informative prior is in conflict with the data |
| Prior-posterior shift of ROI (bootstrap, 0.05 level) | all channels shift | any channel with no shift | none | Whether the data taught the model anything for that channel |
| ROI consistency (posterior mean ROI against the 1st to 99th percentile of its custom prior) | all channels inside | any channel outside | none | Whether the posterior sits in the extreme tail of what you believed |

`[M]` for every threshold in the table (F37, F38, F55). The table lists the six checks Google runs on these pages; the prior-posterior shift and ROI-consistency checks run only when ROI priors are used (and ROI consistency only for custom priors) and are skipped otherwise (F55). Google calls an R-hat below 1.2 a guide, "not a strict threshold" (F55). Google adds that fit measures are for comparison, that the best fit is not always the best causal model (organic growth that rises with spend can be fitted and wrongly credited to the ads), and that when a channel's posterior equals its prior the data were weak or the prior strong, in which case Google says the best remedy is often to merge a low-signal channel with a related one, and, failing that, to keep it with a reasonable prior rather than drop it (F54) `[M]`.

**What to ask of each output `[I]`.** ROI: is it near what your experiments showed? The interval: how wide is it relative to the ROI? mROI against ROI: is the channel saturating? The baseline: is it plausible, and is it ever negative? The prior-posterior shift: where the posterior sits on the prior, the answer is the prior.

Sources: F35, F36, F37, F38, F54, F55.

### 4.10 Budget optimisation

**Google states `[M]`.** For channels without reach and frequency data (F32, F33):

- The optimiser assumes each channel's **flighting pattern** (its relative allocation across geos and periods) stays fixed and that **cost per media unit** does not depend on the channel's budget.
- A budget b_i for a channel scales its historical media units by b_i / c_i, in every period including the lag window before the start. The objective is the **posterior mean of the expected outcome** over the MCMC draws. The outcome includes lagged effects from media before the window starts and excludes lagged effects beyond its end.
- A **fixed-budget** scenario maximises the expected outcome for a given total. A **flexible** scenario lets the total vary, subject to either a target ROI on the total or a minimum marginal ROI on every channel.
- Channel bounds are written as the non-optimised spend times a lower bound between 0 and 1, up to the same times an upper bound above 1.
- Google's interpretation page says that, in general, the optimised ROI will always be at least as high as the current ROI (F34).

The documentation's outputs are a scenario summary, the change in spend per channel, the optimised allocation, the incremental outcome by channel, response curves marking current and optimised spend, and, for reach-and-frequency channels, an optimal frequency plot (F34). Optimal frequency does not depend on the budget allocation in Meridian's specification (F34).

**Our reading `[I]`.** At the best split for a concave response, channels no bound holds back have about the same marginal return. Because the objective averages over draws, the best split can differ from the best split on the average draw.

**Worked example 9.**

<!-- example:optimiser -->
Inputs: illustrative input, not a benchmark. Channel A spends 20 a period and B 10 for 12 periods; each has three posterior draws of (beta, ec): A [(60.0, 12.0), (75.0, 16.0), (90.0, 20.0)] and B [(35.0, 6.0), (50.0, 8.0), (65.0, 10.0)]. Slope 1, geometric decay 0.5 and max lag 8. Each channel's flighting is kept and scaled by b ÷ historical budget, and the objective is the mean of the expected outcome over the draws, as the documentation describes (F32). We search whole-number splits; this is not Meridian's optimiser.

| Plan | Spend A | Spend B | Expected outcome (mean over draws) | Outcome per unit spent | mROI A | mROI B |
|---|---|---|---|---|---|---|
| Current | 240 | 120 | 787.8 | 2.188 | 0.912 | 1.218 |
| Best fixed-budget split | 217 | 143 | 791.2 | 2.198 | 1.012 | 1.006 |

- The total of 360 is held fixed and each channel stays between 0.5 and 2.0 times its current spend (F33; the bounds are ours). The optimised outcome is at least the current one here because the current split is inside the search `[I]`; Google says that, in general, the optimised ROI is at least the current ROI (F34).
- Where no bound binds, the best split has equal mROI across channels: otherwise a unit moved from the lower to the higher would add outcome `[I]`. Here A's bounds are 120 to 480 and B's 60 to 240, the optimum A = 217 sits inside both, and mROI A is 1.012 against B 1.006 `[I]`.
- Flexible scenario with a minimum mROI of 1.0 on every channel (our threshold): the largest spend meeting it is A 219.6 and B 143.8, a total of 363.3 against 360, with an outcome of 794.6. A flexible plan can ask for more or less money than you have `[I]` (F33).
- Averaging the outcome over the draws is not the same as using the average draw: at current spend the mean over draws is 787.8 and the outcome from the mean draw is 795.5. Two things differ between them: beta and ec rise together across these draws (big effects come with late saturation), and the curve is not straight in ec. With beta held at its mean and only ec varying the figure would be 802.9, above the mean-draw figure, so the bend of the curve alone pushes the average up and the co-movement of beta and ec pulls it down `[I]`.
<!-- /example:optimiser -->

Sources: F32, F33, F34.

### 4.11 Two options: reach and frequency, and paid search

**Reach and frequency `[M]`.** For any channel with reach and frequency data, Meridian can model the channel from them instead of one media metric: Hill is applied to average frequency, the result is weighted by reach and then adstocked, which allows an S shape in frequency; our reading is that the best average reach for cost can then be above one `[I]` (F39). Reach and frequency must be at the same geo and time granularity as the KPI, and the MMM Data Platform supplies them for YouTube (F39). The default priors on `ec` and `slope` are set so the prior optimal frequency is about 2.1 (F23).

**Paid search `[M]`.** Google Query Volume is often a confounder between paid search and sales: demand drives both queries and ad volume, and not controlling for it can overstate paid search. Meridian takes it as a control variable, scaled by geo population, with brand and generic searches as separate channels and separate query controls; the page says there is no consistent view on whether clicks or impressions are the better media unit (F40).

Sources: F23, F39, F40.

## 5. What Google states, what is theory, what is not stated

### 5.1 What Google states (`[M]`, `[E]`)

- What Meridian is, the three questions it answers and its three stages (F1, F3); the model equation, hierarchy, knots, adstock and Hill functions, and defaults (F5–F13); the data it needs, its scaling and the data-size examples (F14–F20); the default priors, the ROI parameterisation and the calibration page's advice (F21–F26); the CalibrationBuilder's four steps and every adjustment formula (F27–F30); the ROI, mROI and response-curve definitions and their cautions (F35, F36); the health-check thresholds (F37, F38); the optimiser's assumptions, objective and scenarios (F32–F34); the reach-and-frequency and paid-search options (F39, F40).
- Repository facts: licence, status, version and the two Python statements (F42, F43); the archived LightweightMMM and its pointer to Meridian (F44); the lognormal helper's formula in code (F45).
- The home page says Meridian GeoX results can become priors (F50); the GeoX pages are covered on the [lift-test page](lift-tests.md#45-geo-experiments-regions-not-people) (F51, F52, F53).

### 5.2 Standard theory (`[T]`)

The normal-prior, normal-measurement update, its precision rule, the many-measurement version and the grid approximation (F46, F47, F48). The calibration builder's merge is the same rule applied to experiments with different standard errors, which we state as our own extension `[I]`. The R-hat that Meridian uses is Gelman and Rubin's (1992), cited by Google's page; we did not read that paper, so the threshold is `[M]` only (F37).

### 5.3 What the documentation leaves unstated (we looked and did not find it, `[I]`)

- A **tested accuracy figure** for Meridian against experiments or simulations, or a typical credible-interval width. The pages say the width depends on the data and tell you to read it from your own model (F18).
- **Default values for the optimiser's channel bounds.** The pages give the form (a lower bound between 0 and 1, an upper bound above 1) and no default (F33).
- **Default MCMC settings.** The code read has no defaults for `n_chains`, `n_adapt`, `n_burnin` and `n_keep` (F45); how many draws are enough was not found in the pages read.
- **What the experiment-to-prior adjustments assume about a wrong experiment.** The adjustments widen a prior for spend, age and length; none corrects a biased estimate (F28, F29).
- **Which fit distribution wins** (LogNormal, Gamma or Normal) for a given experiment: the builder picks by cross-entropy, but its outcome was not computed here (F30).
- **A step-by-step run guide on this page.** The user-guide pages (installing, supported data formats, running the model, budget scenarios, scenario planner), the pages on model fit, baseline, refreshing a model, knots, controls, organic media, holdouts, full-funnel and time-varying media effects, the "how to choose prior types" guide and the research papers the model cites (Jin et al. 2017, Sun et al. 2017, Zhang et al. 2023, "Media Mix Model Calibration With Bayesian Priors") were **not read** for this page. Statements about them come only from other pages' summaries (F5).
- Whether the Python statements in the README and `pyproject.toml` (3.11 to 3.13 against 3.10 or later) differ because of different tested ranges (F43).

### 5.4 Where Meridian differs from Robyn, only where both documents state it

Meridian's pages read do not mention Robyn. The rows below set a statement on Meridian's pages beside a statement on [Robyn's page](../../meta/maths/robyn-mmm.md) (Meta's counterpart, card M-09), each from its own documentation `[M]` `[E]`; the comparison itself is ours `[I]`.

| Part | Meridian (Google's documentation) | Robyn (Meta's documentation, as read on the Robyn page) |
|---|---|---|
| Estimation | Bayesian: priors on every parameter, MCMC posterior (F4) | A ridge regression, with the curve settings searched by an optimiser ([Steps 2 and 6](../../meta/maths/robyn-mmm.md#step-2-the-regression)) |
| Carry-over | A weighted average with weights summing to one, geometric or binomial (F9, F11) | Geometric or Weibull; the geometric version adds a share of the previous adstocked value ([Step 3](../../meta/maths/robyn-mmm.md#step-3-carry-over-adstock)) |
| Saturation | Hill with half-saturation `ec` scaled by the median non-zero media per capita (F9, F15) | Hill with the half-way point set as a share of the largest adstocked value in the window ([Step 4](../../meta/maths/robyn-mmm.md#step-4-shrinking-returns-the-hill-curve)) |
| Regions | Geo-level hierarchical model, with a national model as the one-geo case (F5, F20) | The Robyn paper says it does not use panel data ([section 5.3](../../meta/maths/robyn-mmm.md#53-limits-stated-by-robyns-authors-and-one-preprint)) |
| Experiments | Become priors, widened for spend, age and length (F27–F30) | Compared with the model through a third error and entered as point estimates ([Step 7](../../meta/maths/robyn-mmm.md#step-7-calibration-with-experiment-results)) |
| Uncertainty | Credible intervals from the posterior (F4) | An interval from resampling the models of a cluster ([Step 9](../../meta/maths/robyn-mmm.md#step-9-reading-the-outputs)) |
| Many answers | One posterior (F4) | A set of candidate models to choose from ([Step 8](../../meta/maths/robyn-mmm.md#step-8-the-pareto-front-and-choosing-a-model)) |
| Data length | Two years of weekly data for geo models, three for national ones (F17) | At least two years of weekly data ([Step 1](../../meta/maths/robyn-mmm.md#step-1-the-data)) |

On LightweightMMM, Google's own migration page states the differences it counts: manual against built-in calibration, no reach and frequency against reach and frequency, a straight line plus sine waves against knots for trend and season, and NumPyro against TensorFlow Probability (F41) `[M]`.

## 6. What this means in practice

Only where the sources support it:

- Use a mix model to decide how to split money across channels, attribution for credit and lift tests for cause `[I]` (F1).
- Prepare geo-level weekly data with spend, a summable KPI, population and the controls you believe confound media and sales (price, promotions, and Google Query Volume for paid search) `[M]` (F16, F17, F40).
- Judge sufficiency by the width of the credible intervals your model returns, not by a fixed ratio of points to parameters `[M]` (F18).
- Keep the default concave slope unless you have a reason: the optimiser's global optimum depends on it `[M]` (F22).
- Calibrate with experiments you can defend, and enter them with their real spend, dates and standard errors, so the builder's adjustments are right; plot the resulting prior before you run the model `[M]` (F25, F26, F28, F29).
- Check convergence, the baseline and the prior-posterior shift before reading any ROI `[M]` (F37, F38).
- Read the ROI interval, not only its centre, and read mROI against ROI to see saturation `[M]` (F35).
- Treat an optimiser split as a model's recommendation under fixed flighting and constant cost per unit, and move money in steps `[I]` (F32).
- Write down the Meridian version, the data window, the priors and the prior types, so the result can be rebuilt `[I]`.

## 7. Related modules

- [10 Measurement and attribution](../10-measurement.md): experiments, Conversion Lift and Meridian (sections 2.6, 2.7 and 2.10).
- [Lift tests and experiments](lift-tests.md): how experiment estimates and their intervals arise, including the geo methods behind Meridian GeoX.
- [Attribution and modelled conversions](attribution.md): how credited conversions are counted, which is not the same as caused ones.
- [14 Glossary](../14-glossary.md#meridian): the Meridian and marketing-mix-model entries.
- [15 Sources and changelog](../15-sources-changelog.md).
- Meta's counterpart: [Media mix modelling with Robyn](../../meta/maths/robyn-mmm.md).

## 8. Sources

Fact numbers resolve through [`../research/source-maps/maths-meridian-mmm.json`](../research/source-maps/maths-meridian-mmm.json) to `google/research/facts.jsonl`.

- Meridian documentation on developers.google.com/meridian, read on 2026-12-17: the home page and the introduction; Bayesian inference; the model specification; media saturation and lagging; the adstock-decay and max-lag pages; configure the model; input data; collect your data; amount of data needed; geo-level modelling; national-level modelling; default prior distributions; ROI, mROI and contribution parameterisations; calibrate treatment priors; set custom ROI priors using past experiments; budget optimisation for channels without reach and frequency; interpret the optimisations; incremental outcome, ROI, mROI and response curves; model health checks; reach and frequency; paid search modelling; migrate from LightweightMMM. Meridian GeoX facts are reused from the lift-test page and from G-08.
- GitHub `google/meridian` (main at commit `020fe818`, 16 December 2026; README, CHANGELOG, `meridian/version.py`, `meridian/model/prior_distribution.py`, `meridian/model/model.py`) and `google/lightweight_mmm` (README, archived).
- Gelman, Carlin, Stern, Dunson, Vehtari and Rubin, *Bayesian Data Analysis*, 3rd edition (CRC Press, 2013), sections 2.4 and 2.5, read from the authors' electronic edition.
- Meta's counterpart page on Robyn, linked above, for the comparison in section 5.4 only.

Sources: F1–F55 (F49–F53 are reused from the G-08 and G-09 fact lists).
