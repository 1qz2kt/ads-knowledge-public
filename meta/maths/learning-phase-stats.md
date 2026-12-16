# The statistics of the learning phase: why about 50 results, and what "Learning limited" means

Verified on: 2026-12-15 for the standard statistics, the developer reference, the 21 Oct 2026 blog post, the 2014 paper and the script, and 2026-12-16 for the textbook sources F42–F44; the Help Centre statements in 6.1 come from knowledge-base facts last read 2026-11-30 to 2026-12-05 and were not re-read on 2026-12-15 · Review: pending (the writer of this page is not its reviewer) · Every number in the worked examples is computed by [`examples/learning-phase-stats.py`](examples/learning-phase-stats.py), and its `--check` fails if the page and the script disagree.

This page asks one question about Meta's learning phase: what does the statistics of counting a few events say about the numbers Meta publishes? It keeps three things apart at every step: what **Meta states** (`[M]`, `[E]`), what is **standard statistics** from textbooks, handbooks and papers (`[T]`), and what **we infer or compute ourselves** (`[I]`). Meta's pages give the rule but not its derivation, so most of the reasoning below is `[T]` and `[I]`, and none of it is presented as Meta's own explanation. The tags are explained in [meta/README.md](../README.md#evidence-tags). On this page `[T]` means a standard statistics result whose source is named in section 9 and was read for this page; it is true as maths and says nothing about how Meta applies it. `[P]` marks one source, F41: a named author's arXiv preprint that was read for this page and has not been peer reviewed. No claim on this page is unchecked background knowledge (the K tag).

Total value, bidding and pacing are not re-derived here: they belong to the [auction value, pacing and budget allocation page](auction-pacing.md). The formulas of the bid strategies belong to the [bid-strategy maths page](bid-strategy-maths.md).

## 1. The question this page answers

Meta says an ad set usually leaves the learning phase after about 50 results in the week after its last significant edit, and that it exits as soon as it can deliver stably `[M]`. It labels an ad set "Learning limited" when the ad set is unlikely to get about 50 optimisation events in that week `[M]`. It says a significant edit sends an ad set back into learning `[M]`.

Sources: F1, F2, F4, F10.

Three questions follow, and a beginner can fairly ask all three:

1. **Why would about 50 results matter?** What happens, statistically, when a system tries to learn a rate from few events?
2. **What kind of statement is "Learning limited"?** A count, a forecast, or a verdict?
3. **Why does a significant edit restart the clock?** Why not keep the events already collected?

**The short answers (all `[T]` or `[I]`; none is a Meta statement):**

- A count of results has a natural wobble. With *n* results the wobble is about 1 part in √*n*, so with <!--c:meta_n-->50<!--/c--> results it is about <!--c:rse50-->14.1%<!--/c--> of the count, and a 95% range runs from <!--c:g50lo_rel-->−26%<!--/c--> to <!--c:g50hi_rel-->+32%<!--/c--> around what you saw. About <!--c:meta_n-->50<!--/c--> is a point on a smooth curve, not a cliff: 10 results is far noisier, 100 is better, 1,000 better still. Meta does not say it chose <!--c:meta_n-->50<!--/c--> for this reason. `[I]`
- "Learning limited" is, by Meta's wording, a prediction about a future count ("unlikely to get about 50"). A prediction made from a few early events carries its own wobble.
- A significant edit changes what the earlier events were measuring. Old events estimate the old set-up. Whether to keep or drop them is a trade between bias and noise, and the trade depends on how big the change is.

## 2. The idea in plain words

Take a coin that lands heads rarely, say about once in 40 throws, and suppose you do not know the exact chance. You throw it and count the heads. Throw it 40 times and you may see 0, 1, 2 or 3 heads, so your guess about the chance is wild. Throw it 4,000 times and you see about 100 heads, and the guess is fairly steady. What decides how steady the guess is is the **number of heads you counted**, not the number of throws. (This is an analogy, not a model of an advertiser.) `[I]`

An ad set is in the same position. Every time it is shown, a person either does the wanted thing (a purchase, a lead) or does not, and the wanted thing is rare. Anyone judging how well the ad set can do, and what each result costs, from its own results has only the results counted so far. With few results, both the estimated rate of results and the cost per result swing from one week to the next. With more, they settle. Meta's models also draw on other data (Step 9), and how far the learning-phase status relies on the ad set's own count is not stated `[I]`.

Meta's own picture is that during the learning phase the system is still working out how to deliver, performance is less stable and cost per result is usually higher `[M]`.

Sources: F1, F2, F3, F4, F19.

## 3. Notation

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| *N* | The number of results in the window, before you have seen it (random) | count | `[I]` |
| *n* | The number of results actually seen | count | `[I]` |
| *λ* (lambda) | The expected number of results in the window: the average you would get if you could run the same week many times | count | `[T]` F30 |
| *T* | The window: the week after the last significant edit | 7 days | `[M]` F1 |
| *k*, *t* | *k* = results in a sample used to estimate a rate; *t* = the trials that sample came from (impressions, clicks or whatever the rate is "per") | count | `[I]` |
| *p*, *p̂* | The true rate of results per trial, and its estimate *k* ÷ *t* | share | `[I]` |
| *S* | Spend over the window | currency | `[I]` |
| *c*, *ĉ* | True cost per result *S* ÷ *λ*; observed cost per result *S* ÷ *n* | currency per result | `[I]` |
| *z* | Normal-curve multiplier for a confidence level, taken at the 1 − α/2 point of the standard normal curve: <!--c:z95-->1.96<!--/c--> for <!--c:conf-->95%<!--/c--> | none | `[T]` F36 |
| relative spread | Standard deviation ÷ mean (the coefficient of variation) | share | `[T]` F30 |
| *φ* (phi) | Dispersion: variance ÷ mean. It is 1 for a pure Poisson count | none | `[T]` F44 |

Meta's pages use "results" and "optimisation events" for the count that matters in these rules; this page treats them as the same count `[I]`. Cost per result is spend divided by results, as in Ads Manager, which may model results it cannot count directly `[M]` F46.

## 4. The derivation, step by step

### Step 1. A count of rare results behaves like a Poisson count

If each time the ad is shown there is a small, fixed chance *p* of a result, and the shows are independent, the number of results out of a very large number of shows follows the Poisson distribution to a close approximation (the "law of rare events", or Poisson limit of the binomial) `[T]`. Its mean is *λ*, its variance is also *λ*, and so its standard deviation is √*λ* `[T]`.

Sources: F30, F31.

This is a model, and a simple one: results arrive independently, each at some average rate. Meta publishes no count model for the learning phase, so this one is ours `[I]`. Real delivery departs from it, and it matters which departures break it `[I]`:

