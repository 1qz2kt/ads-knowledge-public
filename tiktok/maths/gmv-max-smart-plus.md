# What GMV Max and Smart+ optimise, and what their return figure counts

Verified on: 2026-12-18 (TikTok Help Center pages read by web fetch on 2026-12-18, each dated by its own "last updated" line; two developer pages read in a browser on 2026-12-18; older TikTok facts from 2026-12-05 to 2026-12-17; textbook facts reused with their original ids from Meta's [bid-strategy page](../../meta/maths/bid-strategy-maths.md)) · Card T-09 · Review: independent review of 2026-12-18 done, its findings fixed in a second commit · Tags: `[M]` TikTok's own pages, `[T]` cited textbook or peer-reviewed theory (source named, read), `[I]` our own inference or arithmetic (full list in the [evidence tags](../README.md#evidence-tags)). Every computed number is produced by [`examples/gmv-max-smart-plus.py`](examples/gmv-max-smart-plus.py), whose `--check` fails if a number, or a sentence that states an order or a comparison, disagrees with the script.

This page asks, for each automated campaign type TikTok offers for sales and leads (Product GMV Max, LIVE GMV Max, and the Smart+ family), four things: what you **put in**, what the system **aims for**, what limits it, and what its **return figure counts**. It then takes the compensation programmes that sit on top of those campaigns (ROI protection, Growth autopilot, Smart+ Bid Protection and its relatives) and recomputes the examples TikTok gives for them.

**Read this first.**
- **TikTok publishes no objective function for GMV Max or Smart+.** The pages say what you enter and what the campaign is for `[M]`. Any formula is textbook theory `[T]` (Aggarwal, Badanidiyuru and Mehta, WINE 2019) or our own working `[I]`; where a model is laid beside a TikTok statement the page says "agrees with" or "fits", never "proves".
- **The return figure is defined for Product GMV Max, and only partly for LIVE GMV Max.** ROI is gross revenue divided by cost, and gross revenue counts paid and organic orders `[M]` F1, F2, F3. Whether it counts refunds, and whether the reporting definition covers affiliate orders, is "not stated" on the reporting and attribution pages F2, F4. For the Smart+ family, the pages read do not say what ROAS, cost per result or conversions include F5, F6, F7.
- **TikTok's pages word the treatment of discounts in gross revenue two ways** (added back on two pages, removed on two others); none reconciles them (section 4.3).
- **The day rules for manual bid changes do not agree across the programmes** (section 4.9). That settles the question T-08 left open in module 00.
- **The three 2027 developer dates in the library still match TikTok's page** (section 4.10).
- The toy numbers are illustrative inputs, not a benchmark and not TikTok data. The compensation examples are TikTok's own.

## 1. The question this page answers

1. **What does each automated campaign type take as input, what does it optimise and what limits it?** Section 4.1 tabulates Product GMV Max, LIVE GMV Max and the Smart+ family; section 4.4 writes the ROI target as a textbook optimisation problem and runs it on eight toy auctions.
2. **What does its return figure include and leave out?** Sections 4.2 and 4.3 set out ROI, gross revenue, GMV and Net Sales by campaign type, and say "not stated" wherever a page does not.
3. **What are the compensation programmes and what voids them?** Sections 4.7 and 4.8 recompute TikTok's own examples; section 4.9 compares the day rules.
4. **Which GMV Max dates still hold?** Section 4.10.

**The short answers (formulas are `[T]` or `[I]`; none is a TikTok statement):**

- <!--c:sent_prod_roi-->With the toy figures the ROI that counts paid and organic orders is 5.0 and the ROI that counts paid orders only is 3.0; the all-orders figure is higher by 2.0, and 40% of its revenue is organic.<!--/c--> The Product GMV Max page says all orders for the advertised products, paid, organic and affiliate, are attributed to the campaign `[M]` F8, so its ROI is not a paid-only figure `[I]`.
- <!--c:sent_rt-->As the ROI target rises from 2.4 to 6.0, the toy campaign's spend falls from 11.50 to 0.00 and its expected GMV falls from 30.70 to 0.00; with no ROI constraint the expected GMV is 30.70, and no row with a target has more.<!--/c--> TikTok says lowering the ROI target can raise spend and GMV and that a high target may limit spend `[M]` F9, F10.
- <!--c:sent_rp-->In TikTok's example the day's ROI is 5.0, below the threshold 6.75 (90% of the daily ROI target 7.5), so the page's formula pays 15.56; after the credit the cost is 44.44 and the ROI is 6.75, exactly the threshold.<!--/c-->
- <!--c:sent_bp_roas-->For the same ROAS inputs (bid 0.8, value 60.00, spend 100.00) the app page's formula pays 25.00 and the IAA tROAS page's formula pays 10.00; the IAA credit is lower by 15.00, which is 0.2 × expected spend of 75.00.<!--/c--> No page reconciles the two formulas.
- <!--c:sent_dr-->Of the 8 programmes in the table, 6 name a manual bid or ROI-target change as something that voids a day or a cycle and 2 do not list it; 5 give a number of changes allowed and the numbers are not the same (0, 1, 2), so the day rules do not agree across programmes.<!--/c-->

## 2. The idea in plain words

**An automated campaign replaces several decisions with one or two numbers.** In a manual campaign you choose audiences, placements, creatives and a bid. In GMV Max you choose products (or a LIVE account), a daily budget and an ROI target, and the system chooses the rest `[M]` F11, F12. In Smart+ you supply creatives, a goal, a budget and a target geography and language, and the system chooses more of the audience, the creative combinations and the delivery `[M]` F13, F14.

**An ROI target is a return floor.** TikTok says a GMV Max campaign spends its full budget only if the ROI target is met, and that LIVE GMV Max will not scale spend unless it can hit an ROI around the target `[M]` F15, F16. That is the shape of a return limit on spend, the same shape as the Minimum ROAS strategy of the [bid-strategies page](bid-strategies.md) `[I]`. A budget limit and a return limit pull in different directions, and the model in section 4.4 shows which one binds as the target rises.

**A return figure is only as wide as its numerator.** If the numerator counts organic orders, the figure rewards the campaign for sales that might have happened anyway `[I]`. TikTok says so in its own way: it tells advertisers not to compare Product GMV Max metrics with Video and Product Shopping Ads, because Product GMV Max also counts organic GMV and they use different attribution `[M]` F17, F18.

**A compensation programme is a rebate on a gap.** ROI protection and Smart+ Bid Protection pay ad credit when the result is worse than a threshold set a little looser than your target (90% of the ROI target, or 1.2 times the bid) `[M]` F19, F20. The gap is the credit. Each programme has its own eligibility and its own list of edits that cancel the day; section 4.9 compares them.

## 3. Notation

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| G | Gross revenue: customer payment minus sales taxes, with platform discounts added back on two pages and taken off on two others (section 4.3) | money | `[M]` F21, F1, F22, F23 |
| C | Cost: the ad spend of the campaign | money | `[M]` F2 |
| ROI | Gross revenue divided by cost, G ÷ C | no unit | `[M]` F2 |
| R | The ROI target you enter (`roas_bid` in the developer docs) | no unit | `[M]` F24 |
| B | The daily budget | money | `[M]` F24 |
| p_j, w_j | Price to win auction j; expected GMV if it is won | money | `[I]`, toy |
| θ | Protection threshold: 0.9 × R for ROI protection and Growth autopilot, 1.2 × bid for Smart+ Bid Protection | as the target | `[M]` F19, F25, F20 |
| E | Expected spend: conversion value divided by the ROAS bid | money | `[M]` F26 |
| λ | A multiplier (shadow price) of a limit | objective per money | `[T]` F27 |

Sources: F1, F21, F2, F24, F19, F25, F20, F26, F27

## 4. The derivation, step by step

### 4.1 What each campaign type takes in, what it aims for and what limits it

| Type | What you enter | What it aims for | What limits it, as TikTok states it |
|---|---|---|---|
| Product GMV Max | Products (all, or chosen), an ROI target (recommended or your own), a daily budget, creatives (automatic or custom), a schedule F12, F24 | The shop's total channel ROI: organic delivery and paid traffic for incremental GMV F28, F29; the developer optimisation goal is `VALUE` with the `VO_MIN_ROAS` bid type F12, F30 | Spends the full budget only if the ROI target is met F15; a target above historical levels limits delivery F10; one enabled campaign per product F11 |
| LIVE GMV Max | One TikTok identity, a LIVE ROI target, a daily budget, a schedule F31 | The highest gross revenue of the LIVE event, optimising the whole liveroom, paid and organic placements F32, F33 | Will not scale spend unless it can hit an ROI around the target F16; one LIVE GMV Max campaign per identity F11 |
| Max delivery (a mode of either) | Switched on for a product in Product GMV Max, or for a LIVE GMV Max campaign F34, F35 | Spending the entire budget, with ROI left free to move F36 | Spends toward the entire budget; ROI may fluctuate; ineligible for ROI protection F36, F37 |
| Maximize Net Sales (goal on GMV Max) | A Net Sales ROI target F38 | Net Sales, which is revenue after refunds F38; the goal can be Net Sales or Gross Revenue F39 | Ad cost is paid from an order's value after a purchase and refunded with a returned or cancelled order F38, F40 |
| Smart+ Web (original and upgraded) | Sales objective with a Website destination, creatives, a goal and a budget; targeting is automatic by default F6, F5 | Goal Value, Conversion, Landing Page View or Click F6 | All bidding strategies supported on the Smart+ Web page (March 2026) F6; the developer docs allow Cost Cap or Maximum Delivery for Click, Conversion and Landing Page View, and Highest Value or Minimum ROAS for Value, with the cost and ROAS options only on a daily budget F41, F42, F43 |
| Upgraded Smart+ (page of October 2026) | Budget (campaign budget or per ad group), a goal per ad group, creatives, optional targeting F5 | Per the ad group's goal; Traffic, Sales, Lead Generation and App Promotion are covered F44 | The page lists the Target CPA among the ad group's optimization and bidding settings and says bid adjustments and bid strategies apply to all ad groups under an automatic campaign budget; it does not say whether other bid options exist F5; the developer pages require one goal, bid type and target across ad groups sharing a campaign budget F45 |
| Smart+ App | Objective App promotion, OS, creatives, country F7 | Install (MAI), in-app event (AEO) or, on Android only, value (VBO) F7 | iOS uses Maximize Results; Android Target Cost per Result or Maximum Results F7, F46 |
| Smart+ Lead Generation | Lead generation objective with the Smart+ option, creatives, budget | Not listed on the page read beyond the Conversations goal for messaging locations F47 | Bid options not stated on the pages read |

Sources: F12, F24, F28, F29, F30, F15, F10, F11, F31, F32, F33, F16, F34, F35, F36, F37, F38, F39, F40, F6, F5, F41, F42, F43, F44, F45, F7, F46

**Where the pages differ.** The Smart+ Web page (March 2026) says all bidding strategies are supported F6; the Upgraded Smart+ page (October 2026) lists the Target CPA in the ad group's bidding settings and does not say whether other bid options exist F5; the developer pages allow two bid types for three goals and two value options for the Value goal F41, F42. These are not shown to contradict each other: the Upgraded Smart+ page is silent on the other options, so this page records what each lists and leaves the question open `[I]`. For what each bid type aims for and its trade-off, read the [bid-strategies page](bid-strategies.md); this page does not repeat it. On changing a Smart+ bid, TikTok's page (April 2025) says up to 15% every 2 days after the first 7 days of delivery `[M]` F48.

### 4.2 What the return figure counts, by campaign type

"Not stated" means the pages read say nothing on the point; it does not mean the figure includes or excludes it.

| Figure | Counts | Leaves out | Not stated |
|---|---|---|---|
| Product GMV Max ROI (reporting page, November 2026) | Gross revenue of all TikTok Shop orders attributed to the campaign, paid and organic, divided by cost F1, F2 | Orders for products you did not choose F49, F50; sales taxes F1 | Refunds and cancellations; affiliate treatment on the reporting page (the Product GMV Max page says affiliate orders are attributed F8); the reporting page's treatment of shipping |
| Product GMV Max attribution | All paid and organic orders for the chosen products while the campaign runs, with or without an ad click or view F3, F51; a purchase within 1 day of an ad view or click counts F52; a 1-day window for same-day orders F53 | A purchase 3 days after an ad view or click F54; a different product bought after a click F50 | A formal window, and what happens between 1 and 3 days F55; refunds; affiliate on the attribution page F4 |
| LIVE GMV Max ROI (LIVE page and differences page, September 2026) | Total liveroom gross revenue divided by ad cost F56; all paid and organic conversions in the chosen LIVE event, orders from all shops during the event F57, F58 | Orders placed after the viewer leaves the event F59 | A day-count attribution window (the differences page says all conversions within the liveroom while the campaign is active count F56); affiliate treatment, refunds, and a definition of gross revenue on the LIVE pages F32, F4 |
| LIVE Shopping Ads ROI (for contrast) | Ad gross revenue divided by ad cost, attributed at shop level with a 7-day click and 1-day view window F56 | Not stated | Whether organic orders are counted; refunds |
| Net Sales (Maximize Net Sales goal) | Gross revenue minus refunds; the page words gross revenue as the amount paid minus platform sales taxes and product discounts F38, F22 | Refunded and cancelled orders; the ad cost of those orders is refunded F38 | Whether the Net Sales page's gross revenue is the same figure as the formula page's (the wording differs, section 4.3); a numeric example |
| Smart+ Web, App, Lead and Upgraded Smart+: ROAS, cost per result, conversions | Not stated F5, F6, F7 | Not stated | What the figures include or exclude; attribution windows (T-11 owns windows; see [module 10](../10-measurement.md)) |
| Smart+ creative-centric reporting | Performance grouped by creative, text and enhancement F5 | | Definitions of the metrics |

Sources: F1, F2, F8, F49, F50, F3, F51, F52, F53, F54, F55, F4, F56, F57, F58, F59, F32, F38, F5, F6, F7

Example 1 shows, on toy numbers `[I]`, how the same spend gives a different ROI as the numerator widens; the numerators are not TikTok data.

### 4.3 Gross revenue, GMV and Net Sales

- **Gross revenue: TikTok's pages word the treatment of discounts two ways, and none reconciles them `[I]`.**
  - *Discounts added back:* the gross revenue page (last updated August 2025) gives the Ads Manager formula as customer payment minus sales taxes plus platform price discount, and the Seller Center figure for GMV as the customer payment; the Product GMV Max reporting page (November 2026) words it as the customer payment excluding sales taxes and adding back product discounts `[M]` F21, F1.
  - *Discounts removed:* the shop ads reporting page (August 2025) words Gross Revenue (Shop) as the amount people pay, less sales taxes and any product discounts provided by the TikTok Shop platform, and the Maximize Net Sales page (November 2026) words it as the total amount paid minus platform sales taxes and product discounts `[M]` F23, F22.
  - The formula page is the only one of the four that writes a formula. The gross revenue page also says that when ad gross revenue is above shop GMV, some platform discounts may be left out of the GMV dashboard F21. Seller discounts and refunds are not mentioned on the gross revenue page (the Net Sales page does mention refunds). When unsure, check how your own report defines the figure before comparing it with another report `[I]`.
- **Net Sales** is revenue after refunds, and the Net Sales goal refunds the ad cost of a returned or cancelled order `[M]` F38. TikTok's example: a gross ROI target of 10 with a 10% refund rate suggests a Net Sales ROI target of 9 `[M]` F60; the script recomputes it in Example 2.
- **Recurring orders** are excluded from gross revenue and ROI when SNS Optimization Mode is on `[M]` F61, so a switch inside GMV Max can change the numerator.
- **Module 07 gave only the shop reporting page's wording** (discounts removed). It now states all four pages and says they are unreconciled (section 6.1).

Sources: F21, F38, F60, F61

### 4.4 How an ROI target acts on delivery: a model `[T]` `[I]`

TikTok says what the target does, not how. Its statements: the campaign spends its full budget only if the ROI target is met `[M]` F15; a high target can lower budget utilisation `[M]` F62; lowering the target can raise spend and GMV `[M]` F9.

**The model.** Each auction j has a price to win p_j and an expected GMV w_j. Choose the auctions to win, x_j = 0 or 1, to maximise the total expected GMV subject to a budget and a return floor `[T]` F63:

maximise Σ w_j x_j subject to Σ p_j x_j ≤ B and Σ w_j x_j ≥ R × Σ p_j x_j.

The two limits are the budget and the ROI floor. By the shadow-price result each limit has a multiplier, and a limit that does not bind has a zero multiplier `[T]` F27. "Max delivery" in this model is the same problem with the floor removed `[I]`. Whether TikTok's system solves this problem is not stated; the model is a picture of the trade-off, not a claim about the code.

**What it gives on the eight toy auctions** (Example 4): <!--c:sent_rt-->As the ROI target rises from 2.4 to 6.0, the toy campaign's spend falls from 11.50 to 0.00 and its expected GMV falls from 30.70 to 0.00; with no ROI constraint the expected GMV is 30.70, and no row with a target has more.<!--/c--> <!--c:sent_stop-->At a target of 6.0 no auction in the toy set returns that much GMV per money spent (the best returns 4.50), so nothing is bought and the whole budget of 12.00 is left.<!--/c--> This agrees with TikTok saying a high target may limit spend or lower utilisation `[M]` F10, F62, `[I]`.

**Recommended ROI and budget.** TikTok gives the recommended ROI as historical non-LIVE GMV divided by historical ad cost, and the recommended budget as 2 times historical non-LIVE GMV divided by the ROI target `[M]` F64. A separate page says the recommendation comes from similar liverooms or products at percentile levels of competitiveness, with no formula F65. The two are not reconciled `[I]`. The target is in the denominator, so Example 3 shows what moving it does: <!--c:sent_rec-->Lowering the ROI target from 6.0 to 5.0 and then 4.0 raises the recommended budget from 4,000 to 4,800 and 6,000: a lower target gives a higher budget, because the target is in the denominator.<!--/c--> One waiver option under Commission Savings is a target at or below the recommended value with enough budget `[M]` F66.

**Changing the target.** TikTok says to keep each ROI setting for at least three full days and to keep budget consumption below 80% F67; a LIVE GMV Max campaign that stops optimising early reverts to Target ROI F68.

Sources: F15, F62, F9, F63, F27, F10, F64, F65, F66, F67, F68

### 4.5 Smart+: what is automated, and what it leaves you

What Smart+ automates, as the pages list it `[M]`: combining videos and ad texts and delivering the high performers F14; shifting budget to the best creative and pausing poor ones F69; automatic placement by default; budget allocation across ad groups when a campaign budget is used F5; and, for app campaigns, setting up and shutting down campaigns and shifting budget F7. It also unifies paid and organic delivery to maximise platform-wide conversions on TikTok, and can add an organic anchor link to posts F70. What it leaves you: the goal, the budget, the bid or target (where the type allows one) and the creatives.

**Budget increase.** Upgraded Smart+ can raise the daily budget by 20 percent, up to 10 times a day, when utilisation reaches 90 percent or more; it resets daily and is allowlist-only F71. GMV Max auto budget increase adds 50% of the daily budget each time, up to 10 times a day, only when ROI targets are met F72, F73. The Smart+ page does not say whether its steps add or compound; Example 9 shows how much that matters.

**Converting a campaign to Smart+.** The page on duplicating into Smart+ answers the question modules 03 and 22 left open: duplicating a Sales or app campaign upgrades it to Smart+ by default with its settings kept; lead generation gets a choice; lifetime budgets support only Lowest Cost; the campaign budget is removed for non-CBO campaigns; split tests are cleared; and the feature is limited to select customers F74, F75, F76. The page does not say whether the original campaign changes.

Sources: F14, F69, F5, F7, F70, F71, F72, F73, F74, F75, F76

### 4.6 What the programmes are, in one table

| Programme | What it pays | Threshold | Applies to |
|---|---|---|---|
| GMV Max ROI protection (daily) | Ad credit = cost minus gross revenue ÷ (daily ROI target × 0.9) F19 | Day's ROI below 90% of the daily target; more than 20 daily orders F77 | Product and LIVE GMV Max on a target, not Max delivery F37 |
| GMV Max Growth autopilot compensation (7-day) | Larger of 0 and spend − GMV ÷ (7-day target × 0.9) − Growth Investment F25 | Final 7-day ROI below 90% of the 7-day target; no minimum order threshold F25, F78 | Product GMV Max, some advertisers F79 |
| Smart+ Bid Protection (Sales, lead, app) | Spend − bid × 1.2 × conversions for a cost bid F20, F80, F26; spend − expected spend for a ROAS bid F26, F81 | Billing ratio above 1.2; conversions per day (Example 8) F20, F80, F26 | Smart+ campaigns on Target Cost per Result or MinROAS F82, F83 |
| Smart Bid Protection for IAA tROAS | Actual spend − 1.2 × expected spend F84 | At least 50 active conversions per calendar day; ratio above 1.2; SDK above 1.5.0 F84 | In-app ad revenue value optimisation |
| Safe Budget Increase (Maximum Results) | Not stated as a formula F85 | Spend must reach into the increased budget; ratio above 1.2 F85 | Smart+ with Safe Budget Increase |
| Incentive offer (first three days) | ROAS: expected minus actual in the wording, actual minus expected in the example F86; Cost Cap: (CPA − bid) × conversions F87 | Actual spend or CPA above 1.2 times the target over the first 3 days F87, F88, F89 | Web, app and lead Smart+ F90 |

TikTok decides eligibility, issues credit at its discretion and may withdraw an incentive at any time `[M]` F91; advertiser incentives are not guaranteed F92. Smart+ Bid Protection now covers the whole campaign duration instead of the first 3 days F93, while the lead page still asks for at least 3 full consecutive days F80; no page says how the two combine.

Sources: F19, F77, F37, F25, F78, F79, F20, F80, F26, F81, F82, F83, F84, F85, F86, F87, F88, F89, F90, F91, F92, F93

### 4.7 GMV Max protection: how the credit is built

ROI protection pays the gap between your cost and the cost that would have given 90% of your target `[I]`. Writing θ = 0.9 R, the credit is C − G ÷ θ, which makes the cost after credit equal to G ÷ θ, so the ROI after credit is exactly θ `[I]`. When the target changed during the day, the daily target is the revenue-weighted harmonic mean of the targets (total gross revenue divided by the sum of each period's gross revenue over its target) `[M]` F19, and when several targets apply in the same hour the lowest is used F94. Example 5 recomputes TikTok's example, and Example 6 the 7-day Growth autopilot formula, in which the Growth Investment is subtracted `[M]` F25.

Sources: F19, F94, F25

### 4.8 Smart+ protection: the credit formulas and the thresholds

TikTok's Smart+ pages give three different credit formulas, and several thresholds. Example 7 sets TikTok's own examples beside our recomputation; Example 8 collects the conversion thresholds. Two points to read before the examples. First, the cost formula has a buffer (1.2 × bid) and the app page's ROAS formula has none, although eligibility needs a billing ratio above 1.2 in both `[M]` F26; the IAA tROAS formula has the buffer on the ROAS side F84. The Incentive offer page's ROAS sentence and its own example disagree on the order of the subtraction `[M]` F86. Second, TikTok's pages do not say why the programmes differ `[I]`.

Sources: F26, F84, F86

### 4.9 The day rules for manual bid changes: do they agree?

They do not. The table sets out, for each programme, what the page says about a manual bid or target change `[M]`; counts are TikTok's, and "not stated" means the page gives none.

<!--table:dayrules-->
| Programme | Page | Bid change named as voiding | Manual changes allowed before it voids | What the page says |
|---|---|---|---|---|
| Smart+ Bid Protection, Sales | Sales page, August 2026 | named | not stated | manual bid modifications void the day; no number given |
| Smart+ Bid Protection, lead generation | Lead page, August 2026 | not listed | not stated | bid changes not in the list of negative operations |
| Smart+ Bid Protection, app installs and retargeting | App page, August 2026 | not listed | not stated | a mid-flight bid change uses the new, less strict bid; no count |
| Smart+ Bid Protection, app promotion Minis | Minis page, read 2026-12-05 | named | 2 | more than 2 manual bid changes make a negative operation |
| Smart Bid Protection, IAA tROAS | IAA tROAS page, October 2026 | named | 0 | any bid or targeting change from T to T+3 voids the lifecycle; from T+4 voids that day; mid-flight uses the higher bid |
| GMV Max ROI protection, Product | ROI protection page, December 2026 | named | 1 | raising the Target ROI manually voids the day; lowering it once is allowed, more than once voids it |
| GMV Max ROI protection, LIVE | ROI protection page, December 2026 | named | 2 | more than 2 manual Target ROI adjustments void the day |
| GMV Max Growth autopilot | Compensation rules page, August 2026 | named | 0 | changing the 7-day ROI target voids the cycle; one budget change on day one is exempt |
<!--/table-->

Sources: F95, F80, F26, F96, F97, F98, F99, F100, F25, F101, F102, F103

For a cost bid TikTok's app page uses the new, less strict bid after a mid-flight change `[M]` F102; for IAA tROAS it uses the higher bid `[M]` F103. Example 8 computes what each rule does to the credit.

### 4.10 The 2027 GMV Max dates

The library carried three developer dates: the Legacy Manual Flow creation and copy APIs stop on 1 January 2027, campaign-level customized posts end for GMV Max on 15 January 2027, and the legacy campaign status endpoint stops handling GMV Max on 28 February 2027. TikTok's breaking-changes page, read in a browser on 2026-12-18, lists the same three dates and the same endpoints `[M]` F104, F105, F106, F107. The table counts the days from the reading date. Nothing needs correcting in module 15.

<!--table:dates-->
| Change (developer breaking-changes page) | Date | Days after the reading date 2026-12-18 |
|---|---|---|
| Legacy Manual Flow creation and copy APIs stop (Sales, App Promotion, Lead Generation) | 2027-01-01 | 14 |
| Campaign-level customized posts end for GMV Max endpoints | 2027-01-15 | 28 |
| Legacy campaign status endpoint stops handling GMV Max | 2027-02-28 | 72 |
<!--/table-->

Sources: F104, F105, F106, F107

## 5. Worked examples

Inputs are illustrative inputs, not a benchmark and not TikTok data, except where an example says it uses TikTok's own figures. Every number below is computed by the script.

### Example 1. Which orders the ROI counts

Illustrative Product GMV Max toy: cost <!--c:p_cost-->1,000<!--/c-->, revenue from paid orders <!--c:p_paid-->3,000<!--/c-->, revenue from organic orders <!--c:p_org-->2,000<!--/c-->. Illustrative LIVE toy: cost <!--c:l_cost-->500<!--/c-->, revenue attributed to ads <!--c:l_ad-->1,500<!--/c-->, whole liveroom revenue <!--c:l_room-->4,000<!--/c-->.

<!--table:roi_defs-->
| Campaign type | ROI as TikTok defines it | Toy numerator | Toy cost | Toy ROI |
|---|---|---|---|---|
| Product GMV Max | Gross revenue of all attributed orders, paid and organic, divided by cost | 5,000 | 1,000 | 5.0 |
| Same toy, paid orders only (not a GMV Max figure) | Our comparison only | 3,000 | 1,000 | 3.0 |
| LIVE GMV Max | Total liveroom gross revenue divided by ad cost | 4,000 | 500 | 8.0 |
| LIVE Shopping Ads | Ad gross revenue divided by ad cost | 1,500 | 500 | 3.0 |
<!--/table-->

- <!--c:sent_prod_roi-->With the toy figures the ROI that counts paid and organic orders is 5.0 and the ROI that counts paid orders only is 3.0; the all-orders figure is higher by 2.0, and 40% of its revenue is organic.<!--/c-->
- <!--c:sent_live_roi-->With the toy figures the LIVE GMV Max style ROI (whole liveroom revenue over ad cost) is 8.0 and the LIVE Shopping Ads style ROI (revenue attributed to ads over ad cost) is 3.0; the liveroom figure is higher, because its numerator is the larger of the two revenues.<!--/c-->

### Example 2. Gross target and Net Sales target (TikTok's example)

- <!--c:sent_net-->TikTok's example, a gross ROI target of 10 with a 10% refund rate, suggests a Net Sales ROI target of 9; the net target is lower than the gross one, and 10 times (1 minus 0.10) gives 9.<!--/c-->

### Example 3. Recommended ROI and budget

Illustrative history: non-LIVE GMV <!--c:h_gmv-->12,000<!--/c--> on ad cost <!--c:h_cost-->2,000<!--/c-->, so the recommended ROI by TikTok's formula is <!--c:rec_roi-->6.0<!--/c-->.

<!--table:rec-->
| ROI target entered | Share of the recommended ROI | Recommended budget (2 × historical non-LIVE GMV ÷ target) |
|---|---|---|
| 6.0 | 100% | 4,000 |
| 5.0 | 83% | 4,800 |
| 4.0 | 67% | 6,000 |
<!--/table-->

- <!--c:sent_rec-->Lowering the ROI target from 6.0 to 5.0 and then 4.0 raises the recommended budget from 4,000 to 4,800 and 6,000: a lower target gives a higher budget, because the target is in the denominator.<!--/c-->

### Example 4. What the ROI target does in the model

The eight toy auctions and the budget <!--c:budget-->12.00<!--/c--> are those of [Example 1 on the bid-strategies page](bid-strategies.md#example-1-the-eight-auctions-and-the-budget); each row is the exact best set of auctions under the limits, found by trying every subset.

<!--table:roi_model-->
| Model | ROI target | Auctions won | Spend | Expected GMV | ROI reached | Budget left unspent |
|---|---|---|---|---|---|---|
| Max delivery (no ROI constraint) | none | A, B, C, E, G | 11.50 | 30.70 | 2.67 | 0.50 |
| Target ROI (ROI constraint) | 2.4 | A, B, C, E, G | 11.50 | 30.70 | 2.67 | 0.50 |
| Target ROI (ROI constraint) | 3.0 | A, B, C, E | 8.50 | 26.70 | 3.14 | 3.50 |
| Target ROI (ROI constraint) | 4.5 | C | 2.00 | 9.00 | 4.50 | 10.00 |
| Target ROI (ROI constraint) | 6.0 | none | 0.00 | 0.00 | none | 12.00 |
<!--/table-->

- <!--c:sent_rt-->As the ROI target rises from 2.4 to 6.0, the toy campaign's spend falls from 11.50 to 0.00 and its expected GMV falls from 30.70 to 0.00; with no ROI constraint the expected GMV is 30.70, and no row with a target has more.<!--/c-->
- <!--c:sent_under-->With no ROI constraint the toy campaign still leaves 0.50 of the budget of 12.00 unspent, because the next auction does not fit; under 3 of the 4 targets (3.0, 4.5, 6.0) it leaves more than that, which agrees with TikTok saying a GMV Max campaign spends its full budget only if the ROI target is met.<!--/c-->
- <!--c:md_vs-->The Max delivery row reaches an ROI of 2.67, lower than the 3.14 reached under a target of 3.0, and its expected GMV is higher (30.70 against 26.70); this fits TikTok describing Max delivery as spending the entire budget while ROI may fluctuate.<!--/c-->

### Example 5. ROI protection, TikTok's example

TikTok's example has two periods with different ROI targets:

<!--table:rp_periods-->
| Period | ROI target | Gross revenue | Cost | Period's ROI |
|---|---|---|---|---|
| Period 1 | 10 | 200 | 10 | 20.0 |
| Period 2 | 5 | 100 | 50 | 2.0 |
<!--/table-->

Total gross revenue is <!--c:rp_gr-->300<!--/c--> and total cost <!--c:rp_cost-->60<!--/c-->; the denominator of the daily target (each period's revenue over its target, added up) is <!--c:rp_den-->40<!--/c-->, so the daily target is <!--c:rp_dt-->7.5<!--/c-->, the threshold is <!--c:rp_thr-->6.75<!--/c--> and the day's ROI is <!--c:rp_roi-->5.0<!--/c-->.

- <!--c:sent_rp-->In TikTok's example the day's ROI is 5.0, below the threshold 6.75 (90% of the daily ROI target 7.5), so the page's formula pays 15.56; after the credit the cost is 44.44 and the ROI is 6.75, exactly the threshold.<!--/c-->

Three single-target toy days with the same formula (illustrative):

<!--table:rp_days-->
| Toy day (single target) | ROI target | Gross revenue | Cost | Day's ROI | Threshold (90% of target) | ROI below threshold | Credit |
|---|---|---|---|---|---|---|---|
| ROI below 90% of target | 5.0 | 400 | 100 | 4.00 | 4.50 | yes | 11.11 |
| ROI at 90% of target | 5.0 | 450 | 100 | 4.50 | 4.50 | no | 0.00 |
| ROI above 90% of target | 5.0 | 500 | 100 | 5.00 | 4.50 | no | 0.00 |
<!--/table-->

### Example 6. Growth autopilot compensation, TikTok's example

Only the first row uses TikTok's figures. The other rows are toy inputs of ours (our assumptions, `[I]`); they reuse the Growth Investment from TikTok's example, or set it to zero where the row says so.

- <!--c:sent_ga-->In TikTok's example the 7-day ROI is 3.75, below the threshold 4.5; spend 1,200 minus GMV over the threshold (1,000) minus Growth Investment 100 gives 100, which is lower than the 200 it would be without the Growth Investment deduction.<!--/c-->
- <!--c:sent_ga2-->In the toy case of spend 1,000 and GMV 4,200 the ROI is 4.20, below the threshold 4.5, yet with a Growth Investment of 100 the compensation is 0.00; with no Growth Investment it would be 66.67, which is higher (the Growth Investment is subtracted before anything is paid).<!--/c-->

<!--table:ga_cases-->
| Case | 7-day spend | 7-day GMV | Growth Investment | 7-day ROI | ROI below 4.5 (90% of target 5) | Compensation |
|---|---|---|---|---|---|---|
| TikTok's example (Growth Investment 100) | 1,200 | 4,500 | 100 | 3.75 | yes | 100.00 |
| Toy: spend 1,000, GMV 4,200, Growth Investment 100 (our assumption, the module 04 case) | 1,000 | 4,200 | 100 | 4.20 | yes | 0.00 |
| Toy: spend 1,000, GMV 4,200, Growth Investment 0 (our assumption) | 1,000 | 4,200 | 0 | 4.20 | yes | 66.67 |
| Toy: spend 1,200, GMV 5,400 (exactly 90% of target), Growth Investment 100 (our assumption) | 1,200 | 5,400 | 100 | 4.50 | no | 0.00 |
<!--/table-->

### Example 7. TikTok's bid protection examples, recomputed

<!--table:bp-->
| Page | TikTok's inputs | Spend ÷ expected spend | Credit formula as the page words it | Credit by our formula | Credit TikTok states |
|---|---|---|---|---|---|
| Smart+ Sales, lead and app pages | Target Cost per Result 10.00; spend 500.00; 25 conversions | 2.0 | spend − 1.2 × bid × conversions | 200.00 | 200.00 |
| Smart+ app page, ROAS | ROAS bid 0.8; value 60.00; spend 100.00 | 1.33 (the page prints 1.3) | spend − value ÷ ROAS bid | 25.00 | 25.00 |
| IAA tROAS page, ROAS | ROAS bid 0.8; value 60.00; spend 100.00 | 1.33 | spend − 1.2 × value ÷ ROAS bid | 10.00 | 10.00 |
| Incentive offer page, ROAS | ROAS bid 2.0; value 100.00; spend 80.00 | 1.60 | spend − value ÷ ROAS bid | 30.00 | 30.00 |
| Incentive offer page, Cost Cap | Cost Cap 10.00; actual CPA 18.00; 25 conversions | 1.8 | (CPA − bid) × conversions | 200.00 | 200.00 |
<!--/table-->

- <!--c:sent_bp_roas-->For the same ROAS inputs (bid 0.8, value 60.00, spend 100.00) the app page's formula pays 25.00 and the IAA tROAS page's formula pays 10.00; the IAA credit is lower by 15.00, which is 0.2 × expected spend of 75.00.<!--/c-->
- <!--c:sent_bp_buffer-->In the Target Cost per Result example the credit is 200.00 with the 1.2 buffer; without the buffer it would be 250.00, which is lower by 50.00 (0.2 × bid × conversions).<!--/c-->
- The Incentive offer page's ROAS example has expected spend <!--c:ip_exp-->50.00<!--/c--> and an ad credit of <!--c:ip_credit-->30.00<!--/c--> when read as actual minus expected; the page's own words, expected minus actual, would give a negative amount, as the bid-strategies page noted.

Safe Budget Increase, TikTok's example (base budget <!--c:sbb_base-->1,000<!--/c-->, increase <!--c:sbb_inc-->500<!--/c-->):

<!--table:sbb-->
| Spend | Spend from the increased budget (spend − base) | Uses the increased budget | Spend the incentive covers |
|---|---|---|---|
| 1,300 | 300 | yes | 1,300 |
| 900 | 0 | no | 0 |
<!--/table-->

- <!--c:sent_sbb-->A spend of 1,300 is above the base budget of 1,000 and within base plus increase (1,500), so it uses 300 of the increase; a spend of 900 is below the base and uses none.<!--/c-->

### Example 8. Conversion thresholds and a mid-flight bid change

<!--table:minconv-->
| Programme | Page | Minimum per day |
|---|---|---|
| Smart+ Bid Protection, lead generation | Lead page, August 2026 | 2 |
| Smart+ Bid Protection, Sales | Sales page, August 2026 | 5 |
| Smart+ Bid Protection, app installs and retargeting | App page, August 2026 | 5 |
| Smart Bid Protection, IAA tROAS | IAA tROAS page, October 2026 | 50 |
<!--/table-->

- <!--c:sent_mc-->Lead generation asks for the fewest conversions a day (2), Sales and the app page ask for 5, and IAA tROAS asks for the most (50), 10 times the Sales figure.<!--/c-->
- <!--c:sent_bm_cpa-->Raising a cost bid from 10.00 to 20.00 (the app page's example) changes the credit in the toy case from 200.00 to none (the formula gives -100.00), a lower credit: the higher cost bid is the less strict one.<!--/c-->
- <!--c:sent_bm_roas-->For a ROAS bid the direction reverses: raising it from 0.8 to 1.0 moves the app-page credit in the toy case from 25.00 to 40.00, a higher credit, and lowering it to 0.5 gives none (-20.00). A rule that uses 'the higher bid' (IAA tROAS) and a rule that uses 'the less strict bid' (app page) therefore pick the same bid for a cost target but opposite bids for a ROAS target.<!--/c-->

### Example 9. How much do the budget increase rules add?

<!--table:auto-->
| Rule | Step | Times a day at most | Ceiling if each step adds a share of the original budget | Ceiling if each step compounds on the last |
|---|---|---|---|---|
| GMV Max, adds 50% of the daily budget each time (Help Center page) | 50% | 10 | 6.00 | 57.67 |
| Upgraded Smart+, raises by 20% (developer page); adds or compounds not stated | 20% | 10 | 3.00 | 6.19 |
<!--/table-->

- <!--c:sent_auto-->The GMV Max rule adds 50% of the daily budget each time, so its ceiling is 6.00 times the budget; the Smart+ page does not say whether its 20% steps add or compound, and the two readings give 3.00 (adding, lower than the GMV Max ceiling) or 6.19 (compounding, higher than the GMV Max ceiling).<!--/c-->

### Example 10. Dates and the day rules

- <!--c:sent_dates-->On 2026-12-18 the three developer changes are 14, 28 and 72 days away; the legacy status endpoint change comes 44 days after the campaign-level customized posts change.<!--/c-->
- <!--c:sent_dr-->Of the 8 programmes in the table, 6 name a manual bid or ROI-target change as something that voids a day or a cycle and 2 do not list it; 5 give a number of changes allowed and the numbers are not the same (0, 1, 2), so the day rules do not agree across programmes.<!--/c-->

## 6. What TikTok states, what is standard theory, and what is not stated

### 6.1 What TikTok states `[M]`

- Inputs and aims of each campaign type, and the return figures as section 4.2 sets them out.
- The recommended ROI and budget formulas, the ROI protection formula and example, the Growth autopilot formula and example, and the Smart+ Bid Protection formulas and examples (sections 4.4 to 4.8).
- The programme thresholds and the lists of edits that cancel a day (section 4.9).
- The three 2027 developer dates (section 4.10).
- Where TikTok's own pages disagree: gross revenue worded with platform discounts added back on the gross revenue and Product GMV Max reporting pages and removed on the shop ads reporting and Net Sales pages; the Incentive offer page's ROAS sentence against its example; the cost formula's 1.2 buffer against the app page's ROAS formula without one; the IAA formula with a buffer on the ROAS side; the Smart+ Bid Protection time window (whole duration against 3 full days); recommended ROI as a ratio of history against a percentile of similar products.
- Module corrections made on this card: module 07 said no platform page describes ROI protection, said its 25 February 2026 start was not on the page, and gave only one of the four gross revenue wordings; all three are corrected, and module 03's note that no page describes converting to Smart+ is corrected (see the changelog rows in [15 Sources and changelog](../15-sources-changelog.md)).

### 6.2 What is standard theory `[T]`

- A bidder chooses auctions to maximise total value under affine limits on spend, and the limits that matter are a budget and a return floor F63.
- Each limit has a multiplier, a shadow price; a limit that does not bind has a zero multiplier F27.
- With multipliers, the bid is the value plus multiplier terms divided by the sum of the multipliers, and it is near-optimal if and only if the auction is truthful F108.

### 6.3 What is our inference or arithmetic `[I]`

- Reading an ROI target as a return floor, and Max delivery as the same problem without it (section 4.4); the toy results in Example 4.
- That ROI protection leaves the day's ROI at exactly 90% of the target after the credit (section 4.7).
- That a higher cost bid is the less strict one while a higher ROAS bid is the stricter one (Example 8).
- Every number in section 5.

### 6.4 What TikTok does not state (in the pages read)

- Any objective function, constraint or bid rule for GMV Max or Smart+; whether the system solves the model of section 4.4.
- Whether the ROI figure counts refunds or cancellations; whether the reporting definition covers affiliate orders; which of the two gross revenue wordings on discounts (section 4.3) the ROI figure in your own report uses; check how your report defines it `[I]`.
- A day-count attribution window for LIVE GMV Max (the differences page gives only the scope: conversions within the liveroom while the campaign is active), and what happens between 1 and 3 days for Product GMV Max.
- What ROAS, cost per result and conversions include for Smart+ Web, App, Lead and Upgraded Smart+.
- How the ROI target acts on delivery in the Product GMV Max page itself, and how the recommended budget is computed on the ROI recommendation page.
- How many manual bid changes void a day under Smart+ Bid Protection for Sales, lead and app installs; how the Smart+ budget increase steps combine; whether duplicating into Smart+ changes the original.
- A compensation formula for Safe Budget Increase.

## 7. What this means in practice

Only where a source supports the action; the reasoning is marked `[I]`.

1. **Read the ROI as an all-orders figure.** For Product GMV Max it counts paid and organic orders, so compare it with Video or Product Shopping Ads only with care `[M]` F17, F18 `[I]`.
2. **Judge products and videos by gross revenue rather than product ROI.** TikTok says product ROI can look low when ad spend is high, because it counts organic orders too `[M]` F2.
3. **Set the ROI target near the recommended value and keep it for three full days.** A target above historical levels limits delivery; a lower one raises spend and GMV F10, F9, F67 `[M]`.
4. **Do not edit while protection applies.** ROI protection is voided by raising the target, lowering it more than once, pausing, deleting, or editing products on that day F99, F100; Growth autopilot is voided by changing its 7-day target F101 `[M]`.
5. **Treat a bid change as costly under Smart+ Bid Protection.** The pages differ on how costly (section 4.9), so use the strictest reading when unsure `[I]`.
6. **Check what "ROAS" means in your own reports before comparing Smart+ with GMV Max.** The pages read do not say `[M]`; module 10 and T-11 cover windows.

## 8. Connects to

- [03 Campaign structure](../03-campaign-structure.md) (Smart+, duplication, bid protection), [04 Bidding and budget](../04-bidding-budget.md) (GMV Max budget, Growth autopilot) and [07 Catalog and commerce](../07-catalog-commerce.md) (Product and LIVE GMV Max): the modules this page reads and corrects.
- [The maths of TikTok's bid strategies](bid-strategies.md): the bid types behind GMV Max and Smart+, and the bid-change figures.
- [Auction ranking, price, pacing and budget allocation](auction-pacing.md): pacing and the daily budget; [Statistics of the learning phase](learning-phase-stats.md): learning thresholds.
- [Limits and rules reference](../reference/limits.md) and [Settings reference](../reference/settings.md): ranges and enums.
- [10 Measurement](../10-measurement.md): attribution windows and modelled conversions.
- Counterparts: [Meta bid strategies](../../meta/maths/bid-strategy-maths.md).

## 9. Sources

TikTok Help Center pages read by web fetch on 2026-12-18, each with its own "last updated" date: ROI protection for GMV Max (December 2026), Growth autopilot compensation rules (August 2026), Product GMV Max reporting (November 2026), Product GMV Max (September 2026), GMV Max attribution, LIVE GMV Max (September 2026), differences between LIVE Shopping Ads and LIVE GMV Max (September 2026), Maximize Net Sales (November 2026), gross revenue for TikTok Shop ads (August 2025), Max delivery best practices (October 2026), best practices for Product GMV Max (June 2026), ROI recommendation (March 2026), Smart+ Bid Protection (general, October 2026; Sales, lead and app installs, August 2026), Smart Bid Protection for IAA tROAS (October 2026), Safe Budget Boost (September 2026), Upgraded Smart+ (October 2026), Smart+ Web (March 2026), Smart+ App (August 2026), duplicating into Smart+ (October 2026). Two developer pages read in a browser on 2026-12-18: breaking changes and deprecation timeline, and Create GMV Max Campaigns. Older TikTok facts: 2026-12-05 to 2026-12-17.

Textbook and theory: Aggarwal, Badanidiyuru and Mehta, "Autobidding with Constraints", WINE 2019; Boyd and Vandenberghe, Convex Optimization. The textbook facts were read for Meta's page and reused with their ids.

Not read: any Ads Manager or Seller Center screen (no account page was opened); developer pages other than the two named; the Help Center pages behind facts reused from earlier cards.

Look up a fact number in `tiktok/research/source-maps/maths-gmv-max-smart-plus.json`.

Sources: F28, F2, F19, F20, F63
