# Media mix modelling with Robyn: how weekly totals become channel effects

Verified on: 2026-12-16 for the facts added for this page and the lift-test page (ids starting `m09` and `m08`); the older facts come from the library's earlier reading (30 November to 5 December 2026) · Robyn read: version 3.12.1 (CRAN, 2025-07-02), R package code at commit `5915aa9d` of the main branch (27 June 2025); the Python beta differs in places (Step 4) · Review: pending (the writer of this page is not its reviewer) · Every number in the worked examples is computed by [`examples/robyn-mmm.py`](examples/robyn-mmm.py), and its `--check` fails if the page and the script disagree.

This page explains **Robyn**, Meta's open-source tool for **media mix modelling**: which question it answers, what goes into it, what its model does step by step, and how to read what comes out. Formulas and defaults come from Robyn's own code and documents. They are tagged `[E]` because Robyn is Meta's open-source work. Robyn was not installed or run for this page, so nothing here is an observed result `[I]`. The page keeps apart what **Meta states** (`[M]`, `[E]`), what a peer-reviewed paper shows (`[T]`), what a preprint reports (`[P]`) and what **we infer or compute** (`[I]`). The tags are explained in [meta/README.md](../README.md#evidence-tags). Robyn changes between versions: its features page says it was updated in December 2024 on version 3.12.0, older than the code read here `[E]`. Check the version you run `[I]`.

Sources: F1, F2, F3.

## 1. The question this page answers

A business spends money on several advertising channels each week and knows what it sold each week. How much of those sales did each channel bring, and what would happen if the money moved?

Three kinds of tool answer three different questions `[I]`:

| Tool | Question it answers | What it uses | Where to read |
|---|---|---|---|
| Attribution | Which ad gets the credit for this counted conversion? | Events tied to a person's contacts with ads | [Attribution](attribution.md) |
| Lift test | Did this campaign cause extra results? | A random comparison with a group held back | [lift-test statistics](lift-tests.md) (card M-08) |
| Media mix model (MMM) | How much of total sales does each channel explain, and how does each respond to more money? | Totals over time, channel by channel | this page |

Robyn's guide says an MMM uses aggregated data, covers online and offline channels together with price, promotion and season, and can answer questions such as sales and return per channel, how to split a budget and where the next money should go. It contrasts this with multi-touch attribution, which relies on online signals, and says that for some questions an incrementality study or attribution fits better `[E]`. Robyn's homepage says it needs no personal data, cookies or Meta Pixel `[E]`. It reads patterns in totals and never observes who saw which ad, so on its own it shows association, not proof of cause `[I]`.

Sources: F4, F5, F6.

**The short answers (details and sources below):**

- Robyn explains each period's sales with a **ridge regression**: a base level, trend and season, other drivers, and each channel's spend or exposure after two reshapings `[E]`.
- **Adstock** carries an ad's effect into later periods. **Saturation** makes each extra unit of money add less `[E]`.
- An automatic search tries many settings for those reshapings and trades off two errors (three with experiment results). You get a set of candidate models and choose one `[E]`.
- Robyn's guide asks for at least two years of weekly data `[E]`.
- The outputs are a page of charts per model, a return figure and response curves per channel, and a budget allocator `[E]`.
- The result is only as good as the data and what you can check against experiments `[I]`.

Sources: F7, F8, F9, F10, F11, F12.

## 2. The idea in plain words

Imagine you have only a diary. Each line is one week: what you spent on each channel, what else was going on (a holiday, a price change, a promotion) and what you sold. You want to know what each channel did. Two things spoil a simple comparison `[I]`:

1. **An ad keeps working after its week.** Someone sees a TV spot this week and buys two weeks later, so this week's sales depend on earlier spend too.
2. **Money has shrinking returns.** The first part of a budget reaches new people; later parts reach many of the same people again.

Robyn first reshapes each channel's spend series to allow for both, then fits one weighted sum over all channels at once. The reshaping has settings that nobody knows in advance, and many different settings can explain the diary almost equally well. So Robyn does not return one answer. It returns several, shows what each gives up, and asks you to choose, ideally after checking against an experiment `[I]`.

**Words used on this page.**

