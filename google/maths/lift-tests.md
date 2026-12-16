# Lift tests and experiments: power, detectable effect, certainty, intervals and duration

Verified on: 2026-12-17 (Google pages, papers and repositories read on 2026-12-17) · Card G-09 · Tags: `[M]` Google's own pages and developer documentation, `[E]` Google's own research papers and repositories, `[T]` cited textbook or peer-reviewed theory (read, venue named), `[I]` our own inference or arithmetic (full list in the [evidence tags](../README.md#evidence-tags)).

This page writes down what decides whether a lift test or an experiment can see an effect: how many conversions or survey answers it collects, how large the group held back from ads is, how sure you want to be, and how long it runs. It covers Conversion Lift (based on users and on geography), Brand Lift and Search Lift, campaign experiments, and Google's geo-experiment methods, as far as Google states them, plus cited theory. Every number in a worked example comes from a script ([`examples/lift-tests.py`](examples/lift-tests.py)) that the repository's checks re-run. Where Google or a paper publishes the inputs of an example the page uses them and says so; elsewhere the inputs are plain round numbers marked "illustrative input, not a benchmark", never typical values for any account.

**Read this first: Google publishes no power formula for any of these tools.** For Conversion Lift it states minimums (conversions, budget, holdback, days), a definition of certainty of lift (1 minus the p-value) and the interval level (80% two-sided) `[M]` (F1, F44–F52). For Brand Lift it publishes a table of responses needed `[M]` (F14). For campaign experiments it names the method (jackknife on 20 buckets, two-tailed at 95%) and a power band (Low, Medium, High) `[M]` (F65–F72). For geo methods it points to its own research papers `[M]` (F9), and those papers do give formulas `[E]` (F29–F36). The sample-size formulas, the readings of "certainty" and "study power", and every worked example are therefore standard theory `[T]` or our own arithmetic `[I]`, laid beside Google's statements, never Google's calculation.

## 1. The question

1. A lift test, a geo test or an experiment finishes with a number. How large must an effect be before the test can see it (the **detectable effect**), and what is the chance it sees an effect that is really there (the **power**)?
2. What do Google's "certainty of lift", its 80% interval, its "credible interval" and its "Experiment Power" mean, and what do they not mean?
3. How many conversions, survey answers or days does a test need, and which of Google's minimums are about quality and which about sample size?
4. How do Conversion Lift based on users, Conversion Lift based on geography, Brand Lift, Search Lift and campaign experiments differ in what limits them?
5. What do Google's geo methods (geo-based regression, time-based regression, Trimmed Match, Meridian GeoX) assume, and what do they do with few regions?
6. Which lines of modules 03, 10, 20 and 24 were wrong or stale, and what replaced them?

## 2. The picture in plain words

**A test compares two groups that differ only by the ads.** In a user-based lift test the groups are people, in a geo test they are regions, in an experiment they are copies of a campaign `[M]` (F8, F9, F11). Any difference bigger than chance is credited to the ads `[I]`.

**The hard part is "bigger than chance".** Two groups that saw identical ads still differ a little. How much depends on how many conversions each group holds: the more conversions, the smaller the chance wobble `[T]` (F37). A test sees an effect only when the effect is bigger than that wobble by a margin that depends on the certainty you ask for `[I]`.

**Three words.** The **detectable effect** is the smallest true effect the test would reliably find. The **power** is how often a real effect of a given size is found. The **certainty** is how strongly the result rejects "the ads did nothing". Google's own words are certainty of lift and study power or Experiment Power, which are close to but not the same as the textbook words `[M]` (F1, F58, F67–F69).

**A wide interval is not "no effect".** When data are thin the interval stretches across zero and the honest reading is "not shown", not "the ads do nothing" `[T]` (F43).

## 3. Notation

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| C | Total conversions both groups would collect with no lift | conversions | `[I]` |
| h | Share of the audience held back (control) | 0 to 1 | `[M]` holdback 1% to 50% (F46) |
| p | Conversion rate of the control group | 0 to 1 | `[I]` |
| r | True relative lift, as a share of the control rate | ratio | `[I]` |
| z_c | Normal-curve point for the certainty wanted | none | `[T]` (F38) |
| z_p | Normal-curve point for the power wanted | none | `[T]` (F38, F39) |
| MDE | Smallest relative lift found with power 1 − β at certainty c | ratio | `[T]` (F39) |
| s | Residual standard deviation of the time-based regression | conversions a day | `[E]` (F31) |
| θ, X_i, Y_i | iROAS; spend and response differences of matched pair i | ratio; currency | `[E]` (F34) |
| m | Pairs trimmed at each end by Trimmed Match | count | `[E]` (F35) |

Our stand-in levels: certainty 90% read as a one-sided p-value of 0.10, and power 80%, so z_c + z_p = about 2.1 (the two normal-curve points added; worked example 5 prints the exact multiplier). Google states neither the one-sided reading nor the 80% power `[I]`.

Sources: F1, F37–F39, F46

## 4. The derivation, step by step

### 4.1 What Google states, tool by tool

| Tool | Design | What limits it, as Google states it `[M]` |
|---|---|---|
| Conversion Lift based on users | Audience split into treatment and holdback; relies mostly on opt-in traffic (F8) | At least 1,000 observed conversions a month, a $5,000 USD budget, holdback 1% to 50%, 30% if Brand Lift and Search Lift run with it, 7 to 14 days of pre-study data, 7 days at least and more than 14 recommended, up to 56 days; quality minimum 150 treatment and 65 control conversions (F44–F57, F61) |
| Conversion Lift based on geography (set-up page) | Regions split; noisier, no demographic slicing (F86) | A single country; feasibility High, Medium or Low and a minimum detectable iROAS, with no numeric rule (F107, F83–F85) |
| Geo experiment guide (GeoX, heavy-up tests; does not name Conversion Lift) | Regions split | Pre-test data at least 3 times the test; a learning period of 4 to 5 days stated for heavy-up tests; a budget change over 20% restarts learning (F62–F64, F12) |
| Brand Lift | Survey: exposed against not shown | Total responses by detectable lift, with marks at 2,000, 4,100 and 16,800 responses; up to 10 days to meet budget eligibility; collection usually under 14 days (F14, F79–F82, F108, F109) |
| Search Lift | Searches for chosen terms | 28 days; privacy thresholds on impressions and searches, with no numbers (F99, F100) |
| Campaign experiments | Copies of a campaign; 20 buckets per arm | Experiment Power bands, 2 to 12 weeks in module 03, at least 4 to 6 weeks and 1 to 2 conversion cycles in the FAQ, first 7 days discarded (F65–F74) |
| Meridian GeoX | Open-source geo designs and analysis | Designs and methods named; no numbers (F22, F23) |

Google's pages say which method each geo result uses only by naming three research papers `[M]` (F9). Conversion Lift is moving from a Frequentist method to a Bayesian one that adds historical campaign data as "priors", which Google says allows lower budgets and fewer conversions; the transition was described as gradual during 2025 and the pages give no later date `[M]` (F4, F5). Google's 11 November 2025 page says a test that once cost upwards of $100,000 can now be done for $5,000, and that conclusive results come up to 50% more often, with no baseline for the 50%; the set-up page gives the $5,000 minimum budget `[M]` (F90, F91, F51).

Sources: F4, F5, F8, F9, F12, F14, F22, F23, F44–F57, F61–F65, F79–F91, F99, F100, F107–F109

### 4.2 Certainty, the p-value and the 80% interval

**Google states `[M]`.** Certainty of lift is 1 minus the p-value, and is also called statistical significance or confidence; it applies to Brand Lift, Search Lift and user-based Conversion Lift (F1). A certainty of 99% is a p-value of 0.01 and 65% is 0.35, and for a 5% absolute lift with p = 0.35 Google says there is a 35% chance of seeing that lift from random noise (F2). Google aims for the highest certainty of 90%, rounds certainty down to 5% steps, and reports results from 50% (F95, F96). Lift results use 80% two-sided intervals: an 80% chance the true lift lies between the bounds and a 90% chance it lies above the lower bound, so when certainty is below 90% the lower bound is below zero (F52, F97, F98). Bayesian results report an 80% credible interval that combines the study's data with priors from earlier studies by campaign type, metric and product vertical (F54, F5). Google's example reads the same result two ways: as Frequentist (under a 10% chance of a result this positive if there were no lift) and as Bayesian (a 90% probability the campaign increased conversions) (F6).

**Two readings of the same number `[M]`.** Under Google's Frequentist method certainty is 1 minus the p-value. Under its Bayesian method Google reads the same result as the probability that the campaign increased conversions (its example: 90% certainty, lift 10%, bounds 5% to 15%, read either way) (F6). The 80% interval is then a credible interval, built from the study's data and priors, not a confidence interval (F54). Which method an account sees depends on the transition (F4). The arithmetic below is the Frequentist stand-in only; it does not describe Bayesian results.

**Our arithmetic `[I]`.** If the sampling error is a normal curve and the p-value is one-sided, then certainty = Φ(estimate ÷ standard error), where Φ is the normal curve's cumulative share. The 80% two-sided interval's lower bound is above zero exactly when the estimate is more than 1.282 standard errors above zero, which is certainty above 90%. In the Frequentist reading the p-value is not the probability that the result is noise `[T]` (F37); Google's wording "a 35% chance of seeing 5% lift due to random noise" is a short form of "if the ads did nothing" `[I]`.

**Worked example 1.**

<!-- example:certainty -->
Inputs: the first row is the interval used in module 10 (illustrative input, not a benchmark); the last two rows give only what Google's page prints (an estimate of 5% and a certainty of 65% or 99%), and every other cell in them is ours. The standard error is one rule throughout: the half-width of the 80% interval divided by 1.282, or the estimate divided by the normal-curve point of the certainty. This is the Frequentist stand-in (p-value read as one-sided, error as a normal curve); Google publishes no formula, and it does not apply to Bayesian credible intervals.

| Case | Estimate (points) | 80% interval low | 80% interval high | Implied standard error | Estimate ÷ standard error | Certainty = 1 − p | Rounded down to 5% | Lower bound above 0 |
|---|---|---|---|---|---|---|---|---|
| Module 10's example (relative lift, interval given) | 18.0 | −3.0 | 39.0 | 16.39 (ours) | 1.10 (ours) | 86.4% | 85% | no |
| Google's p-value 0.35 example (estimate and certainty given) | 5.0 | −11.6 (ours) | 21.6 (ours) | 12.98 (ours) | 0.39 (ours) | 65.0% | 65% | no |
| Google's p-value 0.01 example (estimate and certainty given) | 5.0 | 2.2 (ours) | 7.8 (ours) | 2.15 (ours) | 2.33 (ours) | 99.0% | 95% | yes |

- The 80% interval is the estimate plus or minus 1.282 standard errors, so its lower bound is above 0 exactly when the estimate is more than 1.282 standard errors above 0, that is when the certainty is above 90%.
- Module 10's example (18% with −3% to +39%) gives a certainty of 86.4%, which Google's rounding shows as 85%: below 90%, so the lower bound is below 0, as Google says.
- Google's Bayesian example (lift 10%, bounds 5% to 15%, called 90% certainty) is not in the table: a Bayesian interval comes from priors and data, not from estimate ± 1.282 standard errors. Treating it as a normal curve would give 99.5%, which shows only that Google's "90%" is loose; read it as "at least 90%" `[I]`.
- Google's own 99% and 65% examples are not multiples of 5, although the same page rounds certainty down to 5% steps: the pages do not say how the two statements fit.

How small the standard error must be:

| Certainty wanted | p-value | Estimate ÷ standard error needed | Largest standard error, as a share of the estimate |
|---|---|---|---|
| 50% | 0.50 | 0.000 | no limit |
| 70% | 0.30 | 0.524 | 191% |
| 80% | 0.20 | 0.842 | 119% |
| 90% | 0.10 | 1.282 | 78% |
| 95% | 0.05 | 1.645 | 61% |
| 99% | 0.01 | 2.326 | 43% |

- At 90% certainty the standard error can be at most 78% of the estimate; at 95% only 61%. Cutting the error by that ratio takes 1.65 times as much data, because the error falls with the square root of the data.
<!-- /example:certainty -->

**"Study power" is not the textbook power.** Google's set-up page calls feasibility "study power" and describes it as the estimated certainty of lift you can expect at the end of the study, shown from 50% to 95% in 5% steps; it depends on the conversion actions, daily budget, duration, traffic split, the account's historical data and the estimated lift; below 90% the tool gives budget guidance, and a longer study, a larger budget, a larger traffic split or more conversion actions raise it `[M]` (F105, F58–F60). The page does not give a formula.

**Worked example 2.**

<!-- example:studypower -->
Inputs: none from Google except the idea that "study power" is an estimate of the certainty you can expect (a power of 70% to 80% means that if lift is detected its certainty will be 70% to 80%). We read it as the certainty of the typical (median) outcome: this is one reading of Google's sentence, not a stated definition.

| Study power shown (median certainty) | Estimate ÷ standard error expected | Chance the final certainty reaches 90% | Chance it reaches 95% |
|---|---|---|---|
| 70% | 0.524 | 22% | 13% |
| 80% | 0.842 | 33% | 21% |
| 90% | 1.282 | 50% | 36% |
| 95% | 1.645 | 64% | 50% |
| 99% | 2.326 | 85% | 75% |

- On this reading a study power of exactly 90% gives a 50% chance of ending at 90% certainty or more, because half of the possible outcomes fall below the typical one. Google's tool offers budget guidance below 90% and says above 90% the study "likely" finds the most certain results.
- This is not the textbook "power", the chance of a significant result at a chosen level. The two coincide only if the typical outcome sits exactly at the certainty you need.
<!-- /example:studypower -->

Sources: F1, F2, F4, F5, F6, F37, F52, F54, F58–F60, F95–F98, F105

### 4.3 Conversion Lift based on users: conversions, holdback and days

**Theory `[T]`.** For two independent groups the standard error of the difference between their conversion rates is √(p₁(1−p₁)/n₁ + p₂(1−p₂)/n₂) (F37). A two-sided test at 5% with 80% power finds a difference of 1.96 + 0.84 = 2.8 standard errors (F38); in general the minimum detectable effect is the sum of the two normal-curve points times the standard error (F39). Kohavi and co-authors' rule is about 16 times the variance over the squared change, per group, at 95% and 80% (F41).

**Our arithmetic `[I]`.** With N people of whom a share h is held back, and the same rate p in both groups, the standard error is √(p(1−p) ÷ (N·h·(1−h))). The conversions both groups collect without lift are C = N·p. The smallest relative lift found is therefore

MDE = (z_c + z_p) × √((1 − p) ÷ (C · h · (1 − h)))

and the conversions needed for a lift r are C = (z_c + z_p)² (1 − p) ÷ (h(1 − h) r²). The rate p matters little while it is small. Two things follow: the lift that can be found falls with the square root of C, and the held-out share works through h(1 − h), so an even split is the most efficient and a thin holdback costs power `[I]`. Google's set-up page says the same in words: higher holdouts (up to 50%) increase the sample but cost more in opportunity, smaller holdouts need a longer study, and the tool recommends a size at set-up `[M]` (F106). Partial exposure dilutes the lift further: Duflo, Glennerster and Kremer's rule multiplies the detectable effect by 1 ÷ (share treated − share of the comparison group treated) (F40); if Conversion Lift compares everyone assigned, then people never shown an ad add noise and no effect `[I]`.

**Google's minimums and what they do.** The set-up page requires at least 1,000 observed conversions a month and a budget of at least $5,000 USD (F44–F46); the Bayesian page sets the quality minimum of 150 treatment and 65 control conversions, below $5,000 results may not appear, and directional results (certainty below 90%) need more than $5,000 and 1,000 conversions (F7, F57). These are access and quality thresholds `[M]`; none is a sample-size calculation `[I]`.

**Worked example 3.**

<!-- example:minimum -->
Inputs: Google's minimum quality figures (150 treatment-group and 65 control-group conversions); the control conversion rate of 1% is an illustrative input, not a benchmark; our levels are certainty 90% (one-sided p-value 0.10) and power 80%.

- Together the two minimums are 215 conversions. The control group's share of them is 65 ÷ 215 = 30.2%, close to the 30% holdback Google asks for when Brand Lift and Search Lift run with the study. Google does not link the two figures; the closeness may be chance.
- With 215 conversions and a 30.2% control share, the smallest lift a test can find with 80% power at 90% certainty is about 31.4% of the control rate. A study that only just meets Google's quality minimum can therefore confirm only a large lift.

Smallest lift found with 80% power at 90% certainty, by total conversions in both groups (no lift assumed) and share held out:

| Total conversions | 10% held out | 30% held out | 50% held out |
|---|---|---|---|
| 215 | 48.0% | 31.4% | 28.8% |
| 500 | 31.5% | 20.6% | 18.9% |
| 1,000 | 22.3% | 14.6% | 13.4% |
| 5,000 | 10.0% | 6.5% | 6.0% |
| 10,000 | 7.0% | 4.6% | 4.2% |

- The lift that can be found shrinks with the square root of the conversions: four times as many conversions halve it. The held-out share matters through h × (1 − h): 10% gives 0.09, 30% gives 0.21, 50% gives 0.25.
<!-- /example:minimum -->

**Duration.** Google says a study can be as short as 7 days but more than 14 is recommended, a long conversion lag in a study under 14 days can cost up to 17% of the absolute lift, and the length should capture the average lag; studies can be extended up to 56 days; actions should have fired with valid enhanced conversions for 7 to 14 days before launch `[M]` (F48–F50, F56, F61). A general rule for online experiments is to run for at least a week or two and then in whole weeks, because days of the week differ `[T]` (F42).

**Worked example 4.**

<!-- example:duration -->
Inputs: Google's minimum of 1,000 observed conversions a month, spread evenly over 30 days and assumed to fall inside the measured campaigns (an upper bound for an account at that minimum); study lengths of 7 days (the shortest Google allows), 14 days (what Google recommends exceeding), 28 days and 56 days (the longest it mentions); a 30% holdback (Google's Brand Lift and Search Lift value) and a 50% holdback (the largest it allows); control conversion rate 1% (illustrative input, not a benchmark); levels as before.

| Study length (days) | Conversions in both groups | Smallest lift found, 30% held out | Smallest lift found, 50% held out |
|---|---|---|---|
| 7 | 233 | 30.2% | 27.7% |
| 14 | 467 | 21.3% | 19.6% |
| 28 | 933 | 15.1% | 13.8% |
| 56 | 1,867 | 10.7% | 9.8% |

Conversions and days needed to find a given lift with a 30% holdback:

| Lift to find | Conversions needed, both groups | Days at the minimum volume | Within 56 days |
|---|---|---|---|
| 20% | 532 | 16 | yes |
| 10% | 2,126 | 64 | no |
| 5% | 8,501 | 256 | no |

- At the minimum volume a lift of 10% needs about 64 days, more than the 56 days Google mentions as the longest. More conversions, a larger lift or a less strict level are the ways out, not a longer study.
- A study shorter than 14 days with a long conversion lag can lose up to 17% of the absolute lift, Google says. Counts do not capture that: the lost lift is conversions that arrive after the study has ended.
<!-- /example:duration -->

Google also says lift is easier to find on shallow conversions, and that relative lift can be very large when control conversions are very low and misleading across studies; conversion value is more volatile than conversions `[M]` (F11).

Sources: F7, F11, F37–F42, F44–F50, F56, F57, F61, F106

### 4.4 Brand Lift and Search Lift: survey answers and searches

**Google states `[M]`.** Brand Lift reports absolute lift (the difference between the exposed and baseline positive response rates), headroom lift and relative lift (the difference as a share of the baseline), and cost per lifted user (total cost divided by lifted users); its example, 20% to 40%, gives 20%, 25% and 100% (F15). Results may first be viewed once surveys reach 2,000 responses (F110), and the page allows up to 10 days for budget eligibility (F108); at the recommended budget minimum lift can be expected at 4,100 responses per metric; after 16,800 responses with no lift it may not be detectable (F79–F82). Google's table of total responses by detectable absolute lift runs from 1,200 to 2,800 for lifts above 4% to more than 180,000 for lifts under 0.5% (F14). Low survey counts, a low query count for Search Lift, or low conversion counts lead to low measurement power, and each segment holds only part of the data (F3). Search Lift reports relative lift, the increase in searches over baseline searches, releases results only above privacy thresholds with no numbers given, and shows certainty of lift only to accounts that have it (F17, F100). The same Brand Lift page says lift results use 80% two-sided intervals and, in another passage, that the interval is usually 90%; it does not reconcile them (F16).

**Our arithmetic `[I]`.** For two equal groups with baseline rate b and exposed rate b + d, the responses needed per group are (z_c + z_p)² × [b(1−b) + (b+d)(1−b−d)] ÷ d² (F37, F39). The baseline that needs the most responses is 50%.

**Worked example 5.**

<!-- example:brand -->
Inputs: Google's table of total responses by detectable absolute lift (Brand Lift help page) and its three response marks (2,000, 4,100, 16,800). Baseline rates of 10% and 50% are illustrative inputs, not benchmarks. Our stand-in: two equal groups, certainty 90% (one-sided p-value 0.10) and power 80%, so the multiplier is 2.123. Google states none of these levels.

Total responses needed (both groups) to find an absolute lift:

| Absolute lift | Google's range | Ours, baseline 10% | Ours, baseline 50% | Baseline that matches Google's low figure | Baseline that matches Google's high figure |
|---|---|---|---|---|---|
| 4.0% | 1,200 to 2,800 | 1,186 | 2,808 | 10% | 45% |
| 3.0% | 2,800 to 5,000 | 2,035 | 5,000 | 15% | above 50% |
| 2.0% | 4,100 to 11,000 | 4,409 | 11,261 | 9% | 41% |
| 1.5% | 11,000 to 20,000 | 7,684 | 20,026 | 16% | 47% |
| 1.0% | 20,000 to 45,000 | 16,941 | 45,070 | 12% | 47% |
| 0.5% | 45,000 to 180,000 | 66,347 | 180,305 | 6% | 48% |

- Our figure for a baseline of 50%, the baseline that needs the most responses, is within 2.4% of the top of Google's range in every row (for 1% it is 45,070 against Google's 45,000). The last two columns show that Google's ranges are consistent with baselines from about 6% to 16% at the low end and 41% to 48% at the high end. That is what a power of about 80% at a one-sided 10% level would give; Google does not say this is how its table was made.

