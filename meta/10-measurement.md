# 10 — Measurement: attribution, incrementality and why the numbers disagree

Verified on: 2026-11-30 · Updated on: 2026-12-05 from later platform pages (sections 2.2, 2.6, 2.7, 2.12, 2.14, 3.1 to 3.3, 4.1, 4.2, 5, 6 and 7; what changed is in section 8) · Corrected on: 2026-12-16 from Meta Help, developer and GeoLift pages (sections 2.3, 2.4, 2.6, 2.7, 2.8, 2.13, 3.3, 4.2 and 5; see section 8) and from Robyn's documents and code (sections 2.9, 4.1 and 5; see section 8) · Tags: see [README](README.md#evidence-tags)

**Where this sits:** This module follows [02-signals](02-signals.md). Signals decide which conversions Meta can see; this module decides which of those conversions are credited to the ads, how the credit is reported, and how to find out whether the ads actually caused anything. Every later decision about budget, structure and creative rests on the numbers it explains.
**Read first:** [00-foundations](00-foundations.md) (metrics such as results, cost per result, ROAS), [01-system-model](01-system-model.md) (the learning phase and why the system optimises towards a goal), [02-signals](02-signals.md) (Pixel, Conversions API, Event Match Quality, deduplication).
**After this you can:**
- Say what an attribution setting counts, work out which of a customer's purchases each setting would credit to an ad, and explain why changing the setting changes the numbers without changing a single sale.
- Explain why "the person saw the ad before buying" is not evidence that the ad caused the purchase, and name the three ways to get closer to evidence of cause: an experiment, a geographic test and a marketing mix model.
- Read a Conversion Lift or A/B test result, calculate incremental conversions, lift and cost per incremental conversion from raw group counts, and recognise a result that is too small to trust.
- Explain, cause by cause, why Ads Manager, Shopify and Google Analytics report different purchase counts, and which gaps are normal.
- Judge a campaign with blended numbers (MER, new-customer acquisition cost, contribution margin) that do not depend on any one platform's credit-taking.

## 1. The idea in plain words

A shop owner opens Ads Manager on Monday morning and sees that the ads produced a good number of purchases at a cost she is happy with. In her shop dashboard the same week shows fewer purchases from Facebook. In her analytics tool the number is different again. She asks the obvious question: which one is right?

None of them is wrong, and none of them answers the question she really cares about. Each tool is counting something slightly different. Ads Manager counts a purchase if the buyer clicked or looked at an ad within a chosen number of days before buying. The shop dashboard counts a purchase for Facebook only if the buyer arrived by a tracked link. The analytics tool credits whichever visit came last. Each rule is reasonable, and each gives a different total.

Under all of this sits a harder problem. A person who was going to buy anyway may also have seen an ad. Counting that purchase as "caused by the ad" feels natural, but the ad may have changed nothing. The only way to know what the ads added is to compare what happened with the ads to what would have happened without them. Nobody can watch both worlds for the same person, so measurement has to build the second world another way: by hiding the ads from a randomly chosen group of people, by hiding them from some cities, or by studying how sales moved when spending moved over a long period.

This module teaches both layers. The first layer is the counting rules: what each setting counts, when a purchase is reported and why recent days keep changing. The second layer is the causal question: how experiments work, how to read their results without fooling yourself, and what the research literature says about how badly shortcuts can mislead. The last part shows how to judge an account with numbers that count each sale once, whichever tool claims it.

### Key terms used in this module

Each term is given in plain words first, then precisely. Terms defined in earlier modules (result, cost per result, ROAS, Pixel, Conversions API, Event Match Quality, learning phase) are used without being defined again.

**Counting conversions to ads**