- **Breaks it, in the variance.** If the rate itself swings unpredictably from day to day or week to week, or if one person can produce more than one result so that results come in clusters, the variance is larger than the mean (Step 7).
- **Breaks it, in the forecast.** If the rate drifts during the week, for example while the system is still learning (Meta says performance is less stable then `[M]` F2, F3), the early days no longer predict the rest of the week (Example 5). An edit can also change the rate (Step 9).
- **Does not break it.** If the rate changes along a pattern fixed in advance, such as time of day or day of week, the weekly total is still Poisson, with a mean that adds up the rate over the week. And if the chance of a result differs from show to show, because the delivery system picks whom to show the ad to, the count is a sum of independent yes/no outcomes with mean Σ*p* and variance Σ*p*(1 − *p*): a little below the mean, not above it.

### Step 2. The relative spread of a count is 1 ÷ √*n*

If the variance equals the mean, then

> relative spread = √*λ* ÷ *λ* = 1 ÷ √*λ*  `[T]`

NIST's handbook prints the coefficient of variation of a Poisson count as 1 divided by the square root of its mean `[T]` F30. Seen from the other side, with *n* results observed, the best single guess for *λ* is *n*, and the relative spread of that guess is about 1 ÷ √*n*. Quadrupling the results (<!--c:quad-->4<!--/c--> times as many) halves the relative spread. With *n* = <!--c:meta_n-->50<!--/c--> the relative spread is <!--c:rse50-->14.1%<!--/c-->; with 10 results it is <!--c:rse10-->31.6%<!--/c-->; with 100, <!--c:rse100-->10.0%<!--/c-->; with 1,000, <!--c:rse1000-->3.2%<!--/c--> `[I]`. Example 1 shows the exact intervals.

**What range does a count of *n* leave open?** The usual shortcut, ±1.96 ÷ √*n*, gives ±<!--c:wald50-->28%<!--/c--> at *n* = <!--c:meta_n-->50<!--/c-->. It is a normal-curve approximation, which NIST calls reasonable when the expected count is above 10 and good above 20 `[T]` F33. Because small counts are lopsided (a count cannot go below zero but can run far above its mean), the exact interval is lopsided too: for <!--c:meta_n-->50<!--/c--> results at <!--c:conf-->95%<!--/c--> confidence it runs from <!--c:g50lo-->37.1<!--/c--> to <!--c:g50hi-->65.9<!--/c-->. The exact (Garwood) interval is the 0.025 and 0.975 points of two gamma curves, or half of the matching points of chi-square curves with 2*n* and 2*n* + 2 degrees of freedom `[T]` F39. The script solves the same two Poisson-tail equations directly, so it needs no tables. `[I]`

**Count thresholds set this way elsewhere.** Public statistics follow the same logic. The US National Center for Health Statistics used to publish a rate only when it rested on at least 20 events, which corresponds to a relative standard error of about 23% if the count is Poisson; under its current standard, which limits the width of the exact interval to 160% of the rate, a count of 10 already passes the width test `[T]` F35. CDC WONDER gives the relative standard error of a rate from D deaths as 100 × √(1/D) and marks rates from fewer than 20 deaths unreliable `[T]` F34. These are health agencies' rules for their own data. They show only that picking a minimum event count from the 1 ÷ √*n* curve is ordinary practice, and not that Meta did so.

Sources: F30, F33, F34, F35, F39.

### Step 3. Confidence intervals for a conversion rate

A **confidence interval** is a range built by a rule that, over many repeated samples, contains the true value a stated share of the time, called the level of the interval. It is not a statement that the true value is inside this particular range with that probability. A rate is estimated as *p̂* = *k* ÷ *t*. Three standard intervals, in rising order of care `[T]`:

- **Wald** (the textbook shortcut): *p̂* ± *z* √(*p̂*(1 − *p̂*) ÷ *t*). It can give an impossible negative lower limit, and is unreliable for small counts or for rates near 0 or 1 `[T]` F36.
- **Wilson**: centre = (*p̂* + *z*²/(2*t*)) ÷ (1 + *z*²/*t*), half-width = *z* √(*p̂*(1 − *p̂*)/*t* + *z*²/(4*t*²)) ÷ (1 + *z*²/*t*), the form NIST prints `[T]` F37. It stays inside 0 to 1 and behaves well at small counts.
- **Exact (Clopper–Pearson)**: the upper limit is the rate at which seeing *k* or fewer results has chance α/2, and the lower limit the rate at which seeing *k* or more has chance α/2. It never falls below its stated coverage and is usually conservative, meaning wider than needed `[T]` F38.

Sources: F36, F37, F38.

**The key point for the learning phase** is how the precision of *p̂* depends on its inputs. For a count with a small chance per trial, the binomial coefficient of variation is √((1 − *p*) ÷ (*p* *t*)) `[T]` F32. Since *p* is small, (1 − *p*) is close to 1, and *p* *t* is the expected number of results, so

> relative spread of *p̂* ≈ 1 ÷ √*k*  `[I]` (binomial coefficient of variation `[T]` F32)

The precision of a rate is set by the **count of results**, and not by the number of impressions. Two samples with the same number of results have about the same relative precision, even if one needed many times as many trials because its rate was lower, as long as the rate is small. Example 2 puts numbers on this.

**How many results for a given precision?** Setting the 95% half-width equal to a target share *e* of the estimate gives *n* ≈ (*z* ÷ *e*)². For ±30% that is <!--c:events_30pct-->43<!--/c--> results; for ±20%, <!--c:events_20pct-->97<!--/c-->; for ±10%, <!--c:events_10pct-->385<!--/c-->; for ±5%, <!--c:events_5pct-->1537<!--/c--> `[I]`. So about <!--c:meta_n-->50<!--/c--> results correspond to a 95% range of roughly ±<!--c:rel_half_50-->28%<!--/c--> around the estimate. That describes what <!--c:meta_n-->50<!--/c--> buys. Meta does not say it picked <!--c:meta_n-->50<!--/c--> to reach this precision `[I]`.

Sources: F32.

### Step 4. Cost per result is a ratio, and it wobbles like 1 ÷ √*n* too

Spend over the week is a number you set (a budget); the results are the random part. (That holds for an ad set that spends its budget. Under a cost cap or bid cap, a cause of Learning limited `[M]` F6, spend is itself random and tied to results.) Then observed cost per result is *ĉ* = *S* ÷ *n*. A ratio with a random denominator has two properties `[T]`:

- **Its spread.** The delta method (first-order propagation of error) says that the spread of a function of a random variable is about the function's slope times the spread of the variable `[T]` F40. Here the function is *S* ÷ *N*, its slope at *λ* is −*S* ÷ *λ*², and the variance of *N* is *λ*, so the variance of *ĉ* is about *S*² ÷ *λ*³, and

> relative spread of the cost per result ≈ 1 ÷ √*λ*  `[I]` (delta method `[T]` F40, Poisson variance `[T]` F30)

  This is the same 1 ÷ √*n* as for the count itself. The approximation is good when the denominator has a small coefficient of variation, which is the case when *λ* is not small `[P]` F41.

- **Its bias.** Jensen's inequality says that for a convex function the average of the function is at least the function of the average `[T]` F42. The function 1 ÷ *x* is convex for positive *x*, so the average observed cost per result is a little above the true one. Franz (2007) says a ratio estimator is biased, and that the problem shrinks as the denominator's coefficient of variation shrinks `[P]` F41. The second-order delta approximation puts the average at about *c* × (1 + 1 ÷ *λ*) `[I]`. It understates at small *λ*: at *λ* = <!--c:lam_ten-->10<!--/c--> it gives <!--c:bias10_approx-->+10.0%<!--/c--> against the exact <!--c:bias10-->+13.0%<!--/c--> (Example 3).

Two corollaries `[I]`. If a week produces no results, cost per result is undefined: *S* ÷ 0 (Franz says that strictly a ratio estimator then has neither an expected value nor a variance `[P]` F41). And the cost per result you read on a week with few results is both noisy and, on average, slightly too high. Example 3 gives the exact figures.

Sources: F30, F40, F41, F42.

### Step 5. Reaching 50 is itself a matter of chance

Meta says ad sets usually exit after about 50 results and that they exit as soon as they can deliver stably, and it states Learning limited as a rule about a count `[M]` F1, F4. This step treats 50 as a hard count, to see what that would imply `[I]`. Even if you know the *expected* count *λ*, the count you get is random. If *λ* equals exactly <!--c:meta_n-->50<!--/c-->, the chance of <!--c:meta_n-->50<!--/c--> or more is only <!--c:p_at_50-->52%<!--/c--> `[I]`: about as likely as not. To be fairly sure of getting <!--c:meta_n-->50<!--/c--> or more, the expected count has to sit above it. The expected count is the weekly budget divided by the cost per result, so the daily budget has to sit above <!--c:meta_n-->50<!--/c--> × cost per result ÷ <!--c:meta_days-->7<!--/c--> `[I]`. The multiples are in Example 4.

The same fact seen over time: if results arrive at random moments at a steady average rate (a Poisson process), each wait is exponential, and the wait for the 50th is a sum of 50 independent waits, so its average is 50 ÷ rate and its standard deviation is √50 ÷ rate. When the expected weekly count is exactly <!--c:meta_n-->50<!--/c-->, the 50th result arrives on average on day <!--c:meta_days-->7<!--/c-->, give or take <!--c:t50_sd-->1.0<!--/c--> day `[I]`.

### Step 6. "Learning limited" is a forecast, and a forecast from few events is noisy

Meta's definition: an ad set is learning limited when it is *unlikely* to get about 50 optimisation events in the week after its last significant edit. Meta adds that the diagnosis can be made at any time after the ad set is created or significantly edited; that it is not a penalty but a sign the budget is not being spent effectively because the system cannot optimise with the current set-up; and that the status goes back to Active once enough events have arrived since the last significant edit `[M]`. Meta lists causes (small audience, low budget, low bid or cost control, high auction overlap, an infrequent optimisation event, too many ads at once) and fixes (combine ad sets and campaigns, widen the audience, raise a too-low budget or bid, choose a more frequent event) `[M]`.

Meta's developer reference describes the same state in three values of a `status` field: LEARNING, SUCCESS (exited the learning phase) and FAIL (not generating enough results to exit). It gives a `conversions` field that counts the ad set's conversions since its last significant edit, and fields for a "dynamic learning phase" with a conversions threshold and a days threshold, without values `[M]`. The developer reference does not say that FAIL is what the screen calls Learning limited; we read it so because of the matching wording `[I]`.

Sources: F4, F5, F6, F7, F8, F9, F22, F23, F24.

Three points follow in statistical terms, each marked `[I]`:

1. **The word "unlikely" is a probability statement about a future count.** In the language of Step 5, it says the chance of 50 or more results is low. Meta publishes no cut-off for "unlikely" and does not say how the forecast is made.
2. **A forecast from the first days is wide.** If a forecast simply scales what has been seen so far (*k* results in *d* days, so *k* × 7 ÷ *d* for the week), its relative spread is 1 ÷ √*k* for the *k* results seen so far, which is larger than for a full week. What the label turns on is the final count, the results already seen plus the results still to come, and only the second part is uncertain. Example 5 puts a number on the chance that a week ends at 50 or more.
3. **Every cause Meta lists lowers *λ*** (expected results in the window), each in a different way: a small audience and a low bid limit the shows; a low budget limits spend; a rare optimisation event lowers the rate of results per show; overlap and too many ads split the same events across competing ad sets. Combining ad sets pools their events into one count, which is why it raises *λ* for the combined ad set. This is our reading of Meta's list, not a Meta statement.

Meta also gives a different threshold for Shops ads: an ad set is learning limited unless it has at least 17 website purchases and 5 Meta purchases after 7 days `[M]`. Meta does not say why these numbers differ from 50.

Sources: F1, F18.

### Step 7. Real counts can be noisier than Poisson

Counts that vary more than a Poisson count allows are called overdispersed: the variance is larger than the mean. Two remedies are common. The quasi-Poisson model multiplies the Poisson variance by an estimated dispersion factor *φ*, which is close to 1 when there is no overdispersion. The negative binomial model treats the count as Poisson with a rate that itself follows a gamma distribution; its variance is mean + mean² ÷ *r*, and a smaller *r* means more overdispersion `[T]` F44. For one week's count with mean *λ*, they read like this:

- **Constant dispersion *φ*** (variance = *φ* × mean; the quasi-Poisson model). The relative spread becomes √(*φ* ÷ *λ*), and the same precision needs *φ* times as many results `[I]`. Example 1 uses this form because it is the simplest.
- **A rate that itself moves.** If the rate behind the week's count is random with a gamma spread (mean *λ*, variance *λ*² ÷ *r*), the count is negative binomial with variance *λ* + *λ*² ÷ *r*, `[T]` F44, and its relative spread is √(1 ÷ *λ* + 1 ÷ *r*) `[I]`. That cannot fall below 1 ÷ √*r* however many results you collect: if the underlying rate wobbles from week to week, more results never remove that part of the spread. Where the extra spread comes from a moving rate, "*φ* times as many results" therefore understates what is needed `[I]`.

Meta does not publish the dispersion of results. Example 1 shows what an illustrative *φ* of <!--c:od-->2<!--/c--> would mean `[I]`.

Sources: F44.

### Step 8. What "about 50" buys when two ad sets are compared

Two ad sets with the same spend and *n*₁ and *n*₂ results have a cost-per-result ratio *ĉ*₁ ÷ *ĉ*₂ = *n*₂ ÷ *n*₁. Applying the first-order formula to a quotient of two independent counts, each with variance equal to its mean, gives a relative variance of the ratio of 1 ÷ *n*₁ + 1 ÷ *n*₂ `[T]` F40, F30. With equal counts *n* the standard error of the log ratio is therefore √(2 ÷ *n*) `[I]`. Meta publishes no statement on comparing ad sets by cost per result. Example 6 shows the gaps that <!--c:meta_n-->50<!--/c--> results per ad set can and cannot show.

Sources: F30, F40.

### Step 9. Why a significant edit restarts the count

What Meta states: only significant edits re-enter learning, and other edits affect delivery without resetting it `[M]`. Always significant: any change to targeting, any change to ad creative, any change to the optimisation event, adding an ad to the ad set, pausing the ad set for seven days or longer, and changing the bid strategy `[M]`. Whether a budget change counts depends on its size: Meta's examples are that a budget change from USD 100 to USD 101 is unlikely to send ad sets back into learning, while one from USD 100 to USD 1,000 may `[M]`. Meta recommends waiting until an ad set is out of the learning phase before editing it, and grouping changes so that one learning phase is used instead of several `[M]`. It says to use the date of the last significant edit as the start of the reporting window for cost per optimisation event `[M]` F14; the count of about 50 results also runs from that edit `[M]` F1. The developer reference's `conversions` field counts conversions since the last significant edit `[M]`.

Sources: F10, F11, F12, F13, F14, F17, F21, F22, F23.

Meta does not give a statistical reason for any of this. Here is the statistical reading, marked `[I]`:

- **The old events measure the old set-up.** If an edit changes who sees the ad (targeting), what they see (creative), what counts as success (optimisation event) or how the system is told to bid (bid strategy), the true rate of results *p* after the edit is not the rate before. Results counted before the edit are draws from a different distribution.
- **Pooling old and new data trades bias for noise.** The error of an estimate of a true rate has two parts: mean squared error = variance + bias² `[T]` F43. (The textbook writes it for predicting a new observation, which adds a third term, plain noise, that no choice of data removes.) New data alone is unbiased but noisy; pooled data is steadier but biased towards the old rate. Which wins depends on how big the change is compared with the noise. For a small change, pooling wins; for a large one, discarding wins. Example 7 shows both. Under its inputs the break-even is a rise of about <!--c:pool_breakeven-->+59%<!--/c--> or a fall of about <!--c:pool_breakeven_fall-->−36%<!--/c--> in the rate. It moves closer to zero as post-edit data accumulate, and a weighted mix of old and new data beats both extremes (the break-even figures and the last two statements are our arithmetic `[I]`).
- **So "significant by size" is statistically coherent, on an assumption.** Meta's size examples are budget changes, and in this page's model a budget change alters how many trials the ad set gets, not the rate per trial. If a large budget change also moves the rate per show (for example by reaching people less likely to buy), the trade-off in the last point applies; a small change leaves the rate nearly the same. A rule that restarts for big changes and not for small ones would then match that trade-off. This is a reading of Meta's size-dependent budget examples, not Meta's stated reason.
- **The count since the edit is what the exit rule uses.** Meta counts results in the week after the last significant edit `[M]` F1, so an edit on day 5 moves the window and the earlier results no longer count.

What the statistics cannot tell is whether Meta's models discard the earlier events at an edit or keep and down-weight them. Meta says the system never stops learning `[M]` F1, and the learning phase is a status shown to advertisers; whether model state is reset when the status restarts is not stated. Meta's 2014 click-prediction paper describes a Bayesian model that keeps an uncertainty for every weight and makes each weight's learning rate depend on that uncertainty `[E]` F25, and its engineering posts say its ranking models share what they learn across products and objectives and use content features to help cold-start cases such as new ads `[E]` F28, F29. That is consistent with models that do not start from nothing at an edit, but none of it says what happens at one.

Sources: F1, F25, F28, F29, F43.

## 5. Worked examples

All inputs marked "illustrative input" are round numbers chosen by us to show the method. They are not benchmarks, not typical values and not Meta figures. The only Meta constants are the rule's <!--c:meta_n-->50<!--/c--> results and <!--c:meta_days-->7<!--/c--> days `[M]` F1. Every other number below is computed by the script `[I]`.

### Example 1. How noisy is a count of results?

Input: a count *n* of results, from <!--c:five-->5<!--/c--> up to <!--c:thousand-->1,000<!--/c--> (the rows below). The table gives the relative spread `1 ÷ √n` and the exact <!--c:conf-->95%<!--/c--> interval for the true mean count `[T]` F39, `[I]`.

<!--table:count-->
| Results seen, n | Relative spread, 1/√n | 95% interval for the true mean count | Same interval relative to n |
|---|---|---|---|
| 5 | 44.7% | 1.6 to 11.7 | −68% to +133% |
| 10 | 31.6% | 4.8 to 18.4 | −52% to +84% |
| 20 | 22.4% | 12.2 to 30.9 | −39% to +54% |
| 50 | 14.1% | 37.1 to 65.9 | −26% to +32% |
| 100 | 10.0% | 81.4 to 121.6 | −19% to +22% |
| 200 | 7.1% | 173.2 to 229.7 | −13% to +15% |
| 400 | 5.0% | 361.8 to 441.2 | −10% to +10% |
| 1000 | 3.2% | 939.0 to 1,064.0 | −6% to +6% |
<!--/table-->

**Reading.** At <!--c:meta_n-->50<!--/c--> results the true mean could plausibly be anywhere from <!--c:g50lo-->37.1<!--/c--> to <!--c:g50hi-->65.9<!--/c-->. At <!--c:ten-->10<!--/c--> results the range runs from half to nearly double. The curve flattens: going from <!--c:meta_n-->50<!--/c--> to <!--c:hundred-->100<!--/c--> results narrows the relative spread from <!--c:rse50-->14.1%<!--/c--> to <!--c:rse100-->10.0%<!--/c-->; going from <!--c:hundred-->100<!--/c--> to <!--c:thousand-->1,000<!--/c--> gets it to <!--c:rse1000-->3.2%<!--/c-->. The figures for <!--c:ten-->10<!--/c--> and <!--c:twenty-->20<!--/c--> results match the ones the NCHS prints for those counts (F35), which the script's `--selftest` checks. `[I]`

*If counts are noisier than Poisson.* Illustrative input: variance twice the mean (*φ* = <!--c:od-->2<!--/c-->, the constant-dispersion form of Step 7). Then the relative spread at <!--c:meta_n-->50<!--/c--> results is <!--c:rse50_od-->20.0%<!--/c-->, instead of <!--c:rse50-->14.1%<!--/c-->, and it takes <!--c:od_events-->100<!--/c--> results to get back to the Poisson figure `[I]`.

### Example 2. A conversion rate from few results

Input (illustrative): the same rate in every row, <!--c:rate-->2.5%<!--/c--> results per trial, observed with more and more trials *t*. The trials could be impressions, clicks or sessions; the arithmetic is the same. Wald, Wilson and exact intervals at <!--c:conf-->95%<!--/c--> `[T]` F36–F38, `[I]`.

<!--table:rate-->
| Results k | Trials t | Estimate k/t | Wald 95% | Wilson 95% | Exact (Clopper–Pearson) 95% | Wilson half-width ÷ estimate |
|---|---|---|---|---|---|---|
| 1 | 40 | 2.50% | −2.34% to 7.34% | 0.44% to 12.88% | 0.06% to 13.16% | 249% |
| 10 | 400 | 2.50% | 0.97% to 4.03% | 1.36% to 4.54% | 1.21% to 4.55% | 64% |
| 50 | 2,000 | 2.50% | 1.82% to 3.18% | 1.90% to 3.28% | 1.86% to 3.28% | 28% |
| 100 | 4,000 | 2.50% | 2.02% to 2.98% | 2.06% to 3.03% | 2.04% to 3.03% | 19% |
| 500 | 20,000 | 2.50% | 2.28% to 2.72% | 2.29% to 2.73% | 2.29% to 2.73% | 9% |
<!--/table-->

**Reading.**

- With <!--c:k_one-->1<!--/c--> result in <!--c:t_forty-->40<!--/c--> trials the Wald interval's lower end is <!--c:wald1lo-->−2.34%<!--/c-->, below zero, which is impossible; Wilson gives <!--c:w1lo-->0.44%<!--/c--> to <!--c:w1hi-->12.88%<!--/c-->. `[I]`
- At <!--c:meta_n-->50<!--/c--> results from <!--c:trials50-->2,000<!--/c--> trials, Wilson gives <!--c:w50lo-->1.90%<!--/c--> to <!--c:w50hi-->3.28%<!--/c-->, exact gives <!--c:c50lo-->1.86%<!--/c--> to <!--c:c50hi-->3.28%<!--/c-->: a half-width of <!--c:w50half-->28%<!--/c--> of the estimate. The three methods are close here, which is why the choice matters mainly at small counts. `[I]`
- The half-width falls from <!--c:w10half-->64%<!--/c--> of the estimate at <!--c:k_lo-->10<!--/c--> results, to <!--c:w50half-->28%<!--/c--> at <!--c:meta_n-->50<!--/c-->, <!--c:w100half-->19%<!--/c--> at <!--c:k_mid-->100<!--/c--> and <!--c:w500half-->9%<!--/c--> at <!--c:k_hi-->500<!--/c-->. Getting <!--c:k_hi-->500<!--/c--> results took <!--c:trial_ratio-->50<!--/c--> times the trials that <!--c:k_lo-->10<!--/c--> results took (<!--c:trials500-->20,000<!--/c--> against <!--c:trials10-->400<!--/c-->). The trials were the price; the <!--c:trial_ratio-->50<!--/c--> times as many results are what bought the precision. `[I]`

### Example 3. Cost per result for a fixed spend

Inputs (illustrative): spend of <!--c:spend-->1,000<!--/c--> over the week; the expected number of results *λ* in each row. The true cost per result is spend ÷ *λ*. "Middle 95%" means between the <!--c:pct_lo-->2.5th<!--/c--> and <!--c:pct_hi-->97.5th<!--/c--> percentile of a Poisson count with mean *λ*, and the cost-per-result range is spend ÷ those counts `[T]` F30, F41, `[I]`.

<!--table:cpr-->
| Expected results λ | True cost per result | Middle 95% of results seen | Middle 95% of cost per result seen | Same range relative to the true cost | Exact spread (SD ÷ true cost) | 1/√λ | Average of cost per result seen vs true |
|---|---|---|---|---|---|---|---|
| 10 | 100.00 | 4 to 17 | 58.82 to 250.00 | −41% to +150% | 50.5% | 31.6% | +13.0% |
| 25 | 40.00 | 16 to 35 | 28.57 to 62.50 | −29% to +56% | 22.9% | 20.0% | +4.4% |
| 50 | 20.00 | 37 to 64 | 15.62 to 27.03 | −22% to +35% | 15.1% | 14.1% | +2.1% |
| 100 | 10.00 | 81 to 120 | 8.33 to 12.35 | −17% to +23% | 10.3% | 10.0% | +1.0% |
| 200 | 5.00 | 173 to 228 | 4.39 to 5.78 | −12% to +16% | 7.2% | 7.1% | +0.5% |
<!--/table-->

**Reading.** For an ad set whose true cost per result is <!--c:c50-->20.00<!--/c--> and whose expected week holds <!--c:lam_demo-->50<!--/c--> results, in <!--c:conf-->95%<!--/c--> of weeks the week you actually get shows between <!--c:n50lo-->37<!--/c--> and <!--c:n50hi-->64<!--/c--> results, which turns into a cost per result anywhere from <!--c:cpr50lo-->15.62<!--/c--> to <!--c:cpr50hi-->27.03<!--/c--> with nothing at all having changed. The exact spread is <!--c:sd50-->15.1%<!--/c--> against the shortcut <!--c:rse50-->14.1%<!--/c-->. The average of what you would read is <!--c:bias50-->+2.1%<!--/c--> above the truth at <!--c:meta_n-->50<!--/c--> results and <!--c:bias10-->+13.0%<!--/c--> above it at <!--c:lam_ten-->10<!--/c--> expected results (Jensen's bias, Step 4). The averages and spreads in the table are for weeks with at least one result, since cost per result is undefined with none; at *λ* = <!--c:lam_ten-->10<!--/c--> the chance of no result is <!--c:p0_ten-->0.005%<!--/c-->, so the effect is negligible. `[I]`

### Example 4. Will an ad set reach 50 in 7 days?

Input: the expected number of results in the 7 days, *λ* (illustrative values in the first column). The daily budget that produces *λ* results at a constant cost per result is *λ* ÷ 7 × cost per result (the same arithmetic as the formula in [01-system-model](../01-system-model.md) §2.7). The chance of at least <!--c:meta_n-->50<!--/c--> results comes from the Poisson distribution `[T]` F30, `[I]`.

<!--table:reach-->
| Expected results in the 7 days | Daily budget needed (λ ÷ 7 × cost per result) | Chance of at least 50 results |
|---|---|---|
| 30 | 4.29 × cost per result | <1% |
| 40 | 5.71 × cost per result | 7% |
| 45 | 6.43 × cost per result | 25% |
| 50 | 7.14 × cost per result | 52% |
| 55 | 7.86 × cost per result | 77% |
| 60 | 8.57 × cost per result | 92% |
| 70 | 10.00 × cost per result | 99% |
| 80 | 11.43 × cost per result | >99% |
<!--/table-->

**Reading.** An ad set whose expected week is exactly <!--c:meta_n-->50<!--/c--> results needs a daily budget of <!--c:mult_50-->7.1<!--/c--> × its cost per result, and has a <!--c:p_at_50-->52%<!--/c--> chance of reaching the threshold. To have a <!--c:p80-->80%<!--/c--> chance, the expected count must be <!--c:lam_80-->55.8<!--/c--> (a daily budget of <!--c:mult_80-->8.0<!--/c--> × cost per result); for <!--c:p90-->90%<!--/c-->, <!--c:lam_90-->59.2<!--/c--> (<!--c:mult_90-->8.5<!--/c-->); for <!--c:p95-->95%<!--/c-->, <!--c:lam_95-->62.2<!--/c--> (<!--c:mult_95-->8.9<!--/c-->). Meta says ad sets exit as soon as they can deliver stably, usually after about 50 results `[M]` F1; this table treats 50 as a hard count, to see what that would imply `[I]`. These assume the cost per result stays constant. Meta says cost per result is usually higher during learning `[M]` F3, so the real requirement is higher.

### Example 5. Forecasting the week from the first days

Input (illustrative): results arrive at <!--c:fc_rate-->5<!--/c--> per day, so the week should hold <!--c:fc_week-->35<!--/c-->. The forecast after *d* days is the count so far × 7 ÷ *d*. The 95% interval is the exact interval for the count so far, scaled by 7 ÷ *d*: an interval for the weekly *rate*, not for the final count `[T]` F39. The final count is the results already seen plus the results still to come, and only the second part is uncertain. The last two columns give the chance that the week ends with 50 or more. They treat the daily rate as unknown, with a gamma posterior (a Jeffreys prior adds half a result, a flat prior adds one), so that the results still to come are negative binomial, the gamma mixture of Poisson counts of F44 `[I]`.

<!--table:forecast-->
| Days seen, d | Results so far, k | Weekly forecast k × 7/d | 95% interval for the weekly rate (not for the final count) | Chance the week ends with 50 or more (Jeffreys prior) | Chance the week ends with 50 or more (flat prior) |
|---|---|---|---|---|---|
| 1 | 5 | 35 | 11.36 to 81.68 | 20.4% | 26.3% |
| 2 | 10 | 35 | 16.78 to 64.37 | 9.3% | 11.6% |
| 3 | 15 | 35 | 19.59 to 57.73 | 3.5% | 4.3% |
| 4 | 20 | 35 | 21.38 to 54.05 | 0.9% | 1.1% |
| 5 | 25 | 35 | 22.65 to 51.67 | 0.1% | 0.1% |
| 6 | 30 | 35 | 23.61 to 49.96 | <0.1% | <0.1% |
<!--/table-->

**Reading.** On day <!--c:fc_d1-->one<!--/c--> the chance that the week ends at 50 or more is still about one in five (<!--c:fc_p1_j-->20.4%<!--/c--> to <!--c:fc_p1_f-->26.3%<!--/c-->, depending on the prior). By day <!--c:fc_d3-->three<!--/c--> it is <!--c:fc_p3_j-->3.5%<!--/c--> to <!--c:fc_p3_f-->4.3%<!--/c-->, and by day <!--c:fc_d5-->five<!--/c--> about <!--c:fc_p5_f-->0.1%<!--/c-->. A plain forecast is shaky for the first day or two and settles fast after that. The 95% interval for the weekly rate stays wide for longer (its top end is still <!--c:fc_hi5-->51.7<!--/c--> on day <!--c:fc_d5-->five<!--/c-->) because it answers a different question: which weekly rates could have produced these counts, not how likely the week is to end at 50. We do not know how Meta's own forecast is built; this table is only what a plain forecast would do `[I]`.

### Example 6. How big a gap can 50 results hide?

Input: two ad sets with the same spend, each with *n* results (the first column). The standard error of the log of the cost-per-result ratio is `√(2 ÷ n)` (Step 8). "Clearly bigger than noise" means beyond the 95% range `[T]` F30, F40, `[I]`.

<!--table:compare-->
| Results in each of two ad sets | Spread of the cost-per-result ratio (log scale) | Smallest gap clearly bigger than noise at 95% |
|---|---|---|
| 50 | 20.0% | +48% |
| 100 | 14.1% | +32% |
| 200 | 10.0% | +22% |
| 500 | 6.3% | +13% |
<!--/table-->

**Reading.** With <!--c:meta_n-->50<!--/c--> results each, two ad sets must differ by <!--c:gap50-->48%<!--/c--> in cost per result before the gap is bigger than noise at 95%. The second table turns the question round, for gaps of a given size (illustrative inputs): the results each ad set needs for that gap to just clear the 95% range, and for an <!--c:power-->80%<!--/c--> chance of detecting it (the usual power convention) `[I]`.

<!--table:compare2-->
| True gap in cost per result | Results per ad set for a gap of that size to just clear the 95% range | Results per ad set for an 80% chance of detecting it |
|---|---|---|
| 50% | 47 | 96 |
| 30% | 112 | 229 |
| 20% | 232 | 473 |
| 10% | 846 | 1729 |
<!--/table-->

For a <!--c:gap-->20%<!--/c--> gap that is <!--c:n_need-->473<!--/c--> results per ad set for the <!--c:power-->80%<!--/c--> chance. Leaving the learning phase is not the same as having enough data to rank two ad sets. `[I]`

### Example 7. Restart or pool?

Inputs (illustrative): before an edit, <!--c:pool_n1-->2,000<!--/c--> trials at a rate of <!--c:rate-->2.5%<!--/c--> (that is <!--c:pool_k1-->50<!--/c--> results); after the edit, <!--c:pool_m-->200<!--/c--> trials at the new rate. Two estimates of the new rate: A uses only the new trials; B pools old and new. The two edits changed the true rate by the amounts in the first column `[T]` F43, `[I]`. Errors are in percentage points of rate.

<!--table:pool-->
| Edit changes the true rate by | New true rate | A: new data only, error (no bias) | B: pooled, bias | B: pooled, spread | B: pooled, total error | Smaller total error |
|---|---|---|---|---|---|---|
| +10% | 2.75% | 1.16% | −0.23% | 0.33% | 0.40% | pooled |
| +100% | 5.00% | 1.54% | −2.27% | 0.35% | 2.30% | new data only |
<!--/table-->

**Reading.** When the edit moves the true rate only a little, pooling gives the smaller total error, because the extra data cut the noise more than the bias adds. When the edit moves it a lot, the pooled estimate is dragged towards the old rate and the new data alone win. Under these inputs the two are equal at a rise of about <!--c:pool_breakeven-->+59%<!--/c--> in the rate and at a fall of about <!--c:pool_breakeven_fall-->−36%<!--/c-->; a fall breaks even sooner because the noise of the new data scales with the new, lower rate. The break-even also moves with the amount of data after the edit, and closer to zero as it grows: `[I]`

<!--table:pool2-->
| Trials after the edit | Break-even: the rate rises by | Break-even: the rate falls by |
|---|---|---|
| 200 | +59% | −36% |
| 400 | +41% | −28% |
| 800 | +31% | −22% |
<!--/table-->

Pooling is not the only way to use the old data. A weighted mix of old and new beats both extremes: at the rise break-even the best mix puts about <!--c:mix_w-->45%<!--/c--> of the weight on the old data, and its total error is <!--c:mix_rmse-->1.02%<!--/c--> against <!--c:mix_ext-->1.38%<!--/c--> for either extreme. This is the "down-weight" option Step 9 mentions. Meta publishes no such rule; the example shows why a size-dependent restart is statistically sensible `[I]`.

### Example 8. "Below 50 a week" and cost per result are tied by arithmetic

Input (illustrative): a weekly spend of <!--c:spend-->1,000<!--/c--> per ad set. Results = spend ÷ cost per result. At a cost per result of <!--c:thr_hi_cost-->25.00<!--/c--> the ad set gets <!--c:thr_hi_n-->40<!--/c--> results; at <!--c:thr_lo_cost-->15.00<!--/c--> it gets <!--c:thr_lo_n-->66.7<!--/c-->; the dividing line for <!--c:meta_n-->50<!--/c--> results is a cost per result of <!--c:thr_cost-->20.00<!--/c--> `[I]`.

**Reading.** At equal spend, ad sets with a higher cost per result are, by arithmetic alone, the ones below 50 results. Meta reports that ad sets below roughly 50 conversions a week ran about 28% more expensive per purchase in its own analysis, and publishes no method `[M]` F16. A comparison of that kind mixes two things: whether being below 50 raises cost, and whether high cost puts an ad set below 50.

Sampling noise can also produce a gap of this size. Sort ad sets by the same week's count, and the unlucky ones land below 50 with a higher cost per result. The table takes identical ad sets that all expect the same number of results at equal spend, so nothing differs between them but luck, and compares the cost per result of the group that lands below 50 (its total spend ÷ its total results) with that of the rest `[I]`:

<!--table:sorting-->
| Expected results of each (identical) ad set | Share of ad sets that land below 50 | Cost per result of the below-50 group vs the rest |
|---|---|---|
| 40 | 93% | +35% |
| 50 | 48% | +26% |
| 60 | 8% | +33% |
<!--/table-->

For identical ad sets that all expect <!--c:meta_n-->50<!--/c--> results, the group below 50 has a cost per result about <!--c:sort_gap_50-->26%<!--/c--> above the rest; at <!--c:sort_lam_lo-->40<!--/c--> expected results the gap is <!--c:sort_gap_40-->35%<!--/c-->, at <!--c:sort_lam_hi-->60<!--/c--> it is <!--c:sort_gap_60-->33%<!--/c-->. We cannot tell from Meta's text whether its analysis sorted ad sets this way or how it separated these effects, so we do not read the 28% as the effect of the threshold itself. `[I]`

## 6. What Meta states, what is standard statistics, and what is not stated

### 6.1 What Meta states `[M]`, `[E]`

| Statement | Source |
|---|---|
| The learning phase starts when you create an ad or ad set or make a significant edit; the system is still working out how to deliver; performance is less stable and cost per result is usually higher | `[M]` F2, F3 |
| An ad set usually exits learning after about 50 results in the week after its last significant edit, and exits as soon as it can deliver stably; the system never stops learning | `[M]` F1 |
| "Learning limited": unlikely to get about 50 optimisation events in the week after the last significant edit; diagnosed at any time after creation or a significant edit; not a penalty; goes back to Active once enough events have arrived | `[M]` F4, F5, F8, F9 |
| Causes and fixes of Learning limited | `[M]` F6, F7 |
| Shops ads: learning limited unless the ad set has at least 17 website purchases and 5 Meta purchases after 7 days | `[M]` F18 |
| Only significant edits re-enter learning; the list; budget examples by size | `[M]` F10, F11, F12, F13 |
| Wait for the end of learning before editing; do not try to avoid learning entirely; group changes | `[M]` F17, F20, F21 |
| Last significant edit starts the reporting window for cost per optimisation event; wait for about 50 events before setting a cost cap from it; about 50 events since that edit indicates costs are more stable | `[M]` F14, F15 |
| Cost per result is amount spent divided by results; results may be modelled where they cannot be counted directly | `[M]` F46 |
| Meta's formula for the number of ad sets a budget supports: total weekly budget ÷ (cost per result × 50) | `[M]` F45 |
| Peak-season post, 21 October 2026: about 50 conversions a week per ad set; ad sets below ran about 28% more expensive per purchase; no method published | `[M]` F16 |
| Developer reference (API v27.0): learning status LEARNING, SUCCESS or FAIL; a count of conversions since the last significant edit; "dynamic learning phase" threshold fields for conversions and days, with no values given | `[M]` F22, F23, F24 |
| In 2014, Facebook's click-prediction research described a Bayesian online model that keeps a mean and a variance for each weight, with a learning rate that depends on that variance, and noted that its predictive distribution can drive explore-and-exploit schemes; it also said contextual features matter for cold start | `[E]` F25, F26, F27 |
| Later Meta engineering writing: models share learning across domains and help cold-start cases; content features help for new ads | `[E]` F28, F29 |

The 2014 paper concerns click prediction on an earlier system. It does not describe today's delivery of conversion goals, the learning-phase status or the 50-result rule `[I]`. We cite it only as an example of Meta building uncertainty into its models.

### 6.2 What is standard statistics `[T]`

- A count of rare independent events is approximately Poisson; its mean equals its variance; its relative spread is 1 ÷ √*λ* (F30, F31); the binomial coefficient of variation (F32); when the normal approximation is adequate (F33).
- How public-statistics agencies set minimum event counts from that relative spread (F34, F35).
- Wald, Wilson and exact intervals for a rate; the exact interval for a Poisson mean (F36–F39).
- The delta method for the spread of a ratio and Jensen's inequality (F40, F42). The bias of a ratio estimator rests on a preprint and is marked `[P]` (F41).
- Error = variance + bias² (F43).
- Overdispersed counts and the negative binomial (F44).

### 6.3 What is our inference or arithmetic `[I]`

- That the number of results in a learning-phase week can be modelled as Poisson, with the stated caveats.
- That about <!--c:meta_n-->50<!--/c--> results gives a relative spread of <!--c:rse50-->14.1%<!--/c--> and a 95% range of roughly ±<!--c:rel_half_50-->28%<!--/c--> around the estimate, and what that says about the threshold. `[I]`
- That "unlikely" in "Learning limited" is a probability statement, and the forecast examples.
- The size-dependent restart reading of Example 7, and the assumption that links it to Meta's budget examples.
- That sorting identical ad sets by the same week's count gives a cost gap (about <!--c:sort_gap_50-->26%<!--/c--> at an expected <!--c:meta_n-->50<!--/c-->) of the order Meta reports (Example 8). `[I]`
- Every number in the worked examples.

### 6.4 What Meta does not state (in the sources read)

- **Why about 50.** No Meta page we read gives a reason or a derivation for the number. The peak-season post cites only its own analysis of cost `[M]` F16.
- **Why 7 days**, and how "about" and "usually" are applied in practice.
- **What "unlikely" means** in "Learning limited": the cut-off, the forecast method, and how often the status is refreshed.
- **What the "dynamic learning phase" thresholds are**: the developer reference names fields for a conversions threshold and a days threshold but gives no values, no rule for setting them and no word on whether they vary by ad set `[M]` F24.
- **How the learning phase relates to the system's own uncertainty.** Whether the status tracks a measured uncertainty in the model, or is a simple count rule.
- **What an edit does to the model.** Whether earlier events are dropped, down-weighted or kept.
- **The size at which a budget change counts as significant,** beyond the two examples.
- **Whether results from different optimisation events, attribution windows or delays are counted alike** for the 50. See [10-measurement](../10-measurement.md).
- **Why Shops ads use 17 and 5.**
- **How the 28% was computed** (sample, period, vertical, controls).
- **Whether the count of results follows a Poisson or other model**, and how variable real weekly counts are.

## 7. What this means in practice

Only where a source supports the action; the statistical reading is marked `[I]`.

1. **Read cost per result with its spread.** Meta says to wait for about 50 events since the last significant edit before setting a cost cap from the cost per optimisation event, and says about 50 events indicates more stable costs `[M]` F14, F15. In numbers, that is a relative spread of about <!--c:rse50-->14.1%<!--/c--> from counting noise alone (Step 2), and the cost per result you read can sit well above or below the true one (Example 3) `[I]`. "More stable" does not mean "exact".
2. **Do not size a budget to exactly 50 results.** Meta's formula for how many ad sets a budget supports, total weekly budget ÷ (cost per result × 50) `[M]` F45, puts each ad set's budget where its *expected* count is 50 `[I]`. The chance of actually reaching 50 is then about even (Example 4), and Meta says costs are usually higher while learning `[M]` F3.
3. **Fewer, larger ad sets give more results per ad set.** Meta's fix for Learning limited includes combining ad sets and campaigns `[M]` F7. Pooling the events raises the count that the exit rule looks at, and the spread falls as 1 ÷ √*n* (Step 2) `[I]`.
4. **Edit rarely, and edit together.** Meta recommends waiting until learning ends and grouping changes `[M]` F17, F21. A restart resets the count the exit rule uses (Step 9) `[I]`.
5. **Do not rank ad sets on cost per result at 50 results each.** Under the Poisson model a gap of about <!--c:gap50-->48%<!--/c--> is needed to stand out from noise at that size (Example 6) `[I]`. For a judgement that costs real money, a controlled test is the tool for finding a cause; see [10-measurement](../10-measurement.md).
6. **Do not read "Learning limited" as a failure.** Meta says it is not a penalty `[M]` F5. A weekly forecast made on day 1 or 2 is shaky (Example 5) `[I]`.
7. **Do not read the 28% as the cost of being below 50.** See Example 8 `[I]`.

## 8. Connects to

- [01-system-model](../01-system-model.md) §2.7: the learning phase, the budget rule of thumb and the full list of significant edits. This page adds the statistics behind them.
- [03-campaign-structure](../03-campaign-structure.md) and [04-bidding-budget](../04-bidding-budget.md): how many ad sets a budget can support, and the bid strategies. The formulas of each bid strategy are on the [bid-strategy maths page](bid-strategy-maths.md), and total value and pacing on the [auction value, pacing and budget allocation page](auction-pacing.md).
- [10-measurement](../10-measurement.md): attribution windows decide which results are counted, and experiments are the way to test a cause.
- [11-diagnostics](../11-diagnostics.md): splitting a change in cost per result into its parts; the spread in Example 3 is one more reason a single week's change may be noise.
- [14-glossary](../14-glossary.md): learning phase, learning limited, significant edit.

## 9. Sources

The numbers F1 to F46 belong to this page. Look one up with `python3 research-kit/tools/kb_query.py --facts meta/research/facts.jsonl --cite maths-learning-phase-stats F1`, or open `meta/research/source-maps/maths-learning-phase-stats.json`.

| F | What it holds | Tag | Where |
|---|---|---|---|
| F1–F21 | The learning phase, Learning limited, significant edits, last significant edit, and the 21 October 2026 peak-season post | `[M]` | Meta Help Centre pages 112167992830700, 269269737396981, 316478108955072, 942374239243867 and 1000688343301256, and the Meta for Business post "You don't beat the auction, you brief it" |
| F22–F24 | Learning-stage object of the Marketing API (v27.0) | `[M]` | [developers.facebook.com, Ad Campaign Learning Stage Info](https://developers.facebook.com/docs/marketing-api/reference/ad-campaign-learning-stage-info/) |
| F25–F27 | Facebook click-prediction paper, 2014 | `[E]` | [research.facebook.com, Practical Lessons from Predicting Clicks on Ads at Facebook](https://research.facebook.com/publications/practical-lessons-from-predicting-clicks-on-ads-at-facebook/) |
| F28–F29 | Meta's Lattice post (2023) and ads-ranking post (5 August 2026) | `[E]` | ai.meta.com and engineering.fb.com |
| F30–F33 | Poisson and binomial counts, Poisson approximation, normal approximation | `[T]` | NIST/SEMATECH e-Handbook of Statistical Methods: [Poisson](https://www.itl.nist.gov/div898/handbook/eda/section3/eda366j.htm), [counts charts](https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc331.htm), [binomial](https://www.itl.nist.gov/div898/handbook/eda/section3/eda366i.htm), [Poisson tests](https://www.itl.nist.gov/div898/handbook/prc/section2/prc25.htm) |
| F34–F35 | Relative standard error of an event count in official statistics | `[T]` | [CDC WONDER help](https://wonder.cdc.gov/wonder/help/ucd.html); [NCHS Vital and Health Statistics Series 2 No. 198 (2023)](https://www.cdc.gov/nchs/data/series/sr_02/sr02-198.pdf) |
| F36–F38 | Wald, Wilson and exact intervals for a proportion | `[T]` | [NIST handbook 7.2.4.1](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm); Brown, Cai and DasGupta (2001), *Statistical Science* 16(2), via [Wikipedia](https://en.wikipedia.org/wiki/Binomial_proportion_confidence_interval) |
| F39 | Exact (Garwood) interval for a Poisson mean | `[T]` | NCHS Series 2 No. 198, Table B; [Wikipedia, Poisson distribution](https://en.wikipedia.org/wiki/Poisson_distribution); Garwood (1936), *Biometrika* 28 (the original, named but not read) |
| F40 | Delta method | `[T]` | NIST handbook [2.5.5](https://www.itl.nist.gov/div898/handbook/mpc/section5/mpc55.htm) and [2.5.5.3](https://www.itl.nist.gov/div898/handbook/mpc/section5/mpc553.htm); [Wikipedia, Taylor expansions for the moments of functions of random variables](https://en.wikipedia.org/wiki/Taylor_expansions_for_the_moments_of_functions_of_random_variables) |
| F41 | Ratio estimators and their bias | `[P]` | [Franz (2007), arXiv 0710.2024](https://arxiv.org/abs/0710.2024), a preprint, not peer reviewed |
| F42 | Jensen's inequality | `[T]` | Boyd and Vandenberghe (2004), [*Convex Optimization*](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf), §3.1.8, equation 3.5 |
| F43 | Mean squared error, bias and variance | `[T]` | James, Witten, Hastie and Tibshirani, [*An Introduction to Statistical Learning*](https://www.statlearning.com/s/ISLR-Seventh-Printing.pdf), 1st edition, §2.2.2, equation 2.7 |
| F44 | Overdispersion, quasi-Poisson, negative binomial | `[T]` | Roback and Legler, [*Beyond Multiple Linear Regression*](https://bookdown.org/roback/bookdown-BeyondMLR/ch-poissonreg.html), §4.9 |
| F45 | Meta's formula for how many ad sets a weekly budget supports | `[M]` | Meta for Business post "You don't beat the auction, you brief it" |
| F46 | Cost per result: amount spent divided by results; results may be modelled | `[M]` | Meta Help Centre page 762109693832964 |

Sources: F1–F46.