The smallest absolute lift each response mark can find, on the same stand-in:

| Responses | Baseline 10% | Baseline 50% |
|---|---|---|
| 2,000 | 3.0% | 4.7% |
| 4,100 | 2.1% | 3.3% |
| 16,800 | 1.0% | 1.6% |

- Google's page says a 0.75% lift needs roughly 20,000 to 45,000 responses, the same range as its row for 1%. Sample size grows with 1 ÷ lift², so a smaller lift needs more: on our stand-in a 0.75% lift needs 29,803 responses at a baseline of 10% and 80,131 at 50%, which is 1.76 times the figure for 1% (16,941 and 45,070). Google does not explain the choice of range.
- Google gives no matching table for Search Lift. Its relative lift is the increase in searches divided by baseline searches, so the counts rule of the conversions example applies: the smallest relative lift found shrinks with the square root of the searches counted, and Google states no minimum search volume.
<!-- /example:brand -->

Sources: F3, F14–F17, F37, F39, F79–F82, F100, F108–F110

### 4.5 Geo experiments: regions, not people

**Google states `[M]`.** The geo-based Conversion Lift page defines iROAS as incremental conversion value divided by incremental cost, shows a result interval (an example estimate of 2.2 with an interval from 1.3 to 3.5), says "Not enough data" appears below a minimum threshold it does not give, and cites three Google research papers for its methods (F10, F9, F88). Geo-based Conversion Lift campaigns must target a single country (F107); feasibility is High, Medium or Low, and Google advises against Low (F83, F84). Google Marketing Areas balance contamination between regions with statistical robustness (F13). The separate geo experiment guide (its advice is for GeoX campaigns and does not name Conversion Lift) asks for pre-test data of at least 3 times the test period, a 4 to 5 day learning period, stated for heavy-up tests, and treats a budget change over 20% as a new learning period; a clean test excludes regions with major launches and avoids parallel lift measurement on the same campaigns (F62–F64, F12). A cooldown after the test is optional and recommended when the conversion cycle is longer than a few weeks (F87).

