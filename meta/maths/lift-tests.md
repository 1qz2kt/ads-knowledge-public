# Lift-test statistics: what a lift test measures, and how big it has to be

Verified on: 2026-12-16 for the facts added for this page (ids starting `m08`); the older facts come from the library's earlier reading (30 November to 5 December 2026) · Review: pending (the writer of this page is not its reviewer) · Every number in the worked examples is computed by [`examples/lift-tests.py`](examples/lift-tests.py), and its `--check` fails if the page and the script disagree.

This page is about experiments that ask what ads **caused**: Meta's Conversion Lift (people split into two groups) and GeoLift (regions compared). It keeps apart what **Meta states** (`[M]`, `[E]`), **standard statistics** from textbooks and peer-reviewed papers (`[T]`) and **our own arithmetic and inference** (`[I]`). Meta publishes the design and its thresholds, but, on the pages read, not the formulas behind its lift estimates or its power figure. The statistics of sample size below are therefore textbook methods that we apply; they are not Meta's calculation. The tags are explained in [meta/README.md](../README.md#evidence-tags).

Brand Lift, which measures awareness and recall by survey, is in [the brand measurement module](../24-reporting-brand-measurement.md). How Ads Manager credits conversions to ads is in [attribution](attribution.md). The test settings and screens are in [module 10](../10-measurement.md).

## 1. The question this page answers

A report says your ads got some sales. Would those sales have happened anyway? A lift test answers by holding some people back from the ads. This page answers six questions:

1. What does a lift test count?
2. How sure is the answer, and what do Meta's confidence figures mean?
3. How small an effect can a test see?
4. How many people, how many conversions and how many days?
5. How does GeoLift do it without splitting people?
6. What may you conclude from a result?

**The short answers (details and sources below):**

- The audience is split at random into a group that may see the ads and a group that may not. The extra conversions in the first group, after scaling for group size, are the **incremental conversions** `[M]`.
- Meta reports the probability that the ads added more than zero conversions, and a 90% interval around the number added `[M]`.
- What a test can see depends mostly on how many conversions it collects, how large the held-back group is and how sure you want to be `[I]`. At 500 conversions with a 10% holdout (the floor on Meta's best-practices page), our textbook calculation gives a smallest reliably detectable lift of about <!--c:bp_mde-->37%<!--/c--> (at <!--c:alpha-->10%<!--/c--> two-sided and <!--c:power-->80%<!--/c--> power) `[I]`.
- Meta's set-up page recommends at least 28 days and a budget of USD 5,000; its best-practices page recommends USD 10,000, a 10% holdout and more than 500 conversions `[M]`.
- GeoLift compares the test regions with a weighted mix of other regions, a **synthetic control** `[E]`.
- A result describes the conditions of that test and is not meant to be compared with Ads Manager `[M]`.

Sources: F1, F8, F13, F14, F15, F30, F31, F9, F51, F53.

## 2. The idea in plain words

Picture a list of the people your ads could reach. Before the campaign, each name goes by lot into one of two piles. One pile may see the ads; the other may not. Afterwards you count purchases in both. Because chance alone made the piles, they should be alike in everything except the ads, so a difference bigger than chance would produce is the ads' doing. `[I]`

The difficulty is the words "bigger than chance would produce". Two piles that saw exactly the same ads would still not buy exactly the same number of things. The statistics of a lift test is about telling the effect of the ads apart from that ordinary wobble. The rarer the purchase and the smaller the held-back pile, the larger the wobble, and the more people you need. `[I]`

**Words used on this page.**

- **Test group**: people who may see the ads. **Control group** or **holdout**: people kept from seeing them.
- **Conversion**: an action you care about, such as a purchase. **Incremental conversion**: one that happened only because of the ads.
- **Baseline**: the conversions that would have happened without the ads.
- **Lift**: incremental conversions as a share of the baseline.
- **CPiC**, cost per incremental conversion: spend divided by incremental conversions.
- **Standard error**: the typical size of that ordinary wobble in an estimate.
- **Interval**: a range of values that fit the data.
- **Significance level**: how often you accept calling it an effect when there is none. **Power**: how often the test finds an effect that really is there.
- **Minimum detectable effect (MDE)**: the smallest true effect the test would find with the chosen power.
- **Two-sided test**: counts a difference in either direction (the ads helped or hurt) as evidence. **One-sided test**: counts only one direction, so a smaller difference is enough to pass.
- **Exposed**: a test-group member who was actually shown the ad.
- **Geo test**: an experiment on regions instead of people.

## 3. Notation

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| *N* | Accounts in the whole test | accounts | `[I]` |
| *h* | Share held out as control | 0 to 1 | `[I]` |
| *n_t*, *n_c* | Accounts in the test and control groups: (1 − *h*)*N* and *hN* | accounts | `[I]` |
| *x_t*, *x_c* | Conversions counted in each group | count | `[M]` F9 |
| *p_t*, *p_c*, *p* | Conversion rates *x* ÷ *n*; *p* when both are taken as equal | 0 to 1 | `[I]` |
| *B* | Baseline: *x_c* scaled to the size of the test group | count | `[M]` F9, F10 |
| *I* | Incremental conversions, *x_t* − *B* | count | `[M]` F9 |
| *r* | True lift, as a share of the control rate | ratio | `[I]` |
| Δ | *p_t* − *p_c* | 0 to 1 | `[I]` |
| SE | Standard error of Δ | 0 to 1 | `[T]` F60 |
| *z_q* | The point below which a share *q* of a standard normal (bell) curve lies | none | `[T]` F62 |
| α, 1 − β | Significance level and power | 0 to 1 | `[T]` F62 |
| *S* | Spend on the ads under test | currency | `[M]` F12 |
| *e* | Share of the test group that was exposed | 0 to 1 | `[E]` F48 |
| *d* | Effect divided by the standard deviation (Cohen's *d*) | none | `[E]` F49 |
| *Y_jt*, *w_j* | Result of region *j* in period *t*; its weight in the synthetic control | sales units; 0 to 1 | `[T]` F66 |

## 4. The derivation, step by step

### Step 1. Two groups that differ only by the ads

- Conversion Lift splits the audience into a test group that is eligible to see the ads and a control group that is not. Lift is the difference between them `[M]`.
- The two groups are created automatically, at random, and a person stays in the same group for the whole test `[M]`. An A/B test is not a lift test, because nobody is held back from the ads `[M]`.
- The comparison is **intent to treat**: everyone eligible counts in the test group, whether or not they actually saw an ad. Meta calls a member **exposed** when the ad was served and appeared on screen `[M]`.
- In the Marketing API, a lift study randomises Accounts Center accounts. Each cell's treatment percentage should be at least 10, and the start time and shares cannot be changed once the study has started `[M]`.

Sources: F1, F8, F3, F37, F38, F40.

**What the shares add to** `[M]`. The Lift Study guide says two things: its parameter table says treatment plus control percentages must equal 100; its text says the sum across test groups normally should equal 100 and can be less, and its own example adds to 100 only across the two groups together. The Ad Study reference says each cell's treatment percentage should be at least 10 and the treatment percentages together at most 100.

Sources: F72, F41.

**How the lot is drawn.** A paper by authors that include Meta employees describes it `[E]`: each test gets its own random key; the key is joined to a user identifier and passed through a hash function (a fixed scrambling rule), and the result places the user in a bucket that belongs to test or control. Control users go through the same ad delivery; the test ad is removed just before display and the next ad takes its place.

Sources: F43, F44.

**Why it matters.** Meta reports that across about 3,200 recent Conversion Lift tests, test and control users showed no meaningful systematic difference `[M]`. And in a study with a Meta co-author of 663 experiments, the median lift measured by the random split was 29%, 18% and 5% for upper, middle and lower funnel outcomes, while one statistical method that tried to do without the random split estimated 83%, 58% and 24% `[E]`.

Sources: F46, F70, F49.

Conversions are matched to people in both groups in a privacy-preserving way, with signals such as hashed email addresses or phone numbers. The data can come from the Pixel, the Conversions API, app events or offline uploads `[M]`.

Sources: F4, F29.

### Step 2. From two counts to lift and cost

The groups are usually unequal, so the control count is first scaled up to the size of the test group, which Meta states it does `[M]`. In symbols `[I]`:

- *B* = *x_c* × (*n_t* ÷ *n_c*)
- *I* = *x_t* − *B*
- lift on the whole test group = *I* ÷ *B*
- CPiC = *S* ÷ *I*

Sources: F9.

Meta's own metrics are model estimates `[M]`. Its glossary says the scaled control count is also "calibrated". Meta's conversion lift percentage divides incremental conversions by the estimated conversions that would have happened without the ads **among exposed accounts**, not among the whole test group. CPiC is the amount spent on the test ads divided by the estimated incremental conversions.

Sources: F10, F16, F12.

So expect Meta's figures to differ from the plain arithmetic, and its lift percentage to be higher than *I* ÷ *B* when only part of the group was exposed (Step 6) `[I]`.

#### Example 1: Meta's holdout example

<!-- worked:holdout -->
Meta's page on holdout results gives <!--c:hold_test-->5,000<!--/c--> conversions in the test group and <!--c:hold_control-->2,000<!--/c--> in the control group, a lift of <!--c:hold_lift-->3,000<!--/c--> conversions `[M]` F17. It also says that in a single-cell holdout test the control group is <!--c:hold_ctrl_size-->10%<!--/c--> of the size of the test group and is scaled up first. So we read the control figure as already scaled; the raw count would be about <!--c:hold_raw-->200<!--/c--> `[I]`. Against that baseline the lift is <!--c:hold_pct-->150%<!--/c-->, and <!--c:hold_share-->60%<!--/c--> of the test group's conversions were added by the ads `[I]`.
<!-- /worked:holdout -->

The holdout tests that this page describes were paused in the Experiments tool on 26 April 2021 and are no longer offered there `[M]`. The arithmetic is unchanged; the product is not `[I]`.

Sources: F17, F18.

#### Example 2: Meta's two-cell sample

A multi-cell test compares several ad set-ups at once. Meta's best-practices page shows the sample below `[M]`; the two columns marked "ours" are our arithmetic `[I]`.

<!-- worked:cells -->
<!--table:cells-->
| Cell (Meta's sample) | Exposed | Not exposed | Conversion lift | Lift ÷ not exposed (ours) | Cost per conversion lift | Spend this implies (ours) |
|---|---|---|---|---|---|---|
| Cell 1 | 55,900 | 52,000 | 3,900 | 7.50% | USD 12.04 | USD 46,956 |
| Cell 2 | 51,900 | 51,800 | 100 | 0.19% | USD 56.70 | USD 5,670 |
<!--/table-->

Meta reads Cell 1 as the stronger one, with a winning score of <!--c:cell_win-->95%<!--/c--> against Cell 2 `[M]` F19. One caution `[I]`: if cost per conversion lift is spend divided by lift, the spend implied for Cell 1 is <!--c:cell_spend_ratio-->8.3<!--/c--> times that for Cell 2, although the same page advises the same budget for each cell. Read the table as an illustration of the columns, not as a realistic result.
<!-- /worked:cells -->

Sources: F19, F32.

### Step 3. How much of the difference is luck

For two independent groups with rates *p_t* and *p_c*, the standard error of their difference is `[T]`:

SE = √( *p_t*(1 − *p_t*) ÷ *n_t* + *p_c*(1 − *p_c*) ÷ *n_c* )

This needs groups large enough for the normal (bell-shaped) curve to be a good approximation `[T]`. The observed difference plus or minus <!--c:z95-->1.96<!--/c--> standard errors is a 95% interval; plus or minus <!--c:z90-->1.645<!--/c--> standard errors is a 90% interval `[I]`.

Sources: F60.

#### Example 3: a test that looks good and is still uncertain

<!-- worked:noise -->
Take <!--c:ill_n-->1,000,000<!--/c--> accounts with <!--c:ill_h-->10%<!--/c--> held out, a control conversion rate of <!--c:ill_pc-->1.00%<!--/c--> and a test rate of <!--c:ill_pt-->1.05%<!--/c--> (illustrative input, not a benchmark). `[I]`

- Test group: <!--c:ill_nt-->900,000<!--/c--> accounts, <!--c:ill_xt-->9,450<!--/c--> conversions. Control group: <!--c:ill_nc-->100,000<!--/c--> accounts, <!--c:ill_xc-->1,000<!--/c--> conversions. `[I]`
- Baseline: the control count times <!--c:ill_ratio-->9<!--/c--> = <!--c:ill_base-->9,000<!--/c-->. Incremental conversions: <!--c:ill_inc-->450<!--/c-->. Lift: <!--c:ill_lift-->5.0%<!--/c-->. `[I]`
- The difference in rates is <!--c:ill_delta-->0.05<!--/c--> percentage points and its standard error is <!--c:ill_se-->0.033<!--/c--> points, so the difference is <!--c:ill_z-->1.50<!--/c--> standard errors. `[I]`
- <!--c:ci95-->95%<!--/c--> interval for the incremental conversions: <!--c:ill_lo95-->−136<!--/c--> to <!--c:ill_hi95-->1,036<!--/c--> (lift <!--c:ill_llo95-->−1.5%<!--/c--> to <!--c:ill_lhi95-->+11.5%<!--/c-->). `[I]`
- <!--c:ci90-->90%<!--/c--> interval: <!--c:ill_lo90-->−42<!--/c--> to <!--c:ill_hi90-->942<!--/c--> (lift <!--c:ill_llo90-->−0.5%<!--/c--> to <!--c:ill_lhi90-->+10.5%<!--/c-->). The lift interval treats the control rate that it divides by as fixed, a simplification. `[I]`

Both intervals include zero. The test holds <!--c:ill_total-->10,450<!--/c--> conversions, far more than the <!--c:bp_conv-->500<!--/c--> in Meta's recommendation, and still cannot rule out that the ads added nothing. The control group's <!--c:ill_xc-->1,000<!--/c--> conversions are the weak point: the smaller group decides most of the wobble. `[I]`
<!-- /worked:noise -->

#### Example 4: the cost per incremental conversion

<!-- worked:cpic -->
Suppose the spend on the ads of Example 3 was <!--c:ill_spend-->10,000<!--/c--> currency units (illustrative input, set to the same figure as the USD spend in Meta's best practices). `[I]`

- CPiC, spend divided by incremental conversions: <!--c:ill_cpic-->22.22<!--/c-->. `[I]`
- Spend divided by **all** conversions in the test group: <!--c:ill_cpr-->1.06<!--/c-->. It looks far better and answers a different question, because most of those sales would have happened anyway. `[I]`
- At the top of the <!--c:ci90-->90%<!--/c--> interval for incremental conversions, CPiC is <!--c:ill_cpic_lo-->10.61<!--/c-->. The bottom of the interval is below zero, so CPiC has no upper limit: the data allow that the money bought nothing. `[I]`
<!-- /worked:cpic -->

### Step 4. What Meta reports about certainty

Meta's results give an estimate of lift with intervals, from Bayesian models that it says it checks against its system-wide ground truth `[M]`. A **Bayesian** method states how probable each size of effect is, given the data and a starting assumption called the **prior**. Meta's pages read here do not publish its prior `[I]`.

Sources: F5.

| Name in Meta's reports | What Meta says it is |
|---|---|
| `conversions_confidence` | Estimated probability that the ads in the cell generated more than zero incremental conversions (F13) |
| `conversions_multicell_confidence` | Probability that this cell has a better cost per incremental conversion than the others (F13) |
| `conversions_incremental_lower`, `_upper` | Lower and upper bounds of a 90% credible interval, the Bayesian kind of interval (F14, F15) |
| `conversions_raw_pValue` | Probability of a difference at least this extreme between the raw test and control rates if the ads had no impact (F11) |

All four rows are `[M]`. A **p-value** is not the probability that the ads work; it describes how unusual the data would be if they did nothing `[I]`.

Sources: F13, F14, F15, F11.

The paper on Lift tests outlines the calculation `[E]`: conversions per person in test and control give a probability distribution for the incremental conversions per user; the 90% interval is the smallest range holding 90% of it; a result is called "highly conclusive" when more than 90% of it lies above zero; in multi-cell tests the winner comes from 10,000 random draws.

Sources: F45.

**Thresholds** `[M]`. Meta's confidence page says a lift result of 90% or higher is statistically reliable (for A/B tests, 65% or higher marks a winner). Its page on reading Conversion Lift results gives a guide for the lift score: 90% or more high confidence, 80% or more medium, 50% or more low, below 50% test again to confirm; and it asks you to decide before the test what confidence you need and what you will do.

Sources: F22, F23, F20.

Meta words "confidence" three ways `[M]`: the glossary says the probability of more than zero incremental conversions; the confidence page says the likelihood that the outcome would repeat under the same conditions; the holdout page says that above 90% Meta reliably believes the ads caused lift. These sentences do not define the same quantity `[I]`.

Sources: F13, F22, F17.

#### Example 5: two different bars

"Above 90%" and "the interval excludes zero" are not the same test. Meta's model is not published, so this is our stand-in `[I]`: with no prior leaning either way and a normal curve, the probability that the effect is above zero is the share of the curve below Δ ÷ SE.

<!-- worked:prob -->
For the test of Example 3, Δ ÷ SE is <!--c:ill_z-->1.50<!--/c-->, which gives a probability of <!--c:ill_prob-->93.4%<!--/c--> that the ads added something. `[I]` That is over Meta's <!--c:meta_conf-->90%<!--/c--> line, yet the <!--c:ci90-->90%<!--/c--> interval of Example 3 still includes zero. The reason: a probability of <!--c:meta_conf-->90%<!--/c--> needs only <!--c:thr_prob-->1.28<!--/c--> standard errors, while a <!--c:ci90-->90%<!--/c--> interval, with a tail on each side, excludes zero only from <!--c:thr_int-->1.645<!--/c--> standard errors, which is a probability of <!--c:thr_int_prob-->95%<!--/c-->. `[I]` The two-sided p-value for the same data is <!--c:ill_p2-->13.3%<!--/c-->. `[I]`
<!-- /worked:prob -->

**Estimated power** `[M]`. Before a test, some studies show a power calculation that suggests the likelihood of a causal result given your objectives, budget and test conditions. Meta typically suggests 80% or higher and says it is an estimate, not a guarantee. A study's `confidence_level` field is used in that calculation and in the final report; the reference states no default.

Sources: F24, F41.

**"Similar performance"** `[M]`. A test can end with no significant difference in total conversions between test and holdout. Meta advises waiting until the test has finished, and calls a finished one with this outcome a learning: the ads did not significantly change behaviour for that event.

Sources: F25, F26.

### Step 5. Power: how small an effect can the test see?

Meta shows an estimated power figure but, on the pages read, does not publish how it computes it. What follows is the textbook calculation `[I]`. Its assumptions:

1. Each account either converts or does not during the test (a yes-or-no outcome). `[I]`
2. Accounts behave independently of each other. `[I]`
3. The groups are large, so the normal curve fits. `[I]`
4. Both groups' rates are close enough to use one rate *p* for the wobble. `[I]`
5. The size is fixed in advance and the result is judged once. `[I]`
6. The effect is measured on whole assigned groups (intent to treat). `[I]`

With one rate *p*, the formula of Step 3 becomes `[I]`:

SE = √( *p*(1 − *p*) ÷ (*N* · *h* · (1 − *h*)) )

A test at significance level α (two-sided) with power 1 − β will find a true difference of about `[T]`:

MDE = (*z*₍₁₋α/₂₎ + *z*₍₁₋β₎) × SE

Sources: F62.

As a lift (a share of *p*), and turned round to give the size needed for a target lift *r* `[I]`:

- MDE as a lift = (*z*₍₁₋α/₂₎ + *z*₍₁₋β₎) × √( (1 − *p*) ÷ (*N* · *h* · (1 − *h*) · *p*) )
- *N* = (*z*₍₁₋α/₂₎ + *z*₍₁₋β₎)² × (1 − *p*) ÷ (*h*(1 − *h*) · *p* · *r*²)
- control-group conversions needed, *h* · *N* · *p* = (*z*₍₁₋α/₂₎ + *z*₍₁₋β₎)² × (1 − *p*) ÷ ((1 − *h*) · *r*²)

The textbooks write the same thing in other forms `[T]`. An economics toolkit gives MDE = (t for power + t for significance) × √(1 ÷ (P(1 − P))) × √(variance ÷ N), where P is the share treated (here 1 − *h*). OpenIntro gives 1.96 + 0.84 = 2.8 standard errors for a two-sided test at 0.05 with 80% power. Kohavi and co-authors give the rule of 16 × variance ÷ (difference)² per group, with 21 in place of 16 for 90% power.

Sources: F62, F61, F64.

**Which α and power?** Our base case is α = 10% two-sided with 80% power `[I]`: 10% because GeoLift's default level is 0.1 and Meta's glossary bounds form a 90% interval; 80% because Meta suggests an estimated power of 80% or higher. Textbooks often use 5%. The third table below shows what changing them does.

If you only need Meta's lift confidence to pass 90%, our stand-in in Example 5 says that is a one-sided test at 10%: use the third row of the levels table. The base case is the stricter bar of a 90% interval that excludes zero `[I]`.

Sources: F53, F14, F24.

#### Example 6: the textbook check

<!-- worked:kohavi -->
Kohavi's paper sizes a test with a conversion rate of <!--c:k_p-->5%<!--/c--> and a change of <!--c:k_r-->5%<!--/c--> of that rate `[T]` F64. The rule of thumb gives <!--c:k_rule-->121,600<!--/c--> users per group. The rule rounds its multiplier up; unrounded it is <!--c:k_const-->15.7<!--/c-->, which gives <!--c:k_exact-->119,303<!--/c-->. Our formula for *N*, at an even split and halved to get one group, gives <!--c:k_ours-->119,303<!--/c-->. `[I]`
<!-- /worked:kohavi -->

#### Example 7: the design of Example 3, sized properly

<!-- worked:power -->
With the illustrative inputs of Example 3, α = <!--c:alpha-->10%<!--/c--> two-sided and power <!--c:power-->80%<!--/c-->, the multiplier is <!--c:za-->1.645<!--/c--> + <!--c:zb-->0.842<!--/c--> = <!--c:zsum-->2.486<!--/c-->. `[I]`

- The smallest lift the test can find with that power is <!--c:ill_mde-->8.2%<!--/c-->. `[I]`
- If the true lift is <!--c:ill_r-->5%<!--/c-->, the chance of a significant result is only <!--c:ill_power-->45%<!--/c-->, worse than a coin toss. `[I]`
- Finding that lift with <!--c:power-->80%<!--/c--> power needs <!--c:ill_need-->2,720,325<!--/c--> accounts. `[I]`
<!-- /worked:power -->

**How each input moves the result.** All four tables use illustrative rates and, unless a column says otherwise, our base case `[I]`.

<!-- worked:tables -->
Smallest detectable lift, control rate <!--c:rate_ill-->1%<!--/c-->:

<!--table:mde-->
| Accounts in the test | Held out 10% | Held out 20% | Held out 50% |
|---|---|---|---|
| 250,000 | 16.5% | 12.4% | 9.9% |
| 1,000,000 | 8.2% | 6.2% | 4.9% |
| 4,000,000 | 4.1% | 3.1% | 2.5% |
<!--/table-->

Accounts needed to detect a given lift, with <!--c:ill_h-->10%<!--/c--> held out `[I]`:

<!--table:need-->
| True lift to detect | Accounts, control rate 0.5% | Accounts, control rate 1.0% | Accounts, control rate 2.0% | Control-group conversions (rate 1%) |
|---|---|---|---|---|
| 20% | 341,758 | 170,020 | 84,151 | 170 |
| 10% | 1,367,032 | 680,081 | 336,606 | 680 |
| 5% | 5,468,128 | 2,720,325 | 1,346,424 | 2,720 |
| 2% | 34,175,802 | 17,002,032 | 8,415,147 | 17,002 |
<!--/table-->

Significance level and power, for a lift of <!--c:ill_r-->5%<!--/c-->:

<!--table:levels-->
| Significance level | Multiplier at 80% power | Accounts needed, 80% power | Multiplier at 90% power | Accounts needed, 90% power |
|---|---|---|---|---|
| 5% two-sided (textbook habit) | 2.80 | 3,453,507 | 3.24 | 4,623,266 |
| 10% two-sided (our base case) | 2.49 | 2,720,325 | 2.93 | 3,768,093 |
| 10% one-sided | 2.12 | 1,983,460 | 2.56 | 2,890,579 |
<!--/table-->

The held-out share:

<!--table:holdout-->
| Held out | 1 ÷ (h(1 − h)) | Accounts needed against a 50/50 split | Smallest detectable lift against 50/50 |
|---|---|---|---|
| 10% | 11.11 | 2.78× | 1.67× |
| 20% | 6.25 | 1.56× | 1.25× |
| 30% | 4.76 | 1.19× | 1.09× |
| 50% | 4.00 | 1.00× | 1.00× |
<!--/table-->
<!-- /worked:tables -->

Reading them `[I]`:

- **More people**: the MDE falls with the square root of *N*. Four times the accounts halve it. `[I]`
- **Smaller effect**: the size needed grows with 1 ÷ *r*². Halving the lift you want to see, from 10% to 5%, needs <!--c:halve-->4<!--/c--> times the accounts. `[I]`
- **Rarer conversion**: the size needed grows roughly with 1 ÷ *p*. Half the conversion rate needs about twice the accounts. `[I]`
- **Stricter levels**: a smaller α or a higher power both need more accounts. `[I]`
- **Held-out share**: for a given total, an even split needs the fewest accounts. A larger holdout makes the test sharper but keeps more people from seeing the ads. `[I]` Meta says lift tests can raise CPM (cost per thousand impressions), because control groups do not see the ads `[M]`.

Sources: F35.

#### Example 8: what a test at Meta's recommended floor can see

<!-- worked:floor -->
Meta recommends a <!--c:bp_h-->10%<!--/c--> holdout and more than <!--c:bp_conv-->500<!--/c--> conversions during the test `[M]` F31; we read "total" there as both groups together `[I]`. When conversions are rare, precision depends on how many there are, not on how many accounts produced them, so the MDE can be written by conversion count. The control rate used is <!--c:rate_ill-->1%<!--/c--> (illustrative; it barely matters while rates are small). `[I]`

<!--table:floor-->
| Conversions in the whole test (both groups) | Smallest detectable lift, 10% held out | Same, 50% held out |
|---|---|---|
| 500 | 36.9% | 22.1% |
| 1,000 | 26.1% | 15.6% |
| 5,000 | 11.7% | 7.0% |
| 10,000 | 8.2% | 4.9% |
| 50,000 | 3.7% | 2.2% |
<!--/table-->

The counts are those the audience would produce without any lift. At the floor, the control group holds about <!--c:bp_ctrl-->50<!--/c--> conversions and the smallest detectable lift is about <!--c:bp_mde-->37%<!--/c-->. The approximation is rough for lifts that large. `[I]`
<!-- /worked:floor -->

For comparison, in the study with a Meta co-author of 663 Facebook experiments, the median lift was 9% and the average 52% `[E]`. Those experiments are not a sample of all advertisers, but they show that a test at the floor can easily be too small for the effect it is looking for `[I]`. Meta's own page says tests with larger spend and more conversions are more powerful `[M]`.

Sources: F49, F31.

**Real effect sizes.** The same study gives median effect sizes as Cohen's *d* `[E]`: the effect divided by the standard deviation (the paper words the divisor as "pooled standard error"; we read it as the usual definition `[I]`). Kohavi's rule then needs 16 ÷ *d*² per group `[I]`.

Sources: F49, F64.

<!-- worked:cohen -->
<!--table:cohen-->
| Outcome (Meta co-authored study) | Median effect size d | Accounts per group, 95% confidence and 80% power (16 ÷ d²) |
|---|---|---|
| lower-funnel | 0.0036 | 1,234,568 |
| middle-funnel | 0.0127 | 99,200 |
| upper-funnel | 0.0279 | 20,555 |
<!--/table-->

A median lower-funnel effect needs about <!--c:ce_low_n-->1.2 million<!--/c--> accounts in each of two equal groups at these levels. `[I]`
<!-- /worked:cohen -->

### Step 6. Not everyone sees the ads: dilution

The test group includes people who were never shown an ad. The ads cannot change what those people do, so they add wobble and shrink the average effect `[I]`. If the ads do nothing to those who do not see them, the effect on the exposed is the whole-group difference divided by the share exposed, *e* `[I]`; the study below computes it that way `[E]`:

effect on the exposed = Δ ÷ *e*

Sources: F48.

#### Example 9: a published Facebook experiment

<!-- worked:gordon -->
Study 4 of Gordon and co-authors had <!--c:g_users-->25.5 million<!--/c--> users, <!--c:g_tshare-->70%<!--/c--> test and <!--c:g_cshare-->30%<!--/c--> control; the paper scales all its conversion rates by a random constant `[E]` F48. Conversion rates were <!--c:g_rt-->0.045%<!--/c--> in test and <!--c:g_rc-->0.033%<!--/c--> in control; <!--c:g_exp-->37%<!--/c--> of the test group was exposed, and the exposed converted at <!--c:g_re-->0.079%<!--/c-->.

- Whole-group difference: <!--c:g_itt-->0.012<!--/c--> points, a lift of <!--c:g_itt_lift-->36%<!--/c--> (the paper prints <!--c:g_print_itt-->38%<!--/c-->). `[I]`
- Effect on the exposed: <!--c:g_att-->0.032<!--/c--> points. Without ads they would have converted at <!--c:g_base_exp-->0.047%<!--/c-->, so their lift is <!--c:g_att_lift-->70%<!--/c--> (the paper prints <!--c:g_print_att-->73%<!--/c-->). `[I]`
- The gaps to the printed figures are of the size that rounding of the printed rates can produce. `[I]`
<!-- /worked:gordon -->

Sources: F48.

One experiment, two correct lifts: say which one you are quoting `[I]`.

Dilution also costs sample size. Suppose the effect on the people who see the ad is fixed and a share *e* of the group sees it `[I]`:

- compared with a test where everyone assigned was exposed, you need 1 ÷ *e*² times as many accounts `[I]`;
- compared with a test that could drop the never-exposed from both groups, you need 1 ÷ *e* times as many `[I]`.

<!-- worked:dilution -->
With <!--c:g_exp-->37%<!--/c--> exposure those factors are <!--c:dil_whole-->7.3<!--/c--> and <!--c:dil_ghost-->2.7<!--/c-->. This simplifies: it assumes exposed and unexposed people would have converted at the same rate without ads. `[I]`
<!-- /worked:dilution -->

**Ghost ads** are a published way to drop them: record in the control group when the tested ad would have been served, and compare like with like. In the authors' application, comparing whole groups had a variance at least 5.9 times that of the ghost-ad estimate `[T]`. Meta's glossary says incremental conversions must come from accounts the tested ads reached `[M]`; how Meta's estimate finds the matching control accounts is not stated on the pages read `[I]`.

Sources: F69, F10.

Similar ads from your other active campaigns can also dilute a result and lower the reported lift `[M]`.

Sources: F32.

### Step 7. Requirements, minimums and duration

Meta states figures on several pages. They answer different questions and are not the same, so here they are side by side `[M]`:

| Page | What it says |
|---|---|
| About Conversion Lift: budget requirement, "as a guide" | A campaign that started in the past year with spend of USD 5,000 or more and at least 500 conversions on 1-day click, 7-day click or 1-day view; prorated for campaigns longer than 90 days (the page's example: 180 days needs USD 10,000 and 1,000 conversions) (F27) |
| About Conversion Lift: signals, for self-serve tests | Conversions API with at least one event with an event match quality score (Meta's score for how well an event can be matched to an account) above 5, or a low-funnel or mobile app install event from a supported source; the second route is not open to advertisers mainly targeting ePrivacy-directive countries (F28) |
| How to set up a Conversion Lift test | For advertisers who meet minimum ad spend requirements (the create button may be disabled if the spend or conversion requirements are not met); recommended minimum budget USD 5,000 and at least 28 days, to raise the chance of statistical significance (F30) |
| Best practices to set up a test | All tests: at least USD 10,000 of spend on the measured campaigns, a 10% holdout, more than 500 total conversions during the test (F31) |
| Testing requirements table | Conversion Lift needs at least one high-quality conversions data source, such as the Conversions API; multi-version tests (more than two versions) need a Meta account representative (F33) |

Sources: F27, F28, F30, F31, F33.

Also `[M]`:

- Tests are created in Experiments at no extra cost, or set up by a Meta account representative; the campaigns used may have budget requirements. Some tests show a spend minimum or recommendation while you create them.
- Keep budgets steady and avoid significant edits that restart the learning phase. In multi-cell tests give each cell the same budget and new campaigns, and change only the thing you are measuring.
- For lift tests, send web and app events within 7 days (90 days at most).
- In the Marketing API, Conversion Lift is "currently limited": access goes through a Meta representative. The end time of a running study can still be extended.

Sources: F2, F34, F32, F36, F42, F38.

**When to read it.** Meta's holdout-test page (the older product of Example 1) says results can show from 100 conversion events but recommends waiting until the test is complete; its "similar performance" page also advises waiting `[M]`. A general rule for online experiments is to run at least a week or two, then whole weeks, because days of the week differ `[T]`.

Sources: F17, F26, F65.

**After the test.** A post-test conversion window keeps counting conversions after the test ends. Meta offers it but does not recommend using it to calculate results without keeping the holdout groups, because it may add variance and reduce the measured effect `[M]`. In the API, `observation_end_time` ends that window `[M]`.

Sources: F6, F39.

**From conversions to days.** If conversions arrive at a steady rate, then days = conversions needed ÷ conversions per day, where the conversions needed in both groups together are (*z*₍₁₋α/₂₎ + *z*₍₁₋β₎)² × (1 − *p*) ÷ (*h*(1 − *h*) · *r*²) `[I]`. A longer test collects more conversions, which is why duration buys precision `[I]`.

#### Example 10: days needed

<!-- worked:days -->
Illustrative input, not a benchmark: the whole audience produces <!--c:daily-->200<!--/c--> conversions a day, about <!--c:daily_ctrl-->20<!--/c--> of them in a <!--c:bp_h-->10%<!--/c--> control group; control rate <!--c:rate_ill-->1%<!--/c-->; base-case levels. `[I]`

<!--table:days-->
| True lift to detect | Conversions needed, both groups | of which in the control group | Days at the illustrative rate | Days to plan, not under Meta's 28 |
|---|---|---|---|---|
| 20% | 1,700 | 170 | 9 | 28 |
| 10% | 6,801 | 680 | 35 | 35 |
| 5% | 27,203 | 2,720 | 137 | 137 |
<!--/table-->

The last column never goes under the <!--c:setup_days-->28<!--/c--> days that Meta's set-up page recommends `[M]` F30.
<!-- /worked:days -->

Sources: F30.

### Step 8. GeoLift: when you cannot split people

**Which code this describes.** On 16 December 2026 the address `facebookincubator/GeoLift` returned "not found" (404) and its documentation site asked for a sign-in. The public repository, renamed `GeoLift-Legacy` (created 2021; package version 2.7.5), calls itself the legacy version. Its description points to a "current package" that is not public; the link given leads back to the legacy repository itself. Everything here is read from that repository `[E]`. The date of the renaming, around 1 December 2026, is our reading of its commit history `[I]`.

GeoLift is for cases where people-based measurement (Conversion Lift) is not feasible; Meta recommends people-based experiments where possible, because they have higher statistical power `[E]`.

Its advice on data `[E]`: daily data strongly preferred over weekly; at least 25 periods before the test, across 20 or more regions; history at least 4 to 5 times as long as the test, normally the last 52 weeks; a test of at least one purchase cycle, and at least 15 days with daily data or 4 to 6 weeks with weekly data.

Sources: F50, F51, F52.

#### 8a. The synthetic control

There is no random split, so "what would the test regions have done without the ads?" is answered with a stand-in built from other regions. The **synthetic control** is a weighted average of untreated regions, with weights of zero or more that add to 1, chosen so that it tracks the test region before the campaign. The effect is observed minus synthetic. It needs similar untreated regions, no reaction before the ads start, no spillover between regions and a long, well-fitting history `[T]`.

Sources: F66.

GeoLift's defaults in code are no augmentation, with **fixed effects** on `[E]`. We read fixed effects as measuring each region from its own average before the test `[I]`:

synthetic(*t*) = (test region's earlier average) + Σ *w_j* × (*Y_jt* − region *j*'s earlier average)

There are options on top. The **augmented** synthetic control corrects the estimate with an outcome model such as ridge regression (a regression that holds its weights down so as not to chase noise), and its weights may then be negative `[T]`. GeoLift's methodology page describes the augmented method combined with a generalised synthetic control (a relative that models trends shared by the regions) and a bootstrap (measuring uncertainty from many simulated re-runs) `[E]`. The code's defaults do not use them: no augmentation, and conformal inference (F53) `[I]`.

Sources: F53, F67, F54.

#### Example 11: a synthetic control

Weekly sales in thousands for two untreated regions and one test region, six weeks before the campaign and two during it (illustrative input, not a benchmark). With only two untreated regions there is a single weight to find, by least squares (the weight that makes the sum of the squared gaps smallest) on the weeks before the campaign.

<!-- worked:geo -->
The formula above is used as it stands: each region is measured from its own average over the <!--c:geo_pre-->6<!--/c--> weeks before the campaign (Region A <!--c:geo_ma-->103.3<!--/c-->, Region B <!--c:geo_mb-->200.0<!--/c-->, test region <!--c:geo_mt-->131.3<!--/c-->), and the weight lies between zero and one. `[I]`

<!--table:geo-->
| Week | Region A | Region B | Test region | Synthetic control | Gap |
|---|---|---|---|---|---|
| 1 | 100 | 200 | 130 | 129.2 | 0.8 |
| 2 | 110 | 190 | 133 | 131.9 | 1.1 |
| 3 | 90 | 210 | 127 | 126.5 | 0.5 |
| 4 | 120 | 205 | 143 | 143.7 | −0.7 |
| 5 | 105 | 215 | 137 | 137.9 | −0.9 |
| 6 | 95 | 180 | 118 | 118.7 | −0.7 |
| 7 (test) | 115 | 195 | 155 | 136.9 | 18.1 |
| 8 (test) | 105 | 200 | 147 | 132.4 | 14.6 |
<!--/table-->

- Weight on Region A: <!--c:geo_w-->0.63<!--/c-->; on Region B: <!--c:geo_w2-->0.37<!--/c-->. `[I]`
- In the test weeks the region sold <!--c:geo_actual-->302<!--/c-->; the synthetic control says <!--c:geo_cf-->269.3<!--/c--> without ads. Incremental: <!--c:geo_inc-->32.7<!--/c-->, a lift of <!--c:geo_lift-->12.1%<!--/c-->. `[I]`
<!-- /worked:geo -->

GeoLift's code likewise divides the gap between observed and predicted totals by the predicted total; with one test region this is the same calculation `[E]` `[I]`.

Sources: F55.

#### 8b. Is the gap more than luck?

GeoLift uses **conformal inference** `[E]` (F53), a method from Chernozhukov and co-authors `[T]`: assume the ads did nothing, fit the synthetic control again on **all** periods, take the leftover gaps, and see how unusual the test-period gaps are. The p-value is the share of rearrangements of the gaps that give a value at least as large, using either all rearrangements or only cyclic shifts ("moving block"), which keep neighbouring periods together.

In the code, the two-sided statistic is the sum of the absolute gaps (signs ignored) in the test window, and the default draws 1,000 random ("iid") rearrangements and uses a level of 0.1 `[E]`.

Sources: F68, F56, F53.

#### Example 12: the p-value of that gap

<!-- worked:conformal -->
For the data of Example 11, refitted on all <!--c:geo_t-->8<!--/c--> weeks, the gaps are <!--c:geo_resid-->−2.4, −5.4, 0.6, −6.4, −2.4, −6.4, 11.6, 10.6<!--/c-->. The sum of absolute gaps in the test weeks is <!--c:geo_s-->22.3<!--/c--> (the sum of the unrounded gaps). `[I]`

- All choices of two weeks: <!--c:geo_nall-->28<!--/c-->, of which <!--c:geo_nallge-->1<!--/c--> reaches that value: p = <!--c:geo_pall-->3.6%<!--/c-->. `[I]`
- Cyclic shifts only: <!--c:geo_nshift-->8<!--/c-->, of which <!--c:geo_nshiftge-->1<!--/c--> reaches it: p = <!--c:geo_pshift-->12.5%<!--/c-->. `[I]`

At a level of <!--c:geo_alpha-->10%<!--/c--> the first calls the effect significant and the second never could: with so few weeks its smallest possible p-value is <!--c:geo_floor-->12.5%<!--/c-->. A short history limits what any result can show. `[I]`
<!-- /worked:conformal -->

#### 8c. Choosing regions and estimating power

GeoLift estimates power by simulation, not with the formula of Step 5 `[E]`: in a past window it multiplies the test regions' results by (1 + effect size), fits the model, and records the p-value and the lift it detects; the run succeeds if p is below α. The investment it reports is the cost per incremental conversion that you supply, times the observed results of the test regions, times the effect size. `lookback_window` sets how many past windows are simulated; the cost figure is typically taken from media mix models, Conversion Lifts or earlier geo tests.

Sources: F58, F59.

By default the market-selection function tries effect sizes from −20% to +20% in steps of 5% with one past window, keeps those with power above 0.8 and reports the one nearest zero as the minimum detectable effect. Its rank uses the size of that effect, the power (higher power gets a worse rank number) and `abs_lift_in_zero`, the gap between the lift the model detected and the lift that was injected `[E]`. A higher power getting a worse rank looks inverted; with the default single past window every row kept has full power, so it changes nothing until `lookback_window` is raised `[I]`.

The walkthrough says the default effect sizes run from 0 to 25% in steps of 5%; the code's default for market selection is −20% to +20% `[E]`. We follow the code.

Sources: F57, F59.

With one past window, a run either succeeds or fails, so power can only be 0 or 1. Set `lookback_window` higher, and read the power column yourself instead of trusting the rank alone `[I]`.

#### Example 13: a power run in miniature

<!-- worked:fake -->
Take only the weeks before the campaign in Example 11, inject a fake lift into the last two of them, and test it over all <!--c:fake_pairs-->15<!--/c--> choices of two weeks. Cost per incremental thousand of sales: <!--c:cpic-->20<!--/c--> currency units (illustrative input). `[I]`

<!--table:fake-->
| Fake effect injected | Lift the model reports | p-value | Significant at 10%? | Investment GeoLift would print |
|---|---|---|---|---|
| 5% | +4.0% | 6.7% | yes | 255 |
| 10% | +9.0% | 6.7% | yes | 510 |
| 15% | +13.9% | 6.7% | yes | 765 |
<!--/table-->

The smallest fake lift found significant on this grid is <!--c:fake_mde-->5%<!--/c-->. All p-values sit at the smallest value that so few weeks allow, and the reported lift is a little under the injected one because the fit is not exact. A real run repeats this over many region sets and past windows. `[I]`
<!-- /worked:fake -->

## 5. What Meta states, what is standard theory, and what is not stated

### 5.1 What Meta states (`[M]`, `[E]`)

- The random split, intent to treat, and that conversions are counted relative to the test's start and end, not by attribution window.
- The lift metrics: incremental conversions, lift percentage, CPiC, the confidence probabilities, the 90% bounds and the raw p-value.
- The confidence thresholds, the estimated-power figure and its suggestion of 80% or higher.
- The requirements, recommended budget, duration, holdout and conversion counts in Step 7.
- GeoLift's data advice, defaults, market selection and power simulation.

Sources: F3, F8, F9, F10, F11, F13, F14, F16, F22, F24, F27, F30, F31, F52, F53, F57, F58.

### 5.2 Standard theory (`[T]`)

- The standard error of a difference of proportions, and the MDE and sample-size formulas.
- The take-up correction. The economics toolkit states it as: if only shares c and s of the treatment and comparison groups get the treatment, the MDE is multiplied by 1 ÷ (c − s). With s = 0 the MDE grows by 1 ÷ *e*, so the sample size grows by 1 ÷ *e*², the first factor in Step 6 `[I]`.
- The synthetic control, the augmented version, conformal inference and ghost ads.

Sources: F60, F61, F62, F63, F64, F66, F67, F68, F69.

### 5.3 What is not stated

On the pages read, Meta does not state the following `[I]`:

- the formulas behind its lift estimate, its intervals or its estimated power, or the prior of its Bayesian models;
- a maximum test length, or how long a post-test window should be;
- how to run several lift tests at once on overlapping audiences;
- whether Conversion Lift uses any method to reduce the noise;
- whether the public legacy GeoLift code matches anything Meta runs today.

## 6. What this means in practice

Each point follows from a fact or a step above.

**You may:**

1. Treat a lift confidence of 90% or more as what Meta calls statistically reliable; for lower figures use its guide, and decide the actions before the test `[M]`.
2. Read a single-cell result as the floor of Meta performance; in a multi-cell test, check that the winning score is high enough for your decision `[M]`.
3. Compare CPiC with your average revenue or customer lifetime value to judge the return `[M]`.
4. Use a lift test to check whether your attribution model agrees with a controlled experiment `[M]`.

Sources: F22, F20, F21, F12, F7.

**You should not:**

5. Compare lift results with Ads Manager numbers: they count differently and describe the conditions of that test `[M]`.
6. Carry a result beyond Meta: delivery chooses who responds, so results may apply mainly to Meta platforms `[M]`.
7. Read "similar performance", or an interval that includes zero, as proof of no effect. A result with no significant difference may mean there is none, or that the test was too small to see it `[T]` (Step 5).
8. Call an A/B test a lift test `[M]`.

Sources: F9, F47, F71, F8.

**Planning, our inference** `[I]`:

9. Before you start, estimate the conversions the test will collect, compute the MDE (Step 5) and ask whether a lift of that size is believable. If it is not, run longer, spend more or hold out more. A more frequent, earlier event also helps, but it answers a different question. `[I]`
10. Write down the primary measure, the confidence you need and what you will do, then read the result at the end. `[I]`

## 7. Related pages

- [10 Measurement](../10-measurement.md): the test tools and screens, incrementality, A/B tests and geo tests.
- [24 Reporting and brand measurement](../24-reporting-brand-measurement.md): Brand Lift.
- [Attribution and modelled conversions](attribution.md): how credited conversions are counted, which is not the same as caused ones.
- [Statistics of the learning phase](learning-phase-stats.md): why small counts are noisy.
- [Media mix modelling with Robyn](robyn-mmm.md) (card M-09 in the [maths index](README.md)): a different method, which Meta's Robyn guide recommends calibrating with experiments such as Conversion Lift and GeoLift `[E]` F73.

## 8. Sources

Fact numbers resolve through [`../research/source-maps/maths-lift-tests.json`](../research/source-maps/maths-lift-tests.json) to `meta/research/facts.jsonl`, where each record gives its address.

- Meta Business Help Centre: About Conversion Lift; how to set up a test; best practices to set up and to interpret; differences from other reports; lift metrics glossary; lift and holdouts; holdout test results; iOS 14 changes to tests; confidence; estimated power; similar performance; testing requirements; test eligibility and event timing.
- Meta developer documentation: Lift Study guide; Ad Study reference.
- Meta for Business news, September 2025: application of experiments research.
- Research with authors at Meta: Burtch, Moakler, Gordon, Zhang and Hill, "Characterizing and Minimizing Divergent Delivery in Meta Advertising Experiments" (arXiv 2508.21251, 2025); Gordon, Zettelmeyer, Bhargava and Chapsky, *Marketing Science* 38(2), 2019; Gordon, Moakler and Zettelmeyer, "Close Enough?" (arXiv 2201.07055).
- GeoLift-Legacy: introduction, best practices, walkthrough, methodology and source code.
- Textbooks and papers: Diez, Barr and Çetinkaya-Rundel, *OpenIntro Statistics*; Duflo, Glennerster and Kremer, "Using Randomization in Development Economics Research: A Toolkit"; Kohavi, Longbotham, Sommerfield and Henne, *Data Mining and Knowledge Discovery* 18, 2009; Abadie, *Journal of Economic Literature* 59(2), 2021; Ben-Michael, Feller and Rothstein, and Chernozhukov, Wüthrich and Zhu, *Journal of the American Statistical Association* 116(536), 2021; Johnson, Lewis and Nubbemeyer, *Journal of Marketing Research* 54(6), 2017.
