# 15 — Sources and changelog
Verified on: 2026-12-06 (2027 API dates: 2026-12-17) · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-18 (T-04 part 2 Business API limits section; front-door freshness rows; runbook freshness rows in 17; T-02 part 5 changelog section; T-02 part 4 changelog section; task-index freshness rows; T-02 part 3 changelog rows for modules 10 and 24; T-14 changelog rows for modules 10 and 24; T-11 changelog rows for modules 10 and 24; earlier on 2026-12-17: catch-all blocks in six modules folded into their topics; Conversion Lift page in module 10; the three 2027 API changes from the breaking-changes page read on 2026-12-17; Pixel and Events API in depth, T-10)

**Where this sits:** This is the reference module behind all the others. It shows where the facts come from, what the platform changed and when, and what is still open or about to change.
**Read first:** [README](README.md)
**After this you can:**
- Tell which kinds of source stand behind a claim in this knowledge base, and how far to trust each kind.
- Look up a dated platform change (policy, tax, placement, account rules) and jump to the module it affects.
- Check the API version timetable and the developer changes that matter if your tools or agency platform call the API.
- Separate practitioner reports from changes the platform itself has confirmed.
- Spot what is scheduled to change next, so you know which settings and integrations to review.

## 1. How this knowledge base was sourced

The knowledge base rests on three kinds of source. The platform's own pages (help articles, policies, the business site and the developer documentation) settle definitions, limits and dated changes. Practitioner pages (agencies, tool makers, trade press) and creator videos show how people use the platform in practice; they are always attributed and never override a platform page. The platform's AI assistant was not used, so this knowledge base contains no [A] facts. Every fact was extracted with a short exact quote, checked against the source text and de-duplicated before it was used.