Google cites three papers (Trimmed Match Design, time-based regression, and TBR+MM). We read one of them, the time-based regression paper (Kerman, Wang and Vaver), plus two papers Google does not cite there: Vaver and Koehler on geo-based regression, and Chen and Au on Trimmed Match. The Trimmed Match Design and TBR+MM papers were not read `[E]`.

**Geo-based regression (GBR) `[E]`.** Vaver and Koehler randomly assign regions to control or treatment, with a pretest and a test period, and fit the test-period response as y_i1 = b0 + b1·y_i0 + b2·d_i + error by weighted least squares, where d_i is the ad-spend difference the experiment caused and b2 is the return on ad spend (F29). Design is done by simulation: pseudo pretest and test periods are drawn from history and the variance of b2 is averaged over random assignments; stratifying regions by size lowered the interval by about 10% in their experience (F30). GBR draws its power from the number of regions and does not suit few regions (F33).

**Time-based regression (TBR) `[E]`.** Kerman, Wang and Vaver fit the treatment series on the control series over the pretest days, predict the counterfactual for the test days and sum the gaps. Its posterior is a shifted t distribution with n − 2 degrees of freedom and the cumulative effect has scale T·s·√(v_α + 2·x̄·v_αβ + v_β·x̄² + 1/T) (F31). Doubling spend per day halves the interval for iROAS, a longer pretest narrows it at about 1 ÷ √n down to a floor, and a longer cooldown widens it (F32). TBR can analyse one test region and one control region (F33).