- **Channel**: one medium you pay for, such as TV or Meta ads. **Organic** activity: your own unpaid activity, such as a newsletter.
- **Spend** is money; **exposure** is what it bought: impressions, gross rating points (GRPs, a measure of TV audience) or clicks (which Robyn's guide advises against, Step 1).
- **Dependent variable**: the result the model explains (revenue or conversions). **Independent variable**: anything used to explain it.
- **Regression**: choosing weights (**coefficients**) so that the weighted inputs add up to the result. **Ridge**: a regression that pulls the weights towards zero to keep them steady.
- **Adstock**: the carry-over of an ad's effect. **Saturation**: shrinking returns.
- **Baseline**: what sells without the things you steer.
- **Hyperparameter**: a setting chosen by searching, not fitted from the data directly (for example how fast an effect fades).
- **Calibration**: making the model agree with experiment results.
- **Pareto front**: the models that cannot be improved on one error without getting worse on another.
- **ROAS**: revenue per unit of spend. **CPA**: spend per conversion. **Marginal return**: what one more unit of spend adds.
- **Modelling window**: the stretch of data the model is fitted on.

## 3. Notation

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| *t* | A period: one day, week or month | time | `[E]` Step 1 |
| *y_t* | The dependent variable in period *t* | revenue or conversions | `[I]` |
| *x_t* | A channel's raw spend or exposure in period *t* | money or count | `[I]` |
| *a_t* | The same after adstock | as *x* | `[I]` |
| *θ* (theta) | Geometric carry-over rate | 0 to below 1 | `[E]` Step 3 |
| *k* (shape), *scale*, *λ_w* | Weibull shape, scale setting, and the scale turned into periods | none, none, periods | `[E]` Step 3 |
| *w_j* | Weibull weight for the effect *j* periods after the spend | none | `[E]` Step 3 |
| *α* (alpha), *γ* (gamma) | Saturation shape and half-way setting | none | `[E]` Step 4 |
| *I* | Half-way point: the adstocked value at which saturation is one half | as *a* | `[E]` Step 4 |
| *s_t* | Saturated value | 0 to 1 | `[E]` Step 4 |
| *β* | Coefficient of a variable | result per unit of input | `[E]` Step 2 |
| *λ* | Ridge penalty | none | `[E]` Step 2 |
| NRMSE (normalised root mean squared error), DECOMP.RSSD (decomposition root sum of squared distance), MAPE.LIFT (mean absolute percentage error against lift results) | The three errors | none | `[E]` Step 6 |

## 4. The derivation, step by step

### Step 1. The data

Robyn accepts daily, weekly or monthly data only `[E]`. Its analyst's guide gives these rules `[E]`:

- a minimum of two years of historical weekly data; with monthly data only, it strongly recommends more than two years, for example 4 to 5;
- about 1 independent variable per 10 observations, and rows about 7 to 10 times the number of columns; daily data for a six-month modelling window;
- weekly data is best practice and daily acceptable with extra checks; regional data (US media markets, called DMAs, or states) is best practice and national data acceptable; a variable with little variation or volume should probably be left out.

Sources: F13, F10, F14, F15.

The paper that introduces Robyn, by two Meta authors and two academics, says modelling usually needs at least two years of weekly data, or about 180 days of daily data, a case it calls less proven, and that spend must vary `[E]`. The code warns when there are fewer than 10 rows per independent variable `[E]`. Meta's 2019 guidance on mix modelling in general suggested 6 to 12 months for updated models, calibrated with experiments `[M, 2019-07-17]`; it is not about Robyn's settings `[I]`.

Sources: F16, F17, F18.

**What goes in** `[E]`:

- the date and the result (revenue or conversions);
- for paid media, exposure where possible, such as impressions or GRPs, using delivered figures and not planned ones; where no exposure figure exists, spend, as a last resort;
- organic activity, in its own group;
- other drivers, such as price and promotions.

On clicks the sources differ. The guide's data collection section says to avoid clicks for digital channels, because they miss view-through conversions (a person sees the ad, does not click and still converts). Its modelling section lists clicks among the exposure metrics, and the features page uses search clicks as an example `[E]`.

Sources: F19, F20, F21.

The guide also says to allow at least 4 weeks for data collection (time to gather the data, not a length of history `[I]`), to build separate models where brands or units set budgets separately, and to check the data against the media plan and for inputs that move together: "rubbish in, rubbish out" `[E]`.

Sources: F22, F23, F24.

**Exposure and spend.** Robyn's release notes for version 3.12.0 (19 December 2024) say that exposure measures are now preferred for fitting and converted to money with a **cost per exposure**: total spend divided by total exposure in the modelling window `[E]`. The analyst's guide still describes the older method, a fitted curve between spend and exposure (Michaelis-Menten); the release notes say that fit was deprecated `[E]`. Follow the code and the release notes `[I]`.

Sources: F25, F26, F20.

**Meta's own figures.** The Insights API has an MMM breakdown. It works at ad set level only and cannot be combined with other breakdowns `[M]`.

Sources: F27.

**The modelling window** can be a part of the data (the guide's example: 100 of 208 weeks), while trend, season and holiday terms are worked out from all of it `[E]`.

Sources: F28.

<!-- worked:data-size -->
**Example 1. How many variables the data can carry** `[I]` (arithmetic on the guide's ratio; the half-year window is an illustrative input, not a benchmark)

A window of half a year is <!--c:win_weeks-->26<!--/c--> weekly rows, or <!--c:win_days-->182<!--/c--> daily rows `[I]`. At one variable per <!--c:rows_per_var-->10<!--/c--> rows, weekly data carry about <!--c:vars_weekly-->2.6<!--/c--> variables and daily data about <!--c:vars_daily-->18.2<!--/c--> `[I]`. The other way round, <!--c:media_n-->10<!--/c--> media variables call for at least <!--c:rows_needed-->100<!--/c--> rows, or <!--c:rows_years-->1.9<!--/c--> years of weekly data, before counting anything else `[I]`.

Sources: F14, F17, F10.
<!-- /worked:data-size -->

### Step 2. The regression

Written out, the model for one period is a base level, plus each variable's coefficient times its value, plus an error `[I]`:

```
y_t = β_0 + Σ_media β · s_t + Σ_other β · z_t + error
```

Here `s_t` is a media channel's value (paid or organic) after adstock and saturation (Steps 3 and 4), and `z_t` is any other driver: trend, season, holiday, price and so on `[I]`.

The fit is a **ridge regression**, made with the glmnet library with its `alpha` set to 0 `[E]`. (glmnet's `alpha`, the mix between ridge and lasso, is not the saturation alpha of Step 4.) For that setting, glmnet's authors define the quantity being minimised as `[T]` (Friedman, Hastie and Tibshirani, *Journal of Statistical Software*, 2010):

```
(1 / 2N) · Σ_t (y_t − β_0 − Σ β · x_t)²  +  (λ / 2) · Σ β²
```

Here `x_t` stands for any input after reshaping (the `s_t` and `z_t` above), not raw spend `[I]`. The first part rewards a close fit to the *N* periods; the second charges for large coefficients. Ridge shrinks the coefficients of correlated predictors towards each other `[T]`. Media spends often rise and fall together, which is why a penalty helps `[I]`. The Robyn paper says ridge was preferred to lasso (another penalised regression) because ridge does not drop variables, on the premise that every media activity has some effect `[E]`.

Sources: F29, F30, F31.

**The penalty λ is searched too.** Robyn maps a number between 0 and 1 onto a range whose top is 0.1 times the top of a glmnet-style sequence of penalties and whose bottom is 0.0001 times that `[E]`. The analyst's guide still says Robyn takes `lambda.1se` and lets you adjust `lambda_control`; the code says that input was deprecated in version 3.6.0 `[E]`.

**Signs.** By default paid media and organic coefficients are held at zero or above, context variables are left free, and a negative base level is dropped and the model fitted again `[E]`.

**Shares.** Each variable's contribution is its coefficient times its reshaped value. A paid channel's **effect share** is its part of the paid channels' total `[E]`.

Sources: F29, F32, F33, F34, F35, F36.

<!-- worked:ridge-twins -->
**Example 2. Two channels that always move together** `[I]` (illustrative input, not a benchmark)

Suppose two channels are spent identically every period, so the data cannot tell them apart, and results rise by <!--c:twin_slope-->2<!--/c--> units for each unit of the standardised spend (rescaled to a spread of one). Under the quantity above, the two get equal coefficients, each the total slope divided by two plus λ `[I]`:

<!--table:ridge-->
| lambda | Coefficient of each twin | Sum of the two |
|---|---|---|
| 0 | 1.00 | 2.00 |
| 0.5 | 0.80 | 1.60 |
| 2 | 0.50 | 1.00 |
<!--/table-->

The first row is the value approached as the penalty goes to zero: then any split that adds up to the slope fits equally well. The penalty picks the even split and shrinks it `[I]`. Ridge gives a steady answer here, not a true one: if one channel did all the work, these data could not show it `[I]`. That is what experiments are for (Step 7). The penalty values are for the illustration, not values Robyn would use `[I]`.

Sources: F30.
<!-- /worked:ridge-twins -->

### Step 3. Carry-over: adstock

Each media channel's series first goes through an **adstock**, and you pick which kind: geometric or Weibull `[E]`.

**Geometric** has one setting, theta. The first period keeps its own value; each later period adds theta times the previous *adstocked* value `[E]`:

```
a_1 = x_1
a_t = x_t + θ · a_{t−1}
```

Robyn's features page writes it as the raw media of a period plus a rate times the *raw* media of the period before. The code carries the previous adstocked value `[E]`, so an effect fades over many periods, not one. Follow the code `[I]`.

The code allows theta from 0 to below 1 `[E]`. The docs give ranges they call anecdotal for weekly data: TV 0.3 to 0.8; out-of-home, print and radio 0.1 to 0.4; digital 0.0 to 0.3 `[E]`. Robyn's demo script uses these ranges for its channels `[E]`.

Those ranges are weekly. The demo script converts between weekly and daily rates with a power of 1/7 `[E]`: daily theta is roughly weekly theta to that power, so a weekly theta of <!--c:theta_w-->0.3<!--/c--> corresponds to a daily theta of <!--c:theta_d-->0.84<!--/c--> `[I]`. The script's own sentence names the direction of its example the other way round `[I]`.

Sources: F7, F37, F38, F39, F40, F41, F42.

<!-- worked:geometric -->
**Example 3. Geometric carry-over** `[I]` (inputs from Robyn's own code documentation: one pulse of <!--c:pulse_in-->100<!--/c--> with theta <!--c:pulse_theta-->0.7<!--/c-->, and <!--c:ser_n-->5<!--/c--> steady periods with theta <!--c:ser_theta-->0.5<!--/c-->)

<!--table:geo-->
| Period | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| One pulse of spend | 100 | 0 | 0 | 0 | 0 |
| Carried with theta 0.7 | 100.0 | 70.0 | 49.0 | 34.3 | 24.0 |
| Steady spend | 100 | 100 | 100 | 100 | 100 |
| Carried with theta 0.5 | 100.00 | 150.00 | 175.00 | 187.50 | 193.75 |
<!--/table-->

The steady series adds up to <!--c:ser_sum_out-->806.25<!--/c--> from <!--c:ser_sum_in-->500<!--/c--> spent. Robyn reports this ratio as the **inflation**, here <!--c:ser_inflation-->1.6125<!--/c--> `[I]`. If spend stayed steady for long, the adstocked value would settle at spend divided by one minus theta, here <!--c:ser_steady-->200<!--/c--> `[I]`. The docs' ranges then imply these long-run multipliers and half-lives (the time for a pulse to fall to one half) `[I]`:

<!--table:thetas-->
| Channel group | theta range | Long-run multiplier 1/(1 − theta) | Half-life in periods |
|---|---|---|---|
| TV | 0.3 to 0.8 | 1.43 to 5.00 | 0.58 to 3.11 |
| Out-of-home, print, radio | 0.1 to 0.4 | 1.11 to 1.67 | 0.30 to 0.76 |
| Digital | 0.0 to 0.3 | 1.00 to 1.43 | 0.00 to 0.58 |
<!--/table-->

Sources: F43, F44, F37, F40.
<!-- /worked:geometric -->

**Weibull** is a family of curves set by a shape and a scale; Robyn uses it only to draw how an effect fades or builds `[I]`. It has two settings, shape and scale, and comes in two versions `[E]`:

- The scale setting is first turned into a number of periods, *λ_w*: the point that far, as a fraction, between the first and last period of the data series, rounded. If shape or scale is 0, there is no carry-over `[E]`.
- **CDF version**: the share kept at each later step is one minus the Weibull cumulative distribution at that step, and the weight is the running product of those shares, starting at 1 `[E]`.
- **PDF version**: the weights are the Weibull density at periods 1, 2, and so on, rescaled so that the smallest becomes 0 and the largest 1. This allows a peak some time *after* the spend `[E]`.
- In both, the adstocked value adds up every earlier period's spend times the weight for its distance in time `[E]`.

```
λ_w      = round( 1 + (n − 1) · scale )          n = number of periods in the data
pweibull(j) = 1 − exp( −(j / λ_w)^k )
dweibull(j) = (k / λ_w) · (j / λ_w)^(k−1) · exp( −(j / λ_w)^k )
CDF:  w_0 = 1,   w_j = w_{j−1} · (1 − pweibull(j))
PDF:  w_j = dweibull(j+1), rescaled to run from 0 to 1
a_t = Σ_{j = 0 … t−1} x_{t−j} · w_j
```

The first line is our reading of R's default quantile rule `[I]`.

The docs recommend: CDF shape 0.0001 to 2; PDF shape 0.0001 to 10 (2.0001 to 10 if only a strong delayed peak is wanted); scale 0 to 0.1 for both. For the PDF curve the docs say a shape above 1 puts the peak after x = 0, shape 1 is plain exponential decay and a shape below 1 peaks at x = 0; it needs more search iterations. The code itself allows shape 0 to below 20 and scale 0 to 1. A comment in the demo script labels the CDF version as to be deprecated `[E]`. The demo script strongly recommends the PDF version when calibrating, and the features page recommends it for products with a longer conversion window `[E]`.

Robyn reads the PDF curve only at periods 1, 2 and so on, so the first weight is the density at 1. A shape above 1 therefore *can* put the peak after the first period; whether it does also depends on the scale. For example, shape <!--c:pk_shape-->1.5<!--/c--> with scale <!--c:pk_scale-->0.01<!--/c--> on <!--c:len_a-->104<!--/c--> weeks of data (a scale of <!--c:pk_lam-->2<!--/c--> periods) still peaks in period <!--c:pk_peak_week-->1<!--/c--> `[I]`.

Sources: F45, F46, F47, F48, F39, F49, F50, F51.

<!-- worked:weibull -->
**Example 4. The two Weibull versions** `[I]` (inputs from Robyn's code documentation: <!--c:ser_n-->5<!--/c--> periods of <!--c:ser_in-->100<!--/c--> with shape <!--c:wb_shape-->0.5<!--/c--> and scale <!--c:wb_scale-->0.5<!--/c-->, which here is <!--c:wb_periods-->3<!--/c--> periods)

<!--table:weibull-->
| Period (lag) | 1 (0) | 2 (1) | 3 (2) | 4 (3) | 5 (4) |
|---|---|---|---|---|---|
| Spend | 100 | 100 | 100 | 100 | 100 |
| CDF weight | 1.000 | 0.561 | 0.248 | 0.091 | 0.029 |
| CDF adstocked | 100.0 | 156.1 | 181.0 | 190.1 | 193.0 |
| PDF weight | 1.000 | 0.432 | 0.204 | 0.079 | 0.000 |
| PDF adstocked | 100.0 | 143.2 | 163.6 | 171.5 | 171.5 |
<!--/table-->

With a shape below one, both fade from the start. The PDF version's last weight is zero because the rescaling sets the smallest weight in the series to zero, so on a short series the tail is cut off `[I]`.

A delayed effect: one pulse, PDF version with shape <!--c:lag_shape-->3<!--/c--> and scale <!--c:lag_scale-->0.5<!--/c--> (illustrative input, not a benchmark). Scale <!--c:lag_scale-->0.5<!--/c--> is <!--c:scale_times-->5<!--/c--> times the docs' upper bound of <!--c:scale_max-->0.1<!--/c-->; it is used so that a table of <!--c:ser_n-->5<!--/c--> periods can show the delay `[I]`:

<!--table:lag-->
| Period | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| One pulse of spend | 100 | 0 | 0 | 0 | 0 |
| PDF adstocked, shape 3, scale 0.5 | 23.5 | 89.0 | 100.0 | 40.8 | 0.0 |
<!--/table-->

The effect is strongest in period <!--c:lag_peak_week-->3<!--/c-->, not in the period of the spend: <!--c:lag_first-->23.5<!--/c--> at once against <!--c:lag_peak-->100.0<!--/c--> at the peak `[I]`.

The same scale setting means a different number of periods on a longer data set: scale <!--c:scale_frac-->0.1<!--/c--> is <!--c:lam_a-->11<!--/c--> periods on <!--c:len_a-->104<!--/c--> weeks of data and <!--c:lam_b-->22<!--/c--> periods on <!--c:len_b-->208<!--/c--> weeks `[I]`.

Sources: F43, F45, F46, F47, F48.
<!-- /worked:weibull -->

### Step 4. Shrinking returns: the Hill curve

Each media channel's adstocked value then goes through a **Hill** curve `[E]`:

```
I = γ · max(a over the modelling window)
s = a^α / (a^α + I^α)
```

Up to R version 3.11.1 the half-way point was instead `min + γ · (max − min)`, and the Python beta still computes it that way `[E]`. The two rules agree only when the smallest adstocked value is zero `[I]`.

Sources: F52, F53, F54.

When the value *a* equals *I*, the result is one half. **Alpha** sets the shape: larger values give an S shape (slow, then steep, then flat), smaller values a C shape that flattens from the start. **Gamma** sets where the half-way point sits, as a share of the largest adstocked value `[E]`.

The features page recommends alpha 0.5 to 3 and gamma 0.3 to 1; a comment in the demo script gives gamma 0.01 to 1, so two Robyn sources differ. The code allows alpha above 0 and below 10, and gamma above 0 up to 1 `[E]`.

Adstock is computed on the whole data series; saturation uses the modelling window only `[E]`. Robyn also splits the saturated value in two: the Hill value of the carried-over amount alone (same half-way point), and the rest, counted as the immediate effect `[E]`.

Sources: F52, F55, F56, F39, F57.

<!-- worked:saturation -->
**Example 5. Saturation at given points** `[I]`

First, the example in Robyn's code documentation: a largest value of <!--c:hill_max-->200<!--/c-->, alpha <!--c:hill_alpha-->3<!--/c--> and gamma <!--c:hill_gamma-->0.5<!--/c-->, so the half-way point is <!--c:hill_infl-->100<!--/c--> `[I]`:

<!--table:hill_doc-->
| Adstocked spend | 100 | 150 | 170 | 190 | 200 |
|---|---|---|---|---|---|
| Saturated value | 0.500 | 0.771 | 0.831 | 0.873 | 0.889 |
<!--/table-->

The same half-way point with other alphas (illustrative spend points, not a benchmark):

<!--table:hill_alpha-->
| alpha | at 25 | at 50 | at 100 | at 200 |
|---|---|---|---|---|
| 0.5 | 0.333 | 0.414 | 0.500 | 0.586 |
| 1 | 0.200 | 0.333 | 0.500 | 0.667 |
| 2 | 0.059 | 0.200 | 0.500 | 0.800 |
| 3 | 0.015 | 0.111 | 0.500 | 0.889 |
<!--/table-->

Gamma is a share of the largest value in the window, so one unusually large week moves the curve `[I]`. If that largest value doubles from <!--c:a_max-->200<!--/c--> to <!--c:a_max2-->400<!--/c--> at the same gamma, the half-way point moves from <!--c:a_infl-->100<!--/c--> to <!--c:a_infl2-->200<!--/c-->, and (with alpha <!--c:alpha_ex-->2<!--/c-->) the saturated value at the old half-way point falls from <!--c:a_before-->0.500<!--/c--> to <!--c:a_after-->0.200<!--/c--> `[I]`.

Sources: F43, F52, F55.
<!-- /worked:saturation -->

### Step 5. Trend, season and holidays

Robyn uses **Prophet**, a time-series tool also from Meta, to split out the parts of sales that follow the calendar. The parts you list (trend, season, monthly, weekday, holiday) join the regression as extra inputs `[E]`. The weekday part is usable only with daily data `[E]`. The optional monthly term repeats every 30.5 days with Fourier order 5 (a setting for how wiggly the repeating shape may be) and daily seasonality is off `[E]`. A text-like (factor) variable is split into one yes/no column per value, those columns are fitted inside Prophet, and their effects are added back into one numeric input `[E]`. Holidays are those of one country you choose `[E]`.

The docs call the **baseline** the variables you cannot steer: trend, season, holidays, outside variables and the base level. Paid, organic, price and promotion variables count as steerable `[E]`.

Sources: F58, F59, F60, F61, F62, F24.

### Step 6. Searching the settings and measuring error

With geometric adstock each media channel has three settings (theta, alpha, gamma); with Weibull it has four (shape, scale, alpha, gamma). On top come the ridge penalty and train_size (the share of the data used for training in time-series validation). With <!--c:media_n-->10<!--/c--> media variables the docs count <!--c:hyp_geo-->32<!--/c--> settings with geometric adstock and <!--c:hyp_wb-->42<!--/c--> with Weibull `[E]`.

Nobody knows these in advance. Robyn lets **Nevergrad**, a search library, try them: it proposes values inside the bounds you give, the ridge model is fitted and the errors are measured `[E]`. The next proposals are informed by those results `[I]`. The defaults of `robyn_run` are the `TwoPointsDE` optimiser, 2000 iterations, 5 trials (independent repeats), seed 123, equal weights on the errors and no time-series validation `[E]`. The code warns below 2000 iterations or 5 trials, and with calibration data below 2000 iterations or 10 trials `[E]`.

Sources: F63, F8, F64.

The errors it trades off:

| Error | What it measures | How it is computed |
|---|---|---|
| NRMSE | how far predicted results are from actual ones | root of the mean squared error, divided by (largest actual − smallest actual) |
| DECOMP.RSSD | how far effect shares are from spend shares, over paid channels | √Σ(effect share − spend share)², then by default × (1 + share of paid channels whose effect share rounds to zero) |
| MAPE.LIFT | how far the model is from experiment results (only when calibrating) | average over studies of \|predicted − lift\| ÷ lift |

DECOMP.RSSD is unusual: it favours models that give channels effects roughly in line with their spend. Robyn's docs call it the business error, note that it is controversial, and give this example: with two channels taking 90% and 10% of spend, a model that gives them 10% and 90% of the contribution is implausible, and 70% and 30% more plausible `[E]`. It is a choice about which models to believe, not a measurement: a channel that really is far stronger than its spend share suggests is marked down `[I]`.

With time-series validation on, the data are split in time into train, validation and test parts and the validation error is the objective; otherwise it is the training error on all the data `[E]`. When an existing model is refreshed with new data (`robyn_refresh`), NRMSE covers only the new period, and DECOMP.RSSD changes meaning: it pulls effect shares towards the new period's spend shares and also compares the old and new baselines `[E]`.

Sources: F65, F66, F67, F68, F69, F70.

<!-- worked:errors -->
**Example 6. The two errors by hand** `[I]` (illustrative inputs, not a benchmark)

<!--table:nrmse-->
| Week | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Actual sales | 100 | 120 | 140 | 160 |
| Predicted sales | 110 | 115 | 150 | 150 |
| Error | -10 | 5 | -10 | 10 |
<!--/table-->

The root mean squared error is <!--c:rmse-->9.01<!--/c-->; divided by the range of actual sales, <!--c:range-->60<!--/c-->, NRMSE is <!--c:nrmse-->0.150<!--/c--> `[I]`.

DECOMP.RSSD for the docs' spend split and three possible answers (the third is ours):

<!--table:rssd-->
| Model | Spend shares | Effect shares | Distance | Zero effects | DECOMP.RSSD |
|---|---|---|---|---|---|
| Model P | 90% / 10% | 10% / 90% | 1.131 | 0% | 1.131 |
| Model Q | 90% / 10% | 70% / 30% | 0.283 | 0% | 0.283 |
| Model R | 90% / 10% | 100% / 0% | 0.141 | 50% | 0.212 |
<!--/table-->

Even after the penalty, the model that writes off the small channel scores better here than the middle one, because that channel had little spend to begin with `[I]`. A low DECOMP.RSSD is therefore not proof that a split is right `[I]`.

Sources: F65, F66, F68.
<!-- /worked:errors -->

### Step 7. Calibration with experiment results

An MMM can fit the history well and still give a channel's effect to another one, especially where spends move together or ads follow demand `[I]`. A good experiment measures one channel's effect over one period without that problem (how lift studies are sized and read is in [lift-test statistics](lift-tests.md), card M-08). Robyn takes such results as an input `[E]`:

- Each study is a row with `channel`, `liftStartDate`, `liftEndDate`, `liftAbs` (the extra result the test measured), `spend`, `confidence`, `metric` and `calibration_scope` (immediate or total).
- A study must lie inside the modelling window and measure the dependent variable. Robyn warns if its spend differs from the data by more than 10% or its confidence is below 0.8.
- For each study, Robyn takes the model's effect for that channel over the study dates, scales it to the study's length and compares it with the measured lift. In "immediate" scope, what carried over from spend before the study is removed first. The demo script recommends "immediate" for lift experiments, and Weibull PDF adstock when calibrating.
- The estimate must match the spend in the data. The demo's example: a channel usually spends USD 100K a week and the experimental holdout is 70%; enter the estimate for the USD 30K, not the USD 70K.

Robyn's guide recommends calibrating with Meta Conversion Lift or [GeoLift](lift-tests.md#step-8-geolift-when-you-cannot-split-people), run regularly, and says Robyn takes only point estimates (one number, no range), since an experiment measures one period and not the whole window `[E]`.

Sources: F71, F67, F72, F50, F73.

**What `confidence` means.** The demo script explains it in one comment on its example: "Confidence: if frequentist experiment, you may use 1 - pvalue" `[E]`. A frequentist experiment is one analysed with a p-value, which says how unusual the result would be if the ads did nothing `[I]`. In the code, the value sets off the warning below 0.8 and does not weight the calibration error, which compares only the predicted and the measured lift `[E]`.

Meta's lift results come from Bayesian models (ones that state how probable an effect is), and its reports carry both a probability of lift above zero (`conversions_confidence`) and a raw p-value (`conversions_raw_pValue`) `[M]`. Neither Robyn's files nor the Meta pages read say which to enter in Robyn `[I]`. The options are 1 minus the raw p-value, following the demo's wording, or the Bayesian probability itself; they measure different things, so record which one you used `[I]`. [Step 4 of the lift-test page](lift-tests.md#step-4-what-meta-reports-about-certainty) explains both.

Sources: F74, F71, F67, F75, F76, F77.

**Does calibration help?** The features page reports a simulation by winners of a 2022 Robyn hackathon in which calibrated models came closer to the true ROAS than uncalibrated ones; it points to an outside blog post, which was not read for this page `[E]`. The docs also cite research finding that a common MMM cannot reliably identify saturation parameters, and describe a beta **curve calibrator**, `robyn_calibrate()`, for the saturation curve `[E]`.

Sources: F78, F79, F80.

<!-- worked:calibration -->
**Example 7. The calibration error** `[I]` (the two measured lifts come from the example table in Robyn's demo script; the model's figures are illustrative, not a benchmark)

<!--table:cal-->
| Study (Robyn's demo) | Measured lift (liftAbs) | Model's effect (illustrative) | Error |
|---|---|---|---|
| facebook_S, 2018-05-01 to 2018-06-10 | 40,000 | 50,000 | 25% |
| tv_S, 2018-01-01 to 2018-03-01 | 120,000 | 108,000 | 10% |
<!--/table-->

MAPE.LIFT is the average of the two errors: <!--c:mape-->17.5%<!--/c--> `[I]`.

Sources: F72, F67.
<!-- /worked:calibration -->

### Step 8. The Pareto front and choosing a model

No single model is usually best on every error. Robyn narrows thousands of trial models down like this `[E]`:

1. **Candidates.** It keeps models whose NRMSE and DECOMP.RSSD are at or below their 90th percentiles and, when calibrating, whose calibration error is at or below the `calibration_constraint` quantile (default 0.1). The 90th percentile is the value that 90% of models are at or below; the 0.1 quantile keeps the 10% of models closest to the experiments `[I]`.
2. **Fronts.** The first front holds the models that no other candidate beats on both NRMSE and DECOMP.RSSD. Remove it, and the best of the rest form the second front, and so on.
3. **How many.** With `pareto_fronts = "auto"`, fronts are taken until they hold at least 100 models. The guide says the default output is three fronts; the code says "auto".
4. **Groups.** The kept models are grouped by how similar their settings are (k-means), into 3 to 10 groups. In each group the model with the smallest **error score** (a weighted length of the errors, each rescaled to 0 to 1, equal weights) is marked. The features page says 1 to 20 groups and a 5% cut-off; the code uses 3 to 10 and a `wss_var` of 0.06.

With calibration, the search optimises all three errors, but in the code read the fronts are drawn on the first two; the calibration error acts as the filter in point 1 and in the error score `[E]`.

**You choose.** The guide says statistical fit is only a tie-breaker `[E]`. Look at whether the shares and curves make sense and agree with what experiments showed `[I]`.

Sources: F81, F82, F83, F84, F85, F73, F9.

<!-- worked:pareto -->
**Example 8. Candidate models** (<!--c:cand_n-->7<!--/c--> of them) `[I]` (illustrative values, not a benchmark; no calibration, and the percentile filter is left out)

<!--table:pareto-->
| Model | NRMSE | DECOMP.RSSD | Front | Error score |
|---|---|---|---|---|
| A | 0.08 | 0.30 | 1 | 0.333 |
| B | 0.10 | 0.20 | 1 | 0.165 |
| C | 0.14 | 0.12 | 1 | 0.144 |
| D | 0.20 | 0.11 | 1 | 0.286 |
| E | 0.12 | 0.28 | 2 | 0.313 |
| F | 0.16 | 0.22 | 2 | 0.271 |
| G | 0.22 | 0.25 | 3 | 0.414 |
<!--/table-->

The first front holds models <!--c:front1-->A, B, C, D<!--/c-->: none of them is beaten on both errors. A fits best and has the split furthest from spend; D is the reverse. Treating all <!--c:cand_n-->7<!--/c--> as one group, the model marked would be <!--c:winner-->C<!--/c-->, which has the smallest error score `[I]`.

Sources: F81, F84.
<!-- /worked:pareto -->

### Step 9. Reading the outputs

**The one-pager.** Robyn exports one page of charts for each Pareto model `[E]`:

| Chart | What it shows | A question to ask of it (`[I]`) |
|---|---|---|
| Response decomposition waterfall | how much of the result each variable contributes | Is the baseline believable? |
| Actual versus predicted | the fit over time | Are there long runs of misses? |
| Spend share against effect share, with ROAS | which channels get more effect than money | Which surprises should be tested? |
| Bootstrapped ROAS or CPA by cluster | the spread across similar models | How wide is it? |
| Adstock decay | how long effects last | Is that plausible for the channel? |
| Immediate versus carry-over | how much of the effect comes from earlier periods | |
| Saturation curves (grey area: carry-over; dot: average spend) | where each channel sits on its curve | Is a point far beyond anything spent before? |
| Fitted against residual | whether the errors have a pattern | |

Sources: F11.

**Return figures.** The one-pager's caption gives a total ROAS: the paid channels' response divided by their spend over the modelling window (total CPA is the reverse) `[E]`. The guide defines a channel's ROI as its incremental revenue divided by its spend `[E]`. R² is the share of the period-to-period ups and downs that the model reproduces `[I]`. The one Robyn prints is adjusted, that is, lowered for extra inputs `[E]`; the guide's rule of thumb is below 0.8 not ideal, 0.8 to 0.9 acceptable, above 0.9 ideal `[E]`. A high R² says the line follows the history. It does not say the split between channels is right `[I]`.

Sources: F86, F87, F88, F89.

**The interval.** For each cluster, the ROAS or CPA values of its models are resampled 1000 times; the interval drawn is the cluster mean plus or minus the 97.5% t value times the bootstrap standard error times the square root of the number of models `[E]`. Robyn titles it a bootstrapped 95% CI, and a lower end at or below zero is shown as zero `[E]`. The t value is the multiplier for a 95% two-sided interval, about two unless there are very few models, and the standard error here is the spread of the resampled means `[I]`. As written, the square root undoes the narrowing that more models would bring, so the interval mostly shows how much the models in the cluster disagree. It does not say how far any of them is from the truth `[I]`.

Sources: F90, F91, F92.

**Response curves.** For one channel, the response is its coefficient times the Hill value of the spend per period plus the channel's average carry-over, using that model's half-way point. The **marginal** response is the response at spend plus 1 minus the response at spend `[E]`.

Sources: F93.

<!-- worked:response-curve -->
**Example 9. Reading a response curve** `[I]` (illustrative channel A, not a benchmark)

Coefficient <!--c:cha_coef-->1,000<!--/c-->, alpha <!--c:cha_alpha-->2<!--/c-->, gamma <!--c:cha_gamma-->0.5<!--/c--> and a largest adstocked value of <!--c:cha_max-->200<!--/c-->, so the half-way point is <!--c:cha_infl-->100<!--/c-->; average carry-over <!--c:cha_carry-->20<!--/c--> per week `[I]`.

<!--table:curve-->
| Spend per week | Response | Marginal response (one more unit) | Average extra response per unit |
|---|---|---|---|
| 0 | 38.5 | 3.78 | — |
| 40 | 264.7 | 6.48 | 5.66 |
| 80 | 500.0 | 4.98 | 5.77 |
| 120 | 662.2 | 3.18 | 5.20 |
| 160 | 764.2 | 1.99 | 4.54 |
<!--/table-->

- At zero spend the channel still shows <!--c:resp0-->38.5<!--/c-->, from carry-over alone `[I]`.
- The marginal response rises at first and then falls: the S shape `[I]`.
- The last column is the response gained over zero spend, divided by the spend. At the highest spend shown it is well above the marginal response. A decision about the next unit of money needs the marginal one `[I]`.

Sources: F93, F52.
<!-- /worked:response-curve -->

### Step 10. The budget allocator

The allocator takes one chosen model and searches for a better split `[E]`:

- **Scenarios.** `max_response` (default): the most response for a given budget. `target_efficiency`: spend while meeting a target return or cost (by default 80% of the initial ROAS, or 120% of the initial CPA).
- **Bounds.** By default each channel stays within 0.5 to 2 times its historical average spend for `max_response`, and 0.1 to 10 times for `target_efficiency`. A second solution uses a range widened 3 times. Channels with a zero coefficient are left out.
- **Method.** A gradient-based solver (`SLSQP_AUGLAG`).
- **Status.** The guide says the results are not guaranteed to be accurate and should be validated.

At the best split, channels that no bound is holding have about the same marginal response: otherwise moving money from the lower one to the higher one would add response `[I]`.

Sources: F12, F94, F95, F96.

The allocator runs only after you have chosen a model. The paper warns that senior managers may push for a preferred channel, and says Robyn keeps the choice of model separate from the budget advice to reduce that risk, though the pressure may still be hard to resist `[E]`.

Sources: F97.

<!-- worked:allocator -->
**Example 10. Moving a budget between two channels** `[I]` (illustrative channels, not a benchmark; solved by trying splits in small steps, not with Robyn's solver)

Channel A is the one above. Channel B has coefficient <!--c:chb_coef-->800<!--/c-->, alpha <!--c:chb_alpha-->1<!--/c-->, half-way point <!--c:chb_infl-->80<!--/c--> and no carry-over. The current weekly spend is <!--c:now_a-->60<!--/c--> on A and <!--c:now_b-->140<!--/c--> on B, and the total of <!--c:total-->200<!--/c--> is held fixed; it stands in for the historical average `[I]`. The default bounds are <!--c:b_lo-->0.5<!--/c--> to <!--c:b_hi-->2<!--/c--> times current spend and the wider ones <!--c:w_lo-->0<!--/c--> to <!--c:w_hi-->4<!--/c--> times `[I]`.

<!--table:alloc-->
| Plan | Spend A | Spend B | Total response | Marginal A | Marginal B |
|---|---|---|---|---|---|
| Current split | 60.0 | 140.0 | 899.3 | 5.93 | 1.32 |
| Best within the default bounds | 120.0 | 80.0 | 1,062.2 | 3.18 | 2.48 |
| Best within the wider bounds | 129.9 | 70.1 | 1,065.6 | 2.83 | 2.82 |
<!--/table-->

- Now, one more unit adds <!--c:mroas_a-->5.93<!--/c--> on A against <!--c:mroas_b-->1.32<!--/c--> on B, so moving money from B to A helps, although B's average return, <!--c:roas_b-->3.64<!--/c--> per unit, is far from zero (A's is <!--c:roas_a-->6.50<!--/c-->) `[I]`.
- Under the default bounds A stops at its ceiling of <!--c:hi_a-->120<!--/c--> and the two marginal responses still differ: the bound, not the curves, decided. Total response rises by <!--c:gain_def-->18.1%<!--/c--> `[I]`.
- With the wider bounds the search stops where the two marginal responses are equal; the gain is <!--c:gain_wide-->18.5%<!--/c-->, only slightly more `[I]`.

These gains are what the model predicts, not what anyone measured. The curves come from past spend, so a split far from it is an extrapolation `[I]`.

Sources: F12, F93, F96.
<!-- /worked:allocator -->

## 5. What Meta states, what is standard theory, and what is not stated

### 5.1 What Meta states (`[M]`, `[E]`)

- Robyn's README describes it as an experimental, semi-automated, open-source package from Meta Marketing Science, built for granular data with many inputs and suited to digital and direct-response advertisers with rich data `[E]`.
- It is MIT licensed, installs from CRAN and needs the Python library Nevergrad. There is a native Python beta, translated from R version 3.11.1 with AI tools, which needs R and the glmnet package, and a separate Python wrapper that needs the Robyn R package `[E]`.
- The model's parts, settings, defaults, outputs and data rules used on this page `[E]`.

Sources: F98, F99, F100, F7.

### 5.2 Standard theory (`[T]`)

The ridge objective and its effect on correlated predictors. The adstock and saturation formulas are quoted from Robyn's code, not derived from a textbook `[I]`.

Sources: F30.

### 5.3 Limits stated by Robyn's authors, and one preprint

- The paper says observational estimates can often mislead: activity bias (people who are online more both see more ads and buy more `[I]`), activities that move together, missing drivers and ads timed to demand can distort effects, and identification remains a major challenge `[E]`.
- It says relying on calibration is itself a limitation; Robyn does not yet support instrumental variables, difference-in-differences or synthetic control (other ways of isolating cause `[I]`), does not use panel data, and models media rather than the whole marketing mix `[E]`.
- It reports company stories but no accuracy benchmark of Robyn against experiments or simulations `[E]`.
- The docs say the model refresh feature is not yet thoroughly tested and may be unstable `[E]`.
- A preprint finds that in marketing mix models, curved response and effectiveness that changes over time often cannot be told apart, that fit and prediction on held-back data need not reveal which is right, and that experiments which deliberately vary spend can separate them `[P]`.

Sources: F101, F102, F103, F79, F104.

### 5.4 What is not stated

In the Robyn code and documents read, we did not find `[I]`:

- a tested accuracy figure for Robyn against experiments, apart from outside sources the features page links to, which were not read;
- how far the one-pager's intervals are from the truth;
- a rule that says which Pareto model is the right one;
- how often a model should be rebuilt.

We also found no Meta business or Help page that adds method detail; that search was short `[I]`.

## 6. What this means in practice

- Use a mix model for the question of how to split a budget across channels; use attribution for credit and a lift test for cause `[I]`.
- Before starting, gather two years of weekly data with spend and exposure for each channel, and record prices, promotions and other events `[I]`.
- Do not take the first model. Read several from the front, and keep one whose shares and curves you can defend `[I]`.
- Calibrate with lift tests where you can, and match each study's dates, scope and spend to the data `[I]`.
- Treat the allocator's split as a hypothesis: move money in steps and test it `[I]`.
- Write down the Robyn version, the data window, the hyperparameter bounds and the chosen model's ID, so the result can be rebuilt `[I]`.

## 7. Related pages

- [10 Measurement](../10-measurement.md): mix modelling within measurement as a whole, experiments and geo tests.
- [Attribution and modelled conversions](attribution.md): how credit for a conversion is assigned.
- [Lift-test statistics](lift-tests.md) (card M-08): how experiments are sized and read.

## 8. Sources

Fact numbers resolve through [`../research/source-maps/maths-robyn-mmm.json`](../research/source-maps/maths-robyn-mmm.json) to `meta/research/facts.jsonl`.

- Robyn repository `facebookexperimental/Robyn`, main branch at commit `5915aa9d` (27 June 2025): the R code (transformation, model, inputs, checks, pareto, clusters, calibration, allocator, plots, auxiliary), the demo script, and the source files of the features page and analyst's guide; the README; the Python beta's saturation code; and, for one comparison, the R transformation code at version 3.11.1.
- Robyn release notes v3.12.0 (19 December 2024) and the CRAN package page (version 3.12.1, 2025-07-02).
- Runge, Skokan, Zhou and Pauwels, "Packaging Up Media Mix Modeling: An Introduction to Robyn's Open-Source Approach", arXiv 2403.14674 (version of 23 January 2025).
- Friedman, Hastie and Tibshirani, "Regularization Paths for Generalized Linear Models via Coordinate Descent", *Journal of Statistical Software* 33(1), 2010.
- Dew, Padilla and Shchetkina, "Your MMM is Broken: Identification of Nonlinear and Time-varying Effects in Marketing Mix Models", arXiv 2408.07678v1 (preprint).
- Meta developer documentation: the Insights API's marketing mix modelling breakdown; Meta for Business, "considerations for creating modern marketing mix models" (17 July 2019).
- Meta Business Help Centre: the pages on lift results and the lift metrics glossary (facts reused from the lift-test page).
