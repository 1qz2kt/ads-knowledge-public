# Learning status and conversion volume: the statistics of small counts

Verified on: 2026-12-18 (Google pages read on 2026-12-17; the geo experiments page was read on 2026-12-05 and again on 2026-12-18) · Card G-04 · Tags: `[M]` Google's own pages, `[T]` cited textbook or peer-reviewed theory (read, venue named), `[I]` our own inference or arithmetic (full list in the [evidence tags](../README.md#evidence-tags)).

This page asks what Google's Smart Bidding **learning status** and its **conversion-volume figures** mean statistically: how precisely a conversion rate and a cost per conversion are known when only a few conversions have been counted, and why more conversions make results steadier. Every number in a worked example comes from a script ([`examples/learning-data-volume.py`](examples/learning-data-volume.py)) that the repository's checks re-run. The only inputs quoted from Google are the four rows of its conversion-volume table; every other input is a plain round number marked "illustrative input, not a benchmark", never a typical value for any account.

**Read this first: Google publishes no formula behind its figures.** The "Impact of conversion volume" table gives fluctuation of "up to 100%", "up to 50%", "up to 20%" and "less than 20%" at four conversion counts, and does not say what fluctuation measures or how it was found `[M]` (F1, F2). The Learning status is a label that appears after structural changes and never lasts more than 7 days `[M]` (F14, F26). It is not a statistical test, and the pages read name no significance rule (F27). So the statistics below are standard theory `[T]` and our own arithmetic `[I]`, laid beside Google's statements. Where a theory number happens to match a Google figure, the page says "agrees with" and never "explains".

## 1. The question

1. What does Google say the Learning status is, and what does it say about how many conversions a bid strategy needs?
2. A campaign has counted n conversions. How precisely does that fix its **conversion rate** and its **cost per conversion**?
3. How many conversions are needed for a stated precision, and how do Google's figures (15, 30, 50, 100, 500) compare?
4. With nothing changing in the account, how often does a period miss its target by chance alone?
5. When is a before-and-after difference in cost per conversion bigger than chance?

## 2. The idea in plain words

**Conversions are counted like raindrops.** Over a week a campaign may collect 20 conversions, but over another identical week 14 or 27 (illustrative numbers). The count wobbles by about its own square root, so 100 conversions wobble by about 10% and 25 by about 20% `[T]` (F28). Because the wobble is relative to the square root, more data helps, but slowly: to halve the wobble you need four times the conversions `[I]`.

**A cost per conversion inherits the wobble of its count.** Cost divided by a small, noisy count is a large, noisy number, and it can swing far upward when the count happens to be low `[I]`. A conversion rate has the same issue, from the other side: a few conversions among many clicks give a rate with a wide plausible range `[T]` (F29, F32, F33).

**A label is not a measurement.** "Learning" says the system recently changed what it optimizes, and ends within 7 days `[M]` (F14, F26). Whether the data is enough is a separate question, which Google answers only with the volume table and rules such as "at least 30-50 conversions to evaluate" `[M]` (F1, F3, F17).

## 3. Notation

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| n | Number of conversions counted in a period, in an ad group or campaign | conversions | `[M]` as the table's first column (F1) |
| λ | Expected number of conversions in a period, the long-run mean the count scatters around | conversions | `[T]` (F28) |
| N, x | Clicks, and conversions among them, for a conversion rate | clicks; conversions | `[T]` (F29) |
| p | Conversion rate, conversions per click | share, 0 to 1 | `[T]` (F29) |
| C | Spend over the period, treated as known | currency | `[I]` |
| CPA | Cost per conversion, C ÷ n | currency per conversion | `[I]` |
| z | Normal quantile for 95% confidence, taken as 1.96 | no unit | `[T]` (F32) |
| φ | Dispersion factor: variance of the count divided by its mean; 1 for a Poisson count | no unit | `[T]` (F36) |
| L, U | Lower and upper limits of an exact 95% interval | same as what is measured | `[T]` (F34) |