**Worked example 6.**

<!-- example:tbr -->
Inputs: illustrative input, not a benchmark. A control group's daily conversions over 14 days before the test and 7 days of the test are the made-up series in the script; the treatment group runs at about 1.5 times the control group, and during the test it gains 24 extra conversions a day while ad spend rises by 10 currency units a day. The method and its formula are Kerman, Wang and Vaver's; the numbers are ours.

- Fit on the pretest days: treatment ≈ −5.55 + 1.552 × control, with a residual standard deviation of 2.25 conversions a day.
- Predict the test days without the campaign and sum the gaps: cumulative incremental conversions 168.5 (the made-up truth is 168). Total spend change 70, so iROAS (conversions per currency unit) is 2.41; the made-up truth is 2.40.
- Scale of the cumulative effect, T × s × √(v_α + 2·x̄·v_αβ + v_β·x̄² + 1/T) = 7.29 with 12 degrees of freedom. The 80% interval for iROAS is 2.27 to 2.55; the 90% interval is 2.22 to 2.59.

Using fewer pretest days (the most recent ones), for the same test, with a 90% interval:

| Pretest days used | Degrees of freedom | Residual standard deviation | Scale of the cumulative effect | iROAS interval half-width |
|---|---|---|---|---|
| 7 | 5 | 2.55 | 9.6 | 0.275 |
| 10 | 8 | 2.13 | 7.4 | 0.196 |
| 14 | 12 | 2.25 | 7.3 | 0.185 |

