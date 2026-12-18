# Google Ads limits and rules reference

Verified on: 2026-12-05 to 2026-12-18 · Tags: see [README](../README.md#evidence-tags)

The numbers Google sets, in one place: minimums, maximums, thresholds, file and text specs, time windows, account limits and policy limits, one row each. Use this page to look a figure up, and the numbered modules to understand what it does.

## How to read it

- Every row is `[M]`: it comes from Google's own help pages, policies or developer documentation.
- **Value** is as the source writes it. A "recommended" value is advice, not a hard limit.
- **Checked** is the day the page was read.
- **Source** numbers belong to this page. To see a fact and its address: `python3 research-kit/tools/kb_query.py --facts google/research/facts.jsonl --cite limits F1`
- **Pages disagree** means two current Google pages give different figures. Both are kept; check the screen or tool you are using. **Similar rows give different figures** means two rows with near-identical names and scopes show different figures; they may be one limit stated two ways or two different cases, so read the pages. **One page gives two figures** means the figures come from the same help page (often different cases that the short row cannot separate); read the page.
- Where two figures differ, the row does not say which is newer: the facts hold the day a page was read, not the day it was written.

## What it does not do

- It holds only limits that a recorded fact states with a number, or with a fixed list such as accepted file types. Rules without a number, such as what may not be advertised, are in [13 — Policy, privacy and account health](../13-policy-privacy.md).
- It changes no module text. Where a module and this page differ, check the fact behind the row and Google's current page.
- A language model (Claude, in small batches) sorted the facts into rows, and a script then checked that every value appears in a fact the row cites. A script cannot check wording, so before a decision that costs money, read the fact and Google's current page.
- It may miss limits. The page also leaves out limits written without a number. Many Merchant Center and Analytics limits are not yet in it.
- Google changes these often.

## Contents

| Section | Rows |
|---|---|
| [Learning period and start-up thresholds](#learning-period-and-start-up-thresholds) | 102 |
| [Budget, spend and billing](#budget-spend-and-billing) | 440 |
| [Bidding and delivery](#bidding-and-delivery) | 203 |
| [Audiences and targeting](#audiences-and-targeting) | 275 |
| [Creative, formats and text](#creative-formats-and-text) | 981 |
| [Measurement, conversions and tests](#measurement-conversions-and-tests) | 753 |
| [Merchant Center, feeds and shopping](#merchant-center-feeds-and-shopping) | 258 |
| [Leads, calls and messaging](#leads-calls-and-messaging) | 62 |
| [App campaigns](#app-campaigns) | 58 |
| [Policy and review](#policy-and-review) | 97 |
| [Accounts, access and API limits](#accounts-access-and-api-limits) | 278 |

## Learning period and start-up thresholds

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| Account conversions per month before value-based bidding, recommended minimum | 15 conversions per month | Account level, before moving to value-based bidding | 2026-12-05 | F1 |
| Ad group conversion count below which merging is considered | 30 conversions | Ad groups during migration; counted over 30 days | 2026-12-05 | F2 |
| Adjustment time after significant campaign changes | 1 to 2 weeks | Performance Max and Search campaigns | 2026-12-05 | F3 |
| Algorithm readjustment time after conversion tracking code change, minimum | 2 weeks | Commissions (per stay) campaigns | 2026-12-05 | F4 |
| App campaign running time for Performance Planner, minimum | 10 days | App campaigns | 2026-12-05 | F5 |
| Automated bidding optimization time, sometimes up to | 6 weeks | Campaigns using automated bidding | 2026-12-05 | F6 |
| Automated bidding optimization time, typical | 1 to 2 weeks | Campaigns using automated bidding | 2026-12-05 | F6 |
| Avoid campaign edits until conversions threshold reached | 50 conversions | Campaigns in learning phase; edits to avoid | 2026-12-05 | F7 |
| Avoid campaign edits until days threshold reached | 14 days | Campaigns in learning phase; edits to avoid | 2026-12-05 | F7 |
| Bid modifier size below which no severe learning reset occurs | 20% | Bid modifiers in heavy-up tests | 2026-12-05 | F8 |
| Bid strategy stable period for Performance Planner | 10 days | App campaigns | 2026-12-05 | F9, F10 |
| Bid strategy stable period for Performance Planner | 7 days | Search, Standard Shopping and Performance Max campaigns | 2026-12-05 | F10, F11 |
| Bid strategy stable period for Performance Planner | 7 days | Demand Gen campaigns | 2026-12-05 | F12 |
| Budget change size that triggers a new learning period | 20% | Heavy-up test campaigns; budget changes over this size | 2026-12-05 | F8 |
| Business days with no impressions before checking serving issues | 3 business days | Performance Max, Search and bid strategy campaigns or ads with no impressions | 2026-12-05 | F13–F16 |
| Campaign changes before 100 conversions disrupt learning | 100 conversions | Active campaigns | 2026-12-05 | F17 |
| Campaign run time before evaluating performance, minimum | 7 days | Commissions (per stay) campaigns | 2026-12-05 | F18 |
| Changes before first conversions disrupt learning, threshold | 100 conversions | Campaigns before their first 100 conversions | 2026-12-05 | F19 |
| Clicks needed for Performance Planner eligibility, minimum | 3 clicks | Search, Standard Shopping and Performance Max campaigns | 2026-12-05 | F20 |
| Consistent conversion upload period before value-based bidding, minimum | 4 or 3 weeks or conversion cycles | Transition to value-based bidding; at least 4 weeks or 3 conversion cycles | 2026-12-05 | F21 |
| Conversion cycles for Smart Bidding to reach a new target or goal | 1 to 2 conversion cycles | Smart Bidding and Target ROAS after target, goal or bid strategy change, including promotions | 2026-12-05 | F22–F27 |
| Conversions after campaign change before evaluating | 30 to 50 conversions | Smart Bidding campaigns after a campaign change | 2026-12-05 | F28 |
| Conversions for Smart Bidding foundational understanding, minimum | 50 conversions | Smart Bidding campaigns | 2026-12-05 | F29 |
| Conversions needed at account level to start, recommended minimum | 15 conversions | Conversion action, account level, in the last 30 days | 2026-12-05 | F30 |
| Conversions needed in last 10 days, App campaigns | 10 conversions | App campaigns, Performance Planner | 2026-12-05 | F31 |
| Conversions needed in past 7 days for tROAS or Max Conversion Value | 5 conversions | Demand Gen campaigns | 2026-12-05 | F32 |
| Conversions over 30 days for stable Performance Max performance, minimum | 15 conversions | Performance Max campaigns | 2026-12-05 | F33 |
| Conversions per ad group for consistent results, or merge threshold | 30 conversions per 30 days | Ad groups; aim for 30 per month, or consider merging below 30 in 30 days | 2026-12-05 | F34, F35 |
| Conversions per week where enhanced conversions help most advertisers, minimum | 20 conversions per week | Enhanced conversions; counts organic and ad-driven conversions | 2026-12-05 | F36 |
| Conversions threshold for ending learning period | 100 conversions | App campaigns in learning period; also wait for this many before another bid change | 2026-12-05 | F37–F43 |
| CPA or ROAS fluctuation at 100 conversions, maximum | 20% | Smart Bidding at about 100 conversions | 2026-12-05 | F44, F45 |
| CPA or ROAS fluctuation at 50 conversions, maximum | 50% | Smart Bidding at 50 conversions | 2026-12-05 | F46, F47 |
| CPA or ROAS fluctuation at 500 conversions, maximum | 20% | Smart Bidding at 500 conversions (fluctuation less than 20%) | 2026-12-05 | F48, F49 |
| CPA or ROAS fluctuation below 30 conversions, maximum | 100% | Smart Bidding with fewer than 30 conversions | 2026-12-05 | F50 |
| Creative asset ramp-up before removal or replacement, minimum | 14 days | Creative assets | 2026-12-05 | F51 |
| Days after learning reset before judging Demand Gen | 5 to 7 days | Demand Gen after a learning-phase reset, or until 50 conversions | 2026-12-05 | F52 |
| Days excluded from results at start of experiment | 5 to 10 days | App Uplift Experiments, to avoid learning period effects | 2026-12-05 | F53 |
| Days of data before judging store-goal campaign results | 30 days | Store-goal campaigns | 2026-12-05 | F54 |
| Days to monitor a new video campaign before optimizing | 7-10 days | New video campaigns | 2026-12-05 | F55 |
| Days to monitor a target CPA campaign before changes | 7 to 14 days | Target CPA campaigns | 2026-12-05 | F56 |
| Days to wait before changes with Maximize Conversions | 3 to 7 days | Maximize Conversions campaigns | 2026-12-05 | F57 |
| Demand Gen conversions before switching to tCPA or tROAS | 50 conversions | Demand Gen campaigns, minimum before tCPA or tROAS | 2026-12-05 | F58 |
| Historical data needed before conversion delay for omnichannel bidding | 30 days | Omnichannel bidding with store visits or store sales | 2026-12-05 | F59, F60 |
| Impressions needed for Performance Planner eligibility, minimum | 10 impressions | Search, Standard Shopping and Performance Max campaigns | 2026-12-05 | F61 |
| Impressions needed in past 7 days, Demand Gen | 14 impressions | Demand Gen with tCPA, Max Conversions or Max Clicks | 2026-12-05 | F62 |
| Initial learning period with Maximize Clicks or Manual CPC | 5 to 7 days | New or limited-data campaigns | 2026-12-05 | F63 |
| Learning period after automated bidding changes, minimum | 1 to 2 business days | Campaigns using automated bidding; or longer | 2026-12-05 | F64 |
| Learning period after significant changes to a campaign | 1-2 weeks | Performance Max existing campaigns after significant changes | 2026-12-05 | F65 |
| Learning period at 100 conversions, maximum | 2 weeks | Smart Bidding at about 100 conversions | 2026-12-05 | F44, F45 |
| Learning period at 50 conversions, maximum | 3 weeks | Smart Bidding at 50 conversions | 2026-12-05 | F46, F47 |
| Learning period at 500 conversions, maximum | 2 weeks | Smart Bidding at 500 conversions | 2026-12-05 | F48, F49 |
| Learning period before switching to Target CPA | 14 days | Campaigns with sufficient conversion volume; YouTube engagement campaigns use Maximize Conversions for the first 14 days | 2026-12-05 | F66, F67 |
| Learning period with fewer than 30 conversions, maximum | 4 weeks | Smart Bidding with fewer than 30 conversions | 2026-12-05 | F50 |
| Learning period, conversions needed to exit | 50 conversions | New campaigns, about 50 or more conversions | 2026-12-05 | F68 |
| Learning period, maximum | 2 weeks | Campaigns in the learning period | 2026-12-05 | F69 |
| Learning phase after significant changes, Performance Max and Demand Gen | 2 to 3 weeks | Performance Max and Demand Gen, conversion-based Smart Bidding | 2026-12-05 | F70 |
| Learning phase duration after major changes | 7 days | Major campaign changes (structure, bid strategy, budgets or targets). **Pages disagree**; this figure: Google page `14951594, 16294223` | 2026-12-05 | F71, F72 |
| Learning phase duration after major changes | 7 to 14 days | Major campaign changes (structure, bid strategy, budgets or targets). **Pages disagree**; this figure: Google page `15995101` | 2026-12-05 | F73 |
| Learning status duration for campaigns or bid strategies | 7 days | Learning status after creating a campaign or updating a bid strategy; ads keep running | 2026-12-05 | F74, F75 |
| Learning time before judging video group performance | 1 week | Video campaign groups | 2026-12-05 | F76 |
| Look-back window for edits that reset the learning phase | 72 hours | Major edits such as lower budgets, higher ROAS targets or creative refreshes | 2026-12-05 | F77 |
| Minimum conversions per month for automated optimization tools | 15 conversions per month | Conversion Optimizer and Display Campaign Optimizer in a campaign | 2026-12-05 | F78 |
| Minimum full conversion cycles after significant changes | 1 full conversion cycle | Performance Max existing campaigns after significant changes | 2026-12-05 | F65 |
| Minimum run length for new Performance Max campaigns | 6 weeks | New Performance Max campaigns | 2026-12-05 | F79, F80 |
| Minimum wait after editing original Display campaign before migrating | 4 hours | Display to Demand Gen migration tool, at least | 2026-12-05 | F81 |
| Minimum wait after enabling a new DSA domain | 2 days | Dynamic Search Ads: new domain, before judging performance | 2026-12-05 | F82 |
| New Performance Max data population time | 24 to 48 hours | New Performance Max campaigns | 2026-12-05 | F83 |
| Performance history carried into migrated campaign, maximum lookback | 42 days | Display to Demand Gen migration tool | 2026-12-05 | F84 |
| Performance Max learning ramp-up time | 1 to 2 weeks | Performance Max campaigns; wait before major changes | 2026-12-05 | F85, F86 |
| Performance Max run length, minimum | 6 weeks | Performance Max campaigns | 2026-12-05 | F87, F88 |
| Performance Max stabilization time after significant changes | 2 to 3 weeks | Performance Max campaigns before analyzing results | 2026-12-05 | F89 |
| Performance Max wait before major changes, up to | 6 weeks | Performance Max with complex setups or low conversion volume | 2026-12-05 | F85 |
| Possible temporary under- or overdelivery after migration | 24 hours | Campaigns after Display to Demand Gen migration, first period | 2026-12-05 | F90 |
| Ramp time before making Demand Gen changes | 2 weeks | Demand Gen new campaigns, or until 50 conversions | 2026-12-05 | F91 |
| Ramp-up period before evaluating value-based bidding, minimum | 2 or 3 weeks or conversion cycles | Value-based bidding; at least 2 weeks or 3 conversion cycles | 2026-12-05 | F92 |
| Ramp-up time without bid or budget changes | 1 to 2 weeks | Campaigns in ramp-up after launch | 2026-12-05 | F93 |
| Recalibration time for automated bidding before judging results | 1 week | Automated bidding in both compared campaigns | 2026-12-05 | F94 |
| Recommended lead time before weekend sales campaign start | 2 to 3 weeks | Campaigns for weekend sales | 2026-12-05 | F95 |
| Serving start when domain is not used in other active DSA campaigns | 24 to 48 hours | New Dynamic Search Ads campaign | 2026-12-05 | F96 |
| Serving start when domain is used in other active DSA campaigns | 8 hours | New Dynamic Search Ads campaign | 2026-12-05 | F97 |
| Setup time for conversion actions to update | 24 to 48 hours | Newly set up conversion actions | 2026-12-05 | F98 |
| Smart Bidding conversion cycles to learn after significant changes | 1 to 2 conversion cycles | Smart Bidding campaigns | 2026-12-05 | F99 |
| Smart Bidding evaluation period in conversion cycles | 2 conversion cycles | Smart Bidding performance evaluation, whichever is longer | 2026-12-05 | F100 |
| Smart Bidding evaluation period in weeks | 2 weeks | Smart Bidding performance evaluation and first tests, whichever is longer | 2026-12-05 | F100, F101 |
| Smart Bidding Exploration tolerance range | 5 to 30% | Smart Bidding Exploration tolerance setting | 2026-12-05 | F102, F103 |
| Smart Bidding initial learning period, minimum leave-unchanged time | 2 weeks | Smart Bidding initial ramp-up; leave the campaign unchanged | 2026-12-05 | F104, F105 |
| Smart Bidding learning after conversion goal or action changes | 1 to 2 conversion cycles | Changes to conversion goals or actions; significant change in conversion behavior | 2026-12-05 | F106–F108 |
| Spend window for Performance Planner eligibility | 17 days | Search, Standard Shopping and Performance Max; spend greater than 0 | 2026-12-05 | F109 |
| Standard learning period, reset by frequent manual changes | 7-14 days | Campaigns; reset by frequent changes to budgets, CPA or ROAS targets, or conversion goals | 2026-12-05 | F110 |
| Temporary Learning status after major changes, maximum | 7 days | Major changes such as a new campaign or bid strategy | 2026-12-05 | F111 |
| Temporary Learning status duration | 7 days | New campaigns or bid strategies, and ad serving starts | 2026-12-05 | F112, F113 |
| Time for auto-bidding to reach efficiency | 7-14 days | Auto-bidding campaigns | 2026-12-05 | F114 |
| Time for campaign changes to show in the system | 1-2 business days | Campaign changes, system updates and data gathering | 2026-12-05 | F115 |
| Time for site categories to show for a new DSA site | 24 hours | Dynamic Search Ads for a site new to Dynamic Search Ads | 2026-12-05 | F116 |
| Typical learning period of heavy-up tests | 4-5 days | Heavy-up tests; learning period must fall fully inside the test period | 2026-12-05 | F117 |
| Unique non-zero conversion values needed, minimum | 2 unique non-zero values | Value-based bidding measurement system | 2026-12-05 | F118 |
| Wait after editing assets before replacing low performers | 2-3 weeks | Asset replacement decisions | 2026-12-05 | F119 |
| Wait after enabling AI Max on a Search campaign before changes | 2 weeks | AI Max on Search campaigns, before adding negative keywords | 2026-12-05 | F120 |
| Wait after launch before big audience or budget changes | 24 hours | Automated bid campaigns | 2026-12-05 | F121 |
| Wait before assessing performance, minimum | 6 weeks | Performance Max for travel goals campaigns | 2026-12-05 | F122, F123 |
| Wait before changes after enabling AI Max for Shopping, minimum | 2 weeks | AI Max for Shopping campaigns | 2026-12-05 | F124 |
| Wait before checking ad strength and asset group status | 2 to 3 weeks | Newly uploaded or changed text, video and image assets | 2026-12-05 | F125–F127 |

Sources: F1–F127

## Budget, spend and billing

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| Account age at redemption for new advertiser promotion, maximum | 14 days | New advertiser promotion redemption | 2026-12-05 | F128 |
| Account standing needed for monthly invoicing | 6 months | Monthly invoicing eligibility, active account in good standing | 2026-12-05 | F129 |
| Act of Acceptance sent from day of month | 5th day of the month | Ukraine monthly invoicing, sent through VCHASNO | 2026-12-05 | F130 |
| Active spend lookback for existing advertiser status | 6 months | Existing advertiser status for promotions | 2026-12-05 | F131 |
| Actual CPC rounding unit, billable unit | 0.01 USD | Actual CPC in the U.S., rounded up to nearest billable unit | 2026-12-05 | F132 |
| Ad Grants monthly budget, maximum | 10,000 USD per month | Google Ad Grants, eligible organizations | 2026-12-05 | F133 |
| Ads can run after payment processes | 24 hours | After re-enabled bank payments, and card or real-time transfer payments | 2026-12-05 | F134, F135 |
| Ads delayed after a declined bank account payment | 7 days | Declined bank account payments | 2026-12-05 | F136 |
| Ads may keep running after cancellation, maximum | 24 hours | Cancelled accounts; data stays accessible | 2026-12-05 | F137 |
| Ads may stop after account cancellation | 24 hours | After an account is cancelled; data access is kept | 2026-12-05 | F138 |
| Akamai native template feature fee | 0 USD | Akamai Property Manager native behavior, as stated on the Google page; extra charges possible with custom setups | 2026-12-05 | F139 |
| Argentina legal invoice issue window | 3rd to 5th day of the month | Argentina legal invoice covering previous calendar month | 2026-12-05 | F140 |
| ASSIST saved bank card payment processing time | 24 hours | ASSIST saved bank card payments, after ASSIST sends an email | 2026-12-05 | F141 |
| Austria DST Fee | 5% | Ads served in Austria, from November 1, 2020 | 2026-12-05 | F142 |
| Authorization hold clears after new or updated payment method | 3-7 business days | New or updated payment methods; hold is not an actual fee | 2026-12-05 | F143 |
| Automatic rebill: maximum age of invoice | 2 months | Automatic rebill; invoices issued within this period, transfer date must be the 1st | 2026-12-05 | F144 |
| Automatic sitelink clicks, maximum billed per appearance | 2 clicks | Automatic sitelinks shown for a search | 2026-12-05 | F145 |
| Average daily cost column lookback, excluding today | 7 days | Average daily cost column in tables, whatever the table date range | 2026-12-05 | F146 |
| Average Google Collections email response time | 2 business days | Collections email responses | 2026-12-05 | F147 |
| Avoid budget changes above this size | 20% | Budget changes, drastic changes | 2026-12-05 | F148 |
| Balance due at cancellation charged within | 60 days | Accounts cancelled with a balance due | 2026-12-05 | F149 |
| Balance update time for card prepayments | 24 hours | Credit or debit card prepayments | 2026-12-05 | F150, F151 |
| Balance update time for check payments | 5 business days | Check payments, after Google receives them | 2026-12-05 | F152 |
| Balance update time for NetBanking and UPI prepayments | 2 to 5 business days | NetBanking and UPI prepayments. **Pages disagree**; this figure: Google page `2375433` | 2026-12-05 | F153 |
| Balance update time for NetBanking and UPI prepayments | 48 hours | NetBanking and UPI prepayments. **Pages disagree**; this figure: Google page `2375433` | 2026-12-05 | F154 |
| Balance update time for NetBanking and UPI prepayments | 5 business days | NetBanking and UPI prepayments. **Pages disagree**; this figure: Google page `1723094` | 2026-12-05 | F155 |
| Banelco or PagoMisCuentas credit time | 3 to 5 business days | Banelco or PagoMisCuentas payments | 2026-12-05 | F156 |
| Banelco or PagoMisCuentas payment typical arrival time | 5 business days | Banelco and PagoMisCuentas.com payments | 2026-12-05 | F157 |
| Bangladesh BIN length | 13 digits | Bangladesh customers, payments profile BIN | 2026-12-05 | F158 |
| Bank account direct debit processing time, maximum | 5 business days | Bank account (direct debit) payments | 2026-12-05 | F159 |
| Bank account payment processing time | 3-5 business days | Bank account payments; some local payment methods too | 2026-12-05 | F160, F161 |
| Bank account prepayment clearing time | 7 days | Bank account prepayments; credit card prepayments clear almost immediately | 2026-12-05 | F162 |
| Bank payment processing after re-enabling a bank account | 4 working days | Re-enabled bank accounts | 2026-12-05 | F134 |
| Billing account review time | 3 to 5 business days | Billing account reviews | 2026-12-05 | F163 |
| Billing activity data viewable window | 3 months | Billing activity data in the account | 2026-12-05 | F164 |
| Billing activity date range, maximum | 3 months | Billing activity page and its date range selector | 2026-12-05 | F165, F166 |
| Billing investigation duration | 10 to 15 business days | Billing investigations | 2026-12-05 | F167 |
| Billing team response time after support form | 48 hours | Billing support form | 2026-12-05 | F168 |
| Billing unit for Video reach campaigns | 1,000 impressions | Video reach campaigns bought on Target CPM | 2026-12-05 | F169 |
| Boleto expiry after it is generated | 8 days | Boleto payments, which can be paid the same day or later | 2026-12-05 | F170 |
| Boleto minimum payment, must be more than | 40.00 BRL | Boleto payments; amount must exceed R$40.00 | 2026-12-05 | F171 |
| Boleto payment processing time after bank submission | 3 business days | Boleto payments | 2026-12-05 | F172 |
| Boleto receipts emailed in the next month | 5 to 10 business days | Boleto receipts issued at month end | 2026-12-05 | F173 |
| Booking reconciliation deadline after check-out | 45 days | Commissions (per stay) bookings; billing starts 45 days after checkout; no early billing | 2026-12-05 | F174–F177 |
| BPAY missing payment, wait before raising with Google | 2 business days | BPAY payments | 2026-12-05 | F178 |
| BPAY payment credit time | 2 to 3 business days | BPAY payments | 2026-12-05 | F179, F180 |
| Brand Lift exchange rate refreshes per year | 4 times a year | Brand Lift budget requirements (January, April, July, October) | 2026-12-05 | F181 |
| Brand Lift minimum budget over 10 days, 1 question | 10,000 USD | Brand Lift, 1 question, Country B; "Country A, B, C" are Google's own labels: see the page for the countries | 2026-12-05 | F182 |
| Brand Lift minimum budget over 10 days, 1 question | 15,000 USD | Brand Lift, 1 question, Country C; "Country A, B, C" are Google's own labels: see the page for the countries | 2026-12-05 | F182 |
| Brand Lift minimum budget over 10 days, 1 question | 5,000 USD | Brand Lift, 1 question, Country A; "Country A, B, C" are Google's own labels: see the page for the countries | 2026-12-05 | F182 |
| Brand Lift minimum budget over 10 days, 2 questions | 10,000 USD | Brand Lift, 2 questions, Country A; "Country A, B, C" are Google's own labels: see the page for the countries | 2026-12-05 | F183 |
| Brand Lift minimum budget over 10 days, 2 questions | 20,000 USD | Brand Lift, 2 questions, Country B; "Country A, B, C" are Google's own labels: see the page for the countries | 2026-12-05 | F183 |
| Brand Lift minimum budget over 10 days, 2 questions | 30,000 USD | Brand Lift, 2 questions, Country C; "Country A, B, C" are Google's own labels: see the page for the countries | 2026-12-05 | F183 |
| Brand Lift minimum budget over 10 days, 3 questions | 20,000 USD | Brand Lift, 3 questions, Country A; "Country A, B, C" are Google's own labels: see the page for the countries | 2026-12-05 | F184 |
| Brand Lift minimum budget over 10 days, 3 questions | 60,000 USD | Brand Lift, 3 questions, Country B; "Country A, B, C" are Google's own labels: see the page for the countries | 2026-12-05 | F184 |
| Brand Lift minimum budget over 10 days, 3 questions | 60,000 USD | Brand Lift, 3 questions, Country C; "Country A, B, C" are Google's own labels: see the page for the countries | 2026-12-05 | F184 |
| Brand Lift spend window for eligibility | 10 days | Brand Lift studies; budget counted over 10 days from study start | 2026-12-05 | F185–F193 |
| Budget allocation that stops spending on a channel | 0% | Low priority channel in channel prioritization | 2026-12-05 | F194 |
| Budget allocation to keep Display Expansion setup | 50% | Google Display Network set to Low priority | 2026-12-05 | F195 |
| Budget change range to keep within | 10 to 20% | Budget changes | 2026-12-05 | F196 |
| Budget for accounts with no history, times target spend | 2 times target spend | Accounts with no historical data or previous-year benchmark | 2026-12-05 | F197 |
| Budget for key promotion days, times expected spend | 3 times expected spend | Key promotion days | 2026-12-05 | F198 |
| Budget increase to leave budget-constrained mode, maximum | 15% | Smart Bidding campaigns in budget-constrained mode | 2026-12-05 | F199 |
| Budget increase when campaign is Limited by budget, modest | 20% | Campaigns with status Limited by budget | 2026-12-05 | F200 |
| Budget margin above 7-day average spend, before migration | 30% | Migration to GA4 key events, if uncomfortable with up to 2 times the budget | 2026-12-05 | F201 |
| Budget recommendation threshold, drop in future weekly traffic | 5% | Budget recommendations, shown only when at least this drop at current budget | 2026-12-05 | F202 |
| Budget reduction threshold that triggers warning for Maximize Conversions | 80% | Maximize Conversions campaigns; warning when budget lowered below this share of original | 2026-12-05 | F203 |
| Budget when expected CPA is unknown, multiple of Display CPA | 1 to 2 times Display CPA | Campaigns with unknown expected CPA | 2026-12-05 | F204 |
| Budget when expected CPA is unknown, multiple of Search CPA | 2 to 3 times Search CPA | Campaigns with unknown expected CPA | 2026-12-05 | F204 |
| Campaign end date, time it stops | 11:59 p.m. | Google Ads campaigns with an end date; account time zone | 2026-12-05 | F205 |
| Campaign total budget duration | 3 to 90 days | Campaign total budgets (fixed duration) | 2026-12-05 | F206 |
| Campaign total budget period, maximum | 90 days | Campaign total budgets; the set period, including total budget event alignment | 2026-12-05 | F207, F208 |
| Campaign total budget period, minimum | 3 days | Campaign total budgets | 2026-12-05 | F208, F209 |
| Campaigns per Performance Planner plan, maximum | 10,000 campaigns | Performance Planner plans for manager accounts | 2026-12-05 | F210 |
| Campaigns per portfolio bid strategy before shared budget edit icon is inactive | 500 campaigns | Shared budgets with portfolio bid strategies | 2026-12-05 | F211 |
| Canada DST fee, no longer applied | 2.5% | Ads served in Canada, no longer carried since July 1, 2025 | 2026-12-05 | F212 |
| Cancellation refund arrival time | 4 to 12 weeks | Cancellation refunds, including bank processing time | 2026-12-05 | F213 |
| Card or real-time bank transfer processing time | 1 working day | Credit card or real-time bank transfer payments | 2026-12-05 | F135 |
| Challenge deposit amount range | 0.15 to 1.15 USD | Challenge deposit from Google Inc. | 2026-12-05 | F214 |
| Challenge deposit appearance time in listed European countries | 3 to 5 days | Listed European countries, after accepting the mandate | 2026-12-05 | F215 |
| Challenge deposit appearance time, US | 3 days | US; instant verification failed or challenge deposit chosen | 2026-12-05 | F216 |
| Clicks charged per ad impression, maximum | 2 | Search and Performance Max ads | 2026-12-05 | F217 |
| Clicks charged per ad impression, maximum | 2 clicks | Vehicle offers and vehicle ads | 2026-12-05 | F218, F219 |
| Clicks charged per impression on an ad and its assets, maximum | 2 clicks | Ads and their assets | 2026-12-05 | F220 |
| Commercial invoice and Nota Fiscal email window | 5th to 10th day of the month | Monthly invoicing customers; Nota Fiscal document (separate from commercial invoice) | 2026-12-05 | F221 |
| Compliant account activity before payment method returns, minimum | 4 weeks | Temporarily unavailable payment method | 2026-12-05 | F222 |
| Contact collections if invoice open after payment left bank | 5 business days | Invoices still open after payment left the bank | 2026-12-05 | F223 |
| Contact Google if refund takes longer than | 4 weeks | Account cancellation refunds. **One page gives two figures** (`1703646`) | 2026-12-05 | F224 |
| Contact Google if refund takes longer than | 6 weeks | Account cancellation refunds. **One page gives two figures** (`1703646`) | 2026-12-05 | F225 |
| Contact Google if refund takes longer than | 60 days | Account cancellation refunds. **One page gives two figures** (`1703646`) | 2026-12-05 | F226 |
| Contact window to appeal a rejected document | 3 business days | Rejected VCHASNO document | 2026-12-05 | F227 |
| Convenience fee on cash payments | 8 MXN | Cash payments at 7-Eleven or OXXO in Mexico | 2026-12-05 | F228 |
| Convenience store and post office payment, maximum processing time | 5 business days | Convenience store and post office payments | 2026-12-05 | F229 |
| Convenience store or Pay Easy missing payment, wait before raising with Google | 3 business days | Convenience store and Pay Easy payments | 2026-12-05 | F230 |
| Convenience store or Pay Easy payment typical credit time | 3 business days | Convenience store and Pay Easy payments | 2026-12-05 | F231 |
| Corrected document appears electronically | 24 hours | Corrected documents, electronic copy | 2026-12-05 | F232 |
| Credit card payment show time before contacting Google | 24 hours | Credit card payments | 2026-12-05 | F233 |
| Credit limit buffer added for one-time-use card | 1 USD | One-time-use cards; add on top of the amount to charge | 2026-12-05 | F234 |
| Daily budget as multiple of expected conversion value divided by tROAS, minimum | 20 times expected average conversion value divided by tROAS | Demand Gen value-based bidding | 2026-12-05 | F235 |
| Daily budget as multiple of Expected CPA, minimum | 20 times Expected CPA | Demand Gen conversion-based bidding (Expected CPA, not target CPA) | 2026-12-05 | F236 |
| Daily budget as multiple of target baseline for Maximize strategies | 5 times target baseline | Maximize strategies, Demand Gen guidance panel | 2026-12-05 | F237 |
| Daily budget as multiple of target CPA, recommended minimum | 10 times target CPA | Target CPA campaigns; daily or total budget as multiple of the target. **Pages disagree**; this figure: Google page `14693848, 14713361, 16797388` | 2026-12-05 | F238–F241 |
| Daily budget as multiple of target CPA, recommended minimum | 10 times target | Target CPA campaigns; daily or total budget as multiple of the target. **Pages disagree**; this figure: Google page `18989625` | 2026-12-05 | F242 |
| Daily budget as multiple of target CPA, recommended minimum | 15 times target | Target CPA campaigns; daily or total budget as multiple of the target. **Pages disagree**; this figure: Google page `9424882` | 2026-12-05 | F243 |
| Daily budget as multiple of target CPA, recommended minimum | 15 times tCPA | Target CPA campaigns; daily or total budget as multiple of the target. **Pages disagree**; this figure: Google page `12262960` | 2026-12-05 | F244 |
| Daily budget cap increase over historical run rate | 50% | Capped multi-cell heavy-up tests; duplicated test campaign daily budget | 2026-12-05 | F245, F246 |
| Daily budget minimum (above) to use sourced videos | 5 USD | Performance Max campaigns | 2026-12-05 | F247 |
| Daily budget minimum for Maximum bid strategies | 100 USD per day | Demand Gen with Maximum bid strategies | 2026-12-05 | F248 |
| Daily budget minimum relative to expected CPC | 10 times expected CPC | Campaign daily budget guideline | 2026-12-05 | F249 |
| Daily budget multiple of target CPA, minimum | 10 times target CPA | Demand Gen with target bid strategies | 2026-12-05 | F248 |
| Daily budget relative to Target CPA | 2 to 3 times Target CPA | Campaign daily budget guideline | 2026-12-05 | F249 |
| Daily budget versus target CPA, recommended minimum | 10 times target CPA | Target CPA bidding | 2026-12-05 | F250 |
| Daily budget, multiple of target CPA | 10 to 50 times | Performance Max and bidding with target CPA | 2026-12-05 | F251 |
| Daily charge cap on days with budget changes | 2 times the highest average daily budget | Most campaigns, on days with budget changes | 2026-12-05 | F252 |
| Daily overdelivery, maximum multiple of average daily budget | 2 times average daily budget | Most campaigns on a given day, including Performance Max, experiments and Maximize conversions | 2026-12-05 | F253–F259 |
| Daily spend limit as multiple of average daily budget | 2 times average daily budget | Most campaigns; daily spend capped at twice the daily budget | 2026-12-05 | F260–F262 |
| Daily spend overshoot above average daily budget | 2 times average daily budget | Pay for conversions campaigns | 2026-12-05 | F263 |
| Daily spend reach when adopting Target ROAS | 2 times average daily budget | Campaigns adopting Target ROAS, spending can reach this within the monthly limit | 2026-12-05 | F264 |
| Daily spending limit may stay in effect, in some cases | 8 weeks | Some cases only; daily spending limit | 2026-12-05 | F265 |
| Daily spending limit removal time after steps completed | 5 business days | Accounts; daily spending limit should be removed within this time | 2026-12-05 | F266 |
| Days between budget scaling steps | 3 to 5 days | Scaling app campaign budget gradually | 2026-12-05 | F267 |
| Days from first impression to reach spend, for new accounts | 60 days | New client accounts seeking Partner promotional credit | 2026-12-05 | F268 |
| Deadline for previous-year TDS certificates | June 15 date | TDS certificates for previous financial year; late ones not accepted | 2026-12-05 | F269 |
| Deadline to apply non sign-up promotional offers | 14 days | Most promotional offers can be applied at sign-up; others within this period after account creation | 2026-12-05 | F270 |
| Deadline to change invoice delivery address or email | 25th day of the month | Invoice delivery address or email; takes effect next month | 2026-12-05 | F271 |
| Debit authorization follow-up email, days after adding bank account | 14 days | Bank account debit authorization | 2026-12-05 | F272 |
| Default end date for manually created Performance Max campaign | 12 weeks | Manually created Performance Max campaign with an end date; set after the start date | 2026-12-05 | F273 |
| Default Previous activity table time window | 12 months | Previous activity table on Summary page | 2026-12-05 | F274 |
| Default Transactions table time window | 3 months | Transactions table on billing page | 2026-12-05 | F275 |
| Demand Gen platform minimum daily budget | 5 USD | Demand Gen campaigns | 2026-12-05 | F276 |
| Demand Gen ramp step, follow-up share | 50% | Advertisers ramping Demand Gen after a first step | 2026-12-05 | F277 |
| Demand Gen ramp step, shallow conversions | 100% | Most advertisers with shallow conversions moving from Video Action campaigns | 2026-12-05 | F278 |
| DineroMail balance update time | 3 to 5 working days | DineroMail payment options | 2026-12-05 | F279 |
| Display campaign monthly charge ceiling | 30.4 times daily budget | Display campaigns; maximum monthly charge | 2026-12-05 | F280 |
| Dispute or change request deadline, after which rejected | 30 days | Invoice dispute or change requests, as stated on the page | 2026-12-05 | F281 |
| Duplicate usage VAT invoice request opens from day of month | 20th day of the month | Duplicate of previous month's usage VAT invoice or Act of Acceptance | 2026-12-05 | F282 |
| Earliest request for duplicate advance VAT invoice | 10 business days | Duplicate advance VAT invoice, after payment appears in account | 2026-12-05 | F283 |
| Electronic advance VAT invoice availability after payment | 48 hours | Electronic advance VAT invoice, after Google receives payment | 2026-12-05 | F284 |
| Electronic pro forma invoice download time | 24 hours | Electronic pro forma invoice | 2026-12-05 | F285 |
| Electronic usage VAT invoice download window | 3rd to 7th day of the month | Electronic usage VAT invoice and Act of Acceptance for previous month | 2026-12-05 | F286 |
| Engagement campaign tCPA daily budget multiple of bid, recommended minimum | 15 times bid | Engagement campaigns using tCPA | 2026-12-05 | F287 |
| Enhanced Lift budget relative to minimum | 3 times the minimum budget | Enhanced Lift, for the matching question in that country | 2026-12-05 | F288 |
| Existing video assets above which daily budget need rises | 50 video assets | App Uplift Experiments, base campaign with more than about this many video assets | 2026-12-05 | F289 |
| Extra bank credit time after Google processes a refund | 10 business days | Refunds: bank or card company credit time after Google processes | 2026-12-05 | F290–F292 |
| Factor between monthly budget and average daily budget | 30.4 | Monthly to daily budget conversion; Smart campaigns maximum monthly budget is daily budget times 30.4 | 2026-12-05 | F293, F294 |
| Final credits issue time, minimum after issue is resolved | 30 business days | Final credits | 2026-12-05 | F295 |
| Form 131 TDS certificate issue deadline | 15 days | Form 131 TDS certificates, after return filing due date | 2026-12-05 | F296 |
| FPX balance payment day when threshold not reached | 1st day of the month | FPX payments, manual balance payment | 2026-12-05 | F297 |
| France Regulatory Operating Cost, before 2027 | 2% | Ads served in France, before January 1, 2027 | 2026-12-05 | F298 |
| France Regulatory Operating Cost, from 2027 | 3% | Ads served in France, from January 1, 2027 | 2026-12-05 | F299 |
| Full payment processing time, maximum | 24 hours | Payments generally | 2026-12-05 | F300 |
| GlobalCollect non-real-time bank transfer credit time | 5 to 10 business days | Non-real-time bank transfers to GlobalCollect after a permanent connection interruption | 2026-12-05 | F301, F302 |
| Google Display Network budget allocation to keep current setup | 50% | Google Display Network set to Low priority with daily budget allocation; was applied in backend before change | 2026-12-05 | F303, F304 |
| Google processing time for a debit authorization, usual | 5 business days | Received debit authorizations | 2026-12-05 | F305 |
| Hard copy postal delivery, maximum | 10 days | Hard copy postal delivery. **One page gives two figures** (`1723045`) | 2026-12-05 | F306 |
| Hard copy postal delivery, maximum | 14 working days | Hard copy postal delivery. **One page gives two figures** (`1723045`) | 2026-12-05 | F307 |
| Hard copy requests start processing | 48 hours | Hard copy and electronic copy requests | 2026-12-05 | F306, F307 |
| Healthy campaign daily spend share, maximum | 80% of daily budget | Smart Bidding campaigns meeting targets; higher spend means budget constrained | 2026-12-05 | F308 |
| Hours before unposted iDEAL payment suggests interruption | 2 or 3 hours | iDEAL payments | 2026-12-05 | F309 |
| iDEAL typical credit time | 2 hours | iDEAL bank transfers | 2026-12-05 | F310 |
| India Regulatory Operating Cost, no longer carried | 2% | Ads served in India, no longer carried from September 1, 2024 | 2026-12-05 | F311 |
| India Regulatory Operating Cost, when billing country is not India | 2% | Ads served in India, from October 1, 2021, billing country not India | 2026-12-05 | F312 |
| Indonesian NITKU length | 22 digits | Indonesian branch office taxpayers receiving Faktur Pajak | 2026-12-05 | F313 |
| Indonesian NPWP tax number length | 16 digits | Indonesian NPWP tax number, from January 2025 | 2026-12-05 | F314 |
| Initial budget increase for previously inactive customers, recommended minimum | 20% | Campaigns focused on previously inactive customers | 2026-12-05 | F315 |
| Initial Demand Gen share of Video Action budget, ramp issues or deep conversions | 10% | Advertisers with past ramp issues or deep conversions moving to Demand Gen | 2026-12-05 | F316 |
| Install campaign tCPA daily budget multiple of bid, recommended minimum | 10 times bid | Install campaigns using tCPA | 2026-12-05 | F317 |
| Invoice payment processing time, maximum | 5 business days | Invoice payments | 2026-12-05 | F318 |
| Invoices selected for consolidation, minimum | 2 invoices | Invoice consolidation | 2026-12-05 | F319 |
| Italian Codice IPA length | 6 digits | Italian public administration customers, payments profile | 2026-12-05 | F320 |
| Italy Regulatory Operating Cost, before 2027 | 2.5% | Ads served in Italy, before January 1, 2027 | 2026-12-05 | F321 |
| LGU+ payment credit time | 24 hours | LGU+ payments | 2026-12-05 | F322 |
| Limited-by-budget status threshold, previous week traffic missed | 5% | Campaigns with status Limited by budget | 2026-12-05 | F323 |
| Local Ads Adjustment on advertising costs | 2.9% | Accounts billed in Brazil, from January 1, 2027 | 2026-12-05 | F324 |
| Longest money transfer time in some cases | 30 days | Money transfers in some cases | 2026-12-05 | F325 |
| Longest Russian money transfer time in some cases | 10 days | Russian money transfers | 2026-12-05 | F326 |
| Longest Ukrainian money transfer time in some cases | 10 days | Ukrainian money transfers | 2026-12-05 | F327 |
| Low NetBanking balance email threshold | 30% | NetBanking funds remaining | 2026-12-05 | F328 |
| Low prepaid balance email threshold | 30% | Prepaid balance (TrueMoney Wallet and general prepaid) | 2026-12-05 | F329, F330 |
| Low prepay balance email threshold | 7 days | Prepay accounts, balance below this many days of ad funds | 2026-12-05 | F331 |
| Maximize strategy daily budget, minimum | 100 USD | Maximize strategies, including Maximize conversions in Demand Gen | 2026-12-05 | F332, F333 |
| Maximum accounts on one consolidated billing invoice | 50,000 accounts | Consolidated billing invoice; more needs a second setup | 2026-12-05 | F334, F335 |
| Maximum amount per Fapiao invoice | 99,000 CNY | Google invoices in China; larger invoices are split | 2026-12-05 | F336, F337 |
| Maximum budget increase per scaling step | 15 to 20% | Scaling app campaign budget gradually | 2026-12-05 | F267 |
| Maximum cash payment at Pay Easy ATMs | 100,000 JPY | Pay Easy ATMs | 2026-12-05 | F338 |
| Maximum challenge deposit, euro version of page | 1 euro | Euro version of the bank verification page; deposit is less than this | 2026-12-05 | F339 |
| Maximum clicks charged per ad impression | 2 clicks | Google Ads click charges per ad impression | 2026-12-05 | F340 |
| Maximum convenience store payment | 300,000 JPY | Convenience store payments | 2026-12-05 | F341 |
| Maximum credit time after iDEAL or GlobalCollect interruption | 5 days | iDEAL or GlobalCollect payment after temporary interruption | 2026-12-05 | F342 |
| Maximum credit time for GoPay, GCash and AliPay | 24 hours | GoPay, GCash and AliPay prepayments after confirmation email | 2026-12-05 | F343 |
| Maximum daily charge, multiple of average daily budget | 2 x average daily budget | Most campaigns; Google does not charge more than this on any single day | 2026-12-05 | F344, F345 |
| Maximum daily spend relative to average daily budget | 2 times | Google Ads delivery; spend spread through the day | 2026-12-05 | F346 |
| Maximum daily spend, multiple of average daily budget | 2 times average daily budget | Campaign spend on a given day, general campaigns (not per-conversion campaigns) | 2026-12-05 | F347 |
| Maximum daily spend, multiple of average daily budget | 2 times average daily budget | Campaigns paid per conversion, where daily spend can exceed the cap by more than 2 times | 2026-12-05 | F348 |
| Maximum length of reconciliation period | 1 year | Act of reconciliation, period starting January 1 | 2026-12-05 | F349 |
| Maximum monthly charge, multiple of average daily budget | 30.4 times average daily budget | Monthly charges; monthly budget equals daily budget times 30.4 | 2026-12-05 | F350–F352 |
| Maximum monthly charge, multiple of average daily budget | 30.4 x average daily budget | Most campaigns; 30.4 days per month, including with ad scheduling | 2026-12-05 | F353–F356 |
| Maximum monthly spend as a multiple of the daily budget | 30.4 times the daily budget | Campaign budgets, most paid per month | 2026-12-18 | F357, F3731 |
| Maximum processing time for Taiwan convenience store payments | 5 business days | Taiwan convenience store or post office payments | 2026-12-05 | F358 |
| Maximum same-day payment fee, ended US Business Credit card | 15 USD | Same-day payment of ended US Business Credit card, online or by phone | 2026-12-05 | F359 |
| Maximum scanned tax registration certificate file size | 5 MB | Scanned tax registration certificate upload | 2026-12-05 | F360 |
| Maximum spend on a given day, multiple of average daily budget | 2 times average daily budget | Campaigns; Google may spend up to this on one day | 2026-12-05 | F361 |
| Maximum spend relative to daily budget | 2 times daily budget | Daily spend of a campaign | 2026-12-05 | F362 |
| Maximum temporary verification charge | 1.95 USD | Verification charge; amount depends on account currency | 2026-12-05 | F363 |
| Maximum UPI prepayment per day | 100,000 INR | UPI prepayments | 2026-12-05 | F364 |
| Maximum VAT registration number length | 12 characters | VAT registration numbers | 2026-12-05 | F365 |
| Minimum AliPay prepayment | 100 CNY | AliPay prepayments | 2026-12-05 | F366 |
| Minimum ASSIST prepayment | 100 RUB | ASSIST prepayments | 2026-12-05 | F367 |
| Minimum average daily budget, Demand Gen | 5 USD | Demand Gen campaigns; a lower daily budget blocks publishing | 2026-12-05 | F368, F369 |
| Minimum Banelco or PagoMisCuentas deposit | 30 ARS | Banelco and PagoMisCuentas payments in Argentina | 2026-12-05 | F370 |
| Minimum boleto bancario payment | 40 BRL | Boleto bancario payments; one cited fact says over this amount | 2026-12-05 | F371, F372 |
| Minimum BPAY payment (amount must be higher) | 10 AUD | BPAY payments | 2026-12-05 | F373 |
| Minimum BPAY payment, must be greater than | 10 AUD | BPAY payments | 2026-12-05 | F374 |
| Minimum budget for a Conversion Lift study | 5,000 USD | Conversion Lift study campaign budget | 2026-12-05 | F375 |
| Minimum budget suggestion floor in budget panel | 15 USD per day | Budget suggestions in the campaign budget panel | 2026-12-05 | F376 |
| Minimum business registration for monthly invoicing | 1 year | Monthly invoicing eligibility | 2026-12-05 | F377 |
| Minimum daily budget for a campaign to run | 5 USD per day | Any campaign; blocked from serving if budget is below this | 2026-12-05 | F376, F378 |
| Minimum daily budget multiple of target CPA, in-app actions | 10 times target CPA | App campaigns optimizing for in-app actions | 2026-12-05 | F379 |
| Minimum daily budget multiple of target CPI, install volume | 50 times target CPI | App campaigns optimizing for install volume | 2026-12-05 | F380, F381 |
| Minimum DineroMail payment | 100 MXN | DineroMail payment options | 2026-12-05 | F279 |
| Minimum GCash prepayment | 600 PHP | GCash prepayments | 2026-12-05 | F382 |
| Minimum GoPay prepayment | 100,000 IDR | GoPay prepayments | 2026-12-05 | F383 |
| Minimum iDEAL payment | 10 EUR | iDEAL payments | 2026-12-05 | F384 |
| Minimum iOS test install events per day | 100 install events per day | iOS test budget | 2026-12-05 | F385 |
| Minimum manual payment, convenience store and similar methods | 1,000 JPY | Convenience store, Pay Easy and similar manual payments | 2026-12-05 | F386 |
| Minimum MoMo e-Wallet prepayment | 170,000 VND | MoMo e-Wallet prepayments | 2026-12-05 | F387 |
| Minimum money transfer payment | 1,000 JPY | Money transfer payments | 2026-12-05 | F388 |
| Minimum money transfer payment in Ukraine | 200 UAH | Money transfer payments in Ukraine | 2026-12-05 | F389 |
| Minimum monthly spend for monthly invoicing | 5,000 USD | Monthly invoicing; spend in any 3 of last 12 months, can vary by country | 2026-12-05 | F377, F390–F392 |
| Minimum NetBanking payment | 500 INR | NetBanking payments | 2026-12-05 | F393 |
| Minimum NetBanking prepayment | 500 INR | NetBanking prepayments | 2026-12-05 | F394 |
| Minimum notice to change bill-to address | 15 days | Bill-to address on monthly-invoicing invoices (different item from bill-to name), before end of month | 2026-12-05 | F395 |
| Minimum notice to change e-fapiao recipient | 3 business days | Changing e-fapiao recipient, before month end | 2026-12-05 | F396 |
| Minimum notice to edit bill-to name for next invoice | 14 days | Bill-to name on invoices, before end of month | 2026-12-05 | F397 |
| Minimum PayPal prepayment | 10 USD | PayPal prepayments in USD | 2026-12-05 | F398, F399 |
| Minimum PayPal prepayment | 10 GBP | PayPal prepayments in GBP | 2026-12-05 | F400 |
| Minimum PayPal prepayment | 10 EUR | PayPal prepayments in Spanish and German sections | 2026-12-05 | F401 |
| Minimum PayPal prepayment | 20 AUD | PayPal prepayments in AUD. **Similar rows give different figures**; this figure: Google page `2375433` | 2026-12-05 | F399 |
| Minimum PayPal prepayment | 600 PHP | PayPal prepayments in PHP. **Similar rows give different figures**; this figure: Google page `2375433` | 2026-12-05 | F398 |
| Minimum Qiwi prepayment | 100 RUB | Qiwi prepayments | 2026-12-05 | F402 |
| Minimum Russian money transfer payment | 100 RUB | Russian money transfers | 2026-12-05 | F403 |
| Minimum TrueMoney Wallet prepayment | 400 THB | TrueMoney Wallet prepayments | 2026-12-05 | F404 |
| Minimum UPI prepayment | 500 INR | UPI prepayments | 2026-12-05 | F364 |
| Minimum YooMoney prepayment | 100 RUB | YooMoney prepayments | 2026-12-05 | F405 |
| MoMo e-wallet payment processing time | 24 hours | MoMo payments, after the confirmation email arrives | 2026-12-05 | F406 |
| Money transfer confirmation email arrival time | 5 to 10 business days | Money transfers, updated balance confirmation email | 2026-12-05 | F407 |
| Money transfer maximum processing time, some transfers | 30 days | Some money transfers | 2026-12-05 | F408 |
| Money transfer not showing, wait before contacting Google | 10 business days | That money transfer section; contact Google with proof after more than this. **Similar rows give different figures**; this figure: Google page `9436113` | 2026-12-05 | F409 |
| Money transfer not showing, wait before contacting Google | 5 business days | That money transfer section; contact Google after more than this. **Similar rows give different figures**; this figure: Google page `9436113` | 2026-12-05 | F410 |
| Money transfer not showing, wait before raising with Google | 10-15 days | One money transfer section | 2026-12-05 | F411 |
| Money transfer not showing, wait before raising with Google | 5 business days | Money transfers; raise with proof of payment after more than this | 2026-12-05 | F412 |
| Money transfer processing time | 2 to 5 business days | Money transfers, depends on location. **Similar rows give different figures**; this figure: Google page `1704434` | 2026-12-05 | F413 |
| Money transfer processing time in some cases | 10 days | One money transfer section, in some cases | 2026-12-05 | F414 |
| Money transfer reference numbers that can be generated without paying | 5 reference numbers | Money transfer reference numbers; reuse one after reaching the limit | 2026-12-05 | F415 |
| Money transfer typical processing time | 10 business days | One money transfer section, depending on location. **Similar rows give different figures**; this figure: Google page `9436113` | 2026-12-05 | F416 |
| Money transfer typical processing time | 3 business days | One money transfer section; can take longer | 2026-12-05 | F417 |
| Money transfer typical processing time | 5 business days | Money transfers, depending on location. **Similar rows give different figures**; this figure: Google page `9436113` | 2026-12-05 | F414, F418 |
| Money transfer without reference number processing time | 30 days | Money transfers sent without a reference number | 2026-12-05 | F419 |
| Monthly billing documents available by | 5 business days | Monthly billing documents | 2026-12-05 | F420 |
| Monthly charge cap as multiple of daily budget | 30.4 days per month | Display and most campaigns; monthly limit is daily budget times this; average daily budget equals monthly budget divided by it; pay for conversions starting budget | 2026-12-05 | F421–F425 |
| Monthly charge cap, multiplier of average daily budget | 30.4 days | Monthly charges, average daily budget multiplied by 30.4 days | 2026-12-05 | F426 |
| Monthly commercial invoice emailed after month start | 15 business days | Monthly invoicing customers, commercial invoice by email | 2026-12-05 | F427 |
| Monthly commercial invoice emailed after month start | 5 business days | Monthly invoicing customers; documents emailed if email address verified | 2026-12-05 | F428, F429 |
| Monthly electronic invoice timing, days after month end | 10 days | Corporate advertisers with a valid Business Registration number | 2026-12-05 | F430 |
| Monthly electronic invoice timing, days after month end | 5 days | Mexico postpay accounts with a valid RFC | 2026-12-05 | F431 |
| Monthly invoice availability, earliest date | 7 business days | Invoice for a month, general; not limited to tax documents | 2026-12-05 | F432 |
| Monthly invoice finalization window | 5 to 7 business days | Monthly invoices and statements, business day of the month | 2026-12-05 | F433 |
| Monthly invoicing emailed invoice deadline | 5 business days | Monthly invoicing customers, from start of each month. **Pages disagree**; this figure: Google page `2375377` | 2026-12-05 | F434 |
| Monthly invoicing emailed invoice deadline | 7 days | Monthly invoicing customers, from start of each month. **Pages disagree**; this figure: Google page `1723045` | 2026-12-05 | F435 |
| Monthly local tax invoice available by | 15 business days | Monthly invoicing, following month | 2026-12-05 | F436 |
| Monthly maximum spend, ad schedule with 15 or fewer active days | 2 times daily budget per active day | Ad-scheduled campaigns with 15 or fewer scheduled days in the month | 2026-12-16 | F437 |
| Monthly maximum spend, ad schedule with 16 or more active days | 30.4 times daily budget | Ad-scheduled campaigns with 16 or more scheduled days in the month | 2026-12-16 | F437 |
| Monthly pacing target after June 2026 pacing change | 30.4 times daily budget | Campaigns after June 2026 pacing change, regardless of ad scheduling | 2026-12-16 | F438 |
| Monthly spend cap as multiple of daily average budget | 30.4 days | Accounts migrated from business profile; monthly spend will not exceed this | 2026-12-05 | F439 |
| Monthly spend cap, multiple of average daily budget | 30.4 times average daily budget | Most campaigns over a full month, including experiments | 2026-12-05 | F255, F440–F442 |
| Monthly spend limit as multiple of daily budget | 30.4 | Campaigns with a daily budget input | 2026-12-05 | F443 |
| Monthly spend pacing multiple of average daily budget | 30.4 times average daily budget | Campaigns using ad schedules, regardless of active days | 2026-12-05 | F444 |
| Monthly spending limit as multiple of average daily budget | 30.4 times average daily budget | Most campaigns, including Display campaigns | 2026-12-05 | F445, F446 |
| Monthly spending limit as multiple of average daily budget | 30.4 days | Campaigns; monthly limit is average daily budget times this figure, and you will not pay more | 2026-12-05 | F447 |
| Monthly tax document availability, earliest date | 15 business days | Monthly tax invoices or statements (local, commercial or VAT) for a month. **One page gives two figures** (`1723045`) | 2026-12-05 | F448, F449 |
| Monthly tax document availability, earliest date | 5 business days | Monthly tax invoices or statements (local, commercial or VAT) for a month. **One page gives two figures** (`1723045, 2375370`) | 2026-12-05 | F450–F455 |
| Monthly tax document availability, earliest date | 7th day of the month | Monthly tax invoices or statements (local, commercial or VAT) for a month. **One page gives two figures** (`1723045`) | 2026-12-05 | F456 |
| Months at spend threshold needed for monthly invoicing | 3 months of last 12 | Monthly invoicing eligibility | 2026-12-05 | F377, F390, F392 |
| NetBanking missing payment, wait before raising with Google | 24 hours | NetBanking payments | 2026-12-05 | F457 |
| NetBanking payment maximum processing time | 2 business days | NetBanking payments. **One page gives two figures** (`9436113`) | 2026-12-05 | F458 |
| NetBanking payment maximum processing time | 2-5 business days | NetBanking payments. **One page gives two figures** (`9436113`) | 2026-12-05 | F459 |
| NetBanking payment usual balance update time | 24 hours | NetBanking payments | 2026-12-05 | F459, F460 |
| Non-real-time transfer credit time after iDEAL interruption | five to 10 business days | Bank transfers to GlobalCollect after a permanent iDEAL interruption | 2026-12-05 | F461 |
| Notice needed before month end to change mailing address | 15 days | Receiving documents at a new mailing address | 2026-12-05 | F462 |
| Open invoices counted as due soon | 20 days | Open invoices coming due | 2026-12-05 | F463 |
| Operating charge rate, Argentine peso accounts, Dec 2023 and Jan 2024 | 20% | Accounts paying in Argentine pesos, ads served outside Argentina | 2026-12-05 | F464 |
| Operating charge rate, Argentine peso accounts, Jan 2025 | 10% | Accounts paying in Argentine pesos, ads served outside Argentina | 2026-12-05 | F464 |
| Operating charge rate, Argentine peso accounts, Jan 2026 | 1% | Accounts paying in Argentine pesos, ads served outside Argentina | 2026-12-05 | F464 |
| Operating charge rate, Nigerian Naira accounts, Jan 2025 and Jan 2026 | 1% | NGN accounts, ads served outside Nigeria | 2026-12-05 | F465 |
| Operating charge rate, Nigerian Naira accounts, January 2024 | 50% | NGN accounts, ads served outside Nigeria | 2026-12-05 | F465 |
| Outstanding balance charged after new bank account verified | 5 working days | New bank account after verification | 2026-12-05 | F466 |
| Partner credit, time to earn after spend threshold, maximum | 42 days | Partner promotional offers after reaching spend threshold | 2026-12-05 | F467 |
| Partner promotional offer, time to apply, maximum | 42 days | Partner promotional offers in Google Ads | 2026-12-05 | F467 |
| Partners promotional credit, maximum | 500 USD | Eligible new accounts managed by Google Partners with promotional offers on | 2026-12-05 | F468 |
| Past account budget edit window after end date | 90 days | Past account budgets; no edits after this | 2026-12-05 | F469 |
| Payment method verification before appeal is processed | 30 days | Billing or payment suspension appeals | 2026-12-05 | F470 |
| Payment terms for balance | 30 days | Typical, depending on country | 2026-12-05 | F471 |
| Payments made with available method before payment method returns, minimum | 200 USD | Temporarily unavailable payment method | 2026-12-05 | F472 |
| Payments profiles required for a Sequential Liability contract | 2 payments profiles | Sequential Liability contracts, account and invoices | 2026-12-05 | F473 |
| PayPal payment processing time after PayPal email | 24 hours | PayPal payments | 2026-12-05 | F474 |
| PayPal-section money transfer processing time | 5 business days | PayPal-section money transfers, depending on bank | 2026-12-05 | F475 |
| Performance Max minimum average daily budget, relative to CPA | 3 times CPA | Performance Max campaigns, selected conversion actions | 2026-12-05 | F476, F477 |
| Performance Planner data window | 7-10 days | Performance Planner forecasts and simulated auctions, adjusted for seasonality | 2026-12-05 | F478, F479 |
| Performance Planner forecast basis | 7 days | Performance Planner performance estimates | 2026-12-05 | F480 |
| Performance Planner planning horizon, maximum | 18 months | Performance Planner scenarios | 2026-12-05 | F481 |
| Performance Planner search query data refresh | 24 hours | Performance Planner | 2026-12-05 | F482 |
| Postal delivery time for hard copy documents | 10 business days | Hard copy documents sent by post | 2026-12-05 | F483 |
| Postal delivery time for signed hard copy Act | 14 business days | Ukraine signed Act of Acceptance sent by post | 2026-12-05 | F484 |
| Postpay automatic charge after accrued costs | 30 days | Postpay accounts; charged at 30 days or billing threshold, whichever comes first | 2026-12-05 | F485–F487 |
| Postpay bank-account charge billing interval | 30 days | Postpay bank account; billed earlier at the billing threshold | 2026-12-05 | F488 |
| Postpay billing day each month | 1st day of the next month | Postpay accounts; billed even when costs did not reach the threshold | 2026-12-05 | F489 |
| Postpay limit in India | ₹15,000 INR | Postpay payments in India; requires card e-mandate | 2026-12-05 | F490 |
| Prepay money-transfer finalization before refund request | 7 days | Prepay money-transfer payments | 2026-12-05 | F491 |
| Prepayment by bank account processing time, maximum | 5 days | Prepayments by bank account | 2026-12-05 | F492 |
| Previous activity section cost and payment window | 12 months | Billing Previous activity section | 2026-12-05 | F493 |
| Processing window for end-year invoice disputes or changes | 30 days | Brazil, Argentina and Mexico, end-year invoices | 2026-12-05 | F494 |
| Projected limited-by-budget threshold, future weekly traffic missed | 5% | Campaigns simulated as projected to be limited by budget | 2026-12-05 | F495 |
| Promotional credit eligibility window after account creation | 20 days | New advertiser promotional credits | 2026-12-05 | F496–F498 |
| Proof of payment transaction window | 5 days | Proof of payment: transactions before and after the payment date | 2026-12-05 | F499 |
| Purchase Order character limit, maximum | 750 characters | Purchase order field in Google Ads; was 80 before January 2024 | 2026-12-05 | F500 |
| Quote hold period | 14 days | Quotes for Immersive video ads, held instead of accepted immediately | 2026-12-05 | F501 |
| Reactivation wait after payment before contacting collections | 48 hours | Account reactivation after payment received | 2026-12-05 | F502 |
| Recommended average daily budget for new advertisers | 5 to 50 USD | New advertisers; Google Ads has no minimum budget | 2026-12-05 | F503 |
| Recommended average daily budget multiple of target CPA | 10 times target CPA | App campaigns, recommended | 2026-12-05 | F504 |
| Recommended average daily budget multiple of target CPI | 50 times target CPI | App campaigns, recommended | 2026-12-05 | F504 |
| Recommended budget lookback window | 15 days | Recommended budget based on campaign performance, typically | 2026-12-05 | F505 |
| Recommended daily budget as a multiple of CPA | 10 times the CPA | Target CPA or Target ROAS campaigns | 2026-12-05 | F506, F507 |
| Recommended daily budget multiple of target CPA | 15 times target CPA | In-app conversion campaigns, recommended | 2026-12-05 | F508 |
| Recommended daily budget, minimum for max-based bidding | 100 USD | Max-based bidding such as Maximize Conversions | 2026-12-05 | F509 |
| recommended Minimum Android test install events per day | 50 install events per day | Android test budget to exit learning phase | 2026-12-05 | F510 |
| recommended Minimum budget multiple of expected CPA | 10 times expected CPA | Maximize conversions campaigns | 2026-12-05 | F244 |
| Recommended minimum daily budget for commerce media | 40+ USD per day | Commerce media campaigns | 2026-12-05 | F511 |
| recommended Minimum daily budget multiple of target CPA, in-app actions | 10 to 15 times target CPA | App campaigns optimizing for in-app actions | 2026-12-05 | F512 |
| Recommended prepayment multiple of average daily budgets | 30 times the cumulative average daily budget | Prepayment for campaigns' cumulative average daily budgets | 2026-12-05 | F513 |
| Recommended split point for new budgets per bulk upload | 475 budgets | Bulk budget uploads; Google suggests splitting across several sheets above about this number | 2026-12-05 | F514–F516 |
| Recommended weekly budget move between Performance Max campaigns | 20% weekly increments | Performance Max campaigns, budget moved manually | 2026-12-05 | F517 |
| Referral ad credit delay after referred customer spends | 30 days | Referral ad credits in Google Ads | 2026-12-05 | F518 |
| Referral ad credit expiry after grant | 60 days | Referral ad credits, not transferable | 2026-12-05 | F519 |
| Referral ad credits per year, maximum | 10 credits per year | Across all Google Ads accounts of one advertiser | 2026-12-05 | F520 |
| Refund processing time by Google | 2 weeks | Account cancellation refunds. **One page gives two figures** (`1703646`) | 2026-12-05 | F291, F292, F521, F522 |
| Refund processing time by Google | 60 days | Account cancellation refunds. **One page gives two figures** (`1703646`) | 2026-12-05 | F523 |
| Refund processing time for local payment forms | 4 weeks | Local payment forms in the listed countries | 2026-12-05 | F524 |
| Refund processing time with bank details needed | 4 weeks | Refunds for certain bank transfers (requires bank details). **Similar rows give different figures**; this figure: Google page `1703646` | 2026-12-05 | F525 |
| Refund processing time with bank details needed | 4 to 6 weeks | Refunds that require bank details. **Similar rows give different figures**; this figure: Google page `1703646` | 2026-12-05 | F526 |
| Refund time after cancelation | 4-12 weeks | Refundable credit left in a canceled account, including bank processing | 2026-12-05 | F527–F529 |
| Regenerated invoice delivery time | 24 hours | Invoices regenerated automatically, such as after a PO number change | 2026-12-05 | F530, F531 |
| Remittance information sharing time, maximum | 3 business days | Bank payment when not all invoice numbers fit the payment form | 2026-12-05 | F532 |
| Reprint or resend processing target | 48 hours | Reprint or resend requests for billing documents | 2026-12-05 | F533 |
| Resend debit authorization after no status change | 10 days | Debit authorization not received or processed | 2026-12-05 | F534 |
| Review time for invoices not eligible for automatic regeneration | 2 business days | Invoices and PO number changes not eligible for automatic regeneration | 2026-12-05 | F535, F536 |
| Revised hard copy delivery by post | 5 to 10 days | Revised documents opted out of electronic delivery; corrected hard copies | 2026-12-05 | F232, F537 |
| Rows per upload sheet, maximum | 500 rows | Bulk upload spreadsheets, counting headers and instructions | 2026-12-05 | F538, F539 |
| Russian money transfer report after no credit | 3 business days | Russian money transfer not reflected in account | 2026-12-05 | F540 |
| Same-day online payment cutoff, ended US Business Credit card | 6 p.m. EST | Same-day online payment of ended US Business Credit card | 2026-12-05 | F359 |
| Same-day phone payment cutoff, ended US Business Credit card | 9 p.m. EST | Same-day phone payment of ended US Business Credit card | 2026-12-05 | F359 |
| Search Lift minimum budget, US | 10,000 USD | Search Lift in the US; same as Brand Lift minimum | 2026-12-05 | F541, F542 |
| Second NetBanking section, wait before raising with Google | 2 business days | Second NetBanking section of the payments page | 2026-12-05 | F543 |
| Share of potential traffic missed before budget recommendation | 5% | Budget recommendations, based on last week's missed traffic or simulated future miss | 2026-12-05 | F544, F545 |
| Shared budgets per account, maximum | 11,000 shared budgets | Accounts | 2026-12-05 | F546 |
| Spain Regulatory Operating Cost, before July 2024 | 2% | Ads served in Spain, before July 1, 2024 | 2026-12-05 | F547 |
| Spain Regulatory Operating Cost, from July 2024 | 3% | Ads served in Spain, from July 1, 2024 | 2026-12-05 | F548 |
| Specialist contact after tax information change request | 2 business days | Argentina tax information change request | 2026-12-05 | F549 |
| Spend in first 60 days to earn promotional credit (tier) | 1,400 USD | New advertiser promotion tier giving a 980 USD credit. **Similar rows give different figures**; this figure: Google page `15329625` | 2026-12-05 | F550 |
| Spend in first 60 days to earn promotional credit (tier) | 10,000 USD | New advertiser promotion tier giving a 5,000 USD credit. **Similar rows give different figures**; this figure: Google page `15329625` | 2026-12-05 | F551 |
| Spend in first 60 days to earn promotional credit (tier) | 12,000 USD | New advertiser promotion tier giving a 6,000 USD credit. **Similar rows give different figures**; this figure: Google page `15329625` | 2026-12-05 | F552 |
| Spend in first 60 days to earn promotional credit (tier) | 3,200 USD | New advertiser promotion tier giving a 1,600 USD credit. **Similar rows give different figures**; this figure: Google page `15329625` | 2026-12-05 | F553 |
| Spend in first 60 days to earn promotional credit (tier) | 4,500 USD | New advertiser promotion tier giving a 2,250 USD credit. **Similar rows give different figures**; this figure: Google page `15329625` | 2026-12-05 | F554 |
| Spend in first 60 days to earn promotional credit (tier) | 500 USD | New advertiser promotion tier giving a 500 USD credit. **Similar rows give different figures**; this figure: Google page `15329625` | 2026-12-05 | F555 |
| Spend in first 60 days to earn promotional credit (tier) | 680 USD | New advertiser promotion tier giving a 630 USD credit. **Similar rows give different figures**; this figure: Google page `15329625` | 2026-12-05 | F556 |
| Spend lookback before migration budget reduction | 7 days | Migration to GA4 key events | 2026-12-05 | F201 |
| Spend required to qualify for partner promotional credit | 500 USD | Eligible new client accounts linked to a Partner | 2026-12-05 | F268, F468 |
| Spend window for new advertiser promotional credit | 60 days | New advertiser promotions, spend within the window | 2026-12-05 | F550–F558 |
| Suggested Demand Gen budget multiple of cost per goal | 15 times cost per goal | Demand Gen, when comparing with other platforms | 2026-12-05 | F559 |
| Suggested Demand Gen budget per ad group | 100 to 500 USD | Demand Gen, when comparing with other platforms | 2026-12-05 | F559 |
| Taiwan GUI arrival time after payment | 4 weeks | Taiwan GUI document after a payment | 2026-12-05 | F560 |
| Tax documentation request processing time | 10 to 14 days | W-9 or W-8BEN-E requests | 2026-12-05 | F561 |
| Test campaign average daily spend over past 7 days, maximum share of budget | 70% | Test campaigns, average daily spend over the past 7 days | 2026-12-05 | F562 |
| Test campaign budget headroom, minimum | 30% | Test campaigns, ideal headroom | 2026-12-05 | F562 |
| Test charge on one-time use card payments | 1 USD | Payments with a one-time use card; deducted from the payment | 2026-12-05 | F563, F564 |
| Test debit against one-time-use card limit, not charged | 1 USD | One-time-use card limit check | 2026-12-05 | F565 |
| Thai VAT ID length | 13 digits | Thailand customers, payments profile VAT ID | 2026-12-05 | F566 |
| Time at each Demand Gen ramp step, typical | 1 to 2 weeks | Video Action to Demand Gen ramp steps | 2026-12-05 | F277, F316 |
| Time for a payment to reach the account, range | 24 hours to a week | Payments, depending on method | 2026-12-05 | F567 |
| Time for revised or regenerated document to appear | 24 hours | Revised, regenerated or updated invoices and VCHASNO documents | 2026-12-05 | F568, F569 |
| Time to enter payment details in ASSIST checkout | 15 minutes | ASSIST payment checkout | 2026-12-05 | F570 |
| Time to pay after printing a registration card | 30 minutes | Lawson or Family Mart terminals | 2026-12-05 | F571 |
| Time to spend earned promotional credit | 60 days | Earned promotional credit after it is added to the account | 2026-12-05 | F572 |
| Time-bound event length, maximum | 1 year | Demand Gen and YouTube total budget campaigns | 2026-12-05 | F573 |
| Toss payment typical credit time | 3 business days | Toss (previously LGU+) payments | 2026-12-05 | F574 |
| Total budget flight length, recommended maximum | 90 days | Search, Standard Shopping and Performance Max campaigns with total budgets | 2026-12-05 | F575 |
| Total budget flight length, recommended maximum | one year | Demand Gen and YouTube campaigns with total budgets | 2026-12-05 | F576 |
| Total budget flight length, recommended minimum | 3 days | Search, Standard Shopping and Performance Max campaigns with total budgets | 2026-12-05 | F575 |
| Total budget flight length, recommended minimum | 7 days | Demand Gen and YouTube campaigns with total budgets | 2026-12-05 | F576 |
| Transactions page default history window | 3 months | Transactions page | 2026-12-05 | F577 |
| Transactions shown on proof of payment, days before and after | 5 days | Proof of payment, where possible | 2026-12-05 | F578, F579 |
| Transfer not showing, wait before raising with Google | 3 days | Delays section, money transfers, with proof of payment | 2026-12-05 | F580 |
| Turkey Regulatory Operating Cost, before 2027 | 4.5% | Ads served in Turkey, before January 1, 2027 | 2026-12-05 | F581 |
| Turkey Regulatory Operating Cost, from 2027 | 2.25% | Ads served in Turkey, from January 1, 2027 | 2026-12-05 | F581 |
| Typical bank money transfer time | 2 to 5 business days | Bank money transfers and prepayments, general | 2026-12-05 | F325, F582, F583 |
| Typical iDEAL credit time | 2 hours | iDEAL payments, sometimes longer | 2026-12-05 | F584 |
| Typical monthly invoicing payment terms | 30 days | Monthly invoicing accounts, after invoice is issued | 2026-12-05 | F585 |
| Typical prepayment time, especially bank transfers | 24 to 48 hours | Prepayments, especially bank transfers | 2026-12-05 | F582 |
| Typical Russian money transfer time | 2 to 3 business days | Russian money transfers | 2026-12-05 | F326 |
| Typical Ukrainian money transfer time | 5 business days | Ukrainian money transfers | 2026-12-05 | F327, F586, F587 |
| UK DST Fee | 2% | Ads served in the United Kingdom, from November 1, 2020 | 2026-12-05 | F588 |
| Ukraine Act of Acceptance download start | 5th day of the month | Ukraine electronic Act of Acceptance for previous accounting month | 2026-12-05 | F589 |
| Ukraine terms and conditions availability after account creation | 48 hours | Ukraine accounts, electronic terms and conditions | 2026-12-05 | F590 |
| VAT rate for tax status customers | 20% | Personal and Individual entrepreneur tax status customers | 2026-12-05 | F591 |
| VAT rate on every payment | 20% | Advertisers with Russian billing addresses, no exceptions | 2026-12-05 | F592 |
| VAT rate under the Shanghai VAT pilot | 6% | Google Advertising (Shanghai) clients, including clients not based in Shanghai | 2026-12-05 | F593 |
| Verification charge may take this long to show in transactions | 7 days | Verification charge | 2026-12-05 | F594 |
| Verification charge refund time | 30 days | Temporary verification charge or hold | 2026-12-05 | F595 |
| Verification time, challenge deposit or debit authorization | 3 to 5 days | Bank account verification | 2026-12-05 | F596, F597 |
| Video campaign group budget share to optimizable tCPM campaigns, minimum | 50% | Video campaign groups | 2026-12-05 | F598 |
| Video campaigns with sitelinks, billing | 1,000 | Video campaigns with sitelinks billed per 1,000 impressions | 2026-12-05 | F599, F600 |
| Video seconds watched before billing | 30 seconds | Video ads in Smart campaigns; full video if shorter, or charged on interaction | 2026-12-05 | F601 |
| Virtual account bank transfer processing time | 2 business days | Virtual account bank transfers, depends on bank | 2026-12-05 | F602 |
| Wait after mailing address change before duplicate hard copies | 24 hours | Duplicate hard copy requests | 2026-12-05 | F603 |
| Wait before a new CPF is available for validation | 3 to 5 days | New CPF entries, validation at Receita Federal | 2026-12-05 | F604 |
| Wait before BPAY troubleshooting | 3 business days | BPAY prepayment not credited | 2026-12-05 | F605 |
| Wait before contacting Google about a BPAY payment | 2 business days | BPAY payments not yet appeared | 2026-12-05 | F606 |
| Wait before contacting Google about a forgotten reference number | 10 days | Money transfers with a forgotten reference number | 2026-12-05 | F607 |
| Wait before contacting Google about a missing payment | 2 weeks | Money transfers and prepayments not showing in account | 2026-12-05 | F608–F611 |
| Wait before contacting Google about a money transfer | 2 weeks | Money transfers not yet appeared | 2026-12-05 | F612 |
| Wait before contacting Google about an iDEAL payment | 3 days | iDEAL payments not yet appeared | 2026-12-05 | F613 |
| Wait before contacting Google about unposted iDEAL payment | 3 days | iDEAL payments with proof of payment | 2026-12-05 | F614 |
| Wait before contacting Google about unposted NetBanking payment | 5 business days | NetBanking payment with proof of payment | 2026-12-05 | F615 |
| Wait before contacting Google about unposted PayPal payment | 24 hours | PayPal payments | 2026-12-05 | F616 |
| Wait before contacting Google about unposted UPI payment | 5 business days | UPI payment after details are verified | 2026-12-05 | F617 |
| Wait before requesting new documents after correction | 24 hours | Documents with errors, after account information is corrected first | 2026-12-05 | F618, F619 |
| Wait for promotional credit after spend requirement is met, maximum | 42 days | New advertiser promotional credits and ad credit processing | 2026-12-05 | F620–F625 |
| Waiting period in the promotional offer redemption step | 35 business days | Promotional offer redemption after account met offer requirements | 2026-12-05 | F626 |
| Yandex.Money payment processing time | 24 hours | Yandex.Money payments, after Yandex.Money sends an email | 2026-12-05 | F627 |
| YouTube Premium subscription price listed | 11.99 USD per month | YouTube Premium, FAQ comparison table | 2026-12-05 | F628 |
| YouTube TV subscription price listed | 72.99 USD per month | YouTube TV, FAQ comparison table | 2026-12-05 | F629 |

Sources: F128–F629, F3731

## Bidding and delivery

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| Actual value review window for bid targets | 30 days | Bid targets, App campaigns | 2026-12-05 | F630 |
| Ad group-level bid adjustment range | -90% to +900% | Bid adjustments for ad group-level targeting methods | 2026-12-05 | F631 |
| Ad schedule end hour, allowed range | 0 to 24 | Google Ads API (ad schedule) | 2026-12-18 | F3749 |
| Ad schedule start hour, allowed range | 0 to 23 | Google Ads API (ad schedule) | 2026-12-18 | F3749 |
| Advance booking window adjustment range, maximum | 330 days | Advance booking window bid adjustments | 2026-12-05 | F632 |
| Advance booking window adjustments, maximum count | 10 adjustments | Advance booking window bid adjustments | 2026-12-05 | F632 |
| App Target ROAS conversions in 30 days | 300 conversions in 30 days | App campaigns Target ROAS; alternative to 10 every day | 2026-12-05 | F633 |
| App Target ROAS conversions per day | 10 conversions every day | App campaigns Target ROAS; alternative to 300 in 30 days | 2026-12-05 | F633 |
| Audience bid adjustment range, hotel campaigns | -90% to +200% | Audience bid adjustments for hotel campaigns in Google Ads | 2026-12-05 | F634 |
| Automated promotion, maximum serving duration | 24 hours | Automated promotions, less than this duration | 2026-12-05 | F635 |
| Average monthly searches averaging period | 12 months | Keyword planner average monthly searches, all languages by default | 2026-12-05 | F636 |
| Avoid target CPI changes above this size | 20% | Target CPI changes, drastic changes | 2026-12-05 | F148 |
| Bid adjustment cap across campaign duration | 15% | Smart Bidding campaign bids across campaign duration; plus or minus | 2026-12-05 | F637 |
| Bid adjustment range, travel Search campaigns | -100% to +900% | Search campaigns for travel; CPC% and Enhanced CPC not available | 2026-12-05 | F638 |
| Bid adjustment that makes the bid zero | -100% | Hotel campaigns; advance booking window, check-in day, check-in date, length of stay and device fields | 2026-12-05 | F639–F641 |
| Bid and budget change step, gradual | 5 to 10% | Bids and budgets changed gradually, per week | 2026-12-05 | F642, F643 |
| Bid modifier range, API field bid_modifier | 0.1 to 10.0 | Google Ads API (ad group criterion, campaign criterion, ad group bid modifier) | 2026-12-18 | F3734, F3735, F3737 |
| Bid modifier value that opts out of a device type | 0 | Google Ads API (campaign criterion, ad group bid modifier) | 2026-12-18 | F3735, F3737 |
| Bid range statistics lookback | 30 days | Keyword planner bid range statistics | 2026-12-05 | F644 |
| Bid simulator lookback window | 7 days | Hotel bid simulator using hotel ad auction data | 2026-12-05 | F645 |
| Bidder adjustment time after target change | 1 to 2 conversion cycles | Target CPA and Target ROAS target changes, Smart Bidding | 2026-12-05 | F646–F649 |
| Bids per hotel across linked accounts, maximum | 100 bids | Hotel Ads campaigns only; across all Google Ads accounts linked to one Hotel Center account | 2026-12-05 | F650, F651 |
| Booked reservation inventory hold, dynamic-price campaigns | 72 hours | Reservation quotes for dynamic-price campaigns | 2026-12-05 | F652, F653 |
| Booked reservation inventory hold, fixed-rate campaigns | 14 days | Reservation quotes for fixed-rate campaigns | 2026-12-05 | F652, F653 |
| Campaign stabilization after significant changes | 1-2 weeks | Campaigns after budget, bidding, targeting or asset changes | 2026-12-05 | F654 |
| Combined bid adjustment values not allowed | +900% or -90% | Combined manual bid adjustments | 2026-12-05 | F640 |
| Combined bid adjustments, base bid raised up to | 10x times base bid | Several combined bid adjustments | 2026-12-05 | F655 |
| Commissions campaign conversions per week, recommended minimum | 10 conversions per week | Commissions campaigns | 2026-12-05 | F656 |
| Commissions campaign traffic-gathering period before evaluation, minimum | 7 days | Commissions campaigns | 2026-12-05 | F657 |
| Competitive trend monitoring window | 30 days | Competitive trends, rather than daily shifts | 2026-12-05 | F658 |
| Conversion cycles to wait before judging after bid or budget change | 1 to 2 conversion cycles | Campaigns after bid, budget or bidding strategy changes | 2026-12-05 | F659 |
| Conversion cycles to wait between changes, abnormal performance | 1 to 2 conversion cycles | Campaigns with abnormal performance, between adjustments | 2026-12-05 | F660 |
| Conversion value reporting wait before adopting Target ROAS | 1-2 conversion cycles | Search and Shopping campaigns that recently started or changed conversion value reporting | 2026-12-05 | F661, F662 |
| Conversions before adding a target to a new campaign | 15-30 conversions | New campaign on Maximize Conversions or Maximize Clicks without a target | 2026-12-05 | F663 |
| Conversions in 30 days to switch to Target ROAS | 15 conversions in 30 days | Switching to Target ROAS bidding. **Pages disagree**; this figure: Google page `10285843, 15099424` | 2026-12-05 | F664, F665 |
| Conversions in 30 days to switch to Target ROAS | 30 conversions in 30 days | Switching to Target ROAS bidding. **Pages disagree**; this figure: Google page `15995101` | 2026-12-05 | F666 |
| Conversions in previous 30 days, value bidding requirement | 30 conversions | Value bidding; conversions older than 30 days do not count | 2026-12-05 | F667, F668 |
| Conversions needed before a recommended target is calculated, minimum | 7 conversions | Campaigns; fewer than 7 conversions get no recommended target | 2026-12-05 | F669 |
| Conversions needed before tROAS and Maximize conversion value are available | 30 conversions | Target ROAS and Maximize conversion value strategies | 2026-12-05 | F670 |
| Conversions needed for ACe tCPA target, minimum | 100 conversions | ACe tCPA campaigns; target CPA set to drive more than this | 2026-12-05 | F671 |
| Conversions needed in last 30 days for pay for conversions | 100 conversions in last 30 days | Accounts using pay for conversions; more than this required | 2026-12-05 | F672 |
| Conversions per day below which to optimize a more frequent event | 10 conversions per day | Campaigns expecting fewer conversions | 2026-12-05 | F673 |
| Conversions per day for frequent bid changes | 100 conversions per day | Ad groups; frequent bid changes suggested above this | 2026-12-05 | F674 |
| Conversions per day for Maximize conversion value | 10 conversions per day | Maximize conversion value with enough budget for optimal results | 2026-12-05 | F675 |
| Conversions per week per commissions (per stay) campaign, recommended minimum | 10 conversions per week | Commissions (per stay) campaigns, for best performance | 2026-12-05 | F676 |
| Conversions per week per Target ROAS strategy, campaign level, recommended minimum | 50 conversions per week | Each Target ROAS bid strategy at campaign level | 2026-12-05 | F677 |
| Conversions reported before changing a target, minimum share | 100% | Target changes; performance cannot be assessed before this share is reported | 2026-12-05 | F678 |
| Cost-per-hour reservation run time, minimum | 60 minutes | Cost-per-hour (CPH) reservation campaigns | 2026-12-05 | F679 |
| CPA or ROAS target adjustment time when most clicks convert within 7 days | 7 days | Targets when most clicks convert within 7 days | 2026-12-05 | F680 |
| CTR threshold for reviewing or pausing keywords (below) | 1% | Keywords reviewed or filtered for low click-through rate | 2026-12-05 | F681, F682 |
| Daily budget as multiple of expected video CPA | 10 times expected video CPA | Maximize Conversions video campaigns | 2026-12-05 | F683 |
| Data window needed before Bid Simulator appears | 7 days | App campaigns, Bid Simulator | 2026-12-05 | F684 |
| Days after start before unservable reservation inventory is canceled | 4 days | Reservation campaigns not servable after start date | 2026-12-05 | F685, F686 |
| Days to run Target ROAS strategy before evaluating, minimum | 15 days | Target ROAS bid strategy | 2026-12-05 | F687 |
| Days without bid or creative changes after switching to value bidding | 14 days | Switching to value bidding | 2026-12-05 | F688 |
| Days without impressions before keyword is disabled | 90 days | Keywords | 2026-12-05 | F689 |
| Days without results before raising bid or switching strategy | 14 days | Display campaigns, first 14 days | 2026-12-05 | F690 |
| Default Demand Gen efficiency target, less restrictive than Search | 30% | Performance Planner default efficiency targets | 2026-12-05 | F691 |
| Demand Gen bid or budget change range | 15% | Demand Gen bid or budget changes, plus or minus | 2026-12-05 | F692, F693 |
| Demand Gen Target ROAS account-wide conversions | 100 conversions in past 35 days | Demand Gen Target ROAS alternative, across all Demand Gen campaigns in the account | 2026-12-05 | F694, F695 |
| Demand Gen Target ROAS conversions in past 7 days | 10 conversions in past 7 days | Demand Gen Target ROAS eligibility, alongside 50 in past 35 days | 2026-12-05 | F696, F697 |
| Demand Gen Target ROAS conversions with value in past 35 days | 50 conversions in past 35 days | Demand Gen Target ROAS eligibility, including the 10 in past 7 days | 2026-12-05 | F696, F697 |
| Demand Gen targets looser than Search or Performance Max benchmarks | 30% | Demand Gen targets compared with Search and Performance Max benchmarks | 2026-12-05 | F698 |
| Demand Gen tCPA or tROAS adjustment when there is no spend | 20 to 30% | Demand Gen campaigns with no spend: raise tCPA or lower tROAS | 2026-12-05 | F699 |
| Demographic bid adjustment range | -90 to +900% | Demographic adjustments for campaigns and ad groups in new Google Ads experience | 2026-12-05 | F700 |
| Device bid adjustment minimum | -100% | Device bid adjustments only; -100% excludes ads from that device, ignored if campaign device bid is -100% | 2026-12-05 | F701–F704 |
| Device bid adjustment of -100% allowed under Smart Bidding | -100% | Target Impression Share, Target ROAS, Maximize Conversions, Maximize Conversion Value; not Target CPA | 2026-12-05 | F705–F710 |
| Device bid adjustment range | -100 to +900% | Device bid adjustments at campaign or ad group level | 2026-12-05 | F711 |
| Device bid adjustment that works with commissions (per stay) | -100% | Commissions (per stay) campaigns; only device bid adjustments set to this work | 2026-12-05 | F712 |
| Device bid decrease that stops ads on that device | -100% | Device bid adjustments | 2026-12-05 | F713 |
| Display Target ROAS conversions with valid values in past 30 days | 15 conversions in past 30 days | Display campaigns Target ROAS, counted across all campaigns combined | 2026-12-05 | F714 |
| Enhanced CPC conversions per week, recommended minimum | 30 conversions per week | Campaigns using ECPC | 2026-12-05 | F715 |
| Estimated top of page bid display cap | 100 USD | Est. top of page and Est. first position bids in rare cases | 2026-12-05 | F716 |
| Evaluation window after convergence, conversion cycles | 2 conversion cycles | Smart Bidding changes; use the longer of this or 2 weeks | 2026-12-05 | F717 |
| Evaluation window after convergence, weeks | 2 weeks | Smart Bidding changes; use the longer of this or 2 conversion cycles | 2026-12-05 | F717 |
| Example platform minimum, cost per result bid | 1 USD | Cost per result bid strategy, example platform minimum | 2026-12-05 | F718 |
| Example platform minimum, multiple of goal | 5 times goal | Cost per result bid strategy, example platform minimum | 2026-12-05 | F718 |
| Expected conversion rate change for seasonality adjustments | 30% | Seasonality adjustments for changes within a window under 7 days | 2026-12-05 | F719 |
| Expected performance band around effective target | 15% | Bid strategies, assessed over 1-2 conversion cycles | 2026-12-05 | F720 |
| Expected traffic increase before target recommendation | 5% | Target recommendation for upcoming traffic | 2026-12-05 | F721 |
| Highest possible combined bid adjustment | 900% | Combined bid adjustments cannot raise a bid above this | 2026-12-05 | F722 |
| Historical data window used by bid simulator | 7 days | Bid simulator; does not predict future performance | 2026-12-05 | F723 |
| Historical ROAS benchmark lookback for Target ROAS | 30 days | Setting Target ROAS from 30-day historical ROAS | 2026-12-05 | F724 |
| Historical ROAS lookback when setting Target ROAS | 4 weeks | Setting Target ROAS from prior ROAS, excluding conversion delay | 2026-12-05 | F725–F727 |
| Historical window for setting a new Target ROAS | 4 weeks | Target ROAS; excludes conversion delay | 2026-12-05 | F728 |
| Hotel group level bids per account, maximum | 5 million bids | Single Google Ads account, hotel group level bids | 2026-12-05 | F729 |
| Hotel group level bids per ad group, maximum | 20,000 bids | Ad groups, hotel group level bids | 2026-12-05 | F730 |
| Hotel Target ROAS conversions per week | 50 conversions per week | Hotel campaigns Target ROAS, at campaign level | 2026-12-05 | F731 |
| Hotel Target ROAS, only allowed bid adjustment is device | -100% | Hotel ads with Target ROAS; other bid adjustments ignored | 2026-12-05 | F732 |
| Impression share level to consider expanding reach | 80% | Search campaigns; consider more keywords, audiences or Dynamic Search Ads when above this | 2026-12-05 | F733 |
| Inactivity window before automatic keyword pause | 13 months | Keywords with zero impressions in the past period | 2026-12-05 | F734 |
| Initial tROAS below historical average ROAS | 20% | Starting Target ROAS on a campaign | 2026-12-05 | F735 |
| Interaction (call) bid adjustment range | -90 to +900% | Call adjustments, campaigns in new Google Ads experience only | 2026-12-05 | F736 |
| Keep current strategy before switching to Target ROAS | 1 to 2 conversion cycles | Switching from Target CPA to Target ROAS | 2026-12-05 | F737, F738 |
| Lead time before promotion start for new campaigns | 48 hours | New campaigns set up for a Promotion Mode promotional period | 2026-12-05 | F739 |
| Learning status, maximum duration | 7 days | Campaigns after a configuration change; new portfolio bid strategy | 2026-12-05 | F740–F742 |
| Length of stay bid adjustment window, maximum | 30 days | Length of stay bid adjustments | 2026-12-05 | F743 |
| Length of stay bid adjustments, maximum count | 30 adjustments | Length of stay bid adjustments | 2026-12-05 | F743 |
| Location bid adjustment cannot be set to this value | -100% | Location bid adjustments; not used by listed Smart Bidding strategies | 2026-12-05 | F744 |
| Location bid adjustment range | -90 to +900% | Location bid adjustments, set at campaign level | 2026-12-05 | F745 |
| Lookback for advertiser comparison in component statuses | 90 days | Quality Score component statuses, advertisers in the same search | 2026-12-05 | F746 |
| Lookback for exact match impressions shown in Quality Score | 90 days | Broad match keywords showing a Quality Score with no impressions | 2026-12-05 | F747 |
| Lowest possible combined bid adjustment | -90% | Combined manual bid adjustments | 2026-12-05 | F748 |
| Lowest possible combined bid adjustment | -90% | Combined bid adjustments across all types | 2026-12-05 | F749 |
| Manual bid adjustment, maximum decrease | -90% | Manual bid adjustments | 2026-12-05 | F750 |
| Manual bid adjustment, maximum increase | 900% | Manual bid adjustments | 2026-12-05 | F750 |
| Manual bids per ad group, maximum | 20,000 bids | Item bids, keyword bids and bid adjustments in an ad group | 2026-12-05 | F751, F752 |
| Maximize Clicks period for new campaigns, recommended | 2-4 weeks | New campaigns, before switching to conversion-focused bidding | 2026-12-05 | F753 |
| Maximum ad schedules per campaign per day | 6 ad schedules | Ad scheduling in each campaign | 2026-12-18 | F754, F3749 |
| Maximum bid adjustment, Search campaigns for travel | +900% | Bid adjustments in Search campaigns for travel | 2026-12-05 | F755, F756 |
| Maximum bid change per adjustment | plus or minus 15% | Demand Gen campaigns, during migration and optimization | 2026-12-05 | F757, F758 |
| Maximum bid change per optimization step | 15% | Bid changes during optimization, general. **Pages disagree**; this figure: Google page `14693848, 16797388` | 2026-12-05 | F642, F643 |
| Maximum bid change per optimization step | 20% | Bid changes during optimization, general. **Pages disagree**; this figure: Google page `10276704` | 2026-12-05 | F759 |
| Maximum campaigns in one seasonality event | 2,000 campaigns | Seasonality adjustment events; use campaign type selection to include more | 2026-12-05 | F760 |
| Maximum conversion delay for pay for conversions | 7 days | Pay for conversions eligibility | 2026-12-05 | F761, F762 |
| Maximum manual bids per ad group in travel Search | 20,000 manual bids per ad group | Search campaigns for travel; counts item, keyword and adjustment bids | 2026-12-05 | F763 |
| Maximum ROAS target increase for abnormal performance | 30% | Campaigns with abnormal spend or performance; raise then monitor | 2026-12-05 | F764 |
| Maximum seasonal period length for seasonality adjustments | 14 days | Seasonality adjustments in Smart Bidding. **Pages disagree**; this figure: Google page `9352512` | 2026-12-05 | F765 |
| Maximum seasonal period length for seasonality adjustments | 7 days | Seasonality adjustments in Smart Bidding. **Pages disagree**; this figure: Google page `6167148` | 2026-12-05 | F766 |
| Maximum total flight length of an active promotion | 14 days | Promotion Mode during an active promotion; start date locked, end date can change | 2026-12-05 | F767 |
| Maximum words per keyword | 10 words | Keywords | 2026-12-18 | F768, F3738 |
| Minimum bid adjustment, Search campaigns for travel | -100% | Bid adjustments in Search campaigns for travel | 2026-12-05 | F755 |
| Minimum budget change needed before a re-quote | 0.01 USD | Reservation campaigns needing re-quote; a material change | 2026-12-05 | F769 |
| Minimum campaign run length, Target frequency | 7 days | Target frequency campaigns | 2026-12-05 | F770 |
| Minimum conversion value above which conversions count toward Target ROAS | 0 | Target ROAS eligibility; only conversions with value above this count | 2026-12-05 | F771 |
| Minimum impressions before bid simulation estimates | 100 impressions | Hotel groups using bid simulation | 2026-12-05 | F772 |
| Minimum interval between significant budget or target changes | 1 to 2 weeks | Significant budget or target changes | 2026-12-05 | F773 |
| Minimum wait between bid changes | a week | Demand Gen campaigns when optimizing | 2026-12-05 | F758 |
| Mobile phone bid decrease to show ads only on desktop | 100% | Devices view, mobile phones bid adjustment | 2026-12-05 | F774 |
| Multiplier to estimate iOS tCPI from Android tCPI | 1.5 to 2 times Android tCPI | Starting target CPI estimate for iOS | 2026-12-05 | F775 |
| New placement exclusion effect time | 12 hours | Placement exclusions (typically take effect) | 2026-12-05 | F776 |
| Non-skippable in-stream length eligible for YouTube TV, tCPM | 15 seconds | YouTube TV ads using a tCPM bidding strategy | 2026-12-05 | F777 |
| Optimization time at budget above 15 times target CPA | 7 to 8 days | Campaigns with budget above 15 times target CPA | 2026-12-05 | F778 |
| Optimization time at budget of 10 to 15 times target CPA | 2 weeks | Campaigns with budget of 10 to 15 times target CPA | 2026-12-05 | F779 |
| Optimization time at budget of 5 to 10 times target CPA | 3 weeks | Campaigns with budget of 5 to 10 times target CPA | 2026-12-05 | F780 |
| Pay for conversions CPA warning threshold | 200 USD | Pay for conversions campaigns; CPA above this shows a warning, and Target CPA must be below it | 2026-12-05 | F781, F782 |
| Percent CPC bid fraction, valid range | From 0 up to but not including 1 | Google Ads API (ad group, percent_cpc_bid_micros) | 2026-12-18 | F3733 |
| Promotion Mode Target ROAS tolerance range | 5 to 90% | Promotion Mode Target ROAS tolerance | 2026-12-05 | F783 |
| Promotion start and end date span allowed | 3 to 14 days | Promotion Mode promotional events | 2026-12-05 | F784, F785 |
| Purchase conversions window for new customer acquisition goal | 30 days | Non-retail advertisers; or an existing customer user list instead | 2026-12-05 | F786 |
| Quality Score filter can show keywords below | 3 score | Keyword Quality Score filter | 2026-12-05 | F787 |
| Quality Score generally considered good, minimum | 5 score | Keywords | 2026-12-05 | F788 |
| Quality Score scale | 1 to 10 scale | Quality Score for keywords and ads | 2026-12-05 | F789–F792 |
| Quality Score scale, lowest to highest | 1 to 10 | Keyword Quality Score shown in the account | 2026-12-05 | F793–F795 |
| Reaction time at 500 conversions, as few as | 6 hours | Smart Bidding at 500 conversions | 2026-12-05 | F48, F49 |
| Reaction time with fewer than 30 conversions, maximum | 2 weeks | Smart Bidding with fewer than 30 conversions | 2026-12-05 | F50 |
| Recommended bid increase when creative assets are paused | 20% | Campaigns where creative assets must be paused | 2026-12-05 | F796 |
| Recommended conversions per month for Target CPA | 50 conversions per month | Campaigns using Target CPA | 2026-12-05 | F797 |
| Recommended flight length, Target frequency | 2-4 weeks | Target frequency campaigns; flights of this length work best | 2026-12-05 | F770 |
| Recommended maximum daily target CPI increase | 20% | Target CPI changes, per day | 2026-12-05 | F798 |
| Recommended minimum budget multiple of target CPA | 15 times target CPA | Target CPA campaigns | 2026-12-05 | F799 |
| Recommended minimum flight length | 2 weeks | College Sports Lineup campaigns, due to spiky live sports pacing | 2026-12-05 | F800 |
| Recommended target distance from historical performance | 15% | Target CPA and Target ROAS within 15% of actual historical performance | 2026-12-05 | F801 |
| Recommended weekly frequency target | 3 times per week | Video campaign groups | 2026-12-05 | F802 |
| Remarketing list bid adjustment range for Search | -90 to +900% | Remarketing-list adjustments for Search ads, at campaign or ad group level | 2026-12-05 | F803 |
| Report values before setting target ROAS, minimum | 4 weeks | Setting Target ROAS: 4 weeks or 3 conversion cycles, whichever is longer | 2026-12-05 | F804 |
| Reservation campaign run time, minimum | 24 hours | Reservation campaigns except Cost-per-hour | 2026-12-05 | F679 |
| ROAS reference period when switching to tROAS | 30 days | Demand Gen switching to tROAS | 2026-12-05 | F805 |
| Search and Shopping Target ROAS conversions | 15 conversions in past 30 days | Search and Shopping Target ROAS, at conversion tracking level | 2026-12-05 | F806 |
| Search CTR generally considered good, minimum | 1% | Search Network keywords | 2026-12-05 | F807 |
| Seasonality adjustment event length, maximum | 14 days | Seasonality adjustments for ad groups | 2026-12-05 | F808 |
| Seasonality adjustment event length, short events | 1-7 days | Seasonality adjustments in Smart Bidding, for short events | 2026-12-05 | F809–F811 |
| Seasonality adjustment lead time before promotion, minimum | 2 business days | Seasonality adjustments for ad groups | 2026-12-05 | F812 |
| Seasonality adjustment threshold, event length | 7 days | Seasonality adjustments for short events (less than this length) | 2026-12-05 | F813 |
| Seasonality adjustment threshold, expected conversion rate change | 30% | Seasonality adjustments for short events (more than this change) | 2026-12-05 | F813 |
| Share of conversions required within 7 days of click | 90% | Pay for conversions eligibility | 2026-12-05 | F761 |
| Share of voice during reserved hours | 100% | CPH Masthead, sold only through a Google Representative | 2026-12-05 | F814 |
| Smart Bidding adaptation time after conversion behavior change | 1 to 2 conversion cycles | Smart Bidding after a significant change in conversion behavior | 2026-12-05 | F815–F817 |
| Smart Bidding adjustment window after a target change | 1 to 2 conversion cycles | Smart Bidding target changes | 2026-12-05 | F818–F820 |
| Starting max CPC bid tip when unsure | 1 USD | Advertisers starting with max CPC bids when unsure | 2026-12-05 | F821 |
| Starting ROAS tolerance when enabling Smart Bidding Exploration | 10% | Smart Bidding Exploration, first setting | 2026-12-05 | F822 |
| Suggested keyword filter, average position above | 8 average position | Keywords not on the first page | 2026-12-05 | F823 |
| Suggested starting customer value, loyalty members | 1.25 to 1.75 times a regular customer | Loyalty program members | 2026-12-05 | F824 |
| Suggested starting customer value, New Customer Value | 2 times a regular customer | New Customer Value | 2026-12-05 | F825 |
| Suggested starting max. CPC bid when unsure | 1 USD | Max. CPC bids when the advertiser is unsure what to start with | 2026-12-05 | F826 |
| Target adjustment band versus historical averages | 15 to 20% | Target changes compared with historical averages | 2026-12-05 | F827 |
| Target CPA bid change increment | 10 to 15% | Target CPA bid changes when overspending or underspending target | 2026-12-05 | F828, F829 |
| Target CPA overlap period when moving to Target ROAS | 1 to 2 conversion cycles | Moving from Target CPA to Target ROAS | 2026-12-05 | F830 |
| Target CPA raise when bid strategy is limited | 10 to 20% | Campaigns limited by restrictive Target CPA; or lower Target ROAS | 2026-12-05 | F831 |
| Target CPA to Target ROAS migration history needed | 3 to 4 weeks | Migrating from Target CPA to Target ROAS | 2026-12-05 | F832 |
| Target CPI premium for targeted install campaign, minimum | 20% | Targeted App campaigns versus an All users campaign | 2026-12-05 | F833, F834 |
| Target frequency monthly target range | 4-12 | Target frequency monthly target. **Similar rows give different figures**; this figure: Google page `10510238, 12400225` | 2026-12-05 | F835, F836 |
| Target frequency weekly target range | 2-7 | Target frequency weekly target. **Similar rows give different figures**; this figure: Google page `10510238, 12400225` | 2026-12-05 | F835, F836 |
| Target frequency window after first impression | 7 days | Target frequency remaining impressions | 2026-12-05 | F837 |
| Target ROAS change step | 30% | Target ROAS changes; wait 1 to 2 conversion cycles between changes | 2026-12-05 | F838 |
| Target ROAS set below last 30-day ROAS when switching | 20% | Demand Gen switching to tROAS | 2026-12-05 | F805 |
| Target ROAS tolerance range, Smart Bidding Exploration | 5% to 30% | Smart Bidding Exploration | 2026-12-05 | F839 |
| Targeting-method bid adjustment range (topics, placements) | -90 to +900% | Topics and placements adjustments at campaign or ad group level | 2026-12-05 | F840 |
| Time for bid, budget or targeting changes to apply on Display | 12–24 hours | Display Network campaigns: bid, budget and targeting changes | 2026-12-05 | F841 |
| Top of page bid high range percentile | 80 percentile | Keyword planner top of page bid range | 2026-12-05 | F842 |
| Top of page bid low range percentile | 20 percentile | Keyword planner top of page bid range | 2026-12-05 | F843 |
| Travel bid adjustment range in Search | -100 to +900% | Search campaigns for travel | 2026-12-05 | F844 |
| Travel Target ROAS conversions in past 7 days | 50 conversions in past 7 days | Travel campaigns Target ROAS, at campaign level | 2026-12-05 | F845 |
| tROAS gradual bid change step | 10% | tROAS campaigns, after learning, in plus or minus steps | 2026-12-05 | F846 |
| Unique conversion values needed for Target ROAS recommendation | 2 unique conversion values | Target ROAS recommendation | 2026-12-05 | F847 |
| Video action Target ROAS conversions | 30 conversions in past 30 days | Video action campaigns Target ROAS | 2026-12-05 | F848 |
| Wait after account settings change before requesting quote, minimum | 5 minutes | New or re-quoted reservation campaigns | 2026-12-05 | F849 |
| Wait before assessing performance after target change | 1 to 2 conversion cycles | Target changes; Bid Strategy Report and experiment evaluation | 2026-12-05 | F850–F853 |
| Wait between bid changes | a week | Bid changes during optimization | 2026-12-05 | F759 |
| Wait between booking overlapping reservation campaigns, minimum | 5 minutes | Reservation campaigns with overlapping inventory | 2026-12-05 | F854 |
| Wait for conversion values after adopting Target ROAS | 6 weeks | Campaigns adopting Target ROAS, values received at a similar rate | 2026-12-05 | F855 |
| Weekly frequency target range, video campaign groups | 2 to 7 times per week | Video campaign groups, frequency-target option | 2026-12-05 | F856 |
| Weeks to run value bidding campaign before judging data, minimum | 3 weeks | Value bidding campaigns | 2026-12-05 | F857 |

Sources: F48–F50, F148, F630–F857, F3733–F3735, F3737, F3738, F3749

## Audiences and targeting

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| Account age for Zapier Customer Match approval, minimum | 90 days | Zapier as a Customer Match upload partner | 2026-12-05 | F858 |
| Account history needed for Customer Match targeting settings | 90 days | Targeting, manual bid adjustments and Exclusions with Customer Match | 2026-12-05 | F859, F860 |
| Account-level negative keywords, maximum | 1,000 negative keywords | Account-level negative keyword list. **Similar rows give different figures**; this figure: Google page `2453983, 7102995` | 2026-12-05 | F861, F862 |
| Account-level negative keywords, maximum | 1,000 keywords | Account-level negative keywords. **Similar rows give different figures**; this figure: Google page `13607727` | 2026-12-05 | F863 |
| Account-level placement exclusions, maximum | 65,000 placement exclusions | Accounts; separate from list, campaign and ad group exclusions | 2026-12-05 | F864 |
| Active Google spend window to qualify for insights access | 12 months | Managed advertisers, sales-supported agency partners and Influencer Marketing Agencies | 2026-12-05 | F865 |
| Active members in audience segment for new-customer bidding, minimum | 1,000 active members | Bidding for new customers, in at least one network | 2026-12-05 | F866 |
| Active members needed for lifecycle goal lists, minimum | 100 active members | Customer lists for lifecycle goals, in at least one network | 2026-12-05 | F867 |
| Active members needed for new customer acquisition, minimum | 1,000 active members | New customer acquisition bidding option; in at least one network; smaller lists may hurt success | 2026-12-05 | F868, F869 |
| Active users needed before an audience segment or list runs ads | 100 users | Google Ads audience segments (more than 100) and audience lists (fewer may need time) | 2026-12-05 | F870, F871 |
| Active users needed before list data insights show | 1,000 active users | Customer lists; active users in previous 30 days | 2026-12-05 | F872 |
| Active users needed for customer lists uploaded after date | 100 users | Customer lists uploaded or refreshed after February 1, 2024 | 2026-12-05 | F873 |
| Active users needed in attached Customer Match list for panel check | 100 active users | Budget panel check on attached Customer Match lists | 2026-12-05 | F874 |
| Active visitors or users needed before a list serves ads | 100 users | Remarketing lists and data segments on Google Display Network, active in last 30 days | 2026-12-05 | F875, F876 |
| Active weeks before judging new campaigns, optimized targeting | 2 weeks | New campaigns with optimized targeting; either this or 50 conversions | 2026-12-05 | F877 |
| Activity lookback window for data segment and customer list eligibility | 30 days | Search or Display data segments, and customer lists | 2026-12-05 | F878, F879 |
| Ad group targeting items per account, maximum | 5 million targeting items | Accounts; keywords, placements and audience lists | 2026-12-05 | F880 |
| Ad length below which TrueView lists get no users | 11 seconds | TrueView-based audience lists; bumper, non-skippable and in-stream ads under this length | 2026-12-05 | F881 |
| Address line length in location template, maximum | 80 characters | Address line 1 and address line 2 in location template | 2026-12-05 | F882, F883 |
| Audience data default lookback, refreshed weekly | 30 days | Audience data in Insights; default unless another date range is selected | 2026-12-05 | F884, F885 |
| Audience list size for experiments, recommended minimum | 10,000 users | Custom experiments with cookie-based split, and AMP experiments | 2026-12-05 | F886, F887 |
| Audience lists selectable for a lifecycle goal, maximum | 100 audience lists | Lifecycle goals | 2026-12-05 | F888 |
| Audience size population time for new or updated lists | 24 to 72 hours | New or updated audience lists, including Lookalike Segments | 2026-12-05 | F889 |
| Audience source population check time | 48 hours | Audience sources from tags that do not populate | 2026-12-05 | F890 |
| Balanced Lookalike share of users in target location, default | 5% | Balanced Lookalike segment | 2026-12-05 | F891, F892 |
| Brand lists per account, maximum | 10,000 brand lists | Accounts | 2026-12-05 | F893 |
| Brand lists per campaign, maximum | 10 brand lists | Each campaign | 2026-12-05 | F894 |
| Brands per brand list, maximum | 5,000 brands | Each brand list | 2026-12-05 | F895 |
| Broad Lookalike share of users in target location | 10% | Broad Lookalike segment | 2026-12-05 | F896, F897 |
| Bulk location exclusions added at one time, maximum | 1,000 location exclusions | Bulk location exclusion | 2026-12-05 | F898 |
| Campaigns one negative keyword list can apply to at once, earlier | 200 campaigns | Negative keyword lists, before the increase (historical) | 2026-12-05 | F899 |
| Campaigns one negative keyword list can apply to at once, maximum | 1,000 campaigns | Negative keyword lists, current limit | 2026-12-05 | F899 |
| Campaigns per plan when combining lineups and audiences, recommended | 2 campaigns | Reach Planner plans combining lineups and audiences | 2026-12-05 | F900 |
| Campaigns using a list that blocks its removal, minimum | 1 campaign | Negative keyword list in use cannot be removed | 2026-12-05 | F901 |
| Column header length, maximum | 256 characters | Data upload column headers; must start with a letter or underscore | 2026-12-05 | F902 |
| Connected data sources needed for optimized segment, minimum | 1 data source | Google Ads optimized segment | 2026-12-05 | F903 |
| Content keyword exclusions, account level maximum | 1,000 keywords | Account level content keyword exclusions | 2026-12-05 | F904 |
| Content keywords that can be excluded | 1,000 content keywords | Content exclusions | 2026-12-05 | F905 |
| Conversions before judging new campaigns, optimized targeting | 50 conversions | New campaigns with optimized targeting; either this or 2 weeks active | 2026-12-05 | F877 |
| Cookies needed before a visitor segment is used for Search ads | 1,000 cookies | Website-visitor or app-user segments for Search ads | 2026-12-05 | F906 |
| Country code length, ISO standard | 2 letters | Customer list uploads, country field; 3-letter codes accepted for plain text | 2026-12-05 | F907 |
| Country-level exclusions, maximum | 122 country exclusions | Campaigns targeting all countries and territories, from March 31, 2024 | 2026-12-05 | F908 |
| Crawl frequency for pages with consistent clicks | 2 to 3 days | Dynamic Search Ads pages | 2026-12-05 | F909 |
| Creator band boundary, Macro | 100K–1M subscribers | YouTube creator grouping in Insights | 2026-12-05 | F910 |
| Creator band boundary, Mega | 1M+ subscribers | YouTube creator grouping in Insights | 2026-12-05 | F910 |
| Creator band boundary, Micro | 10K–100K subscribers | YouTube creator grouping in Insights | 2026-12-05 | F910 |
| Creator band boundary, Nano | under 10K subscribers | YouTube creator grouping in Insights | 2026-12-05 | F910 |
| Custom segment search keywords, recommended | 10 to 15 keywords | Custom segments | 2026-12-05 | F911 |
| Customer list age, minimum | 10 days | Customer lists in Reach Planner forecasts | 2026-12-05 | F912 |
| Customer list history for autodetection, maximum | 540 days | Google autodetection of customer audience lists from campaign activity and tracked purchases | 2026-12-05 | F913, F914 |
| Customer list membership duration, maximum | 540 days | Customer lists when created | 2026-12-18 | F915, F3741 |
| Customer list membership lifespan, minimum | 30 days | Customer lists in Reach Planner forecasts | 2026-12-05 | F916 |
| Customer list upload processing time, maximum | 48 hours | Customer Match uploads | 2026-12-05 | F917 |
| Customer list users, maximum per list | 700,000 users | Customer lists in Reach Planner forecasts, display or video | 2026-12-05 | F918 |
| Customer list users, minimum per list | 10,000 users | Customer lists in Reach Planner forecasts, display or video | 2026-12-05 | F918 |
| Customer Match file matching time, maximum | 48 hours | Customer Match file matching | 2026-12-05 | F919 |
| Customer Match list maximum membership duration | 540 days | Customer Match lists | 2026-12-05 | F920, F921 |
| Customer Match list membership lifetime | 540 days | Customer Match list membership | 2026-12-05 | F922 |
| Customer Match loyalty list size, typical minimum | 100 users | Customer Match lists for loyalty members (more than this) | 2026-12-05 | F923 |
| Customer Match membership maximum duration | 540 days | Customer Match lists; memberships older than this are no longer eligible | 2026-12-05 | F924–F928 |
| Customer Match upload file encoding | UTF-8 | Customer Match CSV upload | 2026-12-05 | F929 |
| Customer Match upload file format | .csv | Customer Match uploads | 2026-12-05 | F930 |
| Customer Match upload file size, maximum | 5 GB | Customer Match uploads | 2026-12-05 | F930 |
| Customer Match upload processing time, maximum | 48 hours | Customer Match list uploads, including manually uploaded files | 2026-12-05 | F931–F933 |
| Data segment list membership, maximum | 540 days | Data segment lists in general | 2026-12-05 | F934 |
| Data sources to connect for Google Ads optimized segment, minimum | 1 data source | Google Ads optimized segment | 2026-12-05 | F935 |
| Days since Customer Match list update before refresh recommendation | 90 days | Customer Match lists used by ads | 2026-12-05 | F936 |
| Days unused before a segment is set to Closed | 540 days | Segments not used in targeting | 2026-12-05 | F937 |
| Days without push notifications for re-engage audience | 7 days | Re-engage unnotified users objective | 2026-12-05 | F938 |
| Declining query category lookback | 3 months | Insights Finder Declining query category | 2026-12-05 | F939 |
| Default activity window, all-app-users segment | 30 days | All-app-users segment | 2026-12-05 | F940 |
| Default audience baseline minimum age | 18 years | Default audience baseline, online adult population; anyone over 18 | 2026-12-05 | F941 |
| Default date range for Discover YouTube | 30 days | Discover YouTube global controls, Last 30 days default | 2026-12-05 | F942 |
| Default membership duration for data segments | 30 days | Data segments on Google Search or Display Network | 2026-12-05 | F943, F944 |
| Default window for Any Action in app user segments | 30 days | App user segments | 2026-12-05 | F945 |
| Default window for included action in user lists | 30 days | User lists for users who took one action but not another | 2026-12-05 | F946 |
| Delay before failed seed list stops targeting | 3 days | Lookalike segments | 2026-12-05 | F947 |
| Dynamic Ad Targets per account, maximum | 25,000 Dynamic Ad Targets | Dynamic Search Ads; the limit does not apply to values listed in page feeds | 2026-12-05 | F948, F949 |
| Dynamic Search Ad targets per account, maximum | 25,000 targets | Accounts using Dynamic Search Ads | 2026-12-05 | F950 |
| Dynamic Search Ads new page crawl time | a day | New pages added to a page feed | 2026-12-05 | F951 |
| Dynamic Search Ads recrawl interval, maximum | 21 days | Pages in a page feed | 2026-12-05 | F951 |
| Dynamic Search Ads website coverage column delay | 72 hours | New Dynamic ad group, Website coverage column | 2026-12-05 | F952 |
| Error message timing when tag sends no data | 24 hours | Google Ads tag audience sources | 2026-12-05 | F953 |
| Exclusions per placement exclusion list in manager accounts, maximum | 250,000 exclusions | Manager account lists (different scope from the 65,000 shared-list cap) | 2026-12-05 | F954 |
| Exclusions per placement exclusion list, maximum | 250,000 exclusions | Each client account, including manager accounts. **One page gives two figures** (`6372658`) | 2026-12-05 | F955 |
| Exclusions per placement exclusion list, maximum | 65,000 exclusions | Each client account, including manager accounts. **One page gives two figures** (`6372658`) | 2026-12-05 | F956 |
| Former minimum seed list size for Lookalike segment, no longer applies | 100 users | Lookalike segment creation; the rule no longer applies | 2026-12-05 | F957 |
| Former reach slider similarity thresholds, no longer applies | 2.5, 5, 10% | Old reach slider in ad groups; replaced by the new setting | 2026-12-05 | F958 |
| Gmail users needed before seed list audience insights show | 1,000 Gmail users | Customer Match seed lists | 2026-12-05 | F959 |
| Hash algorithm for pre-hashed Customer Match data | SHA-256 | Customer Match data pre-hashed before upload (hex SHA256) | 2026-12-05 | F960–F962 |
| Hash format for customer data files | SHA-256 | Customer Match pre-hashed data and plain-text files hashed before upload | 2026-12-05 | F963, F964 |
| Inactive user threshold for customer list cleanup | 30 days | Users inactive 30 or more days in customer lists | 2026-12-05 | F965 |
| Inactivity before removal from Google-provided segments | 18 months | Google-provided segments; user inactive for more than this | 2026-12-05 | F966 |
| Individual location targets per campaign, maximum | 10,000 location targets | Each campaign; individual location targets | 2026-12-05 | F967 |
| Initial list size pull from channel activity | 30 days | Initial list size from last 30 days of channel activity | 2026-12-05 | F968 |
| Insights date range, earliest start for seasonality | 11 months | Insights Finder and Discover YouTube date ranges | 2026-12-05 | F969, F970 |
| IP address digits replaced by asterisk to exclude a block | 3 digits | IP address exclusions | 2026-12-05 | F971 |
| IP addresses excluded per campaign, maximum | 500 IP addresses | Campaigns | 2026-12-18 | F972, F3736 |
| IPv4 address octets, required count | 4 octets | IPv4 addresses, written x.x.x.x | 2026-12-05 | F973 |
| IPv4 octet value range | 0 to 255 | IPv4 addresses | 2026-12-05 | F974 |
| IPv6 address segments, required count | 8 segments | IPv6 addresses, separated by colons | 2026-12-05 | F975 |
| IPv6 segment value range | 0000 to FFFF | IPv6 addresses; digits 0-9 and letters A-F | 2026-12-05 | F976 |
| Keyword auto-pause age, created more than this many months ago | 13 months | Positive keywords with zero impressions in the past 13 months | 2026-12-05 | F977 |
| Keyword Planner forecast data window | 7 to 10 days | Keyword Planner forecasts, refreshed daily | 2026-12-05 | F978 |
| Keywords needed in Keyword Planner before organizing or submitting | 25 keywords | Keyword Planner keyword ideas and saved keyword plans | 2026-12-05 | F979, F980 |
| Keywords per negative keyword impact prediction run, maximum | 10 keywords | Negative keyword impact prediction, for now | 2026-12-05 | F981 |
| Keywords per negative keyword list, maximum | 5,000 keywords | Each negative keyword list | 2026-12-05 | F982 |
| Large page feed crawl time, maximum | 10 days | Large Dynamic Search Ads page feeds | 2026-12-05 | F983 |
| Lead time before ads serve for Lookalike segment, recommended | 2-3 days | Campaign and Lookalike segment creation | 2026-12-05 | F984 |
| Lifetime spend for Customer Match targeting setting | 50,000 USD | Customer Match targeting setting and manual bid adjustments for Customer Match audiences | 2026-12-05 | F859, F860, F985–F987 |
| Location targets added at once in bulk, maximum | 1,000 locations | Bulk location targeting; repeat in batches for more | 2026-12-05 | F988, F989 |
| Location targets per campaign, maximum | 10,500 location targets | Each campaign; includes up to 10,000 individual and 500 proximity targets | 2026-12-05 | F967 |
| Look-back for monthly audience data | 11 months | Audience data viewed by month | 2026-12-05 | F990 |
| Look-back for pre-filling a new app user list | 30 days | New app user list; may be pre-filled with prior interactions or start empty | 2026-12-05 | F991 |
| Look-back window for Search audience data | 3 years | Search audience data | 2026-12-05 | F992 |
| Lookalike segment population time | 72 hours | Newly created Lookalike segments, whether or not targeted in a campaign | 2026-12-05 | F993 |
| Lookalike segment refresh interval | 1-2 days | Lookalike segments, based on available customer data | 2026-12-05 | F994 |
| Lookback for app re-engagement audience objectives | 540 days | Re-engage all users, lapsed purchasers and non-purchasers objectives | 2026-12-05 | F995–F997 |
| Lookback for pre-filled app audience, engaged users | 30 days | New app audience pre-fill; people must be included by checking the option to auto-populate | 2026-12-05 | F998–F1000 |
| Matched people in combined seed lists, must exceed | 100 people | Lookalike segment seed lists, active matched people | 2026-12-05 | F1001, F1002 |
| Matched unique users needed before match rates show | 100 matched unique users | API uploads only | 2026-12-05 | F1003 |
| Matched users needed for older customer lists | 1,000 users | Customer lists uploaded before February 1, 2024 | 2026-12-05 | F1004 |
| Maximum activity window, all-app-users segment | 540 days | All-app-users segment | 2026-12-05 | F940 |
| Maximum characters per Keyword Planner keyword | 80 characters | Keywords entered in Keyword Planner | 2026-12-05 | F1005 |
| Maximum data segments shown at a time in Audience segments table | 50 segments | Audience segments table | 2026-12-05 | F1006 |
| Maximum exclusions per shared placement exclusion list | 65,000 exclusions | Shared placement exclusion lists (per list, not per account) | 2026-12-05 | F1007 |
| Maximum membership duration for data segments | 540 days | Data segments on Google Search or Display Network | 2026-12-05 | F943, F944 |
| Maximum placement exclusions per campaign | 10,000 placement exclusions | Campaigns with placement exclusions | 2026-12-05 | F1008 |
| Maximum segments combined in an AND relationship | 5 segments | Audience segments selected in an AND relationship | 2026-12-05 | F1009 |
| Maximum time a browser stays in an interest group | 30 days | Protected Audience API interest groups | 2026-12-05 | F1010 |
| Maximum time for dynamic brand segment status to sync | 6 hours | Dynamic brand segments pending in creator studio after approval | 2026-12-05 | F1011 |
| Maximum window for Any Action in app user segments | 540 days | App user segments | 2026-12-05 | F945 |
| Maximum window for included action in user lists | 540 days | User lists for users who took one action but not another | 2026-12-05 | F946 |
| Maximum words per Keyword Planner keyword | 10 words | Keywords entered in Keyword Planner | 2026-12-05 | F1005 |
| Members added or updated for list to stay eligible for auto-inclusion | 100 members added or updated within 540 days | Auto-inclusion of untargeted Customer Match lists | 2026-12-05 | F1012 |
| Members added or updated to stay eligible, minimum | 100 members | Customer Match lists within last 540 days | 2026-12-05 | F1013 |
| Membership duration for duplicate and Firebase audience segments | 7 days | Audience segments created during GA4 migration | 2026-12-05 | F1014 |
| Minimum account history for mobile device ID targeting | 90 days | Customer Match mobile device ID targeting | 2026-12-05 | F1015 |
| Minimum active eligible users for audience lists (more than) | 1,000 users | Audience lists | 2026-12-05 | F1016 |
| Minimum active members for a targetable segment | 1,000 active members | Search or YouTube segments, typical minimum | 2026-12-05 | F1017 |
| Minimum active members for a targetable segment | 100 active members | Display segments, typical minimum | 2026-12-05 | F1017 |
| Minimum active users in a YouTube data segment | 100 users | YouTube data segment, open status; needed before use in campaigns | 2026-12-05 | F1018, F1019 |
| Minimum active users in last 30 days for Display data segment | 100 users | Google Display Network data segments | 2026-12-05 | F1020 |
| Minimum active visitors or users for data segments and customer lists | 100 users | Search or Display data segments; customer lists uploaded or refreshed after Feb 1, 2024 | 2026-12-05 | F878, F879, F1021 |
| Minimum age for ads targeted only to children | 13 years | Ads targeted only to children under 13 or applicable age; personalized ads | 2026-12-05 | F1022, F1023 |
| Minimum age for personalized ads and teen-only targeting | 18 years | Personalized advertising including predefined audiences; ads targeted only to teens | 2026-12-05 | F1024, F1025 |
| Minimum age of people whose data can be uploaded | 13 years | Customer data uploads; no data of under-13 users or child-directed sources | 2026-12-05 | F1026, F1027 |
| Minimum Customer Match update frequency | once a day | Customer Match user lists, at least once a day | 2026-12-05 | F1028 |
| Minimum lifetime spend for mobile device ID targeting | 50,000 USD | Customer Match mobile device ID targeting | 2026-12-05 | F1015 |
| Minimum matched users for customer lists uploaded before the cutoff | 1,000 users | Customer lists uploaded before February 1, 2024 | 2026-12-05 | F1029 |
| Minimum members for a caller segment to get audience insights | 1,000 members | Caller segments in audience insights | 2026-12-05 | F1030 |
| Minimum members for a combined segment to be served (must exceed) | 1,000 members | Combined audience segments | 2026-12-05 | F1031 |
| Minimum radius for radius targeting | 1 km | Radius targeting around a location | 2026-12-05 | F1032 |
| Minimum user records per Customer Match upload file | 100 user records | Customer Match upload file | 2026-12-05 | F1033 |
| Minimum users for a segment to appear in Audience insights | 100 users | Segments shown in Audience insights | 2026-12-05 | F1034 |
| Minimum users for list eligibility | 100 users | Customer Match memberships updated in the last 540 days; customer lists uploaded or refreshed on or after 1 February 2024 | 2026-12-05 | F928, F1035 |
| Minimum users in last 7 days for eligibility, under consideration | 50 users | Chrome is considering this; not yet a confirmed setting | 2026-12-05 | F1036 |
| Minimum video ad length for remarketing list additions | 11 seconds | Video ads adding people to remarketing lists | 2026-12-05 | F1037 |
| Minimum video length to build remarketing lists and use YouTube Analytics | 12 seconds | Video ads | 2026-12-05 | F1038 |
| Mobile Device ID list activity window | 30 days | Mobile Device ID lists, users active on Google networks | 2026-12-05 | F1039 |
| Mobile Device ID list upload time before timeout | 24 hours | Saved Mobile Device ID lists; over 24 hours means the upload timed out | 2026-12-05 | F1040, F1041 |
| Monitoring period after flipping campaigns to GA4 | one | Campaigns moved to GA4, before flipping audience segments | 2026-12-05 | F1042 |
| Monthly audience snapshot finalization day | 14th to 15th | Monthly Audience snapshots; Creator and Search insights may appear earlier | 2026-12-05 | F1043 |
| Narrow Lookalike share of users in target location | 2.5% | Narrow Lookalike segment | 2026-12-05 | F1044, F1045 |
| Negative keyword lists per account, maximum | 20 lists | Google Ads account, subject to change per Google | 2026-12-05 | F1046, F1047 |
| Negative keyword word limit before October 2019 | 10 words | Historical rule before October 2019 | 2026-12-05 | F1048 |
| Negative keywords considered for Display and Video, maximum | 1,000 negative keywords | Display and Video ads, account-level negative keywords | 2026-12-05 | F1049–F1051 |
| Negative keywords per campaign, maximum | 1,000 negative keywords | Display Network and Video campaigns only; the general campaign limit is a separate row. **Similar rows give different figures**; this figure: Google page `6372658` | 2026-12-05 | F1052 |
| Negative keywords per campaign, maximum | 10,000 negative keywords | Campaigns generally; the Display and Video limit is a separate row. **Similar rows give different figures**; this figure: Google page `6372658` | 2026-12-05 | F1053 |
| Negative keywords per campaign-level list, maximum | 5,000 negative keywords | Campaign-level negative keyword lists | 2026-12-05 | F1046, F1047 |
| NFL lineup age buckets, minimum | 2 age buckets | NFL lineup campaigns | 2026-12-05 | F1054 |
| NFL lineup campaign length, minimum | 2 weeks | NFL lineup campaigns | 2026-12-05 | F1055 |
| NFL lineup US states, minimum | 5 states | NFL lineup campaigns, US | 2026-12-05 | F1056 |
| No-purchase period to count as a new customer | 540 days | New customer auto-detection | 2026-12-05 | F1057 |
| Operations per offline user data job, recommended maximum | 1,000,000 operations | OfflineUserDataJob (Google Ads API) | 2026-12-17 | F1058 |
| Operations per synchronous user data upload request, maximum | 10 operations | UserDataService.UploadUserData (Google Ads API) | 2026-12-17 | F1059 |
| Performance Max campaign-level negative keywords at first launch | 100 negative keywords | Performance Max campaigns at first launch (historical, before the later increase) | 2026-12-05 | F1060 |
| Performance Max campaign-level negative keywords, maximum | 10,000 negative keywords | Performance Max campaigns | 2026-12-05 | F1061, F1062 |
| Phone number format for customer data | E.164 | Customer Match phone numbers | 2026-12-05 | F964 |
| Phone number format for Customer Match | E.164 | Customer Match phone numbers, when pre-hashed or normalized | 2026-12-05 | F1063 |
| Placement exclusion lists per account, maximum | 20 lists | Each client account, including manager accounts | 2026-12-05 | F956 |
| Placement exclusion lists per client account, maximum | 20 lists | Client accounts | 2026-12-05 | F1064 |
| Placement exclusion lists per client account, maximum | 5 lists | Each client account, including manager accounts | 2026-12-05 | F955 |
| Placement exclusion lists per manager account, maximum | 3 lists | Manager accounts; each list can hold up to 250,000 exclusions | 2026-12-05 | F954, F1065 |
| Placement exclusions entered at one time, maximum | 20,000 exclusions | Placement exclusion entry in Display campaigns | 2026-12-05 | F1066 |
| Placement exclusions per account, maximum | 65,000 exclusions | Whole account (different scope from per-list cap) | 2026-12-05 | F1066 |
| Placement exclusions per ad group, total maximum | 128,000 placement exclusions | Each ad group; counts account, list, campaign and ad group exclusions together | 2026-12-05 | F1067 |
| Placement exclusions, maximum | 65,000 placements | YouTube, Display, Google Video Partner and Search Partner Network inventory | 2026-12-05 | F1068 |
| Placements added at one time in the Google Ads UI, maximum | 5,000 placements | Google Ads web interface, per addition | 2026-12-05 | F1069 |
| Placements added at one time through the API, maximum | 20,000 placements | Google Ads API, per addition | 2026-12-05 | F1070 |
| Policy compliant account history for Customer Match targeting setting | 90 days | Customer Match targeting setting and manual bid adjustments for Customer Match audiences | 2026-12-05 | F985–F987 |
| Population estimate reporting window | 30 days | Reach Planner YouTube, TV and digital population estimates | 2026-12-05 | F1071–F1073 |
| Postal code portion usable for Canada targeting | 3 letters | Ad targeting in Canada using postal codes (FSA) | 2026-12-05 | F1074 |
| Proximity location targets per campaign, maximum | 500 location targets | Each campaign; proximity location targets | 2026-12-05 | F967 |
| Radius target minimum around a location | 1 km | Radius targets | 2026-12-05 | F1075 |
| Re-engagement inactivity window, Adjust setup | 0 days | Adjust re-engagement setup | 2026-12-05 | F1076 |
| Re-engagement inactivity window, best practice | 0 days | Branch re-engagement setup | 2026-12-05 | F1077 |
| Re-engagement keywords, top performing, recommended | 10-15 keywords | Re-engaging people already searching; top performing Google keywords | 2026-12-05 | F1078 |
| Reach Planner minimum age for age targeting | 18 years | Reach Planner age targeting; minors and 13-17 not supported | 2026-12-05 | F1079–F1081 |
| Recent-activity window for re-engage objectives | 7 days | Re-engage lapsed purchasers and lapsed users: no app open in past 7 days | 2026-12-05 | F995, F1082 |
| Recommended audience list refresh interval | 540 days | Audience lists, to maintain optimal performance | 2026-12-05 | F1083 |
| Recommended Customer Match update interval | 4 hours | Customer Match user lists | 2026-12-05 | F1028 |
| Recommended keyword length | 2 to 3 words | Keywords, best results | 2026-12-05 | F1084 |
| Recommended keyword list size, tightly themed | 20 to 30 terms | Keyword lists for Search ad groups | 2026-12-05 | F1085 |
| Recommended keywords for Creator search | 1 to 3 keywords | Creator search for best results | 2026-12-05 | F1086 |
| Recommended keywords per ad group | 5 to 20 keywords | Keyword ad groups, recommended range (Search keyword guidance). **Pages disagree**; this figure: Google page `2453986, 2549129` | 2026-12-05 | F1087, F1088 |
| Recommended keywords per ad group | 5 to 50 keywords | Keyword ad groups, recommended range (Search keyword guidance). **Pages disagree**; this figure: Google page `2769374` | 2026-12-05 | F1089 |
| Recommended minimum audience list size | 100 users | Audience lists, so ads keep serving | 2026-12-05 | F1090 |
| Recommended minimum negative keywords per ad group | 3 negative keywords | Search ad groups | 2026-12-05 | F1091 |
| Remarketing key match rate threshold | 30% | Data Manager remarketing signals; below this signals a setup problem | 2026-12-05 | F1092 |
| Remarketing list active users in last 30 days (more than) | 100 users | Remarketing lists, for best coverage | 2026-12-05 | F1093 |
| Remarketing list active-visitor lookback window | 30 days | Remarketing lists: active visitors in the last period | 2026-12-05 | F1094 |
| Remarketing list minimum active visitors, ads will not show below | 100 active visitors | Remarketing lists; lists under 100 active users may need time to grow | 2026-12-05 | F1094, F1095 |
| Remarketing list new users in last 2 days, recommended minimum | 1 user | Remarketing lists, for best coverage | 2026-12-05 | F1093 |
| Rising query category lookback | 6 months | Insights Finder Rising query category | 2026-12-05 | F1096 |
| Rows pre-checked for errors before upload | 100 rows | Customer Match CSV upload; rows after the first 100 are not pre-checked | 2026-12-05 | F1097, F1098 |
| Screen size for Computers device category, minimum | 7 inches | Computers device category, screens larger than this diagonal | 2026-12-05 | F1099 |
| Search audience data refresh timing | 1 to 2 weeks | Search audience data refreshed into the following month | 2026-12-05 | F1100 |
| Search data monthly refresh timing | 1-2 weeks | Search data, typically into the next month | 2026-12-05 | F1101 |
| Search Insights volume lookback | 3 years | Search Insights trends; search data refreshed monthly | 2026-12-05 | F1101, F1102 |
| Search phrase word count where negative keywords stop working | 16 words | Search phrases; negative keyword after the 16th word stops working | 2026-12-05 | F1103, F1104 |
| Search segment size counting window | 30 days | Search segment size counts people who searched on Google | 2026-12-05 | F1105 |
| Search terms from highest converting keywords | 10 to 15 keywords | Custom segments | 2026-12-05 | F1106 |
| Search themes per asset group or campaign, maximum | 50 search themes | Search themes, Performance Max asset groups | 2026-12-05 | F1107–F1110 |
| Seed lists per Lookalike segment, maximum | 10 seed lists | Lookalike segments | 2026-12-05 | F1111, F1112 |
| Segment comparison date range, recommended | 7 days | Comparing segments in Audience manager | 2026-12-05 | F1113 |
| Shared segment propagation time to linked sub accounts, maximum | 48 hours | Shared segments in linked sub accounts | 2026-12-05 | F1114 |
| Shopify audience lists imported at once, maximum | 25 audience lists | Shopify audience list imports; more go in a later batch | 2026-12-05 | F1115 |
| Shorts views needed to qualify for Shorts ads remarketing, minimum | 10 seconds | Shorts ads remarketing | 2026-12-05 | F1116 |
| Spend needed for Creator search and Management tabs | 1,000 USD | Demand Gen or YouTube spend over the previous year; spend over this amount | 2026-12-05 | F1117 |
| Spend needed for YouTube Insights access | 10,000 USD | Google Ads accounts, spend in last 3 months (rolling 90 days) | 2026-12-05 | F1118 |
| Store sales list rule conversion dates look-back, maximum | 180 days | Store sales list rules | 2026-12-05 | F1119 |
| Suggested keywords for custom segments based on search keywords | 10-15 keywords | Custom segments built from search keywords | 2026-12-05 | F1120 |
| Target Frequency monthly target range | 4–8 times per month | Target Frequency campaigns. **Similar rows give different figures**; this figure: Google page `9427120, 9946293` | 2026-12-05 | F1121, F1122 |
| Target Frequency weekly target range | 2–4 times per week | Target Frequency campaigns. **Similar rows give different figures**; this figure: Google page `9427120, 9946293` | 2026-12-05 | F1121, F1122 |
| Targeting items per ad group, maximum | 20,000 targeting items | Each ad group | 2026-12-05 | F1123 |
| Term exclusions per campaign, maximum | 25 exclusions | Campaigns; term exclusions are not case sensitive | 2026-12-05 | F1124, F1125 |
| Time before new data segment reports impressions, maximum | 24 hours | Newly created data segments or custom combinations | 2026-12-05 | F1126 |
| Time for a new audience list to fully populate | 48 to 72 hours | Newly created audience lists in Google Ads | 2026-12-05 | F1127 |
| Time for categories to appear after a new website | 48 hours | Dynamic Search Ads, new website categories in the account | 2026-12-05 | F1128 |
| Time for categories to populate after dynamic ad group setup | 24 hours | Dynamic ad groups after set up | 2026-12-05 | F1129 |
| Time for ML to integrate new audience signals, maximum | 2 weeks | New audience signals; stated generally and for App campaigns for installs | 2026-12-05 | F1130, F1131 |
| Time for new placement exclusion list to appear | 10 minutes | New placement exclusion lists in Display campaigns | 2026-12-05 | F1132 |
| Time for new website DSA targets to start serving | 24 hours | Dynamic Search Ads targets on a new website | 2026-12-05 | F1133 |
| Time for specific webpage targeting to take effect | 24 hours | Dynamic Search Ads specific webpage targeting | 2026-12-05 | F1134 |
| Top converting search terms in custom segment | 10-15 search terms | Custom segment combined with a Lookalike segment | 2026-12-05 | F1135, F1136 |
| Top topics the Topics proposal picks from | 5 topics | Topics signals; one topic per epoch chosen from the user's top topics | 2026-12-05 | F1137 |
| Trending creators growth window | 30 days | Trending creators highlights | 2026-12-05 | F1138 |
| Trending Insights refresh frequency | twice per week | Trending Insights | 2026-12-05 | F1139 |
| Trending Insights rolling data window | 30 days | Trending Insights | 2026-12-05 | F1139 |
| Unpaused keyword re-pause, no impressions for | 3 months | Keywords that were unpaused | 2026-12-05 | F1140 |
| URL changes take effect, maximum | 24 hours | Adding URLs, moving URLs, or configuring new Dynamic Search Ads ad groups | 2026-12-05 | F1141 |
| US postal code format | 5-digit plus 4-digit extension digits | Customer list uploads, US postal codes; extension optional | 2026-12-05 | F1142 |
| User identifiers per offline user data job operations request, maximum | 100,000 identifiers | AddOfflineUserDataJobOperationsRequest (Google Ads API) | 2026-12-17 | F1143 |
| User identifiers per synchronous user data upload request, maximum | 100 identifiers | UserDataService.UploadUserData (Google Ads API) | 2026-12-17 | F1059 |
| User identifiers per UserData object, maximum | 20 identifiers | Customer Match uploads (Google Ads API) | 2026-12-17 | F1144 |
| User list membership life span, allowed range | 0 to 540 days | Google Ads API (user list); ignored for logical and rule-based user lists | 2026-12-18 | F3741 |
| Users in a data segment needed before ads are shown, minimum | 100 users | Data segments; ads show only to segments with more than this many users | 2026-12-05 | F1145 |
| Video ad sequence frequency cap period, changed | 30 days | Video ad sequences after the cap is changed | 2026-12-05 | F1146 |
| Video ad sequence frequency cap, default | 1 sequence per person | Video ad sequences, default 7-day period | 2026-12-05 | F1147 |
| Video ad sequencing steps | 2 to 5 steps | Video ad sequencing for frequency building | 2026-12-05 | F1148 |
| Wait before checking exclusions after adding them | 24 hours | Dynamic Search Ads exclusions | 2026-12-05 | F1149 |
| Wait before checking membership changes after adjustments | 7 days | Audience membership after changes to reduce discrepancies | 2026-12-05 | F1150 |
| Wait before evaluating optimized targeting, existing campaigns | 2 weeks | Existing campaigns with optimized targeting | 2026-12-05 | F1151 |
| Wait for new segments to populate before comparing | 7 days | Segments created during GA4 migration | 2026-12-05 | F1152 |
| Website changes appear in Dynamic Search Ads, typical | 7 to 10 days | Dynamic Search Ads, when the web index updates | 2026-12-05 | F1153 |
| Website visitor segment pre-fill look-back | 30 days | Website visitor segments pre-filled with previous 30 days visitors, including global site tag matches | 2026-12-05 | F1154, F1155 |
| YouTube channels or videos needed in a placement selection, minimum | 10 channels or videos | Display or video campaigns: YouTube channel or video placements; campaign cannot save below this | 2026-12-05 | F1156–F1158 |
| YouTube TV channel exclusions, maximum | 10 channels | Google Ads campaigns | 2026-12-05 | F1159 |
| YouTube TV channels excludable at account level, maximum | 10 channels | YouTube TV channel exclusions at account level (Google Ads auction campaigns) | 2026-12-05 | F1160, F1161 |
| YouTube TV channels or networks per buy, opt-out maximum | 10 channels | Auction and reservation buys, opt-out at channel ID level | 2026-12-05 | F1162 |
| YouTube TV programs excludable at advertiser level, maximum | 200 programs | YouTube TV programs or TV shows, advertiser level | 2026-12-05 | F1163 |
| YouTube views data historical lookback, maximum | 3 years | YouTube topic-level and views data insights; refreshed monthly | 2026-12-05 | F1164, F1165 |
| YouTube-user data segment membership duration, maximum | 540 days | YouTube-user data segment | 2026-12-05 | F1166 |
| YouTube-user segment membership with 30-day setting, maximum stay | 30 days | YouTube-user data segment with 30-day membership duration | 2026-12-05 | F1167 |

Sources: F858–F1167, F3736, F3741

## Creative, formats and text

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| 15-second non-skippable reach ad length | 15 seconds | Non-skippable reach campaigns with bumper or 15-second ads | 2026-12-05 | F1168, F1169 |
| 1:1 logo, minimum size | 128 x 128 pixels | Square 1:1 logos, asset spec page, Search business information, Responsive display | 2026-12-05 | F1170–F1172 |
| 1:1 logo, recommended count | 1 | Responsive display square logos, not required | 2026-12-05 | F1171 |
| 1:1 logo, recommended size | 1200 x 1200 pixels | Square 1:1 logos, asset spec page and Search business information | 2026-12-05 | F1170–F1172 |
| 1:1 logos, number allowed | 1 to 5 | Square 1:1 logos, asset spec page and responsive display | 2026-12-18 | F1171, F1172, F3768 |
| 30-second non-skippable ad availability | 30 seconds | YouTube TV and Living Room only | 2026-12-05 | F1173 |
| 30-second non-skippable reach ad length | 30 seconds | Non-skippable reach campaigns; 6-second and 15-second mix in beta | 2026-12-05 | F1168 |
| 30-second YouTube TV ad allowed length range | 29 to 31 seconds | 30-second YouTube TV ads | 2026-12-05 | F1174 |
| 3D model file size, maximum | 15 MB | Merchant Center 3D model files | 2026-12-17 | F1175, F1176 |
| 3D model texture resolution, maximum | 2K | 3D models in Merchant Center; 4K not supported | 2026-12-05 | F1177 |
| 4:1 logo, maximum file size | 5,120 KB | Horizontal 4:1 logos, asset spec page | 2026-12-18 | F1172, F1178, F3770 |
| 4:1 logo, minimum size | 512 x 128 pixels | Horizontal 4:1 logos, asset spec page | 2026-12-18 | F1178, F1179, F3770 |
| 4:1 logo, recommended size | 1200 x 300 pixels | Horizontal 4:1 logos, optional, asset spec page | 2026-12-18 | F1178, F1179, F3770 |
| 4:1 logos, number allowed | 5 | Horizontal 4:1 logos, asset spec page. **Similar rows give different figures**; this figure: Google Ads Help page; the Google Ads API asset requirements page gives up to 20 landscape (4:1) logos per asset group, see the Google Ads API row | 2026-12-18 | F1179, F3770 |
| 60-second non-skippable ad availability | 60 seconds | YouTube TV only | 2026-12-05 | F1180 |
| Accepted embedded font formats | .dfont, .eot, .otf, .tte, .ttf, .woff, .woff2 | HTML5 assets; non-Google fonts in other formats cause disapproval | 2026-12-05 | F1181 |
| Accepted HTML5 bundle file types | .CSS, .GIF, .HTML, .JPEG, .JS, .PNG and .SVG | HTML5 assets in App campaigns | 2026-12-05 | F1182 |
| Accepted image formats | .jpg or .png | Performance Max image assets | 2026-12-05 | F1183 |
| Accepted image formats for uploaded display ads | GIF, JPG and PNG | Uploaded display ads | 2026-12-05 | F1184 |
| Accepted in-feed aspect ratios | 4:3 (SD horizontal), 9:16 (vertical), 2:3 (SD vertical) | In-feed video ads | 2026-12-05 | F1185 |
| Accepted in-feed video file formats | WMV, AVI, MOV, FLV, MPEG-1, MP4, MPEGPS, 3GPP, WebM, DNxHR, ProRes, CineForm, HEVC | In-feed video ads | 2026-12-05 | F1186 |
| Accepted length for target frequency non-skippable in-stream ads | 7 to 20 seconds | Target frequency non-skippable in-stream ads, horizontal only | 2026-12-05 | F1187 |
| Accepted minimum video resolution | 1280x720 horizontal, 720x1280 vertical, 480x480 square pixels | Video ads on YouTube | 2026-12-05 | F1188 |
| Accepted mobile phone image ad sizes for third-party serving | 320 x 50, 300 x 250, 336 x 280 pixels | Third-party mobile phone image ads; 336 x 280 is Interstitial | 2026-12-05 | F1189 |
| Accepted standard definition video aspect ratios | 4:3 horizontal, 2:3 vertical | Standard definition video ads on YouTube | 2026-12-05 | F1190 |
| Accepted tablet image ad sizes for third-party serving | 300 x 250, 728 x 90, 468 x 60, 336 x 280 pixels | Third-party tablet image ads; 336 x 280 is Interstitial | 2026-12-05 | F1191 |
| Accepted vertical image aspect ratios | 4:5 or 9:16 | Vertical image for image ads | 2026-12-05 | F1192 |
| Accepted video file formats | MPEG-1, MP4, MPEGPS, 3GPP, WebM, DNxHR, ProRes, CineForm, HEVC, WMV, AVI, MOV, FLV | Video assets for non-skippable in-stream ads | 2026-12-05 | F1193 |
| Accepted video file formats | WMV, AVI, MOV, FLV, MPEG-1, MP4, MPEGPS, 3GPP, WebM, DNxHR, ProRes, CineForm, HEVC (h265) | Video ads; MPG is the recommended format | 2026-12-05 | F1194 |
| Accepted video length for 15-second non-skippable ads | 7 to 15 seconds | Standard non-skippable in-stream ads | 2026-12-05 | F1195–F1197 |
| Accepted video length for 30-second non-skippable CTV ads | 16 to 30 seconds | 30-second non-skippable CTV ads on Connected TV | 2026-12-05 | F1195, F1197–F1199 |
| Accepted video length, other campaign types | 10 to 60 seconds | Campaign types other than Video Reach | 2026-12-05 | F1200 |
| Accepted video length, Video Reach campaigns | 6 to 60 seconds | Video Reach campaigns | 2026-12-05 | F1200 |
| Account active period for own prompts, minimum | 30 days | Own prompts for generated images; account must have run ads | 2026-12-05 | F1201 |
| Account age needed for dynamic image assets (more than) | 60 days | Dynamic image assets | 2026-12-05 | F1202, F1203 |
| Account running ads before own-prompt image generation, minimum | 30 days | Manually prompted and own-prompt AI image generation | 2026-12-05 | F1204, F1205 |
| Account-level sitelinks, recommended minimum | 4 | Account-level sitelinks relevant to all campaigns | 2026-12-05 | F1206 |
| Active sitelinks, minimum | 4 sitelinks | Ads with sitelinks | 2026-12-05 | F1207 |
| Activity window for active assets in cross-campaign report | 30 days | Cross-campaign asset report, assets with impressions | 2026-12-05 | F1208 |
| Ad customizer attributes per responsive search ad, maximum | 40 attributes | Responsive search ads | 2026-12-05 | F1209 |
| Ad group-level assets per account, maximum | 250,000 assets | Accounts | 2026-12-05 | F1210 |
| Ad group-level assets per campaign, maximum | 10,000 assets | Campaigns | 2026-12-05 | F1211 |
| Ad inventory types recommended to select | 3 inventory types | Multi-format ads (in-stream, In-Feed and Shorts) | 2026-12-05 | F1212 |
| Ad inventory types that must be selected, minimum | 1 inventory type | Multi-format ads | 2026-12-05 | F1212 |
| Ad lengths in auction-based Video reach campaigns | 30, or a mix of 6, 15 and 30 seconds | Auction-based Video reach campaigns | 2026-12-05 | F1213 |
| Ad name, maximum length | 255 characters | YouTube Pause ads | 2026-12-05 | F1214 |
| Ad schedules per callout, promotion or call asset, maximum in total | 42 | Google Ads API (callout, promotion and call assets) | 2026-12-18 | F3746, F3747, F3748 |
| Ad schedules per callout, promotion or call asset, maximum per day | 6 | Google Ads API (callout, promotion and call assets) | 2026-12-18 | F3746, F3747, F3748 |
| Ad text lines shown on desktop and TV before cut-off | 2 lines | Ad text on desktop and TV | 2026-12-05 | F1215 |
| Ad text lines shown on mobile before cut-off | 1 line | Ad text on mobile | 2026-12-05 | F1215 |
| Ads per RSA count recommended | 2 | Search campaigns, responsive search ads per campaign | 2026-12-05 | F1216 |
| Ads per Smart campaign, maximum | 3 ads | Smart campaigns; more ads need a new campaign | 2026-12-05 | F1217, F1218 |
| Allowed characters in HTML5 ZIP file names | letters, numbers, periods, hyphens and underscores | HTML5 ad ZIP file names | 2026-12-05 | F1219 |
| Allowed file types in HTML5 ad ZIP | HTML5 ads must be a ZIP containing HTML and optionally CSS, JS, GIF, PNG, JPG, JPEG or SVG | HTML5 ads; HTML required, others optional | 2026-12-05 | F1220 |
| Allowed file types inside HTML5 ad ZIP | .CSS, .JS, .HTML, .GIF, .PNG, .JPEG or .SVG | Every file in an HTML5 ad ZIP | 2026-12-05 | F1221 |
| Allowed video aspect ratios | 16:9 horizontal, 9:16 vertical, 1:1 square | YouTube video assets | 2026-12-05 | F1222 |
| Animated clips generated per enhanced image, maximum | 2 | Image-to-Animation tool | 2026-12-05 | F1223 |
| Animated clips saved to an asset group per session, maximum | 5 | Image-to-Animation tool | 2026-12-05 | F1224 |
| Animated GIF ad length, maximum | 30 seconds | Animated GIF ads; must stop animating after this | 2026-12-05 | F1225 |
| Animated GIF frame rate, must run slower than | 5 frames per second | Animated GIF ads | 2026-12-05 | F1226 |
| Animated product feed ad, description maximum length | 90 characters | Animated product feed image ads, up to 5 per ad | 2026-12-05 | F1227 |
| Animated product feed ad, headline maximum length | 40 characters | Animated product feed image ads | 2026-12-05 | F1228 |
| Animated product feed ad, product in stock minimum | 1 | Product feed ads | 2026-12-05 | F1229 |
| Animated product feed ads, headlines allowed maximum | 5 | Animated product feed image ads | 2026-12-05 | F1230 |
| Animated product feed images, number allowed | 20 | Animated product feed image ads | 2026-12-05 | F1231 |
| Animated product feed video, minimum length | 5 seconds | Animated product feed video ads | 2026-12-05 | F1232 |
| Animated product feed videos, number allowed | 1 to 5 | Animated product feed video ads | 2026-12-05 | F1232 |
| App campaign description, recommended count | 5 | App campaigns | 2026-12-05 | F1233 |
| App campaign descriptions, number allowed | 1 to 5 | App campaigns | 2026-12-05 | F1233 |
| App campaign headline, maximum length | 30 characters | App campaigns | 2026-12-05 | F1234 |
| App campaign headlines, number allowed | 1 to 5 | App campaigns | 2026-12-05 | F1234 |
| App campaign headlines, recommended count | 5 | App campaigns | 2026-12-05 | F1234 |
| App campaign horizontal 1.91:1 image, minimum size | 600 x 314 pixels | App campaign horizontal 1.91:1 images | 2026-12-05 | F1235 |
| App campaign horizontal 1.91:1 image, recommended size | 1200 x 628 pixels | App campaign horizontal 1.91:1 images | 2026-12-05 | F1235 |
| App campaign images, number allowed | 20 | App campaign images, all orientations | 2026-12-05 | F1235–F1237 |
| App campaign square image, minimum size | 200 x 200 pixels | App campaign square images | 2026-12-05 | F1237 |
| App campaign square image, recommended size | 1200 x 1200 pixels | App campaign square images | 2026-12-05 | F1237 |
| App campaign vertical 4:5 image, minimum size | 320 x 400 pixels | App campaign vertical 4:5 images | 2026-12-05 | F1236 |
| App campaign vertical 4:5 image, recommended size | 1200 x 1500 pixels | App campaign vertical 4:5 images | 2026-12-05 | F1236 |
| App campaign videos, number allowed | 20 | App campaign square and horizontal videos | 2026-12-05 | F1238, F1239 |
| Asset Studio prompt, product image inputs maximum | 5 | Asset Studio prompts | 2026-12-05 | F1240 |
| Asset turnaround time requirement, short YouTube TV periods | 48 hours | YouTube TV campaigns with short advertising periods | 2026-12-05 | F1241 |
| Asset types per ad, recommended minimum | 4 asset types | Responsive ads | 2026-12-05 | F1242 |
| Assets per asset group before experiment error | 15 assets | Asset group experiments; above this can cause an experiment creation error | 2026-12-05 | F1243 |
| Audio-only file formats not accepted | MP3, WAV, PCM | Video reach ads and YouTube video ads | 2026-12-05 | F1244–F1246 |
| Best practice video length for awareness | 15 to 20 seconds | In-feed video ads for awareness | 2026-12-05 | F1247 |
| Best practice video length for consideration | 2 to 3 minutes | In-feed video ads for consideration | 2026-12-05 | F1247 |
| Black Friday occasion date range | Oct 15 to Dec 15 | Occasion-specific promotion assets | 2026-12-05 | F1248 |
| Blank rows required in customizer spreadsheet template | 8 to 12 rows | Customizer spreadsheet template, columns A to C | 2026-12-05 | F1249 |
| Blank space in responsive display image, maximum | 80% | Responsive display ad images | 2026-12-05 | F1250 |
| Boxing Day occasion date range | Dec 15 to Jan 15 | Occasion-specific promotion assets | 2026-12-05 | F1251 |
| Brand guideline images, maximum | 5 images | Brand guidelines, logos | 2026-12-05 | F1252 |
| Brand guidelines, logos per campaign maximum | 1-5 | Brand guidelines, uploaded once per campaign | 2026-12-05 | F1253, F1254 |
| Brand logo must show within first seconds of video | 5 seconds | Video ads, brand logo attribute | 2026-12-05 | F1255 |
| Bumper ad length | 5 to 6 seconds | Bumper ads, cannot be skipped. **Similar rows give different figures**; this figure: Google page `2616016` | 2026-12-05 | F1256 |
| Bumper ad length | 6 seconds | Bumper ads, which cannot be skipped. **Similar rows give different figures**; this figure: Google page `2375497` | 2026-12-05 | F1257, F1258 |
| Bumper ad length, maximum | 6 seconds | Bumper ads (not skippable) | 2026-12-05 | F1259, F1260 |
| Bumper ad length, maximum | 6 seconds | Bumper ads in Google Ads video campaigns, including YouTube TV tCPM and efficient reach | 2026-12-05 | F777, F1187, F1195, F1197, F1261–F1264 |
| Bumper ad length, minimum | 5 seconds | Bumper ads | 2026-12-05 | F1265, F1266 |
| Bumper ad, length limit | 7 seconds | Bumper ads, under this length | 2026-12-05 | F1267 |
| Bumper ad, recommended length | 6 seconds | Video reach bumper ads | 2026-12-05 | F1265, F1266, F1268, F1269 |
| Business data spreadsheet size, maximum | 50 MB | .xlsx and .xls business data files | 2026-12-05 | F1270 |
| Business data spreadsheet size, maximum | 500 MB | .csv and .tsv business data files | 2026-12-05 | F1270 |
| Business data supported encodings | UTF-8, UTF-16, UTF-32 | Business data uploads | 2026-12-05 | F1271 |
| Business data upload size, .csv and .tsv files, maximum | 500 MB | Business data uploads | 2026-12-05 | F1272 |
| Business data upload size, other file types, maximum | 50 MB | Business data uploads | 2026-12-05 | F1272 |
| Business logos per Performance Max campaign, maximum | 5 business logos | Performance Max campaigns, campaign level | 2026-12-05 | F1273 |
| Business name length, maximum | 25 characters | Business name in text assets | 2026-12-18 | F1274–F1276, F3768 |
| Business name length, maximum | 25 characters | Business name in the ad spec table | 2026-12-05 | F1277 |
| Business name, maximum characters | 25 characters | Business name in ads; must be prominently displayed on the landing page | 2026-12-05 | F1278, F1279 |
| Business name, maximum length | 25 characters | Demand Gen, Search, single image, animated product feed and Connected TV ads; also: Search business information | 2026-12-05 | F1280–F1285 |
| Business name, required count | 1 | Demand Gen, Search, single image, animated product feed and Connected TV ads | 2026-12-05 | F1280–F1284 |
| Business names per Performance Max campaign | one | Performance Max campaigns, brand guidelines | 2026-12-05 | F1286 |
| Business names per Performance Max campaign, maximum | 1 business name | Performance Max campaigns, campaign level | 2026-12-05 | F1273 |
| Business Profile business name length, maximum | 80 characters | Business Profile name used in Google Ads | 2026-12-05 | F1287 |
| Business Profile photos pulled into ad | 20 photos | Ads using Business Profile photos | 2026-12-05 | F1288 |
| Business Profile street address length, maximum | 80 characters | Business Profile location street address | 2026-12-05 | F1289 |
| Business Profile URL length, maximum | 35 characters | Business Profile URL | 2026-12-05 | F1290 |
| Call ads business name length, maximum | 25 characters | Call ads; longer names are truncated | 2026-12-05 | F1291 |
| Call assets, images needed for responsive search ads, minimum | 2 | Responsive search ads with call assets | 2026-12-05 | F1292 |
| Call to action count allowed | 1 call to action | Ad spec table | 2026-12-05 | F1293 |
| Call-to-action assets per asset group | 1 call to action | Performance Max asset group | 2026-12-05 | F1294, F1295 |
| Call-to-action length, maximum | 10 characters | Ad call-to-action text | 2026-12-05 | F1296 |
| Call-to-action length, maximum | 10 characters | Video reach ads | 2026-12-05 | F1297, F1298 |
| Call-to-action text length, maximum | 10 characters | Video action campaign call to action | 2026-12-05 | F1299 |
| Callout asset length, maximum | 25 characters | Callout assets | 2026-12-18 | F1300, F3745 |
| Callouts needed, minimum | 2 callouts | Callout assets | 2026-12-05 | F1301 |
| Callouts shown at once, maximum | 10 callouts | Callout assets in Search ads. **Pages disagree**; this figure: Google page `6079510` | 2026-12-05 | F1302 |
| Callouts shown at once, maximum | 4 callouts | Callout assets in Search ads. **Pages disagree**; this figure: Google page `12073962` | 2026-12-05 | F1301 |
| Campaign-level assets per account, maximum | 50,000 assets | Accounts | 2026-12-05 | F1303 |
| Campaign-level RSA descriptions, maximum | 2 descriptions | Campaign-level RSA descriptions applied to all enabled RSAs in the campaign | 2026-12-05 | F1304 |
| Campaign-level RSA headlines, maximum | 3 headlines | Campaign-level RSA headlines applied to all enabled RSAs in the campaign | 2026-12-05 | F1304 |
| Carnival occasion date range | Feb 1 to Mar 31 | Occasion-specific promotion assets | 2026-12-05 | F1305 |
| Carousel ad images, number allowed | 2 to 10 | Carousel ads, one image per card | 2026-12-05 | F1306 |
| Carousel ad-level headline, maximum length | 40 characters | Carousel ads, shown on every card | 2026-12-05 | F1307 |
| Carousel image cards | 2 to 10 image cards | Demand Gen carousel ads | 2026-12-18 | F1308, F3764 |
| Channel icon finalize lead time, minimum | 2 to 3 days | Masthead channel icon, before the campaign runs | 2026-12-05 | F1309 |
| Character count for double-width languages | 2 characters counted per character | Korean, Japanese or Chinese text in asset text limits | 2026-12-05 | F1310, F1311 |
| Character count for each double-width character | 2 characters | Responsive search ads in double-width scripts such as Korean, Japanese or Chinese | 2026-12-05 | F1312 |
| Character weight toward length limit in double-width languages | 2 characters | Text assets in Korean, Japanese or Chinese | 2026-12-05 | F1313 |
| Characters counted per double-width character | 2 characters | Smart campaign headlines and descriptions in double-width languages | 2026-12-05 | F1314 |
| Characters counted per double-width character toward field limits | 2 characters | Double-width languages such as Korean, Japanese or Chinese ad fields | 2026-12-05 | F1315 |
| Chinese New Year occasion date range | Jan 15 to Mar 1 | Occasion-specific promotion assets | 2026-12-05 | F1316 |
| Christmas occasion date range | Nov 1 to Jan 15 | Occasion-specific promotion assets | 2026-12-05 | F1317 |
| College Sports Lineup non-skippable lengths | 15, 30 and 60 seconds | College Sports Lineup in-stream ads | 2026-12-05 | F1318 |
| Combined headline character count, recommended maximum | 33 characters | Smart campaign headlines in most Latin languages | 2026-12-05 | F1319 |
| Common horizontal image size, recommended | 1200 x 628 pixels | Horizontal 1.91:1 image ads | 2026-12-05 | F1320, F1321 |
| Common recommended display ad sizes | 300x250, 336x280, 728x90, 970x90, 160x600, 300x600, 320x50 pixels | Uploaded display ads | 2026-12-05 | F1322 |
| Common square image size, recommended | 1200 x 1200 pixels | Square 1:1 image ads | 2026-12-05 | F1320, F1323 |
| Companion banner accepted file formats | JPEG, GIF or PNG | Uploaded companion banners for video ads | 2026-12-05 | F1324 |
| Companion banner file size, maximum | 150 kb | Companion banner files; must not exceed this | 2026-12-05 | F1325 |
| Companion banner file size, maximum | 150 KB | Companion banners | 2026-12-05 | F1326–F1328 |
| Companion banner file size, maximum | 150 KB | Uploaded companion banners for video ads | 2026-12-05 | F1324 |
| Companion banner GIF frame rate, must be under | 5 frames per second | Uploaded companion banners for video ads | 2026-12-05 | F1324 |
| Companion banner size | 300 x 60 pixels | Companion banners, horizontal 5:1 | 2026-12-05 | F1327 |
| Companion banner size | 300 x 60 pixels | Uploaded companion banners for video ads | 2026-12-05 | F1324 |
| Companion banner size | 300x60 pixels | Companion banner upload | 2026-12-05 | F1328 |
| Companion videos on desktop Masthead, maximum | 2 companion videos | Desktop Masthead ads, Standard 16:9 layout | 2026-12-05 | F1329 |
| Connected TV and Demand Gen video, minimum length for YouTube In-stream | 10 seconds | Demand Gen and Connected TV videos on YouTube In-stream | 2026-12-05 | F1330–F1332 |
| Connected TV headline, maximum length | 40 characters | Connected TV ads, skippable in-stream | 2026-12-05 | F1333, F1334 |
| Connected TV video, recommended minimum length for maximum reach | 15 seconds | Connected TV videos | 2026-12-05 | F1335 |
| Connected TV videos, number allowed | 1 to 5 | Connected TV ads, horizontal, square or vertical | 2026-12-05 | F1336 |
| Content shelf supporting videos, range | 2 to 5 videos | Masthead content shelf | 2026-12-05 | F1337 |
| Content shelf total videos, range including main video ad | 3 to 6 videos | Masthead content shelf, counting the main video ad | 2026-12-05 | F1338 |
| Content shelf video thumbnail resolution | 720p | Content shelf videos; next highest resolution used if unavailable | 2026-12-05 | F1339 |
| Countdown start before end date when start is left blank | 5 days | Countdown ads with blank start date | 2026-12-05 | F1340 |
| Countdown start default | 5 days | Countdown ads with blank start date | 2026-12-05 | F1340 |
| Countdown text length, maximum | 8 characters | Countdown in responsive search ad copy | 2026-12-05 | F1341 |
| Countries where ads in AI Overviews run | 12 countries | Ads in AI Overviews; English only, mobile and desktop | 2026-12-05 | F1342 |
| Crawled videos added per asset group, maximum | 10 videos | Performance Max asset groups, added automatically | 2026-12-05 | F1343 |
| Creative benchmark images | 3 vertical, 3 square and 3 horizontal images | Creative benchmark; the cited page gives the campaign type | 2026-12-05 | F1344 |
| Creative benchmark videos | 1 vertical, 1 square and 1 horizontal videos | Creative benchmark; the cited page gives the campaign type | 2026-12-05 | F1345 |
| Creative submission lead time before launch, minimum | 2 business days | Masthead and Display & Video 360 instant deals campaigns | 2026-12-05 | F1346 |
| Creative upload lead time before launch | 2-3 business days | Immersive video ads, with a paused standard Masthead backup | 2026-12-05 | F1347 |
| Creative upload lead time before reservation campaign launch | 1 day | Reservation campaigns creative upload before launch. **One page gives two figures** (`9547606`) | 2026-12-05 | F1348 |
| Creative upload lead time before reservation campaign launch | 2 business days | Reservation campaigns creative upload before launch. **One page gives two figures** (`9547606`) | 2026-12-05 | F1349 |
| Creative variants recommended per ad set | 5 creative variants | Ads with different call-to-action button, headline or video asset | 2026-12-05 | F1350 |
| Creatives covered by one shareable link, maximum | 5 creatives | Multiple-creative ad groups | 2026-12-05 | F1351 |
| Cross-campaign asset report impression window | 30 days | Cross-campaign asset report; assets in active ads with impressions in this period | 2026-12-05 | F1352 |
| CTA button appearance time, Performance Max, App and Demand Gen Shorts | 3 seconds | Performance Max, App and Demand Gen Shorts ads | 2026-12-05 | F1353 |
| CTA button appearance time, Video View and Video Reach Shorts | 10 seconds | Video View and Video Reach Shorts ads | 2026-12-05 | F1353 |
| CTA buttons on in-feed ads, Video action campaigns | 2 buttons | In-feed video ads in Video action campaigns | 2026-12-05 | F1354 |
| Custom audio ad duration | 6 to 30 seconds | Audio ads, custom option | 2026-12-05 | F1355 |
| Custom companion banner size | 300x60 pixels | Custom companion banner, JPEG, GIF or PNG | 2026-12-05 | F1326 |
| Customizer value length, maximum | 90 characters | Each customizer value | 2026-12-05 | F1356 |
| Cyber Monday occasion date range | Oct 15 to Dec 15 | Occasion-specific promotion assets | 2026-12-05 | F1357 |
| Days before an auto-apply ad suggestion starts serving | 7 days | Ad suggestions marked auto-apply, when no action is taken | 2026-12-05 | F1358, F1359 |
| Days before pausing low-performing creative assets | 14 days | Pausing low-performing creative assets | 2026-12-05 | F1360 |
| Dealership locator, location assets shown, maximum | 20 location assets | Dealership locator editor, eligible locations | 2026-12-05 | F1361 |
| Default voice-over volume | 100% | Voice-over setting in video ads (default) | 2026-12-05 | F1362 |
| Delay before Masthead video plays without interaction | 3 seconds | Masthead video in Focus and Home states | 2026-12-05 | F1363, F1364 |
| Delay before Pause ad appears | 10 seconds | Pause ads, after viewer pauses video | 2026-12-05 | F1365 |
| Delay before Pause ad appears after viewer pauses | 10 seconds | YouTube Pause ads | 2026-12-05 | F1366 |
| Demand Gen 1:1 logo, minimum size | 128 x 128 pixels | Search business information logos | 2026-12-05 | F1170 |
| Demand Gen carousel ad cards, allowed count | 2 to 10 | Google Ads API (Demand Gen carousel ad) | 2026-12-18 | F3764 |
| Demand Gen descriptions, number required | 1 to 5 | Demand Gen text ads | 2026-12-05 | F1367 |
| Demand Gen descriptions, recommended count | 3 | Demand Gen text ads | 2026-12-05 | F1367 |
| Demand Gen headline, at least one at or below length | 30 characters | Demand Gen text ads, avoids Incomplete Ad Strength | 2026-12-05 | F1368 |
| Demand Gen headline, maximum length | 40 characters | Demand Gen ads, including single image, carousel, video and product feed. **Similar rows give different figures**; this figure: Google Ads Help pages; the Google Ads API DemandGenMultiAssetAdInfo page gives a maximum display width of 30 for each headline, see the Google Ads API row | 2026-12-18 | F1228, F1307, F1333, F1334, F1369, F1370, F3761 |
| Demand Gen headlines, number required | 1 to 5 | Demand Gen text ads | 2026-12-05 | F1371 |
| Demand Gen headlines, recommended count | 5 | Demand Gen text ads | 2026-12-05 | F1371 |
| Demand Gen horizontal image, minimum size | 600 x 314 pixels | Demand Gen horizontal 1.91:1 images | 2026-12-05 | F1372–F1374 |
| Demand Gen horizontal video, recommended size | 1920 x 1080 pixels | Demand Gen horizontal 16:9 videos for HD | 2026-12-05 | F1375 |
| Demand Gen image count, recommended | 3 | Demand Gen images | 2026-12-05 | F1372, F1376, F1377 |
| Demand Gen image count, required range | 1 to 20 | Demand Gen images | 2026-12-05 | F1372, F1376, F1377 |
| Demand Gen images, recommended per aspect ratio | 3 | Demand Gen campaigns, each aspect ratio | 2026-12-05 | F1378 |
| Demand Gen landscape image aspect ratio | 1.91:1 | Demand Gen image assets, landscape | 2026-12-05 | F1308, F1379 |
| Demand Gen logo aspect ratio | 1:1 | Demand Gen logo | 2026-12-05 | F1308, F1379 |
| Demand Gen logo, recommended size | 1200 x 1200 pixels | Demand Gen and single image square logos | 2026-12-05 | F1380–F1386 |
| Demand Gen logos, number required | 1 to 5 | Demand Gen logos | 2026-12-05 | F1380 |
| Demand Gen multi-asset ad business name, maximum display width | 25 | Google Ads API (Demand Gen multi-asset ad) | 2026-12-18 | F3761 |
| Demand Gen multi-asset ad classic display images, maximum | 20 images | Google Ads API (Demand Gen multi-asset ad), per ad | 2026-12-18 | F3762 |
| Demand Gen multi-asset ad descriptions, allowed count | 1 to 5 | Google Ads API (Demand Gen multi-asset ad); the page gives 90 as the maximum display width of each | 2026-12-18 | F3761 |
| Demand Gen multi-asset ad headline, maximum display width | 30 | Google Ads API (Demand Gen multi-asset ad). **Similar rows give different figures**; this figure: Google page `DemandGenMultiAssetAdInfo`; the Help rows give 40 characters | 2026-12-18 | F3761 |
| Demand Gen multi-asset ad headlines, allowed count | 1 to 5 | Google Ads API (Demand Gen multi-asset ad) | 2026-12-18 | F3761 |
| Demand Gen multi-asset ad logos, allowed count | 1 to 5 | Google Ads API (Demand Gen multi-asset ad); minimum size 128 x 128 | 2026-12-18 | F3763 |
| Demand Gen multi-asset ad marketing images, combined maximum | 20 | Google Ads API (Demand Gen multi-asset ad); marketing, square, portrait and tall portrait images combined | 2026-12-18 | F3762, F3763 |
| Demand Gen multi-asset ad portrait image, minimum size | 480 x 600 pixels | Google Ads API (Demand Gen multi-asset ad); aspect ratio 4:5 | 2026-12-18 | F3763 |
| Demand Gen multi-asset ad tall portrait image, minimum size | 600 x 1067 pixels | Google Ads API (Demand Gen multi-asset ad); aspect ratio 9:16 | 2026-12-18 | F3763 |
| Demand Gen portrait image aspect ratio | 4:5 | Demand Gen image assets, portrait | 2026-12-05 | F1308, F1379 |
| Demand Gen square image aspect ratio | 1:1 | Demand Gen image assets, square | 2026-12-05 | F1308, F1379 |
| Demand Gen square image, minimum size | 300 x 300 pixels | Demand Gen square images | 2026-12-05 | F1377, F1387, F1388 |
| Demand Gen square image, recommended size | 1200 x 1200 pixels | Demand Gen square images | 2026-12-05 | F1377, F1388 |
| Demand Gen square logo, minimum size | 128 x 128 pixels | Demand Gen square logos | 2026-12-18 | F1382, F1384, F1386, F3763 |
| Demand Gen square logo, minimum size | 144 x 144 pixels | Demand Gen logos, single image ads, Demand Gen video logos, Connected TV square logos | 2026-12-05 | F1380, F1381, F1383, F1385 |
| Demand Gen square video, recommended size | 1080 x 1080 pixels | Demand Gen square videos for HD | 2026-12-05 | F1389 |
| Demand Gen vertical 4:5 image, minimum size | 480 x 600 pixels | Demand Gen vertical 4:5 images | 2026-12-05 | F1376, F1390 |
| Demand Gen vertical 4:5 image, recommended size | 960 x 1200 pixels | Demand Gen vertical 4:5 images | 2026-12-05 | F1376, F1390, F1391 |
| Demand Gen vertical 4:5 video, recommended size | 1080 x 1350 pixels | Demand Gen vertical 4:5 videos for HD | 2026-12-05 | F1392 |
| Demand Gen vertical 9:16 image, minimum size | 600 x 1067 pixels | Demand Gen vertical 9:16 images | 2026-12-05 | F1393, F1394 |
| Demand Gen vertical 9:16 image, recommended size | 1080 x 1920 pixels | Demand Gen vertical 9:16 images for YouTube Shorts | 2026-12-05 | F1393, F1394 |
| Demand Gen vertical 9:16 video, recommended size | 1080 x 1920 pixels | Demand Gen vertical 9:16 videos for HD and YouTube Shorts | 2026-12-05 | F1395 |
| Demand Gen video crop aspect ratios | 16:9, 1:1, 9:16 | Demand Gen video crop | 2026-12-05 | F1396 |
| Demand Gen video length, recommended range | 10 to 60 seconds | Demand Gen square, vertical and horizontal videos | 2026-12-05 | F1397–F1399 |
| Demand Gen video trim length range | 5 to 300 seconds | Demand Gen uploaded videos | 2026-12-05 | F1400 |
| Demand Gen video, minimum length | 5 seconds | Demand Gen videos | 2026-12-05 | F1331, F1332, F1401 |
| Demand Gen videos, recommended count | 3 | Demand Gen square, vertical and horizontal videos | 2026-12-05 | F1397–F1399 |
| Denmark top banner ad size | 930x180 pixels | Display ads in Denmark | 2026-12-05 | F1402 |
| Description length per Search ad, maximum | 90 characters | Search ads describing the offer; also: Google Ads API (ads) | 2026-12-17 | F1403–F1405 |
| Description length, maximum | 70 characters | Ad description text. **Similar rows give different figures**; this figure: Google page `10146226` | 2026-12-05 | F1406 |
| Description length, maximum | 90 characters | Text asset descriptions. **Similar rows give different figures**; this figure: Google page `14528373` | 2026-12-05 | F1407 |
| Description length, maximum | 90 characters | Descriptions in the ad spec table | 2026-12-05 | F1408 |
| Description length, maximum | 90 characters | Multi-format ads (In-Feed and Shorts) and Shorts ad descriptions | 2026-12-05 | F1409, F1410 |
| Description length, Video action campaigns, maximum | 90 characters | Video action campaign descriptions | 2026-12-05 | F1299, F1411 |
| Description line length, maximum | 90 characters | Text ads generally | 2026-12-05 | F1412 |
| Description lines per Search ad, maximum | 2 lines | Search ads | 2026-12-05 | F1405 |
| Description lines shown before cut-off | 4 lines | Responsive display ad descriptions | 2026-12-05 | F1413 |
| Description slots needed for Excellent Ad Strength | 5 descriptions | Performance Max asset group | 2026-12-05 | F1414 |
| Description text, maximum | 90 characters | Video reach ads | 2026-12-05 | F1415 |
| Description, maximum length | 90 characters | Descriptions in responsive search, text, responsive display, video action, app, Demand Gen, CTV, product feed ads | 2026-12-05 | F1227, F1233, F1367, F1404, F1411, F1416–F1424 |
| Descriptions allowed, maximum count | 5 | Descriptions on asset spec page | 2026-12-05 | F1424 |
| Descriptions for responsive display ads, recommended minimum | 5 descriptions | Responsive display ads | 2026-12-05 | F1425 |
| Descriptions in auto-created smart campaign ads | 2 descriptions | Smart campaign ads created from website content | 2026-12-05 | F1426 |
| Descriptions needed to avoid Incomplete rating, minimum | 1 | Responsive search ads and text assets | 2026-12-05 | F1427–F1429 |
| Descriptions of 60+ characters for Excellent image ad strength | 3 descriptions | Image ads, Excellent Ad Strength | 2026-12-05 | F1430 |
| Descriptions per asset group, maximum | 5 descriptions | Performance Max asset group | 2026-12-18 | F1414, F1431–F1433, F3765 |
| Descriptions per responsive search ad, minimum | 2 | Responsive search ads | 2026-12-05 | F1434 |
| Descriptions per Smart campaign ad | 2 to 4 descriptions | Smart campaign ads | 2026-12-05 | F1435 |
| Descriptions recommended, minimum count | 4 | Descriptions on asset spec page | 2026-12-05 | F1424 |
| Descriptions required, minimum count | 2 | Descriptions on asset spec page | 2026-12-05 | F1424 |
| Descriptions used, range | 2 to 5 descriptions | Text asset descriptions | 2026-12-05 | F1407 |
| Descriptions, maximum count | 5 descriptions | Responsive ad spec table and responsive display ads | 2026-12-05 | F1408, F1436 |
| Descriptions, minimum count | 2 descriptions | Ad spec table, required descriptions | 2026-12-05 | F1408 |
| Desktop Masthead featured video autoplay, maximum | 30 seconds | Desktop Masthead featured video, autoplays without sound | 2026-12-05 | F1437 |
| Different ads per ad group, recommended count | 2 to 4 | Ad groups generally. **Pages disagree**; this figure: Google page `7324514` | 2026-12-05 | F1438 |
| Different ads per ad group, recommended count | 3 to 5 | Ad groups generally. **Pages disagree**; this figure: Google page `6238826` | 2026-12-05 | F1439 |
| Display ad image, maximum file size | 150 KB | Uploaded Display ads, non-animated jpg, png or gif | 2026-12-05 | F1440 |
| Display ad images, number allowed maximum | 20 | Uploaded Display ads, non-animated jpg, png or gif | 2026-12-05 | F1440 |
| Display URL and text: Demand Gen final URL, maximum length | 2,048 characters | Demand Gen text ads | 2026-12-05 | F1441 |
| Display URL maximum length | 255 characters | Display URL field in video ads | 2026-12-05 | F1442 |
| Display URL path fields, number allowed | 1 to 2 | Optional display URL path fields on asset spec page | 2026-12-05 | F1443 |
| Display URL path length, maximum | 15 characters | Display URL paths in text assets | 2026-12-05 | F1412, F1443–F1451 |
| Display URL paths per asset group | 1 to 2 paths | Performance Max display URL paths | 2026-12-05 | F1444, F1450 |
| Display URL paths used, range | 1 or 2 paths | Display URL paths, optional | 2026-12-05 | F1449 |
| Display URL paths, minimum | 1 path | Display URL path fields in the ad spec table. **Similar rows give different figures**; this figure: Google page `17091269` | 2026-12-05 | F1446 |
| Display URL paths, minimum | 2 URLs | Display URL path fields. **Similar rows give different figures**; this figure: Google page `15995647` | 2026-12-05 | F1452 |
| Display URL paths, recommended | 1 URL | Display URL path fields. **Similar rows give different figures**; this figure: Google page `15995647` | 2026-12-05 | F1452 |
| Display URL, maximum length | 255 characters | Video reach ads | 2026-12-05 | F1453, F1454 |
| Diwali occasion date range | Sep 1 to Dec 1 | Occasion-specific promotion assets | 2026-12-05 | F1455 |
| Each CJK character counts as this many characters | 2 characters | Korean, Japanese or Chinese text length limits | 2026-12-05 | F1456 |
| Easter occasion date range | Mar 1 to Apr 30 | Occasion-specific promotion assets | 2026-12-05 | F1457 |
| Enabled responsive search ads per ad group, maximum | 3 ads | Responsive search ads, each ad group | 2026-12-05 | F1458 |
| Enhanced images selected to animate | 1 to 4 | Image-to-Animation tool | 2026-12-05 | F1459 |
| Epiphany occasion date range | Dec 15 to Jan 31 | Occasion-specific promotion assets | 2026-12-05 | F1460 |
| Essential headlines pinned, recommended count | 1 to 2 | Responsive search ads | 2026-12-05 | F1461 |
| Example headlines and descriptions in AI preview, maximum | 10 examples | AI-generated preview with a final landing page URL | 2026-12-05 | F1462 |
| Expanded text ad description fields, count | two | Expanded text ads | 2026-12-05 | F1463 |
| Expanded text ad description length, maximum | 90 characters | Expanded text ad description fields | 2026-12-05 | F1463 |
| Expanded text ad headline length, maximum | 30 characters | Expanded text ad headlines | 2026-12-05 | F1464 |
| Expanded text ad path field length, maximum | 15 characters | Expanded text ad path fields | 2026-12-05 | F1465 |
| Featured video autoplay length, maximum | 30 seconds | Desktop featured video, Standard 16:9 layout; autoplays muted | 2026-12-05 | F1466 |
| Feed products approved, strongly recommended minimum | 50 | Product feed ads | 2026-12-05 | F1467 |
| Files in a .zip display ad upload, maximum | 40 files | HTML5 or AMPHTML display ad .zip uploads | 2026-12-05 | F1468 |
| Files in an HTML5 ad ZIP, maximum | 40 files | HTML5 ad ZIP folders | 2026-12-05 | F1469 |
| Files in an HTML5 asset ZIP, maximum | 512 files | HTML5 asset uploads in App campaigns | 2026-12-05 | F1470 |
| Files inside an HTML5 ZIP, maximum | 512 files | HTML5 ads | 2026-12-05 | F1471 |
| Final URL count, required | 1 URL | Ad spec table | 2026-12-05 | F1472 |
| Final URL expansion, recommended URL count | 1 URL | Final URL expansion | 2026-12-05 | F1473 |
| Final URL length | 2,084 bytes | Google Ads API (ads). **Similar rows give different figures**; this figure: Google page `system-limits` | 2026-12-17 | F1474 |
| Final URL length, maximum | 2,048 characters | Final URL expansion | 2026-12-05 | F1473 |
| Flight description length, double-width languages | 12 characters | Flight descriptions in double-width languages | 2026-12-05 | F1475 |
| Flight description length, maximum | 25 characters | Flight descriptions in feed ads | 2026-12-05 | F1475 |
| Generated animated clip length | 4 seconds | Image-to-Animation clips, silent | 2026-12-05 | F1476 |
| Generated asset review and refresh interval, maximum | 48 hours | AI-generated assets | 2026-12-05 | F1477 |
| Generated backgrounds offered when replacing image background, maximum | 4 backgrounds | Replacing an image background with AI | 2026-12-05 | F1478 |
| Generated images kept in Asset library unless used in a campaign | 14 days | AI-generated images | 2026-12-05 | F1479 |
| Generated images selectable per generation, maximum | 8 generated images | AI image generation | 2026-12-05 | F1480 |
| Generated images, selectable per ad maximum | 20 | Google Ads generated images | 2026-12-05 | F1481 |
| Generated projects and assets kept before removal | 55 days | Generated projects and asset projects | 2026-12-05 | F1482, F1483 |
| Google AI shortened video versions, source length threshold | 15 seconds | Existing video assets longer than this length | 2026-12-05 | F1484 |
| Halloween occasion date range | Oct 1 to Nov 15 | Occasion-specific promotion assets | 2026-12-05 | F1485 |
| Hanukkah occasion date range | Nov 15 to Jan 31 | Occasion-specific promotion assets | 2026-12-05 | F1486 |
| Headline and description length, maximum with call to action | 10 characters | Video ad headlines and descriptions with a call to action | 2026-12-05 | F1487 |
| Headline and description length, maximum without call to action | 15 characters | Video ad headlines and descriptions with no call to action | 2026-12-05 | F1487 |
| Headline count, maximum | 15 headlines | Ad spec table | 2026-12-05 | F1488 |
| Headline count, minimum | 3 headlines | Ad spec table, required headlines | 2026-12-05 | F1488 |
| Headline length, in-stream and Video action video ads | 30 characters | In-stream video ad headline and Video action campaign headline | 2026-12-05 | F1299, F1489, F1490 |
| Headline length, maximum | 30 characters | Text asset headlines | 2026-12-05 | F1491, F1492 |
| Headline length, maximum | 30 characters | Text ads generally | 2026-12-05 | F1412 |
| Headline length, maximum | 30 characters | Headlines in asset groups, responsive display ads and the ad spec table | 2026-12-05 | F1488, F1493, F1494 |
| Headline length, maximum, Video Reach | 30 characters | Video Reach campaign headlines | 2026-12-05 | F1495 |
| Headline slots needed for Excellent Ad Strength | 15 headlines | Performance Max asset group | 2026-12-05 | F1414 |
| Headline text, maximum | 90 characters | Video reach ads | 2026-12-05 | F1496 |
| Headlines for responsive display ads, recommended minimum | 5 headlines | Responsive display ads | 2026-12-05 | F1425 |
| Headlines in auto-created smart campaign ads | 3 headlines | Smart campaign ads created from website content | 2026-12-05 | F1426 |
| Headlines needed before a location headline can be pinned, minimum | 3 | Responsive search ads with location insertion | 2026-12-05 | F1497 |
| Headlines needed to avoid Incomplete rating, minimum | 2 | Responsive search ads and text assets | 2026-12-05 | F1427–F1429 |
| Headlines of 30+ characters for Excellent image ad strength | 3 headlines | Image ads, Excellent Ad Strength | 2026-12-05 | F1430 |
| Headlines or descriptions pinned per position, recommended count | 2 to 3 | Mobile app responsive search ads | 2026-12-05 | F1498 |
| Headlines per Performance Max asset group, maximum | 15 headlines | Performance Max asset groups | 2026-12-18 | F1499, F3765 |
| Headlines per Performance Max asset group, minimum | 3 headlines | Google Ads API (Performance Max asset group); up to 30 characters each | 2026-12-18 | F3765 |
| Headlines per responsive display ad, maximum | 5 headlines | Responsive display ads, short headlines | 2026-12-18 | F1494, F3755 |
| Headlines per responsive display ad, minimum | 1 headline | Responsive display ads, short headlines | 2026-12-18 | F1494, F3755 |
| Headlines per responsive search ad, minimum | 5 | Responsive search ads. **One page gives two figures** (`6167115`) | 2026-12-05 | F1500 |
| Headlines per responsive search ad, minimum | 8 to 10 | Responsive search ads. **One page gives two figures** (`6167115`) | 2026-12-05 | F1501 |
| Headlines per Search ad, required range | 1 to 3 headlines | Search ads; headlines shown as blue text at the top of the ad | 2026-12-05 | F1502 |
| Headlines per Smart campaign ad | 3 to 15 headlines | Smart campaign ads | 2026-12-05 | F1503 |
| Headlines shown in a single ad, count | 3 | Current responsive search ad formats | 2026-12-05 | F1504 |
| Headlines shown in traditional headline position, maximum | 3 headlines | Responsive search ads | 2026-12-05 | F1505, F1506 |
| Headlines shown on some Google Display Network formats | 2 headlines | Smart campaign ads on Google Display Network | 2026-12-05 | F1507 |
| Headlines used per text asset, range | 3 to 15 headlines | Text asset headlines | 2026-12-05 | F1491 |
| Headlines without countdown or default text, minimum | 3 | Responsive search ads using a countdown | 2026-12-05 | F1508 |
| Headlines without location insertion, minimum | 3 | Responsive search ads with location insertion | 2026-12-05 | F1509 |
| Headlines, descriptions and calls to action per video ad, maximum | 5 | Video ads | 2026-12-05 | F1510 |
| Horizontal 1.91:1 image count, minimum | 1 image | Horizontal 1.91:1 image assets | 2026-12-05 | F1511 |
| Horizontal 1.91:1 image, minimum size | 600 x 314 pixels | Horizontal 1.91:1 images | 2026-12-05 | F1321, F1511–F1515 |
| Horizontal 1.91:1 image, minimum size | 600 x 314 pixels | Horizontal 1.91:1 images, asset spec page, Search, Demand Gen, App | 2026-12-18 | F1235, F1372–F1374, F1516, F1517, F3766 |
| Horizontal 1.91:1 image, recommended size | 1200 x 628 pixels | Horizontal 1.91:1 images | 2026-12-05 | F1511–F1515 |
| Horizontal 1.91:1 image, recommended size | 1200 x 628 pixels | Horizontal 1.91:1 images, asset spec page, Search, Demand Gen | 2026-12-05 | F1235, F1372–F1374, F1516, F1517 |
| Horizontal 1.91:1 images, required minimum count | 4 to 20 | Horizontal 1.91:1 images, asset spec page | 2026-12-05 | F1517 |
| Horizontal 4:1 logo, minimum size | 512 x 128 pixels | Horizontal 4:1 logos | 2026-12-05 | F1518–F1520 |
| Horizontal 4:1 logo, recommended size | 1200 x 300 pixels | Horizontal 4:1 logos | 2026-12-05 | F1518–F1520 |
| Horizontal crop of an image on each side, maximum | 5% | Responsive display ad images | 2026-12-05 | F1521 |
| Horizontal images, minimum count | 4 images | Horizontal 1.91:1 image asset | 2026-12-05 | F1321, F1511 |
| Horizontal long video length, recommended range | 60-second-to-3-minute | Brand Lift horizontal video type | 2026-12-05 | F1522 |
| Horizontal short video length, recommended | 15 seconds | Brand Lift horizontal video type | 2026-12-05 | F1522 |
| Hotel callout customizable text lines, maximum | 2 lines | Hotel ads, hotel callouts | 2026-12-05 | F1523 |
| Hotel callout length before possible truncation | 10 characters | Hotel callouts when shown | 2026-12-05 | F1524 |
| Hotel callouts needed before Google rotates among them | 2 callouts | Hotel ads; more than 2 callouts in the same language | 2026-12-05 | F1525 |
| Hotel callouts shown at once, maximum | 2 callouts | Hotel ads; two show only if two separate callouts exist in the same language | 2026-12-05 | F1526–F1528 |
| HTML5 ad ZIP file size, maximum | 600 KB | HTML5 ad ZIP; limit applies to all files in the ZIP | 2026-12-05 | F1529, F1530 |
| HTML5 asset ZIP file size, maximum | 5 MB | HTML5 asset uploads in App campaigns | 2026-12-05 | F1470 |
| HTML5 upload file format | .zip | HTML5 ads, compressed upload | 2026-12-05 | F1531 |
| HTML5 ZIP file size, maximum | 5 MB | HTML5 ads | 2026-12-05 | F1471 |
| HTML5 ZIP files per ad group, maximum | 20 ZIP files | HTML5 ads | 2026-12-05 | F1532 |
| Ideal video aspect ratios | 16:9, 1:1 and 2:3 | Video assets | 2026-12-05 | F1533 |
| Image ad animation loop length, maximum | 30 seconds | Animated image ads | 2026-12-05 | F1534 |
| Image aspect ratio deviation, maximum | 1% | Images in ad groups | 2026-12-05 | F1535 |
| Image asset in 1200 x 1200 format required in asset group | 1200 x 1200 pixels | Performance Max asset groups | 2026-12-05 | F1536 |
| Image assets per campaign, maximum | 20 images | Image assets; total across the campaign | 2026-12-05 | F1537–F1539 |
| Image assets, at least one image per type | 1 image per type | Image assets, each image type listed | 2026-12-05 | F1540 |
| Image assets, maximum images | 20 images | Image assets of all listed types | 2026-12-05 | F1511, F1540–F1543 |
| Image content must sit inside center area | 80% | Image assets, so content is not cut off on any device | 2026-12-05 | F1544 |
| Image file size, maximum | 5 MB | Images of any aspect ratio in ad groups | 2026-12-05 | F1545 |
| Image, maximum file size | 5 MB | Images on asset spec page and Demand Gen | 2026-12-05 | F1546, F1547 |
| Image, maximum file size | 5,120 KB | Responsive display images and asset spec page square, horizontal images | 2026-12-05 | F1172, F1178, F1517, F1548, F1549 |
| Images for responsive display ads, recommended minimum | 5 images | Responsive display ads | 2026-12-05 | F1425 |
| Images in a 1.91:1 marketing image set, maximum | 15 images | 1.91:1 marketing image sets (includes 1:1 images) | 2026-12-05 | F1550 |
| Images in a 1:1 logo set, maximum | 5 images | 1:1 logo sets (includes 4:1 images) | 2026-12-05 | F1551 |
| Images in a 9:16 marketing image set, maximum | 15 images | 9:16 marketing image sets (includes 1.91:1 and 1:1 images) | 2026-12-05 | F1552 |
| Images in a Performance Max campaign, maximum | 20 images | Performance Max campaigns | 2026-12-05 | F1553 |
| Images in an asset group, maximum | 15 images | Asset groups | 2026-12-05 | F1554 |
| Images or videos per aspect ratio in each ad group, recommended minimum | 3 images or videos | Demand Gen ad groups, vertical, square and landscape | 2026-12-05 | F1555 |
| Images per aspect ratio for Excellent image ad strength | 3 images | Image ads, each of three aspect ratios | 2026-12-05 | F1556 |
| Images per bulk edit session, maximum | 100 images | AI image editor bulk editing | 2026-12-05 | F1557, F1558 |
| Immersive background image aspect ratio | 16:9 | Immersive background image | 2026-12-05 | F1559 |
| Immersive background image size | 1920 × 1080 pixels | Immersive background image | 2026-12-05 | F1559 |
| Impressions needed in last 28 days for Ad Strength lever | 0 impressions in last 28 days | Performance Max asset groups in active or paused campaigns | 2026-12-05 | F1560 |
| In-feed video ad description, maximum per line | 35 characters | In-feed video ads, 2 lines | 2026-12-05 | F1561 |
| In-feed video ad headline, maximum per line | 40 characters | In-feed video ads, 2 lines | 2026-12-05 | F1562 |
| In-feed video ad text lines, maximum | 2 lines | In-feed video ads; headline and description text | 2026-12-05 | F1563–F1565 |
| In-feed video description length, maximum | 2 lines of 35 characters | In-feed video ads | 2026-12-05 | F1564, F1565 |
| In-feed video headline length, maximum | 100 characters | In-feed video ads. **One page gives two figures** (`6227733`) | 2026-12-05 | F1566 |
| In-feed video headline length, maximum | 2 lines of 40 characters | In-feed video ads. **One page gives two figures** (`6227733`) | 2026-12-05 | F1564 |
| In-stream skip available after | 5 seconds | In-stream video ads | 2026-12-05 | F1567–F1570 |
| In-stream skippable and in-feed video, recommended length | 15 seconds | Video reach in-stream skippable and in-feed ads | 2026-12-05 | F1268, F1571, F1572 |
| Incomplete bulk edit sessions kept at once, maximum | 5 sessions | AI image editor bulk editing | 2026-12-05 | F1573, F1574 |
| Input image, landscape minimum size | 600 x 314 pixels | Image-to-Animation landscape input images | 2026-12-05 | F1575 |
| Input image, vertical minimum size | 600 x 1067 pixels | Image-to-Animation vertical input images | 2026-12-05 | F1576 |
| Key image content kept within centre of image | 80% | Image assets | 2026-12-05 | F1577 |
| Keyword landing page URL length, maximum | 2,048 characters | Keyword landing page URLs | 2026-12-05 | F1578 |
| Labor Day occasion date range | Apr 15 to Sep 15 | Occasion-specific promotion assets | 2026-12-05 | F1579 |
| Landscape image aspect ratio | 1.91:1 | Responsive display ad landscape images | 2026-12-05 | F1580 |
| Landscape image asset aspect ratio | 1.91:1 | Image assets in Search campaigns. **One page gives two figures** (`9234183, 9566341`) | 2026-12-05 | F1581, F1582 |
| Landscape image asset aspect ratio | 1.9:1 | Image assets in Search campaigns. **One page gives two figures** (`9566341`) | 2026-12-05 | F1583 |
| Landscape image minimum size | 600 x 314 pixels | Responsive display ad landscape images; one cited page says the image should be greater than this | 2026-12-05 | F1580, F1584 |
| Landscape interstitial ad.size meta value | width=480,height=320 | Landscape interstitial HTML5 assets | 2026-12-05 | F1585 |
| Landscape logo aspect ratio | 4:1 | Responsive display ad logos | 2026-12-05 | F1586, F1587 |
| Landscape logo minimum size | 512 x 128 pixels | Responsive display ad logos | 2026-12-05 | F1588, F1589 |
| Landscape logos (4:1) per Performance Max asset group, maximum | 20 logos | Google Ads API (Performance Max asset group), only when brand guidelines are disabled. **Similar rows give different figures**; this figure: Google page `asset-requirements` (API); the Help row gives 5 | 2026-12-18 | F3770 |
| Length of at least one headline | 15 characters | Ad spec table, at least one headline at or below this length | 2026-12-05 | F1488 |
| Length of at least one headline, maximum | 15 characters | Performance Max asset group; one headline must be this short or shorter | 2026-12-05 | F1590, F1591 |
| Length of image-to-video clip | 10 seconds | Demand Gen static images converted to video | 2026-12-05 | F1592 |
| Length of non-skippable ads that support QR codes | 30 seconds | QR codes on 30-second non-skippable ads, YouTube Select and Reservation | 2026-12-05 | F1593 |
| Length tolerance for 30- and 60-second YouTube TV ads | 1 second | 30- and 60-second YouTube TV ads; outside tolerance will not serve | 2026-12-05 | F1594, F1595 |
| Lengths allowed in a non-skippable mix | 6, 15 and 30 seconds | Non-skippable mix in-stream ads | 2026-12-05 | F1596 |
| Linked location asset sets per account, maximum | 20 location asset sets | Accounts | 2026-12-05 | F1597 |
| Location asset sets per campaign, maximum | 20 location asset sets | Campaigns | 2026-12-05 | F1598 |
| Location insertions per description, maximum | 2 locations | Responsive search ads with location insertion | 2026-12-05 | F1599 |
| Location insertions per headline, maximum | 1 location | Responsive search ads with location insertion | 2026-12-05 | F1599 |
| Logo minimum size | 512 x 128 pixels | Horizontal 4:1 logo (optional) | 2026-12-05 | F1600 |
| Logo recommended size | 1200 x 300 pixels | Horizontal 4:1 logo (optional) | 2026-12-05 | F1600 |
| Logo white space or padding, maximum share of logo size | 1/16th | Responsive display ad logos | 2026-12-05 | F1601, F1602 |
| Logo, maximum file size | 150 KB | Logos in Demand Gen, Connected TV and single image ads | 2026-12-05 | F1546, F1603, F1604 |
| Logos for responsive display ads, recommended minimum | 2 logos | Responsive display ads | 2026-12-05 | F1425 |
| Logos per Performance Max campaign, maximum | 5 logos | Performance Max campaigns, brand guidelines | 2026-12-05 | F1286 |
| Long description, maximum length | 90 characters | Performance Max long descriptions, not in local formats | 2026-12-05 | F1605 |
| Long descriptions per asset group, maximum | 4 long descriptions | Performance Max asset group (long descriptions) | 2026-12-05 | F1606 |
| Long descriptions, maximum count | 4 | Performance Max and asset groups, not in local formats | 2026-12-05 | F1605, F1607 |
| Long headline length, in-feed video ads and Video action | 90 characters | In-feed video ad headline and Video action campaign headline | 2026-12-05 | F1299, F1489, F1608 |
| Long headline length, maximum | 90 characters | Long headlines | 2026-12-05 | F1609, F1610 |
| Long headline length, maximum | 90 characters | Long headlines in asset groups, responsive display ads and the ad spec table | 2026-12-18 | F1611–F1613, F3756, F3765 |
| Long headline length, maximum, Video Reach | 90 characters | Video Reach campaign long headlines | 2026-12-05 | F1495 |
| Long headline or tagline, maximum length | 70 characters | YouTube Pause ads | 2026-12-05 | F1614 |
| Long headline, maximum | 90 characters | Multi-format video ads; long headline required | 2026-12-05 | F1615 |
| Long headline, maximum length | 90 characters | Long headlines on asset spec page | 2026-12-05 | F1616 |
| Long headline, maximum length | 90 characters | Performance Max, Responsive display, video action, Demand Gen video, text assets; also: Connected TV ads, in-feed | 2026-12-05 | F1608, F1617–F1622 |
| Long headlines per asset group, maximum | 5 headlines | Asset groups and the ad spec table | 2026-12-18 | F1611, F1612, F3765 |
| Long headlines per Performance Max asset group, maximum | 5 | Performance Max asset groups and text assets | 2026-12-05 | F1617, F1618, F1620 |
| Long headlines per Performance Max asset group, minimum | 1 long headline | Google Ads API (Performance Max asset group) | 2026-12-18 | F3765 |
| Long headlines used, range | 1 to 5 headlines | Long headlines | 2026-12-05 | F1609 |
| Long headlines, minimum count | 1 headline | Ad spec table, required long headline | 2026-12-05 | F1611 |
| Long headlines, number allowed | 1 to 5 | Long headlines on asset spec page | 2026-12-05 | F1616 |
| Long headlines, recommended count | 2+ | Long headlines on asset spec page | 2026-12-05 | F1616 |
| Long headlines, recommended count | 2 | Text assets | 2026-12-05 | F1620 |
| Long headlines, required minimum | 1 | Long headlines on asset spec page and text assets | 2026-12-05 | F1616, F1620 |
| Marketing images (1.91:1) per Performance Max asset group, allowed range | 1 to 20 images | Google Ads API (Performance Max asset group); per image type, the page does not give a total for all image types | 2026-12-18 | F3766 |
| Masthead video, recommended minimum resolution | 1920 x 1080 pixels | Masthead 16:9 video; recommended at this size or higher | 2026-12-05 | F1623 |
| Maximum additional images manually uploaded for ad | 100 images | Ads using Business Profile photos | 2026-12-05 | F1288 |
| Maximum ads per campaign | 50 ads | Campaigns with video ads (per campaign limit) | 2026-12-05 | F1624 |
| Maximum callouts for the ad | 6 callouts | Ads using Business Profile | 2026-12-05 | F1625 |
| Maximum callouts per ad group or campaign | 100 callouts | Each ad group or campaign | 2026-12-05 | F1626 |
| Maximum characters per description | 90 characters | Performance Max asset group descriptions | 2026-12-05 | F1431, F1432, F1606 |
| Maximum characters per headline | 30 characters | Performance Max asset group headlines | 2026-12-05 | F1590, F1591, F1627 |
| Maximum characters per long headline | 90 characters | Performance Max asset group long headlines | 2026-12-05 | F1628–F1630 |
| Maximum characters per short description | 60 characters | Performance Max asset group short description | 2026-12-05 | F1631–F1634 |
| Maximum characters per voice-over message | 150 characters | Audio ads with voice-over | 2026-12-05 | F1635, F1636 |
| Maximum description characters | 90 characters | Responsive search ad descriptions | 2026-12-05 | F1637 |
| Maximum file size for logo and image assets | 5,120 KB | Horizontal 4:1 logos, square 1:1 images and logos, horizontal 1.91:1 images | 2026-12-05 | F1515, F1520, F1638, F1639 |
| Maximum file size, Display Network image ads | 150 KB | Animated and non-animated Display Network image ads, including country sizes | 2026-12-05 | F1402, F1640–F1646 |
| Maximum files in interstitial media bundle | 512 files | Interstitial HTML5 media bundles; folders do not count | 2026-12-05 | F1647 |
| Maximum headline characters | 30 characters | Responsive search ad headlines | 2026-12-05 | F1648 |
| Maximum headlines per asset group | 15 headlines | Performance Max asset group | 2026-12-05 | F1433, F1493, F1590, F1591, F1627, F1649 |
| Maximum HTML5 and AMPHTML ZIP file size | 600 KB | HTML5 ad ZIPs and compressed AMPHTML ZIPs | 2026-12-05 | F1650, F1651 |
| Maximum HTML5 assets per App campaign ad group | 20 HTML5 assets | App campaign ad group, mobile game marketers | 2026-12-05 | F1652 |
| Maximum HTML5 assets per type | 20 assets | Ads with asset types, where applicable | 2026-12-05 | F1653 |
| Maximum image asset file size | 5 MB | Image assets in .jpg or .png format | 2026-12-05 | F1183, F1654, F1655 |
| Maximum image assets in Performance Max | 20 image assets | Performance Max campaigns, with varied content and aspect ratios | 2026-12-05 | F1656 |
| Maximum image assets per App campaign ad group | 20 image assets | App campaign ad group; diverse asset sets | 2026-12-05 | F1652, F1657 |
| Maximum image assets per type | 20 assets | Ads with asset types, where applicable | 2026-12-05 | F1653 |
| Maximum image file size | 5,120 KB | Performance Max image and logo assets | 2026-12-18 | F1321, F1323, F1512, F1514, F1518, F1519, F1600, F1658–F1661, F3766 |
| Maximum images per aspect ratio | 20 images | Performance Max image assets, per image type | 2026-12-05 | F1514, F1661, F1662 |
| Maximum images per Performance Max asset group | 15 images | Performance Max asset group, total images. **Pages disagree**; this figure: Google page `15864535` | 2026-12-05 | F1663 |
| Maximum images per Performance Max asset group | 20 images | Performance Max asset group, total images. **Pages disagree**; this figure: Google page `10724748, 14104727` | 2026-12-05 | F1433, F1664 |
| Maximum images, videos and HTML5 assets per ad group | 20 each | App campaign ad group; 20 each of images, videos and HTML5 assets | 2026-12-05 | F1665 |
| Maximum interstitial HTML5 asset size | 5.2 MB | Interstitial sizes 320x480 and 480x320 in App campaigns | 2026-12-05 | F1666 |
| Maximum length of skippable in-stream source video | 3 minutes | Skippable in-stream ads; source videos under this length | 2026-12-05 | F1258 |
| Maximum logos per asset group | 5 logos | Performance Max asset group, total logos | 2026-12-05 | F1433, F1518, F1519, F1659, F1660, F1667, F1668 |
| Maximum long headlines per asset group | 5 long headlines | Performance Max asset group | 2026-12-05 | F1628–F1630, F1649 |
| Maximum path field characters | 15 characters | Responsive search ad path fields | 2026-12-05 | F1637 |
| Maximum sitelinks at account level | 20 sitelinks | Account-level sitelinks, optional | 2026-12-05 | F1669 |
| Maximum text assets per App campaign ad group | 10 text assets | App campaign ad group | 2026-12-05 | F1652 |
| Maximum text assets per type | 4 assets | Ads with asset types, where applicable | 2026-12-05 | F1653 |
| Maximum video assets per App campaign ad group | 20 video assets | App campaign ad group; diverse asset sets | 2026-12-05 | F1652, F1657 |
| Maximum video assets per type | 20 assets | Ads with asset types, where applicable | 2026-12-05 | F1653 |
| Maximum video file size | 256 GB | Skippable in-stream video ads and Demand Gen square video | 2026-12-05 | F1670, F1671 |
| Maximum video length, Performance Max | 60 seconds | Square 1:1 and horizontal 16:9 video assets | 2026-12-05 | F1672–F1675 |
| Maximum videos per Performance Max asset group | 15 videos | Performance Max asset group, all video types. **Pages disagree**; this figure: Google page `10724748, 14143250`; the Google Ads API asset requirements page also gives up to 15 | 2026-12-18 | F1672–F1675, F3771 |
| Maximum videos per Performance Max asset group | 5 videos | Performance Max asset group, all video types. **Pages disagree**; this figure: Google page `14104727, 15864535` | 2026-12-05 | F1433, F1676 |
| Maximum videos per Performance Max asset group | 5 | Performance Max asset group, all video types. **Pages disagree**; this figure: Google page `14528220, 15865151, 15865235, 18857492` | 2026-12-05 | F1677–F1680 |
| Maximum voice-over messages per audio ad | 5 messages | Audio ads with voice-over | 2026-12-05 | F1635 |
| Media assets in AMPHTML ZIP bundle, maximum | 39 media assets | AMPHTML ad ZIP bundles, plus one HTML primary asset | 2026-12-05 | F1681 |
| Media bundles per Performance Max asset group, maximum | 1 media bundle | Google Ads API (Performance Max asset group); the bundle must be under 150 KB | 2026-12-18 | F3772 |
| Minimum accepted YouTube video resolution by orientation | 1280 x 720 horizontal, 720 x 1280 vertical, 480 x 480 square pixels | YouTube video ad files | 2026-12-05 | F1682 |
| Minimum ads per ad group | 3 ads | All ad groups (so Google Ads can optimize messaging) | 2026-12-05 | F1683 |
| Minimum asset types recommended | 4 asset types | Search campaigns or the account | 2026-12-05 | F1684 |
| Minimum days running ads before image generation access | 30 days | Manually prompted or own-prompt image generation; account must be active | 2026-12-05 | F1685, F1686 |
| Minimum description ideas per ad group | 1 description | App campaign ad group, minimum creative assets | 2026-12-05 | F1687, F1688 |
| Minimum descriptions for Excellent video ad strength | 2 descriptions | Video ads, Excellent Ad Strength | 2026-12-05 | F1689 |
| Minimum descriptions per asset group | 2 descriptions | Performance Max asset group | 2026-12-18 | F1431, F1432, F3765 |
| Minimum HD video size, horizontal | 1280x720 pixels | HD video, horizontal | 2026-12-05 | F1690 |
| Minimum HD video size, square | 480x480 pixels | HD video, square | 2026-12-05 | F1690 |
| Minimum HD video size, vertical | 720x1280 pixels | HD video, vertical | 2026-12-05 | F1690 |
| Minimum headline ideas per ad group | 2 headlines | App campaign ad group, minimum creative assets | 2026-12-05 | F1687, F1688 |
| Minimum headlines for Excellent video ad strength | 2 headlines | Video ads, Excellent Ad Strength | 2026-12-05 | F1689 |
| Minimum headlines required per asset group | 3 headlines | Performance Max asset group | 2026-12-05 | F1590, F1591 |
| Minimum horizontal video length, skippable in-stream and in-feed | 5 seconds | Skippable in-stream and in-feed ads | 2026-12-05 | F1691 |
| Minimum horizontal video resolution | 1280 x 720 pixels | Video ads, minimum 720p horizontal | 2026-12-05 | F1692–F1694 |
| Minimum image assets per ad group | 1 image | App campaign ad group, minimum creative assets | 2026-12-05 | F1687 |
| Minimum in-feed video resolution, horizontal | 1280x720 pixels | In-feed video ads | 2026-12-05 | F1695 |
| Minimum in-feed video resolution, square | 480x480 pixels | In-feed video ads | 2026-12-05 | F1692–F1695 |
| Minimum in-feed video resolution, vertical | 720x1280 pixels | In-feed video ads | 2026-12-05 | F1695 |
| Minimum length of skippable in-stream ads | 7 seconds | Skippable in-stream ads | 2026-12-05 | F1696 |
| Minimum long headlines for Excellent video ad strength | 2 long headlines | Video ads, Excellent Ad Strength | 2026-12-05 | F1689 |
| Minimum long headlines per asset group | 1 long headline | Performance Max asset group | 2026-12-05 | F1628, F1630 |
| Minimum long headlines required | at least one | Long headlines | 2026-12-05 | F1609 |
| Minimum responsive search ads per ad group with Good or Excellent strength | 2 ads | Responsive search ads, each with a unique final URL | 2026-12-05 | F1697 |
| Minimum SD video size, horizontal | 640x480 pixels | SD video, horizontal | 2026-12-05 | F1698 |
| Minimum SD video size, square | 480x480 pixels | SD video, square | 2026-12-05 | F1698 |
| Minimum SD video size, vertical | 480x640 pixels | SD video, vertical | 2026-12-05 | F1698 |
| Minimum square 1:1 image size | 300 x 300 pixels | Performance Max square image assets | 2026-12-05 | F1658, F1661 |
| Minimum standard definition resolution | 640x480 horizontal, 480x640 vertical pixels | Standard definition video ads | 2026-12-05 | F1699 |
| Minimum vertical video resolution | 720 x 1280 pixels | Video ads, minimum 720p vertical | 2026-12-05 | F1692–F1694 |
| Minimum video asset length | 10 seconds | Video assets in store-goal and related campaigns | 2026-12-05 | F1700, F1701 |
| Minimum video assets per ad group | 1 video | App campaign ad group, minimum creative assets | 2026-12-05 | F1687 |
| Minimum video length | 10 seconds | Horizontal, vertical and square uploaded video assets, including Performance Max | 2026-12-18 | F1702–F1704, F3771 |
| Minimum video length to crop or trim | 5 seconds | Demand Gen uploaded videos | 2026-12-05 | F1705 |
| Minimum video length, Performance Max and YouTube | 10 seconds | Performance Max video assets; Video action and YouTube video ads | 2026-12-05 | F1672–F1675, F1706–F1708 |
| Minimum YouTube thumbnail size | 1280 x 640 pixels | YouTube thumbnails, minimum | 2026-12-05 | F1709 |
| Mobile app responsive search ad descriptions, maximum | 4 | Mobile app responsive search ads | 2026-12-05 | F1710 |
| Mobile app responsive search ad descriptions, minimum | 2 | Mobile app responsive search ads | 2026-12-05 | F1710 |
| Mobile app responsive search ad headlines, maximum | 15 | Mobile app responsive search ads | 2026-12-05 | F1711 |
| Mobile app responsive search ad headlines, minimum | 3 | Mobile app responsive search ads | 2026-12-05 | F1711 |
| Mobile call-to-action and product feed appear after | 5 seconds | Masthead on mobile | 2026-12-05 | F1712 |
| Mobile video Masthead external CTA appearance time | 5 seconds | Mobile video Masthead ads | 2026-12-05 | F1713 |
| Multi-asset prompt project, descriptions generated | 9 | Asset Studio multi-asset prompt projects, descriptions up to 90 characters | 2026-12-05 | F1419 |
| Multi-asset prompt project, headlines generated | 9 | Asset Studio multi-asset prompt projects, headlines up to 30 characters | 2026-12-05 | F1419 |
| Multi-asset prompt project, images generated | 15 | Asset Studio multi-asset prompt projects in square, horizontal and vertical ratios | 2026-12-05 | F1714 |
| Multi-asset prompt project, long headlines generated | 9 | Asset Studio multi-asset prompt projects, long headlines up to 90 characters | 2026-12-05 | F1419 |
| Multi-asset prompt project, PDF creative briefs allowed | 2 | Asset Studio multi-asset prompt projects | 2026-12-05 | F1715 |
| Multi-asset prompt project, video concepts generated | 3 | Asset Studio multi-asset prompt projects, choose 1 for full video | 2026-12-05 | F1716 |
| Muted inline Masthead playback length, maximum | 30 seconds | Muted inline Masthead video; focused or immersive playback not capped | 2026-12-05 | F1717 |
| Navratri occasion date range | Sep 15 to Oct 31 | Occasion-specific promotion assets | 2026-12-05 | F1718 |
| New Year's occasion date range | Dec 1 to Feb 28 | Occasion-specific promotion assets | 2026-12-05 | F1719 |
| Non-skippable ad length, allowlisted accounts | 20 seconds | Allowlisted accounts in approved markets | 2026-12-05 | F1720, F1721 |
| Non-skippable audio ad duration | 6 to 15 seconds | Audio ads, non-skippable option | 2026-12-05 | F1355 |
| Non-skippable in-stream ad length range by subtype | 15-60 seconds | Non-skippable in-stream ads, depending on subtype | 2026-12-05 | F1265 |
| Non-skippable in-stream ad length, maximum | 15 seconds | Non-skippable in-stream ads. **Pages disagree**; this figure: Google page `2616016, 6340491` | 2026-12-05 | F1722, F1723 |
| Non-skippable in-stream ad length, maximum | 15-20 seconds | Non-skippable in-stream ads. **Pages disagree**; this figure: Google page `2375497` | 2026-12-05 | F1258 |
| Non-skippable in-stream ad length, maximum | 15, 30 or 60 seconds | Non-skippable in-stream ads. **Pages disagree**; this figure: Google page `6030919` | 2026-12-05 | F1724 |
| Non-skippable in-stream ad length, maximum | 30 seconds | Non-skippable in-stream ads. **Pages disagree**; this figure: Google page `2375497` | 2026-12-05 | F1725 |
| Non-skippable in-stream ad length, maximum | 60 seconds | Non-skippable in-stream ads. **Pages disagree**; this figure: Google page `14361818, 2375464` | 2026-12-05 | F1726, F1727 |
| Non-skippable in-stream ads, maximum length | 20 seconds | Non-skippable in-stream ads, maximum length in mixed formats | 2026-12-05 | F1728 |
| Non-skippable in-stream ads, recommended maximum length | 30 seconds | Non-skippable in-stream ads, recommended maximum length | 2026-12-05 | F1729 |
| Non-skippable in-stream lengths available on YouTube TV | 15, 30 and 60 seconds | Buyable YouTube TV non-skippable in-stream ads | 2026-12-05 | F1730, F1731 |
| Non-skippable reach subtype in-stream ad length | 15 seconds | Non-skippable reach subtype, which uses bumper and 15-second non-skippable in-stream ads | 2026-12-05 | F1732 |
| Norway netboard ad size | 580x400 pixels | Display ads in Norway | 2026-12-05 | F1646 |
| Occasion promotion asset must be created or edited within, to be eligible | 6 months | Occasion-specific promotion assets, from occasion start date | 2026-12-05 | F1733 |
| Optional headline, maximum | 30 characters | Video reach ads | 2026-12-05 | F1297 |
| Orientation required for 30-second video assets | horizontal | 30-second video assets; square or vertical assets will not run | 2026-12-05 | F1734–F1736 |
| Original ad group pause during automatic upgrade | 7 days | In-stream only and non-skippable ad groups upgraded to multi-format | 2026-12-05 | F1737–F1739 |
| Overlaid text on images, keep under | 20% | Image ads, to avoid Misleading Ad Design flags | 2026-12-05 | F1740 |
| Overlay position in a long Shorts ad | 170 seconds | Long Shorts ads, watch page overlay | 2026-12-05 | F1741 |
| Parent's Day occasion date range | Apr 15 to Aug 1 | Occasion-specific promotion assets | 2026-12-05 | F1742 |
| Passover occasion date range | Feb 15 to May 1 | Occasion-specific promotion assets | 2026-12-05 | F1743 |
| Path1 or path2 length | 15 characters | Google Ads API (ads) | 2026-12-17 | F1744 |
| Pause ad image file size, maximum | 2 MB | YouTube Pause ad images | 2026-12-05 | F1745 |
| Performance Max headlines, maximum count | 15 | Performance Max asset groups | 2026-12-05 | F1680, F1746–F1748 |
| Performance Max headlines, maximum length | 30 characters | Performance Max asset groups | 2026-12-05 | F1746, F1747 |
| Performance Max images, maximum count | 20 | Performance Max campaigns and asset groups | 2026-12-05 | F1680, F1749 |
| Performance Max images, maximum count per asset group | 15 | Performance Max asset groups | 2026-12-05 | F1750, F1751 |
| Performance Max logos, maximum count | 5 | Performance Max asset groups | 2026-12-05 | F1752 |
| Performance Max text assets, short descriptions count | 5 | Performance Max text assets, descriptions | 2026-12-05 | F1748 |
| Performance Max video assets, minimum count | 3 | Performance Max video assets, including one vertical and one square | 2026-12-05 | F1753 |
| Poland billboard ad size | 750x100 pixels | Display ads in Poland | 2026-12-05 | F1644 |
| Poland double billboard ad size | 750x200 pixels | Display ads in Poland | 2026-12-05 | F1642 |
| Poland triple billboard ad size | 750x300 pixels | Display ads in Poland | 2026-12-05 | F1643 |
| Portrait HTML5 ad size (ad.size tag) | 320 x 480 pixels | Portrait HTML5 ads | 2026-12-05 | F1754 |
| Portrait marketing image (4:5), minimum size, Performance Max | 480 x 600 pixels | Google Ads API (Performance Max asset group); recommended 960 x 1200 | 2026-12-18 | F3769 |
| Portrait marketing images (4:5) per Performance Max asset group, maximum | 20 images | Google Ads API (Performance Max asset group), optional | 2026-12-18 | F3769 |
| Pre-generated videos, default selected count | 3 | Pre-generated suggested videos | 2026-12-05 | F1755 |
| Pre-generated videos, required generic texts minimum | 2 | Pre-generated videos, 1 headline and 1 description | 2026-12-05 | F1756 |
| Price asset header and description length, maximum | 25 characters | Price assets; mobile may shorten | 2026-12-05 | F1757 |
| Price asset items, minimum | 3 items | Price assets | 2026-12-18 | F1758, F3751 |
| Price asset offerings per asset, maximum | 8 | Google Ads API (price asset); the Help row gives a minimum of 3 items | 2026-12-18 | F3751 |
| Product image aspect ratio for coverage, range | 0.6 to 1.4 aspect ratio | Masthead product images | 2026-12-05 | F1759 |
| Product image, minimum size | 500 x 500 pixels | Merchant Center product images under new image size requirements | 2026-12-05 | F1760 |
| Product images selected in a Shorts image ad | 4 product images | Shorts product image ad format | 2026-12-05 | F1761 |
| Product video aspect ratio, recommended values | 9:16, 16:9, 1:1 | Merchant Center product videos | 2026-12-05 | F1762 |
| Product video file size, maximum | 500 MB | Merchant Center product video files | 2026-12-17 | F1763, F1764 |
| Product video length, range | 6 to 240 seconds | Merchant Center product videos | 2026-12-05 | F1765 |
| Promotion asset auto-paused if not modified | 6 months | Promotion assets | 2026-12-05 | F1766 |
| Promotion detail text lines shown, maximum | 2 lines | Promotion assets | 2026-12-05 | F1767 |
| Promotion text run length, recommended maximum | 6 months | Responsive display ad promotion text; use short headline for always-on text | 2026-12-05 | F1768 |
| QR code appears in non-skippable in-stream ads after | 5 seconds | YouTube Select and Reservation non-skippable in-stream ads | 2026-12-05 | F1769 |
| Recommended 1080p horizontal resolution | 1920 x 1080 pixels | Video ads, horizontal | 2026-12-05 | F1770–F1772 |
| Recommended 1080p square resolution | 1080 x 1080 pixels | Video ads, square | 2026-12-05 | F1770, F1772 |
| Recommended 1080p vertical resolution | 1080 x 1920 pixels | Video ads, vertical | 2026-12-05 | F1770, F1772 |
| Recommended ad length for Digital Video plus TV reports | 15 or 30 seconds | Digital Video campaigns for Digital Video + Traditional TV reports | 2026-12-05 | F1773 |
| Recommended ads per ad group | 3 to 5 ads | Ad groups, so optimized ad serving has enough options | 2026-12-05 | F1774 |
| Recommended aspect ratio for Shorts ads | 9:16 | Vertical video assets for Shorts ads | 2026-12-05 | F1775, F1776 |
| Recommended aspect ratio, vertical | 9:16 | Video ads | 2026-12-05 | F1777 |
| Recommended business data encoding | UTF-8 | Business data uploads | 2026-12-05 | F1271 |
| Recommended combined headline length to avoid truncation | 33 characters | Expanded text ads, combined headline text, most Latin-script languages | 2026-12-05 | F1778 |
| Recommended companion banner size, desktop | 300 x 60 pixels | Companion banners for desktop | 2026-12-05 | F1779 |
| Recommended description length in campaign setup | 90 characters | Multi-format and Shorts ads at campaign setup | 2026-12-05 | F1780, F1781 |
| Recommended descriptions per asset group | 4 descriptions | Performance Max asset group; 4 or more recommended | 2026-12-05 | F1431, F1432 |
| Recommended display sizes | 300x250, 336x280, 728x90 pixels | Uploaded Display ads, recommended sizes | 2026-12-05 | F1782 |
| Recommended display URL paths | 2 paths | Performance Max display URL paths. **Similar rows give different figures**; this figure: Google page `14143250, 15995647, 17091269` | 2026-12-05 | F1446, F1450, F1452 |
| Recommended enabled ad assets, minimum | 3 ad assets | Ads | 2026-12-05 | F1783 |
| Recommended feed image size, square | 300 by 300 pixels | Business data feed images for App and Custom template campaigns | 2026-12-05 | F1784, F1785 |
| Recommended headline length in campaign setup | 40 characters | Multi-format and Shorts ads at campaign setup (recommended, not a maximum) | 2026-12-05 | F1780, F1781 |
| Recommended headlines for responsive search ads | 8 to 10 headlines | Responsive search ads | 2026-12-05 | F1786 |
| Recommended headlines per asset group | 11 headlines | Performance Max asset group; 11 or more recommended | 2026-12-05 | F1590, F1591 |
| Recommended horizontal 1.91:1 images | 4 images | Performance Max asset group | 2026-12-05 | F1512, F1514 |
| Recommended horizontal video length for efficient reach | 6 seconds | Efficient reach, horizontal video | 2026-12-05 | F1787 |
| Recommended horizontal video length for efficient reach or video set | 15 seconds | Efficient reach and recommended video sets, horizontal | 2026-12-05 | F1787, F1788 |
| Recommended horizontal video length, video set | 60 to 180 seconds | Recommended video set, at least one horizontal video | 2026-12-05 | F1788 |
| Recommended horizontal video size | 1920x1080 pixels | Horizontal 16:9 video | 2026-12-05 | F1789, F1790 |
| Recommended image aspect ratio range | 4:5.5 and 4:4 | YouTube Pause ad images; avoid extreme ratios | 2026-12-05 | F1791 |
| Recommended images in an asset set | 20 images | App campaign asset set with varied aspect ratios and sizes | 2026-12-05 | F1792 |
| Recommended in-feed aspect ratio, horizontal | 16:9 | In-feed video ads | 2026-12-05 | F1185, F1777, F1793 |
| Recommended in-feed aspect ratio, square | 1:1 | In-feed video ads | 2026-12-05 | F1185, F1777, F1793 |
| Recommended in-feed video file format | MPG | In-feed video ads | 2026-12-05 | F1186 |
| Recommended in-feed video resolution, horizontal | 1920x1080 pixels | In-feed video ads | 2026-12-05 | F1794 |
| Recommended in-feed video resolution, square | 1080x1080 pixels | In-feed video ads | 2026-12-05 | F1794 |
| Recommended in-feed video resolution, vertical | 1080x1920 pixels | In-feed video ads | 2026-12-05 | F1794 |
| Recommended landscape logo size | 1200 x 300 pixels | Responsive display ad logos | 2026-12-05 | F1795 |
| Recommended landscape video aspect ratio | 16:9 | Video and App campaign videos | 2026-12-05 | F1796, F1797 |
| Recommended length, action-oriented vertical video | 10 to 30 seconds | Action-oriented ads, vertical videos | 2026-12-05 | F1798 |
| Recommended length, awareness and action video | 15 to 20 seconds | Video ads for awareness and action | 2026-12-05 | F1799 |
| Recommended length, consideration video | 2:00 to 3:00 minutes | Video ads for consideration | 2026-12-05 | F1799 |
| Recommended long headlines per asset group | 2 long headlines | Performance Max asset group; 2 or more recommended | 2026-12-05 | F1628, F1630 |
| recommended Maximum blank space in image asset | 80% | Image assets | 2026-12-05 | F1800 |
| Recommended maximum descriptions per ad group | 5 descriptions | App campaign ad group, diverse asset set | 2026-12-05 | F1657, F1688 |
| Recommended maximum headlines per ad group | 5 headlines | App campaign ad group, diverse asset set | 2026-12-05 | F1657, F1688 |
| recommended Maximum overlaid element coverage of image | 20% | Image ads, text or logos overlaid, surface area | 2026-12-05 | F1801 |
| recommended Maximum video length for Excellent image ad strength | 3 minutes | Video assets for Excellent Ad Strength | 2026-12-05 | F1802 |
| Recommended maximum video length, skippable in-stream | 3 minutes | Skippable in-stream video ads; shorter videos typically perform better | 2026-12-05 | F1803 |
| Recommended minimum ads per ad group | 3 ads | Search ad groups | 2026-12-05 | F1804–F1808 |
| Recommended minimum creative variants | 5 variants | Campaigns where possible; alternatively add sitelinks | 2026-12-05 | F1809 |
| Recommended minimum descriptions | 4 descriptions | Text asset descriptions, 4 or more recommended | 2026-12-05 | F1407 |
| Recommended minimum headlines | 11 headlines | Text asset headlines, 11 or more recommended | 2026-12-05 | F1491 |
| recommended Minimum image assets per asset group | 7 images | Performance Max asset group | 2026-12-05 | F1810 |
| recommended Minimum image assets per Performance Max asset group | 7 images | Performance Max asset groups | 2026-12-05 | F1536, F1811 |
| recommended Minimum landscape images per asset group | 3 images | Performance Max asset group | 2026-12-05 | F1810 |
| Recommended minimum long headlines | 2 headlines | Long headlines, 2 or more recommended | 2026-12-05 | F1609 |
| Recommended minimum Performance Max descriptions | 5 descriptions | Performance Max text assets | 2026-12-05 | F1812 |
| Recommended minimum Performance Max headlines | 15 headlines | Performance Max text assets, mix of short and long | 2026-12-05 | F1812 |
| recommended Minimum portrait images per asset group | 1 image | Performance Max asset group | 2026-12-05 | F1810 |
| recommended Minimum square images per asset group | 3 images | Performance Max asset group | 2026-12-05 | F1810 |
| recommended Minimum text assets per asset group | 20 text assets | Performance Max asset group; 15 headlines and 5 descriptions | 2026-12-05 | F1810 |
| recommended Minimum text assets per Performance Max asset group | 20 text assets | Performance Max asset groups | 2026-12-05 | F1811 |
| recommended Minimum Valid AMP click rate for a valid landing page | 100% | Landing pages using AMP | 2026-12-05 | F1813 |
| recommended Minimum video assets per asset group | 1 video asset | Asset group, own or made with the video creation tool | 2026-12-05 | F1814 |
| recommended Minimum video assets per Performance Max asset group | 1 video asset | Performance Max asset groups | 2026-12-05 | F1811 |
| recommended Minimum video length with video enhancements (more than) | 5 seconds | Video assets when video enhancements are enabled | 2026-12-05 | F1815 |
| Recommended number of assets for almost all advertisers | 3 assets | Sitelink, callout and structured snippet assets | 2026-12-05 | F1816 |
| Recommended page title and headline length | 60 or 90 characters | Dynamic Search Ads headlines taken from website page titles | 2026-12-05 | F1817 |
| Recommended Pause ad image width and height | 1080 to 1350 pixels | YouTube Pause ad images | 2026-12-05 | F1818 |
| Recommended product image aspect ratio, Masthead feeds | 1:1 | Masthead product feeds | 2026-12-05 | F1819 |
| Recommended product image ratio | 1:1 | Product images in Shopping ads, for best ad coverage | 2026-12-05 | F1820 |
| Recommended separate text lines in an asset set | 4 lines of text | App campaign asset set | 2026-12-05 | F1792 |
| Recommended Shorts video length range | 10-60 seconds | YouTube Shorts ads | 2026-12-05 | F1821, F1822 |
| Recommended Shorts video length, under | 60 seconds | YouTube Shorts ads, recommended to be under this length | 2026-12-05 | F1823 |
| Recommended sitelinks | 6 sitelinks | Performance Max, per campaign (aim) and account level (recommended) | 2026-12-05 | F1669, F1824 |
| Recommended square 1:1 image size | 1200 x 1200 pixels | Performance Max square image assets | 2026-12-05 | F1658, F1661 |
| Recommended square 1:1 images | 4 images | Performance Max asset group | 2026-12-05 | F1658, F1661 |
| Recommended square logo size | 1200 x 1200 pixels | Responsive display ad logos | 2026-12-05 | F1825 |
| Recommended square video aspect ratio | 1:1 | Video and App campaign videos | 2026-12-05 | F1796, F1797 |
| Recommended square video size | 1080x1080 pixels | Square video | 2026-12-05 | F1670, F1790 |
| Recommended vertical 4:5 images | 2 images | Performance Max asset group | 2026-12-05 | F1662, F1826 |
| Recommended vertical 4:5 video size | 1080x1350 pixels | Vertical 4:5 video, HD | 2026-12-05 | F1827 |
| Recommended vertical 9:16 video size | 1080x1920 pixels | Vertical 9:16 video, YouTube Shorts | 2026-12-05 | F1790, F1828 |
| Recommended vertical video aspect ratio | 2:3 | Video and App campaigns, vertical video. **Pages disagree**; this figure: Google page `9441180` | 2026-12-05 | F1797 |
| Recommended vertical video aspect ratio | 9:16 | Video and App campaigns, vertical video. **Pages disagree**; this figure: Google page `9128498` | 2026-12-05 | F1796, F1829 |
| Recommended vertical video length for efficient reach | 6 to 60 seconds | Efficient reach, vertical video | 2026-12-05 | F1787 |
| Recommended vertical video length, video set | 10 to 60 seconds | Recommended video set, at least one vertical video | 2026-12-05 | F1788 |
| Recommended video asset length | 10 to 30 seconds | Video assets in App campaigns | 2026-12-05 | F1830 |
| Recommended video count, square and horizontal | 1 video | Performance Max asset group, each video type | 2026-12-05 | F1672–F1675 |
| Recommended video file format | .MPG | Video uploads (MPEG-2 or MPEG-4) | 2026-12-05 | F1831 |
| Recommended video file format | .MPG (MPEG-2 or MPEG-4) | Video ads in video views campaigns | 2026-12-05 | F1832 |
| Recommended video length | 15 seconds | Video ads on YouTube (Video action campaigns) | 2026-12-05 | F1708 |
| Recommended video resolution | 1080p | Video ads | 2026-12-05 | F1790 |
| Recommended videos in an asset set | 20 videos | App campaign asset set with varied aspect ratios and sizes | 2026-12-05 | F1792 |
| Recommended YouTube thumbnail aspect ratio | 16:9 aspect ratio | YouTube thumbnails | 2026-12-05 | F1833 |
| Recommended YouTube thumbnail size | 1280 x 720 pixels | YouTube thumbnails, recommended | 2026-12-05 | F1709 |
| Recommended YouTube video format | MPG | YouTube video ads; MPEG-2 or MPEG-4 encoding | 2026-12-05 | F1834 |
| Reference images per style reference generation, maximum | 5 reference images | AI style reference image generation | 2026-12-05 | F1835 |
| Related videos per Video campaign | 2 to 5 videos | Video campaign related video list | 2026-12-05 | F1836, F1837 |
| Related videos shown below a video ad | 2 to 5 videos | Video campaigns | 2026-12-05 | F1838 |
| Required encoding for non-ASCII characters in HTML5 ads | UTF-8 | HTML5 ads | 2026-12-05 | F1839 |
| Required HTML5 meta tag values for Performance Max | productType dynamic and vertical RETAIL | HTML5 ads for Performance Max campaigns | 2026-12-05 | F1840 |
| Required HTML5 tags in non-Web-Designer ads | DOCTYPE declaration, html and body tags, and an ad.size meta tag | Non-Web-Designer HTML5 ads | 2026-12-05 | F1841 |
| Required landing page HTTP status | 200 OK | Landing pages; 403, 404 or other errors should not appear | 2026-12-05 | F1842 |
| Required video file format on YouTube | .MPG | Video assets for YouTube; MPEG-2 or MPEG-4 in .MPG | 2026-12-05 | F1843 |
| Reservation skippable in-stream ad length, maximum | 6 minutes | Reservation campaigns, skippable in-stream ads | 2026-12-05 | F1844 |
| Reservation skippable in-stream ad length, minimum | 12 seconds | Reservation campaigns, skippable in-stream ads | 2026-12-05 | F1844 |
| Responsive display 4:1 logo, minimum size | 512 x 128 pixels | Responsive display 4:1 logos | 2026-12-05 | F1845 |
| Responsive display 4:1 logo, recommended size | 1200 x 300 pixels | Responsive display 4:1 logos | 2026-12-05 | F1845 |
| Responsive display 4:1 logos, number allowed | 1 to 5 | Responsive display 4:1 logos | 2026-12-05 | F1845 |
| Responsive display ad 4:1 logo, minimum size | 512 x 128 pixels | Google Ads API (responsive display ad); aspect ratio 4:1 plus or minus 1% | 2026-12-18 | F3759 |
| Responsive display ad ads per ad group, recommended count | 3 to 4 | Responsive display ad ad groups | 2026-12-05 | F1846 |
| Responsive display ad business name, maximum display width | 25 | Google Ads API (responsive display ad) | 2026-12-18 | F3754 |
| Responsive display ad call to action text, maximum display width | 30 | Google Ads API (responsive display ad) | 2026-12-18 | F3754 |
| Responsive display ad description length, maximum | 90 characters | Responsive display ads. **Similar rows give different figures**; this figure: Google page `17090561, 9050310` | 2026-12-05 | F1423, F1847 |
| Responsive display ad description length, maximum | 90 characters | Google Ads API (responsive display ad) | 2026-12-18 | F3756 |
| Responsive display ad description length, recommended maximum | 80 characters | Responsive display ads | 2026-12-05 | F1848, F1849 |
| Responsive display ad descriptions, maximum | 5 | Responsive display ads. **Similar rows give different figures**; this figure: Google page `7005917, 9050310` | 2026-12-05 | F1847, F1850 |
| Responsive display ad descriptions, minimum | 1 | Responsive display ads | 2026-12-05 | F1850 |
| Responsive display ad headline length, maximum | 30 characters | Google Ads API (responsive display ad) | 2026-12-18 | F3755 |
| Responsive display ad logos, 4:1 and 1:1 combined, maximum | 5 | Google Ads API (responsive display ad) | 2026-12-18 | F3759 |
| Responsive display ad square marketing image, minimum size | 300 x 300 pixels | Google Ads API (responsive display ad); aspect ratio 1:1 plus or minus 1%; at least one required | 2026-12-18 | F3758 |
| Responsive display ad videos, maximum | 5 videos | Google Ads API (responsive display ad, youtube_videos) | 2026-12-18 | F3760 |
| Responsive display ads per ad group, recommended range | 3 to 4 | Responsive display ads in an ad group to test messages | 2026-12-05 | F1851 |
| Responsive display ads, images allowed | 15 | Responsive display ads, up to 15 images in 3 ratios | 2026-12-05 | F1852 |
| Responsive display business name, maximum length | 25 characters | Responsive display ads | 2026-12-05 | F1853 |
| Responsive display call to action, required count | 1 | Responsive display ads, automated | 2026-12-05 | F1854 |
| Responsive display descriptions, minimum count | 1 description | Responsive display ads | 2026-12-05 | F1436 |
| Responsive display descriptions, number allowed | 1 to 5 | Responsive display ads | 2026-12-05 | F1423 |
| Responsive display headline, maximum length | 30 characters | Responsive display ads | 2026-12-05 | F1855–F1858 |
| Responsive display headlines, number allowed | 1 to 5 | Responsive display ads | 2026-12-05 | F1857 |
| Responsive display horizontal image, minimum size | 600 x 314 pixels | Responsive display horizontal 1.91:1 images | 2026-12-05 | F1859 |
| Responsive display horizontal image, recommended size | 1200 x 628 pixels | Responsive display horizontal 1.91:1 images | 2026-12-05 | F1859 |
| Responsive display horizontal images, number allowed | 1 to 15 | Responsive display horizontal 1.91:1 images | 2026-12-05 | F1859 |
| Responsive display image and logo file size, maximum | 5,120 KB | Responsive display images and logos; other cited pages state 5 MB | 2026-12-05 | F1860–F1863 |
| Responsive display image aspect ratio groups | 3 aspect ratios | Responsive display ads: horizontal, square and vertical | 2026-12-05 | F1864 |
| Responsive display logos per ad, maximum | 5 logos | Responsive display ads | 2026-12-05 | F1865–F1868 |
| Responsive display long headline length, maximum | 90 characters | Responsive display ads | 2026-12-05 | F1869, F1870 |
| Responsive display long headline, required count | 1 | Responsive display ads | 2026-12-05 | F1621 |
| Responsive display marketing images, maximum | 15 images | Responsive display ads | 2026-12-18 | F1864, F1867, F1868, F1871, F3757 |
| Responsive display short headlines, maximum | 5 | Responsive display ads | 2026-12-05 | F1855, F1856, F1858 |
| Responsive display short headlines, minimum | 1 | Responsive display ads | 2026-12-05 | F1856 |
| Responsive display square image, recommended size | 600 x 600 pixels | Responsive display square images | 2026-12-05 | F1872 |
| Responsive display square images, number allowed | 1 to 15 | Responsive display square images | 2026-12-05 | F1872 |
| Responsive display square images, recommended count | 5 | Responsive display square and horizontal images | 2026-12-05 | F1859, F1872 |
| Responsive display square video, number allowed | 1 to 5 | Responsive display square, horizontal and vertical videos | 2026-12-05 | F1873–F1875 |
| Responsive display video, preferred length | 30 seconds | Responsive display square, horizontal and vertical videos | 2026-12-05 | F1873–F1875 |
| Responsive display videos, recommended count | 2 | Responsive display square, horizontal and vertical videos | 2026-12-05 | F1873–F1875 |
| Responsive search ad descriptions, allowed range | 1 to 4 | Responsive search ads | 2026-12-05 | F1418 |
| Responsive search ad descriptions, maximum count | 4 | Responsive search ads | 2026-12-05 | F1404, F1418, F1876, F1877 |
| Responsive search ad headline, maximum length | 30 characters | Responsive search ads; also: Google Ads API (ads) | 2026-12-17 | F1447, F1878–F1881 |
| Responsive search ad headlines in sitelink space, maximum | 2 | Responsive search ads when predicted to improve performance | 2026-12-05 | F1882 |
| Responsive search ad headlines with a keyword, minimum | 2 | Responsive search ads | 2026-12-05 | F1883 |
| Responsive search ad headlines without keywords, minimum | 3 | Responsive search ads | 2026-12-05 | F1884 |
| Responsive search ad headlines, maximum count | 15 | Responsive search ads | 2026-12-05 | F1504, F1876, F1877, F1879–F1881 |
| Responsive search ad headlines, minimum required | 1 | Responsive search ads. **Pages disagree**; this figure: Google page `17092074` | 2026-12-05 | F1879 |
| Responsive search ad headlines, minimum required | 3 | Responsive search ads. **Pages disagree**; this figure: Google page `14528220, 15996555` | 2026-12-05 | F1880, F1881 |
| Responsive search ad headlines, recommended count | 11+ | Responsive search ads | 2026-12-05 | F1880, F1881 |
| Responsive search ads per ad group below which a recommendation appears | 3 responsive search ads | Responsive display ad recommendation, when ad groups have fewer | 2026-12-05 | F1885 |
| Responsive search ads per ad group, recommended count | 2 | Responsive search ads per ad group. **Pages disagree**; this figure: Google page `9921843` | 2026-12-05 | F1886 |
| Responsive search ads per ad group, recommended count | 2 to 3 | Responsive search ads per ad group. **Pages disagree**; this figure: Google page `7507883` | 2026-12-05 | F1887 |
| Retention window for unsaved bulk edit sessions and generated images | 14 days | AI image editor; save generated images to asset library | 2026-12-05 | F1888, F1889 |
| Rosh Hashanah occasion date range | Aug 15 to Nov 1 | Occasion-specific promotion assets | 2026-12-05 | F1890 |
| Saved sessions shown when applying saved assets, window | 14 days | Saved assets dialog in the project | 2026-12-05 | F1891 |
| Scheduled business data upload time increment | 15 minutes | Scheduled business data uploads; start at 0, 15, 30 or 45 minutes | 2026-12-05 | F1892 |
| Search ad descriptions, allowed range | 1 to 5 | Search ads | 2026-12-05 | F1404 |
| Search ad headline, maximum length | 25 characters | Search ads on Search business information page | 2026-12-05 | F1893 |
| Search ad headlines, number required | 1 to 20 | Search ads | 2026-12-05 | F1893 |
| Search final URL, maximum length | 2,048 characters | Search ads, final URL required | 2026-12-05 | F1894, F1895 |
| Search horizontal 1.91:1 image, optional count | up to 20 | Search horizontal 1.91:1 images | 2026-12-05 | F1516 |
| Search horizontal 1.91:1 images, number allowed | up to 20 | Search horizontal 1.91:1 images, optional | 2026-12-05 | F1516 |
| Search spend needed in last 30 days to use image assets | greater than 0 | Image assets; active text ads required | 2026-12-05 | F1896 |
| Search spend window needed to use business information assets | 28 days | Business information assets; also requires completed Advertiser verification | 2026-12-05 | F1897 |
| Search square 1:1 images, number allowed | 1 to 20 | Search square 1:1 images, required | 2026-12-05 | F1898 |
| Search square 1:1 images, recommended count | 1 | Search square 1:1 images, required | 2026-12-05 | F1898 |
| Seconds of no interaction before pause ad shows | 5 seconds | Pause ads on connected TV screens | 2026-12-05 | F1899 |
| Seconds to capture attention at start of video ad | 5 to 10 seconds | Video ads, opening problem statement | 2026-12-05 | F1900 |
| Seconds video must be paused before pause ad shows | 10 seconds | Pause ads on connected TV screens | 2026-12-05 | F1899 |
| Segments selectable from original video when editing trimmed video | 2 segments | Trim video editing, maximum | 2026-12-05 | F1901 |
| Seller rating minimum to show on Search ads | 3.5 stars | Seller ratings with a total below this are not shown on Search ads | 2026-12-05 | F1902 |
| Selling points per ad text, recommended | 1 to 2 selling points | Ad text | 2026-12-05 | F1903 |
| Shareable ad preview link expiry | 14 days | Shareable ad preview links | 2026-12-05 | F1904 |
| Short call-to-action headline, maximum | 15 characters | Video reach ads | 2026-12-05 | F1905 |
| Short descriptions added per asset group | 1 | Performance Max asset groups | 2026-12-05 | F1632, F1633 |
| Short descriptions per asset group | 1 short description | Performance Max asset group | 2026-12-05 | F1631 |
| Short descriptions per asset group, maximum | 1 description | Asset groups | 2026-12-05 | F1634 |
| Short non-skippable length options on YouTube TV | 6 or shorter; 15 or shorter seconds | Non-skippable in-stream ads on YouTube TV | 2026-12-05 | F1906 |
| Shortest headline, at least one at or under this length | 15 characters | Text asset headlines | 2026-12-05 | F1491 |
| Shortform video, maximum length | 10 minutes | YouTube shortform videos | 2026-12-05 | F1907 |
| Shorts ad length | 6 to 60 seconds | Skippable Shorts ads | 2026-12-05 | F1908 |
| Shorts ad minimum length | 5 seconds | YouTube Shorts ads | 2026-12-05 | F1909 |
| Shorts feed play limit, first seconds of video ad | 60 seconds | Shorts video ads on the Shorts feed | 2026-12-05 | F1910 |
| Shorts overlay to continue on watch page | 50 seconds | Shorts video ads on the Shorts feed | 2026-12-05 | F1910 |
| Shorts video ad length, maximum | 3 minutes | YouTube Shorts video ads; longer video plays first 3 minutes then loops | 2026-12-05 | F1911–F1913 |
| Shorts video ad length, recommended maximum | 60 seconds | YouTube Shorts video ads | 2026-12-05 | F1914 |
| Shorts video ad playback before it loops | 180 seconds | Shorts video ads longer than 60 seconds | 2026-12-05 | F1915 |
| Single image ads, descriptions allowed maximum | 5 | Single image Demand Gen ads | 2026-12-05 | F1916 |
| Single image ads, headlines allowed maximum | 5 | Single image Demand Gen ads | 2026-12-05 | F1370 |
| Singles Day occasion date range | Oct 15 to Nov 30 | Occasion-specific promotion assets | 2026-12-05 | F1917 |
| Sitelink description length | 1 to 35 characters | Google Ads API (sitelink asset); both descriptions must be set if either is | 2026-12-18 | F3744 |
| Sitelink link text length, maximum | 25 characters | Sitelink link text | 2026-12-18 | F1918, F3743 |
| Sitelink text, maximum length | 12 characters | Sitelinks in double-width languages such as Chinese, Japanese, Korean | 2026-12-05 | F1919 |
| Sitelink text, maximum length | 25 characters | Sitelinks in standard languages | 2026-12-18 | F1919, F3743 |
| Sitelinks needed for Excellent Ad Strength | 6 sitelinks | Performance Max asset group | 2026-12-05 | F1920 |
| Sitelinks needed for Good or better ad strength, minimum | 6 sitelinks | Responsive search ads, ad group, campaign and account level | 2026-12-05 | F1921 |
| Sitelinks required to show, minimum | 2 | Video campaign ads | 2026-12-05 | F1922 |
| Sitelinks required to show, minimum on desktop and on mobile | 2 | Search and Performance Max ads | 2026-12-05 | F1923 |
| Sitelinks shown, maximum | 4 | Demand Gen ads | 2026-12-05 | F1924 |
| Sitelinks shown, maximum | 4 | Video campaign ads | 2026-12-05 | F1925 |
| Sitelinks shown, maximum on desktop | 6 | Search and Performance Max ads | 2026-12-05 | F1926 |
| Sitelinks shown, maximum on mobile | 8 | Search and Performance Max ads | 2026-12-05 | F1927 |
| Sitelinks with descriptions per ad group and campaign, minimum | 4 sitelinks | Ad groups and campaigns, to maximize performance | 2026-12-05 | F1928 |
| Sitelinks, maximum allowed | 20 | Sitelinks on asset spec page | 2026-12-05 | F1929 |
| Sitelinks, recommended count | 6 | Sitelinks on asset spec page, optional | 2026-12-05 | F1929 |
| Sitelinks, recommended count for high-volume accounts | 6 | Sitelinks with descriptions for high-volume ad groups, asset groups and campaigns | 2026-12-05 | F1930 |
| Sitelinks, recommended minimum | 4 sitelinks | Google Ads sitelinks for ads to show more often; Search campaigns | 2026-12-05 | F1931, F1932 |
| Skippable audio ad duration | 15 to 30 seconds | Audio ads, skippable option | 2026-12-05 | F1355 |
| Skippable in-stream ad length, minimum | 5 seconds | Skippable in-stream ads | 2026-12-05 | F1933 |
| Smart campaign ad images per type, maximum | 3 images | Smart campaign ads: rectangular, square and logo images, 3 of each | 2026-12-05 | F1934 |
| Smart campaign description length, double-width languages | 45 characters | Smart campaign descriptions in double-width languages | 2026-12-05 | F1935 |
| Smart campaign description length, maximum | 90 characters | Smart campaign text ads; one cited page says fewer than 90 | 2026-12-05 | F1935–F1939 |
| Smart campaign descriptions per ad, count | 2 to 4 | Smart campaign text ads | 2026-12-05 | F1936, F1937, F1939, F1940 |
| Smart campaign descriptions shown per ad, maximum | 2 descriptions | Smart campaign text ads | 2026-12-05 | F1941, F1942 |
| Smart campaign headline length, double-width languages | 15 characters | Smart campaign headlines in double-width languages | 2026-12-05 | F1943 |
| Smart campaign headline length, maximum | 30 characters | Smart campaign text ads | 2026-12-05 | F1938, F1944–F1946 |
| Smart campaign headline length, maximum | 30 characters | Smart campaign headlines | 2026-12-05 | F1943 |
| Smart campaign headlines per ad, count | 3 to 15 | Smart campaign text ads | 2026-12-05 | F1944–F1946 |
| Smart campaign headlines shown per ad, maximum | 3 headlines | Smart campaign text ads | 2026-12-05 | F1941, F1942 |
| Smart campaign image file size, maximum | 4.2 MB | Smart campaign ad images | 2026-12-05 | F1947 |
| Smart campaign image minimum size | 600 x 314 pixels | Smart campaign ad images | 2026-12-05 | F1947 |
| Smart campaign image recommended size | 1200 x 628 pixels | Smart campaign ad images | 2026-12-05 | F1947 |
| Songkran occasion date range | Mar 15 to May 1 | Songkran occasion, available in Thai | 2026-12-05 | F1948 |
| Source video length for Trim video | 7 to 300 seconds | Trim video source video | 2026-12-05 | F1949 |
| Sports Lineup non-skippable lengths, maximum or fixed | 6 or shorter, 15 or shorter, 30 and 60 seconds | Eligible YouTube TV Sports Lineup non-skippable in-stream ads | 2026-12-05 | F1950 |
| Square 1:1 image count, minimum | 1 image | Square 1:1 image assets | 2026-12-05 | F1543 |
| Square 1:1 image count, recommended | 4 images | Square 1:1 image assets | 2026-12-05 | F1543 |
| Square 1:1 image, minimum size | 300 x 300 pixels | Square 1:1 images | 2026-12-05 | F1543, F1638 |
| Square 1:1 image, minimum size | 300 x 300 pixels | Square 1:1 images, asset spec page and Search | 2026-12-05 | F1549, F1898 |
| Square 1:1 image, recommended size | 1200 x 1200 pixels | Square 1:1 images | 2026-12-05 | F1543, F1638, F1951 |
| Square 1:1 image, recommended size | 1200 x 1200 pixels | Square 1:1 images, asset spec page and Search | 2026-12-05 | F1549, F1898 |
| Square 1:1 images, number allowed | 4 to 20 | Square 1:1 images, asset spec page | 2026-12-05 | F1549 |
| Square 1:1 images, required minimum count | 4 | Square 1:1 images, asset spec page | 2026-12-05 | F1549 |
| Square 1:1 logo, minimum size | 128 x 128 pixels | Square 1:1 logos | 2026-12-05 | F1639, F1659, F1660 |
| Square 1:1 logo, recommended size | 1200 x 1200 pixels | Square 1:1 logos | 2026-12-05 | F1639, F1659, F1660, F1952 |
| Square image asset aspect ratio, required | 1:1 | Image assets in Search campaigns | 2026-12-05 | F1582, F1583 |
| Square image file size, maximum | 5 MB | Square image, .jpg or .png | 2026-12-05 | F1951 |
| Square image minimum size | 300 x 300 pixels | Responsive display ad square images; one cited page says the image should be greater than this | 2026-12-05 | F1323, F1862, F1953 |
| Square image size, minimum | 300x300 pixels | Square image, .jpg or .png | 2026-12-05 | F1951 |
| Square logo aspect ratio | 1:1 | Uploaded square logos | 2026-12-05 | F1954 |
| Square logo aspect ratio | 1:1 | Responsive display ad logos | 2026-12-05 | F1955 |
| Square logo file size, maximum | 150 KB | Square logo upload | 2026-12-05 | F1952 |
| Square logo minimum size | 128 x 128 pixels | Responsive display ad logos | 2026-12-18 | F1956, F1957, F3759 |
| Square logo size, minimum | 144x144 pixels | Square logo | 2026-12-05 | F1952 |
| Square marketing images (1:1) per Performance Max asset group, allowed range | 1 to 20 images | Google Ads API (Performance Max asset group); per image type, minimum size 300 x 300 | 2026-12-18 | F3767 |
| Square Performance Max image, minimum size | 300 x 300 pixels | Performance Max square image; the page gives it as a minimum size example | 2026-12-05 | F1958 |
| St. Nicholas Day occasion date range | Nov 1 to Dec 31 | Occasion-specific promotion assets | 2026-12-05 | F1959 |
| Standard layout companion videos, maximum | 2 videos | Standard layout on desktop | 2026-12-05 | F1960 |
| Standard non-skippable ad length | 15 seconds | Multi-format non-skippable campaigns, standard ads (Video Reach) | 2026-12-05 | F1721, F1961 |
| Standard Shopping business logo, minimum size | 128 x 128 pixels | Standard Shopping business logos | 2026-12-05 | F1962 |
| Standard Shopping business logo, recommended size | 1200 x 1200 pixels | Standard Shopping business logos | 2026-12-05 | F1962 |
| Store visit goal 1:1 image count, minimum | 1 image | Store visit goal 1:1 image assets | 2026-12-05 | F1542 |
| Store visit goal 1:1 image size, recommended | 314 x 314 pixels | Store visit goal 1:1 image assets | 2026-12-05 | F1542 |
| Structured callouts managed per category, maximum | 6 callouts | Business profile categories | 2026-12-05 | F1963 |
| Structured callouts to select to replace BBB callouts, minimum | 6 callouts | Campaign assets tab | 2026-12-05 | F1964 |
| Structured snippet headers shown at once on computer, maximum | 2 headers | Structured snippets on a computer | 2026-12-05 | F1965 |
| Structured snippet headers shown on mobile and tablet, maximum | 1 header | Structured snippets on mobile and tablet | 2026-12-05 | F1965 |
| Structured snippet value length | 1 to 25 characters | Google Ads API (structured snippet asset) | 2026-12-18 | F3750 |
| Structured snippet value length on mobile campaigns, recommended maximum | 12 characters | Mobile campaigns | 2026-12-05 | F1966 |
| Structured snippet values per asset, allowed range | 3 to 10 | Google Ads API (structured snippet asset); the Help row recommends at least 4 values, which is a recommendation | 2026-12-18 | F3750 |
| Structured snippet values per header, minimum recommended | 4 values | Structured snippets | 2026-12-05 | F1967, F1968 |
| Supported HTML5 asset dimensions | 320x480 portrait, 480x320 landscape pixels | HTML5 assets in App campaigns | 2026-12-05 | F1969 |
| Supported image crop aspect ratios | 1:1, 1.91:1, 4:5 | Images in ad groups | 2026-12-05 | F1581 |
| Supporting videos for Immersive video ads | 2 to 5 videos | Immersive video ads, optional content shelf on TV screens | 2026-12-05 | F1970, F1971 |
| Supporting videos in preview for reservations, range | 2 to 5 videos | Reservations managed by a Google sales representative | 2026-12-05 | F1972 |
| Supporting videos on TV Masthead shelf | 2 to 5 videos | Masthead ads, TV Immersive layout | 2026-12-05 | F1973 |
| Supporting videos, TV Immersive layout, range | 2 to 5 videos | TV Immersive layout content shelf | 2026-12-05 | F1974 |
| Sweden panorama ad size | 980x120 pixels | Display ads in Sweden | 2026-12-05 | F1645 |
| Sweden triple widescreen ad size | 250x360 pixels | Display ads in Sweden | 2026-12-05 | F1641 |
| Text ad description, maximum length | 90 characters | Text ads | 2026-12-05 | F1416, F1417 |
| Text ad descriptions, maximum count | 2 | Text ads | 2026-12-05 | F1417 |
| Text ad headline, maximum length | 30 characters | Text ads | 2026-12-05 | F1975 |
| Text ad headlines, maximum count | 3 | Text ads | 2026-12-05 | F1417, F1975 |
| Text ads per ad group, maximum | 50 text ads | Ad groups | 2026-12-05 | F1976 |
| Text assets descriptions, maximum count | 5 | Text assets | 2026-12-05 | F1422 |
| Text assets descriptions, minimum count | 3 | Text assets | 2026-12-05 | F1422 |
| Text assets descriptions, recommended count | 4 | Text assets | 2026-12-05 | F1422 |
| Text assets, business name maximum length | 25 characters | Text assets | 2026-12-05 | F1977 |
| Text assets, business name required count | 1 | Text assets | 2026-12-05 | F1977 |
| Text coverage on an image, maximum | 20% | Responsive display ad images | 2026-12-05 | F1978 |
| Text length above which it may be shortened on some devices | 25 characters | In-feed video ads on some devices | 2026-12-05 | F1566 |
| Text overlay ad area: bottom portion of video play space | 20% | Text overlay ads in video players or video stream play space | 2026-12-05 | F1979 |
| Things to do product image size, maximum | 4000 x 4000 pixels | Things to do product images | 2026-12-05 | F1980 |
| Things to do product image size, minimum | 300 x 300 pixels | Things to do product images | 2026-12-05 | F1980 |
| Thumbnail file size, maximum | 10 MB | YouTube podcast thumbnails. **Similar rows give different figures**; this figure: Google page `13547298, 17091270` | 2026-12-05 | F1981, F1982 |
| Thumbnail file size, maximum | 2 MB | YouTube video thumbnails. **Similar rows give different figures**; this figure: Google page `13547298` | 2026-12-05 | F1981 |
| Thumbnail file size, maximum for videos | 2 MB | Thumbnails for videos | 2026-12-05 | F1982 |
| Thumbnail size | 1280 x 720 pixels | Thumbnails for videos and podcasts, minimum 1280 x 640 | 2026-12-05 | F1982 |
| Time before judging asset performance | 2-3 weeks | Performance Max assets | 2026-12-05 | F1983 |
| Time before replacing or optimizing low-performing assets | 3-4 weeks | Performance Max assets | 2026-12-05 | F1984, F1985 |
| Time before skippable in-stream ad can be skipped | 5 seconds | Skippable in-stream video ads | 2026-12-05 | F1986 |
| Time for text customization and Final URL changes to take effect | 24-48 hours | Text customization and Final URL setting changes | 2026-12-05 | F1987 |
| Time for viewers to perform HTML5 interactive action | 3 or 4 seconds | HTML5 ads | 2026-12-05 | F1988 |
| Time to grab viewer interest in video ads | 2 to 3 seconds | Video ads, recommended | 2026-12-05 | F1989 |
| Top combinations shown per category | 6 combinations | Top combinations report, image, video and text-only categories | 2026-12-05 | F1990 |
| Total sitelinks per ad group, campaign or account, maximum | 20 sitelinks | Ad group, campaign or account | 2026-12-05 | F1207 |
| Trim video output ad lengths | 6, 10 and 15 seconds | Trim video custom ad lengths, including 15-second non-skippable | 2026-12-05 | F1991 |
| Trimmed videos generated per run, maximum | 4 videos | Trim video automatic generation | 2026-12-05 | F1992 |
| Typical asset preview generation time, maximum | 30 seconds | AI-generated asset preview examples (most generated in under this time) | 2026-12-05 | F1993 |
| Unique descriptions to upload, minimum | 3 | Single image and Connected TV Demand Gen ads | 2026-12-05 | F1421, F1916 |
| Unique headlines to upload, minimum | 3 | Single image, animated product feed, and Connected TV Demand Gen ads | 2026-12-05 | F1230, F1333, F1370 |
| Unique image assets per campaign or ad group, recommended minimum | 4 | Responsive search ads and image assets in Search campaigns | 2026-12-05 | F1994–F1997 |
| Unique image assets, minimum recommended | 4 image assets | Ads with image assets | 2026-12-05 | F1998 |
| Unique images to add at ad group level, minimum | 4 images | Image assets at ad group level | 2026-12-05 | F1999, F2000 |
| Unique images, recommended for Search campaigns | 3 images | Search campaigns | 2026-12-05 | F1932 |
| Unused headlines that can serve as link-based assets, maximum | 2 headlines | Responsive ads | 2026-12-05 | F2001 |
| Unused RSA headlines usable as link-based assets, maximum | 2 headlines | Responsive search ads pointing to the ad final URL | 2026-12-05 | F2002 |
| Update time after removing deprecated text ads | 24-48 hours | Removal of deprecated Expanded Text or Text ads | 2026-12-05 | F2003 |
| Upload format for HTML5 and AMPHTML ads | .ZIP | HTML5 and AMPHTML assets | 2026-12-05 | F1184 |
| Upload lead time for holiday assets | 2 weeks | Holiday assets and asset groups, uploaded so they can be approved | 2026-12-05 | F2004 |
| Uploaded display ad file size, maximum | 150 KB | .jpg, .png or non-animated .gif display ads | 2026-12-05 | F2005 |
| Valentine's Day occasion date range | Jan 15 to Feb 28 | Occasion-specific promotion assets | 2026-12-05 | F2006 |
| Vehicle ad image file size, maximum | 16 MB | Vehicle ads | 2026-12-05 | F2007 |
| Vehicle ad image minimum size | 500 x 500 pixels | Vehicle ads | 2026-12-05 | F2007 |
| Vehicle ad image minimum size from January 31, 2027 | 500 x 500 pixels | Vehicle ads, every product category | 2026-12-05 | F2008 |
| Vehicle ad image recommended size | 1500 x 1500 pixels | Vehicle ads, best performance | 2026-12-05 | F2007, F2009 |
| Vehicle image aspect ratio | 1.78:1 | Vehicle image ads, landscape | 2026-12-05 | F2010 |
| Vehicle image minimum size | 600x337 pixels | Vehicle image ads | 2026-12-05 | F2010 |
| Vehicle image recommended size | 1200x675 pixels | Vehicle image ads | 2026-12-05 | F2010 |
| Vehicle main image angle | 45 degrees | Vehicle ads, front-to-side main image | 2026-12-05 | F2011 |
| Vehicle video aspect ratio | 16:9 | Vehicle video URLs, MP4 or MPG with no audio | 2026-12-05 | F2012 |
| Vehicle video length, maximum | 60 seconds | Vehicle video URLs, MP4 or MPG with no audio | 2026-12-05 | F2012 |
| Vertical 4:5 image, minimum size | 480 x 600 pixels | Vertical 4:5 images | 2026-12-05 | F1541, F1662, F1826, F2013–F2016 |
| Vertical 4:5 image, recommended size | 960 x 1200 pixels | Vertical 4:5 images | 2026-12-05 | F1541, F1662, F1826, F2013–F2016 |
| Vertical 4:5 images, recommended count | 2+ | Vertical 4:5 images on asset spec page, optional | 2026-12-05 | F2016 |
| Vertical 9:16 image size, minimum | 600x1067 pixels | Vertical 9:16 image | 2026-12-05 | F2017 |
| Vertical 9:16 image size, recommended | 1080x1920 pixels | Vertical 9:16 image for YouTube Shorts | 2026-12-05 | F2017 |
| Vertical images, minimum count | 2 images | Vertical 4:5 image asset | 2026-12-05 | F1541, F2014 |
| Vertical video length for YouTube Shorts | 10-60 seconds | YouTube Shorts vertical video ads | 2026-12-05 | F2018, F2019 |
| Vertical video length for YouTube Shorts eligibility | 10 to 60 seconds | Vertical video uploaded for YouTube Shorts eligibility | 2026-12-05 | F2020 |
| Vertical video length, recommended range | 10-to-60 seconds | Brand Lift vertical video type | 2026-12-05 | F1522 |
| Video action call to action, maximum length | 10 characters | Video action campaigns | 2026-12-05 | F2021 |
| Video action campaign video, recommended minimum length | 10 seconds | Video action campaign videos | 2026-12-05 | F2022 |
| Video ad length needed to serve on Shorts | 60 seconds | Video ads longer than this length | 2026-12-05 | F2023 |
| Video asset length, minimum | 10 seconds | Video assets in the ad spec table | 2026-12-05 | F2024 |
| Video assets for full format placement control, minimum count | 3 | Format-specific video assignment | 2026-12-05 | F2025 |
| Video assets recommended per aspect ratio | 2 per landscape and portrait; 1 for square assets | Video assets covering the top aspect ratios | 2026-12-05 | F2026 |
| Video file size, maximum | 256 GB | Video assets across formats | 2026-12-05 | F1603, F1604, F2027–F2029 |
| Video frequency cap value requirement | whole number | Video frequency cap | 2026-12-05 | F2030 |
| Video length in ad groups, minimum | 10 seconds | Videos in ad groups | 2026-12-05 | F2031 |
| Video length minimum, Video Reach campaign ads | 5 seconds | Video Reach campaigns; at least 5 seconds | 2026-12-05 | F2032, F2033 |
| Video length minimum, Video view campaign ads | 5 seconds | Video view campaigns; videos must be longer than 5 seconds | 2026-12-05 | F2034 |
| Video length, maximum before a skip button is removed | 6 seconds | Skippable video ads; shorter videos serve without skip | 2026-12-05 | F2035 |
| Video length, minimum for a YouTube end screen | 25 seconds | YouTube end screens | 2026-12-05 | F2036 |
| Video length, minimum when a media failed to save error shows | 11-12 seconds | Videos showing a media failed to save error | 2026-12-05 | F2037 |
| Video length, recommended maximum | 20 seconds | Videos in ads, ideally shorter than this | 2026-12-05 | F2038 |
| Video length, recommended range | 10 to 60 seconds | Performance Max videos | 2026-12-05 | F2039 |
| Video length, recommended range | 10 to 60 seconds | App campaign square and horizontal videos | 2026-12-05 | F1238, F1239 |
| Video length, recommended range | 6 to 60 seconds | Video reach Efficient Reach vertical and square videos | 2026-12-05 | F2040, F2041 |
| Video player aspect ratio range allowed | 16:9 to 9:16 | YouTube app player for video ads | 2026-12-05 | F2042 |
| Video reach Efficient Reach vertical video, recommended size | 1080 x 1920 pixels | Video reach Efficient Reach vertical videos | 2026-12-05 | F2040 |
| Video reach horizontal video, recommended size | 1920 x 1080 pixels | Video reach and YouTube horizontal videos | 2026-12-05 | F1268, F1572, F2022, F2043 |
| Video reach square video, recommended size | 1080 x 1080 pixels | Video reach Efficient Reach square videos and in-feed square videos | 2026-12-05 | F1571, F2041 |
| Video types required, minimum | 3 video types | Brand Lift campaigns | 2026-12-05 | F1522 |
| Videos across all types, maximum count | 15 | Asset spec page videos and Performance Max video assets | 2026-12-05 | F2044–F2046 |
| Videos in a video and products ad, maximum | 5 videos | Video and products ads | 2026-12-05 | F2047 |
| Videos per ad group, maximum | 20 videos | Ad groups | 2026-12-05 | F2048 |
| Videos per aspect ratio needed for aspect ratio attribute | 1 video | Ad group needs one each of 16:9, 9:16 and 1:1 videos | 2026-12-05 | F2049 |
| Videos per asset group, maximum | 5 videos | Asset groups | 2026-12-05 | F2050 |
| Videos per orientation, maximum | 15 videos | Video assets in each orientation | 2026-12-05 | F2051, F2052 |
| Videos per orientation, maximum | 15 videos | Horizontal, square and vertical video assets | 2026-12-05 | F2024 |
| Videos per orientation, minimum | 1 video | Video assets in each orientation | 2026-12-05 | F2051 |
| Videos per Video views campaign, maximum | 5 videos | Video views campaigns | 2026-12-05 | F2053 |
| Viewer can skip skippable in-stream ad after | 5 seconds | Skippable in-stream ads | 2026-12-05 | F2054 |
| Voice-overs per video, maximum | 5 voice-overs | Video ads with voice-over messages | 2026-12-05 | F1636 |
| Wait for system updates after changing assets | 24 to 48 hours | Performance Max after changing or troubleshooting assets | 2026-12-05 | F2055 |
| Watch-While ad, auto-close after inactivity | 30 seconds | Watch-While ads | 2026-12-05 | F2056 |
| White space or padding on a 1:1 logo, maximum share | 1/16th | 1:1 logos, as a share of total logo size | 2026-12-05 | F2057 |
| Women's day occasion date range | Feb 15 to Mar 31 | Occasion-specific promotion assets | 2026-12-05 | F2058 |
| Women's Live Sports Lineup non-skippable lengths | 15, 30 and 60 seconds | YouTube TV Women's Live Sports Lineup | 2026-12-05 | F2059 |
| Year-end Gift occasion date range | Nov 1 to Dec 31 | Year-end Gift occasion, available in Japanese | 2026-12-05 | F2060 |
| YouTube In-stream minimum video length | 10 seconds | Videos on YouTube In-stream; shorter videos cannot serve | 2026-12-05 | F1401 |
| YouTube Masthead call to action, recommended maximum | 15 characters | YouTube Masthead | 2026-12-05 | F2061 |
| YouTube Masthead description, recommended maximum | 60 characters | YouTube Masthead | 2026-12-05 | F2062 |
| YouTube Masthead headline, recommended maximum | 40 characters | YouTube Masthead | 2026-12-05 | F2063 |
| YouTube Masthead video, required size | 1920 x 1080 pixels | YouTube Masthead video ads, any length | 2026-12-05 | F2043 |
| YouTube NBA Lineup non-skippable lengths | 15, 30 and 60 seconds | YouTube NBA Lineup non-skippable ads | 2026-12-05 | F2064 |
| YouTube NBA Lineup skippable ad length, maximum | 60 seconds | YouTube NBA Lineup skippable ads | 2026-12-05 | F2064 |
| YouTube Shorts ad length, maximum | 60 seconds | Ads on YouTube Shorts | 2026-12-05 | F2065 |
| YouTube video file size, maximum | 256 GB | YouTube video ad files | 2026-12-05 | F2066 |
| ZIP files uploadable per ad group, maximum | 20 ZIP files | HTML5 playable asset uploads in App campaigns | 2026-12-05 | F2067 |

Sources: F777, F1168–F2067, F3743–F3748, F3750, F3751, F3754–F3772

## Measurement, conversions and tests

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| 28-day minimum budget for lift study | 10,000 USD | Lift studies in Country B; "Country A, B, C" are Google's own labels: see the page for the countries | 2026-12-05 | F2068 |
| 28-day minimum budget for lift study | 15,000 USD | Lift studies in Country C; "Country A, B, C" are Google's own labels: see the page for the countries | 2026-12-05 | F2068 |
| 28-day minimum budget for lift study | 5,000 USD | Lift studies in Country A; "Country A, B, C" are Google's own labels: see the page for the countries | 2026-12-05 | F2068 |
| Account Optimization Headroom, target score | 100% | Account optimization score | 2026-12-05 | F2069 |
| Account-level ad interactions needed, last 90 days (more than) | 500,000 ad interactions | Store sales counts and default values | 2026-12-05 | F2070 |
| Active ad groups in a Video Testing campaign, exact count | 1 ad group | Video Testing test campaign | 2026-12-05 | F2071 |
| Active ad groups required for Video Testing | 1 ad group | Video Testing campaigns, exactly one active ad group | 2026-12-05 | F2072 |
| Active View in-stream video ad, minimum continuous playback | 2 seconds | In-stream video ads | 2026-12-05 | F2073 |
| Active View in-stream video ad, minimum pixels in view | 50% | In-stream video ads, continuous playback | 2026-12-05 | F2073 |
| Active View large display ad pixel threshold | 242,500 pixels | Large display ads above this pixel count, 30% in view threshold | 2026-12-05 | F2074 |
| Active View large display ad, minimum pixels in view | 30% | Large display ads over 242,500 pixels | 2026-12-05 | F2074, F2075 |
| Active View minimum continuous display time | 1 second | Active View on the Google Display Network | 2026-12-05 | F2076 |
| Active View minimum share of ad displayed | 50% | Active View on the Google Display Network | 2026-12-05 | F2076 |
| Active View non-viewable video ad, time under | 2 seconds | Video ads in view for less than this time | 2026-12-05 | F2077 |
| Active View raw viewability data retention | 30 days | Raw Active View viewability data | 2026-12-05 | F2078 |
| Active View regular display ad, minimum pixels in view | 50% | Regular display ads | 2026-12-05 | F2075 |
| Active View viewability check interval, GMA SDK display and video | 200 ms | Display ads in GMA SDK and video ads | 2026-12-05 | F2079 |
| Active View viewability check interval, web display | 100 ms | Web display ads | 2026-12-05 | F2079 |
| Active View viewable display ad, minimum pixels in view | 50% | Display ads, viewable for at least 1 continuous second | 2026-12-05 | F2080 |
| Active View viewable display ad, minimum time in view | 1 second | Display ads, continuous in-view time | 2026-12-05 | F2077, F2080 |
| Actual CPI or CPE, maximum times lower than target | 2 times | App Uplift Experiments, budget-constrained campaigns | 2026-12-05 | F2081 |
| Actual ROAS landing band around new target | 15% | Smart Bidding Exploration; within this band over 1 to 2 conversion cycles | 2026-12-05 | F2082, F2083 |
| Ad clicks needed for conversion modeling | 700 ad clicks | Conversion modeling, over 7 days per domain and country; another page words it as 100 clicks per day (see the eligibility row) | 2026-12-05 | F2084 |
| Ad CTR threshold indicating poor audience targeting | 1% | Ads on the Search Network | 2026-12-05 | F2085 |
| Ad interactions to qualify for data-driven attribution | 3,000 ad interactions | Some conversion action types, over 30 days; entry eligibility, not ongoing | 2026-12-05 | F2086 |
| Ad interactions to stay eligible for data-driven attribution | 2,000 ad interactions | Ongoing eligibility for data-driven attribution, every 30 days | 2026-12-05 | F2087 |
| Add adjustment value, must be greater than | 0 | Conversion value rules, Add adjustment | 2026-12-05 | F2088 |
| Add conversion adjustment amount, must be above | 0 | Add conversion adjustment; amount must be positive | 2026-12-05 | F2089 |
| Additional user properties per Analytics project, maximum | 25 properties | Analytics projects | 2026-12-05 | F2090 |
| Additional user properties per GA4 property, maximum | 25 user properties | Google Analytics 4 property | 2026-12-17 | F2091, F2092 |
| Address fields needed before address data is used | 4 fields | Enhanced conversions address data: country, first name, last name, postal code | 2026-12-05 | F2093 |
| Age limit for updated values on transactions already recorded, maximum | 55 days | Updated conversion values for transactions already recorded by the tag | 2026-12-05 | F2094 |
| AI Dashboard KPI change highlight threshold, tentative | 10% | AI Dashboards KPI changes | 2026-12-05 | F2095 |
| Annual application window for click tracker certification | September 1 to November 30 | Click tracker certification applications from 2024 onward, once a year | 2026-12-05 | F2096 |
| App experiment confidence levels available | 80%, 85% or 95% | App experiment results monitoring | 2026-12-05 | F2097 |
| App Uplift experiment days to exclude from results | 5 to 10 days | App Uplift experiments, first days excluded | 2026-12-05 | F2098 |
| Arms in a custom experiment, maximum | 10 arms | Custom experiments | 2026-12-05 | F2099 |
| Arms in a custom experiment, minimum | 2 arms | Custom experiments | 2026-12-05 | F2099 |
| Asset report shows active assets with impressions in last | 30 days | Campaign level asset report | 2026-12-05 | F2100 |
| Assisted conversion reporting windows | 30, 60, 90 days | Assisted conversions, regardless of conversion window setting | 2026-12-05 | F2101 |
| Attributed credit maximum (must be above 0) | 1 | Attributed credit in conversion imports | 2026-12-05 | F2102 |
| Attribution report date range, earliest start | 2 years | Attribution reports; older path and credit data deleted | 2026-12-05 | F2103 |
| Attribution report lookback window, default | 30 days | Most attribution reports when opened | 2026-12-05 | F2104, F2105 |
| Attribution report lookback window, selectable options | 30, 60 or 90 days | Attribution reports | 2026-12-05 | F2105, F2106 |
| Audiences per property, maximum | 100 audiences | Google Analytics 4 standard property | 2026-12-17 | F2107 |
| Auto-detected returning customer window | 540 days | Google Analytics setups, returning customers | 2026-12-05 | F2108 |
| Autobidding readability window for retractions and restatements | 7 days | Conversion adjustments; general rule and Hotel Ads (adjustments count only within this window) | 2026-12-05 | F2109–F2111 |
| Autoplay time for in-feed TrueView view | 10 seconds | In-feed video ads; to the end if shorter | 2026-12-05 | F2112 |
| Average weekly frequency measurement window | 7 days | Average weekly frequency over exposed users | 2026-12-05 | F2113, F2114 |
| Avoid reactive changes at start of experiment | 2 weeks | Experiments; changes can restart learning | 2026-12-05 | F2115 |
| Base campaign changes appear in trial campaign, typical maximum | 15 minutes | Multi-campaign experiments | 2026-12-05 | F2116 |
| Bayesian credible interval probability | 80% | Bayesian lift results (a different method from the frequentist confidence interval) | 2026-12-05 | F2117 |
| Best asset combinations shown per category, maximum | 6 combinations | Combinations report for text, image and video assets | 2026-12-05 | F2118, F2119 |
| Best in ads examples refresh period | 30 days | YouTube best in ads dashboard; limited number of ads analyzed each period | 2026-12-05 | F2120, F2121 |
| Best in ads performance look-back window | 30 days | YouTube best in ads performance | 2026-12-05 | F2122 |
| Bid simulator data window | 7 days | Bid simulator estimates | 2026-12-05 | F2123, F2124 |
| Bid simulator refresh | once a day | Bid simulator estimates, generally refreshed once a day | 2026-12-05 | F2123 |
| Biddable conversions in last 28 days that triggers missing-tag prompt | 0 biddable conversions | New campaigns; missing-tag or Misconfigured prompt when 0 biddable conversions in last 28 days | 2026-12-05 | F2125 |
| BigQuery daily export, maximum | 1 M events | Google Analytics 4 standard property | 2026-12-17 | F2126 |
| Blackout after running or recently ended experiments | 8 days | Simulators; campaigns with running or recently ended experiments | 2026-12-05 | F2127 |
| Brand Lift budget spend window | 10 days | Brand Lift campaigns, budget spent in the first days | 2026-12-05 | F2128 |
| Brand Lift campaign run length, minimum | 10 days | Brand Lift campaigns | 2026-12-05 | F2128 |
| Brand Lift metrics per survey, maximum | 3 metrics | Brand Lift surveys | 2026-12-05 | F2129 |
| Brand Lift minimum budget | 10,000 USD | Brand Lift studies in the US | 2026-12-05 | F2130 |
| Brand Lift repeat response window per product or brand | 14 days | Brand Lift; one response per viewer per product or brand | 2026-12-05 | F2131 |
| Brand Lift size hard to detect with high certainty | 2% | Brand Lift studies | 2026-12-05 | F2132 |
| Brand Lift survey approval time, maximum | 48 hours | Brand Lift surveys | 2026-12-05 | F2133 |
| Brand Lift survey competitor names, maximum | 3 competitor names | Brand Lift survey answers (brand plus competitors) | 2026-12-05 | F2134–F2136 |
| Brand Lift surveys per viewer per day, maximum | 1 survey | Brand Lift viewers | 2026-12-05 | F2137 |
| Brand Lift surveys per viewer per week, maximum | 3 surveys | Brand Lift viewers | 2026-12-05 | F2137 |
| Brand Lift typical data collection period | 10 to 14 days | Brand Lift studies (usual) | 2026-12-05 | F189 |
| Brand Report campaign impressions threshold | 10,000 impressions | Brand Report; shows only campaigns with more than this many impressions | 2026-12-05 | F2138 |
| Brand Report campaigns, maximum | 10,000 campaigns | Brand Report | 2026-12-05 | F2139 |
| Brand Report reach metrics date range, maximum | 92 days | Brand Report reach metrics | 2026-12-05 | F2140, F2141 |
| Branded search lookback window, default | 7 days | Branded searches after viewing eligible ads | 2026-12-05 | F2142, F2143 |
| Branded search lookback window, settable range | 1 to 30 days | Branded search lookback window settings | 2026-12-05 | F2143 |
| Branded search report delay after brand mapping, maximum | 7 days | Branded searches after brand mapping setup | 2026-12-05 | F2144 |
| Budget needed for directional lift results | 5,000 USD | Directional lift results below 90% confidence; budget above this amount | 2026-12-05 | F2145 |
| Budget-limit lookback that can block simulator estimates | 7 days | Simulators; campaign reached or nearly reached daily budget | 2026-12-05 | F2146 |
| Calculated metrics per standard property, maximum | 5 calculated metrics | Google Analytics 4 standard property | 2026-12-17 | F2147 |
| Call or click conversions per upload request, maximum | 2,000 conversions | ConversionUploadService.UploadCallConversions and UploadClickConversions | 2026-12-17 | F2148 |
| Certainty of lift for directional Brand Lift insights, minimum | 50% | Brand Lift results at 50% or higher certainty | 2026-12-05 | F2149 |
| Certainty range giving directional results only | 50 to 90% | Conversion Lift study results | 2026-12-05 | F2150 |
| Click age before upload is accepted, retry after | 6 hours | Uploads with a click less than this old, Click too recent error | 2026-12-05 | F2151 |
| Click tracker certification application window | September 1 to November 30 | Click tracker certification applications, annual window | 2026-12-05 | F2152 |
| Click-through conversion window, allowed range | 1 to 30, 60, or 90 days | Click-through conversion window, depending on conversion source. **One page gives two figures** (`3123169`) | 2026-12-05 | F2153 |
| Click-through conversion window, allowed range | 1 to 90 days | Click-through conversion window, depending on conversion source. **One page gives two figures** (`3123169`) | 2026-12-05 | F2154 |
| Click-through conversion window, allowed range | 1 to 90 days | Click-through conversion window, Search, Shopping and Display campaigns | 2026-12-05 | F2155 |
| Click-through conversion window, YouTube follow-on views | 30 days | YouTube follow-on views | 2026-12-05 | F2156 |
| Click-through video install conversion window | 30 days | Click-through video conversions for app installs | 2026-12-05 | F2157 |
| Click-to-conversion cycle limit for imports | 90 days | Conversions imported from Salesforce; uploads more than 90 days after last click are not imported | 2026-12-05 | F2158 |
| Click-to-conversion cycle limit, Data Manager | 14 or 90 days | Data Manager imports; 14 or 90 days depending on data source | 2026-12-05 | F2159 |
| Compared period length for performance change explanations | 90 days | Explanations appear only if periods are within the past 90 days, equal length and back to back | 2026-12-05 | F2160 |
| Comparison window for account Performance summary card | 7 days | Account-level Performance summary card | 2026-12-05 | F2161 |
| Competitive metrics update frequency | once per day | Impression share and auction insights | 2026-12-05 | F2162 |
| Conditions a conversion action must meet to be used for bidding | 2 conditions | Conversion actions used by a campaign for bidding | 2026-12-05 | F2163 |
| Conditions per conversion value rule, maximum | 2 conditions | Conversion value rules | 2026-12-05 | F2164 |
| Confidence for conclusive video experiment results | 95% | Video experiments at completion; 95% confidence interval | 2026-12-05 | F2165, F2166 |
| Confidence interval for lift results | 80% | Brand Lift lift results, two-sided | 2026-12-05 | F2167 |
| Confidence interval for relative lift estimates | 90% | Brand Lift relative lift estimates | 2026-12-05 | F2168 |
| Confidence level for conclusive results | 95% | Experiments used for high-certainty decisions | 2026-12-05 | F2169 |
| Confidence level where video experiment results stay directional | 80% | Video experiments; results directional, not conclusive | 2026-12-05 | F2170 |
| Confidence level, App Uplift Experiments | 80% | App Uplift Experiments | 2026-12-05 | F2171 |
| Consecutive seconds of play to count as public view | 10 seconds | Shelf videos; or playing to completion | 2026-12-05 | F2172 |
| Consent default region lists format | ISO 3166-2 | Consent default region settings in Google Tag Manager and Google tag; comma-separated codes | 2026-12-05 | F2173–F2177 |
| Consent mode detection coverage across pages | 100% | Consent mode detection on pages, to avoid modeling gaps | 2026-12-05 | F2178 |
| Consent mode eligibility, ad clicks per day | 100 clicks per day | Consent mode eligibility per country and domain grouping; required for basic, not advanced consent mode | 2026-12-05 | F2179, F2180 |
| Consent mode modeling threshold, ad clicks | 700 ad clicks | Consent mode conversion modeling, per country and domain grouping, over a 7 day period; **pages word it two ways**: the row "Consent mode eligibility, ad clicks per day" gives 100 clicks per day, basic consent mode only | 2026-12-05 | F2181 |
| Continuous play stop time on Wi-Fi | 4 hours | GVP continuous play on Wi-Fi | 2026-12-05 | F2182 |
| Continuous play stops after mobile inactivity | 30 minutes | Continuous play on a mobile network | 2026-12-05 | F2183 |
| Continuous seconds in view for viewable video impression | 2 seconds | Viewable video impressions | 2026-12-05 | F2184 |
| Conversion action change take-effect time, maximum | 12 hours | Google & YouTube app, changing the conversion action | 2026-12-05 | F2185 |
| Conversion action removed after no recorded data for | 13 months | Conversion actions with no recorded data, from July 30, 2021 | 2026-12-05 | F2186 |
| Conversion actions removed after no recorded data for | 13 months | Conversion actions (removal rule applied from July 30, 2021) | 2026-12-05 | F2187 |
| Conversion adjustment window after first recorded | 55 days | Conversion adjustments and restatements | 2026-12-05 | F2188 |
| Conversion adjustment window outside autobidding window, maximum | 54 days | Conversion adjustments generally (different from the Hotel Ads 55-day rule). **Similar rows give different figures**; this figure: Google page `7686280` | 2026-12-05 | F2189 |
| Conversion adjustment window outside autobidding window, maximum | 55 days | Hotel Ads conversion adjustments overall (different from the general 54-day rule). **Similar rows give different figures**; this figure: Google page `7686447` | 2026-12-05 | F2190 |
| Conversion adjustments per upload request, maximum | 2,000 adjustments | ConversionAdjustmentUploadService.UploadConversionAdjustments | 2026-12-17 | F2191 |
| Conversion adjustments: earliest time after original conversion | 24 hours | Conversion adjustment uploads, to avoid errors | 2026-12-05 | F2192 |
| Conversion appearance delay, maximum | 30 days | Conversion-based rules; use long lookback ranges | 2026-12-05 | F2193 |
| Conversion attribution window, minimum | more than 28 days | Demand Gen campaigns | 2026-12-05 | F2194 |
| Conversion currency code format | 3-character ISO 4217 | Conversion currency and adjusted value currency, for example USD or JPY | 2026-12-05 | F2195, F2196 |
| Conversion data appearance time, last-click attribution, typical maximum | 3 hours | Last-click attributed conversions | 2026-12-05 | F2197 |
| Conversion data appearance time, non-last-click attribution, typical maximum | 15 hours | Conversions using attribution models other than last click | 2026-12-05 | F2198 |
| Conversion delay threshold for Smart Bidding | 7 days | Conversion delays longer than 7 days make targets harder; under 7 days recommended for value-based bidding | 2026-12-05 | F2199–F2201 |
| Conversion import delay before showing in reports | 2 days | Conversions uploaded in the first 4-6 hours | 2026-12-05 | F2202 |
| Conversion import timing after sale | 30 days | Conversion import of offline or online conversions, excluding returned orders | 2026-12-05 | F2203 |
| Conversion performance adjustment time, most clicks convert within 2 days | 2 days | Conversion performance adjustment | 2026-12-05 | F2204 |
| Conversion rate calculation window for goal verification | 7 days | Goal verification using account data | 2026-12-05 | F2205 |
| Conversion recency window processed by attribution reports | 7 days | Attribution reports; offline conversions uploaded later are skipped by attribution reports but still recorded in standard reporting | 2026-12-05 | F2206–F2208 |
| Conversion reporting lag | 15 to 48 hours | Conversion reporting, especially non-last click attribution models | 2026-12-05 | F2209 |
| Conversion reporting lag, maximum | 24-48 hours | Conversion reporting in Google Ads | 2026-12-05 | F2210 |
| Conversion reporting period after the click, maximum | 90 days | Conversions in attribution reports | 2026-12-05 | F2211 |
| Conversion reporting window after click, maximum | 90 days | Conversions reported depending on chosen conversion window | 2026-12-05 | F2212 |
| Conversion time adjustment when it precedes the click | 1 to 2 days | Offline upload error, conversion date precedes click date | 2026-12-05 | F2213 |
| Conversion tracking code freeze before bid simulator use | 2 weeks | Bid simulators used for conversion estimates; no major code changes | 2026-12-05 | F2214 |
| Conversion value rules per account, maximum | 100,000 rules | Conversion value rules (Google Ads API) | 2026-12-17 | F2215 |
| Conversion value rules per campaign or account, maximum | 500 rules | Conversion value rules at campaign or account level | 2026-12-05 | F2216 |
| Conversion value, relative value range | 0 to 10 | Call conversion values; negative numbers not accepted | 2026-12-05 | F2217 |
| Conversion window for ACi and ACe tROAS campaigns, advised maximum | 30 days | ACi and ACe tROAS campaigns (under 30 days advised) | 2026-12-05 | F2218 |
| Conversion window range, settable | 1 to 90 days | Google Ads conversion actions | 2026-12-05 | F2219 |
| Conversions before judging or changing Demand Gen campaign, minimum | 50 conversions | Demand Gen campaigns | 2026-12-05 | F52, F91, F2220 |
| Conversions before judging ROAS with Smart Bidding Exploration, minimum | 50 conversions | Smart Bidding Exploration campaigns | 2026-12-05 | F2221 |
| Conversions in last 30 days for conversion goal | 15 conversions | Choosing the conversion goal for bidding | 2026-12-05 | F2222 |
| Conversions in last 30 days for value-based bidding experiment | 50 conversions | Value-based bidding experiments; recommended, not an opt-in minimum | 2026-12-05 | F2223 |
| Conversions needed for an experiment winner | 100 conversions | Experiments: conversion rate and conversions winners, and video experiment arm differences | 2026-12-05 | F2224–F2227 |
| Conversions needed for directional lift results | 1,000 conversions | Directional lift results below 90% confidence | 2026-12-05 | F2145 |
| Conversions needed in 14 days for uplift, minimum | 100 conversions in 14 days | Online website conversion actions for the uplift metric. **Similar rows give different figures**; this figure: Google page `18931164` | 2026-12-05 | F2228 |
| Conversions needed in 14 days for uplift, minimum | 20 conversions in 14 days | Offline conversion actions for the uplift metric. **Similar rows give different figures**; this figure: Google page `18931164` | 2026-12-05 | F2228 |
| Conversions needed in last 30 days, minimum for experiment campaigns | 30 conversions | Campaigns and experiment splits chosen for experiments | 2026-12-05 | F2229 |
| Conversions needed to measure Smart Bidding performance | 30 conversions | Smart Bidding performance measurement periods, excluding Target ROAS | 2026-12-05 | F2230 |
| Conversions needed to measure Target ROAS performance | 50 conversions | Target ROAS performance measurement periods | 2026-12-05 | F2230 |
| Conversions per arm before experiment results show, minimum | 50 conversions per arm | Experiments using conversion-based bidding | 2026-12-05 | F2231 |
| Conversions per day needed for expansion best practices | 5 conversions per day | Expansion best practices, over last 14 days, when campaign meets its goals | 2026-12-05 | F2232 |
| Conversions per user per day, maximum | 10,000 conversions | Google Analytics property | 2026-12-17 | F2233 |
| Conversions per week where enhanced conversions helps most | 20 conversions per week | Advertisers, including organic and ad-driven conversions | 2026-12-05 | F2234 |
| Conversions to qualify for data-driven attribution | 300 conversions | Some conversion action types, over 30 days; entry eligibility, not ongoing | 2026-12-05 | F2086 |
| Conversions to stay eligible for data-driven attribution | 200 conversions | Ongoing eligibility for data-driven attribution, every 30 days | 2026-12-05 | F2087 |
| cookie_expires default | 63,072,000 seconds | Analytics cookies (two years, refreshed on each visit) | 2026-12-05 | F2235 |
| cookie_expires set to 0, session cookie | 0 seconds | Analytics cookies | 2026-12-05 | F2236 |
| Count setting, conversions counted per interaction under one option | 1 conversion | Count setting 'one' after an interaction; the other option counts every conversion | 2026-12-05 | F2237 |
| Country code length in X-Forwarded-Country header | 2 letters | Google tag gateway alternative header; ISO 3166-1 alpha-2 code | 2026-12-05 | F2238 |
| Country code length, ISO alpha-2 | 2 letters | ISO 3166-1 alpha-2 country codes in conversion and enhanced data | 2026-12-05 | F2239–F2241 |
| Country parameter code length | 2 characters | Google tag country parameter (ISO 3166-1 alpha-2) | 2026-12-05 | F2242 |
| Cross-account tag conversion window after unlink, typical | 30 days | Cross-account tag after an unlink; the conversion window | 2026-12-05 | F2243 |
| Currency code length in conversion tags | 3 letters | ISO 4217 currency code; a missing or invalid code means the default value currency is used | 2026-12-05 | F2244, F2245 |
| Currency parameter code length | 3 characters | Google tag currency parameter (ISO 4217) | 2026-12-05 | F2246 |
| Currency parameter format | 3-letter ISO 4217 code | Hotel booking currency parameter and Firebase CURRENCY parameter | 2026-12-05 | F2247, F2248 |
| Custom column formula length, maximum | 10,000 characters | Custom column formula when viewed in text mode | 2026-12-05 | F2249 |
| Custom column reference chain length, maximum | 4 references | Custom column references | 2026-12-05 | F2250 |
| Custom columns directly referenced per formula, maximum | 5 custom columns | Custom column formulas | 2026-12-05 | F2251 |
| Custom conversion report date range, recommended | 30 days | Custom conversion report during GA4 migration | 2026-12-05 | F2252 |
| Custom experiments that can be scheduled | 5 custom experiments | Custom experiments | 2026-12-05 | F2253 |
| Custom experiments that can run at one time | 1 experiment | Custom experiments | 2026-12-05 | F2253 |
| Custom insights per property, maximum | 50 custom insights | Google Analytics 4 standard property | 2026-12-17 | F2254 |
| Custom item-level parameters per ecommerce event, maximum | 27 parameters | Google Analytics ecommerce events, on top of the prescribed item-scoped parameters | 2026-12-17 | F2255 |
| Custom parameter name length, maximum | 16 characters | Custom parameter names, alphanumeric | 2026-12-05 | F2256 |
| Custom parameter value length, maximum | 250 characters | Custom parameter values, may include ValueTrack parameters | 2026-12-05 | F2257 |
| Customizable click-through conversion lookback, maximum | 90 days | Conversion lookback on request, click-through | 2026-12-05 | F2258 |
| Customizable store visit conversion window range | 1 to 30 days | Store visit conversions for click-attributed visits | 2026-12-05 | F2259 |
| Customizable view-through conversion lookback, maximum | 21 days | Conversion lookback on request, view-through | 2026-12-05 | F2258 |
| Daily conversions for reliable results, recommended minimum | 100 daily conversions | Base campaigns in custom experiments; more than this | 2026-12-05 | F2260 |
| Daily frequency graph shows daily values for ranges up to | 30 days | Frequency hover graph | 2026-12-05 | F2261 |
| Daily frequency information appears after | 3 days | Frequency reports | 2026-12-05 | F2262 |
| Data collection start delay after tag setup, maximum | 30 minutes | Google tag setup or HubSpot GA4 connection | 2026-12-05 | F2263–F2265 |
| Data exclusions tool age limit, Search and Display | 14 days | Data exclusions tool; issues older than this are not supported | 2026-12-05 | F2266 |
| Data exclusions tool age limit, Shopping | 60 days | Data exclusions tool; issues older than this are not supported | 2026-12-05 | F2266 |
| Data export cells for unsampled explorations, maximum | 10,000,000 cells | Google Analytics 4 standard property | 2026-12-17 | F2267 |
| Data export rows for reports and explorations, maximum | 100,000 rows | Google Analytics 4 standard property | 2026-12-17 | F2268 |
| Data import storage per property, maximum | 10 GB | Google Analytics 4 standard property | 2026-12-17 | F2269 |
| Data lookback for bid simulator estimates | 7 days | Bid simulators | 2026-12-05 | F2270 |
| Data Manager database-source run lookback | 14 days | Data Manager BigQuery, Redshift, Snowflake, MySQL and PostgreSQL sources | 2026-12-05 | F2271 |
| Data Manager file-source run lookback | 90 days | Data Manager GCS, Amazon S3, HTTP, SFTP and Google Sheets sources | 2026-12-05 | F2272 |
| Data points needed before conversion metric results show | 100 data points | Experiment conversion metrics | 2026-12-05 | F2273 |
| Data retention, maximum | 14 months | Google Analytics 4 standard property | 2026-12-17 | F2274 |
| Data source hits viewable daily, maximum window | 30 days | Data source hits, daily view | 2026-12-05 | F2275 |
| Data source hits viewable hourly, maximum window | 7 days | Data source hits, hourly view | 2026-12-05 | F2275 |
| Data strength uplift metric window | 14 days | Data strength uplift metric | 2026-12-05 | F2276 |
| Data update time for impression share and Quality Score | 24-48 hours | Impression share and Quality Score data | 2026-12-05 | F2277 |
| Data window for performance ratings | 14 days | Performance ratings, Last 14 days time frame | 2026-12-05 | F2278 |
| Data-driven attribution, minimum ad interactions | 2,000 ad interactions | Data-driven attribution, within a 30-day period, for best performance | 2026-12-05 | F2279 |
| Data-driven attribution, minimum conversions | 200 conversions | Data-driven attribution, within a 30-day period, for best performance | 2026-12-05 | F2279 |
| Date range limit for performance explanations, maximum | 90 days | Date comparisons; explanations unavailable if range includes today or reaches back further | 2026-12-05 | F2280 |
| Day of study when Conversion Lift results first appear | 4 reporting day | Conversion Lift studies | 2026-12-05 | F2281 |
| Days after adoption before an uplift estimate appears, minimum | 30 days | New features or conversion actions, plus enough conversion volume | 2026-12-05 | F2282 |
| Days after an engaged view within which conversion counts | 3 days | Engaged-view website conversions and engaged-view store visits | 2026-12-05 | F2283–F2285 |
| Days after campaign start before conversion delay report range ends | 30 days | Conversion delay reports for pay for conversions | 2026-12-05 | F2286 |
| Days after start before a Video campaign appears for selection | 2 days | Video campaigns in Cross-Media Reach selection | 2026-12-05 | F2287 |
| Days allowed to meet Brand Lift budget eligibility | 10 days | Brand Lift studies | 2026-12-05 | F2288 |
| Days of conversion delay before excluding most recent week | 7 days | Evaluating performance when conversions typically take this long | 2026-12-05 | F2289 |
| Days of conversions for expansion best practices | 14 days | Expansion best practices, when campaign meets its goals | 2026-12-05 | F2232 |
| Days of pre-change data for evaluating conversion setting changes, minimum | 30 days | Evaluating results after a conversion-setting change; offline conversion delay | 2026-12-05 | F2290 |
| Days with no data before tag stopped-sending alert | 7 days | Multi-source conversions tag stopped sending data alert | 2026-12-05 | F2291 |
| Days with no tagging signals before automatic removal | 60 days | Pages in the Tag coverage summary | 2026-12-05 | F2292 |
| Days without cart data before urgent status | 2 days | Conversion actions with cart data | 2026-12-05 | F2293 |
| Deadline to migrate tags and upgrade pages, non-Plus Shopify merchants | 26 August 2026 | Non-Plus Shopify merchants; Thank you and Order status pages | 2026-12-05 | F2294 |
| Debugging data retention after upload | 90 days | Debugging data for upload and matching errors only | 2026-12-05 | F2295 |
| Default click-through conversion window | 30 days | New conversions where the window is not customized | 2026-12-05 | F2296, F2297 |
| Default click-through window for local actions conversions | 30 days | Local actions conversions; can be changed on conversions goal page | 2026-12-05 | F2298 |
| Default conversion value | 1 | Conversion actions when no value is entered | 2026-12-05 | F2299 |
| Default conversion value must be above | 0 | Default conversion value | 2026-12-05 | F2300 |
| Default conversion window for most third-party providers | 30 days | Conversions from most third-party providers | 2026-12-05 | F2301 |
| Default conversion window, store sales and store visits | 30 days | Store sales and store visits conversions | 2026-12-05 | F2302, F2303 |
| Default coverage rate lookback window | 7 days | Enhanced conversions coverage rate | 2026-12-05 | F2304 |
| Default engaged-session threshold | 10 seconds | Google tag sessions, changeable in the setting | 2026-12-05 | F2305 |
| Default engaged-view conversion attribution window | 3 days | Engaged-view conversions, default setting | 2026-12-05 | F2306 |
| Default engaged-view conversion window | 3 days | New conversions where the window is not customized | 2026-12-05 | F2307 |
| Default engaged-view lookback window | 1 day | Video Action, Demand Gen, Performance Max and in-app actions via App Connect; different campaign type (not a conflict) | 2026-12-05 | F2308 |
| Default engaged-view lookback window | 1 day | App Campaigns for engagement (ACe); different campaign type (not a conflict). **Similar rows give different figures**; this figure: Google page `10048752` | 2026-12-05 | F2309 |
| Default engaged-view lookback window | 2 days | App Campaigns for installs (ACi); each campaign type has its own default (not a conflict) | 2026-12-05 | F2310 |
| Default engaged-view lookback window | 3 days | App Campaigns store visits and store sales conversions; different campaign type (not a conflict). **Similar rows give different figures**; this figure: Google page `10048752` | 2026-12-05 | F2311 |
| Default engaged-view lookback window | 3 days | Web conversions and offline conversion import; different conversion type (not a conflict) | 2026-12-05 | F2312 |
| Default experiment confidence level | 70% | Experiments; default gives directional results | 2026-12-05 | F2313 |
| Default experiment traffic split | 50% | AI Max experiments and Uplift experiments | 2026-12-05 | F2314, F2315 |
| Default install-event value when data source is missing | 1 | Install-event value, if none chosen | 2026-12-05 | F2316 |
| Default performance window in Ad groups and Campaigns views | 30 days | Default Ad groups and Campaigns views | 2026-12-05 | F2317, F2318 |
| Default session timeout | 30 minutes | Google tag sessions, changeable in the session timeout setting | 2026-12-05 | F2319 |
| Default SFTP port | 21 | SFTP connections, unless a different port is appended | 2026-12-05 | F2320 |
| Default store visit conversion window for click-attributed visits | 30 days | Store visit conversions; default setting | 2026-12-05 | F2259 |
| Default Video Testing end date after start | 14 days | Video Testing campaigns | 2026-12-05 | F2321 |
| Default view-through conversion window | 1 day | New conversions where the window is not customized | 2026-12-05 | F2322 |
| Demand forecast window | 180 days | Demand forecasts in Google Ads reporting | 2026-12-05 | F2323 |
| Demand forecast window for upcoming trends | 180 days | Upcoming trends section, products and services | 2026-12-05 | F2324, F2325 |
| Demand Gen campaigns needed for an experiment, minimum | 2 campaigns | Experiments; both campaigns ready but not running | 2026-12-05 | F2326 |
| Demand Gen test duration, minimum | 4 to 6 weeks | Demand Gen tests and asset experiments | 2026-12-05 | F2327, F2328 |
| Diagnostic alert data lookback | 1 day | Enhanced conversions diagnostic alerts | 2026-12-05 | F2329 |
| Diagnostic alert data window | 1 day | Diagnostic alerts; past 7 days used if the past day has too little data | 2026-12-05 | F2330 |
| Diagnostic alert fallback data lookback | 7 days | Enhanced conversions alerts when the past day has too little data | 2026-12-05 | F2329, F2331 |
| Diagnostic dashboard and tracking status update time after fixes | 24 to 48 hours | Diagnostic dashboard and tracking status after tag fixes | 2026-12-05 | F2332 |
| Diagnostics monitoring period after first test order | 7 days | Conversion setup after the first test order is validated | 2026-12-05 | F2333 |
| Dismissed action items stay visible | 90 days | Dismissed action items until issues are no longer detected | 2026-12-05 | F2334 |
| Display ad viewable: minimum on-screen time | 1 second | Display ads counted as viewable (standard, not large ads) | 2026-12-05 | F2335, F2336 |
| Display ad viewable: minimum share of ad on screen | 50% | Display ads counted as viewable (viewable CPM and vCPM) | 2026-12-05 | F2335, F2336 |
| Display campaign reporting delay, maximum | 72 hours | Display campaigns, reporting in the account | 2026-12-05 | F2337 |
| Distinct sessions per user per day, maximum | 2,000 sessions | Google Analytics property, tag or SDK collection | 2026-12-17 | F2338 |
| Distinctly named events per app user, maximum | 500 events | Google Analytics app data streams (no limit for web data streams) | 2026-12-17 | F2339 |
| Domains selectable in gateway setup, maximum | 100 domains | Google tag gateway setup; selecting more shows an error | 2026-12-05 | F2340 |
| Download link removal time after upload | 30 to 60 days | Download links for uploaded files | 2026-12-05 | F2341 |
| Earliest confidence for directional results while running | 70% | Video experiments still running | 2026-12-05 | F2342 |
| Earliest confidence level for directional experiment results | 70% confidence | Experiment directional results | 2026-12-05 | F2343 |
| Earliest Google Analytics data available in Google Ads | May 2016 | Google Analytics data in Google Ads | 2026-12-05 | F2344 |
| Earned action attribution window | 7 days | Earned actions after first view on a linked channel | 2026-12-05 | F2345 |
| Earned and organic view threshold, watch time | 10 seconds | Earned and organic views, except on YouTube Shorts | 2026-12-05 | F2346 |
| Eligible impressions credited per auction, cap | 1 impression per auction | Search campaigns for travel; credited to the most prominent ad | 2026-12-05 | F2347 |
| Engaged session threshold, GA4 % Engaged sessions | 10 seconds | % Engaged sessions (GA4) metric, default | 2026-12-05 | F2348 |
| Engaged view watch time threshold, Discover video | 5 seconds | Discover video engaged views, plus a click to play or a link click | 2026-12-05 | F2349 |
| Engaged-view conversion watch threshold | 10 seconds | Skippable in-stream engaged-view conversions and Discover EV billing | 2026-12-05 | F2350, F2351 |
| Engaged-view conversion window, allowed range | 1 to 30 days | Engaged-view conversion window, general | 2026-12-05 | F2352 |
| Engaged-view conversion window, allowed range | 1 to 30 days | Engaged-view window, Search, Shopping and Display campaigns | 2026-12-05 | F2353 |
| Engaged-view conversion window, YouTube follow-on views | 3 days | YouTube follow-on views | 2026-12-05 | F2156 |
| Engaged-view threshold for Shorts ads | 5 seconds | Shorts ads | 2026-12-05 | F2354 |
| Engagement cut-off for in-stream ads | 10 seconds | In-stream ads shorter than 10 seconds; full watch or click counts | 2026-12-05 | F2355 |
| Engagement time for skippable in-stream TrueView view | 30 seconds | Skippable in-stream ads; to the end if shorter | 2026-12-05 | F2356 |
| Enhanced conversions for leads, secondary period | 2 to 3 weeks | New enhanced conversions for leads action, first weeks | 2026-12-05 | F2357 |
| Enhanced conversions impact card display window | 30 days | Enhanced conversions impact card, after the action becomes eligible | 2026-12-05 | F2358 |
| Enhanced conversions PII upload window after the click | 63 days | Conversions with personally identifiable information for enhanced conversions | 2026-12-05 | F2359 |
| Enhanced Lift study duration | 9 to 14 days | Enhanced Lift studies | 2026-12-05 | F2360, F2361 |
| Evaluation period for omnichannel performance after learning period | 4 to 6 conversion cycles | Omnichannel bidding, evaluated after the learning period ends | 2026-12-05 | F2362 |
| Evaluation window for Smart Bidding trends | 14 to 30 days | Evaluating trends; exclude the most recent period | 2026-12-05 | F2363 |
| Event name length, maximum | 40 characters | Google Analytics events | 2026-12-17 | F2364, F2365 |
| Event parameter value length, maximum | 100 characters | Google Analytics event parameters, except page_title, page_referrer and page_location | 2026-12-17 | F2366 |
| Event parameters per event, maximum | 25 parameters | Google Analytics events | 2026-12-17 | F2367 |
| Event-scoped custom dimensions per property, maximum | 50 dimensions | Google Analytics 4 standard property | 2026-12-17 | F2368 |
| Event-scoped custom metrics per property, maximum | 50 metrics | Google Analytics 4 standard property | 2026-12-17 | F2369 |
| Events per user per day, maximum | 100,000 events | Google Analytics property, tag or SDK collection (server-to-server differs) | 2026-12-17 | F2370 |
| Existing Performance Max share of eligible traffic in experiment | 50% | Existing Performance Max campaign in an experiment | 2026-12-05 | F2371 |
| Experiment arms for a video experiment | 2 to 4 experiment arms | Video experiments; each arm has a different video ad | 2026-12-05 | F2372 |
| Experiment base and trial arm split | 50/50 | Base and trial arms of an experiment, by cookie or traffic | 2026-12-05 | F2373, F2374 |
| Experiment buckets per arm | 20 buckets | Experiments, control arm and treatment arm each | 2026-12-05 | F2375 |
| Experiment data discarded at start for ramp-up | 7 days | Experiment results | 2026-12-05 | F2376 |
| Experiment end date extension, from current date, maximum | 12 weeks | Experiments | 2026-12-05 | F2377 |
| Experiment first-days ramp-up | 14 days | Experiments; allow the first days to ramp up | 2026-12-05 | F2378 |
| Experiment power rated High | 80 to 99% | Experiment power rating | 2026-12-05 | F2379 |
| Experiment power rated Low | 0 to 49% | Experiment power rating | 2026-12-05 | F2380 |
| Experiment power rated Medium | 50 to 79% | Experiment power rating | 2026-12-05 | F2381 |
| Experiment ramp-up period | 2 weeks or 3 conversion cycles | Experiments, days 1 to 14; whichever is longer | 2026-12-05 | F2382 |
| Experiment ramp-up, minimum | 2 weeks | Experiments; 2 weeks or 1 to 2 conversion cycles, whichever is longer | 2026-12-05 | F2383 |
| Experiment run length, minimum | 4-6 weeks | Experiments; longer if conversion delay is long | 2026-12-05 | F2384 |
| Experiment run time after ramp-up, minimum | 30 days | Experiments, run uninterrupted after ramp-up | 2026-12-05 | F2385 |
| Experiment significance confidence level | 95% | Google Ads experiment statistics, two-tailed significance testing | 2026-12-05 | F2386 |
| Experiment traffic split, base campaign and AI Max arm | 50/50 | 1-click AI Max experiment | 2026-12-05 | F2387 |
| Experimental arms a custom video experiment starts with | 2 arms | Custom video experiments | 2026-12-05 | F2388 |
| Explorations created per user per property, maximum | 200 explorations | Google Analytics 4 standard property | 2026-12-17 | F2389 |
| Explorations shared per property, maximum | 500 explorations | Google Analytics 4 standard property | 2026-12-17 | F2390 |
| Explore sampling limit, standard property | 10M events per query | Google Analytics 4 standard property | 2026-12-17 | F2391 |
| Fallback diagnostic alert data window | 7 days | Diagnostic alerts when the past day has too little data | 2026-12-05 | F2330 |
| Feed or Shorts video view watch time | 10 seconds | YouTube feed or Shorts video ads (view) | 2026-12-05 | F2392 |
| Filter types per custom column formula, maximum | 2 filter types | Formula, across all its columns combined | 2026-12-05 | F2393 |
| First import lookback, Salesforce and HubSpot | 14 days | First successful run or first import from Salesforce or HubSpot | 2026-12-05 | F2394, F2395 |
| First-ever import lookback at import events | 14 days | First-ever import of conversions | 2026-12-05 | F2396 |
| First-party routing share below which tags are exposed | 75 to 80% | Web conversion traffic routed through a first-party domain or CDN | 2026-12-05 | F2397 |
| Forced viewing duration before a skip is possible | 5 seconds | TrueView in-stream views | 2026-12-05 | F2398 |
| Frequency distribution table date range, maximum | 31 days | Brand Report frequency distribution data | 2026-12-05 | F2399 |
| Frequency lookback window | 7 or 30 days | Frequency metrics for video campaigns | 2026-12-05 | F2400, F2401 |
| Frequently viewed columns, look-back window | 91 days | Bid and Google Ads report columns | 2026-12-05 | F2402 |
| Full conversion cycles in bid strategy report time frame | 2 full conversion cycles | Bid strategy report analysis | 2026-12-05 | F2403 |
| Full days of performance data collected after recommendation change | 7 days | Recommendation impact after a change | 2026-12-05 | F2404 |
| Full performance statistics available from | June 5, 2025 | Performance statistics | 2026-12-05 | F2405 |
| GCLID custom field length | 255 characters | GCLID custom field in offline conversion import | 2026-12-05 | F2406 |
| GCLID custom field length on Salesforce objects | 255 characters | GCLID field on Salesforce Opportunity and Lead objects; read-only | 2026-12-05 | F2407 |
| GCLID upload window after the click | 90 days | Conversions uploaded with a GCLID; Google Ads keeps a GCLID for 90 days | 2026-12-05 | F2408–F2412 |
| GMT offset, time difference digits | 4 digits | Call start time GMT offset, starts with + or - | 2026-12-05 | F2413 |
| Goals per view, maximum | 20 goals | Universal Analytics | 2026-12-05 | F2414 |
| Google Ads click cookie lifetime after a click | 90 days | Google Ads cookies | 2026-12-05 | F2415 |
| Google AI creative assessment window | 72 hours | Running video ads in a campaign | 2026-12-05 | F2416 |
| Google Analytics cookie lifetime, maximum | 2 years | Google Analytics cookie | 2026-12-05 | F2415 |
| Google Analytics data delay before appearing in Google Ads | 24 hours | Google Analytics data and key event conversions imported into Google Ads | 2026-12-05 | F2417–F2419 |
| Google Analytics imported conversions appearance time, typical maximum | 12 hours | Goals and transactions imported from Google Analytics | 2026-12-05 | F2420 |
| Google Analytics properties imported, maximum | 10 properties | Google Analytics data import into Google Ads | 2026-12-05 | F2421 |
| Google Analytics views imported per property, maximum | 1 view | Google Analytics data import into Google Ads | 2026-12-05 | F2421 |
| Google default value for store sales conversion | 1 | Store sales conversions, Google-provided default | 2026-12-05 | F2422 |
| Google Display Network video interaction watch time | 10 seconds | Google Display Network video ads (interaction) | 2026-12-05 | F2423 |
| Grace period before history tracker data is deleted | 60 days | Zoho CRM license expiry and downgrade | 2026-12-05 | F2424 |
| Groups of videos compared head-to-head, maximum | 20 groups | Video Testing | 2026-12-05 | F2425 |
| Hashed data share on API pings, flag threshold | 30% | Conversion Lift diagnostic, compared with tag conversions | 2026-12-05 | F2426 |
| Hashing algorithm required for customer data fields | SHA-256 | Email, phone, first name, last name, street address in enhanced conversion and Customer Match uploads | 2026-12-05 | F2427–F2429 |
| Historical TV campaigns selectable, look-back | 1.5 years | Reach Planner specific TV campaigns | 2026-12-05 | F2430 |
| History panel, By day setting, trend window | 7 days | Offline data import History panel | 2026-12-05 | F2431 |
| History panel, By job setting, uploaded jobs shown | 7 uploaded jobs | Offline data import History panel | 2026-12-05 | F2432 |
| Holdback size range for a study | 1 to 50% | Conversion Lift studies set when creating the study; larger holdouts up to 50 | 2026-12-05 | F2433, F2434 |
| Holdback when study also runs Brand Lift and Search Lift | 30% | Conversion Lift studies that also run Brand Lift and Search Lift | 2026-12-05 | F2435 |
| Hotel competitive data ready time, Sunday | 4:00 PM Wednesday PST, 12:00 AM Thursday GMT or 9:00 AM Thursday JST | Hotel competitive data for Sunday | 2026-12-05 | F2436 |
| Hourly, daily and weekly data retention | 37 months | Google Ads data from June 1, 2026 | 2026-12-05 | F2437 |
| Hours with no data before Urgent tag alert | 48 hours | Tag that once sent data and now sends nothing | 2026-12-05 | F2438, F2439 |
| iCVR beta evaluation period after learning | 2 weeks | iCVR beta | 2026-12-05 | F2440 |
| iCVR beta final conversion capture period | 1 week | iCVR beta | 2026-12-05 | F2441 |
| iCVR beta ideal total length | 5 weeks | iCVR beta | 2026-12-05 | F2442 |
| iCVR beta learning period at start | 2 weeks | iCVR beta | 2026-12-05 | F2443 |
| Ideal conversions per day, App Uplift Experiments | 150 conversions per day | App Uplift Experiments, ideally this many or more | 2026-12-05 | F2444 |
| Ideal recency of in-store transactions | 14 days | In-store data uploads, ideally | 2026-12-05 | F2445 |
| Ideal time from ad interaction to conversion | 7 days | Conversion actions; ideally within this window | 2026-12-05 | F2446 |
| Identifier signals per conversion event, recommended minimum | 3 identifier signals | Every conversion event, to maximize signals | 2026-12-05 | F2447 |
| Identifier signals per conversion event, recommended minimum | 3 identifier signals | Conversion events passed with identifiers | 2026-12-05 | F2448 |
| Image ad viewable, minimum time on screen | 1 second | Image ads | 2026-12-05 | F2449 |
| Image ad viewable, share visible | 50% | Image ads | 2026-12-05 | F2449 |
| Impact card and conversion uplift display period | 30 days | Enhanced conversions impact card and conversion uplift, after eligibility | 2026-12-05 | F2450, F2451 |
| Impact table match rate refresh time | 24 hours | Enhanced conversions Impact table match rate | 2026-12-05 | F2452, F2453 |
| Import and upload window for leads uploaded through Data Manager | 90 days | Data Manager file sources, per run | 2026-12-05 | F2272 |
| Import conversion window, maximum | 90 days | Salesforce conversion actions and imported conversions; set on conversion action | 2026-12-05 | F2454, F2455 |
| Import conversions file, maximum rows | 25,000 rows | Import conversions file upload | 2026-12-05 | F2456 |
| Import failure duration before contacting support | 3 days | Data import failures | 2026-12-05 | F2457 |
| Import history download link lifetime | 30 to 60 days | Download links on import history page after upload | 2026-12-05 | F2458 |
| Import options appear time after linking or marking key event | 24 to 48 hours | Google Ads import options after linking accounts or marking a key event | 2026-12-05 | F2459 |
| Imported conversion processing time to appear in reports | 24 to 48 hours | Imported conversion data | 2026-12-05 | F2460 |
| Impression share below which auction insights shows no data | 10% | Auction insights report, your impression share | 2026-12-05 | F2461, F2462 |
| Impression share display threshold, below | 10% | Impression share and click share columns, which show 0.0999 or empty | 2026-12-05 | F2463 |
| Impression share not shown below threshold | 10% | Impression share in Booking Links headroom calculations | 2026-12-05 | F2464 |
| In-app conversion window share of conversions captured | 90% | In-app action conversion window | 2026-12-05 | F2465 |
| In-app purchase conversion window, allowed range | one week to 90 days | In-app purchase conversions | 2026-12-05 | F2466 |
| In-feed autoplay view threshold | 10 seconds | In-feed video ads, inline autoplay view | 2026-12-05 | F2467–F2471 |
| In-feed or Shorts view counts after | 10 seconds | In-feed and Shorts video ads | 2026-12-05 | F2472 |
| In-feed video view threshold, autoplay time | 10 seconds | In-feed video ads; view counts on thumbnail click or autoplay | 2026-12-05 | F2473 |
| In-stream video engagement watch time | 10 seconds | YouTube in-stream video ads (engagement) | 2026-12-05 | F2474 |
| In-stream video view threshold, watch time | 30 seconds | In-stream video ads, or whole ad if shorter, or interaction | 2026-12-05 | F2475 |
| In-stream video view watch time | 30 seconds | YouTube in-stream video ads (view) | 2026-12-05 | F2476 |
| In-stream view or CPV billing threshold | 30 seconds | Skippable in-stream ads; TrueView views, CPV billing and View interaction (or full ad if shorter) | 2026-12-05 | F2477–F2482 |
| Inactive conversions auto-archived after inactive longer than | 13 months | Inactive conversion actions after Remove now | 2026-12-05 | F2483 |
| Incrementality experiment minimum spend | 5,000 USD | Incrementality experiments under the updated methodology | 2026-12-05 | F2484 |
| Initial experiment end date after start | 2-12 weeks | Custom, Performance Max, ad variations, omnibidding, Shopping and Search one-click experiments | 2026-12-05 | F2485, F2486 |
| Initial share of eligible auction entries per arm, Performance Max experiment | 50% | Control and trial arms at start of Performance Max experiment | 2026-12-05 | F2487 |
| Install window after engaged view, app download | 2 days | Engaged-view app download conversions | 2026-12-05 | F2488 |
| International caller number, country code maximum length | 3 characters | International caller numbers in call conversion uploads | 2026-12-05 | F2489 |
| International caller number, number maximum length | 14 characters | International caller numbers in call conversion uploads | 2026-12-05 | F2489 |
| Invalid conversions removed after being invalid for longer than | 13 months | Invalid conversions; spam or invalid traffic conversions are removed regardless of age | 2026-12-05 | F2490 |
| Invalid conversions removed after staying invalid | 13 months | Invalid conversions | 2026-12-05 | F2491 |
| Invalid traffic check completion time | 30 days | Invalid traffic checks; reported views may drop later | 2026-12-05 | F2492 |
| Invalid traffic investigation request window | 60 days | Invalid traffic investigation requests | 2026-12-05 | F2493 |
| Item-scoped custom dimensions per property, maximum | 10 dimensions | Google Analytics 4 standard property | 2026-12-17 | F2494 |
| Key events per property, maximum | 30 key events | Google Analytics 4 standard property | 2026-12-17 | F2495 |
| Keyword CTR threshold for improvement or removal | 1% | Keywords on the Search Network | 2026-12-05 | F2496, F2497 |
| Keywords supported per Search Lift search-term group, maximum | 10 keywords | Search Lift search-term groups | 2026-12-05 | F2498 |
| Language code standard for aw_language | ISO 639-1 | Google tag aw_language parameter | 2026-12-05 | F2499 |
| Large display ad size threshold for viewability rule | 242,500 pixels | Display ads of this size or more use the 30 percent rule | 2026-12-05 | F2500 |
| Large display ad viewable: minimum on-screen time | 1 second | Display ads of 242,500 pixels or more (separate rule from standard display ads) | 2026-12-05 | F2500 |
| Large display ad viewable: minimum share of area visible | 30% | Display ads of 242,500 pixels or more (different from standard 50 percent rule) | 2026-12-05 | F2500 |
| Later import lookback, Salesforce conversions | 14 days | Later Salesforce imports, conversions since last import | 2026-12-05 | F2501 |
| Lead time to enable Smart Bidding Exploration before holiday sales, minimum | 6 weeks | Holiday sales peak; enable before peak demand | 2026-12-05 | F2502 |
| Lead-to-sale conversions per month for bid goal, minimum | 15 conversions per month | Lead-to-sale funnel stage used as bid goal | 2026-12-05 | F2503 |
| Learning phase before judging experiment results | 7-14 days | Experiment arms before judging results | 2026-12-05 | F2504 |
| Lift certainty rounding increment | 5% | Lift certainty display, rounded down | 2026-12-05 | F2505 |
| Lift confidence interval level | 80% | Lift study confidence intervals, two-sided | 2026-12-05 | F2506 |
| Lift threshold of 2% for survey response requirements | 2% | Brand Lift; lift below 2% needs more responses, above 2% needs fewer | 2026-12-05 | F2507, F2508 |
| Linear TV countries, all users | 11 countries | Linear TV in Reach Planner, all users | 2026-12-05 | F2509 |
| Linear TV countries, select clients and agencies | 11 countries | Linear TV in Reach Planner, select clients and agencies only | 2026-12-05 | F2510 |
| Lookback for App Connect card eligibility | 28 days | App Connect card; account with website, app and deep link or in-app conversions | 2026-12-05 | F2511 |
| Lookback for biddable conversions behind Misconfigured status | 28 days | Misconfigured status with missing Google tag | 2026-12-05 | F2512 |
| Lookback window for multi-source value and overcounting alerts | 2 days | Multi-source conversions: urgent value-difference and overcounting alerts | 2026-12-05 | F2513, F2514 |
| Lost impression share display threshold, above | 90% | Lost impression share columns, which show 0.9001 | 2026-12-05 | F2515 |
| Lower-funnel conversion tracking before bid optimization, minimum | 2 to 3 conversion cycles | Lower-funnel conversion actions, including recategorized ones | 2026-12-05 | F2516, F2517 |
| Lowest minimum certainty of lift setting allowed | 50% | Lift study minimum certainty setting | 2026-12-05 | F2518, F2519 |
| Loyalty retention test duration, minimum | 6-8 weeks | Loyalty retention tests before judging performance | 2026-12-05 | F2520 |
| Manual data import uploads per day per property, maximum | 120 uploads | Google Analytics 4 standard property | 2026-12-17 | F2521 |
| Manual offline upload template column count | 5 columns | Manual offline conversion upload, Excel or CSV template | 2026-12-05 | F2522 |
| Match rate column refresh time, maximum | 24 hours | Enhanced conversions match rate column | 2026-12-05 | F2523 |
| Match rate HIGH threshold, above | 15% | Enhanced conversions match rate | 2026-12-05 | F2524, F2525 |
| Match rate label Average, band | 26 to 50% | Enhanced conversions match rate label | 2026-12-05 | F2526 |
| Match rate label High, band | 51 to 100% | Enhanced conversions match rate label | 2026-12-05 | F2527 |
| Match rate label Low, band | 6 to 25% | Enhanced conversions match rate label | 2026-12-05 | F2528 |
| Match rate label No matches, at this percentage | 0% | Enhanced conversions match rate label | 2026-12-05 | F2529 |
| Match rate label Very low, below this percentage | 5% | Enhanced conversions match rate label | 2026-12-05 | F2530 |
| Match rate LOW range | 0 to 15% | Enhanced conversions match rate | 2026-12-05 | F2531, F2532 |
| Matched store sales data retention | 6 months | Store sales uploads; matched data deleted | 2026-12-05 | F2533 |
| Maximum address values per developer array | 2 values | Developers sending data through the API as an array | 2026-12-05 | F2534, F2535 |
| Maximum age of GCLID for offline conversion imports | 90 days | Offline conversion imports | 2026-12-05 | F2536 |
| Maximum arms in a custom video experiment, including control | 10 arms | Custom video experiments | 2026-12-05 | F2388, F2537 |
| Maximum campaigns in one custom experiment | 100 campaigns | Custom experiments | 2026-12-05 | F2538 |
| Maximum column header length | 256 characters | Column headers in data imports | 2026-12-05 | F2539, F2540 |
| Maximum conversion window after an interaction | 90 days | Conversions, depending on the chosen conversion window | 2026-12-05 | F2541 |
| Maximum date range for segmenting by day | 16 days | Segment by Day | 2026-12-05 | F2542 |
| Maximum eligible impressions counted per auction for impression share | 1 impressions per auction | Standard impression share, Search campaigns for travel | 2026-12-05 | F2543 |
| Maximum email addresses per customer in file | 3 email addresses | Offline conversion upload file, per customer | 2026-12-05 | F2544 |
| Maximum email or phone values per developer array | 3 values | Developers sending data through the API as an array | 2026-12-05 | F2534, F2535 |
| Maximum file size, one-time manual CSV upload | 150 MB | One-time CSV upload made manually in Google Ads | 2026-12-05 | F2545 |
| Maximum file size, scheduled and other uploads | 50 MB | Other formats, including scheduled CSV uploads | 2026-12-05 | F2546 |
| Maximum length of custom variable strings | 100 characters | Custom variable strings | 2026-12-05 | F2547 |
| Maximum lift study duration | 56 days | Lift studies, extended to increase study size | 2026-12-05 | F2548 |
| Maximum metrics in performance chart | 2 metrics | Performance chart over time | 2026-12-05 | F2549 |
| Maximum number of offline click conversions that can be uploaded per API call | 2,000 | Google Ads API (conversion upload) | 2026-12-17 | F2550 |
| Maximum pages in tag coverage summary | 10,000 pages | Tag coverage summary | 2026-12-05 | F2551 |
| Maximum phone numbers per customer | 3 phone numbers | Offline conversion upload file and customer data, per customer | 2026-12-05 | F2544, F2552 |
| Maximum recorded values per custom variable | 100,000 values | Custom variables; values beyond the first are not recorded | 2026-12-05 | F2553, F2554 |
| Maximum URLs downloadable from tag validation | 500 URLs | Tag validation with missing custom parameters | 2026-12-05 | F2555 |
| Metric refresh interval, service level objective | 1 hour | Most metrics, including clicks, impressions and conversions | 2026-12-05 | F2556 |
| Metrics considered by Report Generator, minimum | 500 metrics | Report Generator reports (more than 500 metrics) | 2026-12-05 | F2557 |
| Metrics shown on a chart at the same time, maximum | 2 metrics | Charts | 2026-12-05 | F2558 |
| Metrics to select in mobile performance snapshot, minimum | 4 metrics | Mobile performance snapshot | 2026-12-05 | F2559 |
| Minimum budget for Brand Lift and Search Lift together | 10,000 USD | Brand Lift and Search Lift measured together; budgets not additive | 2026-12-05 | F2560 |
| Minimum certainty to view Search Lift results | 90% | Search Lift when certainty of lift is not shown in the account | 2026-12-05 | F2561 |
| Minimum clicks per day before running AMP tests | 250 clicks per day | AMP tests; do not run on campaigns with fewer clicks | 2026-12-05 | F2562 |
| Minimum control-group conversions for conversion lift | 65 conversions | Conversion Lift studies, conversion quality threshold | 2026-12-05 | F2563 |
| Minimum Conversion Lift study length | 7 days | Conversion Lift studies | 2026-12-05 | F2564 |
| Minimum conversion value, negatives not supported | 0 USD | Conversion values; negative values below $0 USD are not supported | 2026-12-05 | F2565 |
| Minimum conversions in 7 days before alerts show | 20 conversions | Enhanced conversions diagnostic alerts | 2026-12-05 | F2566, F2567 |
| Minimum em hash length showing successful data | 10 characters | Enhanced conversions em hash value, over this length | 2026-12-05 | F2568 |
| Minimum estimated lift for uplift metric to be shown | +1% | Uplift metric display threshold | 2026-12-05 | F2569 |
| Minimum iOS test duration | 4 weeks | iOS test budget | 2026-12-05 | F385 |
| Minimum lift certainty for results to be shown | 50% | Lift study results in Google Ads reporting | 2026-12-05 | F2570–F2573 |
| Minimum multiply factor for conversion value rules | 0.5 times | Conversion value rules; lower values cause an error | 2026-12-05 | F2574 |
| Minimum observed conversions per month for Conversion Lift | 1,000 observed conversions per month | Conversion Lift setup; supplementary conversions do not count | 2026-12-05 | F2575 |
| Minimum offline upload frequency for Smart Bidding | daily, every 2 days or every week | Offline conversion uploads used by Smart Bidding | 2026-12-05 | F2576 |
| Minimum on-screen pixels for an ad view | 1 pixel | Ad views | 2026-12-05 | F2577 |
| Minimum period before judging performance | 2 weeks | Performance assessment before major changes, or a full conversion cycle | 2026-12-05 | F2578 |
| Minimum run length for AMP test | 2 weeks | AMP tests in Drafts and Experiments, or until significant results | 2026-12-05 | F2579 |
| Minimum seconds viewed for a video engagement | 10 seconds | TrueView for action and video campaigns optimized for conversions | 2026-12-05 | F2580–F2582 |
| Minimum seconds viewed for a view to count as conversion | 10 seconds | Video ads optimized for conversions; conversion must happen within the window below | 2026-12-05 | F2283, F2285 |
| Minimum skippable in-stream view time for engaged-view conversion | 10 seconds | Skippable in-stream video ads, engaged-view conversions | 2026-12-05 | F2583 |
| Minimum time before consent mode impact results appear | 7 full days | Consent mode impact results in Google Ads, with volume and data thresholds | 2026-12-05 | F2584–F2588 |
| Minimum transformation occurrence | 1 | Transformation occurrence in data import | 2026-12-05 | F2589 |
| Minimum treatment-group conversions for conversion lift | 150 conversions | Conversion Lift studies, conversion quality threshold | 2026-12-05 | F2563 |
| Minimum uninterrupted experiment run after ramp-up | 30 days | Experiments, days 14 to 44 | 2026-12-05 | F2590 |
| Minimum uplift for a domain and country in impact results | 1% | Domain and country with active conversion modeling | 2026-12-05 | F2591 |
| Minimum valid PII pings for match rate status | 20 PII pings | Enhanced conversions match rate status INSUFFICIENT_VOLUME | 2026-12-05 | F2592 |
| Minimum valid pings before a match rate is shown | 50 valid pings | Enhanced conversions match rate; fewer shows Insufficient volume | 2026-12-05 | F2593 |
| Minimum video assets for Video Testing | 2 video assets | Video Testing campaigns, App campaign for installs | 2026-12-05 | F2072 |
| Minimum video length to count toward YouTube view count | 10 seconds | Video ads; must be longer than 10 seconds | 2026-12-05 | F2594 |
| Minimum video view for engaged-view conversion | 10 seconds | Engaged-view conversions on video ads, YouTube or Display Network | 2026-12-05 | F2595, F2596 |
| Minimum video view for engaged-view in-app action | 10 seconds | Engagement campaigns, skippable video ads | 2026-12-05 | F2597 |
| Minimum video view for engaged-view install | 10 seconds | Engaged-view install, skippable video; full length if the video is under 10 seconds | 2026-12-05 | F2598 |
| Minimum wait before judging App campaign performance | 14 days | App campaigns; alternatively 1 to 2 conversion cycles | 2026-12-05 | F2599 |
| Minimum watch time for a video view | 30 seconds | Video ads, view counts when the whole ad or at least this long is watched | 2026-12-05 | F2600 |
| Minimum watch time for engaged-view conversion | 5 seconds | In-feed ads and Google Display Network video ads | 2026-12-05 | F2601, F2602 |
| Minimum watch time for engaged-view conversion on skippable in-stream ads | 10 seconds | Skippable in-stream ads | 2026-12-05 | F2603 |
| Mobile-friendly click data, age | 14 days | Mobile-friendly click rate after page changes | 2026-12-05 | F2604, F2605 |
| Modeled conversions processing time | 5 days | Modeled conversions in Google Ads reporting | 2026-12-05 | F2606 |
| Modeling uplift shown after modeling start | 4 weeks | Consent mode conversion modeling, per domain and country | 2026-12-05 | F2607–F2609 |
| Month over month trend comparison window | 28 days | Trends comparing last 28 days with previous 28 days | 2026-12-05 | F2610 |
| Monthly, quarterly and annual data retention | 11 years | Google Ads data from June 1, 2026 | 2026-12-05 | F2611 |
| Multiply adjustment range, conversion value rules | 0.5 to 10 times | Conversion value rules, Multiply adjustment | 2026-12-05 | F2612, F2613 |
| Multiply conversion adjustment multiplier range | 0.5 to 10 multiplier | Multiply conversion adjustment | 2026-12-05 | F2614 |
| New customer lapse window, recommended and default | 540 days | New customer conversion measurement, not required | 2026-12-05 | F2615 |
| New Demand Gen campaign processing time, maximum | 24 hours | New Demand Gen campaigns or major changes | 2026-12-05 | F2616 |
| New Demand Gen campaign processing time, typical | 12 hours | New Demand Gen campaigns or major changes; often under 12 hours | 2026-12-05 | F2616 |
| No biddable conversions window for Misconfigured status | 28 days | Campaign Misconfigured status | 2026-12-05 | F2617 |
| No budget or target changes during early experiment days | 7 days | App Uplift Experiments, first days of the experiment | 2026-12-05 | F2618 |
| No recent data window | 7 days | Enhanced conversions, no recorded conversions in the window | 2026-12-05 | F2619, F2620 |
| No recent data window for offline data quality | 28 days | Offline data quality, no events received | 2026-12-05 | F2621 |
| No-status time that signals a setup problem, threshold | 72 hours | Enhanced conversions for web setup; no status and no conversion data arriving | 2026-12-05 | F2622 |
| Non-biddable trial period for additional data source conversions | 14 days | Multi-source and additional data source conversions; trial starts at first upload or connection | 2026-12-05 | F2623–F2631 |
| Notice before automatic switch to data-driven attribution | 30 days | Conversion actions switched to data-driven attribution | 2026-12-05 | F2632 |
| Offline conversion import processing time | 24 to 48 hours | Offline conversion imports | 2026-12-05 | F2536 |
| Offline conversion upload window for GCLID conversions | 90 days | GCLID offline conversions in standard reporting and Smart Bidding; up to the action's configured window | 2026-12-05 | F2633 |
| Offline conversion upload window, maximum | 14 days | Search Ads 360 offline uploads for auction-time bidding; YouTube engaged-view offline matching | 2026-12-05 | F2634–F2637 |
| Offline data quality Excellent threshold, at least | 90% | Share of offline conversion event data well-formed and valid | 2026-12-05 | F2638 |
| Offline data quality Good range | 70 to 90% | Share of offline conversion event data well-formed and valid | 2026-12-05 | F2639 |
| Offline data quality Needs attention threshold, below | 70% | Share of offline conversion event data well-formed and valid | 2026-12-05 | F2640 |
| Offline PII without GCLID diagnostic flag threshold | 1% | Conversion Lift diagnostic, offline imports carrying PII without GCLID | 2026-12-05 | F2641 |
| Offline upload age limit for enhanced conversion leads, maximum | 63 days | Enhanced conversion leads offline uploads, measured from last click | 2026-12-05 | F2642 |
| Offline upload age limit, maximum | 90 days | Offline conversion imports and Salesforce imports, measured from last click | 2026-12-05 | F2643–F2645 |
| Optional coverage rate lookback window | 30 days | Enhanced conversions coverage rate, when switched | 2026-12-05 | F2304 |
| Organic view playback threshold | 0 seconds | Organic YouTube views, counted when playback starts | 2026-12-05 | F2646 |
| Original campaigns in one multi-campaign experiment, maximum | 100 campaigns | Single multi-campaign experiment | 2026-12-05 | F2647 |
| Overcounted conversions alert evaluation window | 2 days | Overcounted conversions alert | 2026-12-05 | F2648 |
| page_location parameter length, maximum | 1,000 characters | Google Analytics event parameter | 2026-12-17 | F2649 |
| page_referrer parameter length, maximum | 420 characters | Google Analytics event parameter | 2026-12-17 | F2650 |
| page_title parameter length, maximum | 300 characters | Google Analytics event parameter | 2026-12-17 | F2651 |
| Paid view threshold, In-Stream | 30 seconds | Paid In-Stream ad views (30 seconds or a click); excludes bumper and non-skippable ads | 2026-12-05 | F2652 |
| Paid view threshold, Shorts | 10 seconds | Paid ad views on Shorts | 2026-12-05 | F2652 |
| Parameters section hit reporting windows | day or 30 days | Dynamic remarketing Parameters section, hits received | 2026-12-05 | F2653 |
| Partner attribution or lookback window, required minimum | 24 hours | Google Ads partner setups: Tenjin, Adjust, Singular, Airbridge, Kochava, Branch | 2026-12-05 | F2654–F2659 |
| Peerset competitor insights, minimum advertisers | 5 advertisers | Peerset competitor insights in Reach Planner | 2026-12-05 | F2660 |
| Performance explanations date range, maximum age | 90 days | Performance explanations | 2026-12-05 | F2661 |
| Performance fluctuation duration after data issue affecting a week or more | 1 to 2 conversion cycles | Conversion data issues affecting a week or more of clicks | 2026-12-05 | F2662, F2663 |
| Performance insights comparison windows | 7 and 28 days | Performance insights for campaign goal-aligned metrics | 2026-12-05 | F2664 |
| Performance Planner results check after applying changes | 10 to 14 days | Performance Planner Results tab | 2026-12-05 | F2665 |
| Phone call duration field on a conversion action, allowed range | 0 to 10000 | Google Ads API (conversion action, phone_call_duration_seconds) | 2026-12-18 | F3742 |
| Phone number digit count, E.164 format | 11 to 15 digits | Phone numbers in E.164 format with plus sign and country code | 2026-12-05 | F2666, F2667 |
| Phone number format before hashing | E.164 | Enhanced conversions and Customer Match uploads; phone numbers normalized before hashing | 2026-12-05 | F2668, F2669 |
| Placement report visibility, clicks, video views or conversions | more than 0 clicks | Placement report, selected date range (alternative to 5 impressions) | 2026-12-05 | F2670 |
| Placement report visibility, minimum impressions | 5 impressions | Placement report, selected date range | 2026-12-05 | F2670 |
| Play time for Shorts ad TrueView view and remarketing | 10 seconds | Shorts ads view counting and Shorts remarketing | 2026-12-05 | F2671, F2672 |
| Possible conversion values in SKAN reporting, maximum | 64 values | SKAN reporting | 2026-12-05 | F2673 |
| Possible SKAdNetwork conversion values | 64 conversion values | SKAdNetwork data | 2026-12-05 | F2674 |
| Pre-launch period for conversion actions with enhanced conversions and consent | 7 to 14 days | Conversion Lift, selected conversion actions before launch | 2026-12-05 | F2675 |
| Pre-test data length minimum | 3 times test period length | Pre-test data for heavy-up or cross-publisher tests | 2026-12-05 | F2676 |
| Preferred geolocation header format | ISO 3166-2 | X-Forwarded-CountryRegion preferred header, for example US-CA | 2026-12-05 | F2677 |
| Primary success metrics, maximum | 2 metrics | Custom experiments | 2026-12-05 | F2678 |
| Processing window before Data not available clears | 24 to 48 hours | Data still processing, Data not available message | 2026-12-05 | F2679 |
| Rate card campaigns spanning this length get no forecast | 2 years | Reach Planner rate card campaigns | 2026-12-05 | F2680 |
| Reach and frequency metrics delay before they appear | 3 days | Reach and frequency metrics in an account | 2026-12-05 | F2681 |
| Reach and frequency report delay, maximum | 72 hours | Reach and frequency reports for Target frequency | 2026-12-05 | F2682 |
| Reach Planner forecast recent-data lookback, maximum | 92 days | Reach Planner forecasts | 2026-12-05 | F2683, F2684 |
| Reach Planner media plan length range | 1 to 92 days | Reach Planner media plans and forecasts (cannot run beyond 92 days) | 2026-12-05 | F2685–F2687 |
| Reach report default demographic age range | 18 to 99 years | Reach report default demographic, adults 18 and over | 2026-12-05 | F2688 |
| Reach report default effective frequency, minimum exposures | 1 exposure | Reach report; a person must be exposed this many times to count as reached | 2026-12-05 | F2689 |
| Recent activity window for tagged status | 30 days | Tag coverage summary, tagged and no recent activity pages | 2026-12-05 | F2690, F2691 |
| Recent transactions needed for store sales reporting, minimum window | 30 days | Store sales and in-store data uploads; default conversion value used if none | 2026-12-05 | F2445, F2692–F2694 |
| Recommendation impact processing delay | 1 to 2 days | Recommendation impact results | 2026-12-05 | F2695 |
| Recommendation impact report availability | 28 days | Recommendation impact reports after applying a recommendation | 2026-12-05 | F2696 |
| Recommendation impact rolling average window | 7 days | Recommendation impact, shown over a 28-day period | 2026-12-05 | F2697 |
| Recommended App Uplift Experiment length | 30 days | App Uplift Experiments, if possible | 2026-12-05 | F2698 |
| Recommended Conversion Lift study length, more than | 14 days | Conversion Lift studies | 2026-12-05 | F2564 |
| Recommended conversion window for omnichannel Smart Bidding | 1 week | Omnichannel Smart Bidding | 2026-12-05 | F2699 |
| Recommended in-app purchase conversion window | 90 days | In-app purchase conversions | 2026-12-05 | F2700 |
| Recommended interval to check SKAdNetwork reports | 30 days | SKAdNetwork reports | 2026-12-05 | F2701 |
| Recommended LoyaltyRate | 1 | Offline conversion uploads | 2026-12-05 | F2702 |
| Recommended maximum conversion delay | 7 days | Smart Bidding and conversion tracking; keep delays under this where possible | 2026-12-05 | F2703 |
| recommended Minimum Android test duration | 2 weeks | Android test budget | 2026-12-05 | F510 |
| Recommended minimum click-through conversion window | 7 days | Conversion windows, general | 2026-12-05 | F2704 |
| recommended Minimum conversions per day, App Uplift Experiments | 100 conversions per day | App Uplift Experiments | 2026-12-05 | F2444 |
| Recommended minimum impressions for Search Lift | 1.5 million impressions | Search Lift across total measured campaigns | 2026-12-05 | F2705 |
| Recommended offline history upload for new custom variable | 90 days | New custom variable, offline transaction data | 2026-12-05 | F2706 |
| Recommended offline upload time after conversion | 24 hours | Offline and enhanced conversion uploads, for optimal performance | 2026-12-05 | F2707–F2709 |
| Recommended primary VTC conversion window | 1 day | Primary view-through conversions, VTC optimization | 2026-12-05 | F2710 |
| Recommended storage size for session_attributes field | 5 KB | session_attributes field; change field size with CRM provider if it exceeds this | 2026-12-05 | F2711, F2712 |
| Recommended store visit conversion window for Smart Bidding | 7 days | Smart Bidding with store visits, including click-attributed store visits in Conversions | 2026-12-05 | F2713, F2714 |
| Recommended traffic and budget split for ad variation tests | 50/50 | Ad variations and experiments in Drafts and Experiments | 2026-12-05 | F2715, F2716 |
| Recommended traffic split for experiment comparison | 50% | Experiments, best comparison | 2026-12-05 | F2717 |
| Recommended TransactionUploadRate | 1 | Offline conversion uploads of all customer-associated sales | 2026-12-05 | F2702, F2718 |
| Recommended tROAS conversion window | 7 to 30 days | tROAS for ad revenue campaigns | 2026-12-05 | F2719 |
| Region code length in X-Forwarded-Region header | 1 to 3 letters | Google tag gateway alternative header, when available | 2026-12-05 | F2238 |
| Regular uploaded new transactions, past 30 days, minimum | 10,000 transactions | Manual store sales dynamic value reporting | 2026-12-05 | F2720 |
| Rejection categories in explanation card, maximum | 5 categories | Rejection-rate explanation card | 2026-12-05 | F2721 |
| Report date range end, minimum age for complete conversion data | 30 days | Days to conversion report; longer if the conversion window is longer | 2026-12-05 | F2722 |
| Reporting discrepancy threshold before contacting Support | 15-20% | Differences between reporting sources, after checking common causes | 2026-12-05 | F2723 |
| Reporting period before setting a Target ROAS | 4 weeks or 1-2 conversion cycles, whichever is longer | Value-based bidding across all relevant campaigns before setting Target ROAS. **Pages disagree**; this figure: Google page `6268637` | 2026-12-05 | F2724 |
| Reporting period before setting a Target ROAS | 4 weeks or 3 conversion cycles, whichever is longer | Value-based bidding across all relevant campaigns before setting Target ROAS. **Pages disagree**; this figure: Google page `6268633` | 2026-12-05 | F2725 |
| Reporting period before setting a Target ROAS, weeks | 4 weeks | Value-based bidding across all relevant campaigns, whichever is longer than conversion cycles | 2026-12-05 | F2724, F2725 |
| Reporting refresh after first ad-driven conversions, maximum | 24 hours | Standard conversion actions | 2026-12-05 | F2726 |
| Reporting refresh after first ad-driven conversions, maximum | 48 hours | Imported GA4 conversion actions only (different from standard actions) | 2026-12-05 | F2726 |
| Required address fields for enhanced conversions, count | 4 address fields | Enhanced conversions address matching: country, first name, last name, postal code | 2026-12-05 | F2727, F2728 |
| Required session_attributes sub-fields, minimum | 4 sub-fields | session_attributes; six sub-fields exist and all six should be sent | 2026-12-05 | F2729 |
| Responses needed for 0.75% detectable absolute lift | 20,000 to 45,000 responses | Brand Lift studies targeting 0.75% detectable absolute lift | 2026-12-05 | F2730 |
| Responses per metric before lift may be undetectable | 16,800 responses | Brand Lift campaigns showing no lift | 2026-12-05 | F2731 |
| Review row errors Needs attention range | 25 to 75% | Rows failing during import, review row errors alert | 2026-12-05 | F2732 |
| Review row errors Urgent threshold, minimum | 75% | Rows failing during import, review row errors alert | 2026-12-05 | F2733 |
| Rule-of-thumb CTR for a performing keyword | 1% | Keywords; CTR target on the Search Network | 2026-12-05 | F2734, F2735 |
| Rule-of-thumb Quality Score for a performing keyword | 5 score | Keywords | 2026-12-05 | F2734 |
| Salesforce fix time to show in Google Ads, maximum | 24 hours | Salesforce integration; if the error persists, wait this long or unlink and relink | 2026-12-05 | F2736, F2737 |
| Salesforce upload frequency assumed by setup | 3 days | Salesforce import setup; key event data exported and uploaded every 3 days; change SOQL window to refresh more or less often | 2026-12-05 | F2738, F2739 |
| Sample script captured GCLID expiry | 90 days | Sample script storing captured GCLID | 2026-12-05 | F2740 |
| Saved comparisons per property, maximum | 50 comparisons | Google Analytics 4 standard property | 2026-12-17 | F2741 |
| Saved segments per property, maximum | 50 segments | Google Analytics 4 standard property | 2026-12-17 | F2742 |
| Search click share data delay | 3 days | Search click share | 2026-12-05 | F2162 |
| Search interest historical lookback, maximum | 2 years | Search interest data | 2026-12-05 | F2743 |
| Search Lift minimum budget | 10,000 USD | Search Lift studies in the US | 2026-12-05 | F2130 |
| Search Lift study duration | 28 days | Search Lift studies; results can arrive earlier with more impressions | 2026-12-05 | F2744 |
| Search term groups per Search Lift study, maximum | 5 search term groups | Search Lift studies | 2026-12-05 | F2745 |
| Search terms and item group review frequency | 1 to 2 weeks | Search terms and item group performance review | 2026-12-05 | F2746 |
| Search terms insights lookback | 56 days | Search terms insights for responsive search ads and theme labels | 2026-12-05 | F2747, F2748 |
| Search terms insights lookback window | 28 days | Search terms insights on the Insights page | 2026-12-05 | F2749 |
| Search terms per Search Lift group, range | 1 to 3 search terms | Search Lift search-term groups | 2026-12-05 | F2498, F2745, F2750 |
| Search terms per Search Lift group, recommended | 1 to 5 search terms | Search Lift search-term groups, recommended count | 2026-12-05 | F2751 |
| Search volume historical lookback, maximum | 2 years | Search volume data | 2026-12-05 | F2752 |
| Share of clicks to exclude for impacted conversion data, minimum best practice | 90% | Data exclusions for conversion data issues, allowing for conversion delay | 2026-12-05 | F2753, F2754 |
| Share of conversions reported before evaluating recent days | 90% | Experiment results; exclude recent days below this share | 2026-12-05 | F2755 |
| Share of creative in view for viewable video impression | 50% | Viewable video impressions | 2026-12-05 | F2184 |
| Shortest store visit conversion window recommended | 7 days | Store visit conversion windows; shorter not recommended | 2026-12-05 | F2756 |
| Shorts engagement, watch time threshold | 5 seconds | YouTube Shorts ad engagement and engaged-view conversions | 2026-12-05 | F2757, F2758 |
| Shorts view threshold, watch time | 10 seconds | YouTube Shorts ad views (or full ad if shorter) | 2026-12-05 | F2759–F2763 |
| Site visits badge bucket | 10K+, 100K+, 1M+ clicks | Site visits badge | 2026-12-05 | F2764 |
| Site visits badge eligibility, minimum clicks in last 30 days | 10,000 clicks | Site visits badge for domains | 2026-12-05 | F2765 |
| Skippable in-stream ad length for whole-ad view rule, below | 10 seconds | Skippable in-stream ads shorter than this must be watched in full to count | 2026-12-05 | F2766 |
| Skippable in-stream ad length threshold for view counts | 10 seconds | Skippable in-stream ads under this length: Google Ads counts differ from YouTube | 2026-12-05 | F2767 |
| Skippable in-stream view counts after | 30 seconds | Skippable in-stream video views; also Smart campaign video ads billing | 2026-12-05 | F2398, F2472, F2768, F2769 |
| Skippable video, viewing counts after this many seconds | 5 seconds | Engaged-view install, skippable video ads | 2026-12-05 | F2598 |
| Smart Bidding Exploration run time before judging, minimum | 6 weeks | Smart Bidding Exploration before judging impact or final adjustments | 2026-12-05 | F2770, F2771 |
| Spend discrepancy between experiment arms, normal threshold | 20% | Performance Max experiments; over 20% after learning phase needs checks | 2026-12-05 | F2772, F2773 |
| Standard Lift study duration | 3 to 14 days | Standard Lift studies | 2026-12-05 | F2774 |
| Standard store visits reporting delay | 5 days | Store visits; recent days may show 0 conversions | 2026-12-05 | F2775, F2776 |
| Status update time after tag or enhanced conversions fix, maximum | 48 hours | Enhanced conversions for web status; conversion and tag status in Google Ads | 2026-12-05 | F2777–F2779 |
| Store conversion window recommended for omnichannel Smart Bidding | 1 week | Omnichannel Smart Bidding store conversion window (same as 7 days) | 2026-12-05 | F2780 |
| Store sales conversions appear after allowlisting | 2 to 7 days | Store sales conversions after the account is allowlisted | 2026-12-05 | F2781 |
| Store sales conversions delay after approved upload, maximum | 7 days | Store sales upload that was approved | 2026-12-05 | F2782 |
| Store sales reporting update window | 35 days | Store sales reporting, dates this many days before the upload date | 2026-12-05 | F2783 |
| Store sales transaction value comparison window | 90 days | Store sales upload; upload can fail if average transaction value differs significantly | 2026-12-05 | F2784 |
| Store visit conversion window, default | 30 days | Store visit conversions, may be shortened | 2026-12-05 | F2785 |
| Store visit conversion window, maximum | 30 days | Store visit conversions after clicking a Search or Display ad | 2026-12-05 | F2786 |
| Store visit data delay before appearing in reports, maximum | 5 days | Store visit data in reports | 2026-12-05 | F2787 |
| Store visit window recommended for long purchase cycles | 30 days | Businesses with long purchase cycles, such as auto dealerships | 2026-12-05 | F2788, F2789 |
| Store visits needed for store sales counts, last 90 days | 300,000 store visits | Store sales counts and default values, Google Ads and Search Ads 360 | 2026-12-05 | F2790 |
| Store visits or sales over 30 days, recommended minimum, with target ROAS | 100 store visits or sales | Test campaigns using a target ROAS; past 30 days | 2026-12-05 | F2791 |
| Store visits or sales over 30 days, recommended minimum, without target ROAS | 30 store visits or sales | Test campaigns without a target ROAS; past 30 days | 2026-12-05 | F2791 |
| Study power (certainty of lift) range | 50 to 95% | Conversion Lift studies, shown in 5 percent steps | 2026-12-05 | F2792 |
| Study progress for final lift report | 100% | Brand Lift studies at 100% progress | 2026-12-05 | F2793 |
| Study progress from which lift is reported only if significant | 50% | Brand Lift studies between 50% and 100% progress | 2026-12-05 | F2794 |
| Suggested traffic split for faster experiment results | 50/50 | Experiments, control and treatment | 2026-12-05 | F2795 |
| Survey responses before first lift results | 2,000 responses | Brand Lift studies | 2026-12-05 | F2796 |
| Tag stopped sending data alert, no tag data for | 7 days | Multi-source conversions only (different from the Google tag 48-hour urgent alert) | 2026-12-05 | F2797 |
| Tag stopped sending data Urgent alert, no data for | 48 hours | Previously active Google tag with Urgent status (different from the multi-source 7-day alert) | 2026-12-05 | F2798 |
| Target certainty for budget guidance | 90% | Conversion Lift, when study power is under 90 percent | 2026-12-05 | F2799 |
| Target certainty of lift for studies | 90% | Lift measurement studies | 2026-12-05 | F2800 |
| Test campaign impression share, recommended maximum over last 28 days | 75% | Test campaigns, measured over the last 28 days | 2026-12-05 | F2801 |
| Test videos in a Video Testing campaign, minimum | 2 videos | Video Testing test campaign | 2026-12-05 | F2071 |
| Time alerts remain before fixing tag validation | 48 hours | Tag validation alerts | 2026-12-05 | F2802 |
| Time before making enhanced conversions for leads the primary action, minimum | 3 or 4 conversion cycles or weeks | Enhanced conversions for leads; the longer of 3 conversion cycles or 4 weeks | 2026-12-05 | F2803 |
| Time complete daily keyword performance data is available | 3 p.m. PT | Keyword performance reports, next day for a given day | 2026-12-05 | F2804 |
| Time for a conversion to appear after a successful import, maximum | 24 hours | Imported conversions after a successful import | 2026-12-05 | F2805 |
| Time for consent mode status to appear in Google Ads | 48 hours | Active consent mode status, usually | 2026-12-05 | F2806 |
| Time for consent mode status to appear in some cases | 2 weeks | Active consent mode status, in some cases | 2026-12-05 | F2806 |
| Time for conversion data to fully appear in reports | 7 days | Conversion data after significant changes or account linking | 2026-12-05 | F2807 |
| Time for diagnostics status to update after data received | 48 hours | Enhanced conversions diagnostics status | 2026-12-05 | F2808 |
| Time for enhanced conversions impact to appear in reporting | 30 days | Enhanced conversions after successful implementation | 2026-12-05 | F2809–F2812 |
| Time for enhanced conversions tag diagnostics report to appear | 48 hours | Enhanced conversions tag diagnostics report after implementation. **Pages disagree**; this figure: Google page `13262500` | 2026-12-05 | F2813 |
| Time for enhanced conversions tag diagnostics report to appear | 72 hours | Enhanced conversions tag diagnostics report after implementation. **Pages disagree**; this figure: Google page `13258081` | 2026-12-05 | F2814 |
| Time for falsely flagged untagged page to clear | 24 hours | Untagged page flag, when Tag Assistant confirms the tag fires | 2026-12-05 | F2815 |
| Time for GBRAID and WBRAID conversions to appear in reporting | 72 hours | Uploaded conversions keyed by GBRAID or WBRAID | 2026-12-05 | F2816 |
| Time for impression share metrics to update | 1 to 2 days | Impression share metrics in reports | 2026-12-05 | F2817 |
| Time for tag coverage summary to update | 24 hours | Tag coverage summary after install or pages added, live traffic only | 2026-12-05 | F2818, F2819 |
| Time for tracking template changes to show in serving ads | 24 to 48 hours | Tracking template changes | 2026-12-05 | F2820 |
| Time for uploaded conversions to appear in reporting, usual | 12 hours | Uploaded conversions, excluding GBRAID and WBRAID keyed conversions (up to 72 hours for those) | 2026-12-05 | F2816 |
| Time to resolve after corrections | 24-48 hours | Conversion action corrections | 2026-12-05 | F2821 |
| Time to send conversion data after the conversion | 24 hours | Ads API, server-to-server and enhanced conversions data | 2026-12-05 | F2822–F2825 |
| Time until cookie IDs are anonymized | 18 months | Google Ads traffic data | 2026-12-05 | F2826 |
| Time until IP addresses are anonymized | 9 months | Google Ads traffic data | 2026-12-05 | F2826 |
| Time zone GMT offset digit count | 4 digits | Time zone entered as GMT offset, such as -0500 or +0000 | 2026-12-05 | F2827 |
| Time zone value format | HHMM | Time zone in conversion imports and adjustments; GMT offset with sign and 4-digit difference | 2026-12-05 | F2828–F2830 |
| Tracking template change delay in ad serving | 24 to 48 hours | Tracking template changes shown in ad serving | 2026-12-05 | F2831, F2832 |
| Traffic and budget split, recommended | 50/50 | App Uplift Experiments, most situations | 2026-12-05 | F2833 |
| Traffic days for evaluating traffic-based ML models, minimum | 7 days | Traffic-based machine learning models | 2026-12-05 | F2834 |
| Traffic split per arm in most two-arm video experiments | 50% | Two-arm video experiments | 2026-12-05 | F2835 |
| Transaction age limit for store sales uploads, maximum | 90 days | Store sales uploads, measured before the upload date; older transactions not processed | 2026-12-05 | F2836 |
| Transaction ID length, maximum | 64 characters | Transaction IDs for conversion tracking | 2026-12-05 | F2837 |
| Transaction ID match rate below which overcounting alert appears | 10% | Multi-source conversions, Google tag vs additional data source, past 2 days | 2026-12-05 | F2514 |
| Transaction ID match share threshold for overcounted alert | 10% | Fewer than this share of transaction IDs matched, overcounted conversions alert | 2026-12-05 | F2648 |
| Transaction rows in one-time manual CSV upload | 300,000 transaction rows | One-time CSV upload made manually in Google Ads, about this many | 2026-12-05 | F2545 |
| Transaction rows in scheduled and other uploads | 100,000 transaction rows | Other formats, including scheduled CSV uploads, about this many | 2026-12-05 | F2546 |
| Transformation delimiter length | 1 character | Transformation delimiter in data import | 2026-12-05 | F2589 |
| Trashed Google tag recovery window | 30 days | Trashed Google tag before permanent deletion; deleted tags detached after 30 days | 2026-12-05 | F2838, F2839 |
| Trashed tag data removal window | 30 days | Trashed tag and its destinations | 2026-12-05 | F2840 |
| Treatment arm stabilization time, custom experiment | 7-14 days | Custom experiments | 2026-12-05 | F2841 |
| Trend search terms review window | 7 and 28 days | Search terms driving the most searches for a trend | 2026-12-05 | F2842 |
| Trending forecast period in next 90 days table | 90 days | Trending in the next 90 days table | 2026-12-05 | F2843 |
| Typical duration of Brand Lift result collection | 14 days | Brand Lift studies; usually less than this | 2026-12-05 | F2844 |
| Typical view-through conversion window | 24 hours | View-through conversions unless the advertiser sets another window | 2026-12-05 | F2845 |
| Unique non-zero conversion values, minimum | 2 unique values | Value-based bidding; measured before testing | 2026-12-05 | F2846 |
| Unique reach and frequency metrics retention | 3 years | Unique reach and frequency metrics | 2026-12-05 | F2847, F2848 |
| Unique reach timeframe, maximum | 92 days | Reach table; longer timeframes or quarter or year segments show a hyphen | 2026-12-05 | F2849, F2850 |
| Unique static conversion values across actions, minimum | 2 unique values | Static conversion values across at least 2 actions, none zero | 2026-12-05 | F2851 |
| Unmatched store sales transaction data retention | 30 days | Store sales uploads; unmatched data deleted | 2026-12-05 | F2533 |
| Uplift metric rolling lookback window | 14 days | Uplift metric for eligible online and offline conversion actions; refreshed daily | 2026-12-05 | F2852, F2853 |
| Uplift percentage display range | +1% to >50% | Uplift percentage display, refreshed daily | 2026-12-05 | F2854 |
| Upload error logs retention | 30 days | Error logs for uploads; raw upload data cannot be downloaded | 2026-12-05 | F2855 |
| Upload history logs retention | 90 days | Upload history logs, then deleted | 2026-12-05 | F2856 |
| Uploaded conversion value must be above, except full refund | 0 | Conversion value uploads; numeric and correctly formatted | 2026-12-05 | F2857 |
| Uploaded transactions within last 90 days, minimum | 30,000 transactions | Manual store sales dynamic value reporting | 2026-12-05 | F2858 |
| Urgent alert threshold for conversion value difference, more than | 10 x | Multi-source conversions, Google tag vs additional data source values (more than 1000%) | 2026-12-05 | F2513, F2859 |
| US postal code digit count | 5 digits | US postal codes in enhanced conversions address data | 2026-12-05 | F2860, F2861 |
| US state abbreviation length allowed | 2 letters | US states; state names otherwise lowercase | 2026-12-05 | F2862 |
| US zip code extension digit count | 4 digits | US zip codes with optional 4-digit extension | 2026-12-05 | F2860 |
| User identifiers per click conversion upload, maximum | 5 identifiers | Google Ads API (offline click conversion upload, ClickConversion user_identifiers) | 2026-12-18 | F3783 |
| User property name length, maximum | 24 characters | Google Analytics user properties | 2026-12-17 | F2863 |
| User property value length, maximum | 36 characters | Google Analytics user properties | 2026-12-17 | F2864 |
| User-scoped custom dimensions per property, maximum | 25 dimensions | Google Analytics 4 standard property | 2026-12-17 | F2865 |
| user_id value length, maximum | 256 characters | Analytics user_id | 2026-12-17 | F2866, F2867 |
| Value upload period before activating value-based bidding, minimum | 3 weeks | Value upload before activation; or 1 to 2 conversion cycles, whichever is longer | 2026-12-05 | F2868 |
| ValueTrack random parameter and ID size | 64 bits | ValueTrack random parameter and IDs (unsigned 64-bit) | 2026-12-05 | F2869, F2870 |
| Verified conversion action update time in account | 30 minutes | Conversion actions verified in a Tag Assistant debug session | 2026-12-05 | F2871 |
| Video ad viewable, minimum time on screen | 2 seconds | Video ads while playing | 2026-12-05 | F2872 |
| Video ad viewable, share visible | 50% | Video ads while playing | 2026-12-05 | F2872, F2873 |
| Video ad viewable: minimum continuous playing time | 2 seconds | Video ads counted as viewable | 2026-12-05 | F2335, F2873 |
| Video ads under 10 seconds, must be watched in full for engagement | 10 seconds | Video ads shorter than 10 seconds | 2026-12-05 | F2874 |
| Video engagement counted after watching | 10 seconds | Video campaigns | 2026-12-05 | F2875 |
| Video engagement watch time, feed, Shorts and Discover | 5 seconds | YouTube feed or Shorts video ads, and Discover video ads (engagement) | 2026-12-05 | F2876, F2877 |
| Video engagement, minimum watch time for in-feed and masthead | 10 seconds | In-feed and masthead video ads, muted video | 2026-12-05 | F2878 |
| Video engagement, minimum watch time for in-stream, app promotion and Shorts | 10 seconds | In-stream, video app promotion and Shorts ads | 2026-12-05 | F2879, F2880 |
| Video experiment run length, recommended | 4 to 6 weeks | Video experiments, if results cannot yet be determined | 2026-12-05 | F2881 |
| Video length counted as a TrueView view, minimum | 12 seconds | Video assets for TrueView views and remarketing lists | 2026-12-05 | F2882 |
| Video pixel request count threshold for self-serve eligibility | 20 requests | Video pixel requests from September 2026, including those with 20 or more | 2026-12-05 | F2883 |
| Video view counted after watching for | 30 seconds | Video ad views, or the full ad if shorter; a click also counts | 2026-12-05 | F2884 |
| Video watch time for an engagement, minimum | 10 seconds | Video engagements beyond a standard click | 2026-12-05 | F2885 |
| View-through conversion counting window, recommended review | 30 days | Video ads: conversions counted after a viewer saw but did not click | 2026-12-05 | F2886 |
| View-through conversion matching window | 24 hours | View-through conversions matched to a view | 2026-12-05 | F2887 |
| View-through conversion window, allowed range | 1 to 30 or 1 to 4 days or weeks | View-through conversion window, custom setting | 2026-12-05 | F2888 |
| View-through install conversion window, fixed | 1 day | View-through conversion window for installs | 2026-12-05 | F2889 |
| View-through lookback window, App campaigns | 24 hours | App campaigns, including Android app view-through conversions | 2026-12-05 | F2890, F2891 |
| View-through store visit window | 1 day | Store visits after viewing an ad | 2026-12-05 | F2892 |
| Viewable area share, minimum | 50% | Display and video ads; share of area visible | 2026-12-05 | F2893, F2894 |
| Viewable time, display ads | 1 second | Display ads | 2026-12-05 | F2894 |
| Viewable time, general statement | 2 seconds | Viewable impressions in general (no format named) | 2026-12-05 | F2893 |
| Viewable time, video ads | 2 seconds | Video ads | 2026-12-05 | F2894 |
| Visible size and time for an impression to count | 1 pixel, 0 seconds | Masthead impressions once the TV is on and the image renders | 2026-12-05 | F2895 |
| Wait after Google Analytics setup before viewing data or signing in | 24 hours | Site conversion data after GA setup; GoDaddy setup sign-in wait | 2026-12-05 | F2896, F2897 |
| Wait after launching AMP landing page before testing | 2 days | Drafts and Experiments tests on AMP landing pages | 2026-12-05 | F2898 |
| Wait before backfilling conversion data, recommended minimum | 5 days | Conversion data backfilling after conversion delay | 2026-12-05 | F2899 |
| Wait before backfilling reporting after a data exclusion | 5 days | Reporting after a data exclusion was applied | 2026-12-05 | F2900, F2901 |
| Wait before comparing Analytics and Google Ads data | 24-48 hours | Google Analytics and Google Ads data synchronization | 2026-12-05 | F2902 |
| Wait before first upload after creating conversion action, minimum | 4 hours | Call conversion actions | 2026-12-05 | F2903 |
| Wait before re-uploading a conversion whose click is processing | 12 hours | Re-uploading a conversion while its click is still being processed. **One page gives two figures** (`10029210`) | 2026-12-05 | F2904 |
| Wait before re-uploading a conversion whose click is processing | 6 hours | Re-uploading a conversion while its click is still being processed. **One page gives two figures** (`10029210`) | 2026-12-05 | F2905 |
| Wait before switching to new enhanced conversions for leads action | 4 weeks | After the longer of 1-2 conversion cycles or 4 weeks | 2026-12-05 | F2906 |
| Wait before turning off offline conversion import | 1 to 2 conversion cycles | Offline import turn-off; page also names 4 weeks, wording unclear which applies | 2026-12-05 | F2907 |
| Wait before uploading conversions to a new conversion action | 4 to 6 hours | New conversion action, before the first upload | 2026-12-05 | F2908 |
| Warm-up period for side-by-side comparisons | 28 days | Side-by-side comparisons using the All conv. (by conv. time) metric | 2026-12-05 | F2909 |
| Watch time needed for a companion banner click to count as a view | 30 seconds | Companion banner clicks on video ads; click counts even under this | 2026-12-05 | F2910 |
| Website call conversions, window after initial ad click | 60 days | Website call conversions measuring calls from Google Ads | 2026-12-05 | F2911 |
| Week over week trend comparison window | 7 days | Trends comparing last 7 days with previous 7 days | 2026-12-05 | F2912 |
| Window for average impression frequency per user | 7 days | Target frequency measurement | 2026-12-05 | F2913 |
| Window for No recent conversions status | 7 to 14 days | No recent conversions status | 2026-12-05 | F2914 |
| Year over year trend comparison window | 28 days | Trends comparing last 28 days with same 28 days one year earlier | 2026-12-05 | F2915 |
| YouTube Analytics update delay before comparing recent data | 72 hours | YouTube Analytics | 2026-12-05 | F2916 |
| YouTube Reserve Brand Lift quote hold time | 72 hours | YouTube Reserve Brand Lift setup | 2026-12-05 | F2917 |
| YouTube Shorts video view threshold, watch time | 10 seconds | YouTube Shorts ads, or whole ad if shorter, or call-to-action click | 2026-12-05 | F2918 |
| Zero-value conversion uploads, not allowed without adjustments | 0 | Conversion uploads; zero-value uploads need conversion adjustments | 2026-12-05 | F2919 |

Sources: F52, F91, F189, F385, F510, F2068–F2919, F3742, F3783

## Merchant Center, feeds and shopping

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| 3D model file formats | glTF or glb | 3D models for Shopping ads and Google Search | 2026-12-05 | F2920 |
| 3D model link attribute countries | US, AU, CA, JP and IN | 3D model link attribute | 2026-12-05 | F2921 |
| 3D model texture size, maximum | 2K | Merchant Center 3D model for a product | 2026-12-17 | F2922 |
| Ad positions in Google Search carousel, maximum | 20 ad positions | Google Search carousel | 2026-12-05 | F2923 |
| Additional image link, maximum length | 2,000 characters | Merchant Center additional image link attribute | 2026-12-05 | F2924 |
| Additional product images, maximum count | 10 images | Merchant Center products; also: Merchant Center additional_image_link | 2026-12-17 | F2925, F2926 |
| Ads redirect URL length, maximum | 2,000 characters | Merchant Center ads_redirect | 2026-12-17 | F2927 |
| Advance booking window rule range | 0 to 1095 days | Hotel campaigns and Search campaigns for travel | 2026-12-05 | F2928, F2929 |
| AI Max page feeds per account, maximum | 50 million page feeds | Accounts; AI Max page feeds | 2026-12-05 | F2930 |
| Answer length, maximum | 1,000 characters | Merchant Center question_and_answer | 2026-12-17 | F2931 |
| Approved in-stock products in Demand Gen feed, minimum | 4 products | Demand Gen with a Merchant Center feed; feed stops showing below 4 | 2026-12-05 | F2932, F2933 |
| Approved products needed in ad group, minimum | 4 products | Video ad groups with products | 2026-12-05 | F2934 |
| Approved products recommended in product feed | 50 approved products | Demand Gen guidance panel for product feeds | 2026-12-05 | F2935 |
| Approved SKUs needed for a commerce media campaign, minimum | 10 SKUs | Commerce media campaigns | 2026-12-05 | F2936 |
| Asset groups per Performance Max for travel goals, maximum | 100 asset groups | Performance Max for travel goals campaigns (asset groups are properties) | 2026-12-05 | F2937 |
| Assets across all page feeds per account, default limit | 5 million assets | Accounts; all page feeds combined | 2026-12-05 | F2938 |
| Assets per hotel property, maximum | 100 assets | Each hotel property asset set | 2026-12-05 | F2939 |
| Assets per page feed, maximum | 16 million assets | Each page feed | 2026-12-05 | F2940 |
| Availability date, maximum length | 25 characters | Merchant Center availability date, ISO 8601 format | 2026-12-05 | F2941 |
| Brand attribute, maximum length | 70 characters | Merchant Center brand attribute | 2026-12-05 | F2942 |
| Brand length, maximum | 70 characters | Merchant Center brand | 2026-12-17 | F2943 |
| BTO ads mileage value required | 0 KM or Miles | BTO vehicle ads | 2026-12-05 | F2944 |
| Business data image recommended maximum file size | 6 MB | Business data images | 2026-12-05 | F2945 |
| Business data image size | 300 x 300 pixels | Business data images, at 72 dpi | 2026-12-05 | F2945 |
| Business data sets per account, maximum | 100 data sets | Business data feeds | 2026-12-05 | F2946 |
| Business locations for Performance Max store goals, minimum | 10 business locations | Performance Max store goals | 2026-12-05 | F2947 |
| Characters per color value, maximum | 40 characters | Color attribute, per color | 2026-12-05 | F2948 |
| CO2 emissions value for electric engines | 0 g/km | Electric engines, CO2 emissions attribute | 2026-12-05 | F2949 |
| Color attribute length, maximum | 100 characters | Color attribute | 2026-12-05 | F2948 |
| Colour length per colour, maximum | 40 characters | Merchant Center color. **Similar rows give different figures**; this figure: Google page `7052112` | 2026-12-17 | F2950 |
| Colour length, maximum | 100 characters | Merchant Center color (40 per colour). **Similar rows give different figures**; this figure: Google page `7052112` | 2026-12-17 | F2950 |
| Commerce media campaign duration, recommended minimum | 30 days | Commerce media campaigns | 2026-12-05 | F2951 |
| Countries where 3D and AR experiences are available | US, CA, AU, JP and IN | 3D and AR product experiences | 2026-12-05 | F2952 |
| Custom label length, maximum | 100 characters | Merchant Center custom_label_0 to custom_label_4 | 2026-12-17 | F2953 |
| Custom label unique values across account, maximum | 1,000 unique values | Merchant Center custom label attributes, per custom label | 2026-12-05 | F2954 |
| Custom label value length | 1 to 100 characters | Merchant Center custom label values | 2026-12-05 | F2955 |
| Custom labels per product data, maximum | 5 custom labels | Product data for use in listing groups | 2026-12-05 | F2956 |
| Custom labels per product, maximum | 5 labels | Merchant Center products, custom labels 0 to 4 | 2026-12-17 | F2957, F2958 |
| Custom labels per product, maximum | 5 custom labels | Merchant Center products | 2026-12-05 | F2959 |
| Custom parameter key or value length, maximum | 16 characters | Custom parameter keys and values | 2026-12-05 | F2960 |
| Custom parameter key or value size, maximum | 200 bytes | Custom parameter keys and values | 2026-12-05 | F2960 |
| Custom parameters per feed item, maximum | 3 key:value pairs | Custom parameters in business data feeds | 2026-12-05 | F2960 |
| Custom template item title, recommended maximum | 25 characters | Business data feeds, Custom template; double-width languages have a separate limit | 2026-12-05 | F2961 |
| Custom template item title, recommended maximum in double-width languages | 12 characters | Business data feeds, Custom template, double-width languages | 2026-12-05 | F2961 |
| Cutoff time, value for no cutoff | 23:59 | Merchant Center cutoff time; 24-hour format | 2026-12-05 | F2962 |
| Data source sync and review time after submit or update | 24 to 48 hours | Data sources | 2026-12-05 | F2963 |
| date_first_registered length, maximum | 25 characters | date_first_registered attribute | 2026-12-05 | F2964 |
| Default downpayment when the attribute is missing | 0.00 | Vehicle financing downpayment attribute | 2026-12-05 | F2965, F2966 |
| Description attribute, maximum length | 5,000 characters | Merchant Center description attribute, plain text | 2026-12-05 | F2967 |
| Disapproval after inaccurate business data feed | 30 days | Business data feeds with inaccurate or incomplete data | 2026-12-05 | F2968 |
| Distinct Group IDs for Demand Gen feed products, minimum | 4 Group IDs | Products in a Demand Gen feed | 2026-12-05 | F2969 |
| Document link attribute, maximum length | 2,000 characters | Merchant Center document link attribute | 2026-12-05 | F2970 |
| Document link values, maximum | 5 values | Merchant Center document link attribute | 2026-12-05 | F2970 |
| Dynamic Ad Group delivery start after first setup, typical maximum | 24 hours | First Dynamic Ad Group setup | 2026-12-05 | F2971 |
| Dynamic flights feed asset set, maximum | 2 million assets | Dynamic flights feed asset sets | 2026-12-05 | F2972 |
| Dynamic hotels and rentals feed asset set, maximum | 3.24 million assets | Dynamic hotels and rentals feed asset sets | 2026-12-05 | F2973 |
| Dynamic jobs feed asset set, maximum | 3.8 million assets | Dynamic jobs feed asset sets | 2026-12-05 | F2974 |
| Dynamic local feed asset set, maximum | 900,000 assets | Dynamic local feed asset sets | 2026-12-05 | F2975 |
| Dynamic real estate feed asset set, maximum | 5 million assets | Dynamic real estate feed asset sets | 2026-12-05 | F2976 |
| EAN GTIN length | 13 digits | Merchant Center GTIN values, EAN type | 2026-12-05 | F2977 |
| Eligible products, minimum before too-few-products message | 4 products | Product group filters | 2026-12-05 | F2978 |
| Eligible products, minimum before too-few-products message | 4 products | Demand Gen Merchant Center feeds | 2026-12-05 | F2979 |
| Excluded country code length | 2 characters | Excluded countries for Shopping ads, ISO 3166-1 alpha-2 code | 2026-12-05 | F2980 |
| Excluded products can still get impressions for | 48 hours | Excluded products in Shopping campaigns | 2026-12-05 | F2981 |
| Expiration date, maximum days in the future | 30 days | Merchant Center expiration date attribute; latency of several hours may occur | 2026-12-05 | F2982 |
| external_seller_id, length range | 1 to 50 characters | Merchant Center external_seller_id attribute | 2026-12-05 | F2983 |
| Feed error appearance delay after upload | 3 to 4 hours | Image, address and feed errors after upload | 2026-12-05 | F2984–F2986 |
| Feed file size limit for SFTP upload | 500 MB | Large feed files uploaded by SFTP | 2026-12-05 | F2987 |
| Feed image file size, maximum | 11.4 MB | Feed images | 2026-12-05 | F2988, F2989 |
| Feed image pixel count, maximum | 6 million pixels | Feed images | 2026-12-05 | F2988, F2989 |
| Feed image recommended size | 300 px x 300 px pixels | Business data feed images | 2026-12-05 | F2989, F2990 |
| Feed review time, maximum | 3 days | Newly enabled campaign with dynamic ads and unreviewed feed | 2026-12-05 | F2991 |
| Final URL maximum length in business data feed | 2,048 characters | Business data feeds | 2026-12-05 | F2992 |
| Formatted price length, maximum | 20 characters | Formatted price, replaces Price in the ad when included | 2026-12-05 | F2993 |
| Futsu sha engine size range | 660 to 2000 cc | Futsu sha vehicle category | 2026-12-05 | F2994 |
| Google Ads accounts linked to one Merchant Center account, maximum | 500 Google Ads accounts | Merchant Center accounts. **Similar rows give different figures**; this figure: Google page `6372658` | 2026-12-05 | F2995 |
| GTIN field, maximum total numeric characters | 50 numeric characters | Merchant Center GTIN field; spaces and dashes ignored | 2026-12-05 | F2996 |
| GTIN length per value, maximum | 14 characters | Merchant Center gtin | 2026-12-17 | F2997 |
| GTIN length, maximum | 50 numeric characters | Merchant Center gtin (14 per value) | 2026-12-17 | F2997 |
| GTIN value, maximum numeric characters | 14 numeric characters | Merchant Center GTIN field, per value | 2026-12-05 | F2996 |
| Handling business day configurations, maximum | 10 configurations | Merchant Center handling time settings; also: Merchant Center shipping_handling_business_days | 2026-12-17 | F2998, F2999 |
| Hotel campaign conversion value decimal places, maximum | 2 decimal places | Hotel campaign conversion value | 2026-12-05 | F3000 |
| Hotel campaign type, delay to appear after linking | 72 hours | Hotel campaigns after linking in Hotel Center | 2026-12-05 | F3001 |
| Hotel center asset set, maximum | 50,000 assets | Hotel center asset sets | 2026-12-05 | F3002 |
| Hotel Center properties linked to a campaign, maximum | 100 properties | Hotel Center accounts linked for use in a campaign | 2026-12-05 | F3003, F3004 |
| Hotel class range, lowest to highest stars | 0 to 5 stars | Hotel class field; 0 means not specified | 2026-12-05 | F3005 |
| Hotels linked from Hotel Center, maximum without Hotel API | 100 hotels | Performance Max for travel goals; accounts above 100 properties cannot use the linked Hotel Center account | 2026-12-05 | F3006–F3008 |
| Hotels per Performance Max for travel goals campaign, maximum | 100 hotels | Performance Max for travel goals campaigns | 2026-12-05 | F3009 |
| HTTP status required for a working vehicle page | 200 | Vehicle description pages | 2026-12-05 | F3010 |
| Image link URL length, maximum | 2,000 characters | Merchant Center additional_image_link | 2026-12-17 | F3011 |
| Images per campaign at maximum asset count | 20 images | Performance Max for travel goals with 100 hotels; publishing can fail at this count | 2026-12-05 | F3012 |
| Item group filter rules, limit | 20,000 rules | Item group filter values | 2026-12-05 | F3013 |
| Item groups per ad group, maximum | 1 item group | Ad groups; Search campaigns for travel | 2026-12-05 | F3014–F3016 |
| item_group_id, maximum length | 50 characters | Merchant Center item_group_id attribute, alphanumeric | 2026-12-17 | F3017, F3018 |
| item_group_title, maximum length | 150 characters | Merchant Center item_group_title attribute | 2026-12-17 | F3019, F3020 |
| JAN GTIN length | 8 or 13 digits | Merchant Center GTIN values, JAN type | 2026-12-05 | F2977 |
| Kei Jidosha engine size, upper bound | 660 cc | Kei Jidosha vehicle category | 2026-12-05 | F3021 |
| Length of travel rule, maximum | 360 days | Hotel campaigns | 2026-12-05 | F3022 |
| Lifestyle image link length, maximum | 2,000 characters | Merchant Center lifestyle_image_link | 2026-12-17 | F3023 |
| Listing groups per Performance Max asset group, maximum | 1,000 listing groups | Each Performance Max asset group | 2026-12-05 | F3024, F3025 |
| Local product asset set, maximum | 700,000 assets | Local product asset sets | 2026-12-05 | F3026 |
| Material attribute, maximum length | 200 characters | Merchant Center material attribute | 2026-12-05 | F3027 |
| Material length, maximum | 200 characters | Merchant Center material | 2026-12-17 | F3028 |
| Maximum approval time for a new product feed | 3 days | New product feeds in Google Ads | 2026-12-05 | F3029 |
| Maximum approval time for a new product feed | 4 business days | New feed policy review in Merchant Center | 2026-12-05 | F3030 |
| Maximum assets in dynamic custom feed asset set | 21 million assets | Dynamic custom feed asset sets | 2026-12-05 | F3031 |
| Maximum assets in dynamic education feed asset set | 5 million assets | Dynamic education feed asset sets | 2026-12-05 | F3032 |
| Maximum assets in dynamic travel feed asset set | 1.5 million assets | Dynamic travel feed asset sets | 2026-12-05 | F3033 |
| Maximum dynamic custom feeds per account | 110 feeds | Accounts; same 110 limit applies to each dynamic feed type | 2026-12-05 | F3034 |
| Maximum handling time, minimum whole number value | 0 | Merchant Center maximum handling time attribute | 2026-12-05 | F3035 |
| Maximum loyalty tiers for member pricing | 7 tiers | Member pricing annotations via Customer Match, and Merchant Center loyalty integration in ads | 2026-12-05 | F3036, F3037 |
| Maximum product groups per account | 20,000 product groups | Accounts | 2026-12-05 | F3038 |
| Merchant Center change sync delay | 24-48 hours | Merchant Center feed, product and custom label changes reaching Google Ads | 2026-12-05 | F3039–F3044 |
| Merchant Center data feed expiry after upload | 30 days | Shopping campaigns using a Merchant Center feed | 2026-12-05 | F3045 |
| Merchant Center feed refresh interval, maximum | 30 days | Merchant Center feeds | 2026-12-05 | F3046 |
| Minimum product image size for YouTube Shopping on Connected TV | 500 x 500 pixels | Product images in Merchant Center catalog for YouTube Shopping ads | 2026-12-05 | F3047, F3048 |
| Mobile link length, maximum | 2,000 characters | Merchant Center mobile_link | 2026-12-17 | F3049 |
| Mobile phone screen size, maximum | 7 inches | Device type: smartphones (screen smaller than this) | 2026-12-05 | F3050 |
| Model attribute length, maximum | 150 characters | Vehicle model attribute | 2026-12-05 | F3051 |
| MPN attribute, maximum length | 70 characters | Merchant Center MPN attribute, alphanumeric | 2026-12-05 | F3052 |
| MPN length, maximum | 70 characters | Merchant Center mpn | 2026-12-17 | F3053 |
| New 3D models may appear on Search after being added to feed, maximum | 2 weeks | 3D models in product feed | 2026-12-05 | F3054 |
| New car price must be greater than | 0.00 | New car price attribute in vehicle ads | 2026-12-05 | F3055 |
| New Merchant Center product feed approval time, maximum | 3 days | New Merchant Center product feeds | 2026-12-05 | F3056 |
| New vehicle maximum mileage | 200 miles or kilometers | Vehicles counted as new | 2026-12-05 | F3057, F3058 |
| No data source or account changes before live stream | 72 hours | YouTube livestream | 2026-12-05 | F3059 |
| Operator count below which a connectivity partner is recommended | 100 operators | Attractions, tour operators, activity providers, reservation systems | 2026-12-05 | F3060, F3061 |
| Page feed crawl time after creation or change, typical maximum | 24 hours | Page feeds | 2026-12-05 | F3062 |
| Page feed crawl time after new or edited feed | 2 to 14 days | Google Ads page feeds; average, depends on feed size | 2026-12-05 | F3063 |
| Page feed spreadsheet columns, minimum | 2 columns | Page feed spreadsheet: Page URL and Custom label | 2026-12-05 | F3064 |
| Page feed URL required HTTP status | 200 HTTP status | Every URL in a page feed must return this status | 2026-12-05 | F3065 |
| Page feed URL, maximum custom labels | 20 custom labels | Google Ads page feed URLs | 2026-12-05 | F3066 |
| Page feeds per account, maximum | 100 page feeds | Each Google Ads account, Dynamic Search Ads | 2026-12-05 | F3067 |
| Page feeds per account, maximum | 180 page feeds | Accounts; no AI Max condition stated | 2026-12-05 | F3068 |
| Page feeds, maximum rows per account | 5 million rows | Page feeds in Google Ads accounts | 2026-12-05 | F3069 |
| Pattern attribute length, maximum | 100 characters | Pattern attribute | 2026-12-05 | F3070 |
| Pattern length, maximum | 100 characters | Merchant Center pattern | 2026-12-17 | F3071 |
| Paused product, maximum days before disapproval | 14 days | Merchant Center products paused in Merchant Center | 2026-12-05 | F3072 |
| Pickup later offers time to appear as local inventory ads | 24 to 48 hours | Selected pickup later offers | 2026-12-05 | F3073 |
| popularity_rank, allowed range | 0 to 100.0 | Merchant Center popularity_rank attribute | 2026-12-05 | F3074 |
| Price for physical goods subscriptions, required value | 0 | Merchant Center price attribute for physical goods subscriptions | 2026-12-05 | F3075 |
| Price minimum, zero not allowed | 0 | Merchant Center price; exceptions: mobile devices with contract, physical goods subscriptions | 2026-12-05 | F3076, F3077 |
| Price value for lease-only vehicles | 0 | Lease-only vehicles with no cash price | 2026-12-05 | F3078 |
| Processing time for most URLs in a new page feed | 24 hours | Page feed URLs; longer for very large feeds | 2026-12-05 | F3079 |
| Product category insight comparison period | 7 or 28 days | Product category insights | 2026-12-05 | F3080 |
| Product data refresh interval, maximum | 30 days | Merchant Center product data; products expire after this without refresh | 2026-12-05 | F3081, F3082 |
| Product description length, maximum | 5,000 characters | Merchant Center product data: description | 2026-12-17 | F3083 |
| Product detail attribute value length, maximum | 1,000 characters | Merchant Center product_detail | 2026-12-17 | F3084 |
| Product details per product, maximum | 100 product details | Merchant Center product_detail | 2026-12-17 | F3085 |
| Product filter must allow more than this many products | 3 products | Product groups, when product group filters are used | 2026-12-05 | F3086 |
| Product group selected for ad group filter, minimum items | 20 items | Ad group product group filter | 2026-12-05 | F3087 |
| Product group subdivision levels, maximum | 7 levels | Shopping product groups | 2026-12-05 | F3088 |
| Product groups per Shopping ad group, maximum | 5,000 product groups | Shopping ad groups | 2026-12-05 | F3089 |
| Product highlight length, maximum | 150 characters | Merchant Center product_highlight | 2026-12-17 | F3090 |
| Product highlights, required count range | 2 to 100 highlights | Merchant Center product highlights; describe only the product | 2026-12-05 | F3091 |
| Product ID attribute, maximum length | 50 characters | Merchant Center product ID attribute | 2026-12-17 | F3092, F3093 |
| Product image aspect ratio range | 0.6 to 1.4 | Products shown in Video action campaign ads | 2026-12-05 | F3094 |
| Product image fill of frame | 75% to 90% | Product images in Merchant Center | 2026-12-05 | F3095 |
| Product image size, minimum, enforced from 2027-01-31 | 500 x 500 pixels | Merchant Center product images (image_link) | 2026-12-17 | F3096 |
| Product images shown below a video ad, minimum | 4 images | Video ads with a product feed | 2026-12-05 | F3097 |
| Product length, width and height range | 1 to 3000 cm or in | Merchant Center products; decimals allowed | 2026-12-05 | F3098 |
| Product offers recommended, minimum | 10 product offers | Merchant Center and Ads campaigns | 2026-12-05 | F3099 |
| Product reviews needed before ratings show, minimum | 3 reviews | Product ratings on Shopping ads | 2026-12-05 | F3100 |
| Product status update wait after fixing issues | 3 to 5 business days | Product status after fixes are made | 2026-12-05 | F3101 |
| Product title length, maximum | 150 characters | Merchant Center product data: title | 2026-12-17 | F3102 |
| Product title length, recommended (less than) | 65 characters | Product titles in product feeds | 2026-12-05 | F3103 |
| Product type attribute, maximum length | 750 characters | Merchant Center product type attribute, alphanumeric | 2026-12-17 | F3104, F3105 |
| Product type listing group subdivision depth, maximum | 5 levels | Product type listing groups | 2026-12-05 | F3106 |
| Product video length, recommended maximum | 240 seconds | Merchant Center video_link | 2026-12-17 | F3107 |
| Product video length, recommended minimum | 6 seconds | Merchant Center video_link | 2026-12-17 | F3107 |
| Product video resolution, recommended minimum | 720p (1280x720) | Merchant Center video_link | 2026-12-17 | F3108 |
| Product video URL length, maximum | 2,000 characters | Merchant Center video_link | 2026-12-17 | F3109 |
| Product weight range | 0 to 2000 lb, oz, g or kg | Merchant Center product weight; decimals allowed | 2026-12-05 | F3110 |
| product_detail section and attribute name, maximum length | 140 characters | Merchant Center product_detail attribute names, each | 2026-12-17 | F3111–F3113 |
| Products in feed, minimum | 4 products | Product feed for Video campaigns | 2026-12-05 | F3114 |
| Products in feed, recommended count | more than 4 products | Video campaigns | 2026-12-05 | F3114 |
| Products in feed, recommended minimum for best results | 50 products | Demand Gen campaigns with a Merchant Center feed | 2026-12-05 | F3115 |
| Products per campaign, recommended best practice | 50 products | Campaigns with product feeds | 2026-12-05 | F3116 |
| Products per campaign, recommended minimum for eligibility across placements | 4 products | Campaigns with product feeds, all placements | 2026-12-05 | F3116 |
| Promotion ID length, maximum | 50 characters | Merchant Center promotion_id | 2026-12-17 | F3117 |
| Promotion IDs per product, maximum | 10 promotion IDs | Merchant Center products; also: Merchant Center promotion_id | 2026-12-17 | F3118, F3119 |
| Properties per product shown before search box, threshold | 5 properties | Product properties display | 2026-12-05 | F3120 |
| Question and answer pairs per product, maximum | 30 values | Merchant Center question_and_answer | 2026-12-17 | F3121 |
| Question and answer text, maximum length each | 1,000 characters | Merchant Center question and answer text | 2026-12-05 | F3122 |
| Question length, maximum | 1,000 characters | Merchant Center question_and_answer | 2026-12-17 | F3123 |
| question_and_answer, maximum total characters | 10,000 characters | Merchant Center question_and_answer attribute, all values together | 2026-12-17 | F3121, F3124 |
| question_and_answer, maximum values | 30 values | Merchant Center question_and_answer attribute | 2026-12-05 | F3124 |
| Recommended approved products in Demand Gen feed | 50 products | Merchant Center feed used by Demand Gen | 2026-12-05 | F3125 |
| Recommended maximum listing groups | 1,000 listing groups | Performance Max listing groups; more is not recommended | 2026-12-05 | F3126 |
| Redirects allowed on a vehicle description page URL, maximum | 2 redirects | Vehicle description page URLs | 2026-12-05 | F3127 |
| Required pagetype values to add to site | 4 values | Dynamic ads when pagetype values are missing | 2026-12-05 | F3128 |
| Return policy label, maximum length | 100 characters | Merchant Center return policy label | 2026-12-17 | F3129, F3130 |
| Review wait before contacting support | 5 business days | Product review | 2026-12-05 | F3131 |
| Rules per item group, maximum | 20,000 rules | Item groups in ad groups | 2026-12-05 | F3016, F3132 |
| Sale price effective date, maximum length | 51 characters | Merchant Center sale price effective date attribute | 2026-12-05 | F3133 |
| Same-day shipping handling time value | 0 business days | Merchant Center maximum handling time for products shipped the same day | 2026-12-05 | F3134 |
| Scheduled feed upload file size, maximum | 500 MB | Scheduled .csv feed uploads | 2026-12-05 | F3135 |
| Scheduled upload minute increments | 15 minutes | Scheduled business data uploads; only 0, 15, 30 or 45 minutes | 2026-12-05 | F3136 |
| Secondary materials after the primary material, maximum | 2 materials | Merchant Center material | 2026-12-17 | F3137 |
| Secondary materials per product, maximum | 2 values | Merchant Center material attribute, after one primary material | 2026-12-05 | F3138 |
| Shipping label, maximum length | 100 characters | Merchant Center shipping label attribute | 2026-12-17 | F3139, F3140 |
| Shipping length, width and height range, centimetres | 1 to 400 cm | Merchant Center shipping dimensions in cm; inch range is a separate row | 2026-12-05 | F3141 |
| Shipping length, width and height range, inches | 1 to 150 inches | Merchant Center shipping dimensions in inches; cm range is a separate row | 2026-12-05 | F3141 |
| Shipping price range | 0 to 1000 USD | Merchant Center shipping price attribute | 2026-12-05 | F3142 |
| Shipping weight range, imperial | 0 to 2000 lbs | Merchant Center shipping weight in imperial units; metric range is a separate row | 2026-12-05 | F3143 |
| Shipping weight range, metric | 0 to 1000 kg | Merchant Center shipping weight in metric units; imperial range is a separate row | 2026-12-05 | F3143 |
| Shopping or YouTube policy issues fixed before livestream, minimum | 2 weeks | YouTube livestream | 2026-12-05 | F3144 |
| short_title, maximum length | 150 characters | Merchant Center short_title attribute | 2026-12-17 | F3145, F3146 |
| short_title, recommended length range | 5 to 65 characters | Merchant Center short_title attribute, recommended | 2026-12-17 | F3146, F3147 |
| Size length, maximum | 100 characters | Merchant Center size | 2026-12-17 | F3148 |
| size_system, maximum values | 2 values | Merchant Center size_system attribute | 2026-12-05 | F3149 |
| size_type, maximum values | 2 values | Merchant Center size_type attribute | 2026-12-05 | F3150 |
| Star rating scale | 1 to 5 stars | Star rating feed attribute | 2026-12-05 | F3151 |
| Store code limit | 64 | Vehicle fulfillment store code attribute | 2026-12-05 | F3152 |
| Store codes per in-store vehicle fulfillment, maximum | 500 store codes | In-store vehicle fulfillment, colon-delimited store codes | 2026-12-05 | F3152, F3153 |
| Store data fix to appear on Needs attention page | 24 to 72 hours | Local store data fixes, product Needs attention page | 2026-12-05 | F3154–F3156 |
| Store data source file rows, maximum | 10,000 rows | Store data source files | 2026-12-05 | F3157 |
| Store data source information expiry | 90 days | Store data sources | 2026-12-05 | F3158 |
| Store data source re-upload interval, to avoid expiry | 30 days | Store data sources | 2026-12-05 | F3159 |
| Store phone number format | E.164, E.123 or RFC-3966 | Store data sources | 2026-12-05 | F3160 |
| Store rating reviews, age window | 24 months | Store ratings reviews collected for a country | 2026-12-05 | F3161 |
| Store rating, minimum average to display on text ads | 3.5 stars | Store ratings on text ads | 2026-12-05 | F3162 |
| Store rating, reviews needed for most merchants | 100 reviews | Store ratings for text ads, reviews collected within 24 months | 2026-12-05 | F3163 |
| store_code parameter length, maximum | 60 characters | Local Shopping products store_code parameter | 2026-12-05 | F3164 |
| Subscription period length, must be greater than | 0 | Merchant Center subscription period length, whole number | 2026-12-05 | F3165 |
| Tablet screen size, minimum | 7 inches | Device type: tablets (typically this size or larger) | 2026-12-05 | F3166 |
| Things to do price availability window when no availability in 7 days, maximum | 120 days | Things to do prices, from the user query | 2026-12-05 | F3167 |
| Things to do price must be bookable within, minimum | 7 days | Things to do prices; prices not bookable within this window are not allowed | 2026-12-05 | F3168 |
| Time for new Dynamic Search Ads campaigns to start serving | 24-48 hours | New Dynamic Search Ads campaigns | 2026-12-05 | F3169 |
| Title attribute, maximum length | 150 characters | Merchant Center product data, title attribute | 2026-12-05 | F3170 |
| Total custom labels, account-wide maximum | 5,000 labels | Custom labels across the account | 2026-12-05 | F2955 |
| Transit business day configurations, maximum | 10 configurations | Merchant Center transit time settings; also: Merchant Center shipping_transit_business_days | 2026-12-17 | F3171, F3172 |
| Travel Promotion Ads at top of desktop hotel search results, maximum | 2 ads | Desktop search results for hotel searches | 2026-12-05 | F3173 |
| Travel Promotion Ads in carousel below booking links, maximum | 9 ads | Hotel Overview tab, below booking links | 2026-12-05 | F3174 |
| Travel Promotion Ads in top carousel of Hotel Search list view, maximum | 9 ads | Hotel Search list view | 2026-12-05 | F3175 |
| Trim attribute length, maximum | 150 characters | Vehicle trim attribute | 2026-12-05 | F3176 |
| Trim levels per model, recommended minimum | 3 trim levels | Vehicle feed, per model | 2026-12-05 | F3177 |
| Unique custom label values per attribute, account-wide maximum | 1,000 values | Custom label attributes across the account | 2026-12-05 | F2955 |
| Unique values per custom label across an account, maximum | 1,000 values | Merchant Center custom labels | 2026-12-17 | F3178 |
| Unit pricing base measure, allowed integer values | 1, 2, 4, 8, 10, 100 | Merchant Center unit pricing base measure | 2026-12-05 | F3179 |
| Unit pricing base measure, allowed metric combinations | 75cl, 750ml, 50kg, 1000kg | Merchant Center unit pricing base measure | 2026-12-05 | F3180 |
| Unlisted test live stream run before going live | 1 week | YouTube livestream product tagging | 2026-12-05 | F3181 |
| UPC-E code length required on submission | 12 digits | Merchant Center; 8-digit UPC-E must be converted first | 2026-12-05 | F3182 |
| Uploaded business data file size, csv and tsv, maximum | 500 MB | Business data files in .csv or .tsv format | 2026-12-05 | F3183 |
| Uploaded business data file size, other types, maximum | 50 MB | Business data files other than .csv and .tsv | 2026-12-05 | F3183 |
| Variant option name and value text, maximum length | 250 characters | Merchant Center variant option attributes | 2026-12-05 | F3184 |
| variant_option, maximum total characters | 5,000 characters | Merchant Center variant_option attribute, all values together | 2026-12-05 | F3185 |
| variant_option, maximum values | 30 values | Merchant Center variant_option attribute | 2026-12-05 | F3185 |
| Vehicle ads review time after data source upload | 3-5 business days | Vehicle ads review after signing up | 2026-12-05 | F3186 |
| vehicle_fulfillment repeats per offer, maximum | 3 times | vehicle_fulfillment attribute, one repeat per option type | 2026-12-05 | F3187–F3189 |
| vehicle_option characters per value, maximum | 256 characters | vehicle_option attribute values | 2026-12-05 | F3190, F3191 |
| vehicle_option values per offer, maximum | 200 values | vehicle_option attribute | 2026-12-05 | F3190, F3191 |
| Videos per campaign at maximum asset count | 50 videos | Performance Max for travel goals with 100 hotels; publishing can fail at this count | 2026-12-05 | F3012 |
| VIN digit count | 1-17 digits | VIN attribute in vehicle feeds. **Similar rows give different figures**; this figure: Google page `14154510` | 2026-12-05 | F3192 |
| VIN digit count | 17 digits | VIN attribute in vehicle feeds; must be unique per vehicle. **Similar rows give different figures**; this figure: Google page `16635968` | 2026-12-05 | F3193 |
| Wait before re-upload after persistent invalid store code error | 24 hours | Store data source | 2026-12-05 | F3194 |
| Year attribute digit count | 4 digits | Vehicle year attribute in feeds and vehicle ads (optional in ads) | 2026-12-05 | F3195, F3196 |
| YouTube store onboarding completed before livestream | 4 weeks | YouTube livestream | 2026-12-05 | F3197 |

Sources: F2920–F3197

## Leads, calls and messaging

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| Additional business photos, maximum | 100 photos | Business profile | 2026-12-05 | F1963 |
| Advance migration notification before migration date | 14 days | Account administrator, business profile migration | 2026-12-05 | F3198 |
| Booking becomes billable after checkout | 45 days | Commission (per stay) bookings; billing starts no earlier than this | 2026-12-05 | F3199–F3202 |
| Booking reconciliation deadline after checkout, maximum | 45 days | Commission (per stay) bookings; corrections allowed until this point | 2026-12-05 | F3203–F3207 |
| Business categories per pay-per-lead campaign | 1 to 10 categories | Pay-per-lead campaigns, including Local Services migration | 2026-12-05 | F3208, F3209 |
| Business locations, recommended minimum for local actions campaigns | 5 business locations | Campaigns with local actions | 2026-12-05 | F3210 |
| Business locations, recommended minimum for store visit or store sales campaigns | 10 business locations | Campaigns with store visits or store sales | 2026-12-05 | F3211 |
| Business name length, maximum | 12 characters | Call ads, double-width languages. **Similar rows give different figures**; this figure: Google page `6341403` | 2026-12-05 | F3212 |
| Business name length, maximum | 25 characters | Call ads, languages that are not double-width. **Similar rows give different figures**; this figure: Google page `6341403` | 2026-12-05 | F3212 |
| Call assets, recommended count | 1 | Call assets, maximum 1 per goal | 2026-12-05 | F3213 |
| Call count lookback window for showing ads to callers | 30 days | Showing ads to callers, account level | 2026-12-05 | F3214 |
| Call length for a unique Click ID, minimum | 15 seconds | Call details forwarding; calls longer than this get a unique Click ID | 2026-12-05 | F3215 |
| Call recording availability after call date | 30 days | Call recordings | 2026-12-05 | F3216 |
| Call recordings kept in Lead Manager, maximum | 30 days | Call recordings and sensitive conversation history | 2026-12-05 | F3217 |
| Call reporting change delay in live ads | 24 hours | Call reporting changes after saving | 2026-12-05 | F3218 |
| Caller phone number tracked, minimum call length | 15 seconds | Calls tracked by caller number, except India | 2026-12-05 | F3219 |
| Callouts per category in pay-per-lead campaign, maximum | 6 callouts | Pay-per-lead campaigns | 2026-12-05 | F3220 |
| Conversion cycles to wait before judging performance | 1-2 conversion cycles | Campaigns with local actions | 2026-12-05 | F3221 |
| Criteria to qualify automatically for featured actions | 3 criteria | Campaigns for featured actions in Google Ads | 2026-12-05 | F3222 |
| CSV lead download window | 30 days | CSV download of leads | 2026-12-05 | F3223 |
| Custom photos uploadable during campaign setup | 100 photos | Lead campaign setup; additional custom photos | 2026-12-05 | F3224 |
| Days over which lead quality is assessed | 30 days | Call and lead quality assessment, continuous | 2026-12-05 | F3225 |
| Delay after linking Search Console before call assets take effect | 24 hours | Call assets; resubmission needed for review | 2026-12-05 | F3226 |
| Description line 1 length, maximum | 45 characters | Call ads, double-width languages. **Similar rows give different figures**; this figure: Google page `6341403` | 2026-12-05 | F3227 |
| Description line 1 length, maximum | 90 characters | Call ads, languages that are not double-width. **Similar rows give different figures**; this figure: Google page `6341403` | 2026-12-05 | F3227 |
| Description line 2 length, maximum | 45 characters | Call ads, double-width languages. **Similar rows give different figures**; this figure: Google page `6341403` | 2026-12-05 | F3228 |
| Description line 2 length, maximum | 90 characters | Call ads, languages that are not double-width. **Similar rows give different figures**; this figure: Google page `6341403` | 2026-12-05 | F3228 |
| Display path length, maximum | 15 characters | Call ads, languages that are not double-width; fills from Final URL or Verification URL domain | 2026-12-05 | F3229 |
| Display path length, maximum | 7 characters | Call ads, double-width languages | 2026-12-05 | F3229 |
| Final reminder email after advance migration notice | 7 days | Business profile migration | 2026-12-05 | F3230 |
| Google Business Profile reviews recommended | 5 reviews | Lead campaigns; aim for at least this many reviews | 2026-12-05 | F3231 |
| Google forwarding number connects after viewing ad | 30 minutes | Calls to a Google forwarding number, most markets | 2026-12-05 | F3232 |
| Google forwarding number connects after viewing ad, certain markets | 2 hours | Calls to a Google forwarding number in certain markets | 2026-12-05 | F3232 |
| Headline 1 length, maximum | 15 characters | Call ads, double-width languages. **Similar rows give different figures**; this figure: Google page `6341403` | 2026-12-05 | F3233 |
| Headline 1 length, maximum | 30 characters | Call ads, languages that are not double-width. **Similar rows give different figures**; this figure: Google page `6341403` | 2026-12-05 | F3233 |
| Headline 2 length, maximum | 15 characters | Call ads, double-width languages. **Similar rows give different figures**; this figure: Google page `6341403` | 2026-12-05 | F3234 |
| Headline 2 length, maximum | 30 characters | Call ads, languages that are not double-width. **Similar rows give different figures**; this figure: Google page `6341403` | 2026-12-05 | F3234 |
| Lead data export through Google Ads API, maximum | 60 days | Automatic lead export to a CRM through the Google Ads API | 2026-12-05 | F3235–F3237 |
| Lead form background image size | 1200 x 628 pixels | Google Ads API (lead form asset); the page says the dimensions must be exactly this size | 2026-12-18 | F3752 |
| Lead form description, maximum length | 30 characters | Lead forms | 2026-12-05 | F3238 |
| Lead form headline, maximum length | 30 characters | Lead forms | 2026-12-05 | F3239 |
| Lead form qualifying questions per form, maximum | 5 questions | Google Ads API (lead form asset, custom question fields) | 2026-12-18 | F3753 |
| Lead storage period in Google Ads | 60 days | Leads from lead form assets; download them often | 2026-12-05 | F3240–F3242 |
| Leads from removed lead form, download window | 30 days | Lead form leads after the form is removed | 2026-12-05 | F3243 |
| Locations needed for Business Profile Locations dashboard, minimum | 10 locations | Businesses with locations, for bulk management | 2026-12-05 | F3244 |
| Maximum response time for message and booking goals recommended | 24 hours | Message and booking goals; recommended only if you can respond this fast | 2026-12-05 | F3245 |
| Messaging restrictions per campaign, maximum | 40 restrictions | Campaigns | 2026-12-05 | F3246, F3247 |
| Minimum call length before caller phone number is shown | 15 seconds | Reported calls; India and Japan are excepted for the phone number display | 2026-12-05 | F3248, F3249 |
| Minimum calls at account level before ads show to callers | 1,000 calls | Showing ads to callers, account level | 2026-12-05 | F3214 |
| Minor business profile change sync time | 24 hours | Minor business profile changes sync to Google Ads | 2026-12-05 | F3250 |
| Monthly leads above which Target CPA can be considered | 15 leads per month | Lead campaigns; switch only after creation if cost per lead is too high | 2026-12-05 | F3251 |
| Monthly leads below which campaign stays on Maximize Conversions | 15 leads per month | Lead campaigns migrated to Performance Max pay-per-lead goals | 2026-12-05 | F3252 |
| Phone number format required for call assets | E.164 | Call asset numbers; other formats are disapproved as Unverified Phone Number | 2026-12-05 | F3253 |
| Phone snippet timeout, default | 5,000 milliseconds | Phone snippet number fetch | 2026-12-05 | F3254 |
| Repeat contact window for duplicate callers | 15 days | Call leads; repeat callers in this window are invalid leads or not charged again | 2026-12-05 | F3255–F3257 |
| Saved Google forwarding number, inactivity window | 60 days | Saved Google forwarding numbers; each call resets the window | 2026-12-05 | F3258–F3260 |
| Seconds on line for a missed call to count as a valid lead | 20 seconds | Missed calls during business hours; timer starts at first key press in automated menu; ring rule applies to unanswered calls | 2026-12-05 | F3261–F3263 |
| Store-goal campaign run length, recommended minimum | 30 days | Store-goal campaigns; shorter seasonal campaigns are allowed | 2026-12-05 | F3264 |
| Structured callouts selectable per business category | 6 callouts | Lead campaigns migrated from Local Services ads, per business category | 2026-12-05 | F3265 |
| Time for Salesforce fixes to appear in Google Ads | 24 hours | Salesforce changes in Google Ads | 2026-12-05 | F3266 |
| Verification review time after significant business name or address change | 24 to 48 hours | Significant business name or address change; campaign may pause | 2026-12-05 | F3267 |
| Wait time after persistent Salesforce error is fixed | 24 hours | Salesforce-linked accounts; wait, or unlink and relink | 2026-12-05 | F3268 |

Sources: F1963, F3198–F3268, F3752, F3753

## App campaigns

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| App campaign description length, maximum | 90 characters | App campaign text assets | 2026-12-05 | F3269–F3271 |
| App campaign descriptions, maximum count | 5 | App campaign text assets | 2026-12-05 | F3269, F3271 |
| App campaign feed, recommended minimum items | 10 items | Feed attached to an App campaign | 2026-12-05 | F3272 |
| App campaign headline length, maximum | 30 characters | App campaign text assets | 2026-12-05 | F3270, F3273, F3274 |
| App campaign headlines, maximum count | 5 | App campaign text assets | 2026-12-05 | F3273, F3274 |
| App campaign image file formats | jpg or .png | App campaign images | 2026-12-05 | F3275, F3276 |
| App campaign image file size, maximum | 5 MB | App campaign images (.jpg or .png) | 2026-12-05 | F3275, F3276 |
| App campaign video ad length tested, recommended range | 15 to 30 seconds | App campaign video ads, starting point | 2026-12-05 | F3277 |
| App conversion windows or days for new iOS campaigns, minimum | 30 days | New iOS campaigns; at least two conversion windows, whichever is longer | 2026-12-05 | F3278 |
| App status change delay, conversion dates | 12 to 24 hours | App conversions and Google Play download dates | 2026-12-05 | F3279 |
| Campaigns judged by budget rank, top | 7 campaigns | Apps with more than 8 campaigns; judge campaigns beyond the top 7 by budget only after consolidation | 2026-12-05 | F3280 |
| Campaigns per app before consolidation, maximum | 8 campaigns | Apps; planned removal for apps with on-device measurement event data, not yet | 2026-12-05 | F3280, F3281 |
| Conversions before judging or changing App campaign performance, minimum | 100 conversions | App campaigns | 2026-12-05 | F3282, F3283 |
| Daily budget multiple of target bid, pre-registration and tCPI install | 50 times target bid | App pre-registration campaigns and install campaigns using tCPI | 2026-12-05 | F3284, F3285 |
| Deep Link Agent version 1, links handled at a time | 1 link | Deep Link Agent version 1; bulk URL automation not yet available | 2026-12-05 | F3286 |
| Deep linking experiment run time before final decisions, minimum | 14 days | App Connect deep linking A/B test | 2026-12-05 | F3287 |
| Default conversion window, when not customized | 30 days | App campaigns | 2026-12-05 | F3288 |
| Deferred deep link test expiry | 24 hours | Diagnostic test DDL in GA4F SDK; must be repeated after expiry | 2026-12-05 | F3289 |
| Deferred deep link, time to install and open app | 24 hours | Deferred deep links; after 24 hours user goes to generic home page | 2026-12-05 | F3290, F3291 |
| Dynamic App Links, required Android API level | 35 | Dynamic App Links path, exclusion and query parameter features | 2026-12-05 | F3292 |
| Dynamic rule update check frequency | about once a week | Android 15 or later with Google Play services | 2026-12-05 | F3293 |
| Events in SKAdNetwork schema, recommended minimum conversion events per day | 10 conversion events per day | Each event in SKAdNetwork schema; must be more than this | 2026-12-05 | F3294 |
| HTML5/Playable conversion window after engagement | 30 days | HTML5/Playable ads: app install counted after an engagement | 2026-12-05 | F3295 |
| Impressions recommended for App Connect deep linking A/B test | 10,000 impressions | Last 30 days; Search Ads campaigns created in Google Ads | 2026-12-05 | F3296 |
| Install attribution window, pre-registration | 90 days | App campaigns for pre-registration | 2026-12-05 | F3297 |
| iOS app ID length | 9 digits | iOS app entries (mobileapp::1- prefix) | 2026-12-05 | F3298 |
| iOS app install campaigns per app, recommended maximum | 8 campaigns | iOS app install campaigns per iOS app, without on-device measurement data; not a hard limit | 2026-12-05 | F3299–F3301 |
| iOS Apple App Site Association file, maximum size uncompressed | 128 KB | iOS deep link app association file | 2026-12-05 | F3302 |
| iOS conversion modeling adjustment time | 7 to 10 days | iOS conversion modeling for deterministic signal or SKAdNetwork fluctuations | 2026-12-05 | F3303, F3304 |
| iOS install bid multiplier over Android | 1.5 times Android bid | App install bids on iOS | 2026-12-05 | F3305 |
| iOS install campaign limit, to be removed in future | 8 campaigns | iOS app install campaigns for apps with on-device measurement event data (future change) | 2026-12-05 | F3306 |
| iOS tCPA multiplier over Android | 1.5 times Android bid | App tCPA bids on iOS | 2026-12-05 | F3307 |
| Maximum days from pre-registration availability to launch | 90 days | App campaigns for apps in pre-registration on Play Console | 2026-12-05 | F3308 |
| Minimum app deep link clicks for qualifying app activity | 1 click | App deep link clicks in the past 28 days, for the card | 2026-12-05 | F3309 |
| Minimum daily users completing an in-app action | 10 users per day | In-app action used to optimize App campaigns | 2026-12-05 | F3310, F3311 |
| Minimum installs for App campaign for engagement | 50,000 installs | App campaigns for engagement | 2026-12-05 | F3312, F3313 |
| Minimum share of spend deep-linked to pass coverage check | 10% of spend | App campaigns in App Connect hub; campaigns below this fail coverage check | 2026-12-05 | F3314 |
| Modeled conversions for App campaigns, delay to appear | 5 days | App campaign modeled conversions, on top of existing delays | 2026-12-05 | F3315 |
| Partner SDK wait or timeout setting, minimum | 5 seconds | Branch and Singular SDK configuration for ODM timeout | 2026-12-05 | F3316, F3317 |
| Pre-registration App campaign headline ideas, maximum | 5 | Pre-registration App campaigns | 2026-12-05 | F3318 |
| Pre-registration App campaign headlines, minimum | 2 | Pre-registration App campaigns | 2026-12-05 | F3318 |
| Pre-registration lead time before pre-launch marketing, minimum | 2 weeks | App pre-registration | 2026-12-05 | F3319 |
| Pre-registration start lead time, high interest | 9 to 12 weeks | App pre-registration campaigns with huge expected interest | 2026-12-05 | F3320 |
| Pre-registration start lead time, most campaigns | 3 to 6 weeks | App pre-registration campaigns | 2026-12-05 | F3320 |
| Propagation time for iOS app-site-association changes, maximum | 48 hours | iOS apple-app-site-association file changes | 2026-12-05 | F3321 |
| Recommended events for Maximize conversions for in-app actions | 1 or 2 events | App campaigns; events of similar value | 2026-12-05 | F3322 |
| Recommended installs per day for SKAdNetwork schema design | 50 installs per day | SKAdNetwork conversion value schema for App campaigns | 2026-12-05 | F3323 |
| Rollout share needed for custom store listing compatibility | 100% | Custom store listings in app campaigns | 2026-12-05 | F3324 |
| Share of app deep links misconfigured before fix recommendation | 10% | App deep link fix recommendation | 2026-12-05 | F3325 |
| SKAdNetwork fine conversion value range | 0 to 63 | SKAdNetwork fine conversion values sent to ad networks | 2026-12-05 | F3326 |
| Stabilization time after bid and budget changes | 2 weeks | App campaigns | 2026-12-05 | F3327 |
| tCPA bid increase over actual CPA for in-app event | 20% | App tCPA after data collects, for the targeted in-app event | 2026-12-05 | F3328 |
| tCPI bid increase for in-app action targeting | 20% | App campaigns targeting users likely to do an in-app action; over baseline tCPI | 2026-12-05 | F3329 |
| Time for app to become selectable after test limit removed | 24-48 hours | App campaigns, after removing a test download limit | 2026-12-05 | F3330 |
| Time for approved custom store listing to appear, maximum | 6 hours | Google Ads selection after Google Play approval | 2026-12-05 | F3331 |
| Unique pre-registration events per day, suggested minimum | 10 events | App campaigns for pre-registration | 2026-12-05 | F3285 |
| View-through conversion lookback, default | 24 hours | View-through conversions for App Connect | 2026-12-05 | F3332 |
| Window for qualifying app activity, maximum age | 28 days | App card; account must record app activity | 2026-12-05 | F3309, F3333 |

Sources: F3269–F3333

## Policy and review

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| Account open time for HTML5 creatives, minimum (more than) | 90 days | HTML5 creatives | 2026-12-05 | F3334 |
| Ad and asset policy review time, typical | 1-2 business days | Ad and asset policy review | 2026-12-05 | F3335 |
| Ad review time before contacting Google | 2 business days | Ads still under review; contact Google for information | 2026-12-05 | F3336 |
| Ad review time for new accounts or image and video formats, maximum | 5 business days | New accounts or image or video formats | 2026-12-05 | F3337 |
| Ad under review before contacting Google Ads support, minimum | 2 business days | Ads under review | 2026-12-05 | F3338 |
| Advanced Verification appeal or processing time, typical | 6-8 weeks | Advanced Verification appeals and processing | 2026-12-05 | F3339–F3341 |
| Advertiser verification status update time after documents | 5 to 7 business days | Advertiser verification status | 2026-12-05 | F3342 |
| Age of policy decision eligible for in-account appeal, maximum | 6 months | In-account appeals; older decisions go to Google Ads support | 2026-12-05 | F3343 |
| Appeal processing suspension for misuse | 7 days | Certain appeals, if appeals are misused | 2026-12-05 | F3344 |
| Appeal suspension window after too many unique appeals | 24 hours | Unique appeals submitted in one window | 2026-12-05 | F3345 |
| Appeal window after eligibility notice | 30 days | Appeals and clarifications to pause a scheduled account removal | 2026-12-05 | F3346–F3348 |
| Appeals per account per week, maximum | 3 appeals per week | Account appeals; a new appeal cannot be submitted while one is under review | 2026-12-05 | F3349 |
| Appeals per ad, maximum | 3 appeals | Each ad | 2026-12-05 | F3350 |
| Automatic re-review time after a vehicle page fix, maximum | 72 hours | Vehicle description page issues after a fix | 2026-12-05 | F3351 |
| Bid adjustment for age, gender and parental status, required value | 0% | US and Canada, Consumer Finance policy | 2026-12-05 | F3352 |
| Brand Lift sensitive info policy, child age cutoff | under 13 | Brand Lift policies; status as a child under 13 is sensitive info | 2026-12-05 | F3353 |
| Brand verification request review time, typical | 3 days | Brand verification requests | 2026-12-05 | F3354 |
| Business days under review before checking ad status | 2 business days | Ads under review more than this many full business days | 2026-12-05 | F3355 |
| Check back time for in-progress appeal | 24 hours | Appeals with In progress status | 2026-12-05 | F3356 |
| CMP response time to tag consent request, maximum | 500 milliseconds | TCF v2.0 consent management platforms; slower response runs tag in restricted mode | 2026-12-05 | F3357–F3359 |
| Corners that must be visible in verification documents | 4 corners | Verification documents | 2026-12-05 | F3360 |
| DBA document manual review time | 48 hours | DBA documents submitted for verification | 2026-12-05 | F3361 |
| Deadline for required checks after campaign and billing setup | 30 days | Required checks after creating campaign and setting up billing | 2026-12-05 | F3362 |
| Gameplay classification review time for new ad group video | 7 days | Newly added ad group videos | 2026-12-05 | F3363 |
| Grace period to complete verification tasks | 30 days | Advertisers after campaign activation; not locksmiths or garage door services | 2026-12-05 | F3364, F3365 |
| HTML5 access application status update time, maximum | 7 business days | HTML5 access applications | 2026-12-05 | F3366 |
| HTML5 lifetime account spend threshold (more than) | 1,000 USD | Requesting HTML5 access; an additional criterion for approval | 2026-12-05 | F3367, F3368 |
| HTML5 lifetime account spend threshold (more than) | 9,000 USD | HTML5 creatives | 2026-12-05 | F3369 |
| Identity verification attempts before appeal is blocked, maximum | 3 attempts | Selected advertisers who fail identity verification | 2026-12-05 | F3370 |
| Identity verification submission review time | 2 days | Identity verification submissions | 2026-12-05 | F3371 |
| Landing page redirects, maximum (must be fewer than) | 10 redirects | Landing pages reachable by AdsBot | 2026-12-05 | F3372 |
| Lead time to upload holiday ads, recommended minimum | 2 weeks | New holiday ads and asset groups | 2026-12-05 | F3373 |
| Manual appeal re-review time, maximum | 48 hours | Manual appeal in Google Ads for a vehicle page disapproval | 2026-12-05 | F3374 |
| Manual review time for a product appeal, maximum | 7 business days | Product appeals in Merchant Center | 2026-12-05 | F3375 |
| Maximum appeals per ad | 3 appeals | Each ad; further appeals need customer support | 2026-12-05 | F3376 |
| Maximum strikes per policy for repeat violations | 3 strikes | Repeat violations in Google Ads | 2026-12-05 | F3377 |
| Mileage difference between product data and vehicle page, maximum | 3% | Vehicle ads mileage matching; above this warns or suspends the account | 2026-12-05 | F3378, F3379 |
| Minimum age for tobacco or alcohol sales for badge use | 21 years | Badge cannot appear on materials selling tobacco or alcohol to persons under 21 | 2026-12-05 | F3380 |
| Minimum age for users of dating and companionship ads | 18 years | Dating and companionship ads | 2026-12-05 | F3381 |
| Minimum age under Advanced Verification | 18 years | Advertiser and each customer under Advanced Verification | 2026-12-05 | F3382 |
| Minimum display time for political ad disclosures | 4 seconds | Political ads on YouTube TV, readable contrasting font | 2026-12-05 | F3383 |
| Minimum lead time to submit Masthead ads | 3 days | YouTube Masthead ads before serving date | 2026-12-05 | F3384 |
| Minimum time to submit a suspension appeal | 6 months | Suspended advertisers; counted from suspension date | 2026-12-05 | F3385 |
| Minimum user age to access Google Ads | 18 years | Google Ads users and account admins | 2026-12-05 | F3386, F3387 |
| Notice period for Google records requests, minimum | 7 days' notice | Commissions (per stay) reporting accuracy review | 2026-12-05 | F3388 |
| Pause on certain appeals seen as misuse | 7 days | Certain billing or payment suspension appeals | 2026-12-05 | F3389 |
| PII breach notice detection window | 7 days | PII breach notices; detections from a given URL in the past period | 2026-12-05 | F3390 |
| Policy approval time after creative change | 24 to 48 hours | Creative changes, which reactivate policy approval | 2026-12-05 | F3391 |
| Policy review time for new campaigns | 1 to 2 days | New campaigns | 2026-12-05 | F3392 |
| Policy review time for new or edited ads | 24 to 48 hours | New or edited ads | 2026-12-05 | F3393 |
| Policy team compliance confirmation time, maximum | 2 weeks | Fixed-issue option on the breach response form | 2026-12-05 | F3394 |
| Price range position on aggregator pages, top portion | 20% | Aggregators, homepage and landing pages, desktop and mobile | 2026-12-05 | F3395 |
| Product review request completion time | 3 business days | Things to do product review requests | 2026-12-05 | F3396 |
| Promotion text duration, maximum | 6 months | Promotion text in responsive display ads (about) | 2026-12-05 | F3397 |
| Re-review time after editing sexual content ad | 24-48 hours | Sexual content ads and assets, after saving an edit | 2026-12-05 | F3398 |
| Re-verification frequency after verification | 12 months | Advanced Verification, once every 12 months | 2026-12-05 | F3399 |
| Response time for requests to add a brand | 3-6 weeks | Requests to add a brand | 2026-12-05 | F3400 |
| Responsive display asset review time, typical maximum | 24 hours | Responsive display ads | 2026-12-05 | F3401 |
| Review and reactivation time after outstanding balance cleared | 24 to 48 hours | Accounts suspended for an outstanding balance | 2026-12-05 | F3402 |
| Review time after saving edits to an ad | 24-48 hours | Edited or new ads, assets and products under policy review | 2026-12-05 | F3403, F3404 |
| Review time after significant business detail change | 24 to 48 hours | Significant business detail changes | 2026-12-05 | F3405 |
| Review time before a minor edit can re-trigger queue | 7 full business days | Ads or assets still under review | 2026-12-05 | F3406 |
| Review time for complex formats, maximum | 7 business days | Some complex formats in Demand Gen and Discovery campaigns | 2026-12-05 | F3407 |
| Review time for most feed items, maximum | 3 business days | Most feed items | 2026-12-05 | F3408 |
| Review time for new assets before they can serve | 48 hours | New assets added to asset groups | 2026-12-05 | F3409 |
| Review time for new campaign or ad before serving | 24 hours | New campaigns and ads | 2026-12-05 | F3410 |
| Review time for newly created or edited ads | 1-2 days | Newly created or edited ads | 2026-12-05 | F3411 |
| Review time for newly created or edited ads | 1 to 2 days | Ads checked for policy compliance | 2026-12-05 | F3412, F3413 |
| Review time for uploaded business information assets, maximum | 2 business days | Business information assets | 2026-12-05 | F3414 |
| Screening and verification time after documents submitted | 3 to 4 weeks | Screening and verification after documents are submitted | 2026-12-05 | F3415 |
| Share of linked store locations verified in Business Profile, minimum | 90% | Location assets | 2026-12-05 | F3416 |
| Specialist response time for suspension appeals | 3 to 5 business days | Suspension appeals | 2026-12-05 | F3417 |
| Spend above which account without a campaign can be created | 1,000 USD | Eligible advertisers in good standing with Google Ads policy | 2026-12-05 | F3418 |
| Standard review time for Demand Gen and Discovery ads | 3-5 business days | Demand Gen and Discovery campaigns | 2026-12-05 | F3407 |
| Strikes per policy, maximum | 3 strikes | Google Ads accounts, per policy | 2026-12-05 | F3419 |
| Suspension length for first violation, maximum | 7 days | First violation not resolved during the warning period | 2026-12-05 | F3420 |
| System review time after ads are created | 24 to 48 hours | Newly created ads | 2026-12-05 | F3421 |
| Text disclaimer, maximum length | 90 characters | Responsive search ad text disclaimers | 2026-12-05 | F3422 |
| Time before approved GDN ads start serving | 12 hours | New GDN campaigns | 2026-12-05 | F3423 |
| Time without impressions before checking sexual content classification | 24 hours | Ads with no impressions | 2026-12-05 | F3424 |
| Typical ad review time | 1 business day | Most ads | 2026-12-05 | F3425 |
| Typical ad review time | 24 to 48 hours | Most ads; Performance Max ads also 24 to 48 hours | 2026-12-05 | F3337, F3426, F3427 |
| Typical re-review time for ads | 48 hours | Ads under re-review, serving paused | 2026-12-05 | F3428 |
| Typical time for manual deep link verification form | 10 to 15 days | Manual deep link verification form | 2026-12-05 | F3429 |
| Verification code length | 6 digits | Verification code taken from the last digits of the Google charge on the bank account | 2026-12-05 | F3430 |
| Verification document file types | PDF, JPG or PNG | Verification documents | 2026-12-05 | F3360 |
| Verification document review time | 7 business days | Submitted verification documents; ads keep running during review or stay paused until approval after grace | 2026-12-05 | F3431, F3432 |
| Verification time after submitting documents, maximum | 5 business days | Verification after documents are submitted | 2026-12-05 | F3433 |
| Voucher redemption window for ticket or activity vouchers, maximum | 120 days | Vouchers for specific tickets or activities, clearly marked as vouchers | 2026-12-05 | F3434 |
| Wait between appeals for same ads or campaigns, minimum | 24 hours | Appeals, including after a duplicate appeal result | 2026-12-05 | F3435, F3436 |
| Warning before account suspension for trademark violations, minimum | 7 days | Trademark violations | 2026-12-05 | F3437 |
| Warning before suspension for other violations, minimum | 7 days | Other violations leading to suspension | 2026-12-05 | F3438 |
| Warning notice before suspension for repeat violations, minimum | 7 days | Repeat violations | 2026-12-05 | F3439 |
| Warning period before disapproval for aggregators | 28 days | Aggregators advertising offers from unlicensed dealers | 2026-12-05 | F3440 |
| Warning period before suspension for sexual content violations, minimum | 7 days | Google Ads accounts, sexual content policy | 2026-12-05 | F3441 |
| Window to appeal a suspension | 30 days | Account suspensions, counted from suspension date | 2026-12-05 | F3442 |
| YouTube TV ad approval lead time before launch | 2 business days | YouTube TV ads | 2026-12-05 | F3443 |

Sources: F3334–F3443

## Accounts, access and API limits

| Limit | Value | Applies to | Checked | Source |
|---|---|---|---|---|
| Account age to use HTML5 creatives, minimum | 90 days | Accounts open more than this period | 2026-12-05 | F3444 |
| Account count above which Campaigns page needs a filter | 500 accounts | Campaigns page with more than 500 accounts | 2026-12-05 | F3445 |
| Account IDs per request form, maximum | 25 account IDs | Carbon Footprint request form across Google Ads, DV360, SA360 and CM360 | 2026-12-05 | F3446 |
| Account name length | 255 characters | Google Ads API (account) | 2026-12-17 | F3447 |
| Account open time needed to use image assets, minimum | 60 days | Image assets | 2026-12-05 | F3448 |
| Account spend needed for insights access | 10,000 USD | Insights access without corporate domain grant; spend in last quarter | 2026-12-05 | F3449 |
| Account strategists certified, minimum share | 50% | Account strategists in Google Partner requirements | 2026-12-05 | F3450 |
| Account type transfer completion time, maximum | 24 hours | Account type transfer | 2026-12-05 | F3451 |
| Account-level negative keywords per account | 1,000 negative keywords | Each account | 2026-12-05 | F3452 |
| Accounts one link ID can be shared with, maximum | 20 accounts | Google Ads account link ID sharing | 2026-12-05 | F3453 |
| Accounts passing data quality review for agency Provider status, minimum | 5 accounts | Agency Provider automation for Vehicle Ads, Merchant Center sub-accounts | 2026-12-05 | F3454, F3455 |
| Accounts per email for a new MCC, maximum | 5 accounts | Email for a new MCC, including draft accounts | 2026-12-05 | F3456 |
| Accounts set up per week, maximum | 15 accounts per week | Automatic or manual payments profile | 2026-12-05 | F3457 |
| Accounts set up per week, monthly invoicing profile, maximum | 1,500 accounts per week | Monthly invoicing payments profile | 2026-12-05 | F3458 |
| Active non-manager account limit, spend 10,000 to under 500,000 USD | 2,500 accounts | Manager accounts whose highest monthly spend in last 12 months is 10,000 USD to under 500,000 USD | 2026-12-05 | F3459 |
| Active non-manager account limit, spend under 10,000 USD | 50 accounts | Manager accounts whose highest monthly spend in last 12 months is under 10,000 USD | 2026-12-05 | F3460 |
| Activity groups per ad group, maximum | 20,000 activity groups | Things to do ad groups | 2026-12-05 | F3461 |
| Ad group auto-pause age, created more than this many months ago | 13 months | Ad groups with zero impressions in the past 13 months | 2026-12-05 | F3462 |
| Ad group name length | 256 characters | Google Ads API (ad group). **Similar rows give different figures**; this figure: Google page `system-limits`; the AdGroup reference page gives a different figure in the next row, and the two pages may not count the same unit | 2026-12-18 | F3463, F3732 |
| Ad group name length, AdGroup reference page | Fewer than 255 full-width characters | Google Ads API (ad group); UTF-8; must not be empty on creation. **Similar rows give different figures**; this figure: Google page `AdGroup` reference; see the 256 characters row from `system-limits` | 2026-12-18 | F3732 |
| Ad group themes requests per second per account, maximum | 2 requests per second | KeywordPlanIdeaService.GenerateAdGroupThemes | 2026-12-17 | F3464 |
| Ad groups per campaign, maximum | 100 ad groups | Local and App campaigns. **Similar rows give different figures**; this figure: Google page `6372658` | 2026-12-05 | F3465 |
| Ad groups per campaign, maximum | 20,000 ad groups | Campaigns generally; Local and App limit is a separate row. **Similar rows give different figures**; this figure: Google page `1722093` | 2026-12-05 | F1976 |
| Ad groups per travel campaign, maximum | 20,000 ad groups | Travel campaigns | 2026-12-05 | F3466, F3467 |
| Administrators that trigger Multi-Party Approval | 3 or more administrators | Accounts: inviting users or changing administrator privileges (one page says 3 or more, another says more than 3). **Pages disagree**; this figure: Google page `17423445` | 2026-12-05 | F3468 |
| Administrators that trigger Multi-Party Approval | more than 3 administrators | Accounts: inviting users or changing administrator privileges (one page says 3 or more, another says more than 3). **Pages disagree**; this figure: Google page `16891189` | 2026-12-05 | F3469 |
| Ads per account, active and paused, maximum | 4 million ads | Accounts | 2026-12-05 | F3470 |
| Alerts shown on Status review card, maximum | 2 alerts | Status review card on Campaigns Overview; count of extra alerts shown | 2026-12-05 | F3471 |
| Approval request expiry without a decision | 20 days | Multi-party approval requests | 2026-12-05 | F3472 |
| Asset group name length | 1 to 128 | Google Ads API (asset group); unique under a campaign; the page does not say characters or bytes | 2026-12-18 | F3729 |
| Asset groups pre-filled in AI-assisted setup, maximum | 5 asset groups | Performance Max campaigns with more than 5 asset groups; top 5 by 30-day spend | 2026-12-05 | F3473 |
| Audience insights requests per day per account, approximate maximum | 200 requests per day | AudienceInsightsService.GenerateAudienceCompositionInsights and GenerateSuggestedTargetingInsights | 2026-12-17 | F3474 |
| Audience insights targeting metrics requests per second per Google Cloud project, maximum | 2 requests per second | AudienceInsightsService.GenerateTargetingSuggestionMetrics | 2026-12-17 | F3475 |
| Auto-cancel after reactivation with no activity for | 3 months | Reactivated accounts with no activity and no ads served | 2026-12-05 | F3476 |
| Automated rule run delay after trigger, usual maximum | 2 hours | Automated rules | 2026-12-05 | F3477 |
| Automated rule run time after trigger, standard | 2 hours | Automated rules | 2026-12-05 | F3478–F3480 |
| Automatic account limit for new manager account with no spend | 50 accounts | New manager accounts with no spend | 2026-12-05 | F3481 |
| Automatic reminders before a linking request expires, maximum | 2 reminders | Pending Payments profile linking requests, sent to approver | 2026-12-05 | F3482 |
| Backend sync time for linked Business Profile locations | 48 to 72 business hours | Linked Business Profile locations, complete sync | 2026-12-05 | F3483 |
| Bidding strategy name length | 1 to 255 bytes | Google Ads API (bidding strategy); UTF-8 bytes, trimmed | 2026-12-18 | F3775 |
| Billing and account budget mutate operations per request, maximum | 1 operation | Billing and account budget services (Google Ads API) | 2026-12-17 | F3484 |
| Bulk upload processing time limit | 2 hours | Every bulk upload | 2026-12-05 | F3485 |
| Bulk upload processing timeout | 2 hours | Bulk uploads | 2026-12-05 | F3486 |
| Bulk upload spreadsheet rows, maximum | 1 million rows | Bulk upload spreadsheets | 2026-12-05 | F3487 |
| Bulk upload spreadsheet size, maximum | 50 MB | Bulk upload spreadsheets | 2026-12-05 | F3488 |
| Bulk-uploaded file details viewable, maximum age | 90 days | Details of bulk-uploaded files in Google Ads | 2026-12-05 | F3489 |
| Business Profile category change visible in Google Ads | 48 hours | Business Profile category changes | 2026-12-05 | F3490 |
| Business Profile changes sync to Google Ads | 24-48 hours | Business Profile changes | 2026-12-05 | F3491 |
| Campaign budget name length | 1 to 255 bytes | Google Ads API (campaign budget); UTF-8 bytes, trimmed | 2026-12-18 | F3730 |
| Campaign drafts per account, maximum | 25 campaign drafts | All Google Ads accounts | 2026-12-05 | F3492 |
| Campaign drafts per account, maximum | 25 drafts | Accounts; a new campaign is not created or published once 25 drafts exist | 2026-12-05 | F3493, F3494 |
| Campaign name length | 256 characters | Google Ads API (campaign) | 2026-12-17 | F3495 |
| Campaign spend in 90 days that requires certification per product area | 500 USD | Product areas with campaign spend in 90 days | 2026-12-05 | F3496, F3497 |
| Campaigns per account, active and paused, maximum | 10,000 campaigns | Accounts | 2026-12-05 | F1976 |
| Campaigns per account, maximum | 100 campaigns | Google Ads accounts; paused campaigns count toward the limit | 2026-12-05 | F3498 |
| Campaigns per Things to do Center account, maximum | 5,000 campaigns | Things to do Center accounts | 2026-12-05 | F3499 |
| Carbon Footprint report requests per advertiser, maximum | 5 requests per day | Advertisers requesting Carbon Footprint reports | 2026-12-05 | F3500 |
| Carbon Footprint requests processed per day, maximum | 10,000 requests per day | All advertisers combined | 2026-12-05 | F3501 |
| Certification time to count toward Partner requirement, maximum | 48 hours | Certifications earned in Skillshop | 2026-12-05 | F3502 |
| Certifications needed per product area, minimum | 1 certification | Product areas meeting the spend threshold | 2026-12-05 | F3497 |
| Certifications required per qualifying product area, minimum | 1 certification | Product areas meeting the spend threshold | 2026-12-05 | F3496 |
| Chain location changes, appearance delay | 1 day | Business Profile chain location changes in Google Ads | 2026-12-05 | F3503 |
| Change history lookback | 2 years | Change history | 2026-12-05 | F3504 |
| Change history retention | 2 years | Account, campaign and ad group changes | 2026-12-05 | F3505 |
| Changed entities for full change history details, maximum | 2,000 entities | Change history page; fewer than this many entities | 2026-12-05 | F3506 |
| Client account link deadline after transfer, maximum | 7 days | Client accounts transferred to a manager account; ads stop if late | 2026-12-05 | F3507 |
| Client account structure depth, maximum | 6 levels | Client account structure | 2026-12-05 | F3508 |
| Confirm it's you challenge frequency, once per period | 24 hours | Confirm it's you challenges, general or after sensitive actions | 2026-12-05 | F3509, F3510 |
| Core categories checked by Demand Gen guidance panel | 6 core categories | Demand Gen campaign guidance panel | 2026-12-05 | F3511 |
| Corporate email allowlist request review time, maximum | 7 business days | Corporate email domain allowlist requests for insights access; reviewed weekly | 2026-12-05 | F3512 |
| Custom columns per account, maximum | 1,000 custom columns | Each account | 2026-12-05 | F3513 |
| Custom parameters per account level, maximum | 8 parameters | Any account level except the account level itself | 2026-12-05 | F3514 |
| Data center equipment emissions spread period | 4 years | Carbon Footprint reports, data center equipment embodied emissions | 2026-12-05 | F3515 |
| Data center facility emissions spread period | 20 years | Carbon Footprint reports, data center facility embodied emissions | 2026-12-05 | F3516 |
| Data Manager connections across all destinations, maximum | 100 connections | Google Ads Data Manager | 2026-12-05 | F3517 |
| Data sync time after linking accounts | 24 to 48 hours | Linked accounts or changed settings | 2026-12-05 | F3518 |
| Data window most recommendations are trained on | 28 days | Most recommendations | 2026-12-05 | F3519 |
| Days a paused campaign is scored at account or MCC level | 7 days | Recommendations at account or MCC level; still paused after this, not scored | 2026-12-05 | F3520, F3521 |
| Days a paused campaign is scored at campaign level | 7-90 days | Recommendations at campaign level | 2026-12-05 | F3519 |
| Days to meet Partner requirements before losing benefits | 60 days | Google Partners that stop meeting requirements | 2026-12-05 | F3522 |
| Default delay before 2-Step Verification requirement starts | 7 days | Manager account 2-Step Verification requirement, default start date | 2026-12-05 | F3523 |
| Default gRPC message size | 4 MB | Google Ads API (gRPC default) | 2026-12-17 | F3524 |
| Delay for Business Profile address changes in Smart campaigns | 24 to 48 hours | Business Profile address changes in Smart campaigns | 2026-12-05 | F3525 |
| Deleted payment profile closure becomes permanent | 30 days | Payment profiles deleted by customer request | 2026-12-05 | F3526, F3527 |
| Developer-token daily operation limit window | A sliding 24 hour period | Google Ads API access levels | 2026-12-18 | F3780 |
| Developer-token operations per day, Basic access level | 15,000 API operations | Google Ads API, test and production accounts | 2026-12-18 | F3528, F3778 |
| Developer-token operations per day, Explorer access level, production accounts | 2,880 API operations | Google Ads API, production accounts | 2026-12-18 | F3529, F3777 |
| Developer-token operations per day, Explorer access level, test accounts | 15,000 API operations | Google Ads API, test accounts only | 2026-12-18 | F3777 |
| Developer-token operations per day, Standard access level | Unlimited | Google Ads API, test and production accounts | 2026-12-18 | F3779 |
| Developer-token operations per day, Test access level | 15,000 API operations | Google Ads API, test accounts only | 2026-12-18 | F3530, F3531, F3776 |
| Dismissed recommendation hidden period | 30 or 60 days | Recommendations, depending on reason for dismissal | 2026-12-05 | F3532 |
| Domain allowlisting review time, maximum | 7 business days | Domain allowlisting requests, reviewed weekly | 2026-12-05 | F3533 |
| Exact date filter month value range | 1 to 12 | between_dates filter, exact date | 2026-12-05 | F3534 |
| Exact date filter year format | 4 digits | between_dates filter, exact date | 2026-12-05 | F3534 |
| Excluded IP blocks per campaign | 500 | Google Ads API (criterion) | 2026-12-18 | F3535, F3736 |
| Experiment description length | 1 to 2048 | Google Ads API (experiment) | 2026-12-18 | F3774 |
| Experiment name length | 1 to 1024 | Google Ads API (experiment) | 2026-12-18 | F3773 |
| Expiring access reminder emails sent before end | 7 and 1 days | Users with expiring access and administrators of temporary access | 2026-12-05 | F3536, F3537 |
| Filter types per metric in a custom column, maximum | 2 filter types | Custom columns | 2026-12-05 | F3538 |
| Final URL length | 2,047 bytes | Google Ads API (criterion). **Similar rows give different figures**; this figure: Google page `system-limits` | 2026-12-17 | F3539 |
| Flagged modifications that trigger full change report link, threshold | 100 flagged modifications | Accounts with more than this many flagged modifications | 2026-12-05 | F3540 |
| Google Ads accounts created per week, maximum | 2,500 accounts per week | Accounts generally | 2026-12-05 | F3541 |
| Google Ads accounts linkable to one YouTube channel, maximum | 300 accounts | YouTube channels linking Google Ads accounts. **Similar rows give different figures**; this figure: Google page `3063482` | 2026-12-05 | F3542 |
| Google Ads accounts linked per Hotel Center account, maximum | 200 accounts | Hotel Center accounts linking Google Ads accounts | 2026-12-05 | F3543 |
| Google Ads accounts linked to a Things to do account, maximum | 10 accounts | Things to do accounts | 2026-12-05 | F3544 |
| Google Ads accounts linked to one Business Manager, maximum | 20 accounts | Business Manager linking | 2026-12-05 | F3545 |
| Google Ads accounts linked to one Merchant Center account, maximum | 500 accounts | Merchant Center linking. **Similar rows give different figures**; this figure: Google page `12499498` | 2026-12-05 | F3546 |
| Google Ads accounts per email address, including manager accounts | 20 accounts | Each email address; manager accounts count toward the limit | 2026-12-05 | F3547 |
| Google Ads accounts per Google Account, maximum | 20 accounts | One Google Account with direct access or linked, including manager accounts | 2026-12-05 | F3548, F3549 |
| Google Ads accounts that can share one email address, maximum | 20 accounts | Accounts using the same email address; manager accounts count | 2026-12-05 | F3550 |
| Google Ads certification assessment, minimum passing score | 80% | Google Ads certification assessments | 2026-12-05 | F3551 |
| Google Ads certification assessment, time limit | 75 minutes | Google Ads certification assessments | 2026-12-05 | F3552 |
| Google Maps locations linked to account, maximum | 10 | Google Ads accounts when no Business Profile or chain option works | 2026-12-05 | F3553 |
| Google Maps locations synced per batch, maximum | 10 locations | Linking Google Maps locations to Google Ads | 2026-12-05 | F3554, F3555 |
| Google technical support appointment reschedules, maximum | 3 reschedules | Google technical support appointment | 2026-12-05 | F3556 |
| Grace period to access account after switch request | 30 days | Users receiving a switch request; request email states a 4-week grace period | 2026-12-05 | F3557, F3558 |
| Granular reporting date segmentation lookback, maximum | 37 months | Daily, hourly and weekly segments in Google Ads API reporting, from 2026-06-01 | 2026-12-17 | F3559 |
| Guided recommendation categories shown, maximum | 3 categories | Guided recommendations, top categories by impact | 2026-12-05 | F3560 |
| Inactivity before accounts created from a manager are canceled (more than) | 120 days | Accounts created from a manager account | 2026-12-05 | F3561 |
| Inactivity cancelation, no spend for more than this many months | 15 months | Google Ads accounts with no recorded spend | 2026-12-05 | F3562–F3564 |
| IPv4 CIDR ranges to allowlist for stable connection | 27 IPv4 CIDR ranges | Oracle connection; all listed ranges must be allowlisted in firewalls or access control lists | 2026-12-05 | F3565 |
| IPv4 CIDR ranges to allowlist, required count | 27 ranges | Data connections and Data Manager, firewall or allowlist setup | 2026-12-05 | F3566–F3576 |
| Irrelevant certification recommendations disappear after | 30 days | Certification recommendations that are dismissed or not acted on | 2026-12-05 | F3577 |
| Keyword length | 80 characters | Google Ads API (criterion) | 2026-12-18 | F3578, F3738 |
| Keyword plan ad group keywords per keyword plan, maximum | 10,000 keywords | Keyword Planning. **Similar rows give different figures**; this figure: Google page `quotas` | 2026-12-17 | F3579 |
| Keyword plan ad groups per keyword plan, maximum | 200 ad groups | Keyword Planning. **Similar rows give different figures**; this figure: Google page `quotas` | 2026-12-17 | F3580 |
| Keyword plan campaigns per keyword plan, maximum | 1 campaign | Keyword Planning | 2026-12-17 | F3581 |
| Keyword plan negative keywords per keyword plan, maximum | 1,000 negative keywords | Keyword Planning | 2026-12-17 | F3582 |
| Keyword Planning idea and metrics requests per second per account, maximum | 1 requests per second | KeywordPlanIdeaService.GenerateKeywordIdeas, GenerateKeywordHistoricalMetrics and GenerateKeywordForecastMetrics | 2026-12-17 | F3583 |
| Keyword plans per account, maximum | 10,000 keyword plans | Keyword Planning | 2026-12-17 | F3584 |
| Keyword rule data lookback window | 30 days | Keyword rules that run daily | 2026-12-05 | F3585 |
| Label filter label count, maximum | 3 labels | Label filters, including synced Google Maps locations | 2026-12-05 | F3586, F3587 |
| Label name length | 1 to 80 | Google Ads API (label) | 2026-12-18 | F3740 |
| Latest campaign end date allowed, blocked past | January 31, 2026 date | Campaign end date extensions from December 2025 | 2026-12-05 | F3588 |
| Lifetime spend needed for HTML5 ad access | 1,000 USD | HTML5 ad access requests, total lifetime spend more than this. **One page gives two figures** (`6335679`) | 2026-12-05 | F3589 |
| Lifetime spend needed for HTML5 ad access | 9,000 USD | HTML5 ad access requests, total lifetime spend more than this. **One page gives two figures** (`6335679`) | 2026-12-05 | F3590 |
| Lifetime spend needed for HTML5 creative access | 1,000 USD | HTML5 creative access; additional eligibility criterion, more than | 2026-12-05 | F3591 |
| Lifetime spend needed for HTML5 creative access | 9,000 USD | HTML5 creative access; account must have more than this | 2026-12-05 | F3592 |
| Locations for a dealership group, minimum | 5 locations | Dealership group in the same region or across regions | 2026-12-05 | F3593 |
| Locations for an individual dealership | 1 to 5 locations | Individual dealership in the same city or county with one website | 2026-12-05 | F3594 |
| Low-activity ad group threshold, zero impressions | 13 months | Ad groups created over 13 months ago | 2026-12-05 | F3595 |
| Manager account size above which not all campaigns get recommendations | 1,000 accounts | Manager accounts with more than this number of accounts | 2026-12-05 | F3596 |
| Manager accounts linked directly to a client account, maximum | 3 manager accounts | Client accounts | 2026-12-05 | F3597 |
| Manager accounts that can directly manage a manager account, maximum | 1 manager account | Manager accounts | 2026-12-05 | F3598 |
| Manager accounts that can directly manage one account, maximum | 5 manager accounts | Google Ads accounts | 2026-12-05 | F3599 |
| Manager hierarchy depth, maximum | 5 levels | Manager account hierarchy | 2026-12-05 | F3600 |
| Manager link invitation acceptance window | 30 days | Invited manager accounts; invitation expires if not accepted | 2026-12-05 | F3601 |
| Manual uploads through the Google Ads UI, maximum | 5 files per 2-hour period | Manual file uploads in the Google Ads UI, regardless of file size | 2026-12-05 | F3602 |
| Maximum account limit when spend never reaches 10,000 USD | 50 accounts | Manager accounts; no spend reaching 10,000 USD over 12 months | 2026-12-05 | F3603 |
| Maximum accounts linked to one email address | 20 accounts | Accounts including manager accounts, per single email address | 2026-12-05 | F3604 |
| Maximum active text ads per ad group | 50 ads | Text ads and non-image or gallery ads in an ad group | 2026-12-05 | F3605 |
| Maximum ad customizer attributes per account | 40 attributes | Google Ads accounts using ad customizers | 2026-12-05 | F3606 |
| Maximum ad group customizers per account | 5 million customizers | Accounts | 2026-12-05 | F3607 |
| Maximum campaigns per account | 10,000 campaigns | Accounts; active and paused campaigns both count | 2026-12-05 | F3608 |
| Maximum category selections for one ad campaign | 10 selections | Business Profiles with multiple categories, one ad campaign | 2026-12-05 | F3609 |
| Maximum image or gallery ads per ad group | 300 ads | Image and gallery ads in an ad group | 2026-12-05 | F3610 |
| Maximum keyword customizers per account | 5 million customizers | Accounts | 2026-12-05 | F3607 |
| Maximum location asset sets per ad group | 20 asset sets | Ad groups | 2026-12-05 | F3611 |
| Maximum location asset sets per asset group | 5 asset sets | Asset groups (different item from ad groups) | 2026-12-05 | F3612 |
| Maximum negative keyword lists per account | 20 lists | Manager accounts and child accounts | 2026-12-05 | F3613 |
| Maximum non-scheduled reports stored on manager account Reports page | 100 reports | Manager account Reports page; scheduled reports are all stored | 2026-12-05 | F3614 |
| Maximum number of accounts a label can be applied to | 10,000 | Google Ads API (label) | 2026-12-17 | F3615 |
| Maximum number of asset groups in a campaign | 100 | Google Ads API (performance max) | 2026-12-17 | F3616 |
| Maximum number of bidding strategies attached to ad groups per campaign | 1,000 | Google Ads API (campaign) | 2026-12-17 | F3617 |
| Maximum number of billing setups that can be linked to a payments account | 75,000 | Google Ads API (payments account) | 2026-12-17 | F3618 |
| Maximum number of labels that can be applied to a single entity (campaign, ad group, etc.) | 50 | Google Ads API (label) | 2026-12-17 | F3619 |
| Maximum number of labels that can be applied to accounts by a manager account | 200 | Google Ads API (label) | 2026-12-17 | F3620 |
| Maximum number of labels that can be applied to entities (campaigns, ad groups, etc.) per account | 100,000 | Google Ads API (label) | 2026-12-17 | F3621 |
| Maximum number of levels in a hierarchy, from top-level manager account to bottom-most Google Ads account | 6 | Google Ads API (account) | 2026-12-17 | F3622 |
| Maximum number of listing group filter subdivisions in a campaign | 7 | Google Ads API (performance max) | 2026-12-17 | F3623 |
| Maximum number of listing group filters in an asset group | 1,000 | Google Ads API (performance max) | 2026-12-17 | F3624 |
| Maximum number of listing groups per ad group | 20,000 | Google Ads API (listing groups) | 2026-12-17 | F3625 |
| Maximum number of manager accounts a Google Ads account can be managed by | 5 | Google Ads API (account) | 2026-12-17 | F3626 |
| Maximum number of pending manager account invitations in the same hierarchy | 20 | Google Ads API (account) | 2026-12-17 | F3627 |
| Maximum number of shared budgets in an account | 11,000 | Google Ads API (campaign budget) | 2026-12-17 | F3628 |
| Maximum number of Shopping ad groups in a single request that modifies the structure of the ProductPartition tree | 2 | Google Ads API (criterion) | 2026-12-17 | F3629 |
| Maximum number of test accounts in a manager account hierarchy | 50 | Google Ads API (account) | 2026-12-17 | F3630 |
| Maximum number of unshared budgets in an account | 20,000 | Google Ads API (campaign budget) | 2026-12-17 | F3631 |
| Maximum page feeds per account | 100 page feeds | Google Ads accounts, page feeds | 2026-12-05 | F3632 |
| Maximum placement exclusion lists per manager account | 3 lists | Manager accounts | 2026-12-05 | F3633 |
| Maximum placement exclusions across manager account lists | 750,000 exclusions | Manager accounts, three placement exclusion lists combined | 2026-12-05 | F3633 |
| Maximum placement exclusions per exclusion list | 250,000 exclusions | Placement exclusion lists | 2026-12-05 | F3633 |
| Maximum time for campaign specialist to contact you | 24 hours | Assistance requests for YouTube Masthead ads | 2026-12-05 | F3634 |
| Maximum values per store sales custom variable | 20 custom variable values | Each store sales custom variable | 2026-12-05 | F3635 |
| Merchant Center accounts one user can be added to, maximum | 100 accounts | Merchant Center users | 2026-12-05 | F3636 |
| Minimum account age to request HTML5 access | 90 days | Requesting HTML5 ad access; account open more than this | 2026-12-05 | F3637 |
| Minimum gap between switch request reminders | 30 days | Admin, after sending a switch request | 2026-12-05 | F3638 |
| Minimum IAM policy version for object-level access | 3 | Object-level access control with Uniform Bucket Access enabled | 2026-12-05 | F3639 |
| Minimum period high spend keeps maximum account limit | 12 months | Manager accounts; applies even if spend later falls below 10,000 USD | 2026-12-05 | F3640 |
| Minimum selected AI Max ad formats per ad group | 1 format | AI Max ad groups | 2026-12-05 | F3641 |
| Monthly spend threshold for manager account limits | 10,000 USD | Manager accounts; total or highest monthly spend over 12 months | 2026-12-05 | F3459, F3460, F3603, F3642 |
| Mutate operations per request, maximum | 10,000 operations | Google Ads API mutate requests | 2026-12-17 | F3643 |
| New passkey pairing time | 1-2 days | Newly created Google Ads passkey before sensitive actions can be retried | 2026-12-05 | F3644 |
| New passkey pairing time | 24 to 48 hours | New Google Ads passkeys; no sensitive actions during pairing | 2026-12-05 | F3645 |
| New user cap for unverified apps | 100 new users | Apps showing the unverified app screen until verified | 2026-12-05 | F3646, F3647 |
| Non-manager accounts linked to one manager account, maximum | 85,000 accounts | Manager accounts; counts active, inactive and canceled accounts | 2026-12-05 | F3648, F3649 |
| Opt-out processing time for Shopping ad optimizations | 3-5 business days | Opting out of Google Shopping ad optimizations | 2026-12-05 | F3650 |
| Page feeds per Google Ads account, maximum | 180 page feeds | Each Google Ads account | 2026-12-05 | F3651 |
| Page token lifetime, approximate | About two hours | Google Ads API next_page_token; an expired token returns an error | 2026-12-18 | F3782 |
| Partner ad spend, minimum over 90 days | 10,000 USD | Google Partner spend across managed accounts | 2026-12-05 | F3652 |
| Partner badge delivery time after requirements are met | 24 to 48 hours | Google Partner badge and badge assets | 2026-12-05 | F3653, F3654 |
| Partner badge update time after requirements are met, maximum | 48 hours | Google Partner badge | 2026-12-05 | F3655 |
| Partner optimization score, minimum | 70% | Google Partners registered manager account | 2026-12-05 | F3656, F3657 |
| Partner promotional offers applied, look-back window | 90 days | Linked accounts in the Promotional offers applied table and Partners tab card | 2026-12-05 | F3658, F3659 |
| Passkey fully active for all sensitive actions after | 7 days | Google Ads passkeys | 2026-12-05 | F3660 |
| Pending approval reminder email interval | 3 days | Pending multi-party approval actions. **One page gives two figures** (`16891189`) | 2026-12-05 | F3661 |
| Pending approval reminder email interval | 6 hours | Pending multi-party approval actions. **One page gives two figures** (`16891189`) | 2026-12-05 | F3662 |
| Pending invitations per user for one client account, maximum | 1 invitation | CustomerUserAccessInvitationService (Google Ads API) | 2026-12-17 | F3663 |
| Pending linking invitations at one time, maximum | 20 invitations | Manager accounts | 2026-12-05 | F3664 |
| Pending linking request expiry | 7 days | Payments profile linking requests | 2026-12-05 | F3665 |
| Pending user invitations per client account, maximum | 70 invitations | CustomerUserAccessInvitationService (Google Ads API) | 2026-12-17 | F3666 |
| Performance Max campaigns per account, maximum | 100 | Google Ads accounts; also: Google Ads API (performance max) | 2026-12-17 | F3667, F3668 |
| Performance Max campaigns per account, maximum | 100 campaigns | Accounts | 2026-12-05 | F3669 |
| Period maximum account limit stays after spend threshold met | 12 months | Manager accounts that reach 10,000 USD total monthly spend at next review | 2026-12-05 | F3642 |
| Placement URL length | 250 characters | Google Ads API (criterion) | 2026-12-17 | F3670 |
| Planning Service request rate, maximum | 1 QPS | Google Ads API Planning Service | 2026-12-17 | F3671 |
| Premier Partner top share in country | 3% | Premier Partner status, determined annually | 2026-12-05 | F3672 |
| Proximity radius | 800 km / 500 mi | Google Ads API (criterion) | 2026-12-17 | F3673 |
| Reactivation verification document review time | 48 hours | Reactivation of Google Ads accounts | 2026-12-05 | F3674 |
| Recent bulk edits window shown | 90 days | Recent bulk edits menu | 2026-12-05 | F3675 |
| Recommendations per guided category, maximum | 3 recommendations | Guided recommendations | 2026-12-05 | F3676 |
| Recommended maximum campaigns migrated in one batch | 100 campaigns | Display to Demand Gen migration; more than this not recommended | 2026-12-05 | F3677 |
| Recommended weekly time to check ads and keywords | 30 minutes to one hour per week | Checking ads and keywords and making adjustments | 2026-12-05 | F3678 |
| Removed original Display campaigns kept for reporting, maximum | 5 years | Original Google Display Ads campaigns set to Removed | 2026-12-05 | F3679 |
| Report request cutoff day of month | 20th day of the month | Carbon Footprint reports requested on this day include data through previous full month | 2026-12-05 | F3680 |
| Request inventory verification button window | 48 hours | Request inventory verification button after contact verification | 2026-12-05 | F3681 |
| Resolved alert issues appear in client accounts, recommended maximum time | 24 hours | Resolved alert issues in client accounts | 2026-12-05 | F3682 |
| Response message size, maximum | 64 MB | Google Ads API client libraries (gRPC) | 2026-12-17 | F3683 |
| Review interval for automatic link-management permissions, approximate | 6 months | Automatic link-management permissions | 2026-12-05 | F3684 |
| Rewards points expiry after issue | 12 months | Rewards points | 2026-12-05 | F3685 |
| Rows shown in bulk upload preview, maximum | 1,000 rows | Previewing a bulk upload; all rows still upload | 2026-12-05 | F3686 |
| Saved report deletion after no access, maximum | 18 months | Saved reports not accessed for more than this period | 2026-12-05 | F3687, F3688 |
| Script timeout, certain manager account scripts | 60 minutes | Certain manager account scripts | 2026-12-05 | F3689 |
| Script timeout, standard | 30 minutes | Google Ads scripts | 2026-12-05 | F3689 |
| Search rows per page, maximum | 10,000 rows | Google Ads API Search (paging) | 2026-12-18 | F3781 |
| Security hold before new passkey becomes active automatically | 7 days | Personal Google accounts | 2026-12-05 | F3690 |
| Share of strategists certified in Partners manager account, minimum | 50% | Partners registered manager account | 2026-12-05 | F3691 |
| Shared set name length | 1 to 255 bytes | Google Ads API (shared set); UTF-8 bytes | 2026-12-18 | F3739 |
| Skillshop profile sync time after linking, maximum | 48 hours | Skillshop profile linked to Google Ads account | 2026-12-05 | F3692 |
| Spend above which no separate active-account limit applies | 500,000 USD | Manager accounts; only the 85,000 total limit applies above this spend | 2026-12-05 | F3459, F3693 |
| Spend needed to create an account without a campaign (more than) | 1,000 USD | Advertisers in good standing with Google Ads policy | 2026-12-05 | F3694 |
| Spend review window for manager account limits | 12 months | Manager accounts; highest total monthly client spend over the last 12 months | 2026-12-05 | F3695, F3696 |
| Standard passkey trust time at sign-in, maximum | 7 days | Standard Google passkeys used at sign-in | 2026-12-05 | F3697 |
| Status update time for HTML5 access application | 7 business days | HTML5 access applications | 2026-12-05 | F3698 |
| Switch request reminders, maximum | 2 reminders | Admin, after sending a switch request | 2026-12-05 | F3638 |
| Switch-to-business-email request expiry | 90 days | Switch-to-business-email requests after sending | 2026-12-05 | F3699 |
| Temporary access expiry time on selected date | 11:59 PM | Temporary access with a selected end date | 2026-12-05 | F3700 |
| Terms and conditions PDF available after account creation | 48 hours | Payments Profile section under Billing | 2026-12-05 | F3701 |
| Time for ads to stop after account cancelation | 24 hours | Canceling a Google Ads account | 2026-12-05 | F3702 |
| Time for company detail corrections to update in directory | 24 hours | Corrections to company details in the directory | 2026-12-05 | F3703 |
| Time for external fixes to refresh in guidance panel | 10 minutes to 6 hours | Guidance panel after fixes made outside the editor; edits inside editor recalculate immediately | 2026-12-05 | F3704 |
| Time for HTML5 access application status email | 7 business days | HTML5 access applications | 2026-12-05 | F3705 |
| Time for invited manager admin to accept link invitation | 30 days | Manager account link invitations | 2026-12-05 | F3706 |
| Time for linked Payments profile to appear in manager account | 24 hours | Manager account after linking request approval | 2026-12-05 | F3707 |
| Time for new agency to approve or deny transfer request | 7 days | Agency account transfer requests | 2026-12-05 | F3708 |
| Time for recovery information changes to update everywhere | 7 days | Changes to recovery phone number across Google services | 2026-12-05 | F3709 |
| Time for synced Maps locations to appear after linking | 24-28 hours | Google Maps locations linked to Google Ads | 2026-12-05 | F3710 |
| Time to detect a new Search Console link | 24 hours | After Search Console is linked to Google Ads | 2026-12-05 | F3711 |
| Total account cap per manager, including inactive accounts | 85,000 accounts | Manager accounts; active links depend on spend over 12 months | 2026-12-05 | F3712 |
| Transfer request approval time when no support issues | 48 hours | Client account transfer requests | 2026-12-05 | F3713 |
| Transfer request cancelled if no action taken | 7 days | Agency account transfer requests | 2026-12-05 | F3714 |
| Travel campaigns per Google Ads account, maximum | 10,000 campaigns | Google Ads accounts | 2026-12-05 | F3715 |
| Unpaused ad group paused again after no impressions | 3 months | Unpaused ad groups | 2026-12-05 | F3716 |
| Unpaused ad group re-pause, no impressions for | 3 months | Ad groups that were unpaused | 2026-12-05 | F3717 |
| Users counted for strategist certification, maximum | 100 users | Account strategists count | 2026-12-05 | F3450 |
| Users covered by strategist certification requirement, maximum | 100 users | Partners registered manager account | 2026-12-05 | F3691 |
| Values in a GAQL IN clause, maximum | 20,000 values | Google Ads query language (GAQL) queries | 2026-12-17 | F3718 |
| Wait before contacting support for missing Carbon Footprint report | 10 days | Report not arrived after the second request | 2026-12-05 | F3719 |
| Wait before contacting support on a pending linking request | 3-5 business days | Pending Payments profile linking requests under review | 2026-12-05 | F3720 |
| Wait before sensitive actions can use another method during passkey pairing | 48 hours | Google Ads sensitive actions while a new passkey is still pairing | 2026-12-05 | F3721 |
| Wait between account budget changes to one account, recommended minimum | 12 hours | AccountBudget and AccountBudgetProposal changes (Google Ads API) | 2026-12-17 | F3722 |
| Wait for newly linked location to sync | 24 to 48 hours | Performance Max setup; Google Business Profile and Google Ads sync | 2026-12-05 | F3723 |
| Wait for request email before submitting a new form | 10 days | Carbon Footprint request form | 2026-12-05 | F3724 |
| Wait for systems to sync after linking YouTube | 24 hours | Linking YouTube channels, before creating the campaign again | 2026-12-05 | F3725 |
| Window after verification with no further challenge for bulk edits | 60 minutes | Bulk edits after 2-Step Verification | 2026-12-05 | F3726 |
| Window to undo an applied recommendation on Change history | 30 days | Recommendations applied in error | 2026-12-05 | F3727 |
| Window to undo most changes | 30 days | Most types of changes | 2026-12-05 | F3728 |
| YouTube channels linkable to one Google Ads account, maximum | 10,000 channels | Google Ads accounts linking YouTube channels. **Similar rows give different figures**; this figure: Google page `3063482` | 2026-12-05 | F3542 |

Sources: F1976, F3444–F3730, F3732, F3736, F3738–F3740, F3773–F3782