Sources: F1, F28, F29, F32, F34, F36, F41

## 4. The derivation

### 4.1 What Google states

**Learning status `[M]`.** A bid strategy shows Learning when it was recently created or reactivated, when campaigns, ad groups or keywords were added or removed, or when the conversion goals or actions it optimizes to changed significantly (F26). It never lasts more than 7 days (F14), ads keep running (F15), and changes to budgets, targets, creatives or targeting do not trigger it (F25). A separate Google page, on geo experiments, applies a 20% budget rule to the campaigns of those experiments: a budget change over 20% there needs a new learning period (F41, the existing fact for answer 18073432). Which page governs an ordinary campaign is not stated, so treat budget steps as a judgment call `[I]`.

**The conversion-volume table `[M]`.** Google counts conversions "in ad group or time period" and says the table does not apply to all-time or multi-month periods (F1, F11).

| Conversions in ad group or time period | CPA or ROAS fluctuation | Reaction time to changes | Initial learning period |
|---|---|---|---|
| Fewer than 30 | Medium to high (up to 100%) | Slow (up to 2 weeks) | Up to 4 weeks |
| 50 | Medium (up to 50%) | Medium | Up to 3 weeks |
| 100 | Low (up to 20%) | Fast | Up to 2 weeks |
| 500 | Very low (less than 20%) | Very fast (as few as 6hrs) | Up to 2 weeks |

Sources for the table: F1, F2, F6, F7, F8, F9. Google adds that Smart Bidding is more likely to perform at the target when you evaluate a period with more conversions (F10), and that campaigns with lower daily conversion volume show more day-to-day variation "merely due to random chance" (F12).

**Other counts Google states `[M]`.** At least 50 conversions for a campaign to build a foundational understanding (F13); at least 30 conversions for periods used to measure performance, 50 for Target ROAS (F17); wait for at least 30-50 conversions to evaluate after a change (F3); at least 15 conversions in the last 30 days for Target ROAS on Search and Shopping (F20) and for the conversion goal to bid on (F22); at least 30 conversions per ad group each month to hit a target consistently (F5); 50 conversions per week for each Target ROAS strategy at campaign level (F19); a typical stable volume of 30 or more conversions in 30 days (F21). Initial ramp-up and waiting times: about 2 weeks (F16), at least 2 weeks without changes (F4), at least 15 days for Target ROAS (F18), and 2 conversion cycles or 2 weeks, whichever is longer, to evaluate (F24).

Sources: F1–F27

### 4.2 A count of conversions behaves like a Poisson count

**Theory `[T]`.** A rare event counted over a period follows a Poisson distribution with mean λ. Its standard deviation is √λ, so the relative spread (coefficient of variation) is 1 ÷ √λ (NIST/SEMATECH e-Handbook 1.3.6.6.19, F28). The Poisson also approximates the binomial (clicks that convert or not) when the rate is small (F29). The normal approximation, which gives the rule "count ± 1.96 × √count", is reasonable when the expected count is above 10 and good above 20 (NIST 7.2.5, F30). For smaller counts use the exact (Garwood) interval, which is lopsided: its lower limit solves P(X ≥ n) = 2.5% and its upper limit solves P(X ≤ n) = 2.5% (F34).

**Our step `[I]`.** We treat the conversions in a period as one Poisson draw. That is an assumption: conversions on different days and for different people are not guaranteed to be independent. Section 4.9 shows what happens when they are noisier.

**Worked example 1 (illustrative counts).**

<!-- example:count-noise -->
Inputs: the counts in the first column, treated as the number of conversions seen in a period (illustrative input, not a benchmark). Model: a Poisson count, so the standard deviation is the square root of the expected count.