- A longer pretest narrows the interval, but not toward zero. Kerman, Wang and Vaver show the scale of the iROAS interval approaches the true residual standard deviation divided by (spend per day × √T). With the fitted residual standard deviation that is 0.085, a 90% half-width of about 0.140 on a normal curve, against 0.185 with 14 pretest days.
- Doubling the spend (and, in the made-up series, the extra conversions) leaves the scale of the effect unchanged and doubles the denominator: the iROAS half-width falls from 0.185 to 0.093, a factor of 2.00. This is the paper's "doubling the spend halves the uncertainty".
<!-- /example:tbr -->

**Trimmed Match `[E]`.** Chen and Au (Annals of Applied Statistics, 2022; authors at Google; read as arXiv v3, journal volume and pages not checked) pair regions and work with the pair differences X_i (spend) and Y_i (response); at the true iROAS the quantity Y_i − θ·X_i is symmetric about zero. Trimmed Match drops the m worst-matched pairs at each end and takes the ratio of sums on the rest; its interval comes from a studentized trimmed mean with n − 2m − 1 degrees of freedom, and the trim rate is chosen to minimise a 50% interval (F34, F35). The authors say geo experiments often have few, very different regions, so regression methods rest on assumptions that are hard to check (F36).

**Worked example 7.**

