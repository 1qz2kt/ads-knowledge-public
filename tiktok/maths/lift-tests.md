# Split-test and lift-study statistics: how sure, how big and how long

Verified on: 2026-12-17 for the TikTok facts added for this page (ids starting `t12`); the older TikTok facts were read between 2026-12-04 and 2026-12-16, and the textbook facts keep the ids they have on Meta's page (`m08-20261216-30` to `-35` and `-40`) · Review: independent review of 2026-12-17 applied in a follow-up commit · Every number in the worked examples is computed by [`examples/lift-tests.py`](examples/lift-tests.py), and its `--check` fails if the page and the script disagree.

This page is about two TikTok tools that ask which of two things did better, or what the ads **caused**: the **split test** (two ad groups compared in Ads Manager) and the **Conversion Lift Study** (people who may see the ads against people who may not). It keeps apart what **TikTok states** (`[M]`), **standard statistics** from textbooks and peer-reviewed papers (`[T]`) and **our own arithmetic and inference** (`[I]`). TikTok states a confidence level, a power target and a range of days. On the pages read, it does not publish the formulas behind its results, its power estimate, a minimum spend, or a minimum conversion count. The sample-size statistics below are therefore textbook methods that we apply; they are not TikTok's calculation. Every worked example uses **illustrative inputs, not TikTok data and not benchmarks**. The tags are explained in [the TikTok README](../README.md#evidence-tags). No `[E]` source (TikTok's own engineering or research work) is used on this page: none was read on this topic.