- [**Attribution**](14-glossary.md#attribution): in plain words, deciding which ad gets the credit for a conversion. Precisely, the set of rules that links a conversion (such as a purchase) to an earlier ad interaction by a person, so that the conversion is counted as a result of the ad `[M]`.
- [**Attribution setting**](14-glossary.md#attribution-setting) (the options at ad set level are called attribution windows): in plain words, the rule you pick for how long after which kind of ad contact a purchase still counts. Precisely, an ad set's attribution setting tells Meta which conversions to count and optimise for, by how long after which kind of interaction they happened `[M]`. Meta lists click-through 1-day or 7-day, view-through 1-day and engage-through 1-day as the options (as of November 2026) `[M]`.
- [**Attribution window**](14-glossary.md#attribution-window): in plain words, the number of days a purchase can come after the ad contact and still be credited. Precisely, the time limit that goes with each kind of interaction, for example 7 days after a click or 1 day after an impression `[M]`.
- [**Click-through attribution**](14-glossary.md#click-through): credits a conversion that follows a click. Precisely, since Meta's change announced on 3 March 2026 it counts only **link clicks** (clicks that take the person to the destination) for website and in-store conversions, within 1 or 7 days `[M]`.
- [**View-through attribution**](14-glossary.md#view-through): credits a conversion that follows seeing the ad without clicking. Precisely, it counts conversions within 1 day after an impression `[M]`.
- [**Engage-through attribution**](14-glossary.md#engage-through): credits a conversion that follows a non-link interaction. Precisely, it counts conversions within 1 day after a like, share, save, comment or other non-link click, and for video ads also after a played video (at least 5 seconds, or 97% of a video shorter than 5 seconds). It is the new name, from March 2026, for what was called "engaged-view" `[M]`.
- [**Attribution model**](14-glossary.md#attribution-model): in plain words, which style of credit-giving is used. Precisely, an ad set can use a standard model (credit by the chosen windows), an incremental model (credit by Meta's prediction of what the ad caused) or a custom model (credit from a connected partner's analytics data) `[M]`.
- [**Modelled conversion**](14-glossary.md#modelled-conversion): in plain words, a conversion Meta could not see directly and estimates instead. Precisely, Meta says modelled (estimated) metrics come from statistical modelling of activity that is hard to count, used where event data is missing or incomplete; they do not include conversions Meta can count directly `[M]`.

**Causing, not just following**

- [**Incrementality**](14-glossary.md#incrementality): in plain words, how much extra happened because of the ads. Precisely, the conversions that would not have happened without the ads; an incremental conversion is one caused by the ad `[M]`.
- [**Lift**](14-glossary.md#lift): in plain words, the percentage boost the ads gave. Precisely, in Meta's Conversion Lift, incremental conversions divided by the estimated conversions that would have happened without ads, among the people reached `[M]`. The exact formula is in 2.7.
- [**Test group and control group**](14-glossary.md#control-group): in plain words, the people who may see the ads and a matched set who may not. Precisely, in a lift test the test group is eligible to see the ads and the control group (also called the **holdout**) is not; the difference in outcomes is the incremental effect `[M]`.
- [**Holdout**](14-glossary.md#holdout): the part of the audience, or the set of regions, deliberately kept from seeing the ads so that it can serve as the comparison `[M]`.
- [**Randomised experiment**](14-glossary.md#randomised-experiment): people (or places) are assigned to test or control by chance, so the two groups are alike on everything except the ads `[M]`; the reasoning for why this works is in 2.1.
- [**Statistical significance**](14-glossary.md#statistical-significance): in plain words, how sure we can be that a gap between two groups is not just luck. Precisely, Meta expresses it as "confidence", the probability that the outcome would repeat; it treats lift results at 90% or higher as reliable and an A/B winner at 65% or higher `[M]`. A **confidence interval** (Meta's Conversion Lift reports a 90% credible interval) is the range of values that the data fits `[M]`.
- [**Conversion Lift**](14-glossary.md#conversion-lift): Meta's randomised experiment in which a control group is withheld from the ads and conversions are compared `[M]`.
- [**A/B test**](14-glossary.md#a-b-test): a Meta experiment that splits the audience into non-overlapping groups, each seeing a different version of one thing (a creative, an audience, a bid approach), and compares cost per result `[M]`.
- [**Incremental attribution**](14-glossary.md#incremental-attribution): an attribution model that uses machine-learning predictions of whether the ad caused the conversion to decide how much credit conversions get, and optimises delivery on that basis `[M]`.
- [**Geo test**](14-glossary.md#geo-test): an experiment that changes advertising in some geographic areas and compares them with areas where nothing changed; **GeoLift** is Meta's open-source tool for this, based on synthetic-control methods `[E]`.
- [**Marketing mix model (MMM)**](14-glossary.md#marketing-mix-model): in plain words, a statistical model that explains total sales from total spend by channel over time. Precisely, it works on aggregated time series, with no user-level data, to estimate each channel's efficiency; Meta's open-source MMM package is **Robyn** `[E]`. Two of its building blocks: **adstock** (the idea that an ad's effect carries over into later weeks) and **saturation** (the idea that each extra unit of spend adds less) `[M]`.
- [**Incrementality factor (IF)**](14-glossary.md#incrementality-factor): the ratio of measured incremental sales to the sales a platform reports. An IF above 1.0 means the platform's number understates the ads' effect, below 1.0 that it overstates it `[P]`.
- [**Cost per conversion lift**](14-glossary.md#cost-per-conversion-lift): the cost of each conversion the ads added, which Meta's field list calls cost per incremental conversion; an estimate, because it divides spend by an estimated number of incremental conversions `[M]` (2.6).
- [**Lift percentage**](14-glossary.md#lift-percentage): incremental conversions divided by the estimated conversions without the ads, for example 900 ÷ 4,500 = 20% `[M]` `[I]` (2.6).
- [**Split test**](14-glossary.md#split-test): Meta's developer-documentation name for a controlled comparison of two or more strategies, each shown to a separate part of the audience; the Help Centre calls the same idea an A/B test `[M]` (2.7).

**Business-level numbers**

- [**MER (marketing efficiency ratio)**](14-glossary.md#mer): in plain words, total revenue divided by total marketing spend, whichever channel got the credit. Precisely, the term is used by practitioners; no Meta page defines it `[P]`. A synonym in some tools is blended ROAS.
- [**CAC (customer acquisition cost)**](14-glossary.md#cac): marketing spend divided by the customers it won; **new-customer acquisition cost (nCAC)** counts only first-time buyers in the denominator `[P]`.
- [**Contribution margin**](14-glossary.md#contribution-margin): in plain words, what is left from a sale after the costs that vary with each sale. Precisely, practitioners use it for revenue minus variable costs such as product cost, shipping and fees; the sources read do not say whether the benchmarks quoted here are measured before or after advertising cost `[P]`.
- [**Break-even ROAS**](14-glossary.md#break-even-roas): the ROAS at which an ad pays for itself, 1 divided by the gross margin `[S]`.

What the module does not claim: Meta publishes no method for how incremental attribution or modelled conversions are calibrated, no required length for a Conversion Lift test (it only recommends a minimum, see the Experiments section), and no acceptable gap between Ads Manager and other tools. Where this matters, the text says so.

## 2. Mechanics

### 2.1 The measurement problem: following is not causing

**What it is.** Two different questions are often mixed up. The first is "which conversions happened after someone had contact with my ad?" (attribution). The second is "which conversions happened because of my ad?" (incrementality). A purchase can answer yes to the first and no to the second. Meta's own lift documentation states the second question as a comparison: a test group that could see the ads against a control group that could not, the difference being the incremental effect `[M]`.

**Why the system makes the gap large.** The argument has three steps, each of which follows from how delivery works `[I]`:

1. The delivery system is built to show each ad to the people it predicts are most likely to take the optimised action (the estimated action rate, see [01-system-model](01-system-model.md)). Meta confirms that its targeting uses machine learning, so the people who see an ad are a subset of those most likely to respond `[M]`.
2. People who are likely to buy will, on average, buy more often than the rest of the audience whether or not they see the ad. So among the people who saw the ad, many purchases were going to happen anyway.
3. Any attribution rule credits purchases made after contact. It cannot tell the purchases the ad caused from the purchases the ad merely preceded. The better the targeting is at finding likely buyers, the larger the share of credited purchases that were not caused.

A third reason adds to this: a person can have contact with several channels (an email, a search ad, a friend's recommendation) before buying, and several tools will each claim the sale `[I]`. One creator's analogy shows the idea in miniature: a stall sells 10 lemonades with no sign and 14 with a sign, so the sign is credited with 14 sales but caused 4 `[S]`.

**Worked example (invented numbers) `[I]`.** An audience of 100,000 people. The system shows the ad to the 10,000 it judges most likely to buy. If those 10,000 would buy at 3% without the ad, 300 of them buy anyway. Suppose the ad lifts their purchase rate to 3.3%, so 330 buy. The ad set reports 330 purchases at, say, USD 60 each, USD 19,800 of attributed revenue. The ad caused 330 − 300 = 30 of them, USD 1,800. Spend USD 2,000: reported ROAS = 19,800 ÷ 2,000 = 9.9; incremental ROAS (the extra sales the ads caused per unit of spend) = 1,800 ÷ 2,000 = 0.9. The same ad is a triumph by one measure and a loss by the other. The gap is not an error in counting. It is the difference between the two questions.

**What the evidence says about shortcuts.** Researchers working with Facebook ran hundreds of large randomised experiments and tested whether statistical methods applied to ordinary (non-experimental) data could recover the same answers; section 2.12 gives the numbers. The result was that they could not do so reliably `[E]`.

**Where it appears in the product.** In Ads Manager, attribution columns answer question one. The Experiments tool (2.7) answers question two. Meta says lift tests are the best way to answer incrementality questions `[M]`, which is also a statement of what Meta's standard reporting does not do.

**Decision it drives.** Use attribution numbers to compare ads against each other and to steer the day-to-day system. Use experiments to decide how much money the channel deserves. Never use a single attribution number to decide whether Meta works.

**Common mistakes.** Treating "attributed" as "caused"; judging a channel by the highest number any tool shows; assuming the gap between reported and incremental is always in the same direction (2.7 and section 3 show that it is not).

Sources: F1, F2; F3–F7; F8, F9.

### 2.2 Attribution settings

**What it is.** The attribution setting of an ad set is a rule with two parts: which kind of ad contact counts and how many days after it a conversion may happen. It determines which conversions Meta counts and optimises for `[M]`. It sits in the ad set, under the conversion settings (Show more options, Attribution settings), and it applies when the attribution model is "standard". If the model is incremental or custom, windows are not the basis of credit `[M]`.

**The options (as of November 2026) `[M]`.**

| Kind of contact | Options at ad set level | What counts as the contact | Notes |
|---|---|---|---|
| Click-through | 1-day or 7-day | A link click on the ad (website and in-store conversions) | A 28-day click window is no longer an ad set optimisation option for web campaigns; it can be shown in reporting only (2.5); one app-value Help page still describes it (see [09-app](09-app.md)) |
| View-through | 1-day | An impression (the ad appeared on screen) with no click | 7-day and 28-day view windows return no data from 12 January 2026 |
| Engage-through | 1-day | A non-link interaction (like, share, save, comment, other non-link click) or a video played for at least 5 seconds (97% of the length for a video shorter than 5 seconds) | New name, from March 2026, for engaged-view |

Detail seen in Ads Manager on 30 November 2026 `(UI)`: the tooltip for engage-through says that, for website conversions, it includes ad clicks that are not link clicks and video views, and for app conversions only video views count. Meta states that for iOS 14+ app campaigns the options differ: re-engagement campaigns measured by Aggregated Event Measurement report 1-day, install campaigns measured by Aggregated Event Measurement report 1-day or 7-day click, and install campaigns measured by Apple's SKAdNetwork (Apple's own iOS app reporting route) show "From Apple's SKAdNetwork" instead of a window `[M]`. See [09-app](09-app.md).

**Why the system has windows at all.** A conversion happens at some moment; the ad contact happened earlier; the system needs a rule for how far back to look. Without a limit, every purchase ever made by anyone who once saw an ad would be credited to it. A short window is stricter and gives fewer credited conversions; a long one is looser and gives more `[I]`. The window also steers delivery: the setting tells Meta which conversions to optimise for, so it changes what the learning phase learns from `[M]`. Because "results" are counted under the attribution setting `[M]`, a stricter setting yields fewer counted results for the same sales, which makes the roughly 50 results needed to leave the learning phase harder to reach `[I]`.

**The March 2026 redefinition `[M, 2026-03-03]`.** Meta announced that click-through attribution would count only link clicks for website and in-store conversions. Other interactions with the ad (likes, shares, saves, comments, other non-link clicks) and video engaged views moved to engage-through attribution. The video threshold is 5 seconds; it was 10 seconds before `[P]` (sources disagree on the earlier figure; the 10-second majority view is used). Rollout began in March 2026 and varied by account, so some accounts could still show the previous versions `[M]`. Billing is unchanged `[M]`. Meta's stated reasons: earlier measurement was designed for search advertising, where only link clicks count as engagement, and the change moves Meta's numbers closer to Google Analytics-style counts `[M]`. For the shorter video threshold Meta cited its own finding that 46% of online purchase conversions with Reels happen within 2 seconds of attention; no method was checked `[M]`. Meta's position is that engage-through best shows the full impact of social interactions `[M]`.

What changes in your numbers `[I]`: before the change, "7-day click" counted a purchase after any click on the ad, including a like or share. After it, those purchases fall into the 1-day engage-through bucket or disappear if the purchase came later than a day. A relayed Meta statement says advertisers whose conversions came mainly from shares and saves may see a visible decline in reported click-through conversions `[P]`. This is a change in counting, not in sales. A practitioner advises noting the change date in reports and not comparing trends across the break without using the comparison view (2.5) `[P]`.

**The default.** Meta names a default in one place: the Help Centre's definition of the Results metric says that the default attribution setting is 7-day click, 1-day view and 1-day engagement, and that results follow another setting if the ad set uses one `[M]` (page re-read on 1 December 2026; "1-day engagement" is the window Meta elsewhere calls engage-through). The Help pages on the attribution setting itself do not repeat this. A named practitioner reports the same three windows as the pre-filled choice for a new website-conversion ad set in March 2026, with the standard model and all conversions `[P]`. Other sources say 7-day click plus 1-day view `[S]`, which was the wording before engage-through was separated out. In the account observed on 30 November 2026, the campaign-level attribution cell read "28-day click or 1-day view" `(UI)`. Meta's current ad set options (above) do not include a 28-day click, so that cell may be a reporting display; the sources do not settle this. Always open the ad set and read its setting, and never assume it.

**What it drives.** Choosing the window is choosing how much credit to give to slow decisions and passive impressions. Meta recommends engage-through `[M]`; practitioners disagree by business type (section 3). Mechanism for the disagreement `[I]`: for products people decide on within a day, a short window loses little; for considered purchases, a short window ignores the days of thinking and shows lower results than the ad produced. For lead events with no click to a form, an engage-through window may credit leads that nothing in the ad produced; this is a practitioner view `[P]`.

**Where view-through is dangerous.** A view-through conversion can come from an impression the person never noticed. A practitioner points to remarketing to email subscribers and cross-channel customers who convert within a day anyway `[P]`; section 2.1 shows why such conversions inflate results.

**Common mistakes.** Comparing ad sets that have different attribution settings as if the numbers meant the same thing (Meta states results cannot be compared across different attribution models, and the campaign overview table cannot compare across them `[M]`); judging a performance change that began in March 2026 without allowing for the redefinition; concluding that a shorter window "lost" conversions when it only stopped counting them; changing the setting to make a report look better.

**Where standard attribution settings apply.** Meta's help page says attribution settings can be chosen only for standard attribution, at the ad set level in Ads Manager `[M]`. The standard settings it supports today are for website and in-store conversions `[M]`. The page also warns that some campaign types do not offer every attribution setting, so an option you saw on one campaign may be missing on another `[M]`. Results cannot be compared in the campaign overview table across ad sets that use different attribution models; to compare them accurately, use the compare attribution settings feature, described in 2.5 `[M]`.

The page says Meta currently supports the standard and incremental attribution models for ad sets `[M]`. Sections 2.2 and 2.6 name three models, standard, incremental and custom, and custom has been seen under advanced options in Ads Manager. The two statements are not reconciled: either the custom model is a reporting-only choice in the compare view or the Help page is shorter than the product. Check the ad set itself before relying on either list.

Meta also tells advertisers to choose attribution models and settings that match their business's own measurement practices `[M]`. In plain terms: pick the setting your finance or reporting team already uses, so that two reports are not on different bases, then judge it with a lift test, not with the setting.

**Lead ad performance goals (new page).** A **performance goal** is what the ad set tries to get more of. For lead ads, Meta's help page says the goal is chosen in the Conversion section at ad set level in Ads Manager `[M]`.

| Goal or setting | What it does | Condition |
|---|---|---|
| Maximise number of qualified leads | Targets people likely to convert after sharing contact information, to improve lead quality rather than count `[M]` | Requires a Conversions API connection for CRM (customer relationship management) integration, so that Meta learns which leads your team later judged qualified; works with both website forms and instant forms `[M]` |
| Messaging lead goal | Meta is introducing it gradually, so it may not be available to every advertiser yet `[M]` | Availability varies by account |
| Instant forms with Meta as the source | Set "Leads follow-up events" to Leads with WhatsApp conversations `[M]` | Only for this combination |

Why this matters for measurement: a qualified-lead goal changes what counts as a result. The ad set optimises toward leads your own system marked as good, so a cost per result under this goal is not comparable with a cost per result under the plain lead goal `[I]`.

**Value optimisation settings (same page).** The same page lists the conditions for value optimisation, which optimises for the amount of purchase value rather than the number of purchases. It needs at least 5 unique values per event and 100 or more conversions in the past 14 days; the event value and currency must be set, using the Meta Pixel and Conversions API `[M]`. Meta advises running such campaigns for at least 3 weeks, aiming for 50 or more conversions per week, with peak performance typically reached after about two weeks; budgets should cover at least 50 conversions per week, and Events Manager should show strong signal coverage for the event being optimised `[M]`. Meta says to evaluate value optimisation results with a measurement method such as an A/B test or a conversion lift study `[M]`. These are rules for value optimisation, not for lift tests (see 2.7).

Sources: F10–F20; F21–F27; F28–F37; F12 (46% reasoning); F560, F563–F570, F587, F635, F852–F862

### 2.3 Worked example: one shop, six customers, four settings

The numbers are invented `[I]`. A shop runs one ad set for purchases. On Monday it shows ads to many people. Six of them end up buying; their paths are:

| Customer | What they did with the ad | When they bought | 1-day click | 7-day click | 28-day click (reporting only) | 1-day view | 1-day engage |
|---|---|---|---|---|---|---|---|
| A | Clicked the link Monday 10:00 | Monday 20:00 | counted | counted | counted | | |
| B | Clicked the link Monday | Thursday | | counted | counted | | |
| C | Saw the ad on Monday 09:00, no click | Monday 15:00 | | | | counted | |
| D | Saved the post (a non-link action) Monday | Monday evening | | | | | counted |
| E | Clicked the link Monday | Day 12 | | | counted | | |
| F | Saw the ad Monday, no click | Wednesday | | | | | |

Reading the table `[I]`:

- Under 1-day click, one purchase is credited (A). Under 7-day click, two (A and B). The 28-day click column, which can be shown only through the comparison view, credits three (A, B and E).
- If the ad set is set to 7-day click plus 1-day view plus 1-day engage-through, the credited purchases are A, B, C and D: four. E and F are not credited by any option Meta offers for optimisation, and F would have been credited only under the 7-day view window that has returned no data since 12 January 2026 `[M]`.
- One Meta page adds up fewer columns than the line above suggests. Its set-up page for engage-through says that when all three settings are selected, the Results column includes click-through and view-through conversions, and its example shows 5, 15 and 3 conversions as 20 `[M]`. It does not say whether the engagement conversions are already inside the view-through number or are left out `[I]`.
- When one buyer touched several of your ads, an older Meta Help page (it compares Commerce Manager with Ads Manager and does not mention engage-through) says Ads Manager uses a last-touch model: credit goes to the last ad the person clicked or interacted with, and if they did not click an ad, to the last ad viewed `[M]`.
- The same six sales therefore show as 1, 2, 3 or 4 attributed purchases depending on the setting. If the ad spend was USD 400, the cost per purchase reads USD 400, 200, 133 or 100. No sale was added or removed.
- A purchase can sit in more than one column. A who clicked and bought on Monday satisfies 1-day click, 7-day click and 28-day click. Adding the columns together counts A three times. One practitioner's single-account review found that adding 7-day click and 1-day view numbers double-counted EUR 313 of a EUR 17,706 total `[P]`; a combined setting counts a sale once `[I]`, but adding separate comparison columns does not.
- Whether C and D were persuaded by the ad is unknown. C may have been about to buy; D clicked "save" on an ad for something already in the basket. The attribution rule cannot tell. That is the question of 2.1.

**Decision it drives.** When you compare accounts, reports, agencies or time periods, ask first "under which setting?" A difference in setting can produce a difference of 2x or more in reported purchases `[I]` (an agency account reported 2023 revenue of USD 357M on 1-day click, USD 485M on 7-day click and USD 621M on 7-day click plus 1-day view, which is 1.4x and 1.7x the 1-day click figure; the sample is one unnamed set of accounts `[S]`).

Sources: F15–F17; F38, F39; F40, F41; F907, F908, F916.

### 2.4 How and when conversions are counted and reported

**What it covers.** Four separate questions: on which date a conversion appears, how many conversions per person count, which conversions are estimated rather than observed, and how long the numbers keep moving.

**Which date a conversion is reported on.** In Meta's Insights application programming interface (API), the setting that controls this is `action_report_time`. Its default, "mixed", reports on-Meta actions (such as link clicks) on the date of the impression and off-Meta actions (website, app and offline conversions) on the date the conversion happened `[M]`. Other values report everything by impression time, everything by conversion time, or lifetime `[M]`. For the Ads Manager screen itself, a Meta AI assistant answer says conversions are reported on the day of the click or view `[A]`, and a merchant reply says the same `[S]`, but Meta's API page describes the mixed basis (see below for an older Help page that says impression date). Since 10 June 2025 the Insights API ignores the `action_report_time` and `use_unified_attribution_setting` parameters and its responses mimic Ads Manager `[M]`. Actions are reported on a mixed basis: on-Meta actions such as link clicks use the time of the impression, and off-Meta actions such as website purchases use the time of the conversion. Because the API now mirrors Ads Manager, this is the best documented statement of the Ads Manager date basis; the screen itself was not observed. An older Meta Help page (the Commerce Manager comparison) says Ads Manager reports by impression date `[M]`, so Meta's pages disagree.

Consequence `[I]`: spend is dated when the impression is served; a purchase is dated when it happens. A purchase on Wednesday from an ad seen on Monday adds to Wednesday's purchases and to Monday's spend. Yesterday's spend and yesterday's purchases therefore describe different people, and the last few days always look worse than they will end up.

Worked example `[I]`. An ad set spends USD 100 on Monday and USD 100 on Tuesday, and nothing after. Each day's viewers buy over the next three days: 2 purchases on the day they saw the ad, 2 the next day and 1 the day after, 5 in all. With purchases dated by conversion date, Monday shows 2 purchases (USD 100 ÷ 2 = USD 50 each). Tuesday shows 2 from Monday's viewers plus 2 from Tuesday's own, 4 purchases (USD 25 each). Wednesday shows 1 + 2 = 3 purchases against no spend, and Thursday 1. The true cost per purchase of each day's cohort is USD 100 ÷ 5 = USD 20. Judging Monday on Monday evening reads USD 50, two and a half times too high, and Tuesday reads USD 25. Judge cohorts over a full window, not days.

**How long numbers keep changing.** Insights refresh about every 15 minutes, and Meta says the data does not change after 28 days of reporting; metrics can keep updating for a couple of days after an ad completes `[M]`. No Meta page gives a "final after N days" rule. A practical rule `[I]`: wait at least the length of the attribution window before judging a day (7 days for a 7-day click setting). A Meta AI assistant answer adds that most changes land within 24 to 72 hours and suggests waiting at least 3 days `[A]`; no Meta page confirms that pattern. SKAdNetwork (Apple's reporting route for iOS app installs) data reaches Meta at least 24 hours late and results are dated by when they were reported to Meta, not when they occurred `[M]`. Insights are shown in the ad account's time zone `[M]`.

**First conversion or every conversion.** A Meta AI assistant answer describes "first conversion" as counting only the first time each Meta account converts and "all conversions" as counting each one `[A]`. A named practitioner's screen shows an observed default of "All conversions" `[P]`. No Meta page read defines the two. Check which one your report uses before comparing it with order counts: with repeat buyers the two can differ greatly `[I]`.

**Modelled (estimated) conversions.** Meta says that estimated metrics are derived by statistical sampling or modelling; sampling is used for metrics that count accounts (such as reach), and modelling estimates activity that is hard to count `[M]`. Modelled metrics do not include attributed conversions that Meta can count directly; the modelling can still account for conversions where direct measurement is impossible because data is partial or missing, using several data sources `[M]`. Meta says estimated metrics can be used as directional guidance `[M]`, and that metrics marked "in development" may be used for direction but not for historical comparison, strategic planning or important business decisions `[M]`. In the Insights API, the breakdown `is_conversion_id_modeled` says whether SKAdNetwork conversion values (`conversion_bits`) are modelled (1) or not (0), and works only with the `total_postbacks_detailed` field `[M]`; it does not split website results into modelled and observed `[I]`. The reason this exists: browsers, devices and consent choices mean that some conversions cannot be tied to an ad directly (see [02-signals](02-signals.md)). Meta's page on modelled conversions gives the outline: it compares groups of people whose conversion data is measurable with groups whose data is missing or partial but who are likely to behave similarly (on browser, device, demographics and geography), and models the missing data from the measured; it also models how conversions are distributed among campaigns, ad sets and ads; it validates and calibrates against ground truth such as historical data and hold-out groups; and modelling is used for delivery as well as reporting `[M]`. Meta publishes no formula, error range or modelled share.

**On-device measurement of the Pixel.** Meta's setting "Measure conversions on customer devices" in Events Manager (Data sources, the Pixel, Settings) is turned on by default and is not active for people in the EU and UK `[M]`. In Meta's own example, someone sees an ad on Instagram, visits the site two days later and buys; Meta may hold a record of the ad view and receive the purchase event yet fail to connect them. With the setting on, the match is done on the person's device, where both the ad view and the purchase are present, using information the customer already shared with the business (the page's example is an email address) and temporary, non-identifying device information. Meta says it receives no identifying customer information, only confirmation that a purchase happened and which campaign gets the credit `[M]`. It works alongside the Pixel and Conversions API and does not replace them. The attribution window and attribution model do not change: the setting affects which conversions can be measured, not how they are credited `[M]`. Prerequisites in Meta's set-up article: the Pixel installed directly on the page and a website that requires login with email or mobile number `[M]`. Meta's stated benefits are more conversions in campaign reporting and better performance "with a stronger signal" `[M]`; the second implies that the recovered conversions also feed optimisation, which Meta does not spell out `[I]`.

The start date, 12 November 2026, comes from trade press quoting a notice in Events Manager `[P]`; Meta's page carries no date. Meta's page does not say whether purchase value and currency are transmitted, or which browsers and operating systems are covered. A practitioner advises noting 12 November in your reports and checking against order data, because reported conversions may rise with no change in real sales `[P]`.

**Why the numbers in Ads Manager are lower than in Events Manager.** Events Manager shows most events that Meta received. Ads Manager and Ads Reporting show only events attributed to a Meta account that saw or acted on the ad, excluding duplicates; so Ads Manager totals are lower `[M]`. Meta says the surfaces differ by design and exact matches are not expected `[M]`. Custom conversion counts in Events Manager are lower than event counts because discarded custom conversions are subtracted `[M]`. Totals in the default view also leave out deleted ad sets and ads; the Delivery filter in Ads Reporting includes them `[M]`.

**Other counting rules.** "Unique" metrics (reach, unique link clicks) count Meta accounts once and are de-duplicated, so their totals differ by level; reach is an estimate and may use sampled data `[M]`. Meta removed most "unique" and unique-cost metrics from reporting surfaces on 30 October 2024, keeping reach, unique link clicks, conversions and conversion value `[M]`; in the API, `unique_actions` returns only four action types from that date (link click, first reply in messaging, total messaging connection and outbound click) `[M]`. Conversion metrics do not populate when a campaign or summary row contains more than one attribution setting `[M]`. Results in the Results column show the actions that match the campaign objective; other actions after an ad (for example a Page like after a purchase click) appear in their own columns but not in Results `[M]`.

**For people pulling data through the API.** Windows are requested with `action_attribution_windows`; metrics cannot be added across different attribution settings `[M]`. After 12 January 2026 requests for the 7-day view and 28-day view windows return no data; a practitioner reports the remaining windows as 1-day click, 7-day click, 28-day click, 1-day view and 1-day engaged view `[P]`; no Meta page read confirms that list. The parameter `use_unified_attribution_setting` is described in two ways by Meta: a developer page says set it to true to match Ads Manager, a changelog entry says it is ignored from 10 June 2025 and responses already match; check against a live response before relying on either `[M]`. The announcement date of the view-window removal is 13 October 2025 in the changelog and 16 October in a developer blog as reported by a trade site; the effective date, 12 January 2026, agrees `[M]`.

**Decision it drives.** Report conversions with three labels: setting, reporting date basis and date pulled. For daily decisions use cohorts or weekly totals that exclude the most recent days (a practitioner's rule: compare weekly totals and leave out the latest 7 days) `[S]`.

**Common mistakes.** Judging a day's cost per purchase on the same day; adding up numbers from different attribution settings; reading Events Manager totals as "the ads' purchases"; treating a jump in reported conversions on or after 12 November 2026 as a performance gain without checking order data.

Sources: F42–F60; F61–F66; F67–F69; F70–F74; F75–F77; F78–F80; F909, F916–F920.

### 2.5 Comparing attribution settings in Ads Manager

**What it is.** A reporting feature that shows the same campaign's conversions under several attribution settings at once, without changing how the ads are optimised. In Ads Manager it is under Columns, then "Compare attribution settings" `(UI, 30 November 2026)`. The dialog lists 1-day click, 7-day click, 28-day click, 1-day view and 1-day engagement, and states that selections are for reporting only and do not change ad optimisation; advanced options hold incremental attribution and custom attribution `(UI)`. Under Breakdown, "Attribution" offers None, Attribution settings and Conversion count `(UI)`. The attribution setting itself can be added as a column under Ad settings, Status and dates `(UI)`.

**Why it exists.** Because each setting counts a different set of conversions (2.3), the only fair way to see what a change in setting does is to see both counts side by side for the same ads and days. A practitioner uses it before judging trends across the March 2026 change `[P]`.

**What the feature shows.** "On ad" columns appear for actions directly on the ad (video view, link click, reaction, share); attribution-window columns show only off-ad actions such as a website purchase, attributed back to the ad if they happened within the chosen days of a view or click `[M]`. For SKAdNetwork campaigns the dialog's windows are not supported; SKAdNetwork results follow Apple's own windows (a view window of 24 hours and a click window of 30 days, per the Ads Manager tooltip) and click and view breakdowns can be seen in the comparison view `[M]` `(UI)`.

**Worked example `[I]`.** For one ad set over 7 days the comparison shows purchases: 1-day click 80, 7-day click 130, 1-day view 25, 1-day engagement 15. A conclusion that "7-day click gave 130" is right, but moving the optimisation setting from 7-day click to 1-day click would not drop the sales; it would drop the count credited by 50 (130 − 80), a 38% fall in reported purchases, and the cost per purchase would rise by 130 ÷ 80 = 1.63 times for the same spend. Whether the other 50 sales were caused by the ads is not answered by this table; only an experiment can answer that.

**Decision it drives.** Use it to see how much of your result depends on slow, passive or non-link credit. If 50 to 70% of credited conversions come from view windows (one practitioner reports this for one audited account `[S]`), the account depends heavily on the least certain kind of credit `[I]`.

**Common mistakes.** Comparing an ad set on one setting with a report on another; reading the reporting-only 28-day column as if it were what the system optimised for; summing the columns.

Sources: F21–F27, F81, F82; F83, F18–F20; F84, F35.

### 2.6 Incremental attribution

**What it is.** An attribution model, selectable at ad set level alongside "standard" and "custom", that optimises delivery for incremental conversions, using machine-learning models that predict whether a conversion was caused by an ad `[M]`. Meta says it focuses campaigns on outcomes more likely to be directly driven by an ad and "potentially" drives more incremental conversions than existing campaigns `[M]`; that is Meta's claim. In a newsroom post of 28 January 2026 Meta reports 24% more incremental conversions than the standard model after a model update; it is Meta's own figure, given without a method `[M]`. In Ads Manager the tooltip reads that it enables optimisation and reporting based on incremental conversions, and that the prediction sets how much value conversions get `(UI)`. It is shown in Columns, Compare attribution settings, Advanced option, Incremental attribution `(UI)`. Meta says it is starting partner work with Northbeam and Triple Whale so that their attribution includes clicks and views; Meta gives no method `[M]`.

**Why it exists.** Standard attribution credits every conversion that follows contact (2.1). If the delivery system optimises on credited conversions, it learns to find people who would buy anyway, because they produce the most credited conversions. An incremental model tries to change what the system learns from, by crediting conversions in proportion to the predicted effect of the ad `[I]`. Meta does not publish how the prediction is calibrated.

**How the numbers differ `[I]`.** Under a standard setting, Results counts every conversion within the windows. Under incremental attribution, Results counts only conversions the model predicts the ad caused. Example: 100 conversions in the windows, of which the model judges 70 incremental, give 100 in a standard column and 70 in the incremental one `[M]` (the example on Meta's help page). Because the two columns do not measure the same thing, results cannot be compared across ad sets that use different attribution models, and Ads Manager's overview table cannot compare them `[M]`.

**What is and is not confirmed.**

- Meta's help pages state how to use it: a Sales, Engagement or Leads campaign, a website or website-and-app conversion location, and the goal of maximising the number or the value of conversions; bid controls cannot be used, and the attribution model cannot be changed after publishing `[M]`.
- Incremental results can be viewed for campaigns that use another model, contain only the conversions judged incremental, and are not available for dates before 1 April 2025 `[M]`. Meta recommends comparing within the same attribution models rather than across different models `[M]` (the British English copy of the page says "settings" in the same sentence).
- Whether it works better than standard is not established by any independent measurement read; a vendor's tests reverse between periods (section 3), which the sources leave unsettled.

**Decision it drives.** Meta's tool for this decision is a comparison: run an ad set on the incremental model next to an ad set on a standard setting, and judge on business outcomes, not on in-platform numbers (a vendor's recommendation `[P]`; a creator also says Meta recommends a Conversion Lift test before expanding use of incremental attribution `[S]`).

**Common mistakes.** Reading the incremental column as proof of causation: it is a model's prediction, not a measurement (a reply on a practitioner's post puts it this way: proving incremental impact needs a holdout study, not the label `[S]`); changing model mid-flight and treating the trend line as continuous.

**Metric definitions Meta publishes for incremental results.** Meta's help page for lift results lists field names that appear in exported results `[M]`. Section 2.7 covers most of them; these additions complete the set.

| Field | Meaning | Worked check (our numbers) `[I]` |
|---|---|---|
| `conversions_incremental` | Test-group conversions minus control-group conversions, adjusted for the difference in population size. In exported results it comes with a range shown as a confidence interval `[M]` | Test group 5,400, control scaled to 4,500: 900 |
| `conversions_incremental_lower` | The lower bound of the 90% credible interval for incremental conversions `[M]` | If the interval is 480 to 1,320, the lower bound is 480 |
| `conversions_incremental_share` | `conversions_incremental` divided by `conversions_exposed` `[M]` | 900 divided by 5,400 exposed conversions = 16.7% |
| `conversions_CPiC` | Cost per incremental conversion: spend on the test's ads divided by estimated incremental conversions `[M]` | USD 45,000 divided by 900 = USD 50 |
| `sales_ROAS` | Estimated incremental sales divided by the amount spent on the test's ads `[M]` | USD 72,000 divided by USD 45,000 = 1.60 |
| `amount_spent` | Total money spent on ads measured in the test cell, shown in US dollars `[M]` | Compare with your account currency before dividing |

Meta stresses that the cost per incremental conversion is an estimate, because it divides the ad spend by an estimated number of incremental conversions `[M]`. Meta says the **cost per conversion lift** (the cost of each conversion the ads added, which Meta's field list calls cost per incremental conversion) can be compared with your average revenue or lifetime value to judge whether the return is positive `[M]`. Meta defines **conversion lift percentage** (**lift percentage**) as incremental conversions divided by the estimated conversions without the ads `[M]`; with 900 incremental conversions and 4,500 estimated without ads, that is 20% `[I]`.

**Meta's research claims about last-click under-valuation.** Two figures circulate, and they come from different studies, so both are given with their source. A later Meta white paper, as reported by the trade site PPC Land, puts the under-valuation at 31% at the median `[P]`. A November 2026 agency article repeats the 31% as "last-click" under-valuation; section 2.12 records the white paper's baseline as rules-based attribution. That wording matches the original report, so treat the agency's label as a loose paraphrase until the paper itself is read `[P]`.

The same agency article says Meta reported a 46% average lift in performance across 37 Conversion Lift studies run in 2024 for campaigns using Incremental Attribution, again as reported by PPC Land `[P]`. It is second-hand, the meaning of "46% lift in performance" is not defined and no Meta page was read that shows it, so do not use it as evidence that the model works.

**Break-even arithmetic for incrementality.** Break-even ROAS is 1 divided by gross margin (2.7, 2.11). A practitioner extends this to the share of reported conversions that must be incremental for a campaign to break even `[P]`:

required incremental share = 1 ÷ (reported ROAS × gross margin) `[I]`

(the source words it as one divided by reported ROAS, times gross margin; its own figures fit the formula above). Worked example at a 50% margin, the margin the source uses: reported ROAS 3 gives 1 ÷ (3 × 0.5) = 0.67, so two thirds of the credited sales must be incremental; ROAS 4 gives one half; ROAS 6 gives one third `[P]`. For incremental ROAS the source adds that anything above 1 ÷ gross margin is profitable on first purchase, which is 2 at a 50% margin `[P]`. These are the author's rules, not Meta's. They match the worked lift example in 2.7 (incremental ROAS 1.60 against break-even 2.22 at 45% margin).

Sources: F85–F87, F19, F20; F26; F88–F91; F92, F93; F94, F95; F96–F98; F412; F577–F587, F592–F595, F633, F634, F650, F843; F910–F913

### 2.7 Experiments: Conversion Lift, A/B tests, Brand Lift and holdouts

**What the Experiments tool offers.** Three test types `[M]`: A/B testing (up to five versions; audiences randomised into non-overlapping groups; winner is the lowest cost per result), Brand Lift (incremental effect on awareness, perception, recall or purchase intent) and Conversion Lift (incremental conversions: a test group that can see ads against a control that cannot). Creating tests costs nothing and results are viewable in Experiments `[M]`. As seen in Ads Manager on 30 November 2026 the Experiments page showed "Create test", a banner saying Conversion Lift and Brand Lift are now in one setup, an A/B testing tag "Compare up to five versions", and, for the account observed, Brand lift available and Conversion lift "not available to you" `(UI)`.

#### Conversion Lift

**What it is.** A user-level randomised experiment. Accounts Centre accounts that are eligible are randomly assigned to a test group, whose members can be shown the ads, or a control group (holdout), whose members cannot. The test group is analysed as assigned (an "intent-to-treat" design: everyone eligible is counted whether or not they actually saw the ad); "exposed" means served and in the viewport `[M]`. The difference in conversions, scaled to the test group's size, is the incremental effect.

**Why the design works.** Random assignment makes the two groups alike on everything that influences buying, including the likelihood of buying anyway, so any systematic difference after the ads must come from the ads `[I]`. This is the property that attribution lacks (2.1). Meta's research post (September 2025) says that in about 3,200 recent Conversion Lift tests, test and control users showed no meaningful systematic difference on user characteristics, a balance check; the detailed method is not in the post `[M]`. Meta also says that, because targeting uses machine learning, the test group can be a subset of people who respond, and that results therefore apply mainly to Meta platforms; it describes this as intended `[M]`.

**How conversions are matched.** Conversion data comes from the Pixel (website events), the Conversions API (recommended), app SDK events or offline uploads `[M]`. Meta says it uses a privacy-preserving match to conversions (hashed email or phone signals) `[M]`. A 2021 Meta-authored paper describes how this can be done so that neither side sees the other's data: identity matching by private set intersection, aggregation by multi-party computation and differential-privacy noise on the released lift and interval `[E]`; the current product may differ.

**Formulas (Meta's definitions `[M]`; the worked example is ours `[I]`).**

- Incremental conversions = conversions in the test group − the control group's conversions scaled up to the test group's size (the "baseline" Meta calls `conversions_baseline`, an estimate).
- Conversion lift % = incremental conversions ÷ estimated conversions without ads, among the accounts reached. (Meta's help page states it among the reached accounts, estimated; the simplified example below uses the whole test group.)
- Incremental share = incremental conversions ÷ conversions among exposed accounts. Meta's field name is `conversions_incremental_share`.
- Cost per incremental conversion (`conversions_CPiC`) = spend on the test ads ÷ estimated incremental conversions; Meta says to compare it with average revenue or lifetime value.
- For sales: `sales_incremental` is the estimated incremental sales, and `sales_ROAS` = incremental sales ÷ amount spent (incremental ROAS, "iROAS").
- `conversions_confidence` is the probability that the ads generated more than zero incremental conversions; Meta also reports `conversions_raw_pValue`, a frequentist p-value for the raw difference (assuming no effect), and a 90% credible interval for the incremental conversions `[M]`.

**Worked example: a clear result `[I]`.** A shop runs a lift test with a 90/10 split. Test group 900,000 accounts, control group 100,000. Over the test, the test group makes 5,400 purchases (0.60%) and the control group 500 (0.50%). Spend on the test ads: USD 45,000. The platform's attribution under 7-day click plus 1-day view credits 3,000 of the test group's purchases to the ads. Average order value: USD 80.

1. Scale the control group up: 500 × 9 = 4,500 (the test group has nine times as many people). This is the baseline, the number of purchases the test group would have made without ads.
2. Incremental conversions = 5,400 − 4,500 = 900.
3. Lift = 900 ÷ 4,500 = 20%.
4. Incremental share of the test group's conversions = 900 ÷ 5,400 = 16.7%.
5. Cost per incremental conversion = 45,000 ÷ 900 = USD 50. The platform's own cost per attributed purchase = 45,000 ÷ 3,000 = USD 15.
6. Incremental sales = 900 × 80 = USD 72,000; incremental ROAS = 72,000 ÷ 45,000 = 1.60. Attributed ROAS = 3,000 × 80 ÷ 45,000 = 5.33.
7. Ratio of incremental to attributed conversions = 900 ÷ 3,000 = 0.30. This is the incrementality factor of the practitioner usage (2.11). Here the platform's number overstates the effect by more than 3 times.
8. Decision: with a gross margin of 45%, the break-even ROAS is 1 ÷ 0.45 = 2.22. The attributed ROAS of 5.33 looks very profitable; the incremental ROAS of 1.60 is below break-even. The ads add sales but not enough profit at this spend `[I]`. (Whether the effect continues after the test, or lifts later purchases, is outside this number; see the post-test window below.)

How sure is this result? A normal-approximation check: the control rate 0.50% on 100,000 accounts has a standard error of about 0.022 percentage points, the test rate about 0.008, so the difference of 0.10 points has a standard error of about 0.024 points, about 4.2 standard errors. A 95% range for the difference of 0.054 to 0.147 points implies about 480 to 1,320 incremental purchases, a lift of about 11% to 29%. Even the low end is a real effect `[I]`. (Meta uses Bayesian models and its own estimator, so its interval will differ; the shape of the reasoning is the same.)

**Worked example: the same effect, too little data `[I]`.** Repeat the experiment with a tenth of the people: test 90,000, control 10,000, test purchases 540 (0.60%), control 50 (0.50%). The point estimate is the same: baseline 50 × 9 = 450, incremental 90, lift 20%. But the standard error of the difference is now about 0.075 points, so a 95% range runs from about −0.047 to +0.247 points, which is about −42 to +222 incremental purchases, or a lift between roughly −9% and +49%. The test cannot tell whether the ads helped, did nothing or hurt. A non-significant result is not proof of zero effect; it is a result too imprecise to read `[I]` (a vendor makes the same point `[P]`). Note that this small test would still have met the conversion part of Meta's published guide (590 conversions against about 500; the example gives no spend, so the USD 5,000 part cannot be checked): those figures are a rough guide to feasibility, not a guarantee of a conclusive result. Meta suggests an estimated power (the chance the test would detect a real effect of the assumed size) of 80% or higher and says that is not a guarantee `[M]`.

**Requirements and access.**

| Item | What Meta says | Notes |
|---|---|---|
| Spend and conversions (guide) | A campaign started in the past year with USD 5,000 or more spend and at least 500 conversions on 1-day click, 7-day click or 1-day view, "as a guide"; prorated over 90 days, and USD 10,000 and 1,000 conversions for 180 days `[M]` | A Meta AI answer calls this a hard rule `[A]`; it is not. A Meta channel video recommends about USD 50,000 over 90 days and says there is no minimum `[E]`; no Meta page read gives that figure |
| Signal quality | Conversions API with at least one event whose Event Match Quality is above 5, or a low-funnel or mobile app install event from a supported source (the second route is unavailable in countries under the EU ePrivacy directive) `[M]` | A Meta Help page states "above 5" for self-serve Conversion Lift ([source](https://www.facebook.com/business/help/221353413010930)) `[M]`; a Meta channel video says "at least 5" `[E]`; check the current screen |
| Recommended set-up (stronger test) | Set-up page: a minimum budget of USD 5,000 and at least 28 days, to raise the chance of statistical significance. Best-practices page: at least USD 10,000 of spend, a 10% holdout and more than 500 total conversions during the test `[M]` | Recommendations on two Meta pages, separate from the "as a guide" requirement above |
| Duration | At least 28 days recommended (set-up page) `[M]`; we found no required or maximum length on the pages read `[I]` | Lift-test sizing and days are worked in [lift-test statistics](maths/lift-tests.md) |
| Access | Experiments page documents self-serve creation at no extra cost, and an advertiser can ask a representative `[M]`; an API guide still calls access "currently limited" and says to go through a representative `[M]` | Per account: the account observed showed Conversion lift "not available to you" `(UI)` |
| Cell design (API) | The guide's parameter table says treatment plus control percentages must equal 100; its text says the sum across test groups normally should equal 100 `[M]`; cells can hold ad accounts, campaigns or ad sets; start time and treatment percentages cannot change after start `[M]` | Example from Meta: cell A 50% treatment, 20% control; cell B 20% treatment, 10% control gives 28.6% and 33.3% control within each |

Other facts Meta states `[M]`: Conversion Lift tests that began on or after 1 October 2021 and measure standard web events require the Conversions API; studies started after 13 July 2021 have no buyer metrics and no gender, age or country breakdowns; breakdown combinations show results only with at least 100 conversions combined; lift tests can raise CPM because the control group does not see the ads; a post-test conversion window is offered, but Meta does not recommend using it to calculate results unless holdout groups are kept; the field `cooldown_start_time` is deprecated (use `start_time`). Conversion Lift can answer how the ads perform, whether to raise budget, how many conversions the ads account for and whether the attribution model matches a controlled experiment `[M]`. No Meta page read says when reported lift results become final.

**How to read a result.** Look at the interval, not the point estimate. Use the lower bound for decisions you cannot easily undo (a practitioner's advice `[S]`). Meta treats lift confidence of 90% or higher as reliable `[M]`. Its guide for reading a lift score: 90% or more high confidence, 80% or more medium, 50% or more low, below 50% test again; decide before the test what you need and what you will do, and read a single-cell result as the floor of Meta performance `[M]`. How these figures relate to intervals, power and test size is worked in [lift-test statistics](maths/lift-tests.md). Remember what the result covers: a vendor states that a properly powered Conversion Lift test is credible causal evidence for the eligible audience, the included campaigns, the conversion definition, the dates and the spend level, and not for other spend levels, other mixes or delayed effects `[P]`. A "similar performance" outcome means test and holdout show no significant difference in total conversions; it is not the same as "not enough information", and Meta recommends waiting until the test has finished before reading it `[M]`.

**Decision it drives.** The result answers how much of the attributed number was real, and supports a decision about budget. The ratio in step 7 above (incremental to attributed) is the number to carry back to Ads Manager: apply it, as a rough scale, only to the same campaign type, audience and period `[I]`.

**Common mistakes.** Stopping a test early; changing budgets or creative mid-test; counting a test as proof for different campaigns; reading "not significant" as "no effect"; putting the same campaigns into two tests at once (Meta says campaigns already in an A/B test cannot be used in another `[M]`).

**Lift tests: what is new.**

- Brand Lift and Conversion Lift support multi-version testing only for clients with a Meta account representative `[M]`.
- Some Conversion Lift and Brand Lift tests may show spend minimums or recommended spend amounts when you create the test `[M]`. Meta gives minimum requirements for reliable Brand Lift results but not the figures in the passage read `[M]`.
- Meta's help page lists several test types with their own requirements, among them a minimum of USD 120,000 of ad spend over the last 90 days and at least one high-quality conversions data source such as the Conversions API; the passage does not say which test type each applies to, so check the screen `[M]`.

#### A/B tests

**What it is.** An experiment that compares versions of one variable (a creative, an audience, a placement, a bid or optimisation approach) by splitting the audience into mutually exclusive groups so that no person sees more than one version `[M]`. Meta recommends A/B testing rather than switching ad sets on and off by hand, because manual switching creates overlapping audiences `[M]`.

**Rules from Meta `[M]`.** Change one variable and write a hypothesis; the audience must be large enough and not used by other campaigns at the same time; use the same budget for both versions; run at least 7 days (Ads Manager schedules 1 to 30 days; Meta says 10 days where customers convert slowly); there is no numeric minimum budget, only "enough to determine a winner". The winner is the version with the lowest cost per result on the key metric, marked with a green trophy; Meta treats confidence of 65% or higher as a winning A/B result (against 90% for lift). Meta's developer guide for creative tests allows 2 to 7 cells, one ad per cell `[M]`; a Help page and an API reference describe up to 5 versions `[M]`; check the current reference. Split-test limits in the API: 100 concurrent studies per advertiser, 150 cells per study, 100 ad entities per cell. Creative tests return a list of high performers and per-ad confidence; the "winner" fields are always empty `[M]`. SKAdNetwork app campaigns can be A/B tested only at campaign level `[M]`. For tests on the Advantage+ campaign budget (Meta's automated set-up options, see [03-campaign-structure](03-campaign-structure.md)), Meta compares a campaign with and without it: the eligible campaign has the setting off and at least two active ad sets, and is duplicated with the budget split evenly `[M]`.

**Worked example `[I]`.** Two ad sets, each USD 1,000. Version A: 40 results (USD 25 each). Version B: 50 results (USD 20 each). B is cheaper per result by 20%. Whether that is a win depends on confidence: if the confidence of B being better is 70%, Meta's rule calls it a win; if it is 55%, it does not. Even a clear winner says only that B has a lower cost per attributed result; it does not say that either version caused extra sales. For that, only a lift test or a geo test applies.

**A/B tests in Ads Manager: what is new.**

- An A/B test can be created in Meta Ads Manager or in the Experiments tool `[M]`.
- If you duplicate an existing campaign to create the test, its ad budget is duplicated too; use the same budget for both versions so the comparison is fair, or change budgets at the ad set level `[M]`. Example: duplicating a USD 100 a day campaign gives two versions at USD 100 each, so total spend doubles unless you lower one `[I]`.
- Meta says informal testing, such as manually turning ad sets or campaigns on and off, can lead to inefficient delivery and unreliable results and does not recommend it `[M]`.
- Audiences are randomised and split so that no person sees more than one version `[M]`.

**Terms.** A **split test** is Meta's developer-documentation name for a controlled comparison of two or more strategies, each shown to a separate part of the audience; the Help Centre calls the same idea an A/B test. Meta says a split test can compare strategies at campaign level, among other levels `[M]`.

**Rules for setting up a split test (developer guide).** These rules add detail to the A/B test rules above `[M]`.
1. Define your KPIs (key performance indicators, the numbers that decide the winner) with your marketing partner or internal team before creating the test.
2. Set the confidence level before creating the test, because larger reach, longer schedules or higher budgets tend to give more significant results.
3. Agree on the attribution model with your team before starting, so everyone reads the result on the same basis.
4. Test one variable only, so that the cause of a difference can be identified. If two ad sets differ in both delivery optimisation and placements, the cause of a performance difference cannot be determined.
5. Do not judge a test whose groups have uneven sizes or very different audience sizes; when you test volume metrics, scale the results and audience sizes so the groups are comparable.
6. Custom budgets are allowed, including testing different budgets against each other, but budget directly affects the reach of each group, so a budget test changes both at once.
7. If the attribution model needs reevaluation, contact a Meta representative to run a lift study.

The limits stated above (100 concurrent studies, 150 cells, 100 ad entities per cell) are confirmed `[M]`.

**Creative Test request rules (new detail).** A **Creative Test** is a split test that compares creatives across 2 to 7 treatment cells `[M]`. The API request must follow these rules `[M]`:

| Field | Rule |
|---|---|
| `type` | Must be `SPLIT_TEST_V2` |
| `creative_test_config` | Must be included to opt in; it sets the budget through either `daily_budget` or `lifetime_budget_percentage` |
| Cell treatment percentage | An integer per cell; all cells together add up to 100. Worked example: four creatives at 25 each is valid; 30, 30, 30, 30 is not, because it sums to 120 `[I]` |
| Ads per cell | Exactly one ad ID, so one creative variant per cell |
| `cooldown_start_time` | Must equal `start_time`, as Unix timestamps in seconds |
| `observation_end_time` | Must equal `end_time`, as Unix timestamps in seconds |

`cooldown_start_time` is deprecated for Conversion Lift, but for a Creative Test it is required to equal the start time. The two statements are about different test types and do not conflict.

**The Ads MCP server experiment tools.** Meta's developer pages list tools that an AI assistant or program can call through what the pages call the Ads MCP server, one of Meta's "ads AI connectors" `[M]`. Four relate to experiments:

| Tool | What it does |
|---|---|
| `ads_experiment_check_eligibility` | Confirms that an ad account or entities (campaigns, ad sets, ads) are eligible for A/B testing; Meta says to run it before creating a test `[M]` |
| `ads_experiment_abtest_create_test` | Creates an A/B test by defining its test cells `[M]` |
| `ads_experiment_lift_create_test` | Creates a conversion lift study on an ad account `[M]` |
| `ads_experiment_list_tests` | Lists studies on an ad account, optionally filtered by ad entity or study type `[M]` |

The pages read do not say how these tools relate to the Experiments page in Ads Manager, so treat them as a second route to the same kinds of test, not as a different test type `[I]`.

**A caution from research.** A peer-reviewed paper reports that ad platforms deliver different ad variants to different mixes of people that the advertiser cannot see, so an A/B comparison of content can also measure how the algorithm targeted each version, and can change the size or even the sign of the result `[P]` (no Meta author shown). Meta's own A/B tool divides the audience into non-overlapping groups before delivery `[M]`; whether this removes the effect is not stated.

#### Brand Lift

A brand survey experiment: a representative sample is randomly divided into test and holdout, polled on recall, awareness and message association, and the difference between the groups is the effect `[M]`. Meta's guidance: use when one campaign runs for one brand or product with stable creative and budget, and do not use when other active campaigns for the brand run across Meta technologies `[M]`. Minimum spend per country as of 15 September 2026: for example US USD 175,000, Germany 110,000, Australia 80,000, France 79,000, UK 64,000, Canada 54,000, Vietnam 29,000, and USD 15,000 for countries not listed; the highest requirement applies when several countries are involved `[M]`. A separate Experiments requirements table gives USD 120,000 spend in the last 90 days; the two figures sit on different Meta pages and are not reconciled `[M]`.

#### Holdouts

A holdout is any design that withholds ads from part of the population: a user-level control group (Conversion Lift) or a set of regions (2.8). Meta's recommended starting point is an account-level test that measures the overall effect of Meta advertising: Conversion Lift for conversions and Brand Lift for brand metrics `[M]`. Meta's best-practices page for Conversion Lift recommends a 10% holdout `[M]`. A vendor's rule for the holdout size is 10 to 20% for user-level tests `[P]`; another vendor says 5 to 10% can be enough at high volume `[P]`. The vendor figures are opinions, not Meta guidance. The trade-off is the same in every case: a larger holdout gives a faster, more precise answer and costs more lost sales during the test `[I]`.

**Meta's claims about other methods.** Meta published a 2022 Facebook IQ case in which last-click attribution undervalued Facebook ads by 47% against incrementality-based lift studies `[M, 2022-03-02]`. A Meta white paper, as summarised by a trade site, says advertisers undervalue Meta by a median of 31% under rules-based attribution and a 1.45x multiplier is needed, from 307 studies by 54 advertisers between March 2022 and November 2024 `[P]`. (As arithmetic, 1 ÷ (1 − 0.31) = 1.45 `[I]`; the sources do not say how the multiplier was derived.) These are Meta-authored positions with different baselines (last-click versus rules-based) and dates; their method has not been independently checked in these sources. Section 3 shows other evidence that points both ways.

**Practitioner planning figures (opinion, not Meta rules).**

**Sample size.** A practitioner calculates, for 95% confidence and 80% power (the chance of detecting a real effect of the assumed size), how many purchases the control group needs `[P]`: about 1,650 to detect a 10% lift, about 430 for 20%, about 200 for 30% and about 80 for 50%. The test group needs about 520 purchases to detect a 20% lift, because it converts higher than the control group `[P]`; as a check, 430 × 1.2 = 516 `[I]`. At the $33.80 median Meta cost per purchase of the author's 19-brand benchmark, 520 purchases cost about 520 × 33.80 = USD 17,576, which the author rounds to about USD 17,500 of spend in the test cell `[P]`.

What this means: the smaller the lift you hope to detect, the more purchases you need, roughly four times as many to halve the lift (1,650 against 430 is 3.8 times `[I]`). It also shows why the small worked example above, with 50 control purchases, could not read a 20% lift `[I]`.

**Duration.** For Conversion Lift, Meta's set-up page recommends at least 28 days and a minimum budget of USD 5,000 `[M]`. A practitioner advises running an incrementality test for at least 14 days, then adding the typical days to purchase `[P]`. The same author sets a six-week ceiling, because longer tests let audiences and creative drift `[P]`. Meta's A/B test guidance says tests run 1 to 30 days in Ads Manager, with at least 7 days recommended for reliable results `[M]`; that limit is for A/B tests, not lift tests. An agency recommends at least 2–4 weeks for a Conversion Lift test `[P]`. Meta's value-optimisation page, which is not about lift tests, recommends at least three weeks for a first test with 50 or more conversions a week (100 or more for predicted lifetime value) `[M]`.

**Holdout size.** Meta recommends a 10% holdout for Conversion Lift `[M]`. Practitioners give 10% to 20% of the audience in the control group, which sees nothing from the tested campaign `[P]`. One author says larger holdouts give a stronger signal, another that the control group stays at 10% to 20% while budget and creative are locked for the full window `[P]`. For a geo holdout (a region-based test) one author holds out 15% to 25% of national orders, keeps the channel off four weeks, then watches two more weeks for lagged orders `[P]`. A retargeting holdout keeps a random 20% of the retargeting audience out for three weeks `[P]`. A brand-search test pauses the branded campaign in matched regions for two to three weeks and compares total shop orders and organic brand clicks with the rest of the country `[P]`.

**Conditions and hygiene.** Practitioners advise: check event match quality on Conversions API events first, because missing server events shrink both groups' purchase counts `[P]`; avoid significant changes (creative, promotions, budget shifts) once the test is live `[P]`; run the full recommended duration, because ending early weakens confidence `[P]`; use campaigns with enough conversion volume `[P]`. Spend and volume floors: Flighted says $50K+ monthly spend on the tested campaigns and fewer than 100–200 conversions a week often fail to reach significance `[P]`; the Top Growth author says below about $500 a day of Meta spend, user-level lift studies struggle, so small brands should test for larger lifts or run a longer geo holdout `[P]`; a vendor says very small or newly launched campaigns often give unreliable lift estimates `[P]`. If lift is minimal or nonexistent, one author says the spend is often better used elsewhere `[P]`.

Meta's "as a guide" figures (USD 5,000 and 500 conversions) say whether a test can be set up `[M]`. Its best-practices figures (USD 10,000, a 10% holdout, more than 500 total conversions) are its advice for a well-powered test `[M]`. Both are below most practitioner floors. At Meta's best-practice floor, a textbook calculation at 80% power detects only lifts of about 37% ([lift-test statistics](maths/lift-tests.md), Example 8) `[I]`.

Sources: F99–F110, F1, F111–F114, F2, F115–F162; F163–F172; F173, F174, F7, F175–F186; F187–F189; F190; F191–F199; F200–F202; F203–F207; F208; F552–F554, F603–F626, F628–F632, F635, F644–F648, F651–F665, F708, F836–F842, F844–F848, F859, F886, F887; F921–F924, F929

### 2.8 Geo tests

**What it is.** An experiment that changes advertising in some geographic areas (the test regions) and compares sales there with areas where it did not change (the control regions). It needs no user-level data: no cookies, device identifiers or Pixel `[P]`. Meta's open-source tool for this is GeoLift; Meta's Facebook IQ case describes its use by a retailer (Liverpool) to compare Meta and paid search in July to August 2021 `[M]`. On 16 December 2026 the address `facebookincubator/GeoLift` returned "not found" and its documentation site asked for a sign-in; the public repository, renamed GeoLift-Legacy, calls itself the legacy version and points to a "current package" that is not public, and the statements here are read from it `[E]`. GeoLift is for cases where Conversion Lift is not feasible, and Meta recommends people-based experiments where possible because they have higher statistical power `[E]`. It builds a **synthetic control**, a weighted blend of control regions that tracks the test region before the test; its code defaults to no augmentation, fixed effects and conformal inference at a level of 0.1, and its methodology page describes an augmented method `[E]`. The code's defaults do not use that method `[I]`. Its advice on data: daily figures preferred, at least 25 pre-test periods across 20 or more regions, history 4 to 5 times the test length, and a test of at least 15 days with daily data or 4 to 6 weeks with weekly data `[E]`. Market selection, power simulation and a worked example are in [lift-test statistics](maths/lift-tests.md).

**Why it works `[I]`.** Randomising people (Conversion Lift) is not the only way to build a comparison. If a set of control regions tracked the test region's sales closely before the test, the best estimate of what the test region would have done without the change is the control regions' path. The difference after the change is the effect. The method controls for anything that moves all regions together (seasonality, a competitor's sale, the economy), which a before-and-after comparison within one region cannot do.

**Worked example `[I]`.** Weekly sales in a test region and a comparison region are both 100 (USD thousand) before the test. During the test the advertiser doubles Meta spend in the test region only. Sales in the test region reach 130; the comparison region, which moved only because of seasonality, reaches 110. The incremental effect is the test region's change minus the comparison region's change (difference-in-differences): (130 − 100) − (110 − 100) = 20. A simple before-and-after would have said 30 and credited 10 to the ads that belonged to the season. If the extra spend was USD 8,000 per week, incremental return = 20,000 ÷ 8,000 = 2.5 `[I]`.

**Design points from vendors and practitioners (opinion, not Meta guidance; see section 3).** Enough regions per side (12 to 15 units is one vendor's minimum), 4 to 6 weeks of treatment, a pre-test period, a power analysis to check that the test could detect the effect size that matters, suppression of all paid media in holdout regions (not forgetting retargeting) and a check that the control regions reproduced the test region before the test `[P]`. A result whose interval includes zero is inconclusive; a statistically significant tiny effect can still be unprofitable `[P]`.

**Which regions.** The Marketing API added `COMSCORE_MARKET` as a geomarket source alongside DMA regions (the US designated market areas) on 19 August 2025 `[M]`. A vendor reports that Meta replaced the DMA standard with a Comscore-based map in the first half of 2026; Meta's page says "alongside", so check before choosing test regions `[P]`.

**Decision it drives.** Use a geo test when you want to measure the whole of a channel's effect across regions without user matching: for example the halo effect on sales in other shops or marketplaces, which a Pixel-based lift test would miss (a vendor case, section 3). Its cost is lost sales in the regions where ads were switched off.

**Common mistakes.** Too few regions; control regions that did not track the test region before the test; leaving retargeting on in holdout regions; reading a one-region result as general.

Sources: F209; F210, F211; F212–F217, F198, F218; F219; F925–F928, F930.

### 2.9 Marketing mix modelling (MMM)

**What it is.** A statistical model that explains a business outcome (sales, new customers) over time from the spend or exposure of each channel and other drivers (price, promotions, seasonality, holidays). It uses aggregated weekly or daily totals. It does not need any user-level data, cookies or Pixel data, so it is not affected by tracking restrictions `[E]`. The estimates it produces are each channel's contribution and the relationship between spend and response.

**Robyn.** Meta's open-source MMM package, from Meta Marketing Science, described by Meta as experimental and semi-automated `[E]`. Meta's documentation says it uses ridge regression (a regression that guards against inputs moving together), evolutionary hyperparameter search with Nevergrad (an automatic search over the model's settings), time-series decomposition with Prophet (separating trend, seasonality and holidays) and gradient-based budget allocation `[E]`. It is MIT licensed and the R package comes from CRAN. There is a native Python beta, translated from R version 3.11.1 with AI tools, and a separate Python wrapper (in beta since 22 November 2023) that needs the R package `[E]`. Robyn optimises two objectives: NRMSE (how well the model fits the data) and DECOMP.RSSD (a "business fit": how far a channel's share of spend is from its share of modelled effect), and returns Pareto fronts (sets of models where improving one objective worsens the other) from which the analyst chooses `[E]`. The model's formulas, settings and outputs, with worked examples, are on the maths page [Media mix modelling with Robyn](maths/robyn-mmm.md).

**The two shapes it estimates `[M]`.**

- **Adstock**: an ad's effect is not confined to the week it ran. With geometric decay of 0.5, USD 100 of spend in week 1 has effect 100 in week 1, 50 in week 2, 25 in week 3 and so on, a total of about 200 effect-units `[I]` (the decay value is invented; Robyn estimates it).
- **Saturation**: each extra dollar adds less. Illustration `[I]`: the first USD 1,000 adds 100 sales (USD 10 per sale), the second USD 1,000 adds 60 (USD 16.67 per extra sale), the third adds 35 (USD 28.57). The budget allocator moves money toward channels where an extra dollar still adds the most, until the extra return is about equal across channels, within each channel's bounds (by default 0.5 to 2 times its average spend), which can stop it first `[I]` (a trade-site summary describes the allocator as equalising marginal ROAS `[P]`).

**Calibration with experiments.** An MMM can fit the data well and still be wrong, because spend in different channels often moves together and the model cannot separate them from data alone `[I]`. Meta's guide recommends calibrating Robyn with ground-truth experiments: Conversion Lift (people-based) and GeoLift (geo-based), run regularly; calibration adds a third objective, MAPE (the average percentage error against the experiment results) `[E]`. Robyn takes a point estimate per study (channel, start and end date, the measured lift, spend, confidence, the metric and an immediate or total scope), because an experiment measures one period, not the whole modelling window `[E]`. A trade summary says the calibration chapter requires lift results to validate output `[P]`; Meta's guide says recommended; Meta's guide is the primary source `[E]`.

**Inputs `[E]`.** For paid media use exposure measures (impressions, gross rating points (GRPs)) rather than spend where possible; the guide says to avoid clicks for digital channels, because they miss view-through conversions, although its modelling section lists clicks among the exposure metrics; since Robyn 3.12.0 (19 December 2024) exposure is turned back into money with a cost per exposure (total spend divided by total exposure in the modelling window), and the older spend-to-exposure curve (Michaelis-Menten), which the guide still describes, is deprecated; put organic activity in a separate group; use delivered data; allow at least 4 weeks to collect the data; split models by brand where budgets are set separately; check accuracy against the media plan, multicollinearity (inputs that move together) and correlation with the outcome ("rubbish in, rubbish out"). The model can be fitted on a subset of the data (example: 100 of 208 weeks) while trend, seasonality and holiday terms use all of it; the recommended search budget is 2,000 iterations times 5 trials for geometric adstock (10 trials when calibrating: the code warns below that) `[E]`. **Minimum history:** Robyn's guide asks for at least two years of weekly data, and more than two (for example 4 to 5) if only monthly data exist; the paper introducing Robyn says at least two years of weekly data, or about 180 days of daily data, a case it calls less proven `[E]`. Meta's 2019 guidance on mix modelling in general suggested shorter windows, 6 to 12 months for updated models, and paid impressions rather than clicks, with calibration by experiments `[M, 2019-07-17]` (older than the 2021 and 2026 changes); creators say both Robyn and Google's Meridian need at least 18 months `[S]`.

**Data access.** Meta's Insights API offers an MMM breakdown: ad-set-level only, cannot combine with other breakdowns, POST with export format CSV, asynchronous only (synchronous calls stopped working with the changes effective 12 January 2026) `[M]`.

**Decision it drives.** Use an MMM for the cross-channel question: how to split a total budget across channels and how returns diminish as spend rises. Use experiments to anchor it. It answers slowly (weeks of data), at channel level, and cannot say which creative works `[I]`.

**Common mistakes.** Fitting a model once and acting on it for a year; ignoring changes in measurement (a practitioner advice for re-baselining after a platform change: identify which instrument changed, freeze comparisons across the break, run a fresh test, keep pre and post as separate regimes `[P]`); trusting a model that Meta itself builds as the sole check on Meta's results (a critic raises the question of independence; opinion only `[P]`).

Sources: F220–F222; F223–F228, F210, F229–F238; F239, F240; F69; F241–F246; F247; F951, F952, F953, F954, F955, F956, F957, F958, F959.

### 2.10 Why Ads Manager differs from Shopify, Google Analytics and other tools

**What it is.** Different tools count different things. Meta states that Ads Manager, Ads Reporting and Events Manager differ by design and that exact matches should not be expected; Meta sets no acceptable gap `[M]`. The structural causes are below. Causes marked `[M]` are stated by Meta; the others are practitioner or merchant explanations of mechanism.

| # | Cause | What happens | Direction of the gap (Ads Manager versus the other tool) | Evidence |
|---|---|---|---|---|
| 1 | Attribution rule | Meta credits by windows of click, view and engage contact. Shopify credits the last non-direct click (author's description); Google Analytics 4 (GA4) credits by its own model (sources disagree whether last-touch or first-touch; confirm in GA4) | Meta usually higher | `[M]` for Meta's rule; `[S]` for the others |
| 2 | Window length | A 7-day click window credits a purchase 6 days after the click; a tool that uses the session credits only the visit | Meta higher | `[M]` `[I]` |
| 3 | View-through and engage-through credit | Meta credits conversions after an impression or a non-link interaction; a tool that relies on a tracked link (UTM parameters, tags added to a link's address so that a visit can be traced) cannot see them because no click carries a parameter | Meta higher | `[M]` for the windows; `[S]` for the tracking mechanism |
| 4 | Two platforms claim the same sale | Meta and Google each credit a purchase their own contact preceded; the sum of platform claims exceeds real orders. Illustration: Meta 60, Google 45, Shopify 80 orders; the 25 extra are double claims | Sum of platforms higher than real orders | `[S]` illustrative, arithmetic `[I]` |
| 5 | Modelled conversions | Meta estimates some conversions it cannot observe; other tools also model (a vendor reply says Shopify's paid-social count is modelled) | Either way | `[M]` for Meta; `[S]` for Shopify |
| 6 | Date basis | Meta dates conversions by conversion time for off-Meta events and by impression time for on-Meta actions; other tools date by order or session; time zones can differ | Same-day gaps either way; weekly totals reduce it | `[M]` for API; `[S]` for advice |
| 7 | What counts as attributed | Ads Manager totals show only events attributed to a Meta account that saw or acted on the ad, de-duplicated; Events Manager shows most events received | Ads Manager lower than Events Manager | `[M]` |
| 8 | Deleted ad sets | The default view hides deleted ad sets and ads | Ads Manager lower unless the Delivery filter is used | `[M]` |
| 9 | Unique metrics and sampling | Unique metrics are de-duplicated and may use sampled data, so breakdowns need not sum to totals | Small, either way | `[M]` |
| 10 | Location inference | Meta says Google Analytics and similar tools infer a visitor's location from IP address, which VPNs and proxies hide; Meta says its aggregated reporting can be more accurate | Affects geographic reports | `[M]` (Meta's own claim) |
| 11 | Cross-device and identity | Meta can link a mobile ad view to a later desktop purchase when the person is logged in; a tool that depends on browser cookies cannot | Meta higher | `[P]` vendor explanation, untested |
| 12 | Consent, blocking and click-ID loss | Browser tools lose events when people decline cookies, block scripts or when click IDs are stripped (see [02-signals](02-signals.md)); Meta's server-side events can recover some | The other tool lower, or Meta lower if Meta's events are lost | see 02 |
| 13 | Duplicate or misfiring events | A Purchase event that fires twice, fires on page refresh, fires outside checkout (for example on draft orders created by hand) or arrives from both browser and server without a shared event ID inflates Meta's count | Meta higher | `[S]` merchant reports; deduplication rule in 02 `[M]` |
| 14 | Missing events | A Pixel removed during a theme change, or a partial server-side set-up, makes Meta lower than orders | Meta lower | `[S]` merchant reports |
| 15 | Different values | Returns, taxes, shipping, currency conversion and discounts may be counted differently | Revenue gap | `[P]` (a vendor lists these as failure points of reconciliation) |

**Worked check `[I]`.** Over 28 days a shop's ad set shows 1,000 purchases at 7-day click plus 1-day view, and the shop platform credits 780 orders to Facebook. The gap is 220, 22% of Meta's count (or 28% of the shop's). To find the kind of gap: switch the Ads Manager view to 1-day click under the comparison feature and compare it to the shop's last-click count. If Meta falls to, say, 790, the gap was mostly window and view credit (cause 1 to 3); if the gap persists at 1-day click, look for duplicated or misfiring events (causes 13, 14). A practitioner's 30-day method is the same: compare Ads Manager 7-day click purchases with shop orders for the same days in the same time zone, and compare by week if the zones differ, leaving out the most recent 7 days `[S]`.

**Tolerances.** Merchants say a gap of 5 to 10% is normal and 20 to 30% is worth investigating; others accept 5 to 15% `[S]`. These are merchant anecdotes; Meta gives no figure. Merchants also report that most large discrepancies come from duplicate events, several Pixel installs or an incomplete Conversions API set-up, more than from attribution rules `[S]`.

**Which source to trust for what `[S]`.** A community view: use Meta's numbers to optimise campaigns and the shop's records as the source of truth for revenue. Another reply points out that a matching count proves tracking is honest, not that ads are profitable: fix counts first, then judge ROAS against margin `[S]`.

**URL parameters.** Meta's Google Analytics URL Builder example uses utm_source=facebook with utm_medium=cpc, cpm or oCPM, a campaign name and optional term (audience) and content (ad variant) `[M]`. Lead ads can carry tracking parameters set in the form settings, hidden from respondents and passed to the leads file and to a customer relationship management (CRM) system or webhook; names and values must be unique and not empty `[M]`. Other naming (a creator recommends "meta_ads" as the source) is preference `[S]`.

**Decision it drives.** Investigate a gap by first fixing events (duplicates, missing events), then by window, then by view and engage credit; do not "correct" Ads Manager to equal another tool, because the two answer different questions.

**Common mistakes.** Expecting equality; summing platform claims; changing the attribution setting to make numbers match.

Sources: F48–F53, F87, F248–F250; F66; F251–F257, F79, F80, F258–F277; F194, F278–F281; F282–F295.

### 2.11 Blended metrics: MER, new-customer acquisition cost and contribution margin

**What they are and why they exist.** Every platform reports its own credit, and the credits overlap (2.10). Blended metrics sidestep the overlap by comparing totals that cannot be double-counted: total revenue and total marketing spend (MER) or total new customers (nCAC). They do not say which channel produced the sales; they say whether the business as a whole is profitable and whether it improves as spend changes. No Meta page defines MER, new-customer CAC or contribution margin; Meta's developer page for the Insights endpoint names CTR, CPC and ROAS as the key conversion and engagement metrics, without thresholds `[M]`. The definitions below are practitioner usage `[P]` with arithmetic `[I]`.

**Formulas.**

- MER = total revenue ÷ total marketing spend (all channels). Break-even MER = 1 ÷ contribution margin before advertising (as a fraction), the same logic as break-even ROAS = 1 ÷ gross margin (at a 40% margin, anything under 2.5 loses money `[S]`).
- CAC = marketing spend ÷ new customers; nCAC counts only first-time buyers; in a blended form, all spend ÷ all new customers.
- Contribution margin = revenue − variable costs (product cost, shipping, payment fees); the contribution margin after advertising also subtracts the advertising spend.

**Worked example (invented) `[I]`.** One month for an online shop: revenue USD 400,000; product cost 40% of revenue; shipping and fees 15%; marketing spend USD 100,000, of which Meta 70,000 and Google 30,000; new customers 1,200.

| Measure | Calculation | Result |
|---|---|---|
| Contribution margin before ads | 400,000 × (1 − 0.40 − 0.15) | USD 180,000 (45%) |
| Contribution margin after ads | 180,000 − 100,000 | USD 80,000 (20%) |
| MER | 400,000 ÷ 100,000 | 4.0 |
| Break-even MER | 1 ÷ 0.45 | 2.22 |
| nCAC (all spend over new customers) | 100,000 ÷ 1,200 | USD 83.33 |
| Meta's reported ROAS (7-day click) | 4.0 | Meta claims 70,000 × 4.0 = USD 280,000 |
| Google's reported ROAS | 5.0 | Google claims 30,000 × 5.0 = USD 150,000 |
| Sum of platform claims | 280,000 + 150,000 | USD 430,000, which is 30,000 more than total revenue of 400,000 |

The platforms claim more than the shop earned; MER 4.0 against a break-even of 2.22 says the business is profitable overall. Neither fact says Meta's 4.0 is real. A decision based on MER: raise Meta spend by 20% (USD 14,000) and check one to three weeks later whether revenue rose enough to keep MER above break-even. Suppose revenue rises to USD 415,000 and spend to 114,000: MER = 3.64, still above 2.22, and the marginal return of the extra spend is (415,000 − 400,000) ÷ 14,000 = 1.07, below the break-even of 2.22 `[I]`. The blended number looked healthy while the extra dollars lost money, which is why a marginal view (the change in revenue per extra dollar) is the number to watch, and why an experiment is stronger than either.

**Incrementality factors.** Practitioners combine experiments with platform data through a ratio: IF = incremental sales ÷ platform-reported sales, and iROAS = platform ROAS × IF `[P]`. Worked check with the lift example of 2.7 `[I]`: attributed ROAS 5.33 × IF 0.30 = 1.60, the incremental ROAS found by the experiment. An IF above 1.0 means the platform understates the effect, below 1.0 that it overstates it. Published benchmarks of these factors, and of MER and contribution margin, come from agencies and vendors; they are in section 3 with their samples. The sources do not say whether any benchmark contribution margin is measured before or after advertising cost, so compare your own number only with a benchmark that states its definition.

**Decision it drives.** Set targets on contribution margin and MER, check platform ROAS against them using a factor from your own experiments, and use new-customer cost to tell whether growth comes from new people or from re-crediting existing customers `[I]`.

**Common mistakes.** Judging a campaign on blended numbers when the question is which campaign to cut; using a benchmark without checking its definition of margin; confusing a rising MER with proof that the last increase in spend worked.

Sources: F296; F297–F300; F259, F260, F267.

### 2.12 What the research literature says about observational and experimental measurement

The papers below are Meta-authored or co-authored unless stated; only abstracts or summaries were read for most, which limits detail `[E]`.

**Observational methods versus experiments (Gordon, Moakler and Zettelmeyer and co-authors).**

- A 2019 paper found that observational methods often fail to recover the effects that randomised advertising experiments on Facebook produce `[E]`.
- "Close Enough" (arXiv, October 2022) used 663 large Facebook experiments with more than 5,000 user-level features and tested double/debiased machine learning (DML) and stratified propensity-score matching (SPSM), two methods that adjust for differences between exposed and unexposed people. Median lift in the experiments: 29, 18 and 5% at the upper, middle and lower reported points; DML estimated 83, 58 and 24%; SPSM 173, 176 and 64%. The authors conclude non-experimental methods are not a reliable substitute for randomised tests in this setting; DML beat SPSM but neither reliably `[E]`.

Reading `[I]`: at the middle point the DML estimate is 58 ÷ 18 = 3.2 times the experimental value, and SPSM 176 ÷ 18 = 9.8 times. The adjusted observational methods overstated the effect, and by a lot, even with thousands of features describing each person. This is the quantitative form of section 2.1.

**Predicting incrementality (PIE).** "Predicted Incrementality by Experimentation" (arXiv 2023, version 2 of 1 April 2026; NBER working paper 35044, April 2026) learns a mapping from campaign features to causal effects using experiments, and applies it to campaigns that were not experiments `[E]`.

| Finding | Value |
|---|---|
| Experiments used | 2,226 Meta ad experiments with at least 1 million users in the test group and at least 5,000 test conversions |
| Fit for incremental conversions per dollar (out-of-sample R squared) | 0.88 for PIE versus 0.19 for 7-day last-click |
| Wrong decisions against the experiment | PIE disagrees with the experiment-based decision in 8 to 12% of campaigns; 7-day last-click in 12 to 20%; lower-funnel campaigns 19.0% versus about 12% at the median threshold |
| Learning curve (R squared) | 0.37 with 50 experiments, 0.72 with 400, 0.81 with 1,600, 0.88 with all |
| Generalisation | 0.87 for new campaigns from advertisers in the training data; 0.72 for advertisers absent from it |
| Last-click error | One-sided: fewer false negatives and many more false positives; the rate varies by platform (search versus display) |
| Deployment | The authors state PIE is in production at Amazon Advertising, not Meta `[E]` |

Decision rule used in the paper `[E]`: a campaign succeeds if its incremental conversions per dollar (ICPD) exceed a threshold equal to the inverse of the break-even profit per conversion, set at 50 to 150% of the vertical and funnel median. Example `[I]`: if profit per conversion is USD 25, the threshold is 1 ÷ 25 = 0.04 incremental conversions per dollar, which is USD 25 of spend per incremental conversion. The authors also find that features computed after the ads ran (test-group outcomes, exposure rate, last-click conversions) are not valid as causal controls but do predict incrementality, and conclude that last-click is not a valid incrementality estimate on its own but carries information when calibrated against experiments `[E]`.

**Offsite data (Wernerfelt, Tuchman, Shapiro and Moakler; NBER 32765, August 2024; Marketing Science 2025).** An experiment across more than 70,000 advertisers measured how much ad effectiveness depends on offsite tracking data (Pixel and similar). Median cost per incremental customer at baseline was USD 38.16; with the median loss of effectiveness from losing offsite data it rose to USD 49.93, an increase of 31% (49.93 ÷ 38.16 = 1.31 `[I]`). Ads using offsite data produced more long-term customers per dollar and losing it hurt small advertisers disproportionately `[E]`. Two of four authors were Meta employees at the time; the scenario is removal of offsite-data optimisation, not switching off a single tool `[E]`.

**Divergent delivery (Braun and co-authors, Journal of Marketing 2025).** Platforms deliver ad variants to different, undetectably optimised user mixes, so A/B comparisons of content also measure targeting `[P]` (no Meta author shown).

**Marketing measurement in practice.** A Meta white paper summarised by a trade site proposes a "ladder of incrementality": rules-based attribution at the bottom, MMM and multi-touch attribution in the middle, randomised experiments including Conversion Lift at the top; and three competencies: calibration, regular experimentation and measurement-informed delivery `[P]` (the paper was not read). A research firm survey, cited second-hand, found advertisers use on average 3.8 measurement solutions, 55% have seen contradicting results and 51% of those default to the most credible internal source `[P]`.

**Privacy-preserving designs.** Meta-authored papers describe how experiments can be run without a central data store: a 2021 private lift protocol (secret-shared joins, multi-party computation, differential privacy noise on the released lift and interval) and a proposal called Interoperable Private Attribution (IPA) for browsers and devices (match keys encrypted to a three-party helper network, privacy budgets, last-touch attribution only); IPA is a proposal, not deployed, and the World Wide Web Consortium (W3C) and browser reviews of it were closed or deferred (a W3C review in March 2023 closed as overtaken; Mozilla closed its issue as "defer" in June 2024) `[E]` `[P]`. Meta states that Robyn needs no personal data `[E]`. The current Meta lift product may differ from the 2021 protocol.

**Decision it drives.** Treat experiments as the reference, calibrate shortcuts against them and re-calibrate regularly, because the gap between a shortcut and an experiment varies by platform, vertical and funnel stage.

The studies below are practitioner or creator studies on whether Meta is incremental; their figures are also in the tables of section 3.3. They are vendor-selected samples and opinions, and none replaces the research findings above `[P]`.

**What the new practitioner studies say, in plain words.**

1. **Meta tends to be more incremental than click-only reporting shows.** In Haus tests on direct-to-consumer (DTC) brands, Meta generated USD 115 of incremental revenue for every USD 100 of platform-attributed revenue under a 7-day click window `[P]`. This restates the "15% under-reports" figure (3.3) with the underlying ratio. An agency quotes figures pointing the other way for retargeting: retargeting incremental return on ad spend (iROAS, incremental revenue divided by spend) often runs 40–70% below platform-reported figures (agency) `[P]`, and platform ROAS overstates true value by 25–40% (a figure the agency quotes from Measured, no sample or period given) `[P]`. These do not contradict each other if the first is an average over all Meta campaigns and the second concerns retargeting `[I]`.
2. **Part of Meta's effect shows up outside the brand's own web shop.** In Haus tests of multi-channel brands about 32% of Meta's total impact went to non-DTC sales such as Amazon or retail `[P]`. One brand (Fresh Clean Threads) saw a 23% lift in Amazon sales and a 21% lift in DTC sales; counting omnichannel impact raised total iROAS by 14% over DTC-only iROAS `[P]`. A **halo** is a sales effect outside the measured channel; here it is the sales in other channels that Meta advertising appears to cause.
3. **Funnel position changes what the numbers show.** Haus reports that mid-funnel Meta campaigns had 14% lower DTC iROAS but 9% higher post-treatment lift, 70% more non-DTC halo and a 78% new-customer share against 67% for lower-funnel campaigns `[P]`. Upper-funnel campaigns delivered a 138% non-DTC halo for the brands that adopted them `[P]`. The two halo figures (70% and 138%) come from different groupings and are not reconciled. Upper-funnel campaigns received about 6% of budgets in that data `[P]`. Advantage+ showed 51% non-DTC sales lift against 43% for manual, and Advantage+ tended to over-report revenue against manual while mid- and upper-funnel campaigns under-reported lift when measured only by DTC outcomes `[P]`.
4. **Typical incremental return.** A Stella study of 46 DTC brands, quoted by an agency, found most Meta iROAS between 1.84x and 3.18x (study date not given) `[P]`. An agency's DTC benchmarks put cold Meta prospecting typically at 1.5x to 3x ROAS and retargeting often above 5x on platform-reported figures `[P]`; a likely reason retargeting looks so strong on reported figures is that it is credited with sales that would have happened anyway (the argument of 2.1) `[I]`.
5. **Moving spend out of a high-ROAS retargeting campaign raised blended results for one brand.** A home-goods DTC brand's blended MER (marketing efficiency ratio, total revenue divided by total marketing spend) rose from 1.9x to 2.7x in 90 days after spend left a 6x-ROAS retargeting campaign (one brand, author's own agency) `[P]`. The arithmetic: 2.7 ÷ 1.9 = 1.42, a 42% rise `[I]`.
6. **How often to test.** Practitioners disagree on cadence: one holdout every quarter starting with retargeting (agency), quarterly for accounts spending $100K+ a month (agency), and a retest of every major channel every six months or after a big creative or budget shift (agency) `[P]`. Meta gives no cadence.

Why the decision rule above still holds `[I]`: all of these are samples that chose to test; none of them tells your account what its own lift is. Use them as priors (starting guesses), then run your own holdout.

Sources: F3, F301–F307, F173, F308–F315, F4–F6, F316–F354; F191, F355–F358; F208; F675–F686, F876–F884, F888, F889, F891

### 2.13 Cash on delivery, cancellations and orders Meta cannot see

**What it is.** In a [**cash-on-delivery**](14-glossary.md#cash-on-delivery) (COD) market the buyer pays the courier when the parcel arrives, so an order can be placed, counted by Meta as a Purchase, and then refused, cancelled or returned. The problem is the gap between *placed orders*, which is what the Pixel and the Conversions API report, and *kept orders*, which is what pays the business. Meta's number is a count of events sent, not of money received `[I]`.

**Meta documents no way to reverse a Purchase `[M]`.** The server-event and customer-information pages read describe no update, correction, negative-value or refund event for a Purchase; those pages were checked for such an event and none was found, so this is a statement about what the pages say, not proof that no mechanism exists. The Cancellation and Refund API is a different thing: it belongs to Meta's commerce platform, posts cancellations (for unshipped items or orders) and refunds (for shipped items) against a commerce order ID, and has no Pixel or Conversions API event; its page says nothing about ads measurement or attribution. It therefore does not change what an ad campaign counts `[M]`. A second Purchase event with the same name and ID within 48 hours is merged with the first, not subtracted from it `[M]`.

**Time limits that matter `[M]`.** Offline-type server events may carry an `event_time` up to 7 days before sending, and one older event rejects the whole request; `order_id` is the default deduplication key for such events, for at most 7 days; a delayed predicted-value event must arrive within 7 days of the conversion ([02-signals, 2.14 and 2.18](02-signals.md); [04-bidding-budget, 2.3](04-bidding-budget.md)). Web and app delay limits are in [02-signals, 2.9](02-signals.md). A cancellation that happens after these windows cannot be fed back as a later event in any documented way `[I]`.

**Why placed orders overstate kept orders in COD markets `[I]`.** Three steps. First, COD removes the payment step, so the commitment at checkout is only a form. Second, a refused or unreachable buyer produces a Purchase that was already counted. Third, because the system optimises for the event it receives ([01-system-model](01-system-model.md)), it is rewarded for people who place orders, including people likely to refuse at the door. Worked example `[I]`: 1,000 reported Purchases at USD 8 each, 25% of orders not accepted at delivery. Kept orders are 750, so cost per kept order is USD 8 × 1,000 ÷ 750 = USD 10.67, not USD 8. If the same buyers also cost a return shipping fee, the gap widens.

**What is published about Vietnam `[P]`.** No published source found gives cancellation or return rates for cash-on-delivery orders in Vietnam by category (food, grocery or other). What exists is thin and second-hand: a 2022 market-research figure cited on a government trade ministry page puts COD at over 80% of e-commerce payments and returns at roughly 15% to 20% of COD orders, not split by category; a COD-form vendor gives failed-delivery rates of 25% to 30% nationally, lower in the two largest cities when orders are verified, with no method; carrier and vendor blogs describe the mechanics (retries before return, two shipping fees lost on a refusal) without rates. The vendor and the ministry figures differ and were not reconciled. There is also no published Vietnam Meta CPM series by month and no published effect of the Tết (Lunar New Year) holiday or of 11.11 and 12.12 on Meta costs; global vendor benchmarks do not carry a Vietnam split and one vendor's Vietnam CPM figure disagrees with global medians several-fold. Use the advertiser's own data for all of these and label it as one account's data `[P]`.

**Options, in order of effort `[I]`: test in the account.**

| Option | What to do | What to watch |
|---|---|---|
| Optimise on an event closer to a kept order | If the business can send an event that happens only after the order is confirmed (a confirmation call answered, a deposit paid, a shipped or delivered status), send it as the optimisation event, provided it arrives within the time limits above and enough of them occur each week (about 50, per [01-system-model](01-system-model.md)) | Volume falls and delay rises; a late event may fall outside the attribution window (2.4); keep Purchase running as a second event for comparison |
| Keep Purchase, judge on net orders outside Meta | Leave the optimisation as it is, and compute cost per kept order = spend ÷ orders delivered and paid, from the shop or courier data, per week | The system still optimises for placed orders; the judging is better, the delivery is not |
| Report paid-attributed against total orders | Track two numbers side by side: orders Meta attributes to the ads, and all orders in the shop for the same dates; the ratio, and its drift, is the reconciliation figure (2.10) | A ratio that moves with COD refusal rates will move without any change to the ads |

**Lift cells and the retargeting question `[M]`.** Conversion Lift is set up through the `ad_studies` endpoint as randomised test and control cells of Accounts Centre accounts. On the percentages the guide says two things: its parameter table says treatment plus control must equal 100, its text that the sum across test groups normally should equal 100. Several test cells can share or have separate controls, and randomisation cannot change once the study starts. Results compare conversions, converting accounts and available sales revenue between test and control. The guide read does not describe retargeting or existing-customer incrementality as a named case and describes no holdout for an audience segment: the only segmentation shown is the cell structure. For retargeting inside Advantage+ campaigns, Meta's pages offer an optional list of existing customers and a cap on the share of budget spent on them, with a note that a lower cap may raise cost per conversion; no measurement of retargeting incrementality was found `[M]`. One agency reports, from its own six accounts, that retargeting and very narrow segments had the lowest share of conversions credited as incremental by Meta's incremental attribution setting; that is Meta's model, not a holdout `[P]`.

**A retargeting test design `[I]`: test in the account.** Build one campaign that reaches only the retargeting audience (visitors and past buyers) as its own cell, and another campaign cell for everyone else, so that the retargeting audience can be held out by itself. Measure with Conversion Lift if the account is eligible (2.7), otherwise with a geo holdout (2.8) in which the retargeting campaign is switched off in some regions. Compare incremental conversions per cell, and judge the result on kept orders rather than placed orders in a COD market. If the account cannot set an audience-only holdout in the lift tool, say so and use the geo design; Meta's pages do not state whether it can.

**Decision it drives.** Which event to optimise for, what target cost to set (a target on placed orders is easier to meet than the business needs), and whether retargeting spend earns sales that would not have happened anyway.

**Common mistakes.** Treating a cancelled or refused order as removed from Meta's count; setting a cost target on placed orders; reading a high paid-attributed share of orders as proof that ads caused them; using a lift test that covers all spend to conclude about retargeting alone.

Sources: F359–F369; F370–F382, F929.

### 2.14 Product category and multi-platform catalog pages

These pages belong mainly to [07 — Catalog and commerce](07-catalog-commerce.md), which covers them in full; they are summarised here because they share keywords with measurement. No page read says that catalog attributes change how conversions are counted or attributed; the link is indirect: a catalog that Meta can read and match supplies the products your conversion events refer to `[I]`. What follows is a short list of the rules a measurement reader may meet, without repeating that module.

**Page-owned catalog API.** A **Page-owned product catalog** is a catalog tied to a Facebook Page. The API for creating one currently has limited functionality and restricted access `[M]`. Only the commerce vertical is supported (it is the default); any other value makes the call fail `[M]`. The `name` field is required `[M]`. The call needs a user access token with permission to manage catalogs and Pages, and calls must include a token with catalog-management and page-metadata permission `[M]`. Without `business_id`, the API creates a catalog only for the Page in the URL; with both `business_id` and `business_metadata` it creates a catalog linked to the business and the Page and shared with the agency `[M]`. If the `agency` parameter is given, both `business_id` and `permitted_tasks` inside it are required; `permitted_tasks` must be 240588526848665 to manage or 2015469438531460 to advertise `[M]`.

**One catalog across Ads, Instagram and commerce.** Meta recommends one catalog for Ads, Instagram and commerce, so that offsite and onsite signals feed the same products `[M]`. If you manage the catalog for sellers alone, keep only one catalog in use `[M]`. Scheduled feed uploads or the Feed API create, delete and update Ads product information; commerce needs more fields than Ads, including google_product_category, inventory and category-specific details such as size, colour and gender `[M]`. Platforms should not override product details that affect both Ads and commerce (price, images, title) without agreement from the catalog-owning seller; agree updates with sellers to avoid inconsistent data `[M]`. If an Ads vendor can provide the commerce details, it should; use the Batch API for commerce details because inventory updates may need to be real-time `[M]`. Set up variants correctly from the start, all under the same group ID `[M]`.

**Update-only feeds and variants.** An update-only feed file must include the ID column; later columns are optional and depend on what you update `[M]`. For a one-time update choose "Update Your Data Feed" then Upload File; for a scheduled supplementary update choose Update Schedule and add the file URL; settings are in Data Sources in Commerce Manager, and for a Shopify feed you add the update feed under Data Feeds or through the Feed API `[M]`. If Shopify updates a field you included in your update feed, that information is overridden `[M]`, so a field you rely on measuring (for example a price) can change under you. For variants, every variant field (size, colour, gender, pattern) must be populated for all variants sharing an `item_group_id`; custom variants can use `additional_variant_attribute`; a parent SKU with an empty colour field used as a product is an incorrect setup; a tee-shirt in 3 sizes and 4 colours is one group of 3 × 4 = 12 variants `[M]` `[I]`.

**Category pages and feed formats.** Meta advises providing all recommended attributes for Baby & Kids, Health & Beauty, Clothing and Accessories, and Jewellery and Watches, saying they improve the buyer experience; for Electronics, attributes listed as recommended are optional `[M]`. The Home Decor & Furniture category covers home goods, furniture, bedding, large appliances and cleaning supplies `[M]`. Format rules repeat across pages: sizes and lengths are a number plus one unit (mm, cm, m, in or ft); weights a number plus one unit (mg, g, kg, oz or lb); storage and memory a number plus KB, MB, GB or TB; speeds Hz, KHz, MHz or GHz; digital zoom a plain number (20X is rejected); resolution a bare number (1080p counts as 2 MP, UHD or 4K as 8 MP); list-type values in one field are quoted and comma-separated; yes/no fields such as `is_assembly_required` take yes or no `[M]`. Some page examples contradict their own type rows (for example `release_date` must be MM-DD-YYYY although a sample reads 9/19/2019; TV `screen_size` is typed integer but samples show units), so check feed validation messages `[M]`. Metadata tags in feeds are optional; they let Meta attribute a catalog to your app and are not needed after the first upload `[M]`.

Sources: F551, F689–F707, F709–F715, F736–F766, F814–F835

## 3. Practitioner evidence

Every row here is a named practitioner, agency, vendor or trade-press report. Where the source sells a measurement tool the Conditions column says "vendor": such sources have an interest in showing that platform numbers are unreliable or that their tool is needed, and sample selection is usually not described. No row is independent of the seller unless stated. None of the figures can be added together or compared across rows, because the methods, periods and definitions differ.

### 3.1 Attribution settings

What the evidence amounts to: practitioners agree that the March 2026 change moved reported click-through conversions towards link-click conversions and closer to third-party counts, that view-through is the most generous and least certain credit, and that the choice of window changes reported volume a lot; they disagree about which setting to use by business type, and the evidence is single accounts.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Loomer (practitioner guide, March 2026) | New website-conversion ad set defaults to 7-day click, 1-day engage-through, 1-day view-through, standard model, all conversions; 28-day click only in the comparison view. Keeps engage-through for purchases; removes it for lead events with no click to a form and for remarketing audiences; 7-day click for purchases, 1-day click for free-offer events; moving from 7-day to 1-day lowers reported volume | Practitioner reading of the screen; Meta UI names not checked | Adds a default Meta's pages do not state; disagrees with Meta's recommendation of engage-through for lead events (2.2) |
| Loomer (March 2026) | View-through is the most controversial setting and most likely source of inflated results: a conversion may come from an impression never seen, typically remarketing to email or cross-channel customers converting within a day. Link clicks as Meta defines them include click-to-call, click-to-message and lead-form clicks | Opinion of one practitioner | Agrees with the mechanism in 2.1 |
| Loomer (March 2026 browser read) | Video engaged view cut from 10 to 5 seconds; 1-day engaged view for image ads no longer available (a banner in the ad set); engaged view available when maximising value as well as conversions | Single browser read; a Meta page was not read | Agrees on the 5-second threshold; the image-ad claim is not confirmed by a Meta page |
| PPC Land, October 2025 (quoting Meta documentation) | Clicks "may include" likes, shares and saves | Trade press quoting documentation | Describes the pre-March 2026 click definition |
| Trade press relaying a Meta statement, March 2026 | Click-through conversions may visibly decline for advertisers whose conversions came from shares and saves | Relayed statement | Agrees with 2.2 |
| WeltPixel (vendor), 2026 | Use Compare attribution settings to judge trends across the change date | Vendor | Agrees with 2.5 |
| One shop, video review, 30 days, EUR 2,929 spend | 28-day click EUR 10,444 (ROAS 3.57); 7-day click EUR 9,690 (3.31); 1-day click EUR 8,094; 1-day view alone EUR 8,016; break-even ROAS 2.24; every window cleared break-even. Over the full account (EUR 3,737 spend) default setting gave EUR 23,072 sales (6.17) and EUR 6,578 profit; 7-day click gave 4.09 and EUR 3,094 profit; one campaign lost EUR 24 on 7-day click and made EUR 146 on the default. A EUR 15 catalog campaign: EUR 5.81 click sales and EUR 10.26 view sales | One account; not a sample | Shows the window effect in 2.3 on real figures; says nothing about cause |
| Same creator, November | 1-day click campaigns took about 4 days to start spending; waiting 4 days before concluding they fail | One account | Consistent with the learning-phase logic in 01 |
| Creator (speaker's own data) | Triple Whale and Northbeam showed click-based attribution unchanged after the March update | Speaker's account data | Third-party tools use their own rules (2.10) |
| Haus (vendor), 13 August 2025 | Advises continuing to test Meta attribution changes and avoiding wholesale budget shifts until lift is solid and repeatable | Opinion; article on Meta incremental attribution | Agrees with Meta's advice to evaluate with a measurement method; Meta gives no budget rule |

Sources: F28–F32, F383, F384, F33–F36, F84; F385–F390, F40, F41, F391–F397; F561

### 3.2 Incremental attribution

What the evidence amounts to: single accounts and vendor tests disagree about whether the incremental model outperforms the standard one, and the same vendor's result reversed between two periods.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Meta Newsroom, 2026-01-28 `[M]`; also stated by Meta's CFO on the Q4 2025 earnings call the same day `[E]` | Meta's own claim: the latest Q4 model rollout drove a 24% rise in incremental conversions versus standard attribution, and the product reached a multi-billion-dollar annual run-rate seven months after launch | Meta-reported; no method, baseline or period published | Not independent; the creator's 24% (section 4.1) quotes this statement |
| LiftLab, 2025 | Meta added incremental attribution to Ads Manager in April 2025 as a reporting column and an optimisation setting; availability depends on account eligibility | Trade source; Meta's date not read | Meta's pages give no date |
| WeltPixel (vendor), 2026 | Chosen at campaign set-up and not changeable after publishing; campaigns typically report fewer conversions at higher cost | Vendor; Meta rule cited, not read | The "cannot change" rule is unconfirmed by Meta (2.6) |
| WorkMagic (vendor), 2026 | Two modes: optimisation (Sales or catalog sales campaign, under performance goal) and measurement (Compare attribution settings); says Meta handles test design with holdouts; says the model misses halo effects on other channels | Vendor | Meta says the model uses predictions, not holdouts; the vendor disagrees with Meta on the mechanism |
| Creator quoting Meta, account data shown | One account: 330 incremental purchases versus 417 on 1-day view and 473 on 7-day click; regular ROAS 15.77 versus incremental ROAS 2.85. A client in April 2025: GBP 2,800 spend, GBP 136,000 standard sales (ROAS 48) and GBP 68,500 incremental (24) | Single accounts | Shows the standard setting reporting about 1.4 times the incremental purchases (473 against 330) and 5.5 times the incremental ROAS figure (15.77 against 2.85); whether the incremental column is right is not tested |
| Haus (vendor) | Head-to-head, incremental versus standard, ratio of incremental return: 0.80 for July 2024 to June 2025 (standard better) and 1.26 for July 2025 to June 2026 (80% range 1.11 to 1.43); pooled across all tests 1.11. Direct-to-consumer brands 1.38 (from 0.94); omnichannel 1.02 (from 0.76). A "43% success rate" in head-to-head tests as the model reached general availability, success undefined | Vendor's own experiments, "geo-mean" pooling, limited sample, sample sizes not given | Reverses between periods: the sources leave the question unsettled; test in your own account |
| WorkMagic and an author, April 2025 (same figure) | 37.7% of purchases credited under 7-day click plus 1-day view were not incremental, 12% under 7-day click alone, and 9.4% of extra purchases were incremental but not credited under 1-day click | Unnamed sample "of millions in spend"; the analysis could not be located | Not verified |
| Haus (vendor), 13 August 2025 | Javvy Coffee: a top-of-funnel Meta campaign was over 13 times more incremental than the brand's bottom-of-funnel efforts | One brand; period not stated; vendor | Meta says only that the model may drive more incremental conversions; this is a campaign-level comparison, not a test of the model |
| Haus (vendor), 13 August 2025 | Early tests of the Incremental Attribution setting beat standard settings 43% of the time | Early tests; sample and period not stated; the later, revised figures are in the rows above | Partly supported: the later rows above show the result reversed over time |
| Top Growth Marketing (agency), 17 November 2026 | Last-click under-values Meta by 31% at the median, quoted from Meta's white paper as reported by PPC Land | Second-hand quote | The 31% (white paper) is Meta-authored |
| Top Growth Marketing (agency), 17 November 2026 | Required incremental share = 1 ÷ (reported ROAS × margin): 67% at 3x ROAS, 50% at 4x, 33% at 6x with a 50% margin; incremental ROAS above 2 is profitable at 50% margin | Author's rules | Not Meta guidance; consistent with the break-even ROAS in 2.7 |
| Top Growth Marketing (agency), 17 November 2026 | Meta reported 46% average lift across 37 Conversion Lift studies in 2024 for campaigns using Incremental Attribution | Second-hand, via PPC Land; metric undefined | Conflicts with the statement "no measurement published"; unverified |

Sources: F398, F399, F97, F96, F400, F401, F98, F402, F403; F404–F411; F412; F590–F595, F650

### 3.3 Experiments and holdouts

What the evidence amounts to: vendors treat platform lift tests as credible within their scope, note their limits, and publish aggregate results of many tests that point to Meta being more incremental than click-only reporting shows on average, with large variation by campaign type.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Triple Whale (vendor) | Conversion Lift is user-level randomised; a 10 to 20% holdout is "ideal"; outputs lift, incremental conversions, interval, iROAS and cost per incremental conversion; set-up in Ads Manager but a representative is "highly recommended"; modes "Balanced approach" (first tests) and "Manual" | Vendor | Agrees with 2.7; holdout size is opinion |
| Sellforte (vendor, 2026) | A properly powered Conversion Lift test is credible causal evidence for the audience, campaigns, conversion definition and period measured; advertisers cannot audit the assignment; failure points include tracking gaps, duplicate events, returns, taxes, currency, cross-device matching, too small a holdout, too many cells; post-test conversions may fall outside the window | Vendor; unpublished data | Agrees; adds a checklist |
| Haus Meta Report (vendor, July 2025; restated 19 May 2026) | 640 Meta experiments on its platform since the start of 2024; average advertiser about USD 14M a year on Meta; average lift about 19% on the primary KPI; 77 of the 100 highest-lift experiments were Meta tests; click-only 7-day reporting under-reports incrementality by 15% on average (USD 115 incremental per USD 100 of 7-day click direct-to-consumer revenue) | Brands that chose to test; direct-to-consumer; computed on 7-day click plus 1-day view unless noted; vendor | Meta's reported value is higher than click-only figures on average; the sample is selected |
| Haus Meta Report | Advantage+ versus manual head-to-head: Advantage+ had 12% lower direct-to-consumer iROAS at 18% lower daily spend; 58% of brands had higher iROAS on manual; Advantage+ over-reported revenue by 12 percentage points on average | Vendor; one campaign-type finding | See [03-campaign-structure](03-campaign-structure.md); no independent test found |
| Haus | Mid-funnel optimisation: 14% lower iROAS at 85% lower spend; under 5,000 purchases a week the gap is about 5%. Moving from a skewed mix (over 75% in one type) to about 50/50 saw 18% lower iROAS by the end of the post-treatment window (average of about a dozen brands) | Vendor; small samples | Adds a design question; unreplicated |
| Haus, March 2026 | Working ranges: minimum about 14 days per test; 7 to 10 days for fast-converting apps and offers; Meta conversion campaigns 3 to 4 weeks plus a post-treatment window; reach campaigns 6 to 8 weeks. A post-treatment window raised incremental ROAS by 79% on average for YouTube experiments | Vendor working ranges, not Meta guidance | Meta gives no lift duration; A/B only (7 to 30 days) |
| WorkMagic (vendor) versus Haus | Opposite-direction claims on click windows: WorkMagic says 12% of 7-day click purchases were not incremental; Haus says 7-day click under-reports incrementality by 15%. Different measures (share versus ratio) | Neither can be verified | The same-direction conclusion cannot be drawn |
| Top Growth Marketing (agency), 17 November 2026 | Control group needs about 1,650 purchases for a 10% lift, 430 for 20%, 200 for 30%, 80 for 50%; test group about 520 for 20%; about USD 17,500 of test-cell spend at a USD 33.80 cost per purchase | 95% confidence, 80% power; DTC brands; 19-brand benchmark | Meta gives only a feasibility guide; the small example in 2.7 fits |
| Top Growth Marketing, 17 November 2026 | Minimum 14 days plus days to purchase, ceiling six weeks | DTC brands; opinion | Meta recommends at least 28 days for Conversion Lift (2.7); A/B tests run 1–30 days, 7 recommended |
| Top Growth Marketing, 17 November 2026 | Holdouts: 10–20% user-level; 15–25% of national orders geo for 4 weeks plus 2; retargeting 20% for 3 weeks; brand search paused 2–3 weeks in matched regions | DTC brands; own method; the retargeting holdout is the author's own test | Not Meta guidance; the retargeting design agrees with the cell design in 2.7 |
| Top Growth Marketing, 17 November 2026 | Below about USD 500 a day, user-level lift studies struggle; test larger lifts or run longer geo holdouts | Small DTC brands | Not Meta guidance |
| Top Growth Marketing, 17 November 2026 | Check event match quality on Conversions API events before a Conversion Lift test | Opinion | Agrees with Meta's Event Match Quality requirement (2.7) |
| Flighted (agency), 4 December 2026 | USD 50K+ monthly spend; 2–4 week windows; fewer than 100–200 conversions a week often miss significance; holdout 10–20%; avoid significant changes once live | Ecommerce and B2B SaaS; no sample given | Duration and size are not Meta rules |
| Triple Whale (vendor), 18 February 2026 | 10–20% holdout, larger gives stronger signal; avoid major creative, promotion or budget changes; run the full duration; use campaigns with enough volume; small or new campaigns often unreliable; if lift is minimal, spend may be better deployed elsewhere | No own test data given | Agrees with the common mistakes in 2.7; holdout size is opinion |
| Haus (vendor), 13 August 2025 | 640 Meta experiments; average lift about 19% on the primary KPI; Meta held 77 of the top 100 highest-lift experiments across channels; in 96% of account-wide Meta studies significant lift was detected by the midpoint | Haus platform; brands that chose to test; period not stated | The first three are in the Haus Meta Report row above; the 96% midpoint figure is new. It suggests most account-wide studies show significant lift by the halfway point, which does not make stopping at the midpoint safe `[I]` |
| Haus, 13 August 2025 | Head-to-head: manual averaged 32% post-treatment lift against 17% for Advantage+; Advantage+ iROAS was 12% lower with 18% lower daily spend; Advantage+ beat manual 42% of the time | Head-to-head tests; period not stated | The 12% and 18% are in the Haus rows above; 42% is consistent with the "58% of brands higher iROAS on manual" (100 − 42 = 58) `[I]` |
| Haus, 13 August 2025 | Moving from a focused approach to a 50/50 split of manual and Advantage+ saw an 18% fall in iROAS; the author recommends concentrating spend on the best-performing type; Advantage+ is about 39% of spend in typical large portfolios and nearly all large advertisers adopted it by 2024; mid-funnel testing frequency rose 121% | Haus customer data | The 18% matches the Haus rows above; the rest is further context |
| Haus (vendor), 13 August 2025 | USD 115 incremental revenue per USD 100 of 7-day-click DTC revenue | DTC brands; 7-day click; period not stated | Agrees with 3.3 (15% under-report) |
| Haus, 13 August 2025 | About 32% of Meta's total impact went to non-DTC sales in multi-channel brands | Brands with Amazon and retail; period not stated | Meta pages do not describe halo; new |
| Haus, 13 August 2025 | Mid-funnel: 14% lower DTC iROAS, 9% higher post-treatment lift, 70% more non-DTC halo, 78% new customers vs 67%; upper-funnel: 138% non-DTC halo and about 6% of budgets; Advantage+ 51% non-DTC lift vs 43% manual; mid-funnel testing up 121% | Customer campaigns; funnel stage grouping | Only the 14% is in the Haus rows above |
| Haus, 13 August 2025 | Fresh Clean Threads: 23% Amazon lift, 21% DTC lift, total iROAS up 14% with omnichannel; Mejuri: upper-funnel tactics drove 11% of new revenue in the test | Single brands; period not stated | Single cases |
| Haus, 13 August 2025 | Advantage+ over-reports revenue; mid- and upper-funnel under-report when only DTC outcomes are counted | Campaign data | Section 3.3 has Advantage+ over-report by 12 percentage points |
| Top Growth Marketing (agency), 17 November 2026 | Cold prospecting 1.5x–3x ROAS and retargeting often over 5x; one home-goods brand's MER rose 1.9x to 2.7x in 90 days after moving spend out of a 6x-ROAS retargeting campaign | Author's benchmarks; one brand | Not Meta guidance |
| Flighted (agency), 4 December 2026 | Stella study of 46 DTC brands: most Meta iROAS 1.84x–3.18x; retargeting iROAS often 40–70% below platform-reported; platform ROAS overstates value by 25–40% (from Measured); quarterly testing reasonable at $100K+ a month | Quoted figures; no sample or period for two of them | Second-hand |
| Top Growth Marketing, 17 November 2026 | Retest every major channel every six months or after a big creative or budget shift | Opinion | Not Meta guidance |

Sources: F192–F196, F413–F416, F197, F417–F431; F432; F640–F649, F651–F665, F876–F883, F886, F887, F892, F893; F675–F686, F876–F889, F891

### 3.4 Geo tests and third-party incrementality

What the evidence amounts to: vendor and agency tests report platform ROAS both under and over the incremental result; there is no uniform direction, which supports testing in your own account.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Lebesgue (vendor), UAE test, 22 July to 3 September 2026 | USD 6,695 Meta spend; comparison markets Singapore and Switzerland grew 2.02x; conservative incremental revenue about USD 7,693 (33% of UAE revenue USD 23,344); difference-in-differences about USD 9,711; first-party attributed UAE revenue by window: 1-day USD 7,333, 7-day 9,947, 14-day 9,831, 30-day 9,493, lifetime 6,650. About 79% of the revenue came from first-time customers | Single market; vendor | Incremental figure lies between the 1-day and 7-day attributed figures in this case |
| Common Thread Collective (agency), Q1 2026 | 299 direct-to-consumer brands with spend on all 90 days; USD 231M paid media against USD 1.01B revenue; median MER 4.23x; median contribution margin 29.3% (the sources do not say before or after ad cost). Meta acquisition campaigns: platform ROAS 1.83x (7-day click), incrementality factor 1.13x, iROAS 2.07x; Meta took about 59% of benchmark ad dollars and a median 72% of each brand's budget (10th to 90th percentile 40 to 92%). Google brand search: 19.07x, IF 0.30x, iROAS 5.72x. TikTok 4.50x, IF 0.80x, iROAS 3.60x. AppLovin 1.17x, 1.47x, 1.73x. The page gives 1.3x in text and 1.10x in a table for YouTube | Agency; factors from its own geo-holdout experiments and models; sample selection and per-channel sample not given | Meta's IF above 1.0 here (platform understates); branded search far below 1.0 (platform overstates) |
| Common Thread Collective, 2023 (podcast), about 70 weeks | Correlation with weekly new-customer revenue: Meta 7-day click 0.94; a multi-touch tool 0.95; measured incremental 0.92; "correlation is not causation" | Acquisition campaigns only; agency; do not compare with 2026 factors | Shows a high correlation does not distinguish methods |
| Hourglass Cosmetics (DV Rockerbox case), 5 May to 16 June 2025 | Geo holdout, all Meta paused in 10 DMAs; pre-test correlation 0.96 to 0.98; incremental CPA USD 130 (10.4% lift, 99% confidence); incremental ROAS 0.51 (7.9% lift, 90%); new-customer iCPA USD 190, iROAS 0.35 | E-commerce only; vendor case | Shows an incremental ROAS below 1 for one brand |
| Lifepro (WorkMagic case), January 2026 | Geo pause test across Shopify and Amazon: Meta drove 28.2% of Shopify conversions; 57.9% of incremental Meta orders occurred on Amazon; including that halo raised Meta orders 181% | Vendor self-reported | Shows why a test on one shop's data can miss effects elsewhere (2.8) |
| Darkroom (agency) | Retargeting often shows the lowest incrementality in geo tests; platform ROAS "inflated by 20 to 60%" | No data shown; figures unsourced | Not used as fact |
| Geo-design opinions | At least 12 to 15 units per side; treatment 4 to 6 weeks (5 weeks with 2 weeks pre-test and 2 post); target 80% power at 5% minimum detectable effect; holdout of 30 to 50% of regions (Sellforte); Recast: 3 to 5 weeks after a clean 4 to 8 week pre-test (2022); 90 days to 1 year of daily geo revenue for set-up | Vendors; opinions that differ | Section 2.8 design points |

Sources: F433–F443, F213–F215, F444, F297–F299, F445, F446, F300, F447, F448, F216, F217, F198, F218; F449–F454.

### 3.5 Marketing mix modelling

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Sellforte (vendor) | Its MMM imports Meta Conversion Lift studies, matches them to media activity, weights by recency and confidence and updates priors daily; open questions: how to weigh a six-month-old study and how to combine several | Vendor product description; no accuracy test | Agrees with Meta's calibration advice |
| Recast and LiftLab (vendors) | GeoLift can validate and calibrate an MMM; re-baselining advice after a platform change (2.9) | Vendors | Agrees |
| Resident (Meta case study, 29 September 2021, relayed) | Replaced first-click for prospecting and last-click for retargeting with Robyn plus an in-house model; advantages: automatic tuning, embedded lift results | Relayed, not read | A 2021 case |
| PPC Land | Critics ask whether a platform building an MMM while receiving large budgets is independent | Opinion | Not tested |

Sources: F241, F242, F455, F243–F245, F456, F246, F448.

### 3.6 Why tools disagree

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Angler AI (competing vendor), n/d | In this vendor's account, Meta 7-day click ROAS is systematically higher than Northbeam's lifetime ROAS because Northbeam's UTM parameters are deprecated by browsers, Meta logs its own clicks, cross-device cookies break and it credits later channels | Vendor; mechanism untested | Agrees with causes 1, 3, 11 in 2.10 |
| Triple Whale; Angler AI (a competing vendor) | Same pattern; "no simple answer on which report is correct"; Meta cannot see touchpoints outside its ecosystem; the vendor tool may under-report Meta | Vendor | Agrees |
| Creator (GA4 guide, 2026) | GA4 credits direct traffic, not Meta, when a purchase happens 8 days after the Meta click | Example, not measured | Agrees with cause 2 |

Sources: F278–F281; F291, F292.

### 3.7 Blended metrics and signal changes

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Common Thread Collective, Q1 2026 | Median MER 4.23x and contribution margin 29.3%, see 3.4 | Agency benchmark of 299 brands | Use only with a stated definition (2.11) |
| Wicked Reports (vendor selling attribution software; vendor bias) | New-customer acquisition cost on Advantage+ rose from USD 257 (May 2024) to USD 528 (May 2025) while manual fell | Vendor; no sample | Claim about a campaign type; see 03 |
| Creator, a client | Revenue rose from GBP 435,000 to GBP 615,000 on GBP 12,000 Meta spend over a summer; Meta was the only channel | One client | No control; cannot show cause |
| WeltPixel (vendor), 2026 | Pixel option "Measure conversions on customer devices" on by default from 12 November 2026; note the date in reports and check against order data | Trade source; Meta's page carries no date | Agrees with 2.4 |
| WeltPixel, 15 April 2026 | Meta announced Pixel AI enrichment and a no-code Conversions API option; Meta's figure 17.8% lower cost per result for Pixel plus Conversions API | Meta's figure as reported by WeltPixel; Meta post not read; method not published | See [02-signals](02-signals.md) |

Sources: F457, F77, F297; F396, F458; F459 (Wicked Reports figures).

## 4. Field hypotheses (untested)

Each row is a hypothesis to test, not advice.

### 4.1 Social posts and creator videos `[S]`

| Who and when | Claim | How to test it | Relation to Meta's statements |
|---|---|---|---|
| Author, 2026 | 7-day click is a reasonable proxy for incrementality; 1-day click under-attributes | Run a lift test and compare incremental conversions with each window's count | Meta says nothing about proxies; section 3.3 shows a vendor finding that 7-day click under-reports on average |
| Author and creator, 2025–2026 | View attribution often takes credit for other channels' conversions: a shopper opens an email and sees an ad later the same day; one audited account had 50 to 70% of conversions from inflated view performance | Compare 1-day click with 1-day view in the comparison view; remove 1-day view for two weeks on one ad set and watch order data | Consistent with the mechanism in 2.1; not measured by Meta |
| Japanese post | A well-trained Pixel can use 1-day click with little data; use 7-day click when still learning, then move a stable account to 1-day click; 1-day click raises the match rate with measurement tools | Split test the same audience on 7-day and 1-day click for a full learning cycle | Consistent with learning-phase logic (more counted results exit learning faster); unconfirmed |
| Author | Changing the setting in Ads Manager may apply a 28-day window and make conversions look higher | Open the ad set after the change and read the setting; use the comparison view | Meta's options do not include 28-day click for optimisation |
| Author, 2023 | One set of accounts: 1-day click USD 357M, 7-day click 485M, 7-day click plus 1-day view 621M | Replicate with your own account in the comparison view | Illustrates the window effect (2.3); sample unnamed |
| Author, 2026 | One account's add-to-cart rate rose from about 5% to 9% and landing-page conversion from 2% to 2.5 to 3% after moving from 7-day click plus 1-day view to 1-day click | Same | The change moves who is optimised for; single account |
| Creators, 2026 | Engage-through suits e-commerce; disable it for lead-generation businesses; the March update causes 30 to 50% CPA spikes; non-link clicks moved to 1-day view-through | Compare cost per result across the change date in the comparison view | Meta: non-link clicks moved to engage-through, and Meta recommends it; the "spikes" and the view-through claim are not supported by a Meta page (one creator's own statements conflict) |
| Author, 2026 | Incremental results usually fall between 1-day click and 7-day click whatever the setting; two top ads performed better on incremental than 7-day click; accounts on 7-day click plus 1-day view without excluding existing customers show a large gap | Add the incremental column and compare ads | Meta has not published such a pattern |
| Creator | No attribution window proves causality; use 7-day click to decide pausing, the default to judge delivery; run pause tests and track MER | Pause a campaign for a set period and watch blended revenue | Consistent with 2.1 and 2.11 |
| Creator, hypothetical | A USD 15,000 retargeting profit may lose USD 2,500 if the retargeting was not incremental | Lift test on retargeting | Illustration only |
| Merchants, 2024–2026 | A 5 to 10% gap between Ads Manager and the shop is normal; 20 to 30% is worth investigating; most large gaps come from duplicate events, several Pixels or incomplete Conversions API | Compare weekly totals in the same time zone, excluding the latest 7 days; test one order in Events Manager Test events | Meta sets no tolerance (2.10) |
| Shopify merchants, 2024–2025 | Manually created draft orders appear as Meta purchases through the sales channel app and may be matched by 1-day view; removing 1-day view stopped one store's false credit but reduced its performance | Check whether the Purchase event fires outside the checkout thank-you page | Not confirmed by Meta (a second-hand support note) |
| Author, 2026 | Meta purchases roughly doubling from one date suggests double-counting (old Pixel beside the app, second tracking app, browser and server events without a shared event ID); a sharp fall suggests lost events (data-sharing level, cookie banner, extra scripts) | Events Manager Test events; deduplication check | Consistent with the deduplication rule in 02 |
| Merchants and posters, 2025–2026 | Merchant reports: a Purchase event that fires only on the thank-you page can keep hand-made draft orders out of Meta's count, but thank-you page scripts are no longer available in Shopify, so a custom pixel under Customer events is needed; a poster reads a doubled Meta Purchase count from one date as the same sale counted twice | Check where Purchase fires; compare Purchase events before and after the date | Merchant and reply claims, low confidence; not confirmed by Meta |
| Authors, 2026 | The Pixel option "measure on customer devices" may raise reported conversions with no change in real sales; the Pixel matches sales it could not see, from about 12 November 2026, on by default where Meta notified the advertiser | Note the date; compare with order data | Meta's page says on by default and not active in the EU and UK (2.4); the start date is from trade press |
| Creators, 2025–2026 | Robyn versus Google's Meridian: Meridian is Bayesian, needs priors and models regions together; Robyn needs no prior test data; both need at least 18 months; Robyn "uses reinforcement learning" | Read each package's documentation; fit both on the same data | Meta's guide says Nevergrad evolutionary search and ridge regression, and asks for at least two years of weekly data; the reinforcement-learning and the 18-month claims are not in Meta's documents |
| Creator, a vendor | GA4 always under-reports Meta because of last-touch bias; GA4 may credit direct visits; sources disagree whether GA4 is last-touch or first-touch | Check the GA4 settings | Not a Meta matter |
| Digiday-relayed buyers (reserve), March 2026 | The attribution changes are mostly cosmetic | Compare spend-to-sales over the change | Meta says billing is unchanged but the credited counts change |
| Creator quoting Meta | Incremental attribution brings a 24% rise in incremental conversions, trained on thousands of lift tests | Run an incremental ad set against a standard one | Meta's own newsroom post of 28 January 2026 states the 24% (no method published) `[M]`; the older Help text says only "potentially" more |
| Creator video, with account data [S] | Meta 7-day click attribution under-reports performance by 15% to 20% across most ad accounts | Compare 7-day click with a lift test on the same campaign | Agrees in direction with one vendor's 15% figure (section 3); no Meta page says it |
| Creator test [S] | Incremental attribution looked poor in week one and improved in weeks two and three | Run it for at least three weeks before judging | Matches the note in 2.6 that a vendor's tests reversed between periods; no Meta page read gives a learning period for the model |
| Creator account data [S] | Incremental attribution ROAS in Ads Manager often lands around 90% of 7-day click ROAS | Compare the two columns in the compare dialog | Not on a Meta page; plausible only if the model credits most conversions |
| Creator opinion [S] | 1-day click is more conservative than incremental attribution because it credits only clicks within 24 hours | Compare counts for the same ad set | Follows from the windows in 2.2; no Meta page compares them |
| Creator test [S] | Under cost controls the incremental model adjusted bids worse than 1-day or 7-day click | Run the same bid cap on two ad sets with different models | Only an AI answer says Meta lists no bid controls for the model (4.2) |
| Creator opinion [S] | The model counts view-based and engaged conversions as incremental although they would have happened anyway | Check against a holdout | Meta says it predicts causation; the creator disagrees with the prediction |
| Creator test, apparel brand with AOV over $100 [S] | Average 1-day click ROAS was very close to the Conversion Lift test result | Run a lift test and compare with 1-day click | A single case; Meta makes no such claim |
| Creator account data, app trials [S] | SKAdNetwork under-reports Meta app trials by 40% or more against incremental uplift in product analytics; another video says 10% to 20% against internal analytics even with Meta AI modelling | Compare SKAdNetwork counts with your own product analytics | The two creator figures differ and no Meta page gives either; see 09-app |
| Creator's own test [S] | A 74% increase in Meta spend gave a 5.67% daily gross sales lift and an incremental ROI of 0.88 (unprofitable); the p-value was 22.27%, read as likely noise; correlation between spend and daily sales was 0.762, which the creator calls weak | Repeat with a holdout, not a time series | A time-series method. A correlation of 0.762 is not obviously weak, so the creator's reading is questionable and the conclusion should rest on the p-value `[I]` |
| Creator video, quoting Meta [S] | In-platform Conversion Lift needs no manual data clean-up or data scientist, results take 1 to 2 weeks to post-process and the test is free to run once conversion volume requirements are met | Create a test and note the date results post | Meta says creation costs nothing; the processing time is not on a Meta page read |
| Creator video [S] | In-platform lift splits individual users, not regions, using a difference-in-difference method, and cannot measure cross-channel or off-platform effects | Check the method description in the study | Splitting by user matches Meta; the method name is the creator's |
| Creator video [S] | Geo-lift tests need higher investment, run 4 to 8 weeks and require third-party software or data science; Meta's in-platform geo-lift needs high conversion volume before access | Cost a geo test against a lift test | Section 2.8 treats geo tests separately |
| Creator video [S] | Difference-in-difference experiments fail when iOS tracking limits attribution or when test and control have selection bias | Check balance of the two groups | Random assignment is meant to prevent selection bias; the iOS point is not on a Meta page |
| Creator video [S] | Geo-lift is needed for non-conversion campaigns, YouTube ads, or products with average order values over $1,000–$5,000 | Compare with your objective | Partly contradicted: Meta's Brand Lift page says Brand Lift measures non-conversion goals such as ad recall and awareness, so geo-lift is not required for them; the creator prefers geo-lift for cross-channel media such as YouTube or high-priced products, which is his view, not Meta's |
| Creator video [S] | Full media mix modelling needs over $50 million in annual revenue and 5+ years of data | Compare with 2.9 | Not a Meta statement |
| Creator video [S] | A 30-day Shopify daily-data model assumes no seasonality, promotions or website changes | Check your own calendar | Applies to the creator's time-series model, not to lift tests |
| Creator video, Mejuri case [S] | Incrementality testing found upper-funnel Meta campaigns drove a nearly 13% lift in new customer revenue despite weak in-platform reads, and doubled incremental return on ad spend from those campaigns | Run a holdout on an upper-funnel campaign and compare with in-platform results | Not a Meta statement; the Haus tests in the evidence table give a related single-brand figure for the same brand (11%), measured differently |
| Creator video [S] | Meta credits the remarketing campaign where the purchase completed, even if a cold campaign acquired the user | Compare attributed results with and without the remarketing ad set | Consistent with the description of last-touch credit within windows in 2.2; Meta's pages do not state the rule in these words |

The six rows on incremental attribution from "Creator test" (week one) to the apparel brand with an average order value over $100 come from one video on a $200K a month account, whose title says it turned the setting off `[S]`.

Sources: F460–F467, F78, F468–F476, F94, F477, F95, F478–F488, F38, F39, F489–F507, F251–F257, F79, F80, F258–F277, F508, F509; F510–F512, F92, F93, F513–F524, F397, F525–F533, F247, F534–F537; F254, F274–F276; F574, F596–F602, F666–F674, F687, F688, F894, F895, F903–F906

### 4.2 AI-assistant answers `[A]`

These are answers from Meta's business assistant or another AI tool. None is confirmed by a Meta page read unless the table says so.

| Who and when | Claim | How to test it | Relation to Meta's statements |
|---|---|---|---|
| Meta AI assistant (answers collected November 2026) | Default attribution is the legacy "28-day click or 1-day view"; 28-day click counted in Results and as the standard window | Read the ad set setting | Contradicts Meta's current options; the AI answer contradicts itself |
| Meta AI assistant | Engage-through was introduced during 2025 and is not available for campaigns without video | Check the Compare dialog | Meta says renamed on 3 March 2026 and counts non-link clicks for website conversions |
| Meta AI assistant | Ads Manager reports on the impression or click date, last-touch | Compare the date of purchases with order dates | Meta's API page uses mixed basis; an older Meta Help page (Commerce Manager) states both last-touch and impression date (2.3, 2.4) |
| Meta AI assistant | Incremental attribution: eligible for Sales, Engagement, Leads with website conversion location, no bid controls, locked after publishing; data from 1 April 2025 | Try to set it on a new ad set | Since confirmed by Meta help pages (2.6) |
| Meta AI assistant | Conversion Lift: USD 5,000 and 500 conversions is a hard rule; at least 28 days recommended; "Get started" is disabled below the requirement | Open Experiments | Meta calls the figures "as a guide"; its set-up page does recommend 28 days and says the create button may be disabled (2.7) |
| Meta AI assistant | Modelled conversions: Meta models whether a conversion came from a click or an impression and validates models against ground truth; data changes for up to 28 days, mostly within 24 to 72 hours | Compare reports day by day | The 28-day figure matches Meta's API page; the rest is not on a Meta page read |
| Meta AI assistant | First conversion counts only the first time each account converts; all conversions counts each | Compare the two in a report | No Meta page read defines them |
| Meta AI assistant | Ads Manager and Google Analytics differ because of view-through, sampling, windows, time zone, click definition and deleted ad sets | Use the table in 2.10 | Consistent with Meta's own explanation |
| Meta AI assistant, November 2026 [A] | On Sales campaigns with a website conversion location, standard attribution and the goal of maximising conversions, "Show more settings", then "Conversion count", lets you choose First conversion or All conversions for delivery | Open a new ad set with those settings and look for the control | No Meta page read gives this path; the same distinction is recorded only as an AI answer (4.2) |
| Meta AI assistant [A] | Ads Manager reports All conversions by default, and it suits cases where every purchase matters equally; reported counts can still rise until the attribution window ends | Compare the same day's count at day 1 and day 8 | The rise inside the window matches the logic of windows; the default is not on a Meta page read |
| Meta AI assistant [A] | Incremental results can be viewed next to a standard model with Compare attribution models in Ads Manager | Open the compare dialog and look under advanced options | Consistent with the description of the dialog in 2.5 |
| Meta AI assistant [A] | Conversion Lift cannot hold out a separate retargeting audience the advertiser picks, nor only the retargeting part of a broad campaign; it randomly splits the campaign's own intended audience | Create a lift test on a broad campaign and look for a retargeting exclusion option | Not on a Meta page read; consistent with the design of a retargeting-only campaign as its own cell (2.7) |
| Meta AI assistant [A] | Self-serve Conversion Lift needs a campaign started in the past year with about $5,000+ spend and 500+ conversions, prorated over 90 days | Open Experiments | Matches the requirements in 2.7 (Meta says "as a guide") |

Sources: F30, F31; F538–F545, F88–F91, F70, F546, F71, F72, F547, F203, F548–F550, F73, F74; F204–F207; F571–F573, F589, F636–F639, F866, F867

## 5. What is not known

**Attribution settings and counting**

- Whether every new ad set is pre-filled with the documented default. Meta's definition of the Results metric names the default as 7-day click, 1-day view and 1-day engagement `[M]`, and a practitioner reports the same for a new website-conversion ad set `[P]`; but the account observed showed "28-day click or 1-day view" in a table cell, the creation flow could not be observed, and no page read says whether the default differs by objective or conversion location.
- Whether 28-day click is a settable option. Meta's page lists click-through 1-day and 7-day only; the comparison dialog lists 28-day click as reporting only; Meta's pages do not reconcile the table cell with this.
- Exact history of the attribution settings before March 2026: dates for the 1-day engaged-view and 1-day engagement options (an AI answer says 2025; a social post says a comparison option appeared on 17 March 2026; Meta's page says the redefinition was announced on 3 March 2026), and what changed on 19 January 2021. A trade article says Meta's post was dated 3 February; the Meta post date used here is 3 March.
- Which ad formats engage-through applies to. Meta's set-up page says it is available for all placements except non-skippable Facebook in-stream video, and that 1-day engagement is not seen in reporting for campaigns without video assets `[M]`; a practitioner reports 1-day engaged view removed for image ads; no Meta page read settles formats.
- A full definition of "link click" (a practitioner says it includes click-to-call, click-to-message and lead-form clicks).
- Which date basis Ads Manager uses on screen for conversions. The API page documents a "mixed" basis; an older Help page says impression date (2.4).
- The definition of first conversion versus all conversions (no Meta page read), when Ads Manager numbers become final, and when Conversion Lift results are final.
- The formula, error range and typical share of Meta's modelled conversions (the method is described only in outline, 2.4), and the Meta help page on estimated results (not read). The three-day modelled-delay claim was not recorded.
- Whether the API parameter `use_unified_attribution_setting` still has any effect: two Meta pages disagree.
- The start date of "Measure conversions on customer devices" (12 November 2026 is from trade press), whether it sends purchase value and currency, and which browsers and operating systems it covers.
- Whether Apple's AdAttributionKit is used by Meta for app measurement: no Meta page read mentions it. The developer page for mobile measurement could not be retrieved.
- Which campaign types lack which attribution settings: Meta's page says "some" without a list.
- How custom attribution is reported next to standard results. Meta's help page says it optimises delivery on the advertiser's own credit for each ad touchpoint, for new campaigns; that results and reporting in Ads Manager reflect the shared data, though they may differ from the external tool; that the shared credit is order-level click-through credit; and that the feature may not be available to everyone yet `[M]`. How large those differences are is not stated.

**Incremental attribution**

- Method, calibration and accuracy of the incremental model; whether Advantage+ campaigns differ; whether it performs better than standard (Meta's older help text says "potentially", its newsroom post of 28 January 2026 claims 24% with no method; the one vendor's results reverse between periods).
- Whether Meta's reported 46% figure for Incremental Attribution studies exists in a Meta document, and what it measures.
- Whether the 31% median is against last-click or rules-based attribution.
- Two creator figures for SKAdNetwork under-reporting (40% or more, and 10% to 20%) are not reconciled.

**Experiments**

- Conversion Lift: whether access is self-serve or through a representative (Meta's pages differ and the account observed showed it unavailable); the spend and conversion thresholds as hard or soft rules (Meta: "as a guide"); a required or maximum duration (the set-up page only recommends a minimum); why Brand Lift minimums differ between two Meta pages (USD 120,000 over 90 days versus per-country minimums).
- A/B tests: the maximum cell count (two Meta pages say 5 and 7).
- Meta's method for choosing the lift test group and holdout and how it is audited: advertisers cannot audit assignment (a vendor's statement).
- Brand Lift and holdout results pages were not read.
- Whether Meta uses predictive incrementality (PIE) in a product; the paper says it runs at Amazon, not Meta.
- Which test type each requirement in Meta's help table (USD 120,000 over 90 days; high-quality conversions source) applies to.
- The minimum requirements for reliable Brand Lift results; the page read does not give the figures.
- How the Ads MCP experiment tools relate to Ads Manager's Experiments page.

- Cash on delivery and cancellations: whether any Meta mechanism reverses or corrects a Purchase for ads measurement (the pages read describe none); published cancellation and return rates for cash-on-delivery orders in Vietnam by category; Meta CPM by month for Vietnam and the effect of Tết, 11.11 and 12.12; whether Conversion Lift can hold out a retargeting audience alone (the guide read describes no such design; the lift-metrics glossary page returned no text).

**Geo tests and MMM**

- Whether the public GeoLift-Legacy code matches anything Meta runs today (it points to a current package that is not public, see the Geo tests section); whether US market geography changed from DMA to Comscore markets or was only added alongside (Meta's changelog says "alongside"; a vendor says "replaced").
- Meta's current guidance for MMM in general: the only Meta business page on MMM read is from 2019 and suggests 6 to 12 months of data, while Robyn's guide asks for at least two years of weekly data; no page read says how the two fit together `[I]`.
- No comparison of Robyn and Meridian from Meta.
- Whether Meta's in-platform geo-lift exists as the creator describes; no Meta page was read.

**Comparing tools and blended metrics**

- Meta sets no acceptable gap between Ads Manager and other tools. No neutral third-party source was read on reconciling Google Analytics with Ads Manager. Which attribution model GA4 uses by default is stated inconsistently by one creator.
- No Meta page defines MER, new-customer CAC or contribution margin, and no Meta recommendation on targets exists in the sources; the published benchmarks come from one agency and one vendor with unspecified definitions of margin.
- Independent measurement of any benefit Meta claims for incremental attribution, on-device measurement or the recent Pixel updates: none found.

**Catalog pages (2.14)**

- Whether any catalog attribute or feed setting changes attribution or lift results: no page read says so.
- The page-owned catalog API's access conditions: "restricted access" is not defined.
- Whether `release_date` and TV `screen_size` follow the stated type or the sample values; the pages disagree with their own examples.

**Evidence quality**

- Meta's own claims that other methods undervalue it (47% in 2022; a median 31% and 1.45x in a white paper) are Meta-authored and not independently checked; the white paper was not read and its publication date is reported as both 28 May 2025 and in April 2026.
- Vendor findings (Haus, CTC, Lebesgue, Sellforte, WorkMagic, Darkroom, Triple Whale) are vendor-selected samples. WorkMagic's April 2025 "12% and 37.7% not incremental" figures could not be traced to a source. A 2020 report of a lift-reporting issue undercounting conversions for about a year is cited second-hand only. The current Meta lift product's privacy protocol may differ from the 2021 paper; IPA is a proposal only.
- The sample, period and method of the Stella 46-brand study and of the Measured 25–40% figure; the agency quotes them without detail.
- Whether the 70% (mid-funnel) and 138% (upper-funnel) non-DTC halo figures use the same baseline.

## 6. Check yourself

1. **A customer clicks the ad link on Monday at 10:00, does not buy, sees the ad again on Wednesday at 18:00 without clicking, and buys on Thursday at 09:00. Which attribution settings credit the ad?**
   7-day click credits it (the click was about 3 days earlier) and so does 28-day click (reporting only). 1-day click does not (the click was more than 24 hours before the purchase). 1-day view credits it, because the last impression was 15 hours before the purchase. Engage-through does not, because nothing but an impression and a link click happened. Always count the hours, and remember that the setting, not the sale, decides the count (2.2, 2.3).

2. **An ad set shows ROAS 5.33 and a lift test shows incremental ROAS 1.60. Which is wrong?**
   Neither. They measure different things. Attributed ROAS counts every sale after contact, including purchases that would have happened anyway; incremental ROAS counts only the extra sales found by comparing with a control group. The ratio 1.60 ÷ 5.33 = 0.30 is the share of attributed sales the ads actually caused in that test (2.1, 2.7, 2.11).

3. **Why not simply compare the purchase rate of people who saw the ad with people who did not?**
   Because the system chooses whom to show the ad to: it picks people it predicts are likely to act. Those people differ from the rest before any ad is seen, so the comparison confounds the ad with who was chosen. A randomised control group removes that difference, because chance, not prediction, decides who is held out (2.1). Research on hundreds of Facebook experiments found adjusted observational methods overstated lift by about three to ten times at the median (2.12).

4. **A lift test with 900,000 test and 100,000 control accounts finds a 20% lift. Another with a tenth of the people also finds 20%. Why is only the first usable?**
   The second has a standard error about three times larger, so its range runs from about −9% to +49%; it cannot rule out no effect. Precision depends on the number of conversions in the control group, not on the point estimate. Meta's spend and conversion guide would not have flagged this (2.7).

5. **On Monday evening an ad set's cost per purchase looks twice as high as last week's. What do you check before acting?**
   Which date basis the report uses: if conversions are dated by conversion date and spend by impression date, Monday's purchases from Monday's viewers have not happened yet. Judge a cohort after the length of the attribution window, or compare weekly totals that leave out the latest days (2.4).

6. **Ads Manager shows 1,000 purchases, the shop shows 780 from Facebook. What are the first three checks?**
   (1) Is the Purchase event firing once, only after checkout, without refresh or draft-order triggers; (2) the attribution setting and whether the Meta count falls close to the shop's when switched to 1-day click in the comparison view; (3) same time zone and same dates, comparing weekly. The remaining gap is explained by window, view and engage credit, modelling and identity (2.10).

7. **After a March 2026 change a retargeting-heavy account reports 25% fewer click-through conversions. Did performance fall?**
   Not necessarily. Click-through now counts only link clicks; conversions after likes, shares and saves moved to engage-through. Check engage-through columns and the comparison view before concluding anything, and treat the change date as a break in the series (2.2, 2.5).

8. **Why does a marketing mix model need calibration with experiments, and what does it not need?**
   Because channel spends often move together, the model can fit the data well with the wrong split of credit; experiments give it ground truth for a period and channel. It does not need user-level data, cookies or the Pixel, since it works on aggregated time series (2.9).

9. **MER is 3.6 against a break-even of 2.2. Should you spend more?**
   Not on that basis alone. A healthy blended MER can hide extra spend that earns less than break-even; look at the marginal return (the change in revenue per extra dollar) and test increases against a holdout or a time-bounded change (2.11).

10. **A vendor says its test shows incremental attribution beats standard by 26%; the same vendor a year ago found it 20% worse. What do you conclude?**
    That the question is unsettled, that vendor tests depend on period, brands and definitions, and that you should test in your own account using the same budgets and judge on business outcomes (3.2).

11. **A Help page says attribution settings can be chosen in Ads Manager. For which attribution model, and at which level?**
    Only for standard attribution, at the ad set level. Some campaign types do not offer every setting.

12. **How do you calculate cost per conversion lift, and why is it only an estimate?**
    Spend on the test's ads divided by estimated incremental conversions (for example USD 45,000 ÷ 900 = USD 50). It is an estimate because the number of incremental conversions is itself estimated.

13. **A campaign shows reported ROAS 4 at a 50% gross margin. What share of its credited conversions must be incremental to break even?**
    1 ÷ (4 × 0.5) = one half. This is a practitioner rule, not Meta guidance.

14. **A Creative Test has four cells. Is a treatment split of 30, 30, 30, 30 valid?**
    No. The cell percentages must be integers that add up to 100, and this sums to 120; four cells of 25 each is valid.

15. **Why do practitioners need far more purchases to detect a 10% lift than a 20% lift?**
    A smaller lift is harder to separate from chance: at 95% confidence and 80% power the control group needs about 1,650 purchases for 10% against about 430 for 20%, roughly four times as many.

16. **Why should you not use the claim of a 46% average lift across 37 Conversion Lift studies as evidence that incremental attribution works?**
    It is second-hand (reported by PPC Land through an agency), "46% lift in performance" is not defined, and no Meta page was read that shows it.

## 7. Connects to

- [02-signals](02-signals.md): event quality and deduplication decide what is counted; Conversion Lift requires a Conversions API source with Event Match Quality above 5 (or an eligible app event); on-device measurement and modelling sit between signal loss and the numbers reported here.
- [03-campaign-structure](03-campaign-structure.md): Advantage+ versus manual comparisons and structure tests need the experiment rules of 2.7; vendor evidence on them is in 3.3.
- [04-bidding-budget](04-bidding-budget.md): cost goals and bid caps act on results counted under the attribution setting, so a change of window changes what the system chases; the learning phase's roughly 50 results are counted under the same setting.
- [07-catalog-commerce](07-catalog-commerce.md): the catalog and feed pages summarised in 2.14 are covered in full there.
- [09-app](09-app.md): iOS app campaigns use SKAdNetwork or Aggregated Event Measurement and do not use the day windows of 2.2.
- [11-diagnostics](11-diagnostics.md): the reporting lag in 2.4, the comparison view in 2.5 and the discrepancy table in 2.10 are the tools for judging whether a change in numbers is a change in performance.
- [12-playbooks](12-playbooks.md): test designs (Conversion Lift, A/B, geo, pause test), the ratio of incremental to attributed results, and MER with marginal return as the scaling check.
- [13-policy-privacy](13-policy-privacy.md): removal of the 7-day and 28-day view windows (12 January 2026) and limited data use affect what can be measured.
- [14-glossary](14-glossary.md): every bolded term above.

## 8. Changelog

What changed in this module after its first check, newest first. A statement the module no longer makes is listed with what replaced it, the date of the page reading that replaced it and its source (F numbers are resolved in `research/source-maps/10-measurement.json`).

### 2026-12-16: media mix modelling corrected from Robyn's documentation and code

**Statements replaced**

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 2.9 | Minimum history is not settled: the built-in dataset has 208 weeks and the guide asks for at least 4 weeks of data collection | The guide asks for at least two years of weekly data; the 4 weeks is time to collect the data | [analyst's guide](https://github.com/facebookexperimental/Robyn/blob/5915aa9d/website/docs/analysts-guide-to-MMM.mdx) |
| 2.9 | If exposures are used, Robyn fits a Michaelis-Menten curve to recover spend | Deprecated in 3.12.0: exposure is converted with a cost per exposure | [release notes](https://github.com/facebookexperimental/Robyn/releases/tag/v3.12.0) |
| 2.9 | A calibration input is a start date, end date and incremental response | It also carries the channel, spend, confidence, metric and scope | [code](https://github.com/facebookexperimental/Robyn/blob/5915aa9d/R/R/checks.R) |
| 2.9 | The allocator moves money until the extra return is about equal | Only within each channel's bounds | [code](https://github.com/facebookexperimental/Robyn/blob/5915aa9d/R/R/allocator.R) |
| 2.9 | Use impressions, clicks or GRPs as exposure | The guide's data section says to avoid clicks for digital channels; its modelling section still lists them | [analyst's guide](https://github.com/facebookexperimental/Robyn/blob/5915aa9d/website/docs/analysts-guide-to-MMM.mdx) |
| 2.9 | Robyn's README statements tagged `[M]` | `[E]`: the README is part of Robyn's open-source repository | [README](https://github.com/facebookexperimental/Robyn) |
| 2.9 | The Python interface is in beta and needs the R package | There is also a native Python beta, translated from R 3.11.1 | [README](https://github.com/facebookexperimental/Robyn/blob/5915aa9d/README.md) |
| 2.9 | The search budget is 2,000 iterations times 5 trials | 10 trials when calibrating | [code](https://github.com/facebookexperimental/Robyn/blob/5915aa9d/R/R/checks.R) |
| 5 | Minimum history ranges from 4 weeks to 18 months | Robyn's guide states two years of weekly data; Meta's 2019 page suggests 6 to 12 months for models in general | [analyst's guide](https://github.com/facebookexperimental/Robyn/blob/5915aa9d/website/docs/analysts-guide-to-MMM.mdx) |

**Added**

- The formulas, settings, outputs and worked examples are on the new maths page, [Media mix modelling with Robyn](maths/robyn-mmm.md).

Sources: F951–F959

### 2026-12-16: lift tests and geo tests, corrected for the lift-test maths page

**Statements replaced**

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| Intro, 2.7, 3.3, 4.2, 5 | No Meta page gives a length for a Conversion Lift test; "28 days" appears only in AI answers | Meta's set-up page recommends a minimum budget of USD 5,000 and at least 28 days; still a recommendation, not a requirement | F921 |
| 2.7 (holdouts) | A 10 to 20% holdout is opinion, not Meta guidance | Meta's best-practices page recommends a 10% holdout, at least USD 10,000 of spend and more than 500 total conversions; the vendor figures remain opinion | F922 |
| 2.7 (cell design), 2.13 | Treatment and control percentages sum to 100 within each cell | The developer guide says both: its parameter table says they must equal 100; its text says the sum across test groups normally should equal 100 | F929 |
| 2.8, 5 | GeoLift's documentation and repository could not be read; its method is known only through third parties | Read from the public repository, renamed GeoLift-Legacy; method statements are now from Meta's own documentation and code, and the key term and glossary entry are tagged `[E]` instead of `[P]` | F925–F928, F930 |
| 2.7 (practitioner figures) | Meta's guide and best-practices figures say whether a test can run; practitioner floors say whether it will be conclusive | The "as a guide" figures say whether a test can be set up; the best-practices figures are Meta's advice for a well-powered test | F922 |
| 2.13 | The Help Centre lift-metrics glossary could not be read | It has been read; the sentence is removed | F931 |

Also added to the Conversion Lift section: Meta's guide for reading a lift score (90, 80 and 50%) and that a single-cell result is the floor of Meta performance (F923, F924). Test sizing, power and duration are worked in [lift-test statistics](maths/lift-tests.md).

Sources: F921–F931.

### 2026-12-16: corrected from Meta Help and developer pages

**Statements replaced**

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 2.6, 4.2, 5 | Eligibility, no change after publishing and the start of incremental data were not on any Meta page read; the help article returned an error | Meta Help pages state the campaign types, conversion locations and goals, that bid controls cannot be used, that the model cannot be changed after publishing, and that results are not available before 1 April 2025 | [set-up](https://www.facebook.com/business/help/644554008179419), [results](https://www.facebook.com/business/help/1271619100603114) |
| 2.6 | No measurement by Meta of incremental attribution is published | Meta's newsroom post of 28 January 2026 reports 24% more incremental conversions than the standard model (Meta's own figure, no method) | [Meta newsroom](https://about.fb.com/news/2026/01/2026-ai-drives-performance/) |
| 2.4 | `is_conversion_id_modeled` marks conversions as modelled or observed | It marks SKAdNetwork conversion values only, with the `total_postbacks_detailed` field | [Developer page](https://developers.facebook.com/documentation/ads-commerce/marketing-api/insights/breakdowns) |
| 5 | No Meta page read covered format or placement eligibility of engage-through | The set-up page gives a placement exception; formats are still not settled | [Meta Help page](https://www.facebook.com/business/help/1055388958765938) |
| 2.4, 5 | How modelled conversions are produced was known only from an AI answer | A Meta Help page describes the method in outline, including validation against historical data and hold-out groups; formula and share are still not published | [Meta Help page](https://www.facebook.com/business/help/311705270326952) |
| 2.4, 4.2, 5 | No Meta page read stated a last-touch rule or the on-screen date basis | An older Help page states last-touch crediting and impression-date reporting; the latter disagrees with the API page | [Meta Help page](https://www.facebook.com/business/help/1997130013754737) |
| 5 | The Help page names only standard and incremental models | Meta Help pages also describe custom attribution | [Meta Help page](https://www.facebook.com/business/help/1521407946215030) |

**Added**

- 2.3: the engage-through set-up page adds only click-through and view-through conversions in the Results column when all three are selected (5 + 15 = 20, with 3 engagement conversions shown separately); and Meta's last-touch rule between ads.
- The calculations behind windows, dates, de-duplication and modelled conversions are on the new maths page, [Attribution and modelled conversions](maths/attribution.md).

Sources: F907–F920

### 2026-12-05: later platform pages

**Statements replaced**

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 5 Experiments | Not known: "whether Event Match Quality must be above 5 or at least 5" for Conversion Lift | A Meta Help page states that self-serve Conversion Lift needs the Conversions API with at least one event with an Event Match Quality score above 5, or a low-funnel or mobile app install event from a supported data source (2.7); access route, duration and the other thresholds are still not known | [Meta Help page](https://www.facebook.com/business/help/221353413010930) |

**Added**

Between 1 December 2026, when the module was last verified, and the pages read in December 2026, the sources show no new dated Meta announcement about attribution settings or tests. What arrived is newer practitioner writing and Meta developer and Help pages whose text this module did not yet use. Dates below are the date of the source, not always the date Meta changed a rule; where a page gives no date, the table says so.

| Date | What changed | Where it matters (section) | Tag |
|---|---|---|---|
| 4 December 2026 | A marketing agency (Flighted) published guidance for Meta incrementality tests: a $50K+ monthly spend, 2–4 week windows, a 10–20% holdout, no big changes to a live test, and a quarterly cadence for $100K+ a month. It is opinion with no sample given | 2.7, 3.3 | [P] |
| 17 November 2026 | An agency article (Top Growth Marketing) adds sample-size figures for lift tests, break-even rules for incrementality and holdout designs. This module, verified two weeks later, did not include it | 2.6, 2.7, 3.3 | [P] |
| Undated Meta page, read in December 2026 | Meta's developer guide for split tests tells advertisers to set the confidence level before creating the test, and to agree the attribution model with their team first | 2.7 | [M] |
| Undated Meta page, read in December 2026 | The same guide says that if the attribution model needs reevaluation, the advertiser should contact a Meta representative to run a lift study | 2.6, 2.7 | [M] |
| Undated Meta developer pages, read in December 2026 | Meta lists tools for checking eligibility for, creating and listing A/B tests and Conversion Lift studies through its Ads MCP server (details in 2.7) | 2.7 | [M] |
| 1 October 2022 (ended) | Support for Facebook Attribution measurement tags that use the atdmt.com domain ended; the tags had to be removed from tracking templates on non-Meta properties by 30 September 2022. This is old, but a reader who finds such a tag in an old tracking template should treat it as dead | 2.2 | [M] |
| 17 November 2026 and 13 August 2025 | Practitioners advise testing Meta's attribution changes against lift before moving budget: one says avoid wholesale budget shifts until lift is solid and repeatable (August 2025); another says not to scale any channel past 30% of spend until a test confirms its sales are real, with one holdout every quarter starting with retargeting (November 2026) | 2.6, 3.3 | [P] |

What to do differently: nothing in the account settings has to change because of this table. If you plan a test, use the sample-size and duration figures in 2.7 as extra planning inputs, labelled as practitioner opinion, next to Meta's own rules.

Sources: F552–F554, F557, F558, F561, F562, F603–F605, F657–F661