| Conversions seen, n | Relative spread 1 ÷ √n | Rough 95% half-width ±1.96 ÷ √n | Exact 95% interval for the expected count | Exact interval relative to n |
|---|---|---|---|---|
| 4 | 50.0% | ±98.0% | 1.1 to 10.2 | −72.8% to +156.0% |
| 15 | 25.8% | ±50.6% | 8.4 to 24.7 | −44.0% to +64.9% |
| 30 | 18.3% | ±35.8% | 20.2 to 42.8 | −32.5% to +42.8% |
| 50 | 14.1% | ±27.7% | 37.1 to 65.9 | −25.8% to +31.8% |
| 100 | 10.0% | ±19.6% | 81.4 to 121.6 | −18.6% to +21.6% |
| 500 | 4.5% | ±8.8% | 457.1 to 545.8 | −8.6% to +9.2% |

- The rough half-width and the exact interval agree for large n and differ for small n: the exact interval is lopsided, wider above than below.
- To halve the relative spread, four times as many conversions are needed.
<!-- /example:count-noise -->

Sources: F28, F29, F30, F34

### 4.3 Google's figures next to the count noise

**Our comparison `[I]`.** Google does not say how its fluctuation figures arise. This comparison sets them beside the count noise of section 4.2. Agreement at one row does not show that Google used this method.