<!-- example:trimmed -->
Inputs: illustrative input, not a benchmark. 8 matched pairs of geos; the spend differences X are 10, 12, 8, 15, 11, 9, 14, 13 and the response differences Y are 23, 20, 18, 28, 62, 19, 25, 28 (a made-up iROAS of 2 plus a made-up wobble, one pair with a large one). The estimator and interval follow Chen and Au (the interval formula as printed in the paper); the numbers are ours.

- Plain ratio ΣY ÷ ΣX = 2.424; the wobble of one pair pulls it from the made-up truth of 2.

Trimming m pairs from each end, and the width of the 50% interval used to choose the trim rate:

| Pairs trimmed each end (m) | Trim rate | Pairs kept | Degrees of freedom | Estimate | 50% interval width |
|---|---|---|---|---|---|
| 0 | 0.0% | 8 | 7 | 2.424 | 0.640 |
| 1 | 12.5% | 6 | 5 | 2.043 | 0.164 |
| 2 | 25.0% | 4 | 3 | 2.067 | 0.234 |

- Among these, the narrowest 50% interval is at m = 1, the choice Chen and Au's rule makes from this grid (larger m keeps too few pairs for 8 pairs: m = 3 would keep 2). It keeps pairs 1, 3, 4, 6, 7, 8 and drops pairs 2, 5; the estimate is 2.043.
- 90% interval at m = 1: 1.85 to 2.33. Without trimming (m = 0) the 90% interval is 1.59 to 3.32.
- With 8 pairs and m = 1 the t distribution has 5 degrees of freedom: few geos limit what any geo method can show.
<!-- /example:trimmed -->

**Code status `[E]`, read from GitHub on 2026-12-17.** `google/trimmed_match` is not archived and its last commit is dated 1 June 2023 (F25); `google/meridian-geox` is active, last commit 16 December 2026 (F26); `google/matched_markets` is archived, last push 21 August 2025 (F27); `google/GeoexperimentsResearch` is archived, last commit 5 April 2017 (F28). Google's Meridian GeoX page describes holdback, go-dark and heavy-up designs, multi-cell tests against a common control, time-based regression with stratified sampling, ranked design lists and results that become priors for marketing mix models; it gives no numbers (F22, F23, F92). The pages do not say which method the Conversion Lift based on geography report uses today `[I]`.