| Kind of source | Tier | Sources read | Facts taken | What it is used for |
|---|---|---|---|---|
| Platform help centre and policy pages | [M] | about 1,690 | about 12,930 | Definitions, limits, settings, policy rules, tax notices and dated changes |
| Platform business site and blog (including the inspiration pages) | [M] | about 21 | about 253 | Product announcements and brand-reported case studies, each labelled as the platform's own account |
| Platform developer documentation (version timetable, breaking changes, What's New) | [M] | 4 pages | read directly for this module | API versions, deprecations and developer changes in sections 2 and 5 |
| Practitioner pages: agencies, tool makers, trade press | [P] | 28 | 354 | Benchmarks and practice, always attributed to the author or site |
| Creator videos (read through NotebookLM) | [S] | 18 | 418 | Hypotheses to test, never rules |

In total about 1,711 platform pages were read, and the crawler touched 1,937 pages: 1,853 were fetched normally, 76 came back as short pages (kept), and 8 failed (see section 4). Counts are rounded where the table says "about".

How far to trust it: pairs of facts that seemed to disagree were judged, and the hard ones ruled on. A number audit checked 2,135 sentences with numbers against the facts each section cites; 24 held a number no fact holds, and a reviewer found these were section references, unit conversions or worked examples (the few unsupported ones were removed). On 5 December 2026 every statement saying something is "not known" (511 statements) was searched against the platform's own facts: 74 turned out to be answered fully or in part by a platform page and were corrected, with the page linked. Platform pages change often, so each module states its date, and numbers marked "as of" are the ones most likely to move.

## 2. Official timeline of platform changes, 2024 → 2026

This section lists changes that affect campaigns, delivery, cost, measurement, policy or account administration, with dates as the platform gives them, newest first. Dated blog posts that only report campaign results are left out.

| Date | What changed | Affects | Source |
|---|---|---|---|
| 2026-08 | Precious metals trading ads are newly allowed in France, Italy, Germany and the UK, subject to strict policy compliance | [05-audiences](05-audiences.md) | [M] ([source](https://ads.tiktok.com/resources/help/article/update-to-precious-metals-trading-policy-august-2026?lang=en)) |
| 2026-07 | Alcohol-related establishment ads are newly allowed in KH, PH, SG, LK and VN, subject to strict ad-policy compliance | [05-audiences](05-audiences.md) | [M] ([source](https://ads.tiktok.com/resources/help/article/update-to-alcohol-market-specific-requirements-july-2026?lang=en)) |
| 2026-07 | Dating app ads are newly allowed in Algeria, Bangladesh, Egypt, Pakistan, Turkey and the UAE, subject to strict policy compliance | [05-audiences](05-audiences.md) | [M] ([source](https://ads.tiktok.com/resources/help/article/update-to-adult-content-policy-july-2026?lang=en)) |
| 2026-06-08 | TikTok charges 15% VAT in Bangladesh on customers who do not give a valid Bangladesh BIN | [25-admin-billing](25-admin-billing.md) | [M] ([source](https://ads.tiktok.com/resources/help/article/bangladesh-about-value-added-tax?lang=en)) |
| 2026-06 | Political advertising update: landing pages may reference otherwise prohibited content, entities or individuals if their primary focus is not prohibited | [13-policy-privacy](13-policy-privacy.md) | [M] ([source](https://ads.tiktok.com/resources/help/article/update-to-political-advertising-june-2026?lang=en)) |
| 2026-05-13 | TopReach launched: it combines TopView and Top Feed into one buy that can reach all of the day's available audience, with a built-in cap of one impression per person per 24 hours. TikTok's early internal tests report 59% incremental reach at 3X lower cost per reach than TopView alone | [20-awareness-reach](20-awareness-reach.md) | [M] ([source](https://ads.tiktok.com/business/en-US/blog/introducing-topreach)) |
| 2026-05-13 | TikTok One: Content Suite is in Global Beta (access through a TikTok rep). A brand can request 365 days of ad usage through one-click creator invitations, and chosen creator videos sync to Ads Manager. Creator AI Search returns up to 200 matches per search | [23-creators-branded-content](23-creators-branded-content.md) | [M] ([source](https://ads.tiktok.com/business/en-US/blog/tiktok-one-creative-platform)) |
| 2026-03-31 | The post-roll placement is no longer available for brand auction reach and video view campaigns | [22-placements-brand-safety](22-placements-brand-safety.md) | [M] ([source](https://ads.tiktok.com/resources/help/article/about-tiktok-post-roll-placement?lang=en)) |
| 2026-03-15 | The minimum age for creators in Spark Ads is 18, and only users aged 18 and above can generate an Ad Authorization Code | [20-awareness-reach](20-awareness-reach.md) | [M] ([source](https://ads.tiktok.com/resources/help/article/about-updates-to-the-spark-ads-creator-age-requirement?lang=en)) |
| 2026-01-30 | A promotional credit tied to a WooCommerce coupon programme expired and had to be used before this date | [25-admin-billing](25-admin-billing.md) | [M] ([source](https://ads.tiktok.com/resources/help/article/woocommerce-coupon-program?lang=en)) |
| 2026-01 | All new campaigns must be linked to a TikTok account instead of using Custom Identity, with listed exceptions | [03-campaign-structure](03-campaign-structure.md) | [M] ([source](https://ads.tiktok.com/resources/help/article/about-changes-coming-to-custom-identity?lang=en)) |
| 2025-11-24 | Platform blog describes Creator Marketplace features: unified organic and paid reporting, anchor links, access through APIs, and Partner Exchange for overseeing creative production. Its case-study figures are brand-reported and not verified by TikTok | [23-creators-branded-content](23-creators-branded-content.md) | [M] ([source](https://ads.tiktok.com/business/en-US/blog/tiktok-creator-advantage)) |
| 2025-11-13 | The Change Log tab in Events Manager records changes to the CRM funnel from this date onward | [08-leads](08-leads.md) | [M] ([source](https://ads.tiktok.com/resources/help/article/how-to-map-crm-events-to-standard-events-in-tiktok-events-manager?lang=en)) |
| 2025-10-01 | Online advertising in Washington state is subject to sales tax at the applicable state and local rate | [25-admin-billing](25-admin-billing.md) | [M] ([source](https://ads.tiktok.com/resources/help/article/united-states-sales-tax?lang=en)) |
| 2025-10 | New TopView ad groups are delivered by default on TikTok Lite in Japan and Korea | [20-awareness-reach](20-awareness-reach.md) | [M] ([source](https://ads.tiktok.com/resources/help/article/about-topview?lang=en)) |
| 2025-07 | GMV Max becomes the default and only supported campaign type for TikTok Shop Ads; existing LIVE, Product and Video Shopping Ad campaigns stay active (migration date 2025-07-01) | [04-bidding-budget](04-bidding-budget.md), [07-catalog-commerce](07-catalog-commerce.md) | [M] ([source](https://ads.tiktok.com/resources/help/article/considerations-for-product-shopping-ads?lang=en)), [M] ([source](https://ads.tiktok.com/resources/help/article/gmv-max-migration-tiktok-shop-ads?lang=en)) |
| 2025-07-01 | The VAT rate for foreign digital-platform services delivered in Vietnam rises to 10% | [13-policy-privacy](13-policy-privacy.md) | [M] ([source](https://ads.tiktok.com/resources/help/article/vietnam-vat-cit?lang=en)) |
| 2025-05-01 | Standard Event name updates take effect for Web, Offline and CRM; App changes follow in H2 2025 | [03-campaign-structure](03-campaign-structure.md) | [M] ([source](https://ads.tiktok.com/resources/help/article/how-to-adopt-tiktoks-updated-standard-events?lang=en)) |
| 2025-04-01 | Nova Scotia ad purchases carry 14% HST | [25-admin-billing](25-admin-billing.md) | [M] ([source](https://ads.tiktok.com/resources/help/article/canada-gst-hst?lang=en)) |
| 2025-03-07 | Selected campaign times are converted automatically to the Business Center account time zone; the converter adjusts for daylight saving, and a pop-up appears when start and end times fall in different zones (the end time may then need a one-hour adjustment) | [25-admin-billing](25-admin-billing.md) | [M] ([source](https://ads.tiktok.com/resources/help/article/time-zone?lang=en)) |
| 2025-03-06 | Ads Manager gets an embedded Timezone Converter for scheduling LIVE Shopping Ads | [07-catalog-commerce](07-catalog-commerce.md) | [M] ([source](https://ads.tiktok.com/resources/help/article/daylight-saving-time-scheduling-live-shopping-ads?lang=en)) |
| 2025-01-01 | Slovakia's E-Services VAT rate is 23% | [25-admin-billing](25-admin-billing.md) | [M] ([source](https://ads.tiktok.com/resources/help/article/eu-uk-vat?lang=en)) |
| 2024-07-31 | An assignable ad credit can be assigned to at most 10 campaigns, or 30 campaigns if it was issued after this date | [25-admin-billing](25-admin-billing.md) | [M] ([source](https://ads.tiktok.com/resources/help/article/how-to-allocate-assignable-coupons-to-campaigns?lang=en)) |
| 2024-06-27 | By default the Pixel counts a pageview each time the URL changes in a single page application | [00-foundations](00-foundations.md) | [M] ([source](https://ads.tiktok.com/resources/help/article/pixel-release-notes?lang=en)) |
| 2024-05-31 | Catalog match rates in Catalog Manager are calculated for the catalog's origin country | [07-catalog-commerce](07-catalog-commerce.md), [02-signals](02-signals.md) | [M] ([source](https://ads.tiktok.com/resources/help/article/about-catalog-event-match-rates?lang=en)), [M] ([source](https://ads.tiktok.com/resources/help/article/how-to-set-up-and-view-catalog-match-rate?lang=en)) |
| 2024-01-01 | UK Model Reporting Rules for Digital Platforms took effect: platforms like TikTok must collect and report seller taxpayer information | [24-reporting-brand-measurement](24-reporting-brand-measurement.md) | [M] ([source](https://ads.tiktok.com/resources/help/article/united-kingdom-model-reporting-rules-for-sellers-on-digital-platforms?lang=en)) |
| 2024-01-01 | Swiss VAT on ad services: 7.7% → 8.1%; invoices issued from this date may still show 7.7% for services provided before 31 December 2023 | [25-admin-billing](25-admin-billing.md) | [M] ([source](https://ads.tiktok.com/resources/help/article/switzerland-vat?lang=en)) |

### Changes without a published date

These platform statements describe a change but give no date on the page. Treat them as current wording, not as a timeline.

- Bid protection now covers the whole campaign duration instead of only the first 3 days [M] ([source](https://ads.tiktok.com/resources/help/article/about-smart-plus-bid-protection?lang=en)). See [03-campaign-structure](03-campaign-structure.md).
- If the bid changes mid-flight, one Smart+ bid protection page says the new, less strict bid applies; another says the incentive uses the higher bid [M] ([source](https://ads.tiktok.com/resources/help/article/about-smart-plus-bid-protection-app-promotion-installs-retargeting?lang=en)), [M] ([source](https://ads.tiktok.com/resources/help/article/about-smart-bid-protection-for-iaa-troas?lang=en)). See [00-foundations](00-foundations.md).
- Auto-Fix changes the billing method to oCPM because oCPC is no longer available [M] ([source](https://ads.tiktok.com/resources/help/article/import-ads-auto-fix?lang=en)). See [01-system-model](01-system-model.md).
- The Creative enhancements section is now called Ad enhancements and display options [M] ([source](https://ads.tiktok.com/resources/help/article/how-to-use-automatic-enhancements?lang=en)). See [03-campaign-structure](03-campaign-structure.md).
- ClickButton and PlaceAnOrder events are soft-deprecated: removed from documentation in 2025 and sunset in 2027 [M] ([source](https://ads.tiktok.com/resources/help/article/how-to-adopt-tiktoks-updated-standard-events?lang=en)). See [03-campaign-structure](03-campaign-structure.md).
- Deep funnel optimisation for lead generation is becoming an automated backend strategy and no longer appears as a standalone option; only newly created or duplicated campaigns follow the new flow, and existing ones keep running [M] ([source](https://ads.tiktok.com/resources/help/article/about-updates-to-deep-funnel-optimization-for-lead-generation-campaigns?lang=en)). See [08-leads](08-leads.md).
- Smart+ is now a supported ad format option in Bulk Import and Export [M] ([source](https://ads.tiktok.com/resources/help/article/about-bulk-import-and-export-for-smart-plus-campaigns?lang=en)). See [08-leads](08-leads.md).
- The option to choose a TikTok Shop for a LIVE Shopping Ads campaign was removed [M] ([source](https://ads.tiktok.com/resources/help/article/gmv-max-migration-tiktok-shop-ads?lang=en)). See [07-catalog-commerce](07-catalog-commerce.md).
- Changing the GMV Max ad account in Seller Center turns off all existing GMV Max campaigns, which must be recreated in the new account [M] ([source](https://ads.tiktok.com/resources/help/article/how-to-create-product-gmv-max-ads-in-seller-center?lang=en)). See [07-catalog-commerce](07-catalog-commerce.md).
- If another ad account becomes the shop's primary ad account, GMV Max access is revoked from the previous one [M] ([source](https://ads.tiktok.com/resources/help/article/gmv-max-guidelines?lang=en)). See [07-catalog-commerce](07-catalog-commerce.md).
- Custom and external video templates are no longer supported [M] ([source](https://ads.tiktok.com/resources/help/article/how-to-create-a-template-video?lang=en)). See [07-catalog-commerce](07-catalog-commerce.md).
- After the Sora deprecation, Symphony Agent access depends on the ad spend of the linked Ads Manager account [M] ([source](https://ads.tiktok.com/resources/help/article/about-sora-model-deprecation-and-symphony-agent-access-changes?lang=en)). See [06-creative](06-creative.md).
- The Performance Comparison lookback window is now 90 days [M] ([source](https://ads.tiktok.com/resources/help/article/about-attribution-analytics-performance-comparison?lang=en)). See [10-measurement](10-measurement.md).
- SKAN 4.0 replaces the rolling 24-hour attribution window with three windows (0-2, 3-7 and 8-35 days) and the two-digit campaign identifier with a four-digit source_id [M] ([source](https://ads.tiktok.com/resources/help/article/about-skan-4-0-and-tiktok?lang=en)). See [10-measurement](10-measurement.md).
- Editing a Saved Audience after importing it makes it a new audience [M] ([source](https://ads.tiktok.com/resources/help/article/about-saved-audience?lang=en)). See [05-audiences](05-audiences.md).
- Hightouch's file upload API integration for custom audiences is deprecated, though TikTok still supports the API [M] ([source](https://ads.tiktok.com/resources/help/article/tiktok-hightouch-eapi-implementation-guide?lang=en)). See [02-signals](02-signals.md).
- Once billing is changed to automatic payment, it cannot be changed back to manual payment [M] ([source](https://ads.tiktok.com/resources/help/article/manual-payment?lang=en)). See [25-admin-billing](25-admin-billing.md).
- Partner Exchange was formerly called TikTok Creative Exchange, and key experiences such as Creator Marketplace were migrated into TikTok One after its 2024 launch [M] ([source](https://ads.tiktok.com/business/en-US/blog/tiktok-one-creative-platform)). See [23-creators-branded-content](23-creators-branded-content.md).
- Advertisers cannot yet respond to buyer reviews; the page planned this feature for the end of 2025 [M] ([source](https://ads.tiktok.com/resources/help/article/tiktok-ad-after-conversion-experience-customer-review-guidelines?lang=en)). See [25-admin-billing](25-admin-billing.md).

### API versions and developer changes

These matter to anyone whose tools or agency platform use the API, because a version or endpoint change can break a connection without any change in Ads Manager.

| Interface | Version | Introduced | Available until | Note | Source |
|---|---|---|---|---|---|
| Marketing API | v1.3 | August 15, 2022 | TBD | Current version in the timetable | [M] ([source](https://business-api.tiktok.com/portal/docs/timelines/v1.3)) |
| Marketing API | v1.2 | March 19, 2021 | August 15, 2023 | | [M] ([source](https://business-api.tiktok.com/portal/docs/timelines/v1.3)) |
| Marketing API | v1.1 | August 19, 2020 | July 29, 2021 | | [M] ([source](https://business-api.tiktok.com/portal/docs/timelines/v1.3)) |
| Marketing API | v1.0 | not shown | January 20th, 2021 | | [M] ([source](https://business-api.tiktok.com/portal/docs/timelines/v1.3)) |
| Events API | 2.0 | July 18, 2023 | TBD | One endpoint, /event/track/, for web, app and offline events, replacing the six Events API 1.0 endpoints | [M] ([source](https://business-api.tiktok.com/portal/docs/changelog/v1.3)) |
| Events API | 1.0 | August 15, 2022 | H2 2024 | | [M] ([source](https://business-api.tiktok.com/portal/docs/changelog/v1.3)) |
| Reporting API | v2.0 (separate "v2.0" documentation set) | October 23rd, 2026 | not shown | Basic, Audience and DSA reports merged into one Ad Report; advertisers per request 5 → 20; weekly and monthly time dimensions added | [M] ([source](https://business-api.tiktok.com/portal/docs/changelog/v2.0)) |

The Marketing API timetable page was read in a browser on 2026-12-06; the other developer pages were read the same day. The breaking-changes page was read again in a browser on 2026-12-17, and the three 2027 rows above (1 January, 15 January and 28 February) are stated as it gave them that day.

Sources: F682, F683, F684, F685, F686, F687, F688, F689, F690, F691, F692, F693

| Date | Change | Who it affects | Source |
|---|---|---|---|
| 2027-02-28 (upcoming) | The legacy /campaign/status/update/ endpoint no longer enables, disables or deletes GMV Max campaigns; use /campaign/gmv_max/status/update/ | Tools that switch GMV Max campaigns on, off or delete them | [M] ([source](https://business-api.tiktok.com/portal/docs/breaking-changes-and-deprecation-timeline/v1.3)) |
| 2027-02-01 (upcoming) | The legacy industry field for ad account creation and industry retrieval is deprecated; use industry_id and /bc/industry/get/ | Agencies and tools that create ad accounts | [M] ([source](https://business-api.tiktok.com/portal/docs/breaking-changes-and-deprecation-timeline/v1.3)) |
| 2027-01-15 (upcoming) | Campaign-level customized posts end for GMV Max: the custom_anchor_video_list request parameter can no longer be used in GMV Max campaign endpoints, the campaign_custom_anchor_video_id and custom_anchor_video_list response parameters are removed, and /gmv_max/custom_anchor_video_list/get/ is fully deprecated. Use shop-level customized posts (/gmv_max/creation/custom_anchor_video_list/create/) | Tools that attach customized posts to GMV Max campaigns | [M] ([source](https://business-api.tiktok.com/portal/docs/breaking-changes-and-deprecation-timeline/v1.3)) |
| 2027-01-01 (upcoming) | Creation and copy APIs stop supporting non-Search Legacy Manual Flow campaigns for Sales, App Promotion and Lead Generation, including creating their ad groups, standard ads and Smart Creative ads; requests return an error. The page lists create and copy endpoints only; it gives no end date for Ads Manager [I]. Migrate to the Upgraded Smart+ endpoints | Tools that build or copy manual campaigns | [M] ([source](https://business-api.tiktok.com/portal/docs/breaking-changes-and-deprecation-timeline/v1.3)) |
| 2026-12-07 (upcoming) | Upgraded Smart+ App Install and App Retargeting ad groups for apps eligible for Attribution Source Optimization must set app_attribution_source and app_data_source explicitly | App advertisers and their tools | [M] ([source](https://business-api.tiktok.com/portal/docs/breaking-changes-and-deprecation-timeline/v1.3)) |
| 2026-12-01 (in effect) | The sandbox environment and all sandbox accounts are fully deprecated; create test accounts in production | Developers testing integrations | [M] ([source](https://business-api.tiktok.com/portal/docs/breaking-changes-and-deprecation-timeline/v1.3)) |
| 2026-11-21 (in effect) | All ad accounts targeting Singapore must complete business verification; ad group creation, change and copy requests targeting Singapore are blocked otherwise | Advertisers targeting Singapore | [M] ([source](https://business-api.tiktok.com/portal/docs/breaking-changes-and-deprecation-timeline/v1.3)) |
| 2026-12-04 | New endpoints upload and retrieve HTML end cards; end_card_list added to Upgraded Smart+ Ad endpoints; catalog image carousel format added for Upgraded Smart+ Streaming Ads | Creative and catalog advertisers | [M] ([source](https://business-api.tiktok.com/portal/docs/whats-new/v1.3)) |
| 2026-11-20 | Support for multi-country E-commerce, hotel, flight and destination catalogs, including Upgraded Smart+ ads that use them | Catalog advertisers selling in several countries | [M] ([source](https://business-api.tiktok.com/portal/docs/whats-new/v1.3)) |
| 2026-10-30 | Creative Fatigue endpoint revamped to cover Upgraded Smart+ creatives; new endpoints for value rule sets | Creative and bidding teams | [M] ([source](https://business-api.tiktok.com/portal/docs/whats-new/v1.3)) |
| 2026-09-18 | Upgraded Smart+ Campaigns support Search Ads Campaigns for the Sales objective (App Promotion and Lead Generation followed on 2026-08-21 as stated) | Search and Smart+ advertisers | [M] ([source](https://business-api.tiktok.com/portal/docs/whats-new/v1.3)) |
| 2026-09-04 | New endpoints return bid protection status, history and ad credits | Teams monitoring bid protection | [M] ([source](https://business-api.tiktok.com/portal/docs/whats-new/v1.3)) |
| 2026-08-21 | Creative Pre-review endpoints added for a pre-review process | Creative and policy teams | [M] ([source](https://business-api.tiktok.com/portal/docs/whats-new/v1.3)) |
| 2026-07-24 | Verification API released with four endpoints, including document upload | Agencies handling account verification | [M] ([source](https://business-api.tiktok.com/portal/docs/whats-new/v1.3)) |
| 2026-07-03 | TikTok for Business MCP Server introduced, a bridge between AI agents and the Ads platform; the first Agent-to-Agent tool (an ads diagnosis tool) followed on 2026-08-28 | Teams building AI agents on top of the platform | [M] ([source](https://business-api.tiktok.com/portal/docs/whats-new/v1.3)) |
| 2026-06-05 | TikTok Native Growth metrics added to synchronous basic reports for Upgraded Smart+ Minis Campaigns | Reporting and app teams | [M] ([source](https://business-api.tiktok.com/portal/docs/whats-new/v1.3)) |
| 2026-05-08 | Pulse ad groups support the 6-second view-through rate (View+) optimisation goal | Awareness advertisers | [M] ([source](https://business-api.tiktok.com/portal/docs/whats-new/v1.3)) |
| 2026-04-24 | New social metrics cost_per_consideration, new_consideration_rate and new_consideration_size in reports | Reporting teams | [M] ([source](https://business-api.tiktok.com/portal/docs/whats-new/v1.3)) |
| 2026-04-17 | Age targeting for Upgraded Smart+ App Install and App Retargeting campaigns expanded to users aged 13-17 | App advertisers | [M] ([source](https://business-api.tiktok.com/portal/docs/whats-new/v1.3)) |
| 2026-03-20 | Reporting Subscription API launched for minute-level notifications of changes to metrics such as spend and impressions | Reporting and monitoring tools | [M] ([source](https://business-api.tiktok.com/portal/docs/whats-new/v1.3)) |
| 2026-03-06 | GMV Max: the item_group_ids limit rises from 50 to 400 in create and update requests | Shop advertisers | [M] ([source](https://business-api.tiktok.com/portal/docs/whats-new/v1.3)) |
| 2026-01-23 | Upgraded Smart+ API made available, with a campaign structure that has the upgraded Smart+ experience built in | All tools that create campaigns | [M] ([source](https://business-api.tiktok.com/portal/docs/whats-new/v1.3)) |
| 2025-12-12 | Pixel endpoints gain parameters for automatic advanced matching, first-party cookies and expanded data sharing | Measurement and tracking teams | [M] ([source](https://business-api.tiktok.com/portal/docs/whats-new/v1.3)) |
| 2025-11-28 | Automatic budget increase added for Smart+ Campaigns | Budget and Smart+ teams | [M] ([source](https://business-api.tiktok.com/portal/docs/whats-new/v1.3)) |
| 2025-08-01 | Search Ads API launched in Closed Beta; Payment Portfolios API launched | Search advertisers; agencies managing payments | [M] ([source](https://business-api.tiktok.com/portal/docs/whats-new/v1.3)) |
| 2025-01-24 | GMV Max API launched, for creating Product and LIVE GMV Max campaigns | Shop advertisers | [M] ([source](https://business-api.tiktok.com/portal/docs/whats-new/v1.3)) |

## 3. Changes reported by practitioners and not confirmed on a platform page

Read these as leads: each row is what one author or channel says, and "Status" shows whether a platform page backs it. Videos are hypotheses to test, never rules.

| Reported | What is claimed | By | Tier | Status | Source |
|---|---|---|---|---|---|
| 2025-12-11 | Post-roll stopped serving brand auction reach and video view campaigns on March 31, 2026 | tikadsuite.com blog | P | confirmed by [M] ([source](https://ads.tiktok.com/resources/help/article/about-tiktok-post-roll-placement?lang=en)) | [P] ([source](https://tikadsuite.com/blog/tiktok-ad-placement-options.md)) |
| 2026-10-30 | From January 2026 new campaigns must be linked to a real TikTok account, ending the Custom Identity approach | LeadsBridge | P | confirmed by [M] ([source](https://ads.tiktok.com/resources/help/article/about-changes-coming-to-custom-identity?lang=en)) | [P] ([source](https://leadsbridge.com/blog/tiktok-lead-generation/)) |
| 2025-07 | From July 2025 GMV Max became the default and only supported ad type for TikTok Shop | Influencer Marketing Hub | P | confirmed by [M] ([source](https://ads.tiktok.com/resources/help/article/considerations-for-product-shopping-ads?lang=en)) | [P] ([source](https://influencermarketinghub.com/tiktok-shop-gmv-max-campaigns-explained)) |
| 2026-02-26 | Only the primary Shop-linked ad account can launch GMV Max Shop ads | Influencer Marketing Hub | P | partly confirmed by [M] ([source](https://ads.tiktok.com/resources/help/article/gmv-max-guidelines?lang=en)), which says access is revoked from the previous account when another becomes primary | [P] ([source](https://influencermarketinghub.com/tiktok-shop-gmv-max-campaigns-explained)) |
| 2026-07-09 | TikTok's August 2026 budget FAQ labels bidding options as Target Cost per Result and Maximum Results; older guides may use other names | admanage.ai | P | partly confirmed by [M] ([source](https://ads.tiktok.com/resources/help/article/about-enabling-maximum-delivery-for-search-campaigns-in-tiktok-ads-manager?lang=en)), which uses both names for Search campaigns | [P] ([source](https://admanage.ai/blog/how-to-use-tiktok-ads-manager)) |
| 2026-11-02 | ROI protection has applied since February 25, 2026 | Pattern (pattern.com) | P | the ROI protection page (December 2026) states the same start date, 25 February 2026 [M]; developer notes already mention an ROI protection field on 2025-06-27 [M] ([source](https://business-api.tiktok.com/portal/docs/whats-new/v1.3)) | [P] ([source](https://www.pattern.com/blog/tiktok-gmv-max)) |
| 2026-11-02 | GMV Max Pro is available only to some advertisers in supported markets and is still rolling out | Pattern (pattern.com) | P | not confirmed | [P] ([source](https://www.pattern.com/blog/tiktok-gmv-max)) |
| 2026-11-02 | For a new shop, TikTok recommends Max delivery with a set daily budget for 5 to 7 days, then Target ROI | Pattern (pattern.com) | P | not confirmed | [P] ([source](https://www.pattern.com/blog/tiktok-gmv-max)) |
| 2026-02-26 | TikTok guidance cited by the article suggests starting LIVE GMV Max with a budget 2 to 3 times higher than traditional live shopping ads | Influencer Marketing Hub | P | not confirmed | [P] ([source](https://influencermarketinghub.com/tiktok-shop-gmv-max-campaigns-explained)) |
| 2026-07-22 | TikTok CPM rose 16% and CTR rose 13.74% in 2025 versus 2024; median CPM $13.26, below Meta's $14.19 | influee.co benchmarks article | P | not confirmed | [P] ([source](https://influee.co/ca/blog/tiktok-ads-benchmarks)) |
| 2026-07-22 | In 2025 TikTok conversion rate fell 6.2% and ROAS fell 5.7% versus 2024 while clicks rose | influee.co benchmarks article | P | not confirmed | [P] ([source](https://influee.co/ca/blog/tiktok-ads-benchmarks)) |
| 2026-03-24 | Median TikTok CPM fell 19.05% year over year to $4.08, below Meta's $15.72 (this conflicts with the row above) | n/k (triplewhale.com) | P | not confirmed | [P] ([source](https://www.triplewhale.com/blog/tiktok-benchmarks.md)) |
| 2026-05-11 | Budget changes above 20% and other major edits restart the seven-day learning window | Journify | P | not confirmed | [P] ([source](https://www.journify.io/resources/tiktok-ads-not-optimizing/)) |
| 2026-03-22 | Learning can restart after a new campaign or ad group, a significant budget change, a bid or ROAS target change, a targeting change or a strategy switch; start with a budget of about 30 times target CPA | Ecomdy | P | not confirmed | [P] ([source](https://ecomdymedia.com/blog/tiktok-learning-phase)) |
| 2026-01-16 | Start with a budget that delivers at least 50 conversions per week | Mobvista (xmp.mobvista.com) | P | not confirmed | [P] ([source](https://xmp.mobvista.com/en-blog/docs/tiktok-smart-plus-campaign-guide-for-business-growth)) |
| 2026-10-30 | New lead forms can take up to 24 hours for TikTok to review | LeadsBridge | P | not confirmed | [P] ([source](https://leadsbridge.com/blog/tiktok-lead-generation/)) |
| 2026-10-30 | Perfume brand Dossier moved 20% of its GMV Max budget into a Smart+ campaign; conversion rate rose 362% and new buyer rate 311% | LeadsBridge | P | not confirmed (brand-reported result) | [P] ([source](https://leadsbridge.com/blog/tiktok-lead-generation/)) |
| 2026-09-11 | A new pixel loses the conversion history that Smart+ uses, so claim or request access to the existing pixel and catalog | Stackmatix | P | not confirmed | [P] ([source](https://www.stackmatix.com/blog/tiktok-business-center-guide-2026)) |
| 2023-09-21 to 2026-12-04 | Do not open a new ad account during a suspension review or appeal; it can hurt the appeal or get the new account suspended | Ecomdy, Strike Social, Nest Scale | P | not confirmed | [P] ([source](https://ecomdymedia.com/blog/why-your-tiktok-ad-account-gets-suspended-and-how-to-fix-it)) |
| 2023-09-21 | New business TikTok accounts are often suspended before ads are published because of missing or incorrect information | Nest Scale | P | not confirmed | [P] ([source](https://nestscale.com/blog/tiktok-ads-account-suspended.html)) |
| 2026-11-17 | After parallel tracking is set up, web-pixel and server-event data can take some hours to appear; no exact figure given | Usercentrics | P | not confirmed | [P] ([source](https://usercentrics.com/docs/sst/sgtm/use-cases/tiktok/)) |
| not dated | A 7-day attribution window removes TikTok conversion credit because the median buyer takes 8 days to decide | Video "Why a Seven Day Attribution Window Is Too Short" | S | not confirmed | [S] ([source](https://www.youtube.com/shorts/aO-7rViw0lw)) |
| not dated | New advertiser accounts can get up to $1,500 in 1-to-1 ad credit matching | Video "The NEW Way To Run TikTok LEAD Ads" | S | not confirmed | [S] ([source](https://www.youtube.com/watch?v=tXs9Jj0t9LE)) |
| not dated | Ad review can take up to 24 hours or longer for new accounts, and editing an ad during review restarts approval | Video "Outside of Schedule" | S | not confirmed | [S] ([source](https://www.youtube.com/watch?v=jtG9m_V3qj4)) |
| not dated | TikTok recommends launching lead gen campaigns with 3 to 5 ad groups using different targeting and creative | Video "TikTok Lead Generation 2026" | S | not confirmed | [S] ([source](https://www.youtube.com/watch?v=jNPuACjjYP0)) |
| not dated | Rules in Vietnam require platforms to remove illegal content within 24 hours of notification | Video "Vietnam Just Changed the Rules for Online Ads" | S | not confirmed | [S] ([source](https://www.youtube.com/watch?v=vwTTDLlJz3Q)) |

## 4. What could not be accessed

- The crawler could not fetch 8 of 1,937 pages. Two sites refused it with an HTTP 403 error: www.triplewhale.com (2 pages) and www.emarketer.com (1 page). Other practitioner pages from these sites were read where they loaded.
- megadigital.ai (3 pages) disallows reading in its robots.txt, so those pages were not read; the crawler respects robots.txt.
- Two pages failed for technical reasons: www.wordstream.com (1 page, a secure-connection error) and www.sprinklr.com (1 page, an incomplete download).
- 76 pages came back as short pages (under the length threshold). They were kept, so a few may hold less than a full article.
- LinkedIn could not be read, and Reddit blocks automated reading. X and Threads were left out by the owner's choice. The platform's AI assistant was not used, so no answer from it appears anywhere in this knowledge base.
- The developer pages (the Marketing API version timetable, Events API versions, breaking changes and What's New) load only in a browser and were read that way on 6 December 2026; the breaking-changes page was read again on 17 December 2026. In the What's New text, each line was cut at about 220 characters, so long entries may lack detail, and no 2024 entries were captured.
- No scheduled change dated after 2026-12-06 was found on the help pages; the upcoming items in section 5 all come from the developer documentation or from wording on help pages.

## 5. What is most likely to change next

- **2026-12-07:** Upgraded Smart+ App Install and App Retargeting ad groups for eligible apps must set the attribution source and data source explicitly in the API [M] ([source](https://business-api.tiktok.com/portal/docs/breaking-changes-and-deprecation-timeline/v1.3)).
- **2027-01-01:** Creation and copy APIs stop supporting non-Search Legacy Manual Flow campaigns for Sales, App Promotion and Lead Generation [M] ([source](https://business-api.tiktok.com/portal/docs/breaking-changes-and-deprecation-timeline/v1.3)). If a tool still builds manual campaigns this way, plan the move to Upgraded Smart+ [I]. This is an API change; the page gives no end date for Ads Manager and does not say that it stops offering manual campaigns [I].
- **2027-01-15:** Campaign-level customized posts end for GMV Max; use shop-level customized posts [M] ([source](https://business-api.tiktok.com/portal/docs/breaking-changes-and-deprecation-timeline/v1.3)). If a tool sends custom_anchor_video_list with GMV Max campaigns, change it before that date [I].
- **2027-02-01:** The legacy industry field for ad account creation is deprecated; use industry_id [M] ([source](https://business-api.tiktok.com/portal/docs/breaking-changes-and-deprecation-timeline/v1.3)).
- **2027-02-28:** The legacy /campaign/status/update/ endpoint stops handling GMV Max campaigns; use /campaign/gmv_max/status/update/ [M] ([source](https://business-api.tiktok.com/portal/docs/breaking-changes-and-deprecation-timeline/v1.3)). If a tool switches GMV Max campaigns on, off or deletes them through the old endpoint, move it before that date [I].
- **2027 (no day given):** ClickButton and PlaceAnOrder events are sunset [M] ([source](https://ads.tiktok.com/resources/help/article/how-to-adopt-tiktoks-updated-standard-events?lang=en)). Check event names in [03-campaign-structure](03-campaign-structure.md).
- **API version sunsets:** Marketing API v1.3 and Events API 2.0 both show "TBD" as the end date, so no sunset is announced yet [M] ([source](https://business-api.tiktok.com/portal/docs/timelines/v1.3)). A separate v2.0 documentation set already exists, with Reporting API v2.0 launched on 2026-10-23 [M] ([source](https://business-api.tiktok.com/portal/docs/changelog/v2.0)); watch for the older reporting endpoints to be retired [I].
- **In beta:** TikTok One Content Suite is in Global Beta, with access through a TikTok rep (announced 2026-05-13) [M] ([source](https://ads.tiktok.com/business/en-US/blog/tiktok-one-creative-platform)).
- **Rolling out:** one practitioner reports GMV Max Pro is still rolling out to some advertisers [P] ([source](https://www.pattern.com/blog/tiktok-gmv-max)); no platform page in the sources confirms this.
- **Planned, status unknown:** a help page said advertisers would be able to respond to buyer reviews by the end of 2025, and still described it as not yet possible [M] ([source](https://ads.tiktok.com/resources/help/article/tiktok-ad-after-conversion-experience-customer-review-guidelines?lang=en)). The Search Ads API was launched in Closed Beta on 2025-08-01 [M] ([source](https://business-api.tiktok.com/portal/docs/whats-new/v1.3)); its current status is not shown, though later notes add Search Ads support to Upgraded Smart+.

Sources for the 2027-01-01, 2027-01-15 and 2027-02-28 items: F682, F683, F684, F685, F686, F687, F688, F689, F690, F691, F692, F693

The platform's pages win over this module whenever they differ; check the date on the page.

## 6. Open questions

These are the questions the platform's public pages do not answer, or answer in two different ways. Where a number or rule is missing, check your own Ads Manager account or ask your account representative before you commit budget. Each module's own "What is not known" section has the full list.

### Where the platform's own pages contradict each other

| Topic | One page says | Another page says | What to do | Sources |
|---|---|---|---|---|
| Buyer rating scale for an advertised product | Buyers can rate their experience on a 0 to 5 scale. | Customers rate their overall experience on a 1 to 5 star scale. | Neither page is dated, so the current scale is unclear. Do not build reporting that depends on one scale; check what Ads Manager shows for your account [I]. | [M] ([source](https://ads.tiktok.com/resources/help/article/about-ad-account-health-in-tiktok-ads-manager?lang=en)); [M] ([source](https://ads.tiktok.com/resources/help/article/tiktok-ad-after-conversion-experience-customer-review-guidelines?lang=en)) |
| Genre field limit in streaming ad catalogs | A streaming title can have at most 2 genres, comma separated. | The genre field is required and allows at most 5 comma-separated values. | Neither page is dated, so the current limit is unclear. Send no more than 2 genres per title, which fits both readings [I]. | [M] ([source](https://ads.tiktok.com/resources/help/article/available-fields-for-streaming-ads-catalogs?lang=en)); [M] ([source](https://ads.tiktok.com/resources/help/article/creative-specifications-for-streaming-ads?lang=en)) |

### Foundations ([00](00-foundations.md))

- The spend level at which business verification becomes mandatory is not published; the pages say only "a set threshold" or "the market threshold". Check Ads Manager for your account.
- The ad group quota depends on the account's monthly spend: 50 under $1,500, 200 from $1,500 to under $150,000, and 1,000 from $150,000 up [M] ([source](https://ads.tiktok.com/resources/help/article/ad-account-limits?lang=en)). The limits on active campaigns and on ads in total are not known; only 50 ads per ad group is stated.
- It is not known whether the $50 campaign and $20 ad group minimum budgets apply to every objective, market and currency.
- No single learning phase threshold exists: pages give 50, 20 or about 25 results with 7 days depending on context, and another page says 10 conversions is enough. No page reconciles them.
- Two ROAS ad-credit formulas for bid protection come from different pages, one with a 1.2 factor and one without, and no page reconciles them.
- It is not known whether Budget Manager caps count credit-funded spend, or whether a monthly cap resumes ads by itself at the start of the next month.

Full list: [00, section 5](00-foundations.md#5-what-is-not-known).

### How the system works ([01](01-system-model.md))

- The rule that scores an auction (how a bid and predicted outcomes combine, what the winner pays, how ad quality counts) is not on any platform page found.
- Two budget pages disagree on how much you may raise a budget after learning (50% versus 30%), and two search pages disagree on learning duration (3 to 7 days versus about 5 days).
- One page says the campaign budget must be at least 10% of its ad groups' total budget [M] ([source](https://ads.tiktok.com/resources/help/article/avoid-suspicious-behaviors-auctions?lang=en)); another advises keeping it at or above that total to avoid unstable delivery.
- Reach and Frequency campaigns cannot be paused, withdrawn or terminated [M] ([source](https://ads.tiktok.com/resources/help/article/reach-frequency-campaigns-manage?lang=en)).
- Which edits restart learning is not listed; only a sudden large budget increase is named. Some edits to approved ads trigger a new review [M] ([source](https://ads.tiktok.com/resources/help/article/changes-trigger-review-process?lang=en)), and the platform's field-by-field table is given in [module 22, section 2.9](22-placements-brand-safety.md). Most ads are reviewed within 24 hours, some longer [M] ([source](https://ads.tiktok.com/resources/help/article/ad-review-faq?lang=en)); no page gives a shortest or guaranteed time.
- What the platform does when it flags suspicious auction behaviour (less delivery, a warning or an account action) is not stated.

Full list: [01, section 5](01-system-model.md#5-what-is-not-known).

### Signals and tracking ([02](02-signals.md))

- No platform page says how an optimisation event steers delivery. For app events, one page says an event can be optimised once one conversion is reported.
- Auto Event Setup is in beta, offered to a limited number of advertisers and being phased out [M] ([source](https://ads.tiktok.com/resources/help/article/how-to-enable-auto-event-setup?lang=en)). If you do not see it, you may not have access.
- Pages disagree on the recommended web setup path: Event Builder on one, custom code with the Pixel and Events API on another.
- Pages disagree on the cookie default: first-party cookies on by default with the pixel [M] ([source](https://ads.tiktok.com/resources/help/article/using-cookies-with-tiktok-pixel?lang=en)), or first- and third-party cookies on another page.
- The Events Manager help page describes the EMQ Score as a weighted average of match key coverage, but no page gives its weights, scale or a target; no platform page says how much the Events API raises conversions or ROAS. Figures you see come from vendors and videos.
- The offline events page states two file-size limits, 50 MB and 10 MB, and no page reconciles them.
- Allowlisting for Google Analytics campaign optimisation, and the minimum spend for a Conversion Lift Study, are not published.

Full list: [02, section 5](02-signals.md#5-what-is-not-known).

### Campaign structure ([03](03-campaign-structure.md))

- No page maps the names "Sales", "Product Sales", "Web Conversions" and "Conversion" to one another, or gives a full grid of objectives against conversion locations and goals.
- No page gives the algorithm, learning thresholds or minimum budgets for Smart+. The 50 conversions a week and $20 a day figures come only from a vendor blog [P].
- Which advertisers have the upgraded Smart+ experience is not published; ask an account manager. As of December 2026 several features are not available to every advertiser (goal-based increase, Safe Budget Increase, lead bid protection, Stabilized CPA Delivery), and no page lists eligible accounts.
- No compensation formula was found for Safe Budget Increase, or for cost-per-result bid protection outside lead generation. Two pages word the bid protection window differently (whole campaign versus at least 3 full days).
- The ad limit per ad group is 30 unique ads on one page and 50 on another; no page reconciles this.
- The exceptions to the January 2026 Custom Identity rule are not listed.
- The post-roll end date of March 31, 2026 comes only from an agency blog [P] and is not confirmed on a platform page found.

Full list: [03, section 5](03-campaign-structure.md#5-what-is-not-known).

### Bidding and budget ([04](04-bidding-budget.md))

- No page describes how the platform splits a campaign budget between ad groups under campaign budget optimisation.
- No page gives the formula that turns a Cost Cap or minimum ROAS into the bid in each auction, or the size of a bid change that resets learning.
- Official starting-budget multiples differ by page (5, 10, 20, 40 and 300 times CPA) and no page ranks them.
- Whether an automatic budget increase resets learning is not stated.
- The ROAS incentive formula gives a negative number in its own example, so its sign convention is unverified.
- Target cost per result aims for your target CPA, but actual CPA can land slightly above or below it [M] ([source](https://ads.tiktok.com/resources/help/article/bidding-strategies?lang=en)).
- Review time and the 50-conversion rule are no longer open here: see the [01 entry](01-system-model.md#5-what-is-not-known) for review time and [module 04](04-bidding-budget.md) for the 50-conversion statement.

Full list: [04, section 5](04-bidding-budget.md#5-what-is-not-known).

### Audiences and targeting ([05](05-audiences.md))

- The platform's figures of 15% lower CPA and 20% higher conversions come from testing it dates to Q2 2023. No sample size or range is published, and no page says whether they still hold in December 2026.
- Smart Targeting's 5% average CPA improvement is for web conversion advertisers only; no figure exists for other objectives.
- A lookalike source audience needs at least 1000 users [M] ([source](https://ads.tiktok.com/resources/help/article/lookalike-audience?lang=en)). No page gives a minimum size for other audiences or a seed size that makes a lookalike perform well.
- The audience expiry rule is stated in two forms (no qualifying change versus not used in an active ad group in 12 months).
- No help page lists the allowed retention windows for Website Traffic or App Activity audiences.
- Audience Insights is in testing as of December 2026 and is not available to all users or markets.

Full list: [05, section 5](05-audiences.md#5-what-is-not-known).

### Creative ([06](06-creative.md))

- No platform page explains how creative quality changes who sees an ad or what it costs, or defines creative fatigue with a number such as a frequency or click-through drop.
- No page gives a general table of in-feed video or image specifications; check the format's page in Ads Manager.
- The power calculation behind split test budgets is not published.
- Symphony Auto Mode time is given as about 5 to 6 minutes in the text and 5 to 10 minutes in a table on the same page. The Neonail case gives ROAS lift as 31.16% in one place and 31.6% in another.
- Market lists for Prime Time, Identity and Destination Links say only "select markets" or "certain customers".
- The lead-generation case pages give no creative details, so the cause of the results is unknown.

Full list: [06, section 5](06-creative.md#5-what-is-not-known).

### Catalog and commerce ([07](07-catalog-commerce.md))

- Feed size limits disagree: fewer than 20 million products per file on one page, up to 50 million on another.
- ROI protection is not defined on any help page used. Its 90% figure and exclusions come from articles only [P].
- The recommended budget for Product GMV Max is 2 times historical non-LIVE GMV divided by the ROI target [M] ([source](https://ads.tiktok.com/resources/help/article/best-practices-for-product-gmv-max?lang=en)). The length of the historical period is not known.
- GMV Max market lists differ between Ads Manager, Seller Center and Promote (the United Kingdom appears only in the Seller Center list).
- The attribution rule that an order counts without an ad click or view sits oddly with an example where a purchase 3 days after a view or click is not attributed; no page explains it.
- The product limit for Specific products is 50 in Ads Manager and 300 in the Seller Center app; it is unclear whether the difference is intended.
- One help page names the catalog event parameter content_ids and another content_id.

Full list: [07, section 5](07-catalog-commerce.md#5-what-is-not-known).

### Lead generation ([08](08-leads.md))

- No page defines a "lead" or says how conversion rate and qualified rate are calculated in the published cases.
- No page says whether business verification is required to run an Instant Form campaign; pages only say what verification unlocks.
- How much phone verification, Higher Intent or Form Card changes cost per lead or lead quality is not published. It is also not stated whether submissions removed for inactive phone numbers drop out of billing.
- The size of the new advertiser rebate, who qualifies, and the minimum rebate days are shown only in the ad creation screen or not stated.
- Two help pages give different routes to download leads (Download Lead Data in Ads Manager, or Web Business Suite with Verified Business Account credentials).
- Google Sheets and Zapier connections in Leads Center are in testing, so availability varies by advertiser as of December 2026.
- Vendor figures on B2B cost per lead and a 35% saving over Meta are unsourced and unverified [P].

Full list: [08, section 5](08-leads.md#5-what-is-not-known).

### App promotion ([09](09-app.md))

- It is unclear whether the 26 in-app events on the requirements page and the 15 standard events for iOS 14+ event optimisation are the same list.
- Loan Approval is labelled Alpha on one page and Beta on another.
- A limit of 11 for dedicated iOS 14.5+ campaigns appears, and how it relates to the 15-campaign limit is not explained.
- App event optimisation on iOS dedicated campaigns uses Maximum Results only, while iOS regular and Android campaigns allow Target Cost per Result too [M] ([source](https://ads.tiktok.com/resources/help/article/available-bid-strategies-for-app-event-optimization?lang=en)). Deferred deep links are not supported on iOS 14.5+ dedicated campaigns [M] ([source](https://ads.tiktok.com/resources/help/article/about-deferred-deeplinks?lang=en)).
- No page gives the crowd anonymity thresholds, the conversion value bit layout, or the date SKAN 3.0 stops being used.
- No page explains why store download counts exceed Ads Manager install counts.
- Enhanced data postback is in limited closed testing; eligibility and rollout are not stated.

Full list: [09, section 5](09-app.md#5-what-is-not-known).

### Measurement ([10](10-measurement.md))

- Conversion Lift Study needs minimum ad spend based on your objectives and study scope, with no fixed amount given [M] ([source](https://ads.tiktok.com/resources/help/article/about-conversion-lift-study?lang=en)).
- Experiment manager is described as Alpha, and no page gives minimum conversion counts or what counts as sufficient testing power.
- Pages disagree on view-through options: 1 to 48 hours on the reporting-discrepancy page, 1 to 24 hours on the view-through attribution page. Other pages list different window options for ad groups and for self-attributing network app ad groups.
- The six-second view rule is worded "more than six seconds" on one page and "at least 6 seconds" on another.
- The Triple Whale benchmark has a period label (Nov 2025 to Oct 2026) later than its page date, so treat the period as unverified [P].
- How long the "set period" for a SKAN 4.0 freeze lasts is not stated, and no page says how lead quality or later sales are measured beyond the listed signals.

Full list: [10, section 5](10-measurement.md#5-what-is-not-known).

### Diagnostics ([11](11-diagnostics.md))

- Diagnosis is available for performance auction ad groups only [M] ([source](https://ads.tiktok.com/resources/help/article/how-to-use-the-diagnosis-feature-with-ad-assistant?lang=en)); whether it covers other auction objectives is not clear.
- No page lists every Diagnosis result category and its trigger thresholds.
- No official page defines an Outside of Schedule status.
- The Take Rate threshold for the shop-level Commission Savings waiver is not given.
- The 640 x 640 pixel low-impression check reads as a maximum rather than a minimum, and the wording awaits verification.

Full list: [11, section 5](11-diagnostics.md#5-what-is-not-known).

### Playbooks ([12](12-playbooks.md))

- The spend level that makes business verification mandatory is not stated.
- How event deduplication is set up (which field links a browser event to its server twin) is not described; only the need for it.
- The budget guidance after learning differs by page: 30% per adjustment on one, within 50% on another.
- The auto budget increase rule (50%, up to 10 times a day) does not say whether each step applies to the original or the current budget.
- Help pages differ on whether a live Instant Form can be edited (resubmit and review) or must be replaced.
- No minimum sample size for creative split tests is published beyond "estimated testing power must be sufficient".
- What the Growth Investment tiers mean in numbers is not described, and neither is a first-review window for GMV Max.

Full list: [12, section 5](12-playbooks.md#5-what-is-not-known).

### Policy and privacy ([13](13-policy-privacy.md))

- Market lists are often incomplete in the reviewed text, for example for the financial "not allowed" list and for cosmetic procedure bans, so check your market's own policy page.
- The June 2026 political advertising update lets landing pages reference otherwise prohibited content if their main focus is not prohibited [M] ([source](https://ads.tiktok.com/resources/help/article/update-to-political-advertising-june-2026?lang=en)).
- What the August 2026 NGO ad policy update requires is not known; only its seven markets are.
- TikTok Shop availability is listed as 8, 11 and 15 countries on different pages, and no page explains the difference.
- The Ad review FAQ gives about 24 hours (most ads within 24 hours, some longer) [M] ([source](https://ads.tiktok.com/resources/help/article/ad-review-faq?lang=en)); no page gives a guaranteed limit.
- The Promote terms state both a seven-day and a 30-day dispute window, and which governs is not stated. It is also unclear how a prepayment above the US$2,000 limit is handled.
- Vietnam rules on skip buttons, closable pop-ups and a reporting channel come from creator videos [S]; no platform page found mentions them. It is not known whether Vietnam prices in Ads Manager already include 10% VAT.

Full list: [13, section 5](13-policy-privacy.md#5-what-is-not-known).

### Awareness and reach ([20](20-awareness-reach.md))

- What "qualified customers" means for Reach and Frequency, TopView and Logo Takeover is not stated. Reserving Logo Takeover may also require minimum TopView and brand ad spend, depending on market [M] ([source](https://ads.tiktok.com/resources/help/article/about-logo-takeover?lang=en)).
- How long a tentative reservation hold lasts before it expires is not stated.
- The method behind TopReach's "3X lower cost per reach" is unclear (one third of the cost, or 67% lower), and the Thai brand's offline sales uplift has no stated method.
- The policy text gives no charge for withdrawing or changing some orders; ask the account team.
- Custom split tests do not support reservation formats (TopView, TopReach) or TikTok instant messaging ads [M] ([source](https://ads.tiktok.com/resources/help/article/about-custom-split-testing?lang=en)).
- Which objectives support frequency caps, and whether the counting period is rolling or fixed, are not stated.

Full list: [20, section 5](20-awareness-reach.md#5-what-is-not-known).

### Traffic and engagement ([21](21-traffic-engagement.md))

- No page says how much a landing page view costs relative to a click, or what a good engaged session rate is.
- The minimum audience for a follower-based custom audience is 1,000 in a creator video only [S]; help pages recommend 10,000 followers for a Business Account Audience.
- Streaming-length guidance for LIVE GMV Max differs (3 hours or more versus more than 8 hours a day), and the pages do not say which applies when.
- Cost per follower and cost per profile visit benchmarks are not published.
- The reasons behind the 50x-CPA first-week budget and the $20 minimum are not published.
- The two lists of Page visit target pages differ (four versus six types).

Full list: [21, section 5](21-traffic-engagement.md#5-what-is-not-known).

### Placements and brand safety ([22](22-placements-brand-safety.md))

- The Inventory Filter tier tables (what Expanded, Standard and Limited each remove), the default tier for auction campaigns, and the effect of each tier on reach or cost are not published.
- Dedicated iOS 14 or later campaigns are limited to 15 campaigns and 5 ad groups per campaign for each SKAN 3.0 and 4.0 app [M] ([source](https://ads.tiktok.com/resources/help/article/bidding-optimization-considerations-ios14?lang=en)). Another page says 11, and a third gives 30 in total with 15 for the TikTok placement.
- The post-roll page says it is gone for brand auction reach and video view campaigns from March 31, 2026, but another list still shows four placements including it.
- No page says whether a failed review after an edit can be resubmitted in place or needs a new ad, or how long a triggered review takes.
- Duplicating into Smart+ is limited to select customers, and no page lists who qualifies.
- Creator-video claims in the module still await checking in a live account [S].

Full list: [22, section 5](22-placements-brand-safety.md#5-what-is-not-known).

### Creators and branded content ([23](23-creators-branded-content.md))

- Per-tier feature limits and weekly creative request numbers for Essential, Classic and Premium are not published.
- Pages differ on when a project brief stops being editable: after submission, before the project is Active, or until creators start producing.
- Content Suite is in beta as of May 2026, with no general availability date.
- The platform quotes different engagement-lift figures (159% and 83%) without saying why.
- The 50% minimum creator payment can be raised by TikTok, but the pages do not say what it is a share of or when it applies.
- The old limit was 1,000 ads per account's posts at one time; a page now states 2,000 across owned and other authorised identities [M] ([source](https://ads.tiktok.com/resources/help/article/identity?lang=en)).
- Branded Mission payout terms are in each Mission brief; no standard rate is published.

Full list: [23, section 5](23-creators-branded-content.md#5-what-is-not-known).

### Reporting and brand measurement ([24](24-reporting-brand-measurement.md))

- No platform page lists the exact formulas for CPM, CPC or CTR in Ads Manager; the module's formulas are standard arithmetic [I].
- Custom Conversion Rate (Clicks) can exceed 100 percent because it divides custom conversions by clicks [M] ([source](https://ads.tiktok.com/resources/help/article/how-to-view-custom-conversion-reporting?lang=en)).
- A platform page says ad-level pixel tracking for Landing Page View is optional, while one creator says a pixel is needed on the destination page [S].
- Data delay differs by tool (T-1 for Summary, 24 to 48 hours for TikTok One, about 8 hours for Search ads), so there is no single latency rule.
- It is not stated whether tax is included in or added to the spend figure.
- Some report tabs, Custom Conversions, Market Scope and enhanced Smart+ reporting are limited to eligible customers, and no page lists the rules.

Full list: [24, section 5](24-reporting-brand-measurement.md#5-what-is-not-known).

### Admin and billing ([25](25-admin-billing.md))

- The spend level that triggers mandatory business verification is not stated.
- How many failed payments block a card, the threshold figures for automatic threshold increases, and the starting threshold for a new automatic-payment account are not published.
- How many days an unpaid balance can run before campaigns pause or the account is suspended is not published.
- One page says to pay an outstanding balance with Pay Now on an unpaid invoice; another says it can only be paid by automatic payment. No page reconciles them.
- Credit line rules conflict: one page says only a Finance Manager can apply, and only for self-serve accounts; another page names more roles.
- Whether the 30-day fix-or-appeal window and the 180-day appeal limit are the same clock is not clear, and whether a suspended account's balance is frozen during an appeal is not stated.
- Eligibility for monthly invoicing, credit limit size, and the ad content appeals quota are not published.

Full list: [25, section 5](25-admin-billing.md#5-what-is-not-known).

## 7. Changelog

What changed in this module's own statements after its first check, newest first, and moves of sections between modules (each moved module also has its own section 8 with its rows). Platform changes are in section 2.

### 2026-12-18: Business API limits (T-04 part 2)

Business API limits were added to the TikTok limits reference (`reference/limits.md`). The developer pages were read on 2026-12-18 in the built-in browser, public docs only, nothing typed and no account page opened: Rate limits, Dedicated Campaign quota limits, Dedicated Campaign, Ads structure, Budget, Manage the balance allocation of Business Centers, Retrieve data for Upgrade Smart+, Smart+ and Manual Campaigns, the get-endpoint references (campaigns, ad groups, ads, catalogs, pixels, audiences, identity list, balance and budget), Enable Value-Based Optimization (Manual and Smart+), Reporting performance improvements, Best practices to reduce timeouts, Run a synchronous report, About Streaming API, audience management FAQs, Create an audience by rule, Customer Lifecycle Strategy, Upload videos, images and music, the upload image, upload video and portfolio references, Premium Add-ons, Create a Reach & Frequency campaign, the catalog upload, update, remove and CSV feed pages, and Upload catalog videos via a file URL. The long API reference pages (create ad, create ad group, Smart+ create) were not re-read; their limits were already in the facts. Reused: 52 older developer-page facts (t02, t02c, t02d, t02e, t05, t05b, t10 and t14 prefixes) that had no row yet.

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| `reference/limits.md`, new rows | 2,199 rows; no row marked "Business API" | 2,340 rows: 141 new rows whose Applies to starts "Business API:" (accounts and API 20, budget 6, learning 2, audiences 15, measurement 26, catalog and GMV Max 51, creative 12, messaging 1, app campaigns 8) | Facts `t04b-20261218-001` to `-059` (not `-037`); older facts listed in the page's Source column |
| `reference/limits.md`, confirmed rows | 24 rows last checked 2026-12-05 or 2026-12-17: 12 where a Business API fact matches a Help Center or earlier row (budget minimums, Simplified Mode, 999 campaigns and ad groups, 5 minutes before R&F delivery, web VBO 20 events, Customer File 1 GB, Net Cost delay 11 hours, Display Card size, ROI protection 20) and 12 found in the review (sync report 30 and 365 days, info card size, title and selling point, three Super Like rows, catalog video bitrate, 72-hour quota release, two 5-ad-group rows) | Same values, a Business API fact added to Source, Checked 2026-12-18; where the API page words it differently (ad groups not published, conversions not orders, CARD portfolio, `net_cost` in GMV Max reports) the row says so | Facts `t04b-20261218-006` to `-058` and `t02c-20261218-063`, `t02d-20261218-071` |
| `reference/limits.md`, rows where pages differ | Campaign minimum budget 50 USD and base range 50 (currency page, Help Center); iOS 14 Dedicated Campaign 2 active ad groups; async report creation 2 QPS and 1 QPS; pixel name 128; product title, description and custom_label | The existing rows now name the other page: Budget guide 20 for campaigns; Dedicated Campaign guide 5 active ad groups (tied to the Help Center rows of 5, 2 and 1); async report create and timeout pages 1 QPS; pixel_name 40; generic CSV feed 500, 5,000 and 500 against the product rows 150, 20,000 and 100 (neither page says whether the feeds differ). New rows hold the other values (Budget guide 20, Dedicated Campaign guide 5, audience latency 10 to 12 and 16 hours). Business Center cost 16 and 48 hours is explained as a usual latency and an upper bound, not a disagreement | Facts `t04b-20261218-009`, `-011`, `-013`, `-035`, `-057`; `t02c-20261218-083`, `-120`, `-128`, `-130` |
| `reference/limits.md`, intro | Listed the Dedicated Campaign quota and many endpoint rate limits as developer-page limits not yet read | The Dedicated Campaign quota is now read; the sentence names the endpoint rate limits and request-parameter limits still not covered. Two bullets explain the Business API label and the short words used in the new rows | - |

### 2026-12-18: front-door freshness

Internal check of the front pages (the root README, this folder's README, the maths and reference READMEs and module 16) against the current files. Every link resolves, every module, maths page and reference page is listed, and the word counts were recomputed with a script (whitespace-separated words per file). No research fact was added.

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| README 1, intro and stage table | Teaching modules about 363,000 words; stage cells 28,000, 41,000, 63,000, 56,000, 65,000, 61,000 and 48,000 | About 390,000; cells 30,000, 49,000, 68,000, 58,000, 68,000, 63,000 and 54,000 (stage 7 is 11, 12 and 17) | Word count of the module files |
| README 1, after the stage table | A pointer to the limits page only | Adds a Maths pages line (the eight pages) and the settings page | `maths/README.md`, `reference/README.md` |
| README 2 | Seven sections listed; no mention of the changelog sections | Adds item 8, the changelog, in modules 04, 06, 07, 13, 17, 21 and 25 (module 15's is section 7) | The modules' own headings |
| README 4 | `maths/` named two pages (lift-tests, ranking-stack); no entry for the task index, the trees or the settings page; source maps described as one file per module | `maths/` points to the index of eight pages; entries added for `task-index.md`, `trees/` and the reference pages; source maps listed as 00 to 13, 15, 17 and 20 to 25, plus the reference and maths maps; the `reference/` bullet moved into the list | Folder contents |
| 16-learning-resources | No pointer to the look-up and maths pages; no note that modules 12 and 17 have no section; no changelog | Pointer line, coverage note and a changelog added; no resource changed | Folder contents |
| README 2 | Changelog modules listed as 04, 06, 07, 13, 17, 21 and 25 | Adds module 16, whose changelog was added today | Module headings |
| Root README, size row | 24 module files, about 393,000 words | About 431,000 words (all 24 module files, whitespace-separated words) | Word count |
| [Settings reference](reference/settings.md) intro, [learning-phase page](maths/learning-phase-stats.md) intro | "The limits reference ... sits beside this page once published"; "The bid-strategy formulas belong to a later card" | Both pages now exist: the intros link [limits](reference/limits.md) and [bid-strategies](maths/bid-strategies.md) | Folder contents |

### 2026-12-18: runbook freshness

Internal check of every step and node of the project runbook (module 17) against the modules and pages it points to, after the changes since it was last checked (T-02 parts 2 to 4, T-05 to T-14, the two consistency sweeps and the task indexes). Every link and section label resolves. Each step below was corrected only from text already in the library; no new fact and no source-map entry was added, and the fixes cite module sections. Pointers to the limits and settings pages, the maths pages and the task index were added where a reader of that step needs them.

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 2.1, node 0.4 | Learning threshold row: about 25 results or 7 days | Where volatility usually starts to decline (Learning Phase page, June 2026), not a count for passing; added the 50 installs or 20 deeper-funnel results (CBO) and over 20 Search Ads conversions in the first week rows, and a note that no single rule holds | 01 §2.6, 04 §2.8 |
| 2.2, node S3 | Modules 07 and 12 contradict each other on the Video Shopping Ads share | The two now agree: 90% for Video Shopping Ads only | 07 §2.4 and Key terms, 12 §5 |
| 2.2, node S4 | Cost Cap named only as Cost Cap; "Lowest Cost (Maximum Delivery)" as one name | Notes the August and September 2026 name Target Cost per Result; Maximum Results on the 2026 strategy pages, Maximum Delivery on older pages and the API, by our reading one no-bid setting [I] | 04 §2.1 |
| 2.2, node S7 | Budget step after learning stated once | Other pages say no change until learning passes and within 50% after; use the smaller figure | 04 §2.8 |
| 2.2, node S10 and 2.3, node L1 | Verification threshold quoted as a figure | Varies by country or region and the notification states it; no figure | 00 §2.2, 25 §2.7 |
| 2.4, node A2 | Account limit stated as 15 and 5 | Another page says 30 in total (15 TikTok placement, 15 Ad Network); plan on 15 and 5 | 09 §2.7 |
| 2.4, node A6 | SKAN postback delay of 72 hours | Adds the page that says 72 hours for both postbacks against the 7-day page | 09 §2.6 |
| 2.6, Smart+ Bid Protection row | Protection stated without conditions | Minimum conversions per day (5 for Sales and app, 2 for leads) and programme-dependent voiding | 00 §2.5 |
| 2.7, phase 8; 2.9, incident 27; 2.11, rule 26 | One split-test power rule (at least 80%) for every split test | Scoped: the ad-group toggle flow has at least 7 days, at most 60, power at least 80% and 90% confidence; the campaign-level Experiment Manager Alpha flow compares two campaigns by Campaign ID and gives no power figure | 06 §2.10, 10 §2.7 |
| 2.9, incident 7; 2.11, rule 21; 2.8, weekly bullet | Mature cohorts read after the postback window | Adds the delay of up to 72 hours and the 72-hour advice | 09 §2.6 |
| 2.11, rule 3 | One step size | Adds "pages differ" on step sizes | 04 §2.8 |
| 3, evidence rows for the AGrowth claim | Conflicts with the platform | Partly contradicted by the platform's 40% allowance; another page says no change until learning passes | 04 §2.8 |
| 2.3, Tree L budget row; 2.9, incident 17 | Budget rise after learning given as 30% only | Adds that other pages say no change until learning passes and within 50% after; the smaller figure is used [I] | 04 §2.8 |
| 2.10, first simulated project, week 5 | Value-goal split test with no flow named | Says the flow is not named and that the ad-group toggle and the campaign-level Experiment Manager Alpha differ [I] | 06 §2.10, 10 §2.7 |
| 2.1, node 0.6 | Quote "only Manual campaigns can turn on a catalog" | The two dated pages: April 2025 Website campaign setup page against the March 2026 Amazon product set catalog ads page | 03 §2.3 |
| 2.9, incident 11 | Verification review time | 1 to 5 business days on one page and up to two on another; plan for up to 5 | 25 §2.7 |
| 5 and 6 | Verification threshold, split-test sample size and budget-step lines; answer 9 | Updated to the same wording as above; answer 9 adds the 72-hour delay | 00 §2.2, 25 §2.7, 06 §2.10, 09 §2.6 |
| 2, 7 | No link to the limits and settings pages, the maths pages, `maths/mmm-data.md` or the task index | Pointers added in the section 2 intro, S4, S7, S-Shop, the budget-protection heading, phase 8, the monthly reconcile and section 7 | `reference/limits.md`, `reference/settings.md`, `maths/*`, `task-index.md` |

### 2026-12-18: GMV Max create and update pages (T-02 part 5)

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| [Settings reference](reference/settings.md), Campaign: Budget and bidding, Campaign setup, Catalog and commerce; Ad: Ads and creative | No GMV Max API rows for budget, ROI target, promotion days, automatic budget increase, schedule, shop, products, video selection, posts or campaign name | 23 new rows from the create and update request parameters, each marked Business API in the Where column; defaults filled only where the page states a default value (false for promotion_days is_enabled and auto_budget_enabled, 90 for roas_bid_multiplier, 50 and 10 for the two budget increase settings, each in two places); the update page states no defaults for these. Rows 657 to 680 | `t02e-20261218-002` to `-036` |
| Settings reference, `identity_list` and `affiliate_posts_enabled` rows | identity_list had no create rules; affiliate_posts_enabled had no place | identity_list gains the required or optional rule and the product-image fallback; affiliate_posts_enabled gains the create and update places and the note that only the create page states the default true | `t02e-20261218-023`, `-024`, `-025` |
| [Limits reference](reference/limits.md), Catalog, shop and commerce | Only the 200-video campaign-level custom list row for GMV Max request limits | 12 new rows (request ID cache time, SPU ID and schedule maximums, budget increase ranges, ROI target decimals, start and end time bounds, customized posts per campaign and per update); the 200-video row now says it is the figure at creation and points to the larger campaign maximum | `t02e-20261218-001`, `-006`, `-013`, `-018`, `-019`, `-028`, `-029` |

36 new facts in `t02e-20261218-001` to `-036` (-037 was dropped before any push because t02d -090 already gives the 50-entry custom_schedule_list size; -015 and -026 were narrowed to the parts the earlier facts lack) (create and update request parameters, a few response fields). Pages read in the built-in browser on 2026-12-18, docs only, nothing typed, not signed in: `create-a-gmv-max-campaign` (whole page) and `update-a-gmv-max-campaign` (whole page). Page quirks recorded: the update response names custom promotion day fields start_time and end_time where the requests and the create response use start_date and end_date; the update page has no default values, the create page does. Still unread: response tails on other GMV Max pages and the DSA metric groups after Rate.

### 2026-12-18: developer pages, last pass (T-02 part 4)

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| [24, 2.1](24-reporting-brand-measurement.md) developer reporting API block, new bullet "Basic report dimensions" | Nothing on basic report dimension rules | Added: one ID and one time dimension per request, country_code and room_id and post_id grouping limits, ad_id_v2 versus ad_id, image_id and video_material_id metric limits, and the 32-day default window stated inside the minis_id entry | `t02d-20261218-024`, `t02d-20261218-025`, `t02d-20261218-029` |
| 24, 2.1, new bullet "Native Growth and SKAN fields in basic reports" | The basic reports bullet said only that SKAN metrics show 0 for regular and non-SKAN campaigns | Added: Native Growth fields (synchronous only, days 0 to 31, no subscribe ROAS by day), SKAN fields (levels, no hourly data, disable_skan_campaign check, click-time rate was to change to impressions from late October 2023, unique rates out of installs, value fields only for some events) | `t02d-20261218-002`, `t02c-20261218-039`, `t02c-20261218-042`, `t02d-20261218-018` |
| 24, 2.1, "Playable and DSA reports" and "Business Center reports" bullets | Only the sync or async mode and the 365-day range | Added: playable dimensions, filters and metrics; DSA dimension rules (one DSA dimension unless a Brand dimension, four dimensions at most, product set not with product or SKU) and asynchronous filter limits; Business Center groupings, filters, the USD cost filter and which cost fields each dimension carries | `t02d-20261218-037`, `t02d-20261218-047`, `t02d-20261218-052`, `t02d-20261218-061`, `t02d-20261218-066` |
| 24, 2.1, new bullet "GMV Max management endpoints" | "GMV Max has its own report endpoint" only | Added the campaign list, details and update limits (ROI protection status, promotion days budget ranges), session budgets (at least 10 USD, 100 boosted videos), creative removal limits and the exclusive authorization rule | `t02d-20261218-068`, `t02d-20261218-090`, `t02d-20261218-100`, `t02d-20261218-114`, `t02d-20261218-135` |
| 24, 2.1, "Page inconsistencies" bullet | Only the LIVE cost-per-view wording | Added two more: the GMV Max update page names /campaign/status/update/ while the status endpoint is /campaign/gmv_max/status/update/, and the SKAN Loan application field is labelled like the loan approval field | `t02d-20261218-086`, `t02d-20261218-020` |
| [10, 2.2](10-measurement.md) "Counting times and windows in the reporting API" | The 32-day default stated, with the supported dimensions page not yet opened | Confirmed on the supported dimensions page (re-read 2026-12-18): the figure is stated only inside the minis_id entry, and no other default is given [I]; minis_id itself is not explained on the page; the 180-day metric list and the Native Growth day 20 to 31 windows were added | `t02d-20261218-024`, `t02d-20261218-036`, `t02d-20261218-021`, `t02d-20261218-002` |
| 10, 2.6, reporting API SKAN bullet | SKAN metric set summarised | Added the page's note that the click-time conversion rate calculation was to change to an impression basis from late October 2023 (not said whether it did), the SKAdNetwork incompleteness wording and the unique rate base | `t02c-20261218-042`, `t02d-20261218-015` |
| [14, split test](14-glossary.md#split-test) | One definition, a two-ad-group A/B test with a 90 percent confidence rate, plus two other-module lines | Rewritten to the two flows now in modules 06, 10 and 12: the Ads Manager toggle (two ad groups) and Experiment Manager (two campaigns, Alpha April 2026, Custom option), with the unresolved link between the Alpha flow and the Custom option kept | `sw2-20261218-001`, `sw2-20261218-002`, `sw2-20261218-003`, `sw2-20261218-006`, `official-827dab-1be529` (90% confidence rate, Split Testing page), `official-be2e95-16fc38` (both campaigns confirmed eligible) |
| [reference/limits](reference/limits.md), basic report default attribution window row | 32 days for basic reports without minis_id | Same value, now noted as stated only in the minis_id entry of the supported dimensions page | `t02d-20261218-024` |
| [reference/limits](reference/limits.md), Events API 1.0 app batch row | 1,000 events per /app/batch/ request | Same value, with the note that the page also words the batch length as greater than 1 and smaller than 1000, so it gives both | `t02-20261217-363`, `t02d-20261218-137` |

133 new facts in `t02d-20261218-001` to `-137` (-009, -010, -013 and -014 were dropped before any push because t02c facts -038, -039, -042 and -043 already say the same) (Native Growth and SKAN metric lists, the 180-day minis_id metric list, basic report dimensions, playable, DSA and Business Center dimensions, filters and per-dimension metrics, 24 GMV Max endpoint pages, and the Events API 1.0 bulk limit wording). Pages read in the built-in browser on 2026-12-18, docs only, nothing typed, not signed in: the rest of the Native Growth and SKAN lists in basic-reports-supported-metrics, basic-reports-supported-dimensions (re-read in full), 180-day attribution window metrics for minis_id, playable-ad-reports supported dimensions, filters and metrics for a dimension, DSA supported dimensions and filters, Business Center supported dimensions, filters and metrics for a dimension, report-app-events-in-bulk (the two limit sentences), and the GMV Max endpoint pages: campaign list, details, update, status, bid recommend, session create, update, list, get and delete, creative update, store list, shop usage check, identity, occupancy, posts, shop-level customized posts create, get and delete, product linkage, the older customized posts details page, exclusive authorization get and create. Parts not fully read: the update-a-gmv-max-campaign page (about 36,000 characters, first part and its range and size notes read), the tail of the campaign details response (video fields) and of the customized post list responses, and the end of the session details and posts responses. Still unread: the Rate to Custom event, ad impression and page event groups of the DSA metrics list, the dimension-grouping lists of the GMV Max metrics page for duration and LIVE levels, and the metrics-for-a-dimension pages for basic and audience reports.

The repeated "Events API 1.0 (the older pixel and app endpoints ...)" prefix noted in the T-02V check sits only inside existing lines of `facts.jsonl` (`t02-20261217-358` to `-364`), which are append-only; no module or reference file repeats it, so nothing was changed.

### 2026-12-18: task-index freshness

Internal check of the [task index](task-index.md) against the modules and pages merged since it was written (T-02 parts 2 to 4, T-05 to T-14 and the two consistency sweeps). All 72 entries were checked: every link and section anchor resolves, and every "not stated" or "no page" claim was read against the page it points to. No research fact was added; each fix below restates text already in the library.

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| Task index, intro | TikTok has no separate limits table or settings list yet | Points to the limits and settings pages (the limits page holds limits that recorded facts state with a number and may miss some); two new entries, 73 (limits) and 74 (settings), appended at the end of the Plan and Set up tables | [reference README](reference/README.md) |
| Task index, entry 40 | 01 §2.8 says review time and which edits trigger a new review are not stated | 01 §2.8 gives the typical review time and the kinds of edit that trigger a new review; 22 §2.9 holds the field-by-field table | 01 §2.8 |
| Task index, entry 43 | Step sizes quoted with line numbers from 04, 00 and 12 that no longer pointed at those figures | Quoted by section; adds the one statement of the step sizes now in 00 §2.5 and 12 §2.6 | 04 §2.8, 00 §2.5, 12 §2.6 |
| Task index, entry 60 | 06 §2.10 describes ad group tests; 10 §2.7 and 12 §2.8 say the Alpha supports only campaign-level split tests | Two flows: the Ads Manager toggle compares two ad groups, Experiment Manager (Alpha) compares two campaigns | 06 §2.10, 10 §2.7, 12 §2.8 |
| Task index, entries 19, 30, 32, 54 and 68 | Wording cited by line number (for example 03 line 488 for entry 30 and 13 line 1118 for entry 68, both stale) | Cited by section heading, so a later edit cannot move it | 00 §2.2, 25 §2.7, 03 §2.5, 06 §2.6, 09, 22 §2.10, 13 §2.9 |
| Task index, entry 32 | Negative keywords for Search Ads: the pages differ on level (ad group in 22 §2.4, account, campaign or ad group in 05 §2.8) | Both pages say account, campaign or ad group level; the disagreement is removed | 22 §2.4, 05 §2.8 |
| Task index, entry 9 | 04 §2.5 says the campaign budget should equal the ad group budgets | The statement is from an undated Smart+ playbook PDF quoted in 04 §2.5 | 04 §2.5 |
| Task index, entry 72 | The newest entry is August 2026 | Newest policy and product entry is August 2026; the developer changes table runs to upcoming 2027 dates; link added | 15 §2 |
| Task index, entries 52, 58, 63, 64 | No pointer to the reporting API pages or the maths pages added since | Pointers added to 10 §2.2, 24 §2.1, maths/attribution.md and maths/mmm-data.md | 10, 24, maths |
| Task index, entries 5, 9, 10, 17, 28, 41, 51 | No pointer to the maths pages or the limits page | Pointers added to the GMV Max and Smart+, auction and pacing, bid strategies and learning phase maths pages, and to two limits rows | maths, reference/limits.md |

### 2026-12-18: T-02 fact verification

The developer-page facts that had no second reader (`t02-20261217-241` to `-265`, `-266` to `-270`, `-303` to `-317`, `-328`, `-329`, `-344` to `-372`) and every other campaign, ad group and ad create-page fact were re-read against their pages in a browser (docs pages only, no account page, nothing typed). Two were imprecise and are corrected; the rest match their pages.

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| [Settings reference](reference/settings.md), creative type `creative_type` | Listed SHOP_PDP and SHOP_PLP as /ad/create/ request values | The request takes SHORT_VIDEO_LIVE, DIRECT_LIVE, PSA, CUSTOM_INSTANT_PAGE and AUTO_INVENTORY_INSTANT_PAGE; SHOP_PDP and SHOP_PLP appear in the response list | `t02-20261217-342` |
| Settings reference, brand safety and viewability post-bid partners | Listed UNSET as a value to send | The request takes DOUBLE_VERIFY, IAS, ZEFR (brand safety) and MOAT, DOUBLE_VERIFY, IAS, ZEFR (viewability); UNSET appears only in the response | `t02-20261217-340` |
| [Limits reference](reference/limits.md), SHOP_PLP product links | SHOP_PLP creative type in /ad/create/ | The 6 to 50 range is stated with the SHOP_PLP value in the /ad/create/ response list | `t02-20261217-342` |

### 2026-12-18: module consistency sweep

Contradictions between modules settled from the library's own facts; where two dated pages differ, both are stated with the advice when unsure marked [I].

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| [01, 2.8 and 5](01-system-model.md) | Ad review time and which edits trigger review "not stated" | Most ads reviewed within 24 hours, some longer; only edits to previously approved ads or ad groups trigger review; edit table pointed to 22 section 2.9 | Ad review FAQ, `official-117a32-*`, `official-52419f-*` |
| [12, step sizes](12-playbooks.md); [00, how much to change](00-foundations.md) | 12 had no bid-change figures and a generic 20% after 3 days in 00; search budget 5 times the bid only | 12 carries the bid-change figures of the module 00 statement; 00 dates the 20% (2022 blog, February 2025 Gross Revenue page) beside the 2026 40/30/50 figures; search budget 5 times (health module) against 20 times (setup and auction pages) both stated | `official-1b58f0-*`, `official-52f41d-5612ff`, `official-cc4c8d-3df5ec`, `official-67878b-*`, `official-86ef70-4cb5c7` |
| [03, Recommended Creatives](03-campaign-structure.md); [06, Labelling AI content](06-creative.md) | "Where required" against "mandatory" for the AI label | Scopes split: TikTok-generated creatives (03) against advertiser-supplied AI content (06); 06 adds that the AI disclaimer toggle applies when the page's conditions are all met and Spark Ads are excluded; the mandatory side was re-read on the About ad disclaimers page (September 2025) | `sweep-20261218-003`, `official-2cb002-d2c37c`, `-ad0fda`, `official-021e4a-e8f8e5` |
| [09, 2.6 and 2.7](09-app.md); [22, 2.10](22-placements-brand-safety.md) | iOS dedicated limit 15 campaigns and 5 ad groups against 30 total and 15 TikTok placement; no-edit period 7 days against 72 hours | Both stated with page dates (August and September 2026); plan on 15 and 5, wait 7 days when unsure | `sweep-20261218-001`, `-002` |
| [13, 2.2](13-policy-privacy.md) | Three ad-level appeal routes only | Account suspension route (Submit Appeal, June 2026) and the older ticket route (April 2025) stated; no One Click Appeals while suspended | `official-14eda2-*`, `official-aa8700-e906f7`, `official-9b89f9-24279f` |
| [25, 2.4](25-admin-billing.md); [13, credits](13-policy-privacy.md) | Credit activation by expiry date against within 14 days | Both stated; activate within 14 days and never after the expiry [I] | `official-d304d4-e7b469`, `official-08bb5f-30f2f5` |
| [04, 2.5](04-bidding-budget.md) | CBO budget "should equal" the ad group total | Playbook PDF and CBO page stated; the Copy a campaign page is limited to duplication; no page gives a general per-ad-group rule, so set the campaign budget when unsure [I] | `official-7d033c-f024b9`, `official-b9292f-22e525`, `official-19dc22-c02834` |
| [03, Smart+ Catalog Ads](03-campaign-structure.md) | Catalog Ads availability sentence (the reviewer's sentence was not identified; this is the nearest one) | Wording now follows the About Catalog Ads page (October 2026): Sales objective with Website and App sales destinations, Traffic in upgraded Smart+, and Smart+ campaigns; the Catalog Sales sunset note points to module 04 | `sweep-20261218-004` |
| [22, 2.4](22-placements-brand-safety.md) | Negative keywords "ad group level" only | Account, campaign or ad group level, with the limits | `official-0bd7a3-*` |
| [04, 2.6](04-bidding-budget.md) | Smart+ "optional manual controls over placements" | Per-type Smart+ pages say placements are not selectable; both stated | `official-68a808-02e7ac`, `official-432985-47908a`, `official-aed8dc-3b3dc8` |
| [00, 2.2 and 5](00-foundations.md); [25, 2.8](25-admin-billing.md) | Verification required at a threshold only; review 2 business days only | Also asked at ad account creation (IP policy page, April 2026); review up to 2 business days or 1 to 5 business days, both stated | `sweep-20261218-005`, `official-1b1775-fd9d1a`, `official-6d91e7-1691d3` |
| [12, section 5](12-playbooks.md); [00, section 5](00-foundations.md); [15, section 6](15-sources-changelog.md) | Unknowns that other modules answer (catalog match rate target, app VBO event counts, SKAN campaign count, review time, Shop linking, 50-conversion rule) | Rewritten as answered, with the facts and a pointer; duplicate and misplaced bullets merged | existing facts, `sweep-20261218-001` |
| [23, section 5](23-creators-branded-content.md) | Two garbled bullets; Quick Effect placement and eligibility "not found" | Bullets rewritten; Quick Effect countries and campaign types completed | `official-805fab-8afc6d`, `official-b60f19-*`, `official-2efddb-*` |
| [07](07-catalog-commerce.md), [09](09-app.md), [22](22-placements-brand-safety.md), [14](14-glossary.md), [README](README.md) | Near-repeated sentences; two Smart+ glossary entries; README glossary row; sources-line claim | Repeats replaced by pointers; glossary merged; README row and claim corrected | none (wording only) |

### 2026-12-18: consistency sweep part 2

Leftovers of the first consistency sweep. Where two dated pages describe different setup flows, both are stated with their dates.

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| [10, 2.5](10-measurement.md) | The SAN sentence ("improves conversion recognition and reporting without changing the MMP's final attribution logic") stated twice | Fuller copy kept in "Using an MMP with TikTok" step 5 (its Sources line already had F250 and F251); the later bullet is a pointer | none (wording only) |
| [10, 2.7](10-measurement.md); [06, 2.10](06-creative.md); [12, 2.8](12-playbooks.md) | Split test described as "campaign level" in 10 and 12, "two ad groups" with the toggle at campaign creation in 06 | Each says which flow it describes: Ads Manager toggle at campaign creation compares two ad groups (Create a Split Test page, January 2026), Custom is campaign level (Split Testing page, January 2026), Experiment manager Alpha tests two campaigns by uploaded Campaign IDs (April 2026); Custom setup starts in the campaign list and its tests show in Experiment Manager (January 2026); the pages do not say whether the Alpha flow is the Custom option; 06 names the 60-day maximum page (best practices, November 2026) and that the Create page states none | `sw2-20261218-001` to `-003`, `-006`, `-007` |
| [03, 2.3](03-campaign-structure.md) | "Only Manual campaigns can turn on a catalog" beside "turn on Use catalog" for Smart+ Catalog Ads | Both pages stated with dates (April 2025 Manual only; March 2026 Smart+ step); check your own setup when unsure [I] | `sw2-20261218-004`, `-005` |

### 2026-12-18: settings reference gaps (T-05 part 2)

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| [Settings reference](reference/settings.md), carriers, OS versions, device models, ISPs | Choice lists not read | Carriers and ISPs are returned per country or location; OS versions and device models are returned by their own endpoints; none of the four is printed as a fixed list on the pages. The endpoints, their values and flags are recorded, and the minimum Android (4.0 to 13.0) and iOS (8.0 to 16.4) version values are listed | `t05b-20261218-001` to `-006`, `-028`, `-029` |
| Settings reference, Upgraded Smart+ campaign, ad group and ad | Rows thin, defaults Not stated | Create-page fields and defaults added, for example CBO default true, targeting mode default AUTOMATIC, comment, share and download toggles default false | `t05b-20261218-016` to `-027`, `-031` to `-055`, `-073` to `-080` |
| Settings reference, pixel setup | Pixel setup choices not read | Pixel create and update defaults added: first-party cookies and expanded data sharing true, manual advanced matching true, automatic advanced matching false | `t05b-20261218-062` to `-067`, `-072` |
| Settings reference, inventory filter | Default tier not stated | Still not stated on the Brand Safety Hub pages; the older ad group create page defaults to NO_BRAND_SAFETY (already recorded) | `t05b-20261218-056` to `-061` |
### 2026-12-18: developer report pages (T-02 part 3)

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| [24, 2.1](24-reporting-brand-measurement.md) CTR bullet; 24, section 5, first bullet | No platform page found lists the exact formula for CPM, CPC or CTR; CTR given as clicks over impressions by inference | The developer reporting pages describe all three in words: ctr is destination clicks out of impressions, cpc is cost per destination click, cpm is cost per 1,000 impressions. No Ads Manager formula page found, so the worked formulas stay [I] | `t02c-20261218-099` |
| 24, section 5, latency bullet | "No single latency rule exists on the pages found" (T-1, 24 to 48 hours, about 8 hours) | The developer page Data latency for reports (read 2026-12-18) now gives a table: usually 30 minutes for most basic, audience, Business Center and GMV max ads report data, 16 hours for UV metrics, voucher and cash spend, playable and DSA reports, 24 hours for audience reports with behavior_id or purchase_intention, 48 hours for Business Center tax spend, up to 24 hours for /gmv_max/report/get/. Other developer pages give different hours (audience 10 to 12, GMV Max cost up to 11, Business Center cash and voucher 48 after day end); no page reconciles them, so no single rule across tools | `t02c-20261218-124` to `-133` |
| 24, 2.3, Reach in breakdowns | Reach figures are estimates; sums across ad groups do not match | Added: in the reporting API reach, frequency and cost per 1,000 reached come only from audience reports with an age, gender, country, province or language grouping, and Business Center reports call reach an estimate | `t02c-20261218-097`, `t02c-20261218-121` |
| 24, 2.10, Gross revenue versus GMV | Only that Seller Center may leave out some platform discounts from GMV | Added the developer definitions: GMV Max gross revenue is the amount paid plus all TikTok Shop platform subsidies; Product GMV Max ROI is paid and organic sales over total ad cost, excluding LIVE; the basic report Shop gross revenue says "less any sales taxes", which the GMV Max pages do not say; creative-level ROI mixes organic and paid sales | `t02c-20261218-062`, `t02c-20261218-065`, `t02c-20261218-031` |
| 24, 2.1, new block "Reports in the developer reporting API" | No section on the API report types | New block: basic report metric groups and rate bases, audience reports (not real-time, no lifetime in v1.3), playable, DSA and Business Center limits, Shop-created GMV Max ads left out of four report types, GMV Max report date ranges and time zones, current-shop versus all-shops LIVE figures, the reversed LIVE cost-per-view wording | `t02c-20261218-088`, `t02c-20261218-050`, `t02c-20261218-081` |
| [10, 2.3](10-measurement.md) What it is; section 5, six-second bullet | EVTA is credited after at least 6 seconds (or the full video if shorter); wording differs on two pages | A third variant: the reporting API's engaged_view metric counts at least 6 seconds, a full play of a shorter video, or at least 1 engagement within the first 6 seconds; the page does not say this metric triggers EVTA, so the EVTA rule is unchanged | `t02c-20261218-100` |
| 10, 2.2, new block "Counting times and windows in the reporting API" | No statement on how the API counts conversions or which windows it uses | Added: impression-time versus conversion-time counts, 32-day default window (180 days with minis_id), vta_, cta_ and evta_ fields and the EVTA dimension limit, on-site purchase windows in hours of click, app day 0, 2 and 6 windows, DSA total counts by billing time | `t02c-20261218-034`, `t02c-20261218-037`, `t02c-20261218-016` |
| 10, 2.6, SKAN conversions bullets | SKAN delay and modelling stated from help pages | Added from the developer pages: SKAN metrics exist only for SKAN Dedicated Campaigns and show 0 elsewhere, no hourly data, click-time SKAN rates use modeled event times, one metric counts installs withheld for Apple's privacy threshold, Business Center counts SKAN events by return time through the SKAdNetwork API | `t02c-20261218-040`, `t02c-20261218-042`, `t02c-20261218-122` |

133 new facts, `t02c-20261218-001` to `-133` (basic report metrics, the GMV Max report endpoint and its metrics page, audience, playable, DSA and Business Center reports, and the Data latency for reports page). Pages read in a browser on 2026-12-18, docs only, nothing typed, no account page: basic-reports-supported-metrics (App metrics to the end, apart from the parts listed below), run-a-gmv-max-campaign-report, metrics-in-gmv-max-campaign-reports (the dimension-grouping lists for the LIVE and duration levels were not captured), supported-filters (audience), audience-reports and its supported dimensions and metrics, playable-ad-reports and its metrics, dsa-reports and its metrics (about 80 percent), business-center-reports and its metrics, and data-latency-for-reports. Not read: the Native Growth list after day 13 ROAS and the middle of the SKAN app metrics list on the basic metrics page; the DSA metrics from the Rate group to the end; the supported dimensions, filters and lifetime pages for playable, DSA and Business Center reports; the audience lifetime page; the GMV Max endpoint pages other than the report page and its metrics page.

### 2026-12-18: data for media mix models (T-14)

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| [24, 2.7](24-reporting-brand-measurement.md) | The help pages did not describe the model and described only an MMM partner pulling the data | The Help Center pages (August 2025) define MMM in a sentence and say both the MMM API and Ads Manager are open to all advertisers and partners with Ads Manager access, so an advertiser can pull the data too | `official-51ce42-293cd8`, `-395033`, `-bde8f7`, `t14-20261218-012` |
| [24, 2.7 and 5](24-reporting-brand-measurement.md) | The pages found did not list the columns, file format or processing time | True of the Help Center pages; the developer documentation gives the format (compressed CSV, link valid for seven days), the API processing time (up to 24 hours) and links a view-only schema sheet on a ByteDance Lark host (last modified 26 February 2025) with a 46-column header row and possible values; no definition of each column and no Ads Manager processing time were found | `t14-20261218-053`, `-055`, `-062`, `-064`, `-065`, `-066` |
| [24, 2.7](24-reporting-brand-measurement.md) | No history, contents, earned-data or partner statements | Added at the end of 2.7: three routes (API, Ads Manager, Partner Center in a one-pager), impressions and spend at campaign and US-only DMA levels, paid data for 4 years and earned data since 1 July 2023 (blog: "up to four years"; API: start no earlier than four years ago), earned meaning non-paid impressions and video views from Brand Mission and Brand Effect (one-pager adds Hashtag Challenge), named partners | `official-51ce42-293cd8`, `-84544c`, `-7a3d35`, `-aa6eef`, `t14-20261218-008`, `-017`, `-022`, `-033`, `-035`, `-057` |
| [10, 2.1](10-measurement.md) | Media mix modeling not mentioned except the survey multiplier | A short section placing MMM beside attribution and lift tests, with the Help Center history figures and the blog's first-step advice (Assisted Conversions), pointing to 24 section 2.7 and the new maths page | `official-51ce42-7a3d35`, `t14-20261218-005`, `-024` |

### 2026-12-18: attribution and modelled conversions (T-11)

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| [10, 2.2 and 5](10-measurement.md) | MMP view-through window 48 hours on one page and 24 hours on another, undated | Dated: the 48-hour page (reporting discrepancies) is April 2025, the 24-hour page (view-through attribution) February 2025; neither says it replaces the other | `t11-20261218-014` |
| [10, 2.3 and 5](10-measurement.md) | "One help page" says more than six seconds | The Self-Attributing Network page (April 2025) says more than six seconds; the EVTA page (November 2026) says at least 6 seconds, the newer and more specific wording | `t11-20261218-007`, `-008` |
| [10, 2.7 and 5](10-measurement.md) | "June 2" with no year on the Performance Comparison page | Page last updated November 2026; it still gives no year, so the year is not settled | `t11-20261218-005`, `-006` |
| [10, 2.5](10-measurement.md); [24, 2.1](24-reporting-brand-measurement.md) | Modeled conversions mentioned once, without scope | Web modeled conversions (February 2025): campaigns optimized for website events, only when confidence is high, validated against ground truth datasets, no number, threshold, label or opt-out stated; Google Analytics causes added from the conversion-discrepancies page (April 2025) | `t11-20261218-001` to `-004`, `-009` to `-011`, `-015` to `-020` |
| [10, 2.6](10-measurement.md) | SKAN postback timing only | SKAN conversions modeled at ad group and ad level from first-party signals, delayed by up to 72 hours; AdAttributionKit not mentioned on the pages read | `t11-20261218-021` to `-023` |
| [maths/attribution](maths/attribution.md) | not in the library | New page: credit rules, windows, dating and time zones, MMP and Google Analytics differences, deduplication cases, modelled conversions, a toy bridge with refunds, one TikTok-affiliated paper on cannibalization-corrected attribution reported as its own test, GMV Max and Smart+ leftovers | `t11-20261218-001` to `-036` |

TikTok Help Center pages read by web fetch on 2026-12-18: About Web Modeled Conversions, Performance Comparison, Engaged View-Through Attribution, View-through Attribution, reporting discrepancies with MMPs, conversion discrepancies, the Self-Attributing Network page and its best-practices page, Assisted Conversions, Connect Google Analytics, iOS 14 or later dedicated campaigns, SKAN 4.0 and TikTok. Smart+ Web, Smart+ App and updates-to-Smart+ pages re-read in full for the attribution leftovers. Paper: arXiv 2606.26690 (ADKDD 2026). Not readable or not found: a TikTok page on AdAttributionKit.

### 2026-12-18: GMV Max and Smart+ return figures, protection programmes and dates (T-09)

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| [07, 2.8](07-catalog-commerce.md) | Gross Revenue (Shop) removes platform product discounts | Two wordings, unreconciled: the gross revenue page (Aug 2025) and the Product GMV Max reporting page (Nov 2026) add platform discounts back; the shop ads reporting page (Aug 2025) and the Maximize Net Sales page (Nov 2026) word it as removed; Seller Center GMV is the customer payment. Corrected in the review round of 2026-12-18 (first version had only the added-back reading) | `t09-20261218-007`, `-009`, `-037`, `-038`; earlier `official-fcf954-5af702` |
| [07, 2.9, 3 and 5](07-catalog-commerce.md); [03, 2.4 and 5](03-campaign-structure.md); [12, 3](12-playbooks.md) | "No help page describes ROI protection"; "ROI protection formula text is still ambiguous"; "not defined on the pages found" | The ROI protection page (December 2026) states the formula, threshold, eligibility, voiding edits, the coverage start (25 February 2026) and a worked example (daily target 7.5, credit 15.56) | `t09-20261218-001` to `-005` |
| [07, 2.9 and 2.10](07-catalog-commerce.md); [04, 2.7](04-bidding-budget.md) | ROI, LIVE ROI and attribution described without the reporting-page definitions | ROI = gross revenue divided by cost, paid and organic orders; LIVE ROI = total liveroom GMV divided by ad spend; Product GMV Max attribution examples; refunds not stated | `t09-20261218-007`, `-008`, `-012`, `-013`, `-014`, `-016` |
| [03, 5](03-campaign-structure.md) | No page describes converting a campaign to Smart+ | The duplicating-into-Smart+ page (October 2026) does: Sales and app upgraded by default, lead gets a choice, select customers, original campaign not said | `t09-20261218-036` |
| [00, 2.7 and 5](00-foundations.md) | At least 5 conversions per day for Smart+ Bid Protection; day rules left as an open question | 5 (Sales, app installs and retargeting), 2 (lead), 50 active conversions (IAA tROAS); the day rules differ across programmes and no count is stated on the Sales, lead and app pages | `t09-20261218-025` to `-030` |
| [14 glossary](14-glossary.md) | Bid protection "first three days"; ROI as GMV divided by cost | Period differs by page; ROI uses gross revenue; daily ROI protection added | `t09-20261218-009`, `-032` |
| [15, 2027 dates](15-sources-changelog.md) | Three developer dates in the library | Re-read in a browser on 2026-12-18: 1 January, 15 January and 28 February 2027 unchanged | `t09-20261218-024` |
| [maths/gmv-max-smart-plus](maths/gmv-max-smart-plus.md) | not in the library | New page: inputs, aims, limits and return figures of Product GMV Max, LIVE GMV Max and the Smart+ family; ROI target model on toy auctions; TikTok's ROI protection, Growth autopilot and bid protection examples recomputed; day rules compared | `t09-20261218-001` to `-038` |

TikTok Help Center pages read by web fetch on 2026-12-18: ROI protection for GMV Max, Growth autopilot compensation rules, Product GMV Max reporting, Product GMV Max, GMV Max attribution, LIVE GMV Max, differences between LIVE Shopping Ads and LIVE GMV Max, Maximize Net Sales, gross revenue for TikTok Shop ads, view Shop ads reporting (re-read in the review round), Max delivery best practices, best practices for Product GMV Max, ROI recommendation, Smart+ Bid Protection (general, Sales, lead, app installs), Smart Bid Protection for IAA tROAS, Safe Budget Boost, Upgraded Smart+, Smart+ Web, Smart+ App, duplicating into Smart+ (Upgraded Smart+, ROI protection, Net Sales and shop ads reporting re-read in the review round; the Upgraded Smart+ fetch was truncated before its footer, and its bid wording is recorded as listed, not as an only-option). Developer pages read in a browser on 2026-12-18 (docs pages only, no account page, nothing typed): breaking changes and deprecation timeline, Create GMV Max Campaigns.

### 2026-12-18: bid strategy names, Bid Cap, minimum-ROAS rule and bid-change figures (T-08)

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| [04, 2.1](04-bidding-budget.md) strategy table and note; [01, 2.2](01-system-model.md); 01 section 5 | Maximum Delivery, Maximum Results, Lowest Cost and Highest Volume listed as one family or "not stated whether separate"; Target Cost per Result called the CBO name of Cost Cap | Maximum Delivery and Maximum Results read as one no-bid setting under an older and a newer name (developer enum maps NO_BID to Maximum Delivery; the strategies page of September 2026 and a Search page of August 2026 carry both names); Target Cost per Result is the newer name on pages of August and September 2026 for ad group and CBO alike; Lowest Cost and Highest Volume still undefined; no page says "renamed" [I] | `t08-20261218-001`, `t08-20261218-002`, `t08-20261218-004`, `t08-20261218-007`, `t08-20261218-006` |
| [04, 2.1 and 2.2](04-bidding-budget.md), [01, 2.2](01-system-model.md), [21, 2.3](21-traffic-engagement.md) | Bid Cap never appeared in 01 and 04; 21 gave it as a current strategy without a date | Bid Cap is in the glossary (November 2025) and the app promotion objective page (July 2025, Click goal); the 2026 strategy pages read do not name it and it is not a `bid_type` value; no page says it was removed, no 2026 page read covers the Click goal of app install, and Ads Manager was not read | `t08-20261218-002`, `t08-20261218-003`, `t08-20261218-001`, `t08-20261218-007`, `t08-20261218-004` |
| [00, 2.6](00-foundations.md); [04, 2.3](04-bidding-budget.md) | 00 gave "about 80%" of the last 7 days' ROAS for the minimum ROAS bid without a date; 04 gave no rule | 80% is from one blog page published on 26 June 2022; Help Center pages (February 2025) say the actual ROAS of the past 7 days and give no percentage; both modules now say so | `t08-20261218-011`, `official-a396f9-653b53`, `t08-20261218-010`, `t08-20261218-012`, `official-f1a839-1fe711` |
| 00 section 2.6; 01 section 2.2; 04 section 2.2 | Bid-change figures (10% in learning for app event optimization, 15% every 2 days for Smart+ Web, 50% never to exceed, the "at least 20%" Target Cost per Result step, the VBO 50% and "another 20 conversions or one day" row) stated in some modules and not others | One statement of the set, with each figure's campaign type and page date, in 00, 01 and 04; the pages do not reconcile them and the smaller figure is the advice when unsure [I] | `official-1b58f0-827577`, `official-1b58f0-8d5edd`, `official-52f41d-5612ff`, `t08-20261218-012`, `t06-20261217-11`, `t08-20261218-010`, `t08-20261218-016` |
| [04, 2.5](04-bidding-budget.md) CBO objectives; [01, 2.2](01-system-model.md) | Catalog Sales listed as a supported objective with no note | The copy a campaign page (November 2025) lists catalog sales among "sunset" objectives in a sentence that also names app install and conversion, which other pages keep as current; the catalog ads page (October 2026) runs Catalog Ads under the Sales objective; the CBO page (August 2026) and the strategies page (September 2026, Maximum Results only) still list it; no sunset date on any page read | `t08-20261218-017` |
| [08, 2.7](08-leads.md); [09](09-app.md) bid changes; [21, 2.3](21-traffic-engagement.md) | Cost Cap given without noting the newer name; AEO bid limits given without date or other campaign types; Bid Cap given without date | Cross-references and dates added | `t08-20261218-002`, `official-1b58f0-827577`, `official-1b58f0-8d5edd`, `official-52f41d-5612ff` |
| [maths/bid-strategies](maths/bid-strategies.md) | not in the library | New page: each strategy as an optimisation problem with objective, constraint and trade-off, run on eight toy auctions; names by page and date; Bid Cap verdict; bid-change arithmetic; TikTok's bid-protection examples recomputed; textbook facts keep `m05-20261215-23` to `-27`, `-31`, `-32` | `t08-20261218-001` to `-019` |

TikTok Help Center pages read by web fetch on 2026-12-18: Available bidding strategies, the Ads Manager glossary, the new app promotion objective page, About Stabilized CPA Delivery, the Search campaign Maximum Delivery page, the bidding interface page, best practices for bidding strategies, App event optimization bid strategies, Smart+ Web best practices, web VBO tips, VBO bidding strategies compared, Gross Revenue best practices, avoid suspicious behaviors, Hybrid Bidding tips, copy a campaign, campaign budget optimization, catalog ads and the 2022 blog page. Developer pages read in a browser on 2026-12-18 (docs pages only, no account page, nothing typed): the enumerations appendix and the ad group reference.

### 2026-12-18: learning-phase thresholds and budget steps (T-07)

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| [04, 2.8](04-bidding-budget.md), thresholds table, worked week, evidence rows | 50 conversions called practitioner-only; official figures given as 25 to 40; "Learning Limited" given as a definition | Seven TikTok pages state about 50 conversions in 7 days for general conversion campaigns; "Learning Limited" is not on any TikTok page read, among the pages read (the About Learning Phase page, June 2026, names no such status) [I] | `official-90832a-f4db2d`, `official-76ff3d-3883b6`, `official-ce4cb4-1f6eb2`, `official-1afe34-563361`, `official-16d838-497041`, `t07-20261218-002` |
| 00, 2.5 and 2.6; 01, 2.6; 04, 2.8; 12, 2.6 | Thresholds listed differently in each module; 10 conversions called the minimum to exit learning | One statement of the thresholds by context in each: 50 (general), 50 or 20 (CBO), over 20 (Search Ads), about 25 (volatility; short flights), about 40 per TikTok Shop (LIVE shopping, with 40 times CPA), 10 as a budget remark only | `t07-20261218-001`, `-003`, `-004`; `official-b80c45-33e53f`, `-0f3c84`; `official-5fb7bc-5119c6` |
| 00, 2.5 (open question and PPC Land row) | "One source says two TikTok pages disagree" | The Learning Phase page gives 25 results or 7 days (volatility); the 50 is on other pages; they count different things | `t07-20261218-001`, `-002` |
| 01, 2.6; 04, 2.8; 12, 2.6 | 20%, 30%, 40% and 50% budget figures listed without saying how they relate | One statement: 40% in learning and 30% after (About Budget, July 2026); within 50% after (Budget best practices, August 2026); "at least 20% at a time" for Maximum Results is a minimum step, not a cap (T-06 had logged it as a conflict); unreconciled pairs stated; smaller figure when unsure | `official-ae127f-81b20f`, `-273c58`; `t07-20261218-005`, `-006`, `-007`; `t06-20261217-08` |
| 12, section 5 | The 40-conversions threshold "has no stated scope beyond live shopping budgets" | Stated: LIVE shopping ads, per TikTok Shop, with a campaign budget of 40 times the historical average CPA; not the 40% budget step | `official-b80c45-33e53f`, `-0f3c84` |
| [maths/learning-phase-stats](maths/learning-phase-stats.md) | not in the library | New page: what a count of 10, 20, 25, 40 and 50 results buys, a budget turned into an expected count, restart as bias against noise; textbook facts keep `m04-20261215-07` to `-17`, `-20`, `-21` | `t07-20261218-001` to `-007` |

TikTok Help Center pages read by web fetch on 2026-12-18: About Learning Phase, About Budget, Budget best practices, About campaign budget optimization, the LIVE shopping ads budget page, the promotion campaign settings page, the troubleshooting page for auction ad delivery and the best practices for bidding strategies page. No developer page was opened in a browser.

### 2026-12-17: auction inputs, dynamic daily budget and spent budgets (T-06)

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| [01, 2.1](01-system-model.md#21-how-the-tiktok-auction-works), "What decides the outcome" and section 5 | No page states how a bid, predictions and ad quality enter the ranking | The glossary names the inputs (the ad's bid, quality and the context of the user's view) and the bidding page says the auction ranks on bid price and the relevance an ad might have to people [M]. Still not stated: how they combine, what quality is made of, what the winner pays | `t06-20261217-01`, `-02`, `-03`, `-05` |
| 01, section 5 | Three items listed as not known: campaign budget at least 10% of its ad groups' total; Reach & Frequency cannot be paused; Target cost per result "slightly above or below" the target | Taken out: each is a stated [M] fact already written in 2.4, 2.7 and 2.2 (the two Reach & Frequency pause statements and the two campaign-budget statements are shown there as unreconciled) | `official-67878b-a0b21e`, `official-913f33-c9ce71`, `official-125d14-95a9ab` |
| 01, section 5, proportional hours | Not stated beyond Max Delivery on Product GMV Max | Stays: the LIVE GMV Max Max Delivery page, read 2026-12-17, gives a daily time window and no proportional rule | `official-e0ab7b-1b5481` |
| 01, 2.4, new sub-section; 04, 2.5, new sub-section | Dynamic daily budget and the pace setting not explained | Average over a week, 125% day cap, 7 times weekly cap, Sunday to Saturday week, 50 USD example, smooth and fast pace (ignored with CBO) [M] | `t02-20261217-101`, `-212`, `-226`; `official-fea034-*` |
| [maths/auction-pacing](maths/auction-pacing.md) | not in the library | New page with six script-checked examples; textbook theory (Varian 2007; Balseiro, Lu and Mirrokni 2023) kept apart from TikTok's statements | `t06-20261217-01` to `-14`; theory facts keep `g03-20261217-20` to `-22`, `-24`, `-25` |

TikTok pages read by web fetch on 2026-12-17: the Ads Manager glossary, the bidding methods page, the best practices for bidding strategies page, the scaling page and the LIVE Max Delivery page. No developer page was opened in a browser.

### 2026-12-17: Pixel and Events API in depth, deduplication window corrected (T-10)

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| [02, 2.7](02-signals.md#27-deduplication-and-event-match-quality), timing table and the line under it | A Pixel and Events API pair is deduplicated "after 5 minutes and within 48 hours"; the first 5 minutes are not described | Two pages, two wordings. Help Center: merged or deduplicated later than 5 minutes and within 48 hours, nothing said about the first 5 minutes. Developer page: the first event is kept, later ones within 48 hours are discarded, one within 5 minutes is merged into the first; cookie-based deduplication is a separate 5-minute window [M]. Caveat: the Help Center page's embedded data holds a second version that says the same as the developer page, so the gap may be one of page versions. Also written down: the key (event source ID) and event_id marked recommended on one page, required on others |  `t02-20261217-072` to `-076`; `t10-20261217-040` to `-042` |
| 02, section 5 and check-yourself answer 4 | The 5-minute case is not described | Described by the developer page; the answer now says 48 hours, with the 5-minute merge | the same facts |
| [12, section 5](12-playbooks.md#5-what-is-not-known) and the deduplication paragraph | The field that links browser and server copies is not described | The `event_id` (with event name and event source ID); first copy kept | `t02-20261217-070`, `-072`, `-073` |
| 02, 2.7 normalization, event match quality, section 5; glossary "event match quality" | No page gives the normalization steps or defines an event match quality score | Developer documentation gives the email and phone recipes; the Events Manager help page defines the EMQ Score as a weighted average of match key coverage, with no scale | `t10-20261217-008`, `-009`, `-043` |
| 02, new sub-sections | not in the module | 2.6: Events API 2.0 request fields, supported events, responses and errors, from Events API 1.0 to 2.0. 2.7: matching keys, ttclid, _ttp and external ID in practice, how deduplication decides, what lowers match quality. 2.8: limited data use. Pages disagree on the `ad` object scope and on CRM event names; both views are written | `t02-20261217-020` to `-081`; `t10-20261217-001` to `-051` |

Developer pages read in a browser on 2026-12-17 for this card: the web setup guide, the ttclid, _ttp and external ID guides, the limited data use guide and the web verification guide. Not read: the Events API 2.0 app setup guide and Authentication page. The Help Center pages were read by web fetch; its event match quality article was not found.

### 2026-12-17: the three 2027 API changes read from the breaking-changes page (T-03, part 2)

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 2 and 5, row 2027-01-01 | The change was stated from the page as read on 2026-12-06 | The same change, restated from the page read on 2026-12-17: five endpoints (/campaign/create/, /campaign/copy/task/create/, /adgroup/create/, /ad/create/, /ad/aco/create/) stop creating or copying non-Search Legacy Manual Flow campaigns for the Sales, App Promotion and Lead Generation objectives, or creating ad groups or ads under them; requests return an error; the page names the Upgraded Smart+ endpoints as the replacement and gives no end date for Ads Manager [I] | [breaking-changes page](https://business-api.tiktok.com/portal/docs/breaking-changes-and-deprecation-timeline/v1.3), read 2026-12-17; facts `t02-20261217-001` to `-006` |
| 2 and 5, new rows | GMV Max change of 15 January 2027 not recorded | Added: campaign-level customized posts end for GMV Max, and the replacement is shop-level customized posts [M] | the same page; facts `t02-20261217-007` to `-010` |
| 2 and 5, new rows | GMV Max change of 28 February 2027 not recorded | Added: /campaign/status/update/ stops handling GMV Max campaigns; use /campaign/gmv_max/status/update/ [M] | the same page; facts `t02-20261217-011` and `-012` |
| 6, open questions | A "Dated changes not yet recorded here" item said the two GMV Max dates were not in the library | Removed: both are recorded | the same page |

### 2026-12-17: catch-all blocks folded into their topics (T-15)

Modules 04, 06, 07, 13, 21 and 25 had blocks appended late: a catch-all sub-section (in 13, an unnumbered block) held rules that belong with other sections, and in 25 sections 2.9 and 2.10 sat inside section 5 (What is not known), after 2.11. Each sub-section below moved to the section it belongs with. No sentence, number or tag changed; only headings did, where shown. No section number changed. Where a section has one closing Sources line for all its sub-sections, the moved sub-section follows that line, so no Sources line was split from what it covers. The headings 04 2.11, 06 2.12, 07 2.13, 13 "Supplementary rules and details" and 21 2.11 no longer exist; their lead-in paragraphs, which only described the block, were removed with them. The six links into these modules from this module use the anchor #5-what-is-not-known, which is unchanged. One pointer in module 17 (04, 2.5 and 2.11) now reads 04, 2.5; see that module's own changelog.

| Where | Earlier place | Now | Source |
|---|---|---|---|
| 04: Why a budget may not be spent: the account balance | 2.11 Supplementary rules that affect budget and delivery | Section 2.5, after "Common mistakes" | none: moved, text unchanged |
| 04: Protection and compensation programs need an uninterrupted campaign | 2.11 Supplementary rules that affect budget and delivery | Section 2.7, after "Common mistakes" | none: moved, text unchanged |
| 04: Requirements before some goal types work | 2.11 Supplementary rules that affect budget and delivery | Section 2.4, after "Common mistakes" | none: moved, text unchanged |
| 04: Smart+ outperforming criterion | 2.11 Supplementary rules that affect budget and delivery | Section 2.2, after "Common mistakes" | none: moved, text unchanged |
| 04: Copying and editing campaigns when scaling in bulk | 2.11 Supplementary rules that affect budget and delivery | Section 2.5, after "Why a budget may not be spent: the account balance" | none: moved, text unchanged |
| 06: Managing comments on ads | 2.12 Further details from the platform's pages | Section 2.4, after "Managing comments on ads"; heading now "Managing comments on ads: actions in Ads Manager" | none: moved, text unchanged |
| 06: Disclaimers: link title limit | 2.12 Further details from the platform's pages | Section 2.6, after "Translate and dub" | none: moved, text unchanged |
| 06: Spark Ads: caption is locked | 2.12 Further details from the platform's pages | Section 2.3, after "Common errors and fixes" | none: moved, text unchanged |
| 06: Symphony Creative Studio: content limits and tips | 2.12 Further details from the platform's pages | Section 2.5, after "Symphony Agent" | none: moved, text unchanged |
| 06: BytePlus tokens and Dreamina Seedance | 2.12 Further details from the platform's pages | Section 2.6, after "Disclaimers: link title limit" | none: moved, text unchanged |
| 06: Dedicated iOS 14.5+ campaigns | 2.12 Further details from the platform's pages | Section 2.10, after "How to read results" | none: moved, text unchanged |
| 06: Smart Multi Ad Text preview | 2.12 Further details from the platform's pages | Section 2.7, after "Smart Multi Ad Text (Search campaigns)" | none: moved, text unchanged |
| 06: Instant Pages speed | 2.12 Further details from the platform's pages | Section 2.8, after "Instant Pages" | none: moved, text unchanged |
| 06: Case-study details not placed elsewhere | 2.12 Further details from the platform's pages | Section 2.11, after "Lead generation cases"; heading now "Other case-study details" | none: moved, text unchanged |
| 07: Extending 2.2: general product fields and event parameters | 2.13 Supplementary field rules, limits and account details | Section 2.2, after "Common mistakes"; heading now "General product fields and event parameters: exact rules" | none: moved, text unchanged |
| 07: Extending 2.2: GTIN | 2.13 Supplementary field rules, limits and account details | Section 2.2, after "General product fields and event parameters: exact rules"; heading now "GTIN" | none: moved, text unchanged |
| 07: Extending 2.2 and 2.4: event parameters and the content_id spelling | 2.13 Supplementary field rules, limits and account details | Section 2.4, after "Common mistakes"; heading now "Event parameters and the content_id spelling" | none: moved, text unchanged |
| 07: Extending 2.4: purchase counting in reports | 2.13 Supplementary field rules, limits and account details | Section 2.4, after "Event parameters and the content_id spelling"; heading now "Purchase counting in reports" | none: moved, text unchanged |
| 07: Extending 2.5: Travel catalogs (flights, hotels, destinations) | 2.13 Supplementary field rules, limits and account details | Section 2.5, after "Common mistakes"; heading now "Travel catalogs: field rules (flights, hotels, destinations)" | none: moved, text unchanged |
| 07: Extending 2.5: Automotive catalogs | 2.13 Supplementary field rules, limits and account details | Section 2.5, after "Travel catalogs: field rules (flights, hotels, destinations)"; heading now "Automotive catalogs: field rules" | none: moved, text unchanged |
| 07: Extending 2.5: Streaming catalogs and Media Cards | 2.13 Supplementary field rules, limits and account details | Section 2.5, after "Automotive catalogs: field rules"; heading now "Streaming catalogs: field rules and Media Cards" | none: moved, text unchanged |
| 07: Extending 2.7: Video Shopping Ads add-ons, Spark Ads and budgeting | 2.13 Supplementary field rules, limits and account details | Section 2.7, after "Common mistakes [I]"; heading now "Video Shopping Ads: add-ons, Spark Ads and budgeting (further rules)" | none: moved, text unchanged |
| 07: Extending 2.8: accounts, linking and Business Pages | 2.13 Supplementary field rules, limits and account details | Section 2.8, after "Legacy: TikTok Storefront"; heading now "Accounts, linking and Business Pages (further rules)" | none: moved, text unchanged |
| 07: Extending 2.9: Product GMV Max settings and ROI | 2.13 Supplementary field rules, limits and account details | Section 2.9, after "ROI target, budget and delivery"; heading now "Product GMV Max settings and ROI (further rules)" | none: moved, text unchanged |
| 13: Ad review: timing, checklist and account warnings (extends 2.2) | Supplementary rules and details | Section 2.2, after "Ad account health"; heading now "Ad review: timing, checklist and account warnings" | none: moved, text unchanged |
| 13: Ad account health: customer feedback (extends 2.2) | Supplementary rules and details | Section 2.2, after "Ad review: timing, checklist and account warnings"; heading now "Ad account health: customer feedback" | none: moved, text unchanged |
| 13: Intellectual property reports (extends 2.3) | Supplementary rules and details | Section 2.3, after "Intellectual property and misuse of identity"; heading now "Intellectual property reports" | none: moved, text unchanged |
| 13: Alcohol, drugs and weight management (extends 2.4 and 2.5) | Supplementary rules and details | Section 2.4, after "Alcohol"; heading now "Alcohol, drugs and weight management: further rules" | none: moved, text unchanged |
| 13: Financial services (extends 2.4) | Supplementary rules and details | Section 2.4, after "Financial services"; heading now "Financial services: disclosure, NFT and P2P rules" | none: moved, text unchanged |
| 13: Healthcare and pharmaceuticals by country (extends 2.5) | Supplementary rules and details | Section 2.5, after "Other age-gated categories filed with this policy"; heading now "Healthcare and pharmaceuticals by country" | none: moved, text unchanged |
| 13: Licence and certificate requirements in Asia (extends 2.5 and 2.10) | Supplementary rules and details | Section 2.8, after "Out of Phone ads"; heading now "Licence and certificate requirements in Asia" | none: moved, text unchanged |
| 13: Minors and age targeting (extends 2.7 and 2.11) | Supplementary rules and details | Section 2.7, after "Age targeting"; heading now "Minors and age targeting: further rules" | none: moved, text unchanged |
| 13: Destination, location and placement rules (extends 2.7) | Supplementary rules and details | Section 2.7, after "Out-of-phone creative and Instant Pages"; heading now "Destination, location and placement rules" | none: moved, text unchanged |
| 13: Interactive add-ons: specifications (extends 2.7) | Supplementary rules and details | Section 2.7, after "Interactive add-ons"; heading now "Interactive add-ons: specifications" | none: moved, text unchanged |
| 13: Messaging, Promote and shop terms (extends 2.8) | Supplementary rules and details | Section 2.8, after "Licence and certificate requirements in Asia"; heading now "Messaging, Promote and shop terms: further rules" | none: moved, text unchanged |
| 13: Credits, coupons and payment methods (extends 2.9) | Supplementary rules and details | Section 2.9, after "Healthcare and legal services (market-specific terms)"; heading now "Credits, coupons and payment methods" | none: moved, text unchanged |
| 13: Tracking and cookies: dated platform changes (extends 2.11) | Supplementary rules and details | Section 2.11, after "Sensitive subject matter and transparency"; heading now "Tracking and cookies: dated platform changes" | none: moved, text unchanged |
| 21: Comments on ads and Blocked Words (next to 2.5 Community Interaction) | 2.11 Supplementary rules and settings that apply across this module | Section 2.5, after "Business Account Audience"; heading now "Comments on ads and Blocked Words" | none: moved, text unchanged |
| 21: Cost per view and the budget types (next to 2.3 Bidding methods) | 2.11 Supplementary rules and settings that apply across this module | Section 2.3, after "Bid strategies (not the same as bidding methods)"; heading now "Cost per view and the budget types" | none: moved, text unchanged |
| 21: Landing-page links, UTM and deeplinks (next to 2.4 Engaged Session and UTM tracking) | 2.11 Supplementary rules and settings that apply across this module | Section 2.4, after "UTM parameters"; heading now "Landing-page links, UTM and deeplinks" | none: moved, text unchanged |
| 21: Converting to an Organization Account (next to 2.6) | 2.11 Supplementary rules and settings that apply across this module | Section 2.6, after "Upgrade process and the 15-day trial"; heading now "Converting to an Organization Account" | none: moved, text unchanged |
| 21: Spark Ads eligibility (next to 2.7) | 2.11 Supplementary rules and settings that apply across this module | Section 2.7, after "Rules and limits"; heading now "Spark Ads eligibility" | none: moved, text unchanged |
| 21: Publishing through an e-commerce partner platform (next to 2.8) | 2.11 Supplementary rules and settings that apply across this module | Section 2.8, after "What it is"; heading now "Publishing through an e-commerce partner platform" | none: moved, text unchanged |
| 21: Lead delivery troubleshooting (applies to lead forms in 2.1) | 2.11 Supplementary rules and settings that apply across this module | Section 2.1, after "Features that are limited to some objectives"; heading now "Lead delivery troubleshooting" | none: moved, text unchanged |
| 21: Placements and keyword quality (next to 2.2) | 2.11 Supplementary rules and settings that apply across this module | Section 2.2, after "Landing page rules and preloading"; heading now "Placements and keyword quality" | none: moved, text unchanged |
| 21: LIVE GMV Max extras (next to 2.10) | 2.11 Supplementary rules and settings that apply across this module | Section 2.10, after "Pointer to module 07"; heading now "LIVE GMV Max extras" | none: moved, text unchanged |
| 21: Content restrictions (next to 2.9) | 2.11 Supplementary rules and settings that apply across this module | Section 2.9, after "Adult content limits"; heading now "Content restrictions" | none: moved, text unchanged |
| 25: 2.9 After Conversion Experience policy | Inside section 5 (What is not known), after its open-question list | Section 2.9, between 2.8 and 2.11, in order; number unchanged | none: moved, text unchanged |
| 25: Other account rules that arrived with this section | 2.9 After Conversion Experience policy | Section 2.6, after "Other account rules in the roles pages"; heading now "Other account rules and Seller Center roles" | none: moved, text unchanged |
| 25: 2.10 Teen safety, catalog and micro-series publishing | Inside section 5 (What is not known), after its open-question list | Section 2.10, between 2.8 and 2.11, in order; number unchanged | none: moved, text unchanged |
| 25: Other items | 2.10 Teen safety, catalog and micro-series publishing | Section 2.11, after "Stage 8: rejections, security, support and exit" | none: moved, text unchanged |
| 25: heading 2.10 | 2.10 Teen safety, catalog and micro-series publishing | Retitled "2.10 Teen safety and catalog best practice" (no micro-series text exists; it is only an open question in section 5); number unchanged | none: heading only |
| 25: repeated headings | Brand Check (2.9), The three billing options, Payment methods by region (2.2), Payment Portfolio (2.3) | Now "Brand Check in ACE verification", "The three billing options (billing and invoices)", "Payment methods by region (billing and invoices)", "Payment Portfolio (Business Center)"; each repeated name was unique-ified | none: headings only |
| 25: Value-added tax on ads | 2.10 Teen safety, catalog and micro-series publishing | Section 2.2, after "Tax on invoices" | none: moved, text unchanged |
| 25: TikTok One creative services | 2.10 Teen safety, catalog and micro-series publishing | Section 2.1, after "TikTok One payments (creator collaborations)" | none: moved, text unchanged |

### 2026-12-17: module 01 checked against ByteDance's retrieval and ranking papers

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| Module 01, section 5 | The scoring rule of the auction is not on any platform page found | Unchanged and still true: 15 ByteDance papers were read, and none describes retrieval or ranking for TikTok's ad auction (one TikTok-platform paper is about advertiser-side bidding). No statement in module 01 presents a paper result as TikTok behaviour or contradicts a paper, so nothing was corrected. A pointer to the new page was added to section 5 and to "Connects to" [I] | [Retrieval and ranking in ByteDance research](maths/ranking-stack.md); facts `t13-20261217-01` to `t13-20261217-109` |

### 2026-12-17: Conversion Lift page in module 10

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| Module 10, section 2.8 | The help pages found contain no standalone Conversion Lift page | The page About Conversion Lift Study (last updated April 2025) exists: test and control groups, managed service for eligible accounts, a minimum ad spend with no figure given, no minimum conversion count [M] | [About Conversion Lift Study](https://ads.tiktok.com/resources/help/article/about-conversion-lift-study?lang=en); module 10 F339 to F342 |

### 2026-12-16: the 2027-01-01 API change, and what is still missing

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 2 and 5, row 2027-01-01 | Creation and copy APIs stop supporting non-Search Legacy Manual Flow campaigns for Sales, App Promotion and Lead Generation | The same, and this includes creating their ad groups, standard ads and Smart Creative ads; the page as read lists create and copy endpoints only, and does not say that Ads Manager stops offering manual campaigns | [developer page](https://business-api.tiktok.com/portal/docs/breaking-changes-and-deprecation-timeline/v1.3), read 2026-12-06 |
| 6, open questions | Nothing about GMV Max changes dated 2027 | Noted as not yet recorded: the changes of 15 January and 28 February 2027 [I] | [breaking-changes page](https://business-api.tiktok.com/portal/docs/breaking-changes-and-deprecation-timeline/v1.3); those two entries were not yet read into this library on that day; superseded by the 2026-12-17 rows above |