The same questions for Meta are answered in [Meta's lift-test statistics](../../meta/maths/lift-tests.md). The test screens and settings are in [module 10](../10-measurement.md#27-experiment-manager-and-split-tests).

## 1. The question this page answers

Two ad groups got different results. Is that the ad, or luck? And can you plan a test before you spend, so that it is big enough to tell? This page answers five questions:

1. What does TikTok say about confidence, power, length and size?
2. How sure is a result, and what does "90% confidence" mean?
3. How small a difference can a test see?
4. How many impressions, conversions, days and how much spend does that take?
5. How does a lift study differ from a split test?

**The short answers (details and sources below):**

- A split test compares two ad groups on a key metric chosen at the start; the result is shown at a <!--c:tt_conf-->90%<!--/c--> confidence level, as either a winner found or no winner found `[M]`.
- TikTok recommends a budget that gives an estimated power of at least <!--c:tt_power-->80%<!--/c-->, at least <!--c:tt_min-->7<!--/c--> days, and allows at most <!--c:tt_max-->60<!--/c--> days `[M]`.
- **No minimum spend figure and no minimum conversion count were found.** TikTok's Conversion Lift page says the account must meet a minimum ad spend based on objectives and study scope, and gives no amount; the split-test pages give no budget amount, no conversion count and no sample-size figure `[M]`.
- What a test can see depends mostly on how many conversions it collects and how sure you want to be `[I]`. At <!--c:tt_conf-->90%<!--/c--> confidence (read as <!--c:alpha-->10%<!--/c--> two-sided) and <!--c:tt_power-->80%<!--/c--> power, the textbook multiplier is <!--c:zsum-->2.486<!--/c--> standard errors `[I]`.
- A budget, a number of days and a smallest detectable lift are three views of one number, the count of conversions `[I]`. Section 4, Step 5 turns them into one another.

Sources: F1, F2, F3, F4, F5, F8, F10, F14, F15.

## 2. The idea in plain words

Picture two ad groups run at the same time, each shown to a different part of the audience. At the end you count conversions in each. Two groups that were shown the very same ad would still not convert exactly equally: chance moves each count up or down. A result is only worth believing when the gap is bigger than that ordinary wobble. `[I]`

The statistics of testing is the art of telling the gap from the wobble. The rarer the conversion and the smaller the groups, the larger the wobble, and the bigger the gap must be to stand out. That is why a small test can only find big differences, and why finding a small difference takes a lot of conversions. `[I]`

**Words used on this page.**

- **Key metric**: the measure the split test uses to compare the two ad groups and pick the better one `[M]`.
- **Confidence level**: how sure the result is called. TikTok words it as "the statistical confidence that the lift observed was caused by your ads" in a lift study `[M]`; the exact calculation is not published `[I]`.
- **Significance level (α)**: how often you accept calling it a difference when there is none. A <!--c:tt_conf-->90%<!--/c--> confidence level is read here as α = <!--c:alpha-->10%<!--/c--> `[I]`.
- **Power**: how often the test finds a difference that really is there. TikTok words it as the likelihood of detecting potential differences in your ad group `[M]`.
- **Minimum detectable effect (MDE)**: the smallest true difference the test finds with the chosen power `[T]`.
- **Lift**: the gain as a share of the comparison rate. **Relative lift**: TikTok describes it for lift studies as the difference in conversion rate between test and control users, expressed against the control rate `[M]`.
- **Two-sided test**: counts a difference in either direction as evidence. **One-sided test**: counts one direction only, so a smaller gap is enough `[T]`.
- **Test group** and **control group** (also holdout): in a lift study, people who may see the ads and people who may not `[M]`.
- **Standard error (SE)**: the typical size of the wobble in an estimate.

## 3. Notation

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| *n* | Impressions (or accounts) in each of two equal groups | count | `[I]` |
| *N*, *h* | Accounts in a lift study; share held out as control | count; 0 to 1 | `[I]` |
| *x_A*, *x_B* | Conversions counted in each group | count | `[I]` |
| *p_A*, *p_B*, *p* | Conversion rates *x* ÷ *n*; *p* when both are taken as equal | 0 to 1 | `[I]` |
| Δ | *p_B* − *p_A* | 0 to 1 | `[I]` |
| *r* | True lift, as a share of the comparison rate | ratio | `[I]` |
| SE | Standard error of Δ | 0 to 1 | `[T]` F26 |
| *z_q* | The point below which a share *q* of a standard normal (bell) curve lies | none | `[T]` F27 |
| α, 1 − β | Significance level and power | 0 to 1 | `[T]` F28 |
| *e* | Share of the test group that actually gets the treatment | 0 to 1 | `[T]` F29 |
| *CPA* | Spend per conversion, an input you supply | currency | `[I]` |

## 4. The derivation, step by step

### Step 1. What TikTok states

The figures TikTok gives, side by side `[M]`:

| Question | Split test | Conversion Lift Study |
|---|---|---|
| Confidence | Result shown at a 90% confidence level (F1, F8) | Confidence level defined as statistical confidence that the lift was caused by the ads; no threshold figure (F12) |
| Power | Estimated Testing Power is shown, based on your budget; aim for at least 80% (F4, F5); Experiment manager says only "sufficient", with no threshold (F11) | Not mentioned (F14) |
| Duration | At least 7 days recommended, at most 60 days; fewer than 7 may not be long enough to name a winner (F2, F3, F6) | A campaign "long enough to gather statistically significant data"; no number of days (F20, F14) |
| Budget and spend | No dollar amount; the budget should give enough results for confidence (F5, F7) | Minimum ad spend based on objectives and study scope, no figure (F15) |
| Conversions or sample | No count; expand the audience to avoid an insufficient sample (F7) | No minimum conversion count (F14) |
| Split between groups | No percentage stated (F10) | No percentages stated; account representatives help define the test and control groups (F14, F18) |
| Who can run it | Created in Ads Manager (F10, F11) | Managed service for eligible accounts (F17) |

Sources: F1, F2, F3, F4, F5, F6, F7, F8, F10, F11, F12, F14, F15, F17, F18, F20.

Also `[M]`: a split test changes one variable (F23); settings should not be changed once the test runs (F22), and after an edit TikTok advises allowing another 7 days and extra budget (F21); TikTok typically advises against manual split tests built from separate campaigns, because competing campaigns can make results less accurate (F24); split tests and lift studies are not yet available for custom conversions (F25). The results page does not mention power, required sample size or a minimum number of conversions (F9).

Sources: F9, F21, F22, F23, F24, F25.

**What TikTok does not state, on the pages read** `[I]`: whether "90% confidence" means a two-sided 10% test, a one-sided test or a probability from a Bayesian model; how the estimated power is computed; the metric's variance; the share of the audience each ad group gets. Everything below that needs one of these takes a stated assumption.

### Step 2. From two counts to a lift, and how much of it is luck

For two groups with rates *p_A* and *p_B* and *n* in each, the lift of B over A is Δ ÷ *p_A*, and the standard error of the difference is `[T]`:

SE = √( *p_A*(1 − *p_A*) ÷ *n* + *p_B*(1 − *p_B*) ÷ *n* )

The textbook uses a pooled rate in both terms when the question is whether there is any difference `[T]` F26. Here the pooled form gives a *z* of <!--c:m_zpool-->1.45<!--/c--> in Example 1 and <!--c:ls_zpool-->1.48<!--/c--> in Example 5, against <!--c:m_z-->1.45<!--/c--> and <!--c:ls_z-->1.50<!--/c--> with separate rates, so no verdict changes `[I]`. This needs groups large enough for the normal (bell-shaped) curve to be a good approximation, and independent groups `[T]`. The difference plus or minus <!--c:z90-->1.645<!--/c--> standard errors is a 90% interval; plus or minus <!--c:z95-->1.96<!--/c--> a 95% interval `[I]`.

Sources: F26.

#### Example 1: a result that looks good and is still uncertain

<!-- worked:read -->
The library's measurement module shows two campaigns with <!--c:m_impr-->40,000<!--/c--> impressions each, <!--c:m_ca-->200<!--/c--> and <!--c:m_cb-->230<!--/c--> conversions, and the same spend (illustrative input, invented in that module and not TikTok data). `[I]`

- Rates: A <!--c:m_pa-->0.500%<!--/c-->, B <!--c:m_pb-->0.575%<!--/c-->. Relative lift of B over A: <!--c:m_lift-->15%<!--/c-->. `[I]`
- Difference <!--c:m_delta-->0.075<!--/c--> percentage points; standard error <!--c:m_se-->0.052<!--/c--> points; so the difference is <!--c:m_z-->1.45<!--/c--> standard errors. `[I]`
- Two-sided p-value <!--c:m_p2-->14.7%<!--/c-->; one-sided <!--c:m_p1-->7.3%<!--/c-->. `[I]`
- <!--c:tt_conf-->90%<!--/c--> interval for the lift: <!--c:m_lo-->−2.0%<!--/c--> to <!--c:m_hi-->+32.0%<!--/c-->. It includes zero. The interval treats the rate of A as fixed, a simplification. `[I]`

Read as a two-sided test at <!--c:alpha-->10%<!--/c-->, the result is "no winner found": a p-value of <!--c:m_p2-->14.7%<!--/c--> is above <!--c:alpha-->10%<!--/c-->. Read as a one-sided test at <!--c:alpha-->10%<!--/c-->, B would win, since <!--c:m_p1-->7.3%<!--/c--> is below it. TikTok does not say which it uses, so the same data can give different verdicts, and the reader of a "winner" label should not assume more than TikTok states. `[I]`

Cost per conversion: A <!--c:m_cpa_a-->10.00<!--/c-->, B <!--c:m_cpa_b-->8.70<!--/c--> on equal spend. The cheaper cost is real arithmetic and still not proof that B is better. `[I]`
<!-- /worked:read -->

### Step 3. What "90% confidence" can and cannot mean

A <!--c:tt_conf-->90%<!--/c--> confidence level is usually read as a significance level of <!--c:alpha-->10%<!--/c-->; that is our reading, TikTok does not say so `[I]`. Three readings fit the pages read, and they need different numbers `[I]`:

- two-sided at 10%: the winner's interval excludes zero; multiplier <!--c:za-->1.645<!--/c--> standard errors, plus <!--c:zb-->0.842<!--/c--> for <!--c:tt_power-->80%<!--/c--> power, total <!--c:zsum-->2.486<!--/c-->;
- one-sided at 10%: the difference is above <!--c:za1-->1.282<!--/c--> standard errors, a one-sided <!--c:alpha-->10%<!--/c--> test; total multiplier <!--c:zsum1-->2.123<!--/c-->;
- a Bayesian probability: not a p-value at all, and not computable from our inputs.

Our base case is the first, the stricter of the two classical readings `[I]`. A p-value is not the probability that the ads work; it describes how unusual the data would be if they did nothing `[I]`.

TikTok's lift page defines its confidence as the statistical confidence that the lift was caused by the ads and says higher levels are more reliable, but gives no threshold (F12). So no page found says at what confidence a lift result counts as reliable `[M]`.

Sources: F1, F8, F12.

### Step 4. Power: how small a difference can the test see?

TikTok shows an estimated power, but on the pages read does not publish how it computes it (F5, F11). What follows is the textbook calculation `[I]`. Its assumptions:

1. Each impression (or account) either converts or does not (a yes-or-no outcome). `[I]`
2. Impressions behave independently of one another. `[I]`
3. The groups are equal and large, so the normal curve fits. `[I]`
4. Both rates are close enough to use one rate *p* for the wobble. This is the equal-rate approximation (Kohavi's 16 σ² ÷ difference²). It understates the size a little: by about <!--c:sep_lo-->2%<!--/c--> for a true lift of 5%, <!--c:sep_mid-->7%<!--/c--> for 15%, <!--c:sep_hi-->15%<!--/c--> for 30%, and <!--c:sep_big-->24%<!--/c--> for a 50% lift at a 2% rate, compared with giving each group its own variance. Plan with the larger figure when the lift is big. `[I]`
5. The size is fixed in advance and the result is judged once. `[I]`
6. The key metric is a conversion rate per impression. For another key metric (cost per result, say) the variance differs and this section does not apply directly. `[I]`

With equal groups of *n* and one rate *p*, SE = √(2*p*(1 − *p*) ÷ *n*). A test at significance level α with power 1 − β finds a true difference of about `[T]`:

MDE = (*z*₍₁₋α/₂₎ + *z*₍₁₋β₎) × SE

Sources: F28.

As a lift (a share of *p*), and turned round to give the size needed for a target lift *r* `[I]`:

- MDE as a lift = (*z*₍₁₋α/₂₎ + *z*₍₁₋β₎) × √( 2(1 − *p*) ÷ (*n* · *p*) )
- *n* per group = (*z*₍₁₋α/₂₎ + *z*₍₁₋β₎)² × 2(1 − *p*) ÷ (*p* · *r*²)
- conversions per group, *n* · *p* = (*z*₍₁₋α/₂₎ + *z*₍₁₋β₎)² × 2(1 − *p*) ÷ *r*²

The textbooks write the same thing in other forms `[T]`. An economics toolkit gives MDE = (t for power + t for significance) × √(1 ÷ (P(1 − P))) × √(variance ÷ N), with P the share treated; OpenIntro gives 1.96 + 0.84 = 2.8 standard errors for a two-sided test at 0.05 with 80% power. Kohavi and co-authors give 16 × variance ÷ (difference)² per group, with 21 in place of 16 for 90% power.

Sources: F27, F28, F30.

#### Example 2: the textbook check

<!-- worked:kohavi -->
Kohavi's paper sizes a test with a conversion rate of <!--c:k_p-->5%<!--/c--> and a change of <!--c:k_r-->5%<!--/c--> of that rate `[T]` F30. The rule of thumb gives <!--c:k_rule-->121,600<!--/c--> users per group. The rule rounds its multiplier up; unrounded it is about <!--c:k_const-->15.70<!--/c-->, which gives <!--c:k_exact-->119,303<!--/c-->. Our formula for *n* gives <!--c:k_ours-->119,303<!--/c-->. This check is at <!--c:k_conf-->95%<!--/c--> confidence and <!--c:k_pow-->80%<!--/c--> power, Kohavi's setting, not the <!--c:tt_conf-->90%<!--/c--> base case of this page. `[I]`
<!-- /worked:kohavi -->

#### Example 3: the design of Example 1, sized properly

<!-- worked:size -->
Take the design of Example 1: <!--c:m_impr-->40,000<!--/c--> impressions per group, a rate of <!--c:p_ill-->0.50%<!--/c-->, <!--c:alpha-->10%<!--/c--> two-sided and <!--c:power-->80%<!--/c--> power (illustrative input, not TikTok data). `[I]`

- The smallest lift this design finds with that power is <!--c:mde40-->24.8%<!--/c-->. `[I]`
- If the true lift is the <!--c:m_lift-->15%<!--/c--> of Example 1, the chance of a significant result is only <!--c:pow15-->44%<!--/c-->, worse than a coin toss. `[I]`
- Finding a <!--c:m_lift-->15%<!--/c--> lift with <!--c:power-->80%<!--/c--> power needs <!--c:n15-->109,363<!--/c--> impressions in each group, <!--c:x15-->2.7<!--/c--> times what Example 1 had, and about <!--c:c15-->547<!--/c--> conversions per group. `[I]`
- Giving each group its own variance instead of one shared rate, the need is <!--c:n15_sep-->117,517<!--/c--> per group, the safer figure to plan with. `[I]`
<!-- /worked:size -->

**How each input moves the result.** All tables use illustrative rates and, unless a column says otherwise, our base case (<!--c:alpha-->10%<!--/c--> two-sided, <!--c:power-->80%<!--/c--> power) `[I]`.

<!-- worked:tables -->
Smallest detectable lift, by impressions in each ad group and conversion rate:

<!--table:mde-->
| Impressions in each ad group | Rate 0.5% | Rate 1.0% | Rate 2.0% |
|---|---|---|---|
| 10,000 | 49.6% | 35.0% | 24.6% |
| 40,000 | 24.8% | 17.5% | 12.3% |
| 160,000 | 12.4% | 8.7% | 6.2% |
| 640,000 | 6.2% | 4.4% | 3.1% |
<!--/table-->

Impressions needed in each group to detect a given lift:

<!--table:need-->
| True lift to detect | Per group, rate 0.5% | Per group, rate 1.0% | Per group, rate 2.0% | Conversions per group (rate 0.5%) |
|---|---|---|---|---|
| 30% | 27,341 | 13,602 | 6,732 | 137 |
| 20% | 61,516 | 30,604 | 15,147 | 308 |
| 10% | 246,066 | 122,415 | 60,589 | 1,230 |
| 5% | 984,263 | 489,659 | 242,356 | 4,921 |
<!--/table-->

The three readings of the confidence level, with power, for a lift of <!--c:lift_ill-->20%<!--/c--> at a rate of <!--c:p_ill-->0.50%<!--/c-->:

<!--table:levels-->
| Reading of the test | Multiplier at 80% power | Per group, 20% lift | Multiplier at 90% power | Per group, 20% lift, 90% power |
|---|---|---|---|---|
| 90% confidence, two-sided (our base case) | 2.49 | 61,516 | 2.93 | 85,210 |
| 90% confidence, one-sided | 2.12 | 44,853 | 2.56 | 65,367 |
| 95% confidence, two-sided (textbook habit) | 2.80 | 78,096 | 3.24 | 104,549 |
<!--/table-->
<!-- /worked:tables -->

Reading them `[I]`:

- **More impressions**: the MDE falls with the square root of *n*. Four times the impressions halve it.
- **Smaller effect**: the size needed grows with 1 ÷ *r*². Halving the lift you want to see needs <!--c:halve-->4<!--/c--> times the impressions per group.
- **Rarer conversion**: the size needed grows roughly with 1 ÷ *p*. Half the rate needs about twice the impressions.
- **Stricter levels**: a smaller α or a higher power both need more. A one-sided reading needs fewer than a two-sided one, which is why Step 3 matters.
- **Conversions are what count**: when conversions are rare, the conversions per group needed depend on the lift and the levels, hardly on the rate.

Sources: F28, F30.

### Step 5. From size to days and to spend

If the groups collect impressions at a steady rate, days = *n* ÷ impressions per day per group `[I]`. If the cost of a conversion is steady, spend for both groups = 2 × conversions per group × *CPA* `[I]`. Neither is a TikTok formula. TikTok gives only the range of 7 to 60 days (F2, F3), and says the budget should give an estimated power of at least 80% (F4).

#### Example 4: days and spend for a planned lift

<!-- worked:days -->
Illustrative input, not a benchmark: each ad group gets <!--c:daily_impr-->5,000<!--/c--> impressions a day, about <!--c:daily_conv-->25.0<!--/c--> conversions at a rate of <!--c:p_ill-->0.50%<!--/c-->; each conversion costs <!--c:cpa-->10<!--/c--> currency units (the invented example of the measurement module). Base-case levels. `[I]`

<!--table:days-->
| True lift to detect | Impressions per group | Days at the illustrative rate | Against TikTok's 7 to 60 | Conversions per group | Spend, both groups |
|---|---|---|---|---|---|
| 30% | 27,341 | 6 | under 7: run 7 | 137 | 2,734 |
| 20% | 61,516 | 13 | inside 7 to 60 | 308 | 6,152 |
| 15% | 109,363 | 22 | inside 7 to 60 | 547 | 10,936 |
| 10% | 246,066 | 50 | inside 7 to 60 | 1,230 | 24,607 |
<!--/table-->

TikTok's range is <!--c:tt_min-->7<!--/c--> to <!--c:tt_max-->60<!--/c--> days `[M]` F2, F3. A plan that needs fewer days than the minimum still runs the minimum, and one that needs more than the maximum cannot reach that lift at this volume; more volume or a bigger target lift is the way out. `[I]`

The other way round, what a run of a given length can see at the same volume:

<!--table:window-->
| Run length | Impressions per group | Smallest detectable lift |
|---|---|---|
| 7 days | 35,000 | 26.5% |
| 14 days | 70,000 | 18.7% |
| 28 days | 140,000 | 13.3% |
| 60 days | 300,000 | 9.1% |
<!--/table-->

The spend column is the arithmetic of this example. It is not a minimum spend figure, because TikTok states none. `[I]`
<!-- /worked:days -->

Sources: F2, F3, F4.

**Not a verdict on any real account.** The figures above come from round input numbers. A real test has its own rate, volume and cost, and the estimated power TikTok shows for it is the number to look at `[I]`.

**When to read it.** A general rule for online experiments is to run at least a week or two, then whole weeks, because days of the week differ `[T]` F31. That matches TikTok's seven-day minimum, but TikTok does not give the weekday reason `[I]`.

Sources: F31, F2.

### Step 6. Lift studies: a holdout instead of a second ad group

A Conversion Lift Study compares test and control groups and estimates the conversions that would not have happened without the ads `[M]`. It can run on one campaign or on all TikTok ads, and eligible accounts get help from a TikTok account representative, who helps define objectives, key metrics, duration and the groups `[M]`.

Sources: F16, F17, F18, F19.

TikTok states no holdout share. If the control group is a share *h* of *N* accounts, the same formulas apply with SE = √( *p*(1 − *p*) ÷ (*N* · *h* · (1 − *h*)) ) (the equal-rate form, not the separate-rate form that Example 5 uses), and the smallest control share is not the best: an even split needs the fewest accounts `[T]` F28. The scaling of the control count up to the size of the test group, the baseline and the incremental conversions are our arithmetic, since TikTok publishes no formula: baseline *B* = control conversions × (test accounts ÷ control accounts), incremental *I* = test conversions − *B* `[I]`.

#### Example 5: a lift study that looks good and is still uncertain

<!-- worked:lift -->
Take <!--c:ls_n-->1,000,000<!--/c--> accounts with <!--c:ls_h-->10%<!--/c--> held out, a control conversion rate of <!--c:ls_pc-->1.00%<!--/c--> and a test rate of <!--c:ls_pt-->1.05%<!--/c--> (illustrative input, not TikTok data and not a benchmark). `[I]`

- Test group: <!--c:ls_nt-->900,000<!--/c--> accounts, <!--c:ls_xt-->9,450<!--/c--> conversions. Control group: <!--c:ls_nc-->100,000<!--/c--> accounts, <!--c:ls_xc-->1,000<!--/c--> conversions. `[I]`
- Baseline: the control count times <!--c:ls_ratio-->9<!--/c--> = <!--c:ls_base-->9,000<!--/c-->. Incremental conversions: <!--c:ls_inc-->450<!--/c-->. Lift: <!--c:ls_lift-->5.0%<!--/c-->. `[I]`
- The standard error of the difference is <!--c:ls_se-->0.033<!--/c--> points, so the difference is <!--c:ls_z-->1.50<!--/c--> standard errors; two-sided p-value <!--c:ls_p2-->13.3%<!--/c-->, one-sided <!--c:ls_p1-->6.6%<!--/c-->. `[I]`
- <!--c:tt_conf-->90%<!--/c--> interval for the incremental conversions: <!--c:ls_lo-->−42<!--/c--> to <!--c:ls_hi-->942<!--/c-->. It includes zero. `[I]`
- With a spend of <!--c:ls_spend-->10,000<!--/c--> currency units (illustrative), spend per incremental conversion is <!--c:ls_cpic-->22.22<!--/c-->; at the low end of the interval it has no upper limit. `[I]`

The study holds <!--c:ls_total-->10,450<!--/c--> conversions and still cannot rule out that the ads added nothing. The smaller control group decides most of the wobble. The smallest lift this design could find with <!--c:power-->80%<!--/c--> power is <!--c:ls_mde-->8.2%<!--/c-->; at a true lift of <!--c:ls_r-->5%<!--/c--> its power is <!--c:ls_power-->45%<!--/c-->, and finding <!--c:ls_r-->5%<!--/c--> would take <!--c:ls_need-->2,720,325<!--/c--> accounts. `[I]`
<!-- /worked:lift -->

What a study can see, by the conversions it collects (control rate illustrative; barely matters while rates are small) `[I]`:

<!-- worked:floor -->
<!--table:floor-->
| Conversions in the whole study (both groups) | Smallest detectable lift, 10% held out | Same, 50% held out |
|---|---|---|
| 500 | 36.9% | 22.1% |
| 1,000 | 26.1% | 15.6% |
| 5,000 | 11.7% | 7.0% |
| 10,000 | 8.2% | 4.9% |
| 50,000 | 3.7% | 2.2% |
<!--/table-->

The held-out share, for a given total:

<!--table:holdout-->
| Held out | 1 ÷ (h(1 − h)) | Accounts needed against a 50/50 split | Smallest detectable lift against 50/50 |
|---|---|---|---|
| 10% | 11.11 | 2.78× | 1.67× |
| 20% | 6.25 | 1.56× | 1.25× |
| 30% | 4.76 | 1.19× | 1.09× |
| 50% | 4.00 | 1.00× | 1.00× |
<!--/table-->
<!-- /worked:floor -->

**Not everyone treated.** If only a share *e* of the test group actually sees the ads, the effect on the whole group shrinks by *e*, and the standard textbook rule multiplies the MDE by 1 ÷ *e* `[T]` F29. The size needed then grows by 1 ÷ *e*²: <!--c:dil_half-->4<!--/c--> times at <!--c:e_half-->50%<!--/c--> and <!--c:dil_quarter-->16<!--/c--> times at <!--c:e_quarter-->25%<!--/c--> `[I]`. TikTok's page does not say whether its lift counts everyone assigned or only people who saw an ad `[I]`.

**Wording to check.** TikTok's page describes absolute lift as the percentage increase in conversions driven by the ads and relative lift as the conversion-rate gap against the control rate (F13). Standard usage reads absolute lift as the plain difference between the two rates, so ask the representative which one a report shows before comparing figures `[I]`.

Sources: F13, F28, F29.

## 5. What TikTok states, what is standard theory, and what is not stated

### 5.1 What TikTok states (`[M]`)

- Split tests: the 90% confidence label, the key metric, the estimated testing power with a recommended 80% or more, at least 7 days and at most 60 days, one variable per test.
- Lift studies: test and control groups, a confidence level, a minimum ad spend with no figure, a campaign long enough for significant data, managed set-up for eligible accounts.

Sources: F1, F2, F3, F4, F5, F12, F15, F20, F23.

### 5.2 Standard theory (`[T]`)

- The standard error of a difference of proportions, and the MDE and sample-size formulas.
- The take-up correction and the weekly-rhythm advice.

Sources: F26, F27, F28, F29, F30, F31, F32.

### 5.3 What is not stated

On the pages read between 2026-12-04 and 2026-12-17, TikTok does not state the following `[I]`:

- **a minimum spend figure** for a split test or a Conversion Lift Study;
- **a minimum conversion count** for either;
- a minimum sample size, a holdout share, or the split of the audience between ad groups;
- whether the 90% confidence is one-sided, two-sided or probabilistic, or what formula produces it;
- how the estimated testing power is calculated, or what counts as "sufficient" in Experiment manager;
- how long a lift study should run, in days.

TikTok's business API pages could not be read on 2026-12-17 and are not used here.

## 6. What this means in practice

Each point follows from a fact or a step above.

**You may:**

1. Treat a split-test result as TikTok words it: winner found or not at a 90% confidence level `[M]`.
2. Before you start, estimate the conversions the test will collect, compute the smallest lift it can find (Step 4) and ask whether a lift of that size is believable. If not, run longer (up to 60 days), spend more or test a bigger change `[I]`.
3. Use the estimated testing power TikTok shows as the check, aiming for 80% or more `[M]`.

Sources: F1, F4, F5.

**You should not:**

4. Read "no winner found" as proof that the ads are equal: a small test may be too small to see a real difference `[T]` F32.
5. Take a figure from this page as TikTok's minimum spend or conversion count. None was found `[M]`.
6. Compare a lift-study figure with an Ads Manager figure without checking how each counts `[I]`.

Sources: F14, F32.

## 7. Related pages

- [10 Measurement](../10-measurement.md): the test tools and screens, attribution and the lift tools.
- [24 Reporting and brand measurement](../24-reporting-brand-measurement.md): Brand Lift.
- [Meta's lift-test statistics](../../meta/maths/lift-tests.md): the same maths for Meta, with GeoLift and Meta's own published thresholds.
- [Maths index](README.md).

## 8. Sources

Fact numbers resolve through [`../research/source-maps/maths-lift-tests.json`](../research/source-maps/maths-lift-tests.json) to `tiktok/research/facts.jsonl`, where each record gives its address.

- TikTok Ads Manager Help Center: Split Test Best Practices (November 2026); Split Test results (January 2026); Create a Split Test (January 2026); Experiment Manager (April 2026); Split Testing variables; About Conversion Lift Study (April 2025); the campaign budget optimization FAQ; custom conversions.
- Textbooks and papers (also used for Meta's page, so they carry that page's fact ids): Diez, Barr and Çetinkaya-Rundel, *OpenIntro Statistics*; Duflo, Glennerster and Kremer, "Using Randomization in Development Economics Research: A Toolkit"; Kohavi, Longbotham, Sommerfield and Henne, *Data Mining and Knowledge Discovery* 18, 2009.
