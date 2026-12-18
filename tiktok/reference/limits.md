# TikTok Ads limits and rules reference

Verified on: 2026-12-05 to 2026-12-18 · Tags: see [README](../README.md#evidence-tags)

The numbers TikTok sets, in one place: minimums, maximums, thresholds, file and text specs, time windows, account limits and policy limits, one row each. Use this page to look a figure up, and the numbered modules to understand what it does.

## How to read it

- Every row is `[M]`: it comes from TikTok's own Help Center pages and developer documentation.
- Rows whose **Applies to** starts with "Business API:" were added from TikTok's Business API developer documentation (read on 2026-12-18). Older rows that cite developer-documentation facts do not carry that label.
- Short words used in the new rows: QPS, QPM and QPD are queries per second, per minute and per day; SPU is a product ID in TikTok Shop; SKAN is Apple's privacy-safe install attribution (SKAdNetwork); Pangle is TikTok's ad network for apps outside TikTok; an allowlist is a feature TikTok switches on for approved accounts only.
- **Value** is as the source writes it. A "recommended" value is advice, not a hard limit.
- **Checked** is the day the page was read.
- **Source** numbers belong to this page. To see a fact and its address: `python3 research-kit/tools/kb_query.py --facts tiktok/research/facts.jsonl --cite limits F1`
- **Pages disagree** means two current TikTok pages give different figures. Both are kept; check the screen or tool you are using. **Similar rows give different figures** means two rows with near-identical names and scopes show different figures; they may be one limit stated two ways or two different cases, so read the pages. **One page gives two figures** means the figures come from the same help page (often different cases that the short row cannot separate); read the page.
- Where two figures differ, the row does not say which is newer: the facts hold the day a page was read, not the day it was written.

## What it does not do

- It holds only limits that a recorded fact states with a number, or with a fixed list such as accepted file types. Rules without a number, such as what may not be advertised, are in [13 — Policy, privacy and account health](../13-policy-privacy.md).
- It changes no module text. Where a module and this page differ, check the fact behind the row and TikTok's current page.
- A language model (Claude, in small batches) sorted the facts into rows, and a script then checked that every value appears in a fact the row cites. A script cannot check wording, so before a decision that costs money, read the fact and TikTok's current page.
- It may miss limits. The page also leaves out limits written without a number. Limits on TikTok developer pages not yet read (for example the rate limits of most endpoints, and the many request-parameter limits on the API reference pages) are not in it.
- TikTok changes these often.

## Contents

| Section | Rows |
|---|---|
| [Learning period and start-up thresholds](#learning-period-and-start-up-thresholds) | 64 |
| [Budget, spend and billing](#budget-spend-and-billing) | 516 |
| [Bidding and delivery](#bidding-and-delivery) | 203 |
| [Audiences and targeting](#audiences-and-targeting) | 134 |
| [Creative, formats and text](#creative-formats-and-text) | 481 |
| [Measurement, conversions and tests](#measurement-conversions-and-tests) | 246 |
| [Catalog, shop and commerce](#catalog-shop-and-commerce) | 231 |
| [Leads, calls and messaging](#leads-calls-and-messaging) | 47 |
| [App campaigns](#app-campaigns) | 35 |
| [Policy and review](#policy-and-review) | 213 |
| [Accounts, access and API limits](#accounts-access-and-api-limits) | 170 |

## Learning period and start-up thresholds

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| Ad spend recorded every day before starting, minimum | 9 days | Custom Event Optimization; spend from any campaign in the account counts | 2026-12-05 | F1, F2 |
| Attributed custom events required, minimum | 10 events | Custom Event Optimization, selected custom event | 2026-12-05 | F3 |
| Attribution window for custom event count | 9 days | Custom Event Optimization, selected custom event | 2026-12-05 | F3 |
| Budget or bid increase per adjustment, recommended maximum | 20% | Budget and bid changes; TikTok pages give different caps. **Pages disagree**; this figure: TikTok page `best-practices-for-gross-revenue-optimization-for-tiktok-shop-ads, best-practices-value-based-optimization-for-tiktok-mini-games-ads, tiktok-works-does-attention-on-tiktok-translate-to-business-impact` | 2026-12-05 | F4–F6 |
| Budget or bid increase per adjustment, recommended maximum | 30% | Budget and bid changes; TikTok pages give different caps. **Pages disagree**; this figure: TikTok page `best-practices-for-max-delivery-optimization, best-practices-for-video-shopping-ads-with-tiktok-shop, budget, campaign-budget-optimization, considerations-for-product-shopping-ads` | 2026-12-05 | F7–F11 |
| Budget or bid increase per adjustment, recommended maximum | 40% | Budget and bid changes; TikTok pages give different caps. **Pages disagree**; this figure: TikTok page `budget` | 2026-12-05 | F12 |
| Budget or bid increase per adjustment, recommended maximum | 50% | Budget and bid changes; TikTok pages give different caps. **Pages disagree**; this figure: TikTok page `available-bid-strategies-for-app-event-optimization, best-practices-for-smart-lead-generation-campaigns` | 2026-12-05 | F13, F14 |
| Campaign adjustment limit during first days of SKAN campaign | 7 days | SKAN deep conversion campaigns with Pangle placement | 2026-12-05 | F15 |
| Campaign budget multiple of average CPA to exit learning | 40 times average CPA | Live shopping ads campaigns | 2026-12-05 | F16 |
| Campaign conversions to wait after each adjustment | 20 conversions | Web Value-Based Optimization campaigns | 2026-12-05 | F17 |
| Campaign results for stable CBO performance, deeper funnel | 20 campaign results | New CBO campaigns with deeper funnel objectives | 2026-12-05 | F18 |
| Campaign results for stable CBO performance, Installs | 50 campaign results | New CBO campaigns with Installs objective | 2026-12-05 | F18 |
| Conversions before CPA becomes stable | 50 conversions | High-CPA campaigns after the learning phase | 2026-12-05 | F19 |
| Conversions needed in first week to pass learning phase, over | 20 conversions | Search Ads web conversion campaigns | 2026-12-05 | F20 |
| Conversions needed to pass learning phase, budget guidance | 10 conversions | Budget sized to pass learning phase in auction ad performance | 2026-12-05 | F21 |
| Conversions per ad group per week, minimum for learning | 50 conversions per week | Automotive Ads; fewer than this misses the Learning Phase requirement | 2026-12-05 | F22 |
| Conversions per day per ad group, recommended minimum | 10 conversions per day | Automotive Ads; also when moving to lower-funnel events | 2026-12-05 | F23, F24 |
| Conversions per TikTok Shop to exit learning phase | 40 conversions | Live shopping ads, approximate conversions per TikTok Shop | 2026-12-05 | F25 |
| Conversions target for flights under 7 days | 25 conversions | Promotion campaigns with flights shorter than 7 days | 2026-12-05 | F26 |
| Conversions that show the learning phase is passed | 50 conversions | Value-Based Optimization app ad groups | 2026-12-05 | F27 |
| Conversions to aim for in first learning week | 20 conversions | Search Ads campaigns, first week of learning phase; aim for over this number | 2026-12-05 | F28 |
| Conversions to pass Smart Performance learning phase | 50 conversions | Smart Performance Campaigns, no adjustments during learning | 2026-12-05 | F29 |
| Conversions to reach before judging auction ad underperformance | 50 conversions | Auction ads, within the full 7-day allowance | 2026-12-05 | F30 |
| Conversions to wait after CBO adjustment, deeper funnel | 20 conversions | CBO campaigns after each adjustment, deeper funnel objectives | 2026-12-05 | F31 |
| Conversions to wait after CBO adjustment, Installs | 50 conversions | CBO campaigns after each adjustment, Installs objective | 2026-12-05 | F31 |
| CPA or ROAS multiple that signals campaign fatigue | 2 times campaign CPA | Smart+ App campaigns; ROAS 2 times lower also signals fatigue | 2026-12-05 | F32 |
| Days after editing before expecting performance improvement | 3 days | Smart+ App campaigns | 2026-12-05 | F33 |
| Days allowed before judging auction ad underperformance | 7 days | Auction ads; full days allowed to reach conversions | 2026-12-05 | F30 |
| Days of falling CTR or CVR that signal fatigue | 2 days | Smart+ App campaigns | 2026-12-05 | F34 |
| Days to wait after each adjustment, alternative to conversions | 1 day | Web Value-Based Optimization campaigns | 2026-12-05 | F17 |
| Days until strong performance indicators appear | 7 days | Web Value-Based Optimization campaigns | 2026-12-05 | F35 |
| Days with no adjustments at start of GRO campaign | 3 days | Gross Revenue Optimization campaigns | 2026-12-05 | F36 |
| Days without changes to bids, audiences or creatives | 7 days | Streaming ads, first days of delivery | 2026-12-05 | F37 |
| Days without edits to bid, audience or creative | 7 days | Smart+ Web campaigns; edits in first 7 days may affect learning | 2026-12-05 | F38, F39 |
| Days without significant edits in learning phase | 7 days | Smart lead generation campaigns; no bid, audience or creative edits in first 7 days | 2026-12-05 | F40, F41 |
| Highest Value D7 campaign run for apps with no recent spend | 7 days | App with no recent spend, first campaign | 2026-12-05 | F42 |
| Installs per day needed to meet SKAN privacy threshold | 90 installs per day | Campaigns needing SKAN privacy threshold for in-app event postbacks (more than 90) | 2026-12-05 | F43 |
| Learning days budgeted before judging Day 7 ROAS | 14 days | Value-Based Optimization app campaigns using Day 7 ROAS | 2026-12-05 | F44 |
| Learning phase conversion events, upper figure | 50 conversion events | Smart+ App campaigns | 2026-12-05 | F45 |
| Learning phase length, minimum | 7 days | Smart+ App campaigns | 2026-12-05 | F45, F46 |
| Learning phase length, minimum | 7 days | Value-Based Optimization app campaigns | 2026-12-05 | F47 |
| Bid change during Learning Phase, recommended maximum | 10% | App event optimization bid strategies | 2026-12-05 | F48 |
| Minimum run length for Video Shopping Ads | 7 days | Video Shopping Ads with TikTok Shop; use a daily budget | 2026-12-05 | F49 |
| Outperforming criterion: CPA comparison window | 7 days | Smart+ campaigns, CPA lower than 7-day average for the same location and optimisation event | 2026-12-05 | F50 |
| Outperforming criterion: minimum conversions | 10 conversions | Smart+ campaigns, conversions over the past 28 days | 2026-12-05 | F51 |
| Pause over this many hours sends campaign back to learning | 24 hours | Value-Based Optimization and GRO campaigns paused and restarted | 2026-12-05 | F52, F53 |
| Point where volatility usually starts to decline | 25 campaign results or 7 days | Learning phase of campaigns in general | 2026-12-05 | F54 |
| Protected period for promotion campaign settings | 7 days | Promotion campaigns: no pause, budget cut, bid cut or targeting change | 2026-12-05 | F55 |
| Purchases before evaluating Product Shopping Ads results | 10 to 20 purchases | Product Shopping Ads, evaluate results after this many purchases | 2026-12-05 | F56 |
| Recommended daily installs per iOS 14+ campaign, minimum | 90 installs per day | iOS 14+ app campaigns with in-app event optimization | 2026-12-05 | F57 |
| recommended Maximum Smart+ campaigns, given creative count | 30 Smart+ campaigns | Mini-games VBO campaigns when the account has 300 ad creatives | 2026-12-05 | F58 |
| recommended Minimum ads to pass learning phase | 3 ads | Value-based or purchase optimization ad groups following recommended daily spending | 2026-12-05 | F59 |
| Run length before judging, minimum | 7 days | Smart+ Web campaigns | 2026-12-05 | F60 |
| SDK signal lookback period, minimum | 90 days | Custom Event Optimization for app campaigns | 2026-12-05 | F61 |
| Search Ads learning phase length | 3 to 7 days | New TikTok Search Ads campaigns, calibration period | 2026-12-05 | F62 |
| Search Ads learning phase length | 5 days | Search Ads campaigns, learning phase | 2026-12-05 | F63 |
| SKAN events needed to unlock AEO, minimum | 1 SKAN event | AEO at the TikTok App ID level for iOS dedicated campaigns | 2026-12-05 | F64 |
| Stable period before moving to a lower funnel event | 14 days | Search Ads campaigns, after stable performance | 2026-12-05 | F65 |
| Underperformance comparison window | 7 days | Smart+ Playbook underperformance test, compared with last 7-day average | 2026-12-05 | F66 |
| Underperforming: conversions in past 7 days | 0 conversions | Smart+ campaigns or ad groups with higher CPA or lower ROAS than the 7-day average | 2026-12-05 | F66 |
| Valid SDK signals required, minimum | 1 signal | Custom Event Optimization for app campaigns | 2026-12-05 | F61 |
| VBO IAP unlock threshold, Purchase events, Automatic or non-Pangle-only placement | 30 unique Purchase events in any consecutive 7 days | Business API: Enable Value-Based Optimization pages (Manual and Smart+ campaigns); events with value attributed to TikTok or Global App Bundle placements | 2026-12-18 | F1997, F1999 |
| VBO IAP unlock threshold, Purchase events, Pangle-only placement | 50 unique Purchase events in the app's lifetime | Business API: Enable Value-Based Optimization pages (Manual and Smart+ campaigns); needs an allowlist first | 2026-12-18 | F1997, F1999 |
| Web VBO unlock threshold, attributed purchase events | 20 purchase events in any consecutive 7 days | Web value-based optimization on listed placements | 2026-12-18 | F67, F1998, F1999 |

Sources: F1–F67

## Budget, spend and billing

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| Account balance refund after account closure, maximum | 60 days | TikTok Ads Manager accounts being closed; refund to original payment method | 2026-12-05 | F68 |
| Account balance, minimum share of unspent budget | 10% | Total unspent budget of active ad groups, including daily budgets | 2026-12-05 | F69, F70 |
| Active ad groups per CBO campaign | 3 to 5 ad groups | Campaign budget optimization campaigns, unique active ad groups | 2026-12-05 | F71 |
| Ad account suspension during GMV Pay linking, maximum | 5-6 hours | Ad accounts managed by agencies, when agency confirms GMV Pay linking | 2026-12-05 | F72 |
| Ad creative subsidy rate | 100% | Creator content at scale; advertiser pays only for ad promotion | 2026-12-05 | F73 |
| Ad credit applied after spending threshold is met | 48 hours | Shopify promotional ad credit, applied to Ads Manager account | 2026-12-05 | F74 |
| Ad credit default effective period | 90 days | Ad credits, counted from the operation date | 2026-12-05 | F75 |
| Ad credit issuance after Trial Period, normal | 2 weeks | Website conversions campaign rebate; may take longer in special circumstances | 2026-12-05 | F76 |
| Ad credit rebate reporting window | 7 days | Website conversions campaign rebate; missing it waives the right to request Ad Credits | 2026-12-05 | F77 |
| Ad credit reward delivery after highest tier | 1-3 business days | Incentive program for new advertisers | 2026-12-05 | F78 |
| Ad credits added to account after trial ends, maximum | 2 weeks | Eligible ad credits from new advertiser trial campaigns | 2026-12-05 | F79 |
| Ad group daily budget, multiple of target CPA | 10 times target CPA | Ad group daily budget (target CPA times 10 conversions) | 2026-12-05 | F80 |
| Ad group daily budget, recommended minimum multiple of bid | 20 times bid | Auction ad groups at ad group level | 2026-12-05 | F81 |
| Ad group lifetime budget, recommended minimum multiple of bid times campaign duration | 20 times bid per campaign day | Auction ad groups at ad group level | 2026-12-05 | F82 |
| Add balance option appearance delay, maximum | 1 hour | Add balance option after Billing Sharing activation | 2026-12-05 | F83 |
| Advertiser 30-day spend needed for Dreamina Seedance access and credits, minimum | 5,000 USD | Symphony: linked advertiser ID spend in the past 30 days; direct advertisers too | 2026-12-05 | F84–F87 |
| Advertiser refund if cancelled after content submitted, not approved | 50% of total fee | TikTok One creator Projects, cancelled after submission | 2026-12-05 | F88 |
| Advertiser refund if cancelled before content submitted | 90% refund | TikTok One creator Projects, cancelled after order agreed | 2026-12-05 | F89 |
| Advertiser response window for creator cancellation | 7 days | TikTok One cancellation requests; auto-processed if advertiser does not respond | 2026-12-05 | F90, F91 |
| Amex offer minimum ad spend | 50 USD | Redeeming the Amex offer, excluding taxes and fees | 2026-12-05 | F92 |
| Amex offer spend window after Offer Details email | 28 calendar days | Amex offer spend requirement | 2026-12-05 | F93 |
| Amex promotional credit appearance time | 1-2 days | Amex coupon, after the spend threshold is met | 2026-12-05 | F94 |
| Amex promotional credit expiry date | January 31, 2023 | Amex $100 promotional credit (already expired) | 2026-12-05 | F95 |
| Approximate value of one traffic lift credit | 1 USD | TikTok One traffic lift credits; cannot be cashed out | 2026-12-05 | F96 |
| Australia GST rate | 10% | Australian ad purchases | 2026-12-05 | F97 |
| Auto budget increase size, share of daily budget | 50% | GMV Max auto budget increase, each automatic step | 2026-12-05 | F98–F100 |
| Automatic budget increase size, Upgraded Smart+ | 20% | Upgraded Smart+ web campaigns with AUTO_BUDGET_INCREASE, allowlist-only | 2026-12-17 | F101 |
| Automatic daily budget increment | 20% of original daily budget | Smart+ auto budget increase when both conditions are met | 2026-12-05 | F102, F103 |
| Azerbaijan VAT rate | 18% | Customers without a valid Azerbaijan tax ID | 2026-12-05 | F104 |
| Bahrain VAT rate during VAT number review | 10% | Bahrain purchases during the VAT number review period; not refundable | 2026-12-05 | F105 |
| Bahrain VAT rate, general | 10% | Ad services sold in Bahrain; TikTok collects and remits | 2026-12-05 | F106 |
| Bahrain VAT rate, not VAT-registered without valid number | 10% | Bahrain advertisers not VAT-registered and without a valid VAT number | 2026-12-05 | F107 |
| Bangladesh VAT rate | 15% | From 8 June 2026, customers without a valid Bangladesh BIN | 2026-12-05 | F108 |
| Base daily budget range for ad groups | 20 up to but not including 10,000,000 | Ad groups, before multiplying by the currency ratio; STORE or SHOWCASE source starts at 10 | 2026-12-18 | F109, F1983 |
| Base daily budget range for campaigns | 50 up to but not including 10,000,000 | Campaigns, before multiplying by the currency ratio; PRODUCT_SALES with STORE source starts at 10; **Pages disagree**: the Business API Budget guide gives a campaign base range that starts at 20 | 2026-12-18 | F110, F1983 |
| Base minimum daily budget for ad groups in Simplified Mode | 5, 10 or 20 | Ads Manager Simplified Mode: 5 for Traffic, 10 for Community interaction, Lead generation or Conversions, 20 for other goals | 2026-12-18 | F111, F1985 |
| Bill-To request acceptance window | 3 days | Bill-To payer requests; a new request must be started if not accepted | 2026-12-05 | F112 |
| Billed amount dispute window | 7 days | Disputes over billed or invoiced amounts; counted from receiving the bill | 2026-12-05 | F113 |
| Billing Sharing cancellation response window | 7 days | Billing Sharing requests; withdrawn and must be resent if not answered | 2026-12-05 | F114, F115 |
| Billing Sharing future start date, maximum lead | 1 month | Billing Sharing set to a valid future date | 2026-12-05 | F116 |
| Branded Mission payout finalization time | 14 days | Branded Mission payouts, roughly, after the Mission completes | 2026-12-05 | F117 |
| Budget change per adjustment after learning phase, maximum | 30% | Campaign budget after the learning phase; same figure as the 30% row near the top of the budget group. Pages disagree with the next row | 2026-12-05 | F9 |
| Budget change per adjustment after learning phase, maximum | 50% | Campaign budget after the learning phase. **Pages disagree**; this figure: TikTok page `budget-best-practices` | 2026-12-05 | F118 |
| Budget consumption ceiling before raising budgets | 80% | Product GMV Max, keep budget consumption below this | 2026-12-05 | F119 |
| Budget for first use of Video Shopping Ads on a product, multiple of target CPA | 50 times target CPA | Video Shopping Ads, ad group budget for a product's first use | 2026-12-05 | F120 |
| Budget increase on promotion days, default | 50% | Promotion days for GMV Max | 2026-12-05 | F121 |
| Budget increase per adjustment during learning phase, maximum | 40% | Campaign budget during learning phase | 2026-12-05 | F12 |
| Budget increase size, mini-games VBO | 20% | Mini-games VBO, only when daily targets are met and more than 70 percent of budget is used | 2026-12-05 | F5 |
| Budget increase, Highest Gross Revenue bidding | 30% | Product Shopping Ads with Highest Gross Revenue bid strategy, once per day | 2026-12-05 | F11 |
| Budget scale-up before a sale day, per day | 30% | Video Shopping Ads; scale the ad budget gradually before a sale day | 2026-12-05 | F8 |
| Budget share for any single placement, below | 100% | Eligible placement budgets, balanced across placements | 2026-12-05 | F122 |
| Budget update, minimum share of current spend | 105% | Business API: Budget guide; the new budget of an ad group or campaign | 2026-12-18 | F1984 |
| Budget utilization that triggers automatic increase | 90% | Upgraded Smart+ web campaigns, when utilization reaches this level or more | 2026-12-17 | F101 |
| Budget utilization threshold for increase, mini-games VBO | 70% | Mini-games VBO, more than this share of daily budget used | 2026-12-05 | F5 |
| Budget utilization threshold to raise budget, Product Shopping Ads | 80% | Product Shopping Ads with satisfactory performance | 2026-12-05 | F123 |
| Budget verification ratio, AED | 1 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F124 |
| Budget verification ratio, ARS | 1 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F125 |
| Budget verification ratio, AUD | 1 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F126 |
| Budget verification ratio, BDT | 100 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F127 |
| Budget verification ratio, BOB | 10 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F128 |
| Budget verification ratio, BRL | 1 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F129 |
| Budget verification ratio, CAD | 1 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F130 |
| Budget verification ratio, CHF | 1 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F131 |
| Budget verification ratio, CLP | 1,000 | Daily budget range for campaigns and ad groups in this currency; budget precision is 1 | 2026-12-17 | F132 |
| Budget verification ratio, CNY | 10 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F133 |
| Budget verification ratio, COP | 1,000 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F134 |
| Budget verification ratio, CRC | 1,000 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F135 |
| Budget verification ratio, CZK | 10 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F136 |
| Budget verification ratio, DKK | 10 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F137 |
| Budget verification ratio, DZD | 100 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F138 |
| Budget verification ratio, EGP | 10 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F139 |
| Budget verification ratio, EUR | 1 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F140 |
| Budget verification ratio, GBP | 1 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F141 |
| Budget verification ratio, GTQ | 10 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F142 |
| Budget verification ratio, HKD | 10 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F143 |
| Budget verification ratio, HNL | 10 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F144 |
| Budget verification ratio, HUF | 1 | Daily budget range for campaigns and ad groups in this currency; budget precision is 1 | 2026-12-17 | F145 |
| Budget verification ratio, IDR | 10,000 | Daily budget range for campaigns and ad groups in this currency; budget precision is 1 | 2026-12-17 | F146 |
| Budget verification ratio, ILS | 1 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F147 |
| Budget verification ratio, INR | 100 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F148 |
| Budget verification ratio, ISK | 100 | Daily budget range for campaigns and ad groups in this currency; budget precision is 1 | 2026-12-17 | F149 |
| Budget verification ratio, JPY | 100 | Daily budget range for campaigns and ad groups in this currency; budget precision is 1 | 2026-12-17 | F150 |
| Budget verification ratio, KES | 100 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F151 |
| Budget verification ratio, KRW | 1,000 | Daily budget range for campaigns and ad groups in this currency; budget precision is 1 | 2026-12-17 | F152 |
| Budget verification ratio, MOP | 10 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F153 |
| Budget verification ratio, MXN | 10 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F154 |
| Budget verification ratio, MYR | 1 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F155 |
| Budget verification ratio, NGN | 100 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F156 |
| Budget verification ratio, NIO | 10 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F157 |
| Budget verification ratio, NOK | 10 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F158 |
| Budget verification ratio, NZD | 1 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F159 |
| Budget verification ratio, PEN | 1 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F160 |
| Budget verification ratio, PHP | 50 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F161 |
| Budget verification ratio, PKR | 100 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F162 |
| Budget verification ratio, PLN | 4 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F163 |
| Budget verification ratio, PYG | 10,000 | Daily budget range for campaigns and ad groups in this currency; budget precision is 1 | 2026-12-17 | F164 |
| Budget verification ratio, QAR | 1 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F165 |
| Budget verification ratio, RON | 1 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F166 |
| Budget verification ratio, RUB | 100 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F167 |
| Budget verification ratio, SAR | 1 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F168 |
| Budget verification ratio, SEK | 10 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F169 |
| Budget verification ratio, SGD | 1 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F170 |
| Budget verification ratio, THB | 10 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F171 |
| Budget verification ratio, TRY | 10 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F172 |
| Budget verification ratio, TWD | 10 | Daily budget range for campaigns and ad groups in this currency; budget precision is 1 | 2026-12-17 | F173 |
| Budget verification ratio, UAH | 10 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F174 |
| Budget verification ratio, USD | 1 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F175 |
| Budget verification ratio, UYU | 10 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F176 |
| Budget verification ratio, VEF | 100,000 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F177 |
| Budget verification ratio, VND | 10,000 | Daily budget range for campaigns and ad groups in this currency; budget precision is 1 | 2026-12-17 | F178 |
| Budget verification ratio, ZAR | 10 | Daily budget range for campaigns and ad groups in this currency; budget precision is 0.01 | 2026-12-17 | F179 |
| Cambodia TIN review time, maximum | 48 hours | Cambodia; after a TIN is submitted or updated | 2026-12-05 | F180 |
| Cambodia VAT rate on ads | 10% | TikTok ads sold to Cambodian advertisers | 2026-12-05 | F181 |
| Cambodia VAT rate, no tax registration or valid TIN | 10% | Cambodia advertisers not tax-registered or without valid TIN, including the TIN review period | 2026-12-05 | F182–F185 |
| Campaign budget, minimum share of ad group budgets | 10% | Campaign budget versus total budget of its ad groups | 2026-12-05 | F186 |
| Campaign pause during billing ownership transfer, maximum | 10 minutes | Campaigns during Billing Sharing transfer or on the chosen effective date | 2026-12-05 | F187, F188 |
| Campaigns per assignable ad credit, maximum | 10 campaigns | Assignable ad credits, unless issued after July 31, 2024. **Similar rows give different figures**; this figure: TikTok page `how-to-allocate-assignable-coupons-to-campaigns` | 2026-12-05 | F189 |
| Campaigns per assignable ad credit, maximum | 30 campaigns | Assignable ad credits issued after July 31, 2024. **Similar rows give different figures**; this figure: TikTok page `how-to-allocate-assignable-coupons-to-campaigns` | 2026-12-05 | F189 |
| Canada GST rate | 5% | Ad purchases in Alberta, British Columbia, Manitoba, Northwest Territories, Nunavut, Saskatchewan, Yukon and Quebec | 2026-12-05 | F190 |
| Cap on total traffic lift credits | 30% of online payout | TikTok One traffic lift credits | 2026-12-05 | F191 |
| CBO ad group budget multiple of target CPA | 5 times target CPA | Campaign budget optimization ad group budgets | 2026-12-05 | F192 |
| Chile VAT rate on digital services | 19% | Chile; invalid or inaccurate tax information | 2026-12-05 | F193 |
| Coins allowed in account update, maximum | 100 Coins | Organization Account update eligibility; remainder under 100 Coins is forfeited | 2026-12-05 | F194 |
| Colombia VAT rate on digital services | 19% | Colombia self-serve clients without a business Tax ID, or with invalid tax information | 2026-12-05 | F195, F196 |
| Compensation media schedule timing after serving ends | 3 calendar days | Reservation takeover and in-feed serving; schedule provided after serving ends | 2026-12-05 | F197 |
| Compensation offer window after delivery error | 24 hours | Non-standard ads after a delivery error | 2026-12-05 | F198 |
| Compensation rate for underdelivered standard ads | 1:1 quantity rate | Standard ad products, underdelivered portion | 2026-12-05 | F199 |
| Consecutive full days to qualify for incentive | 3 days | Incentive offer ad groups, counted from first impression | 2026-12-05 | F200 |
| Conversions before new CBO adjustments | 50 conversions | Campaign budget optimization; alternatively wait three days | 2026-12-05 | F201 |
| Costa Rica VAT rate on digital services | 13% | Self-serve clients; or invalid or inaccurate tax information | 2026-12-05 | F202, F203 |
| Coupon minimum spend requirement | 500 USD | Some Shopify promotional ad credit coupons, on the discounted service | 2026-12-05 | F204 |
| CPA threshold above which 10 times CPA budget is not used | 100 USD | Value-Based Optimization budget starting point when CPA is above this amount | 2026-12-05 | F205 |
| Creator minimum fee after TikTok cancellation, before submission | 10% | TikTok One; cancelled after Order agreed but before content submitted | 2026-12-05 | F206 |
| Creator minimum payment after cancellation, content submitted | 50% | TikTok One Project cancelled after creator submits content; TikTok may pay more | 2026-12-05 | F207, F208 |
| Creator payments lookback for liability cap | 12 months | TikTok creative commercial terms; payments paid or payable before the claim | 2026-12-05 | F209 |
| Creator share of total fee once all orders delivered | 100% | TikTok One partner Projects | 2026-12-05 | F210 |
| Credit applied after threshold, maximum wait | 7 days | WooCommerce coupon program; after top threshold or end of 30-day accumulation period | 2026-12-05 | F211 |
| Credit line allocation across portfolios, maximum | 100% | Multiple payment portfolios; total available credit line | 2026-12-05 | F212 |
| Credit plan status effective time | 12AM UTC | Symphony credit plan status triggered by ad delivery; takes effect next Monday | 2026-12-05 | F213 |
| Customer withholding tax rate | 2% | Indonesia customers who withhold tax on payment | 2026-12-05 | F214 |
| Daily balance access cap without Ad Account Integration | 2,000 USD | Promote without Ad Account Integration | 2026-12-05 | F215 |
| Daily budget automatic increases per day, maximum | 10 times | Smart+ auto budget increase (cost cap and minimum or target ROAS) | 2026-12-05 | F216 |
| Daily budget increase when stabilizing CPA, maximum | 50% | Smart lead generation campaigns after the learning phase | 2026-12-05 | F13 |
| Daily budget increase, maximum, when spend reaches threshold | 30% | Smart+ Web campaigns that regularly spend 90 percent or more of daily budget | 2026-12-05 | F217 |
| Daily budget minimum for ad groups, AED | 20 AED | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 10) | 2026-12-17 | F124 |
| Daily budget minimum for ad groups, ARS | 20 ARS | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 10) | 2026-12-17 | F125 |
| Daily budget minimum for ad groups, AUD | 20 AUD | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 10) | 2026-12-17 | F126 |
| Daily budget minimum for ad groups, BDT | 2,000 BDT | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 1,000) | 2026-12-17 | F127 |
| Daily budget minimum for ad groups, BOB | 200 BOB | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 100) | 2026-12-17 | F128 |
| Daily budget minimum for ad groups, BRL | 20 BRL | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 10) | 2026-12-17 | F129 |
| Daily budget minimum for ad groups, CAD | 20 CAD | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 10) | 2026-12-17 | F130 |
| Daily budget minimum for ad groups, CHF | 20 CHF | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 10) | 2026-12-17 | F131 |
| Daily budget minimum for ad groups, CLP | 20,000 CLP | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 10,000) | 2026-12-17 | F132 |
| Daily budget minimum for ad groups, CNY | 200 CNY | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 100) | 2026-12-17 | F133 |
| Daily budget minimum for ad groups, COP | 20,000 COP | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 10,000) | 2026-12-17 | F134 |
| Daily budget minimum for ad groups, CRC | 20,000 CRC | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 10,000) | 2026-12-17 | F135 |
| Daily budget minimum for ad groups, CZK | 200 CZK | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 100) | 2026-12-17 | F136 |
| Daily budget minimum for ad groups, DKK | 200 DKK | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 100) | 2026-12-17 | F137 |
| Daily budget minimum for ad groups, DZD | 2,000 DZD | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 1,000) | 2026-12-17 | F138 |
| Daily budget minimum for ad groups, EGP | 200 EGP | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 100) | 2026-12-17 | F139 |
| Daily budget minimum for ad groups, EUR | 20 EUR | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 10) | 2026-12-17 | F140 |
| Daily budget minimum for ad groups, GBP | 20 GBP | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 10) | 2026-12-17 | F141 |
| Daily budget minimum for ad groups, GTQ | 200 GTQ | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 100) | 2026-12-17 | F142 |
| Daily budget minimum for ad groups, HKD | 200 HKD | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 100) | 2026-12-17 | F143 |
| Daily budget minimum for ad groups, HNL | 200 HNL | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 100) | 2026-12-17 | F144 |
| Daily budget minimum for ad groups, HUF | 20 HUF | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 10) | 2026-12-17 | F145 |
| Daily budget minimum for ad groups, IDR | 200,000 IDR | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 100,000) | 2026-12-17 | F146 |
| Daily budget minimum for ad groups, ILS | 20 ILS | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 10) | 2026-12-17 | F147 |
| Daily budget minimum for ad groups, INR | 2,000 INR | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 1,000) | 2026-12-17 | F148 |
| Daily budget minimum for ad groups, ISK | 2,000 ISK | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 1,000) | 2026-12-17 | F149 |
| Daily budget minimum for ad groups, JPY | 2,000 JPY | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 1,000) | 2026-12-17 | F150 |
| Daily budget minimum for ad groups, KES | 2,000 KES | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 1,000) | 2026-12-17 | F151 |
| Daily budget minimum for ad groups, KRW | 20,000 KRW | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 10,000) | 2026-12-17 | F152 |
| Daily budget minimum for ad groups, MOP | 200 MOP | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 100) | 2026-12-17 | F153 |
| Daily budget minimum for ad groups, MXN | 200 MXN | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 100) | 2026-12-17 | F154 |
| Daily budget minimum for ad groups, MYR | 20 MYR | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 10) | 2026-12-17 | F155 |
| Daily budget minimum for ad groups, NGN | 2,000 NGN | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 1,000) | 2026-12-17 | F156 |
| Daily budget minimum for ad groups, NIO | 200 NIO | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 100) | 2026-12-17 | F157 |
| Daily budget minimum for ad groups, NOK | 200 NOK | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 100) | 2026-12-17 | F158 |
| Daily budget minimum for ad groups, NZD | 20 NZD | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 10) | 2026-12-17 | F159 |
| Daily budget minimum for ad groups, PEN | 20 PEN | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 10) | 2026-12-17 | F160 |
| Daily budget minimum for ad groups, PHP | 1,000 PHP | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 500) | 2026-12-17 | F161 |
| Daily budget minimum for ad groups, PKR | 2,000 PKR | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 1,000) | 2026-12-17 | F162 |
| Daily budget minimum for ad groups, PLN | 80 PLN | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 40) | 2026-12-17 | F163 |
| Daily budget minimum for ad groups, PYG | 200,000 PYG | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 100,000) | 2026-12-17 | F164 |
| Daily budget minimum for ad groups, QAR | 20 QAR | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 10) | 2026-12-17 | F165 |
| Daily budget minimum for ad groups, RON | 20 RON | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 10) | 2026-12-17 | F166 |
| Daily budget minimum for ad groups, RUB | 2,000 RUB | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 1,000) | 2026-12-17 | F167 |
| Daily budget minimum for ad groups, SAR | 20 SAR | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 10) | 2026-12-17 | F168 |
| Daily budget minimum for ad groups, SEK | 200 SEK | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 100) | 2026-12-17 | F169 |
| Daily budget minimum for ad groups, SGD | 20 SGD | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 10) | 2026-12-17 | F170 |
| Daily budget minimum for ad groups, THB | 200 THB | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 100) | 2026-12-17 | F171 |
| Daily budget minimum for ad groups, TRY | 200 TRY | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 100) | 2026-12-17 | F172 |
| Daily budget minimum for ad groups, TWD | 200 TWD | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 100) | 2026-12-17 | F173 |
| Daily budget minimum for ad groups, UAH | 200 UAH | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 100) | 2026-12-17 | F174 |
| Daily budget minimum for ad groups, USD | 20 USD | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 10) | 2026-12-17 | F175 |
| Daily budget minimum for ad groups, UYU | 200 UYU | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 100) | 2026-12-17 | F176 |
| Daily budget minimum for ad groups, VEF | 2,000,000 VEF | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 1,000,000) | 2026-12-17 | F177 |
| Daily budget minimum for ad groups, VND | 200,000 VND | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 100,000) | 2026-12-17 | F178 |
| Daily budget minimum for ad groups, ZAR | 200 ZAR | Ad groups other than PRODUCT_SALES with STORE or SHOWCASE product source (those: 100) | 2026-12-17 | F179 |
| Daily budget minimum for campaigns, AED | 50 AED | Campaigns other than PRODUCT_SALES with a STORE product source (those: 10); maximum is below the base maximum times the ratio | 2026-12-17 | F124 |
| Daily budget minimum for campaigns, ARS | 50 ARS | Campaigns other than PRODUCT_SALES with a STORE product source (those: 10); maximum is below the base maximum times the ratio | 2026-12-17 | F125 |
| Daily budget minimum for campaigns, AUD | 50 AUD | Campaigns other than PRODUCT_SALES with a STORE product source (those: 10); maximum is below the base maximum times the ratio | 2026-12-17 | F126 |
| Daily budget minimum for campaigns, BDT | 5,000 BDT | Campaigns other than PRODUCT_SALES with a STORE product source (those: 1,000); maximum is below the base maximum times the ratio | 2026-12-17 | F127 |
| Daily budget minimum for campaigns, BOB | 500 BOB | Campaigns other than PRODUCT_SALES with a STORE product source (those: 100); maximum is below the base maximum times the ratio | 2026-12-17 | F128 |
| Daily budget minimum for campaigns, BRL | 50 BRL | Campaigns other than PRODUCT_SALES with a STORE product source (those: 10); maximum is below the base maximum times the ratio | 2026-12-17 | F129 |
| Daily budget minimum for campaigns, CAD | 50 CAD | Campaigns other than PRODUCT_SALES with a STORE product source (those: 10); maximum is below the base maximum times the ratio | 2026-12-17 | F130 |
| Daily budget minimum for campaigns, CHF | 50 CHF | Campaigns other than PRODUCT_SALES with a STORE product source (those: 10); maximum is below the base maximum times the ratio | 2026-12-17 | F131 |
| Daily budget minimum for campaigns, CLP | 50,000 CLP | Campaigns other than PRODUCT_SALES with a STORE product source (those: 10,000); maximum is below the base maximum times the ratio | 2026-12-17 | F132 |
| Daily budget minimum for campaigns, CNY | 500 CNY | Campaigns other than PRODUCT_SALES with a STORE product source (those: 100); maximum is below the base maximum times the ratio | 2026-12-17 | F133 |
| Daily budget minimum for campaigns, COP | 50,000 COP | Campaigns other than PRODUCT_SALES with a STORE product source (those: 10,000); maximum is below the base maximum times the ratio | 2026-12-17 | F134 |
| Daily budget minimum for campaigns, CRC | 50,000 CRC | Campaigns other than PRODUCT_SALES with a STORE product source (those: 10,000); maximum is below the base maximum times the ratio | 2026-12-17 | F135 |
| Daily budget minimum for campaigns, CZK | 500 CZK | Campaigns other than PRODUCT_SALES with a STORE product source (those: 100); maximum is below the base maximum times the ratio | 2026-12-17 | F136 |
| Daily budget minimum for campaigns, DKK | 500 DKK | Campaigns other than PRODUCT_SALES with a STORE product source (those: 100); maximum is below the base maximum times the ratio | 2026-12-17 | F137 |
| Daily budget minimum for campaigns, DZD | 5,000 DZD | Campaigns other than PRODUCT_SALES with a STORE product source (those: 1,000); maximum is below the base maximum times the ratio | 2026-12-17 | F138 |
| Daily budget minimum for campaigns, EGP | 500 EGP | Campaigns other than PRODUCT_SALES with a STORE product source (those: 100); maximum is below the base maximum times the ratio | 2026-12-17 | F139 |
| Daily budget minimum for campaigns, EUR | 50 EUR | Campaigns other than PRODUCT_SALES with a STORE product source (those: 10); maximum is below the base maximum times the ratio | 2026-12-17 | F140 |
| Daily budget minimum for campaigns, GBP | 50 GBP | Campaigns other than PRODUCT_SALES with a STORE product source (those: 10); maximum is below the base maximum times the ratio | 2026-12-17 | F141 |
| Daily budget minimum for campaigns, GTQ | 500 GTQ | Campaigns other than PRODUCT_SALES with a STORE product source (those: 100); maximum is below the base maximum times the ratio | 2026-12-17 | F142 |
| Daily budget minimum for campaigns, HKD | 500 HKD | Campaigns other than PRODUCT_SALES with a STORE product source (those: 100); maximum is below the base maximum times the ratio | 2026-12-17 | F143 |
| Daily budget minimum for campaigns, HNL | 500 HNL | Campaigns other than PRODUCT_SALES with a STORE product source (those: 100); maximum is below the base maximum times the ratio | 2026-12-17 | F144 |
| Daily budget minimum for campaigns, HUF | 50 HUF | Campaigns other than PRODUCT_SALES with a STORE product source (those: 10); maximum is below the base maximum times the ratio | 2026-12-17 | F145 |
| Daily budget minimum for campaigns, IDR | 500,000 IDR | Campaigns other than PRODUCT_SALES with a STORE product source (those: 100,000); maximum is below the base maximum times the ratio | 2026-12-17 | F146 |
| Daily budget minimum for campaigns, ILS | 50 ILS | Campaigns other than PRODUCT_SALES with a STORE product source (those: 10); maximum is below the base maximum times the ratio | 2026-12-17 | F147 |
| Daily budget minimum for campaigns, INR | 5,000 INR | Campaigns other than PRODUCT_SALES with a STORE product source (those: 1,000); maximum is below the base maximum times the ratio | 2026-12-17 | F148 |
| Daily budget minimum for campaigns, ISK | 5,000 ISK | Campaigns other than PRODUCT_SALES with a STORE product source (those: 1,000); maximum is below the base maximum times the ratio | 2026-12-17 | F149 |
| Daily budget minimum for campaigns, JPY | 5,000 JPY | Campaigns other than PRODUCT_SALES with a STORE product source (those: 1,000); maximum is below the base maximum times the ratio | 2026-12-17 | F150 |
| Daily budget minimum for campaigns, KES | 5,000 KES | Campaigns other than PRODUCT_SALES with a STORE product source (those: 1,000); maximum is below the base maximum times the ratio | 2026-12-17 | F151 |
| Daily budget minimum for campaigns, KRW | 50,000 KRW | Campaigns other than PRODUCT_SALES with a STORE product source (those: 10,000); maximum is below the base maximum times the ratio | 2026-12-17 | F152 |
| Daily budget minimum for campaigns, MOP | 500 MOP | Campaigns other than PRODUCT_SALES with a STORE product source (those: 100); maximum is below the base maximum times the ratio | 2026-12-17 | F153 |
| Daily budget minimum for campaigns, MXN | 500 MXN | Campaigns other than PRODUCT_SALES with a STORE product source (those: 100); maximum is below the base maximum times the ratio | 2026-12-17 | F154 |
| Daily budget minimum for campaigns, MYR | 50 MYR | Campaigns other than PRODUCT_SALES with a STORE product source (those: 10); maximum is below the base maximum times the ratio | 2026-12-17 | F155 |
| Daily budget minimum for campaigns, NGN | 5,000 NGN | Campaigns other than PRODUCT_SALES with a STORE product source (those: 1,000); maximum is below the base maximum times the ratio | 2026-12-17 | F156 |
| Daily budget minimum for campaigns, NIO | 500 NIO | Campaigns other than PRODUCT_SALES with a STORE product source (those: 100); maximum is below the base maximum times the ratio | 2026-12-17 | F157 |
| Daily budget minimum for campaigns, NOK | 500 NOK | Campaigns other than PRODUCT_SALES with a STORE product source (those: 100); maximum is below the base maximum times the ratio | 2026-12-17 | F158 |
| Daily budget minimum for campaigns, NZD | 50 NZD | Campaigns other than PRODUCT_SALES with a STORE product source (those: 10); maximum is below the base maximum times the ratio | 2026-12-17 | F159 |
| Daily budget minimum for campaigns, PEN | 50 PEN | Campaigns other than PRODUCT_SALES with a STORE product source (those: 10); maximum is below the base maximum times the ratio | 2026-12-17 | F160 |
| Daily budget minimum for campaigns, PHP | 2,500 PHP | Campaigns other than PRODUCT_SALES with a STORE product source (those: 500); maximum is below the base maximum times the ratio | 2026-12-17 | F161 |
| Daily budget minimum for campaigns, PKR | 5,000 PKR | Campaigns other than PRODUCT_SALES with a STORE product source (those: 1,000); maximum is below the base maximum times the ratio | 2026-12-17 | F162 |
| Daily budget minimum for campaigns, PLN | 200 PLN | Campaigns other than PRODUCT_SALES with a STORE product source (those: 40); maximum is below the base maximum times the ratio | 2026-12-17 | F163 |
| Daily budget minimum for campaigns, PYG | 500,000 PYG | Campaigns other than PRODUCT_SALES with a STORE product source (those: 100,000); maximum is below the base maximum times the ratio | 2026-12-17 | F164 |
| Daily budget minimum for campaigns, QAR | 50 QAR | Campaigns other than PRODUCT_SALES with a STORE product source (those: 10); maximum is below the base maximum times the ratio | 2026-12-17 | F165 |
| Daily budget minimum for campaigns, RON | 50 RON | Campaigns other than PRODUCT_SALES with a STORE product source (those: 10); maximum is below the base maximum times the ratio | 2026-12-17 | F166 |
| Daily budget minimum for campaigns, RUB | 5,000 RUB | Campaigns other than PRODUCT_SALES with a STORE product source (those: 1,000); maximum is below the base maximum times the ratio | 2026-12-17 | F167 |
| Daily budget minimum for campaigns, SAR | 50 SAR | Campaigns other than PRODUCT_SALES with a STORE product source (those: 10); maximum is below the base maximum times the ratio | 2026-12-17 | F168 |
| Daily budget minimum for campaigns, SEK | 500 SEK | Campaigns other than PRODUCT_SALES with a STORE product source (those: 100); maximum is below the base maximum times the ratio | 2026-12-17 | F169 |
| Daily budget minimum for campaigns, SGD | 50 SGD | Campaigns other than PRODUCT_SALES with a STORE product source (those: 10); maximum is below the base maximum times the ratio | 2026-12-17 | F170 |
| Daily budget minimum for campaigns, THB | 500 THB | Campaigns other than PRODUCT_SALES with a STORE product source (those: 100); maximum is below the base maximum times the ratio | 2026-12-17 | F171 |
| Daily budget minimum for campaigns, TRY | 500 TRY | Campaigns other than PRODUCT_SALES with a STORE product source (those: 100); maximum is below the base maximum times the ratio | 2026-12-17 | F172 |
| Daily budget minimum for campaigns, TWD | 500 TWD | Campaigns other than PRODUCT_SALES with a STORE product source (those: 100); maximum is below the base maximum times the ratio | 2026-12-17 | F173 |
| Daily budget minimum for campaigns, UAH | 500 UAH | Campaigns other than PRODUCT_SALES with a STORE product source (those: 100); maximum is below the base maximum times the ratio | 2026-12-17 | F174 |
| Daily budget minimum for campaigns, USD | 50 USD | Campaigns other than PRODUCT_SALES with a STORE product source (those: 10); maximum is below the base maximum times the ratio; **Pages disagree**: the Business API Budget guide says campaigns need at least 20 USD | 2026-12-18 | F175, F1981 |
| Daily budget minimum for campaigns, UYU | 500 UYU | Campaigns other than PRODUCT_SALES with a STORE product source (those: 100); maximum is below the base maximum times the ratio | 2026-12-17 | F176 |
| Daily budget minimum for campaigns, VEF | 5,000,000 VEF | Campaigns other than PRODUCT_SALES with a STORE product source (those: 1,000,000); maximum is below the base maximum times the ratio | 2026-12-17 | F177 |
| Daily budget minimum for campaigns, VND | 500,000 VND | Campaigns other than PRODUCT_SALES with a STORE product source (those: 100,000); maximum is below the base maximum times the ratio | 2026-12-17 | F178 |
| Daily budget minimum for campaigns, ZAR | 500 ZAR | Campaigns other than PRODUCT_SALES with a STORE product source (those: 100); maximum is below the base maximum times the ratio | 2026-12-17 | F179 |
| Daily budget multiple of BAU CPA, CPA over $200 | 5 times BAU CPA | Custom-event app campaigns when business-as-usual CPA is over $200 | 2026-12-05 | F218 |
| Daily budget multiple of BAU CPA, CPA under $200 | 10 times BAU CPA | Custom-event app campaigns when business-as-usual CPA is under $200 | 2026-12-05 | F218 |
| Daily budget multiple of current cost to disable auto-budget | 1.05 times current cost | GMV Max auto budget increase, when disabling it | 2026-12-05 | F219 |
| Daily budget multiple of current cost to turn on auto-budget | 1.05 times current cost | GMV Max auto budget increase, before turning it on | 2026-12-05 | F220 |
| Daily budget per ad group, minimum multiple of average GA CPA | 10 times average GA CPA | Google Analytics optimization split test, average over last 7 days | 2026-12-05 | F221 |
| Daily budget per ad group, minimum multiple of CPA | 10 times CPA | Smart lead generation and lead generation ad groups (average or expected CPA) | 2026-12-05 | F222, F223 |
| Daily budget spent before auto increase, minimum | 90% | Smart+ auto budget increase | 2026-12-05 | F224 |
| Daily budget starting point, ideal multiple of historical CPA | 30 times historical CPA | Smart+ Web campaigns, ideal daily budget | 2026-12-05 | F225 |
| Daily budget starting point, minimum multiple of historical CPA | 10 times historical CPA | Smart+ Web campaigns; never less than this | 2026-12-05 | F225, F226 |
| Daily budget, minimum multiple of estimated cost per install | 20 times estimated cost per install | App profile page campaigns, to pass learning phase | 2026-12-05 | F227 |
| Daily budget, minimum multiple of historical CPA, Maximum Results | 10 times historical CPA | Smart+ App campaigns with Maximum Results bidding | 2026-12-05 | F228 |
| Daily budget, minimum multiple of target Purchase CPA | 10 times CPA | Gross Revenue Optimization daily budget for TikTok Shop ads | 2026-12-05 | F229 |
| Daily spend cap as share of highest daily budget | 125% | Daily budgets in Ads Manager, per day | 2026-12-05 | F230 |
| Data settlement report timing after reservation campaign closes | 14 calendar days | Standard ads in reservation campaigns | 2026-12-05 | F231 |
| Days below tier spend before tier is adjusted | 30 days | TikTok One account tier adjustment | 2026-12-05 | F232 |
| Days below tier spend threshold before downgrade warning | 25 days | TikTok One account tier downgrade notice | 2026-12-05 | F233 |
| Deep conversion campaign budget, minimum multiple of current CPA | 10 times current CPA | Deep conversion campaigns | 2026-12-05 | F234 |
| Deep conversion campaign minimum budget with no current CPA | 200 USD | Deep conversion campaigns with no current CPA | 2026-12-05 | F234 |
| Dominican Republic ITBIS rate on digital services | 18% | Self-serve clients; or invalid or inaccurate tax information | 2026-12-05 | F235, F236 |
| Dynamic Daily Budget extra spend on better days, maximum | 25% | Dynamic Daily Budget campaigns | 2026-12-05 | F237 |
| e-Invoice availability deadline | 20 day of following month | Brazilian clients; e-Invoice (Nota Fiscal) in Ads Manager by the 20th calendar day | 2026-12-05 | F238 |
| E-Services VAT rate, Austria | 20% | E-Services VAT in Austria | 2026-12-05 | F239 |
| E-Services VAT rate, Belgium | 21% | E-Services VAT in Belgium | 2026-12-05 | F239 |
| E-Services VAT rate, Bulgaria | 20% | E-Services VAT in Bulgaria | 2026-12-05 | F239 |
| E-Services VAT rate, Croatia | 25% | E-Services VAT in Croatia | 2026-12-05 | F239 |
| E-Services VAT rate, Cyprus | 19% | E-Services VAT in Cyprus | 2026-12-05 | F239 |
| E-Services VAT rate, Czech Republic | 21% | E-Services VAT in the Czech Republic | 2026-12-05 | F239 |
| E-Services VAT rate, Denmark | 25% | E-Services VAT in Denmark | 2026-12-05 | F239 |
| E-Services VAT rate, Estonia | 22% | E-Services VAT in Estonia | 2026-12-05 | F239 |
| E-Services VAT rate, Finland | 25.5% | E-Services VAT in Finland | 2026-12-05 | F239 |
| E-Services VAT rate, France | 20% | E-Services VAT in France | 2026-12-05 | F239 |
| E-Services VAT rate, Germany | 19% | E-Services VAT in Germany | 2026-12-05 | F239 |
| E-Services VAT rate, Greece | 24% | E-Services VAT in Greece | 2026-12-05 | F239 |
| E-Services VAT rate, Hungary | 27% | E-Services VAT in Hungary | 2026-12-05 | F239 |
| E-Services VAT rate, Ireland | 23% | E-Services VAT in Ireland | 2026-12-05 | F239 |
| E-Services VAT rate, Italy | 22% | E-Services VAT in Italy | 2026-12-05 | F239 |
| E-Services VAT rate, Latvia | 21% | E-Services VAT in Latvia | 2026-12-05 | F239 |
| E-Services VAT rate, Lithuania | 21% | E-Services VAT in Lithuania | 2026-12-05 | F239 |
| E-Services VAT rate, Luxembourg | 17% | E-Services VAT in Luxembourg | 2026-12-05 | F239 |
| E-Services VAT rate, Malta | 18% | E-Services VAT in Malta | 2026-12-05 | F239 |
| E-Services VAT rate, Netherlands | 21% | E-Services VAT in the Netherlands | 2026-12-05 | F239 |
| E-Services VAT rate, Poland | 23% | E-Services VAT in Poland | 2026-12-05 | F239 |
| E-Services VAT rate, Portugal | 23% | E-Services VAT in Portugal | 2026-12-05 | F239 |
| E-Services VAT rate, Romania | 19% | E-Services VAT in Romania | 2026-12-05 | F239 |
| E-Services VAT rate, Slovakia | 23% | E-Services VAT in Slovakia, effective from January 1, 2025 | 2026-12-05 | F239, F240 |
| E-Services VAT rate, Slovenia | 22% | E-Services VAT in Slovenia | 2026-12-05 | F239 |
| E-Services VAT rate, Spain | 21% | E-Services VAT in Spain | 2026-12-05 | F239 |
| E-Services VAT rate, Sweden | 25% | E-Services VAT in Sweden | 2026-12-05 | F239 |
| Egypt UIN length | 39 characters | Egypt UIN, uniquely linked to the TRN | 2026-12-05 | F241 |
| Egypt VAT rate without valid TRN and UIN | 14% | Ad Services purchase invoice without a valid TRN and UIN combination | 2026-12-05 | F242 |
| Eligibility decision after trial campaign ends, maximum | 2 business days | New advertiser trial campaign ad credit eligibility | 2026-12-05 | F243 |
| Fee to cancel non-standard order under 30 days before flight | 100% percent of actual ad consumption | Non-standard ad orders in Australia and New Zealand | 2026-12-05 | F244 |
| Fee to cancel reservation effect order after production started | 100% percent of production fee | Reservation effect orders with a signed designer in Australia and New Zealand | 2026-12-05 | F245 |
| Fee to cancel standard order under 14 days before flight | 100% percent of actual ad consumption | Standard ad orders in Australia and New Zealand, counting flight day | 2026-12-05 | F246 |
| Fee to change non-standard or special date order under 14 days | 100% percent of actual ad consumption | Non-standard or special date ad orders in Australia and New Zealand | 2026-12-05 | F247 |
| Fee to change non-standard order earlier than 14 days before flight | 50% percent of actual ad consumption | Non-standard ad orders in Australia and New Zealand | 2026-12-05 | F248 |
| Fee to change standard order 7 to 14 days before flight | 50% percent of actual ad consumption | Standard ad orders, all regions | 2026-12-05 | F249 |
| Fee to change standard order earlier than 7 days before flight | 50% percent of actual ad consumption | Standard ad orders in Australia and New Zealand | 2026-12-05 | F250 |
| Fee to change standard order under 7 days before flight | 100% percent of actual ad consumption | Standard ad orders in Australia and New Zealand | 2026-12-05 | F251 |
| Fee to change standard order under 7 days before flight | 100% percent of actual ad consumption | Standard ad orders, all regions | 2026-12-05 | F252 |
| Fee to withdraw non-standard order more than 30 days before flight | 50% percent of actual ad consumption | Non-standard ad orders, all regions | 2026-12-05 | F253 |
| Fee to withdraw non-standard order under 30 days before flight | 100% percent of actual ad consumption | Non-standard ad orders, all regions | 2026-12-05 | F254 |
| Fee to withdraw reservation effect order after production started | 100% percent of production fee | Reservation effect orders with a signed effect designer, all regions | 2026-12-05 | F255 |
| Fee to withdraw standard order 14 to 30 days before flight | 50% percent of actual ad consumption | Standard ad orders, all regions | 2026-12-05 | F256 |
| Fee to withdraw standard order under 14 days before flight | 100% percent of actual ad consumption | Standard ad orders, all regions | 2026-12-05 | F257 |
| First payment due for TikTok One monthly invoicing | 90 days | Eligible TikTok One advertisers, if available to the account | 2026-12-05 | F258, F259 |
| GMV Max Coupon cost rate settable range | 1 to 50% | GMV Max Coupon cost rate that the merchant can set | 2026-12-05 | F260 |
| GMV Max Coupon default cost rate | 3% | GMV Max Coupon cost rate default setting | 2026-12-05 | F260 |
| GMV Max Coupon TikTok-funded subsidy, maximum share of coupon cost | 60% | Merchants who enable GMV Max Coupon | 2026-12-05 | F261 |
| GMV Pay top-up amount, maximum | 300 USD | GMV Pay auto top-up; adds only the available amount if TikTok Shop has less | 2026-12-05 | F262 |
| Good-standing age for credit line, minimum | 6 months | Active TikTok Ads account with positive payment history, applying for a Business Center credit line | 2026-12-05 | F263 |
| Growth autopilot cycle length | 7 days | Product GMV Max growth autopilot, 7-day cycles | 2026-12-05 | F264–F268 |
| HST rate, New Brunswick, Newfoundland and Labrador, PEI | 15% | Ad purchases in New Brunswick, Newfoundland and Labrador and Prince Edward Island | 2026-12-05 | F269 |
| IAA VBO daily campaign budget, minimum multiple of CPI | 300 times CPI | TikTok IAA Value-Based Optimization Target ROAS campaigns | 2026-12-05 | F270, F271 |
| IAP VBO daily budget, multiple of CPA | 30 times CPA | IAP Value-Based Optimization campaigns | 2026-12-05 | F272 |
| IAP VBO daily budget, multiple of Highest Value campaign budget | 3 times Highest Value campaign budget | IAP Value-Based Optimization campaigns | 2026-12-05 | F272 |
| India GST rate | 18% | India; added on top of TikTok ad fees | 2026-12-05 | F273 |
| Initial budget multiple of expected cost per purchase | 20 times expected cost per purchase | Product Shopping Ads with Highest Gross Revenue bidding | 2026-12-05 | F274 |
| Initial budget, Highest Gross Revenue bidding | 50 USD | Product Shopping Ads with Highest Gross Revenue bidding | 2026-12-05 | F274 |
| Initial daily budget multiple of CPA (Active) per ad group | 300 times CPA (Active) | Mini-games VBO ad groups, initial daily budget | 2026-12-05 | F275 |
| Insertion order and brief submission lead time | 2-3 weeks | Branded Buzz campaigns, before launch, depending on regional requirements | 2026-12-05 | F276 |
| Install campaign budget, minimum multiple of current CPA | 20 times current CPA | Install campaigns | 2026-12-05 | F277 |
| Install campaign minimum budget with no current CPA | 200 USD | Install campaigns with no current CPA | 2026-12-05 | F277 |
| Invoice revision request deadline | 20 day of month after invoice date | Indonesia invoice revisions with supporting documents | 2026-12-05 | F278 |
| Invoice submission deadline after payment notice | 30 days | TikTok One creative services incentive, where TikTok requires an invoice; calendar days | 2026-12-05 | F279 |
| Japan Consumption Tax rate | 10% | Ads bought with Japan billing country and Bytedance KK services | 2026-12-05 | F280 |
| Liability cap floor, minimum | 500 USD | TikTok creative commercial terms; cap is the higher of this or creator payments | 2026-12-05 | F209 |
| Lifetime budget, multiple of target CPA, times campaign days | 10 times target CPA | Gross Revenue Optimization lifetime budget | 2026-12-05 | F281 |
| Lifetime budget, multiple of target CPA, times campaign duration | 10 times target CPA | Web Value-Based Optimization lifetime budget | 2026-12-05 | F282 |
| LIVE rewards allowed in account update, maximum | 1 USD | Organization Account update eligibility; smaller balance is forfeited | 2026-12-05 | F283 |
| Lookback period for amount paid in liability cap | 6 months | Promote; liability cap is the lesser of this amount and the USD cap | 2026-12-05 | F284 |
| Manual payment advance deposit | 100% | Manual payment, required before ads can run | 2026-12-05 | F285 |
| Max Delivery budget level above which ROI may drop sharply | 5 times target ROI spending | Max Delivery optimization at SPU level | 2026-12-05 | F286 |
| Max Delivery budget recommended range | 1 to 5 times target ROI spending | Max Delivery budgets at SPU level in promotion seasons | 2026-12-05 | F287 |
| Maximum 1:1 ad credit matching tier | 10,000 USD | Channel Sales Partners, 2026 Ad Credit Matching Program | 2026-12-05 | F288 |
| Maximum ad credits for new merchants | 10k USD | New merchants under HubSpot, Zapier and Klaviyo offers, subject to terms | 2026-12-05 | F289 |
| Maximum auto budget increases per day | 10 times | GMV Max auto budget increase, same day | 2026-12-05 | F99 |
| Maximum automatic budget increases per day | 10 times | Upgraded Smart+ web campaigns with AUTO_BUDGET_INCREASE, allowlist-only | 2026-12-17 | F101 |
| Maximum budget increase, multiple of base daily budget | 8 times base daily budget | Budget scheduling budget increases | 2026-12-05 | F290 |
| Maximum campaign budget change per edit | 50% | Web Value-Based Optimization campaigns | 2026-12-05 | F291 |
| Maximum CBO budget adjustment per change | 30% | Campaign budget optimization, of the current daily budget | 2026-12-05 | F10 |
| Maximum daily cost as share of average daily budget | 125% | Dynamic daily budget campaigns (BUDGET_MODE_DYNAMIC_DAILY_BUDGET) | 2026-12-17 | F292 |
| Maximum non-overlapping budget increase periods | 10 periods | Budget scheduling, periods set in advance | 2026-12-05 | F293, F294 |
| Maximum share of ad group budget for most differentiated videos | 10% | Smart Creative, first testing of most differentiated videos | 2026-12-05 | F295 |
| Maximum weekly cost as multiple of average daily budget | 7 times average daily budget | Dynamic daily budget campaigns (BUDGET_MODE_DYNAMIC_DAILY_BUDGET) | 2026-12-17 | F292 |
| Mexico VAT rate on self-serve ad purchases | 16% | Self-serve ad purchases in Mexico | 2026-12-05 | F296 |
| Minimum Ad Credit issued | 0.01 local currency | Website conversions campaign rebate; smaller amounts may not be issued | 2026-12-05 | F297 |
| Minimum ad group daily budget, must exceed | 20 USD | General ad group daily budgets (not mini-games VBO) | 2026-12-18 | F298, F1982 |
| Minimum ad group daily budget, STORE or SHOWCASE source, must exceed | 10 USD | Business API: Budget guide; ad groups with product_source STORE or SHOWCASE; lifetime budget is 10 USD times the scheduled days; the currency value range page lists 10 as an inclusive minimum (row 'Daily budget minimum for ad groups, USD') | 2026-12-18 | F175, F1982 |
| Minimum ad group lifetime budget per scheduled day | 20 USD | Ad groups with a scheduled lifetime budget, multiplied by number of scheduled days | 2026-12-18 | F299, F1982 |
| Minimum budget, ad group level | 20 USD | Budget and bidding at ad group level | 2026-12-05 | F300 |
| Minimum budget, campaign level | 50 USD | Budget and bidding at campaign level; **Pages disagree**: the Business API Budget guide says campaigns need at least 20 USD | 2026-12-18 | F300, F1981 |
| Minimum campaign budget | IDR 6,000 or US$ 0.6 IDR or USD | Product Shopping Ads campaigns in the Seller Center app | 2026-12-05 | F301 |
| Minimum campaign daily budget, must exceed | 50 USD | Campaign daily budgets | 2026-12-05 | F302 |
| Minimum campaign total budget, must exceed | 50 USD | Campaign total budgets | 2026-12-05 | F302 |
| Minimum Creative Boost budget | 10 USD | Live GMV Max Creative Boost, or equivalent in account currency | 2026-12-05 | F303 |
| Minimum daily budget | USD 0.6 or IDR 6,000 USD or IDR | Product Shopping Ads on Tokopedia placement | 2026-12-05 | F304 |
| Minimum daily budget per ad group, mini-games VBO | 100 USD | Mini-games VBO ad groups, initial daily budget; applies only to this campaign type | 2026-12-05 | F275 |
| Minimum daily or lifetime budget | 20 USD | Ads published via TikTok e-commerce partner platform | 2026-12-05 | F305 |
| Minimum daily or lifetime budget, campaign level (Budget guide) | 20 USD | Business API: Budget guide; campaigns other than PRODUCT_SALES with campaign_product_source STORE. **Pages disagree**: the currency value range page and the Help Center give 50 USD (rows 'Daily budget minimum for campaigns, USD' and 'Minimum budget, campaign level') | 2026-12-18 | F175, F300, F1981 |
| Minimum daily or lifetime budget, campaign level, PRODUCT_SALES with STORE source, must exceed | 10 USD | Business API: Budget guide; campaigns with objective_type PRODUCT_SALES and campaign_product_source STORE; the currency value range page lists 10 as an inclusive minimum for these campaigns (row 'Daily budget minimum for campaigns, USD') | 2026-12-18 | F175, F1981 |
| Minimum growth autopilot compensation amount | 0 | Product GMV Max growth autopilot, when the formula gives a negative result | 2026-12-05 | F306, F307 |
| Minimum monthly ad spend on TikTok One creatives, Classic | 10K USD | TikTok One creatives, Classic tier | 2026-12-05 | F308 |
| Minimum monthly ad spend on TikTok One creatives, Essential | 2K USD | TikTok One creatives, Essential tier | 2026-12-05 | F308 |
| Minimum monthly ad spend on TikTok One creatives, Premium | 50K USD | TikTok One creatives, Premium tier | 2026-12-05 | F308 |
| Minimum spend for some coupons | 500 USD | Some coupons only; applies when spend on the relevant service is at least this | 2026-12-05 | F309 |
| Monthly invoice payment deadline after invoice date | 30 days | TikTok One Monthly Invoicing invoices; must be paid in full | 2026-12-05 | F310 |
| Monthly invoice payment term | 30 days | Monthly invoicing; due from invoice date unless otherwise agreed | 2026-12-05 | F311 |
| Monthly statement generation day | 20 day of each month | Mini Dramas Program; statement for the previous month | 2026-12-05 | F312 |
| Net Sales ROI guarantee under Maximize Net Sales | 100% | Shop Ads with Maximize Net Sales; ad cost paid only from order value after purchase | 2026-12-05 | F313 |
| New account historical spend window | 30 days | New TikTok One accounts; first 30 days of monthly spend | 2026-12-05 | F314 |
| New advertiser deadline for minimum spend after registration | 30 days | New advertisers in WooCommerce coupon program; install integration, create account, launch campaign | 2026-12-05 | F315 |
| Non-conversion high-funnel budget, minimum multiple of current CPA/CPR | 50 times current CPA/CPR | Non-conversion high-funnel events | 2026-12-05 | F316 |
| Non-conversion high-funnel minimum budget with no current CPA | 100 USD | Non-conversion high-funnel events with no current CPA | 2026-12-05 | F316 |
| Norway VAT rate on ad purchases | 25% | Norway; not a registered business or no valid organization number, or services to private individuals | 2026-12-05 | F317, F318 |
| Nova Scotia HST rate | 14% | Nova Scotia ad purchases, effective April 1, 2025 | 2026-12-05 | F319 |
| Observation period after a budget increase | 2 to 3 days | Product Shopping Ads, watch ROAS for stabilization | 2026-12-05 | F320 |
| Oman VAT rate during VAT number review | 5% | Oman purchases during the VAT number review period; not refundable | 2026-12-05 | F321 |
| Oman VAT rate, general | 5% | Ad services sold in Oman; TikTok collects and remits | 2026-12-05 | F322 |
| Oman VAT rate, not VAT-registered without valid number | 5% | Oman advertisers not VAT-registered and without a valid VAT number | 2026-12-05 | F323 |
| Online payout incentive rate | 15% of creator online payout | TikTok One collaboration projects | 2026-12-05 | F324 |
| Optimal daily budget, entertainment advertisers | 1,000 USD | Entertainment advertisers, for optimal results | 2026-12-05 | F325 |
| Out-of-balance flag threshold | 10 USD | Business Center accounts whose balance available to allocate is below this; shown to finance-role users | 2026-12-05 | F326 |
| Outstanding LIVE earnings auto-settlement day | 15 day of the month | Organization Account; earnings not withdrawn settle automatically | 2026-12-05 | F327 |
| Panama VAT rate on digital services | 7% | Self-serve clients; or invalid or inaccurate tax information | 2026-12-05 | F328, F329 |
| Partner ad account suspension after GMV Pay deauthorization, maximum | 4 hours | Ad accounts managed by agencies, after GMV Pay deauthorization | 2026-12-05 | F330 |
| Partner Fee payment due after services accepted | 30 days | TikTok One partners, after TikTok accepts services and a valid invoice is received | 2026-12-05 | F331 |
| Partner general liability insurance aggregate, minimum | 2,000,000 USD | Singapore-contracted partners | 2026-12-05 | F332 |
| Partner general liability insurance per occurrence, minimum | 1,000,000 USD | Singapore-contracted partners; combined single limit | 2026-12-05 | F332 |
| Partner liability insurance aggregate, minimum | 2,000,000 USD | Creative partners contracting with US, Canada, Mexico or Brazil entities; general liability and E&O | 2026-12-05 | F333 |
| Partner liability insurance per occurrence, minimum | 1,000,000 USD | Creative partners contracting with US, Canada, Mexico or Brazil entities; general liability and E&O | 2026-12-05 | F333 |
| Payment method verification charge, minimum | 10 USD | Adding a payment method; or local equivalent | 2026-12-05 | F334 |
| Payment Portfolios per account, maximum | 20 Payment Portfolios | Multiple payment portfolios; higher limit needs sales representative | 2026-12-05 | F335 |
| Payout processing time after invoice approval | 5 business days | Mini Dramas Program payouts after an invoice is submitted and approved | 2026-12-05 | F336 |
| Payout transfer start deadline, after eligibility | 90 days | TikTok One Creator Program payouts; Stripe transfers automatically after this | 2026-12-05 | F337 |
| Peru General Sales Tax rate on digital services | 18% | Self-serve clients; or invalid or inaccurate tax information | 2026-12-05 | F338, F339 |
| Philippines self-assessed VAT rate, B2B | 12% | Philippine B2B customers; self-assessed and remitted directly to the BIR | 2026-12-05 | F340 |
| Post-purchase survey incentive ad credit, maximum | 5,000 USD | PPS Incentive Program, limited time | 2026-12-05 | F341 |
| Prepaid Promote balance cap without Ad Account Integration | 2,000 USD | Promote without Ad Account Integration | 2026-12-05 | F215 |
| Promo code activation deadline | 14 days | Promotional codes, activated manually after receipt | 2026-12-05 | F342 |
| Promotional credit expiry date | 31 March of the year after you activate the offer | Promotional credit from TikTok ad offers; normally expires | 2026-12-05 | F343 |
| Promotional credit expiry date, WooCommerce program | January 30, 2026 | WooCommerce coupon program promotional credit; advertisers had to use it before this date | 2026-12-05 | F344 |
| Quebec QST rate | 9.975% | Quebec ad purchases; provincial tax in addition to GST | 2026-12-05 | F345 |
| Reach & Frequency schedule length, maximum | 90 days | Business API: Create a Reach & Frequency campaign page; interval between schedule_start_time and schedule_end_time | 2026-12-18 | F2023 |
| Reach & Frequency start date, latest | 90 days from today | Business API: Create a Reach & Frequency campaign page; start time can be set from tomorrow until this date | 2026-12-18 | F2023 |
| Rebate question submission window | 7 days | Website conversions campaign rebate; after receiving Ad Credits or Trial Period end | 2026-12-05 | F346 |
| Recommended budget when using balance plus ad credits | 300 USD | Budget manager with $100 USD balance plus $200 USD in ad credits | 2026-12-05 | F347 |
| Recommended daily budget increase per step for Max Delivery | 30% | Max Delivery budget increases, raised gradually each day | 2026-12-05 | F7 |
| Recommended first-week budget, multiple of target CPA | 50 times target CPA | First week of campaigns published via e-commerce partner platform | 2026-12-05 | F348 |
| Recommended GMV Max budget multiple of historical GMV | 2 times | Product GMV Max: historical non-LIVE GMV divided by ROI target | 2026-12-05 | F349 |
| Recommended minimum budget for Custom Audience Enhancement | 4,500 USD | Custom Audience Enhancement, per ad group | 2026-12-05 | F350 |
| Recommended minimum budget supporting conversions per day | 10 conversions per day | Smart automotive ads | 2026-12-05 | F351 |
| Recommended minimum daily ad group budget, first campaign | 30 USD | New e-commerce web conversion advertisers, first campaign | 2026-12-05 | F352 |
| recommended Minimum daily budget, entertainment advertisers | 200 USD | Entertainment advertisers, promotion campaigns | 2026-12-05 | F325 |
| Recommended search campaign budget as multiple of bid | 20 times bid | Search Ads campaigns | 2026-12-05 | F353 |
| Recommended starting daily budget, minimum multiple of AOV | 10 times AOV | Max Delivery campaigns when starting out | 2026-12-05 | F354 |
| Recommended wait before budget changes after SKAN 4.0 migration | a full week | Apps migrated to SKAN 4.0 | 2026-12-05 | F355 |
| Refund exception completion time, maximum | 60 days | Refund requests with exceptions for suspended ad accounts | 2026-12-05 | F356 |
| Refund expected completion time | 60 days | Refunds, issued to the original payment method on file | 2026-12-05 | F357, F358 |
| Refund request arrival time | 60 days | Successful refund requests | 2026-12-05 | F359 |
| Refund request target completion time | 5 business days | Refund requests for suspended ad accounts; target | 2026-12-05 | F356 |
| Refund service fee, maximum | 10% | Suspended ad account refunds; of remaining prepaid amounts, or legal maximum if lower | 2026-12-05 | F360 |
| Refund timing after Business Center deactivation | 15 to 60 days | Deactivated Business Center; depends on region and deactivation date | 2026-12-05 | F361 |
| ROAS review lookback before changing ad group budget | 7 days | Highest gross revenue ad groups in TikTok Shop campaigns; weekly review | 2026-12-05 | F362 |
| Rolling spend window for tier features and weekly requests | 30 days | TikTok One creatives, rolling 30-day TikTok Ads Manager spend | 2026-12-05 | F363 |
| Rows per ad credit bulk upload, maximum | 100 rows | Incentive Center ad credit upload file and bulk upload Excel file | 2026-12-05 | F364, F365 |
| Russia VAT rate | 20% | Ad purchases where the buyer is located in Russia | 2026-12-05 | F366 |
| Scaling potential: budget utilization below, App and Lead | 60% | App and Lead campaigns, scaling potential definition | 2026-12-05 | F367 |
| Scaling potential: budget utilization below, Web | 30% | Web campaigns, scaling potential definition | 2026-12-05 | F367 |
| Scheduled budget increase, maximum multiple of base budget | 8 times base budget | Budget scheduling (800 percent); schedule must be edited if base change pushes it above | 2026-12-05 | F368, F369 |
| Scheduling blackout for next-day budget change | 11:55 PM to 12:00 AM | Scheduled ad group budget changes for the next day, account time zone | 2026-12-05 | F370 |
| Scheduling horizon for budget increases | three | Budget scheduling, periods scheduled up to three months in advance | 2026-12-05 | F293, F294 |
| Search Ads starting daily budget, multiple of target CPA | 20 times target CPA | Search Ads campaigns, starting point | 2026-12-05 | F371 |
| Shallow conversion campaign budget, minimum multiple of current CPA | 50 times current CPA/CPR | Shallow conversion campaigns | 2026-12-05 | F372 |
| Shallow conversion campaign minimum budget with no current CPA | 100 USD | Shallow conversion campaigns with no current CPA | 2026-12-05 | F372 |
| Share of lifetime budget spent before email notification | 80% | Automated rule email notification | 2026-12-05 | F373 |
| Shop advertising take rate period for commission waivers | 30 days | Shop-level commission waivers based on advertising Take Rate | 2026-12-05 | F374 |
| Shop L7d cost threshold for one-click GMV Max | 10,000 USD | One-click GMV Max creation; shop L7d cost must exceed this (general sellers) | 2026-12-05 | F375 |
| Shop L7d cost threshold for one-click GMV Max | 15,000 USD | One-click GMV Max creation; POP sellers with a relatively low take rate | 2026-12-05 | F375 |
| Shopify promotional coupon maximum discount | 100 USD | Coupon described as Save up to $100 | 2026-12-05 | F376 |
| Singapore partner professional E&O aggregate, minimum | 2,000,000 USD | Singapore-contracted partners | 2026-12-05 | F377 |
| Singapore partner professional E&O per claim, minimum | 1,000,000 USD | Singapore-contracted partners | 2026-12-05 | F377 |
| Smart+ quota tier 2 monthly spend threshold | 1,500 USD | Smart+ quota tiers; Tier 2 starts at this monthly spend | 2026-12-05 | F378, F379 |
| Smart+ quota tier 3 monthly spend threshold | 150,000 USD | Smart+ quota tiers; Tier 3 starts at this monthly spend | 2026-12-05 | F379, F380 |
| Spark Ads incentive rate | 15% of Spark Ads spend | TikTok One Spark Ads on the creator video | 2026-12-05 | F381 |
| Spark Ads incentive settlement cycle | 15 days | TikTok One Spark Ads incentives; day 1 is project creation date | 2026-12-05 | F382 |
| Standard campaign fully delivered threshold | 80% | Standard campaigns; delivering this share of goal counts as fully delivered, no makegood | 2026-12-05 | F383 |
| Starting daily budget, multiple of target CPA | 10 times target CPA | Web Value-Based Optimization, Complete Payment target | 2026-12-05 | F384 |
| Steady budget period after moving to SKAN 4.0 | 1 week | Campaigns after moving to SKAN 4.0, similar to pre-transition budget | 2026-12-05 | F385 |
| Steady budget period after volatile SKAN 4.0 period | 3 to 4 days | Campaigns on SKAN 4.0 after the volatile period | 2026-12-05 | F386 |
| Streaming ads daily budget, ideal multiple of average CPA | 30 times average CPA | Streaming ads campaigns | 2026-12-05 | F387 |
| Streaming ads daily budget, minimum multiple of CPA | 10 times CPA | Streaming ads campaigns | 2026-12-05 | F387 |
| Suggested daily budget increase when outperforming | 20% | Smart+ campaigns or ad groups that are outperforming | 2026-12-05 | F388 |
| Suggested daily budget, first campaign | 20 USD | Advertisers based in APAC, first campaign; differs from the general starting budget | 2026-12-05 | F389 |
| Suggested starting ad group budget, multiple of CPA | 10 times CPA | Value-Based Optimization ad group budget starting point | 2026-12-05 | F390 |
| Swiss VAT rate on ad services | 8.1% | Switzerland ad services from 1 January 2024 | 2026-12-05 | F391 |
| Swiss VAT rate, former | 7.7% | Switzerland; services before 31 December 2023 on invoices issued from 1 January 2024 | 2026-12-05 | F392 |
| Symphony credit balance refresh time | 12:00 AM UTC every Monday | Symphony credit balances | 2026-12-05 | F393 |
| Symphony credits used by a 10-second generated video | 10 credits | Symphony generated 10-second video | 2026-12-05 | F394 |
| Target Cost per Result daily budget above usual daily budget | 3 times usual daily budget | Smart+ App campaigns with Target Cost per Result bidding | 2026-12-05 | F395 |
| Target Cost per Result daily budget, minimum multiple of target CPA | 30 times target CPA | Smart+ App campaigns with Target Cost per Result bidding | 2026-12-05 | F395 |
| Target CPA spend share, recommended | 30% | Account optimization recommendation for Target CPA spend share | 2026-12-05 | F396 |
| Target ROAS budget guidance, multiple of average campaign budget | 3 times average campaign budget | Target ROAS campaigns; guidance is more than this multiple | 2026-12-05 | F271 |
| Target ROAS budget guidance, multiple of historical CPA | 30 times historical CPA | Target ROAS campaigns; guidance is more than this multiple | 2026-12-05 | F271 |
| Tax deduction processing time, maximum | 24 hours | Account balance tax deductions | 2026-12-05 | F397 |
| Tax ID validation window | 30 consecutive days | Ads Manager tax ID validation or business name correction; account suspended if exceeded | 2026-12-05 | F398–F400 |
| Thai VAT ID length, required | 13 digits | Thai VAT ID given to TikTok for Thailand ad purchases | 2026-12-05 | F401 |
| Thailand VAT rate | 7% | Customers without a valid VAT ID, treated as non-VAT registrants | 2026-12-05 | F402 |
| Thailand VAT rate on TikTok Ads, charged | 7% | TikTok Ads supplied in Thailand, unless a VAT registrant gives a valid VAT ID | 2026-12-05 | F403, F404 |
| Threshold for spreading daily budget over remaining schedule day | 24 hours | Max Delivery optimization for product GMV; applies when fewer than this many hours remain | 2026-12-05 | F405 |
| Tier 1 spend needed to earn credit, minimum | 200 USD | WooCommerce coupon program; Tier 1 gives $200 of credit | 2026-12-05 | F406 |
| Tier 2 spend needed to earn credit, minimum | 500 USD | WooCommerce coupon program; Tier 2 gives $500 of credit | 2026-12-05 | F407 |
| Tier 3 spend needed to earn credit, minimum | 1,000 USD | WooCommerce coupon program; Tier 3 gives $1,000 of credit | 2026-12-05 | F408 |
| Tier 4 spend needed to earn credit, minimum | 6,000 USD | WooCommerce coupon program; Tier 4 gives $6,000 of credit | 2026-12-05 | F409 |
| TikTok total liability cap for any event | 100.00 USD | Promote; lesser of this amount or what you paid in the last 6 months | 2026-12-05 | F284 |
| Time before delivery for budget to count as booked, minimum | 5 minutes | Reach & Frequency campaigns; both booking conditions must hold | 2026-12-18 | F410, F2023 |
| Time for merchants to create campaign and meet spend threshold | 14 days | Merchants in the Shopify promotional ad credit program | 2026-12-05 | F411 |
| Time to reach spend threshold after integration setup | 30 days | Merchants redeeming WooCommerce coupon program credit | 2026-12-05 | F412 |
| Trial Period final audit window | 2 business days | Website conversions campaign rebate; after the Trial Period ends | 2026-12-05 | F413 |
| Turkey tax status and VAT number review time | 24 to 72 hours | Turkey VAT review of submitted tax status and VAT number | 2026-12-05 | F414 |
| Turkey VAT rate on ad services, current | 20% | TikTok ad services in Turkey from 10 July 2023, incl. purchases during VAT review period | 2026-12-05 | F415, F416 |
| Turkey VAT rate on ad services, previous | 18% | TikTok ad services in Turkey before 10 July 2023; a past rate, not a conflict | 2026-12-05 | F416 |
| UK E-Services VAT rate | 20% | UK advertisers, with or without a valid UK VAT number | 2026-12-05 | F239, F417, F418 |
| UK partner insurance aggregate, minimum | 2,000,000 GBP | UK partners; public liability and professional indemnity | 2026-12-05 | F419 |
| UK partner insurance per occurrence and claim, minimum | 1,000,000 GBP | UK partners; public liability and professional indemnity | 2026-12-05 | F419 |
| Uruguay VAT rate on digital services | 22% | Self-serve clients in Uruguay, and invoices where tax information is invalid or inaccurate | 2026-12-05 | F420, F421 |
| US sales tax range, Hawaii advertisers | 4.166 to 4.712% | US ad purchases by advertisers with a Hawaii address | 2026-12-05 | F422 |
| US sales tax range, New Mexico advertisers | 5.125 to 9.44% | US ad purchases by advertisers with a New Mexico address | 2026-12-05 | F422 |
| US sales tax range, West Virginia advertisers | 6 to 7% | US ad purchases by advertisers with a West Virginia address | 2026-12-05 | F422 |
| VAT rate on foreign digital-platform services | 10% | Foreign digital-platform services delivered in Vietnam, from 1 July 2025 | 2026-12-05 | F423 |
| VAT rate on purchases | 10% | All purchases made in Vietnam | 2026-12-05 | F424 |
| VAT registration number length after country ID, maximum | 12 characters | EU and UK VAT registration numbers, after the country-specific ID | 2026-12-05 | F425 |
| Verification charge refund window | 15 days | Payment method verification charge | 2026-12-05 | F334 |
| Wait before new CBO adjustments | three | Campaign budget optimization; alternatively wait for 50 conversions | 2026-12-05 | F201 |
| Wait before retrying a blocked transaction, minimum | 24 hours | Payments blocked from another transaction | 2026-12-05 | F426 |
| Window to dispute a payment | 30 days | Promote payment disputes, raised via ticket in app order history. **One page gives two figures**; the page itself says the figures conflict | 2026-12-05 | F427 |
| Window to dispute a payment | 7 days | Promote payment disputes. **One page gives two figures**; the page itself says the figures conflict | 2026-12-05 | F428 |
| Window to reach minimum spend for ad credits | 30 days | New merchants using HubSpot, Zapier, Klaviyo or Shopify to qualify for ad credits | 2026-12-05 | F429, F430 |
| Withholding tax rate on TikTok advertising fees | 0% | Indonesia advertising fees from TikTok Pte. Ltd.; Article 26 exemption under Singapore-Indonesia treaty | 2026-12-05 | F431 |
| Withholding tax slip deadline after payment | 30 days | Indonesia; or when reported on tax returns | 2026-12-05 | F432 |

Sources: F5, F7–F13, F68–F432

## Bidding and delivery

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| Active conversions per calendar day, minimum | 50 conversions | App install IAA target ROAS campaigns, bid protection | 2026-12-05 | F433 |
| Active tentative reservations per account maximum | 10 reservations | Ad account saving tentative reservations | 2026-12-05 | F434 |
| Ad group creation lead time before delivery, minimum | 1 day | Reach & Frequency and Pulse ad groups; time zone of target location | 2026-12-05 | F435, F436 |
| Ad groups with bid changes allowed in coverage period | 1 ad group | Incentive offer, coverage period | 2026-12-05 | F437 |
| Ads per Ad Group, maximum | 20 ads | TikTok Reach & Frequency campaign | 2026-12-05 | F438 |
| Attributed complete payment events needed for web VBO | 20 events | Web value-based optimization; unique events with value and currency in any 7 consecutive days | 2026-12-05 | F439 |
| Average CPA lookback before switching to Target Cost per Result | 3 days | Switching from Maximum Results to Target Cost per Result | 2026-12-05 | F440 |
| Bid price precision, AED | 0.01 AED | Bid prices in this currency | 2026-12-17 | F441 |
| Bid price precision, ARS | 0.01 ARS | Bid prices in this currency | 2026-12-17 | F442 |
| Bid price precision, AUD | 0.01 AUD | Bid prices in this currency | 2026-12-17 | F443 |
| Bid price precision, BDT | 0.01 BDT | Bid prices in this currency | 2026-12-17 | F444 |
| Bid price precision, BOB | 0.01 BOB | Bid prices in this currency | 2026-12-17 | F445 |
| Bid price precision, BRL | 0.01 BRL | Bid prices in this currency | 2026-12-17 | F446 |
| Bid price precision, CAD | 0.01 CAD | Bid prices in this currency | 2026-12-17 | F447 |
| Bid price precision, CHF | 0.01 CHF | Bid prices in this currency | 2026-12-17 | F448 |
| Bid price precision, CLP | 1 CLP | Bid prices in this currency | 2026-12-17 | F449 |
| Bid price precision, CNY | 0.01 CNY | Bid prices in this currency | 2026-12-17 | F450 |
| Bid price precision, COP | 0.01 COP | Bid prices in this currency | 2026-12-17 | F451 |
| Bid price precision, CRC | 0.01 CRC | Bid prices in this currency | 2026-12-17 | F452 |
| Bid price precision, CZK | 0.01 CZK | Bid prices in this currency | 2026-12-17 | F453 |
| Bid price precision, DKK | 0.01 DKK | Bid prices in this currency | 2026-12-17 | F454 |
| Bid price precision, DZD | 0.01 DZD | Bid prices in this currency | 2026-12-17 | F455 |
| Bid price precision, EGP | 0.01 EGP | Bid prices in this currency | 2026-12-17 | F456 |
| Bid price precision, EUR | 0.01 EUR | Bid prices in this currency | 2026-12-17 | F457 |
| Bid price precision, GBP | 0.01 GBP | Bid prices in this currency | 2026-12-17 | F458 |
| Bid price precision, GTQ | 0.01 GTQ | Bid prices in this currency | 2026-12-17 | F459 |
| Bid price precision, HKD | 0.01 HKD | Bid prices in this currency | 2026-12-17 | F460 |
| Bid price precision, HNL | 0.01 HNL | Bid prices in this currency | 2026-12-17 | F461 |
| Bid price precision, HUF | 1 HUF | Bid prices in this currency | 2026-12-17 | F462 |
| Bid price precision, IDR | 1 IDR | Bid prices in this currency | 2026-12-17 | F463 |
| Bid price precision, ILS | 0.01 ILS | Bid prices in this currency | 2026-12-17 | F464 |
| Bid price precision, INR | 0.01 INR | Bid prices in this currency | 2026-12-17 | F465 |
| Bid price precision, ISK | 1 ISK | Bid prices in this currency | 2026-12-17 | F466 |
| Bid price precision, JPY | 1 JPY | Bid prices in this currency | 2026-12-17 | F467 |
| Bid price precision, KES | 0.01 KES | Bid prices in this currency | 2026-12-17 | F468 |
| Bid price precision, KRW | 1 KRW | Bid prices in this currency | 2026-12-17 | F469 |
| Bid price precision, MOP | 0.01 MOP | Bid prices in this currency | 2026-12-17 | F470 |
| Bid price precision, MXN | 0.01 MXN | Bid prices in this currency | 2026-12-17 | F471 |
| Bid price precision, MYR | 0.01 MYR | Bid prices in this currency | 2026-12-17 | F472 |
| Bid price precision, NGN | 0.01 NGN | Bid prices in this currency | 2026-12-17 | F473 |
| Bid price precision, NIO | 0.01 NIO | Bid prices in this currency | 2026-12-17 | F474 |
| Bid price precision, NOK | 0.01 NOK | Bid prices in this currency | 2026-12-17 | F475 |
| Bid price precision, NZD | 0.01 NZD | Bid prices in this currency | 2026-12-17 | F476 |
| Bid price precision, PEN | 0.01 PEN | Bid prices in this currency | 2026-12-17 | F477 |
| Bid price precision, PHP | 0.01 PHP | Bid prices in this currency | 2026-12-17 | F478 |
| Bid price precision, PKR | 0.01 PKR | Bid prices in this currency | 2026-12-17 | F479 |
| Bid price precision, PLN | 0.01 PLN | Bid prices in this currency | 2026-12-17 | F480 |
| Bid price precision, PYG | 1 PYG | Bid prices in this currency | 2026-12-17 | F481 |
| Bid price precision, QAR | 0.01 QAR | Bid prices in this currency | 2026-12-17 | F482 |
| Bid price precision, RON | 0.01 RON | Bid prices in this currency | 2026-12-17 | F483 |
| Bid price precision, RUB | 0.01 RUB | Bid prices in this currency | 2026-12-17 | F484 |
| Bid price precision, SAR | 0.01 SAR | Bid prices in this currency | 2026-12-17 | F485 |
| Bid price precision, SEK | 0.01 SEK | Bid prices in this currency | 2026-12-17 | F486 |
| Bid price precision, SGD | 0.01 SGD | Bid prices in this currency | 2026-12-17 | F487 |
| Bid price precision, THB | 0.01 THB | Bid prices in this currency | 2026-12-17 | F488 |
| Bid price precision, TRY | 0.01 TRY | Bid prices in this currency | 2026-12-17 | F489 |
| Bid price precision, TWD | 1 TWD | Bid prices in this currency | 2026-12-17 | F490 |
| Bid price precision, UAH | 0.01 UAH | Bid prices in this currency | 2026-12-17 | F491 |
| Bid price precision, USD | 0.01 USD | Bid prices in this currency | 2026-12-17 | F492 |
| Bid price precision, UYU | 0.01 UYU | Bid prices in this currency | 2026-12-17 | F493 |
| Bid price precision, VEF | 0.01 VEF | Bid prices in this currency | 2026-12-17 | F494 |
| Bid price precision, VND | 1 VND | Bid prices in this currency | 2026-12-17 | F495 |
| Bid price precision, ZAR | 0.01 ZAR | Bid prices in this currency | 2026-12-17 | F496 |
| Bid protection trigger, actual cost compared with bid | 1.2 times the bid | Smart+ bid protection and safe budget boost | 2026-12-05 | F497, F498 |
| Billing ratio above which bid protection applies | 1.2 times | Bid protection: IAA target ROAS, Smart+ app ROAS and Target Cost per Result, Smart+ sales | 2026-12-05 | F499–F502 |
| Budget spend required before scaling, non-conversion campaigns | 90 to 100% of budget | Non-conversion campaigns; cost per action at or below target | 2026-12-05 | F503 |
| Campaign end-time adjustment across timezones | 1 hour | Campaigns whose start and end times fall in different timezones | 2026-12-05 | F504, F505 |
| Cold start CPA set above intended CPA | 20 to 30% | Video Shopping Ads cold start for a smoother ramp-up | 2026-12-05 | F506 |
| Cold-start period after delivery day T, negative operations cancel compensation | 3 days | IAA target ROAS bid protection, T to T+3 | 2026-12-05 | F507 |
| Conversions before switching to Target Cost per Result, recommended minimum | 5 conversions | Switching from Maximum Results to Target Cost per Result | 2026-12-05 | F508 |
| Conversions needed within coverage period to qualify | 15 conversions | Incentive offer ad groups | 2026-12-05 | F509 |
| Conversions per day to qualify, minimum | 5 conversions | Smart+ Target Cost per Result ad groups, app retargeting and sales | 2026-12-05 | F510, F511 |
| Conversions per week before scaling, minimum | 50 conversions | Conversion campaigns; ad group must also meet performance metrics | 2026-12-05 | F512 |
| Cost Cap incentive trigger, multiple of Cost Cap bid | 1.2 times Cost Cap bid | Cost Cap ad groups, incentive offer, actual CPA over first 3 days | 2026-12-05 | F513 |
| Daily app installs per iOS 14.5+ AEO campaign, recommended minimum | 90 installs | iOS 14.5+ app event optimization campaigns | 2026-12-05 | F514 |
| Daily budget multiple of 7-day trailing CPA, entertainment | 10 times trailing average CPA | Entertainment advertisers, promotion campaigns; more than this multiple | 2026-12-05 | F325 |
| Daily Pulse ad delivery window | 12:00 AM to 11:59 PM | Pulse campaigns, in the timezone of the selected location | 2026-12-05 | F515 |
| Dayparting string length, 30-minute slots | 48 x 7 characters | dayparting in /adgroup/create/, 0 or 1 per slot from Monday 0:01 | 2026-12-17 | F516 |
| Days running before switching to Target Cost per Result, recommended minimum | 3 days | Switching from Maximum Results to Target Cost per Result | 2026-12-05 | F508 |
| Focused view ad group frequency cap | 7 times per 7 days | Video views objective, focused view ad groups | 2026-12-05 | F517 |
| Frequency cap per person in TopReach | 1 impressions per 24 hour | TopReach campaigns; one impression per user within a 24-hour delivery period | 2026-12-05 | F518, F519 |
| Growth autopilot ROI protection threshold | 90% | Product GMV Max growth autopilot; compensation applies below 90 percent of the 7-day ROI target | 2026-12-05 | F520–F522 |
| Historical CPA lookback for target CPA setting | 7 days | Smart+ App campaigns; Android Target Cost per Result bid benchmark | 2026-12-05 | F523, F524 |
| Historical data lookback for Cost Cap target CPA | 7 days | Cost Cap target CPA in smart lead generation campaigns | 2026-12-05 | F525 |
| Incentive evaluation window | 3 days | Cost Cap, Minimum ROAS and Target ROAS incentive offer, first 3 days | 2026-12-05 | F513, F526 |
| Interval between bid edits after first 7 days | 2 days | Smart+ Web campaigns | 2026-12-05 | F527 |
| Keyword bid must be greater than this value | 0 | Search Ads ad groups with custom keyword bids (keyword_bid_type CUSTOM) | 2026-12-17 | F528 |
| Latest allowed schedule end time | 2038-01-01 00:00:00 | Schedule end time in /adgroup/create/, UTC+0 | 2026-12-17 | F529 |
| Latest allowed schedule start time | 2028-01-01 00:00:00 | Schedule start time in /adgroup/create/, UTC+0 | 2026-12-17 | F529 |
| Lead incentive ad group run time, minimum | 3 consecutive days | Smart+ bid protection for lead generation, counted from first impression | 2026-12-05 | F530 |
| Lead incentive conversions per day, minimum | 2 conversions | Smart+ bid protection for lead generation, per ad group per day | 2026-12-05 | F531 |
| Lead incentive trigger, daily billing ratio | 1.2 times the bid | Smart+ bid protection for lead generation; Target Cost per Result bid | 2026-12-05 | F532 |
| Lookback for minimum ROAS bid basis | 7 days | Web Value-Based Optimization and TikTok Shop GRO campaigns, same market and goal | 2026-12-05 | F533, F534 |
| Lookback for starting Target ROAS targets | 7 days | Value-Based Optimization app campaigns | 2026-12-05 | F535, F536 |
| Manual bid changes before counted as negative operation | 2 manual bid changes | Smart+ bid protection, app promotion Minis; more than this counts | 2026-12-05 | F537 |
| Maximum ads per Reach & Frequency ad group | 20 ads | Reach & Frequency ad groups | 2026-12-05 | F538 |
| Maximum bid edit per change after first 7 days | 15% | Smart+ Web campaigns | 2026-12-05 | F527 |
| Maximum bid price, AED | 30 / 120 / 120 / 1,500 / 30 / 1,500 AED | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (UAE Dirham) | 2026-12-17 | F441 |
| Maximum bid price, ARS | 30 / 120 / 120 / 1,500 / 30 / 1,500 ARS | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Argentine Peso) | 2026-12-17 | F442 |
| Maximum bid price, AUD | 30 / 120 / 120 / 1,500 / 30 / 1,500 AUD | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Australian Dollar) | 2026-12-17 | F443 |
| Maximum bid price, BDT | 3,000 / 12,000 / 12,000 / 150,000 / 3,000 / 150,000 BDT | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Bangladeshi Taka) | 2026-12-17 | F444 |
| Maximum bid price, BOB | 300 / 1,200 / 1,200 / 15,000 / 300 / 15,000 BOB | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Bolivian Boliviano) | 2026-12-17 | F445 |
| Maximum bid price, BRL | 30 / 120 / 120 / 1,500 / 30 / 1,500 BRL | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Brazilian Real) | 2026-12-17 | F446 |
| Maximum bid price, CAD | 30 / 120 / 120 / 1,500 / 30 / 1,500 CAD | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Canadian Dollar) | 2026-12-17 | F447 |
| Maximum bid price, CHF | 30 / 120 / 120 / 1,500 / 30 / 1,500 CHF | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Swiss Franc) | 2026-12-17 | F448 |
| Maximum bid price, CLP | 30,000 / 120,000 / 120,000 / 1,500,000 / 30,000 / 1,500,000 CLP | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Chilean Peso) | 2026-12-17 | F449 |
| Maximum bid price, CNY | 300 / 1,200 / 1,200 / 15,000 / 300 / 15,000 CNY | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Chinese Yuan) | 2026-12-17 | F450 |
| Maximum bid price, COP | 30,000 / 120,000 / 120,000 / 1,500,000 / 30,000 / 1,500,000 COP | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Colombian Peso) | 2026-12-17 | F451 |
| Maximum bid price, CRC | 30,000 / 120,000 / 120,000 / 1,500,000 / 30,000 / 1,500,000 CRC | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Costa Rican Colon) | 2026-12-17 | F452 |
| Maximum bid price, CZK | 300 / 1,200 / 1,200 / 15,000 / 300 / 15,000 CZK | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Czech Koruna) | 2026-12-17 | F453 |
| Maximum bid price, DKK | 300 / 1,200 / 1,200 / 15,000 / 300 / 15,000 DKK | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Danish Krone) | 2026-12-17 | F454 |
| Maximum bid price, DZD | 3,000 / 12,000 / 12,000 / 150,000 / 3,000 / 150,000 DZD | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Algerian Dinar) | 2026-12-17 | F455 |
| Maximum bid price, EGP | 300 / 1,200 / 1,200 / 15,000 / 300 / 15,000 EGP | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Egyptian Pound) | 2026-12-17 | F456 |
| Maximum bid price, EUR | 30 / 120 / 120 / 1,500 / 30 / 1,500 EUR | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Euro) | 2026-12-17 | F457 |
| Maximum bid price, GBP | 30 / 120 / 120 / 1,500 / 30 / 1,500 GBP | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (British Pound) | 2026-12-17 | F458 |
| Maximum bid price, GTQ | 300 / 1,200 / 1,200 / 15,000 / 300 / 15,000 GTQ | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Guatemalan Quetzal) | 2026-12-17 | F459 |
| Maximum bid price, HKD | 300 / 1,200 / 1,200 / 15,000 / 300 / 15,000 HKD | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Hong Kong Dollar) | 2026-12-17 | F460 |
| Maximum bid price, HNL | 300 / 1,200 / 1,200 / 15,000 / 300 / 15,000 HNL | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Honduran Lempira) | 2026-12-17 | F461 |
| Maximum bid price, HUF | 30 / 120 / 120 / 1,500 / 30 / 1,500 HUF | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Hungarian Forint) | 2026-12-17 | F462 |
| Maximum bid price, IDR | 300,000 / 1,200,000 / 1,200,000 / 15,000,000 / 300,000 / 15,000,000 IDR | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Indonesian Rupiah) | 2026-12-17 | F463 |
| Maximum bid price, ILS | 30 / 120 / 120 / 1,500 / 30 / 1,500 ILS | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Israeli New Shekel) | 2026-12-17 | F464 |
| Maximum bid price, INR | 3,000 / 12,000 / 12,000 / 150,000 / 3,000 / 150,000 INR | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Indian Rupee) | 2026-12-17 | F465 |
| Maximum bid price, ISK | 3,000 / 12,000 / 12,000 / 150,000 / 3,000 / 150,000 ISK | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Icelandic Krona) | 2026-12-17 | F466 |
| Maximum bid price, JPY | 3,000 / 12,000 / 12,000 / 150,000 / 3,000 / 150,000 JPY | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Japanese Yen) | 2026-12-17 | F467 |
| Maximum bid price, KES | 3,000 / 12,000 / 12,000 / 150,000 / 3,000 / 150,000 KES | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Kenyan Shilling) | 2026-12-17 | F468 |
| Maximum bid price, KRW | 30,000 / 120,000 / 120,000 / 1,500,000 / 30,000 / 1,500,000 KRW | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (South Korean Won) | 2026-12-17 | F469 |
| Maximum bid price, MOP | 300 / 1,200 / 1,200 / 15,000 / 300 / 15,000 MOP | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Macanese Pataca) | 2026-12-17 | F470 |
| Maximum bid price, MXN | 300 / 1,200 / 1,200 / 15,000 / 300 / 15,000 MXN | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Mexican Peso) | 2026-12-17 | F471 |
| Maximum bid price, MYR | 30 / 120 / 120 / 1,500 / 30 / 1,500 MYR | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Malaysian Ringgit) | 2026-12-17 | F472 |
| Maximum bid price, NGN | 3,000 / 12,000 / 12,000 / 150,000 / 3,000 / 150,000 NGN | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Nigerian Naira) | 2026-12-17 | F473 |
| Maximum bid price, NIO | 300 / 1,200 / 1,200 / 15,000 / 300 / 15,000 NIO | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Nicaraguan Cordoba) | 2026-12-17 | F474 |
| Maximum bid price, NOK | 300 / 1,200 / 1,200 / 15,000 / 300 / 15,000 NOK | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Norwegian Krone) | 2026-12-17 | F475 |
| Maximum bid price, NZD | 30 / 120 / 120 / 1,500 / 30 / 1,500 NZD | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (New Zealand Dollar) | 2026-12-17 | F476 |
| Maximum bid price, PEN | 30 / 120 / 120 / 1,500 / 30 / 1,500 PEN | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Peruvian Nuevo Sol) | 2026-12-17 | F477 |
| Maximum bid price, PHP | 1,500 / 6,000 / 6,000 / 75,000 / 1,500 / 75,000 PHP | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Philippine Peso) | 2026-12-17 | F478 |
| Maximum bid price, PKR | 3,000 / 12,000 / 12,000 / 150,000 / 3,000 / 150,000 PKR | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Pakistani Rupee) | 2026-12-17 | F479 |
| Maximum bid price, PLN | 120 / 480 / 480 / 6,000 / 120 / 6,000 PLN | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Polish Zloty) | 2026-12-17 | F480 |
| Maximum bid price, PYG | 300,000 / 1,200,000 / 1,200,000 / 15,000,000 / 300,000 / 15,000,000 PYG | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Paraguayan Guarani) | 2026-12-17 | F481 |
| Maximum bid price, QAR | 30 / 120 / 120 / 1,500 / 30 / 1,500 QAR | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Qatari Riyal) | 2026-12-17 | F482 |
| Maximum bid price, RON | 30 / 120 / 120 / 1,500 / 30 / 1,500 RON | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Romanian Leu) | 2026-12-17 | F483 |
| Maximum bid price, RUB | 3,000 / 12,000 / 12,000 / 150,000 / 3,000 / 150,000 RUB | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Russian Ruble) | 2026-12-17 | F484 |
| Maximum bid price, SAR | 30 / 120 / 120 / 1,500 / 30 / 1,500 SAR | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Saudi Riyal) | 2026-12-17 | F485 |
| Maximum bid price, SEK | 300 / 1,200 / 1,200 / 15,000 / 300 / 15,000 SEK | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Swedish Krona) | 2026-12-17 | F486 |
| Maximum bid price, SGD | 30 / 120 / 120 / 1,500 / 30 / 1,500 SGD | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Singapore Dollar) | 2026-12-17 | F487 |
| Maximum bid price, THB | 300 / 1,200 / 1,200 / 15,000 / 300 / 15,000 THB | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Thai Baht) | 2026-12-17 | F488 |
| Maximum bid price, TRY | 300 / 1,200 / 1,200 / 15,000 / 300 / 15,000 TRY | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Turkish Lira) | 2026-12-17 | F489 |
| Maximum bid price, TWD | 300 / 1,200 / 1,200 / 15,000 / 300 / 15,000 TWD | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (New Taiwan Dollar) | 2026-12-17 | F490 |
| Maximum bid price, UAH | 300 / 1,200 / 1,200 / 15,000 / 300 / 15,000 UAH | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Ukrainian Hryvnia) | 2026-12-17 | F491 |
| Maximum bid price, USD | 30 / 120 / 120 / 1,500 / 30 / 1,500 USD | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (US Dollar) | 2026-12-17 | F492 |
| Maximum bid price, UYU | 300 / 1,200 / 1,200 / 15,000 / 300 / 15,000 UYU | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Uruguayan Peso) | 2026-12-17 | F493 |
| Maximum bid price, VEF | 3,000,000 / 12,000,000 / 12,000,000 / 150,000,000 / 3,000,000 / 150,000,000 VEF | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Venezuelan Bolivar) | 2026-12-17 | F494 |
| Maximum bid price, VND | 300,000 / 1,200,000 / 1,200,000 / 15,000,000 / 300,000 / 15,000,000 VND | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (Vietnamese Dong) | 2026-12-17 | F495 |
| Maximum bid price, ZAR | 300 / 1,200 / 1,200 / 15,000 / 300 / 15,000 ZAR | Bid price for CPC / CPM / CPV / OCPC / GD / OCPM billing events, in that order (South African Rand) | 2026-12-17 | F496 |
| Maximum budget or bid change per adjustment | 20% | Campaigns after first 3 days, one change at a time (TikTok Works and GRO guidance) | 2026-12-05 | F4, F6 |
| Intraday bid increase, recommended maximum, multiple of bid at start of day | 5 times bid | Auction ad groups; bid raised during the day | 2026-12-05 | F539 |
| Maximum start time earlier than now | 12 hours | Schedule start time in /adgroup/create/, UTC+0 | 2026-12-17 | F529 |
| Minimum ROAS bid, share of 7-day account ROAS | 80% | Value-Based Optimization Minimum ROAS bid | 2026-12-05 | F540 |
| Minimum wait between targeting, bid or budget changes | 2 days | Targeting, bid or budget changes; GRO campaigns allow at most one change every 2 days | 2026-12-05 | F6, F541 |
| Negative operations allowed from this day after delivery day T | 4 days | IAA target ROAS bid protection; that day gets no compensation | 2026-12-05 | F542 |
| New campaign ROI ceiling, one-click GMV Max | 2.5 ROI | One-click GMV Max campaign creation, L2L sellers; ROI must be below this. **Similar rows give different figures**; this figure: TikTok page `about-one-click-gmv-max-campaign-creation` | 2026-12-05 | F543 |
| New campaign ROI ceiling, one-click GMV Max | 5.0 ROI | One-click GMV Max campaign creation, POP sellers; ROI must be below this. **Similar rows give different figures**; this figure: TikTok page `about-one-click-gmv-max-campaign-creation` | 2026-12-05 | F543 |
| Next-day retention ratio range | above 0 up to 1 | Pangle placement with NEXT_DAY_OPEN secondary event | 2026-12-17 | F544 |
| No tentative reservation if campaign starts within this many days | 3 days | Tentative reservations for campaigns starting within 3 days | 2026-12-05 | F545 |
| Phase one ad revenue VBO duration | 3 to 5 days | Mini-games VBO, D0 ad revenue campaign on Highest Value bidding | 2026-12-05 | F546 |
| Pulse ad scheduling lead time, maximum | 225 days | Pulse Premiere and Pulse ad delivery scheduling | 2026-12-05 | F547, F548 |
| Pulse Core tentative reservation threshold | 30 days | Pulse Core; tentative reservation recommended when booking more than 30 days before start | 2026-12-05 | F549 |
| Pulse delivery duration | 1 to 90 days | Pulse Premiere and Pulse ad delivery | 2026-12-05 | F550, F551 |
| Reach and Frequency fixed CPM reservation window | 225 days | Reach and Frequency campaigns reserved at a fixed CPM | 2026-12-05 | F552 |
| Reach Estimator assumed campaign length with no end date | 30 days | Reach Estimator for Brand Auction, campaigns without an end date | 2026-12-05 | F553 |
| Reach Estimator forecast end-date window | 225 days | Reach Estimator for Brand Auction; forecast removed when end date is 225 days or more away | 2026-12-05 | F554, F555 |
| Reach Estimator maximum forecast length | 90 days | Reach Estimator for Brand Auction | 2026-12-05 | F555 |
| Reach frequency cap range | 1 to 1000 times | REACH ad groups, frequency setting | 2026-12-17 | F556 |
| Reach frequency schedule range | 1 to 30 days | REACH ad groups, frequency_schedule setting | 2026-12-17 | F556 |
| Reach rate level that can cause underdelivery | 80% | Reach & Frequency campaigns; reach rates of 80% or higher | 2026-12-05 | F557 |
| Recommendation usage score range | 0 to 100% | Upgraded Smart+ campaigns, recommendations shown | 2026-12-05 | F558 |
| Recommended average weekly ad frequency for brand goals | 3 times per week | Brand goal campaigns | 2026-12-05 | F559 |
| Recommended booking lead time for 100% impression TopView | 60 days | 100% impression TopView campaigns, advised booking in advance | 2026-12-05 | F560 |
| Recommended Max Delivery period for new shop or product | 3 to 5 days | Introducing a new TikTok shop or product, Max Delivery | 2026-12-05 | F561 |
| Recommended Max delivery run period for new advertisers | 5 to 7 days | New advertisers using GMV Max Max delivery with a set daily budget | 2026-12-05 | F562 |
| recommended Maximum further bid adjustment | 50% | App event optimization bid strategies | 2026-12-05 | F14 |
| Recommended Reach & Frequency campaign length, minimum | 3 weeks | Reach & Frequency campaigns; 3+ weeks recommended | 2026-12-05 | F563 |
| Recommended user engagement frequency per week | 3 times per week | Reach & Frequency campaigns | 2026-12-05 | F563 |
| ROAS incentive trigger, multiple of target spend | 1.2 times target spend | Minimum ROAS or Target ROAS ad groups, incentive offer, actual spend over first 3 days | 2026-12-05 | F526 |
| Schedule end time, years after start | 10 years | Ad groups with SCHEDULE_FROM_NOW in /adgroup/create/ | 2026-12-17 | F564 |
| Seasonal Lineups frequency cap | 4 times per day | Seasonal Lineups, enforced when the order is booked | 2026-12-05 | F565 |
| Showtimes flight length for best results, minimum | 5 days | Showtimes campaigns, flights of at least this length | 2026-12-05 | F566 |
| Starting target CPA multiple of 7-day trailing CPA | 1 to 1.5 times trailing average CPA | Promotion campaigns with target CPA only, starting target | 2026-12-05 | F567 |
| Suggested bid, maximum multiple of historical Cost per Result | 5 times historical CPR | Suggested bid under similar targeting | 2026-12-05 | F568 |
| Target Frequency window length | 7 days | Target Frequency for Brand Auction Reach; applied per user over discrete 7-day windows | 2026-12-05 | F569, F570 |
| Target ROAS bid range, in-app AD_REVENUE_VALUE | 0.01 to 10 | VO_MIN_ROAS ad groups optimising in-app AD_REVENUE_VALUE | 2026-12-17 | F571 |
| Target ROAS bid range, other ad groups | 0.01 to 1,000 | VO_MIN_ROAS ad groups not covered by the in-app or TikTok Shop ranges | 2026-12-17 | F571 |
| Target ROAS bid range, TikTok Shop Product Shopping Ads | 0.01 to 20 | VO_MIN_ROAS, Product Shopping Ads from TikTok Shop | 2026-12-17 | F571 |
| Tentative reservation hold time, campaign starts 3 to 7 days away | 1 day | Tentative reservations for campaigns starting 3 to 7 days from today | 2026-12-05 | F572 |
| Tentative reservation hold time, campaign starts 30 or more days away | 14 days | Tentative reservations for campaigns starting 30 or more days from today | 2026-12-05 | F573 |
| Tentative reservation hold time, campaign starts 7 to 30 days away | 3 days | Tentative reservations for campaigns starting 7 to 30 days from today | 2026-12-05 | F574 |
| Time before delivery for Reserved status check, minimum | 5 minutes | Reach & Frequency ad groups | 2026-12-05 | F575 |
| TopReach campaign run length | 1 day | TopReach campaigns (24 hours) | 2026-12-05 | F576 |
| TopReach impressions per user per placement, maximum | 1 impression | TopReach campaigns, per placement | 2026-12-05 | F577 |
| TopView inventory check window | 225 days | TopView inventory checked through a sales representative | 2026-12-05 | F578 |
| Value measurement window, days | 0, 7 days | VBO ad groups: Minimum ROAS for Day 0 or Day 7; Highest Value over first seven days | 2026-12-17 | F579, F580 |
| Value-based optimization Day 0 ROAS window | 0 days | TikTok IAA value-based optimization; ad revenue on the install day | 2026-12-05 | F581 |
| Value-based optimization Day 7 ROAS window | 7 days | TikTok IAA value-based optimization; ad revenue within 7 days after install | 2026-12-05 | F581 |
| Web VBO qualifying event window | 7 days | Web value-based optimization; any 7 consecutive days | 2026-12-05 | F439 |

Sources: F4, F6, F14, F325, F433–F581

## Audiences and targeting

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| Accepted email column headers in Customer File | Email, Email_SHA 256 | Customer File email column header | 2026-12-05 | F582 |
| Accepted MAID column headers in Customer File | MAID, MAID_MD5, MAID_SHA 256 | Customer File MAID column header | 2026-12-05 | F583 |
| Accepted MAID value types | GAID (Android) or IDFA (iOS) | Customer File MAID values | 2026-12-05 | F583 |
| Accepted phone number format in Customer File | E164 format with + and country code | Customer File phone numbers, SHA 256 hashed; numbers without + or country code also supported | 2026-12-05 | F584 |
| Ad groups with targeting changes allowed in coverage period | 1 ad group | Incentive offer, coverage period | 2026-12-05 | F437 |
| Age 13-17 targeting restriction in listed regions | 13 to 17 years | Ad groups using targeting not supported for ages 13-17 in US, Latin America, EEA, UK, Switzerland or Canada | 2026-12-17 | F585 |
| Age below which no ads are delivered | 14 years | Ads delivered to audiences in Quebec, Canada | 2026-12-05 | F586 |
| Age below which no ads are delivered | 14 years | Ads delivered to audiences in Indonesia | 2026-12-05 | F587 |
| Age below which no ads are delivered | 14 years | Ads delivered to audiences in South Korea | 2026-12-05 | F588 |
| Age below which no ads are delivered | 14 years | Ads delivered to audiences in Florida, United States | 2026-12-05 | F589 |
| Age below which no ads are delivered | 16 years | Ads delivered to audiences in Australia | 2026-12-05 | F590 |
| Age below which some targeting settings are unavailable | 18 years | Interest targeting for audiences under 18 | 2026-12-05 | F591 |
| Age floor for audience size estimate | 18 years | Audience size estimate excludes users under 18 | 2026-12-05 | F592 |
| Age group options for ad groups | AGE_13_17, AGE_18_24, AGE_25_34, AGE_35_44, AGE_45_54, AGE_55_100 years | age_groups setting in ad groups | 2026-12-17 | F593 |
| Age group that removes Reach Estimator forecast | 13 to 17 years | Reach Estimator for Brand Auction, when this demographic is selected | 2026-12-05 | F594 |
| Audience About to Expire threshold | 60 days | Custom audiences with 60 days or less before expiration date | 2026-12-05 | F595 |
| Audience breadth threshold, fairly broad | 80% | Targeting; TikTok testing definition of audience covering over this share of potential users in a country | 2026-12-05 | F596 |
| Audience Controls minimum age | 18 or 25 years | Audience Controls in Ads Manager | 2026-12-05 | F597 |
| Audience expiry label update delay | 24 hours | Audience expiry label after a modification | 2026-12-05 | F598 |
| Audience expiry lookback | 12 months | Audiences not applied to an active ad group or modified in the last 12 months | 2026-12-05 | F599, F600 |
| Audience Insights active-user window | 30 days | Audience Insights, TikTok users active in the last 30 days | 2026-12-05 | F601, F602 |
| Audience Insights filter, maximum countries or regions | 5 countries or regions | Audience Insights filters | 2026-12-05 | F603 |
| Audience Insights filter, minimum locations required | 1 location | Audience Insights filters; at least one location is required | 2026-12-05 | F603 |
| Audience processing time through the API, SLA | 48 hours | Business API: About Streaming API page; IDs are processed asynchronously, for both the Customer File API and the Streaming API | 2026-12-18 | F2011 |
| Audience size estimate look-back window | 30 days | Audience size estimate, people shown ads in TikTok apps | 2026-12-05 | F604 |
| Audience Suggestions age range | 25 to 55+ years | Audience Suggestions under automatic targeting, upgraded Smart+ experience | 2026-12-05 | F605 |
| Audiences per account through the API, maximum | 400 audiences | Business API: About Streaming API page (Customer File API and Streaming API) and audience management FAQ page (Customer File Creation API). Offline activity audiences are on the row 'Custom audiences per account, maximum at one time' | 2026-12-18 | F2011, F2012 |
| Behavior targeting creator follow and view lookback | 90 days | Behavior targeting users who follow and viewed home pages of a TikTok Creator type | 2026-12-05 | F606 |
| Behavior targeting recent time frame | 7 or 15 days | Behavior targeting general recent time frame; interest targeting is not covered | 2026-12-05 | F607 |
| Behavior targeting video engagement lookback | 15 days | Behavior targeting from engagement with organic video content | 2026-12-05 | F608 |
| Behavioural action period options | 0, 7, 15 days | Behavioural targeting action_scene in /adgroup/create/ | 2026-12-17 | F609 |
| Branding ad minimum age for TikTok Shop call to action | 18 years | Branding ads with a call to action to a TikTok Shop; audiences aged 18 and over | 2026-12-05 | F610 |
| Broad audience period, recommended | 30 days | Automotive Ads, first period of a campaign | 2026-12-05 | F611 |
| Business Account Audience lookback window | 7, 14 or 30 days | Business Account Audience, including the 2-second video view event | 2026-12-05 | F612, F613 |
| Canada postcode prefix length for location targeting | 3 characters | Canada location targeting; use the 3-letter prefix such as L6V | 2026-12-05 | F614 |
| Community Guidelines good standing period to join Branded Mission | 30 days | Branded Mission creators | 2026-12-05 | F615 |
| Countries where Keyword Planner is available | 12 countries | Search Ads Campaigns targeting listed countries, including United States and United Kingdom | 2026-12-05 | F616 |
| Creator matches returned per AI search, maximum | 200 creator matches | TikTok One Creator AI Search | 2026-12-05 | F617 |
| Creator recommendations per search, maximum | 20 recommendations | TikTok One Creator Marketing Agent | 2026-12-05 | F618 |
| Custom audience change window affecting size estimate | 24 hours | Audience size estimate, custom audience created or modified | 2026-12-05 | F619 |
| Custom Audience minimum size for auto-refresh | 1,000 people | Custom Audiences; auto-refresh may not be available below this size | 2026-12-05 | F620 |
| Custom audience size needed to target in an ad group, minimum | 1,000 people | Custom audiences in ad groups; also file-uploaded audiences in Hightouch | 2026-12-05 | F621, F622 |
| Custom audiences per account, maximum at one time | 400 custom audiences | Offline activity audiences, per account | 2026-12-05 | F623 |
| Custom retargeting action window | 1 to 180 days | Custom retargeting actions VIEW_PRODUCT, ADD_TO_CART and PURCHASE | 2026-12-17 | F624 |
| Custom targeting age range | 13 to 55+ years | Custom targeting, upgraded Smart+ experience | 2026-12-05 | F625 |
| Customer File API file size, maximum | 250 MB | Business API: About Streaming API and audience management FAQ pages; per file through the API. TikTok Ads Manager uploads are on the row 'Customer File maximum file size' | 2026-12-18 | F2009, F2012 |
| Customer File API upload rate limit | 1 QPS per advertiser account | Business API: About Streaming API page, Customer File API column: file upload, audience creation and audience update each have this limit | 2026-12-18 | F2009 |
| Customer File hashing methods accepted | MD5 and SHA256 | Customer File custom audiences, identifiers hashed before upload | 2026-12-05 | F626 |
| Customer File hashing methods accepted | SHA 256 or MD5 | Customer File audiences with MAID values | 2026-12-05 | F627 |
| Customer File identifier letter case before hashing | all uppercase or all lowercase | Customer File identifiers, including MAID values | 2026-12-05 | F626, F627 |
| Customer File maximum file size | 1 GB | Customer File custom audience uploads | 2026-12-18 | F628, F629, F2012 |
| Customer File minimum number of entries | 1,000 entries | Customer File custom audiences | 2026-12-05 | F630 |
| Device price range step size | 50 | device_price_ranges in /adgroup/create/; upper limit raised in multiples of 50 | 2026-12-17 | F631 |
| Excluded audiences per Customer Lifecycle Strategy campaign, maximum | 20 audiences | Business API: Customer Lifecycle Strategy page | 2026-12-18 | F2014 |
| Fairly Broad audience reach, minimum share of country user accounts | 80% | Audience Estimator reach of a country's total user accounts | 2026-12-05 | F632 |
| Fairly broad audience threshold, share of potential users | 80% | Targeting: audience counted as fairly broad when it includes over this share of users in a country | 2026-12-05 | F633 |
| Hashed email format rule | no spaces, all lowercase, SHA 256 | Customer File email identifiers | 2026-12-05 | F582, F634 |
| Header repeats allowed in a multi-ID-type Customer File, maximum | 3 times | Customer File that holds multiple ID types | 2026-12-05 | F635 |
| Household income targeting options, share of ZIP codes | TOP5, TOP10, TOP10_25, TOP25_50% of ZIP codes | household_income in /adgroup/create/, Auction ads on TikTok placement in the US | 2026-12-17 | F636 |
| ISP list location IDs per request, maximum | 1000 location IDs | Business API: /tool/targeting/list/ with scene ISP; the returned ISP IDs go into isp_ids | 2026-12-18 | F2077 |
| Item IDs per Organic Engagement Audience rule, maximum | 10 item IDs | Business API: Create an audience by rule page; used as event source IDs | 2026-12-18 | F2013 |
| Keyword expansion keywords per ad group, maximum | 1,000 keywords | TikTok Shop ads using keyword expansion | 2026-12-05 | F637 |
| Keywords to add for medium or high search volume | 20 keywords | Search Ads; more than this many keywords, with broad match | 2026-12-05 | F638 |
| Live video IDs per Live Engagement Audience rule, maximum | 10 live video IDs | Business API: Create an audience by rule page; used as event source IDs | 2026-12-18 | F2013 |
| Location selections per ad group at a time, maximum | 3,000 location selections | Location targeting per ad group, where available | 2026-12-05 | F639 |
| Lookalike audience groups per Custom Audience source, maximum | 400 lookalike audience groups | Lookalike audiences built from the same Custom Audience source | 2026-12-05 | F640 |
| Lookalike lookback window options | 7, 14, 30, 60, 90, 180 days | Lookalike audiences, retention_days | 2026-12-17 | F641 |
| Lookalike source audience minimum size | 1,000 users | Source audience for creating a lookalike audience | 2026-12-05 | F642 |
| Lookback window for PDP View, Add To Cart and Checkout audiences | 30 days | Live shopping ads audiences for repeat buyers unlikely to buy again | 2026-12-05 | F643 |
| Lookback window options, offline activity audience | 7, 14, 20, 60, 90 or 180 days | Offline activity audiences, Include setting | 2026-12-05 | F644 |
| Maximum keyword length, Search Ads | 80 characters | Search Ads keywords with PRECISE_WORD, PHRASE_WORD or BROAD_WORD match type | 2026-12-17 | F645 |
| Maximum keywords per Search Ads ad group | 1,000 keywords | Search Ads Campaigns; search_keywords is required | 2026-12-17 | F645 |
| Maximum location and ZIP code IDs per ad group | 3,000 IDs | location_ids and zipcode_ids combined, /adgroup/create/ | 2026-12-17 | F646 |
| Maximum saved audiences | 100 audiences | Saved audiences in an ad account | 2026-12-05 | F647 |
| Minimum age for age targeting in Special Ad Categories | 18 years | Special Ad Category ads; age targeting limited to 18+ | 2026-12-05 | F648 |
| Minimum age for Promote users | 18 years | Promote for lead generation and Promote for other messaging apps | 2026-12-05 | F649, F650 |
| Minimum age for TopReach targeting | 18 years | TopReach campaigns; supports only age 18+ targeting | 2026-12-05 | F651 |
| Minimum age for Video Shopping Ads targeting | 18 years | Video Shopping Ads targeting, age selection | 2026-12-05 | F652 |
| Minimum age range, automatic targeting with audience controls | 18 to 25 years | Automatic Targeting with Audience Controls, upgraded Smart+ experience | 2026-12-05 | F653 |
| Minimum age setting in Advanced settings | 18 or 25 years | Smart lead generation campaigns | 2026-12-05 | F654 |
| Minimum age to join TikTok One as a creator | 18 years | TikTok One creators | 2026-12-05 | F655 |
| Minimum audience age for GMV Max campaigns | 18 years | Product and LIVE GMV Max campaigns; users under 18 excluded | 2026-12-17 | F656, F657 |
| Minimum audience age for LIVE Shopping Ads | 18 years | LIVE Shopping Ads audience age selection | 2026-12-05 | F658 |
| Minimum creator age for Branded Mission | 18 years | Branded Mission creators, except regions with their own rule | 2026-12-05 | F659 |
| Minimum creator age for Branded Mission in Indonesia | 21 years | Branded Mission creators in Indonesia | 2026-12-05 | F660 |
| Minimum creator age for Branded Mission in Japan | 20 years | Branded Mission creators in Japan | 2026-12-05 | F661 |
| Minimum creator age for Branded Mission in Korea | 19 years | Branded Mission creators in Korea | 2026-12-05 | F662 |
| Minimum followers to join Branded Mission | 1,000 followers | Branded Mission creators | 2026-12-05 | F663 |
| Minimum location or ZIP code IDs per ad group | 1 ID | /adgroup/create/, at least one of location_ids or zipcode_ids must be set | 2026-12-17 | F646 |
| Minimum matched users before a Custom Audience can be used | 1,000 users | Custom Audiences in ad groups; customer-file audiences count matched identifiers | 2026-12-05 | F664–F666 |
| Minimum TikTok audience size for EEA, CH or UK ad groups | 1,000 people | Ad groups targeting any EEA, Switzerland or UK country | 2026-12-05 | F667, F668 |
| Minimum video views in last 30 days to join Branded Mission | 1,000 video views | Branded Mission creators | 2026-12-05 | F669 |
| Minimum videos posted in last 30 days to join Branded Mission | 3 videos | Branded Mission creators | 2026-12-05 | F670 |
| Negative keywords per ad group, maximum | 10,000 keywords | Search ads ad groups | 2026-12-05 | F671 |
| Negative keywords per campaign, ad group or ad level, maximum | 10,000 negative keywords | Each of the campaign, ad group and ad levels | 2026-12-05 | F672 |
| Negative keywords total across all levels, maximum | 30,000 negative keywords | Total across campaign, ad group and ad levels | 2026-12-05 | F672 |
| Positive keywords per ad group, maximum | 1,000 keywords | Search ads ad groups | 2026-12-05 | F673 |
| Positive plus negative keywords per ad group, maximum | 11,000 keywords | Search ads ad groups, combined total | 2026-12-05 | F674 |
| Pre-campaign publisher list size | 100 publishers | Pangle pre-campaign publisher list, Top 100 by historical impressions | 2026-12-05 | F675 |
| Profiles addable to exclusion list per action maximum | 500 profiles | Profile Feed Exclusion List, one action | 2026-12-05 | F676 |
| Public organic and LIVE video audience lookback windows | 7, 14, 30 days | Public organic and LIVE video engagement audiences; other windows need a request form | 2026-12-05 | F677 |
| Recent buyers excluded from shopping audiences | 7 days | Live shopping ads audiences; exclude buyers from the last N days | 2026-12-05 | F643 |
| Recommended campaign duration for Custom Audience Enhancement | 15 days | Custom Audience Enhancement campaigns | 2026-12-05 | F678 |
| Recommended followers before using Business Account Audience, minimum | 10,000 followers | Business Account Audience | 2026-12-05 | F679 |
| Recommended interest categories to avoid as creative themes | 10 categories | Bottom 10 interest categories, audience insights guidance | 2026-12-05 | F680 |
| Recommended minimum audience size, app retargeting | 30,000 users | App retargeting custom audiences | 2026-12-05 | F681 |
| Recommended minimum matched audience, app retargeting | 5,000 users | App retargeting custom audiences | 2026-12-05 | F681 |
| Recommended monthly searches per ad group, minimum | 1M searches per month | Search ads when search volume label is not shown for the industry | 2026-12-05 | F682 |
| Recommended relevant keywords per ad group, minimum | 20 keywords | Search ads;  applies when search volume label is medium or low | 2026-12-05 | F683–F685 |
| Relevant keywords to start TopSearch campaign, minimum | 20 keywords | TopSearch campaigns | 2026-12-05 | F686 |
| Retargeting lookback days options | 1, 2, 3, 7, 14, 30, 60, 90, 180 days | Shopping ads retargeting, shopping_ads_retargeting_actions_days | 2026-12-17 | F624 |
| Shop Activity audience action lookback windows | 7, 14, 30, 60, 90, 180 days | Shop Activity audience actions | 2026-12-05 | F687 |
| Smart+ default minimum age | 18 years | Duplicating a manual campaign into Smart+ when manual minimum is below 25 | 2026-12-05 | F688 |
| Smart+ minimum age when manual campaign minimum is 25 or higher | 25 years | Duplicating a manual campaign into Smart+ | 2026-12-05 | F688 |
| Streaming API audience IDs per request, maximum | 10 audience IDs | Business API: About Streaming API page, Streaming API column | 2026-12-18 | F2010 |
| Streaming API high-volume advertiser, IDs uploaded to ad accounts, minimum | 5 million IDs | Business API: About Streaming API page; a high-volume advertiser condition, together with a real-time refresh need | 2026-12-18 | F2008 |
| Streaming API high-volume advertiser, monthly spend, minimum | USD $10k | Business API: About Streaming API page; a high-volume advertiser condition | 2026-12-18 | F2008 |
| Streaming API IDs per day per advertiser account, maximum | 1 billion IDs | Business API: About Streaming API page; user or device IDs, Streaming API column | 2026-12-18 | F2010 |
| Streaming API segment creation rate limit | 1 QPS per advertiser account | Business API: About Streaming API page, Streaming API column | 2026-12-18 | F2010 |
| Streaming API segment mapping rate limit | 5000 QPS per advertiser account | Business API: About Streaming API page, Streaming API column | 2026-12-18 | F2010 |
| Suggested minimum keywords per ad group | 20 keywords | Search ads ad groups; TikTok suggests this minimum | 2026-12-05 | F689 |
| TikTok Ad Network block list size, maximum | 10,000 bundle IDs | TikTok Ad Network block list | 2026-12-05 | F690 |
| Under-18 targeting and delivery limit threshold | 18 years | Under-18 limits in North America, Latin America, EEA, Switzerland, UK, Indonesia and Turkey | 2026-12-05 | F691 |
| Under-18 targeting restriction threshold | 18 years | Gender, spending power, household income, interests, behaviors and postal code targeting when audience includes under-18s | 2026-12-05 | F692 |
| Under-18 targeting restriction threshold | 18 years | Some targeting and campaign options when audience includes under-18s in certain locations | 2026-12-05 | F693 |
| Under-18 targeting restriction threshold | 18 years | Mixed-age audiences in listed locations, where only generic ads reach under-18s | 2026-12-05 | F694 |
| Under-18 targeting restriction threshold | 18 years | Lead Generation and Sales TikTok Shop objectives when reaching under-18s | 2026-12-05 | F695 |
| Under-18 targeting restriction threshold | 18 years | Detailed targeting in mixed-age audiences, applies only to audiences 18 or older | 2026-12-05 | F696 |
| Usual generation time for lookalike and custom audiences | 24-48 hours | Lookalike, engagement and customer-file audiences, after creation or upload | 2026-12-05 | F697–F700 |
| Video Ads engagement audience lookback windows | 7, 14, 30, 60, 90, 180 days | Video Ads engagement audiences | 2026-12-05 | F701 |
| Video-interaction targeting period set through the API | 0, 7 or 15 days | Business API: /adgroup/create/ with action_scene VIDEO_RELATED; Ads Manager uses 15 days and does not let you choose. Behavior targeting time frames from the Help Center are on the row 'Behavior targeting recent time frame' | 2026-12-18 | F2076 |
| Videos per Video Exclusion List upload or addition, maximum | 200,000 videos | Video Exclusion List, at one time | 2026-12-05 | F702 |
| Videos selectable for a video engagement audience, maximum | 50 videos | Video-based engagement audience | 2026-12-05 | F703 |
| Zip code digits in bulk upload | 5 digits | Zip code targeting bulk upload; zip+4 truncated to first 5 digits | 2026-12-05 | F704 |

Sources: F437, F582–F704

## Creative, formats and text

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| Accepted ad video aspect ratios | 9:16, 1:1, 16:9 | All ad videos under the ad format policy | 2026-12-05 | F705 |
| Accepted brand picture formats | JPG, JPEG or PNG | Branded Mission brand pictures | 2026-12-05 | F706 |
| Accepted Branded Mission icon formats | PNG, JPG or JPEG | Branded Mission icon | 2026-12-05 | F707 |
| Accepted creative format | video | Growth Max Mini Games and Mini Drama campaigns | 2026-12-05 | F708, F709 |
| Accepted Display Card image formats | .jpg, .jpeg or .png | Display Card images | 2026-12-05 | F710 |
| Accepted dynamic template opening and end scene file types | MP4, MOV, FLV, MKV, WebM | Dynamic video package templates | 2026-12-05 | F711 |
| Accepted example video formats | MP4, MPEG, 3GP, AVI or MOV | Branded Mission example videos | 2026-12-05 | F712 |
| Accepted file format for custom catalog video templates | Lottie | Custom catalog video templates | 2026-12-05 | F713 |
| Accepted image format for catalog product image links | JPG or PNG | Image links in catalog product parameters | 2026-12-05 | F714 |
| Accepted image format for flight image_link | JPG/JPEG or PNG | Flight image_link images in travel catalog | 2026-12-05 | F715 |
| Accepted image format for streaming catalog images | JPG/JPEG or PNG | Streaming catalog images | 2026-12-05 | F716 |
| Accepted image format for travel hotel and destination images | JPG or PNG | Hotel and destination image_link in travel catalog | 2026-12-05 | F717 |
| Accepted official music file formats | MP3 or WAV | Official music in Branded Effects | 2026-12-05 | F718 |
| Accepted profile image file types | .jpg, .jpeg or .png | Global App Bundle profile image | 2026-12-05 | F719 |
| Accepted profile photo file formats | .jpg, .jpeg or .png | Profile photos for reservation in-feed and TopView ads | 2026-12-05 | F720, F721 |
| Accepted Push video file formats | .mp4, .mov, .mpeg or .3gp | Non-Spark and Spark Ads Push videos in reservation in-feed and TopView | 2026-12-05 | F722, F723 |
| Accepted Quick Effect image formats, alpha stage | PNG, JPEG or JPG | Quick Effect images in the alpha stage | 2026-12-05 | F724 |
| Accepted video file types | .mp4, .mov, .mpeg, .avi | Global App Bundle video | 2026-12-05 | F725 |
| Accepted video package file formats | MP4, MOV | Video package templates, opening and end scenes | 2026-12-05 | F726 |
| Account name length, maximum, Chinese Japanese Korean | 10 characters | In-feed ads; account name shows on one line | 2026-12-05 | F727 |
| Account name length, maximum, other languages | 20 characters | In-feed ads; account name shows on one line | 2026-12-05 | F727 |
| Active ad groups per ad account, recommended | 3 to 5 active ad groups | Auction ads, per ad account | 2026-12-05 | F728 |
| Ad caption lines shown by default | 2 lines | Multi-link ads; longer text hidden behind expand button | 2026-12-05 | F729 |
| Ad creatives per ad group, recommended | 3 to 5 ad creatives | Video Shopping Ads with TikTok Shop, per ad group | 2026-12-05 | F730 |
| Ad description length, Asian characters | 1 to 50 characters | Global App Bundle ad descriptions | 2026-12-05 | F731 |
| Ad description length, Latin letters | 1 to 100 letters | Global App Bundle ad descriptions | 2026-12-05 | F731 |
| Ad group name length, maximum | 512 characters | Ad group names | 2026-12-05 | F732, F733 |
| Ad image file size, recommended maximum | 50 MB | Business API: /file/image/ad/upload/ image_file; total pixel count not above 3,686,400 (1440 x 2560) | 2026-12-18 | F2017 |
| Ad preview duration | 24 hours | Ad previews on mobile devices | 2026-12-05 | F734 |
| Ad texts per ad in bulk import, maximum | 5 ad texts | Bulk Import and Export for Smart+ campaigns | 2026-12-05 | F735 |
| Ad usage approval period for creator content | 365 days | Content Suite creator content: one-click invitations and video-level authorization | 2026-12-05 | F736, F737 |
| Ad versions per ad group, recommended | 3 to 5 ad versions | Auction ads, per ad group | 2026-12-05 | F728 |
| Ad video file size, recommended maximum | 500 MB | Business API: /file/video/ad/upload/ video_file; ratios 9:16, 16:9 and 1:1. video_url files should better be within 10MB | 2026-12-18 | F2018 |
| Additional videos requestable from creator, maximum | 5 videos | TikTok One physical product campaigns; only after previous video passes review | 2026-12-05 | F738 |
| Additional videos uploaded when raising budget or seeing fatigue | 2 to 5 videos | Value-Based Optimization app campaigns | 2026-12-05 | F739 |
| Ads per ad group maximum | 50 ads | Ad groups; not Reach and Frequency buying, Smart Creative or split tests | 2026-12-05 | F740, F741 |
| Ads per ad group maximum, TopView | 20 ads | TopView campaigns, per ad group; also: Ad groups under RF_REACH campaigns, or PRODUCT_SALES campaigns with STORE source | 2026-12-17 | F742, F743 |
| Ads per Reach & Frequency ad group, maximum | 20 ads | Reach & Frequency campaign ad groups | 2026-12-05 | F744 |
| Ads using one TikTok account's posts at one time, maximum | 1,000 ads | Each TikTok account, as of March 28, 2022 update | 2026-12-05 | F745 |
| Advertiser name length, maximum | 24 characters | English characters; Branded Mission advertiser name | 2026-12-05 | F746 |
| AI-suggested creatives selected by Generate with AI, maximum | 10 creatives | Generate with AI in Ads Manager | 2026-12-05 | F747 |
| Allowed aspect ratios for Smart Video | 9:16, 16:9 or 1:1 | Smart Video ads | 2026-12-05 | F748 |
| Allowed durations for Smart Video | 10, 20 or 30 seconds | Smart Video ads | 2026-12-05 | F749 |
| Allowed video duration | 5 to 60 seconds | Global App Bundle video | 2026-12-05 | F750 |
| App labels needed for Layout 1, minimum | one | Download Card Layout 1 | 2026-12-05 | F751 |
| App labels needed for Layout 2, minimum | 2 app labels | Download Card Layout 2 | 2026-12-05 | F752 |
| App labels shown on Download Card, maximum | 2 app labels | Download Card; with more than 2 labels the system shows 2 recommended labels | 2026-12-05 | F753, F754 |
| App name length, Asian characters | 2 to 20 characters | Global App Bundle ads | 2026-12-05 | F755 |
| App name length, Latin letters | 4 to 40 letters | Global App Bundle ads | 2026-12-05 | F755 |
| Approved active creatives for Reserved status, minimum | one | Reach & Frequency ad groups | 2026-12-05 | F575 |
| Asset groups in upgraded Smart+ creative section, maximum | 50 asset groups | Upgraded Smart+ campaigns | 2026-12-05 | F756 |
| Audio effect insertion window, Automate Creative | 15 seconds | Automate Creative; audio effects at key points in first seconds of video | 2026-12-05 | F757 |
| Auto Mode prompt-to-video time, approximate | 5–10 minutes | Symphony Agent Auto Mode, prompt to video time. **One page gives two figures** (`how-to-use-auto-mode-in-symphony-agent`) | 2026-12-05 | F758 |
| Auto Mode prompt-to-video time, approximate | 5–6 minutes | Symphony Agent Auto Mode, prompt to video time. **One page gives two figures** (`how-to-use-auto-mode-in-symphony-agent`) | 2026-12-05 | F759 |
| Automotive carousel final slide sizes | 1200*628px, 640*640px or 720*1080px pixels | Automotive ads carousel final slide | 2026-12-05 | F760 |
| Automotive horizontal video minimum size | 960*540px pixels | Automotive ads horizontal video | 2026-12-05 | F761 |
| Automotive horizontal video ratio | 16:9 | Automotive ads horizontal video | 2026-12-05 | F761 |
| Automotive product image accepted formats | .jpg, .jpeg or .png | Automotive ads product images | 2026-12-05 | F762 |
| Automotive product image minimum size | 450*450px pixels | Automotive ads product images | 2026-12-05 | F763 |
| Automotive product image preferred size | 800*600px pixels | Automotive ads product images, preferred | 2026-12-05 | F764 |
| Automotive product image recommended ratio | 4:3 | Automotive ads product images | 2026-12-05 | F764 |
| Automotive recommended vertical video ratio | 9:16 | Automotive ads vertical video | 2026-12-05 | F765 |
| Automotive square video minimum size | 640*640px pixels | Automotive ads square video | 2026-12-05 | F766 |
| Automotive square video ratio | 1:1 | Automotive ads square video | 2026-12-05 | F766 |
| Automotive vertical video minimum size | 540*960px pixels | Automotive ads vertical video | 2026-12-05 | F765 |
| Automotive video accepted formats | .mp4, .mov, .mpeg, .3gp, .avi | Automotive ads video | 2026-12-05 | F767 |
| Automotive video bitrate, minimum | 516 kbps | Automotive ads video | 2026-12-05 | F768 |
| Automotive video end card size | 800*600px pixels | Automotive ads video end card | 2026-12-05 | F769 |
| Automotive video file size, maximum | 500 MB | Automotive ads video | 2026-12-05 | F770 |
| Automotive video length, allowed range | 5 to 60 seconds | Automotive ads video | 2026-12-05 | F771 |
| Automotive video length, recommended range | 21 to 34 seconds | Automotive ads video | 2026-12-05 | F771 |
| Batch Spark video code authorization, maximum at one time | 20 video codes | Spark Ads batch authorization for Smart campaigns and Spark Ads guide | 2026-12-05 | F772, F773 |
| Boosted videos per Branded Mission, maximum | 45 videos | Branded Mission; stopped videos still count toward the limit | 2026-12-05 | F774, F775 |
| Brand logo display time in creator videos, minimum | 1 second | Optional Branded Mission brand requirement; logo must show for more than this | 2026-12-05 | F776 |
| Brand name length for brand safety checks, maximum | 20 characters | English characters; brand name used in brand safety checks | 2026-12-05 | F777 |
| Brand name length, Asian characters | 1 to 10 characters | Global App Bundle ads | 2026-12-05 | F778 |
| Brand name length, Latin letters | 2 to 20 letters | Global App Bundle ads | 2026-12-05 | F778 |
| Brand partner tag pre-authorization period for Spark Ads | 60 days | Brand partner tag in content disclosure settings, by default | 2026-12-05 | F779 |
| Brand safety logo file size, maximum | 1,024 KB | Brand safety logo files | 2026-12-05 | F780 |
| Branded Effect hint text length limit | 24 characters | Branded Effect hint text, English, recommended to show in top row. **Similar rows give different figures**; this figure: TikTok page `tiktok-branded-effect-asset-commercial-benefits-specs` | 2026-12-05 | F781 |
| Branded Effect hint text length limit | 48 characters | Branded Effect hint text, English, maximum. **Similar rows give different figures**; this figure: TikTok page `tiktok-branded-effect-asset-commercial-benefits-specs` | 2026-12-05 | F782 |
| Branded Effect icon corner radius | 20 pixels | Branded Effect icon | 2026-12-05 | F783 |
| Branded Effect icon design canvas size | 162 by 162 pixels | Branded Effect icon | 2026-12-05 | F783 |
| Branded Effect icon safe area size | 144 by 144 pixels | Branded Effect icon | 2026-12-05 | F783 |
| Branded Effect name length limit | 18 characters | Branded Effect name, English, recommended to show in top row on major mobile devices | 2026-12-05 | F784 |
| Branded Effect name length limit | 30 characters | Branded Effect name, English, maximum | 2026-12-05 | F785 |
| Branded effect trigger distance from camera | 0.3 to 1.5 meters | Branded effect triggers in general; facial triggers have their own range, so this is not a conflict | 2026-12-05 | F786 |
| Branded Mission description length, maximum | 150 characters | English characters; Branded Mission description. **One page gives two figures** (`branded-mission-ad-specs`) | 2026-12-05 | F787 |
| Branded Mission description length, maximum | 300 characters | English characters; Branded Mission description. **One page gives two figures** (`branded-mission-ad-specs`) | 2026-12-05 | F788 |
| Branded Mission icon file size, maximum | 500 KB | Branded Mission icon file | 2026-12-05 | F789 |
| Branded Mission icon size | 240 x 240 pixels | Branded Mission icon | 2026-12-05 | F790 |
| Branded Mission name length, maximum | 70 characters | English characters; Branded Mission name | 2026-12-05 | F791 |
| Bulk import file size, maximum | 2 MB | Bulk ad import files | 2026-12-05 | F792 |
| Bulk import rows, maximum | 500 rows | Bulk ad import files, as listed in the guide | 2026-12-05 | F792 |
| Bulk import rows, recommended | 500 rows | Bulk ad import; guide allows any number of rows and recommends this, no hard cap stated | 2026-12-05 | F793 |
| Candidate video boost window | 6-12 hours | Branded Mission candidate videos; boost immediately or within this window | 2026-12-05 | F794 |
| Caption length maximum, other languages | 100 characters | Non-Spark and Spark Ads Push captions in TopView, non-CJK languages | 2026-12-05 | F795, F796 |
| Caption length to avoid See more, CN/JP/KR | 50 characters | TopView captions in Chinese, Japanese or Korean | 2026-12-05 | F795 |
| Caption lines shown before See more | 4 lines | TopView captions; longer text hidden behind See more | 2026-12-05 | F797 |
| Caption recommended maximum length | 35 characters | Streaming ads captions, hidden once Media Cards scroll | 2026-12-05 | F798 |
| Card image aspect ratio | 2:3 | Streaming ads Card images and Media Card image assets | 2026-12-05 | F799, F800 |
| Card image minimum size | 500x750 pixels | Streaming ads Card images | 2026-12-05 | F800 |
| Cards pulled into Image Catalog Carousel | 2 to 10 cards | Image Catalog Carousel ads | 2026-12-05 | F801 |
| Carousel end card resolution options | 1200 x 628, 640 x 640, 720 x 1080 pixels | Carousel end card in automotive ads campaigns | 2026-12-05 | F802 |
| Carousel image index range, video shopping ad carousels | 0 to 9 | carousel_image_index, additional product image in VSA carousel ads | 2026-12-17 | F803 |
| Carousel image text, recommended maximum | 10 words | Carousel images in travel ads, about this many words or fewer | 2026-12-05 | F804 |
| Carousel music upload size, maximum | 10M | Carousel music uploads in MP3 format, TikTok and TikTok Ad Network placements | 2026-12-05 | F805, F806 |
| Character count per emoji in Non-Spark Ads captions | 2 characters | Non-Spark Ads captions | 2026-12-05 | F807 |
| Combined length of three clickable disclaimer link titles, maximum | 40 characters | Clickable ad disclaimers in Ads Manager | 2026-12-05 | F808 |
| Commercial Sounds shown at one time, maximum | 10,000 Commercial Sounds | Commercial Music Library display | 2026-12-05 | F809 |
| Competitor name length, maximum | 20 characters | English characters; Branded Mission competitor names | 2026-12-05 | F810 |
| Competitors supported, maximum | 5 competitors | Branded Mission brand safety competitor names and logos | 2026-12-05 | F811 |
| Consecutive days same creative may not run | 2 consecutive days | TopView or Takeover ad creatives | 2026-12-05 | F812 |
| Conversions for a top performing video over past 28 days | 10 conversions | Google Analytics optimization split test video selection | 2026-12-05 | F813 |
| Countdown Sticker display format switch threshold | 72 hours | Countdown Sticker; days-hours-minutes above, hours-minutes-seconds below | 2026-12-05 | F814 |
| Countdown Sticker title length maximum | 27 characters | Countdown Sticker title in Chinese, Japanese or Korean | 2026-12-05 | F815 |
| Countdown Sticker title length maximum | 54 characters | Countdown Sticker title, English | 2026-12-05 | F815 |
| Cover images for video ads, required count | 1 cover image | Video ads with TT_USER or BC_AUTH_TT identity; cover matches video aspect ratio | 2026-12-17 | F816 |
| Creative assets at setup, minimum | 6 creative assets | Smart+ Web campaigns | 2026-12-05 | F817 |
| Creative assets at setup, range | 4 to 6 creative assets | Smart+ App campaigns when creating | 2026-12-05 | F818 |
| Creatives added at once, recommended maximum | 10 creatives | Smart lead generation campaigns | 2026-12-05 | F819 |
| Creatives from one video, Quick Optimization | 12 creatives | Quick Optimization, one video asset | 2026-12-05 | F820 |
| Creatives per ad, maximum | 50 creatives | Smart+ asset groups and upgraded Smart+ ad groups | 2026-12-05 | F821, F822 |
| Creatives per campaign, minimum | 10 creatives | Growth Max Mini Games and Mini Drama campaigns | 2026-12-05 | F708, F709 |
| Creatives per Promote campaign, maximum | 5 videos or photos | Promote for product purchases and Promote for other messaging apps | 2026-12-05 | F823, F824 |
| Creatives per Smart Performance Campaign, minimum | 3 creatives | Smart Performance Campaigns | 2026-12-05 | F825 |
| Creatives received at once or weekly, maximum | 30 creatives | Creator content at scale | 2026-12-05 | F826 |
| Creator edit requests after platform review, maximum | 5 edit requests | TikTok One creator marketing projects | 2026-12-05 | F827 |
| CTA background color appears after this time | 2 seconds | Reservation and Reach and Frequency in-feed video ads; CTA content is persistent | 2026-12-05 | F828 |
| CTA background color appears after this time | 4, 5, 6 or 7 seconds | Auction oCPM ad groups. **Similar rows give different figures**; this figure: TikTok page `available-timing-of-call-to-action-content-and-background-color` | 2026-12-05 | F829 |
| CTA background color appears after this time | 4 to 8 seconds | Auction Cost per View ad groups. **Similar rows give different figures**; this figure: TikTok page `available-timing-of-call-to-action-content-and-background-color` | 2026-12-05 | F830 |
| CTA background color appears after this time | 5 seconds | Reservation and Reach and Frequency TopView ads | 2026-12-05 | F831 |
| CTA background color appears after this time | 5 seconds | Auction CPM and CPC ad groups; CTA content is persistent | 2026-12-05 | F832 |
| CTA content appears after this time | 3 seconds | Reservation and Reach and Frequency TopView ads | 2026-12-05 | F831 |
| CTA content appears after this time | 3, 4 or 5 seconds | Auction oCPM ad groups. **Similar rows give different figures**; this figure: TikTok page `available-timing-of-call-to-action-content-and-background-color` | 2026-12-05 | F829 |
| CTA content appears after this time | 5 or 6 seconds | Auction Cost per View ad groups. **Similar rows give different figures**; this figure: TikTok page `available-timing-of-call-to-action-content-and-background-color` | 2026-12-05 | F830 |
| Custom app description length | 1 to 49 characters | Download Card custom app description | 2026-12-05 | F833 |
| Custom label cutoff, Primary position | 24 characters | Streaming ads custom labels in Primary position | 2026-12-05 | F834 |
| Custom label cutoff, Secondary position | 22 characters | Streaming ads custom labels in Secondary position | 2026-12-05 | F834 |
| Custom label length per title | 1 to 4 words | Streaming ads custom labels (value proposition or callout) | 2026-12-05 | F835 |
| Custom music track submission lead time, minimum | 10 business days | Branded Buzz campaigns; custom music track before launch | 2026-12-05 | F836 |
| Custom video template duration, below | 16 seconds | Custom video package templates | 2026-12-05 | F837 |
| Custom video template frame rate, maximum | 30 fps | Custom video package templates | 2026-12-05 | F837 |
| Custom video template resolution | 720 by 1280 pixels | Custom video package templates | 2026-12-05 | F837 |
| Default Spark authorization period in Content Suite | 365 days | Spark authorization requests in Content Suite | 2026-12-05 | F838 |
| Description lines shown before collapse | 4 lines | Branded Effect description, until people tap Expand | 2026-12-05 | F839 |
| Destination links in Business Suite, maximum | 100 links | External links added in Business Suite | 2026-12-05 | F840 |
| Destination links per video, maximum | 1 link | Any new or existing video | 2026-12-05 | F840 |
| Display Card image size | 750 x 421 pixels | Display Card in Auction Reach and Frequency; the Business API portfolio page gives the same size for the CARD portfolio image and does not name Reach and Frequency | 2026-12-18 | F841, F2019 |
| Display card size at bottom of ad | 750 x 421 pixels | Display cards in video shopping ads with interactive add-ons (wide by tall) | 2026-12-05 | F842 |
| Download Card app description length range | 1 to 49 characters | Download Cards, customized description for the app | 2026-12-05 | F843 |
| Download Card appears after video starts, delay | 2 seconds | Download Card interactive add-on on video ads | 2026-12-05 | F844 |
| Dreamina Seedance export file formats | MP4 or JPEG | Finished Dreamina Seedance videos exported or downloaded | 2026-12-05 | F845 |
| Dreamina Seedance video length | 4 to 15 seconds | Dreamina Seedance videos, depends on generation mode | 2026-12-05 | F846 |
| Dynamic template opening and end scene length | 1 to 10 seconds | Dynamic video package templates | 2026-12-05 | F711 |
| E-commerce template background image formats | JPEG, PNG or GIF | TikTok One webpage anchor, E-commerce template | 2026-12-05 | F847 |
| E-commerce template background image ratio | 210px wide by 375px high pixels | TikTok One webpage anchor, E-commerce template | 2026-12-05 | F847 |
| E-commerce template background image size, maximum | 2 MB | TikTok One webpage anchor, E-commerce template | 2026-12-05 | F847 |
| Emoji version allowed in Non-Spark Ads captions | 11 emoji version | Non-Spark Ads captions; some may look different or be unsupported on Android | 2026-12-05 | F848 |
| End card image file size, maximum | 10 MB | Business API: Create a portfolio or an end card page, END_CARD; JPG, JPEG or PNG, aspect ratio 9:16, minimum 270 x 480 pixels (recommended 640 x 1138) | 2026-12-18 | F2019 |
| Entertainment template video clip formats | MP4 or MOV | TikTok One webpage anchor, Entertainment template | 2026-12-05 | F849 |
| Entertainment template video clip ratio | 375px wide by 210px high pixels | TikTok One webpage anchor, Entertainment template | 2026-12-05 | F849 |
| Entertainment template video clip size, maximum | 50 MB | TikTok One webpage anchor, Entertainment template | 2026-12-05 | F849 |
| Example video aspect ratio | 9:16 | Branded Mission example videos | 2026-12-05 | F850 |
| Example video bit rate, minimum | 2,500 kbps | Branded Mission example videos; must be higher than this | 2026-12-05 | F851 |
| Example video caption length, maximum | 150 characters | All languages; Branded Mission example video captions | 2026-12-05 | F852 |
| Example video file size, maximum | 100 MB | Branded Mission example videos | 2026-12-05 | F850 |
| Example video resolution, minimum | 720x1280 pixels | Branded Mission example videos | 2026-12-05 | F850 |
| Example video upload window before launch | 12 hours to 7 days | Example videos uploaded to advertiser or creator TikTok account before launch | 2026-12-05 | F853 |
| Example videos per Branded Mission, maximum | 10 videos | Branded Mission example videos | 2026-12-05 | F854 |
| External link text length maximum | 30 characters | Branded Effect external link text, English | 2026-12-05 | F855 |
| Facial trigger distance from camera | 0.3 to 0.5 meters | Branded effect facial triggers | 2026-12-05 | F786, F856 |
| Fatigue check window before pausing videos | 3 to 5 days | Smart Creative videos showing fatigue | 2026-12-05 | F857 |
| File repository retention | 24 hours | Business API: Upload videos, images and music page; temporary file repository, also the time to use a chunked upload's file_id | 2026-12-18 | F2015 |
| File size above which chunked upload is available | 20 MB | Business API: Upload videos, images and music page | 2026-12-18 | F2015 |
| Gaming anchor introductory image ratio | 375px by 210px horizontal or 210px by 375px vertical pixels | Gaming anchor introductory images | 2026-12-05 | F858 |
| Gaming anchor landing page videos, maximum | 18 videos | Gaming anchor landing page | 2026-12-05 | F859 |
| Gaming events on anchor landing page, maximum | 5 events | Gaming anchor landing page | 2026-12-05 | F860 |
| Genre field values, maximum | 5 comma-separated values | Streaming ads genre field | 2026-12-05 | F861 |
| Gesture background music file size | within 1 MB | Business API: Premium Add-ons page; MP3, recommended duration six seconds | 2026-12-18 | F2022 |
| Gesture card CTA button size | 620*168 pixels | Gesture card CTA button design at bottom | 2026-12-05 | F862 |
| Gesture guidance text length, Chinese, Japanese or Korean | 13 characters | Gesture guidance text | 2026-12-05 | F863 |
| Gesture guidance text length, English | 27 characters | Gesture guidance text | 2026-12-05 | F863 |
| Gesture must appear after this many seconds of ad start | 3 seconds | Gesture for Reach and Frequency. **Similar rows give different figures**; this figure: TikTok page `tiktok-interactive-add-on-gesture` | 2026-12-05 | F864 |
| Gesture must appear after this many seconds of ad start | 6 seconds | Gesture for Auction Reach. **Similar rows give different figures**; this figure: TikTok page `tiktok-interactive-add-on-gesture` | 2026-12-05 | F865 |
| Gesture must appear this many seconds before ad end | 5 seconds | Gesture for Reach and Frequency | 2026-12-05 | F864, F865 |
| Gesture pop-up blocked in first seconds of video | 3 seconds | Gesture interactive pop-up | 2026-12-05 | F866 |
| Gesture pop-up blocked in last seconds of video | 5 seconds | Gesture interactive pop-up | 2026-12-05 | F866 |
| Gesture video ad, recommended minimum length | 15 seconds | Business API: Premium Add-ons page | 2026-12-18 | F2022 |
| Gesture video minimum length | 8 seconds | Gesture video | 2026-12-05 | F867 |
| Gesture video preferred length | 15 seconds | Gesture video, 15 seconds or more preferred | 2026-12-05 | F867 |
| Gift Code Sticker code length, maximum | 10 characters | Gift Code Sticker codes in Chinese, Japanese or Korean (different from other-language limit). **Similar rows give different figures**; this figure: TikTok page `tiktok-interactive-add-on-gift-code-sticker` | 2026-12-05 | F868 |
| Gift Code Sticker code length, maximum | 21 characters | Gift Code Sticker codes in languages other than Chinese, Japanese or Korean. **Similar rows give different figures**; this figure: TikTok page `tiktok-interactive-add-on-gift-code-sticker` | 2026-12-05 | F868 |
| Gift Code Sticker name length, maximum | 10 characters | Gift Code Sticker names in Chinese, Japanese or Korean (different from other-language limit). **Similar rows give different figures**; this figure: TikTok page `tiktok-interactive-add-on-gift-code-sticker` | 2026-12-05 | F869 |
| Gift Code Sticker name length, maximum | 20 characters | Gift Code Sticker names in languages other than Chinese, Japanese or Korean. **Similar rows give different figures**; this figure: TikTok page `tiktok-interactive-add-on-gift-code-sticker` | 2026-12-05 | F869 |
| Global App Bundle ad description length | 1-100 characters | Global App Bundle ad descriptions in Latin characters. **Similar rows give different figures**; this figure: TikTok page `global-app-bundle-image-ad-specifications` | 2026-12-05 | F870 |
| Global App Bundle ad description length | 1-50 characters | Global App Bundle ad descriptions in Asian characters. **Similar rows give different figures**; this figure: TikTok page `global-app-bundle-image-ad-specifications` | 2026-12-05 | F870 |
| Global App Bundle app name length | 2-20 characters | Global App Bundle app names in Asian characters. **Similar rows give different figures**; this figure: TikTok page `global-app-bundle-image-ad-specifications` | 2026-12-05 | F871 |
| Global App Bundle app name length | 4-40 characters | Global App Bundle app names in Latin letters. **Similar rows give different figures**; this figure: TikTok page `global-app-bundle-image-ad-specifications` | 2026-12-05 | F871 |
| Global App Bundle brand name length | 1-10 characters | Global App Bundle brand names in Asian characters. **Similar rows give different figures**; this figure: TikTok page `global-app-bundle-image-ad-specifications` | 2026-12-05 | F872 |
| Global App Bundle brand name length | 2-20 characters | Global App Bundle brand names in Latin letters. **Similar rows give different figures**; this figure: TikTok page `global-app-bundle-image-ad-specifications` | 2026-12-05 | F872 |
| Global App Bundle image file size, maximum | 100 MB | Global App Bundle image files | 2026-12-05 | F873 |
| Horizontal carousel image resolution | 1200x628 pixels | Carousel ads, horizontal images | 2026-12-05 | F874 |
| Horizontal Global App Bundle image minimum resolution | 1280*720 pixels | Horizontal 16:9 Global App Bundle image ads | 2026-12-05 | F875 |
| Horizontal travel video aspect ratio | 16:9 | Horizontal travel video ads | 2026-12-05 | F876 |
| Horizontal travel video minimum size | 960*540 pixels | Horizontal travel video ads | 2026-12-05 | F876 |
| Ideal automotive image size | 800x600 pixels | Automotive inventory images | 2026-12-05 | F877 |
| Ideal Instant Page video length, maximum | two | Instant Page video | 2026-12-05 | F878 |
| Image IDs for a single image ad, required count | 1 image ID | Single image ads in /ad/create/ | 2026-12-17 | F803 |
| Images in Standard Carousel | 2 to 35 images | Standard Carousel ads with manually uploaded images | 2026-12-05 | F879 |
| Images per Smart Video, maximum | 20 images | Smart Video ads | 2026-12-05 | F880 |
| IMDb ID length | 7 or 8 characters | Showtimes setup; ID after 'tt' in the IMDb URL | 2026-12-05 | F881 |
| Info card selling point length, maximum | 25 characters | Info card ads; the Business API Create a portfolio page gives the same for each WEB_INFO_CARD selling point | 2026-12-18 | F882, F2020 |
| Info card title length, maximum | 25 characters | Info card ads; longer product titles are cut off; the Business API Create a portfolio page gives the same for the WEB_INFO_CARD title | 2026-12-18 | F883, F2020 |
| Instant Page video size limit | 100 MB | Videos uploaded to an Instant Page | 2026-12-05 | F878, F884, F885 |
| Interactive add-on product card field along bottom of ad | 130 px | Product cards in video ads with interactive add-ons | 2026-12-05 | F886 |
| Interactive add-on product tile space along bottom of ad | 546 px | Product tiles in video ads with interactive add-ons | 2026-12-05 | F887 |
| Inventory card image aspect ratio | 4:3 | Inventory Card images, automotive ads | 2026-12-05 | F888 |
| Key brand element circle diameter in cover image | 260 pixels | Official music cover image, centred circle | 2026-12-05 | F889 |
| Key brand elements centre circle, maximum diameter | 260 pixels | Official music cover photo; key brand elements must sit within the centre circle | 2026-12-05 | F890 |
| Landing page title length maximum | 20 characters | Branded Effect landing page title, English | 2026-12-05 | F891 |
| Live rooms per campaign, DIRECT_LIVE creative | 1 live room | DIRECT_LIVE creative type, one live room per campaign | 2026-12-17 | F892 |
| Logo count per Branded Effect | 1 logo | Branded Effect, only one logo allowed | 2026-12-05 | F893 |
| Logo display area size | 150 by 130 pixels | Logo in a Branded Effect | 2026-12-05 | F893 |
| Logo name length, maximum | 20 characters | English characters; Branded Mission logo name | 2026-12-05 | F894 |
| Low-impression check, video resolution below | 640 x 640 pixels | Video creatives in campaign optimization checklist | 2026-12-05 | F895 |
| Low-quality element maximum share of video | less than half | TopView videos; still pictures and similar elements present for less than this share | 2026-12-05 | F896 |
| Low-quality element must be absent from opening seconds | 3 seconds | TopView videos; still pictures and similar elements | 2026-12-05 | F896 |
| Main brand picture file size, maximum | 10 MB | Each Branded Mission main brand picture | 2026-12-05 | F897 |
| Main brand pictures required, range | 1 to 5 pictures | Branded Mission main brand pictures | 2026-12-05 | F898 |
| Manual Mode prompt-to-video time, approximate minimum | 15+ minutes | Symphony Agent Manual Mode, with confirmations | 2026-12-05 | F758, F759 |
| Maximum ad name length | 512 characters | Ads created with /ad/create/, no emoji | 2026-12-17 | F899, F900 |
| Maximum ad text length | 100 characters | Ads created with /ad/create/, no emoji; each Chinese or Japanese word counts as two | 2026-12-17 | F901 |
| Maximum ad_texts, Search Ads campaigns | 5 texts | Search Ads Campaigns only; ad_text is ignored if both are sent | 2026-12-17 | F901 |
| Maximum auto disclaimer types, automotive carousel inventory ads | 1 disclaimer type | Automotive carousel ads for inventory, auto_disclaimer_types | 2026-12-17 | F902 |
| Maximum campaign name length | 512 characters | Campaign names in /campaign/create/ and Ads Manager, no emoji | 2026-12-17 | F903, F904 |
| Maximum creatives per asset group | 50 creatives | Smart+ asset groups | 2026-12-05 | F905 |
| Maximum images shown in a carousel | 20 images | Carousel ads. **One page gives two figures** (`specifications-for-carousel-ads`) | 2026-12-05 | F906 |
| Images needed in a carousel ad, maximum | 35 images | Carousel ads; the page says a carousel needs between 2 and 35 images | 2026-12-05 | F907 |
| Maximum images in a carousel ad | 35 images | Carousel ads in Ads Manager and standard API carousel ads (CAROUSEL_ADS) | 2026-12-17 | F803, F908 |
| Maximum images in an Instant Page carousel | 10 images | Instant Page carousel | 2026-12-05 | F909 |
| Maximum images when randomization is on | 10 images | Quick Effect with randomization on;  applies to the alpha stage | 2026-12-05 | F910–F912 |
| Maximum product display fields, automotive carousel inventory ads | 2 fields | Automotive carousel ads for inventory, product_display_field_list | 2026-12-17 | F902 |
| Maximum product images for Quick Effect | 10 product images | Quick Effect ads | 2026-12-05 | F913 |
| Maximum profile image file size, below | 50 KB | Global App Bundle profile image | 2026-12-05 | F914 |
| Maximum Quick Effect beta image file size | 3 MB | Quick Effect beta thumbnail and image files | 2026-12-05 | F915 |
| Maximum Quick Effect image size, alpha stage | 1000 x 1000 pixels | Quick Effect images in the alpha stage | 2026-12-05 | F916 |
| Maximum video file size | 500 MB | Global App Bundle video | 2026-12-05 | F917 |
| Maximum video length for sparking | 10 minutes | Spark Ads, organic video used as a Spark Ad | 2026-12-05 | F918 |
| Media Card auto-scroll interval | 4 seconds | Media Card streaming ads, new card from catalog | 2026-12-05 | F919 |
| Media Card video aspect ratio | 9:16 | Streaming ads Media Card video assets | 2026-12-05 | F799 |
| Minimum brand logos for Quick Effect | 1 logo | Quick Effect ads | 2026-12-05 | F913 |
| Minimum brand picture size | 1,000 x 1,000 pixels | Branded Mission ad brand pictures | 2026-12-05 | F920 |
| Minimum horizontal video resolution (16:9) | 1280*720 pixels | Global App Bundle horizontal video, or larger | 2026-12-05 | F921 |
| Minimum image size for catalog images | 500x500 pixels | Travel flight, hotel and destination images; automotive images; square carousel images | 2026-12-05 | F715, F717, F877, F922 |
| Minimum images in a carousel | 2 images | Carousel ads, including carousels built in Creative Library | 2026-12-05 | F907, F923, F924 |
| Minimum images in a standard API carousel ad | 1 image | Standard carousel ads created with /ad/create/ (CAROUSEL_ADS), Spark Ads Push or non-Spark | 2026-12-17 | F803 |
| Minimum images when randomization is off, alpha stage | 1 image | Quick Effect in the alpha stage | 2026-12-05 | F925 |
| Minimum images when randomization is on | 2 images | Quick Effect with randomization turned on, in total | 2026-12-05 | F911 |
| Minimum organic video length for post-roll ads | 60 seconds | Post-roll placement; ad shows at the end of a video longer than 60 seconds | 2026-12-05 | F926 |
| Minimum Quick Effect image size, alpha stage | 100 x 100 pixels | Quick Effect images in the alpha stage | 2026-12-05 | F927 |
| Minimum square video resolution (1:1) | 640*640 pixels | Global App Bundle square video, or larger | 2026-12-05 | F928 |
| Minimum TikTok app version for Only show in ads | 21.3 TikTok app version | Spark Ads Only show in ads feature | 2026-12-05 | F929 |
| Minimum video assets per ad group with a playable ad | 6 video assets | Playable ads in TikTok Ads Manager | 2026-12-05 | F930 |
| New creatives to add without deleting existing, recommended | 2 to 5 creatives | Smart lead generation campaigns | 2026-12-05 | F931 |
| Observation period for most differentiated videos | 3 to 5 days | Smart Creative, first testing of most differentiated videos | 2026-12-05 | F295 |
| Official music cover image file size maximum | 10 MB | Official music cover image in Branded Effects | 2026-12-05 | F718 |
| Official music cover image size | 800 by 800 pixels | Official music cover image in Branded Effects | 2026-12-05 | F889 |
| Official music cover photo size | 300x300 pixels | Official music cover photo | 2026-12-05 | F890 |
| Official music cover photo size, maximum | 1 MB | Official music cover photo | 2026-12-05 | F932 |
| Official music file format | MP3 | Branded Mission official music | 2026-12-05 | F933 |
| Official music length range | 15 seconds to 1 minute | Official music for Branded Mission | 2026-12-05 | F934 |
| Official music track length range | 15 seconds to one minute | Official music tracks in Branded Effects; longer tracks may not work on older app versions | 2026-12-05 | F935 |
| Official song name length maximum | 60 characters | Official music song name in Branded Effects, English; artist name has no limit | 2026-12-05 | F936, F937 |
| Opening seconds that must stay vertical for horizontal trailers | 3 seconds | Horizontal movie trailers in TopView | 2026-12-05 | F938 |
| Out-of-phone billboard video length, recommended | 10 to 15 seconds | TikTok out-of-phone billboard videos; or shorter | 2026-12-05 | F939 |
| Playable assets per ad, maximum | 5 playable assets | Upgraded Smart+ experience with playable ads | 2026-12-05 | F940 |
| Pop-out element CTA length, Chinese, Japanese or Korean, maximum | 13 characters | Pop-out Showcase element CTA in Chinese, Japanese or Korean | 2026-12-05 | F941 |
| Pop-out element CTA length, English, maximum | 27 characters | Pop-out Showcase element CTA in English | 2026-12-05 | F941 |
| Pop-out element may appear only within this many seconds after ad start | 3 seconds | Pop-out Showcase element timing | 2026-12-05 | F942 |
| Pop-out element must end at least this many seconds before ad end | 5 seconds | Pop-out Showcase element timing | 2026-12-05 | F942 |
| Pop-out element position range | X 125-515 and Y 200-710 | Pop-out Showcase element position | 2026-12-05 | F943 |
| Pop-out Showcase badge image size | 448 x 448 pixels, within 1 MB | Business API: Premium Add-ons page; JPG, JPEG, PNG or GIF | 2026-12-18 | F2022 |
| Pop-out Showcase video, minimum length | 8 seconds | Pop-out Showcase video | 2026-12-05 | F944 |
| Pop-out Showcase video, suggested length | more than 15 seconds | Pop-out Showcase video, suggested not required | 2026-12-05 | F944 |
| Preferred inventory card image size | 800x600 pixels | Inventory Card images, automotive ads, preferred size | 2026-12-05 | F888 |
| Preview QR code validity period | 7 days | Mobile ad preview using a QR code | 2026-12-05 | F945 |
| Prime Time video ads shown in a sequence, maximum | 3 video ads | Prime Time 15-minute window; also up to 3 ads from one brand to one user | 2026-12-05 | F946, F947 |
| Product display area size | 150 by 130 pixels | Each product shown in a Branded Effect; any number of products | 2026-12-05 | F948 |
| Product image index range, Instant Product Page | 0 to 9 | page_image_index, only when instant_product_page_used is true | 2026-12-17 | F949 |
| Product images in VSA Carousel | 2 to 20 images | Video Shopping Ads carousel | 2026-12-05 | F950 |
| Product information selling point length | 0 to 25 characters | Product information in ad format variations | 2026-12-05 | F951 |
| Product main image candidates | 1 to 10 images | Product information in ad format variations | 2026-12-05 | F952 |
| Profile image size, key element must stay centred | 66px by 66px | Profile image in in-feed ads; key element must not be cropped | 2026-12-05 | F953 |
| Profile photo centre safe area | 66px*66px pixels | TopView profile photo key element in centre so it is not cropped. **Similar rows give different figures**; this figure: TikTok page `tiktok-reservation-topview` | 2026-12-05 | F954 |
| Profile photo centre safe area | 66x66 pixels | Profile photo key part kept in centre so it is not cropped. **Similar rows give different figures**; this figure: TikTok page `tiktok-reservation-in-feed-ads-reach-frequency` | 2026-12-05 | F955 |
| Profile photo file size maximum | 50 KB | Profile photos for reservation in-feed and TopView ads | 2026-12-05 | F721, F956 |
| Profile photo size | 98x98 pixels | Square profile photos for reservation in-feed and TopView ads | 2026-12-05 | F721, F957 |
| Promotion area size for slogan and campaign theme | 300 by 130 pixels | Branded Effect promotion area | 2026-12-05 | F958 |
| Push video file size maximum | 500 MB | Non-Spark and Spark Ads Push videos in reservation in-feed and TopView | 2026-12-05 | F959, F960 |
| Push video length range | 5 to 60 seconds | Non-Spark and Spark Ads Push videos in reservation in-feed and TopView | 2026-12-05 | F723, F961 |
| Push video minimum bitrate | 2,500 kbps | Non-Spark and Spark Ads Push videos in reservation in-feed and TopView | 2026-12-05 | F960, F962 |
| Push video minimum horizontal dimensions | 960x540 pixels | Push videos in 16:9 format, reservation in-feed ads | 2026-12-05 | F963 |
| Push video minimum square dimensions | 640x640 pixels | Push videos in 1:1 format, reservation in-feed ads | 2026-12-05 | F963 |
| Push video minimum vertical dimensions | 540*960 pixels | TopView Push videos, must be vertical 9:16 | 2026-12-05 | F964 |
| Push video minimum vertical dimensions, recommended | 540x960 pixels | Push videos in 9:16 vertical format, recommended for reservation in-feed ads | 2026-12-05 | F963 |
| Push video recommended length | 9 to 15 seconds | Non-Spark and Spark Ads Push videos in reservation in-feed and TopView | 2026-12-05 | F723, F961 |
| Quick Effect beta image formats | JPEG or PNG | Quick Effect beta thumbnail and image files | 2026-12-05 | F915 |
| Quick Effect image count, range | 1 to 10 images | Branded Mission Quick Effect uploads | 2026-12-05 | F965, F966 |
| Quick Effect image formats | JPEG or PNG | Branded Mission Quick Effect images | 2026-12-05 | F967 |
| Quick Effect image size, maximum | 1000 x 1000 pixels | Branded Mission Quick Effect images | 2026-12-05 | F968 |
| Quick Effect image size, minimum | 100 x 100 pixels | Branded Mission Quick Effect images | 2026-12-05 | F969 |
| Recommended ad groups per campaign | 3 to 5 ad groups | Recommended diversified ad groups per campaign | 2026-12-05 | F970 |
| Recommended ads per ad group | 2 to 5 ads | Auction ad campaigns, so the system can find the best ad | 2026-12-05 | F971 |
| Recommended aspect ratio for TikTok video | 9:16 | Videos made with the aspect ratio button in CapCut | 2026-12-05 | F972 |
| Recommended automotive image aspect ratio | 4:3 | Automotive inventory images | 2026-12-05 | F877 |
| Recommended boosted videos per Mission campaign | 45 videos | Branded Mission campaigns; TikTok recommendation | 2026-12-05 | F973 |
| Recommended brand picture format | PNG | Branded Mission brand pictures | 2026-12-05 | F974 |
| Recommended Branded Mission name length | 18 characters | English characters; recommended to show on one line on most phones; separate from the 70-character maximum | 2026-12-05 | F975 |
| Recommended creative length for 15s focused view | 7 to 15 seconds | Video views objective, 15-second focused view | 2026-12-05 | F976 |
| Recommended creative length for 6s focused view | 1 to 6 seconds | Video views objective, 6-second focused view | 2026-12-05 | F977 |
| Recommended creative length for video completion rate toggle | 16 to 60 seconds | Video views objective, 15s focused view with completion rate toggle | 2026-12-05 | F978, F979 |
| Recommended creatives per ad group | 3 to 5 creatives | Recommended different creatives per ad group | 2026-12-05 | F970 |
| Recommended creatives per custom-event campaign | 6 creatives | Custom-event campaigns for app | 2026-12-05 | F980 |
| Recommended creatives per TopReach campaign | 1 to 2 creatives | TopReach Spark and non-Spark Ads campaigns | 2026-12-05 | F981 |
| Recommended custom questions for Card layout form | 2 or more questions | Lead generation Card layout forms, for longer forms. **Similar rows give different figures**; this figure: TikTok page `about-the-question-card-form` | 2026-12-05 | F982 |
| Recommended custom questions for Card layout form | more than 2 questions | Lead generation Card layout forms. **Similar rows give different figures**; this figure: TikTok page `about-the-question-card-form` | 2026-12-05 | F983 |
| Recommended Display Card upload size | 1920 x 1080 pixels | Display Card upload, recommended | 2026-12-05 | F984 |
| Recommended English caption length | 4 to 60 characters | English characters; example video captions, recommended | 2026-12-05 | F852 |
| Recommended example video length | 12 to 15 seconds | Branded Mission example videos, strongly recommended | 2026-12-05 | F985 |
| Recommended flight image sizes | 1200x628, 640x640, 720x1280 pixels | Recommended flight images: horizontal, square and vertical | 2026-12-05 | F986 |
| Recommended hashtags per video | 10 hashtags | Video posts aiming to reach the desired audience | 2026-12-05 | F987 |
| Recommended hook placement, within first | 6 seconds | Recommended for ads (creative best practice) | 2026-12-05 | F988 |
| Recommended info card image size | 800 pixels x 800 pixels | Info card ads; the Business API Create a portfolio page gives the same size for WEB_INFO_CARD | 2026-12-18 | F989, F2019 |
| Recommended Instant Page carousel image size | 612 x 408 pixels | Instant Page carousel images | 2026-12-05 | F990 |
| Recommended Instant Page video length for faster load | 2 minutes | Instant Page videos, under this length | 2026-12-05 | F885 |
| recommended Maximum playable ad material size after compression | 5 MB | Playable ads | 2026-12-05 | F991, F992 |
| Recommended maximum song and artist name length | 12 characters | Branded Effect song and artist name, English, recommended | 2026-12-05 | F993 |
| Recommended minimum resolution, at least | 720P | Recommended creative video resolution | 2026-12-05 | F994 |
| recommended Minimum unique ad creatives per campaign | 10 creatives | Mini-games VBO campaigns | 2026-12-05 | F995 |
| Recommended minimum video bitrate | 516 kbps | Recommended travel flight videos and catalog product video_link; the Business API generic catalog CSV feed page gives the same for video_link | 2026-12-18 | F996, F997, F2028 |
| Recommended minimum video bitrate | 516 kbps | Global App Bundle video | 2026-12-05 | F998 |
| Recommended minimum video resolution, vertical | 720*1280 pixels | Recommended vertical travel flight and hotel videos, and catalog product video_link | 2026-12-05 | F996, F997, F999 |
| Recommended official music length | 15 seconds | Official music for Branded Mission | 2026-12-05 | F934 |
| Recommended on-screen text speed | 5 to 10 words per second | Ads using on-screen text | 2026-12-05 | F1000 |
| Recommended product information image size | 800 x 800 pixels | Product information in ad format variations | 2026-12-05 | F1001 |
| Recommended proposition introduction, within first | 3 seconds | Recommended for ads (creative best practice) | 2026-12-05 | F1002 |
| Recommended Quick Effect beta image aspect ratio | 1:1 | Quick Effect beta thumbnail and image files | 2026-12-05 | F915 |
| Recommended Quick Effect beta image resolution | 720x720 pixels | Quick Effect beta thumbnail and image files | 2026-12-05 | F915 |
| Ratio and minimum size, horizontal non-Spark ads | 16:9, 960*540 pixels | TikTok in-feed horizontal non-Spark ads | 2026-12-05 | F1003 |
| Recommended ratio and minimum size, multi-link ad images | 1:1, 750 x 750 pixels | Multi-link ad images | 2026-12-05 | F1004 |
| Recommended ratio and minimum size, square non-Spark ads | 1:1, 640*640 pixels | TikTok in-feed square non-Spark ads | 2026-12-05 | F1005 |
| Recommended ratio and minimum size, vertical non-Spark ads | 9:16, 540*960 pixels | TikTok in-feed vertical non-Spark ads | 2026-12-05 | F1006 |
| Recommended song and artist name length | 12 characters | English characters; official music, ideal length, separate from the hard song name limit | 2026-12-05 | F1007 |
| Recommended travel flight video aspect ratio | 9:16 | Recommended vertical travel flight video | 2026-12-05 | F1008 |
| Recommended unique creatives per ad group | 3 to 5 creatives | Ad groups in upgraded Smart+ available recommendations | 2026-12-05 | F1009 |
| Recommended vertical Global App Bundle image minimum resolution | 720*1280 pixels | Vertical 9:16 Global App Bundle image ads | 2026-12-05 | F1010 |
| Recommended vertical video resolution (9:16), minimum | 720*1280 pixels | Global App Bundle vertical video, or larger | 2026-12-05 | F1011 |
| Recommended video duration | 21 to 30 seconds | Global App Bundle video | 2026-12-05 | F750 |
| Recommended video orientation ratio | 9:16 | Recommended vertical ads with sound and content inside UI safe zone | 2026-12-05 | F994 |
| Recommended Welcome Page logo size | 1,080 pixels | Question card lead form Welcome Page logo | 2026-12-05 | F1012 |
| Reference images for image generation, maximum | 4 reference images | Image generation in Symphony Creative Studio | 2026-12-05 | F1013 |
| Reference images for the Fix the product method, maximum | 3 reference images | Symphony Agent AI Edit, Fix the product method | 2026-12-05 | F1014 |
| Reference video length for text-to-video prompt extraction, maximum | 10 seconds | Reference video in Symphony Creative Studio text-to-video | 2026-12-05 | F1015 |
| Required profile image aspect ratio | 1:1 | Global App Bundle profile image | 2026-12-05 | F1016 |
| Resso account name length, one line, CN/JP/KR | 10 characters | Resso auction takeover account name in CN, JP and KR | 2026-12-05 | F1017 |
| Resso account name length, one line, other languages | 20 characters | Resso auction takeover account name in other languages | 2026-12-05 | F1017 |
| Resso ad automatic skip after playback | 5 seconds | Resso ads; skips automatically to YDM after playback | 2026-12-05 | F1018 |
| Resso ad caption length, maximum | 100 characters | Resso ad captions in other languages. **Similar rows give different figures**; this figure: TikTok page `resso-auction-takeover` | 2026-12-05 | F1019 |
| Resso ad caption length, maximum | 50 characters | Resso ad captions in CN, JP and KR languages. **Similar rows give different figures**; this figure: TikTok page `resso-auction-takeover` | 2026-12-05 | F1019 |
| Resso ad manual skip available from | 0 seconds | Resso ads | 2026-12-05 | F1018 |
| Resso creative resolution | 720 * 1280 pixels | Resso auction takeover creatives | 2026-12-05 | F1020 |
| Resso image creative accepted file types | jpg, jpeg or png | Resso image creatives | 2026-12-05 | F1021 |
| Resso image creative display aspect ratio | 16:9 or 1:1 | Resso image creatives; platform crop can fit other images | 2026-12-05 | F1022 |
| Resso image creative file size, maximum | 100 MB | Resso image creatives | 2026-12-05 | F1023 |
| Resso in-feed carousel uploaded image count | 2 to 10 images | Resso in-feed carousel ads | 2026-12-05 | F1024 |
| Resso Topview video accepted file types | mp4, mov, mpeg, avi | Resso Topview video creatives | 2026-12-05 | F1025 |
| Resso Topview video bitrate, minimum | 516 kbps | Resso Topview video creatives | 2026-12-05 | F1026 |
| Resso Topview video file size, maximum | 500 MB | Resso Topview videos | 2026-12-05 | F1027 |
| Resso Topview video length, maximum | 30 seconds | Resso Topview video creatives | 2026-12-05 | F1028 |
| Resso Topview video recommended duration | 5 to 60 seconds | Resso Topview video ads; no hard duration limit stated | 2026-12-05 | F1029 |
| Resso video display aspect ratio | 16:9 or 1:1 | Resso videos; vertical 9:16 videos are converted to 1:1 | 2026-12-05 | F1030 |
| Selling point candidates in product information | 10 to 15 selling points | Product information in ad format variations | 2026-12-05 | F952 |
| Selling point entries in product information, maximum | 10 entries | Product information in ad format variations | 2026-12-05 | F951 |
| Shake Surprise customizable images maximum | 3 images | Shake Surprise TopView add-on animation | 2026-12-05 | F1031 |
| Shake Surprise message delivery time, recommended | 2-3 seconds | Shake Surprise messages for TopView | 2026-12-05 | F1032 |
| Share of keywords relevant to an ad, required for Relevant status | 50% | Search Ads ad groups; status needs more than this share | 2026-12-05 | F1033 |
| Share videos link validity | 90 days | Watermarked share videos link in creator content at scale campaigns | 2026-12-05 | F1034 |
| Shareable ad preview URL validity | 30 days | Shareable ad preview URL viewed on a desktop computer | 2026-12-05 | F1035 |
| Showtimes header logo file size, maximum | 5 MB | Showtimes header logo | 2026-12-05 | F1036 |
| Showtimes trailer accepted formats | MOV, MP4 | Showtimes trailer video | 2026-12-05 | F1037, F1038 |
| Showtimes trailer file size, maximum | 100 MB | Showtimes trailer video | 2026-12-05 | F1037, F1038 |
| Showtimes trailer length, recommended maximum | 2 minutes | Showtimes trailer video | 2026-12-05 | F1039 |
| Singular Media Card overlay appearance time | 2 seconds | Singular Media Card streaming overlay, after video begins. **Similar rows give different figures**; this figure: TikTok page `about-streaming-ads` | 2026-12-05 | F1040 |
| Singular Media Card overlay appearance time | 3 seconds | Singular Media Card streaming overlay. **Similar rows give different figures**; this figure: TikTok page `about-streaming-ads` | 2026-12-05 | F1041 |
| Smart Multi Ad Text ad titles per ad, maximum | 5 ad titles | Smart Multi Ad Text in Search ads campaigns | 2026-12-05 | F1042 |
| Smart Video image file size, maximum | 10 MB | Smart Video inputs, per image | 2026-12-05 | F1043 |
| Smart Video video file size, maximum | 500 MB | Smart Video inputs, per video | 2026-12-05 | F1043 |
| Spark Ad use period for Branded Buzz creator videos | 180 days | Spark Ads from creator videos in Branded Buzz campaigns | 2026-12-05 | F1044 |
| Spark Ads authorization duration options | 7, 30, 60 or 365 days | Spark Ads; creator chooses in the post ad settings module | 2026-12-05 | F1045 |
| Spark Ads caption length maximum | 150 characters | Spark Ads in-feed captions taken from organic caption, or blank | 2026-12-05 | F1046 |
| Spark Ads caption lines, maximum | 4 lines | Spark Ads captions taken from organic video, emojis included | 2026-12-05 | F1047 |
| Spark Ads per ad account, maximum | 10,000 Spark Ads | Each TikTok Ads Manager account | 2026-12-05 | F1048 |
| Spark Ads Pull caption length maximum | 100 characters | Spark Ads Pull captions in TopView, or blank | 2026-12-05 | F1049 |
| Spark window for eligible Branded Buzz videos | 180 days | Spark Ads from Branded Buzz videos, counted from approval | 2026-12-05 | F1050, F1051 |
| Spokesperson or IP figure display area size | 480 by 270 pixels | Spokesperson or IP figure in a Branded Effect | 2026-12-05 | F1052 |
| Sponsor disclaimer character limit, English | 300 characters | Branded effect sponsor disclaimer when no User ID is provided | 2026-12-05 | F1053 |
| Sponsor icon file format | PNG | Branded Effect sponsor icon | 2026-12-05 | F1054 |
| Sponsor icon file size maximum | 200K KB | Branded Effect sponsor icon | 2026-12-05 | F1054 |
| Sponsor icon height | 40 pixels | Branded Effect sponsor icon | 2026-12-05 | F1054 |
| Sponsor icon length range | 40 to 96 pixels | Branded Effect sponsor icon | 2026-12-05 | F1054 |
| Sponsor mark text length maximum | 30 characters | Branded Effect sponsor mark text, English | 2026-12-05 | F1055 |
| Square carousel image resolution | 640x640 pixels | Carousel ads, square images | 2026-12-05 | F874 |
| Square Global App Bundle image minimum resolution | 640*640 pixels | Square 1:1 Global App Bundle image ads | 2026-12-05 | F1056 |
| Square travel video aspect ratio | 1:1 | Square travel video ads | 2026-12-05 | F1057 |
| Square travel video minimum size | 640*640 pixels | Square travel video ads | 2026-12-05 | F1057 |
| Standard ad disclaimer length, maximum | 90 characters | Standard ad disclaimers typed in Ads Manager | 2026-12-05 | F1058 |
| Standard ad disclaimer text length, maximum | 90 characters | Standard text-only ad disclaimer | 2026-12-05 | F1059 |
| Streaming ad caption slots required | 5 captions | Streaming ads campaign setup | 2026-12-05 | F1060 |
| Streaming catalog image size, must be larger than | 500x500 pixels | Streaming catalog images | 2026-12-05 | F716 |
| Streaming source image size, recommended for best preview | 960×960 pixels | Streaming catalog source image | 2026-12-05 | F1061 |
| Sub images per multi-link ad, required | 3 sub images | Multi-link ads; each with its own destination link | 2026-12-05 | F1062 |
| Suggested auto-play delay to next playable scene | 10 seconds | TikTok Pangle playable ads, when no follow-up action | 2026-12-05 | F1063 |
| Suggested carousel image file size, maximum | 100 KB | Carousel ads, suggested size | 2026-12-05 | F1064 |
| Super Like design size maximum | 196 by 196 pixels | Super Like design | 2026-12-05 | F1065 |
| Super Like design size minimum | 160 by 160 pixels | Super Like design | 2026-12-05 | F1065 |
| Super Like image file size maximum | 50 KB | Super Like image file; the Business API Create a portfolio page gives the same, recommended, for the Superlike icon image | 2026-12-18 | F1066, F2021 |
| Super Like minimum key element size | 160 by 160 pixels | Super Like key element | 2026-12-05 | F1067 |
| Super Like output size | 200 by 200 pixels | Super Like output; visual may not go beyond this area; the Business API Create a portfolio page gives 200 x 200 as the recommended Superlike icon image size | 2026-12-18 | F1068, F2021 |
| Super Like pop-up card CTA button size | 620 by 168 pixels | Super Like pop-up card, CTA button at bottom | 2026-12-05 | F1069 |
| Super Like pop-up card file size maximum | 3 MB | Super Like pop-up card file; the Business API Create a portfolio page gives the same, recommended, for the pop-up card image | 2026-12-18 | F1070, F2021 |
| Super Like rectangular design corner rounding | 24 pixels | Rectangular Super Like design | 2026-12-05 | F1071 |
| Superlike pop-up card image, recommended size | 620 x 788 pixels | Business API: Create a portfolio or an end card page; JPG, JPEG, PNG or GIF; file size is on the row 'Super Like pop-up card file size maximum' | 2026-12-18 | F2021 |
| Takeover creative sizes, six accepted | 1242x2208, 1080x1920, 750x1624, 750x1334, 720x1280, 640x1136 pixels | TikTok Reservation takeover creative | 2026-12-05 | F1072 |
| Takeover video ad length, maximum | 5 seconds | TikTok Reservation takeover video ads | 2026-12-05 | F1073 |
| Texts per ad, maximum | 5 texts | Smart+ asset groups | 2026-12-05 | F821 |
| TikTok-native video recommended minimum length | 15+ seconds | Automotive Ads video creatives | 2026-12-05 | F1074 |
| Time for AI creatives to be ready for a new destination URL | 24 hours | AI-generated recommended creatives; first use of a destination URL | 2026-12-05 | F1075 |
| Title display lines, maximum | 2 lines | Streaming ads titles | 2026-12-05 | F1076 |
| Title truncation length | 35 characters | Streaming ads titles longer than the limit | 2026-12-05 | F1076 |
| Top performing videos as creative assets, recommended minimum | 6 videos | Google Analytics optimization split test best practice | 2026-12-05 | F1077 |
| TopView opening seconds where plain white is banned | 3 seconds | TopView videos; plain white cannot appear in the first seconds | 2026-12-05 | F1078 |
| TopView opening seconds with logo and key message clear zone | 3 seconds | TopView open screen; logos and key messages may not overlap TikTok logo, skip button or swipe-up link | 2026-12-05 | F1079 |
| TopView opening video takeover duration | 3 seconds | TopView ads, which open with a video takeover before in-feed format | 2026-12-05 | F1080 |
| Transparent bleed area from icon edge | 9 pixels | Branded Effect icon | 2026-12-05 | F1081 |
| Travel card appears after ad shows or video plays | 2 seconds | Travel card in travel ads | 2026-12-05 | F1082 |
| Travel card primary text length, maximum | 20 characters | Travel card primary text; longer text is cut off with ellipses | 2026-12-05 | F1083 |
| Travel card title length, maximum | 40 characters | Travel card title; wraps to a second line after 20 characters | 2026-12-05 | F1084 |
| Travel cards auto-slide interval | 4 seconds | Travel cards in travel ads | 2026-12-05 | F1085 |
| Travel cards per single video, maximum | 10 travel cards | Travel Ads single video format | 2026-12-05 | F1086, F1087 |
| Travel video file size, maximum | 500 MB | Travel video ads | 2026-12-05 | F1088 |
| Unique ads per ad group, maximum | 30 ads | Smart+ asset group ad groups | 2026-12-05 | F1089 |
| Unique creatives per CBO ad group | 2 to 3 creatives | Campaign budget optimization ad groups | 2026-12-05 | F71 |
| Upload chunk size, all but the last chunk | 20 MB (fixed) | Business API: Upload videos, images and music page; /file/transfer/upload/ | 2026-12-18 | F2015 |
| Upload chunk size, last chunk | 5 MB to 25 MB | Business API: Upload videos, images and music page | 2026-12-18 | F2015 |
| Uploaded TopView video file formats, normal case | .mp4 or .mov | Uploaded TopView videos, normally | 2026-12-05 | F1090 |
| User ID ad preview duration | 24 hours | User ID ad preview | 2026-12-05 | F1091 |
| Vertical carousel image resolution | 720x1280 pixels | Carousel ads, vertical images | 2026-12-05 | F874 |
| Video ad maximum length | 10 minutes | Video ads; longer ads are not approved | 2026-12-05 | F1092 |
| Video ad minimum length | 5 seconds | Video ads; shorter ads are not approved | 2026-12-05 | F1092 |
| Video bitrate, minimum, non-Spark ads | 516 kbps | TikTok in-feed non-Spark ad videos | 2026-12-05 | F1093 |
| Video creatives per campaign in bulk upload, maximum | 45,000 video creatives | Bulk upload for Smart+ campaigns | 2026-12-05 | F1094 |
| Video creatives per Promote campaign, maximum | 5 video creatives | Promote campaigns | 2026-12-05 | F1095 |
| Video file size, maximum, non-Spark ads | 500 MB | TikTok in-feed non-Spark ad videos | 2026-12-05 | F1096 |
| Video hook window, recommended | 1 to 2 seconds | Automotive Ads video creatives; hook viewers early | 2026-12-05 | F1074 |
| Video paired with playable, duration range | 10 to 25 seconds | Video paired with a playable ad | 2026-12-05 | F1097 |
| Video paired with playable, recommended maximum duration | 30 seconds | Video paired with a playable ad | 2026-12-05 | F1097 |
| Video turnaround deadline, recommended minimum | 14 calendar days | TikTok One physical product campaigns, after creators join | 2026-12-05 | F1098 |
| Videos at start of Target ROAS campaign setup, minimum | 15 videos | Value-Based Optimization app Target ROAS campaigns | 2026-12-05 | F1099 |
| Videos each month, recommended minimum | 12 videos | Smart+ or GMV MAX campaigns, to avoid ad fatigue | 2026-12-05 | F1100 |
| Videos generated per Auto Mode session, maximum | 3 videos | Symphony Agent Auto Mode | 2026-12-05 | F1101 |
| Videos per Smart Video, maximum | 10 videos | Smart Video ads | 2026-12-05 | F880 |
| Voting Sticker option A and B text length | 16 characters | Voting Sticker options A and B, English. **Similar rows give different figures**; this figure: TikTok page `tiktok-interactive-add-on-voting-sticker` | 2026-12-05 | F1102 |
| Voting Sticker option A and B text length | 8 characters | Voting Sticker options A and B, Chinese, Japanese or Korean. **Similar rows give different figures**; this figure: TikTok page `tiktok-interactive-add-on-voting-sticker` | 2026-12-05 | F1102 |
| Voting Sticker title length maximum | 32 characters | Voting Sticker title, Chinese, Japanese or Korean | 2026-12-05 | F1103 |
| Voting Sticker title length maximum | 65 characters | Voting Sticker title, English | 2026-12-05 | F1103 |
| Wait before reviewing new scenes after AI Edit, approximate | 3–4 minutes | Symphony Agent AI Edit, before comparing with the original | 2026-12-05 | F1104 |
| Website info card selling points, maximum | 5 selling points | Business API: Create a portfolio or an end card page, WEB_INFO_CARD | 2026-12-18 | F2020 |
| Welcome Page background image file formats | JPG, JPEG, PNG or GIF | Question card lead form Welcome Page background | 2026-12-05 | F1105 |
| Welcome Page background image size, maximum | 5 MB | Question card lead form Welcome Page background | 2026-12-05 | F1105 |
| Welcome Page title length, maximum | 50 characters | Question card lead form Welcome Page | 2026-12-05 | F1106 |

Sources: F71, F295, F575, F705–F1106

## Measurement, conversions and tests

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| Ad group click-through attribution window options | 1, 7, 14, 28 days | Ad group level click-through attribution | 2026-12-05 | F1107, F1108 |
| Ad group start time after setup time, minimum | 2 hours | Google Analytics optimization split test ad groups | 2026-12-05 | F1109, F1110 |
| Ad group view-through attribution window options | off, 1, 7 days | Ad group level view-through attribution | 2026-12-05 | F1111 |
| Additional anchor metrics, maximum | 6 metrics | TikTok One anchor reporting page | 2026-12-05 | F1112 |
| Ads Manager sales attribution window | 7 days | TikTok Ads Manager sales reports for TikTok Shop ads; Seller Center reports same-day sales | 2026-12-05 | F1113, F1114 |
| Advertisers per MMM data request, recommended maximum | 5 advertisers | Business API: Create an MMM data request page; advertiser_ids is required and TikTok recommends no more than this | 2026-12-18 | F2082 |
| AEO Every purchase attribution window | 7 days | AEO Every app event optimization | 2026-12-05 | F1115 |
| Anchor data reporting delay, maximum | 24 hours | TikTok One anchors, after the video is posted | 2026-12-05 | F1116 |
| AppsFlyer view-through window, optional extension | 1 to 7 days | AppsFlyer integration; optional probabilistic modeling | 2026-12-05 | F1117 |
| Assisted metrics exposure window before action | 28 days | Attribution assisted purchases, ROAS, add-to-cart and shop metrics | 2026-12-05 | F1118–F1124 |
| Async report accepted output formats | CSV_DOWNLOAD (default) or XLSX_DOWNLOAD | Reporting API v2.0 asynchronous report output_format | 2026-12-17 | F1125 |
| Async report download URL validity | 1 hour | Reporting API v2.0 asynchronous report download | 2026-12-17 | F1126 |
| Async report file name length, maximum | 255 characters | Reporting API v2.0 asynchronous report file_name | 2026-12-17 | F1125 |
| Async report filter ID limit | 20,000 IDs | Async reports filtered by campaign, ad group, ad or create time | 2026-12-17 | F1127 |
| Async report maximum date range | 365 days | Reporting API v2.0 asynchronous reports | 2026-12-17 | F1127 |
| Async report task validity | 30 days | Reporting API v2.0 asynchronous report tasks | 2026-12-17 | F1128 |
| Attribution touchpoint path filter, maximum touchpoints | 20 touchpoints | Attribution analytics touchpoints-to-conversion paths; optional filter | 2026-12-05 | F1129, F1130 |
| attribution_share allowed values | 0.0, 0.5 or 1.0 | Events API 2.0 ad object; share of credit TikTok should get per conversion | 2026-12-17 | F1131 |
| attribution_share threshold for Purchase custom conversion | 0.5 | App custom conversions; counts only purchases where share is greater than this | 2026-12-05 | F1132 |
| attribution_share typical value range | 0.0 to 1.0 | attribution_share set by the advertiser per conversion event | 2026-12-05 | F1133 |
| Audience distribution returned IDs, 3-day query, suggested maximum | 5,000 IDs | Business API: Reporting performance improvements page; age, gender or country distribution, to avoid time-outs | 2026-12-18 | F2003 |
| Audience distribution returned IDs, 7-day query, suggested maximum | 2,000 IDs | Business API: Reporting performance improvements page; age, gender or country distribution, to avoid time-outs | 2026-12-18 | F2003 |
| Audience report behavior_id with stat_time_day, ads returned, maximum | 5,000 ads | Business API: Audience reports supported dimensions; synchronous reports (other synchronous reports return up to 20,000) | 2026-12-18 | F2042 |
| Audience report data latency, audience reports page | 10 to 12 hours | Business API: Audience reports page and timeout best-practices page. **Pages disagree**: the Data latency for reports page gives 16 hours for UV metrics and most targeting dimensions (see the next row) | 2026-12-18 | F2005, F2041, F2046 |
| Audience report data latency, Data latency page | 16 hours | Business API: Data latency for reports page: UV metrics and most targeting dimensions; 24 hours with behavior_id or purchase_intention; 30 minutes for non-UV metrics with country_code or placement. **Pages disagree** with the audience reports page (10 to 12 hours) | 2026-12-18 | F2041, F2046 |
| Automotive web campaigns recommended click attribution window | 28 days | Automotive Ads web campaigns | 2026-12-05 | F1134 |
| Automotive web campaigns recommended view attribution window | 1 day | Automotive Ads web campaigns | 2026-12-05 | F1134 |
| Basic report attribution window with minis_id | 180 days | Basic reports with minis_id dimension, synchronous mode, some metrics | 2026-12-17 | F1135 |
| Basic report default attribution window | 32 days | Basic reports without minis_id dimension; the supported dimensions page states the figure only in the minis_id entry (re-read 2026-12-18) | 2026-12-18 | F1135, F1956 |
| Business Center cash and voucher cost latency, Data latency page | 16 hours | Business API: Data latency for reports page, Business Center reports: a usual latency (tax_spend 48 hours). The Business Center metrics page gives an upper bound, within 48 hours of the end of the day. The pages give a usual latency and an upper bound, and neither says they conflict | 2026-12-18 | F2044, F2047 |
| Business Center cash, voucher and tax cost update window, metrics page | 48 hours | Business API: Business Center supported metrics page; an upper bound, within 48 hours of the end of that day (UTC-12). The Data latency page gives a usual latency of 16 hours for cash and voucher cost; the pages give a usual latency and an upper bound, and neither says they conflict | 2026-12-18 | F2044, F2047 |
| Business Center report date range | 365 days | Business API: Run a synchronous report guide; with or without stat_time_day. Business Center reports are synchronous only | 2026-12-18 | F2006, F2043 |
| Click attribution window | 7 days | VSA and PSA shop-level reporting; Tokopedia Product Shopping Ads | 2026-12-05 | F1136, F1137 |
| Click-based conversion window after return visit | 24 hours | Ads Manager conversions when a user returns and converts | 2026-12-05 | F1138 |
| Comment Insights sentiment score range | -100 to 100 | TikTok Comment Insights sentiment scores | 2026-12-05 | F1139 |
| Commerce and data partner route setup time | less than an hour | Commerce and data partner setup route; time varies and can be under an hour | 2026-12-05 | F1140 |
| Conversion attribution wait | 7 days | IAA tROAS bid protection compensation timing | 2026-12-05 | F1141 |
| Cookie expiry after last set or use | 13 months | TikTok Pixel cookies in a browser | 2026-12-05 | F1142 |
| Cookie-based deduplication window | 5 minutes | Cookie-based deduplication using pixel code, event and _ttp only | 2026-12-17 | F1143 |
| Core metrics selectable in Summary maximum | 4 metrics | Summary in view report; Cost is included by default | 2026-12-05 | F1144 |
| CRM events needed before funnel is created, minimum | 30 CRM events | Automatic CRM funnel creation in Events Manager | 2026-12-05 | F1145 |
| Currency code standard, as one TikTok page writes it | ISO 4127 | Currency code fields in TikTok parameters. The page text reads "must be an ISO 4127 code"; this looks like a typo for ISO 4217 (next row) | 2026-12-05 | F1146 |
| Currency code standard for currency parameter, ISO 4217 | ISO 4217 | Currency code fields in TikTok parameters and catalog price fields; the standard is ISO 4217 | 2026-12-05 | F1147, F1148 |
| Custom event name length, maximum | 50 characters | Custom events | 2026-12-05 | F1149 |
| Custom events before Events Manager table paginates | 100 events | Events Manager Events table and Overview tab; paginates above this count | 2026-12-05 | F1150, F1970 |
| Custom metric description length, maximum | 180 characters | Custom metrics in TikTok Ads reporting; description is optional | 2026-12-05 | F1152 |
| Custom metric name length, maximum | 45 characters | Custom metrics in TikTok Ads reporting; name is required | 2026-12-05 | F1153 |
| Data latency, day-level data, usual | 48 hours | Business API: Data latency for reports page; only the Business Center metric tax_spend | 2026-12-18 | F2045 |
| Data latency, hour-level data, usual | 16 hours | Business API: Data latency for reports page | 2026-12-18 | F2045 |
| Data latency, minute-level data, usual | 30 minutes (two hours or more in extreme cases) | Business API: Data latency for reports page | 2026-12-18 | F2045 |
| Data postback time before recommendations are most effective | 48 hours | Auto Events Setup (needs Enhanced Data Postback) and Assisted Events | 2026-12-05 | F1154, F1155 |
| Datasets overview event window | 7 days | Datasets overview in Events Manager | 2026-12-05 | F1156 |
| Day 0 ROAS purchase window, basic report | 24 hours | Basic report app metrics; purchases after app install | 2026-12-17 | F1157 |
| Day 2 ROAS purchase window, basic report | 72 hours | Basic report app metrics; purchases after app install | 2026-12-17 | F1157 |
| Day 6 ROAS purchase window, basic report | 168 hours | Basic report app metrics; purchases after app install | 2026-12-17 | F1157 |
| Day 7 ROAS maturity after install | 7 days | Day 7 ROAS value for app campaigns | 2026-12-05 | F1158 |
| Days of GRO run before judging results | 7 days | Gross Revenue Optimization campaigns | 2026-12-05 | F1159 |
| Default attribution window, Smart+ Travel Ads | 7-day click and 1-day view days | Smart+ Travel Ads, default setting | 2026-12-05 | F1160 |
| Default in-activity window, Adjust and Branch | 7 days | Adjust and Branch third-party measurement tools, default setting | 2026-12-05 | F1161 |
| Default in-app conversion window after install or app open | 90 days | TikTok default tracking for in-app conversions | 2026-12-05 | F1162 |
| Default install or first-open click conversion window | 7 days | TikTok default tracking for install or first-open conversions | 2026-12-05 | F1162 |
| Default install or first-open view conversion window | 1 day | TikTok default tracking for install or first-open conversions | 2026-12-05 | F1162 |
| Digits of US zip code used in web events | 5 digits | Web events; US zip codes use only the first 5 digits | 2026-12-17 | F1163 |
| Direct Events API setup duration | 1 to 4 weeks | Direct Events API setup method | 2026-12-05 | F1140 |
| Display ads data variance threshold | 20% | Display ads; above plus or minus this triggers joint review, up to it the media company data is final | 2026-12-05 | F1164, F1165 |
| Display period for New icon on new Assisted Events | 7 days | Assisted Events in Events Manager reporting table | 2026-12-05 | F1166 |
| Domains per pixel before destination URL mismatch warning can occur | 10 domains | Data connection; one pixel used by more than this many domains | 2026-12-05 | F1167 |
| DSA report campaign_ids, adgroup_ids, ad_ids and ad_ids_v2 filters, maximum | 100 IDs | Business API: DSA report supported filters (each filter) | 2026-12-18 | F2051 |
| DSA report campaign_label_ids filter, maximum | 50 IDs | Business API: DSA report supported filters; synchronous reports only; campaign_label_names takes up to 10 | 2026-12-18 | F2052 |
| Duplicate event window, later duplicates merged or dropped, upper bound | 48 hours | Pixel and Events API events with same event and event_id; also Adobe Events API extension | 2026-12-17 | F1168–F1172 |
| Earlier data window for No recent activity status | 90 days | Data connection; data received in this window but none in the past 7 days | 2026-12-05 | F1173 |
| Engaged Session default time on page | 10 seconds | Engaged Session metric on web pages; baseline can be raised by a TikTok representative | 2026-12-05 | F1174, F1175 |
| Engaged session minimum time on page, more than | 10 seconds | Web sessions; or a move to a secondary page | 2026-12-05 | F1176 |
| Engaged view 15-second metric watch threshold | 15 seconds | Basic report engaged_view_15s metric | 2026-12-17 | F1177 |
| Engaged view metric watch threshold | 6 seconds | Basic report engaged_view metric | 2026-12-17 | F1177 |
| Engaged view watch time, minimum | at least 6 seconds | Engaged view-through attribution (EVTA). **Pages disagree**; this figure: TikTok page `about-engaged-view-through-attribution, how-to-view-engaged-view-through-attribution-evta-conversions` | 2026-12-05 | F1178, F1179 |
| Engaged view watch time, minimum | more than six seconds | Engaged view-through attribution (EVTA). **Pages disagree**; this figure: TikTok page `about-self-attribution-transition` | 2026-12-05 | F1180 |
| Engaged view-through attribution window options | 1, 7 days | App campaigns | 2026-12-05 | F1181 |
| Engaged view-through minimum watch time for credit | 6 seconds | Engaged view-through attribution on video ads; shorter videos need full duration | 2026-12-17 | F1178, F1179, F1182 |
| ENGAGED_VIEW engagement window | 1 day | ENGAGED_VIEW engagement after a user sees a paid ad | 2026-12-17 | F1183 |
| ENGAGED_VIEW play threshold | 6 seconds | ENGAGED_VIEW metric, cannot be changed after ad group creation | 2026-12-17 | F1183 |
| ENGAGED_VIEW_FIFTEEN play threshold | 15 seconds | ENGAGED_VIEW_FIFTEEN metric | 2026-12-17 | F1183 |
| Event Active status window in Events Manager | 7 days | Events in Events Manager; event shared with TikTok in this window | 2026-12-05 | F1184 |
| Event Builder change effect time, maximum | 30 minutes | Events made or edited in Event Builder | 2026-12-05 | F1185 |
| Event count update time after triggering, maximum | 10 minutes | Pixel event count in troubleshooting | 2026-12-05 | F1186 |
| Event match rate target | 100% | Catalog event matching; advertiser aims toward this rate | 2026-12-05 | F1187 |
| Events appear in Events Manager after DataHash setup | 1 to 2 hours | DataHash TikTok Events API setup | 2026-12-05 | F1188 |
| Events Manager recent event status window | 7 days | App data events status in Events Manager | 2026-12-05 | F1189, F1190 |
| Events per Events API 1.0 app batch request, maximum | 1,000 events | Legacy Events API 1.0 /app/batch/ endpoint; the page also words the batch length as greater than 1 and smaller than 1000, so it gives both and does not say how the two fit together | 2026-12-18 | F1191, F1955 |
| Events per Events API 2.0 request, maximum | 1,000 events | Events API 2.0 requests for web, app, offline and CRM events; whole request rejected above this | 2026-12-17 | F1192–F1196 |
| Events per Hightouch offline API call, default and maximum | 100 events per API call | Hightouch offline event syncs; default batch and maximum both 100 | 2026-12-05 | F1197, F1198 |
| Events per Hightouch web event sync API call, maximum | 1,000 events per API call | Hightouch web event syncs; default is one event per call | 2026-12-05 | F1199 |
| Extra time after editing a split test to pick a winner | 7 days | Split test after it has been edited; also needs extra budget | 2026-12-05 | F1200 |
| Focused view metrics ID dimensions allowed | 1 ID dimension | paid_engaged_view metrics; optional stat_time_day added | 2026-12-17 | F1201 |
| GMV Max attribution cutoff, purchase after ad view or click | 3 days | GMV Max: a Product A purchase this many days after view or click is not attributed | 2026-12-05 | F1202 |
| GMV Max attribution window after ad view or click | 1 day | GMV Max: purchase of Product A while the campaign is active | 2026-12-05 | F1203 |
| GMV Max Campaign report latency, /gmv_max/report/get/ | up to 24 hours | Business API: Data latency for reports page; GMV max ads reports created with /report/integrated/get/ have 30 minutes | 2026-12-18 | F2048 |
| Google Analytics connection retry time before reconnecting | 24 hours | Google Analytics connection issues | 2026-12-05 | F1204 |
| Google Analytics optimization appearance delay, maximum | 24 hours | Web campaigns after a successful Google Analytics connection | 2026-12-05 | F1205 |
| High-traffic domains compared in destination URL check | 10 domains | Data connection; domains covered by the selected Pixel | 2026-12-05 | F1206 |
| ID dimensions with several advertisers, async maximum | 2 ID dimensions | Reporting API v2.0 asynchronous report with several advertisers | 2026-12-17 | F1207 |
| Impression count display threshold | 5 impressions | Search keyword and match type reports; lower counts shown as <5 | 2026-12-17 | F1208 |
| Incentive Center Spend Detail data lag | 2 days | Spend Detail data on a T+2 basis | 2026-12-05 | F1209 |
| iOS14 dedicated split test conversion delay, maximum | 72 hours | iOS14 dedicated split test campaigns in Ads Manager | 2026-12-05 | F1210 |
| Keyword report delay after ads start delivering | 11 hours | Keyword report for TikTok Shop ads | 2026-12-05 | F1211 |
| Learning phase days excluded from search campaign reporting | 5 days | Search Ads campaigns, reporting | 2026-12-05 | F1212 |
| Legacy integration active after SAN move, minimum | 60 days | Advertisers moving to Self-Attributing Network | 2026-12-05 | F1213 |
| LIVE Shopping Ads click attribution window, 30-minute | 30 minutes | LIVE Shopping Ads; counts only orders placed inside the liveroom | 2026-12-05 | F1214–F1216 |
| LIVE Shopping Ads click attribution window, 7-day | 7 days | LIVE Shopping Ads, 7-day click window during the LIVE event | 2026-12-05 | F1214, F1217 |
| LIVE Shopping Ads view attribution window, 1-day | 1 day | LIVE Shopping Ads, 1-day view window during the LIVE event | 2026-12-05 | F1214, F1218 |
| Lookback before match rates are hidden | 7 days | Catalog match rate reporting when pixel or app sent no events | 2026-12-05 | F1219 |
| Manual split test run length, recommended minimum | 7 days | Manual split tests with both campaigns running at the same time, no changes | 2026-12-05 | F1220 |
| Matched events needed to confirm postback setup, greater than | 0 matched events | CRM postback setup via Events API or LeadsBridge | 2026-12-05 | F1221, F1222 |
| Maximum advertisers per report request, v2.0 | 20 advertisers | Reporting API v2.0 Ad Reports, synchronous and asynchronous | 2026-12-17 | F1207, F1223, F1224 |
| Maximum length of custom UTM key | 100 characters | Custom keys in utm_params, /ad/create/ | 2026-12-17 | F1225 |
| Maximum length of custom UTM value | 600 characters | Custom values in utm_params, /ad/create/ | 2026-12-17 | F1225 |
| Maximum SKAN conversion reporting delay | 72 hours | iOS 14 dedicated campaigns, SKAN conversions | 2026-12-05 | F1226 |
| Maximum UTM key-value pairs | 14 pairs | utm_params in /ad/create/ | 2026-12-17 | F1225 |
| Media transparency report availability delay | 1 to 2 days | Pangle media transparency delivery report download | 2026-12-05 | F1227 |
| Merge window for duplicate events, boundary | 5 minutes | Pixel and Events API duplicates; data merged into the first event | 2026-12-17 | F1169, F1172, F1228, F1229 |
| Metric cards in Delivery performance overview, maximum | 20 metric cards | View Report Delivery performance overview | 2026-12-05 | F1230 |
| Metrics per report query, suggested maximum for fewer time-outs | 100 metrics | Business API: Best practices to reduce timeouts in synchronous reports | 2026-12-18 | F2004 |
| Minimum Adjust link token length | 6 alphanumeric characters | Adjust link tokens for SAN integration | 2026-12-05 | F1231 |
| Minimum App Events SDK version for enhanced data postback | 1.4.0 SDK version | Enhanced data postback for App Events SDK | 2026-12-05 | F1232 |
| Minimum branding campaign length for higher awareness | 4 weeks | Branding campaigns aiming for higher awareness | 2026-12-05 | F1233 |
| Minimum impression length for SKAN view-through, above | 3 seconds | SKAN view-through attribution, iOS 14 dedicated campaigns | 2026-12-05 | F1234 |
| Minimum view attribution window in promotion settings | 1 day | Promotion campaign settings; attribution window must include at least a 1-day view | 2026-12-05 | F1235 |
| Minimum view length for Cost per View Content | 6 seconds | Cost per View Content in-app event | 2026-12-05 | F1236 |
| MMM data request processing time, up to | 24 hours | Business API: Create an MMM data request page; wait before checking the status | 2026-12-18 | F2081 |
| MMM paid data history length | 4 years | Media mix modeling, paid data including Pangle | 2026-12-05 | F1237 |
| MMP click-through lookback window range | 1 to 30 days | Most mobile measurement partners (MMPs) | 2026-12-05 | F1238 |
| MMP view-through conversion window range | 1 to 24 hours | Most mobile measurement partners (MMPs), view-through. **Pages disagree**; this figure: TikTok page `about-view-through-attribution-vta` | 2026-12-05 | F1239 |
| MMP view-through conversion window range | 1 to 48 hours | Most mobile measurement partners (MMPs), view-through. **Pages disagree**; this figure: TikTok page `about-reporting-discrepancies-between-tiktok-ads-manager-and-mmps` | 2026-12-05 | F1238 |
| Native Growth purchase value and ROAS windows, day 0 to day 31 | 24 hours (day 0) to 768 hours (day 31) from a click | Business API: Basic reports supported metrics; day 0, 1, 2, 3, 4, 5, 6, 13, 20, 27, 29 and 31 fields | 2026-12-18 | F2033, F2049 |
| Native Growth subscribe value day 13 window as printed | 366 hours | Business API: Basic reports supported metrics; the page prints 366 hours for onsite_subscribe_value_day13, while its day 6 and day 20 fields say 168 and 504 hours and the purchase day 13 field says 336 hours | 2026-12-18 | F2031, F2032 |
| Net Cost (Delayed) report delay, maximum | 11 hours | Net Cost (Delayed) metric; report shows 0 until populated; the Business API fact is net_cost in GMV Max reports (data latency up to 11 hours) | 2026-12-18 | F1240–F1242, F2040 |
| New ad group click-through window options after SAN move | 1, 7 days | New ad groups after moving to Self-Attributing Network | 2026-12-05 | F1243 |
| New ad group engaged view-through window options after SAN move | 1, 7 days | New ad groups after moving to Self-Attributing Network | 2026-12-05 | F1243 |
| New ad group view-through window options after SAN move | off, 1 days | New ad groups after moving to Self-Attributing Network | 2026-12-05 | F1243 |
| Offline conversion click-through window options | 1, 7, 14, 28 days | Offline conversions | 2026-12-05 | F1244 |
| Offline conversion view-through window options | 1, 7 days | Offline conversions | 2026-12-05 | F1245 |
| Offline event file format accepted | .csv | Offline events API file upload | 2026-12-05 | F1246 |
| Offline event file size, maximum (Before you begin section) | 50 MB | Offline events API file upload | 2026-12-05 | F1247 |
| Offline event file size, maximum (upload steps) | 10 MB | Offline events API file upload | 2026-12-05 | F1246 |
| Paid followers and paid likes counting window | 1 day | Spark Ads paid followers and paid likes metrics after a user sees a paid ad | 2026-12-05 | F1248, F1249 |
| Partial search ads conversions available after | 2 days | Search ads campaigns | 2026-12-05 | F1250 |
| Performance Comparison lookback window | 90 days | Attribution analytics Performance Comparison report | 2026-12-05 | F1251 |
| Pixel event data appearance time in Events Manager | 24 hours | Pixel events; wait this long before further troubleshooting | 2026-12-05 | F1252–F1254 |
| Pixel name length, maximum | 128 characters | TikTok pixels, counting spaces; **Pages disagree**: the Business API /pixel/create/ reference gives 40 characters; neither page says whether they describe the same name | 2026-12-18 | F1255, F2078 |
| Pixel name length, maximum | 40 characters | Business API: /pixel/create/; pixel_name must be unique and cannot contain emojis; **Pages disagree**: the Help Center row gives 128 characters, counting spaces; neither page says whether they describe the same name | 2026-12-18 | F1255, F2078 |
| Playable ad report playable_ids filter, maximum | 100 IDs | Business API: Playable ad report supported filters | 2026-12-18 | F2050 |
| Playable Report advertisers per request, maximum | 1 advertiser | Reporting API v2.0 Playable Report | 2026-12-17 | F1224 |
| Post-click attribution window in study | 7 days | Mango Smart+ Catalog campaign vs Catalog Ads (VSA) study measurement | 2026-12-05 | F1256 |
| Post-purchase survey initial data collection period | 10 to 21 days | Post-purchase surveys after PPS setup | 2026-12-05 | F1257 |
| Postback window, mode 1 | 0 to 2 days | IOS14_CAMPAIGN created as DISABLE, postback_window_mode POSTBACK_WINDOW_MODE1 (first postback) | 2026-12-17 | F1258 |
| Postback window, mode 2 | 3 to 7 days | IOS14_CAMPAIGN created as DISABLE, postback_window_mode POSTBACK_WINDOW_MODE2 | 2026-12-17 | F1258 |
| Postback window, mode 3 | 8 to 35 days | IOS14_CAMPAIGN created as DISABLE, postback_window_mode POSTBACK_WINDOW_MODE3 | 2026-12-17 | F1258 |
| Processing time before event is eligible for campaign creation, maximum | 2 hours | Pixel events in Ads Manager | 2026-12-05 | F1259 |
| Quiet window for No recent activity status | 7 days | Data connection with data received in the past 90 days | 2026-12-05 | F1173 |
| Recipients per custom conversion share, maximum at one time | 10 recipients | Ad accounts or partner Business Centers per custom conversion share | 2026-12-05 | F1260 |
| Recommended minimum pixel events to start | 3 events | New e-commerce advertisers | 2026-12-05 | F1261 |
| Recommended signal postbacks for stable optimization | 50 signals | Lead quality signal postbacks and Deep Funnel Optimization signal volume | 2026-12-05 | F1262, F1263 |
| Recommended view-through attribution window | 24 hours | TikTok recommended view-through window for ads | 2026-12-05 | F1264 |
| Report filter IDs per request, suggested maximum for fewer time-outs | 100 IDs (30 campaign IDs) | Business API: Best practices to reduce timeouts in synchronous reports; an ad-level report needs campaign_ids with no more than 30 | 2026-12-18 | F2004 |
| Report timestamp lag behind current date | 24 to 48 hours | TikTok One campaign reports | 2026-12-05 | F1265 |
| Required file encoding for CRM signal CSV | UTF-8 | CRM signal CSV uploads | 2026-12-05 | F1266 |
| Required time zone for CRM event dates | GMT (UTC-0) | CRM event dates sent for signal postback | 2026-12-05 | F1267 |
| Rules per custom conversion, maximum | 10 rules | Custom conversions; all rules must be met (AND logic) | 2026-12-05 | F1268, F1269 |
| Scheduled report email arrival time of day | 5 to 6 AM local time | Scheduled report emails in the ad account's time zone | 2026-12-05 | F1270 |
| Scheduled report email delay after data processing | 5 to 6 hours | Scheduled report emails, sent after data processing | 2026-12-05 | F1271 |
| Scheduled report email recipients, maximum | 5 email addresses | Scheduled report exports | 2026-12-05 | F1272 |
| Scheduled report running cancelled after no downloads | 3 months | Scheduled reports with no recipient download for 3 consecutive months | 2026-12-05 | F1273 |
| Search ad group conversion count, minimum threshold | 5 conversions | Search ads ad groups; below this, optimize settings and keywords | 2026-12-05 | F1274 |
| Search ads conversion review timing, after campaign flight | 3 days | Search ads keyword conversion reports; most conversions appear after 3 days | 2026-12-05 | F1275 |
| Search ads metrics latency | 8 hours | Search ads campaign metrics | 2026-12-05 | F1276 |
| Seller Center ad reports default click attribution window | 7 days | Seller Center ad reports unless attribution settings are customized | 2026-12-05 | F1277 |
| Seller Center ad reports default view attribution window | 1 day | Seller Center ad reports unless attribution settings are customized | 2026-12-05 | F1277 |
| Shop Ads order attribution window | 7 days | Shop Ads: order attributed to click day, even if order happens later | 2026-12-05 | F1278 |
| Shop buyer inactivity period counted | 180 days | Attribution shop buyer metric; buyers who saw ads within 28 days. **One page gives two figures** (`attribution`) | 2026-12-05 | F1122 |
| Shop buyer inactivity period counted | 90 days | Attribution shop buyer metric; buyers who saw ads within 28 days. **One page gives two figures** (`attribution`) | 2026-12-05 | F1119 |
| Shop visitor inactivity period counted | 180 days | Attribution shop visitor metric; visitors who saw ads within 28 days. **One page gives two figures** (`attribution`) | 2026-12-05 | F1118 |
| Shop visitor inactivity period counted | 90 days | Attribution shop visitor metric; visitors who saw ads within 28 days. **One page gives two figures** (`attribution`) | 2026-12-05 | F1123 |
| SKAN 0-2 day window reporting release time | 4 days | SKAN 4.0 campaigns on the 0 to 2 day window; only postback 1 shown | 2026-12-05 | F1279 |
| SKAN 3.0 postback delay for iOS 14 dedicated campaigns, maximum | 72 hours | iOS 14 or later dedicated campaigns | 2026-12-05 | F1280 |
| SKAN 4.0 attribution window | 35 days | Campaigns on SKAN 4.0 | 2026-12-05 | F1281 |
| SKAN 4.0 attribution windows | 0 to 2, 3 to 7, 8 to 35 days | SKAN 4.0 app campaigns | 2026-12-05 | F1282, F1283 |
| SKAN 4.0 default window used by automated rules | 0 to 2 days | SKAN 4.0 app campaigns turned off by automated rules with no window chosen | 2026-12-05 | F1284–F1286 |
| SKAN 4.0 fine-grained conversion value size | 6 bits | SKAN 4.0 conversion value; 64 combinations | 2026-12-05 | F1287 |
| SKAN 4.0 maximum postback delay from install, postback 1 | 4 days | SKAN 4.0 in-app event postbacks | 2026-12-05 | F1288 |
| SKAN 4.0 maximum postback delay from install, postback 2 | 14 days | SKAN 4.0 in-app event postbacks | 2026-12-05 | F1288 |
| SKAN 4.0 maximum postback delay from install, postback 3 | 41 days | SKAN 4.0 in-app event postbacks | 2026-12-05 | F1288 |
| SKAN 4.0 maximum reporting window | 35 days | SKAN 4.0 reporting for iOS 14 dedicated campaigns | 2026-12-05 | F1289 |
| SKAN 4.0 postback 1 attribution window | 0-2 days | In-app event optimization with Pangle placement | 2026-12-05 | F1290 |
| SKAN 4.0 postback 2 attribution window | 3-7 days | In-app event optimization with Pangle placement | 2026-12-05 | F1290 |
| SKAN 4.0 postback 3 attribution window | 8-35 days | In-app event optimization with Pangle placement | 2026-12-05 | F1290 |
| SKAN 4.0 postback delay for dedicated campaigns | 4 days | iOS 14 or later dedicated campaigns | 2026-12-05 | F1280 |
| SKAN 4.0 random postback delay, postback 1 | 1-2 days | In-app event optimization with Pangle placement | 2026-12-05 | F1291 |
| SKAN 4.0 random postback delay, postbacks 2 and 3 | 1-6 days | In-app event optimization with Pangle placement | 2026-12-05 | F1291 |
| SKAN postback 1 attribution window | 0 to 2 days | SKAN 4.0 app campaigns | 2026-12-17 | F1292, F1293 |
| SKAN postback 1 first populates in Ads Manager | 3 days | Apps migrated to SKAN 4.0, days after migration | 2026-12-05 | F1294 |
| SKAN postback 1 reaches maturity in Ads Manager | 4 days | Apps migrated to SKAN 4.0, days after migration | 2026-12-05 | F1295 |
| SKAN postback 2 attribution window | 3 to 7 days | SKAN 4.0 app campaigns | 2026-12-17 | F1293, F1296 |
| SKAN postback 2 first populates in Ads Manager | 9 days | Apps migrated to SKAN 4.0, days after migration | 2026-12-05 | F1294 |
| SKAN postback 2 reaches maturity in Ads Manager | 14 days | Apps migrated to SKAN 4.0, days after migration | 2026-12-05 | F1295 |
| SKAN postback 3 attribution window | 8 to 35 days | SKAN 4.0 app campaigns | 2026-12-17 | F1293, F1297 |
| SKAN postback 3 first populates in Ads Manager | 36 days | Apps migrated to SKAN 4.0, days after migration | 2026-12-05 | F1294 |
| SKAN postback 3 reaches maturity in Ads Manager | 41 days | Apps migrated to SKAN 4.0, days after migration | 2026-12-05 | F1295 |
| SKAN view-through attribution window, default | 24 hours | iOS 14 dedicated campaigns; cannot be changed | 2026-12-05 | F1298 |
| Split test estimated testing power, minimum | 80% | Split test budget choice | 2026-12-05 | F1299 |
| Split test results confidence level | 90% | Split test results and winning ad group labels | 2026-12-17 | F1300–F1302 |
| Split test run length, maximum | 60 days | Split tests | 2026-12-05 | F1303 |
| Split test schedule, minimum for a useful sample | 7 days | Split tests in Ads Manager | 2026-12-17 | F1304–F1307 |
| Standard web attribution window, post-click, no Advanced Matching | 1 day | Web campaigns without Advanced Matching, post-click | 2026-12-05 | F1308 |
| Status update delay after TikTok receives event data, maximum | 2 hours | Data connection and optimization event statuses | 2026-12-05 | F1309 |
| Summary core metrics selectable, maximum | 4 core metrics | View Report Summary; Spend always included | 2026-12-05 | F1310 |
| Summary date range length | 3 to 30 days | Summary in view report date range | 2026-12-05 | F1311 |
| Summary report date range | 3 to 30 days | View Report Summary tab at campaign level | 2026-12-05 | F1312, F1313 |
| Synchronous audience report, behavior_id IDs queried, maximum before blocking | 200 IDs | Business API: Reporting performance improvements page; an allowlist-only optimization raises it to 2000 | 2026-12-18 | F2000 |
| Synchronous audience report, interest_category IDs queried, maximum | 3000 IDs | Business API: Reporting performance improvements page; requests above it are blocked; interest_category_tier2, _tier3 and _tier4 are limited to 150, 100 and 100 | 2026-12-18 | F2000 |
| Synchronous report date range, daily dimension | 30 days | Reporting API v2.0 synchronous reports with stat_time_day; the Business API Run a synchronous report guide gives the same for basic, audience, playable ad and DSA reports | 2026-12-18 | F1314, F2006 |
| Synchronous report date range, hourly dimension | 1 day | Reporting API v2.0 synchronous reports with stat_time_hour | 2026-12-17 | F1314 |
| Synchronous report date range, other cases | 365 days | Reporting API v2.0 synchronous reports with other time dimensions; the Business API Run a synchronous report guide gives the same for those reports | 2026-12-18 | F1314, F2006 |
| Synchronous report date range, weekly dimension | 180 days | Reporting API v2.0 synchronous reports with stat_time_week | 2026-12-17 | F1314 |
| Synchronous report IDs per filter, maximum | 100 IDs | Synchronous reports filtered in batches when over 20,000 ads | 2026-12-17 | F1315 |
| Synchronous report maximum IDs returned | 20,000 IDs | Reporting API v2.0 synchronous reports, including total metrics | 2026-12-17 | F1316–F1318 |
| Synchronous report page size range | 1 to 1,000 rows | Reporting API v2.0 synchronous reports | 2026-12-17 | F1319 |
| Target ROAS conversion windows | 7-day click, 7-day engaged view, 1-day view days | Target ROAS bidding strategy for app VBO | 2026-12-05 | F1320 |
| Transition period after moving to SKAN 4.0 | 4 to 5 days | Campaigns moving to SKAN 4.0 | 2026-12-05 | F1321 |
| ttclid length, maximum | 1,000 characters | Business API: Send TikTok click ID (ttclid) page; do not truncate it on the server | 2026-12-18 | F2080 |
| ttclid stored value lifetime, recommended minimum | 28 days | Business API: Send TikTok click ID (ttclid) page; cookie or local storage, overwritten when a new ttclid appears | 2026-12-18 | F2079 |
| utm_source coverage, recommended level | 100% | Google Analytics identification of TikTok ad traffic | 2026-12-05 | F1322 |
| View attribution window | 1 day | VSA and PSA shop-level reporting; Tokopedia Product Shopping Ads | 2026-12-05 | F1136, F1137 |
| View-through window offered by MMPs, maximum | 24 hours | Mobile measurement partners (MMPs) view-through attribution window. **Pages disagree**; this figure: TikTok page `about-view-through-attribution-vta` | 2026-12-05 | F1239 |
| View-through window offered by MMPs, maximum | 48 hours | Mobile measurement partners (MMPs) view-through attribution window. **Pages disagree**; this figure: TikTok page `about-reporting-discrepancies-between-tiktok-ads-manager-and-mmps` | 2026-12-05 | F1238 |
| Wait after postback window, mode 1 | 4 days | IOS14_CAMPAIGN created as DISABLE, postback_window_mode POSTBACK_WINDOW_MODE1 (first postback) | 2026-12-17 | F1258 |
| Wait after postback window, mode 2 | 13 days | IOS14_CAMPAIGN created as DISABLE, postback_window_mode POSTBACK_WINDOW_MODE2 | 2026-12-17 | F1258 |
| Wait after postback window, mode 3 | 41 days | IOS14_CAMPAIGN created as DISABLE, postback_window_mode POSTBACK_WINDOW_MODE3 | 2026-12-17 | F1258 |
| Wait before judging SKAN performance | 72 hours | iOS 14 dedicated campaigns, for all conversion post-backs to arrive | 2026-12-05 | F1323 |
| Wait before reviewing bidding ratio, delayed postback | 7 days | Smart+ App campaigns | 2026-12-05 | F1324 |
| Web attribution window with Advanced Matching, post-click | 7 days | Web campaigns with Advanced Matching on | 2026-12-05 | F1325 |
| Web attribution window with Advanced Matching, post-view | 1 day | Web campaigns with Advanced Matching on | 2026-12-05 | F1325 |
| Web lead generation pixel events needed for Automotive Ads signals, minimum | 3 events | Automotive Ads signals; View Content also mandatory | 2026-12-05 | F1326 |
| Window for Active data connection status | 7 days | Data connections ready for campaign creation; a different object from Events Manager event status | 2026-12-05 | F1327 |
| Window for recommended signal volume | 14 days | Lead quality signal postbacks and Deep Funnel Optimization signal volume | 2026-12-05 | F1262, F1263 |
| Window with no event data for Waiting for activity status | 90 days | Data connection for website optimization | 2026-12-05 | F1328 |
| Window with no optimization events before destination URL warning | 7 days | Data connection for website optimization; destination domain warning | 2026-12-05 | F1329 |

Sources: F1107–F1329

## Catalog, shop and commerce

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| Additional image links per destination or product, maximum | 10 image links | Travel destinations and catalog products, comma separated or image URLs; the Business API generic catalog CSV feed page gives 20 (see 'Additional image links per generic catalog product, maximum') | 2026-12-18 | F1330, F1331, F2028 |
| Additional image links per flight, maximum | 20 image links | Travel flights, comma separated | 2026-12-05 | F1332 |
| Additional image links per generic catalog product, maximum | 20 links | Business API: Generic catalog CSV feed parameters page, additional_image_link. The Help Center row 'Additional image links per destination or product, maximum' gives 10 for a travel destination; the pages do not say whether the feeds are meant to differ | 2026-12-18 | F1330, F2028 |
| Additional videos or images per catalog creative, maximum | 30 videos or images | Smart+ Catalog campaigns | 2026-12-05 | F1333 |
| Affiliate commission rate to lower to as GMV grows, recommended | 5% or 1% | TikTok Shop affiliate commission: start at 10% with no benchmarks, then lower as GMV grows | 2026-12-05 | F1334 |
| Affiliate commission rate range set by seller | 1 to 80% | Affiliate commissions in Seller Center: open, target collaborations and Shop Ads | 2026-12-05 | F1335–F1337 |
| Affiliate cost estimate lookback window | 14 days | Affiliate cost estimate, average commission rate of selected products | 2026-12-05 | F1338 |
| Agency GMV Max authorization lead time, S-level promotions | 2 days | Agency GMV Max authorization before S-level promotions | 2026-12-05 | F1339 |
| Agency GMV Max authorization lead time, SS-level promotions | 7 days | Agency GMV Max authorization before SS-level promotions | 2026-12-05 | F1339 |
| Appeal evidence period, past days | 30 days | Business model appeal (order or delivery details); fulfillment appeal (shipping list) | 2026-12-05 | F1340–F1342 |
| Appeal evidence tracked orders, minimum | 10 orders | Business model appeal (delivery tracking); fulfillment appeal (shipment tracking) | 2026-12-05 | F1340–F1342 |
| Automotive trim field length, maximum | 50 characters | Automotive inventory and model catalogs, trim field | 2026-12-05 | F1343, F1344 |
| Billing event CPC, optimization goals | CLICK and PAGE_VISIT | /adgroup/create/ optimization_goal values billed as CPC | 2026-12-17 | F1345 |
| Billing event CPM, optimization goals | SHOW and REACH | /adgroup/create/ optimization_goal values billed as CPM | 2026-12-17 | F1345 |
| Billing event CPV, optimization goals | ENGAGED_VIEW, ENGAGED_VIEW_FIFTEEN | /adgroup/create/ optimization_goal values billed as CPV | 2026-12-17 | F1345 |
| Billing event OCPM, optimization goals | CONVERT, INSTALL, IN_APP_EVENT, TRAFFIC_LANDING_PAGE_VIEW, LEAD_GENERATION, CONVERSATION, FOLLOWERS, VALUE, AUTOMATIC_VALUE_OPTIMIZATION, PRODUCT_CLICK_IN_LIVE, MT_LIVE_ROOM and DESTINATION_VISIT | /adgroup/create/ optimization_goal values billed as OCPM | 2026-12-17 | F1345 |
| Business Center users per catalog, maximum | 100 users | Catalog user assignment | 2026-12-05 | F1346, F1347 |
| Campaign Health signal time windows | 1, 7 or 30 days | GMV Max Campaign Health labels; past day or rolling windows | 2026-12-05 | F1348 |
| Campaign length, manual Amazon catalog ads | 21 days | Manual Amazon catalog ads | 2026-12-05 | F1349 |
| Catalog CSV feed address field length, maximum | 150 characters | Business API: Generic catalog CSV feed parameters page; address_street, address_city, address_region and address_postal_code | 2026-12-18 | F2027 |
| Catalog CSV feed custom_label_0 to custom_label_6 length, maximum | 500 characters | Business API: Generic catalog CSV feed parameters page; each field; **Similar rows give different figures**: the Help Center row 'Product custom_label field length, maximum' gives a different figure; neither page says whether the feeds differ | 2026-12-18 | F1433, F2027 |
| Catalog CSV feed description length, maximum | 5,000 characters | Business API: Generic catalog CSV feed parameters page; **Similar rows give different figures**: the Help Center row 'Product description length, maximum' gives a different figure; neither page says whether the feeds differ | 2026-12-18 | F1434, F2027 |
| Catalog CSV feed item_id length, maximum | 100 characters | Business API: Generic catalog CSV feed parameters page | 2026-12-18 | F2027 |
| Catalog CSV feed title length, maximum | 500 characters | Business API: Generic catalog CSV feed parameters page; **Similar rows give different figures**: the Help Center row 'Product title length, maximum' gives a different figure; neither page says whether the feeds differ | 2026-12-18 | F1434, F2027 |
| Catalog data file size, maximum | 50 GB | TikTok catalog data files | 2026-12-05 | F1350 |
| Catalog event match rate target | 100% | Catalog event match rates; aim for approaching this value | 2026-12-05 | F1351 |
| Catalog freeze inactivity period | 28 days | Catalogs with no advertising activity | 2026-12-05 | F1352 |
| Catalog ID and text field length, maximum | 100 characters | Automotive make, model, exterior color, vehicle_id; travel hotel_id; streaming media_id | 2026-12-05 | F1353–F1360 |
| Catalog image format | JPEG or PNG | All catalog images | 2026-12-05 | F1361 |
| Catalog image URL extension requirement | .jpeg or .png | Catalog images uploaded by link; URL must end in this extension | 2026-12-05 | F1362 |
| Catalog match rate lookback window | 7 days | Catalog match rate; should stay about the same over this window | 2026-12-05 | F1363 |
| Catalog match rate target for Video Shopping Ads, minimum | 90% | Video Shopping Ads catalog match rate for optimal performance | 2026-12-05 | F1364 |
| Catalog product availability_region locations, maximum | 998 locations | Business API: Upload products via a JSON schema page; up to 2 strings per array, each up to 499 characters | 2026-12-18 | F2024 |
| Catalog product DMA list size, maximum | 500 | Business API: Upload products via a JSON schema page; US catalogs only | 2026-12-18 | F2024 |
| Catalog product image link accepted file types | .jpeg or .png | Catalog product image links | 2026-12-05 | F1365 |
| Catalog product image maximum size | 1290 x 2790 pixels | Business API: Generic catalog CSV feed parameters page; image_link and additional_image_link, JPG or PNG | 2026-12-18 | F2028 |
| Catalog product image minimum size | 500 x 500 pixels | Catalog product images | 2026-12-05 | F1366 |
| Catalog product postal codes, maximum | 500 postal codes | Business API: Upload products via a JSON schema page; each postal code up to 20 characters | 2026-12-18 | F2024 |
| Catalog product requests per hour per catalog, maximum | 1,000 requests | Business API: Upload products, update products and remove products pages; the remove page also allows only one upload or delete request at a time per catalog, and the latter of two simultaneous requests fails | 2026-12-18 | F2024–F2026 |
| Catalog product upload, products per request, maximum | 5000 products | Business API: Upload products via a JSON schema page; processed asynchronously. The update products page gives the same figure | 2026-12-18 | F2024, F2025 |
| Catalog product-volume change that can indicate misconfiguration | 20% | Catalog match rate after replacing catalog or large product-volume changes | 2026-12-05 | F1367 |
| Catalog update and delete endpoints rate limit by level (QPS / QPM / QPD) | Basic 2 / 120 / 172,800; Advanced 2 / 120 / 172,800; Premium 5 / 300 / 432,000; Ultimate 5 / 300 / 432,000 | /catalog/product/update/ and /catalog/product/delete/. Partial list: only some endpoints are recorded; the rate-limits page has more. | 2026-12-17 | F1368 |
| Catalog update time after triggered event, maximum | 15 minutes | Pixel Upload catalog updates | 2026-12-05 | F1369 |
| Catalog upload endpoints rate limit by level (QPS / QPM / QPD) | Basic 5 / 300 / 432,000; Advanced 5 / 300 / 432,000; Premium 10 / 600 / 864,000; Ultimate 10 / 600 / 864,000 | /catalog/product/file/ and /catalog/product/upload/. Partial list: only some endpoints are recorded; the rate-limits page has more. | 2026-12-17 | F1370 |
| Catalog video duration, TikTok placement | 5 to 60 seconds | Business API: Upload catalog videos via a file URL page; bitrate above 516.00 kbps | 2026-12-18 | F2029 |
| Catalog video file size, maximum, via file URL | 100 MB | Business API: Upload catalog videos via a file URL page; video_link | 2026-12-18 | F2029 |
| Catalog video name length, maximum | 500 characters | Business API: Upload catalog videos via a file URL page; video_name | 2026-12-18 | F2029 |
| Catalogs managed per user, maximum | 100 catalogs | Each Business Center user managing catalogs | 2026-12-05 | F1347 |
| Catalogs per Business Center, maximum | 2,000 catalogs | Business Centers managing catalogs | 2026-12-05 | F1371 |
| Creative boost minimum extra daily budget, Product GMV Max | 10 (USD) | Business API: Create a max delivery or creative boost session. Live GMV Max Creative Boost is on the row 'Minimum Creative Boost budget' | 2026-12-18 | F2063 |
| Creative boost videos per Product GMV Max campaign, maximum | 100 videos | Business API: Create a max delivery or creative boost session; one active creative boost session per video | 2026-12-18 | F2064 |
| Creative upload window before each Key LIVE event day | 7 days | Key LIVE benefits | 2026-12-05 | F1372 |
| Custom label field length, maximum | 500 characters | Travel flight custom_label fields and streaming catalog custom labels | 2026-12-05 | F1373, F1374 |
| Custom number field allowed range | 0 to 4294967295 | Automotive custom number fields; whole numbers only | 2026-12-05 | F1375 |
| Custom promotion day schedules per GMV Max campaign, maximum | 50 schedules | custom_schedule_list in the GMV Max update request | 2026-12-18 | F1961 |
| Customized posts added per update request, maximum | 200 additional posts | custom_anchor_video_list in /campaign/gmv_max/update/, sent as the full list including the original posts | 2026-12-18 | F1968, F1969 |
| Customized posts per Product GMV Max campaign, maximum | 2,000 posts | custom_anchor_video_list: the update request max size, added in steps of at most 200 per request; the field is to be deprecated by January 15th, 2027 | 2026-12-18 | F1968, F1969 |
| Customized videos in campaign-level custom list, maximum | 200 videos | Product GMV Max campaign-level customized posts at creation, only until 15 January 2027; one campaign can later hold more (see the customized posts per campaign row) | 2026-12-18 | F1376, F1968 |
| Daily orders needed for ROI protection eligibility, minimum | 20 daily orders | GMV Max campaigns; more than this many orders; the Business API page says more than 20 conversions in 24 hours, not orders | 2026-12-18 | F1377, F2055 |
| days_on_lot minimum | 0 or more | Automotive inventory days_on_lot field | 2026-12-05 | F1378 |
| Dynamic Showcase Ads access delay after setup, up to | 48-72 hours | Dynamic Showcase Ads, Ecwid setup | 2026-12-05 | F1379 |
| Flight description length, maximum | 20,000 characters | Travel flight description, optional field | 2026-12-05 | F1380 |
| Flight internal label amount limit | 5,000 | Travel flight internal labels | 2026-12-05 | F1381 |
| Flight internal label length, maximum | 100 characters | Travel flight internal labels, each label | 2026-12-05 | F1381 |
| Fulfillment appeal video length, minimum | 10 seconds | Fulfillment appeals: unboxing video (consistency) or stock video (proof of product) | 2026-12-05 | F1382, F1383 |
| GMV Max accelerate testing, video age | past 7 days | Business API: Get the details of a GMV Max campaign; uploaded or authorized videos and new or updated product links are prioritized for testing | 2026-12-18 | F2058 |
| GMV Max auto budget increase condition | at least 90% of the ROI target and at least 80% of the budget used | Business API: Get the details of a GMV Max campaign, non-promotion days; the budget resets to the original amount each day | 2026-12-18 | F2057 |
| GMV Max campaign list campaign_ids per filter, maximum | 100 IDs | Business API: Get GMV Max campaigns; campaign_ids filter | 2026-12-18 | F2053 |
| GMV Max campaign list page_size range | 1 to 100 (default 10) | Business API: Get GMV Max campaigns | 2026-12-18 | F2054 |
| GMV Max campaign list stores per filter, maximum | 10 stores | Business API: Get GMV Max campaigns; store_ids filter | 2026-12-18 | F2053 |
| GMV Max end time, latest | 2038-01-01 00:00:00 | schedule_end_time in the create request; it cannot be later | 2026-12-18 | F1967 |
| GMV Max post AUTHORIZATION_NEEDED status update time | 20 minutes | Business API: GMV Max reports; updated within this time of authorization | 2026-12-18 | F2039 |
| GMV Max post NOT_ACTIVE: days since upload without gross revenue | 30 days | Business API: GMV Max reports: uploaded more than this many days ago and no gross revenue in the past this many days | 2026-12-18 | F2039 |
| GMV Max posts endpoint identity_list entries, maximum | 20 identities | Business API: Get posts for a Product GMV Max campaign page; TT_USER, BC_AUTH_TT or TTS_TT | 2026-12-18 | F2070 |
| GMV Max posts endpoint SPU IDs per request, maximum | 50 SPU IDs (exactly 1 when custom_posts_eligible is true) | Business API: Get posts for a Product GMV Max campaign page | 2026-12-18 | F2069 |
| GMV Max posts removable from a campaign created in TikTok Ads Manager, maximum | 2,500 posts | Business API: Remove or add back creatives in a GMV Max campaign page | 2026-12-18 | F2067 |
| GMV Max posts removable from a campaign created via API, maximum | 10,000 posts | Business API: Remove or add back creatives in a GMV Max campaign page | 2026-12-18 | F2067 |
| GMV Max promotion days target ROI multiplier | 90, 80 or 70 (default 90 on create) | Business API: Create a GMV Max campaign, promotion_days.roas_bid_multiplier: target ROI cut by 10, 20 or 30 percent | 2026-12-18 | F2075 |
| GMV Max recommendation item_group_ids, maximum | 50 SPU IDs | Business API: Get the recommended GMV Max ROI target and budget; Product GMV Max | 2026-12-18 | F2060 |
| GMV Max recommended budget, average ad spend period | 14 days | Business API: Get the recommended GMV Max ROI target and budget; previous days of average ad spend | 2026-12-18 | F2061 |
| GMV Max remove or add back creatives, posts per request, maximum | 400 posts | Business API: Remove or add back creatives in a GMV Max campaign page | 2026-12-18 | F2067 |
| GMV Max report date range, with stat_time_day | 30 days | Business API: /gmv_max/report/get/ | 2026-12-18 | F2036 |
| GMV Max report date range, with stat_time_hour | 1 day | Business API: /gmv_max/report/get/; up to one day | 2026-12-18 | F2036 |
| GMV Max report date range, without day or hour breakdown | 365 days | Business API: /gmv_max/report/get/; without stat_time_day or stat_time_hour in dimensions | 2026-12-18 | F2036 |
| GMV Max report filter IDs, maximum | 100 IDs | Business API: /gmv_max/report/get/ campaign_ids, item_group_ids and room_ids, each | 2026-12-18 | F2038 |
| GMV Max report page_size range | 1 to 1,000 (default 10) | Business API: /gmv_max/report/get/ | 2026-12-18 | F2037 |
| GMV Max report stores per request, maximum | 1 store | Business API: /gmv_max/report/get/ store_ids | 2026-12-18 | F2035 |
| GMV Max ROI protection compensation, ROI result threshold | under 90% of the target | Business API: Get GMV Max campaigns; in effect when the ads drive more than 20 conversions in 24 hours | 2026-12-18 | F2055 |
| GMV Max ROI protection eligibility reset | 24 hours | Business API: Get GMV Max campaigns; stays eligible if the ROI is not edited, delivery is not paused and max delivery is not enabled | 2026-12-18 | F2056 |
| GMV Max ROI target decimal places, maximum | 1 decimal place | roas_bid in the create and update requests (examples 3.2 and 3) | 2026-12-18 | F1965, F1970 |
| GMV Max session details, session_ids per request, maximum | 20 session_ids | Business API: Get details of max delivery or creative boost sessions | 2026-12-18 | F2066 |
| GMV Max start time, earliest | 12 hours before the current time | schedule_start_time in the create request, format YYYY-MM-DD HH:MM:SS (UTC+0) | 2026-12-18 | F1966 |
| GMV Max start time, latest | 2028-01-01 00:00:00 | schedule_start_time in the create request; it cannot be later | 2026-12-18 | F1966 |
| GMV Max temporary profile image URL validity | around 48 hours | Business API: Get the details of a GMV Max campaign; call the info endpoint again for a new URL | 2026-12-18 | F2059 |
| GMV Max temporary video cover URL validity | around 24 hours | Business API: Get the details of a GMV Max campaign; call the info endpoint again for a new URL | 2026-12-18 | F2059 |
| GMV Max temporary video preview URL validity | 6 hours | Business API: Get the details of a GMV Max campaign; call the info endpoint again for a new URL | 2026-12-18 | F2059 |
| GMV Max wait before checking creative status after removing or adding back | 20 minutes | Business API: Remove or add back creatives in a GMV Max campaign page; check with /gmv_max/report/get/ | 2026-12-18 | F2068 |
| Google Product Category levels, recommended | 2 to 3 levels | Catalog product classification | 2026-12-05 | F1384 |
| Gross revenue for a strong LIVE GMV Max profile, threshold | 1,000 USD | LIVE GMV Max, gross revenue in the last 7 days | 2026-12-05 | F1385 |
| GTIN-12 digit count | 12 digits | North American UPC gtin, converted from UPC-E | 2026-12-05 | F1386 |
| GTIN-13 and Book ISBN-13 digit count | 13 digits | GTIN-13 (European EAN) and Book ISBN-13 gtin values | 2026-12-05 | F1387–F1389 |
| Guest rating number_of_reviewers minimum | 0 or more | Hotel guest_rating number_of_reviewers field | 2026-12-05 | F1390 |
| Hero SKU product set threshold | 1-3 products | Catalogs with only this many products; hero SKU product sets recommended | 2026-12-05 | F1391 |
| Hotel category values, maximum | 3 category values | Hotel catalog category field, comma separated | 2026-12-05 | F1392 |
| Hotel guest rating max_score allowed range | 0 to 100 | Hotel guest_rating max_score field | 2026-12-05 | F1393 |
| Hotel latitude allowed range | -90 to 90 | Hotel latitude catalog field | 2026-12-05 | F1394 |
| Hotel longitude allowed range | -180 to 180 | Hotel longitude catalog field | 2026-12-05 | F1395 |
| Hotel star rating allowed range | 1 to 5 | Hotel star_rating catalog field | 2026-12-05 | F1396 |
| Identities in AUTO_SELECTION creative mode, maximum | 20 identities | Product GMV Max campaigns, AUTO_SELECTION creative mode | 2026-12-17 | F1376 |
| ITF-14 gtin digit count | 14 digits | Multipack ITF-14 gtin values | 2026-12-05 | F1397 |
| Live GMV Max Target ROI manual adjustments per day, maximum | 2 adjustments | Live GMV Max ROI protection; more than this makes that day ineligible | 2026-12-05 | F1398 |
| Livestream start window after planned start time | 48 hours | LIVE Shopping Ads | 2026-12-05 | F1399 |
| Marketplace vehicle mileage, minimum | 500 miles or kilometers | Automotive Marketplace listings; vehicles must have more than this | 2026-12-05 | F1400 |
| Max delivery session minimum daily budget | 10 (USD) | Business API: Create a max delivery or creative boost session; one product (SPU) per session | 2026-12-18 | F2062 |
| Max delivery session start time, earliest after the update time | 5 minutes | Business API: Update a max delivery or creative boost session; the start time cannot be earlier than the current time plus this | 2026-12-18 | F2065 |
| Maximum item group IDs, product set video shopping ads | 20 item group IDs | Video shopping ads from a catalog, product_specific_type PRODUCT_SET | 2026-12-17 | F1401 |
| Maximum item group IDs, TikTok Shop product shopping ads | 50 item group IDs | Product Shopping Ads from a TikTok Shop, /ad/create/ | 2026-12-17 | F1402 |
| Maximum preferred videos for LIVE GMV Max | 10 videos | LIVE GMV Max campaigns, videos prioritised by the system | 2026-12-05 | F1403, F1404 |
| Maximum products added to an Open Collaboration plan at once | 50 products | GMV Max campaigns, Open Collaboration plan | 2026-12-05 | F1405 |
| Maximum products for TikTok Storefront | 1,000 products | TikTok Storefront, Shopify app | 2026-12-05 | F1406 |
| Maximum products per creative, automotive ads | 20 products | Automotive ads with Specific Products, video and Carousel formats | 2026-12-05 | F1407, F1408 |
| Maximum showcase products, SHOWCASE source | 20 products | Product Shopping Ads from a TikTok Shop, SHOWCASE source | 2026-12-17 | F1402 |
| Maximum SKU IDs, customized-product video shopping ads | 20 SKU IDs | Video shopping ads from a catalog, product_specific_type CUSTOMIZED_PRODUCTS | 2026-12-17 | F1401 |
| Maximum videos excluded by bulk creative exclusion filters | 200 videos | Autoselect-video Product GMV Max campaigns, paid traffic | 2026-12-05 | F1409 |
| Maximum videos removed at one time, LIVE GMV Max | 20 videos | LIVE GMV Max campaigns | 2026-12-05 | F1410 |
| Minimum approved active products for template video | 20 products | Template video generation | 2026-12-05 | F1411 |
| Minimum assets or rows in streaming ads catalog | 5 assets or rows | Streaming ads catalog | 2026-12-05 | F1412 |
| Minimum buyer age for TikTok Shop purchases and shopping audiences | 18 years | TikTok Shop purchases; live and video shopping ads age targeting | 2026-12-05 | F1413–F1416 |
| Minimum in-stock, approved, active products in catalog | 4 products | Catalog ads for website conversions objective | 2026-12-05 | F1417 |
| Minimum lead time before campaign start date | 2 days | Manual Amazon catalog ads, start date set ahead | 2026-12-05 | F1349 |
| Minimum products for automatic SKU mapping to each video | 20 products | Video Shopping Ads catalog campaigns; 20 or fewer products map all SKUs automatically | 2026-12-05 | F1418, F1419 |
| Minimum products on website for auto-generated commerce catalog | 2 products | Auto-generated commerce catalogs | 2026-12-05 | F1420 |
| Minimum Shop Ads commission rate | 30% of Standard commission rate | Open collaboration Shop Ads commission | 2026-12-05 | F1421 |
| New non-AI-generated creatives to qualify for Key LIVE benefits, minimum | 70 creatives | Key LIVE benefits | 2026-12-05 | F1372 |
| New vehicle mileage value | 0 | Automotive catalogs; new vehicles must use 0 (used vehicles use current mileage) | 2026-12-05 | F1422, F1423 |
| Non-promotional days averaged for promotional ROI goal | 7 days | Promotion days for GMV Max; lower of this average or entered ROI | 2026-12-05 | F1424 |
| Older customized posts details, videos per request, maximum | 20 videos | Business API: Get details of videos in customized posts page; custom_anchor_video_list | 2026-12-18 | F2074 |
| Organic posting interval per synced product, maximum recommended | 2 days | TikTok Storefront synced products | 2026-12-05 | F1425 |
| Organic videos per synced product, minimum recommended | 2 videos | TikTok Storefront synced products | 2026-12-05 | F1425 |
| Origin airport code length, required | 3 characters | Travel flight origin_airport, IATA code | 2026-12-05 | F1426 |
| Pixel activity window for Pixel Upload | 7 days | Pixel Upload; pixel must have posted a new event in this window | 2026-12-05 | F1427 |
| Posts in CUSTOM_SELECTION creative mode, maximum | 50 posts | Product GMV Max campaigns, CUSTOM_SELECTION creative mode | 2026-12-17 | F1376 |
| Preferred videos prioritized for delivery, maximum | 10 videos | LIVE GMV Max campaign | 2026-12-05 | F1428 |
| Priority field accepted values | 0 through 5 | Hotel and flight priority catalog fields | 2026-12-05 | F1429, F1430 |
| Product count above which relevant products are matched to videos | 20 products | Amazon catalog ads, campaigns with more than 20 products | 2026-12-05 | F1431 |
| Product count threshold for automatic SKU-to-video mapping | 20 products | Amazon catalog ads, campaigns with 20 or fewer products | 2026-12-05 | F1432 |
| Product custom_label field length, maximum | 100 characters | Product catalog custom_label fields; **Similar rows give different figures**: the Business API generic catalog CSV feed page gives different figures (see the "Catalog CSV feed" rows); neither page says whether the feeds differ | 2026-12-18 | F1433, F2027 |
| Product description length, maximum | 20,000 characters | Catalog products; **Similar rows give different figures**: the Business API generic catalog CSV feed page gives different figures (see the "Catalog CSV feed" rows); neither page says whether the feeds differ | 2026-12-18 | F1434, F2027 |
| Product feed update recency threshold | 7 days | Catalog product feeds; no update triggers a catalog issue | 2026-12-05 | F1435 |
| Product image file formats for Pixel Upload | JPG or PNG | Product images in Pixel Upload catalogs | 2026-12-05 | F1436 |
| Product image or video size, minimum | 500x500 pixels | Catalog product images or videos | 2026-12-05 | F1437 |
| Product link range, SHOP_PLP creative | 6 to 50 product links | SHOP_PLP creative type, listed in the /ad/create/ response | 2026-12-18 | F892 |
| Product linkage lookup, videos per request, maximum | 20 videos | Business API: Get product linkage details of videos in customized posts page | 2026-12-18 | F2073 |
| Product Set SKU list upload, maximum per file | 5,000 SKUs | Product Set SKU list uploads | 2026-12-05 | F1438 |
| Product SPU IDs per GMV Max create or update request, maximum | 50 SPU IDs | item_group_ids for a Product GMV Max campaign with CUSTOMIZED_PRODUCTS | 2026-12-18 | F1958, F1959 |
| Product sync time, Amazon Buy with Prime or Multi-Channel Fulfillment | 24 to 48 hours | Amazon Buy with Prime and Multi-Channel Fulfillment product sync | 2026-12-05 | F1439, F1440 |
| Product title length, maximum | 150 characters | Catalog products; **Similar rows give different figures**: the Business API generic catalog CSV feed page gives different figures (see the "Catalog CSV feed" rows); neither page says whether the feeds differ | 2026-12-18 | F1434, F2027 |
| Products chosen with Specific products, maximum | 20 products | Catalog ads with Specific products: app sales, website conversions, Smart+ app | 2026-12-05 | F1441–F1443 |
| Products chosen with Specific products, maximum | 300 products | Product Shopping Ads in the Seller Center app | 2026-12-05 | F1444 |
| Products chosen with Specific products, maximum | 300 products | Product Shopping Ads on Tokopedia placement | 2026-12-05 | F304 |
| Products chosen with Specific products, maximum | 50 products | Product Shopping Ads, Specific products from your shop (not Seller Center app or Tokopedia) | 2026-12-05 | F1445 |
| Products in broad product sets, recommended | 100+ products | Streaming ads product sets | 2026-12-05 | F1446 |
| Products in stock, approved and activated, minimum | 4 products | Smart+ Catalog app prospecting and website and app campaigns | 2026-12-05 | F1447, F1448 |
| Products needed to launch TikTok Shopping, minimum | 1 product | TikTok Ecwid store setup | 2026-12-05 | F1449 |
| Products needed to launch TikTok Storefront, minimum | 1 product | TikTok Storefront, Shopify app | 2026-12-05 | F1406 |
| Products per auto-created GMV Max campaign, maximum | 400 products | One-click GMV Max auto-created campaigns per merchant; more products create more campaigns | 2026-12-05 | F1450, F1451 |
| Products per catalog data file, maximum | 20 million products | TikTok catalog data files | 2026-12-05 | F1350 |
| Products per catalog feed, maximum recommended | 50 million products | Businesses with wide product ranges; split into feeds of at most this size | 2026-12-05 | F1452 |
| Products per customized post link, maximum | 1 SPU ID | spu_id_list inside custom_anchor_video_list | 2026-12-18 | F1968 |
| Products per online bulk discount registration, maximum | 30,000 products | GMV Max one-click creation, online bulk registration with one shared discount | 2026-12-05 | F1453 |
| Products per online registration with individual discounts, maximum | 50 products | GMV Max one-click creation, online registration with per-product discounts | 2026-12-05 | F1454 |
| Products per open collaboration, maximum | 50 products | Open collaborations set up in Seller Center | 2026-12-05 | F1455 |
| Products per Product Anchor Link ad | 1 to 20 products | Product Anchor Link ads in Video Shopping Ads | 2026-12-05 | F1456 |
| Products per Video Shopping Ad, maximum | 20 products | Video Shopping Ads, specific products option | 2026-12-05 | F1457, F1458 |
| Products selectable for creator videos, maximum | 1,000 products | Video Shopping Ads with catalog for TikTok One creator videos | 2026-12-05 | F1459 |
| Products shown in interactive add-ons, maximum | 20 products | Interactive add-ons for Video Shopping Ads | 2026-12-05 | F1460 |
| Products used for automatic commission optimization | 30% of products | Open collaboration automatic commission, based on top products | 2026-12-05 | F1461 |
| Promotion days and automatic budget increase percentage, allowed range | 50 to 300 (default 50) | GMV Max create and update requests: budget_increase_percentage, 50 meaning a 50% increase; the update page states the range but no default | 2026-12-18 | F1962, F1963, F1964 |
| Promotion days and automatic budget increases per day, allowed range | 1 to 10 (default 10) | GMV Max create and update requests: increase_limit, 10 meaning up to 10 increases per day; the update page states the range but no default | 2026-12-18 | F1962, F1963, F1964 |
| Promotion days turned on before event, lead time | 3 to 5 days | Promotion days for GMV Max | 2026-12-05 | F1462 |
| Promotional offers per ad, maximum | 35 promotional offers | Smart Traffic ads | 2026-12-05 | F1463 |
| Recommended budget relative to historical non-LIVE GMV | 2× historical non-LIVE GMV | Product GMV Max campaigns | 2026-12-05 | F1464 |
| Recommended creative exploration videos per round | 50 to 70 videos | LIVE GMV Max campaigns | 2026-12-05 | F1465 |
| Recommended custom label length | 20 characters | Travel destination and hotel custom_label fields | 2026-12-05 | F1466, F1467 |
| Recommended daily livestream hours, minimum | 8 hours per day | LIVE GMV Max; more than 8 hours recommended for larger single-session GMV increase | 2026-12-05 | F1468 |
| Recommended minimum assets or rows in streaming ads catalog | 10 assets or rows | Streaming ads catalog | 2026-12-05 | F1412 |
| Recommended minimum products for TikTok Storefront | 5 products | TikTok Storefront, Shopify app | 2026-12-05 | F1406 |
| Recommended minimum videos for Smart+ Catalog Ads | 6 videos | Smart+ Catalog Ads campaigns | 2026-12-05 | F1469 |
| Recommended minimum videos, Smart+ catalog campaign | 6 videos | Smart+ catalog campaigns | 2026-12-05 | F1470 |
| Recommended new video creatives per day | 5 to 10 videos per day | LIVE GMV Max campaigns | 2026-12-05 | F1465 |
| Recommended product count range | 5 to 2000 products | TikTok Ecwid store setup | 2026-12-05 | F1449 |
| Recommended synced product range for a Storefront | 5 to 2,000 products | TikTok Storefront | 2026-12-05 | F1471 |
| Recommended video creatives, manual Amazon catalog ads | 5 videos | Manual Amazon catalog ads with eligible products | 2026-12-05 | F1472 |
| Rejected catalog product appeals per month, maximum | 50 products | Rejected catalog product appeals, submitted in batches | 2026-12-05 | F1473 |
| Removal time after catalog opt-out request, approximate | 36 hours | Catalog Listing Ads after an opt-out request | 2026-12-05 | F1474 |
| Request ID idempotency cache time, GMV Max create | 10 seconds | request_id of /campaign/gmv_max/create/: a retry with the same ID inside this time succeeds only once; later it counts as a new request | 2026-12-18 | F1957 |
| Required fields in a catalog product upload | 9 required fields | Catalog product upload | 2026-12-05 | F1475 |
| Required product parameters per product, count | 9 parameters | Adding a product to a TikTok catalog | 2026-12-05 | F1476 |
| ROI goal reduction on promotion days | 10, 20 or 30% | Promotion days for GMV Max | 2026-12-05 | F1477 |
| ROI protection history reviewed | 60 days | GMV Max ROI protection; uses ad account timezone | 2026-12-05 | F1478 |
| ROI threshold for ROI protection eligibility | 90% | GMV Max ROI protection; ROI must fall below this share of daily target | 2026-12-05 | F1479 |
| Run time covered by ROI protection on campaign creation day | 24 hours | Newly created GMV Max campaigns meeting eligibility conditions | 2026-12-05 | F1480 |
| Shop Ads commission rate allowed range | 1 to 80% | Shop Ads commission rates set for products in Seller Center | 2026-12-05 | F1481 |
| Shop-level customized posts videos per create request, maximum | 200 videos | Business API: Create shop-level customized TikTok posts page; one SPU per video | 2026-12-18 | F2071 |
| Shop-level customized posts videos per delete request, maximum | 200 videos | Business API: Delete customized TikTok posts page | 2026-12-18 | F2072 |
| Specific products in a Smart+ Catalog campaign, maximum | 20 products | Smart+ Catalog campaigns | 2026-12-05 | F1482 |
| Starting affiliate commission rate with no benchmarks | 10% | TikTok Shop affiliate commission, before benchmarks exist | 2026-12-05 | F1334 |
| Streaming genres per title, maximum | 2 genres | Streaming catalog titles, comma separated. **One page gives two figures**; the page itself says the figures conflict | 2026-12-05 | F1483 |
| Streaming genres per title, maximum | 5 genres | Streaming catalog titles, per the genres statement on the same page. **One page gives two figures**; the page itself says the figures conflict | 2026-12-05 | F1484 |
| Streaming title name length, recommended for Media Card | 35 characters | Streaming title names shown on Media Card | 2026-12-05 | F1485 |
| Streaming title name length, recommended maximum | 150 characters | Streaming catalog title names | 2026-12-05 | F1485 |
| Synced products needed for a Storefront, minimum | 1 product | TikTok Storefront | 2026-12-05 | F1471 |
| TikTok Shop ad click attribution window | 7 days | TikTok Shop ads; orders placed after clicks | 2026-12-05 | F1486, F1487 |
| TikTok Shop ad view attribution window | 24 hours | TikTok Shop ads; orders placed after views | 2026-12-05 | F1488 |
| Time for relevant product suggestions to appear | 48 hours | Product-video linking for newly uploaded videos or new posts | 2026-12-05 | F1489 |
| Top SPUs shown in Product Metrics, maximum | 100 SPUs | Store Manager Product Metrics report for chosen filters | 2026-12-05 | F1490 |
| Top trending items included in catalog insights | 50 items | Catalog insights Trending Categories export and Trending Products campaign | 2026-12-05 | F1491–F1494 |
| Travel catalog text field length, maximum | 150 characters | Travel catalog fields: address country, brand, hotel name, address, postal code, cities, region, destination name | 2026-12-05 | F1495–F1503 |
| Trusted website domain names, maximum, Pixel Upload | 20 domains | Pixel Upload with catalogs | 2026-12-05 | F1504 |
| Trusted website URL length, maximum, Pixel Upload | 100 characters | Pixel Upload with catalogs | 2026-12-05 | F1504 |
| Vehicle title length, maximum | 500 characters | Automotive vehicle title in inventory and model catalogs | 2026-12-05 | F1505, F1506 |
| Vehicle title length, recommended for full display | 40 characters | Automotive vehicle title in inventory and model catalogs | 2026-12-05 | F1505, F1506 |
| Video packages per catalog at a time, maximum | 20 video packages | Template videos in a catalog | 2026-12-05 | F1507 |
| Videos in In queue status recommended per campaign | 50 to 70 videos | Live GMV Max campaigns | 2026-12-05 | F1508 |
| Videos per month in Shop Creative Hub, maximum | 10k videos | Shop Creative Hub for GMV Max | 2026-12-05 | F1509 |
| Videos per product for product anchor linking, maximum | 200 videos | Product anchor linking for GMV Max | 2026-12-05 | F1510 |
| Videos per Shop Creative Hub bulk upload, maximum | 50 videos | Shop Creative Hub for GMV Max, at a time | 2026-12-05 | F1509 |
| Videos per Video Shopping Ad ad group, maximum | 50 videos | Video Shopping Ads ad groups; more videos need additional ad groups | 2026-12-05 | F1511, F1512 |
| VIN field length, maximum | 17 characters | Automotive parameters vin field | 2026-12-05 | F1513 |
| VIN length, exact | 17 characters | Automotive inventory VIN | 2026-12-05 | F1514 |
| VIN not required for vehicles from before this year | 1983 | Automotive inventory VIN requirement | 2026-12-05 | F1514 |

Sources: F304, F892, F1330–F1514

## Leads, calls and messaging

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| Answer options per Multiple Choice question, maximum | 10 options | Multiple Choice custom questions in Instant Forms | 2026-12-05 | F1515 |
| Auto message approval time | 1 to 5 business days | Auto messages submitted for approval | 2026-12-05 | F1516 |
| Automatic message review time | 1 to 5 days | Automatic messages set up or edited in Business Center | 2026-12-05 | F1517 |
| Banner image recommended size | 1,080 pixels | Blank Form template optional banner | 2026-12-05 | F1518 |
| Business locator unique code length, maximum | 20 characters | Business locator question in Instant Forms | 2026-12-05 | F1519 |
| Company name length, under | 50 characters | Blank Form templates | 2026-12-05 | F1520 |
| CRM events per funnel stage, maximum | 3 CRM events | CRM event mapping in Events Manager | 2026-12-05 | F1521 |
| Display name recommended length, under | 60 characters | Blank Form and rich content form templates | 2026-12-05 | F1522, F1523 |
| Image Select answer options, maximum | 8 image options | Image Select questions in Instant Forms | 2026-12-05 | F1524 |
| Instant Form review time | 24 hours | Instant Form reviews during standard operating hours | 2026-12-05 | F1525 |
| Introduction logo recommended size | 1,080 pixels | Blank Form and rich content form templates | 2026-12-05 | F1522, F1523 |
| Keyword length, maximum | 40 characters | Auto message keywords for business accounts | 2026-12-05 | F1526 |
| Keyword reply length, maximum | 500 characters | Auto message keyword replies for business accounts | 2026-12-05 | F1526 |
| Lead data retention period | 90 days | Leads Center, Instant Form lead data and collected leads | 2026-12-05 | F1527–F1529 |
| Lead generation form review time, maximum | 24 hours | Submitted lead generation forms during standard operating hours | 2026-12-05 | F1530 |
| Lead generation minimum advertiser age | 18 years | Lead generation set up from a business account | 2026-12-05 | F1531 |
| Lead goal default click attribution window | 7 days | Lead optimization goal; adjustable | 2026-12-05 | F1532 |
| Lead goal default view attribution window | 1 day | Lead optimization goal; adjustable | 2026-12-05 | F1532 |
| Lead information retention period | 90 days | Lead information after it is collected | 2026-12-05 | F1533 |
| Locations per location set, maximum | 300 locations | Business locator question in Instant Forms | 2026-12-05 | F1534 |
| Lookback for reusing last Instant Form or DM template | 90 days | Existing Instant Form users (AIGC) and DM campaign users; two separate features in the same window | 2026-12-05 | F1535, F1536 |
| Maximum characters in welcome message greeting | 200 characters | Welcome message template, TikTok direct messaging ads | 2026-12-05 | F1537 |
| Maximum characters per suggested welcome question | 70 characters | Suggested questions in a welcome message template | 2026-12-05 | F1538 |
| Maximum characters per welcome message response | 500 characters | Welcome message responses, TikTok direct messaging ads | 2026-12-05 | F1539 |
| Maximum suggested questions in a welcome message template | 3 questions | Welcome message template, TikTok direct messaging ads | 2026-12-05 | F1540 |
| Message Assistant reactivation after business inactivity, minimum | 3 minutes | Message Assistant paused after a manual reply | 2026-12-05 | F1541 |
| Messaging image upload file size, maximum | 3 MB | Business API: Business Messaging API upload image endpoint; JPG and PNG | 2026-12-18 | F2016 |
| Minimum event types for website lead campaign optimisation | 3 event types | Website lead campaigns with website form conversion | 2026-12-05 | F1542 |
| Minimum TikTok app version for auto lead capture | 40.0 TikTok app version | Auto lead capture with TikTok App Business Suite | 2026-12-05 | F1543 |
| Product Details bullet points, maximum | 3 bullet points | Blank Form Product Details section | 2026-12-05 | F1544 |
| Product Details carousel sets, maximum | 5 sets | Blank Form Product Details carousel | 2026-12-05 | F1545 |
| Product Details description length, under | 50 characters | Blank Form Product Details section | 2026-12-05 | F1546 |
| Product Details headline length, under | 30 characters | Blank Form Product Details section | 2026-12-05 | F1544, F1546 |
| Questions in Conditional Answer CSV template, maximum | 5 questions | Conditional Answer CSV template for Instant Forms (Columns A to E) | 2026-12-05 | F1547 |
| Questions per Form Card form, maximum | 3 questions | Form Card instant forms; Personal Information questions only | 2026-12-05 | F1548, F1549 |
| Recommended ad groups per lead generation campaign | 3 to 5 ad groups | Lead generation campaigns | 2026-12-05 | F1550 |
| Recommended reply time to messaging prospects | 3 minutes | Messaging Ads conversations | 2026-12-05 | F1551 |
| Steps bullet points allowed | 2 to 5 bullet points | Steps components in Blank Form and rich content form templates | 2026-12-05 | F1552, F1553 |
| Suggested answer length, maximum | 200 characters | Auto messages for business accounts | 2026-12-05 | F1554 |
| Suggested question length, maximum | 80 characters | Auto messages for business accounts | 2026-12-05 | F1554 |
| Testimonial description length, under | 100 characters | Blank Form testimonials | 2026-12-05 | F1555 |
| Testimonial rows, maximum | 3 rows | Testimonials in Blank Form and rich content form templates | 2026-12-05 | F1556, F1557 |
| Testimonial title length, under | 3 characters | Blank Form testimonials, as listed on the source page | 2026-12-05 | F1555 |
| TikTok app version minimum for lead generation | 25.9.0 | Lead generation set up from a business account | 2026-12-05 | F1531 |
| Welcome message length, maximum | 250 characters | Auto message welcome message for business accounts | 2026-12-05 | F1558 |
| Zalo Conversation Started click window | 24 hours | Zalo instant messaging ads | 2026-12-05 | F1559 |
| Zalo lower-funnel event window after Conversation Started | 72 hours | Zalo instant messaging ads, such as leads | 2026-12-05 | F1560 |

Sources: F1515–F1560

## App campaigns

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| Active ad groups per Dedicated Campaign, Dedicated Campaign guide | 5 ad groups | Business API: Dedicated Campaign guide, iOS 14 SKAN and SKAN 4.0 Dedicated Campaigns, per Dedicated Campaign. This confirms the Help Center rows 'Ad groups per dedicated iOS 14.5+ campaign, maximum' and 'Ad groups per iOS dedicated campaign, maximum' (5). **Pages disagree** with the ad group reference ('Maximum active ad groups, iOS 14 Dedicated Campaign', 2), the Help Center row 'iOS 14 Dedicated Campaign ad groups, maximum' (2, from January 18, 2022) and 'Ad groups per iOS 14.5+ dedicated campaign, maximum' (1) | 2026-12-18 | F1561, F1563, F1578, F1826, F1879, F1979 |
| Ad groups per dedicated iOS 14.5+ campaign, maximum | 5 ad groups | Dedicated iOS 14.5+ campaigns per iOS app; the Business API Dedicated Campaign guide gives 5 active ad groups per Dedicated Campaign (iOS 14 SKAN and SKAN 4.0) | 2026-12-18 | F1561, F1562, F1979 |
| Ad groups per iOS dedicated campaign, maximum | 5 ad groups | Multi-ad group feature in iOS 14+ dedicated campaigns, per campaign; the Business API Dedicated Campaign guide gives 5 active ad groups per Dedicated Campaign | 2026-12-18 | F1563, F1564, F1979 |
| Ad revenue postback configured, minimum | 1 postback | Value-Based Optimization app, needed to unlock D7 VBO | 2026-12-05 | F1565 |
| Ad revenue postbacks needed to unlock IAA D7 VBO | 1 postback | IAA D7 VBO, postbacks with value and currency parameters | 2026-12-05 | F1566 |
| App re-engagement window | 30 days | Website and app Smart+ Catalog campaigns | 2026-12-05 | F1567 |
| App retargeting ad group OS support limit | iOS 14.5 and lower | App retargeting ad groups, Android and iOS | 2026-12-05 | F1568 |
| Campaign adjustment freeze after launch or each adjustment | 72 hours | iOS 14 dedicated campaigns, after launch and after each later adjustment | 2026-12-05 | F1569 |
| Campaign count limit for TikTok Ad Network standalone app installs | 11 campaigns | Standalone app install campaigns for TikTok Ad Network, which count toward the limit | 2026-12-05 | F1570 |
| Campaigns per iOS app, maximum | 15 campaigns | iOS 14.5+ dedicated App Installs or Catalog Sales campaigns per iOS app | 2026-12-05 | F1571 |
| Consecutive days of IAA callbacks for SDK binding, minimum | 4 days | TikTok SDK binding for IAA D7 campaigns | 2026-12-05 | F1572 |
| Daily impressions to qualify, Drama Series, minimum | 500 impressions | Smart+ bid protection for Drama Series | 2026-12-05 | F1573 |
| Daily impressions to qualify, Mini Dramas, minimum | 300 impressions | Smart+ bid protection for Mini Dramas, in-app advertising (IAA) | 2026-12-05 | F1574 |
| Daily impressions to qualify, Mini Games, minimum | 300 impressions | Smart+ bid protection for Mini Games | 2026-12-05 | F1575 |
| Daily purchases to qualify, Mini Dramas, minimum | 1 purchase | Smart+ bid protection for Mini Dramas, in-app purchase (IAP) | 2026-12-05 | F1574 |
| Days of recent IAA event callbacks for SDK binding | 7 days | TikTok SDK binding for IAA D7 campaigns | 2026-12-05 | F1572 |
| Dedicated iOS 14.5+ campaign quota per app, maximum | 11 campaigns | Dedicated iOS 14.5+ campaigns per iOS app (App Installs and Catalog Sales). **One page gives two figures** (`about-campaign-objectives-for-ios-14-5`). Three figures appear across these rows (11, 15 and 30 campaigns); read all four rows | 2026-12-05 | F1576 |
| Dedicated iOS 14.5+ campaign quota per app, maximum | 15 campaigns | Dedicated iOS 14.5+ campaigns per iOS app (App Installs and Catalog Sales). **One page gives two figures** (`about-campaign-objectives-for-ios-14-5, bidding-optimization-considerations-ios14`). Three figures appear across these rows (11, 15 and 30 campaigns); read all four rows | 2026-12-05 | F1561, F1562 |
| Lookback window for IAP VBO purchase event | 365 days | App VBO for in-app purchases, on TikTok or TikTok Ad Network | 2026-12-05 | F1577 |
| Maximum active ad groups, iOS 14 Dedicated Campaign | 2 ad groups | iOS 14 Dedicated Campaigns; ad groups must set ios14_targeting to IOS14_PLUS; **Pages disagree**: the Business API Dedicated Campaign guide gives 5 active ad groups for iOS 14 SKAN Dedicated Campaigns; the Help Center rows give 5 (two rows), 2 and 1 for iOS 14 and iOS 14.5+ dedicated campaigns; none of the pages says why | 2026-12-18 | F1561, F1578, F1826, F1879, F1979 |
| Maximum app_config entries, WEB_AND_APP sales | 2 apps | WEB_AND_APP sales ad groups; an Android app, an iOS app, or one of each | 2026-12-17 | F1579 |
| Maximum dedicated campaign IDs per iOS app | 15 campaign IDs | Each registered iOS app | 2026-12-05 | F1580 |
| Minimum iOS version for dedicated campaign audience | 14.5 iOS version | Dedicated Campaigns only; ios14_targeting IOS14_PLUS cannot be updated once set | 2026-12-17 | F1581, F1582 |
| Minimum purchase conversion events for IAP VBO | 1 event | App VBO for in-app purchases; event must carry value | 2026-12-05 | F1577 |
| Required in-app events for app event optimization | 26 in-app events | App event optimization setup | 2026-12-05 | F1583 |
| SKAN 4.0 Dedicated Campaign quota release, 0-2 day window | 24-48 hours random delay (up to 4 days to release) | Business API: Dedicated Campaign quota limits page; attribution window set through postback_window_mode | 2026-12-18 | F1977 |
| SKAN 4.0 Dedicated Campaign quota release, 3-7 day window | 24-144 hours random delay (up to 13 days to release) | Business API: Dedicated Campaign quota limits page; attribution window set through postback_window_mode | 2026-12-18 | F1977 |
| SKAN 4.0 Dedicated Campaign quota release, 8-35 day window | 24-144 hours random delay (up to 41 days to release) | Business API: Dedicated Campaign quota limits page; attribution window set through postback_window_mode | 2026-12-18 | F1977 |
| SKAN Dedicated Campaigns per ad network in an iOS app, allowlisted | 25 campaigns | Business API: Dedicated Campaign quota limits page; allowlist-only, 25 on TikTok and Global App Bundle placements and also 25 on Pangle only | 2026-12-18 | F1975, F1979 |
| SKAN Dedicated Campaigns per ad network in an iOS app, default | 15 campaigns | Business API: Dedicated Campaign quota limits page; with the quota not allowlisted, 15 on TikTok and Global App Bundle placements and also 15 on Pangle only. The per-app totals are on the rows 'Total iOS dedicated campaigns per iOS app, maximum'; [I] our reading: 15 on the TikTok network plus 15 on Pangle may be the 30 on the total rows; the pages do not say so | 2026-12-18 | F1948, F1975, F1979 |
| Split tests in iOS 14.5+ dedicated campaigns, maximum | 2 split tests | iOS 14.5+ dedicated campaigns; split tests count toward the 15-campaign quota | 2026-12-05 | F1584 |
| Undeleted ads per ad group, iOS 14 SKAN Dedicated Campaign | 50 ads | Business API: Dedicated Campaign guide, SKAN Dedicated Campaign structure table | 2026-12-18 | F1979 |
| Undeleted ads per ad group, SKAN 4.0 Dedicated Campaign | 9 ads (no limit when Smart+ Campaign, Automated Creative Optimization or Smart Creative is on) | Business API: Dedicated Campaign guide; 9 applies when Smart+ Campaign, Automated Creative Optimization and Smart Creative are all off | 2026-12-18 | F1979 |
| Wait before reset dedicated campaign is available again | 72 hours | Recently paused or deleted iOS 14 dedicated campaign, after reset; the Business API Dedicated Campaign quota limits page says the campaign quota is released 72 hours after a pause or delete and the ad group quota immediately, and that a paused campaign cannot be reactivated once the quota is used up | 2026-12-18 | F1585, F1976, F1978 |
| Wait before reusing a dedicated campaign slot, minimum | 72 hours | Dedicated iOS 14.5+ campaigns after they end | 2026-12-05 | F1586 |

Sources: F1561–F1586

## Policy and review

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| ACE materials submission window | 7 days | ACE; after receiving the notification | 2026-12-05 | F1587 |
| ACE rejection appeal window | 3 days | ACE application or ticket rejected | 2026-12-05 | F1588 |
| ACE verification processing time, target | 48 hours | ACE fulfillment verification; duration can vary | 2026-12-05 | F1589 |
| Ad asset submission lead time, in-feed video ads | 5 calendar days | In-feed video ads, assets before flight for review and pre-load tests | 2026-12-05 | F1590 |
| Ad asset submission lead time, reservation takeover | 10 calendar days | Reservation ads takeover, assets before flight for review and pre-load tests | 2026-12-05 | F1591 |
| Ad review time, most ads | 24 hours | Most ads, including new ads and saved or edited creative | 2026-12-05 | F1592–F1595 |
| Age ceiling for banned infant ads, months | 24 months | Infant formula, follow-on formula and baby food ads in Bolivia | 2026-12-05 | F1596 |
| Age ceiling for banned infant ads, months | 24 months | Infant formula ads in the Philippines | 2026-12-05 | F1597 |
| Age ceiling for banned infant ads, months | 24 months | Complementary nutritional products for babies in Paraguay | 2026-12-05 | F1598 |
| Age ceiling for banned infant formula ads, months | 12 months | Infant formula ads in Greece | 2026-12-05 | F1599 |
| Age ceiling for banned infant formula ads, months | 36 months | Infant formula ads in Malaysia | 2026-12-05 | F1600 |
| Age ceiling for banned infant formula ads, months | 6 months | Infant formula ads in Singapore and Vietnam | 2026-12-05 | F1601 |
| Age ceiling: medical-claim ads must not appeal to this age or younger | 18 years | Medical-claim ads in the Gulf and North Africa group | 2026-12-05 | F1602 |
| Age range for banned infant formula ads, months | 0-12 months | Infant formula and baby food promotion in Belarus | 2026-12-05 | F1603 |
| Age rating threshold, prohibited branded content | 18 years | Korea and Taiwan: films, TV and games rated only for adults | 2026-12-05 | F1604 |
| Age rating threshold, prohibited branded content | 18 years | Japan: TV, movies, videos and games with adult sex-business content | 2026-12-05 | F1605 |
| Alcohol ads, minimum age of featured people | 25 years | Alcohol ad content and landing pages | 2026-12-05 | F1606 |
| Allowed ad duration | 5 to 60 seconds | All ads under the ad format and functionality policy | 2026-12-05 | F1607 |
| Amend similar content after ACE violation | 48 hours | Advertiser after an ACE violation; original violation still applies | 2026-12-05 | F1608 |
| Anchor submission approval time | 12 hours | TikTok One anchor submissions, including gaming and webpage anchors; usually approved | 2026-12-05 | F1609–F1611 |
| Appeal team response time, approximate | 24 hours | Shopping partner integration account suspension appeals | 2026-12-05 | F1612 |
| Audience minimum age for ads on products appealing to under-13s | 18 years | Ads for products that appeal to children under 13; audiences must be aged 18 and older | 2026-12-05 | F1613 |
| Automatic licence renewal period | 2 years | TikTok One Creator Program licence not ended after first period | 2026-12-05 | F1614 |
| Brand Check accepted file formats | PNG, JPEG, JPG and PDF | Brand Check images and files | 2026-12-05 | F1615 |
| Brand Check file size, maximum | 10 MB | Each Brand Check file or image | 2026-12-05 | F1616 |
| Brand Check files per submission, maximum | 10 files | Brand Check submissions | 2026-12-05 | F1617 |
| Brand Check review time, maximum | 2 business days | Brand Check submissions | 2026-12-05 | F1618 |
| Brand Check submission completion window | 7 days | Brand Check submissions | 2026-12-05 | F1619 |
| Brand partnership authorization period, default | 60 days | Commercial content disclosure setting | 2026-12-05 | F1620 |
| Branded Hashtag Challenge rights extension period | 60 days | Commercial hashtag bought by an advertiser | 2026-12-05 | F1621 |
| Business verification review time | 1 to 5 business days | Business account verification, typical | 2026-12-05 | F1622 |
| CBD product ads audience minimum age | 25 years | United States CBD product ads | 2026-12-05 | F1623 |
| Condom ad run window | 9:30 p.m. to 5:00 a.m. | Indonesia condom ads, if listed requirements are met | 2026-12-05 | F1624 |
| Condom ads audience minimum age | 18 years | Cambodia condom ads | 2026-12-05 | F1625 |
| Condom ads audience minimum age | 18 years | Indonesia condom ads, if listed requirements are met | 2026-12-05 | F1624 |
| Cosmetic surgery ads audience minimum age | 18 years | Canada cosmetic surgery ads | 2026-12-05 | F1626 |
| Cosmetic surgery ads audience minimum age | 18 years | Singapore, with HCSA license proof | 2026-12-05 | F1627 |
| Cosmetic treatment ads audience minimum age | 18 years | France non-invasive cosmetic treatment ads; pharmacy ads not allowed | 2026-12-05 | F1628 |
| Creative partner business profile review time | 1-3 business days | TikTok One creative partner business profile after submission | 2026-12-05 | F1629 |
| Creative partner module application review time | 1-3 business days | Creative partner business module applications, typical | 2026-12-05 | F1630 |
| Creator Program minimum age, at least | 18 years | TikTok Creator Program users in countries where it is offered | 2026-12-05 | F1631 |
| Crypto ads audience minimum age | 18 years | Ireland crypto exchange, advisory and custodial wallet ads | 2026-12-05 | F1632 |
| Crypto ads audience minimum age | 18 years | Jordan, with trade licence | 2026-12-05 | F1633 |
| Crypto ads audience minimum age | 18 years | Turkey crypto and crypto trading platform ads | 2026-12-05 | F1634 |
| Crypto ads audience minimum age | 18 years | Kenya virtual currency, trading platform and advisory ads | 2026-12-05 | F1635 |
| Crypto ads audience minimum age | 18 years | Kazakhstan crypto ads; rules marked subject to change | 2026-12-05 | F1636 |
| Crypto ads audience minimum age | 18 years | Bangladesh, Oman, Qatar, Saudi Arabia, South Africa, UAE; trade licence required | 2026-12-05 | F1637 |
| Crypto and NFT ads audience minimum age | 18 years | Taiwan, with TikTok Sales Representative work and legal compliance | 2026-12-05 | F1638 |
| Crypto and virtual currency ads audience minimum age | 20 years | Japan, including trading and advisory platforms | 2026-12-05 | F1639 |
| Crypto exchange ads audience minimum age | 18 years | New Zealand crypto exchange ads, with licence | 2026-12-05 | F1640 |
| Crypto exchange and education ads audience minimum age | 18 years | Ukraine, with TikTok permission through application | 2026-12-05 | F1641 |
| Custom product logistics history required | 60 days | ACE verification for custom products | 2026-12-05 | F1642 |
| Customer experience rating scale, minimum to maximum | 1 to 5 stars | Customer overall experience ratings in TikTok ad after-conversion reviews | 2026-12-05 | F1643 |
| Decision time for special date inventory holders | 48 hours | Special date announced less than 60 days before inventory goes live | 2026-12-05 | F1644 |
| Deemed approval if advertiser gives no response | 14 days | TikTok One collaboration orders under manual review | 2026-12-05 | F1645 |
| Destination Link approval time, approximate | 6 hours | Submitted Destination Links | 2026-12-05 | F1646 |
| Dreamina Seedance appeal review time | 3 to 5 business days | Dreamina Seedance appeals | 2026-12-05 | F1647 |
| Earliest time jump scares or horror visuals may appear | 6 seconds | Ad creatives using jump scares or horror or supernatural visuals | 2026-12-05 | F1648 |
| Factory video length, minimum | 10 seconds | ACE fulfillment verification for own products; factory video must be longer than this | 2026-12-05 | F1649 |
| Financial ads audience minimum age | 18 years | Bolivia financial ads, also licensed with disclosures | 2026-12-05 | F1650, F1651 |
| Financial ads audience minimum age | 18 years | Australia financial ads | 2026-12-05 | F1652 |
| Financial ads audience minimum age | 18 years | Croatia group financial ads | 2026-12-05 | F1653, F1654 |
| Financial ads audience minimum age | 18 years | Sri Lanka; educational content allowed for all ages | 2026-12-05 | F1655 |
| Financial ads audience minimum age | 18 years | Algeria, if licensed by regional authorities | 2026-12-05 | F1656 |
| Financial and crypto ads audience minimum age | 18 years | Pakistan financial services and crypto ads | 2026-12-05 | F1657 |
| Financial services ads audience minimum age | 18 years | Financial services ads in all listed markets; requirements vary by market | 2026-12-05 | F1658, F1659 |
| Financial trade ads audience minimum age | 20 years | Japan financial trade ads | 2026-12-05 | F1660 |
| Finished product logistics history required | 15 days | ACE verification for finished products, with verifiable tracking numbers | 2026-12-05 | F1661 |
| Fix or appeal window after first violation | 30 days | Ad account; suspension becomes permanent if issues remain or appeal is rejected | 2026-12-05 | F1662, F1663 |
| Follow-on formula and baby food allowed from age, minimum | 12 months | Belarus, if listed requirements are met | 2026-12-05 | F1664 |
| Forex trading ads audience minimum age | 18 years | Croatia group, if licensed | 2026-12-05 | F1665 |
| Forex trading ads audience minimum age | 18 years | Luxembourg, if licensed by local and regional authorities | 2026-12-05 | F1666 |
| High APR loans not allowed, annual rate minimum | 50% | Bolivia loans | 2026-12-05 | F1667 |
| High APR loans not allowed, annual rate minimum | 50% | Loans with APR of 50 percent or higher, all markets | 2026-12-05 | F1668 |
| Infant formula ads audience minimum age | 18 years | Pakistan infant formula ads | 2026-12-05 | F1669 |
| Infant formula allowed from age, minimum | 6 months | Pakistan example, only in Punjab, Khyber Pakhtunkhwa and Balochistan | 2026-12-05 | F1670 |
| Informal dispute period after notice, before legal action | 60 days | TikTok One creative commercial terms; legal action after earlier of this or 30 days after response | 2026-12-05 | F1671 |
| Initial licence period for Project Content | 2 years | TikTok One Creator Program projects with no stated licence period | 2026-12-05 | F1672, F1673 |
| IP Owner complaint content removal | 48 hours | Violative content after an IP Owner complaint | 2026-12-05 | F1674 |
| IP Owner complaint, work with complaining party | 72 hours | Advertiser after an IP Owner complaint | 2026-12-05 | F1675 |
| Knife ads audience minimum age | 18 years | Knife ads, listed markets only | 2026-12-05 | F1676 |
| Legal action window after dispute response | 30 days | TikTok One creative commercial terms; legal action after earlier of this or 60 days after notice | 2026-12-05 | F1671 |
| Maximum categories blocked by Category Exclusion | 4 categories | Pre-campaign brand safety controls, Category Exclusion | 2026-12-05 | F1677 |
| Maximum share of video occupied by static images | 50% | Ads where static images are not the primary element | 2026-12-05 | F1678 |
| Maximum THC content for allowed CBD ads | 0.3% THC | Topical hemp CBD products in ads in the United States, below this THC level | 2026-12-05 | F1679 |
| Medical and pharmacy ads audience minimum age | 18 years | Bolivia: OTC medicine, device, cosmetic clinic, institution, pharmacy and condom ads | 2026-12-05 | F1680 |
| Medical device ads audience minimum age | 18 years | Austria, with CE or UKCA marking | 2026-12-05 | F1681 |
| Medical device ads audience minimum age | 18 years | Vietnam, with Ministry of Health medical device license | 2026-12-05 | F1682 |
| Medical device ads audience minimum age | 18 years | Singapore, with PHMCA license | 2026-12-05 | F1683 |
| Medical device ads audience minimum age | 18 years | Argentina, Chile, Colombia, Ecuador and Peru | 2026-12-05 | F1684 |
| Medical institution ads audience minimum age | 18 years | Australia; cosmetic clinic ads not allowed | 2026-12-05 | F1685 |
| Menstrual and ovulation tracker ads audience minimum age | 18 years | Malaysia trackers and tracking apps | 2026-12-05 | F1686 |
| Milk powder or baby food ads prohibited, target age up to | 12 months | Cambodia: products targeting infants 12 months or under | 2026-12-05 | F1687 |
| Milk powder or baby food ads prohibited, target age up to | 12 months | Taiwan: products targeting age 12 months or under | 2026-12-05 | F1688 |
| Milk powder or baby food ads prohibited, target age up to | 12 months | Thailand: milk powder, baby food and infant formula for 12 months or under | 2026-12-05 | F1689, F1690 |
| Milk powder or baby food ads prohibited, target age up to | 12 months | Indonesia: products targeting age 12 months or under | 2026-12-05 | F1691 |
| Milk powder or baby food ads prohibited, target age up to | 24 months | Philippines: products targeting age 24 months or under | 2026-12-05 | F1692 |
| Milk powder or baby food ads prohibited, target age up to | 36 months | Malaysia: products targeting age 36 months or under | 2026-12-05 | F1693 |
| Milk powder or baby food ads prohibited, target age up to | 6 months | Vietnam: products targeting age 6 months or under | 2026-12-05 | F1694 |
| Milk powder or baby food ads prohibited, target age up to | 6 months | Singapore: products targeting age 6 months or under | 2026-12-05 | F1695 |
| Minimum age for business verification | 18 years | Business account verification | 2026-12-05 | F1696 |
| Minimum age for featured influencers in example videos | 18 years | Branded Mission example videos; featured influencers or performers must be over this age | 2026-12-05 | F1697 |
| Minimum age for simulated gambling game ads | 18 years | Ads promoting simulated gambling games in listed South East Asian countries | 2026-12-05 | F1698 |
| Minimum age to be identified as a public figure | 18 years | Public figures under the discrimination, harassment and bullying policy | 2026-12-05 | F1699–F1701 |
| Minimum age to operate an ad account | 18 years | Ad account holders, unless local law sets another age | 2026-12-05 | F1702 |
| Minimum age, prohibited services branded content | 18 years | Bangladesh and Sri Lanka: cosmetic clinics, dental, opticians, GP services | 2026-12-05 | F1703 |
| Minimum age, prohibited vitamin products branded content | 18 years | Bangladesh and Sri Lanka: vitamins, powders, shakes, gummies, tablets | 2026-12-05 | F1704 |
| Minimum audience age for condom and lubricant ads | 18 years | Condom and lubricant ads in Costa Rica, Dominican Republic, Guatemala and Panama | 2026-12-05 | F1705 |
| Minimum audience age for condom and lubricant ads | 18 years | Condom and lubricant ads in Argentina, Chile, Colombia, Ecuador and Peru | 2026-12-05 | F1706 |
| Minimum audience age for contraceptive ads | 18 years | Contraceptive ads in Australia | 2026-12-05 | F1707 |
| Minimum audience age for cosmetic clinic ads | 18 years | Cosmetic clinic ads in Argentina, Chile, Colombia, Ecuador and Peru | 2026-12-05 | F1708 |
| Minimum audience age for cosmetic clinic ads | 18 years | Cosmetic clinic ads in Taiwan | 2026-12-05 | F1709 |
| Minimum audience age for cosmetic clinic and surgery ads | 18 years | Cosmetic clinic and cosmetic surgery ads in Thailand | 2026-12-05 | F1710 |
| Minimum audience age for dating app ads | 18 years | Dating app ads, where allowed | 2026-12-05 | F1711 |
| Minimum audience age for easy-to-copy stunt ads | 18 years | Approved stunt or extreme sports ads that are easy to copy | 2026-12-05 | F1712 |
| Minimum audience age for HFSS product ads | 18 years | HFSS product ads in Australia, Ireland, New Zealand, Norway, Portugal and the UK | 2026-12-05 | F1713 |
| Minimum audience age for legal service ads | 18 years | Legal service ads | 2026-12-05 | F1714 |
| Minimum audience age for medical device and supplement ads | 18 years | Medical devices and healthcare supplement ads in Turkey | 2026-12-05 | F1715 |
| Minimum audience age for non-invasive cosmetic treatment ads | 18 years | Non-invasive cosmetic treatment ads in Cyprus | 2026-12-05 | F1716, F1717 |
| Minimum audience age for online GP service ads | 18 years | Online or app-based GP services with teleconsultation in France | 2026-12-05 | F1718 |
| Minimum audience age for OTC and veterinary medicine ads | 18 years | OTC medicines and veterinary medicinal products in Belgium and Estonia | 2026-12-05 | F1719 |
| Minimum audience age for OTC medicine ads | 18 years | Over-the-counter medicine ads in Thailand | 2026-12-05 | F1720 |
| Minimum audience age for OTC medicine ads | 18 years | OTC medicine ads in Argentina, Chile, Colombia, Ecuador and Peru | 2026-12-05 | F1721 |
| Minimum audience age for OTC medicine and device ads | 18 years | OTC medicine and medical device ads in Cambodia | 2026-12-05 | F1722 |
| Minimum audience age for pharmacy ads | 18 years | Brick-and-mortar and online pharmacy ads in Brazil | 2026-12-05 | F1723 |
| Minimum audience age for pharmacy ads | 18 years | Pharmacy ads in Bahrain, Egypt, Iraq, Kuwait, Morocco, Oman and Saudi Arabia | 2026-12-05 | F1724 |
| Minimum audience age for prescription medicine ads | 18 years | Prescription medicine ads in the United States | 2026-12-05 | F1725 |
| Minimum audience age for prescription medicine ads | 18 years | Prescription medicine ads in Canada | 2026-12-05 | F1726 |
| Minimum audience age for test kit ads | 18 years | Pregnancy and ovulation test kits in Singapore | 2026-12-05 | F1727 |
| Minimum audience age for test kit and tracker ads | 18 years | Pregnancy and ovulation test kits and menstrual trackers in Indonesia | 2026-12-05 | F1728 |
| Minimum audience age for test kit and tracker ads | 18 years | Pregnancy and ovulation test kits and menstrual and ovulation trackers in Thailand | 2026-12-05 | F1729 |
| Minimum audience age for test kit, tracker and contraceptive ads | 18 years | Pregnancy test kits, trackers, oral and emergency contraceptives in Vietnam | 2026-12-05 | F1730 |
| Minimum audience age for therapeutic goods ads | 18 years | Contraceptive and therapeutic goods ads in Australia | 2026-12-05 | F1731 |
| Minimum audience age for trailers with alcohol references | 18 years | Film, TV or game trailers with brief alcohol references | 2026-12-05 | F1732 |
| Minimum audience age used in impression estimates | 18 years | Estimated daily impressions exclude audiences under this age | 2026-12-05 | F1733 |
| Minimum audience age, energy drinks branded content | 18 years | Branded Content in EEA, Switzerland and UK; subject to HFSS rules | 2026-12-05 | F1734 |
| Minimum audience age, energy drinks branded content | 18 years | Energy drinks Branded Content in Australia | 2026-12-05 | F1735 |
| Minimum audience age, energy drinks branded content | 18 years | Energy drinks Branded Content in listed regions | 2026-12-05 | F1736, F1737 |
| Minimum audience age, films TV and games branded content | 18 years | Branded Content in EEA, Switzerland and UK, regardless of age rating | 2026-12-05 | F1738 |
| Minimum audience age, films TV and games branded content | 18 years | Branded Content in North America, regardless of age rating | 2026-12-05 | F1739 |
| Minimum audience age, finance branded content in Canada and US | 18 years | Canada and US: cards, loans, bank accounts, tax and budgeting services | 2026-12-05 | F1740 |
| Minimum audience age, finance branded content in EEA | 18 years | EEA, Switzerland and UK: credit cards, loans, debit cards, bank accounts | 2026-12-05 | F1741 |
| Minimum audience age, finance branded content in Korea | 18 years | Branded Content in Korea: credit cards, loans, debit cards, bank accounts | 2026-12-05 | F1742 |
| Minimum audience age, products designed for minors | 18 years | Branded Content in Latin America | 2026-12-05 | F1743 |
| Minimum audience age, products designed for minors | 18 years | Branded Content in North America: toys, children's clothing, diapers, summer camps | 2026-12-05 | F1744 |
| Minimum audience age, underwear branded content | 18 years | Underwear Branded Content in Australia | 2026-12-05 | F1745 |
| Minimum audience age, underwear branded content | 18 years | Underwear Branded Content in Belarus | 2026-12-05 | F1746 |
| Minimum audience age, underwear branded content | 18 years | Underwear Branded Content in EEA, Switzerland and UK | 2026-12-05 | F1747 |
| Minimum creator age for Spark Ads | 18 years | Spark Ads creators and Ad Authorization Code generation; age rule effective from 15 March 2026 | 2026-12-05 | F1748–F1751 |
| Minimum target age for infant formula ads | 18 years | Infant formula ads in Azerbaijan, audience targeting | 2026-12-05 | F1752 |
| Minimum viewer age for alcohol content | 18 years | Alcohol content in countries listed on the source page (countries not named in this fact) | 2026-12-05 | F1753 |
| Minimum viewer age for alcohol content | 19 years | Alcohol content in Canada | 2026-12-05 | F1754 |
| Minimum viewer age for alcohol content | 21 years | Alcohol content in the United States and Japan | 2026-12-05 | F1755 |
| Minimum viewer age for alcohol content | 25 years | Alcohol content in Thailand and Korea | 2026-12-05 | F1756 |
| Minimum viewer age for licensed gambling content | 25 years | Licensed gambling content in Australia, Brazil and the United States | 2026-12-05 | F1757 |
| Minimum viewer age for over-the-counter medicine content | 18 years | Over-the-counter medicine content in Brazil and the United States | 2026-12-05 | F1758 |
| Minimum viewer age for prescription medicine content | 18 years | Prescription medicine content in the United States | 2026-12-05 | F1759 |
| Minimum viewer age for Smart+ organic anchor links | 18 years | Smart+ campaigns; organic anchor links | 2026-12-05 | F1760 |
| Minor age for harmful-content ban, under this age | 18 years | Ads and landing pages showing minors in content that may cause harm | 2026-12-05 | F1761 |
| Model apparent age excluded in dating app ads | 21 years | Dating app ads; models who appear 21 or younger not allowed | 2026-12-05 | F1762 |
| NFT ads audience minimum age | 18 years | Listed markets, if licensed and approved through application | 2026-12-05 | F1763, F1764 |
| NFT ads audience minimum age | 18 years | Japan NFT ads, with application permission | 2026-12-05 | F1765 |
| Notified party response period in informal dispute | 60 days | TikTok One creative commercial terms; respond in writing or cure the issue | 2026-12-05 | F1766 |
| One Click appeal description length, maximum | 2,000 characters | One Click Appeal for other ad types; Description field is required | 2026-12-05 | F1767 |
| One Click appeal file formats | PNG, JPG or PDF | One Click Appeal supporting files | 2026-12-05 | F1768 |
| One Click appeal file size, maximum | 10 MB | Each One Click Appeal supporting file | 2026-12-05 | F1768 |
| One Click appeal response target | 24 hours | One Click Appeal; rare cases take longer | 2026-12-05 | F1769 |
| Oral contraceptive ads audience minimum age | 18 years | Indonesia, with license or advertisement permit proof | 2026-12-05 | F1770 |
| OTC medicine and device ads audience minimum age | 18 years | Ukraine | 2026-12-05 | F1771 |
| OTC, device, clinic and pharmacy ads audience minimum age | 18 years | Costa Rica, Dominican Republic, Guatemala and Panama | 2026-12-05 | F1772 |
| Over-the-counter medicine ads audience minimum age | 18 years | South Korea, with approval and certification proof | 2026-12-05 | F1773 |
| Over-the-counter medicine ads audience minimum age | 18 years | Vietnam, with approval and certification proof such as DAV license | 2026-12-05 | F1774 |
| Over-the-counter medicine and device ads audience minimum age | 18 years | Croatia, Latvia, Lithuania, Serbia and Slovakia | 2026-12-05 | F1775 |
| P2P investment ads audience minimum age | 18 years | South Korea P2P investment ads | 2026-12-05 | F1776 |
| Partner know-your-customer response time | 30 days | TikTok One partners, when TikTok asks for business and ownership information | 2026-12-05 | F1777 |
| Personal identity document minimum user age, at least | 18 years | Personal identity documents uploaded for advertiser verification | 2026-12-05 | F1778 |
| Personalized ads not delivered to users aged | 13 to 17 years | EEA, UK, Switzerland and Brazil, based on activity on or off TikTok | 2026-12-05 | F1779 |
| Pregnancy and ovulation test kit ads audience minimum age | 18 years | Malaysia, with MDA license or advertisement permit | 2026-12-05 | F1780 |
| Prescription drug ads audience minimum age | 18 years | Select markets only, with regulator approval | 2026-12-05 | F1781 |
| Prescription medicine ads audience minimum age | 25 years | New Zealand prescription medicine ads | 2026-12-05 | F1782 |
| Privacy policy review time for auto lead capture | 1 to 2 hours | Smart lead creation (auto lead capture) | 2026-12-05 | F1783 |
| Promote video promoter minimum age | 18 years | Person promoting a video in Promote | 2026-12-05 | F1784 |
| Promotion discount ceiling, maximum off fair market value | 70% | Promotions in TikTok after-conversion experience; bundles at extremely low prices also barred | 2026-12-05 | F1785 |
| Reply window in Appeal Details drawer | 48 hours | Ad account appeals when more information is required | 2026-12-05 | F1786 |
| Response time to branded content disclosure notification | 24 hours | Commercial content disclosure for advertisers and creators; otherwise not eligible for For You feed | 2026-12-05 | F1787, F1788 |
| Review survey send time after conversion | 3 to 14 days | Customer review surveys after a conversion transaction | 2026-12-05 | F1789 |
| Review time for most new ads, within | 24 hours | Most new ads, e-commerce web conversion advertisers | 2026-12-05 | F1790 |
| Seed video review time | 1 business day | Branded Mission duet seed videos | 2026-12-05 | F1791 |
| Short-term loan repayment period not allowed, maximum | 90 days | Short-term loans with repayment of 90 days or less are not allowed | 2026-12-05 | F1792 |
| Special date announcement lead-time threshold | 60 days | Special date announced before inventory goes live | 2026-12-05 | F1644 |
| Strike removal after good standing | 90 days | Commerce policy strikes | 2026-12-05 | F1793 |
| Supporting files per One Click appeal, maximum | 5 files | One Click Appeal for other ad types | 2026-12-05 | F1768 |
| Suspension appeal deadline | 180 days | Ad account suspension appeals; Brand Check suspension appeals to Customer Support | 2026-12-05 | F1794, F1795 |
| Teen age threshold, under this age | 18 years | TikTok ads youth safety policy, markets other than Puerto Rico and South Korea. **Similar rows give different figures**; this figure: TikTok page `tiktok-ads-policy-youth-safety` | 2026-12-05 | F1796 |
| Teen age threshold, under this age | 19 years | Youth safety policy in Puerto Rico and South Korea only; different market, not a conflict. **Similar rows give different figures**; this figure: TikTok page `tiktok-ads-policy-youth-safety` | 2026-12-05 | F1797 |
| TikTok ad asset review time | 2 days | Reservation in-feed and TopView ad assets submitted to TikTok; late submissions not covered | 2026-12-05 | F1798, F1799 |
| TikTok Shop anchor approval time | 24 hours | TikTok Shop anchor submissions, usually approved | 2026-12-05 | F1800 |
| Toddler food allowed age range | 1 to 3 years | Pakistan, only in Punjab, Khyber Pakhtunkhwa and Balochistan | 2026-12-05 | F1670 |
| Trial period for manually verified account | 30 days | Manually verified business accounts | 2026-12-05 | F1801 |
| TTO account function restriction, duration | 3 months | Penalty levels 2 and 3, including order placement | 2026-12-05 | F1802 |
| Typical removal time after a valid IP report | 2 working days | Ads with a complete, valid and clear-cut intellectual property report | 2026-12-05 | F1803 |
| Under-18 targeting restriction for age-restricted products | 18 years | Age-restricted products; some targeting settings unavailable for people under 18 | 2026-12-05 | F1804 |
| Under-18 targeting restriction, age threshold | 18 years | Advertisers targeting users under 18 in US, Canada, EEA, UK, Switzerland, Latin America, Turkey, Indonesia | 2026-12-05 | F1805 |
| User complaint content removal | 24 hours | Violative content after a user complaint | 2026-12-05 | F1806 |
| Verification document accepted formats | JPEG, PNG, PDF or JPG | Business verification documents | 2026-12-05 | F1807 |
| Verification document file size, maximum | 10 MB | Business verification documents | 2026-12-05 | F1808 |
| Verification document must not expire within this many days of upload | 30 days | Business verification documents | 2026-12-05 | F1809–F1811 |
| Verification document validity from submission, minimum | 30 days | Verification documents | 2026-12-05 | F1812 |
| Verification upload accepted file types | JPEG, PNG, PDF or JPG | Business verification uploads | 2026-12-05 | F1813 |
| Verification upload file size, maximum | 10 MB | Business verification uploads | 2026-12-05 | F1813 |
| Vietnam Tax Code length | 10 or 13 digits | Vietnam Tax Code for VAT and CIT; must be verifiable on the business registration portal | 2026-12-05 | F1814 |
| Violations allowed to be re-verified, maximum | 0 violations | Manually verified accounts re-verification after the trial period | 2026-12-05 | F1801 |
| Virtual currency and crypto ads audience minimum age | 18 years | Pakistan, with financial virtual business trade licence | 2026-12-05 | F1815 |

Sources: F1587–F1815

## Accounts, access and API limits

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| /ad/create/ rate limit by level (QPS / QPM / QPD) | Basic 5 / 150 / 86,400; Advanced 10 / 200 / 86,400; Premium 10 / 300 / 86,400; Ultimate 15 / 300 / 86,400 | Developer apps at each level. Partial list: only some endpoints are recorded; the rate-limits page has more. | 2026-12-17 | F1816 |
| /campaign/copy/task/check/ rate limit (QPS / QPM / QPD) | 2 / 60 / 864,000 | Business API: rate-limits page; same at every level. Partial list: only some endpoints are recorded; the rate-limits page has more | 2026-12-18 | F1973 |
| /campaign/copy/task/create/ rate limit (QPS / QPM / QPD) | 1 / 30 / 432,000 | Business API: rate-limits page; same at every level. Partial list: only some endpoints are recorded; the rate-limits page has more | 2026-12-18 | F1972 |
| /gmv_max/report/get/ rate limit by level (QPS / QPM / QPD) | Basic 8 / 240 / 80,000; Advanced 12 / 360 / 120,000; Premium and Ultimate 20 / 600 / 200,000 | Business API: GMV Max Campaign report page; the rate-limits page table shows the same figures. Partial list: only some endpoints are recorded; the rate-limits page has more | 2026-12-18 | F2034 |
| Account Optimization Score range | 0 to 100% | Account Optimization Score for ad accounts | 2026-12-05 | F1817 |
| Account review completion time, most reviews | 24 hours | Ad account approval; ads run only after approval | 2026-12-05 | F1818, F1819 |
| Account review dispute ticket window | 3 working days | Disagreement with account review decision; ticket under TikTok Business Support | 2026-12-05 | F1820 |
| Activation window after signed IO, Out of Phone | 3 to 4 weeks | Out of Phone campaigns after the signed IO | 2026-12-05 | F1821 |
| Ad drafts per drafted ad group maximum | 50 ad drafts | Drafted ad group in draft mode | 2026-12-05 | F1822 |
| Ad export maximum rows per export | 999 rows | Ad export troubleshooting; limit each export | 2026-12-05 | F1823 |
| Ad group drafts per drafted campaign maximum | 1 ad group draft | Drafted campaign in draft mode | 2026-12-05 | F1824 |
| Ad group drafts per published campaign maximum | 20 ad group drafts | Published campaign in draft mode | 2026-12-05 | F1825 |
| Ad groups per iOS 14.5+ dedicated campaign, maximum | 1 ad group | iOS 14.5+ dedicated campaigns | 2026-12-05 | F1826 |
| Ad link browsing history retention | 30 days | TikTok in-app browser ad link history | 2026-12-05 | F1827 |
| Admins per Business Center, maximum | 20 admins | Single Business Center account | 2026-12-05 | F1828 |
| Ads created from one TikTok account, maximum | 2,000 ads | Posts of one TikTok account used across owned and other authorized Identities | 2026-12-05 | F1829, F1830 |
| Ads Manager accounts for iOS, recommended maximum | 2 or 3 accounts | iOS campaigns; use one account and no more than this many in total | 2026-12-05 | F1831 |
| Ads per ad group, maximum | 50 ads | Ad groups except Reach and Frequency, Smart Creative or split tests; also: Ad groups under PRODUCT_SALES with CATALOG source or any other objective | 2026-12-17 | F1832, F1833 |
| Ads per ad group, maximum | 50 ads | All ad groups in Ads Manager; delete unused ads to add more | 2026-12-05 | F1834 |
| Advertiser accounts per transfer request, maximum | 30 accounts | Ad account transfer request in Business Center | 2026-12-05 | F1835 |
| Age of user registered to set up a Business Page | over 18 years | Business Page setup on a business account | 2026-12-05 | F1836 |
| API app rate limit, Advanced level (QPS / QPM / QPD) | 20 / 1,200 / 1,728,000 | Developer apps raised one level by application | 2026-12-17 | F1837 |
| API app rate limit, Basic level (QPS / QPM / QPD) | 10 / 600 / 864,000 | Default level for every developer app | 2026-12-17 | F1837 |
| API app rate limit, Premium level (QPS / QPM / QPD) | 30 / 1,800 / 2,592,000 | Developer apps raised one level by application | 2026-12-17 | F1837 |
| API app rate limit, Ultimate level (QPS / QPM / QPD) | 50 / 3,000 / 4,320,000 | Developer apps raised one level by application | 2026-12-17 | F1837 |
| API QPD limit reset time | 00:00:00 UTC+0 | Daily query limits for developer apps | 2026-12-17 | F1838 |
| Async report task creation rate limit | 1 queries per second per app | Async report endpoint, Ad Reports only; the rate-limits page gives 2 QPS (see 'Asynchronous report creation rate limit (QPS / QPM / QPD)'), so **Pages disagree** | 2026-12-18 | F1839, F1840 |
| Async report task creations per ad account per hour | 500 task creations per hour | Async report task creation for the token's user | 2026-12-17 | F1839 |
| Asynchronous report creation rate limit (QPS / QPM / QPD) | 2 / 60 / 4,500 | /report/task/create/ with POST; same at every level. Partial list: only some endpoints are recorded; the rate-limits page has more; **Pages disagree** on QPS: the async report create page and the timeout best-practices page give 1 QPS per app (see 'Async report task creation rate limit'); the best-practices page also gives 4500 tasks per app per day | 2026-12-18 | F1839, F1840, F2005 |
| Automated rule check interval | 30 minutes | Automated rules check at most every 30 minutes | 2026-12-05 | F1841 |
| Base quota of active ad groups | 1,000 active ad groups | Ad accounts at Tier 3 (monthly spend of $150,000 or more). **Similar rows give different figures**; this figure: TikTok page `ad-account-limits` | 2026-12-05 | F1842 |
| Base quota of active ad groups | 200 active ad groups | Ad accounts at Tier 2 (monthly spend $1,500 to under $150,000). **Similar rows give different figures**; this figure: TikTok page `ad-account-limits` | 2026-12-05 | F1843 |
| Base quota of active ad groups | 50 active ad groups | Ad accounts at Tier 1 (monthly spend under $1,500) | 2026-12-05 | F1844 |
| Base quota set by highest monthly spend, lookback | 12 months | Smart+ base quota of each ad account | 2026-12-05 | F1845 |
| Bulk delete ad groups at a time, maximum | 20 ad groups | Bulk delete in Ads Manager | 2026-12-05 | F1846 |
| Bulk delete ads per ad group at a time, maximum | 50 ads | Bulk delete in Ads Manager | 2026-12-05 | F1846 |
| Bulk delete campaigns at a time, maximum | 1 campaign | Bulk delete in Ads Manager | 2026-12-05 | F1846 |
| Bulk duplicate ad groups at once, maximum | 20 ad groups | Bulk duplicate from Campaign list | 2026-12-05 | F1847 |
| Bulk duplicate ads at once, maximum | 50 ads | Bulk duplicate from Campaign list | 2026-12-05 | F1847 |
| Bulk Import and Export, maximum ad groups changed at once | 20 ad groups | Bulk Import and Export: budget, bidding and audience settings changed together | 2026-12-05 | F1848 |
| Business Center ad account budget updates per calendar day, maximum | 10 times | Business API: Manage the balance allocation of Business Centers page; budget mode and budget amount of each ad account, Balance Sharing | 2026-12-18 | F1986 |
| Business Center ad accounts per budget update request, maximum | 50 accounts | Business API: Manage the balance allocation of Business Centers page, Balance Sharing | 2026-12-18 | F1986 |
| Business Center admin password length | 6 to 20 characters | Business Center admin passwords | 2026-12-05 | F1849 |
| Business Center count threshold for Payment Portfolio upgrade | 3 Business Centers | Payment Portfolio upgrade; rules differ for fewer than 3 and more than 3 Business Centers | 2026-12-05 | F1850, F1851 |
| Business Center shared ad account budget update, minimum share of spending | 105% | Business API: Manage the balance allocation of Business Centers page: the budget must be at least this share of the cumulative spending of the mode, or of this month, this day, or the current or previous day when switching to MONTHLY_BUDGET, DAILY_BUDGET or CUSTOM_BUDGET | 2026-12-18 | F1987 |
| Business Center shared ad account budget, minimum value | 0 | Business API: Manage the balance allocation of Business Centers page, Balance Sharing | 2026-12-18 | F1986 |
| Business Centers created per user, maximum | 30 Business Centers | Each TikTok for Business user; deactivate one to create another | 2026-12-05 | F1852 |
| Business Centers one TikTok account can link to, maximum | 800 Business Centers | Ad delivery permission links | 2026-12-05 | F1853 |
| Business Page photo gallery, maximum photos | 10 photos | Business Page photo gallery | 2026-12-05 | F1854 |
| Business Page photos needed to display gallery, minimum | 5 photos | Business Page photo gallery | 2026-12-05 | F1854 |
| Campaign drafts per ad account maximum | 100 campaign drafts | Ad account in draft mode | 2026-12-05 | F1855 |
| Campaign Forecaster versions per draft maximum | 10 versions | Reach and Frequency Campaign Forecaster draft | 2026-12-05 | F1856, F1857 |
| Catalog to ad account relationship | 1:1 | Product-video linking; one catalog and one ad account under the same Business Center | 2026-12-05 | F1858 |
| Classic tier creative requests per week, maximum | 50 creatives per week | TikTok One Creator Content at Scale, Classic tier | 2026-12-05 | F1859 |
| Continuous automated rule check interval | 30 minutes | Automated rules with Continuously schedule | 2026-12-05 | F1860 |
| Copies of a non-dedicated ad group to a dedicated campaign, maximum | 1 copy | iOS 14.5+ dedicated campaigns | 2026-12-05 | F1861 |
| Creative endpoints rate limit by level (QPS / QPM / QPD) | Basic 1 / 30 / 5,000; Advanced 2 / 60 / 10,000; Premium 3 / 180 / 15,000; Ultimate 3 / 180 / 15,000 | /creative/quick_optimization/create/, /creative/smart_video/create/ and /video_template/task/create/. Partial list: only some endpoints are recorded; the rate-limits page has more. | 2026-12-17 | F1862 |
| Creator response window for TikTok One project invitation | 7 days | Creators; invitation must be accepted or rejected or it expires | 2026-12-05 | F1863 |
| Cross-entity authorization relationships, maximum | 20 relationships | Organization Account, held at the same time | 2026-12-05 | F1864 |
| Daily timeout rate above which requests in a scenario are blocked | 80% | Business API: Reporting performance improvements page; applies to the developer app in that scenario | 2026-12-18 | F2002 |
| Data Security Verification validity period | 10 days | Access to advertising data after identity verification; new code needed after expiry | 2026-12-05 | F1865, F1866 |
| Days for ad account admin to approve partnership request | 7 days | Media agency partnership requests before they expire | 2026-12-05 | F1867 |
| Direct login button stops working after time on page | 5 minutes | Account created page when creating an Organization Account in the TikTok app | 2026-12-05 | F1868 |
| Duplicate request suppression window, campaign create | 10 seconds | /campaign/create/ requests sent with the same request_id | 2026-12-17 | F1869 |
| Email domains in Business Center allowlist, maximum | 20 domains | Email domain allowlist for invitations | 2026-12-05 | F1870 |
| Enterprise Business Center hierarchy tiers, maximum | 5 tiers | Enterprise Business Center hierarchy, total tiers | 2026-12-05 | F1871 |
| Enterprise tiers in hierarchy, range | 1 to 4 Enterprise tiers | Enterprise Business Center hierarchy, plus 1 Standard tier | 2026-12-05 | F1871 |
| Essential tier creative requests per week, maximum | 10 creatives per week | TikTok One Creator Content at Scale, Essential tier | 2026-12-05 | F1872 |
| Events API 2.0 rate limit per advertiser account or developer app | 1,000 queries per second | Events API 2.0; per advertiser account if token from Events Manager, per developer app otherwise | 2026-12-17 | F1873, F1874 |
| Events API endpoints rate limit (QPS / QPM / QPD) | 1,000 / 600,000 / 86,400,000 | /event/track/, /app/track/, /app/batch/, /pixel/track/, /pixel/batch/, /offline/track/, /offline/batch/; same at every level. Partial list: only some endpoints are recorded; the rate-limits page has more | 2026-12-17 | F1875 |
| Get ad groups page_size range | 1 to 1,000 (default 10); 100 at most when buying_types uses RESERVATION_TOP_VIEW | Business API: Get ad groups reference | 2026-12-18 | F1990 |
| Get ads page_size range | 1 to 1,000 (default 10) | Business API: Get ads reference | 2026-12-18 | F1991 |
| Get all audiences page_size range | 1 to 100 (default 10) | Business API: Get all audiences reference | 2026-12-18 | F1994 |
| Get campaigns page_size range | 1 to 1,000 (default 10) | Business API: Get campaigns reference | 2026-12-18 | F1989 |
| Get catalogs page_size range | 1 to 1,000 (default 10) | Business API: Get catalogs reference | 2026-12-18 | F1992 |
| Get pixels page_size range | 1 to 20 (default 10) | Business API: Get pixels reference | 2026-12-18 | F1993 |
| Get the balance and budget of ad accounts page_size range | 1 to 50 (default 10) | Business API: Get the balance and budget of ad accounts reference, Business Center | 2026-12-18 | F1996 |
| Get the identity list page_size range | 1 to 100 (default 20) | Business API: Get the identity list reference | 2026-12-18 | F1995 |
| Hours with no active campaigns before ad account can close | 72 hours | Closing an ad account in a Business Center | 2026-12-05 | F1876 |
| Identity verification accepted file formats | JPEG, PNG, PDF or JPG | Individual identity verification documents | 2026-12-05 | F1877 |
| Identity verification file size, maximum | 10 MB | Individual identity verification documents | 2026-12-05 | F1877 |
| IDs per get filter, maximum | 100 IDs | Business API: Retrieve data guide: campaign_ids, adgroup_ids, ad_ids_v2 or ad_ids, smart_plus_ad_ids for Manual, Smart+ and Upgraded Smart+ objects | 2026-12-18 | F1988 |
| Invitation code length | 6 digits | Organization Account invitation acceptance | 2026-12-05 | F1878 |
| iOS 14 Dedicated Campaign ad groups, maximum | 2 ad groups | iOS 14 Dedicated Campaigns, from January 18, 2022; **Pages disagree**: the ad group reference also gives 2 active ad groups, the Business API Dedicated Campaign guide and two Help Center rows give 5, and another row gives 1 for iOS 14.5+; none of the pages says why | 2026-12-05 | F1561, F1578, F1826, F1879, F1979 |
| iOS dedicated campaigns for TikTok placement, maximum | 15 campaigns | Within the 30 iOS dedicated campaigns, those for TikTok placement | 2026-12-05 | F1880 |
| Items per category covered by an automated rule | 500 items | Automated rules when a category has more than 500 items, most recent items only | 2026-12-05 | F1881 |
| Linked Organization Accounts shown at login, maximum | 20 accounts | Login with member phone or email in TikTok app | 2026-12-05 | F1882 |
| LIVE rewards balance that blocks account update | 1 USD or more | Converting personal or business account to Organization Account | 2026-12-05 | F1883 |
| LIVE rewards forfeited at trial end, below threshold | 1 USD | Organization Account conversion, after trial ends | 2026-12-05 | F1884 |
| Lookback for base ad group quota, highest monthly spend | 12 months | Every ad account's base active ad group quota | 2026-12-05 | F1885 |
| Marketing accounts linked per shop, maximum | 4 marketing accounts | TikTok Shop linking in Seller Center | 2026-12-05 | F1886 |
| Maximum ad group duplicates per copy action | 20 copies | Duplicating ad groups, one ad group at a time | 2026-12-05 | F1887, F1888 |
| Maximum ad groups copied to a Smart+ campaign | 30 ad groups | Copying ad groups to Smart+ campaigns; fewer if target campaign already has ad groups | 2026-12-05 | F1889 |
| Maximum ad groups in a campaign that can be duplicated | 20 ad groups | Campaign duplication; a campaign with more than 20 ad groups cannot be duplicated | 2026-12-05 | F1890 |
| Maximum ad groups per Smart+ campaign | 30 ad groups | Smart+ campaign structure limits | 2026-12-05 | F905 |
| Maximum ads or asset groups copied to a Smart+ ad group at once | 30 ads or asset groups | Copying ads to a Smart+ ad group; fewer if group already has ads | 2026-12-05 | F1891 |
| Maximum ads per ad group | 50 ads | Ad groups with regular ads in Ads Manager and API; API Reach & Frequency and Product Sales excluded | 2026-12-17 | F1892, F1893 |
| Maximum ads per Reach & Frequency ad group | 20 ads | Reach & Frequency (RF_REACH) campaigns, API | 2026-12-17 | F1893 |
| Maximum ads per single /ad/create/ request | 20 ads | /ad/create/ API requests; call again to add more to the same ad group | 2026-12-17 | F1894 |
| Maximum ads, Product Sales with CATALOG source | 50 ads | Product Sales campaigns with CATALOG source, API | 2026-12-17 | F1893 |
| Maximum ads, Product Sales with STORE source | 20 ads | Product Sales campaigns with STORE source, API | 2026-12-17 | F1893 |
| Maximum asset groups per Smart+ ad group | 30 asset groups | Smart+ ad group structure limits | 2026-12-05 | F905 |
| Maximum campaigns per ad account | 999 campaigns | Manual Campaigns created via /campaign/create/ | 2026-12-18 | F1895, F1980 |
| Maximum creatives per Smart+ ad group | 1,500 creatives | Smart+ campaigns at maximum structure | 2026-12-05 | F1896 |
| Maximum creatives per Smart+ campaign | 45,000 creatives | Smart+ campaigns at maximum structure | 2026-12-05 | F1896 |
| Maximum draft ad groups per campaign | 20 ad groups | Campaigns holding draft ad groups | 2026-12-05 | F1897 |
| Maximum objects per Bulk Edit | 200 objects | Bulk Edit of campaigns, ad groups or ads at the same time | 2026-12-05 | F1898 |
| Maximum published ad groups per campaign | 999 ad groups | Campaigns with published ad groups; the Business API ads structure page says each campaign can include at most 999 ad groups, without the word published | 2026-12-18 | F1899, F1980 |
| Maximum TopView account name on one line, CN/JP/KR | 10 characters | TopView account name shown on one line | 2026-12-05 | F1900 |
| Maximum TopView account name on one line, other languages | 20 characters | TopView account name shown on one line | 2026-12-05 | F1900 |
| Members per Business Center, maximum | 4,000 members | TikTok Business Centers | 2026-12-05 | F1901 |
| Minimum age of marketing account owner | 18 years | Marketing account linked to a TikTok Shop | 2026-12-05 | F1902 |
| Minimum age to access Business Page | 18 years | Business Page for business accounts; users must be over 18 | 2026-12-05 | F1903 |
| Minimum age to join TikTok One | 18 years | Creators joining TikTok One | 2026-12-05 | F1904 |
| Minimum age to update to Organization Account | 18 years | TikTok account update to Organization Account; accounts registered to under-18 users cannot be updated | 2026-12-05 | F1905, F1906 |
| Minimum followers to join TikTok One opportunities | 1,000 followers | Creators joining TikTok One brand opportunities or projects, plus project requirements | 2026-12-05 | F1907, F1908 |
| Minimum hours before a marketing account can be unlinked | 24 hours | Marketing account linked to a TikTok Shop | 2026-12-05 | F1909 |
| Organization Account conversion trial length | 15 days | Converting to Organization Account in Ads Manager and Seller Center | 2026-12-05 | F1910–F1912 |
| Organization Account invitation expiry | 24 hours | Organization Account member invitations | 2026-12-05 | F1913 |
| Organization Account trial length | 15 days | Business account updated to Organization Account in Business Center | 2026-12-05 | F1914 |
| Partner Exchange delivery confirmation window | 3 days | Advertisers confirm or reject after partner requests delivery confirmation | 2026-12-05 | F1915 |
| Password length | 6 to 20 characters | TikTok for Business account password | 2026-12-05 | F1916 |
| Password length range | 6 to 20 characters | TikTok Shop seller password; general strong password guidance | 2026-12-05 | F1917, F1918 |
| Permission change take-effect time | 5 to 10 minutes | Advertiser permission changes in Web Business Suite | 2026-12-05 | F1919 |
| Permission changes take effect, maximum delay | 10 minutes | New Web Business Suite access after admin fixes permissions | 2026-12-05 | F1920 |
| Photo gallery image maximum on Business Page | 10 images | Business Page photo gallery for business accounts | 2026-12-05 | F1921 |
| Premium tier creative requests per week, maximum | 100 creatives per week | TikTok One Creator Content at Scale, Premium tier | 2026-12-05 | F1922 |
| Promotion link URL change review time, maximum | 24 hours | Account review triggered by a promotion link URL change | 2026-12-05 | F1923 |
| Recommended 2-step verification methods | more than one | 2-step verification for TikTok for Business accounts | 2026-12-05 | F1924 |
| Recommended account name length, CN/JP/KR | 2 to 5 characters | Account name in Chinese, Japanese or Korean | 2026-12-05 | F1925, F1926 |
| Recommended account name length, other languages | 4 to 10 characters | Account name in other languages | 2026-12-05 | F1925, F1926 |
| Recommended minimum admins | 2 admins | Reservation Ads account; TikTok suggests at least this | 2026-12-05 | F1927 |
| Remaining Coins forfeited at trial end, below threshold | 100 Coins | Organization Account conversion, after trial ends | 2026-12-05 | F1884 |
| Remaining-space tracker shown at share of maximum ad groups | 50% | Ads Manager ad group limit tracker | 2026-12-05 | F1928 |
| Report download retry wait when server busy | 30 minutes | Report downloads when the server is busy | 2026-12-05 | F1929 |
| Required bulk import file format | CSV UTF-8 | Bulk import CSV files | 2026-12-05 | F1930 |
| Resso account name length, recommended | 2 to 5 characters | Resso accounts in CN, JP and KR languages | 2026-12-05 | F1931 |
| Resso account name length, recommended | 4 to 10 characters | Resso accounts in other languages | 2026-12-05 | F1931 |
| Resso profile photo accepted file types | .jpg, .jpeg or .png | Resso profile photos | 2026-12-05 | F1932 |
| Resso profile photo aspect ratio, recommended | 1:1 | Resso optional profile photo | 2026-12-05 | F1933 |
| Resso profile photo file size, maximum | 50 KB | Resso profile photos | 2026-12-05 | F1934 |
| Resso profile photo size, recommended | 98x98 pixels | Resso optional profile photo | 2026-12-05 | F1933 |
| Retail pop-up lead time, Out of Phone | 6 to 8 weeks | Out of Phone retail pop-ups | 2026-12-05 | F1821 |
| Review time for partnership start date edit request | 7 business days | Media agency partnership start date edit requests | 2026-12-05 | F1935 |
| Smart+ base quota of active campaigns, Tier 1 | 50 active Smart+ campaigns | Tier 1: monthly spend from $0 up to under $1,500 | 2026-12-05 | F378 |
| Smart+ base quota of active campaigns, Tier 2 | 200 active Smart+ campaigns | Tier 2: monthly spend from $1,500 up to under $150,000 | 2026-12-05 | F379 |
| Smart+ base quota of active campaigns, Tier 3 | 1,000 active Smart+ campaigns | Tier 3: monthly spend of $150,000 or more | 2026-12-05 | F380 |
| Smart+ quota indicator threshold, share beyond quota limit | 80% | Advertisers over quota by more than this share see always-on indicator | 2026-12-05 | F1936 |
| Smart+ quota notice threshold, share of maximum campaigns | 80% | Ads Manager in-store notification of remaining Smart+ campaign space | 2026-12-05 | F1937 |
| Spark Ads per Ads Manager account, maximum | 10,000 Spark Ads | Each TikTok Ads Manager account | 2026-12-05 | F1938 |
| Standard turnaround for Out of Phone proposal | 5 to 7 business days | Out of Phone proposals | 2026-12-05 | F1939 |
| Streaming API rate limit by level (QPS / QPM / QPD) | Basic 10,000 / 600,000 / 864,000,000; Advanced 20,000 / 1,200,000 / 1,728,000,000; Premium 30,000 / 1,800,000 / 2,592,000,000; Ultimate 50,000 / 3,000,000 / 4,320,000,000 | Business API: rate-limits page, endpoint-specific table. Partial list: only some endpoints are recorded; the rate-limits page has more; the TTO API endpoints have their own limits on a separate page, and Events API limits are the same at every level | 2026-12-18 | F1971, F1974 |
| Sync report retry block after time-outs | 3 or more time-outs in 10 minutes: retry blocked for 10 minutes | Business API: Reporting performance improvements page; applies to the developer app | 2026-12-18 | F2002 |
| Sync report timeout, QPS reduction after timeouts | 10 time-outs in 10 seconds: 5 QPS; 20: 1 QPS; 30: 0 QPS (each for 5 minutes) | Business API: Reporting performance improvements page; temporary lower QPS limit for a developer app with frequent time-outs | 2026-12-18 | F2001 |
| Tiers in multi-tier structure, must be fewer than | 5 tiers | Creating a parent Enterprise Business Center without finance | 2026-12-05 | F1940 |
| TikTok account minimum age, at least | 13 years | Users who hold a TikTok account | 2026-12-05 | F1941 |
| TikTok accounts linked to one Business Center, maximum | 800 accounts | Ad delivery permission links | 2026-12-05 | F1942 |
| TikTok For Business link owner minimum age, over | 18 years | TikTok accounts linking to TikTok For Business | 2026-12-05 | F1943 |
| TikTok One Support response time | 1-2 business days | TikTok One Support requests; target response time | 2026-12-05 | F1944 |
| Time to accept marketing account invitation | 48 hours | Marketing account invitations to a TikTok Shop | 2026-12-05 | F1945 |
| Times a marketing account can be linked, maximum | 10 times | Marketing account linking to a TikTok Shop | 2026-12-05 | F1946 |
| Total iOS dedicated campaigns per iOS app, maximum | 15 campaigns | Each iOS app, all iOS dedicated campaigns in total. **Pages disagree**; this figure: TikTok page `performance-reporting-considerations-ios14-dedicated-campaigns`. Three figures appear across these rows (11, 15 and 30 campaigns); read all four rows | 2026-12-05 | F1563, F1947 |
| Total iOS dedicated campaigns per iOS app, maximum | 30 campaigns | Each iOS app, all iOS dedicated campaigns in total. **Pages disagree**; this figure: TikTok page `about-ios-14-dedicated-campaign-quota-updates`. Three figures appear across these rows (11, 15 and 30 campaigns); read all four rows | 2026-12-05 | F1948 |
| Unlink count cap for Organization Account in Seller Center | 3 times | Unlinking Organization Account in Seller Center; not allowed once already unlinked 3 times | 2026-12-05 | F1949 |
| Verification code length | 6 digits | Account verification by email or phone | 2026-12-05 | F1950 |
| Video Management link expiry | 3 days | Link from sales representative to open Branded Mission Video Management | 2026-12-05 | F1951 |
| Wait after reaching an API QPM limit | 5 minutes | Developer app that received code 40100 | 2026-12-17 | F1838 |
| Wait before contacting support after maximum-attempts error | 24 hours | TikTok for Business login; error continues after waiting | 2026-12-05 | F1952 |
| Wait before unlinking official or Organization Account | 24 hours | Unlinking official or Organization Account in Seller Center or TikTok Shop | 2026-12-05 | F1953, F1954 |
| Window for maximum marketing account links | 180 days | Marketing account linking to a TikTok Shop | 2026-12-05 | F1946 |

Sources: F378–F380, F905, F1563, F1816–F1954