Sources: F9, F10, F12, F13, F107, F22, F23, F25–F36, F62–F64, F83, F84, F87, F88, F92

### 4.6 Campaign experiments: buckets, certainty levels and weeks

**Google states `[M]`.** Experiments split eligible auctions before targeting, use 20 buckets per arm, estimate the spread of the percent change by jackknife resampling and test two-tailed at 95% (F65, F66, F18). Experiment Power is an estimate of the chance of statistically significant results, rated Low (0% to 49%), Medium (50% to 79%) or High (80% to 99%), from historical spend and conversions, estimated uplift and duration, and shaped by campaign selection, variability, traffic split, duration and type (F67–F71, F19). Run at least 4 to 6 weeks, wait for 1 to 2 conversion cycles, the first 7 days of data are discarded, pick high-volume campaigns to maximise power, and a split other than 50/50 is scaled in reports and cannot be changed (F73, F74, F20, F102). Demand Gen A/B experiments offer certainty levels (Google's dropdown term) of 70% (default, directional), 80% (directional) and 95% (conclusive), and say a lower level gives faster results; they do not say whether the levels are one-sided or two-sided (F75, F21, F76, F78).

**Our arithmetic `[I]`.** The data needed for a given effect grow with the square of the multiplier of the level, and the smallest effect found falls with the square root of the days used.

**Worked example 8.**

<!-- example:jackknife -->
Inputs: illustrative input, not a benchmark. Conversions in 20 buckets per arm (Google's help page: 20 buckets per arm, jackknife resampling, two-tailed test at 95%). Google publishes no formula, so the delete-one jackknife below is a standard textbook version applied by us, and the normal-curve multipliers are our choice.

- Control total 1,005, treatment total 1,038: percent change 3.28%.
- Delete one bucket at a time from each arm, recompute the percent change, and combine the spread of the 40 recomputed values: standard error 2.13% of the baseline.

| Confidence level | Multiplier (two-sided) | Interval low | Interval high | Excludes 0 |
|---|---|---|---|---|
| 70% | 1.036 | 1.08% | 5.49% | yes |
| 80% | 1.282 | 0.55% | 6.01% | yes |
| 95% | 1.960 | −0.89% | 7.46% | no |

- The same data give a verdict that depends on the level: the interval excludes 0 at 70%, 80% and does not at 95%. Google's directional levels (70% and 80%) are quicker and its conclusive level (95%) slower, so the level should be chosen before the test.
<!-- /example:jackknife -->

**Worked example 9.**

<!-- example:explevels -->
Inputs: Google's three certainty levels for Demand Gen A/B experiments (70% default, 80%, 95%; the page and dropdown call them certainty or confidence levels); Google does not say whether they are one-sided or two-sided, so both are shown. Everything else is our arithmetic: the data needed for a given effect grows with the square of the multiplier.

| Certainty level | Two-sided multiplier | Data needed relative to 70% | One-sided multiplier | Data needed relative to 70%, one-sided |
|---|---|---|---|---|
| 70% | 1.036 | 1.00 × | 0.524 | 1.00 × |
| 80% | 1.282 | 1.53 × | 0.842 | 2.58 × |
| 95% | 1.960 | 3.58 × | 1.645 | 9.84 × |

Weeks and usable days (Google discards the first 7 days) with the smallest effect that can be found, relative to a 4-week experiment, if the daily wobble stays the same:

| Weeks | Days used | Smallest effect found, relative to 4 weeks |
|---|---|---|
| 2 | 7 | 1.73 × |
| 4 | 21 | 1.00 × |
| 6 | 35 | 0.77 × |
| 12 | 77 | 0.52 × |

- Experiment Power bands are Low 0% to 49%, Medium 50% to 79% and High 80% to 99%. Google does not give the confidence level behind the figure. On the textbook reading at 5% two-sided, a power of 50% means the true effect equals 1.96 standard errors and 80% means 2.80: to move from the bottom of Medium to the bottom of High the effect must be 1.43 times as big, or the data 2.04 times as large.
<!-- /example:explevels -->

Sources: F18–F21, F65–F78, F102

### 4.7 The arithmetic of lift and iROAS

**Google states `[M]`.** Relative lift can theoretically be anything from −1 upward; its example is 90 incremental conversions on a baseline of 10, a relative lift of 900% (F89, F11). User-based iROAS is incremental conversion value over spend (its example: $10,000 incremental revenue on $5,000 spend is 200%) (F103); the geo page divides by incremental cost (F10). Page A says "spend" and page B says "incremental cost"; the two agree only when the campaign change equals the spend `[I]`.

**Worked example 10.**

<!-- example:arith -->
Inputs: the first three lines are Google's own examples; the second group is the illustrative example module 10 used, restated.

- Google: $10,000 ÷ 800 incremental conversions = $12.50 per incremental conversion; $10,000 ÷ $5,000 = 200% incremental ROAS; relative lift 90 ÷ 10 = 900%.
- Illustrative: incremental conversions 2,000 − 1,200 = 800; relative lift 800 ÷ 1,200 = 66.7%; incremental CPA $12.50; incremental value $20,000 on $10,000 spend, iROAS 2.0.
- Attribution credits 1,900 conversions, so its CPA is $5.26. If all 800 incremental conversions are among the 1,900 credited ones (an assumption neither Google nor module 10 states), 1,100 (58%) of the credited conversions would have happened anyway. Separately, 1,200 of the 2,000 conversions in the treatment group (60%) would have happened anyway: module 10 had mixed the two bases.
- The incremental CPA is 2.38 times the attributed CPA.
<!-- /example:arith -->

Sources: F10, F11, F89, F103

## 5. What Google states, what is theory, what is not stated

**Google states `[M]`:**
- Conversion Lift minimums, holdback, durations, study power, certainty as 1 − p-value and the 80% interval (F1, F44–F61, F95–F98).
- The Bayesian method with priors and credible intervals, its quality minimums, and the move away from the Frequentist method (F4–F7).
- Brand Lift response marks and table, Search Lift privacy thresholds, experiment buckets, jackknife, 95% two-tailed testing, Experiment Power bands, weeks and confidence levels (F14, F65–F78, F79–F82, F99, F100).
- The geo-based set-up rules and the research papers behind its methods (F9, F62–F64).

**Research `[E]`:** geo-based regression, time-based regression and Trimmed Match, with their formulas (F29–F36), and the status of the code (F25–F28).

**Theory `[T]`:** the standard error of a difference of proportions, the minimum detectable effect and sample size, the partial-take-up rule, the 16 × variance rule, the weekly-cycle rule, and that no significant difference may mean too little power (F37–F43).

**Our reasoning `[I]`:** the one-sided reading of certainty and the 80% power level; the reading of study power as a median certainty; the sample-size and MDE tables; the match between Google's Brand Lift table and a 10% one-sided level at 80% power; the time-based regression, Trimmed Match and jackknife examples; the corrected arithmetic of module 10.

**Not stated by Google, so unknown:**
- the power, the level or the formula behind study power, feasibility, Experiment Power and the Brand Lift response table;
- whether certainty of lift is a one-sided p-value, and how the Bayesian method's priors are weighted;
- the numeric data minimums behind "Not enough data" in geo studies and Search Lift;
- which method (time-based regression, Trimmed Match, a Bayesian model) the geo-based report uses today, and whether the certainty levels of experiments are one-sided or two-sided;
- whether the Bayesian transition has finished for all accounts: the pages say gradual during 2025 and give no later date.

## 6. What this means in practice

Only where the sources support it:
- Compare the volume of your account with Google's minimums before planning a study: 1,000 conversions a month meets the access rule, not a sample-size rule `[M]` (F44, F45); worked example 4 shows how few conversions a month leaves a detectable lift near 10% for a 56-day study `[I]`.
- Read certainty below 90% as directional, as Google does, and read a wide interval as "not shown", not as "no effect" `[M]` `[T]` (F1, F43).
- Compare segments on lift and its interval, not on certainty alone: certainty also reflects size and noise `[M]` (F3).
- Choose the experiment's certainty level before it starts, and give it weeks, not days `[M]` (F73, F21).
- Keep the unit consistent when comparing iROAS from the two Conversion Lift pages `[I]` (F10, F103).

## 7. Related modules

- [10 Measurement and attribution](../10-measurement.md): Conversion Lift, experiments and Meridian (sections 2.6, 2.7 and 2.10).
- [20 Awareness and reach](../20-awareness-reach.md): Brand Lift, Search Lift and video experiments (sections 2.9 and 2.10).
- [03 Campaign structure](../03-campaign-structure.md): experiments and their rules.
- [Attribution and modelled conversions](attribution.md): how credited conversions are counted, which is not the same as caused ones.
- [Limits and rules reference](../reference/limits.md).
- Meta's counterpart: [lift-test statistics](../../meta/maths/lift-tests.md); TikTok's: [lift-test statistics](../../tiktok/maths/lift-tests.md).

## 8. Sources

Google Ads Help pages read on 2026-12-17: Set up Conversion Lift based on users; Set up Conversion Lift based on geography; Understand your Conversion Lift based on users and on geography measurement data; About Bayesian methodology in Conversion Lift; About certainty of lift; Comparing lift types; Understand Lift measurement statuses and metrics (Brand Lift); Search Lift statuses and metrics; Implement campaigns for geo experiments; The statistical methodology behind experiments; Build better experiments with Campaign Guidance; Experiments FAQs; Create A/B experiments for Demand Gen; the November 2025 announcement of incrementality testing improvements; Meridian GeoX (developers.google.com/meridian/geox). Research: Vaver and Koehler (2011) and Kerman, Wang and Vaver (2017), Google research papers; Chen and Au, *Annals of Applied Statistics*, 2022 (read as arXiv v3; journal volume and pages not checked). Code: the four GitHub repositories named above. Theory: OpenIntro Statistics, Duflo, Glennerster and Kremer, and Kohavi and co-authors (*Data Mining and Knowledge Discovery* 18, 2009), reused from the Meta page's facts. Facts are in `google/research/facts.jsonl`; the F numbers on this page resolve through `google/research/source-maps/maths-lift-tests.json`. The new facts have ids starting `g09-20261217`.

Sources: F1–F110 (F24, F93 and F94 are held for modules 24 and 10 and not used on this page)