**Worked example 2 (Google's own figures).**

<!-- example:google-vs-count -->
Inputs: Google's own figures from its "Impact of conversion volume" table. The page gives no formula and does not say what "fluctuation" measures. For the first row, n = 30 is taken as the edge of the row, where count noise is smallest within it.

| Google's row (conversions in ad group or time period) | Google's CPA or ROAS fluctuation | Count noise alone, ±1.96 ÷ √n, at that n | Conversions at which count noise alone reaches Google's figure, (1.96 ÷ figure)² |
|---|---|---|---|
| Fewer than 30 | up to 100% | ±35.8% | 3.8 |
| 50 | up to 50% | ±27.7% | 15.4 |
| 100 | up to 20% | ±19.6% | 96.0 |
| 500 | less than 20% | ±8.8% | 96.0 |

- At 100 conversions the count noise alone is 19.6% against Google's 20%: the two agree closely. This is a comparison, not a finding that Google computed its figure this way. Google gives a maximum and names no confidence level, so its figure and a 95% half-width are not the same measure.
- At 50 and at fewer than 30 conversions Google's figures are larger than count noise alone: 27.7% against 50%, and 35.8% at 30 against 100%. Count noise alone would reach 100% only at about 3.8 conversions.
- At 500 conversions count noise alone is 8.8%, inside Google's "less than 20%".
<!-- /example:google-vs-count -->

Reading `[I]`: the count noise is a floor. Real results also vary because auctions, budgets and user behaviour change, so Google's larger figures at small counts are not surprising, and the floor falls with 1 ÷ √n, as Google's figures do with more conversions (F10).

Sources: F1, F6, F7, F8, F9, F10, F28, F34

### 4.4 A conversion rate from few conversions

**Theory `[T]`.** With N clicks and x conversions the rate is p̂ = x ÷ N. The simple interval p̂ ± z√(p̂(1 − p̂) ÷ N) can give an impossible negative lower limit and is poor for small counts (NIST 7.2.4.1, F31). Better choices are the Wilson interval (F32) and the exact Clopper-Pearson interval, which never has less than its stated coverage and is usually conservative (F33).

**Worked example 3 (illustrative counts).**

<!-- example:rate -->
Inputs: 1,000 clicks and the conversion counts in the first column (illustrative input, not a benchmark). 95% intervals for the true conversion rate.

| Conversions | Observed rate | Wilson 95% interval | Exact (Clopper-Pearson) 95% interval | Wilson upper ÷ lower |
|---|---|---|---|---|
| 5 | 0.5% | 0.21% to 1.17% | 0.16% to 1.16% | 5.45 |
| 10 | 1.0% | 0.54% to 1.83% | 0.48% to 1.83% | 3.37 |
| 30 | 3.0% | 2.11% to 4.25% | 2.03% to 4.26% | 2.02 |
| 50 | 5.0% | 3.81% to 6.53% | 3.73% to 6.54% | 1.71 |
| 100 | 10.0% | 8.29% to 12.02% | 8.21% to 12.03% | 1.45 |

- Going from 5 to 100 conversions on the same 1,000 clicks narrows the Wilson upper-to-lower ratio from 5.45 to 1.45.
- The two intervals nearly agree here. The exact one is usually a little wider, here mostly on the lower side (at 5 conversions its upper limit is slightly below Wilson's).
<!-- /example:rate -->

Sources: F29, F31, F32, F33

### 4.5 Cost per conversion from few conversions

**Our derivation `[I]`.** With spend C known, CPA = C ÷ n. If the expected count lies between L and U, then the cost per conversion at that expected count lies between C ÷ U and C ÷ L, so the interval for CPA is the count interval turned upside down. A division flips the shape: the same count interval that is wider above than below for n becomes, for CPA, an interval whose upper end reaches much further above the observed value. For large n the delta method (first-order propagation of error) gives the same result in one line: the relative standard deviation of C ÷ n is about 1 ÷ √n (NIST 2.5.5, F35). If spend itself varies, the relative deviations of independent quantities add in quadrature (F35); spend and conversions are in practice linked through clicks, so treat that as a rough guide only `[I]`.

**Worked example 4 (illustrative inputs).**

<!-- example:cpa -->
Inputs: spend of $1,000 treated as known, and the conversion counts in the first column (illustrative input, not a benchmark). Cost per conversion = spend ÷ conversions; the interval is the spend divided by the exact 95% limits of the expected count.

| Conversions | Cost per conversion | Exact 95% interval for the true cost per conversion | Interval relative to the observed value |
|---|---|---|---|
| 5 | $200.00 | $85.70 to $615.96 | −57.1% to +208.0% |
| 10 | $100.00 | $54.38 to $208.53 | −45.6% to +108.5% |
| 30 | $33.33 | $23.35 to $49.40 | −30.0% to +48.2% |
| 50 | $20.00 | $15.17 to $26.95 | −24.1% to +34.7% |
| 100 | $10.00 | $8.22 to $12.29 | −17.8% to +22.9% |
| 500 | $2.00 | $1.83 to $2.19 | −8.4% to +9.4% |

- The interval is lopsided: above the observed value it reaches further than below it, because dividing by a count that might have been low gives a large number.
- At 5 conversions the upper limit is 3.08 times the observed cost per conversion; at 500 it is 1.09 times.
<!-- /example:cpa -->

Sources: F34, F35

### 4.6 The chance that a period misses its target

**Our derivation `[I]`.** Hold spend fixed and the true cost per conversion constant. The observed cost per conversion is C ÷ n, so it is more than 20% above the true value when n is below λ ÷ 1.2 and more than 20% below it when n is above λ ÷ 0.8. With n Poisson, the exact probabilities follow from the Poisson distribution (F28). This is the arithmetic behind Google's remark that low daily conversion volume brings more variation "merely due to random chance" (F12).

**Worked example 5 (illustrative inputs).**

<!-- example:miss -->
Inputs: the expected number of conversions in the period (first column; illustrative input, not a benchmark), spend fixed, and a true cost per conversion that never changes. Exact Poisson probabilities. "High" means the observed cost per conversion is above the true one by more than 20%, "low" below it by more than 20%.

| Expected conversions | Observed cost per conversion more than 20% high | More than 20% low | Off by more than 20% either way | Off by more than 50% either way |
|---|---|---|---|---|
| 5 | 44.0% | 23.8% | 67.8% | 27.9% |
| 10 | 33.3% | 20.8% | 54.1% | 13.2% |
| 20 | 22.1% | 11.2% | 33.3% | 6.6% |
| 50 | 11.2% | 4.2% | 15.5% | 0.7% |
| 100 | 4.6% | 0.7% | 5.3% | 0.0% |
| 500 | 0.0% | 0.0% | 0.0% | 0.0% |

- With nothing changing in the account, a small count misses a 20% band often, and a large count almost never does. A 0.0% means a value under 0.05%, rounded: it is small, not zero.
- This is chance alone. It is not a measure of any real change in the auction.
<!-- /example:miss -->

Sources: F12, F28

### 4.7 How many conversions for a stated precision

**Our derivation `[I]`.** Set the relative half-width ±z ÷ √n equal to a wanted width ε and solve: n = (z ÷ ε)². The exact interval of section 4.2 asks for a few more.

**Worked example 6 (illustrative widths).**

<!-- example:needed -->
Inputs: the relative half-widths in the first column (illustrative targets, not benchmarks). 95% confidence. The exact interval is lopsided, so "half-width" needs a definition: the third column uses half the interval's length ÷ n; the fourth uses the longer (upper) side ÷ n, which is the safer reading.

| Wanted relative half-width of the interval | Rule (1.96 ÷ width)², rounded up | Smallest n, half the interval's length | Smallest n, longer side of the interval |
|---|---|---|---|
| 50% | 16 | 18 | 24 |
| 20% | 97 | 102 | 116 |
| 10% | 385 | 395 | 423 |

- Judged on the longer side, the exact interval needs 6, 14, 28 more conversions than judged on half its length, for the three widths in turn.
- Google's figures for "evaluate over at least 30 conversions (50 for Target ROAS)" sit between the first two rows.
<!-- /example:needed -->

Google's counts of 15 (eligibility for Target ROAS, F20, F22), 30 (measurement periods, F17) and 50 (Target ROAS, F17, F13) are minimums. Examples 1 and 4 show what small counts buy: at 15 conversions the count alone is uncertain by about half, which is why eligibility and reliable evaluation are different bars `[I]` (F17, F20).

**Worked example 6b (the 40-conversion case in module 04, section 2.5).** Google's table has no row between fewer than 30 and 50 conversions. The numbers below are what the same arithmetic gives for 40.

<!-- example:module40 -->
Inputs: 40 conversions in a month and a cost-per-conversion target of $50 (the module's own illustrative numbers); spend of $2,000 (so the observed cost per conversion equals the target).

- Count noise alone: ±1.96 ÷ √40 = ±31.0%. Exact 95% interval for the expected count: 28.6 to 54.5.
- The true cost per conversion that is consistent with 40 conversions on that spend, found by dividing it by those limits, is from $36.72 to $69.99.
- Google's table has no row between fewer than 30 and 50 conversions, so it gives no figure for this case.
<!-- /example:module40 -->

Sources: F13, F17, F20, F22, F34

### 4.8 Telling a real change from noise

**Theory `[T]` and our step `[I]`.** The delta method (F35) propagates error through a function of independent counts. Applied by us `[I]` to the log of the ratio of two independent Poisson counts n1 and n2, it gives a standard error of √(1 ÷ n1 + 1 ÷ n2). A two-sided 5% test with 80% power detects a difference of 1.96 + 0.84 = 2.8 standard errors for a difference of means (OpenIntro Statistics 7.4, F37); using 2.8 on a log ratio is also our step `[I]`, as F37 does not cover it.

**Worked example 7 (illustrative counts, equal spend in both periods).**

<!-- example:compare -->
Inputs: n conversions in each of two periods with the same spend (illustrative input, not a benchmark); Poisson counts; the standard error of the log of the ratio of two counts is √(1/n + 1/n).

| Conversions in each period | Standard error of log ratio | Cost-per-conversion change that 95% noise would hide | Rise in cost per conversion detectable with 80% power |
|---|---|---|---|
| 30 | 0.258 | −39.7% to +65.9% | +106.1% |
| 50 | 0.200 | −32.4% to +48.0% | +75.1% |
| 100 | 0.141 | −24.2% to +31.9% | +48.6% |
| 500 | 0.063 | −11.7% to +13.2% | +19.4% |

- A before-and-after gap smaller than the third column cannot be told from chance. The arithmetic treats the two counts as independent Poisson counts and ignores every other difference between the periods.
<!-- /example:compare -->

Reading `[I]`: after a target change Google says to give Smart Bidding 1 to 2 conversion cycles to reach a new goal (F40) and to judge over 2 conversion cycles or 2 weeks, whichever is longer (F24). Example 7 adds a second condition: the periods need enough conversions, or a modest real change cannot be told from chance.

Sources: F24, F35, F37, F40

### 4.9 When counts are noisier than Poisson

**Theory `[T]`.** Real counts often vary more than a Poisson model allows (overdispersion). The variance is then φ times the mean, and one common remedy is to multiply the variance by an estimated φ (F36).

**Worked example 8 (illustrative factors).**

<!-- example:dispersion -->
Inputs: a count of 50 conversions and a dispersion factor φ (the variance is φ times the mean; φ = 1 is Poisson). The factors are illustrative input, not a benchmark.

| φ | Relative spread √(φ ÷ n) | Rough 95% half-width | Conversions for a ±20% half-width, φ × (1.96 ÷ 0.2)² |
|---|---|---|---|
| 1 | 14.1% | ±27.7% | 97 |
| 2 | 20.0% | ±39.2% | 193 |
| 4 | 28.3% | ±55.4% | 385 |

- If real counts are more variable than Poisson, every interval above is too narrow by a factor of √φ.
<!-- /example:dispersion -->

Sources: F36

### 4.10 Reaching a threshold is itself chance

**Our derivation `[I]`.** A rule such as "at least 15 conversions in 30 days" is checked against one count, and the count is a draw from a distribution around λ. A campaign whose expected count equals the threshold passes only about half the time.

**Worked example 9 (illustrative expected counts).**

<!-- example:threshold -->
Inputs: a threshold k (15 and 50 are figures that Google's pages state for Target ROAS eligibility and for evaluation) and an expected count of conversions in the period (illustrative input, not a benchmark). Chance that a Poisson count reaches the threshold.

| Threshold k | Expected conversions in the period | Chance of reaching k |
|---|---|---|
| 15 | 10 | 8.3% |
| 15 | 15 | 53.4% |
| 15 | 20 | 89.5% |
| 15 | 30 | 99.9% |
| 50 | 40 | 7.0% |
| 50 | 50 | 51.9% |
| 50 | 60 | 91.6% |
| 50 | 70 | 99.5% |

- When the expected count equals the threshold, reaching it is a little better than a coin toss, not a certainty. Counts well above it are needed for a safe pass.
<!-- /example:threshold -->

Sources: F20, F28

### 4.11 What the Learning status can and cannot say

**Google states `[M]`.** The status is triggered by structural changes and lasts at most 7 days (F14, F26). The table separately gives an initial learning period of up to 4, 3, 2 and 2 weeks by conversion volume (F6 to F9).

**Our reasoning `[I]`.** Google's pages therefore use two clocks: a label of at most 7 days and a learning period of up to 4 weeks, the first being a flag on the strategy and the second a rule of thumb for how long data takes to build. The time to collect n conversions is n divided by the conversion rate per day, so a lower-volume campaign needs longer to reach the same precision, which agrees with the table's longer learning periods at lower counts (F6 to F9). Google does not say whether a change discards earlier data, only that changing settings makes Smart Bidding relearn some or all of what it learned, and that temporary declines are normal (F38, F23). If the system relearns, its effective count n is smaller than the account's total, and the precision of sections 4.2 to 4.5 falls with it. That step is our inference, not a Google statement.

Sources: F6, F7, F8, F9, F14, F23, F26, F38

## 5. What Google states, what is theory, what is not stated

**Google states `[M]`:**
- The Learning status is triggered by structural changes, lasts at most 7 days, and does not stop ads (F14, F15, F26).
- The four-row table of fluctuation, reaction time and initial learning period by conversion count, which does not apply to all-time or multi-month periods (F1, F2, F11).
- Changing settings makes Smart Bidding relearn some or all of what it learned (F38).
- Evaluating over more conversions brings results closer to target, and low daily volume brings more variation by chance (F10, F12).
- Minimum counts for eligibility and evaluation: 15, 30, 50 conversions in various periods (F3, F5, F13, F17, F19, F20, F21).

**Theory `[T]`** (what these sources show, not what Google does):
- A rare-event count has relative spread 1 ÷ √λ (NIST handbook, F28), with exact and approximate intervals (F30, F34).
- Intervals for a rate: Wilson, Clopper-Pearson (F31 to F33).
- General error propagation (F35) and the 2.8-standard-error power rule for a difference of means (F37); overdispersion (F36). Their use on a ratio of two counts is our step `[I]`.

**Our reasoning `[I]`:** the Poisson model for conversions per period, the upside-down interval for cost per conversion, the chance of missing a band, the counts needed for a precision, the "chance of reaching k", and the comparison with Google's figures.

**Not stated by Google, so unknown:**
- what "fluctuation" measures, over what period, with what confidence (F2);
- the formula or data behind the table's figures;
- the statistical rule for leaving Learning, and whether a change discards earlier data (F27);
- how conversions are pooled across days for the table's "time period".

## 6. What this means in practice

Only where the sources support it:
- One bad week at low volume is within chance. At 5 to 20 expected conversions, a period often misses its target by 20% with nothing changed (Example 5), and Google also says low volume means more chance variation (F12) `[I]`.
- A cost per conversion from 10 conversions is only known to within a wide range, and the range is wider on the high side (Example 4) `[I]`.
- To judge a target change at 30 to 50 conversions a period, expect to see only large changes (Example 7); Google's "30-50 conversions" is therefore a minimum, not a comfortable margin `[I]` (F3).
- Merging data (a longer period, or fewer, larger campaigns) buys precision as 1 ÷ √n `[I]`. For Target ROAS, Google also says performance generally improves when an account runs fewer, larger campaigns that get more conversions `[M]` (F39).

## 7. Related modules

- [01 System model](../01-system-model.md), section 2.5: Learning status and the clocks.
- [04 Bidding and budget](../04-bidding-budget.md), sections 2.1, 2.4 and 2.5: what Smart Bidding needs, Target ROAS data thresholds, and the conversion-volume table.
- [Limits and rules reference](../reference/limits.md): the numbers Google sets.
- [Ad Rank, price, budget and pacing](ad-rank-pacing.md): the auction side of the same system.
- Meta's counterpart: [the statistics of the learning phase](../../meta/maths/learning-phase-stats.md).

## 8. Sources

Google Ads Help pages read on 2026-12-17: Smart Bidding performance and conversion volume (answers 10276705, 10285843), bid strategy statuses (6263057), guide for new Smart Bidding campaigns (16797388), measuring Smart Bidding performance (7065882), Target ROAS (14280094), and the Smart Bidding setup page (10276704). Facts are in `google/research/facts.jsonl`; the F numbers resolve through `google/research/source-maps/maths-learning-data-volume.json`. The new facts have ids starting `g04-20261217`.

Theory (facts reused from the Meta pages M-06 and M-08, read there):
- NIST/SEMATECH e-Handbook of Statistical Methods: 1.3.6.6.18 and 1.3.6.6.19 (binomial, Poisson), 2.5.5 (propagation of error), 7.2.4.1 (intervals for a proportion), 7.2.5 (Poisson counts) (F28 to F31, F32, F33, F35).
- Exact Poisson interval as printed by the National Center for Health Statistics, Vital and Health Statistics Series 2 No. 198, with the original in Garwood, Biometrika 28 (1936) (F34).
- Roback and Legler, Beyond Multiple Linear Regression, section 4.9 (F36).
- Diez, Barr and Cetinkaya-Rundel, OpenIntro Statistics, section 7.4 (F37).

Sources: F1–F40
