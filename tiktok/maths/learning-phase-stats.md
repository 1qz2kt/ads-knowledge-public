# The statistics of the learning phase on TikTok: what the 50, 40, 25 and 20 result figures mean

Verified on: 2026-12-18 (TikTok Help Center pages read on 2026-12-18; older TikTok facts from 2026-12-04 to 2026-12-17; textbook facts F45–F57 read for Meta's [learning-phase page](../../meta/maths/learning-phase-stats.md) on 2026-12-15 and 2026-12-16) · Card T-07 · Review: pending (the writer of this page is not its reviewer) · Tags: `[M]` TikTok's own pages, `[T]` cited textbook or handbook statistics (source named, read), `[I]` our own inference or arithmetic (full list in the [evidence tags](../README.md#evidence-tags)). Every computed number is produced by [`examples/learning-phase-stats.py`](examples/learning-phase-stats.py), whose `--check` fails if a number, or a sentence that states an order or a comparison, disagrees with the script.

This page asks what the result counts in TikTok's learning-phase advice mean as statistics. TikTok's pages give several figures (about 50, about 40, about 25, over 20, and one mention of 10) for different campaign types, and give no reason for any of them. So the page keeps three things apart at every step: what TikTok **states** `[M]`, what is **standard statistics** `[T]`, and what **we compute or infer** `[I]`. None of the reasoning is TikTok's own explanation, and no TikTok page says its thresholds were chosen from these formulas.

Pacing and the daily-budget rules are not re-derived here: see the [auction, pacing and budget page](auction-pacing.md). Budget limits are in the [limits reference](../reference/limits.md). The bid-strategy formulas are on the [bid-strategies page](bid-strategies.md).

## 1. The question this page answers

TikTok tells advertisers to leave an ad group alone while it is "learning" and gives result counts for leaving it. Three questions follow:

1. **What do the figures mean, and which one applies where?** Section 6.1 sets out each figure, its context and its source, because the modules had them mixed up.
2. **What does a count of results buy statistically?** How noisy is a cost per result or a conversion rate that rests on 10, 20, 25, 40 or 50 results?
3. **Why would an edit restart the count?** TikTok's CBO page says to wait for another 50 or 20 conversions after each campaign adjustment, and other pages say some edits send an ad group back into learning.

**The short answers (statistics are `[T]` or `[I]`; none is a TikTok statement):**

- A count of results has a natural wobble of about 1 part in the square root of the count `[T]` F45. <!--c:sent_order-->The relative spread falls at every step up the ladder, from 31.6% at 10 results to 14.1% at 50; the 95% interval relative to the count narrows from −52% to +84% at 10 results to −26% to +32% at 50.<!--/c--> `[I]`
- <!--c:sent_flat-->Doubling the count from 25 to 50 results cuts the relative spread by a factor of 1.41, from 20.0% to 14.1%; to halve it again would take 100 results.<!--/c--> The curve is smooth: none of 10, 20, 25, 40 or 50 is a cliff. TikTok does not say it chose any of them for this reason. `[I]`
- A weekly budget turns into an expected count by budget ÷ cost per result. Reaching a threshold is a matter of chance even when the expected count equals it (Example 4). `[I]`
- An edit that changes what is measured makes the old results a biased guide to the new set-up, which is a reason to restart the count rather than keep it (Example 6). TikTok's pages state the restart rule but not this reason. `[I]`

## 2. The idea in plain words

Take a coin that lands heads rarely and suppose you do not know its chance. Throw it a few times and count the heads: with 2 or 3 heads your guess about the chance is wild; with 50 heads it is fairly steady. What decides how steady the guess is is the **number of heads you counted**, not the number of throws. `[I]` (an analogy, not a model of an advertiser)

An ad group is in the same position. Each time the ad is shown, a person either does the wanted thing or does not, and the wanted thing is rare. The system, and anyone judging the ad group, learns about the rate of wanted results and the cost of each from the results counted so far. With few results both swing from week to week; with more they settle.

TikTok's own picture is that during the learning phase the ad system is identifying the best users for the target and performance may fluctuate `[M]` F2, and that volatility usually starts to decline after about 25 campaign results or 7 days `[M]` F1. CPA is said to be steadier after about 50 conversions `[M]` F12.

Sources: F1, F2, F12.

## 3. Notation

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| *n* | The number of results actually seen | count | `[I]` |
| *λ* (lambda) | The expected number of results in the window: the average you would get if the same week could be run many times | count | `[T]` F45 |
| *T* | The window: 7 days in TikTok's pages for the 50 and for the volatility figure | days | `[M]` F1, F5 |
| *k*, *t* | *k* results out of *t* trials (impressions, clicks or sessions); the rate is *k* ÷ *t* | counts | `[I]` |
| *S*, *c*, *ĉ* | Spend over the window; true cost per result *S* ÷ *λ*; observed cost per result *S* ÷ *n* | currency | `[I]` |
| *D* | Daily budget as a multiple *m* of the cost per result (*D* = *m* × CPA) | multiple | `[I]` |
| *z* | Normal-curve multiplier: <!--c:z95-->1.96<!--/c--> for <!--c:conf-->95%<!--/c--> | none | `[T]` F51 |
| relative spread | Standard deviation ÷ mean (coefficient of variation) | share | `[T]` F45 |
| *φ* | Dispersion: variance ÷ mean, 1 for a pure Poisson count | none | `[T]` F57 |

TikTok's pages use "conversions", "results" and "campaign results" for the counts in these rules. This page treats them as the same count. Whether they are counted the same way for every optimization event or attribution window is not stated `[I]`.

## 4. The derivation, step by step

### Step 1. What TikTok states about thresholds and edits

Section 6.1 is the full table. In short `[M]`: about 50 conversions in 7 days is the figure for judging and for passing in general conversion campaigns (F5, F7, F8, F9, F10, F11); the CBO FAQ expects stable performance after 50 results for Installs (F13, F14); 20 is its deeper-funnel figure and the first-week aim for a Search Ads web conversion campaign (F13, F20, F21); about 25 results or 7 days is where volatility starts to fall (F1) and the aim for flights shorter than 7 days (F16); about 40 conversions per TikTok Shop is the LIVE shopping figure (F18, a page last updated March 2026, F59). The About Learning Phase page, last updated June 2026, gives only the 25 and 7 days, names no "Learning Limited" status and does not say which edits retrigger learning (F2, F3).

Sources: F1, F2, F3, F5, F7–F11, F13, F14, F16, F18, F20, F21.

### Step 2. A count of rare results behaves like a Poisson count

If each time the ad is shown there is a small, fixed chance of a result and the shows are independent, the number of results over a very large number of shows follows the Poisson distribution closely (the Poisson approximation to the binomial; NIST says it is good when there are at least 20 trials and the chance is at most 0.05) `[T]` F46. The mean is *λ* and the variance is also *λ*, so the standard deviation is √*λ*, and the coefficient of variation, the relative spread, is 1 ÷ √*λ* `[T]` F45. Seen from the other side, with *n* results observed the best single guess for *λ* is *n*, and the relative spread of that guess is about 1 ÷ √*n* `[I]`.

This is a model, and a simple one. TikTok publishes no count model for the learning phase, so it is ours `[I]`. Real delivery departs from it. If the rate itself swings from day to day, or one person can produce several results, the variance exceeds the mean and the count is overdispersed `[T]` F57; then the same precision takes *φ* times as many results `[I]`. A rate that drifts while the system is still learning (TikTok says performance fluctuates then `[M]` F2) means the early days do not predict the rest of the week `[I]`.

Sources: F2, F45, F46, F57.

### Step 3. The relative spread and the interval at 10, 20, 25, 40 and 50

The exact 95% interval for the true mean count, given *n* results, is the Garwood interval: the 0.025 and 0.975 points of two gamma curves `[T]` F54. The script solves the two Poisson-tail equations directly. The usual shortcut, ±*z* ÷ √*n*, gives ±<!--c:wald50-->28%<!--/c--> at <!--c:n50-->50<!--/c--> results; the normal approximation to a Poisson count is reasonable when the expected count is above 10 and good above 20 `[T]` F48, so the shortcut is rough at 10 and acceptable from 20 `[I]`. Example 1 gives the table.

**Count thresholds elsewhere.** Public statistics follow the same logic: the US National Center for Health Statistics used to publish a rate only when it rested on at least 20 events, which NCHS puts at a relative standard error of about 23%; for a Poisson count 1 ÷ √20 is 22.4% `[T]` F50, `[I]`, and CDC WONDER marks rates from fewer than 20 deaths unreliable, with relative standard error 100 × √(1/*D*) `[T]` F49. These are health agencies' rules for their own data. They show only that choosing a minimum event count from the 1 ÷ √*n* curve is ordinary practice, not that TikTok did so.

Sources: F46, F48, F49, F50, F54.

### Step 4. A conversion rate: three intervals

A rate is estimated as *k* ÷ *t*. Three standard 95% intervals, in rising order of care `[T]`: Wald, *p̂* ± *z*√(*p̂*(1 − *p̂*) ÷ *t*), which can give an impossible negative lower limit and is unreliable for small counts (F51); Wilson, which stays inside 0 to 1 and behaves well at small counts (F52); and exact Clopper–Pearson, which never falls below its stated coverage and is usually wider than needed (F53). For a small rate the binomial coefficient of variation is √((1 − *p*) ÷ (*p t*)) `[T]` F47, so the relative precision of a rate is set by the **count of results** and not by the number of impressions `[I]`. Example 2 shows it: the trials needed rise in proportion to the results, and the results are what buy the precision.

Sources: F47, F51, F52, F53.

### Step 5. Cost per result is a ratio and wobbles like 1 ÷ √*n* too

Spend over the week is a number you set; the results are the random part, so observed cost per result is *ĉ* = *S* ÷ *n*. (That holds for an ad group that spends its budget. Under a cost cap, spend is itself tied to results `[I]`.) The delta method, first-order propagation of error, says the spread of a function of a random variable is about the function's slope times the variable's spread `[T]` F55. Here the slope of *S* ÷ *N* at *λ* is −*S* ÷ *λ*², so the relative spread of the cost per result is about 1 ÷ √*λ*, the same as for the count `[I]`. The function 1 ÷ *x* is convex, so on average the cost per result you read is slightly above the true one `[I]` (Jensen's inequality); Example 3 gives exact figures, and that if a week produces no results the cost per result is undefined.

TikTok's own advice fits this reading: it says CPA fluctuates during the learning phase and should become more stable after 50 conversions `[M]` F12, and that ROAS calculated before an ad group passes learning is not accurate `[M]` (module 01 §2.6). "More stable" does not mean "exact" `[I]`.

Sources: F12, F55.

### Step 6. A budget and a window turn into an expected count

Over the window, the expected number of results is the spend divided by the cost per result: *λ* = *D* × *T* ÷ *c*. A daily budget of *m* × CPA at a steady cost per result therefore expects *m* × 7 results in 7 days `[I]`. TikTok's pages state budgets as multiples of CPA (F23 to F27) but do not state this arithmetic `[I]`; it is the same arithmetic as in Meta's page. Even when *λ* equals a threshold, the count you get is random, so the chance of reaching the threshold is about even, and it takes an expected count above the threshold to be fairly sure (Example 4). TikTok says cost per action varies during learning (module 01 §2.6, F2), so the real requirement is higher than the arithmetic `[I]`. A low budget cannot reach a threshold: that is arithmetic, not a TikTok statement `[I]`.

Sources: F2, F23–F27.

### Step 7. Why an edit restarts the count: bias against noise

What TikTok states `[M]`: edits during learning may affect whether the ad group passes it (F4); a significant campaign change means waiting for learning before further edits (F6); a sudden large budget increase, or a significant budget change, can send an ad group back into learning (F38, F39); pausing a Value-Based Optimization campaign for over 24 hours sends it back on restart (F40); and under CBO, after each campaign adjustment, wait for another 50 (installs) or 20 (deeper funnel) conversions (F13), while the CBO page says to wait at least three days or at least 50 conversions (F15). TikTok gives no reason and no size at which a budget change counts as significant.

The statistical reading, `[I]`: the error of an estimate of a rate is variance plus bias squared `[T]` F56. New data alone are unbiased but noisy; pooling old and new data is steadier but biased towards the old rate if the edit changed the true rate. For a small change pooling wins; for a large one the new data alone win (Example 6). That is consistent with restarting the count for a significant edit and not for an insignificant one, and with TikTok's wording "significant". It is not TikTok's stated reason, and whether TikTok's models discard or down-weight the earlier events is not stated.

Sources: F4, F6, F13, F38, F39, F40, F56.

## 5. Worked examples

All inputs marked illustrative are round numbers chosen by us to show the method. They are not benchmarks, not typical values and not TikTok figures. The only TikTok constants are the result counts <!--c:n10-->10<!--/c-->, <!--c:n20-->20<!--/c-->, <!--c:n25-->25<!--/c-->, <!--c:n40-->40<!--/c--> and <!--c:n50-->50<!--/c-->, the <!--c:days-->7<!--/c--> days and the budget multiples named with their sources. Every other number below is computed by the script `[I]`.

### Example 1. How noisy is a count at each threshold?

Input: a count *n* of results, one row per threshold TikTok's pages use, and <!--c:n100-->100<!--/c--> for comparison. The table gives the relative spread `1 ÷ √n` and the exact <!--c:conf-->95%<!--/c--> interval for the true mean count `[T]` F54, `[I]`.

<!--table:count-->
| Results seen, n | Where a TikTok page uses it | Relative spread, 1/√n | 95% interval for the true mean count | Same interval relative to n |
|---|---|---|---|---|
| 10 | enough budget to pass learning (one page) | 31.6% | 4.8 to 18.4 | −52% to +84% |
| 20 | CBO deeper funnel; search web conversion, first week | 22.4% | 12.2 to 30.9 | −39% to +54% |
| 25 | short flights; volatility starts to fall | 20.0% | 16.2 to 36.9 | −35% to +48% |
| 40 | LIVE shopping, per TikTok Shop | 15.8% | 28.6 to 54.5 | −29% to +36% |
| 50 | general conversion campaigns; CBO installs; Smart+ | 14.1% | 37.1 to 65.9 | −26% to +32% |
| 100 | (comparison only) | 10.0% | 81.4 to 121.6 | −19% to +22% |
<!--/table-->

**Reading.** <!--c:sent_order-->The relative spread falls at every step up the ladder, from 31.6% at 10 results to 14.1% at 50; the 95% interval relative to the count narrows from −52% to +84% at 10 results to −26% to +32% at 50.<!--/c--> At <!--c:n50-->50<!--/c--> results the true mean could plausibly be anywhere from <!--c:gl50-->37.1<!--/c--> to <!--c:gh50-->65.9<!--/c-->; at <!--c:n40-->40<!--/c--> it is <!--c:gl40-->28.6<!--/c--> to <!--c:gh40-->54.5<!--/c-->, so the two ranges overlap: <!--c:sent_overlap-->The intervals for 40 and 50 results overlap from 37.1 to 54.5, which is 67% of the width of the first and 60% of the second: more than half of each, not all of either.<!--/c--> <!--c:sent_flat-->Doubling the count from 25 to 50 results cuts the relative spread by a factor of 1.41, from 20.0% to 14.1%; to halve it again would take 100 results.<!--/c--> The figures for 10 and 20 match the ones the NCHS prints for those counts (F50), which the script's `--selftest` checks. `[I]`

### Example 2. A conversion rate at each count

Input (illustrative): the same rate in every row, <!--c:rate-->2.5%<!--/c--> results per trial, observed with more trials as the count rises. The trials could be impressions, clicks or sessions. Wald, Wilson and exact intervals at <!--c:conf-->95%<!--/c--> `[T]` F51–F53, `[I]`.

<!--table:rate-->
| Results k | Trials t | Estimate k/t | Wald 95% | Wilson 95% | Exact (Clopper–Pearson) 95% | Wilson half-width ÷ estimate |
|---|---|---|---|---|---|---|
| 10 | 400 | 2.50% | 0.97% to 4.03% | 1.36% to 4.54% | 1.21% to 4.55% | 64% |
| 20 | 800 | 2.50% | 1.42% to 3.58% | 1.62% to 3.83% | 1.53% to 3.83% | 44% |
| 25 | 1,000 | 2.50% | 1.53% to 3.47% | 1.70% to 3.66% | 1.62% to 3.67% | 39% |
| 40 | 1,600 | 2.50% | 1.74% to 3.26% | 1.84% to 3.39% | 1.79% to 3.39% | 31% |
| 50 | 2,000 | 2.50% | 1.82% to 3.18% | 1.90% to 3.28% | 1.86% to 3.28% | 28% |
| 100 | 4,000 | 2.50% | 2.02% to 2.98% | 2.06% to 3.03% | 2.04% to 3.03% | 19% |
<!--/table-->

**Reading.** <!--c:sent_rate-->The Wilson half-width falls from 64% of the estimate at 10 results to 28% at 50, while the trials needed rise 5 times (400 to 2,000). The trials are the price; the results buy the precision.<!--/c--> With <!--c:one-->1<!--/c--> result in <!--c:t_one-->40<!--/c--> trials the Wald interval's lower end would be <!--c:wald1lo-->−2.34%<!--/c-->, which is impossible, so Wald is unsafe far below the counts in the table. `[I]`

### Example 3. Cost per result for a fixed spend

Inputs (illustrative): a spend of <!--c:spend-->1,000<!--/c--> over the week; the expected number of results *λ* in each row. The true cost per result is spend ÷ *λ*. "Middle 95%" means between the <!--c:pct_lo-->2.5th<!--/c--> and <!--c:pct_hi-->97.5th<!--/c--> percentile of a Poisson count with mean *λ*, and the cost-per-result range is spend ÷ those counts `[T]` F45, F55, `[I]`.

<!--table:cpr-->
| Expected results λ | True cost per result | Middle 95% of results seen | Middle 95% of cost per result seen | Same range relative to the true cost | Exact spread (SD ÷ true cost) | 1/√λ | Average of cost per result seen vs true |
|---|---|---|---|---|---|---|---|
| 10 | 100.00 | 4 to 17 | 58.82 to 250.00 | −41% to +150% | 50.5% | 31.6% | +13.0% |
| 20 | 50.00 | 12 to 29 | 34.48 to 83.33 | −31% to +67% | 26.7% | 22.4% | +5.6% |
| 25 | 40.00 | 16 to 35 | 28.57 to 62.50 | −29% to +56% | 22.9% | 20.0% | +4.4% |
| 40 | 25.00 | 28 to 53 | 18.87 to 35.71 | −25% to +43% | 17.1% | 15.8% | +2.6% |
| 50 | 20.00 | 37 to 64 | 15.62 to 27.03 | −22% to +35% | 15.1% | 14.1% | +2.1% |
<!--/table-->

**Reading.** For an ad group whose true cost per result is <!--c:true50-->20.00<!--/c--> and whose expected week holds <!--c:n50-->50<!--/c--> results, in <!--c:conf-->95%<!--/c--> of weeks the cost per result you read lies between <!--c:cprlo50-->15.62<!--/c--> and <!--c:cprhi50-->27.03<!--/c-->, with nothing at all having changed. <!--c:sent_cpr-->With 20 expected results a week the cost per result you read has an exact spread of 26.7% of the true cost and reads +5.6% high on average; with 50 the figures are 15.1% and +2.1%.<!--/c--> The averages are for weeks with at least one result. `[I]`

### Example 4. Will a budget reach the threshold in 7 days?

Input (illustrative): a daily budget as a multiple of the cost per result, held for <!--c:days-->7<!--/c--> days at a constant cost per result. The expected count is *m* × 7; the chances come from the Poisson distribution `[T]` F45, `[I]`.

<!--table:reach-->
| Daily budget | Expected results in 7 days | Chance of at least 20 | Chance of at least 25 | Chance of at least 40 | Chance of at least 50 |
|---|---|---|---|---|---|
| 1 × CPA | 7 | <1% | <1% | <1% | <1% |
| 2 × CPA | 14 | 8% | 1% | <1% | <1% |
| 3 × CPA | 21 | 62% | 22% | <1% | <1% |
| 4 × CPA | 28 | 95% | 74% | 2% | <1% |
| 5 × CPA | 35 | >99% | 97% | 22% | 1% |
| 6 × CPA | 42 | >99% | >99% | 64% | 13% |
| 7 × CPA | 49 | >99% | >99% | 92% | 46% |
| 8 × CPA | 56 | >99% | >99% | 99% | 81% |
| 10 × CPA | 70 | >99% | >99% | >99% | 99% |
<!--/table-->

**Reading.** <!--c:sent_low-->A daily budget of 1 × CPA expects 7 results in 7 days, so reaching even 20 is very unlikely (<1%).<!--/c--> <!--c:sent_reach-->With a daily budget of 7 × CPA the expected week holds 49 results, one short of 50, and reaching 50 is about as likely as not (46%); at 10 × CPA (70 expected) it is very likely (99%).<!--/c--> The budget at which the expected count equals each threshold is <!--c:mult20-->2.86<!--/c--> × CPA for <!--c:n20-->20<!--/c-->, <!--c:mult25-->3.57<!--/c--> for <!--c:n25-->25<!--/c-->, <!--c:mult40-->5.71<!--/c--> for <!--c:n40-->40<!--/c--> and <!--c:mult50-->7.14<!--/c--> for <!--c:n50-->50<!--/c-->. The second table gives the expected count needed for a given chance of reaching each threshold `[I]`:

<!--table:reach2-->
| Threshold | Daily budget if the expected count equals it | Expected count for a 50% chance of reaching it | Expected count for a 80% chance of reaching it | Expected count for a 95% chance of reaching it |
|---|---|---|---|---|
| 20 | 2.86 × CPA | 19.7 (2.81 × CPA) | 23.6 (3.38 × CPA) | 27.9 (3.98 × CPA) |
| 25 | 3.57 × CPA | 24.7 (3.52 × CPA) | 29.1 (4.15 × CPA) | 33.8 (4.82 × CPA) |
| 40 | 5.71 × CPA | 39.7 (5.67 × CPA) | 45.2 (6.46 × CPA) | 50.9 (7.28 × CPA) |
| 50 | 7.14 × CPA | 49.7 (7.10 × CPA) | 55.8 (7.98 × CPA) | 62.2 (8.88 × CPA) |
<!--/table-->

For <!--c:n50-->50<!--/c--> results an 80% chance needs an expected <!--c:m80_50-->8.0<!--/c--> × CPA a day and a 95% chance <!--c:m95_50-->8.9<!--/c--> × CPA. These assume the cost per result stays constant; TikTok says it varies during learning, so the real requirement is higher. `[I]`

### Example 5. TikTok's own budget multiples as expected counts

Inputs from TikTok's pages: Max Results, a daily budget of 10 times the average daily CPA of the past 7 days (F23); LIVE shopping, an entire campaign budget of 40 times the historical average CPA (F19); minimum budgets of 10 times CPA for a deep conversion campaign, 20 times for an install campaign and 50 times for a shallow conversion campaign (F24, F25, F26). The pages do not say whether a minimum budget is daily or total, so the table reads them as totals and the text gives both readings `[M]`, `[I]`.

<!--table:tiktokx-->
| TikTok's multiple | Read as | Expected results | Chance of at least 20 | Chance of at least 25 | Chance of at least 40 | Chance of at least 50 |
|---|---|---|---|---|---|---|
| Max Results daily budget, 10 × average daily CPA of the last 7 days (the bidding-and-budget page also gives 10 × target CPA as the budget to reach 50) | daily, so over 7 days | 70 | >99% | >99% | >99% | 99% |
| LIVE shopping: whole campaign budget 40 × historical average CPA | whole campaign budget | 40 | >99% | >99% | 52% | 7% |
| Deep conversion minimum budget, 10 × CPA | total | 10 | <1% | <1% | <1% | <1% |
| Install minimum budget, 20 × CPA | total | 20 | 53% | 16% | <1% | <1% |
| Shallow conversion minimum budget, 50 × CPA | total | 50 | >99% | >99% | 94% | 52% |
<!--/table-->

**Reading.** <!--c:sent_maxres-->The Max Results rule, a daily budget of 10 × CPA, expects 70 results in 7 days, and reaching 50 is very likely (99%).<!--/c--> <!--c:sent_live-->Read at face value, the LIVE shopping budget of 40 × CPA expects exactly 40 results, and reaching 40 is about as likely as not (52%).<!--/c--> <!--c:sent_deep-->The deep-conversion minimum of 10 × CPA, read as a total, expects 10 results, the same count as the 10 conversions one page names for passing learning.<!--/c--> <!--c:sent_shallow-->The shallow-conversion minimum of 50 × CPA, read as a total, expects 50 results, the 50 of the general rule, and reaching it is about as likely as not (52%).<!--/c--> <!--c:sent_install-->The install minimum of 20 × CPA expects 20 results if it is a total and 140 if it is a daily budget over 7 days; the first is below the 50 the CBO page gives for installs and the second is above it. The page does not say which reading is meant.<!--/c--> The matches are arithmetic. No page says TikTok set these multiples to hit those counts. `[I]`

### Example 6. Restart or pool?

Inputs (illustrative): before an edit, <!--c:pool_n1-->2,000<!--/c--> trials at a rate of <!--c:rate-->2.5%<!--/c--> (that is <!--c:pool_k1-->50<!--/c--> results); after the edit, <!--c:pool_m-->200<!--/c--> trials at the new rate. Two estimates of the new rate: A uses only the new trials; B pools old and new. The two edits changed the true rate by the amounts in the first column `[T]` F56, `[I]`. Errors are in percentage points of rate.

<!--table:pool-->
| Edit changes the true rate by | New true rate | A: new data only, error (no bias) | B: pooled, bias | B: pooled, spread | B: pooled, total error | Smaller total error |
|---|---|---|---|---|---|---|
| +10% | 2.75% | 1.16% | −0.23% | 0.33% | 0.40% | pooled |
| +100% | 5.00% | 1.54% | −2.27% | 0.35% | 2.30% | new data only |
<!--/table-->

**Reading.** <!--c:sent_pool-->For an edit that changes the true rate by +10%, pooling the old results gives the smaller total error (0.40% against 1.16%); for +100%, the new data alone win (1.54% against 2.30%).<!--/c--> Under these inputs the two are equal at a rise of about <!--c:be_rise-->+59%<!--/c--> and at a fall of about <!--c:be_fall-->−36%<!--/c-->. <!--c:sent_be-->The break-even rises with less data and falls closer to zero with more: with 200 trials after the edit it is +59% for a rise, with 800 trials it is +31%.<!--/c--> `[I]`

<!--table:pool2-->
| Trials after the edit | Break-even: the rate rises by | Break-even: the rate falls by |
|---|---|---|
| 200 | +59% | −36% |
| 400 | +41% | −28% |
| 800 | +31% | −22% |
<!--/table-->

### Example 7. How long does "another 50" take?

Under CBO, the CBO FAQ page says to wait for another 50 (installs) or 20 (deeper funnel) conversions after each campaign adjustment (F13), while the CBO page says to wait at least three days or at least 50 conversions before new adjustments (F15); the two pages word it differently `[M]`. Input (illustrative): results arrive at a steady rate per day. The wait for the *n*th result of a Poisson process has mean *n* ÷ rate and standard deviation √*n* ÷ rate `[T]` F45, `[I]`.

<!--table:wait-->
| Results per day | Wait for another 20 (mean, SD) | Wait for another 50 (mean, SD) | Results in the three days the CBO page allows |
|---|---|---|---|
| 2 | 10.0 days (SD 2.2) | 25.0 days (SD 3.5) | 6 |
| 5 | 4.0 days (SD 0.9) | 10.0 days (SD 1.4) | 15 |
| 10 | 2.0 days (SD 0.4) | 5.0 days (SD 0.7) | 30 |
<!--/table-->

**Reading.** <!--c:sent_wait-->At 5 results a day, waiting for another 50 takes 10 days on average, longer than the 7-day window, and waiting for another 20 takes 4, shorter than it.<!--/c--> <!--c:sent_gap-->The CBO page's alternative of at least 3 days holds 15 results at 5 a day, fewer than 20 and fewer than 50; it holds 20 only from 6.7 a day and 50 only from 16.7 a day.<!--/c--> So at modest volumes, the three days the CBO page allows are too few to collect another 20 or 50 results, so a wait counted in days and a wait counted in results are not the same pace; which one a campaign follows is not stated `[I]`.

## 6. What TikTok states, what is standard statistics, and what is not stated

### 6.1 What TikTok states `[M]`

| Figure | What it counts, and where | Source |
|---|---|---|
| About 50 conversions in 7 days | Auction ads: "give ads a full 7 days to reach 50 conversions" before judging underperformance (Troubleshooting page, August 2026); the main sign an app Value-Based Optimization ad group has passed learning; a Smart Performance Campaign needs 50 to pass without adjustments; a Smart+ App campaign runs at least 7 days to pass, "up to 50 conversion events"; fewer than 50 per ad group per week "misses the Learning Phase requirement" (Automotive best practices); scaling a conversion campaign can start at 50 or more in a week; CPA becomes steadier after about 50 | `[M]` F5, F7, F8, F9, F10, F11, F12 |
| 50 installs or 20 deeper-funnel results | CBO FAQ page (last updated February 2025): learning is defined at campaign level; a newly launched CBO campaign should expect stable performance after 50 campaign results for Installs and 20 for deeper-funnel objectives, and advertisers should wait for another 50 or 20 conversions after each campaign adjustment. The CBO page says instead to wait at least three days or at least 50 conversions before new adjustments | `[M]` F13, F14, F15 |
| Over 20 conversions in the first week | A Search Ads web conversion campaign's learning phase | `[M]` F20, F21 |
| About 25 campaign results or 7 days | When volatility usually starts to decline (Learning Phase page, June 2026) | `[M]` F1, F2 |
| 25 conversions | Aim for it "as fast as possible" in campaigns running less than 7 days (promotion campaign settings page, October 2026) | `[M]` F16, F17 |
| About 40 conversions per TikTok Shop | LIVE shopping ads: "to exit the learning phase"; the same page recommends an entire campaign budget of 40 times the historical average CPA. The page was last updated March 2026 and says GMV Max is now the only supported TikTok Shop Ads campaign type, so it may be superseded | `[M]` F18, F19, F59 |
| 10 conversions | Stated as a conversion count once: "enough budget to pass the Learning Phase and get 10 conversions"; the same page gives the budget to reach 50 conversions as 10 times the target CPA (a daily budget) | `[M]` F22, F58 |

**Where does 40 come from?** From the LIVE shopping budget page only, and it is a per-TikTok-Shop count for LIVE shopping ads (F18, F19). It is not a general rule and it is not the 40% budget step, which is a different thing: the About Budget page allows a budget increase of up to 40% per adjustment during learning (F28).

**Is 50 official or practitioner-only?** Official. Seven TikTok Help Center pages state it for different contexts (F5, F7–F12). An earlier version of module 04 called 50 practitioner-only and gave the official figures as 25 to 40; that was wrong. No TikTok page we read says 50 is the one rule for every campaign type, and none of the pages we read names a "Learning Limited" status: the About Learning Phase page (ads.tiktok.com/resources/help/article/learning-phase, June 2026; its FAQ address, `learning-phase-faq`, returned the same text) does not, and among the pages read the label is found only on practitioner pages (F3). That is our reading of the pages read, not a statement about all TikTok pages `[I]`.

**The budget-step figures, as the pages give them** `[M]`:

| Figure | Where | Source |
|---|---|---|
| No more than 40% per adjustment | During the learning phase (About Budget, July 2026) | F28 |
| No more than 30% per adjustment | After the learning phase (same page); no more often than every two days; no limit stated for decreases | F29, F30 |
| Within 50% of the previous budget | After passing the learning phase (Budget best practices, August 2026); no targeting, bid or budget change until it passes, for a conversion campaign optimized for conversion; wait at least 2 days between changes | F31, F32, F33 |
| At least 20% at a time | Maximum Results, conversion events, after learning (best practices for bidding strategies, August 2026): a minimum step, not a maximum | F34, F35 |
| Within 30% of the current daily budget | CBO budget adjustments | F37 |
| Within 50% per change | Value-Based Optimization (web) | F36 |

Two readings follow, both `[I]`. The "at least 20%" and "no more than 30%" figures do not conflict: one is a minimum step for Maximum Results and the other a maximum for increases, leaving a window of 20% to 30% when both apply (T-06 had logged them as a conflict; the best practices page words the 20% as a minimum). The 30% and 50% after learning, and the 40% during learning against "no change until it passes", do conflict, and no page says which wins. When unsure, use the smaller figure: the 30% maximum after learning, and no budget change in the first days of a conversion campaign. That is our advice, not TikTok's.

### 6.2 What is standard statistics `[T]`

- A count of rare independent events is approximately Poisson; its mean equals its variance and its relative spread is 1 ÷ √*λ* (F45, F46); the binomial coefficient of variation (F47); when the normal approximation is adequate (F48).
- How public-statistics agencies set minimum event counts (F49, F50).
- Wald, Wilson and exact intervals for a rate; the exact interval for a Poisson mean (F51–F54).
- The delta method (F55). Error = variance + bias² (F56). Overdispersed counts (F57).

### 6.3 What is our inference or arithmetic `[I]`

- That the number of results in a week can be modelled as Poisson, with the stated caveats, and what a count of 10, 20, 25, 40 or 50 buys under that model.
- That a budget, a window and a cost per result give an expected count, and the chances in Examples 4 and 5.
- The restart reading of Example 6, and the waiting times of Example 7.
- The reading of the budget-step figures above and the advice to use the smaller figure when unsure.
- Every number in the worked examples.

### 6.4 What TikTok does not state (in the pages read)

- **Why 50, 40, 25 or 20.** No page gives a reason or a derivation for any of them.
- **Which figure is the general rule,** and whether "conversions", "results" and "campaign results" are counted alike across optimization events and attribution windows.
- **What a "Learning Limited" status is,** or whether one exists in Ads Manager. The developer response for an ad group create call lists a `skip_learning_phase` field, and no page read explains it (F41).
- **Which edits are significant,** and at what size a budget or bid change retriggers learning (F3, F39).
- **How the 25 results or 7 days relate to the 50,** since one is where volatility starts to fall and the other is the count for passing.
- **Whether a minimum budget is daily or total,** and why the install multiple is 20 while the CBO install figure is 50.
- **Whether earlier results are discarded or down-weighted** at an edit.

## 7. What this means in practice

Only where a source supports the action; the statistical reading is marked `[I]`.

1. **Read cost per result with its spread.** TikTok says CPA becomes steadier after about 50 conversions `[M]` F12. In numbers, that is a relative spread of about <!--c:rse50-->14.1%<!--/c--> from counting noise alone, and the cost per result you read can sit well above or below the true one (Example 3) `[I]`.
2. **Do not size a budget to exactly the threshold.** At the budget where the expected count equals 50, the chance of reaching it is about even (Example 4). TikTok's own Max Results rule, 10 × the average daily CPA, sits well above that (Example 5) `[M]` F23, `[I]`.
3. **A small budget cannot reach a large threshold in a week.** That is arithmetic (Example 4), and TikTok's pages say a very low budget limits how much the system can explore `[M]` (module 00 §2.5). Fewer, larger ad groups pool their results into one count `[I]`.
4. **Edit rarely and together.** TikTok says to avoid edits that retrigger learning and to wait after a significant change `[M]` F4, F6. Under CBO the wait is for another 50 or 20 conversions, which at modest volumes takes longer than a week (Example 7) `[I]`.
5. **Do not read a gap between two ad groups at 50 results each as proven.** For a comparison of cost per result between two ad groups, Meta's page derives the size of gap that clears noise: see the [Meta page](../../meta/maths/learning-phase-stats.md) (Example 6 there); for TikTok's own tests see the [split-test and lift page](lift-tests.md) `[I]`.

## 8. Connects to

- [00 Foundations](../00-foundations.md) §2.5 and §2.6: the learning-phase benchmarks and edit rules by context.
- [01 System model](../01-system-model.md) §2.6: the learning phase, the thresholds table and the budget steps.
- [03 Campaign structure](../03-campaign-structure.md): learning thresholds for Search Ads web conversion campaigns.
- [04 Bidding and budget](../04-bidding-budget.md) §2.8: the learning phase and budget changes.
- [12 Playbooks](../12-playbooks.md) §2.6: the first 14 days and the learning phase.
- [Auction ranking, price, pacing and budget allocation](auction-pacing.md): pacing, the daily budget, the 125% day cap and the weekly cap.
- [Limits and rules reference](../reference/limits.md): budget minimums and limits.
- [Split-test and lift-study statistics](lift-tests.md): confidence and power for tests.
- Counterparts: [Meta learning-phase statistics](../../meta/maths/learning-phase-stats.md), [Google learning data volume](../../google/maths/learning-data-volume.md).

## 9. Sources

TikTok pages read for this card on 2026-12-18: About Learning Phase (and its FAQ address, which returned the same page), About Budget, Budget best practices, About campaign budget optimization, the LIVE shopping ads budget page, the promotion campaign settings page, the troubleshooting page for auction ad delivery and the best practices for bidding strategies page. The other TikTok facts were read between 2026-12-04 and 2026-12-17. Textbook facts F45–F57 keep the ids they have in Meta's maths page (`m04-…`) and were read for that page.

Not read: other TikTok pages beyond those listed and the facts already in the library; TikTok developer pages (a plain fetch returns only a title; no browser was used for this card).

Look up a fact number in `tiktok/research/source-maps/maths-learning-phase-stats.json`.

Sources: F1–F59
