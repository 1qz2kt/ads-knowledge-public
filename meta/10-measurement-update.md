# 10 — Measurement: December 2026 update

Verified on: 2026-12-05 · Supplement to [10 — Measurement](10-measurement.md) (verified 2026-12-01) · Tags: see [README](README.md#evidence-tags)

**How to use this supplement:** read it after the module, or jump from a module section to the section with the same number here. It lists only what is new, changed or better supported since the module was verified.

## Summary of changes

- Section 0: no dated change to a Meta product or number was found since 1 December 2026; what arrived is newer practitioner writing and Meta developer and Help pages the module does not yet use, and no account setting needs to change. `[M]` `[P]`
- Section 2.2: a new Help page says attribution settings can be chosen only for standard attribution, at ad set level, and that some campaign types do not offer every setting. It lists only standard and incremental models, which conflicts with the module's three (standard, incremental, custom); the conflict is unresolved. `[M]`
- Section 2.2: a new lead ads page adds the "Maximise number of qualified leads" goal (needs a Conversions API connection for CRM) and the value optimisation conditions (5 or more unique values per event, 100 or more conversions in 14 days, at least 3 weeks of running). `[M]`
- Section 2.6: Meta's field list for lift results is completed (`conversions_incremental`, `conversions_incremental_lower`, `conversions_incremental_share`, `conversions_CPiC`, `sales_ROAS`, `amount_spent`), with worked checks. `[M]` `[I]`
- Section 2.6: a second-hand claim of a 46% average lift across 37 Conversion Lift studies for incremental attribution conflicts with the module's statement that no Meta measurement is published; it is undefined and not verified, so do not use it as evidence. `[P]`
- Section 2.6: a practitioner break-even rule extends the module's formula: required incremental share = 1 ÷ (reported ROAS × gross margin), for example two thirds at ROAS 3 and a 50% margin. `[P]` `[I]`
- Section 2.7: Meta's developer pages list four Ads MCP server tools for A/B tests and Conversion Lift studies, and a seven-rule guide for split tests (set the confidence level and attribution model first, test one variable, keep groups comparable). `[M]`
- Section 2.7: Creative Test API rules are new (2 to 7 cells, cell percentages sum to 100, exactly one ad per cell, cooldown and observation times equal to start and end times), and A/B test notes add that duplicating a campaign duplicates its budget. `[M]`
- Section 2.7: practitioner planning figures for lift tests are new, such as about 1,650 control purchases to detect a 10% lift, at least 14 days plus days to purchase, and 10 to 20% holdouts; they are far above Meta's guide of USD 5,000 and 500 conversions, because they answer a different question. `[P]` `[I]`
- Section 2.12: new practitioner studies say Meta tends to be more incremental than click-only reports show (USD 115 per USD 100 of attributed revenue) and has halo effects on non-web-shop sales, while retargeting often looks weaker once tested. These are vendor-selected samples. `[P]`
- Section 2.14: new catalog pages (Page-owned catalogs, one catalog across Ads, Instagram and commerce, update-only feeds, category formats) are covered only briefly here; no page says they change how conversions are counted. `[M]` `[I]`

### New terms

- [**cost per conversion lift**](14-glossary.md#cost-per-conversion-lift): the cost of each conversion the ads added, which Meta's field list calls cost per incremental conversion; an estimate, because it divides spend by an estimated number of incremental conversions. `[M]`
- [**lift percentage**](14-glossary.md#lift-percentage): incremental conversions divided by the estimated conversions without the ads, for example 900 ÷ 4,500 = 20%. `[M]` `[I]`
- [**split test**](14-glossary.md#split-test): Meta's developer-documentation name for a controlled comparison of two or more strategies, each shown to a separate part of the audience; the Help Centre calls the same idea an A/B test. `[M]`

## What changed, section by section

### 0 Changes since 1 December 2026
**Module section:** [10 — Measurement, sections 2.2, 2.6, 2.7 and 3.3](10-measurement.md) · **What changed:** more evidence and some new rules; no dated change to a Meta product or number was found

Read this table first. The module was verified on 1 December 2026. Between that date and the pages read for this update, the sources show no new dated Meta announcement about attribution settings or tests. What did arrive is newer practitioner writing and Meta developer and Help pages whose text the module does not yet use. Dates below are the date of the source, not always the date Meta changed a rule; where a page gives no date, the table says so.

| Date | What changed | Where it matters (module section) | Tag |
|---|---|---|---|
| 4 December 2026 | A marketing agency (Flighted) published guidance for Meta incrementality tests: a $50K+ monthly spend, 2–4 week windows, a 10–20% holdout, no big changes to a live test, and a quarterly cadence for $100K+ a month. It is opinion with no sample given | 2.7, 3.3 | [P] |
| 17 November 2026 | An agency article (Top Growth Marketing) adds sample-size figures for lift tests, break-even rules for incrementality and holdout designs. It was not in the module, which was verified two weeks later | 2.6, 2.7, 3.3 | [P] |
| Undated Meta page, read in December 2026 | Meta's developer guide for split tests tells advertisers to set the confidence level before creating the test, and to agree the attribution model with their team first | 2.7 | [M] |
| Undated Meta page, read in December 2026 | The same guide says that if the attribution model needs reevaluation, the advertiser should contact a Meta representative to run a lift study | 2.6, 2.7 | [M] |
| Undated Meta developer pages, read in December 2026 | Meta lists tools for checking eligibility for, creating and listing A/B tests and Conversion Lift studies through its Ads MCP server (details in 2.7) | 2.7 | [M] |
| 1 October 2022 (ended) | Support for Facebook Attribution measurement tags that use the atdmt.com domain ended; the tags had to be removed from tracking templates on non-Meta properties by 30 September 2022. This is old, but the module does not mention it, so a reader who finds such a tag in an old tracking template should treat it as dead | 2.2 | [M] |
| 17 November 2026 and 13 August 2025 | Practitioners advise testing Meta's attribution changes against lift before moving budget: one says avoid wholesale budget shifts until lift is solid and repeatable (August 2025); another says not to scale any channel past 30% of spend until a test confirms its sales are real, with one holdout every quarter starting with retargeting (November 2026) | 2.6, 3.3 | [P] |

What to do differently: nothing in the account settings has to change because of this table. If you plan a test, use the sample-size and duration figures in 2.7 below as extra planning inputs, labelled as practitioner opinion, next to Meta's own rules.

Sources: F2–F4, F7–F8, F11–F12, F53–F55, F107–F111.

### 2.2 Attribution settings
**Module section:** [10 — Measurement, section 2.2](10-measurement.md) · **What changed:** new page on lead performance goals and value optimisation conditions; small additions on where settings apply

The module already explains windows, the March 2026 redefinition and the default. This section adds only what is missing.

#### Where standard attribution settings apply
Meta's help page says attribution settings can be chosen only for standard attribution, at the ad set level in Ads Manager `[M]`. The standard settings it supports today are for website and in-store conversions `[M]`. The page also warns that some campaign types do not offer every attribution setting, so an option you saw on one campaign may be missing on another `[M]`. Results cannot be compared in the campaign overview table across ad sets that use different attribution models; to compare them accurately, use the compare attribution settings feature, which the module describes in 2.5 `[M]`.

The page says Meta currently supports the standard and incremental attribution models for ad sets `[M]`. The module (2.2 and 2.6) names three models, standard, incremental and custom, and has seen custom under advanced options in Ads Manager. The two statements are not reconciled: either the custom model is a reporting-only choice in the compare view or the Help page is shorter than the product. Check the ad set itself before relying on either list.

Meta also tells advertisers to choose attribution models and settings that match their business's own measurement practices `[M]`. In plain terms: pick the setting your finance or reporting team already uses, so that two reports are not on different bases, then judge it with a lift test, not with the setting.

#### Lead ad performance goals (new page)
A **performance goal** is what the ad set tries to get more of. For lead ads, Meta's help page says the goal is chosen in the Conversion section at ad set level in Ads Manager `[M]`.

| Goal or setting | What it does | Condition |
|---|---|---|
| Maximise number of qualified leads | Targets people likely to convert after sharing contact information, to improve lead quality rather than count `[M]` | Requires a Conversions API connection for CRM (customer relationship management) integration, so that Meta learns which leads your team later judged qualified; works with both website forms and instant forms `[M]` |
| Messaging lead goal | Meta is introducing it gradually, so it may not be available to every advertiser yet `[M]` | Availability varies by account |
| Instant forms with Meta as the source | Set "Leads follow-up events" to Leads with WhatsApp conversations `[M]` | Only for this combination |

Why this matters for measurement: a qualified-lead goal changes what counts as a result. The ad set optimises toward leads your own system marked as good, so a cost per result under this goal is not comparable with a cost per result under the plain lead goal `[I]`.

#### Value optimisation settings (same page)
The same page lists the conditions for value optimisation, which optimises for the amount of purchase value rather than the number of purchases. It needs at least 5 unique values per event and 100 or more conversions in the past 14 days; the event value and currency must be set, using the Meta Pixel and Conversions API `[M]`. Meta advises running such campaigns for at least 3 weeks, aiming for 50 or more conversions per week, with peak performance typically reached after about two weeks; budgets should cover at least 50 conversions per week, and Events Manager should show strong signal coverage for the event being optimised `[M]`. Meta says to evaluate value optimisation results with a measurement method such as an A/B test or a conversion lift study `[M]`. These are rules for value optimisation, not for lift tests (see 2.7).

Sources: F10, F13–F20, F37, F85, F302–F312.

### 2.6 Incremental attribution
**Module section:** [10 — Measurement, section 2.6](10-measurement.md) · **What changed:** more evidence and some new field details; one claim from Meta's research is second-hand and unreconciled

The module already says what incremental attribution is, how it differs from standard counts and which facts are missing. This section adds the new field details, the break-even arithmetic practitioners use and the points where new sources disagree with the module.

#### Metric definitions Meta publishes for incremental results
Meta's help page for lift results lists field names that appear in exported results `[M]`. The module covers most; these additions complete the set.

| Field | Meaning | Worked check (our numbers) `[I]` |
|---|---|---|
| `conversions_incremental` | Test-group conversions minus control-group conversions, adjusted for the difference in population size. In exported results it comes with a range shown as a confidence interval `[M]` | Test group 5,400, control scaled to 4,500: 900 |
| `conversions_incremental_lower` | The lower bound of the 90% credible interval for incremental conversions `[M]` | If the interval is 480 to 1,320, the lower bound is 480 |
| `conversions_incremental_share` | `conversions_incremental` divided by `conversions_exposed` `[M]` | 900 divided by 5,400 exposed conversions = 16.7% |
| `conversions_CPiC` | Cost per incremental conversion: spend on the test's ads divided by estimated incremental conversions `[M]` | USD 45,000 divided by 900 = USD 50 |
| `sales_ROAS` | Estimated incremental sales divided by the amount spent on the test's ads `[M]` | USD 72,000 divided by USD 45,000 = 1.60 |
| `amount_spent` | Total money spent on ads measured in the test cell, shown in US dollars `[M]` | Compare with your account currency before dividing |

Meta stresses that the cost per incremental conversion is an estimate, because it divides the ad spend by an estimated number of incremental conversions `[M]`. Meta says the **cost per conversion lift** (the cost of each conversion the ads added, which Meta's field list calls cost per incremental conversion) can be compared with your average revenue or lifetime value to judge whether the return is positive `[M]`. Meta defines **conversion lift percentage** (**lift percentage**) as incremental conversions divided by the estimated conversions without the ads `[M]`; with 900 incremental conversions and 4,500 estimated without ads, that is 20% `[I]`.

#### Meta's research claims about last-click under-valuation
Two figures circulate, and they come from different studies, so both are given with their source. A later Meta white paper, as reported by the trade site PPC Land, puts the under-valuation at 31% at the median `[P]`. A November 2026 agency article repeats the 31% as "last-click" under-valuation; the module records the white paper's baseline as rules-based attribution. The module's wording matches the original report, so treat the agency's label as a loose paraphrase until the paper itself is read `[P]`.

The same agency article says Meta reported a 46% average lift in performance across 37 Conversion Lift studies run in 2024 for campaigns using Incremental Attribution, again as reported by PPC Land `[P]`. This conflicts with the module's statement that no Meta measurement of incremental attribution is published. It is second-hand, the meaning of "46% lift in performance" is not defined and no Meta page was read that shows it, so do not use it as evidence that the model works.

#### Break-even arithmetic for incrementality
The module gives break-even ROAS = 1 divided by gross margin. A practitioner extends this to the share of reported conversions that must be incremental for a campaign to break even `[P]`:

required incremental share = 1 ÷ (reported ROAS × gross margin) `[I]`

(the source words it as one divided by reported ROAS, times gross margin; its own figures fit the formula above). Worked example at a 50% margin, the margin the source uses: reported ROAS 3 gives 1 ÷ (3 × 0.5) = 0.67, so two thirds of the credited sales must be incremental; ROAS 4 gives one half; ROAS 6 gives one third `[P]`. For incremental ROAS the source adds that anything above 1 ÷ gross margin is profitable on first purchase, which is 2 at a 50% margin `[P]`. These are the author's rules, not Meta's. They match the module's worked lift example (incremental ROAS 1.60 against break-even 2.22 at 45% margin).

Sources: F27–F37, F42–F45, F83–F84, F100, F293.

### 2.7 Experiments
**Module section:** [10 — Measurement, section 2.7](10-measurement.md) · **What changed:** new tools and API rules, new A/B and split-test conditions, and new practitioner planning figures

The module explains Conversion Lift, A/B tests, Brand Lift and holdouts. This section adds what Meta's newer developer and Help pages say and what practitioners now recommend.

#### Terms
A **split test** is Meta's developer-documentation name for a controlled comparison of two or more strategies, each shown to a separate part of the audience; the Help Centre calls the same idea an A/B test. Meta says a split test can compare strategies at campaign level, among other levels `[M]`.

#### The Ads MCP server experiment tools (new)
Meta's developer pages list tools that an AI assistant or program can call through what the pages call the Ads MCP server, one of Meta's "ads AI connectors" `[M]`. Four relate to experiments:

| Tool | What it does |
|---|---|
| `ads_experiment_check_eligibility` | Confirms that an ad account or entities (campaigns, ad sets, ads) are eligible for A/B testing; Meta says to run it before creating a test `[M]` |
| `ads_experiment_abtest_create_test` | Creates an A/B test by defining its test cells `[M]` |
| `ads_experiment_lift_create_test` | Creates a conversion lift study on an ad account `[M]` |
| `ads_experiment_list_tests` | Lists studies on an ad account, optionally filtered by ad entity or study type `[M]` |

The pages read do not say how these tools relate to the Experiments page in Ads Manager, so treat them as a second route to the same kinds of test, not as a different test type `[I]`.

#### Rules for setting up a split test (developer guide)
These rules are new to the module or add detail to its rules `[M]`.
1. Define your KPIs (key performance indicators, the numbers that decide the winner) with your marketing partner or internal team before creating the test.
2. Set the confidence level before creating the test, because larger reach, longer schedules or higher budgets tend to give more significant results.
3. Agree on the attribution model with your team before starting, so everyone reads the result on the same basis.
4. Test one variable only, so that the cause of a difference can be identified. If two ad sets differ in both delivery optimisation and placements, the cause of a performance difference cannot be determined.
5. Do not judge a test whose groups have uneven sizes or very different audience sizes; when you test volume metrics, scale the results and audience sizes so the groups are comparable.
6. Custom budgets are allowed, including testing different budgets against each other, but budget directly affects the reach of each group, so a budget test changes both at once.
7. If the attribution model needs reevaluation, contact a Meta representative to run a lift study.

Limits already in the module (100 concurrent studies, 150 cells, 100 ad entities per cell) are confirmed `[M]`.

#### Creative Test request rules (new detail)
A **Creative Test** is a split test that compares creatives across 2 to 7 treatment cells `[M]`. The API request must follow these rules `[M]`:

| Field | Rule |
|---|---|
| `type` | Must be `SPLIT_TEST_V2` |
| `creative_test_config` | Must be included to opt in; it sets the budget through either `daily_budget` or `lifetime_budget_percentage` |
| Cell treatment percentage | An integer per cell; all cells together add up to 100. Worked example: four creatives at 25 each is valid; 30, 30, 30, 30 is not, because it sums to 120 `[I]` |
| Ads per cell | Exactly one ad ID, so one creative variant per cell |
| `cooldown_start_time` | Must equal `start_time`, as Unix timestamps in seconds |
| `observation_end_time` | Must equal `end_time`, as Unix timestamps in seconds |

The module says `cooldown_start_time` is deprecated for Conversion Lift; for a Creative Test it is required to equal the start time. The two statements are about different test types and do not conflict.

#### A/B tests in Ads Manager: what is new
- An A/B test can be created in Meta Ads Manager or in the Experiments tool `[M]`.
- If you duplicate an existing campaign to create the test, its ad budget is duplicated too; use the same budget for both versions so the comparison is fair, or change budgets at the ad set level `[M]`. Example: duplicating a USD 100 a day campaign gives two versions at USD 100 each, so total spend doubles unless you lower one `[I]`.
- Meta says informal testing, such as manually turning ad sets or campaigns on and off, can lead to inefficient delivery and unreliable results and does not recommend it `[M]`.
- Audiences are randomised and split so that no person sees more than one version `[M]`.

#### Lift tests: what is new
- Brand Lift and Conversion Lift support multi-version testing only for clients with a Meta account representative `[M]`.
- Some Conversion Lift and Brand Lift tests may show spend minimums or recommended spend amounts when you create the test `[M]`. Meta gives minimum requirements for reliable Brand Lift results but not the figures in the passage read `[M]`.
- Meta's help page lists several test types with their own requirements, among them a minimum of USD 120,000 of ad spend over the last 90 days and at least one high-quality conversions data source such as the Conversions API; the passage does not say which test type each applies to, so check the screen `[M]`.

#### Practitioner planning figures (opinion, not Meta rules)
**Sample size.** A practitioner calculates, for 95% confidence and 80% power (the chance of detecting a real effect of the assumed size), how many purchases the control group needs `[P]`: about 1,650 to detect a 10% lift, about 430 for 20%, about 200 for 30% and about 80 for 50%. The test group needs about 520 purchases to detect a 20% lift, because it converts higher than the control group `[P]`; as a check, 430 × 1.2 = 516 `[I]`. At the $33.80 median Meta cost per purchase of the author's 19-brand benchmark, 520 purchases cost about 520 × 33.80 = USD 17,576, which the author rounds to about USD 17,500 of spend in the test cell `[P]`.

What this means: the smaller the lift you hope to detect, the more purchases you need, roughly four times as many to halve the lift (1,650 against 430 is 3.8 times `[I]`). It also shows why the module's small worked example, with 50 control purchases, could not read a 20% lift `[I]`.

**Duration.** Run an incrementality test for at least 14 days, then add the typical days to purchase `[P]`. The same author sets a six-week ceiling, because longer tests let audiences and creative drift `[P]`. Meta's A/B test guidance says tests run 1 to 30 days in Ads Manager, with at least 7 days recommended for reliable results `[M]`; that limit is for A/B tests, not lift tests. An agency recommends at least 2–4 weeks for a Conversion Lift test `[P]`. Meta's value-optimisation page, which is not about lift tests, recommends at least three weeks for a first test with 50 or more conversions a week (100 or more for predicted lifetime value) `[M]`. A Meta page that gives a lift duration was not found.

**Holdout size.** 10% to 20% of the audience in the control group, which sees nothing from the tested campaign `[P]`. One author says larger holdouts give a stronger signal, another that the control group stays at 10% to 20% while budget and creative are locked for the full window `[P]`. For a geo holdout (a region-based test) one author holds out 15% to 25% of national orders, keeps the channel off four weeks, then watches two more weeks for lagged orders `[P]`. A retargeting holdout keeps a random 20% of the retargeting audience out for three weeks `[P]`. A brand-search test pauses the branded campaign in matched regions for two to three weeks and compares total shop orders and organic brand clicks with the rest of the country `[P]`.

**Conditions and hygiene.** Practitioners advise: check event match quality on Conversions API events first, because missing server events shrink both groups' purchase counts `[P]`; avoid significant changes (creative, promotions, budget shifts) once the test is live `[P]`; run the full recommended duration, because ending early weakens confidence `[P]`; use campaigns with enough conversion volume `[P]`. Spend and volume floors: Flighted says $50K+ monthly spend on the tested campaigns and fewer than 100–200 conversions a week often fail to reach significance `[P]`; the Top Growth author says below about $500 a day of Meta spend, user-level lift studies struggle, so small brands should test for larger lifts or run a longer geo holdout `[P]`; a vendor says very small or newly launched campaigns often give unreliable lift estimates `[P]`. If lift is minimal or nonexistent, one author says the spend is often better used elsewhere `[P]`.

Meta's own guide is "as a guide" USD 5,000 and 500 conversions (module 2.7), which is far lower than these practitioner floors. The two do not conflict; they answer different questions: whether a test can run, and whether it will be conclusive `[I]`.

Sources: F2–F4, F53–F68, F69–F76, F78–F82, F85, F158, F286–F292, F294–F298, F94–F98, F101–F106, F107–F115, F336, F337, F309.

### 2.12 Research on measurement
**Module section:** [10 — Measurement, sections 2.12 and 3.4](10-measurement.md) · **What changed:** more evidence; no new Meta-authored research was in this batch

Section 2.12 of the module covers peer-reviewed and Meta-authored research. The new facts for this section are all practitioner or creator studies on whether Meta is incremental, so the explanation below is short and the numbers sit in the evidence and hypotheses tables. Nothing here replaces the module's research findings; these are vendor-selected samples and opinions `[P]`.

#### What the new practitioner studies say, in plain words
1. **Meta tends to be more incremental than click-only reporting shows.** In Haus tests on direct-to-consumer (DTC) brands, Meta generated USD 115 of incremental revenue for every USD 100 of platform-attributed revenue under a 7-day click window `[P]`. This restates the module's "15% under-reports" figure with the underlying ratio. An agency quotes figures pointing the other way for retargeting: retargeting incremental return on ad spend (iROAS, incremental revenue divided by spend) often runs 40–70% below platform-reported figures (agency) `[P]`, and platform ROAS overstates true value by 25–40% (a figure the agency quotes from Measured, no sample or period given) `[P]`. These do not contradict each other if the first is an average over all Meta campaigns and the second concerns retargeting `[I]`.
2. **Part of Meta's effect shows up outside the brand's own web shop.** In Haus tests of multi-channel brands about 32% of Meta's total impact went to non-DTC sales such as Amazon or retail `[P]`. One brand (Fresh Clean Threads) saw a 23% lift in Amazon sales and a 21% lift in DTC sales; counting omnichannel impact raised total iROAS by 14% over DTC-only iROAS `[P]`. A **halo** is a sales effect outside the measured channel; here it is the sales in other channels that Meta advertising appears to cause.
3. **Funnel position changes what the numbers show.** Haus reports that mid-funnel Meta campaigns had 14% lower DTC iROAS but 9% higher post-treatment lift, 70% more non-DTC halo and a 78% new-customer share against 67% for lower-funnel campaigns `[P]`. Upper-funnel campaigns delivered a 138% non-DTC halo for the brands that adopted them `[P]`. The two halo figures (70% and 138%) come from different groupings and are not reconciled. Upper-funnel campaigns received about 6% of budgets in that data `[P]`. Advantage+ showed 51% non-DTC sales lift against 43% for manual, and Advantage+ tended to over-report revenue against manual while mid- and upper-funnel campaigns under-reported lift when measured only by DTC outcomes `[P]`.
4. **Typical incremental return.** A Stella study of 46 DTC brands, quoted by an agency, found most Meta iROAS between 1.84x and 3.18x (study date not given) `[P]`. An agency's DTC benchmarks put cold Meta prospecting typically at 1.5x to 3x ROAS and retargeting often above 5x on platform-reported figures `[P]`; a likely reason retargeting looks so strong on reported figures is that it is credited with sales that would have happened anyway (the argument of 2.1) `[I]`.
5. **Moving spend out of a high-ROAS retargeting campaign raised blended results for one brand.** A home-goods DTC brand's blended MER (marketing efficiency ratio, total revenue divided by total marketing spend) rose from 1.9x to 2.7x in 90 days after spend left a 6x-ROAS retargeting campaign (one brand, author's own agency) `[P]`. The arithmetic: 2.7 ÷ 1.9 = 1.42, a 42% rise `[I]`.
6. **How often to test.** Practitioners disagree on cadence: one holdout every quarter starting with retargeting (agency), quarterly for accounts spending $100K+ a month (agency), and a retest of every major channel every six months or after a big creative or budget shift (agency) `[P]`. Meta gives no cadence.

Why the module's decision rule still holds `[I]`: all of these are samples that chose to test; none of them tells your account what its own lift is. Use them as priors (starting guesses), then run your own holdout.

Sources: F125–F136, F338, F339, F341, F326–F334.

### 2.14 Product category and multi-platform catalog pages (new)
**Module section:** [07 — Catalog and commerce](07-catalog-commerce.md) (no matching section in module 10) · **What changed:** new feature pages; limited link to measurement

These pages belong mainly to the catalog module, whose own update covers them in full. They appear in this batch only because they share keywords with measurement. No page read says that catalog attributes change how conversions are counted or attributed; the link is indirect: a catalog that Meta can read and match supplies the products your conversion events refer to `[I]`. What follows is a short list of the rules a measurement reader may meet, without repeating the catalog module.

#### Page-owned catalog API
A **Page-owned product catalog** is a catalog tied to a Facebook Page. The API for creating one currently has limited functionality and restricted access `[M]`. Only the commerce vertical is supported (it is the default); any other value makes the call fail `[M]`. The `name` field is required `[M]`. The call needs a user access token with permission to manage catalogs and Pages, and calls must include a token with catalog-management and page-metadata permission `[M]`. Without `business_id`, the API creates a catalog only for the Page in the URL; with both `business_id` and `business_metadata` it creates a catalog linked to the business and the Page and shared with the agency `[M]`. If the `agency` parameter is given, both `business_id` and `permitted_tasks` inside it are required; `permitted_tasks` must be 240588526848665 to manage or 2015469438531460 to advertise `[M]`.

#### One catalog across Ads, Instagram and commerce
Meta recommends one catalog for Ads, Instagram and commerce, so that offsite and onsite signals feed the same products `[M]`. If you manage the catalog for sellers alone, keep only one catalog in use `[M]`. Scheduled feed uploads or the Feed API create, delete and update Ads product information; commerce needs more fields than Ads, including google_product_category, inventory and category-specific details such as size, colour and gender `[M]`. Platforms should not override product details that affect both Ads and commerce (price, images, title) without agreement from the catalog-owning seller; agree updates with sellers to avoid inconsistent data `[M]`. If an Ads vendor can provide the commerce details, it should; use the Batch API for commerce details because inventory updates may need to be real-time `[M]`. Set up variants correctly from the start, all under the same group ID `[M]`.

#### Update-only feeds and variants
An update-only feed file must include the ID column; later columns are optional and depend on what you update `[M]`. For a one-time update choose "Update Your Data Feed" then Upload File; for a scheduled supplementary update choose Update Schedule and add the file URL; settings are in Data Sources in Commerce Manager, and for a Shopify feed you add the update feed under Data Feeds or through the Feed API `[M]`. If Shopify updates a field you included in your update feed, that information is overridden `[M]`, so a field you rely on measuring (for example a price) can change under you. For variants, every variant field (size, colour, gender, pattern) must be populated for all variants sharing an `item_group_id`; custom variants can use `additional_variant_attribute`; a parent SKU with an empty colour field used as a product is an incorrect setup; a tee-shirt in 3 sizes and 4 colours is one group of 3 × 4 = 12 variants `[M]` `[I]`.

#### Category pages and feed formats
Meta advises providing all recommended attributes for Baby & Kids, Health & Beauty, Clothing and Accessories, and Jewellery and Watches, saying they improve the buyer experience; for Electronics, attributes listed as recommended are optional `[M]`. The Home Decor & Furniture category covers home goods, furniture, bedding, large appliances and cleaning supplies `[M]`. Format rules repeat across pages: sizes and lengths are a number plus one unit (mm, cm, m, in or ft); weights a number plus one unit (mg, g, kg, oz or lb); storage and memory a number plus KB, MB, GB or TB; speeds Hz, KHz, MHz or GHz; digital zoom a plain number (20X is rejected); resolution a bare number (1080p counts as 2 MP, UHD or 4K as 8 MP); list-type values in one field are quoted and comma-separated; yes/no fields such as `is_assembly_required` take yes or no `[M]`. Some page examples contradict their own type rows (for example `release_date` must be MM-DD-YYYY although a sample reads 9/19/2019; TV `screen_size` is typed integer but samples show units), so check feed validation messages `[M]`. Metadata tags in feeds are optional; they let Meta attribute a catalog to your app and are not needed after the first upload `[M]`.

Sources: F1, F139–F157, F159–F165, F264–F285, F186–F216, F271–F277.

## Practitioner evidence on these changes

#### Attribution settings
Practitioner evidence for 2.2 is thin in this batch: one agency article gives a view on what to do with Meta's attribution changes.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Haus (vendor), 13 August 2025 | Advises continuing to test Meta attribution changes and avoiding wholesale budget shifts until lift is solid and repeatable | Opinion; article on Meta incremental attribution | Agrees with Meta's advice to evaluate with a measurement method; Meta gives no budget rule |

Sources: F11.

#### Incremental attribution
Practitioners add few measured results that bear on the model; they add break-even rules and a single-brand case.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Haus (vendor), 13 August 2025 | Javvy Coffee: a top-of-funnel Meta campaign was over 13 times more incremental than the brand's bottom-of-funnel efforts | One brand; period not stated; vendor | Meta says only that the model may drive more incremental conversions; this is a campaign-level comparison, not a test of the model |
| Haus (vendor), 13 August 2025 | Early tests of the Incremental Attribution setting beat standard settings 43% of the time | Early tests; sample and period not stated; the module has the later, revised figures | Part supports the module: the module's later table shows the result reversed over time |
| Top Growth Marketing (agency), 17 November 2026 | Last-click under-values Meta by 31% at the median, quoted from Meta's white paper as reported by PPC Land | Second-hand quote | The 31% (white paper) is Meta-authored |
| Top Growth Marketing (agency), 17 November 2026 | Required incremental share = 1 ÷ (reported ROAS × margin): 67% at 3x ROAS, 50% at 4x, 33% at 6x with a 50% margin; incremental ROAS above 2 is profitable at 50% margin | Author's rules | Not Meta guidance; consistent with the module's break-even ROAS |
| Top Growth Marketing (agency), 17 November 2026 | Meta reported 46% average lift across 37 Conversion Lift studies in 2024 for campaigns using Incremental Attribution | Second-hand, via PPC Land; metric undefined | Contradicts the module's "no measurement published"; unverified |

Sources: F40–F45, F100.

#### Experiments
Practitioners add sample-size, duration and holdout figures, plus vendor-run Meta experiments. All are opinion or vendor-selected samples.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Top Growth Marketing (agency), 17 November 2026 | Control group needs about 1,650 purchases for a 10% lift, 430 for 20%, 200 for 30%, 80 for 50%; test group about 520 for 20%; about USD 17,500 of test-cell spend at a USD 33.80 cost per purchase | 95% confidence, 80% power; DTC brands; 19-brand benchmark | Meta gives only a feasibility guide; the module's small example fits |
| Top Growth Marketing, 17 November 2026 | Minimum 14 days plus days to purchase, ceiling six weeks | DTC brands; opinion | Meta gives no lift duration; A/B tests run 1–30 days, 7 recommended |
| Top Growth Marketing, 17 November 2026 | Holdouts: 10–20% user-level; 15–25% of national orders geo for 4 weeks plus 2; retargeting 20% for 3 weeks; brand search paused 2–3 weeks in matched regions | DTC brands; own method; the retargeting holdout is the author's own test | Not Meta guidance; the retargeting design agrees with the module's cell design (2.7) |
| Top Growth Marketing, 17 November 2026 | Below about USD 500 a day, user-level lift studies struggle; test larger lifts or run longer geo holdouts | Small DTC brands | Not Meta guidance |
| Top Growth Marketing, 17 November 2026 | Check event match quality on Conversions API events before a Conversion Lift test | Opinion | Agrees with Meta's Event Match Quality requirement (module 2.7) |
| Flighted (agency), 4 December 2026 | USD 50K+ monthly spend; 2–4 week windows; fewer than 100–200 conversions a week often miss significance; holdout 10–20%; avoid significant changes once live | Ecommerce and B2B SaaS; no sample given | Duration and size are not Meta rules |
| Triple Whale (vendor), 18 February 2026 | 10–20% holdout, larger gives stronger signal; avoid major creative, promotion or budget changes; run the full duration; use campaigns with enough volume; small or new campaigns often unreliable; if lift is minimal, spend may be better deployed elsewhere | No own test data given | Agrees with the module's mistakes list; holdout size is opinion |
| Haus (vendor), 13 August 2025 | 640 Meta experiments; average lift about 19% on the primary KPI; Meta held 77 of the top 100 highest-lift experiments across channels; in 96% of account-wide Meta studies significant lift was detected by the midpoint | Haus platform; brands that chose to test; period not stated | The module already has the first three; the 96% midpoint figure is new. It suggests most account-wide studies show significant lift by the halfway point, which does not make stopping at the midpoint safe `[I]` |
| Haus, 13 August 2025 | Head-to-head: manual averaged 32% post-treatment lift against 17% for Advantage+; Advantage+ iROAS was 12% lower with 18% lower daily spend; Advantage+ beat manual 42% of the time | Head-to-head tests; period not stated | The module has the 12% and 18%; 42% is consistent with its "58% of brands higher iROAS on manual" (100 − 42 = 58) `[I]` |
| Haus, 13 August 2025 | Moving from a focused approach to a 50/50 split of manual and Advantage+ saw an 18% fall in iROAS; the author recommends concentrating spend on the best-performing type; Advantage+ is about 39% of spend in typical large portfolios and nearly all large advertisers adopted it by 2024; mid-funnel testing frequency rose 121% | Haus customer data | The 18% matches the module; the rest is new context |

Sources: F90–F98, F99, F101–F115, F326–F333, F336–F337, F342–F343.

#### Research on measurement
Vendor and agency studies; each is a selected sample.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Haus (vendor), 13 August 2025 | USD 115 incremental revenue per USD 100 of 7-day-click DTC revenue | DTC brands; 7-day click; period not stated | Agrees with module 3.3 (15% under-report) |
| Haus, 13 August 2025 | About 32% of Meta's total impact went to non-DTC sales in multi-channel brands | Brands with Amazon and retail; period not stated | Meta pages do not describe halo; new |
| Haus, 13 August 2025 | Mid-funnel: 14% lower DTC iROAS, 9% higher post-treatment lift, 70% more non-DTC halo, 78% new customers vs 67%; upper-funnel: 138% non-DTC halo and about 6% of budgets; Advantage+ 51% non-DTC lift vs 43% manual; mid-funnel testing up 121% | Customer campaigns; funnel stage grouping | Module has the 14% only; rest new |
| Haus, 13 August 2025 | Fresh Clean Threads: 23% Amazon lift, 21% DTC lift, total iROAS up 14% with omnichannel; Mejuri: upper-funnel tactics drove 11% of new revenue in the test | Single brands; period not stated | Single cases |
| Haus, 13 August 2025 | Advantage+ over-reports revenue; mid- and upper-funnel under-report when only DTC outcomes are counted | Campaign data | Module 3.3 has Advantage+ over-report by 12 percentage points |
| Top Growth Marketing (agency), 17 November 2026 | Cold prospecting 1.5x–3x ROAS and retargeting often over 5x; one home-goods brand's MER rose 1.9x to 2.7x in 90 days after moving spend out of a 6x-ROAS retargeting campaign | Author's benchmarks; one brand | Not Meta guidance |
| Flighted (agency), 4 December 2026 | Stella study of 46 DTC brands: most Meta iROAS 1.84x–3.18x; retargeting iROAS often 40–70% below platform-reported; platform ROAS overstates value by 25–40% (from Measured); quarterly testing reasonable at $100K+ a month | Quoted figures; no sample or period for two of them | Second-hand |
| Top Growth Marketing, 17 November 2026 | Retest every major channel every six months or after a big creative or budget shift | Opinion | Not Meta guidance |

Sources: F125–F136, F326–F338, F339, F341.

## Field hypotheses (untested)

#### Attribution settings
Claims from a Meta AI answer and a creator video. Treat as hypotheses.
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Meta AI assistant, November 2026 [A] | On Sales campaigns with a website conversion location, standard attribution and the goal of maximising conversions, "Show more settings", then "Conversion count", lets you choose First conversion or All conversions for delivery | Open a new ad set with those settings and look for the control | No Meta page read gives this path; the module records the same distinction only as an AI answer |
| Meta AI assistant [A] | Ads Manager reports All conversions by default, and it suits cases where every purchase matters equally; reported counts can still rise until the attribution window ends | Compare the same day's count at day 1 and day 8 | The rise inside the window matches the logic of windows; the default is not on a Meta page read |
| Meta AI assistant [A] | Incremental results can be viewed next to a standard model with Compare attribution models in Ads Manager | Open the compare dialog and look under advanced options | Consistent with the module's description of the dialog |
| Creator video, with account data [S] | Meta 7-day click attribution under-reports performance by 15% to 20% across most ad accounts | Compare 7-day click with a lift test on the same campaign | Agrees in direction with one vendor's 15% figure in the module; no Meta page says it |

Sources: F21–F24, F39, F316–F317.

#### Incremental attribution
Claims from creator videos [S]. The first six come from one video on a $200K a month account, whose title says it turned the setting off.
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator test [S] | Incremental attribution looked poor in week one and improved in weeks two and three | Run it for at least three weeks before judging | Matches the module's note that a vendor's tests reversed between periods; no Meta page read gives a learning period for the model |
| Creator account data [S] | Incremental attribution ROAS in Ads Manager often lands around 90% of 7-day click ROAS | Compare the two columns in the compare dialog | Not on a Meta page; plausible only if the model credits most conversions |
| Creator opinion [S] | 1-day click is more conservative than incremental attribution because it credits only clicks within 24 hours | Compare counts for the same ad set | Follows from the windows in 2.2; no Meta page compares them |
| Creator test [S] | Under cost controls the incremental model adjusted bids worse than 1-day or 7-day click | Run the same bid cap on two ad sets with different models | The module notes Meta lists no bid controls for the model in an AI answer only |
| Creator opinion [S] | The model counts view-based and engaged conversions as incremental although they would have happened anyway | Check against a holdout | Meta says it predicts causation; the creator disagrees with the prediction |
| Creator test, apparel brand with AOV over $100 [S] | Average 1-day click ROAS was very close to the Conversion Lift test result | Run a lift test and compare with 1-day click | A single case; Meta makes no such claim |
| Creator account data, app trials [S] | SKAdNetwork under-reports Meta app trials by 40% or more against incremental uplift in product analytics; another video says 10% to 20% against internal analytics even with Meta AI modelling | Compare SKAdNetwork counts with your own product analytics | The two creator figures differ and no Meta page gives either; see 09-app |
| Creator's own test [S] | A 74% increase in Meta spend gave a 5.67% daily gross sales lift and an incremental ROI of 0.88 (unprofitable); the p-value was 22.27%, read as likely noise; correlation between spend and daily sales was 0.762, which the creator calls weak | Repeat with a holdout, not a time series | A time-series method. A correlation of 0.762 is not obviously weak, so the creator's reading is questionable and the conclusion should rest on the p-value `[I]` |

Sources: F46–F52, F124, F345, F355–F356.

#### Experiments
Claims from creator videos [S] and Meta AI [A].
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Meta AI assistant [A] | Conversion Lift cannot hold out a separate retargeting audience the advertiser picks, nor only the retargeting part of a broad campaign; it randomly splits the campaign's own intended audience | Create a lift test on a broad campaign and look for a retargeting exclusion option | Not on a Meta page read; consistent with the module's design of a retargeting-only campaign as its own cell |
| Meta AI assistant [A] | Self-serve Conversion Lift needs a campaign started in the past year with about $5,000+ spend and 500+ conversions, prorated over 90 days | Open Experiments | Matches the module (Meta says "as a guide") |
| Creator video, quoting Meta [S] | In-platform Conversion Lift needs no manual data clean-up or data scientist, results take 1 to 2 weeks to post-process and the test is free to run once conversion volume requirements are met | Create a test and note the date results post | Meta says creation costs nothing; the processing time is not on a Meta page read |
| Creator video [S] | In-platform lift splits individual users, not regions, using a difference-in-difference method, and cannot measure cross-channel or off-platform effects | Check the method description in the study | Splitting by user matches Meta; the method name is the creator's |
| Creator video [S] | Geo-lift tests need higher investment, run 4 to 8 weeks and require third-party software or data science; Meta's in-platform geo-lift needs high conversion volume before access | Cost a geo test against a lift test | The module (2.8) treats geo tests separately |
| Creator video [S] | Difference-in-difference experiments fail when iOS tracking limits attribution or when test and control have selection bias | Check balance of the two groups | Random assignment is meant to prevent selection bias; the iOS point is not on a Meta page |
| Creator video [S] | Geo-lift is needed for non-conversion campaigns, YouTube ads, or products with average order values over $1,000–$5,000 | Compare with your objective | Partly contradicted: Meta's Brand Lift page says Brand Lift measures non-conversion goals such as ad recall and awareness, so geo-lift is not required for them; the creator prefers geo-lift for cross-channel media such as YouTube or high-priced products, which is his view, not Meta's |
| Creator video [S] | Full media mix modelling needs over $50 million in annual revenue and 5+ years of data | Compare with module 2.9 | Not a Meta statement |
| Creator video [S] | A 30-day Shopify daily-data model assumes no seasonality, promotions or website changes | Check your own calendar | Applies to the creator's time-series model, not to lift tests |

Sources: F86–F89, F116–F123, F353–F354.

#### Research on measurement
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video, Mejuri case [S] | Incrementality testing found upper-funnel Meta campaigns drove a nearly 13% lift in new customer revenue despite weak in-platform reads, and doubled incremental return on ad spend from those campaigns | Run a holdout on an upper-funnel campaign and compare with in-platform results | Not a Meta statement; the Haus tests in the evidence table give a related single-brand figure for the same brand (11%), measured differently |
| Creator video [S] | Meta credits the remarketing campaign where the purchase completed, even if a cold campaign acquired the user | Compare attributed results with and without the remarketing ad set | Consistent with the module's description of last-touch credit within windows; Meta's pages do not state the rule in these words |

Sources: F137–F138, F344.

## What is still not known

- Which campaign types lack which attribution settings: Meta's page says "some" without a list.
- Whether the custom model is an ad-set setting or a reporting-only choice; the Help page names only standard and incremental.
- No Meta page read defines "first conversion" or "all conversions"; only AI answers do.

- Whether Meta's reported 46% figure for Incremental Attribution studies exists in a Meta document, and what it measures.
- Whether the 31% median is against last-click or rules-based attribution.
- Two creator figures for SKAdNetwork under-reporting (40% or more, and 10% to 20%) are not reconciled.

- Which test type each requirement in Meta's help table (USD 120,000 over 90 days; high-quality conversions source) applies to.
- The minimum requirements for reliable Brand Lift results; the passage read does not give the figures.
- No Meta page read gives a required duration for Conversion Lift; only practitioners and AI answers do.
- How the Ads MCP experiment tools relate to Ads Manager's Experiments page.
- Whether Meta's in-platform geo-lift exists as the creator describes; no Meta page was read.

- The sample, period and method of the Stella 46-brand study and of the Measured 25–40% figure; the agency quotes them without detail.
- Whether the 70% (mid-funnel) and 138% (upper-funnel) non-DTC halo figures use the same baseline.

- Whether any catalog attribute or feed setting changes attribution or lift results: no page read says so.
- The page-owned catalog API's access conditions: "restricted access" is not defined.
- Whether `release_date` and TV `screen_size` follow the stated type or the sample values; the pages disagree with their own examples.

## Open questions from the module, now answered

Checked on 2026-12-05: open questions listed in [10-measurement](10-measurement.md) that a platform page read for this knowledge base does answer, fully or in part.

- **Open question:** The module said it was unclear whether Event Match Quality must be above 5 or at least 5 for Conversion Lift. A platform page states self-serve Conversion Lift needs the Conversions API with at least one event with an EMQ score above 5, or a low-funnel or mobile app install event from a supported data source [M] ([source](https://www.facebook.com/business/help/221353413010930)). Access route, duration and the other thresholds are still not known.

## Check yourself

1. A Help page says attribution settings can be chosen in Ads Manager. For which attribution model, and at which level?
   **Answer:** Only for standard attribution, at the ad set level. Some campaign types do not offer every setting.
2. How do you calculate cost per conversion lift, and why is it only an estimate?
   **Answer:** Spend on the test's ads divided by estimated incremental conversions (for example USD 45,000 ÷ 900 = USD 50). It is an estimate because the number of incremental conversions is itself estimated.
3. A campaign shows reported ROAS 4 at a 50% gross margin. What share of its credited conversions must be incremental to break even?
   **Answer:** 1 ÷ (4 × 0.5) = one half. This is a practitioner rule, not Meta guidance.
4. A Creative Test has four cells. Is a treatment split of 30, 30, 30, 30 valid?
   **Answer:** No. The cell percentages must be integers that add up to 100, and this sums to 120; four cells of 25 each is valid.
5. Why do practitioners need far more purchases to detect a 10% lift than a 20% lift?
   **Answer:** A smaller lift is harder to separate from chance: at 95% confidence and 80% power the control group needs about 1,650 purchases for 10% against about 430 for 20%, roughly four times as many.
6. Why should you not use the claim of a 46% average lift across 37 Conversion Lift studies as evidence that incremental attribution works?
   **Answer:** It is second-hand (reported by PPC Land through an agency), "46% lift in performance" is not defined, and no Meta page was read that shows it.

## Connects to

- [10 — Measurement](10-measurement.md): the module this supplement updates
- [07 — Catalog and commerce](07-catalog-commerce.md): the module that covers the new catalog pages in section 2.14
