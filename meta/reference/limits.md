# Meta limits and rules reference

Verified on: 2026-11-30 to 2026-12-18 · Tags: see [README](../README.md#evidence-tags)

The numbers Meta sets, in one place: minimums, maximums, thresholds, file and text specs, time windows and policy limits, one row each. Use this page to look a figure up, and the numbered modules to understand what it does.

## How to read it

- Every row is `[M]`: it comes from Meta's own pages or from Ads Manager screens recorded for this library.
- **Value** is as the source writes it. A "recommended" value is advice, not a hard limit.
- **Checked** is the day the page was read. Facts from the first research round carry no date of their own, so they show the day that round read them (2026-11-30 or 2026-12-01).
- **Source** numbers belong to this page. To see a fact and its address: `python3 research-kit/tools/kb_query.py --facts meta/research/facts.jsonl --cite limits F1`
- **Pages disagree** means two current Meta pages give different figures. Both are kept; check the screen or tool you are using.

## What it does not do

- It holds only limits that a recorded fact states with a number. Rules without a number, such as what may not be advertised, are in [13 — Policy, privacy and account health](../13-policy-privacy.md).
- An AI model (Gemini) sorted the facts into rows, and a script then checked that every value appears in a fact the row cites. A script cannot check wording, so before a decision that costs money, read the fact and Meta's current page.
- Meta changes these often.

## Contents

| Section | Rows |
|---|---|
| [Learning phase](#learning-phase) | 15 |
| [Budget, spend and billing](#budget-spend-and-billing) | 85 |
| [Bidding and delivery](#bidding-and-delivery) | 87 |
| [Audiences and targeting](#audiences-and-targeting) | 103 |
| [Creative, formats and text](#creative-formats-and-text) | 205 |
| [Attribution windows](#attribution-windows) | 39 |
| [Measurement, signals and tests](#measurement-signals-and-tests) | 214 |
| [Catalog and shops](#catalog-and-shops) | 183 |
| [Leads, messaging and calls](#leads-messaging-and-calls) | 105 |
| [App promotion](#app-promotion) | 37 |
| [Policy and review](#policy-and-review) | 54 |
| [Accounts, access and API limits](#accounts-access-and-api-limits) | 156 |
| [Replaced figures](#replaced-figures) | 2 |

## Learning phase

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| Conversions per week to learn, recommended minimum | 50 conversions per week | Ad sets maximising number of conversions | 2026-11-30 | F1, F2 |
| CRM learning phase duration | 2 to 4 weeks | Conversions API for CRM after funnel analysis or verification. **Pages disagree**; this figure: developer docs, page `6-follow-up-steps` | 2026-12-05 | F3–F7 |
| CRM learning phase duration | 3 to 4 weeks | Conversions API for CRM after funnel analysis or verification. **Pages disagree**; this figure: developer docs, page `conversions-api-crm-for-platforms` | 2026-12-04 | F8 |
| Goal conversions per week, recommended minimum | 50 conversions/week | Ad sets optimising to maximise conversions | 2026-11-30 | F9 |
| In Training stage duration, maximum | 14 days | Custom Attribution Source (CAS) from first high-quality event | 2026-11-30 | F10 |
| Learning phase duration, estimated | 2 to 4 weeks | Conversion Leads CRM integration | 2026-11-30 | F11 |
| Meta purchases to complete learning phase, minimum | 5 purchases | Shops ads | 2026-12-05 | F12–F15 |
| Optimisation events before setting a cost cap, recommended minimum | 50 optimisation events | Ad sets since the last significant edit | 2026-12-05 | F16–F18 |
| Production model training period | 1 to 2 months | Conversion Leads CRM integration after funnel configuration | 2026-11-30 | F19 |
| Purchase events in 7 days to exit learning, approximate | 50 events | Ad sets (per 7 days) | 2026-12-01 | F20 |
| Results needed to exit learning phase, weekly | 50 results | Standard ad sets in the week after the last significant edit | 2026-12-05 | F21–F26 |
| Share of total spend in learning phase, recommended maximum | 20% | Advertiser accounts | 2026-11-30 | F27 |
| Time before learning limited check | 7 days | Shops ads | 2026-12-05 | F13, F28 |
| Time to peak performance, typical | two weeks | Value optimisation for lead ads | 2026-11-30 | F29 |
| Website purchases to complete learning phase, minimum | 17 purchases | Shops ads | 2026-12-05 | F12–F15 |

Sources: F1–F29

## Budget, spend and billing

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| Account spending limit change update time, approximate | 15 minutes | Ad accounts creating or changing an account spending limit | 2026-12-05 | F30, F31 |
| Account spending limit reset update time, approximate | 15 minutes | Ad accounts resetting an account spending limit | 2026-12-05 | F32, F33 |
| Accrued costs required for monthly bill date charge, minimum | 1.00 USD | Automatic billing accounts | 2026-11-30 | F34, F35 |
| Ad accounts per payment method, typical maximum | ten ad accounts | Payment methods | 2026-11-30 | F36 |
| Ad set budget sharing portion of daily budget, maximum | 20% | Campaigns using ad set budgets without a campaign budget | 2026-12-18 | F37–F45, F1297 |
| Ad set daily budget, minimum | 1.00 USD/day | Ad sets with a daily budget | 2026-12-05 | F46 |
| Ad set daily spend multiplier with budget sharing, maximum | 1.75 | Ad sets with budget sharing (applied to daily plus shared budget) | 2026-12-05 | F47 |
| Ad set duration required for daily budget, minimum | 24 hours | Ad sets using daily_budget (must be longer than 24 hours) | 2026-12-18 | F48–F52, F1300 |
| Ad set maximum spend limit, minimum | 1 USD | Daily budget, highest volume, or impressions charge metrics | 2026-11-30 | F53 |
| Ad sets allowed to edit campaign budget or bid strategy, maximum | 70 ad sets | Published campaigns using Advantage+ campaign budget | 2026-11-30 | F54 |
| Ad sets in an Advantage+ campaign budget campaign, recommended maximum | 70 ad sets | Advantage+ campaign budget campaigns (more limits edits) | 2026-12-05 | F55–F57 |
| Ad sets per Advantage+ campaign budget campaign, maximum | 200 ad sets | Campaigns using Advantage+ campaign budget | 2026-12-05 | F58 |
| Ad sets per campaign including inactive ones, maximum | 200 ad sets | Advantage+ campaign budget campaigns; the Marketing API campaign reference gives 200 ad sets per ad campaign without naming a budget type | 2026-12-18 | F59, F1294 |
| Ad sets threshold restricting post-publish edits | 70 ad sets | Campaigns using Advantage+ campaign budget | 2026-12-05 | F60, F61 |
| Ads restart time after removing account spending limit, approximate | 15 minutes | Ad accounts removing an account spending limit | 2026-12-05 | F62 |
| Apple service fee on ad payments | 30% | Adding funds in the Instagram iOS app in most regions | 2026-12-05 | F63 |
| Average monthly cost lookback window | six months | AWS ECS Express gateways cost management page | 2026-11-30 | F64 |
| Bank statement reference number length | 10 characters | Meta ad charges on bank statements (after FACEBK* or FACEBOOK INC.) | 2026-12-05 | F65 |
| Billable day duration | 24 hours | Direct debit or manual payment accounts | 2026-11-30 | F66 |
| Brand Lift default minimum budget | 15,000 USD | Brand Lift tests in unlisted countries (as of 15 September 2026) | 2026-12-05 | F67–F69 |
| Budget alert thresholds, maximum | two thresholds | AWS ECS Express gateways cost management page | 2026-11-30 | F64 |
| Budget change update time, maximum | 15 minutes | Ad sets and campaigns | 2026-12-05 | F70–F73 |
| Budget coverage, minimum recommended | 50 conversions per week | Value optimisation for lead ads | 2026-12-05 | F29, F74 |
| Campaign spend cap, minimum | 100 USD | Marketing API campaign spend_cap (or approximate local equivalent); setting 922337203685478 removes the cap | 2026-12-18 | F1295 |
| Campaign spending limit removal save time, approximate | 15 minutes | Campaigns removing a campaign spending limit | 2026-12-05 | F75 |
| Card verification charge | 3 INR | Card verification in India (refunded after verification) | 2026-12-05 | F76–F78 |
| Charge per billing transaction, maximum | 5,000 or 15,000 INR | Verified cards billed at threshold in India | 2026-12-05 | F79 |
| Cloud storage cost, starting minimum | 30 USD per month | Conversions API Gateway | 2026-11-30 | F80 |
| Credit limit increase request review time | 1 to 3 working days | Monthly invoicing credit limit increase requests | 2026-12-05 | F81 |
| Daily budget overspend flexibility, maximum | 75% | Ad sets and campaigns with daily budgets | 2026-12-05 | F82–F90 |
| Daily budget relative to average performance goal cost, recommended minimum | 10 times average cost | Campaigns and ad sets with daily budgets | 2026-11-30 | F91, F92 |
| Daily budget relative to cost per result goal, recommended minimum | 5 times goal | Campaigns using the cost per result goal bid strategy | 2026-11-30 | F93 |
| Daily or lifetime budget value, minimum | 0 | Ad sets (must be greater than 0) | 2026-12-04 | F52, F94–F96 |
| Daily spending cap as percent of daily budget, maximum | 175% | Daily budgets without ad set budget sharing | 2026-12-05 | F97, F98 |
| Daily spending cap with ad set budget sharing, maximum | 210% | Ad sets with budget sharing turned on | 2026-12-05 | F37, F99 |
| Difference between ad set minimum and maximum spend limits, minimum | 0.9% | Ad sets using both minimum and maximum spend limits | 2026-11-30 | F100 |
| Difference between ad set minimum and maximum spend limits, minimum | 1 USD | Ad sets using both minimum and maximum spend limits | 2026-11-30 | F100 |
| Direct debit or manual payment charge frequency, maximum | once a day | Direct debit or manual payment accounts without a threshold | 2026-11-30 | F66 |
| Existing customer budget percentage, range | 0 to 100% | Advantage+ shopping campaign ad sets | 2026-11-30 | F101 |
| Free WhatsApp service messages per month, maximum | 1,000 service messages | WhatsApp Business per phone number (from 2026-10-01) | 2026-11-30 | F102 |
| High-demand period duration, minimum | 3 hours | Budget scheduling high-demand periods | 2026-11-30 | F103 |
| High-demand period total budget cap, maximum | 8 times daily budget | Budget scheduling high-demand periods | 2026-11-30 | F103 |
| High-demand periods per campaign or ad set, maximum | 50 periods | Campaigns or ad sets using budget scheduling | 2026-11-30 | F103 |
| Impressions per CPM billing unit | 1,000 impressions | Ads billed by impressions (CPM) | 2026-12-05 | F104 |
| Invoice threshold for smaller campaigns | 25 USD | Direct debit or manual payment accounts without a threshold | 2026-11-30 | F66 |
| Invoice time limit for smaller campaigns | 7 days | Direct debit or manual payment accounts without a threshold | 2026-11-30 | F66 |
| Lifetime budget reduction buffer above spend, minimum | 10% | Lowering a lifetime budget (percent of past 2 days' spend) | 2026-11-30 | F105 |
| Limited spend to excluded placements, maximum | 5% | Advantage+ placements soft opt-out (Sales and Leads objectives) | 2026-11-30 | F106, F107 |
| Lookback window for lifetime budget reduction buffer | 2 days | Lowering a lifetime budget | 2026-11-30 | F105 |
| Meta Business Agent Platform message rate | 2.00 USD per million tokens | Non-template messages on Meta Business Agent Platform (from 2026-07-01) | 2026-11-30 | F108 |
| Mid-day budget change daily spending limit above highest budget | 75% | Ad sets with a mid-day daily budget change | 2026-11-30 | F109 |
| Mid-week prorated spending margin, maximum | 25% | Ad sets started or budget-changed mid-week | 2026-12-05 | F110–F112 |
| Minimum daily budget for clicks, likes or video views | 2.50 USD | Marketing API ad sets using LOWEST_COST_WITHOUT_CAP (illustrative amount that can change; the page says minimum values are defined in terms of the daily budget but apply to lifetime budgets as well) | 2026-12-18 | F1302 |
| Minimum daily budget for impressions | 0.50 USD | Marketing API ad sets using LOWEST_COST_WITHOUT_CAP (illustrative amount that can change; the page says minimum values are defined in terms of the daily budget but apply to lifetime budgets as well) | 2026-12-18 | F1302 |
| Minimum daily budget for low-frequency actions | 40 USD | Marketing API ad sets using LOWEST_COST_WITHOUT_CAP (illustrative amount that can change; the page says minimum values are defined in terms of the daily budget but apply to lifetime budgets as well) | 2026-12-18 | F1302 |
| Minimum daily budget values for listed countries | 2x the table values, except low-frequency actions under LOWEST_COST_WITHOUT_CAP | Ad accounts from the countries listed on the Marketing API ad set page; the low-frequency actions row of the LOWEST_COST_WITHOUT_CAP table says its minimum daily budget is the same for all countries | 2026-12-18 | F1303 |
| Minimum daily budget with bid cap for clicks or actions | 5x the bid_amount | Marketing API ad sets using LOWEST_COST_WITH_BID_CAP (impressions: at least the bid_amount) | 2026-12-18 | F1303 |
| Minimum interval between ad currency changes | 60 days | Meta ads currency when there is no current balance | 2026-12-05 | F113 |
| Monthly invoice payment due time | 30 calendar days | Monthly invoicing accounts (from issue date) | 2026-12-05 | F114 |
| Monthly web-event ad spend for Gateway fit, recommended minimum | 300 USD per month | Conversions API Gateway | 2026-11-30 | F115 |
| New bank account payment method processing time | 3 to 4 days | Ad accounts adding a new bank account | 2026-12-05 | F116 |
| Past-year campaign spend requirement, minimum | 5,000 USD | Ad accounts (prorated for campaigns longer than 90 days) | 2026-11-30 | F117 |
| Peru RUC tax ID length | 11 digits | Peru ad accounts exempt from VAT (starting with 20) | 2026-12-05 | F118 |
| Pre-debit bank notification lead time, minimum | 24 hours | Card transactions under RBI rules in India | 2026-12-05 | F119 |
| Prior ad spend in last 90 days, minimum | 120,000 USD | Brand Lift tests | 2026-12-05 | F120, F121 |
| Spend allocated to excluded placements, maximum | 5% | Sales and Leads ad sets using placement_soft_opt_out (Marketing API) | 2026-11-30 | F122 |
| Spend on each excluded placement with soft opt-out, maximum | 5% | Ad sets using placement_soft_opt_out | 2026-11-30 | F123 |
| Spend on impression charging before switching charge choices, minimum | 10 USD | New ad accounts | 2026-12-05 | F124 |
| Starting budget, recommended minimum | 5 USD | New ad campaigns | 2026-12-05 | F125 |
| Time for spend limit edits to take effect, maximum | 15 minutes | Published spend limit edits | 2026-11-30 | F126 |
| VAT rate on ad purchases | 18% | Azerbaijan without a valid Tax ID (once applicable) | 2026-12-05 | F127 |
| VAT rate on ad purchases | 5% | Taiwan individuals without a BAN (future start date) | 2026-12-05 | F128 |
| VAT rate on digital services and ad purchases | 10% | Vietnam customers (effective 1 July 2025; previously 5%) | 2026-12-05 | F129–F133 |
| VAT rate on Facebook ad purchases | 14% | Botswana without a VAT registration number (from 1 October 2026) | 2026-12-05 | F134 |
| VAT rate on Facebook ad purchases | 18% | Congo Brazzaville Sold-to address (from 1 July 2026) | 2026-12-05 | F135 |
| VAT rate on Facebook ad purchases | 15% | Mauritius Sold-to address (from 1 March 2026) | 2026-12-05 | F136 |
| VAT rate on Facebook ad purchases | 20% | Morocco without a TIN (from 1 October 2026) | 2026-12-05 | F137 |
| VAT rate on Facebook ad purchases | 12% | Philippines (from 2 June 2025, or reverse charge for businesses) | 2026-12-05 | F138, F139 |
| Voided temporary authorisation charge removal time | 3 to 5 working days | Bank statements showing voided temporary authorisation charges | 2026-12-05 | F140, F141 |
| Wait after too many account spending limit changes | about an hour | Ad accounts that hit the change error | 2026-11-30 | F30 |
| Wait time after budget change before unpausing or changing bid, recommended | 15 minutes | Ad sets and campaigns after a budget change | 2026-12-05 | F142–F146 |
| Wait time to switch Advantage+ campaign budget on or off, minimum | 2 hours | Campaigns toggling Advantage+ campaign budget | 2026-12-05 | F147, F148 |
| Weekly spending cap as multiple of daily budget, maximum | 7 times daily budget | Daily budgets over a Sunday-to-Saturday week | 2026-12-05 | F84–F87, F97, F149–F151 |
| Weekly spending cap with ad set budget sharing, maximum | 7 x 1.2 times daily budget | Ad sets with budget sharing turned on | 2026-11-30 | F37 |
| Window before local day end to avoid brand budget changes | 1 hour | Product Set Optimization (PSO) budget splits | 2026-11-30 | F152 |

Sources: F29–F152, F1294, F1295, F1297, F1300, F1302, F1303

## Bidding and delivery

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| 15s ThruPlay threshold | 15 seconds | 15s ThruPlay performance goal (or 97% completion if shorter) | 2026-11-30 | F153 |
| 6s ThruPlay threshold | 6 seconds | 6s ThruPlay performance goal (or 97% completion if shorter, CPM billing) | 2026-11-30 | F153 |
| Ad scheduling slot interval for Reach and Frequency, minimum | 4 hours | Reach and Frequency ad sets using day_parting | 2026-11-30 | F154 |
| Ad scheduling slot interval, minimum | 1 hour | Standard ad sets using day_parting with lifetime budgets | 2026-11-30 | F154 |
| Ad update processing time, maximum | 8 hours | Ads in Processing delivery status | 2026-11-30 | F155 |
| Auction competition change comparison lookback | 3 days | Auction competition change metric | 2026-11-30 | F156 |
| Auction competition change significance threshold | 20% | Auction competition change metric | 2026-11-30 | F156 |
| Bid amount for IMPRESSIONS or REACH billing, minimum | 2 US cents | Marketing API ad sets (bid per 1,000 occurrences) | 2026-12-18 | F1301 |
| Bid amount for other billing events, minimum | 1 US cent | Marketing API ad sets (bid per occurrence) | 2026-12-18 | F1301 |
| Bid change recognition delay after a budget change | 15 to 20 minutes | Ad sets when both budget and bid are changed | 2026-12-05 | F146, F157 |
| Bid or budget changes per day, recommended maximum | 2 to 3 times | Active ad sets and campaigns | 2026-11-30 | F158 |
| Campaign duration for target frequency, minimum | 7 days | Reservation campaigns using target frequency | 2026-11-30 | F159 |
| Campaign duration for target frequency, recommended | 2 to 4 weeks | Reservation campaigns using target frequency | 2026-11-30 | F159 |
| Campaign duration, minimum recommended | 3 weeks | Value optimisation for lead ads | 2026-12-05 | F29, F160 |
| Campaign duration targeting iOS 14.5+ users, minimum | 3 days | Campaigns using Cost per result goal or ROAS goal | 2026-11-30 | F161, F162 |
| Competitive bid cheapest winning bids percentile | 1% | Lost auctions competitive bid metric | 2026-11-30 | F163 |
| Conversion events for website value optimisation, recommended minimum | 100 conversion events | Website conversions (standard and custom events) over the past 14 days | 2026-12-05 | F164, F165 |
| Conversion events per dataset, required | one conversion event | Predicted lifetime value (pLTV) web Conversions API optimisation | 2026-12-01 | F166 |
| Conversions in past 14 days, minimum | 100 conversions | Value optimisation for standard and custom web events and lead ads | 2026-12-05 | F29, F167, F168 |
| Conversions per week for ROAS goal, recommended minimum | 50 to 100 conversions/week | Ad sets using a ROAS goal | 2026-11-30 | F169 |
| Conversions per week, target minimum | 50 conversions per week | Value optimisation for lead ads | 2026-12-05 | F29, F160 |
| Cost per result goal increase when bid-constrained, recommended | 5 to 10% | Bid-constrained ad sets using cost per result goal | 2026-11-30 | F170 |
| CPA bid amount, minimum | 1 cent | Cost-per-action (CPA) ad sets in Marketing API | 2026-11-30 | F171 |
| CPV video view billing threshold | 10 seconds | Cost-per-view (CPA for video views) ads | 2026-11-30 | F172 |
| Criteria per value rule, maximum | 4 criteria | Value rules | 2026-11-30 | F173 |
| Criteria per value rule, required range | 1 to 4 criteria | Value rules in Marketing API | 2026-11-30 | F174, F175 |
| Criteria per value rule set editable in UI, maximum | 2 criteria | Value rule sets in Ads Manager UI | 2026-11-30 | F176 |
| Daily conversions per profit campaign, recommended minimum | 30 conversions | Profit value optimisation campaigns | 2026-11-30 | F177 |
| Date ranges for time-based ad rotation, minimum | two date ranges | Marketing API ad sets using time_based_ad_rotation_intervals | 2026-12-18 | F1305 |
| Deadline to create first ad for 1-2 day reservation | 6 hours | Reservation ad sets lasting 1 to 2 days | 2026-12-04 | F178 |
| Deadline to create first ad for 3-30 day reservation | 24 hours | Activated reservation ad sets lasting 3 to 30 days with no active ads | 2026-12-04 | F179 |
| Delivered prediction share required to edit or pause, minimum | 10% | Running reservation ad sets | 2026-12-04 | F180 |
| Distinct positive profit values, minimum | 3 values | Profit value optimisation campaigns | 2026-11-30 | F177 |
| Distinct purchase value ranges in a value set, minimum | four ranges | Maximise value of conversions | 2026-11-30 | F181 |
| Distinct values for pLTV website optimisation, minimum | 5 distinct values | pLTV on website conversions over the past 28 days | 2026-12-05 | F182, F183 |
| Distinct values for website value optimisation, recommended minimum | 5 distinct values | Website conversions (standard and custom events) over the past 14 days | 2026-12-05 | F164, F165 |
| Frequency control interval_days, range | 1 to 90 days | Marketing API ad sets using frequency_control_specs | 2026-12-18 | F1304 |
| Frequency control max_frequency, range | 1 to 90 | Marketing API ad sets using frequency_control_specs | 2026-12-18 | F1304 |
| In-app ad impressions for value optimisation, minimum | 15 in-app ad impressions | App value optimisation (in-app ad impressions) over the last 28 days | 2026-12-05 | F184, F185 |
| Lookback window for average cost per result | 30 days | Setting a starting cost per result goal | 2026-11-30 | F186 |
| Lookback window for conversion threshold | 14 days | Value optimisation for standard and custom web events and lead ads | 2026-12-05 | F29, F167, F168 |
| Lookback window for in-app ad impression value optimisation | 28 days | App value optimisation (in-app ad impressions) | 2026-12-05 | F184, F185 |
| Lookback window for in-app purchase value optimisation | 7 days | App value optimisation (in-app purchases) | 2026-12-05 | F184, F187 |
| Lookback window for pLTV website optimisation | 28 days | pLTV on website conversions | 2026-12-05 | F182 |
| Lookback window for website value optimisation, recommended | 14 days | Website conversions (standard and custom events) | 2026-12-05 | F164, F165 |
| Minimum ROAS goal, valid range | 0.01 to 1000.0 | Advantage+ shopping campaigns with LOWEST_COST_WITH_MIN_ROAS | 2026-11-30 | F188 |
| Non-video CPA billing attribution window | 1 day | Non-video cost-per-action ads (click-through) | 2026-11-30 | F172 |
| Predicted lifetime value distinct values, minimum | 5 distinct values | Value optimisation for predicted lifetime events | 2026-12-01 | F166, F167 |
| Predicted lifetime value events, minimum | 100 events per week | Value optimisation for predicted lifetime events | 2026-12-01 | F166, F167 |
| Predicted lifetime value lookback window | 4 weeks | Predicted lifetime value (pLTV) web Conversions API optimisation | 2026-12-01 | F166 |
| Predicted lifetime value lookback window | 28 days | Value optimisation for predicted lifetime events | 2026-11-30 | F167 |
| Ratio of maximum to minimum pLTV value, minimum | 3 times | Predicted lifetime value (pLTV) web Conversions API optimisation | 2026-12-01 | F166 |
| Reservation ad set duration, allowed range | 1 to 90 days | Reservation ad sets | 2026-12-04 | F189 |
| Reservation ad set pause duration before losing guarantee, maximum | 30 minutes | Reservation ad sets | 2026-12-04 | F190, F191 |
| Reservation ad set stop_time after prediction, maximum | 180 days | Reservation ad sets | 2026-12-04 | F192 |
| Reservation campaign end time on last day, earliest | 6AM | Reservation campaigns and ad sets (ad account timezone) | 2026-12-04 | F193, F194 |
| ROAS average floor API parameter, valid range | 100 to 10000000 | Advantage+ shopping campaigns with LOWEST_COST_WITH_MIN_ROAS | 2026-11-30 | F188 |
| ROAS average floor scaled API value, valid range | 100 to 10,000,000 | Marketing API roas_average_floor (0.01 to 1000.0 scaled 10,000x) | 2026-11-30 | F195 |
| ROAS goal reduction when bid-constrained, recommended | 5 to 10% | Bid-constrained campaigns using ROAS goal | 2026-11-30 | F196 |
| ROAS goal value, valid range | 0.001 to 1,000.00 | Ad set Performance goal ROAS setting in Ads Manager | 2026-11-30 | F197 |
| ROAS or CPA goal adjustment when missing target, recommended | 5 to 10% | Fully spent ad sets missing ROAS or CPA targets | 2026-11-30 | F198, F199 |
| Spend allowed on excluded placements, maximum | 5% | Campaigns with Allow limited spend to excluded placements enabled | 2026-11-30 | F200, F201 |
| Starting cost per result goal above average, recommended | 10 to 20% | Ad sets using a cost per result goal | 2026-11-30 | F186 |
| Starting ROAS goal below average ROAS, recommended | 10 to 20% | Campaigns using ROAS goal | 2026-11-30 | F202 |
| Time ads stop running on chosen end date | 23:59 | Facebook ads with a chosen end date | 2026-12-05 | F203 |
| Time before campaign end for the last ad rotation timestamp, minimum | 1 hour | Marketing API ad sets using time_based_ad_rotation_intervals | 2026-12-18 | F1305 |
| Time before end when reservation ad set cannot be edited | 24 hours | Active reservation ad sets | 2026-12-04 | F204 |
| Time for ad system to recognise a bid cap change | 15 to 20 minutes | Ad sets using bid cap cost controls | 2026-12-05 | F205 |
| Time on clicks before switching to purchases, recommended | 3 to 4 days | New travel campaigns | 2026-11-30 | F206 |
| Unique values per event, minimum | 5 unique values | Value optimisation for standard and custom web events and lead ads | 2026-12-05 | F29, F167, F207 |
| Value rule bid decrease percentage, valid range | 1 to 90% | Value rules with adjust_sign set to DECREASE | 2026-11-30 | F175 |
| Value rule bid decrease range | 1 to 90% | Value rules in Marketing API | 2026-12-01 | F208 |
| Value rule bid increase percentage, valid range | 1 to 1000% | Value rules with adjust_sign set to INCREASE | 2026-11-30 | F175 |
| Value rule bid increase range | 1 to 1000% | Value rules in Marketing API | 2026-12-01 | F208 |
| Value rule default bid adjustment | 1.0 | Value rules in Marketing API | 2026-11-30 | F209 |
| Value rule sets per ad account, maximum | 20 rule sets | Ad accounts using value rules | 2026-11-30 | F173 |
| Value rule sets per ad account, maximum | 6 sets | Ad accounts using value rules in Marketing API | 2026-12-01 | F208 |
| Value rules per rule set, maximum | 10 rules | Value rule sets | 2026-11-30 | F173 |
| Value rules per rule set, maximum | 10 rules | Value rule sets in Marketing API | 2026-12-01 | F208, F210 |
| Wait time after goal adjustment before re-evaluating, minimum | 7 days | Ad sets using Cost per result goal or ROAS goal | 2026-11-30 | F211–F214 |
| Wait time before adjusting target after raising budget | 1 week | Budget-constrained ad sets using ROAS or CPA goals | 2026-11-30 | F198, F199 |
| Web value set ranges per event, allowed range | 4 to 8 ranges | Web Maximise value of conversions | 2026-11-30 | F215 |
| Weekly conversion events for pLTV website optimisation, minimum | 100 conversion events per week | pLTV on website conversions over the past 28 days | 2026-12-05 | F182 |
| Weekly conversions for profit optimisation, minimum | 100 conversions | Profit value optimisation campaigns | 2026-12-05 | F177, F216 |
| Weekly conversions per ad set, minimum | 50 conversions | Conversion-optimised ad sets and initial tests | 2026-12-05 | F216–F218 |
| Weekly conversions per ad set, recommended minimum | 50 to 100 conversions | Ad sets using Cost per result goal or ROAS goal | 2026-11-30 | F214, F219, F220 |
| Weekly purchases for value optimisation, threshold | 50 purchases | Standard value optimisation (predicted lifetime value and profit ask for more; see their rows) | 2026-12-01 | F221 |

Sources: F29, F146, F153–F221, F1301, F1304, F1305

## Audiences and targeting

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| Account-level minimum age control, range | 18 to 25 years | Ad account controls for manual sales and Advantage+ shopping campaigns | 2026-11-30 | F222 |
| Advantage+ audience minimum age | 18 years | Leads campaigns with Advantage+ ON | 2026-11-30 | F223 |
| Age threshold below which app audience options are limited | 18 years | Custom Audiences for apps | 2026-11-30 | F224 |
| All video viewers threshold, minimum | 3 seconds | Video engagement custom audiences | 2026-11-30 | F225 |
| App activity custom audience pre-population time, maximum | up to an hour | App activity custom audiences | 2026-11-30 | F226 |
| Audience rule retention window, range | 1 to 365 days | Website, mobile app and offline custom audience rules in API | 2026-11-30 | F227 |
| Audience size for best delivery, recommended range | 2 to 10 million people | Ad sets generally | 2026-12-05 | F228 |
| Audience size for delivery, minimum | 20 people | Advantage+ catalog ads | 2026-11-30 | F229 |
| Audience size for interest targeting, recommended minimum | 2 million people | Campaigns using interest targeting | 2026-12-05 | F230 |
| Audience size for overlap tool, minimum | 10,000 Accounts Centre accounts | Audience overlap tool in Audiences | 2026-11-30 | F231, F232 |
| Audience size, recommended minimum | 1 million people | Tailored campaigns | 2026-11-30 | F233 |
| Audience size threshold for Detailed Targeting Search filter | 2,000 people | Detailed Targeting Search API without limit_type | 2026-11-30 | F234 |
| Audiences compared in overlap tool, maximum | 5 audiences | Audience overlap tool in Audiences | 2026-11-30 | F231, F235 |
| Automatic recent-purchaser exclusion retention, allowed values | 30, 60, 90, 180 or 730 days | Ad sets with existing-customer exclusion goals in Marketing API | 2026-12-18 | F236, F1307 |
| Broad category clusters per ad, maximum | 50 pairs | custom_broad_category targeting in Marketing API | 2026-11-30 | F237 |
| Cities per ad, maximum | 250 cities | Ad targeting in Marketing API | 2026-11-30 | F238 |
| College graduation year limit | 1980 | Advanced demographics college_years targeting | 2026-11-30 | F238, F239 |
| Colleges, workplaces or majors per ad, maximum each | 200 items | Ad targeting in Marketing API | 2026-11-30 | F238 |
| Colleges, workplaces or majors per ad, recommended each | 100 items | Ad targeting in Marketing API | 2026-11-30 | F238 |
| Connections per ad, maximum | 50 connections | Ad targeting in Marketing API | 2026-11-30 | F238 |
| Conversion lookalike data lookback, maximum | 180 days | Campaign or ad set conversion lookalike audiences | 2026-12-18 | F240, F1327 |
| Criteria per Facebook Page engagement audience, maximum | 5 criteria | Facebook Page engagement custom audiences | 2026-11-30 | F241 |
| Custom audience pagination limit, recommended | 20 | Marketing API custom audience reads with pagination | 2026-12-18 | F1322 |
| Custom audiences from your website, maximum | 10000 audiences | Audience count limit in the Marketing API Custom Audiences guide FAQ | 2026-12-18 | F1321 |
| Custom audiences per ad account, maximum | 500 audiences | Ad accounts | 2026-11-30 | F242 |
| Custom location targeting radius, range in kilometres | 1 to 80 km | custom_locations targeting in Marketing API | 2026-11-30 | F243 |
| Custom location targeting radius, range in miles | 0.63 to 50 miles | custom_locations targeting in Marketing API | 2026-11-30 | F243 |
| Custom locations per ad, maximum | 200 locations | Ad targeting in Marketing API | 2026-11-30 | F238 |
| Customer file custom audience retention_days, range | 1 to 180 days | Customer File Custom Audiences in the Marketing API; default is forever if not specified | 2026-12-18 | F1323 |
| Customer list age before Outdated status | 30 days | Customer-list custom audiences | 2026-12-05 | F244, F245 |
| Customer list file size, minimum | 1,000 customers | CSV or TXT customer list uploads | 2026-11-30 | F246 |
| Customer list match score scale, maximum | 10 | Customer-list custom audiences (in 0.5 increments) | 2026-12-05 | F247–F249 |
| Customer-list audience change processing time, typical maximum | 24 hours | Customer file custom audiences | 2026-12-18 | F250, F251, F1317 |
| Customer-list upload session timeout | 90 minutes | Customer-list uploads when last_batch_flag is not sent | 2026-12-18 | F252, F1318 |
| Default minimum age | 18 years | Advantage+ app campaigns globally (21 in some countries) | 2026-12-05 | F253–F255 |
| Default minimum age in some countries | 21 years | Advantage+ app campaigns in certain countries | 2026-12-05 | F253–F255 |
| Engaged video viewers threshold, minimum | 10 seconds | Video engagement custom audiences | 2026-11-30 | F225 |
| Engagement custom audience retention, maximum | 730 days | Instagram business profile and Instant Experiences engagement custom audiences | 2026-11-30 | F256 |
| Engagement custom audience retention, maximum | 90 days | Lead ads engagement custom audiences | 2026-11-30 | F256 |
| Engagement custom audiences per ad account, maximum | 500 audiences | Ad accounts creating engagement custom audiences | 2026-11-30 | F257 |
| Events engagement custom audience build time, maximum | 24 hours | Events engagement custom audiences | 2026-11-30 | F258 |
| Events engagement custom audience retention, maximum | 365 days | Events engagement custom audiences | 2026-11-30 | F258 |
| Expiring audience deletion window | 90 days | Audiences that began to expire and stay unused (Marketing API custom audience reference) | 2026-12-18 | F1324 |
| Expiring audience grace period before deletion | 90 days | Audiences in EXPIRING status | 2026-11-30 | F259 |
| Extended custom audience retention window, recommended | 30 or 90 days | Retargeting custom audiences to increase size | 2026-11-30 | F260 |
| EXTERN_ID data retention period | 90 days | Customer-list custom audiences (Marketing API Custom Audiences guide) | 2026-12-18 | F1320 |
| Facebook Page engagement custom audience retention, maximum | 365 days | Facebook Page engagement custom audiences. **Pages disagree**; this figure: Help Centre | 2026-11-30 | F241 |
| Facebook Page engagement custom audience retention, maximum | 730 days | Facebook Page engagement custom audiences. **Pages disagree**; this figure: developer docs | 2026-11-30 | F256 |
| Filters per audience rule, maximum | 100 filters | Custom audience rules in Marketing API | 2026-11-30 | F261 |
| Flexible targeting secondary array size, maximum | 1,000 segments | flexible_spec in Marketing API | 2026-11-30 | F262 |
| Flexible targeting top-level array size, maximum | 25 arrays | flexible_spec in Marketing API | 2026-11-30 | F262 |
| General minimum target age | 13 years | Facebook and Instagram ads generally (higher in some jurisdictions) | 2026-11-30 | F238, F263–F265 |
| Geo markets per ad, maximum | 210 geo markets | Ad targeting in Marketing API | 2026-11-30 | F238 |
| Highly engaged video viewers threshold, minimum | 50% | Video engagement custom audiences | 2026-11-30 | F225 |
| Inactive lookalike audience threshold | 90 days | Lookalike audiences not used in active ads (Marketing API Lookalike Audiences guide) | 2026-12-18 | F1329 |
| Inclusion and exclusion rules per audience, maximum | 10 rules | Custom audience rules in Marketing API | 2026-11-30 | F261 |
| Interests per ad, recommended | 100 interests | Ad targeting in Marketing API | 2026-11-30 | F238 |
| Invalid entry samples returned per upload response, maximum | 100 samples | Customer-list uploads (Marketing API Custom Audiences guide) | 2026-12-18 | F1322 |
| Languages per ad, maximum | 90 languages | Ad targeting in Marketing API | 2026-11-30 | F238 |
| Languages per ad, recommended | 50 languages | Ad targeting in Marketing API | 2026-11-30 | F238 |
| Lookalike audience population time | 1 to 6 hours | Newly created lookalike audiences | 2026-12-18 | F266, F1325 |
| Lookalike audience population time, Delivery status section | about one hour | Newly created lookalike audiences; the same Marketing API page gives 1 to 6 hours in its Create section | 2026-12-18 | F1325 |
| Lookalike audience refresh interval | 3 days | Active lookalike audiences used in an ad set | 2026-12-18 | F266, F1325 |
| Lookalike audience size range in Ads Manager | 1 to 10% | Lookalike audience creation | 2026-12-05 | F267 |
| Lookalike audiences per source audience, maximum | 500 audiences | Single lookalike source audience | 2026-12-05 | F268, F269 |
| Lookalike audiences, maximum count | 500 audiences | Audience count limit in the Marketing API Custom Audiences guide FAQ | 2026-12-18 | F1321 |
| Lookalike Greater reach type size | 5% | Lookalike audiences using Greater reach type | 2026-12-18 | F270, F1328 |
| Lookalike ratio, range | 0.01 to 0.20 | Lookalike audiences in Marketing API (steps of 0.01) | 2026-12-18 | F271, F1326 |
| Lookalike seed members from one country, minimum | 100 people | Lookalike audiences built from a seed Custom Audience (Marketing API); allow_international_seeds set to true lets Facebook find the minimum in another country | 2026-12-18 | F1326 |
| Lookalike Similarity type size | 1% | Lookalike audiences using Similarity type | 2026-12-18 | F270, F272, F1328 |
| Lookalike source audience size, minimum | 100 people | Lookalike and value-based lookalike audiences | 2026-12-18 | F269, F273–F277, F1326 |
| Lookalike source audience size, recommended range | 1,000 to 5,000 people | Lookalike source audiences | 2026-12-05 | F269, F278 |
| Maximum target age | 65 years | Ad targeting age_max | 2026-11-30 | F238, F263, F264, F279–F281 |
| Minimum age (age_min) with Advantage+ audience on, range | 18 to 25 years | Ad sets with Advantage+ audience enabled | 2026-11-30 | F264, F279 |
| Mobile app custom audience retention, range | 1 to 180 days | Mobile app custom audiences | 2026-11-30 | F282 |
| Mobile app custom audiences per ad account, maximum | 200 audiences | Ad accounts creating mobile app custom audiences | 2026-12-18 | F283, F1321 |
| Offline event upload delay, maximum | 62 days | Audiences | 2026-11-30 | F284 |
| Offline event upload delay, recommended | 24 hours | Audiences | 2026-11-30 | F284 |
| Persona genders count, maximum | 2 values | Creative audience pairing personas | 2026-11-30 | F280 |
| Persona minimum age (age_min) with creative audience pairing, range | 18 to 25 years | Creative audience pairing personas | 2026-11-30 | F280 |
| Recent purchaser exclusion window for prospecting, recommended | 10 days | Travel ads and catalog prospecting campaigns | 2026-11-30 | F285, F286 |
| Recent purchaser exclusion window, recommended | 10 days | Broad audience ads showing product media | 2026-11-30 | F287 |
| Regions per ad or ad set, maximum | 200 regions | Advantage+ shopping campaigns and Marketing API targeting | 2026-11-30 | F238, F288 |
| Replace session duration, maximum | 90 minutes | Customer-list replace sessions (Marketing API Custom Audiences guide) | 2026-12-18 | F1318 |
| Reservation prediction available reach, minimum | 200,000 accounts | Reservation campaigns (country minimum / default Accounts Center accounts) | 2026-12-04 | F289 |
| Reservation prediction target audience, minimum | 300k accounts | Default reservation predictions (Accounts Center accounts) | 2026-12-04 | F290 |
| Shopping custom audience retention, maximum | 180 days | Shopping engagement custom audiences. **Pages disagree**; this figure: Help Centre | 2026-11-30 | F291 |
| Shopping custom audience retention, maximum | 365 days | Shopping engagement custom audiences. **Pages disagree**; this figure: developer docs | 2026-11-30 | F256 |
| Standard data file custom audiences, maximum | 500 audiences | Audience count limit in the Marketing API Custom Audiences guide FAQ | 2026-12-18 | F1321 |
| Targeting minimum age for restricted options globally | 18 years | Some detailed and campaign targeting options globally | 2026-12-05 | F292, F293 |
| Targeting minimum age for restricted options in Indonesia | 21 years | Some detailed and campaign targeting options in Indonesia | 2026-12-05 | F292, F293 |
| Targeting minimum age for restricted options in Thailand | 20 years | Some detailed and campaign targeting options in Thailand | 2026-12-05 | F292, F293 |
| Unique conversions for conversion lookalike, minimum | 100 conversions | Campaign or ad set conversion lookalike audiences | 2026-12-18 | F240, F1327 |
| Unique conversions for conversion lookalike, recommended minimum | 200 conversions | Campaign or ad set conversion lookalike audiences | 2026-12-18 | F240, F1327 |
| Unused audience time before expiring | 2 years | Custom, lookalike and saved audiences not in active ad sets | 2026-12-18 | F259, F1324 |
| Users in place before a replace, maximum | less than 100 million users | Customer list custom audiences replaced through the Marketing API (an audience of 100 million or more cannot be replaced) | 2026-12-18 | F1319 |
| Users per customer-list upload request, maximum | 10,000 users | Customer file custom audiences in Marketing API | 2026-12-18 | F250, F251, F1317 |
| Videos per video engagement custom audience, maximum | 200 videos | Video engagement custom audiences | 2026-11-30 | F294 |
| Web and app event upload delay, maximum | 7 days | Audiences via Conversions API | 2026-11-30 | F284 |
| Web and app event upload delay, recommended | 24 hours | Audiences via Conversions API | 2026-11-30 | F284 |
| Website custom audience prefill lookback, maximum | 180 days | Website custom audiences with prefill enabled | 2026-11-30 | F295 |
| Website custom audience retention, range | 1 to 180 days | Website custom audiences via Meta Pixel | 2026-11-30 | F296 |
| ZIP codes per ad, maximum | 50,000 ZIP codes | ZIP code targeting in Marketing API | 2026-11-30 | F297 |

Sources: F222–F297, F1307, F1317–F1329

## Creative, formats and text

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| 9:16 videos per product, minimum | 1 video | Reels catalog video ads | 2026-11-30 | F298 |
| Accepted aspect ratios | 1.91:1 to 4:5 | Instagram Stories image and video ads | 2026-12-05 | F299–F302 |
| Accepted aspect ratios | 1.91:1 to 4:5 | Instagram stream image and video ads (API) | 2026-12-05 | F303, F304 |
| Ad body length, minimum | 1 character | Ad creative body (Marketing API ad creative reference) | 2026-12-18 | F1308 |
| Ad body length, recommended maximum | 90 characters | Ad creative body (Marketing API ad creative reference) | 2026-12-18 | F1308 |
| Ad copy length, maximum | 2,200 characters | Instagram message, description, and caption fields (API) | 2026-12-04 | F305, F306 |
| Ad creative name length, maximum | 100 characters | Ad creative name, reading and updating (Marketing API) | 2026-12-18 | F1311 |
| Ad creatives returned by a read, maximum | 50,000 ad creatives | Ad creative reads (Marketing API); pagination past this is unavailable | 2026-12-18 | F1310 |
| Ad image name length, maximum | 100 characters | Ad images (Marketing API) | 2026-12-18 | F1313 |
| Ad title length, minimum | 1 character | Ad creative title (Marketing API ad creative reference) | 2026-12-18 | F1308 |
| Ad title length, recommended maximum | 25 characters | Ad creative title (Marketing API ad creative reference) | 2026-12-18 | F1308 |
| Ad URL length, maximum | 1000 characters | Ad creative URLs (Marketing API ad creative reference) | 2026-12-18 | F1308 |
| Ad video title length, maximum | less than 255 characters | Creating an ad video (Marketing API) | 2026-12-18 | F1314 |
| Additional languages per ad, maximum | 48 languages | Ads Manager multi-language ad creative (in addition to default) | 2026-11-30 | F307 |
| Ads using dynamic creative, maximum | 1,000 ads | Ads Manager dynamic creative | 2026-11-30 | F308 |
| Animation timing in conversion video, recommended | 3 seconds | Direct-response conversion video ads (within first 3 seconds) | 2026-11-30 | F309 |
| Aspect ratio, recommended | 4:5 | Facebook Feed image and video ads | 2026-11-30 | F310–F313 |
| Aspect ratio, recommended | 9:16 | Instagram Stories image and video ads | 2026-12-05 | F299, F300, F314–F317 |
| Aspect ratio, recommended | 1:1 | Instagram stream image and video ads (API) | 2026-12-05 | F303, F318 |
| Aspect ratio tolerance | 3% | Facebook Feed image and carousel ads | 2026-11-30 | F310, F319–F321 |
| Aspect ratio tolerance | 1% | Instagram Stories, Feed video, and carousel ads | 2026-11-30 | F314, F322, F323 |
| Assets per ad, recommended maximum | 10 assets | Ads Manager creative guidance | 2026-11-30 | F324 |
| Assets per asset type, maximum | 49 assets | Multi-language ads (except call_to_action_types) | 2026-11-30 | F325 |
| Attachments used in an Instagram carousel, maximum | 5 attachments | Carousel ads on Instagram | 2026-12-18 | F326, F327, F1316 |
| Audio bitrate, minimum | 128 kbs | Facebook video ads uploaded via Marketing API | 2026-12-05 | F328 |
| Audio bitrate, minimum | 128 kbps | Instagram Stories, Instagram Reels, and Facebook Feed video ads | 2026-11-30 | F311, F314 |
| Audio sample rate, required | 48 kHz | Facebook video ads uploaded via Marketing API | 2026-12-05 | F329 |
| Auto-trimmed video length for Audience Network | 60 seconds | Ads Manager Trimmed video option (for videos over 60s) | 2026-11-30 | F330 |
| Body length, maximum | 4096 characters | Multi-language ads | 2026-11-30 | F325 |
| Bottom safe zone free of key elements | 35% | Reels and Instagram Stories 9:16 creatives | 2026-11-30 | F314, F331, F332 |
| Call to action type assets, required count | 1 asset | Multi-language ads | 2026-11-30 | F325 |
| Call-to-action buttons, maximum | 5 buttons | Dynamic Creative Optimization | 2026-12-04 | F333 |
| Call-to-action types in a DCO creative, maximum | 5 types | Dynamic Creative Optimization (DCO) creatives | 2026-12-04 | F334 |
| Caption length for delivery, maximum | 1,000 characters | Threads ads | 2026-12-04 | F335, F336 |
| Caption length, maximum | 2,200 characters | Ads targeting Instagram | 2026-11-30 | F337 |
| Caption length, recommended range | 80 to 160 characters | Threads ads | 2026-12-04 | F338 |
| Cards in an Instagram stream carousel, minimum | 3 cards | Instagram stream carousel ads for mobile app installs or engagement | 2026-11-30 | F339 |
| Cards in an Instagram stream carousel, minimum | 2 cards | Instagram stream carousel ads for objectives other than mobile app | 2026-11-30 | F339 |
| Carousel 1:1 image resolution, minimum | 500 x 500 px | Facebook carousel ads | 2026-11-30 | F320 |
| Carousel 1:1 image resolution, recommended | 1,024 x 1,024 px | Facebook carousel ads | 2026-11-30 | F320 |
| Carousel 4:5 image resolution, minimum | 600 x 750 px | Facebook Advantage+ catalogue carousel ads | 2026-11-30 | F320 |
| Carousel 4:5 image resolution, recommended | 1,080 x 1,350 px | Facebook Advantage+ catalogue carousel ads | 2026-11-30 | F320 |
| Carousel 9:16 image resolution, minimum | 500 x 888 px | Facebook carousel ads | 2026-11-30 | F320 |
| Carousel 9:16 image resolution, recommended | 1,080 x 1,920 px | Facebook carousel ads | 2026-11-30 | F320 |
| Carousel aspect ratio, recommended | 1:1 | Facebook Feed, Messenger, and Audience Network carousel ads | 2026-11-30 | F319, F321 |
| Carousel cards count | 2 to 10 cards | Facebook, Messenger, and Audience Network carousel ads | 2026-11-30 | F319–F321 |
| Carousel cards in Feed, maximum | 10 cards | Instagram Feed carousel ads | 2026-11-30 | F323 |
| Carousel cards in Stories | 2 to 3 cards | Instagram Stories carousel ads. **Pages disagree**; this figure: Help Centre | 2026-11-30 | F323 |
| Carousel cards, maximum | 10 cards | WhatsApp Status carousel ads | 2026-11-30 | F340 |
| Carousel cards shown before Expand Story, maximum | 3 cards | Standalone Instagram Stories carousel ads | 2026-12-05 | F341, F342 |
| Carousel child attachments for inline creation, maximum | 10 cards | Threads carousel ads (API) | 2026-12-04 | F343, F344 |
| Carousel child attachments on Instagram, minimum for app installs | 3 attachments | MOBILE_APP_INSTALLS carousel ads on Instagram (Marketing API link data) | 2026-12-18 | F1316 |
| Carousel child attachments on Instagram, minimum for other objectives | 2 attachments | Carousel ads on Instagram with objectives other than MOBILE_APP_INSTALLS (Marketing API link data) | 2026-12-18 | F1316 |
| Carousel child attachments, recommended minimum | 3 attachments | Carousel ads via Marketing API | 2026-12-18 | F345, F1315 |
| Carousel child description truncation threshold | 30 characters | Carousel ads (API) | 2026-12-04 | F346 |
| Carousel child title truncation threshold | 35 characters | Carousel ads (API) | 2026-12-04 | F347 |
| Carousel child_attachments link objects, allowed range | 2 to 10 objects | Carousel ads via Marketing API (video ads guide, which gives no multi_share_optimized condition). The link data page gives 2 to 5, or up to 10 with multi_share_optimized; see the next rows | 2026-12-18 | F348, F1315 |
| Carousel child_attachments link objects, required range | 2 to 5 objects | Carousel ads (Marketing API ad creative link data reference); up to 10 only with multi_share_optimized (next row) | 2026-12-18 | F1315 |
| Carousel child_attachments with multi_share_optimized, maximum | 10 objects | Carousel ads with multi_share_optimized set to true (Marketing API link data) | 2026-12-18 | F1315 |
| Carousel image dimensions, minimum | 600x600 px | Instagram carousel image cards (final image, API) | 2026-12-05 | F349, F350 |
| Carousel image resolution, minimum | 1,080 x 1,080 px | Facebook Feed carousel ads (Ads Guide) | 2026-11-30 | F319 |
| Carousel image resolution, recommended | 600x600px pixels | Automotive model and vehicle carousel ads (1:1) | 2026-12-04 | F351, F352 |
| Carousel images, minimum | 2 images | Non-app carousel ads | 2026-12-04 | F353 |
| Carousel preview image resolution, minimum | 458 x 458 px | Carousel preview images (1:1 aspect ratio) | 2026-12-04 | F354 |
| Carousel resolution, recommended | 1,080 x 1,080 px | Instagram Feed, Messenger, and Audience Network carousel ads | 2026-11-30 | F321, F323 |
| Carousel resolution, recommended | 1,080 x 1,920 px | Instagram Stories carousel ads | 2026-11-30 | F323 |
| Carousel video dimensions, minimum per side | 600 px | Instagram carousel square video cards (API) | 2026-12-05 | F355, F356 |
| Carousel video duration in Feed, maximum | 2 minutes | Instagram Feed carousel ads | 2026-11-30 | F323 |
| Carousel video duration in Stories, maximum | 15 seconds | Instagram Stories carousel ads | 2026-11-30 | F323 |
| Carousel video duration, maximum | 60 seconds | Instagram carousel video cards (API) | 2026-12-05 | F355, F356 |
| Carousel video duration range | 1 second to 240 minutes | Facebook Feed carousel ads | 2026-11-30 | F319, F320 |
| Carousel video duration, recommended | 15 seconds | Facebook carousel ads | 2026-11-30 | F320 |
| Carousel video looping threshold | 30 seconds | Carousel videos (under 30s loop for about 90s; over 30s do not loop) | 2026-11-30 | F357 |
| Collection cover image aspect ratio range | 1.91:1 to 1:1 | Facebook Feed collection ads | 2026-11-30 | F358 |
| Collection cover image resolution, minimum | 1080 x 1080 px | Facebook Feed collection ads | 2026-11-30 | F358 |
| Collection thumbnails required count | 4 items | Collection ad creatives (API) | 2026-11-30 | F359 |
| Completion screen headline length, maximum | 60 characters | Instant form completion screen | 2026-11-30 | F360 |
| Content list query limit, allowed range | 1 to 50 items | Partnership Ads content lists API | 2026-12-04 | F361 |
| Content list query limit, default | 25 items | Partnership Ads content lists API | 2026-12-04 | F361 |
| Conversion video length, recommended | 5 to 10 seconds | Direct-response conversion video ads | 2026-11-30 | F309 |
| Cover image or video resolution, minimum | 1920 by 1080 pixels | Cover image or video (16:9 ratio) | 2026-12-05 | F362 |
| Creative combinations tested automatically, maximum | 150 combinations | Advantage+ shopping campaigns | 2026-11-30 | F363, F364 |
| Creative combinations tested, maximum | 50 combinations | Manual sales campaigns | 2026-11-30 | F364 |
| Creative fatigue pre-campaign warning window | 7 days | Ads Manager campaigns before activation | 2026-11-30 | F365, F366 |
| Creative quality feedback lookback window | 90 days | Ad creative quality evaluation | 2026-12-05 | F367 |
| Creative refresh frequency, recommended | 2–4 times per month | App ads | 2026-11-30 | F368 |
| Custom frame image file size, maximum | 1 MB | Ads Manager custom frame image (under 1 MB) | 2026-11-30 | F369 |
| Custom frame image resolution, minimum | 1080 x 1080 px | Ads Manager custom frame image (1:1 aspect ratio) | 2026-11-30 | F369 |
| Default image display duration | 5 seconds | Instagram Stories photo ads | 2026-11-30 | F370 |
| Description length, maximum | 10000 characters | Multi-language ads | 2026-11-30 | F325 |
| Description length, recommended | 18 characters | Facebook Feed carousel ads (Ads Guide). **Pages disagree**; this figure: Ads Guide | 2026-11-30 | F319 |
| Description length, recommended | 25 characters | Facebook Feed carousel ads (Ads Guide). **Pages disagree**; this figure: Help Centre | 2026-11-30 | F371 |
| Document message filename length, maximum | 240 characters | WhatsApp document messages (Meta Business Agent) | 2026-12-04 | F372 |
| Dynamic carousel cards shown, maximum | 10 cards | Dynamic Creative carousel ads | 2026-11-30 | F373 |
| Each price in strikethrough overlay, maximum | 6 characters | Catalog ad strikethrough price overlays | 2026-11-30 | F374 |
| Engagement stabilization lag for boost recommendations | 3 days | Partnership ads recommended content to boost | 2026-11-30 | F375 |
| Gated content file size, maximum | 10 MB | Instant form gated content (PDF, JPEG or PNG) | 2026-11-30 | F376 |
| Gated content width, maximum | 1080 px | Instant form gated content (PDF, JPEG or PNG) | 2026-11-30 | F376 |
| Hashtags in an Instagram ad message, maximum | 30 hashtags | Instagram ad messages | 2026-12-04 | F377 |
| Hashtags per ad, maximum | 30 hashtags | Threads ads | 2026-12-04 | F335, F378 |
| Hashtags per ad, recommended maximum | 30 hashtags | Instagram ad messages and feed/carousel ads | 2026-11-30 | F305, F322, F371 |
| Headline length, recommended | 20 characters | Facebook Feed carousel ads (Ads Guide). **Pages disagree**; this figure: Ads Guide | 2026-11-30 | F319 |
| Headline length, recommended | 40 characters | Facebook Feed carousel ads (Ads Guide). **Pages disagree**; this figure: Help Centre | 2026-11-30 | F371 |
| Headline length, recommended | 40 characters | Facebook Feed collection ads and lead ads with instant form | 2026-11-30 | F358, F379 |
| Headline length, recommended | 27 characters | Facebook Feed image and video ads | 2026-11-30 | F310, F311 |
| Headline variations per DCO creative, maximum | 5 variations | Dynamic Creative Optimization (Ads CLI) | 2026-12-04 | F380 |
| Icebreaker response length, maximum | 300 characters | Click-to-Messenger ads | 2026-12-04 | F381, F382 |
| Icebreaker title length, maximum | 80 characters | Click-to-Messenger ads | 2026-12-04 | F382, F383 |
| IDs per add or remove array, maximum | 50 IDs | Partnership Ads content lists API | 2026-12-04 | F384 |
| Image and video resolution, recommended | 1440 x 1800 px | Facebook Feed 4:5 image and video ads | 2026-11-30 | F310, F311, F385 |
| Image and video width, minimum | 600 px | All Instagram and Facebook placements (Instagram Ads API) | 2026-12-05 | F299, F386–F388 |
| Image aspect ratio range | 1.91:1 to 9:16 | Threads image and carousel ads | 2026-12-04 | F389, F390 |
| Image aspect ratio range without auto-cropping | 4:5 to 1.91:1 | Instagram and Facebook ads | 2026-12-05 | F391–F393 |
| Image dimensions after crop, minimum | 600x315 px | Facebook 1:1 or 4:5 images with flexible aspect ratio false, no crop spec (API) | 2026-12-05 | F394, F395 |
| Image dimensions after default center crop, minimum | 600x600 px | Facebook 4:5 images with no cropping spec (API) | 2026-12-05 | F396 |
| Image dimensions for 1.91:1 ratio, minimum | 600x315 px | Facebook 1.91:1 images without crop spec (API) | 2026-12-05 | F394, F397 |
| Image dimensions for 1.91:1 without crop, minimum | 600x315 px | Instagram stream 1.91:1 images without crop spec (API) | 2026-12-05 | F398, F399 |
| Image dimensions for 1:1 or cropped image, minimum | 600x600 px | Instagram stream images with 100x100 crop or 1:1 without crop (API) | 2026-12-05 | F398–F401 |
| Image dimensions for 1:1 ratio or 100x100 crop, minimum | 600x600 px | Facebook images with 100x100 crop spec or 1:1 with no crop spec (API) | 2026-12-05 | F394, F397, F402 |
| Image dimensions for 4:5 without crop, minimum | 600x750 px | Instagram stream 4:5 images without crop spec (API) | 2026-12-05 | F398, F400 |
| Image file size, maximum | 30 MB | Facebook Feed, carousel, collection, and Instagram Stories/carousel photo ads | 2026-11-30 | F310, F319, F320, F323, F358, F370 |
| Image height, minimum | 750 px | Facebook Feed image ads (Ads Guide) | 2026-11-30 | F310 |
| Image or video dimensions, minimum | 600 x 1,067 pixels | Instagram Stories ads | 2026-11-30 | F370 |
| Image size, recommended minimum | 398 x 208 pixels | Audience Network native, banner, and interstitial | 2026-11-30 | F385 |
| Image size, recommended minimum | 1,080 x 1,080 pixels | Facebook Feed 1:1, Stories, Reels, Instagram Feed/Stories/Reels, Messenger Stories | 2026-11-30 | F385 |
| Image size, recommended minimum | 1080 x 1080 px | Facebook placements (Instagram Ads API) | 2026-12-05 | F386, F403 |
| Image size, recommended minimum | 1,200 x 1,200 pixels | Facebook right column, Facebook Marketplace, and Messenger Inbox | 2026-11-30 | F385 |
| Image size, recommended minimum | 500 x 320 pixels | WhatsApp Status | 2026-11-30 | F385 |
| Image width after center-crop, minimum | 600 px | Instagram and Facebook ads outside 4:5 to 1.91:1 | 2026-12-05 | F391, F393 |
| Image width, minimum | 600 px | Facebook Feed image ads (Ads Guide) | 2026-11-30 | F310 |
| Image width, minimum | 500 px | Threads ads | 2026-12-04 | F335, F404 |
| Image width, recommended minimum | 640 px | Instagram placements (Instagram Ads API) | 2026-12-05 | F386, F405 |
| Images or videos per single ad, maximum | 10 assets | Ads Manager single ads | 2026-11-30 | F406 |
| Images or videos uploaded at a time, maximum | 50 files | Ad creative uploads | 2026-11-30 | F407 |
| Images per DCO creative, maximum | 10 images | Dynamic Creative Optimization (Ads CLI) | 2026-12-04 | F408, F409 |
| Instagram ad caption length, maximum | 2200 characters | Instagram ads (errors on IG-only; no IG delivery on IG+FB) | 2026-12-05 | F410, F411 |
| Instagram ad video duration range | 3 to 60 seconds | Instagram ads | 2026-12-05 | F412 |
| Instagram Stories Advantage+ catalog ad crop ratio | 1:1 | Instagram Stories Advantage+ catalog ads | 2026-11-30 | F413 |
| Key moments AI shortening minimum video length | 2 minutes | Ads Manager Key moments option (for videos over 2 minutes) | 2026-11-30 | F330 |
| Lists per page, default | 25 lists | Partnership Ads content lists API | 2026-12-04 | F414 |
| Manual trim minimum video length | 15 seconds | Ads Manager Original video manual trim option (videos over 15s) | 2026-11-30 | F330 |
| Media assets per ad, maximum | 10 media assets | Multi-media ads (images and videos combined) | 2026-11-30 | F415 |
| One-character words in ad title or body, maximum | three words | Ad creative title and body (Marketing API ad creative reference) | 2026-12-18 | F1309 |
| Post image size for object_story_id, maximum | 8 MB | Ad creatives using object_story_id with a post that includes an image (Marketing API) | 2026-12-18 | F1312 |
| Previewed ad duration in Feed after refresh | 10 minutes | Previewed ads in Feed | 2026-12-05 | F416 |
| Primary text length, recommended | 125 characters | Facebook Feed carousel ads (Ads Guide). **Pages disagree**; this figure: Help Centre | 2026-11-30 | F371 |
| Primary text length, recommended | 80 characters | Facebook Feed carousel ads (Ads Guide). **Pages disagree**; this figure: Ads Guide | 2026-11-30 | F319 |
| Primary text length, recommended | 50 to 150 characters | Facebook Feed image and video ads | 2026-11-30 | F310, F311 |
| Primary text length, recommended | 44 characters | Instagram Reels video ads (Ads Guide) | 2026-11-30 | F332 |
| Primary text length, recommended | 125 characters | Instagram Stories, Instagram Feed video, and Facebook Feed collection ads | 2026-11-30 | F314, F322, F358 |
| Primary text variations per DCO creative, maximum | 5 variations | Dynamic Creative Optimization (Ads CLI) | 2026-12-04 | F417 |
| Product video aspect ratio for Feed, recommended | 4:5 or 1:1 | Catalog product videos | 2026-11-30 | F418 |
| Product video aspect ratio for Stories and Reels, recommended | 9:16 | Catalog product videos | 2026-11-30 | F418 |
| Published age for recommended boostable content, maximum | 60 days | Partnership ads recommended and suggested posts | 2026-11-30 | F375, F419 |
| Rectangle or pill dynamic overlay length, maximum | 13 characters | Catalog ad dynamic overlays (including currency symbol and spaces) | 2026-11-30 | F374 |
| Shared preview display duration in selected placements | 24 hours | Shared previews of published ads | 2026-12-05 | F420, F421 |
| Shared preview URL active duration options | 30 or 60 days | Unpublished ad shared preview URLs | 2026-12-05 | F422 |
| Side safe zone free of key elements, each side | 6% | Instagram Stories and Instagram Reels video ads | 2026-11-30 | F314, F332 |
| Single vehicle image resolution, recommended | 1200x630px pixels | Single vehicle ads (1.91:1 aspect ratio) | 2026-12-04 | F423 |
| Site links required to display, minimum | 4 site links | Ads Manager creative setup extensions | 2026-11-30 | F424 |
| Stories carousel cards, maximum | 10 cards | Instagram Stories carousel ads (API). **Pages disagree**; this figure: developer docs | 2026-11-30 | F342 |
| Stories carousel video duration, maximum | 120 seconds | Instagram Stories carousel cards (standalone, mixed, or automatic placements, API) | 2026-12-05 | F425, F426 |
| Stories carousel video duration with fixed cards, maximum | 15 seconds | Standalone Instagram Stories carousel with fixed_num_cards (API) | 2026-12-05 | F425, F427 |
| Template messages after call to action, maximum | 5 template messages | Click-to-Messenger ads | 2026-12-04 | F428 |
| Text assets per language, minimum | 1 asset | Multi-language ads | 2026-11-30 | F325 |
| Text entries per text_type in a group, maximum | 5 entries | Flexible ad format (API) | 2026-12-04 | F429 |
| Title length, maximum | 255 characters | Multi-language ads | 2026-11-30 | F325 |
| Titles, maximum | 5 titles | Dynamic Creative Optimization | 2026-12-04 | F430 |
| Top safe zone free of key elements | 14% | Instagram Stories and Instagram Reels video ads | 2026-11-30 | F314, F332 |
| Translated voiceover preview length | 6 seconds | Advantage+ creative translate_voiceover | 2026-11-30 | F431 |
| Triangle or circle dynamic overlay length, maximum | 6 characters | Catalog ad dynamic overlays (including currency symbol and spaces) | 2026-11-30 | F374 |
| Video aspect ratio range | 16:9 to 9:16 | Facebook video ads (Marketing API) | 2026-12-05 | F432 |
| Video aspect ratio, recommended | 9:16 | Instagram Feed video ads (Ads Guide) | 2026-11-30 | F322 |
| Video aspect ratio, recommended | 9:16 | Instagram Reels, Facebook Reels, WhatsApp Status, and Audience Network ads | 2026-11-30 | F315, F316, F332, F433 |
| Video chroma subsampling, required | 4:2:0 | Facebook video ads uploaded via Marketing API | 2026-12-05 | F434 |
| Video closed GOP length, required range | 2 to 5 seconds | Facebook video ads uploaded via Marketing API | 2026-12-05 | F434 |
| Video dimensions, minimum | 120 x 120 px | Facebook Feed video ads (Ads Guide) | 2026-11-30 | F435 |
| Video duration range | 1 second to 241 minutes | Facebook Feed video ads | 2026-11-30 | F435, F436 |
| Video duration range | 0 seconds to 15 minutes | Instagram Reels video ads (Ads Guide) | 2026-11-30 | F332 |
| Video duration range | 1 second to 60 minutes | Instagram Stories and Instagram Feed video ads | 2026-11-30 | F314, F322 |
| Video file size before upload, maximum | 2.3 GB | Instagram video ads (API) | 2026-12-05 | F437, F438 |
| Video file size, maximum | 4 GB | Instagram Stories, Feed, Reels, and Facebook Feed video, carousel, and collection ads | 2026-11-30 | F314, F319, F320, F322, F323, F332, F358, F370, F435 |
| Video file size, recommended maximum | 10 GB | Facebook video ads (Marketing API) | 2026-12-05 | F439 |
| Video frame rate, allowed range | 24 to 60 frames per second | Facebook video ads uploaded via Marketing API | 2026-12-05 | F440 |
| Video length, maximum | 241 minutes | Facebook Marketplace video ads | 2026-11-30 | F436 |
| Video length, maximum | 60 minutes | Instagram Explore and WhatsApp Status video ads | 2026-11-30 | F436, F441 |
| Video length range | 3 to 61 seconds | Audience Network rewarded video | 2026-11-30 | F436 |
| Video length range | 5 seconds to 10 minutes | Facebook in-stream video ads (mobile and desktop) | 2026-11-30 | F436 |
| Video length range | 1 to 120 seconds | Facebook Stories and Audience Network native, banner, and interstitial | 2026-11-30 | F436 |
| Video length, range | 3 to 60 seconds | Instagram stream video ads | 2026-11-30 | F442 |
| Video resolution, recommended | 1280x720 pixels | Facebook video ads (Marketing API) | 2026-12-05 | F443 |
| Video resolution, recommended | 1080 x 1920 px | Instagram Feed video ads (Ads Guide) | 2026-11-30 | F322 |
| Video resolution, recommended | 1440 x 2560 px | Instagram Reels video ads (Ads Guide) | 2026-11-30 | F332 |
| Video resolution, recommended | 1,080 x 1,920 pixels | Instagram Stories video ads (Ads Guide). **Pages disagree**; this figure: Help Centre | 2026-11-30 | F370 |
| Video resolution, recommended | 1440 x 2560 px | Instagram Stories video ads (Ads Guide). **Pages disagree**; this figure: Ads Guide | 2026-11-30 | F314 |
| Video split threshold into cards | 16 seconds | Instagram Stories video ads (16s or longer may split into 1 to 3 cards) | 2026-11-30 | F314 |
| Video thumbnail width, minimum | 600 px | Instagram video_data ads (API) | 2026-12-05 | F444, F445 |
| Video width for ads 30 seconds or longer, minimum | 500 px | Instagram Reels video ads 30 seconds or longer | 2026-11-30 | F332 |
| Video width for ads under 30 seconds, minimum | 250 px | Instagram Reels video ads under 30 seconds | 2026-11-30 | F332 |
| Video width, minimum | 1200 pixels | Facebook video ads uploaded via Marketing API | 2026-12-05 | F446 |
| Video width, minimum | 250 px | Instagram Stories and Instagram Feed video ads (Ads Guide) | 2026-11-30 | F314, F322 |
| Videos per DCO creative, maximum | 10 videos | Dynamic Creative Optimization (Ads CLI) | 2026-12-04 | F447 |
| Welcome message text length, maximum | 300 characters | Click-to-Messenger ads (page_welcome_message) | 2026-12-04 | F448 |
| WhatsApp Status aspect ratio | 9:16 | Ads in WhatsApp Status (images or videos) | 2026-11-30 | F441 |
| Word length in ad title or body, maximum | 30 characters | Ad creative title and body (Marketing API ad creative reference; the Limits table calls it recommended) | 2026-12-18 | F1308, F1309 |

Sources: F298–F448, F1308–F1316

## Attribution windows

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| Ad click lookback window for attribution endpoint, maximum | 30 days | App Events API attribution endpoint (installs and conversions) | 2026-12-04 | F449 |
| App install click-through attribution windows with AEM | 1 or 7 days | iOS 14+ app install campaigns using Aggregated Event Measurement | 2026-12-05 | F450–F452 |
| App re-engagement attribution window | 1 day | iOS 14 and above app re-engagement campaigns using Meta attribution | 2026-12-05 | F450, F451, F453, F454 |
| AppendAttribution send window after original event, maximum | 48 hours | AppendAttribution events (Conversions API) | 2026-12-04 | F455–F457 |
| Attribution share credit range | 0 to 1 | AppendAttribution attribution_share field | 2026-12-04 | F458, F459 |
| Attribution window required for Mobile app D7 retention | 28 days | Mobile app D7 retention metric | 2026-12-05 | F460, F461 |
| Attribution windows required for Mobile app D2 retention | 7 or 28 days | Mobile app D2 retention metric | 2026-12-05 | F461, F462 |
| Click window behind the API's older 'default' attribution | 28 days | Ad rules API 'default:' filter and the App Event API page; Ads Manager's own default is shorter | 2026-12-04 | F463, F464 |
| Click-through attribution window | 7 days | Omnichannel ad sets | 2026-11-30 | F465, F466 |
| Click-through attribution window with AEM | 7 days | iOS 14+ app event and value optimisation campaigns using Aggregated Event Measurement | 2026-11-30 | F467, F468 |
| Conversion windows supported, maximum | 3 windows | SKAdNetwork 4.0 app campaigns | 2026-11-30 | F469, F470 |
| Conversion windows supported, maximum | 1 window | SKAdNetwork versions earlier than 4.0 | 2026-11-30 | F469, F470 |
| Default click-through attribution window | 7 days | Standard ad sets in Ads Manager | 2026-11-30 | F471–F473 |
| Default view-through attribution window | 1 day | Standard ad sets and Insights reports | 2026-12-04 | F463, F464, F471–F474 |
| Engage-through attribution window | 1 day | Ads using engage-through attribution (non-link click actions) | 2026-12-05 | F475 |
| Engage-through attribution window | 1 day | Website and app engage-through conversions | 2026-11-30 | F476 |
| Engage-through video play threshold | 5 seconds | Video ads (or 97% of a video shorter than 5 seconds) | 2026-12-05 | F477 |
| Engaged-view completion threshold for videos under 5 seconds | 97% | Video ads shorter than 5 seconds | 2026-11-30 | F478 |
| Engaged-view video play threshold | 5 seconds | Video ads for engage-through attribution | 2026-12-05 | F476, F478–F482 |
| Extended impression attribution window for offline events | 90 days | Offline events with Extend attribution uploads enabled | 2026-11-30 | F483 |
| Inactivity period before Extend attribution uploads turns off | 90 days | Extend attribution uploads setting | 2026-11-30 | F483 |
| Inline and on-ad action attribution windows | 1 day | Marketing API Insights (1-day click or 1-day view, from 10 June 2025) | 2026-11-30 | F484 |
| Inline link click attribution window, fixed | 1 day | Inline link clicks (click-through) | 2026-11-30 | F485 |
| Normal variance against external attribution system | 0 to 5% | Custom Attribution Source (CAS) validation | 2026-11-30 | F486 |
| Offline event upload delay, maximum | 62 days | Attribution in Ads Manager | 2026-11-30 | F487 |
| Pending stage event appearance check window | 24 hours | Custom Attribution Source (CAS) setup | 2026-11-30 | F10 |
| ROAS measurement start day for 28-day click window | 14 days | App promotion value optimisation for in-app purchases | 2026-11-30 | F488 |
| SKAdNetwork click-through attribution window | 30 days | App ads using Apple SKAdNetwork | 2026-11-30 | F489 |
| SKAdNetwork view-through attribution window | 24 hours | App ads using Apple SKAdNetwork | 2026-11-30 | F489 |
| Standard click-through attribution windows | 1 or 7 days | Website and in-store conversion campaigns | 2026-12-05 | F478, F490, F491 |
| Standard view-through attribution window | 1 day | Website and in-store conversion campaigns | 2026-12-05 | F478, F491, F492 |
| Validation wait time before checking quality, minimum | 72 hours | Custom Attribution Source (CAS) | 2026-11-30 | F486 |
| Value optimisation attribution windows | 1 or 7 days | App value optimisation via Marketing API | 2026-11-30 | F493 |
| Value optimisation click-through attribution windows | 1, 7, or 28 days | App promotion campaigns (28-day for in-app purchases only) | 2026-11-30 | F488 |
| Video completion for engage-through on short videos, minimum | 97% | Video ads shorter than 5 seconds (engage-through attribution) | 2026-11-30 | F476, F482 |
| Video play percentage for engage-through attribution, minimum | 97% | Video ads under 5 seconds long using engage-through attribution | 2026-12-05 | F481 |
| View-through attribution window | 1 day | Omnichannel ad sets | 2026-11-30 | F465, F466 |
| View-through install attribution window | 1 day | App Event API with consider_views=TRUE | 2026-12-04 | F494 |
| Web and app event upload delay, recommended and maximum | 7 days | Attribution in Ads Manager via Conversions API | 2026-11-30 | F487 |

Sources: F10, F449–F494

## Measurement, signals and tests

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| 15-second ThruPlay duration, minimum | 15 seconds | 15-second ThruPlays metric in Ads Manager (or played to completion) | 2026-11-30 | F495 |
| 2-second continuous video play threshold | 2 seconds | Video ads (continuous playback, most with at least 50% pixels in view) | 2026-11-30 | F496 |
| 3-second video play duration, minimum | 3 seconds | 3-second video plays metric in Ads Manager (or nearly total length if shorter) | 2026-11-30 | F495 |
| 3-second video play threshold | 3 seconds | Video ads (or 97% of length if shorter than 3 seconds) | 2026-11-30 | F497 |
| A/B test duration, allowed range | 1 to 30 days | A/B tests in Ads Manager | 2026-11-30 | F498, F499 |
| A/B test duration, maximum | 30 days | A/B tests | 2026-12-05 | F498–F501 |
| A/B test duration, minimum recommended | 2 weeks | A/B tests. **Pages disagree**; this figure: Meta business site | 2026-12-05 | F500, F501 |
| A/B test duration, minimum recommended | 7 days | A/B tests. **Pages disagree**; this figure: Help Centre | 2026-11-30 | F498, F499 |
| A/B test winning result confidence, minimum | 65% | A/B tests | 2026-12-05 | F502–F504 |
| Active diagnostic issue detection window | 24 hours | Events Manager Diagnostics tab Active status | 2026-11-30 | F505 |
| Ad account data availability lag after opt-in | 1 to 2 days | Brand safety delivery reports | 2026-12-05 | F506 |
| Ad account optimization score range | 0 to 100 | ads_get_opportunity_score (Ads MCP server) | 2026-12-04 | F507 |
| Ad entities per split-test cell, maximum | 100 ad entities | Split-test studies (Marketing API) | 2026-12-04 | F508–F510 |
| Ad objects per cell, minimum | one adaccount, campaign or adset | Ad Study cells (Marketing API) | 2026-11-30 | F511 |
| Ad results processing time for Account overview estimate, maximum | 48 hours | Amount spent estimate in Account overview | 2026-12-05 | F512 |
| Additional conversions reported lookback window | 7 days | Events Manager and Ads Manager | 2026-11-30 | F513 |
| Ads metrics reporting data availability, maximum | 37 months | Ads Manager reporting | 2026-12-05 | F514, F515 |
| Ads per Creative Test cell, exact | one ad | Creative Test (SPLIT_TEST_V2) | 2026-11-30 | F516, F517 |
| Agent Event Insights date range, maximum | 30 days | Agent Event Insights endpoint (inclusive) | 2026-12-05 | F518 |
| API request timeout, recommended | 1,500 ms | Conversions API server requests | 2026-11-30 | F519 |
| Async report_run_id expiry | 30 days | Ads Insights API async reports | 2026-12-18 | F520, F1332 |
| Automatic advanced matching results appearance delay, maximum | 48 hours | Events Manager automatic advanced matching | 2026-11-30 | F521 |
| Automatic S3 file upload job interval, approximate | every hour | Signals Gateway automatic file uploads | 2026-11-30 | F522 |
| AWS stack creation time, approximate | 30 to 40 minutes | Conversions API Gateway on AWS | 2026-11-30 | F523 |
| Brand Lift campaign budget, minimum | 36,000 USD | Brand Lift studies in Algeria, Iraq, Morocco, Indonesia, Singapore, Taiwan, Thailand | 2026-11-30 | F524 |
| Brand Lift campaign budget, minimum | 30,000 USD | Brand Lift studies in Argentina, Colombia | 2026-11-30 | F524 |
| Brand Lift campaign budget, minimum | 80,000 USD | Brand Lift studies in Australia (as of 15 September 2026) | 2026-11-30 | F524 |
| Brand Lift campaign budget, minimum | 31,000 USD | Brand Lift studies in Austria, Ireland, Oman | 2026-11-30 | F524 |
| Brand Lift campaign budget, minimum | 47,000 USD | Brand Lift studies in Belgium, Netherlands, Poland, Switzerland | 2026-11-30 | F524 |
| Brand Lift campaign budget, minimum | 58,000 USD | Brand Lift studies in Brazil, Hong Kong, South Korea | 2026-11-30 | F524 |
| Brand Lift campaign budget, minimum | 54,000 USD | Brand Lift studies in Canada (as of 15 September 2026) | 2026-11-30 | F524 |
| Brand Lift campaign budget, minimum | 25,000 USD | Brand Lift studies in Chile, Peru | 2026-11-30 | F524 |
| Brand Lift campaign budget, minimum | 15,000 USD | Brand Lift studies in countries not listed | 2026-11-30 | F524 |
| Brand Lift campaign budget, minimum | 23,000 USD | Brand Lift studies in Czech Republic, Greece, Portugal, Romania | 2026-11-30 | F524 |
| Brand Lift campaign budget, minimum | 39,000 USD | Brand Lift studies in Denmark, Russia, Spain | 2026-11-30 | F524 |
| Brand Lift campaign budget, minimum | 55,000 USD | Brand Lift studies in Finland, Italy (as of 15 September 2026) | 2026-11-30 | F524 |
| Brand Lift campaign budget, minimum | 79,000 USD | Brand Lift studies in France (as of 15 September 2026) | 2026-11-30 | F524 |
| Brand Lift campaign budget, minimum | 110,000 USD | Brand Lift studies in Germany (as of 15 September 2026) | 2026-11-30 | F524 |
| Brand Lift campaign budget, minimum | 16,000 USD | Brand Lift studies in Hungary, Ukraine | 2026-11-30 | F524 |
| Brand Lift campaign budget, minimum | 44,000 USD | Brand Lift studies in Mexico, India, Japan, Malaysia, New Zealand | 2026-11-30 | F524 |
| Brand Lift campaign budget, minimum | 63,000 USD | Brand Lift studies in Norway, Sweden (as of 15 September 2026) | 2026-11-30 | F524 |
| Brand Lift campaign budget, minimum | 22,000 USD | Brand Lift studies in Saudi Arabia, United Arab Emirates | 2026-11-30 | F524 |
| Brand Lift campaign budget, minimum | 64,000 USD | Brand Lift studies in United Kingdom (as of 15 September 2026) | 2026-11-30 | F524 |
| Brand Lift campaign budget, minimum | 175,000 USD | Brand Lift studies in United States (as of 15 September 2026) | 2026-11-30 | F524 |
| Brand Lift campaign budget, minimum | 22,000 USD | Brand Lift: Bolivia, Costa Rica, Dominican Republic, Ecuador, El Salvador, Guatemala, Honduras, Nicaragua, Panama, Paraguay, Puerto Rico, Uruguay, Venezuela | 2026-11-30 | F524 |
| Brand Lift campaign budget, minimum | 29,000 USD | Brand Lift: Israel, Kuwait, Nigeria, South Africa, Bangladesh, Cambodia, Laos, Myanmar, Nepal, Pakistan, Philippines, Vietnam | 2026-11-30 | F524 |
| Browser/app event precedence window over server event | 5 minutes | Conversions API and AppendAttribution deduplication | 2026-11-30 | F525–F527 |
| Campaign duration threshold for prorating spend and conversions | 90 days | Ad account spend and conversion eligibility guide | 2026-11-30 | F117 |
| CAPI to Pixel event coverage ratio, recommended | 75% | Conversions API and Pixel combined setup | 2026-11-30 | F528 |
| CDN cache policy TTL settings | 1800/3600/3600 | Signals Gateway CloudFront CDN | 2026-12-05 | F529 |
| Cell treatment percentage, minimum | 10% | Ad Study cells (Marketing API) | 2026-11-30 | F511 |
| Cells per split-test study, maximum | 150 cells | Split-test studies (Marketing API) | 2026-12-04 | F509, F510, F530 |
| Combined test and control conversions for breakdown, minimum | 100 conversions | Lift study result breakdowns | 2026-11-30 | F531 |
| Combined treatment and control percentage per cell, required | 100% | Lift study cells | 2026-12-01 | F532–F534 |
| Concurrent split-test studies per advertiser, maximum | 100 studies | Split-test studies (Marketing API) | 2026-12-04 | F509, F510, F535 |
| Configured conversion events per domain, maximum | 8 events | Aggregated Event Measurement per domain | 2026-12-05 | F536–F539 |
| Configured web events per domain, maximum | 8 events | Web domains | 2026-11-30 | F540 |
| Content Delivery Report lookback window | 15 days | Content Delivery Report API | 2026-12-04 | F541–F543 |
| Content Delivery Report results per request, range | 25 to 5000 results | Content Delivery Report API (default 25) | 2026-11-30 | F541 |
| Conversation insights date range, maximum | 90 days | Conversation insights endpoint (inclusive) | 2026-12-04 | F544 |
| Conversions API Gateway setup time, estimated maximum | 30 minutes | Conversions API Gateway self-serve setup | 2026-11-30 | F80 |
| COUNTRY field code length, required | two-letter characters | Conversions API Gateway CSV event uploads | 2026-11-30 | F545 |
| Currency code length (ISO 4217) | 3 characters | Conversions API, catalogs, and data feeds | 2026-12-05 | F546–F548 |
| Currency code length (ISO 4217), required | three-letter characters | Conversions API value and Purchase events | 2026-11-30 | F549–F551 |
| Custom conversion description length, maximum | 100 characters | Custom conversions in Ads Manager | 2026-11-30 | F552 |
| Custom conversion name length, maximum | 50 characters | Custom conversions in Ads Manager | 2026-11-30 | F552 |
| Custom conversions per ad account, maximum | 100 custom conversions | Events Manager ad accounts | 2026-11-30 | F553–F555 |
| Custom data destination response timeout | 5 seconds | Signals Gateway custom data destinations | 2026-11-30 | F556 |
| Custom event name length, maximum | 50 characters | Meta Pixel fbq('trackCustom') events | 2026-11-30 | F557 |
| Customer information parameters selected, minimum | one parameter | Guided manual Conversions API setup in Events Manager | 2026-11-30 | F558 |
| Data latency, minimum | 1 day | Performance Recommendations History API (to_date cannot be today or future) | 2026-12-04 | F559 |
| Data routing CNAME status refresh time, approximate | 30 minutes | Hosted accounts first-party subdomain setup | 2026-11-30 | F560 |
| Dataset event volume reporting window, maximum | 28 days | ads_get_dataset_stats tool (Ads MCP Server) | 2026-12-04 | F561, F562 |
| Dataset history entry appearance delay, maximum | 15 minutes | History tab in Ads Manager for dataset changes | 2026-11-30 | F563 |
| Date of birth (db) valid year range | 1900 to current year | Conversions API customer information parameters | 2026-11-30 | F564, F565 |
| Date window length, maximum | 45 days | Performance Recommendations History API | 2026-12-04 | F566–F569 |
| Default insights reporting lookback window | 30 days | Ads Insights API plain GET and Ads CLI insights command | 2026-12-04 | F570, F571 |
| Default rows returned by insights get, maximum | 50 rows | Ads CLI insights command | 2026-12-04 | F572 |
| Default SSL certificate validity period | one year | Server event endpoints with default SSL certificate | 2026-11-30 | F573 |
| Delay for event data to appear in analytics, minimum | 30 minutes | Analytics after setting up an app event | 2026-12-05 | F574 |
| Delay for webhook events to appear in Events Manager, maximum | an hour | Salesforce Webhooks CRM dataset Overview | 2026-11-30 | F575 |
| Delayed pLTV AppendValue send window, maximum | 7 days | Predicted lifetime value (pLTV) after conversion event | 2026-12-05 | F576–F579 |
| Delivery report data availability window, maximum | 30 days | Downloadable delivery reports | 2026-12-05 | F580 |
| Delivery report data lag | 3 to 5 days | Downloadable delivery reports | 2026-12-05 | F581–F583 |
| Diagnostics coverage bar color thresholds | 50 and 80% | Meta Conversion Leads app for Salesforce | 2026-12-05 | F584 |
| Direct CAPI integration developer time (existing web events), estimated | 1 to 2 weeks | Direct Conversions API integration | 2026-11-30 | F585 |
| Direct CAPI integration developer time (new), estimated | 2 to 4 weeks | Direct Conversions API integration | 2026-11-30 | F585 |
| Distinct positive pLTV values, minimum | 5 values | Predicted lifetime value (pLTV) web CAPI integration | 2026-11-30 | F586 |
| Duplicate reporting window after cutover, approximate | 90 days | Ads Manager reporting for migrated hotel catalogs | 2026-12-05 | F587, F588 |
| Estimated test power, minimum recommended | 80% | A/B tests and lift tests | 2026-11-30 | F503, F589 |
| Estimated test power, recommended minimum | 80% | Facebook experiments and tests | 2026-12-05 | F590 |
| Evaluation job score scale | 1 to 5 | Meta Business Agent Platform completed eval jobs | 2026-12-05 | F591 |
| Event appearance delay in dataset chart, maximum | 30 minutes | Events Manager dataset Overview tab | 2026-11-30 | F592 |
| Event coverage averaging window | 7 days | Dataset Quality API | 2026-12-01 | F593 |
| Event coverage ratio, recommended | 75% | Conversions API events compared to unique Pixel browser events | 2026-11-30 | F594 |
| Event deduplication window, maximum | 48 hours | Pixel, App Events, and Conversions API deduplication | 2026-12-04 | F525–F527, F595–F602 |
| Event filter and search items, maximum | 50 events | Events Manager dataset events table | 2026-11-30 | F603 |
| Event Match Quality coverage colour thresholds | 50%, 80% | Diagnostics tab in Meta Conversion Leads app for Salesforce | 2026-11-30 | F604 |
| Event Match Quality data lookback window | 48 hours | Web and server events | 2026-11-30 | F605, F606 |
| Event Match Quality score, maximum | 10 | Events Manager and Dataset Quality API | 2026-12-01 | F593, F603, F607 |
| Event Match Quality score, minimum | 5 | Self-serve Conversion Lift using Conversions API (must be above 5) | 2026-11-30 | F608 |
| Event Match Quality score range | 1 to 10 | Pixel Overview and Dataset Quality API | 2026-11-30 | F609, F610 |
| Event Match Quality score range | 0 to 10 | Web and server events. **Pages disagree**; this figure: Help Centre | 2026-11-30 | F605, F611 |
| Event Match Quality score range | 1 to 10 | Web and server events. **Pages disagree**; this figure: developer docs | 2026-11-30 | F612 |
| Event Match Quality score, recommended minimum | 6.0 | Conversions API server events | 2026-11-30 | F609, F610 |
| Event Match Quality score update delay | 1 to 2 days | Signals Gateway and Conversions API Gateway | 2026-11-30 | F613 |
| Event send delay after occurrence, recommended maximum | an hour | Conversions API server events | 2026-11-30 | F614, F615 |
| Event sending delay before performance decrease | 2 hours | Conversions API events for optimised ads | 2026-11-30 | F616 |
| Event sending delay before significant issues | 24 hours | Conversions API events | 2026-11-30 | F616 |
| Event sending delay for attribution and optimisation, recommended maximum | 1 hour | Conversions API events | 2026-11-30 | F616 |
| Event timestamp age before sending, maximum | 7 days | Conversions API server, offline, and AppendAttribution events | 2026-12-04 | F457, F617–F623 |
| Event timestamp age for non-web events, maximum | seven days | Server-to-gateway POST requests | 2026-11-30 | F624 |
| Events before early results appear, minimum | 100 events | A/B tests for the cost per result tested | 2026-12-05 | F501, F625 |
| Events per batch or API request, maximum | 1,000 events | Conversions API and CRM integration | 2026-11-30 | F614, F615, F626–F628 |
| Feature settings enablement delay, maximum | 24 hours | Ads Insights feature settings after enabling | 2026-11-30 | F629 |
| Feed placement report lookback window | 15 days | Facebook Feed and Facebook Reels feed placement reports | 2026-12-05 | F630, F631 |
| Feed Verification API (ACDR) data latency, average | 9 hours | Adjacent Content Delivery Report API | 2026-12-04 | F542, F632 |
| First test duration, minimum | three weeks | Value and conversion testing | 2026-12-05 | F218 |
| from_date lookback before to_date, default | 14 days | Performance Recommendations History API | 2026-12-04 | F568 |
| Historical conversion upload window | 7 to 90 days | Offline store events with historical conversion uploads | 2026-11-30 | F483 |
| Historical data lookback for frequency breakdowns, maximum | 6 months | Ads Insights API (all versions from 2026-01-12) | 2026-11-30 | F633 |
| Historical data lookback for unique-count fields and breakdowns, maximum | 13 months | Ads Insights API (all versions from 2026-01-12) | 2026-11-30 | F633 |
| Historical match rate stats window | 28 days | Event source health tool (Ads MCP server) | 2026-12-04 | F634, F635 |
| Impressions required for ad quality and relevance diagnostics, minimum | 500 impressions | Ads in Ads Manager | 2026-11-30 | F636 |
| Inactivity period to count a new messaging conversation, minimum | 7 days | Messaging conversation started metric (excludes Europe and Japan) | 2026-11-30 | F637 |
| Inactivity window before issue moves to Previously detected | three days | Events Manager Diagnostics tab | 2026-11-30 | F505 |
| Incremental conversions credible interval | 90% | Lift study conversions_incremental lower and upper bounds | 2026-12-05 | F638–F640 |
| Initial delay showing zero server and browser data | 5 minutes to 2 hours | Conversions API Gateway after first admin login | 2026-11-30 | F641 |
| Insights asynchronous request completion time, stated upper time | up to an hour | Asynchronous Marketing API Insights requests including retry attempts (the page states how long it can take, not a hard limit) | 2026-12-18 | F1331 |
| Insights data finalisation window | 28 days | Ads Insights API reporting | 2026-12-18 | F642, F1332 |
| Insights data refresh interval | 15 minutes | Ads Insights API | 2026-12-18 | F642, F1332 |
| Insights time_range start date, maximum age | 37 months | Marketing API Insights time_range (error 3018) | 2026-12-18 | F1291 |
| Legacy SDK parameter appendix length | 2 characters | Conversions API Parameter Builder Library (legacy SDK) | 2026-12-05 | F643, F644 |
| Lift test statistically reliable confidence, minimum | 90% | Lift tests | 2026-12-05 | F503, F504, F645 |
| Lookback window for active diagnostics errors | 3 days | Ads Manager Diagnostics tab Active errors | 2026-11-30 | F646 |
| Lookback window for website pLTV distinct values | 28 days | Website predicted lifetime value (pLTV) events | 2026-11-30 | F183 |
| Managed domains through AWS, maximum | 3 domains | Conversions API Gateway on AWS App Runner | 2026-11-30 | F647 |
| Managed domains through Cloudflare, maximum | 5,000 domains | Conversions API Gateway on AWS App Runner | 2026-11-30 | F647 |
| Manual CSV upload appearance delay, approximate | 10 minutes | Conversions API Gateway manual event uploads | 2026-11-30 | F648 |
| Marketing Mix Model time frame, recommended | 6 to 12 months | Updated Marketing Mix Models | 2026-11-30 | F649 |
| Median views per video lookback window | 28 days | Partner-publisher list and Facebook Reels publisher list | 2026-12-05 | F650, F651 |
| Minimum campaign target age for Feed Verification inclusion | 18 years | Adjacent Content Delivery Report files | 2026-12-04 | F652, F653 |
| Missing DPA event check lookback window | 24 hours | Pixel da_checks (ViewContent, AddToCart or Purchase) | 2026-11-30 | F654 |
| Offline composite score for omnichannel ads, minimum | 8.5 | Omnichannel sales campaigns (in-store and website) | 2026-11-30 | F655 |
| Offline composite score lookback window | 28 days | Offline Dataset Quality API | 2026-11-30 | F656 |
| Offline Data Quality score, high range | 8 to 10 | Offline events | 2026-11-30 | F612 |
| Offline Data Quality score, low range | 0 to 3 | Offline events | 2026-11-30 | F612 |
| Offline Data Quality score, maximum | 10 | Offline events | 2026-11-30 | F612 |
| Offline Data Quality score, medium range | 4 to 7 | Offline events | 2026-11-30 | F612 |
| Offline Data Quality score, minimum recommended | 8.5 | Omnichannel ads | 2026-11-30 | F612, F657 |
| Offline event data coverage window, minimum | 14 days | Omnichannel Ads eligibility | 2026-11-30 | F658 |
| Offline event deduplication window, maximum | 7 days | Conversions API offline events | 2026-12-01 | F601, F620, F659–F662 |
| Offline event uploads in 14 days, minimum | 12 uploads | Offline events for Omnichannel Ads | 2026-11-30 | F658 |
| Offline quality scores, maximum | 10 | Offline Dataset Quality API (composite, match_key, frequency) | 2026-11-30 | F656 |
| Offline transaction data age before stale, maximum | 3 days | Offline events for Omnichannel Ads | 2026-11-30 | F658 |
| Opportunity score, allowed range | 0 to 100 | Performance Recommendations History API | 2026-12-04 | F663 |
| Paid reach threshold for insights, minimum | 100 reach | paid_insights and combined_insights in Content Discovery API | 2026-12-04 | F664 |
| Partner CRM event upload frequency, minimum | once a day | Conversions API CRM for platforms | 2026-11-30 | F665 |
| Past date results lookback window, maximum | 30 days | Lift study results requested with ds date stamp | 2026-11-30 | F666 |
| Past-year campaign conversions requirement, minimum | 500 conversions | Ad accounts on 1-day click, 7-day click or 1-day view (prorated over 90 days) | 2026-11-30 | F117 |
| Physical store transaction upload window, maximum | 62 days | Conversions API physical_store offline events | 2026-11-30 | F619, F621 |
| Pixel history change appearance delay, maximum | 15 minutes | Events Manager Pixel History tab | 2026-11-30 | F667 |
| pLTV signals per dataset, maximum | One signal | Predicted lifetime value (pLTV) web CAPI integration | 2026-11-30 | F577 |
| Prior ad spend lookback window | 90 days | Brand Lift test eligibility | 2026-12-05 | F120, F121 |
| Processed parameter appendix length | 8 characters | Conversions API Parameter Builder Library | 2026-12-05 | F644, F668 |
| Quality ranking availability window | 35 days | Ad relevance diagnostics (excluding dynamic creative) | 2026-11-30 | F669 |
| Ratio of highest to lowest pLTV value, minimum | 3x | Predicted lifetime value (pLTV) web CAPI integration | 2026-11-30 | F586 |
| Recent videos lookback window in Reels list | 7 days | In-stream Facebook Reels and ads on Facebook Reels publisher list | 2026-12-05 | F670 |
| Scheduled CAPI event jobs, required count | 4 jobs | Meta Conversion Leads app for Salesforce | 2026-12-05 | F671 |
| Scheduled run times for standard user test events | :00, :15, :30, :45 | Salesforce app conversion leads integration | 2026-12-05 | F672 |
| Server event verification delay in Events Manager, maximum | 20 minutes | Conversions API setup verification | 2026-11-30 | F673–F675 |
| Server-set _fbc cookie expiry, recommended | 90 days | Conversions API server-side Click ID storage | 2026-11-30 | F676, F677 |
| Server-to-container mapping ratio, required | 1:1 | Google Tag Manager server-side Conversions API integration | 2026-11-30 | F678 |
| Single report date range limit | 30 days | Downloaded reports | 2026-12-05 | F679 |
| SKAdNetwork reporting delay, minimum | 24 hours | Apple SKAdNetwork data reported to Meta | 2026-11-30 | F680 |
| SKAdNetwork reporting delay, minimum | 24 hours | SKAdNetwork campaign reporting | 2026-12-05 | F681 |
| Start date lookback for reach in standard breakdown queries, maximum | 13 months | Ads Insights standard queries with breakdowns (from 10 June 2025) | 2026-12-18 | F682, F683, F1330 |
| store_code field length | 64 characters | Conversions API offline events store_data | 2026-11-30 | F684 |
| Sum of cell treatment percentages, required | 100% | Creative Test studies (SPLIT_TEST_V2) | 2026-12-04 | F517, F685 |
| Sum of treatment percentage across cells, maximum | 100% | Ad Study cells (Marketing API) | 2026-11-30 | F511 |
| Test event retention time | 24 hours | Events Manager test events tool | 2026-11-30 | F686 |
| Test events tab retention window | 24 hours | Events Manager Test Events tab | 2026-12-05 | F687 |
| Test versions without a Meta account representative, maximum | two versions | Brand Lift and Conversion Lift tests | 2026-11-30 | F121 |
| ThruPlay duration options | 6 or 15 seconds | Video ads using ThruPlay | 2026-12-05 | F688 |
| ThruPlay duration threshold | 15 seconds | Video ads (or played to completion) | 2026-11-30 | F689 |
| Time of day breakdown lookback window | 13 months | Ads Manager Delivery breakdown (ad account time zone) | 2026-11-30 | F690–F693 |
| Time to process results for running ads, maximum | 48 hours | Running ads reporting | 2026-12-05 | F694 |
| Tool Call Insights query span, maximum | 30 days | Meta Business Agent Platform | 2026-12-05 | F695 |
| Top posts included in feed reports, maximum | 100 posts | Facebook Feed and Facebook Reels feed placement reports | 2026-12-05 | F630, F696 |
| Total events lookback window | 28 days | Events Manager Overview per dataset | 2026-11-30 | F697 |
| Tracking window after last delivery for deleted ads | 28 days | Deleted ads | 2026-11-30 | F698 |
| Treatment cells in a Creative Test, allowed range | 2 to 7 cells | Creative Test (SPLIT_TEST_V2). **Pages disagree**; this figure: developer docs, page `split-testing` | 2026-12-04 | F516, F517, F699 |
| Treatment cells in a Creative Test, allowed range | 2–5 cells | Creative Test (SPLIT_TEST_V2). **Pages disagree**; this figure: developer docs, page `ad-study` | 2026-11-30 | F700 |
| Typical API response time | 600 ms | Conversions API server requests | 2026-11-30 | F519 |
| US state code (st) length, required | 2 characters | Conversions API customer information parameters (US) | 2026-11-30 | F701, F702 |
| US zip code (zp) length, required | 5 digits | Conversions API customer information parameters (US) | 2026-11-30 | F701, F703 |
| Value set ranges per web event | 4 to 8 ranges | Web event value sets | 2026-11-30 | F540 |
| Versions in an A/B test, maximum | 5 versions | A/B Testing in Experiments | 2026-11-30 | F704 |
| Video completed event threshold | 95% | Video ads (video_completed) | 2026-12-04 | F705 |
| Video full length completion threshold | 97% | ThruPlay videos shorter than 6 or 15 seconds | 2026-12-05 | F706–F708 |
| Video view 10s event minimum duration | 10 seconds | Video ads (video_view_10s) | 2026-12-04 | F709 |
| Video view 15s event minimum duration | 15 seconds | Video ads (video_view_15s) | 2026-12-04 | F710 |
| Video view 25% event threshold | 25% | Video ads (video_view_25_percent) | 2026-12-04 | F711 |
| Video view 50% event threshold | 50% | Video ads (video_view_50_percent) | 2026-12-04 | F712 |
| Video view 75% event threshold | 75% | Video ads (video_view_75_percent) | 2026-12-04 | F713 |
| Video watched event minimum duration | 3 seconds | Video ads (video_watched) | 2026-12-04 | F714 |
| Wait before a paused ad can run again | 72 hours | Ads paused after their conversion events were updated | 2026-12-05 | F715 |
| Web and app event upload delay, maximum | 90 days | Conversion lift tests via Conversions API, App Events API or Meta pixel | 2026-11-30 | F716 |
| Web and app event upload delay, maximum | 7 days | Sales, Leads and Engagement objective ads via Conversions API | 2026-11-30 | F717 |
| Web and app event upload delay, recommended | 7 days | Conversion lift tests via Conversions API, App Events API or Meta pixel | 2026-11-30 | F716 |
| Web and app event upload delay, recommended | 1 hour | Sales, Leads and Engagement objective ads via Conversions API | 2026-11-30 | F717 |
| Website pLTV conversion events per week, minimum | 100 events/week | Website predicted lifetime value (pLTV) events | 2026-11-30 | F183 |
| Weekly conversion history required for pLTV, minimum | 4 weeks | Predicted lifetime value (pLTV) web CAPI integration | 2026-11-30 | F586 |
| Weekly Meta-attributed conversion events for pLTV, minimum | 100 conversions | Predicted lifetime value (pLTV) campaigns and tests | 2026-12-05 | F216, F218, F586 |

Sources: F80, F117, F120, F121, F183, F216, F218, F457, F483, F495–F717, F1291, F1330–F1332

## Catalog and shops

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| Activity sub-categories length, maximum | 100 characters | Activities catalog items | 2026-12-05 | F718 |
| Ad set start_time delay after creation, minimum | 72 hours | Product Set Optimization (PSO) budget splits | 2026-11-30 | F152 |
| Additional image URLs per item, maximum | 20 URLs | Articles and Publications catalog | 2026-12-05 | F719 |
| Additional image URLs per item, maximum | 20 URLs | Media Titles catalog items | 2026-11-30 | F720 |
| Additional images per item, maximum | 20 images | Activities, apps and software, media titles, and professional services catalog items | 2026-12-05 | F721–F724 |
| Additional variant attributes per item, maximum | 3 attributes | Commerce platform catalog items | 2026-12-05 | F725 |
| App subcategory length, maximum | 200 characters | Apps and software catalog items | 2026-12-05 | F726 |
| author field length, maximum | 200 characters | Articles and Publications catalog | 2026-12-05 | F727 |
| Automatic inventory quantity when untracked or omitted | 999,999 units | Shops quantity_to_sell_on_facebook (when in stock) | 2026-11-30 | F728 |
| Availability circle radius, allowed range | 1 to 255 km | Activities catalog items (0.6 to 158.4 mi) | 2026-12-05 | F729 |
| Batch API call typical processing time | 2 minutes | Commerce partner catalog integrations | 2026-12-04 | F730 |
| Brand field length, maximum | 100 characters | Activities and apps and software catalog items | 2026-12-05 | F731, F732 |
| Catalog feed file size threshold for compression | 1 GB | Catalog data feeds | 2026-11-30 | F733 |
| Catalog feed line or row size, maximum | 5 MB | Catalog data feeds (5,242,880 characters) | 2026-12-04 | F733, F734 |
| Catalog image upload file size, maximum | 30 MiB | Catalog media uploads via Ads MCP server | 2026-12-04 | F735, F736 |
| Catalog Items batch payload size, maximum | 30 MB | Catalog Items Batch API (v24.0+) | 2026-11-30 | F737 |
| Catalog match rate for optimal performance, recommended minimum | 95% | Collaborative Ads | 2026-12-05 | F738, F739 |
| Catalog match rate for profit optimisation, minimum | 90% | Profit value optimisation via product catalog | 2026-11-30 | F740, F741 |
| Catalog match rate lookback window | 28 days | Commerce Manager match rate reporting | 2026-11-30 | F742–F744 |
| Catalog match rate, minimum | 70% | Product Set Optimization (PSO) | 2026-11-30 | F745 |
| Catalog match rate, optimal recommended | 90% | Catalogs (including Omnichannel, PSO, and catalog profit method) | 2026-12-05 | F658, F742, F744–F749 |
| Catalog match rate, recommended minimum | 75% | Catalogs connected to Meta Pixel or SDK | 2026-12-05 | F742, F744, F747–F749 |
| Catalog match rate reporting delay, maximum | 48 hours | Commerce Manager match rate reporting | 2026-11-30 | F742, F743 |
| Catalog size threshold for primary replace feed schedule | 1 million items | Commerce partner catalog integrations | 2026-12-04 | F750 |
| Catalog size threshold requiring separate language/country feeds | 100k items | Localized catalogs | 2026-11-30 | F751 |
| Catalog video upload file size, maximum | 500 MiB | Catalog media uploads via Ads MCP server | 2026-12-04 | F735, F736 |
| Catalogue match rate, minimum | 75% | Product catalogues | 2026-12-05 | F752 |
| Catalogue match rate, recommended | 90% | Product catalogues | 2026-12-05 | F752 |
| Catalogue match rate update time, maximum | 48 hours | Catalogue match rate after connecting | 2026-12-05 | F753 |
| Catalogue share threshold for product set option, maximum | 60% | Product set option (All products set never eligible) | 2026-11-30 | F754, F755 |
| Category asset description length, maximum | 20 characters | Advantage+ catalog ads category assets | 2026-11-30 | F756 |
| Category asset name length, maximum | 40 characters | Advantage+ catalog ads category assets | 2026-11-30 | F756 |
| Collection cover image file size, maximum | 8 MB | Commerce catalog collection cover images | 2026-12-04 | F757 |
| Collection cover image resolution, recommended | 1080x1080 pixels | Commerce catalog collection cover images | 2026-12-04 | F758 |
| Collection cover image square default threshold | 800x800 pixels | Commerce catalog collection cover images | 2026-12-04 | F759 |
| Collection description length, maximum | 200 characters | Commerce platform collections (no minimum length) | 2026-12-04 | F760 |
| Content ID length, maximum | 100 characters | Media Titles catalog items (id and brand fields) | 2026-11-30 | F720 |
| Conversion lookback window for Add recommended products | 14 days | Commerce Manager product selection | 2026-11-30 | F761 |
| Coupon codes per offer, maximum | 100 codes | Offers API (BUYER_APPLIED offers) | 2026-11-30 | F762 |
| Creative dimensions with additional_image_index, minimum | 600px pixels | Instagram Advantage+ catalog ads (600px wide and 600px high) | 2026-12-05 | F763 |
| Custom label text length, maximum | 100 characters | Catalog custom_label_0 to custom_label_4 fields | 2026-11-30 | F764, F765 |
| Custom number fields, allowed range | 0 to 4294967295 | Apps and software and media titles catalog items | 2026-12-05 | F766, F767 |
| Custom number value range | 0 to 4294967295 | Catalog custom_number_0 to custom_number_4 fields (whole numbers) | 2026-11-30 | F720, F764 |
| custom_number whole number range | 0 to 4294967295 | Articles and Publications catalog | 2026-12-05 | F768 |
| custom_number whole number range | -4,294,967,296 to 4,294,967,296 | Commerce platform catalog fields | 2026-12-05 | F769 |
| Customer service response time for order requests, maximum | 2 business days | Instagram commerce help, return, or order requests | 2026-12-04 | F770, F771 |
| Days before website-removed products are deleted from catalogue | 7 days | Pixel-updated catalogues | 2026-11-30 | F772 |
| Days without purchase events before MISSING_EVENT issue | 7 days | Catalog Diagnostics API (EVENT_SOURCE_ISSUES) | 2026-11-30 | F773 |
| Days without running ads before match rate pauses | 28 days | Catalogs in Commerce Manager | 2026-11-30 | F774 |
| Default product video aspect ratio, recommended | 4:5 | Catalog product videos (video[0]) | 2026-11-30 | F775, F776 |
| Default video aspect ratio, preferred | 4:5 | Commerce catalog video[0].url | 2026-12-05 | F777 |
| Delta catalog sync interval for non-volatile fields | 1 hour | Commerce partner catalog integrations | 2026-12-04 | F778 |
| Description length threshold to add rich_text_description | 200 characters | Catalog product feeds | 2026-12-04 | F779, F780 |
| Director entry length, maximum | 200 characters | Media titles catalog items | 2026-12-05 | F781 |
| EAN GTIN length | 13 digits | Catalog product gtin field (Europe) | 2026-12-05 | F775, F782–F784 |
| Error report availability window, maximum | 30 days | Catalog error reports | 2026-12-04 | F785 |
| Extra product images in additional_image_link, maximum | 10 images | Product catalog items. **Pages disagree**; this figure: developer docs, page `best-practices` | 2026-12-04 | F786, F787 |
| Extra product images in additional_image_link, maximum | 20 images | Product catalog items. **Pages disagree**; this figure: Help Centre | 2026-11-30 | F783 |
| Extra product images in additional_image_link, maximum | 50 images | Product catalog items. **Pages disagree**; this figure: developer docs, page `reference` | 2026-12-05 | F788, F789 |
| FB_PROCESSING duration threshold blocking order cancellation | 24 hours | Commerce platform order cancellations | 2026-12-01 | F790 |
| fb_product_category depth to override automatic tax, minimum | 3 levels | Commerce catalog feeds (when a third level exists) | 2026-12-04 | F791 |
| Feed errors threshold where issue report becomes unavailable | 100,000 errors | Commerce Manager data feed issue reports | 2026-11-30 | F792 |
| Feed schedule day of month, allowed range | 1 to 31 | Catalog feeds with monthly schedules | 2026-12-05 | F793 |
| Feed schedule day of month range | 1 to 31 days | Feed API schedule object (monthly) | 2026-11-30 | F794 |
| Feed schedule hour, allowed range | 0 to 23 | Catalog feeds with daily, weekly, or monthly schedules | 2026-12-05 | F795 |
| Feed schedule hour range | 0 to 23 hours | Feed API schedule object (daily, weekly, monthly) | 2026-11-30 | F794 |
| Feed schedule minute, allowed range | 0 to 59 | Catalog feed schedules (defaults to 0 or current minute for hourly) | 2026-12-05 | F796 |
| Feed schedule minute range | 0 to 59 minutes | Feed API schedule object (default 0) | 2026-11-30 | F794 |
| Full catalog sync interval for non-volatile fields, maximum | 24 hours | Commerce partner catalog integrations | 2026-12-04 | F778 |
| Gap between replace and update feed schedules, minimum | 10 minutes | Replace and update schedules for the same feed | 2026-12-05 | F797, F798 |
| Genre entry length, maximum | 200 characters | Media titles catalog items | 2026-12-05 | F799 |
| Genres per item on update, maximum | 30 items | Media titles catalog items | 2026-12-05 | F800 |
| google_product_category depth, minimum | 2 levels | Product catalog feeds | 2026-12-04 | F786, F801 |
| Image dimensions, minimum | 500 x 500 pixels | Articles, publications, media titles, and commerce catalog main images (JPG/PNG) | 2026-12-05 | F720, F802–F804 |
| Images for Marketplace vehicle listings, minimum | 2 images | Automotive Marketplace listings | 2026-12-04 | F805 |
| Images in automotive model ad feeds, maximum | 20 images | Automotive model ad feeds | 2026-12-04 | F806 |
| Images per product, minimum | 1 image | Catalog products (4 or more for carousel slideshow or shop) | 2026-11-30 | F807 |
| Inactivity window for no recent inventory events status | 7 days | Catalog inventory events | 2026-12-05 | F808 |
| Instagram order shipping status update time, maximum | 3 business days | Instagram commerce orders (or within seller handling time) | 2026-12-04 | F809 |
| Internal label length, maximum | 110 characters | Catalog product internal_label field | 2026-12-05 | F765, F810, F811 |
| Internal labels per product, maximum | 5,000 labels | Catalog product internal_label field | 2026-12-05 | F765, F810, F811 |
| Inventory and pricing update interval, maximum | 15 minutes | Commerce partner catalog integrations | 2026-12-04 | F812 |
| Inventory count threshold for out of stock | 0 units | Catalog products | 2026-12-05 | F813, F814 |
| Inventory update buffer after order acknowledgement | 30 minutes | Catalog inventory and quantity-to-sell counters | 2026-12-05 | F813, F815, F816 |
| ISO 4217 currency code length | 3 letters | Catalog price and estimated_margin fields | 2026-12-05 | F817–F822 |
| Item description length, maximum | 9999 characters | Activities and professional services catalog items | 2026-12-05 | F823, F824 |
| Item ID length, maximum | 100 characters | Activities, apps and software, and professional services catalog items | 2026-12-05 | F825–F827 |
| Item name length, maximum | 200 characters | Activities, apps and software, and media titles catalog items | 2026-12-05 | F828–F830 |
| Items in author field, maximum | 30 items | Articles and Publications catalog | 2026-12-05 | F727 |
| Items in Media Titles list fields, maximum | 30 items | Media Titles catalog (genre, director, actor, award, featuring, production_company) | 2026-11-30 | F831 |
| Items per Batch API request, maximum | 5,000 items | Catalog Batch API and Items Batch API | 2026-12-04 | F737, F832, F833 |
| Items per catalog feed, recommended maximum | 1 million items | Catalog data feeds (split larger feeds) | 2026-11-30 | F733, F834, F835 |
| Items with multiple images for slideshow, minimum count | 100 items | Advantage+ catalogue carousel ads (or at least 20% of set) | 2026-11-30 | F836 |
| Items with multiple images for slideshow, minimum share | 20% | Advantage+ catalogue carousel ads (or at least 100 items) | 2026-11-30 | F836 |
| ITF-14 GTIN length | 14 digits | Catalog product gtin field (multipacks) | 2026-12-05 | F775, F783, F837 |
| JAN GTIN length | 8 or 13 digits | Catalog product gtin field (Japan) | 2026-12-05 | F775, F783, F838 |
| Localised data retention after product deletion, maximum | 90 days | Deleted products from main catalog feed | 2026-12-05 | F839, F840 |
| Localised language-and-country pairs per item, maximum | 350 pairs | Localized catalogs | 2026-11-30 | F751 |
| Location names length, maximum | 200 characters | Activities catalog items | 2026-12-05 | F841 |
| Main image dimensions, minimum | 500 x 500 pixels | Apps and software catalog items (JPG or PNG) | 2026-12-05 | F842 |
| Main image file size, maximum | 8 MB | Commerce catalog main images (less than 8 MB) | 2026-12-05 | F803, F804 |
| Mappings per Value Mapping Rule, maximum | 10 mappings | Catalog Value Mapping Rules | 2026-12-04 | F843 |
| Name and metadata fields length, maximum | 200 characters | Media Titles catalog items (name, genre, director, actor, award, featuring, production_company) | 2026-11-30 | F720 |
| Offer percentage off range | 0 to 100% | Offers API (PERCENTAGE value_type) | 2026-11-30 | F762 |
| Offer redeem limit per user, default (unlimited) | 0 | Offers API (redeem_limit_per_user) | 2026-11-30 | F762 |
| Offer terms length, maximum | 2,500 characters | Offers API (offer_terms) | 2026-11-30 | F762 |
| Offer tiers per offer, maximum | 3 tiers | Offers API | 2026-11-30 | F762 |
| One-off catalog feed upload file size, maximum | 100 MB | Catalog data feeds | 2026-11-30 | F733 |
| Order listening window after Shop deletion | 60 minutes | Commerce platforms | 2026-12-05 | F844 |
| Order polling interval, recommended | 5 minutes | Commerce platforms reading orders from Facebook | 2026-12-05 | F845 |
| Order pulling window after onsite-to-offsite downgrade | 1 hour | Commerce platforms | 2026-12-05 | F846 |
| Out-of-stock product visibility in Shops, maximum | 56 days | Shops on Facebook and Instagram (marked sold out) | 2026-12-05 | F847, F848 |
| Performers field length, maximum | 200 characters | Activities catalog items | 2026-12-05 | F849 |
| Post-downgrade order fulfill, cancel, or refund window | 30 days | Commerce platforms after onsite seller downgrades to offsite | 2026-12-05 | F846 |
| preferred_price_range decimal places, maximum | 2 decimals | Automotive Ads API (aoa) | 2026-12-05 | F850 |
| Price currency code length, required | 3 letters | Activities, apps and software, media titles, and professional services catalog items | 2026-12-05 | F851–F854 |
| Price parameter decimal places, maximum | 2 decimal places | Automotive ads events (recommended) | 2026-12-04 | F855 |
| Product category depth, recommended ideal | 2 to 3 levels | google_product_category or fb_product_category in feeds | 2026-11-30 | F856 |
| Product color length, maximum | 200 characters | Catalog product feeds | 2026-11-30 | F857–F859 |
| Product description length, maximum | 9,999 characters | Catalog product feeds (including Articles and Media Titles) | 2026-12-05 | F788, F860–F862 |
| Product description length, minimum | 30 characters | Catalog product feeds | 2026-11-30 | F862 |
| Product feed image width and height, minimum | 600 px | Advantage+ catalog ads on Instagram | 2026-12-05 | F863, F864 |
| Product id length, maximum | 100 characters | Catalog product feeds (including Articles and Publications) | 2026-12-05 | F788, F859, F865–F867 |
| Product image dimensions, minimum | 500 by 500 pixels | Catalog product images | 2026-12-05 | F868 |
| Product image file size, maximum | 8 MB | Catalog product images | 2026-12-05 | F788, F868 |
| Product image_link resolution, minimum | 500x500 px | Catalog product feeds | 2026-11-30 | F788, F869 |
| Product items in catalog, minimum | 1 item | Click-to-Messenger ads showing products | 2026-12-04 | F870 |
| Product mpn length, maximum | 100 characters | Catalog product feeds | 2026-11-30 | F775, F783 |
| Product pattern length, maximum | 100 characters | Catalog product feeds | 2026-11-30 | F857, F858 |
| Product review data file size, maximum | 100 MB | Catalog ratings and reviews API | 2026-12-04 | F871 |
| Product set cover image size, minimum | 600x600 pixels | Commerce platform collections (edit cropping unavailable at minimum) | 2026-12-04 | F872 |
| Product sets marked DEFAULT_ON, maximum | 1 product set | catalog_suggestions_preview endpoint | 2026-11-30 | F873 |
| Product title length, maximum | 200 characters | Catalog product feeds (including Articles and Publications) | 2026-12-05 | F788, F874, F875 |
| Product title length, recommended maximum | 65 characters | Catalog product feeds (to avoid cut-off) | 2026-11-30 | F875 |
| Product video dimensions, minimum | 500 by 500 pixels | Catalog product videos | 2026-12-05 | F876 |
| Product video file size, maximum | 100 MB | Catalog product videos. **Pages disagree**; this figure: Help Centre | 2026-12-05 | F876 |
| Product video file size, maximum | 200 MB | Catalog product videos. **Pages disagree**; this figure: developer docs | 2026-11-30 | F775, F877 |
| product_disclosures entries per product, maximum | 20 entries | Catalog products requiring compliance disclosures | 2026-12-05 | F878–F880 |
| product_type length, maximum | 1,000 characters | Catalog product feeds | 2026-11-30 | F765 |
| Products edited at once in Commerce Manager, maximum | 100 products | Commerce Manager bulk product edit | 2026-12-05 | F881 |
| Products in a product set, minimum | 2 products | Carousel catalog ads | 2026-11-30 | F882 |
| Products in a product set, minimum | 4 products | Collection ads | 2026-11-30 | F882, F883 |
| Products threshold for manual addition, recommended maximum | 50 products | Manual catalogue product entry | 2026-12-05 | F884 |
| Products updated before switching to Batch API, threshold | 12 products | Real-Time / Items Batch API vs single Graph API calls | 2026-12-05 | F885, F886 |
| Products with inventory above 0 to pass review, minimum | 1 product | Commerce platform catalog approval review | 2026-12-05 | F887 |
| Products with video for Allow product video, recommended minimum | 20 products | Advantage+ catalog ads | 2026-11-30 | F877 |
| Ratings and reviews CSV file size, maximum | 100 MB | Ratings and reviews feed uploads | 2026-11-30 | F888 |
| Review rating integer range | 1 to 5 | Product review feed (rating and secondaryRatings) | 2026-12-05 | F889, F890 |
| rich_text_description sanitized size, maximum | 9,999 bytes | Catalog product feeds | 2026-12-05 | F775, F891, F892 |
| Rows added per click of + New item drop-down | 5 or 10 rows | Manual catalogue item entry | 2026-12-05 | F893 |
| Sale price effective date UTC offset range | -12:00 to +14:00 | Catalog sale_price_effective_date | 2026-12-05 | F894–F896 |
| Sale start/end time 24-hour range | 00:00 to 23:59 | Catalog sale_price_effective_date | 2026-12-05 | F895, F897 |
| Scheduled catalog feed file size, maximum | 4 GB | Catalog data feeds | 2026-12-05 | F733, F834, F835, F898 |
| Scheduled feed sync interval for seller products | 15 minutes | Commerce platforms | 2026-12-05 | F899 |
| Scheduled feed upload frequency, maximum | 1 hour | Scheduled catalog feeds (faster requires One-Time Direct upload) | 2026-12-04 | F900, F901 |
| Seller eligibility purchase history lookback window | 28 days | Managed Partner Ads | 2026-11-30 | F902 |
| Shipping zone country code length | 2 letters | Generic Feed Files API (ISO 3166-1 alpha-2) | 2026-12-05 | F903 |
| Shop image resolution, recommended | 1024 x 1024 px | Shops square 1:1 product images | 2026-11-30 | F807 |
| String length in Value Mapping Rule, maximum | 20 characters | Catalog Value Mapping Rules | 2026-12-04 | F843 |
| Time for connected pixel to become ready, maximum | 24 hours | Pixel connected to Commerce Manager catalogue | 2026-11-30 | F772 |
| Top categories returned when reading category assets, maximum | 1,000 categories | Advantage+ catalog ads API | 2026-11-30 | F904 |
| Typical pixel product update time after page interaction | 15 minutes | Pixel-updated catalogues | 2026-11-30 | F772 |
| UPC GTIN length | 12 digits | Catalog product gtin field (North America) | 2026-12-05 | F775, F783, F905 |
| User rating, allowed range | 0.0 to 5.0 | Apps and software catalog items (one decimal place) | 2026-12-05 | F906 |
| user_rating range | 0.0 to 5.0 | Catalog product feeds (one decimal place for Articles/Publications) | 2026-12-05 | F907, F908 |
| Variants added manually per product, maximum | 100 variants | Commerce Manager manual product entry | 2026-11-30 | F909 |
| Variants per product before Commerce Manager warning | 300 variants | Catalog data feeds | 2026-11-30 | F910 |
| Variants per product in a data feed, maximum | 800 variants | Catalog data feeds | 2026-11-30 | F910 |
| Vehicle availability circle radius, range | 5 to 255 km | Automotive ads availability_circle_radius field | 2026-12-04 | F911 |
| Vehicle custom_number field value, range | 0 to 4294967295 | Automotive ads custom_number_0 to custom_number_2 | 2026-12-04 | F912 |
| Vehicle description length, maximum | 5000 characters | Automotive ads | 2026-12-04 | F913 |
| Vehicle Identification Number (VIN) length, exact | 17 characters | Automotive ads (not required for pre-1983 vehicles) | 2026-12-04 | F914 |
| Vehicle identification number (vin) parameter length, maximum | 17 characters | Automotive ads events (recommended) | 2026-12-04 | F915 |
| Vehicle image file size, maximum | 4 MB | Automotive inventory ads | 2026-12-04 | F916 |
| Vehicle images per item, minimum | 1 image | Automotive inventory ads | 2026-12-04 | F916 |
| Vehicle mileage for Marketplace listings, minimum | 500 miles or kms | Automotive Marketplace listings (must be over 500) | 2026-12-04 | F917 |
| Video file size, maximum | 200 MB | Commerce catalog video files and video links | 2026-12-05 | F918, F919 |
| Video impressions starting share, recommended | 30% | Advantage+ catalog ads with product video | 2026-11-30 | F920 |
| Videos per item, maximum | 20 videos | Apps and software, media titles (on update), and professional services catalog items | 2026-12-05 | F921–F923 |
| Videos per product item, maximum | one video | Advantage+ catalogue ads. **Pages disagree**; this figure: developer docs, page `get-started` | 2026-11-30 | F924 |
| Videos per product item, maximum | 20 videos | Catalog product items (video[0] to video[19] / video_urls). **Pages disagree**; this figure: developer docs, page `reference` | 2026-12-05 | F775, F776, F831, F925–F927 |
| Web and app event upload delay, maximum | 24 hours | Advantage+ catalogue ads via Conversions API | 2026-11-30 | F928 |
| Web and app event upload delay, recommended | 1 hour | Advantage+ catalogue ads via Conversions API | 2026-11-30 | F928 |

Sources: F152, F658, F718–F928

## Leads, messaging and calls

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| Advertiser onboarding time after integration | 3-4 weeks | Conversions API CRM for platforms | 2026-12-04 | F929 |
| Appointment request default availability hours | 07:00 to 22:00 | Instant form appointment request question (Monday to Sunday, Facebook mobile app) | 2026-11-30 | F930 |
| Call length counted in the '20-second calls' metric, minimum | 20 seconds | Call ad metrics | 2026-11-30 | F931 |
| Call length counted in the '60-second calls' metric, minimum | 60 seconds | Call ad metrics | 2026-11-30 | F931 |
| Call-to-action URL button label length, maximum | 20 characters | Meta Business Agent interactive components | 2026-12-05 | F932 |
| Campaign duration, recommended minimum | 7 days | Click-to-message ads | 2026-11-30 | F933, F934 |
| Cards in a carousel with URL buttons, range | 2 to 10 cards | Meta Business Agent carousels with URL buttons | 2026-12-05 | F935 |
| Cards in a carousel_quick_reply message | 2 to 10 cards | WhatsApp carousel_quick_reply messages | 2026-12-04 | F936 |
| Cards in a carousel_url message | 2 to 10 cards | WhatsApp carousel_url messages | 2026-12-04 | F937 |
| Cards per carousel message | 2 to 10 cards | Meta Business Agent carousel messages | 2026-12-05 | F938, F939 |
| Carousel button display text length | 1 to 20 characters | Meta Business Agent carousel_url, carousel_multi_quick_reply, and product carousels | 2026-12-04 | F940, F941 |
| Carousel card caption or text, maximum | 160 characters | Meta Business Agent carousel messages | 2026-12-05 | F938, F939 |
| Carousel card text length | 1 to 160 characters | Meta Business Agent carousel cards | 2026-12-04 | F942 |
| Click-to-identification window for WhatsApp leads optimisation, maximum | 7 days | WhatsApp leads optimisation eligibility | 2026-11-30 | F943 |
| Components on a Flow screen, maximum | 8 components | Click-to-WhatsApp ad creatives using a Flow | 2026-12-04 | F944 |
| Country code length | 2 letters | Meta Conversion Leads app for Salesforce | 2026-12-05 | F945, F946 |
| CRM data verification time | 1 to 2 days | Conversions API for CRM connected to Lead Ads | 2026-11-30 | F4 |
| CRM dataset creation time, estimated maximum | 1 day | Conversion Leads CRM integration setup | 2026-11-30 | F11 |
| CRM event backfill window, maximum | 7 days | Conversion Leads CRM integration | 2026-12-04 | F947–F951 |
| CRM event upload frequency, minimum | once per day | Conversion Leads CRM integration | 2026-11-30 | F952, F953 |
| CRM funnel configuration time, maximum | 1 day | Conversions API for CRM connected to Lead Ads | 2026-11-30 | F4 |
| CRM integration total setup and learning timeline | 3 to 4 weeks | Conversions API for CRM connected to Lead Ads | 2026-11-30 | F4 |
| CRM quality score measurement window | 24-48 hours | Zapier conversion leads integration | 2026-12-05 | F954 |
| CTA URL message body text length | 1 to 1024 characters | WhatsApp cta_url interactive messages | 2026-12-04 | F955 |
| CTA URL message button label length | 1 to 20 characters | WhatsApp cta_url messages | 2026-12-04 | F956 |
| CTA URL message optional footer text length | 1 to 60 characters | WhatsApp cta_url messages | 2026-12-04 | F957 |
| Customer service window for free-form text messages | 24 hours | WhatsApp Business messaging | 2026-12-04 | F958 |
| Days of CRM data sent for validation, minimum | seven days | Conversion Leads CRM integration (not necessarily consecutive) | 2026-11-30 | F959 |
| Description length, recommended | 30 characters | Lead ads with instant form | 2026-11-30 | F379 |
| Document message optional caption length | 1 to 1024 characters | WhatsApp document messages | 2026-12-04 | F960 |
| Event appearance delay in Events Manager, approximate | 30 minutes | Zapier conversion leads integration | 2026-12-05 | F961 |
| Events per CRM upload batch, maximum | 1,000 events | Conversions API CRM for platforms | 2026-12-04 | F665, F962 |
| Flow message CTA label length, maximum | 20 characters | WhatsApp flow messages | 2026-12-04 | F963 |
| Free entry point messaging window, maximum | 7 days | Click-to-WhatsApp ads (Android/iOS app) and Business Platform replies | 2026-11-30 | F964, F965 |
| Funnel stages sent for validation, minimum | two stages | Conversion Leads CRM integration | 2026-11-30 | F959 |
| Funnel stages sent for validation, recommended | three stages | Conversion Leads CRM integration | 2026-11-30 | F959 |
| Funnel stages to send, minimum | two stages | Conversions API CRM for platforms (including raw lead event) | 2026-11-30 | F966 |
| Funnel stages to send, recommended minimum | three stages | Conversions API CRM for platforms | 2026-11-30 | F966 |
| Gated content file size, maximum | 10 MB | Lead ads gated content files | 2026-12-05 | F967 |
| Gated content width, maximum | 1080 pixels | Lead ads gated content files | 2026-12-05 | F967 |
| Icebreaker response text length, maximum | 300 characters | Page welcome messages in click-to-multidestination ads | 2026-12-04 | F968 |
| Icebreaker title text length, maximum | 80 characters | Page welcome messages in click-to-multidestination ads | 2026-12-04 | F969 |
| Inactivity delay before completion reminder | 5 minutes | Messenger leads flow | 2026-11-30 | F970 |
| Interactive list button text length | 1 to 20 characters | WhatsApp interactive_list messages | 2026-12-04 | F971 |
| Interactive list message body text length | 1 to 4096 characters | WhatsApp interactive_list messages | 2026-12-04 | F972 |
| Interactive reply buttons, range | 1 to 3 buttons | Meta Business Agent reply buttons | 2026-12-05 | F973 |
| Intro benefit text length, maximum | 57 characters | Instant forms (Rich creative) | 2026-11-30 | F974 |
| Intro benefits count | 1-3 benefits | Instant forms (Rich creative) | 2026-11-30 | F974 |
| Intro headline length, maximum | 60 characters | Instant forms (More volume and Higher intent) | 2026-11-30 | F974 |
| Intro headline length, maximum | 45 characters | Instant forms (Rich creative) | 2026-11-30 | F974 |
| Intro list bullet length, maximum | 80 characters | Instant forms intro section | 2026-11-30 | F974 |
| Intro overview length, maximum | 81 characters | Instant forms (Rich creative) | 2026-11-30 | F974 |
| Lead coverage for CRM uploads, minimum | 60% | Conversions API CRM for platforms | 2026-12-04 | F966, F975 |
| Lead Coverage share to configure funnel, minimum | 60% | Conversion Leads CRM integration | 2026-11-30 | F976 |
| Lead download retention window, maximum | 90 days | Instant form leads after submission | 2026-11-30 | F977 |
| Lead events for Instagram Direct leads optimisation, minimum | 5 lead events | Instagram Direct leads optimisation within 30 days | 2026-11-30 | F978 |
| Lead or purchase events for WhatsApp leads optimisation, minimum | 1 event | WhatsApp leads optimisation (from ad chats identified within 7 days) | 2026-11-30 | F943 |
| Lead signals for multi-destination leads optimisation, minimum | 5 lead signals | Messenger plus Instagram Direct leads optimisation in the last 30 days | 2026-11-30 | F979 |
| Leads required to unlock Leads Centre audiences, minimum | 20 leads | Leads Centre audiences feature (more than 20 leads) | 2026-12-05 | F980 |
| List row optional description length | 1 to 72 characters | WhatsApp interactive list rows | 2026-12-04 | F981 |
| List row stable ID length | 1 to 188 characters | WhatsApp interactive list rows | 2026-12-04 | F982 |
| List row title length | 1 to 24 characters | WhatsApp interactive list rows | 2026-12-04 | F983 |
| list_customer_orders limit parameter, recommended maximum | 5 orders | Meta Business Agent order status checks | 2026-12-05 | F984 |
| Location message latitude range | -90 to 90 | WhatsApp location messages | 2026-12-04 | F985 |
| Location message longitude range | -180 to 180 | WhatsApp location messages | 2026-12-04 | F986 |
| Lookback window for Instagram Direct leads optimisation eligibility | 30 days | Instagram Direct leads optimisation | 2026-11-30 | F978 |
| Lookback window for Messenger purchase optimisation eligibility | 30 days | Sales objective Messenger purchase optimisation | 2026-11-30 | F987 |
| Lookback window for multi-destination leads optimisation eligibility | 30 days | Messenger plus Instagram Direct leads optimisation | 2026-11-30 | F979 |
| Meta Lead ID (leadgen_id) length | 15 to 17 digits | Conversion Leads CRM integration and Salesforce Webhooks | 2026-12-05 | F952, F953, F988–F992 |
| Meta verification time, estimated | 1 to 2 days | Conversion Leads CRM integration setup | 2026-11-30 | F11 |
| Monthly lead volume, minimum | 200 leads | Conversion Leads CRM integration | 2026-11-30 | F953, F976 |
| Monthly leads for Conversion Leads integration, minimum | 200 leads per month | Advertisers using Conversion Leads CRM integration | 2026-12-04 | F952, F993, F994 |
| Multi-product message header text length | 1 to 60 characters | WhatsApp multi_product messages | 2026-12-04 | F995 |
| Optimised lead stage conversion rate, recommended range | 1% to 40% | Conversion Leads CRM integration | 2026-12-04 | F952, F953, F994, F996 |
| Optimised stage conversion rate, required range | 1 to 40% | CRM funnel analysis for Conversions API | 2026-12-04 | F997, F998 |
| Optimised stage conversion window, maximum | 28 days | CRM funnel analysis for Conversions API | 2026-12-04 | F997–F999 |
| Options in an interactive list component, maximum | 10 options | Meta Business Agent interactive lists | 2026-12-05 | F1000 |
| Order quantity, default | 1 unit | Single-item purchase agent in Meta Business Agent Platform | 2026-12-05 | F1001 |
| Page welcome message text length, maximum | 300 characters | Click-to-multidestination messaging ads | 2026-12-04 | F1002 |
| Partner-side integration time | 3-7 weeks | Conversions API CRM for platforms | 2026-12-04 | F1003 |
| Primary text length, recommended | 125 characters | Lead ads with instant form | 2026-11-30 | F379 |
| Product retailer IDs (SKUs) per multi_product message | 1 to 30 SKUs | Meta Business Agent multi_product messages | 2026-12-04 | F1004 |
| Purchase events for Messenger purchase optimisation, minimum | 5 purchase events | Sales objective Messenger purchase optimisation (more than 5 in 30 days) | 2026-11-30 | F987 |
| Questions in an instant form, maximum | 15 questions | Instant forms (lead ads) | 2026-11-30 | F1005, F1006 |
| Questions in an instant form, minimum | one question | Instant forms (lead ads) | 2026-11-30 | F1006 |
| Quick-reply buttons per card in carousel_multi_quick_reply | 1 to 2 buttons | WhatsApp carousel_multi_quick_reply messages | 2026-12-04 | F1007 |
| Reply button label length, maximum | 20 characters | Meta Business Agent reply buttons | 2026-12-05 | F973 |
| Reply button title length | 1 to 20 characters | WhatsApp reply-buttons interactive messages | 2026-12-04 | F1008 |
| Reply-buttons message body text length | 1 to 1024 characters | WhatsApp reply-buttons interactive messages | 2026-12-04 | F1009 |
| Saved instant forms, maximum | 100 instant forms | Instant forms (lead ads) | 2026-12-05 | F1010, F1011 |
| Scheduled event sync interval for standard users | 15 minutes | Meta Conversion Leads app for Salesforce | 2026-12-05 | F1012–F1014 |
| Scheduled queue delivery interval for standard users | 15 minutes | Salesforce Conversions API app for standard users | 2026-11-30 | F1015 |
| Selectable rows in an interactive_list message | 1 to 10 rows | WhatsApp interactive_list messages | 2026-12-04 | F1016 |
| Template messages in page welcome message, maximum | 5 template messages | Click-to-Messenger ads | 2026-11-30 | F382 |
| Test leads per form at a time, maximum | one test lead | Salesforce app Lead Ads Testing Tool | 2026-11-30 | F1014 |
| Time from lead generation to optimised stage, maximum | 28 days | Conversion Leads CRM integration | 2026-12-04 | F952, F953, F994, F1017 |
| Time to finalise Salesforce Webhooks connection, maximum | 20 minutes | Salesforce Webhooks for Conversion Leads | 2026-12-05 | F575, F1018 |
| Total setup and training time to value, estimated | 3 to 4 weeks | Conversion Leads CRM integration | 2026-11-30 | F11 |
| Uploaded video ID expiry time | 30 days | Videos uploaded to WhatsApp and referenced by video ID | 2026-12-04 | F1019 |
| US zip code length | 5 digits | Meta Conversion Leads app for Salesforce | 2026-12-05 | F945, F1020 |
| Valid attributed events to connect CRM, minimum | one event | Conversion Leads CRM integration verification | 2026-11-30 | F976 |
| Video duration, maximum | 15 | Facebook and Instagram lead ads with instant form (4:5) | 2026-11-30 | F379 |
| Video message caption length | 1 to 1024 characters | Meta Business Agent video messages | 2026-12-04 | F1021 |
| Video message file size, maximum | 16 MB | Meta Business Agent video messages (MP4 or 3GPP) | 2026-12-04 | F1022 |
| WhatsApp messaging window | 24 hours | WhatsApp reminders sent outside the agent thread | 2026-12-05 | F1023 |

Sources: F4, F11, F379, F382, F575, F665, F929–F1023

## App promotion

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| Ad accounts per Meta App ID for SKAdNetwork, maximum | 9 ad accounts | iOS 14+ SKAdNetwork campaigns per Meta App ID | 2026-11-30 | F1024 |
| Ad sets per Advantage+ app campaign, maximum | one ad set | Advantage+ app campaigns | 2026-11-30 | F1025, F1026 |
| Ad sets per iOS 14 campaign, maximum | 5 ad sets | iOS 14 app campaigns | 2026-12-05 | F1024, F1027 |
| Ads created in bulk, maximum | 50 ads | Advantage+ app campaigns | 2026-11-30 | F1028, F1029 |
| Android attribution mobile cookie length | 22 characters | Android attribution mobile cookie (App Events API) | 2026-12-04 | F1030 |
| App conversion event priority ID range | 1 to 63 | App conversion events | 2026-12-05 | F1031 |
| App install audience size, recommended minimum | 100k people | Standard app install ads | 2026-11-30 | F1032 |
| App install deduplication window | 90 days | Conversions API for App Events (only one install attributed) | 2026-11-30 | F1033 |
| Apps linked per dataset, maximum | one app | Conversions API for App Events | 2026-11-30 | F1034 |
| Automatic recent-installer or opener exclusion window | 90 days | Advantage+ app campaigns | 2026-12-05 | F1035–F1038 |
| Carousel images, minimum | 3 images | Mobile app carousel ads | 2026-12-04 | F353 |
| Configured conversion events per app, maximum | 63 events | App conversion events and SKAdNetwork per app | 2026-12-05 | F537, F538, F1039, F1040 |
| Configured conversion events per mobile app under AEM, maximum | 8 events | Aggregated Event Measurement per mobile app (iOS 14.5+) | 2026-11-30 | F536 |
| Configured SKAdNetwork events per app, maximum | 63 events | Apps using SKAdNetwork configuration | 2026-11-30 | F1041 |
| Creative combinations for testing, maximum | 50 combinations | Manual app ads and Advantage+ app campaigns | 2026-11-30 | F1042, F1043 |
| Custom value ranges per SKAdNetwork event, minimum | 4 ranges | App events in SKAdNetwork configuration | 2026-11-30 | F1041 |
| Different App Events event names per app, maximum | 1,000 event names | App Events API per app | 2026-12-04 | F1044, F1045 |
| Distinct values for in-app ad impressions in last 28 days, minimum | 2 values | In-app ad impression value optimisation eligibility | 2026-11-30 | F1046 |
| extinfo array positional values, required count | 16 values | Conversions API app_data parameter | 2026-11-30 | F1047 |
| Headlines per single image or video, maximum | 5 headlines | Advantage+ app campaigns | 2026-11-30 | F1028, F1029 |
| In-app ad impression distinct values in 28 days, minimum | 2 distinct values | In-app ad impression value optimisation | 2026-12-05 | F167, F184, F185 |
| In-app ad impressions in last 28 days, minimum | 15 impressions | In-app ad impression value optimisation | 2026-11-30 | F167, F1046 |
| In-app purchases with values in last 7 days, minimum | 15 in-app purchases | In-app value optimisation | 2026-12-05 | F167, F184, F187, F1048 |
| Install event lookback window for install optimisation | 28 days | Mobile app install campaigns using oCPM or install optimisation | 2026-11-30 | F1049, F1050 |
| iOS 14+ app promotion campaigns per app, maximum | 24 campaigns | iOS 14+ app promotion campaigns per app. **Pages disagree**; this figure: Help Centre | 2026-12-05 | F1026, F1051, F1052 |
| iOS 14+ app promotion campaigns per app, maximum | 9 campaigns | iOS 14+ app promotion campaigns per app. **Pages disagree**; this figure: developer docs | 2026-11-30 | F1024 |
| iOS version in ad set targeting, minimum | 14 (iOS version) | iOS 14+ app campaigns (user_os field) | 2026-11-30 | F1053 |
| Media assets uploaded at one time, maximum | 50 assets | Advantage+ app campaigns | 2026-11-30 | F1028, F1029 |
| Meta Business SDK version in the promoted app, minimum | v8.0 | Promoted apps | 2026-11-30 | F1054 |
| Mobile app D2 retention post-install window | 24 to 48 hours | Mobile app D2 retention metric | 2026-11-30 | F461 |
| Mobile app D7 retention post-install window | 6 to 7 days | Mobile app D7 retention metric | 2026-11-30 | F461 |
| Optimisation types per iOS 14+ campaign, maximum | one optimisation type | iOS 14+ app promotion campaigns | 2026-11-30 | F1025 |
| Optimisation types per iOS 14+ campaign, maximum | 1 optimisation type | iOS 14+ campaigns | 2026-12-05 | F1055 |
| Primary text options per single image or video, maximum | 5 texts | Advantage+ app campaigns | 2026-11-30 | F1028, F1029 |
| Priority ID slots or purchase ranges per value set, minimum | four slots | App conversion event value sets | 2026-12-05 | F1056, F1057 |
| SKAdNetwork app conversion events, maximum | 63 events | Events Manager SKAdNetwork configuration | 2026-11-30 | F539, F1058, F1059 |
| SKAdNetwork event priority range | 1 to 63 | Events Manager SKAdNetwork Customise setup | 2026-11-30 | F1058, F1060 |

Sources: F167, F184, F185, F187, F353, F461, F536–F539, F1024–F1060

## Policy and review

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| Account restriction review time, typical | 48 hours | Restricted accounts requesting review in Business Support Home | 2026-11-30 | F1061 |
| Ad review time, typical | 24 hours | Ads submitted in Ads Manager | 2026-12-05 | F1062–F1065 |
| Age for Business Tool Data, minimum | 13 years | Business Tool Data (forbidden for children under 13) | 2026-11-30 | F1066 |
| Arbitration opt-out notice window, maximum | 30 days | US-based advertisers under Meta Commercial Terms | 2026-11-30 | F1067 |
| Brand safety control lookback for WhatsApp Status opt-out | 12 months | Lead ads (WhatsApp Status placement) | 2026-11-30 | F1068 |
| Brand safety error rate disclosure update threshold | 1% | Meta brand safety disclosure | 2026-12-05 | F1069 |
| Business Tool core setup duration, minimum | 90 days | Business Tools with recurring blocked-parameter notifications | 2026-11-30 | F1070 |
| Disclaimer review time, maximum | 24 hours | Ad disclaimers | 2026-12-05 | F1071, F1072 |
| DSA payor and beneficiary length, maximum | 512 characters | dsa_payor and dsa_beneficiary for ad sets targeting DSA regulated locations (Marketing API) | 2026-12-18 | F1306 |
| Fixed age range for Special Ad Categories | 18 to 65+ years | Housing, employment and financial products and services campaigns | 2026-11-30 | F1073 |
| Identification document review time, maximum | 48 hours | Identification documents | 2026-12-05 | F1074 |
| Interstitial card duration in branded content video, maximum | 3 seconds | Mid or end cards outside a video's first 3 seconds | 2026-12-05 | F1075 |
| Managed Partner Ads review time, maximum | 24 hours | Managed Partner Ads after create, pause, or update | 2026-11-30 | F1076 |
| Meta aggregate liability cap, minimum floor | 100 USD | Meta Commercial Terms (greater of USD 100 or past 12 months paid) | 2026-11-30 | F1067 |
| Minimum age for Instagram profile feed ads | 18 years | Public Instagram profiles showing profile feed ads | 2026-12-05 | F1077 |
| Minimum age for targeting | 18 years | Ads that click to Instagram messages | 2026-12-05 | F1078 |
| Minimum age of individuals whose data may be sent | 13 years | Customer lists, Meta Business Tools and Commercial Terms | 2026-11-30 | F1079–F1082 |
| Minimum age to reach with ads in EU, EEA and Switzerland | 18 years | Ads targeting EU, EEA and Switzerland | 2026-12-05 | F1083 |
| Minimum age to register on WhatsApp | 13 years | WhatsApp registration (older in some countries) | 2026-12-05 | F1084 |
| Minimum age to run Instagram ads or partnership ads | 18 years | Advertisers in restricted regions (EU, EEA, Switzerland) | 2026-12-05 | F1085, F1086 |
| Minimum age to target with ads | 13 years | Facebook and Instagram ads globally (unless local law is higher) | 2026-12-05 | F1087 |
| Minimum age to target with ads in Australia | 16 years | Facebook and Instagram ads in Australia | 2026-12-05 | F1088 |
| Minimum target age for adult and reproductive health ads | 18 years | Sexual, reproductive, wellness and contraceptive ads | 2026-12-05 | F1089, F1090 |
| Minimum target age for Call Now ad sets | 18 years | Call Now ad sets | 2026-12-04 | F1091 |
| Minimum target age for gambling and social casino ads | 18 years | Online gambling, social casino and free-to-play game ads | 2026-12-05 | F1092, F1093 |
| Minimum target age for health, weight and cosmetic ads | 18 years | Dietary, health, weight-loss, weight-gain and cosmetic products or procedures | 2026-12-01 | F1094, F1095 |
| Minimum target age for prescription drug ads | 18 years | Authorised prescription drug ads | 2026-12-05 | F1096, F1097 |
| No-ads subscription price in app stores (each extra account) | 5.00 EUR/month | Meta subscription for no ads in European region and UK | 2026-11-30 | F1098 |
| No-ads subscription price in app stores (first account) | 7.99 EUR/month | Meta subscription for no ads in European region and UK | 2026-11-30 | F1098 |
| No-ads subscription price on website (each extra account) | 4 EUR/month | Meta subscription for no ads in European region and UK | 2026-11-30 | F1098 |
| No-ads subscription price on website (first account) | 5.99 EUR/month | Meta subscription for no ads in European region and UK | 2026-11-30 | F1098 |
| Opening window barring title cards in branded content | 3 seconds | Branded content videos | 2026-12-05 | F1099 |
| Partner live stream lookback window | 90 days | Ads in live videos eligibility for Facebook Pages | 2026-12-05 | F1100, F1101 |
| Products submitted for review per 7 days, maximum | 5,000 products | Catalog product policy review requests | 2026-11-30 | F1102 |
| Publisher block list lines, maximum | 10,000 lines | Brand safety publisher block lists | 2026-12-05 | F1103 |
| Rejected ad re-review time, target maximum | 48 hours | Rejected ads submitted for review in Business Support Home | 2026-11-30 | F1104 |
| Rejected products selected per review request, maximum | 100 products | Commerce Manager policy review requests | 2026-11-30 | F1105 |
| Review time for social issues, elections or politics ads, maximum | 72 hours | Ads about social issues, elections or politics | 2026-12-05 | F1106 |
| SEC Form 10-K, 10-Q, or 8-K filing age, maximum | 1 year | Submitted financial verification filings | 2026-12-05 | F1107 |
| Share ownership threshold requiring proof of identity, minimum | 10% | Beneficial owners | 2026-12-05 | F1108 |
| Shop review duration, maximum | 28 days | Shops with IN_REVIEW status | 2026-12-05 | F1109 |
| Shortened ID storage retention period | 30 days | Identity settings ID storage | 2026-12-05 | F1110 |
| Submitted documents review time, maximum | 48 hours | Document review submissions | 2026-12-05 | F1111 |
| Target audience age for call ads, minimum | 18 years | Call ads | 2026-11-30 | F1112 |
| Target audience age for Instagram Direct ads, minimum | 18 years | Ads that click to Instagram Direct | 2026-11-30 | F1113 |
| Target audience age, minimum | 18 years | Sexual/reproductive health, family planning, weight-loss and cosmetic procedure ads | 2026-12-05 | F1114–F1122 |
| Target decision time for rejected ad review requests | 48 hours | Review requests for rejected ads, ad sets or campaigns | 2026-11-30 | F1123 |
| Time to categorise data sources, maximum | 60 days | Data sources in Events Manager | 2026-11-30 | F1124 |
| Typical ad review time, maximum | 24 hours | Ad review before ads run or after edits | 2026-11-30 | F1125, F1126 |
| Typical applicant decision notification time, maximum | 48 business hours | Applicants | 2026-12-05 | F1127 |
| Typical Instagram authorisation review time, maximum | 72 hours | Instagram authorisation requests | 2026-12-05 | F1128 |
| Verification decision time, maximum | 14 working days | Account or business verification submissions | 2026-12-05 | F1129 |
| Violating or suspicious domain ad block duration | 60 days | Domains blocked from ads for violating or suspicious activity | 2026-12-05 | F1130, F1131 |
| WhatsApp user age, minimum | 13 years | WhatsApp Terms of Service (older in some countries) | 2026-11-30 | F1132 |

Sources: F1061–F1132, F1306

## Accounts, access and API limits

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| Account spending limit changes per day, maximum | 10 times per day | Ad accounts (Marketing API rate limiting) | 2026-12-18 | F1283 |
| Ad accounts one person can manage, maximum | 25 ad accounts | Ad accounts | 2026-12-18 | F1133, F1134, F1290 |
| Ad limit tier upgrade processing time | two to three days | Pages reaching qualifying spend in one calendar month | 2026-11-30 | F1135 |
| Ad preview iframe validity duration | 24 hours | Marketing API ad preview generation | 2026-12-04 | F1136, F1137 |
| Ad set budget changes per hour, maximum | 4 times per hour | Each ad set; past the limit the budget change is blocked for an hour (Marketing API rate limiting) | 2026-12-18 | F1284 |
| Ad set name length, maximum | 400 characters | Creating an ad set (Marketing API) | 2026-12-18 | F1299 |
| Ad sets per ad account, maximum | 10,000 ad sets | Managed ad accounts with an assigned Meta account manager (the Marketing API references give the same figures for "bulk ad accounts"; the link between the two names is our reading [I]) | 2026-12-18 | F1138, F1287, F1293 |
| Ad sets per ad account, maximum | 5,000 ad sets | Regular ad accounts (active and inactive; the ad set reference says non-deleted). **Pages disagree**; this figure: Help Centre and the Marketing API ad set reference. Meta does not say whether the pages count the same objects or why the numbers differ | 2026-12-18 | F1139, F1287, F1293 |
| Ad sets per ad account, maximum | 6,000 ad sets | Regular ad accounts, non-archived non-deleted (Marketing API ad account reference). **Pages disagree**; this figure: Marketing API ad account reference. Meta does not say whether the pages count the same objects or why the numbers differ | 2026-12-18 | F1287 |
| Admin system users per app, maximum | 1 admin system user | Commerce Platform apps with Development, Basic, or Standard access level | 2026-12-04 | F1140 |
| Ads per ad account, maximum | 50,000 ads | Managed ad accounts with an assigned Meta account manager (the Marketing API references give the same figures for "bulk ad accounts"; the link between the two names is our reading [I]) | 2026-12-18 | F1138, F1287, F1292 |
| Ads per ad account, maximum | 5,000 ads | Regular ad accounts (active and inactive; the ad reference says non-deleted). **Pages disagree**; this figure: Help Centre and the Marketing API ad reference. Meta does not say whether the pages count the same objects or why the numbers differ | 2026-12-18 | F1139, F1287, F1292 |
| Ads per ad account, maximum | 6,000 ads | Regular ad accounts, non-archived non-deleted (Marketing API ad account reference). **Pages disagree**; this figure: Marketing API ad account reference. Meta does not say whether the pages count the same objects or why the numbers differ | 2026-12-18 | F1287 |
| Ads per ad creation batch, recommended maximum | 10 ads | Marketing API ad creation batches | 2026-12-04 | F1141 |
| Ads per ad set for Advantage+ sales migration, maximum | 50 ads | Legacy Advantage+ shopping campaigns migrating to Advantage+ sales | 2026-11-30 | F1142–F1145 |
| Ads per ad set, maximum | 50 ads | Regular and managed ad accounts | 2026-12-18 | F1138, F1139, F1292, F1293 |
| Ads per campaign before deleting inactive ads is recommended | 200 ads | Campaigns in Ads Manager | 2026-12-05 | F1146 |
| Ads running or in review per Page, maximum | 250 ads | Pages spending under USD 100K in highest-spending calendar month | 2026-11-30 | F1135 |
| Ads running or in review per Page, maximum | 1,000 ads | Pages spending USD 100K to under 1M in their highest-spending calendar month | 2026-11-30 | F1135 |
| Ads running or in review per Page, maximum | 20,000 ads | Pages spending USD 10M or more in highest-spending calendar month | 2026-11-30 | F1135 |
| Ads running or in review per Page, maximum | 5,000 ads | Pages spending USD 1M to under 10M in their highest-spending calendar month | 2026-11-30 | F1135 |
| Agent event description length, maximum | 1024 characters | Meta Business Agent event endpoint | 2026-12-05 | F1147 |
| Agent event payload length, maximum | 4096 characters | Meta Business Agent event endpoint | 2026-12-05 | F1148 |
| Agent event type length, maximum | 256 characters | Meta Business Agent event endpoint | 2026-12-05 | F1149 |
| Agent instruction title length, maximum | 64 characters | Meta Business Agent Platform | 2026-12-05 | F1150, F1151 |
| Agent skill body length, maximum | 20000 characters | Meta Business Agent skill instructions | 2026-12-05 | F1152 |
| Agent skill description length, maximum | 1024 characters | Meta Business Agent skill instructions | 2026-12-05 | F1153 |
| Agent skill title length, maximum | 64 characters | Meta Business Agent skill instructions | 2026-12-05 | F1154 |
| Agent Test API rate limit per app, maximum | 10,000 requests per hour | Meta Business Agent Test API | 2026-12-05 | F1155, F1156 |
| Agent Test API rate limit per entity_id, maximum | 500 requests per hour | Meta Business Agent Test API | 2026-12-05 | F1155, F1156 |
| Allowlisted accounts per Instagram account, maximum | 20 accounts | Meta Business Agent Instagram allowlist | 2026-12-05 | F1157 |
| Allowlisted consumers per WhatsApp business number, maximum | 20 consumers | Meta Business Agent WhatsApp allowlist | 2026-12-05 | F1157 |
| API error rate for advanced access, maximum | 10% | Marketing API Full Access, over 15 days (stated in the older wording) | 2026-12-04 | F1158 |
| App and Business Portfolio creation rate, maximum | 15 calls per day | Meta DevTools MCP (each action limited separately) | 2026-12-05 | F1159 |
| Archived ad objects per app, maximum | 5000 objects | Marketing API apps | 2026-12-04 | F1160 |
| Archived ad sets per ad account, maximum | 100,000 ad sets | Ad accounts | 2026-12-18 | F1161, F1288 |
| Archived ads per ad account, maximum | 100,000 ads | Ad accounts | 2026-12-18 | F1161, F1162, F1288, F1292 |
| Archived campaigns per ad account, maximum | 100,000 campaigns | Ad accounts | 2026-12-18 | F1161, F1162, F1288 |
| Async job throttle for enabled breakdowns, maximum | min(10, number of ad groups) requests per 24 hours | Ads Insights async jobs for enabled breakdowns (from 2026-08-06) | 2026-11-30 | F1163 |
| Async reach queries for older data, maximum | 10 requests per ad account per day | Ads Insights async jobs with breakdowns older than 13 months | 2026-12-18 | F682, F1330 |
| Automated rules per ad account, maximum | 250 rules | Ad accounts (counting active and inactive rules) | 2026-11-30 | F1164 |
| Boost existing post range header pagination, default | 0-10000 posts | Partnership ads boost existing Facebook post API | 2026-12-04 | F1165 |
| Branded content posts per request, maximum | 5000 posts | Branded content permissions API | 2026-12-04 | F1166 |
| Budget reads and replacements rate, maximum | 1,000 requests per hour | Meta Business Agent Platform per app and entity_id pair (each limited separately) | 2026-12-05 | F1167 |
| Campaigns per ad account, maximum | 10,000 campaigns | Managed ad accounts with an assigned Meta account manager (the Marketing API references give the same figures for "bulk ad accounts"; the link between the two names is our reading [I]) | 2026-12-18 | F1138, F1287 |
| Campaigns per ad account, maximum | 5,000 campaigns | Regular ad accounts (active and inactive). **Pages disagree**; this figure: Help Centre. Meta does not say whether the pages count the same objects or why the numbers differ | 2026-12-18 | F1139, F1287 |
| Campaigns per ad account, maximum | 6,000 campaigns | Regular ad accounts, non-archived non-deleted (Marketing API ad account reference). **Pages disagree**; this figure: Marketing API ad account reference. Meta does not say whether the pages count the same objects or why the numbers differ | 2026-12-18 | F1287 |
| Catalog Batch API calls per hour, maximum | 100 calls/hour | Catalog Batch API | 2026-12-04 | F832 |
| Child ads per asynchronous copy call, maximum | 51 ads | Campaign and ad set copies with deep_copy (Marketing API) | 2026-12-18 | F1296, F1298 |
| Child ads per synchronous copy call, maximum | 3 ads | Campaign and ad set copies with deep_copy (Marketing API) | 2026-12-18 | F1296, F1298 |
| Conditions in webhook filters parameter, maximum | 20 conditions | Ads webhooks subscriptions | 2026-12-04 | F1168 |
| Connector error log retention period | 7 days | Meta Business Agent connector error logs | 2026-12-04 | F1169 |
| Connector log entries returned, default | 100 entries | Meta Business Agent connectors API | 2026-12-04 | F1170 |
| Connector log entries returned, range | 1 to 1000 entries | Meta Business Agent connectors API | 2026-12-04 | F1170 |
| Connector log lookback and range, maximum | 7 days | Meta Business Agent Platform connector logs | 2026-12-05 | F1171, F1172 |
| Connector log query span, maximum | 7 days | Meta Business Agent connector log queries | 2026-12-04 | F1173 |
| Connector log query window, default | 24 hours | Meta Business Agent Platform connector logs | 2026-12-05 | F1171 |
| Connector log start_time lookback, default | 24 hours | Meta Business Agent connectors API | 2026-12-04 | F1174 |
| Connector log start_time lookback, maximum | 7 days | Meta Business Agent connectors API | 2026-12-04 | F1174 |
| Connector tool call timeout | 30 seconds | Meta Business Agent Platform connector tool calls | 2026-12-05 | F1175–F1178 |
| Consumer login inactivity expiry, recommended range | 15 to 30 minutes | Meta Business Agent consumer login flows | 2026-12-05 | F1179 |
| Content Discovery API default page size | 25 items | Content Discovery API | 2026-11-30 | F1180 |
| Content Discovery API page size (limit), range | 1 to 50 items | Content Discovery API (default 25) | 2026-12-04 | F1180, F1181 |
| Content Discovery lookup items per request, maximum | 50 items | Content Discovery API lookup by content_ids, permalinks, or ad_codes | 2026-11-30 | F1180 |
| Content IDs per request, maximum | 50 IDs | Content Discovery API content_ids parameter | 2026-12-04 | F1182 |
| Content objects per Passback API request, maximum | 10,000 objects | Brand safety Passback API | 2026-12-04 | F1183, F1184 |
| Conversation turns page size (limit), default | 25 results | Meta Business Agent conversation turns API | 2026-12-04 | F1185 |
| Conversation turns page size (limit), maximum | 5000 results | Meta Business Agent conversation turns API | 2026-12-04 | F1185 |
| Custom automated rule schedule increment | 30 minutes | Schedule-based ad rules with CUSTOM or SEMI_HOURLY schedules | 2026-11-30 | F1186, F1187 |
| Daily delivery time needed for estimated_budget_spending_percentage filter, minimum | 10 hours | Schedule-based ad rules using estimated_budget_spending_percentage | 2026-11-30 | F1188 |
| Default cluster scale limit on AWS App Runner and GCP GKE | 100 requests per second | Server event cluster on AWS App Runner and GCP GKE | 2026-11-30 | F1189 |
| Default cluster scale limit on AWS EKS | 1,000 requests per second | Server event cluster on AWS EKS | 2026-11-30 | F1189 |
| Default items returned by Ads CLI campaign, ad set and ad lists | 10 items | Ads CLI campaign, adset and ad list commands | 2026-12-04 | F1190–F1192 |
| Default items returned by Ads CLI list commands | 25 items | Ads CLI page, adaccount, dataset, catalog and study list commands | 2026-12-04 | F1193–F1197 |
| Detailed Targeting Suggestions API limit, default | 30 results | Detailed Targeting Suggestions API | 2026-11-30 | F234 |
| Detailed Targeting Suggestions API limit, maximum | 45 results | Detailed Targeting Suggestions API | 2026-11-30 | F234 |
| Dynamic creative ads per ad account, maximum | 1,000 ads | Regular and managed ad accounts | 2026-11-30 | F1138, F1139 |
| Edits per object, default limit | one edit per object every 30 seconds | Marketing API concurrent requests rate limiting; retry at least 30 seconds apart | 2026-12-18 | F1278 |
| entity_id integer value, minimum | 1 | Meta Business Agent Usage Insights API | 2026-12-04 | F1198 |
| Error rate for Full Access qualification, maximum | 10% | Marketing API Full Access qualification; from the CRM partner page permission table that still shows the replaced 1,500 calls (see Replaced figures). **Pages disagree**; this figure: Conversions API CRM partner page | 2026-12-18 | F1199, F1285 |
| Error rate for Full Access qualification, maximum | 15% | Marketing API Full Access: error rate for the last 500 calls (Marketing API rate limiting). **Pages disagree**; this figure: Marketing API rate limiting page | 2026-12-18 | F1285 |
| Failure patterns returned (top_n), default | 10 patterns | Meta Business Agent connectors API when summary_only is true | 2026-12-04 | F1200 |
| Failure patterns returned (top_n), range | 1 to 50 patterns | Meta Business Agent connectors API when summary_only is true | 2026-12-04 | F1200 |
| Idempotency key expiry | 7 days | Marketing API idempotent create requests | 2026-12-05 | F1201, F1202 |
| Idempotency key length, allowed range | 1 to 128 characters | Marketing API idempotent create requests | 2026-12-05 | F1203 |
| Images per ad account, maximum | Unlimited | Ad accounts (Marketing API ad account reference) | 2026-12-18 | F1289 |
| Initial ad account creation limit before confirmed payment | 1 ad account | New businesses before first confirmed payment | 2026-11-30 | F1134 |
| Items per partnership ad list, maximum | 50 items | Partnership Ads Hub manual lists (Content Lists API) | 2026-12-04 | F1204, F1205 |
| Label objects per Content object, maximum | 50 objects | Brand safety Passback API | 2026-12-04 | F1206 |
| Latitude parameter, allowed range | -90 to 90 | search_vehicles tool in Meta Business Agent Platform | 2026-12-05 | F1207 |
| Lead retrieval bulk read rate limit per 24 hours | 200 x 24 x leads in past 90 days calls | Lead ads API retrieval per Page | 2026-12-04 | F1208, F1209 |
| limit parameter, recommended maximum | 5 | search_vehicles tool in Meta Business Agent Platform | 2026-12-05 | F1210 |
| Live testing allow list capacity, maximum | 20 phone numbers | Meta Business Agent Platform per WhatsApp Business phone number | 2026-12-05 | F1211 |
| Longitude parameter, allowed range | -180 to 180 | search_vehicles tool in Meta Business Agent Platform | 2026-12-05 | F1212 |
| Lookback window for Full Access API call threshold | 15 days | Conversions API CRM for platforms | 2026-12-04 | F1158, F1213 |
| Marketing API calls for Full Access qualification, minimum | 500 calls | Marketing API Full Access: calls in the past 15 days | 2026-12-18 | F1158, F1199, F1213–F1216, F1285 |
| Marketing API versioned change window | 90 days | Marketing API changes | 2026-12-04 | F1217 |
| Math expression nesting depth, maximum | 4 levels | Meta Business Agent connector tools | 2026-12-05 | F1218 |
| Milestone app-event and conversion count fields, minimum | 1 | Ads webhooks subscriptions | 2026-12-04 | F1219, F1220 |
| Objects in category_risk_level_impression_counts, maximum | 65 objects | Brand safety Passback API | 2026-12-04 | F1221 |
| Opportunity score scale | 0 to 100 points | Opportunity score per ad account | 2026-12-05 | F1222–F1228 |
| Pagination offset parameter, minimum | 0 | Partnership ads and branded content permissions APIs | 2026-12-04 | F1229, F1230 |
| Partner catalogue share link expiry | 30 days | Commerce Manager single-use partner links | 2026-11-30 | F1231 |
| Partner-publisher list API rate limit | 2.4K calls per hour | All partner-publisher list API endpoints (shared) | 2026-12-04 | F1232 |
| Partner-publisher list default page size | 25 items | Partner-publisher list API | 2026-12-04 | F1233 |
| Partner-publisher list page size, maximum | 5000 items | Partner-publisher list API | 2026-12-04 | F1233 |
| Partnership ad permissions per request, maximum | 1,000 items | Partnership ads account-level permissioning API | 2026-12-04 | F1234–F1236 |
| Pending deletion window before permanent deletion | 24 hours | Business portfolio deletion in Meta Business Suite | 2026-11-30 | F1237 |
| People assigned to an ad account, maximum | 25 people | Ad accounts | 2026-12-18 | F1134, F1238, F1290 |
| phone_number_id integer value, minimum | 1 | Meta Business Agent thread control Cloud API | 2026-12-05 | F1239 |
| Populated entries required for API key upsert, minimum | 1 entry | Meta Business Agent connectors API key upsert | 2026-12-04 | F1240 |
| Portfolio age threshold for automatic two-factor authentication requirement | 90 days | Business portfolios | 2026-12-05 | F1241, F1242 |
| Rate limit ads_insights business use case, Development tier | 600 + 400 * active ads - 0.001 * user errors | Per ad account in a one-hour time period (Marketing API rate limiting; the Graph API rate limiting page names the tiers Standard and Advanced access) | 2026-12-18 | F1281, F1334 |
| Rate limit ads_insights business use case, Full access | 190000 + 400 * active ads - 0.001 * user errors | Per ad account in a one-hour time period (Marketing API rate limiting; the Graph API rate limiting page names the tiers Standard and Advanced access) | 2026-12-18 | F1281, F1334 |
| Rate limit ads_management business use case, Development tier | 300 + 40 * active ads | Per ad account in a one-hour time period (Marketing API rate limiting; the Graph API rate limiting page names the tiers Standard and Advanced access) | 2026-12-18 | F1279, F1334 |
| Rate limit ads_management business use case, Full access | 100000 + 40 * active ads | Per ad account in a one-hour time period (Marketing API rate limiting; the Graph API rate limiting page names the tiers Standard and Advanced access) | 2026-12-18 | F1279, F1334 |
| Rate limit Catalog Batch business use case | 200 + 200 * log2(unique users) | One-hour time period (Marketing API rate limiting; the Graph API rate limiting page names the tiers Standard and Advanced access) | 2026-12-18 | F1282 |
| Rate limit Catalog Management business use case | 20000 + 20000 * log2(unique users) | One-hour time period (Marketing API rate limiting; the Graph API rate limiting page names the tiers Standard and Advanced access) | 2026-12-18 | F1282 |
| Rate limit custom_audience business use case, maximum | 700000 | Per ad account in a one-hour time period (Marketing API rate limiting; the Graph API rate limiting page names the tiers Standard and Advanced access) | 2026-12-18 | F1280, F1334 |
| Rate limit custom_audience business use case, minimum, Development tier | 5000 + 40 * active custom audiences | Per ad account in a one-hour time period (Marketing API rate limiting; the Graph API rate limiting page names the tiers Standard and Advanced access) | 2026-12-18 | F1280, F1334 |
| Rate limit custom_audience business use case, minimum, Full access | 190000 + 40 * active custom audiences | Per ad account in a one-hour time period (Marketing API rate limiting; the Graph API rate limiting page names the tiers Standard and Advanced access) | 2026-12-18 | F1280, F1334 |
| Rate limit per app and business, maximum | 1,000 requests per hour | Most Meta Business Agent Platform endpoints (per app and entity_id pair) | 2026-12-05 | F1243–F1255 |
| Rate limit per operation per app and phone number, maximum | 1,000 requests per hour | Meta Business Agent configuration version endpoints | 2026-12-05 | F1256 |
| Rate limit score cost of a read call | 1 point | Ad account level API limits (Marketing API rate limiting) | 2026-12-18 | F1276 |
| Rate limit score cost of a write call | 3 points | Ad account level API limits (Marketing API rate limiting) | 2026-12-18 | F1276 |
| Rate limit score decay time | 300 seconds | Ad account level API limits, Development and Full access tiers (Marketing API rate limiting) | 2026-12-18 | F1274, F1275 |
| Rate limit score, maximum, Development tier | 60 | Ad account level API limits; an app at the maximum is blocked for 300 seconds (Marketing API rate limiting) | 2026-12-18 | F1274 |
| Rate limit score, maximum, Full access tier | 9000 | Ad account level API limits; an app at the maximum is blocked for 60 seconds (Marketing API rate limiting) | 2026-12-18 | F1275 |
| Reach estimate requests per batched request, maximum | 50 requests | Marketing API batched requests | 2026-12-04 | F1141, F1257 |
| Requests per Batch API call, maximum | 1000 requests | Marketing API async requests page, Batch API section. The same page gives 50 requests per batched request under a separate Batch requests heading; Meta does not say whether the two are the same mechanism | 2026-12-18 | F1258, F1286, F1333 |
| Requests per batched request, maximum | 50 requests | Marketing API async requests page, Batch requests section; ad creation batches should include 10 or fewer ads | 2026-12-18 | F1333 |
| Requests per Graph API batch, maximum | 50 requests | Graph API batch requests page | 2026-12-18 | F1286 |
| Requests per second per app and ad account, maximum | 100 requests per second | Marketing API ad account level QPS rate limit | 2026-12-18 | F1277 |
| Risk labels per content object, maximum | 50 labels | Brand safety Passback API | 2026-11-30 | F1183 |
| STATS_MILESTONE trigger value for clicks, minimum | 10 clicks | API STATS_MILESTONE trigger rules (clicks, unique_clicks) | 2026-11-30 | F1259 |
| STATS_MILESTONE trigger value for impressions and reach, minimum | 1000 | API STATS_MILESTONE trigger rules (impressions, unique_impressions, reach) | 2026-11-30 | F1259 |
| STATS_MILESTONE trigger value for other supported fields, minimum | 1 | API STATS_MILESTONE trigger rules (other supported fields) | 2026-11-30 | F1259 |
| STATS_MILESTONE trigger value for results, minimum | 5 results | API STATS_MILESTONE trigger rules (results) | 2026-11-30 | F1259 |
| STATS_MILESTONE trigger value for spend, minimum | 1000 cents | API STATS_MILESTONE trigger rules (spent) | 2026-11-30 | F1259 |
| Steps in a transformation spec, maximum | 5 steps | Meta Business Agent connector tools | 2026-12-05 | F1260 |
| Summary email lookback window for schedule rules | 24 hours | Schedule-based ad rules with user_ids | 2026-11-30 | F1261 |
| System users per app, maximum | 3 system users | Commerce Platform apps with Basic access level | 2026-12-04 | F1140 |
| System users per app, maximum | 1 system user | Commerce Platform apps with Development access level | 2026-12-04 | F1140 |
| System users per app, maximum | 10 system users | Commerce Platform apps with Standard access level | 2026-12-04 | F1140 |
| Take action metadata length, maximum | 2000 characters | Meta Business Agent Platform | 2026-12-05 | F1262 |
| Target initial support response time | 24 hours | Meta Business Agent support on business days | 2026-12-05 | F1263 |
| Targeting search results per request, default maximum | 8 results | Targeting search API | 2026-12-04 | F1264 |
| Time for account control changes to apply, maximum | 48 hours | Ad account controls | 2026-11-30 | F1265 |
| Time for account control changes to apply, maximum | 48 hours | Existing campaigns when account controls are updated | 2026-11-30 | F1266 |
| Time for an ad edit to take effect, longest stated | 8 hours | Ads in 'Processing' status (usually a few minutes) | 2026-11-30 | F1267 |
| Trigger-based rule Insights evaluation latency (p99) | 7.5 minutes | API trigger-based automated rules | 2026-11-30 | F1268 |
| Uploaded knowledge file size, maximum | 100000000 bytes | Meta Business Agent knowledge-file uploads | 2026-12-05 | F1269 |
| User IDs checked per request, maximum | 100 user IDs | Branded content tag approval API | 2026-11-30 | F1270 |
| User IDs per approval-list check request, maximum | 100 user IDs | Partnership ads post-level permissioning API | 2026-12-04 | F1271 |
| Voice call icon rollout percentage, default | 100% | Meta Business Agent settings (voice.rollout_percentage) | 2026-12-05 | F1272 |
| Voice call icon rollout percentage, range | 0 to 100% | Meta Business Agent settings (voice.rollout_percentage) | 2026-12-05 | F1272 |

Sources: F234, F682, F832, F1133–F1272, F1274–F1290, F1292, F1293, F1296, F1298, F1299, F1330, F1333, F1334

## Replaced figures

Older figures that some Meta pages still show. Do not use them.

| Old figure | Current figure | What happened | Source |
|---|---|---|---|
| 25% above the daily budget on one day | 75% | Changed on 2025-10-08; a developer page still says 25% | F87, F1273 |
| 1,500 calls in 15 days for Marketing API Full Access | 500 calls | Lowered; a permission table still says 1,500 | F1214, F1199 |

Sources: F87, F1199, F1214, F1273
