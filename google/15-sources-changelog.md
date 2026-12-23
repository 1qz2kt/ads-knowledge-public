# 15 — Sources and changelog
Verified on: 2026-12-06 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-18 (front-door freshness rows; runbook freshness rows; task-index freshness rows; Google Ads API defaults in the settings reference; Google Ads API limits in the limits reference) · Corrected on: 2026-12-23 (one source link; see section 7) and 2026-12-18 (budgets and the Learning status in modules 01 and 12) and 2026-12-17 (G-09 lift-test minimums and certainty wording; G-05 bid-strategy and simulator corrections) and 2026-12-16 (June 2026 pacing, August 2026 change and open questions updated; see section 7)

**Where this sits:** this is the reference module behind all the others. It shows where the knowledge base's facts come from, what changed on Google Ads and when, and what is still open or about to change.
**Read first:** [README](README.md)
**After this you can:**
- Tell which kind of source (Google's pages, practitioners, creator videos, the AI assistant) stands behind any claim in the other modules, and how much weight to give it.
- Find the date and the official page for a platform change from 2024 to 2026 that affects delivery, cost, measurement, policy or billing.
- Check whether a change you heard about from a blog or a video is confirmed on a Google page.
- See which Google Ads API versions are live, when each one stops working, and which API changes matter if your tools or agency use the API.
- Plan for changes already scheduled after 6 December 2026.

## 1. How this knowledge base was sourced

Facts come from four kinds of source, and each is used for a different job. Google's own help and business pages settle definitions, limits, settings and dated changes, so they carry most of the weight (about 26,000 facts from about 2,300 pages). Practitioner pages (agencies, tool makers, trade press) and creator videos show how people work in practice; they are always attributed and never override a Google page. The platform's AI assistant was asked questions as a source of leads, and its answers are used only as hints that a Google page has to confirm. For this module, two Google Ads API pages (the version timetable and the release notes) were also read on 2026-12-06.

| Kind of source | Tier | Sources read | Facts taken | What it is used for |
|---|---|---|---|---|
| Google Ads help center pages | M | 2,302 | 25,870 | Definitions, settings, limits, formulas, policies and dated changes |
| Other official Google pages (business and services pages) | M | 5 | 104 | Product overviews and programme terms |
| Google Ads API developer pages (version timetable, release notes) | M | 2 | not counted in the facts | Version dates, sunsets and developer-side changes (section 2) |
| Practitioner pages: agencies, tool makers, trade press | P | 22 | 430 | Benchmarks, case results, practice, and reports of changes (always attributed, with sample where given) |
| Creator videos, read as text through NotebookLM | S | 13 | 278 | Field hypotheses to test, not rules |
| The platform's AI assistant | A | 33 | 299 | Leads to check against a Google page |

The crawler fetched 2,680 pages: 1,852 in full, 797 short pages that were kept anyway, and 31 that failed (see section 4).

How far to trust it: every fact was stored with a short exact quote and checked against the source text, then duplicates were merged, and pairs of facts that seemed to disagree were judged. A number audit checked 2,878 sentences containing numbers against the facts each section cites; 19 held a number no fact holds, and a reviewer found them to be section references, unit conversions or worked examples (the few unsupported ones were removed). On 5 December 2026 a "not known" check searched 1,012 statements of the form "this is not stated" against Google's own facts; 110 turned out to be answered, fully or in part, by a Google page and were corrected. Platform pages change often, so each module states its date, and numbers marked "as of" are the likeliest to move. [I]

## 2. Official timeline of platform changes, 2024 → 2026

Scope: changes that affect campaigns, delivery, cost, measurement, policy or account administration, with dates as Google gives them (a month only where no day is given), newest first.

| Date | What changed | Affects | Source |
|---|---|---|---|
| 2026-09 | Search campaigns stop using a campaign-level language setting and match on the language of the ads; the Performance Max campaign language setting no longer applies to Google Search Network ads. Language settings still apply to YouTube, Display, Discover and Gmail inside Performance Max. | [03-campaign-structure](03-campaign-structure.md) | [M] ([source](https://support.google.com/google-ads/answer/1722078?hl=en)) |
| 2026-09 | All video pixel requests, including those with 20 or more, become eligible for self-serve. | [22-placements-brand-safety](22-placements-brand-safety.md) | [M] ([source](https://support.google.com/google-ads/answer/6161966?hl=en)) |
| 2026-08-27 | The rollout of the August bidding update was complete; budget and bid forecasts were stable again. | [03-campaign-structure](03-campaign-structure.md) | [M] ([source](https://support.google.com/google-ads/answer/17125145?hl=en)) |
| 2026-08-26 | Deadline for non-Plus Shopify merchants to migrate tags and upgrade the Thank you and Order status pages. | [02-signals](02-signals.md) | [M] ([source](https://support.google.com/google-ads/answer/15642481?hl=en)) |
| 2026-08-17 | Google changed its bidding systems for campaigns limited by budget. It may cause temporary swings in performance and traffic for Target CPA and Target ROAS campaigns, and applies to listed campaign types in Google Ads and Search Ads 360 and to Demand Gen in Display & Video 360. | [01-system-model](01-system-model.md) | [M] ([source](https://support.google.com/google-ads/answer/12266223?hl=en)), [M] ([source](https://support.google.com/google-ads/answer/17125145?hl=en)) |
| 2026-08 | Local inventory ads will soon run by default in Shopping campaigns; review settings first if you want separate online and local budgets. | [07-catalog-commerce](07-catalog-commerce.md) | [M] ([source](https://support.google.com/google-ads/answer/6275309?hl=en)) |
| 2026-08 | Google starts automatically upgrading in-stream only Video reach efficient reach campaigns to multi-format ads. Name, budget, dates, targeting and measurement settings are not changed. | [20-awareness-reach](20-awareness-reach.md) | [M] ([source](https://support.google.com/google-ads/answer/15274526?hl=en)) |
| 2026-08 | First migration phase of Local Services advertisers (selected home and storefront services, United States) into Google Ads. | [24-reporting](24-reporting.md) | [M] ([source](https://support.google.com/google-ads/answer/17213585?hl=en)) |
| 2026-07-21 | In-account appeals are no longer available for policy decisions older than 6 months; contact Google Ads support instead. | [13-policy-privacy](13-policy-privacy.md) | [M] ([source](https://support.google.com/google-ads/answer/9338593?hl=en)) |
| 2026-06-15 | Offline conversion import and enhanced conversions for leads uploads move to the Data Manager API and are blocked in the Google Ads API. | [02-signals](02-signals.md) | [M] ([source](https://support.google.com/google-ads/answer/2998031?hl=en)) |
| 2026-06-01 | Budget pacing changed for ad schedules that turn off whole days: pacing now tries to spend up to 30.4 times the daily budget in the month, still at most twice the daily budget in a day. | Campaigns with day-level ad schedules; not Smart campaigns, Local Services ads or Hotel commission ads | [M] ([source](https://support.google.com/google-ads/answer/16913225?hl=en)) |
| 2026-06-01 | Data retention: hourly, daily and weekly data kept 37 months; monthly, quarterly and annual data kept 11 years. | [13-policy-privacy](13-policy-privacy.md) | [M] ([source](https://support.google.com/google-ads/answer/10769131?hl=en)) |
| 2026-06 | A bidding strategy label change needs no action in the account. | [04-bidding-budget](04-bidding-budget.md) | [M] ([source](https://support.google.com/google-ads/answer/7065882?hl=en)) |
| 2026-06 | Product reporting expanded; before, cost and conversions showed only for products in Performance Max ads on Search and in Standard Shopping. | [03-campaign-structure](03-campaign-structure.md) | [M] ([source](https://support.google.com/google-ads/answer/17035334?hl=en)) |
| 2026-06 | Eligible advertisers can voluntarily move existing Display campaigns to Demand Gen with a migration tool. | [03-campaign-structure](03-campaign-structure.md) | [M] ([source](https://support.google.com/google-ads/answer/15637732?hl=en)) |
| 2026-05 | Dynamic brand segments can be limited to viewers in specific countries. | [13-policy-privacy](13-policy-privacy.md) | [M] ([source](https://support.google.com/google-ads/answer/16989030?hl=en)) |
| 2026-05 | All Video action campaigns were upgraded to Demand Gen. | [04-bidding-budget](04-bidding-budget.md) | [M] ([source](https://support.google.com/google-ads/answer/10146226?hl=en)) |
| 2026-04-14 | Eligible Demand Gen studies include a delayed incremental conversion (cooldown) projection; it applies automatically to Demand Gen-only studies started on or after 2026-03-02. | [02-signals](02-signals.md) | [M] ([source](https://support.google.com/google-ads/answer/12005564?hl=en)) |
| 2026-04 | Enhanced conversions for web and for leads became one combined setting. | [02-signals](02-signals.md) | [M] ([source](https://support.google.com/google-ads/answer/2998031?hl=en)) |
| 2026-04 | New video ads can no longer be created in Smart campaigns. | [06-creative](06-creative.md) | [M] ([source](https://support.google.com/google-ads/answer/11616677?hl=en)) |
| 2026-02-10 | The option to include Parked Domains in content suitability settings is removed. | [04-bidding-budget](04-bidding-budget.md) | [M] ([source](https://support.google.com/google-ads/answer/16286960?hl=en)) |
| 2026-02-02 | The Google Ads API stops accepting new adopters of session attributes or IP address data in conversion imports. | [02-signals](02-signals.md) | [M] ([source](https://support.google.com/google-ads/answer/16194756?hl=en)) |
| 2026-02 | Options to create new call-only ads are removed; existing ones keep running until February 2027 (see section 5). | [06-creative](06-creative.md) | [M] ([source](https://support.google.com/google-ads/answer/16598240?hl=en)) |
| 2026-01-26 | The "Add responsive search ads" recommendation no longer suggests or applies new responsive search ads automatically. | [04-bidding-budget](04-bidding-budget.md) | [M] ([source](https://support.google.com/google-ads/answer/10279006?hl=en)) |
| 2026-01-01 | Google collects Washington sales tax on digital advertising purchases, and adds CBS and IBS taxes to Brazil invoices. | [25-admin-billing](25-admin-billing.md) | [M] ([source](https://support.google.com/google-ads/answer/2375370?hl=en)) |
| 2025-12-08 | Performance Max search themes per asset group raised from 25 to 50; conversion lift tests work at lower spend and volume; newest generative tools in Asset Studio free for all users; ads in AI Mode being tested in the US. | [05-audiences](05-audiences.md) | [M] ([source](https://support.google.com/google-ads/answer/16756291?hl=en)) |
| 2025-11-11 | Incrementality experiments that once cost up to $100,000 can run from $5,000 minimum spend; Google says the updated method gives conclusive results up to 50% more often. | [11-diagnostics](11-diagnostics.md) | [M] ([source](https://support.google.com/google-ads/answer/16719772?hl=en)) |
| 2025-11-07 | New brand suitability controls apply to YouTube, Discover, the Google Display Network, Demand Gen and other listed campaign types. | [22-placements-brand-safety](22-placements-brand-safety.md) | [M] ([source](https://support.google.com/google-ads/answer/16713852?hl=en)) |
| 2025-11-06 | Performance Max store-goal campaigns use existing assets to optimise for store visits, store sales or local action directions. | [07-catalog-commerce](07-catalog-commerce.md) | [M] ([source](https://support.google.com/google-ads/answer/16710258?hl=en)) |
| 2025-10-03 | GBRAID, GCLID and user-provided data can share one row of a conversion upload without error. | [02-signals](02-signals.md) | [M] ([source](https://support.google.com/google-ads/answer/15479791?hl=en)) |
| 2025-10-03 | Call-only ads are deprecated and must be replaced by responsive search ads with call assets. | [06-creative](06-creative.md) | [M] ([source](https://support.google.com/google-ads/answer/16598240?hl=en)) |
| 2025-10-01 | Where no enhanced conversions method was chosen, Google picked one and upgraded the account to account-level enhanced conversions. | [02-signals](02-signals.md) | [M] ([source](https://support.google.com/google-ads/answer/14664077?hl=en)) |
| 2025-09-12 | App signals keep informing Smart Bidding whether or not the conversion_environment parameter is sent; Google still strongly recommends sending it with in-app offline imports. | [11-diagnostics](11-diagnostics.md) | [M] ([source](https://support.google.com/google-ads/answer/15907017?hl=en)) |
| 2025-09-05 | Web to App Acquisition measurement reports app installs and first in-app conversions driven by web campaigns such as Search and Shopping. | [03-campaign-structure](03-campaign-structure.md) | [M] ([source](https://support.google.com/google-ads/answer/16501674?hl=en)) |
| 2025-09 | Accounts that spent on Video action campaigns in 2025 had all of them upgraded to Demand Gen (no new ones could be created from April 2025). | [04-bidding-budget](04-bidding-budget.md) | [M] ([source](https://support.google.com/google-ads/answer/15110871?hl=en)) |
| 2025-08-28 | Deadline for Shopify Plus merchants to migrate tags and upgrade the Thank you and Order status pages. | [02-signals](02-signals.md) | [M] ([source](https://support.google.com/google-ads/answer/15642481?hl=en)) |
| 2025-08-07 | Search terms reporting available for all Performance Max campaigns and through the API; a new customer acquisition parameter in the tag gives more precise new-customer results; assets served through final URL expansion are reported and can be removed. | [05-audiences](05-audiences.md) | [M] ([source](https://support.google.com/google-ads/answer/16451273?hl=en)) |
| 2025-07-01 | Ads served in Canada no longer carry the 2.5% digital services tax fee. | [25-admin-billing](25-admin-billing.md) | [M] ([source](https://support.google.com/google-ads/answer/9750227?hl=en)) |
| 2025-06-12 | To optimise for YouTube follow-on views, link your YouTube channel and set the goal to Primary; if left Secondary, the campaign only reports them. | [03-campaign-structure](03-campaign-structure.md) | [M] ([source](https://support.google.com/google-ads/answer/16323381?hl=en)) |
| 2025-06-06 | Channel performance report data exists only from this date onward. | [07-catalog-commerce](07-catalog-commerce.md) | [M] ([source](https://support.google.com/google-ads/answer/16260130?hl=en)) |
| 2025-06 | Advertisers can change and display their payer name under Admin, Policy, Account. | [13-policy-privacy](13-policy-privacy.md) | [M] ([source](https://support.google.com/google-ads/answer/9729263?hl=en)) |
| 2025-05-31 | The legacy Salesforce integration stopped being supported; Salesforce data import must move to Data Manager. | [02-signals](02-signals.md) | [M] ([source](https://support.google.com/google-ads/answer/10029210?hl=en)) |
| 2025-05-27 | Brand inclusions begin upgrading into AI Max for Search campaigns, and the brand settings step moves to the AI Max settings panel. | [03-campaign-structure](03-campaign-structure.md) | [M] ([source](https://support.google.com/google-ads/answer/14453047?hl=en)) |
| 2025-05-21 | Announcement: channel performance reporting for Performance Max in beta globally; search terms reporting for Performance Max coming; AI Max for Search coming in beta. | [10-measurement](10-measurement.md) | [M] ([source](https://support.google.com/google-ads/answer/16290177?hl=en)) |
| 2025-05-21 | Announcement: Google tag gateway globally available (Google reports 11% more signals for advertisers who set it up); Data Manager available globally in Google Ads; Data Manager API coming. | [10-measurement](10-measurement.md) | [M] ([source](https://support.google.com/google-ads/answer/16290177?hl=en)) |
| 2025-05-21 | Announcement: unified web and app conversion tracking and bidding now available; tROAS bidding for iOS App campaigns available globally; expanded on-device conversion measurement for iOS App campaigns rolling out in beta. | [10-measurement](10-measurement.md) | [M] ([source](https://support.google.com/google-ads/answer/16290177?hl=en)) |
| 2025-05-21 | Announcement: incrementality testing coming globally with reduced spend thresholds and results in the Google Ads interface; a new customer acquisition goal for Demand Gen coming. | [10-measurement](10-measurement.md) | [M] ([source](https://support.google.com/google-ads/answer/16290177?hl=en)) |
| 2025-05-02 | Google tag gateway routes conversion data through your own website server; no change to existing tag code is needed; Cloudflare offers one-click setup. | [02-signals](02-signals.md) | [M] ([source](https://support.google.com/google-ads/answer/16214371?hl=en)) |
| 2025-05 | Integrated Conversion Measurement for apps starts rolling out gradually. | [09-app](09-app.md) | [M] ([source](https://support.google.com/google-ads/answer/16203286?hl=en)) |
| 2025-04-24 | Checkout links available on Demand Gen (YouTube In-stream), Performance Max and organic shopping results for product-feed advertisers in the United States; Google reports an average 11% rise in conversion value at similar CPA in Demand Gen. | [07-catalog-commerce](07-catalog-commerce.md) | [M] ([source](https://support.google.com/google-ads/answer/16218300?hl=en)) |
| 2025-04-09 | Performance Max campaign-level negative keyword limit raised from 100 to 10,000 per campaign; retention goals let advertisers bid more for lapsed customers; optional landing page images. | [05-audiences](05-audiences.md) | [M] ([source](https://support.google.com/google-ads/answer/16127398?hl=en)) |
| 2025-04 | Google Ads no longer lets advertisers create new Video action campaigns. | [04-bidding-budget](04-bidding-budget.md) | [M] ([source](https://support.google.com/google-ads/answer/15110871?hl=en)) |
| 2025-03-31 | Enhanced CPC is no longer available for Search and Display campaigns (week of this date); campaigns not migrated effectively use Manual CPC. | [04-bidding-budget](04-bidding-budget.md) | [M] ([source](https://support.google.com/google-ads/answer/2979071?hl=en)) |
| 2025-02-20 | Up to two responsive search ad headlines can serve in the sitelink space when predicted to improve performance. | [06-creative](06-creative.md) | [M] ([source](https://support.google.com/google-ads/answer/15967262?hl=en)) |
| 2025-01-24 | Monthly-invoicing accounts hit by the Belarus bank transfer change lose the ability to advertise from this date; affected accounts can switch to a card. | [25-admin-billing](25-admin-billing.md) | [M] ([source](https://support.google.com/google-ads/answer/1704418?hl=en)) |
| 2025-01-01 | Vietnam requires KYC verification for all cardholders and e-wallet users. | [25-admin-billing](25-admin-billing.md) | [M] ([source](https://support.google.com/google-ads/answer/2375433?hl=en)) |
| 2024-09-30 | The MOAT third-party measurement vendor is deprecated. | [20-awareness-reach](20-awareness-reach.md) | [M] ([source](https://support.google.com/google-ads/answer/9741375?hl=en)) |
| 2024-09-01 | Ads served in India no longer carry the 2% India Regulatory Operating Cost. | [25-admin-billing](25-admin-billing.md) | [M] ([source](https://support.google.com/google-ads/answer/9750227?hl=en)) |
| 2024-09 | YouTube ads no longer use digital content labels from Brand Safety settings; Google video partners for Demand Gen are off by default and must be turned on in setup. | [22-placements-brand-safety](22-placements-brand-safety.md) | [M] ([source](https://support.google.com/google-ads/answer/12764663?hl=en)), [M] ([source](https://support.google.com/google-ads/answer/7166933?hl=en)) |
| 2024-07-01 | Spain Regulatory Operating Cost is 3% (2% before); Universal Analytics 360 properties stop processing data. | [25-admin-billing](25-admin-billing.md) | [M] ([source](https://support.google.com/google-ads/answer/9750227?hl=en)), [M] ([source](https://support.google.com/google-ads/answer/13272017?hl=en)) |
| 2024-06-28 | Giropay stops being supported as a payment method in Germany. | [25-admin-billing](25-admin-billing.md) | [M] ([source](https://support.google.com/google-ads/answer/9436113?hl=en)) |
| 2024-05-31 | Existing ad customizers in text ads and Dynamic Search Ads serve only their default value after this date. | [01-system-model](01-system-model.md) | [M] ([source](https://support.google.com/google-ads/answer/2471185?hl=en)) |
| 2024-03-31 | Campaigns targeting all countries and territories are limited to 122 country-level exclusions. | [07-catalog-commerce](07-catalog-commerce.md) | [M] ([source](https://support.google.com/google-ads/answer/1722040?hl=en)) |
| 2024-03-01 | Store sales uploads using Customer Match need user consent for ad personalisation. | [02-signals](02-signals.md) | [M] ([source](https://support.google.com/google-ads/answer/14009343?hl=en)) |
| 2024-03 | Customer Match lists used in the EEA need both consent fields set to granted; lists uploaded earlier keep being used until they expire or are removed. | [05-audiences](05-audiences.md) | [M] ([source](https://support.google.com/google-ads/answer/14310715?hl=en)) |
| 2024-02-01 | Customer lists uploaded or refreshed after this date need 100 active users; lists uploaded before it still need 1,000 matched users. | [05-audiences](05-audiences.md) | [M] ([source](https://support.google.com/google-ads/answer/7476585?hl=en)), [M] ([source](https://support.google.com/google-ads/answer/2472738?hl=en)) |
| 2024-01-01 | Singapore GST 8% → 9%; Estonia VAT 20% → 22%; Luxembourg VAT 16% → 17%. | [25-admin-billing](25-admin-billing.md) | [M] ([source](https://support.google.com/google-ads/answer/2375370?hl=en)) |
| 2024-01 | Purchase Order character limit raised from 80 to 750. | [25-admin-billing](25-admin-billing.md) | [M] ([source](https://support.google.com/google-ads/answer/16022168?hl=en)) |

### Changes without a published date

These statements describe a change but the page gives no date (or only a quarter, or an old date). Treat them as current practice, and check the page.

- Display: new Google Display campaigns can only be created in Demand Gen, and remaining eligible campaigns will be migrated automatically. [22-placements-brand-safety](22-placements-brand-safety.md) · [M] ([source](https://support.google.com/google-ads/answer/13695777?hl=en))
- Attribution: first click, linear, time decay and position-based models are no longer supported; actions that used them were upgraded to data-driven attribution, and last click is still available. [10-measurement](10-measurement.md) · [M] ([source](https://support.google.com/google-ads/answer/6259715?hl=en))
- Keywords: broad match modifier is no longer a separate match type, and modifiers now apply to every word in a keyword. [05-audiences](05-audiences.md) · [M] ([source](https://support.google.com/google-ads/answer/10286719?hl=en))
- Negative keyword lists can be applied to up to 1,000 campaigns at once, up from 200. [05-audiences](05-audiences.md) · [M] ([source](https://support.google.com/google-ads/answer/7102995?hl=en))
- Customer Match: from Q2 2022 campaigns using Smart Bidding and optimized targeting include all account Customer Match lists automatically; the same later reached Search ads (Q3 2023) and Shopping (Q1 2024). [05-audiences](05-audiences.md) · [M] ([source](https://support.google.com/google-ads/answer/10550383?hl=en))
- Objective rename: for new campaigns, Awareness and consideration is now called YouTube reach, views, and engagements, with the same features. [20-awareness-reach](20-awareness-reach.md) · [M] ([source](https://support.google.com/google-ads/answer/10197127?hl=en))
- Travel: Travel campaigns are scheduled to migrate to Search campaigns for Travel from Q3 2026, and Hotel campaigns from Q4 2026; both can be moved manually earlier. [00-foundations](00-foundations.md) · [M] ([source](https://support.google.com/google-ads/answer/9243945?hl=en)), [M] ([source](https://support.google.com/google-ads/answer/10723637?hl=en))
- Travel bidding: in Search campaigns for Travel, CPC is no longer multiplied by length of stay; use length of booking bid adjustments. [04-bidding-budget](04-bidding-budget.md) · [M] ([source](https://support.google.com/google-ads/answer/9238461?hl=en))
- Demand Gen: lookalike segments are changing to suggestion mode by default (opt out to keep the old constraint), and the 100-user minimum seed list no longer applies. [03-campaign-structure](03-campaign-structure.md) · [M] ([source](https://support.google.com/google-ads/answer/16902001?hl=en)), [M] ([source](https://support.google.com/google-ads/answer/13541369?hl=en))
- Location targeting: the move to "Presence or interest" targeting and "Presence" exclusion cannot be opted out of; affected campaigns should see slightly more reach. [03-campaign-structure](03-campaign-structure.md) · [M] ([source](https://support.google.com/google-ads/answer/1722038?hl=en))
- AI Max: once activated, a campaign's earlier broad match, brand and text customisation settings are upgraded into and managed in AI Max. [06-creative](06-creative.md) · [M] ([source](https://support.google.com/google-ads/answer/15910187?hl=en))
- Ads: text ads are no longer supported on the Search or Display Network, and expanded text ads could not be created or edited from 30 June 2022. [06-creative](06-creative.md) · [M] ([source](https://support.google.com/google-ads/answer/1722117?hl=en)), [M] ([source](https://support.google.com/google-ads/answer/7620568?hl=en))
- Bidding: top content bid adjustments are no longer available, and Max. CPM is no longer a bid strategy. [04-bidding-budget](04-bidding-budget.md) · [M] ([source](https://support.google.com/google-ads/answer/2732132?hl=en)), [M] ([source](https://support.google.com/google-ads/answer/3499086?hl=en))
- Leads: manual lead disputes are no longer supported; invalid leads are detected and credited automatically. [04-bidding-budget](04-bidding-budget.md) · [M] ([source](https://support.google.com/google-ads/answer/17326057?hl=en))
- Local Services migration: manual bidding and industry-level target CPA are being removed, one campaign-level Target CPA applies, and a weekly budget is divided by 7 into a daily average. [24-reporting](24-reporting.md) · [M] ([source](https://support.google.com/google-ads/answer/17213585?hl=en))
- Video content targeting can no longer be added to new or existing video campaigns that drive conversions only. [22-placements-brand-safety](22-placements-brand-safety.md) · [M] ([source](https://support.google.com/google-ads/answer/2470108?hl=en))
- Topics are deprecated in Google Ads; excluded content themes are suggested instead. [22-placements-brand-safety](22-placements-brand-safety.md) · [M] ([source](https://support.google.com/google-ads/answer/14452262?hl=en))
- Conversion tracking: Google Analytics 4 tags no longer keep the GCLID in a cookie, so GA4 conversions must be exported to Google Ads. [04-bidding-budget](04-bidding-budget.md) · [M] ([source](https://support.google.com/google-ads/answer/7521212?hl=en))
- Reach reporting: cookie-based reach metrics are no longer available; reach and frequency metrics will be kept for 3 years. [20-awareness-reach](20-awareness-reach.md) · [M] ([source](https://support.google.com/google-ads/answer/2472714?hl=en))
- Accounts: time zone changes are no longer supported in serving accounts, and new accounts cannot use URLs in the account name. [00-foundations](00-foundations.md) · [M] ([source](https://support.google.com/google-ads/answer/9842104?hl=en)), [M] ([source](https://support.google.com/google-ads/answer/6366720?hl=en))
- Multi-party approval: if an account drops to a single admin, it pauses and pending requests are cancelled; it re-enables when more admins are added. [00-foundations](00-foundations.md) · [M] ([source](https://support.google.com/google-ads/answer/16891189?hl=en))

### API versions and developer changes

These matter to anyone whose tools or agency platform use the Google Ads API, because an old version stops working on its sunset date. Version dates below were read on 2026-12-06 from [M] ([source](https://developers.google.com/google-ads/api/docs/sunset-dates)). Google gives major versions a target lifespan of one year after release; requests to a sunset version fail on or after the sunset date, and deprecated versions keep working until then but get no new features.

| Version | Release date | Sunset date | Breaking changes |
|---|---|---|---|
| v23 | 2026-01-28 | February 2027 | Yes (upgrade guide) |
| v23.1, v23.2 | 2026-02-25, 2026-03-25 | February 2027 | None (minor) |
| v23.3 | 2026-06-24 | February 2027 | None (minor) |
| v24 | 2026-04-22 | May 2027 | Yes (upgrade guide) |
| v24.1, v24.2 | 2026-05-13, 2026-06-24 | May 2027 | None (minor) |
| v25 | 2026-07-22 | August 2027 | Yes (upgrade guide) |
| v25.1, v25.2 | 2026-08-19, 2026-09-23 | August 2027 | None (minor) |
| v26 (latest) | 2026-10-14 | November 2027 | Yes (upgrade guide) |
| v26.1, v26.2 | 2026-10-28, 2026-11-11 | November 2027 | None (minor) |
| v26.3 (upcoming) | December 2026 | November 2027 | not yet published |
| v27 to v27.4 (upcoming) | January to March 2027 | February 2028 | not yet published |
| v28 to v28.5 (upcoming) | April to June 2027 | May 2028 | not yet published |
| v29 to v29.5 (upcoming) | July to September 2027 | August 2028 | not yet published |
| v30 to v30.3 (upcoming) | October to December 2027 | November 2028 | not yet published |

Advertiser-relevant changes from the release notes, read 2026-12-06 from [M] ([source](https://developers.google.com/google-ads/api/docs/release-notes)):

| Date | Change | Who it affects | Source |
|---|---|---|---|
| 2026-11-11 (v26.2) | Seasonality adjustments can be applied to Demand Gen campaigns (beta); an asset setting can overlay text from text assets on top of video assets. | Teams managing bids and video creative by API | [M] ([source](https://developers.google.com/google-ads/api/docs/release-notes)) |
| 2026-10-28 (v26.1) | Campaign budgets gain waterfall channel prioritisation and budget caps across network channels; a new "optimize for new customers" recommendation; household income exclusions in Performance Max. | Budget, targeting and recommendation tools | [M] ([source](https://developers.google.com/google-ads/api/docs/release-notes)) |
| 2026-10-14 (v26) | The old account-level enhanced conversions for leads field is removed in favour of a unified enablement setting; a message-lead conversion category and Search Lift reporting are added. | Measurement and conversion tools | [M] ([source](https://developers.google.com/google-ads/api/docs/release-notes)) |
| 2026-10-14 (v26) | Hotel-specific bid modifier and segment fields are renamed to vertical-agnostic ones, which stay supported only for hotel ads in Hotel and Travel campaigns; a minimum Demand Gen budget per day per currency is exposed. | Travel advertisers; budget tools | [M] ([source](https://developers.google.com/google-ads/api/docs/release-notes)) |
| 2026-09-23 (v25.2) | URL options (tracking template, custom parameters, final URL suffix) can be set on an asset group; automated video crawl setting for Performance Max; Firebase ad impression conversion actions exposed. | Performance Max and app advertisers | [M] ([source](https://developers.google.com/google-ads/api/docs/release-notes)) |
| 2026-08-19 (v25.1) | Brand Lift and Conversion Lift study resources added; fields track the upcoming automatic migration to AI Max; an original conversion value metric shows value before value rules. | Measurement and reporting tools | [M] ([source](https://developers.google.com/google-ads/api/docs/release-notes)) |
| 2026-07-22 (v25) | Legacy customer and campaign lifecycle goal resources are removed in favour of a unified goals schema; Loyalty Retention goal added; new Demand Gen multi-asset ads are opted in to generated animated images by default. | Audience, goal and creative tools | [M] ([source](https://developers.google.com/google-ads/api/docs/release-notes)) |
| 2026-06-24 (v24.2, v23.3) | Multi-party authorization reviews added (beta); attestation fields for AI-generated content added to assets and ads. | Account administration and creative policy | [M] ([source](https://developers.google.com/google-ads/api/docs/release-notes)) |
| 2026-06-24 (v24.2) | New experiment types for comparing campaigns and for Performance Max text customisation with final URL expansion. | Testing tools | [M] ([source](https://developers.google.com/google-ads/api/docs/release-notes)) |
| 2026-05-13 (v24.1) | Experiment types to test AI Max and broad match keywords; experiment results gain control and treatment values, margins of error and p-values; requests for daily, hourly or weekly data beyond the last 37 months return an error. | Testing and reporting tools | [M] ([source](https://developers.google.com/google-ads/api/docs/release-notes)) |
| 2026-04-22 (v24) | Campaign-level video brand safety suitability is removed (use the customer-level setting); video responsive ads need videos, business name and logo images; a cart-data sales report by product sold is added. | Brand safety and reporting tools | [M] ([source](https://developers.google.com/google-ads/api/docs/release-notes)) |
| 2026-03-25 (v23.2) | Using the retired loyalty sign-ups user list category now returns an error. | Audience tools | [M] ([source](https://developers.google.com/google-ads/api/docs/release-notes)) |
| 2026-02-25 (v23.1) | Text guidelines to control AI-generated text in Performance Max and Search; EU political advertising declaration fields; a YouTube follow-on views conversion category. | Creative policy and conversion tools | [M] ([source](https://developers.google.com/google-ads/api/docs/release-notes)) |
| 2026-01-28 (v23) | Ads can no longer be shared among ad groups; call ad support is removed; campaign start and end dates are replaced by date-time fields; aggregate performance label metrics are removed. | Any tool that creates ads or campaigns | [M] ([source](https://developers.google.com/google-ads/api/docs/release-notes)) |
| 2026-01-28 (v23) | The invoice service can return campaign-level cost breakdowns and itemised regulatory costs. | Billing and agency reporting | [M] ([source](https://developers.google.com/google-ads/api/docs/release-notes)) |

## 3. Changes reported by practitioners and not confirmed on a platform page

Read each row as "someone reports this", not "Google says this". The Status column says whether a Google page in section 2 backs it; where it does, that page is cited too.

| Reported | What is claimed | By | Tier | Status | Source |
|---|---|---|---|---|---|
| 2026-09-08 | Enhanced conversions for leads uploads go through the Data Manager API since 15 June 2026. | LeadsBridge | P | confirmed | [P] ([source](https://leadsbridge.com/blog/guides/google-lead-form-ads/)); [M] ([source](https://support.google.com/google-ads/answer/2998031?hl=en)) |
| 2026-09-08 | The $50,000 lifetime spend requirement for lead forms was removed in July 2026. | LeadsBridge | P | not confirmed | [P] ([source](https://leadsbridge.com/blog/guides/google-lead-form-ads/)) |
| 2026-09-08 | Lead forms now need a clean policy record, Advertiser Verification and about $1,000 spent in the account (or $15,000 across accounts). | LeadsBridge | P | not confirmed | [P] ([source](https://leadsbridge.com/blog/guides/google-lead-form-ads/)) |
| 2026-09-08 | Lead forms run only on Search and Performance Max; Display and Video are no longer supported. | LeadsBridge | P | not confirmed | [P] ([source](https://leadsbridge.com/blog/guides/google-lead-form-ads/)) |
| 2026-09-08 | The Ads API stops accepting new Customer Match customers on 1 April 2026; new connections only through the Data Manager API. | LeadsBridge | P | not confirmed | [P] ([source](https://leadsbridge.com/blog/guides/google-lead-form-ads/)) |
| 2026-09-23 | Search Engine Land reported on 22 September 2026 that Google reframed learning-period guidance around conversion volume instead of elapsed time. | ppc.land | P | not confirmed | [P] ([source](https://ppc.land/learning-phase/)) |
| 2026-09-23 | Google product managers said in March 2026 that Smart Bidding no longer needs a bank of conversion data before starting. | ppc.land | P | not confirmed | [P] ([source](https://ppc.land/learning-phase/)) |
| 2026-08 | The first wave of Local Services Ads moving into Google Ads covers select US home and storefront advertisers, starting August 2026. | Search Engine Journal | P | confirmed | [P] ([source](https://www.searchenginejournal.com/rundowns/regain-control-of-google-ads-better-tracking-clearer-proof-of-roi/)); [M] ([source](https://support.google.com/google-ads/answer/17213585?hl=en)) |
| not dated | After the Local Services move, manual bidding and per-category target cost per lead go, BBB callouts are unsupported, and weekly budgets become daily budgets. | Search Engine Journal | P | confirmed | [P] ([source](https://www.searchenginejournal.com/rundowns/regain-control-of-google-ads-better-tracking-clearer-proof-of-roi/)); [M] ([source](https://support.google.com/google-ads/answer/17213585?hl=en)) |
| not dated | A second, broader group of Local Services accounts moves in late 2026, and non-US accounts and remaining categories in 2027. | Search Engine Journal | P | not confirmed | [P] ([source](https://www.searchenginejournal.com/rundowns/regain-control-of-google-ads-better-tracking-clearer-proof-of-roi/)) |
| not dated | Historical Local Services performance reports do not transfer and are deleted after the move date. | Search Engine Journal | P | not confirmed | [P] ([source](https://www.searchenginejournal.com/rundowns/regain-control-of-google-ads-better-tracking-clearer-proof-of-roi/)) |
| 2026-05-13 | Video campaign CPA rose from $25.97 to $227.95 and ROAS fell from 144% to 13.5% year over year; the author blames migration and lost attribution. | Optmyzr | P | not confirmed | [P] ([source](https://www.optmyzr.com/blog/google-ads-benchmark-report-q1-2026/)) |
| 2026-05-13 | Demand Gen CPA improved from $8.59 to $7.35 as Video campaigns migrated into it. | Optmyzr | P | not confirmed | [P] ([source](https://www.optmyzr.com/blog/google-ads-benchmark-report-q1-2026/)) |
| 2026-04-30 | Google retired first click, linear, time decay and position-based attribution, moving accounts to data-driven attribution (the author dates it September 2023). | Swydo | P | partly confirmed (Google gives no date) | [P] ([source](https://swydo.com/blog/google-ads-metrics/)); [M] ([source](https://support.google.com/google-ads/answer/6259715?hl=en)) |
| 2026-04-30 | Performance Max now shows conversion contribution by channel and a channel timeline view. | Swydo | P | partly confirmed (Google announced channel reporting in beta, 2025-05-21) | [P] ([source](https://swydo.com/blog/google-ads-metrics/)); [M] ([source](https://support.google.com/google-ads/answer/16290177?hl=en)) |
| 2026-04-30 | Auction Insights data can no longer be pulled outside the Google Ads interface, so client reports need a manual export. | Swydo | P | not confirmed | [P] ([source](https://swydo.com/blog/google-ads-metrics/)) |
| 2025-07 | From July 2025, EU advertisers with missing or non-compliant Consent Mode V2 signals reported disabled personalisation, remarketing and conversion tracking. | Swydo | P | not confirmed | [P] ([source](https://swydo.com/blog/google-ads-metrics/)) |
| 2025-06-30 | Google cut incrementality testing minimums to $5,000 using a Bayesian method. | ppc.land | P | partly confirmed (Google's page dates the $5,000 minimum 2025-11-11) | [P] ([source](https://ppc.land/google-streamlines-broad-match-testing-with-single-campaign-experiments/)); [M] ([source](https://support.google.com/google-ads/answer/16719772?hl=en)) |
| 2025-06-30 | On 26 December 2024 Google investigated reports that broad match switched on automatically during bidding strategy changes. | ppc.land | P | not confirmed | [P] ([source](https://ppc.land/google-streamlines-broad-match-testing-with-single-campaign-experiments/)) |
| 2025-10-07 | Shorts began counting a view on start or replay with no minimum watch time (the report dates this 31 March). | YT Q2 2025 report | P | not confirmed | [P] ([source](https://cdnc.heyzine.com/flip-book/pdf/11f948d5f9723a1c88c204e911506de3ff0d9018.pdf)) |
| 2025-06 | Limited testing brought 30-second non-skippable ads into standard auctions beyond reservation. | YT Q2 2025 report | P | not confirmed | [P] ([source](https://cdnc.heyzine.com/flip-book/pdf/11f948d5f9723a1c88c204e911506de3ff0d9018.pdf)) |
| 2026-09-16 | Median cost per lead fell in 2026 for the first time in five years (13,474 US Search campaigns, April 2025 to March 2026). | WordStream | P | not confirmed | [P] ([source](https://www.wordstream.com/blog/google-ads-benchmarks-2026)) |
| not dated | Budget-limited Target CPA and Target ROAS campaigns will drift toward their set targets from 17 August (year not stated), raising CPA or lowering ROAS. | Video "Google Ads Smart Bidding Update: What to Do Before August 17" | S | confirmed for campaigns that were beating their target | [S] ([source](https://www.youtube.com/watch?v=rzB-54-Fm1E)); [M] ([source](https://support.google.com/google-ads/answer/12266223?hl=en)), [M] ([source](https://support.google.com/google-ads/answer/17061251?hl=en)) |
| 2027-01 | New Display campaigns cannot be created from January 2027, and remaining ones migrate to Demand Gen in 2027. | Video "Google Display Ads Moving to Demand Gen: Everything You Need to Know" | S | partly confirmed (Google gives no date) | [S] ([source](https://www.youtube.com/watch?v=mg7nVa89_Pk)); [M] ([source](https://support.google.com/google-ads/answer/13695777?hl=en)) |
| 2026-06-01 | From 1 June 2026, budget pacing tries to spend the full monthly budget during active ad hours. | Video "Google Ads New Budget Pacing Update - Here's the Fix (2026)" | S | partly confirmed (Google confirms the change for schedules that turn off days; it does not cover hours) | [S] ([source](https://www.youtube.com/watch?v=bZLETU7TkP4)); [M] ([source](https://support.google.com/google-ads/answer/16913225?hl=en)) |
| not dated | The standard minimum spending threshold is $500, up from $350. | Video "Google Ads Billing Explained" | S | not confirmed | [S] ([source](https://www.youtube.com/watch?v=62573d3Znmo)) |
| 2026-11-12 | Google Ads Editor 2.14 made AI Max, Text Customization and Final URL Expansion the default on new Search campaigns created in Editor. | Google's AI assistant | A | not confirmed | [A] (answer from Google's AI advisor in Google Ads; no public page) |
| 2026-02 | Creating new call-only ads was removed in February 2026; existing ones stop serving in February 2027. | Google's AI assistant | A | confirmed | [A] (answer from Google's AI advisor in Google Ads; no public page); [M] ([source](https://support.google.com/google-ads/answer/16598240?hl=en)) |
| not dated | Enhanced CPC can no longer be chosen for new Search and Display campaigns; legacy eCPC campaigns run on Manual CPC or Smart Bidding. | Google's AI assistant | A | confirmed | [A] (answer from Google's AI advisor in Google Ads; no public page); [M] ([source](https://support.google.com/google-ads/answer/2979071?hl=en)) |
| not dated | Legacy session attribute uploads and direct IP conversions were retired; offline imports and CRM syncing go through the Data Manager API. | Google's AI assistant | A | partly confirmed | [A] (answer from Google's AI advisor in Google Ads; no public page); [M] ([source](https://support.google.com/google-ads/answer/16194756?hl=en)) |

## 4. What could not be accessed

- Of 2,680 pages the crawler tried, 31 failed. The largest group is 20 pages on support.google.com that timed out.
- Three sites refused the crawler with an HTTP 403 error: searchengineland.com (7 pages), WordStream (1 page) and AttorneySync (1 page). The WordStream and AttorneySync pages were read another way and are used; Search Engine Land's reports appear only second-hand, through other sites (for example the report cited in section 3).
- Two sites disallow automated reading in their robots.txt file, and were not read: expertbeacon.com (1 page) and adapty.io (1 page).
- LinkedIn could not be read. Reddit blocks automated reading. X and Threads were left out by the owner's choice. Posts and discussion on those sites are therefore absent.
- Creator videos were read as text through NotebookLM, not watched, so their claims stay hypotheses to test. The platform's AI assistant was used only for questions, and its answers are leads, not facts.
- 797 pages came back shorter than the length threshold but were kept, because short help pages (for example a single setting) are often complete. A short page may still miss a table or a collapsed section. [I]
- Official pages seldom show a date. Where a page gives none, the change appears in "Changes without a published date" above, not in the timeline.

## 5. What is most likely to change next

Dates are those the pages give. All were still ahead on 6 December 2026 except the Travel and Hotel migration line: its Q3 2026 start had passed and Q4 2026 was under way, and no page read says either move has happened.

- Google Ads API: v26.3 is due in December 2026 and v27 in January 2027 [M] ([source](https://developers.google.com/google-ads/api/docs/sunset-dates)).
- API sunsets: v23 (and v23.1 to v23.3) in February 2027, v24 in May 2027, v25 in August 2027, and v26 in November 2027 [M] ([source](https://developers.google.com/google-ads/api/docs/sunset-dates)). Requests to a sunset version fail, so tools need upgrading before these dates.
- February 2027: existing call-only ads stop receiving impressions; move phone lead generation to call assets in responsive search ads [M] ([source](https://support.google.com/google-ads/answer/16598240?hl=en)).
- February 2027: campaigns that use Dynamic Search Ads are upgraded automatically to AI Max [M] ([source](https://support.google.com/google-ads/answer/16470459?hl=en)). Channel priorities set on Search campaigns before February 2027 apply right away and replace Display Expansion budget behaviour [M] ([source](https://support.google.com/google-ads/answer/18385152?hl=en)).
- March 2027 (day not stated): 15-second and 20-second standard non-skippable Video reach campaigns are upgraded automatically to multi-format ads [M] ([source](https://support.google.com/google-ads/answer/18935667?hl=en)).
- 31 December 2026: Vietnam's reduced 8% VAT runs to this date, with 10% after it [M] ([source](https://support.google.com/google-ads/answer/2375370?hl=en)). 1 January 2027: France Regulatory Operating Cost rises from 2% to 3% [M] ([source](https://support.google.com/google-ads/answer/9750227?hl=en)); Turkey's falls from 4.5% to 2.25% (same page); accounts billed in Brazil get a 2.9% Local Ads Adjustment and CIBS taxes are also deducted from prepaid amounts [M] ([source](https://support.google.com/google-ads/answer/18857390?hl=en)).
- 31 January 2027: the minimum vehicle image size becomes 500 x 500 pixels for every product category [M] ([source](https://support.google.com/google-ads/answer/11190670?hl=en)).
- Travel: Hotel campaigns are scheduled to migrate to Search campaigns for Travel starting Q4 2026 (no day given), and Travel campaigns from Q3 2026 [M] ([source](https://support.google.com/google-ads/answer/9244174?hl=en)), [M] ([source](https://support.google.com/google-ads/answer/10723637?hl=en)). Read again on 16 December 2026, the pages still word both as upcoming.
- Rolling out or in beta, no date: the Android passkey option is being rolled out in phases [M] ([source](https://support.google.com/google-ads/answer/16917887?hl=en)); reusing an existing Payments profile for a manager account is being rolled out gradually [M] ([source](https://support.google.com/google-ads/answer/14169584?hl=en)); multi-party authorization in the API is in beta [M] ([source](https://developers.google.com/google-ads/api/docs/release-notes)).
- The Local Services move into Google Ads continues in phases; later waves in late 2026 and 2027 are reported only by a trade-press site (section 3) [P] ([source](https://www.searchenginejournal.com/rundowns/regain-control-of-google-ads-better-tracking-clearer-proof-of-roi/)).

The platform's pages win over this module whenever they differ; check the date on the page.

## 6. Open questions

These are the questions the platform's public pages do not answer, or answer in two different ways. Where two pages disagree, the table below says what to do; where a page is simply silent, the module-by-module lists say so. Each module's own "What is not known" section has the full list.

### Where the platform's own pages contradict each other

| Topic | One page says | Another page says | What to do | Sources |
|---|---|---|---|---|
| Spain regulatory operating cost | From 1 July 2024 the charge is 3% [M] | Before 1 July 2024 it was 2% [M] | Not a true conflict: the newer figure, 3%, is the current one. | [M] ([source](https://support.google.com/google-ads/answer/9750227?hl=en)) |
| India regulatory operating cost | From 1 September 2024 ads served in India carry no 2% charge [M] | From 1 October 2021 a 2% charge applied when billing country was not India [M] | Follow the newer page: no charge since September 2024. | [M] ([source](https://support.google.com/google-ads/answer/9750227?hl=en)) |
| France regulatory operating cost | From 1 January 2027 the charge is 3% [M] | Before that date it was 2% [M] | Not a true conflict: 2% applies until the date, 3% after it. The 3% is not yet in effect (as of December 2026). | [M] ([source](https://support.google.com/google-ads/answer/9750227?hl=en)) |
| Postal delivery of hard-copy documents | Delivery can take up to 10 days, or up to 10 business days on another passage [M] | Delivery can take up to 14 working days [M] | The pages do not say which is current. Plan for the longer figure, 14 working days [I]. | [M] ([source](https://support.google.com/google-ads/answer/1723045?hl=en)) |
| Demand Gen view-through optimization default | VTC optimization bidding is off by default for Demand Gen [M] | Newly created Demand Gen campaigns have it on by default [M] | Check the setting on every Demand Gen campaign [I]. | [M] ([source](https://support.google.com/google-ads/answer/16542520?hl=en)), [M] ([source](https://support.google.com/google-ads/answer/16399666?hl=en)) |
| Video frequency cap | In-feed, in-stream and bumper ads all count toward the campaign's cap [M] | In the auction, the stop at the cap applies only to in-stream and bumper ads [M] | Do not treat a cap as a limit on every impression [I]. | [M] ([source](https://support.google.com/google-ads/answer/117579?hl=en)), [M] ([source](https://support.google.com/google-ads/answer/6034106?hl=en)) |
| Campaign total budgets | Available for Demand Gen, Search, Standard Shopping, Performance Max and YouTube [M] | Designed for Search, Shopping and Performance Max, 3 to 90 days [M] | Check the campaign's own settings before planning on a total budget [I]. | [M] ([source](https://support.google.com/google-ads/answer/15137812?hl=en)), [M] ([source](https://support.google.com/google-ads/answer/10487143?hl=en)) |
| How long to feed values before value-based bidding | Report values for 4 weeks or 3 conversion cycles, whichever is longer, before setting a ROAS target [M] | Upload values for 3 weeks or 1-2 conversion cycles, whichever is longer [M] | Neither page is dated. Use the longer wait, 4 weeks or 3 cycles [I]. | [M] ([source](https://support.google.com/google-ads/answer/6268633?hl=en)), [M] ([source](https://support.google.com/google-ads/answer/15099424?hl=en)) |
| Start time of scheduled reports for accounts with no time zone | Reports start at 3 AM Pacific Time [M] | Reports run at 1 AM Pacific (individual) or 5 AM Pacific (manager) [M] | Neither page is dated. Set the account time zone explicitly and check when the first report really arrives [I]. | [M] ([source](https://support.google.com/google-ads/answer/6201327?hl=en)), [M] ([source](https://support.google.com/google-ads/answer/2404176?hl=en)) |
| Confidence level of lift results | Lift results use 80% two-sided intervals [M] | Relative lift usually uses a 90% interval [M] | Neither page is dated. Read the level printed in your own study report and do not assume either [I]. | [M] ([source](https://support.google.com/google-ads/answer/12383701?hl=en)), [M] ([source](https://support.google.com/google-ads/answer/14744837?hl=en)) |

### Foundations ([00](00-foundations.md))

- The platform gives no hard percentage limit for how much a budget or bid may change at once. Pages suggest small changes such as 5%, and one page recommends staying within plus or minus 15% [M] ([source](https://support.google.com/google-ads/answer/14713361?hl=en)).
- No page says whether Performance Max has a minimum daily budget. The figure of $40 or more applies only to commerce media campaigns.
- Two help pages disagree on manager links: one says a client account has one direct manager, the other allows up to 3.
- No page gives the thresholds for automatically pausing low-activity ad groups and keywords, so you cannot predict when this happens.
- No platform page explains how to compute margin, break-even ROAS or maximum cost per conversion; the formulas in the module are our own reasoning [I].
- No page says how long a conversion cycle lasts, although guidance says to wait 1 to 2 of them; it depends on your own conversion delay.

Full list: [00, section 5](00-foundations.md#5-what-is-not-known).

### How the system works: auction, Ad Rank and delivery ([01](01-system-model.md))

- No page gives a formula, scale or weighting for Ad Rank, or the price-per-click formula, only the principle of paying the least needed to beat the advertiser below.
- The 0 and 40 thresholds in the module are illustrations. Real thresholds are set per auction and not published.
- No page says how Quality Score's three parts are weighted into the 1 to 10 number.
- How long the temporary swings from the August 17, 2026 bidding change last is not stated. The change itself is described ([module 04](04-bidding-budget.md), section 2.3).
- Pages disagree on whether Performance Max auction insights exist at account and campaign level or at campaign level only.
- The $50 per day AI Max budget floor comes from press reports, not from a help page.
- The minimum conversions needed for conversion columns to appear is not stated.

Full list: [01, section 5](01-system-model.md#5-what-is-not-known).

### Conversion signals and tracking ([02](02-signals.md))

- No page says how Smart Bidding weighs different primary conversion actions against each other.
- Pages disagree on when tag diagnostics appear (about 48 hours, about 72 hours, or "up to 48 hours" with a 72-hour failure threshold). Pages also disagree on the adjustment time limit, 54 versus 55 days; treat 54 as the safe limit [I].
- Pages disagree on how many conversion cycles to wait before moving from offline import to enhanced conversions for leads: 1-2 cycles or 4 weeks on one, 3 cycles or 4 weeks on another.
- Re-upload wait for a conversion still being processed: one page says 6 hours [M] ([source](https://support.google.com/google-ads/answer/10029210?hl=en)); another says 12 hours, and no page reconciles them.
- Consent mode defaults: one page says tags load denied in advanced mode [M] ([source](https://support.google.com/google-ads/answer/10000067?hl=en)); another describes a consented default with regional differences. Not reconciled.
- Whether the $50,000 lifetime spend requirement for lead forms was lifted is reported only by a vendor [P], and the Customer Match API closure is not checked against platform pages here.
- Pages say confidential computing will be on by default "soon", while another says it is already automatic for Google Ads destinations. No page says which wording is current.

Full list: [02, section 5](02-signals.md#5-what-is-not-known).

### Campaign structure and campaign types ([03](03-campaign-structure.md))

- With average daily budgets you are never charged more than the daily spending limit, which is 2 times the average daily budget for most campaigns [M] ([source](https://support.google.com/google-ads/answer/10486938?hl=en)).
- The August 17, 2026 bidding update is described: budget-limited campaigns with targets now stay closer to them, and it covers Target CPA and Target ROAS in most campaign types [M] ([source](https://support.google.com/google-ads/answer/17125145?hl=en)). No page read says when demand-led budgeting was introduced.
- Guidance conflicts on overlap: Performance Max advice says avoid overlapping Shopping campaigns, while the Shopping guide says both may target the same products with Ad Rank deciding.
- Whether local inventory ads running by default in Shopping changed with the August 2026 date is not confirmed in any page [M] ([source](https://support.google.com/google-ads/answer/7232982?hl=en)).
- Lookalike segments: pages disagree on where they work, and the current seed-list minimum is not published even though the 100-user minimum is said to no longer apply.
- No page gives the conversion-volume threshold behind "learning" guidance, or a minimum run time in days for an experiment.
- Only "starting Q3 2026" is stated for the Travel campaign migration, and exact dates for hotel campaigns are not given.

Full list: [03, section 5](03-campaign-structure.md#5-what-is-not-known).

### Bidding and budgets ([04](04-bidding-budget.md))

- No page gives the minimum conversion volume for each bidding strategy and campaign type; they say only that it varies. Figures given are 50 conversions for foundational learning, and 50 per week and 15 days for Target ROAS.
- Pages give different step sizes for changes (20% with a week gap; 5-10% and no more than 15% a week; once per 1-2 weeks) and no page says which governs.
- Pages differ on when learning resets: the Smart Bidding status page, the Demand Gen page (72 hours, 5 to 7 days or 50 conversions), the experiment guide (over 20%) and the Learning Phase page (7 to 14 days).
- Seasonality adjustments are excluded after 7 days on help pages and 14 days in an assistant answer [A]; a help page says to use them for events shorter than 14 days [M] ([source](https://support.google.com/google-ads/answer/13505586?hl=en)).
- Target CPA too low or Target ROAS too high should be adjusted to within 15% of actual history [M] ([source](https://support.google.com/google-ads/answer/13826584?hl=en)), but no threshold defines "too low" or "too high".
- Maximize conversions tries to spend the full average daily budget [M] ([source](https://support.google.com/google-ads/answer/7381968?hl=en)); no page says how much spend rises for a campaign that spends far less today.
- Pages disagree on whether target CPA works in App campaigns, and the effect size and learning period of the August 17, 2026 update are not published.

Full list: [04, section 5](04-bidding-budget.md#5-what-is-not-known).

### Audiences, keywords and match types ([05](05-audiences.md))

- Pages disagree on whether negative keywords catch misspellings and casing variants, and on whether negatives can be added directly from the search terms report.
- The retirement date of the broad match modifier is not given.
- Google's reported figures for broad match and Smart Bidding Exploration come without sample, period or conditions, so they may not apply to your account.
- Search theme limit: a creator video says 10 and beta, help pages say 50 as of 8 December 2025 [S]; the module uses the help pages.
- What happens to existing Dynamic Search Ads page feeds, targets and negatives when DSA campaigns upgrade to AI Max in February 2027 is not stated.
- Whether Customer Match works as a Performance Max signal for accounts below the 90-day, USD 50,000 mark is not stated.
- Default segment duration: a page gives 30 days default and 540 maximum [M] ([source](https://support.google.com/google-ads/answer/2472738?hl=en)); another says unlimited by default. Not reconciled.

Full list: [05, section 5](05-audiences.md#5-what-is-not-known).

### Creative and ad assets ([06](06-creative.md))

- Minimum counts for responsive search ads differ between pages, and no page says which one the interface enforces.
- Pages disagree on whether low Ad Strength reduces Ad Rank and impressions, and no page explains how Ad Strength is computed.
- The Performance Max description minimum differs (2 on some pages, 3 on another).
- Description limits are 90 characters on most pages and 80 on one; the module uses 90.
- Pages disagree on where customized text assets can be removed, and on which languages text customization covers.
- No page says how many combinations a responsive ad actually tests; 32,760 is only the arithmetic upper bound [I].
- Generative asset creation needs the interface in English, Dutch, French, German, Italian, Portuguese or Spanish [M] ([source](https://support.google.com/google-ads/answer/14150602?hl=en)).

Full list: [06, section 5](06-creative.md#5-what-is-not-known).

### Product feeds and commerce ([07](07-catalog-commerce.md))

- Local inventory ads will soon run by default in Shopping campaigns; advertisers wanting separate budgets were told to review settings before August 2026 [M] ([source](https://support.google.com/google-ads/answer/6275309?hl=en)). Whether this has taken effect is not confirmed.
- No page says how standard Shopping and Performance Max are prioritised when both advertise the same product; only an assistant answer says so [A].
- No page says how often a scheduled feed is fetched, or how long a disapproved product takes to be re-reviewed after an update.
- Minimum image size for business data feeds is 300 by 300 pixels [M] ([source](https://support.google.com/google-ads/answer/9958973?hl=en)); 500 x 500 appears for a different feed type, and no page says which applies to Display today.
- Store ratings need enough unique reviews within 24 months [M] ([source](https://support.google.com/google-ads/answer/2375474?hl=en)); no page gives the exact minimum.
- The channel performance report is in beta and limited by allowlisting.

Full list: [07, section 5](07-catalog-commerce.md#5-what-is-not-known).

### Lead generation ([08](08-leads.md))

- Lead storage is 60 days but CSV download works only for 30 days, and the API retrieves up to 60 days. Plan around the shorter window [I].
- Whether lead forms work on Display, Discovery or Video now is unconfirmed; newer pages name Search and Performance Max.
- Advertisers above $1,000 USD per account (or $15,000 across accounts) may be eligible for more lead form formats, subject to verification [M] ([source](https://support.google.com/google-ads/answer/9423234?hl=en)).
- The legacy Salesforce integration stopped being supported on May 31, 2025 [M] ([source](https://support.google.com/google-ads/answer/10029210?hl=en)); another page still promises a future upgrade option.
- The 63-day upload limit for enhanced conversions for leads comes from an assistant answer and no page confirms it [A].
- No page defines "qualified" beyond the qualifying answer on forms and the AI call evaluation, and no minimum call length is recommended.

Full list: [08, section 5](08-leads.md#5-what-is-not-known).

### App campaigns ([09](09-app.md))

- The budget multiple for in-app-action campaigns is 10 times on two pages and 10-15 times on another.
- Google's uplift figures for linking, on-device measurement and deep links are its own correlations with no published sample, period or conditions.
- The actual CPI or CPE should be no more than 2 times lower than the target when budget-constrained [M] ([source](https://support.google.com/google-ads/answer/14074599?hl=en)); how this applies to experiments is not explained.
- No page explains how Google models iOS conversions beyond the fine conversion value, and none says when the 8-campaign limit for iOS install campaigns will be lifted.
- Whether SKAdNetwork data feeds Google's optimization is not stated, and Google does not support Apple's AdAttributionKit with no plan given.
- No page says whether App campaigns support Apple Custom Product Pages as of December 2026.

Full list: [09, section 5](09-app.md#5-what-is-not-known).

### Measurement and attribution ([10](10-measurement.md))

- The platform describes how data-driven attribution divides credit (a methodology PDF and Analytics Help) but publishes no formula or numeric weights, and pages disagree on volume needs: all actions eligible, versus some needing 3,000 interactions and 300 conversions.
- Google no longer supports first click, linear, time decay and position-based models [M] ([source](https://support.google.com/google-ads/answer/6259715?hl=en)); the retirement date comes only from trade press [P].
- No page states the default click-through window for ordinary web actions, or the maximum view-through window.
- No page says how modeled conversions are shown apart from observed ones. The volume consent mode modeling needs is stated two ways: 700 ad clicks over 7 days per country and domain grouping [M] ([source](https://support.google.com/google-ads/answer/10548233?hl=en)), and 100 clicks per day, for basic consent mode only [M] ([source](https://support.google.com/google-ads/answer/12445060)).
- No page gives the statistical method for Conversion Lift; holdback range and duration come only from an assistant [A] and await verification.
- Features announced on 21 May 2025 (reduced-threshold incrementality testing in the interface, attributed branded searches, an MMM data API) had no later status in the pages found.
- Google's Meridian documentation describes its model, inputs, calibration, outputs and optimiser ([module 10](10-measurement.md), section 2.10, and the [maths page](maths/meridian-mmm.md)). Not found: a tested accuracy figure against experiments and default optimiser bounds; a run guide was not read.

Full list: [10, section 5](10-measurement.md#5-what-is-not-known).

### Diagnostics and troubleshooting ([11](11-diagnostics.md))

- A new campaign or bid strategy triggers a temporary Learning status [M] ([source](https://support.google.com/google-ads/answer/16559211?hl=en)), but no page firmly states how long the label lasts.
- The formula that turns recommendation uplifts into the optimization score is not published, and it is unclear whether the 7 percent example means points or percent.
- Dismissed recommendations hide for 30 or 60 days depending on the reason, but which reason gives which period is not stated.
- The pages give no figure for how far the August 17, 2026 bidding change moves a given campaign's bids or spend. They do say it keeps budget-limited campaigns closer to target and does not directly raise spend [M] ([source](https://support.google.com/google-ads/answer/17125145?hl=en)).
- No page gives one set of normal recovery times after a performance drop.
- Payment processing times differ between sections of the same page (for example money transfers listed as 3, 5, 10 or 10 to 15 days).

Full list: [11, section 5](11-diagnostics.md#5-what-is-not-known).

### Playbooks ([12](12-playbooks.md))

- Whether lead form questions can be edited after saving is not stated; a video says a new asset is needed [S].
- Pages disagree on enhanced conversions diagnostics timing (about 48 versus 72 hours) and on the number of tag quality ratings (four versus five).
- Pages disagree on where Lookalike segments can run: Demand Gen only, or Demand Gen and Video brand campaigns.
- No page gives a minimum conversion count or budget for starting each campaign type; only about 50 conversions for a new campaign and 15 in 30 days for Display.
- The assistant's claim that the Learning label clears in three to four days awaits verification [A].

Full list: [12, section 5](12-playbooks.md#5-what-is-not-known).

### Policy and privacy ([13](13-policy-privacy.md))

- No page says what each strike changes or how long it lasts, only a maximum of 3 strikes per policy.
- No page lists which countries or account types must complete advertiser verification; only that a deadline appears in the account.
- The Customer Match page lists Exclusions both as open to all compliant advertisers and as needing 90 days and over USD 50,000 spend. The wording is not resolved.
- A segment's new membership duration applies to all current and future users [M] ([source](https://support.google.com/google-ads/answer/2472738?hl=en)); another page suggesting recreating the list is not reconciled.
- Which age rule wins when 18, 13 and a country-specific age overlap is not stated.
- The "contact support" threshold for an ad under review is 2 business days on some pages and one week on another.
- Which AI-generated assets need a disclosure, and the exact label wording in each region, is not stated.

Full list: [13, section 5](13-policy-privacy.md#5-what-is-not-known).

### Awareness and reach ([20](20-awareness-reach.md))

- Pages disagree on where Shorts ads can be bought; one says only Video reach with the Efficient reach goal [M] ([source](https://support.google.com/google-ads/answer/16042150?hl=en)).
- Target frequency ranges differ: weekly 2-7 and monthly 4-12 on one help page, weekly 2-4 and monthly 4-8 on the Reach Planner pages. Confirm in the campaign you are building.
- Where the Target CPV bid is set is described two ways, campaign level versus the ad group Bid section [M] ([source](https://support.google.com/google-ads/answer/18050227?hl=en)).
- The Search Lift budget minimum equals the minimum for one Brand Lift question, $10,000 USD in the US [M] ([source](https://support.google.com/google-ads/answer/14716878?hl=en)); how the 28-day minimums relate to 10-day windows is not stated.
- The exact day of the March 2027 automatic upgrade is not stated, and whether the June 2025 test of 30-second non-skippable ads became general is unknown.
- No page publishes typical CPM or CPV levels, or benchmark frequencies by vertical.
- Frequency caps are said to use cookies on one page and other identifiers when cookies are unavailable on another.

Full list: [20, section 5](20-awareness-reach.md#5-what-is-not-known).

### Placements and brand safety ([22](22-placements-brand-safety.md))

- The date new Display campaigns can no longer be created is only a creator claim of January 2027 [S].
- Pages give different Display Network sizes (2 million, 3 million, 35 million), and different exclusion list limits (65,000 or 250,000).
- The default inventory type is unclear: one page says Maximum for YouTube and Display, another says Moderate for all accounts.
- Mature and unlabeled content is excluded from Video campaigns by default on video partners [M] ([source](https://support.google.com/google-ads/answer/7166933?hl=en)); whether that still holds after digital content labels stopped applying on YouTube is unclear.
- Older pages describe selecting content exclusions inside campaigns, newer ones say account level only, with no switch date given.
- Google's video partner figures come without sample, period or conditions, and the invalid traffic definition is confidential.

Full list: [22, section 5](22-placements-brand-safety.md#5-what-is-not-known).

### Reporting ([24](24-reporting.md))

- No page lists which columns each campaign type offers; the column picker in the account is the only source.
- Segments and customer lists need a minimum of 100 active users in the last 30 days [M] ([source](https://support.google.com/google-ads/answer/7558048?hl=en)); a page saying "more than 100" is not reconciled.
- No page says how long after the start time a scheduled report arrives, or how many scheduled reports an account may hold.
- The dashboard page says both that AI Dashboards can edit budgets and statuses and that they cannot.
- No page gives a number of days after which conversion lag is complete; read the Days to conversion segment per account.
- Metrics below country level do not match campaign totals, and no page says how large the gap normally is.
- Brand Lift availability depends on a Google account representative and no eligibility threshold is published.

Full list: [24, section 5](24-reporting.md#5-what-is-not-known).

### Account administration and billing ([25](25-admin-billing.md))

- Postpay charges when costs reach a set amount or 30 days after the last automatic charge [M] ([source](https://support.google.com/google-ads/answer/2375433?hl=en)); how this relates to first-day-of-month timing is unknown, and no page gives the threshold amount or how it rises [M] ([source](https://support.google.com/google-ads/answer/1722025?hl=en)).
- A $1 USD test charge may reduce a payment, so a $300 payment charges the card $299 [M] ([source](https://support.google.com/google-ads/answer/2375433?hl=en)); another page says it is not charged and is added on top.
- Pages disagree on prepay card rules: only debit cards, or credit cards approved for international use.
- Refund timing differs across page versions; one says 4-12 weeks including bank time [M] ([source](https://support.google.com/google-ads/answer/2424604?hl=en)).
- Some tax facts name no country, such as 20% VAT for certain Individual entrepreneur customers served by Google Ireland [M] ([source](https://support.google.com/google-ads/answer/2375370?hl=en)).
- Actual spend can exceed the average daily budget by up to 2 times [M] ([source](https://support.google.com/google-ads/answer/1704424?hl=en)); the pacing change of 1 June 2026 for ad schedules that turn off days is published [M] ([source](https://support.google.com/google-ads/answer/16913225?hl=en)).
- The Italian regulatory cost after 1 January 2027, and the Brazilian CIBS tax rate, are not stated.

Full list: [25, section 5](25-admin-billing.md#5-what-is-not-known).

## 7. Changelog

What changed in this module after its first check, newest first.

### 2026-12-23: one source link

One `Sources:` number led to a page other than the one its fact was read from. The fact and the page text were right and have not changed. The correct page was opened again on 2026-12-23.

| Date | Where | Earlier link | Now |
|---|---|---|---|
| 2026-12-23 | maths/lift-tests F109 (Brand Lift collects results for usually less than 14 days) | [Set up Conversion Lift based on users](https://support.google.com/google-ads/answer/12005564?hl=en) | [Understand Lift measurement statuses and metrics](https://support.google.com/google-ads/answer/12383701?hl=en), Google Ads Help |

### 2026-12-18: Google Ads API limits (G-11 part 2)

Card G-11 part 2 added limits from the Google Ads API reference and guides to [reference/limits.md](reference/limits.md). It read 55 pages of developers.google.com/google-ads/api by web fetch (43 resource and field reference pages of version v26, and 12 guides: system limits, quotas, rate limits, access levels, rate sheet, paging, query overview, batch processing overview, remarketing overview, click conversion upload, and the Performance Max asset group and asset requirements guides). The system limits and quotas pages were read again and agree with the rows already on the page. A limit was taken only where a page states a number. 55 facts were added (fids g11b-20261218-001 to 055).

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| Limits, 48 existing rows | Help or system limits page only | Checked date 2026-12-18 and the API fact added to Source, value unchanged: monthly spend 30.4 times the daily budget, 500 excluded IP addresses, keyword words and length, customer list membership, sitelink and callout text, ad schedules per day, price asset items, Performance Max asset group text counts, responsive display headline and image counts, 4:1 logo sizes, Demand Gen carousel cards, portrait images and business name, Performance Max video count and length and image counts per type, responsive display text and image sizes, developer-token operations per day | reference/limits.md |
| Limits, 3 rows where the pages differ | One figure | Both figures kept, each labelled with its page (the units differ for the Demand Gen headline, and the 4:1 logo count holds only with brand guidelines disabled): ad group name length (256 characters on the system limits page; fewer than 255 full-width characters on the AdGroup reference page), 4:1 logos per asset group (5 on a Help page; up to 20 on the API asset requirements page), Demand Gen headline (40 characters on Help pages; maximum display width 30 on the API page) | reference/limits.md |
| Limits, 41 new rows | No row for the API field | Name lengths (asset group, budget, shared set, label, experiment, bidding strategy), bid modifier range 0.1 to 10.0, ad schedule hours, user list membership range, asset text and image limits for sitelink, structured snippet, price, lead form, responsive display, Demand Gen and Performance Max assets, access level daily operations (Explorer test, Standard), paging and click conversion identifiers | reference/limits.md |
| Limits, API pages with no usable number | The Asset, Customer, Campaign (the page gives no name length; the 256 characters row comes from the system limits page), CustomAudience, ConversionValueRule, CampaignAsset, ProximityInfo, PlacementInfo, TextAsset, AssetGroupSignal, AppAdInfo, ImageAdInfo, TargetCpa, TargetImpressionShare, ResponsiveSearchAdInfo, rate limits and batch overview pages | Nothing added | reference/limits.md |

### 2026-12-18: front-door freshness

Internal check of the front pages (the root README, this folder's README, the maths and reference READMEs and module 16) against the current files. Every link resolves, every module, maths page and reference page is listed, and the word counts were recomputed with a script (whitespace-separated words per file). No research fact was added.

| Date | What changed | Where |
|---|---|---|
| 2026-12-18 | README: the teaching modules were given as about 462,000 words; now about 478,000. Stage cells for stages 2, 3, 5 and 7 (70,000, 127,000, 62,000, 53,000) are now 74,000, 131,000, 64,000 and 57,000 | README 1 |
| 2026-12-18 | README: the maths line named only Ad Rank and pacing, learning status and conversion volume, and bid strategies; it now names all seven pages (adds how Google predicts and matches, attribution, lift tests and experiments, and Meridian). The reference line named the limits page only; it now names the settings and search-matching pages and the reference index | README 1 |
| 2026-12-18 | README: the Files list gains `trees/`; the source maps are listed as 00 to 13, 17, 20, 22, 24 and 25 (17 was missing), plus the reference and maths maps | README 4 |
| 2026-12-18 | Module 16: pointer to the look-up and maths pages, a note that modules 12 and 17 have no section, and a changelog row; no resource changed | 16 |
| 2026-12-18 | Reference README: the settings row said the rows were sorted from help-page facts; the page now also holds Google Ads API rows (G-12 part 3), so it says help-page and Google Ads API facts | reference/README |
| 2026-12-18 | Root README, size row: 22 module files, about 494,000 words; now about 509,000 (whitespace-separated words, all 22 module files) | Root README |

### 2026-12-18: runbook freshness

Internal check of every step and node of the project runbook (module 17) against the modules and pages it points to, after the changes since it was last checked (the settings and limits gaps, the lift-test, Meridian and matching cards, the 2026-12-18 budget and Learning change, and the task indexes). Every link and section label resolves. Each step below was corrected only from text already in the library; no new fact and no source-map entry was added. Pointers to the limits, settings and search-matching pages, the maths pages and the task index were added where a reader of that step needs them.

| Date | What changed | Where |
|---|---|---|
| 2026-12-18 | The 20% budget rule was quoted as "an experiment guide says budget changes over 20% trigger new learning". It is now given as the geo experiments page's rule, stated for geo experiment campaigns, next to the Smart Bidding learning page that says budget changes never trigger the Learning status (also in incidents 12 and 22 and in section 5; 01 §2.5, 12 §2.7) | 17: 2.4 node A7, 2.9, 5 |
| 2026-12-18 | Lift-study minimums: directional results were tied to USD 5,000 and 1,000 conversions with no period given. Now: a user-based study needs at least USD 5,000 and 1,000 observed conversions a month; a geo-based study shows a feasibility label and a minimum detectable iROAS at set-up and gives no volume rule (10 §2.6) | 17: 2.7 phase 8, 5, 6 |
| 2026-12-18 | No mention of the June 2026 names. Now: Target CPA and Target ROAS are standalone options from June 2026; the old labels function the same and both appear during the transition (04 §2.2) | 17: 2 intro |
| 2026-12-18 | Default Search build row said broad match with Smart Bidding only. Now adds the page banner: campaigns using the campaign-level broad match setting are upgraded to AI Max automatically from September 2026; check the account (05 §2.2) | 17: 2.3, default Search build row |
| 2026-12-18 | Section 3, vendor table: a vendor's 50 conversions a month was called equal to the platform's 50 for judging. The platform's figure is 50 conversions a week, so the two differ in unit | 17: 3 (04 §2.4) |
| 2026-12-18 | The runbook linked no limits, settings, search-matching, maths or task-index page. Pointers added in the section 2 intro and in section 7 | 17: 2, 7 |

### Earlier changes

| Date | What changed | Where |
|---|---|---|
| 2026-12-18 | Modules 01 (2.5) and 12 (2.7) disagreed on budget changes and learning: 01 said budget changes never trigger Learning, 12 said a change over 20% triggers a new learning period. Both come from Google pages: the Smart Bidding learning page (13020501) and the geo experiments setup page (18073432), which states the 20% rule for geo experiment campaigns. Both modules now state both pages with their read dates and give the advice when unsure (small steps, then wait) as [I]. The maths page 4.1 points to the experiment rule. No new fact was needed: the existing fact for the 20% rule is cited. | 01, 12, maths |
| 2026-12-17 | Card G-10 read Google's Meridian documentation and repositories and corrected three places: module 10 section 2.10 and its open question said how Meridian is run and what it outputs is not covered, and this module's Measurement summary said no page describes its inputs, outputs or how to run it; the documentation gives its model, inputs, outputs, calibration and optimiser. The glossary entry said no page describes how Meridian works. New maths page: Media mix modelling with Meridian | Measurement summary, 14 glossary |
| 2026-12-17 | Card G-09 read the lift-test and experiment sources and corrected four modules: the Conversion Lift minimums, holdback and duration that modules 10 and 03 called unknown or AI-assistant-only are stated on Google's set-up page; module 10 now gives Google's definition of certainty of lift and a corrected retailer example; module 20 now gives Google's Brand Lift formulas and marks the "usually 90%" reading as our inference; module 24's legacy goal-value rules are confirmed from an archived copy of the 404 page. New page: maths/lift-tests.md | [10-measurement](10-measurement.md), [20-awareness-reach](20-awareness-reach.md), [03-campaign-structure](03-campaign-structure.md), [24-reporting](24-reporting.md) | [M] [E] [T] [I] |
| 2026-12-17 | Card G-05 corrected module sentences that did not match Google's pages: the June 2026 labels (Target CPA and Target ROAS standalone, same behavior, old labels during the transition) now appear in module 04 and the open question on what was relabelled is answered; the hotel Enhanced CPC line now gives both the hotel page's description and its Q4 2026 migration notice; the two bid-formula shortcuts in 04 are called floors; module 01 section 2.7 gained the Smart Bidding simulators and a missing no-estimate condition. Added the G-05 maths page and its script | 01, 04, maths |
| 2026-12-17 | Card G-04 corrected the conversion-volume table in module 04 (Google's column header and reaction-time labels, which the module marked not stated), replaced a 40-conversions example that mixed two rows of the table, scoped the sentence that the Learning label lasts until enough data to the Demand Gen page beside the 7-day cap, added the volume-dependent initial learning period to modules 01 and 04. Added the G-04 maths page and its script | 01, 04, maths |
| 2026-12-17 | Card G-14 settled one order for diagnosing a drop in results. Modules 11 (2.8) and 12 (2.10) gave different orders, and 17 (2.9) followed the one in 12. All three now use the order of 11: is the drop real, payment, feed and product status, budget, targeting and competition, measurement, your changes, learning. No help page gives an order, so the sequence is tagged [I]; only reading complete days first rests on a platform statement. Module 12's list (2.10 and quiz answer 10) was reordered, with status and location checks added from 11, and 11 and 17 got pointers; five existing facts (impression date, 90% of conversions reported, Explanations, Eligible (Limited), default location setting) were added to 12's source map, none to the library | 2 |
| 2026-12-17 | Card G-03 corrected module sentences that did not match Google's pages: the six Ad Rank factors are listed on one page, Google adds that competitors below the next advertiser also influence the price, impression share has a formula, and the June 2026 pacing sentence in 01, 03, 04 and 11 now says pacing aims at 30.4 times the budget while the daily limit holds a 15-day-or-fewer schedule lower | 2 |
| 2026-12-16 | The June 2026 budget pacing change was marked not confirmed. Google's page confirms it for ad schedules that turn off days; added to the official timeline | 2, 3 |
| 2026-12-16 | A creator row on the 17 August 2026 change is now confirmed for campaigns that were beating their target | 3 |
| 2026-12-16 | Said every listed date is after 6 December 2026. The Travel migration's Q3 2026 start had already passed | 5 |
| 2026-12-16 | Updated open questions that Google's pages do answer: the August 2026 change, the 700-click modelling threshold, calibrating a mix model and the June 2026 pacing change | 6 |
| 2026-12-16 | Added three rows to the table of contradicting pages: Demand Gen view-through default, video frequency cap, campaign total budget types | 6 |

### 2026-12-18: Google Ads API defaults (G-12 part 3)

Card G-12 part 3 added defaults from the Google Ads API reference and guides to [reference/settings.md](reference/settings.md). It read 49 pages of developers.google.com/google-ads/api by web fetch (resource pages for Campaign, AdGroup, Ad, CampaignBudget, Asset group, Conversion action, Experiment and others, the asset automation enum, and the location targeting and conversion action guides) and filled a Default cell only where a page calls the value a default. Each such cell is labelled "API default" (reference page) or "API guide default" (guide page), because an API default can differ from what the Google Ads screen preselects; where a Help page gave a screen default, both are kept, each labelled. Defaults are now filled in 6 rows that said Not stated and extended in 7 rows that already had a Help default (the two location rows only gained a sentence, because the guide calls a value the recommended default but does not say what an unset campaign uses); 20 rows named "(Google Ads API)" were added for fields a beginner sets (17 with a default; for the target CPA, the ad device preference and the age range criteria the pages say what happens when the field is left out, or give example text, but do not call it a default, so the Default cell says Not stated). 35 facts were added (`g12c-20261218-NNN`). No module text changed.

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| Settings, 13 existing rows | Default Not stated, or only the Help page default | Default also shows the API default: delivery method, campaign status, campaign end date, Demand Gen location and language level, asset group Final URL expansion, text customization (two rows; for Search the Help page says On and the API says opted out), image enhancements, primary or secondary, conversion status (when created through the API), count setting, attribution model, conversion category. The location options and location exclusion option rows show the guide's recommendation in the row text only | reference/settings.md |
| Settings, 20 new rows | No row for the API field | Budget period, shared budget flag, Maximize conversions target CPA, AI Max search term matching, 10 asset automation rows, age range criteria (Not stated), exclude demographic expansion, ad device preference, experiment start and end dates, conversion tracking account | reference/settings.md |
| Settings, API pages with no default | The pages for Campaign network settings, geo target type setting, URL expansion opt-out, AdGroupCriterion (no field default; one example sentence only), CampaignCriterion, Asset, ConversionGoalCampaignConfig and the experiment arm name no default | Not filled; rows stay Not stated | reference/settings.md |

### 2026-12-18: task-index freshness

Internal check of the [task index](task-index.md) against the modules and pages merged since it was written. All 70 entries were checked: every link and section anchor resolves, and every "not covered" or "pages disagree" claim was read against the page it points to. No research fact was added; each fix below restates text already in the library.

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| Task index, entries 42 and 46 | 01 §2.5 says budget changes do not trigger Learning status, while 12 §2.7 says a change over 20 percent triggers a new learning period | Both modules now state both pages: the 20 percent rule is the geo experiments page's, for the campaigns of a geo experiment; no page says which applies to an ordinary campaign | 01 §2.5, 12 §2.7 |
| Task index, entry 46 | Limits page rows for step size differ (10 to 20 percent) | The rows run from 5 to 10 percent up to 20 percent | reference/limits.md |
| Task index, entry 63 | How a mix model is run is not covered | 10 §2.10 and the Meridian maths page give the model, inputs, calibration and outputs; still not found are a tested accuracy figure and the optimiser's default bounds | 10 §2.10, maths/meridian-mmm.md |
| Task index, entry 13 | The pages give different budget minimums for Performance Max (01 §2.4 against 04 §2.11) | 01 §2.4 gives at least 3 times CPA for Performance Max; 04 §2.11 gives 15 times for Target CPA and 10 times for Demand Gen and names no Performance Max minimum | 01 §2.4, 04 §2.11 |
| Task index, entry 2 | No pointer to the ranking-stack maths page | Pointer added, with what Google has and has not published | maths/ranking-stack.md |
| Task index, entries 21, 33 and 60 | No pointer to the settings page | Settings rows added: Count, Text customization, Final URL expansion, Conversion window | reference/settings.md |
| Task index, new entry 71 | No entry for the settings page | Added, with the page's own warnings (rows sorted by a language model, almost none seen on screen) | reference/settings.md |

### 2026-12-18: settings reference gaps (G-12 part 2)

Card G-12 part 2 filled gaps in [reference/settings.md](reference/settings.md). It read 51 Google Ads Help pages by web fetch (creation flows and settings pages for Search, Performance Max, Demand Gen, Display, Video, Shopping and App, and pages that call a value a default), added 75 rows with 84 new facts (`g12b-20261218-NNN`), filled 9 defaults on existing rows and 17 on new rows, each where a page calls the value a default, and merged 28 repeated rows without dropping a cited fact. No module text changed. Where two Google pages give different defaults for one control (the engaged-view conversion window: 3 days, 1 day and 2 days in three rows), the rows were left apart.
