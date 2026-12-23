# 15 — Sources and changelog
Verified on: 2026-12-01 (section 7 added 2026-12-05) · Updated on: 2026-12-18 (front-door freshness rows; runbook freshness rows, task-index freshness row and Marketing API limits rows in section 8) · Corrected on: 2026-12-23 (three source links; see section 8) and 2026-12-16 (section 5; see section 8) · Tags: see [README](README.md#evidence-tags)

## 1. How this knowledge base was sourced

The knowledge base rests on about 1,800 distinct pages, videos and posts read for this knowledge base, plus product-screen records and answers from Meta's business assistant. Meta's own pages settle definitions, limits and dated changes. Practitioner and trade reports show what changed in practice and what tests found, always attributed to their author. Social posts and creator videos are treated as hypotheses, and AI answers are never the only support for a fact. About 180 pages could not be read (section 4), and about 140 were skimmed only. The module source lists together hold about 1,840 source entries.

| Kind of source | Tier | Sources read | What it is used for |
|---|---|---|---|
| Meta Help Centre and business pages | [M] | 570 pages | Definitions, eligibility, limits and what Meta says its systems do |
| Meta developer documentation | [M] | about 400 pages | Field names, required values, and dates of deprecation and removal |
| Meta Marketing API changelog | [M] | 17 pages (changelog and out-of-cycle notices) | The dated API changes in section 2 |
| Meta engineering and research | [E] | about 55 posts and papers | How retrieval, ranking and delivery systems are described |
| Product screens observed | (UI) | 42 records (Ads Manager and reporting screens) | What the interface shows. The creation flow and Events Manager were not observed |
| Practitioner, agency, vendor and trade press | [P] | 372 pages | Reported changes and test results, always attributed |
| Public posts | [S] | 226 posts and pages (X, Threads, Shopify Community and others) | Practitioner experience and hypotheses; never the only support for a fact |
| Creator videos | [S] | 120 videos, found through 42 search pages | Tactics and claims to check. Transcripts were summarised with NotebookLM and YouTube "Ask" |
| AI assistants | [A] | About 120 answers from Meta's business assistant inside Ads Manager (about 460 recorded statements); NotebookLM, and YouTube "Ask" where a video would not load there, used to read the 120 creator videos | Mechanisms and leads to check. The assistant was wrong on several specifics, so its answers are used only where a Meta page confirms them |

## 2. Official timeline of platform changes, 2024 → 2026

Newest first. Only changes that affect conversion campaigns, their delivery, cost or measurement are listed. Dates are as Meta gives them.

| Date | What changed (old → new) | Affects | API version |
|---|---|---|---|
| 2026-11-04 | Lookalike audiences are created without a country or location; they deliver to the locations set in the ad set (old: country and location set on the lookalike). Existing lookalikes keep delivering. [M] | [05-audiences](05-audiences.md) | v27.0 (rejected at once); other versions about 90 days later, date to be confirmed |
| 2026-11-04 | Reach across other mobile devices is on by default for eligible new ad sets in Sales campaigns (old: off). Set device to 0 to keep delivery to the chosen devices. Existing ad sets are not changed. [M] | [05-audiences](05-audiences.md), [03-campaign-structure](03-campaign-structure.md) | v27.0; other versions about 90 days later, date to be confirmed |
| 2026-11-04 | Product showcase may switch on for a creative when Meta is highly confident a product set matches (old: only when set). Opt out with OPT_OUT. [M] | [07-catalog-commerce](07-catalog-commerce.md) | v27.0 |
| 2026-11-04 | Catalog Batch API (POST catalog batch) deprecated; integrations use the Catalog Items Batch API. [M] | [07-catalog-commerce](07-catalog-commerce.md) | v27.0 onwards |
| 2026-11-04 | Phone OTP verification on lead forms (phone_otp_verification_type: NOT_ENABLED, OTP_REQUIRED, OTP_OPTIONAL; the optional setting is limited to eligible accounts). The old flag still works. [M] | [08-leads-messaging](08-leads-messaging.md) | v27.0 |
| 2026-10-22 | PCA Unification: a campaign group created with is_pca_unified set to true enters the unified flow, which puts catalog, objective and creative in one hierarchy. Requires OUTCOME_SALES; cannot be changed after creation. [M] | [03-campaign-structure](03-campaign-structure.md), [07-catalog-commerce](07-catalog-commerce.md) | all versions |
| 2026-10-19 | Creative audience pairing: age and gender can be set on the creative instead of the ad set (opt in with creative_audience_pairing = 1). Persona fields added on ads and media assets. [M] | [05-audiences](05-audiences.md), [06-creative](06-creative.md) | all versions |
| 2026-10-06 | Video ads in Instagram search results for eligible accounts (ig_search placement), rolling out gradually. [M] | [03-campaign-structure](03-campaign-structure.md), [06-creative](06-creative.md) | not stated |
| Undated (reported October 2026) | Manual placement selection removed for Sales, Leads and App promotion; Awareness, Traffic and Engagement keep it. Ad sets default to Advantage+ placements, and excluding any placement turns the Advantage+ label off. Rollout is gradual and the page gives no date. [M] | [03-campaign-structure](03-campaign-structure.md) | not applicable |
| 2026-10-01 | WhatsApp pricing: charging for service messages resumes (old: free since 2024-11-01), with 1,000 free a month per phone number; utility messages inside an open customer service window become chargeable. [M] | [08-leads-messaging](08-leads-messaging.md) | not applicable (pricing) |
| 2026-08-13 | WhatsApp marketing messages available in the Marketing API (ad account, ad set and creative reads and writes; insights). [M] | [08-leads-messaging](08-leads-messaging.md) | not stated |
| 2026-07-29 | Legacy Advantage+ shopping and app campaigns blocked from edits and from migrate_to_advantage_plus. Campaigns using the existing-customer budget cap are paused. Legacy campaigns with more than 50 ads per ad set cannot be migrated. [M] | [03-campaign-structure](03-campaign-structure.md), [09-app](09-app.md) | v26.0 (listed as available until TBD) |
| 2026-07-29 | Instagram Explore Feed placement removed from the API; Messenger Stories removed (campaigns using it lose it automatically). [M] | [03-campaign-structure](03-campaign-structure.md), [08-leads-messaging](08-leads-messaging.md) | v26.0 |
| 2026-07-29 | An explicit advantage_audience flag is required for new or copied constrained ad sets (special categories). The body of the entry was not read, so the exact rule is not known. [M] | [05-audiences](05-audiences.md), [13-policy-privacy](13-policy-privacy.md) | v26.0 |
| 2026-07-22 | Health and cosmetic rule: weight-loss and cosmetic products and procedures must be targeted to 18+, and before-and-after imagery only with 18+ targeting. [M] | [13-policy-privacy](13-policy-privacy.md) | not applicable |
| 2026-07-20 | Profile visit optimisation: optimisation goals PROFILE_VISIT and PROFILE_AND_PAGE_ENGAGEMENT, with an Instagram profile or Facebook Page destination. [M] | [04-bidding-budget](04-bidding-budget.md), [06-creative](06-creative.md) | all versions |
| 2026-06-22 | Nielsen DMA replaced by Comscore Markets: breakdowns=dma no longer supported for market-level reporting (use comscore_market). The same market codes apply to ad targeting, which gained them on 2025-08-19. [M] | [10-measurement](10-measurement.md), [05-audiences](05-audiences.md) | not stated |
| 2026-05-08 | Breakdowns impression_device, hourly audience time zone and frequency_value need enabling per ad account. After enabling, asynchronous jobs return full history, throttled. [M] | [10-measurement](10-measurement.md) | all versions from 2026-08-06 |
| April 2026 | Leads campaigns started in Ads Manager begin as Advantage+ leads campaigns (Help Centre notice). [M] | [08-leads-messaging](08-leads-messaging.md) | not applicable |
| 2026-03-03 | Click-through attribution counts only link clicks for website and in-store conversions (old: all clicks). Shares, saves, likes and other non-link clicks move to the renamed engage-through setting. The video engaged-view threshold is 5 seconds (old: 10). Rollout began in March 2026 and varied by account. [M] | [10-measurement](10-measurement.md), [06-creative](06-creative.md) | not an API change (attribution in Ads Manager and reporting) |
| 2026-02-18 | Creating new legacy Advantage+ shopping and app campaigns becomes an error on all versions from 2026-05-19. From v25.0, smart_promotion_type can no longer be used to create campaigns. [M] | [03-campaign-structure](03-campaign-structure.md), [09-app](09-app.md) | v25.0 (available until 2027-02-23); all versions from 2026-05-19 |
| 2026-02-17 | App ads available for Threads ads. [M] | [09-app](09-app.md), [03-campaign-structure](03-campaign-structure.md) | not stated |
| 2026-01-12 | Ads Insights no longer returns the 7-day view and 28-day view attribution windows (action_attribution_windows=7d_view and 28d_view). Unique-count fields limited to 13 months; frequency breakdowns to 6 months; MMM breakdowns asynchronous only. Announced 2025-10-13. [M] | [10-measurement](10-measurement.md) | all versions from 2026-01-12 |
| 2026-01-06 | Detailed targeting consolidation for all versions: interests combined into groups. Ad sets created before 2025-10-08 that still used the old options stopped delivering on 2026-01-15 unless updated. [M] | [05-audiences](05-audiences.md) | v24.0 change; all versions from 2026-01-06 |
| 2025-11-17 | Rhode Island added to the Limited Data Use states in Meta's developer data-processing page (the Help Centre table does not list it). [M] | [13-policy-privacy](13-policy-privacy.md) | not applicable |
| 2025-10-09 | Messenger Inbox placement (messenger_home) can no longer be targeted for ad creation (all versions from 2025-11-11). [M] | [03-campaign-structure](03-campaign-structure.md) | v23.0 onwards |
| 2025-10-08 | Daily budget flexibility rises from 25% to 75%. A day can spend up to 75% over the daily budget, averaged over a Sunday-to-Saturday week; the week cannot exceed 7 times the daily budget. Rolling out gradually. [M] | [04-bidding-budget](04-bidding-budget.md) | v24.0 (available until 2026-11-10) |
| 2025-10-08 | Advantage+ shopping and app campaigns can no longer be created, duplicated or updated through the legacy path. A unified campaign creation process replaces them. [M] | [03-campaign-structure](03-campaign-structure.md), [09-app](09-app.md) | v24.0 |
| 2025-10-08 | Advantage+ placements: placement_soft_opt_out lets up to 5% of spend reach placements the advertiser excluded, for Sales and Leads. Facebook video feed placement deprecated; spend moves to other placements. [M] | [03-campaign-structure](03-campaign-structure.md) | v24.0 |
| 2025-10-08 | Ad set budget sharing: is_adset_budget_sharing_enabled is required when a budget is set at ad set level. Up to 20% of an ad set's budget can be shared with other ad sets in the campaign (campaign field added 2025-08-18). [M] | [04-bidding-budget](04-bidding-budget.md) | v24.0 |
| 2025-10-08 | Optimise website destination: Meta chooses the page of the website most likely to convert (read through destination_spec). [M] | [07-catalog-commerce](07-catalog-commerce.md) | v24.0 |
| 2025-10-08 | Messenger lead ads can no longer be created through the API (still possible in Ads Manager). [M] | [08-leads-messaging](08-leads-messaging.md) | v24.0 |
| 2025-10-08 | Flagged custom conversions and flagged audiences cannot be created or updated in campaigns and ad sets (all versions from 2026-01-06). Flagged customer-file audiences cannot be updated, and lookalikes built on a flagged seed fail. [M] | [10-measurement](10-measurement.md), [05-audiences](05-audiences.md), [13-policy-privacy](13-policy-privacy.md) | v24.0; all versions from 2026-01-06 |
| September 2025 | Shops checkout moves off Facebook and Instagram: purchases complete on the seller's own website. [M] | [07-catalog-commerce](07-catalog-commerce.md) | not applicable |
| 2025-07-01 | Vietnam: VAT of 10% applies when the ad account's Sold To country is Vietnam (a 5% rate applied from June 2022 `[P]`), added on top of charges and counting towards billing thresholds; a tax code is optional. Meta's page labels it an effective date following a November 2024 VAT Law amendment. `[M]` for the 10% rate. | [13-policy-privacy](13-policy-privacy.md) | not applicable |
| 2025-05-29 | New ad sets created with the default or relaxed audience setup opt in to Advantage+ audience by default; the advertiser can opt out at creation only. [M] | [05-audiences](05-audiences.md) | v23.0 (available until 2026-06-09) |
| 2025-05-29 | Rollout of the special-category certification fields (is_sac_cfca_terms_certified and is_eligible_for_sac_campaigns) will not proceed. [M] | [13-policy-privacy](13-policy-privacy.md), [05-audiences](05-audiences.md) | v23.0; cancelled from 2025-08-27 |
| 2025-05-29 | Streamlined campaign creation for Sales, Leads and App promotion replaces the separate manual and Advantage+ flows. [M] | [03-campaign-structure](03-campaign-structure.md) | not stated |
| 2025-05-01 | value_semantic_type field added to the ad set promoted_object, to set the value semantics for campaigns that aim to maximise total value. [M] | [04-bidding-budget](04-bidding-budget.md) | v22.0 onwards |
| 2025-03-10 | Ads Insights matches Ads Manager: use_unified_attribution_setting and action_report_time are ignored; reach is not returned for breakdown queries with a start_date more than 13 months old. Applies to all versions from 2025-06-10. [M] | [10-measurement](10-measurement.md) | all versions from 2025-06-10 |
| 2025-01-21 | Detailed targeting exclusions restricted: only account-level audience-control and employer exclusions are accepted; custom audiences move to excluded_custom_audiences. Applies to all versions from 2025-04-21. [M] | [05-audiences](05-audiences.md) | v22.0; all versions from 2025-04-21 |
| 2025-01-21 | Location expansion field added (ad sets can reach people interested in the chosen cities or regions). The STANDARD_ENHANCEMENTS bundle can no longer opt ads in. [M] | [05-audiences](05-audiences.md), [06-creative](06-creative.md) | v22.0 |
| 2025-01-14 | CREDIT special ad category deprecated; ads created with it fail and must use FINANCIAL_PRODUCTS_SERVICES. [M] | [13-policy-privacy](13-policy-privacy.md) | not stated |
| 2024-12-13 | Notice: restricted customer-list audiences cannot be used in housing, employment and financial ad sets from v22.0 and March 2025. Cancelled in v23.0 (see 2025-05-29). [M] | [13-policy-privacy](13-policy-privacy.md), [05-audiences](05-audiences.md) | v22.0 (notice) |
| 2024-10-31 | promoted_object gains a variation field (PRODUCT_SET_AND_WEBSITE, PRODUCT_SET_AND_APP, PRODUCT_SET_AND_IN_STORE, PRODUCT_SET_AND_OMNICHANNEL). [M] | [07-catalog-commerce](07-catalog-commerce.md) | v21.0 onwards |
| 2024-10-30 | Unique action metrics return only four action types (link_click, two messaging types, outbound_click); purchase and other unique counts removed. Announced 2024-08-01. [M] | [10-measurement](10-measurement.md), [02-signals](02-signals.md) | all versions from 2024-10-30 |
| 2024-10-07 | FINANCIAL_PRODUCTS_SERVICES added as a special ad category; it cannot be combined with CREDIT. [M] | [13-policy-privacy](13-policy-privacy.md) | all versions |
| 2024-10-02 | New campaigns, ad sets and ads cannot use non-ODAX objectives (existing campaigns keep running). [M] | [03-campaign-structure](03-campaign-structure.md) | v21.0 (available until 2025-09-09) |
| June 2024 | Dynamic creative may be unavailable for new Sales and App promotion ad sets; the flexible ad format is the replacement. [M] | [06-creative](06-creative.md) | not applicable |
| 2024-06-24 | Ad scheduling (start and end times on the ad) becomes available for Manual sales, Manual app and Advantage+ app campaigns. [M] | [04-bidding-budget](04-bidding-budget.md) | not stated |
| 2024-05-21 | The standalone Offline Conversions API is to be discontinued in May 2025. A developer page updated 2026-01-05 still documents it; see section 5. [M] | [02-signals](02-signals.md) | v20.0 |
| 2024-04-22 | Targeting expansion rules: targeting_optimization is not accepted for link click or landing page view campaigns; the forced optimisations set targeting_as_signal automatically. [M] | [05-audiences](05-audiences.md), [04-bidding-budget](04-bidding-budget.md) | v19.0 onwards (all versions from 2024-04-22) |
| 2024-03-11 | bid_amount on ads is no longer supported; the ad set bid_amount is the only bid. [M] | [04-bidding-budget](04-bidding-budget.md) | not stated |
| 2024-01-23 | Ads must use ODAX objectives (ad copies); insights metrics age_targeting, gender_targeting, labels and location removed. [M] | [03-campaign-structure](03-campaign-structure.md), [10-measurement](10-measurement.md) | v19.0 |

## 3. Changes reported by practitioners and not confirmed on a Meta page

Newest first. Each entry is reported by the source named; Meta's own page was either not found, not read, or did not give the date. Tag [P].

| Date | What changed | Affects | API version | Reported by |
|---|---|---|---|---|
| 2026-11-12 | The Pixel setting "Measure conversions on customer devices" starts measuring. It is on by default and not active for people in the EU and UK. Meta's own article has no start date; "12 November 2026" comes from the Events Manager notice as quoted in trade press. [P] | [02-signals](02-signals.md), [10-measurement](10-measurement.md) | not applicable | Relevant Audience (citing PPC Land); WeltPixel |
| 2026-10 to 2026-11 | AI Features clause in the Commercial Terms and Self-Serve Ad Terms makes advertisers "solely responsible" for changes Meta's AI features make. The effective date moved from 30 October to 20 November 2026, then Meta's notice said the updates would not take effect on 20 November. Meta's pages read on 30 November say the updates are on hold, with no new date. [P] | [13-policy-privacy](13-policy-privacy.md) | not applicable | Adweek; Reuters; Meta's notice as checked by Madgicx |
| 2026-10-28 | Product browsing added to existing ads unless the advertiser opts out. It can send a person who taps an ad to a Meta-hosted product page first. [P] | [07-catalog-commerce](07-catalog-commerce.md) | not applicable | Trade press quoting Meta's advertiser notice (not read) |
| 2026-10-27 | Creative reporting expanded: Breakdown, then Creative, then Media shows impressions, clicks and spend per image and per video. [P] | [06-creative](06-creative.md), [10-measurement](10-measurement.md) | Ads Manager | Practitioner report |
| 2026-10-19 | Threads became a default placement in all campaigns; a placement value rule can reduce Threads bids by up to 90%. [P] | [03-campaign-structure](03-campaign-structure.md), [04-bidding-budget](04-bidding-budget.md) | Ads Manager | CTC (practitioner) |
| 2026-10-13 | Customer Lifecycle Strategy adds an automatic exclusion, "Customers from your conversion data (730 days)", when an ad set is set to Acquire new customers. [P] | [05-audiences](05-audiences.md) | Ads Manager | Jon Loomer (page dated 2026-10-13) |
| 2026-10-07 | An agentic assistant in Ads Manager creates campaigns, changes targeting and adjusts budgets from natural-language requests. [P] | [03-campaign-structure](03-campaign-structure.md) | Ads Manager | CTC (practitioner) |
| 2026-08-21 | Ad-set placement and platform exclusions removed; account-level restrictions and value rules remain. One practitioner posted on 2026-08-25 that placement controls were disappearing; Meta's own October 2026 placement guidance (section 2) supersedes that. [P] | [03-campaign-structure](03-campaign-structure.md), [04-bidding-budget](04-bidding-budget.md) | Ads Manager | CTC (practitioner); a practitioner's LinkedIn post |
| 2026-08-10 | Exclusion-only customer-list audiences: they can only suppress, are locked at creation, and apply across Facebook, Instagram and Audience Network. Compatible with Advantage+ Shopping and Advantage+ audience ad sets. [P] | [05-audiences](05-audiences.md) | not stated | Practitioner reports |
| 2026-08-03 | Automatic Events on by default for new Pixels added to a business portfolio on or after 3 August 2026, as the Help Centre is quoted. [P] | [02-signals](02-signals.md) | not applicable | Jon Loomer; Vaizle |
| 2026-08 | Tests of "sequenced events" and "mark preferred lead answers" for Instant Forms with the maximise qualified leads goal. [P] | [08-leads-messaging](08-leads-messaging.md) | not stated | A practitioner's LinkedIn post; a second advertiser |
| 2026-07 | Location fees apply to European placements on top of CPMs; the advice is to recalculate EU ROAS and CAC targets. [P] | [04-bidding-budget](04-bidding-budget.md) | not stated | CTC (practitioner) |
| 2026-07-29 | Meta's CFO said Meta deployed its first generative model in the ads retrieval system, with notable improvements; no system name or figure was given. [P] | [01-system-model](01-system-model.md) | not applicable | Earnings remarks as relayed by trade press |
| 2026-06 | Per-ad budget assignment with an "Ensure delivery of this ad" option. No launch date given. [P] | [04-bidding-budget](04-bidding-budget.md) | not stated | An agency, citing Meta's Ads panel |
| 2026-06-23 | "End-to-end creative" solution in limited testing, with Brand Memory and a Creative Approval Flow tested in Ads Manager. [P] | [06-creative](06-creative.md) | not applicable | An agency reading Meta's Cannes Lions statement |
| 2026-06-17 | Virtual one-time card numbers for checkout on Facebook and Instagram, "arriving this summer". [P] | [07-catalog-commerce](07-catalog-commerce.md) | not applicable | PPC Land |
| 2026-06-03 | Business Agent launched on WhatsApp, Messenger and Instagram; it recommends catalogue products and completes sales. Meta says more than 1 million businesses use it. [P] | [07-catalog-commerce](07-catalog-commerce.md), [08-leads-messaging](08-leads-messaging.md) | not applicable | Trade press citing Meta's event |
| 2026-06 | Creator Marketplace and Partnership Ads Hub to merge into one Creator Marketing Hub, launching "later in 2026". [P] | [06-creative](06-creative.md) | not applicable | Trade press |
| 2026-05-18 | Maximum retention for Purchase-event website and app custom audiences raised from 180 to 730 days; other events keep their limits. [P] | [05-audiences](05-audiences.md) | not stated | Practitioner reports (no Meta page found) |
| 2026-04-15 | One-click Conversions API (Meta-hosted) and AI enrichment of Pixel events (page, product and business details; existing Pixels get a 30-day notice window). Some sources give 27 April 2026 as the "went live" date. Meta's claim: 17.8% lower cost per result for Pixel plus Conversions API, with no method given. [P] | [02-signals](02-signals.md), [10-measurement](10-measurement.md) | not applicable | PPC Land; AdExchanger (a Meta spokesperson confirmed the option); Coinis; Aimerce |
| 2026-03-24 | In-app checkout for ads, announced at Shoptalk: after a click, people complete the order inside Facebook or Instagram. Launch partners PayPal and Stripe. [P] | [07-catalog-commerce](07-catalog-commerce.md) | not applicable | Shopifreaks; Home News Now |
| 2026-03 | One-day engaged view for image ads removed (banner in Ads Manager); engaged view stays on for conversion and value optimisation. [P] | [10-measurement](10-measurement.md) | Ads Manager | Jon Loomer (browser read) |
| 2026-03 | Retail media tests: Product Set Optimisation and Product Insights (SKU-level sales). [P] | [07-catalog-commerce](07-catalog-commerce.md) | not applicable | Flipflow (vendor) |
| 2026-02-25 | Advantage+ audience wording changed: Meta may reach beyond the custom audience, age, gender and detailed targeting "when it's likely to improve performance"; the Audience Suggestions button was removed. [P] | [05-audiences](05-audiences.md) | Ads Manager | Jon Loomer |
| 2026-02-10 | A major Lattice ranking update rolled out; the Meta announcement date was not found. [P] | [01-system-model](01-system-model.md) | not applicable | Brainlabs |
| 2026-01 | Creative testing works with lifetime budgets, not only daily budgets. [P] | [06-creative](06-creative.md) | Ads Manager | Practitioner (January 2026 update) |
| 2026-Q1 | Advantage+ audience became the default for new ad sets in Ads Manager. Meta confirmation not found. [P] | [05-audiences](05-audiences.md) | not stated | Practitioner (Alex Neiman) |
| 2025-12 | The European Commission accepted Meta's commitment: from January 2026, EU users choose between fully personalised ads and a version with less personal data. Meta's own help article was not found. [P] | [13-policy-privacy](13-policy-privacy.md) | not applicable | European Commission (regulator, not Meta) |
| 2025-11 | Apps aligned with mobile measurement partners; a 180-day new-user exclusion window for Adjust and Singular users. Extending the window from 90 to 180 days reportedly cut acquired users who did not meet the new-user definition by about 20% (Meta figure). [P] | [09-app](09-app.md) | not stated | Trade press quoting Meta (PPC Land) |
| 2025-10-30 | Advantage+ leads campaigns available globally. Meta's figures: 14% lower cost per lead and 10% lower cost per qualified lead. [P] | [08-leads-messaging](08-leads-messaging.md) | not applicable | Social Media Today |
| 2025-10 | Instant Forms get SMS phone verification before submission and a "require work email" option; checks that lead addresses are valid were in testing. [P] | [08-leads-messaging](08-leads-messaging.md) | not stated | Jon Loomer; trade press |
| 2025-10 | One campaign can use both website and Instant Form conversion locations, with Meta deciding who sees the landing page and who sees the form. [P] | [08-leads-messaging](08-leads-messaging.md), [03-campaign-structure](03-campaign-structure.md) | not stated | Trade press; practitioner |
| 2025-10 | Creative Testing: a feature that A/B tests individual ads inside a campaign, so Meta does not optimise between them. Meta confirmation not seen in the source. [P] | [06-creative](06-creative.md) | Ads Manager | Jon Loomer |
| 2025-09-01 | Dynamic media on by default for new Advantage+ catalog ads (fully enforced 2025-10-20). [P] | [06-creative](06-creative.md), [07-catalog-commerce](07-catalog-commerce.md) | not stated | Trade press |
| 2025-06-04 | Value optimisation expansion: value rules, incremental attribution, profit-margin value optimisation and custom attribution. Placement-specific value rules followed on 2025-07-25, and value rules reached all accounts by 2025-08-20. [P] | [04-bidding-budget](04-bidding-budget.md), [09-app](09-app.md) | not stated | PPC Land, citing Meta statements |
| 2025-04 | Incremental Attribution added to Ads Manager as a reporting column and an optimisation setting. Two sources date the launch to April 2025; trade press gives mid-2025. [P] | [10-measurement](10-measurement.md), [04-bidding-budget](04-bidding-budget.md) | not stated | LiftLab; AnyTrack; Seer |
| 2025-03-01 | The Inspect tool no longer appears in Ads Manager. Meta has not confirmed the removal. [P] | [01-system-model](01-system-model.md), [11-diagnostics](11-diagnostics.md) | Ads Manager | Jon Loomer (update of 2025-03-01) |
| 2024-11 | Health and wellness advertisers signalled limits on lower-funnel events (purchases, add-to-carts) from January 2025, described as still developing. Second-hand. [P] | [13-policy-privacy](13-policy-privacy.md) | not applicable | Haus (vendor), from its contacts |
| 2024-07 | Detailed targeting exclusions removed from new campaigns; existing campaigns were to stop delivering from 2025-01-31. Meta's statement is quoted second-hand. [P] | [05-audiences](05-audiences.md) | not applicable | A practitioner quoting Meta |
| Undated (announcement dated 2023-05-15 by practitioners) | The Aggregated Event Measurement tab removed from Events Manager; the eight-event limit, value sets and domain verification no longer needed for web optimisation. Meta's hub page gives the substance but no date. [P] | [02-signals](02-signals.md), [10-measurement](10-measurement.md) | not applicable | Jon Loomer; DEPT |

## 4. What could not be accessed

- **Reddit.** Blocked by a browser safety restriction, and not worked around. Community discussion from Reddit is absent; no claim in this knowledge base rests on it.
- **LinkedIn posts.** They did not load. The few LinkedIn items cited here come second-hand, from other reports or search snippets. Treat them as weak.
- **Search Engine Land, eMarketer and MediaPost.** Blocked by bot checks, and not worked around. Trade coverage from these outlets is missing.
- **Meta's earnings-call transcripts (PDF).** At first unreadable; read later (six calls, Q2 2025 to Q3 2026). About 17 figures relayed by trade press matched the calls; about 6 differed in quarter, speaker or scope and were corrected; about 5 (for example Andromeda's 2.4% and GEM's 18.9%) come from Meta's engineering posts, not the calls.
- **Campaign creation flow and Events Manager screens.** The only ad account available was disabled for policy violations and had no Pixel or dataset. The creation flow, the on-device setting, the Event Match Quality display, the Aggregated Event Measurement area, the custom-audience source list and the learning-status tooltips were not observed. They are described from Meta's Help pages, so check labels in your own account.
- **Three Help Centre pages.** "How Meta charges for ads", the delivery Inspect tool article and "Total conversion value" were not read. Charging rules and the total conversion value definition remain unverified.
- **Meta's article on on-device measurement.** Undated, with no start date. The 12 November 2026 start comes from trade press.
- **EU and UK consent pages.** The "less personalised ads" Help article, EU and UK Pixel consent guidance and the prohibited-information article were not found or not read after several searches. EU and UK consent rules are less certain.
- **Five practitioner points on lead messaging.** Their sources could not be re-checked, so they are not used.
- **Video transcripts.** Read through NotebookLM and YouTube's "Ask" control, which are AI summaries. Video claims are tagged [S] or [A] for that reason.

## 5. Open questions

Questions where Meta's own pages contradict each other come first. Each module's remaining open questions follow, grouped by module.

### Where Meta's own pages contradict each other

1. Event Match Quality scale and target: 0 to 10 (Help Centre) or 1 to 10 (developer pages); a target of 6.0 or higher (developer) or none (Help Centre). [02 §5](02-signals.md#5-what-is-not-known)
2. Which duplicate event is kept: the first received, or the browser or app event when both arrive within about 5 minutes (developer page, 2026-10-15). [02 §5](02-signals.md#5-what-is-not-known)
3. Whether one invalid event discards a whole CRM upload batch: general API pages say valid events are kept; the CRM guide says the batch is discarded. [02 §5](02-signals.md#5-what-is-not-known), [08 §5](08-leads-messaging.md#5-what-is-not-known)
4. Whether test events are kept (Using the API) or may be discarded (best-practice page). [02 §5](02-signals.md#5-what-is-not-known)
5. Which action sources enable optimisation: all (general pages) or all except physical_store (attribution reference). [02 §5](02-signals.md#5-what-is-not-known)
6. Whether app-event optimisation uses the App Events API or the Conversions API. [02 §5](02-signals.md#5-what-is-not-known), [09 §5](09-app.md#5-what-is-not-known)
7. Event coverage denominator: all events sent, or Conversions API events against unique Pixel browser events. [02 §5](02-signals.md#5-what-is-not-known)
8. Status of the standalone Offline Conversions API after May 2025: discontinued (changelog, Help Centre) or still documented (developer page updated 2026-01-05). [02 §5](02-signals.md#5-what-is-not-known)
9. Conversion leads with website forms: instant forms only, or instant forms and website forms. [08 §5](08-leads-messaging.md#5-what-is-not-known)
10. Learning period after CRM set-up: 2 to 4 weeks or 1 to 2 months. [08 §5](08-leads-messaging.md#5-what-is-not-known)
11. Purchases through messaging: Messenger only (Help Centre) or WhatsApp as well (later pages). [08 §5](08-leads-messaging.md#5-what-is-not-known)
12. Whether the 200-leads-a-month minimum for conversion leads still applies; a search snippet reports its removal on 2025-10-30. [08 §5](08-leads-messaging.md#5-what-is-not-known)
13. Call ads: 60-second calls (Help Centre) and QUALITY_CALL (API); the mapping between them is not stated. [08 §5](08-leads-messaging.md#5-what-is-not-known)
14. Website plus instant forms: "maximise leads" only, or "maximise qualified leads" (or qualified leads with CRM). [03 §5](03-campaign-structure.md#5-what-is-not-known), [08 §5](08-leads-messaging.md#5-what-is-not-known)
15. Existing-customer budget cap: retired (v26.0 changelog) or still described (developer page updated 2026-06-16 and an older Help page). [03 §5](03-campaign-structure.md#5-what-is-not-known)
16. Whether all legacy campaigns were paused at v26.0: the 2026-02-18 developer post says all; the 2026-07-29 changelog says only those using the cap. [03 §5](03-campaign-structure.md#5-what-is-not-known)
17. The 5% placement allowance: per excluded placement (one Help page) or of total budget (another). [03 §5](03-campaign-structure.md#5-what-is-not-known)
18. Manual placement control after October 2026: removed for Sales, Leads and App promotion (Meta's notice), but other Help pages say placements can still be chosen. [03 §5](03-campaign-structure.md#5-what-is-not-known)
19. "Website and shop" conversion location: listed in the Help Centre and developer pages, reported removed by practitioners. [03 §5](03-campaign-structure.md#5-what-is-not-known), [07 §5](07-catalog-commerce.md#5-what-is-not-known)
20. Ad set budget sharing: optional ("if turned on", Help Centre) or a required field when a budget is set at ad set level (changelog). [00 §5](00-foundations.md#5-what-is-not-known)
21. Minimum daily budget: 5 times the cost per result goal or 10 times the cost of the optimised action; both are Meta's, for different cases. [00 §5](00-foundations.md#5-what-is-not-known)
22. Daily budget flexibility: 75% (current) against 25% in the Help Centre's mid-week example and an older developer page. [04 §5](04-bidding-budget.md#5-what-is-not-known)
23. ROAS goal range: 0.001 to 1,000 (Help Centre) or 0.01 to 1,000 (developer). [04 §5](04-bidding-budget.md#5-what-is-not-known)
24. Ad set budget sharing mid-flight: listed as a feature, and "not supported" later on the same page. [04 §5](04-bidding-budget.md#5-what-is-not-known)
25. Rebalance rule types: four listed, while the example uses INVERSE_PROPORTIONAL. [04 §5](04-bidding-budget.md#5-what-is-not-known)
26. Learning wording: about 50 results in the week after the last significant edit (exit) against about 50 conversions a week (predicting). [04 §5](04-bidding-budget.md#5-what-is-not-known)
27. Incremental results (a reporting metric) and incremental attribution (an optimisation setting): one feature or two. [04 §5](04-bidding-budget.md#5-what-is-not-known)
28. Opportunity score refresh: "may not update in near real time" (older Help Centre) against "near real time" (developer page, 2026-11-03). [11 §5](11-diagnostics.md#5-what-is-not-known)
29. Whether the opportunity score reflects performance: "experimentally proven" in one Meta statement, and "does not reflect or guarantee performance" in another. [11 §5](11-diagnostics.md#5-what-is-not-known)
30. Auction wording: an older Meta page says several factors count "equally"; the 2026 pages give total value without that word. [01 §5](01-system-model.md#5-what-is-not-known)
31. The use_unified_attribution_setting parameter: two Meta pages disagree on whether it still has an effect. [10 §5](10-measurement.md#5-what-is-not-known)
32. 28-day click as a setting: the Help Centre lists 1-day and 7-day only; the comparison dialog shows 28-day click for reporting. [10 §5](10-measurement.md#5-what-is-not-known)
33. Conversion Lift: self-serve or through a representative; Event Match Quality "above 5" or "at least 5". [10 §5](10-measurement.md#5-what-is-not-known)
34. Brand Lift minimums: USD 120,000 over 90 days (one page) or per-country minimums (another). [10 §5](10-measurement.md#5-what-is-not-known)
35. Creative split tests: 2 to 5 cells (practitioners) or 2 to 7 cells (developer and AI sources); the A/B test cell count differs between pages. [06 §5](06-creative.md#5-what-is-not-known), [10 §5](10-measurement.md#5-what-is-not-known)
36. A/B test duration: at least 7 days (1 to 30 allowed) or at least two weeks up to 30 days. [06 §5](06-creative.md#5-what-is-not-known)
37. Creative testing feature: whether the original ad takes part, its budget share, and its bid-strategy requirement. [06 §5](06-creative.md#5-what-is-not-known)
38. Flexible ads: an April 2025 report says per-asset reporting does not exist; later reports say it does, with exclusions. [06 §5](06-creative.md#5-what-is-not-known)
39. Creative specifications: Feed carousel ratio, Instagram Feed video ratio, Reels and Stories sizes and 4:5 minimums differ between the Help Centre and the Ads Guide. [06 §5](06-creative.md#5-what-is-not-known)
40. Dynamic creative: whether Sales and App promotion objectives are supported (Ads Manager and the API page differ). [06 §5](06-creative.md#5-what-is-not-known)
41. Retention for engagement audiences: Instagram and Page engagement 365 days (Help Centre) or 730 (developer); shopping 180 or 365; video engagement has no stated maximum. [05 §5](05-audiences.md#5-what-is-not-known)
42. Advantage+ audience suggestion wording: the Help Centre text or the new February 2026 text. [05 §5](05-audiences.md#5-what-is-not-known)
43. Location expansion default in new ad sets: the Help Centre rule and the API field do not say which is the default. [05 §5](05-audiences.md#5-what-is-not-known)
44. Advantage+ app campaigns: no custom audience selection at creation (one Help page) or a custom audience only as a suggestion (another). [05 §5](05-audiences.md#5-what-is-not-known)
45. Special ad category scope: US only, US and Canada, or US, Canada and certain European countries. [05 §5](05-audiences.md#5-what-is-not-known), [13 §5](13-policy-privacy.md#5-what-is-not-known)
46. Customer-list restriction in special categories: announced for March 2025, then "will not proceed", with the certification field cancelled. Meta's pages show both statements. [13 §5](13-policy-privacy.md#5-what-is-not-known)
47. Catalog content_type: optional (Help Centre) or required (developer FAQ). [07 §5](07-catalog-commerce.md#5-what-is-not-known)
48. Whether a Pixel or SDK connection is required for catalog ads (Meta's list says yes; one vendor says optional). [07 §5](07-catalog-commerce.md#5-what-is-not-known)
49. Recommended catalog feed cadence: daily replace plus frequent updates, or hourly update plus weekly or monthly replace. [07 §5](07-catalog-commerce.md#5-what-is-not-known)
50. Additional images per product (10, 20 or 50), the units of the description limit, and the allowed availability and condition values. [07 §5](07-catalog-commerce.md#5-what-is-not-known)
51. Product video: replaces the hero image when likely to help, or is shown according to which the person is more likely to respond to. [07 §5](07-catalog-commerce.md#5-what-is-not-known)
52. Extended Audience Retargeting and Retailer custom audiences: one product or two. [07 §5](07-catalog-commerce.md#5-what-is-not-known)
53. The exact day Meta ended checkout on Facebook and Instagram: end of August 2025, 4 September 2025 or "September 2025". [07 §5](07-catalog-commerce.md#5-what-is-not-known)
54. Media-title catalog item fields: price as a string or an integer, and tags as an array or a string. [07 §5](07-catalog-commerce.md#5-what-is-not-known)
55. Automotive catalog type: named Auto on one page and Automotive on another. [07 §5](07-catalog-commerce.md#5-what-is-not-known)
56. Whether Shops ads support more than the Purchase event. [07 §5](07-catalog-commerce.md#5-what-is-not-known)
57. Limited Data Use: Rhode Island appears on the developer page (from 2025-11-17) but not in the Help Centre table. [13 §5](13-policy-privacy.md#5-what-is-not-known)
58. Before-and-after imagery for cosmetic procedures: the 2026-07-22 Meta page requires 18+ targeting; a vendor says a 2026-06-24 change relaxed it. [13 §5](13-policy-privacy.md#5-what-is-not-known)
59. Appeals and review routes: Business Support Home (Help Centre) or Account Quality (Transparency Centre). [11 §5](11-diagnostics.md#5-what-is-not-known), [13 §5](13-policy-privacy.md#5-what-is-not-known)
60. App campaigns: nine campaigns per app (developer SKAdNetwork page) or up to 24 (Help Centre); neither page is dated. [09 §5](09-app.md#5-what-is-not-known)
61. Deferred deep linking with SKAdNetwork: not available (developer page) or supported from SDK 18.0.3 (Help Centre). [09 §5](09-app.md#5-what-is-not-known)
62. Value optimisation attribution windows for apps: 1-day or 7-day (API page) or 1-, 7- and 28-day (Help Centre). [09 §5](09-app.md#5-what-is-not-known)
63. Event limit under AEM for apps: 8 per domain or app (older page) or 63 per app (app page). [09 §5](09-app.md#5-what-is-not-known)
64. Standard app events for optimisation: 15 (developer table) or 14 (Help Centre). [09 §5](09-app.md#5-what-is-not-known)
65. Value optimisation signal: SDK purchase events with values, or the Conversions API with the Pixel. [09 §5](09-app.md#5-what-is-not-known)
66. Advantage+ app promotion: one ad set with one fixed optimisation (developer page) or Advantage+ set-up with manual features still available (Help Centre). [09 §5](09-app.md#5-what-is-not-known)
67. Recent-installer exclusion window: 90 days or 180 days (vendor relaying Meta). [09 §5](09-app.md#5-what-is-not-known)
68. Operating system targeting for app campaigns: not supported in the API, but shown in Help Centre set-up steps. [03 §5](03-campaign-structure.md#5-what-is-not-known)
69. Commercial Terms preview: effective dates 30 October, then 20 November 2026 (press), and "on hold" on Meta's pages read on 30 November 2026. [13 §5](13-policy-privacy.md#5-what-is-not-known)
70. Account limits: Meta's figures (regular accounts: 5,000 campaigns, ad sets and ads; managed accounts: 10,000, 10,000 and 50,000) against AI-answer and social figures. [03 §5](03-campaign-structure.md#5-what-is-not-known)

### Foundations (00)

71. Roles for Pages, Instagram accounts, Pixels, datasets, catalogs, partners and system users. [00 §5](00-foundations.md#5-what-is-not-known)
72. Which settings can change after creation (objective, buying type, budget type, conversion location). [00 §5](00-foundations.md#5-what-is-not-known)
73. Performance goals under each objective, and the Sales and App promotion objective pages. [00 §5](00-foundations.md#5-what-is-not-known)
74. Audience Network: not defined in the pages read. [00 §5](00-foundations.md#5-what-is-not-known)
75. Reports, Export, Grouping, "View charts", and breakdown menus at ad set and ad level. [00 §5](00-foundations.md#5-what-is-not-known)
76. Help definitions missing for CPC (all), unique and outbound CTR, "Leads", "App installs", cost per purchase, the generic Purchase ROAS, video play metrics, profit and pLTV. [00 §5](00-foundations.md#5-what-is-not-known)
77. Whether ads with no impressions or clicks are charged, and minimum budgets in other currencies. [00 §5](00-foundations.md#5-what-is-not-known)
78. Why approved ads are later rejected, what In review and Preparing mean, and what ends "Learning limited". [00 §5](00-foundations.md#5-what-is-not-known)
79. Whether landing page views depend on the Pixel, and what "Update required" means. [00 §5](00-foundations.md#5-what-is-not-known)

### Auction and delivery (01)

80. The pricing rule for the winning ad and the weights of bid, estimated action rate and ad quality. [01 §5](01-system-model.md#5-what-is-not-known)
81. The pacing type each bid strategy uses, and how close "very close" is for paced auction bids. [01 §5](01-system-model.md#5-what-is-not-known)
82. Whether earlier data is discarded after a significant edit, and whether the 7-day window is strict. [01 §5](01-system-model.md#5-what-is-not-known)
83. The budget or bid change that is significant, and whether adding an ad to an active ad set restarts learning. [01 §5](01-system-model.md#5-what-is-not-known)
84. Whether Meta's learning_stage_info field carries the learning status. [01 §5](01-system-model.md#5-what-is-not-known)
85. What drives an advertiser's CPM, and current CPM benchmarks beyond vendor data. [01 §5](01-system-model.md#5-what-is-not-known)
86. Whether the Andromeda, GEM, Lattice and Adaptive Ranking gains apply beyond their own reports, and whether GEM takes part in retrieval. [01 §5](01-system-model.md#5-what-is-not-known)
87. Whether moving a ranking changes delivery; the cut-offs between below, average and above average; whether "Creative diversity" is live. [01 §5](01-system-model.md#5-what-is-not-known)
88. The full list of opportunity score recommendations, their impact method, and whether the score is per account or per campaign. [01 §5](01-system-model.md#5-what-is-not-known)
89. The overlap level at which harm starts, and whether consolidating ad sets improves results. [01 §5](01-system-model.md#5-what-is-not-known)
90. Thresholds for first-time impression ratio and frequency on conversion goals; whether saturation charts exist. [01 §5](01-system-model.md#5-what-is-not-known)
91. Whether the Inspect tool still exists in 2026 (no Meta article; practitioners say it was removed). [01 §5](01-system-model.md#5-what-is-not-known)

### Signals (02)

92. How Event Match Quality is weighted, and the Events Manager display, which was not observed. [02 §5](02-signals.md#5-what-is-not-known)
93. The weighting of the offline composite score, and what modelled conversions are. [02 §5](02-signals.md#5-what-is-not-known)
94. How long _fbp, _fbc and external_id last, especially in Safari. [02 §5](02-signals.md#5-what-is-not-known)
95. How deduplication behaves with three or more sources. [02 §5](02-signals.md#5-what-is-not-known)
96. Which advertisers are offered one-click setup, and whether it combines with a partner or direct integration. [02 §5](02-signals.md#5-what-is-not-known)
97. Meta's own text and start date for "Automatically include more detailed page and product info", and whether Automatic Events are on by default for all Pixels. [02 §5](02-signals.md#5-what-is-not-known)
98. On-device measurement: whether purchase value and currency are sent, which browsers and systems are covered, whether it feeds bidding, and how it treats consent. [02 §5](02-signals.md#5-what-is-not-known)
99. Whether flagged Limited Data Use conversions still appear in reports, and whether a server event can override a browser restriction. [02 §5](02-signals.md#5-what-is-not-known)
100. The API troubleshooting error codes, the meaning of lead_event_source, and whether madid is hashed in every channel. [02 §5](02-signals.md#5-what-is-not-known)
101. Whether Meta backfills events lost during a tracking gap. [02 §5](02-signals.md#5-what-is-not-known)
102. Whether the EU less-personalised option changes signals or conversions, and the Commission's current position on Meta's model. [02 §5](02-signals.md#5-what-is-not-known)
103. Independent measurement of the effect of the Conversions API, one-click setup or higher match quality on cost per result. [02 §5](02-signals.md#5-what-is-not-known)
104. Meta's consent guide and the prohibited-information article, which were not read. [02 §5](02-signals.md#5-what-is-not-known)
105. How the SDK handles client_ip_address in each language, and when Event Match Quality diagnostics were added. [02 §5](02-signals.md#5-what-is-not-known)
106. Which iOS version strips click identifiers (17 or 26), and Apple's documentation on it. [02 §5](02-signals.md#5-what-is-not-known), [13 §5](13-policy-privacy.md#5-what-is-not-known)
107. Whether the standard event list from 2024-07-16 is still current. [02 §5](02-signals.md#5-what-is-not-known)
108. The AEM event slots, priority and domains pages, which return errors or were unreadable. [02 §5](02-signals.md#5-what-is-not-known)
109. Whether the eight-event ranking still applies to iOS app campaigns and unmigrated accounts. [02 §5](02-signals.md#5-what-is-not-known)
109a. Whether a Sales campaign can use a sale completed in a mini app, super-app or marketplace as its conversion (conversion location, event rules, landing page views for non-web destinations), and whether a Zalo mini app can send Pixel or Conversions API events; no Meta or Zalo page read documents either. [02 §5](02-signals.md#5-what-is-not-known)

### Structure (03)

110. A recommended number of ad sets per campaign or ads per ad set, and the overlap level at which harm starts. [03 §5](03-campaign-structure.md#5-what-is-not-known)
111. How the system splits a campaign budget across ad sets, and whether switching budget structure restarts learning. [03 §5](03-campaign-structure.md#5-what-is-not-known)
112. The steps behind Meta's two Help Centre replacements for the existing-customer cap, and whether overspend refunds are automatic. [03 §5](03-campaign-structure.md#5-what-is-not-known)
113. What "Advantage+ destination" means, and whether other legacy campaigns were paused at v26.0. [03 §5](03-campaign-structure.md#5-what-is-not-known)
114. Which performance goals are live for combined website and instant forms, and for Advantage+ leads; whether lead value optimisation is available. [03 §5](03-campaign-structure.md#5-what-is-not-known)
115. The exact date manual placement selection was removed, whether every account has it, and how the 5% allowance now behaves. [03 §5](03-campaign-structure.md#5-what-is-not-known)
116. Purchase-based segment look-back windows, and how "new" is decided for people in neither segment. [03 §5](03-campaign-structure.md#5-what-is-not-known)
117. Whether "Website and shop" is still selectable, and its geographic limits. [03 §5](03-campaign-structure.md#5-what-is-not-known)
118. Independent controlled comparisons of Advantage+ and manual set-ups, and of consolidation, lead and app structures. [03 §5](03-campaign-structure.md#5-what-is-not-known)
119. Whether "campaign budget" is on by default in the new flow, and whether placement insights are available for app campaigns. [03 §5](03-campaign-structure.md#5-what-is-not-known)

### Bidding and budget (04)

120. The pacing and average rules for goals: how the weekly average works day by day. [04 §5](04-bidding-budget.md#5-what-is-not-known)
121. Which bid strategies accept value rules, and the placement rule range (the limit of 6 rule sets per account is now read, see 129a). [04 §5](04-bidding-budget.md#5-what-is-not-known)
122. Incremental attribution: eligibility, calibration, and launch date. [04 §5](04-bidding-budget.md#5-what-is-not-known)
123. Which bid strategy works with which objective, optimisation goal, conversion location and budget type in Ads Manager. [04 §5](04-bidding-budget.md#5-what-is-not-known)
124. The technical minimum budget and the exact text of the "budget too low" warning. [04 §5](04-bidding-budget.md#5-what-is-not-known)
125. How budget scheduling interacts with the 75% flexibility, and whether the period maximum includes the base budget. [04 §5](04-bidding-budget.md#5-what-is-not-known)
126. Scaling step sizes and any benchmark for cost per result, CPM or ROAS. [04 §5](04-bidding-budget.md#5-what-is-not-known)
127. Whether the algorithms in Meta's research papers run in production. [04 §5](04-bidding-budget.md#5-what-is-not-known)
128. Whether practitioners' cost control (bid caps) or Meta's (cost per result goal) works better; no controlled test exists. [04 §5](04-bidding-budget.md#5-what-is-not-known)
129. Value rules in special categories, and the value rule limits in the developer page (since read, see 129a). [04 §5](04-bidding-budget.md#5-what-is-not-known)
129a. Update to 121 and 129: the value rule limits were read in full on 1 December 2026 (10 rules per set, 6 sets per account, seven criteria); still open are which bid strategies accept value rules and whether a conversion-location criterion exists. [04 §5](04-bidding-budget.md#5-what-is-not-known)

### Audiences (05)

130. How much of an Advantage+ audience's spend goes to suggestion-matched people. [05 §5](05-audiences.md#5-what-is-not-known)
131. The effect of audience controls and exclusions on CPM or cost per result, and any minimum audience size. [05 §5](05-audiences.md#5-what-is-not-known)
132. The lookalike similarity formula and value weighting. [05 §5](05-audiences.md#5-what-is-not-known)
133. Test conditions and dates behind Meta's 14.8%, 9.7%, 7.2% and 22.6% claims. [05 §5](05-audiences.md#5-what-is-not-known)
134. How language is applied when app language and ad language differ. [05 §5](05-audiences.md#5-what-is-not-known)
135. Which detailed-targeting options were consolidated on 6 January 2026. [05 §5](05-audiences.md#5-what-is-not-known)
136. The Ads Manager audience creation dialogs and current Advantage+ audience labels, which were not observed. [05 §5](05-audiences.md#5-what-is-not-known)
137. Practitioner reports not on a Meta page: lookalikes forced into suggestions, lookalikes phased out, and the 730-day purchase window. [05 §5](05-audiences.md#5-what-is-not-known)
138. Meta's own statement on the "Acquire new customers" lifecycle option. [05 §5](05-audiences.md#5-what-is-not-known)
139. Whether Advantage+ audience applies inside special categories (body of the v26.0 entry unread). [05 §5](05-audiences.md#5-what-is-not-known)
140. Whether EU privacy rules change lookalike delivery. [05 §5](05-audiences.md#5-what-is-not-known)
141. Independent, controlled comparisons of Advantage+ audience, lookalikes, broad targeting and retargeting for 2025 to 2026, and a retargeting-only holdout. [05 §5](05-audiences.md#5-what-is-not-known)
142. Whether Advantage+ audience performs better or worse for lagged incremental return. [05 §5](05-audiences.md#5-what-is-not-known)

### Creative (06)

143. How the content of an ad decides who sees it, and what Meta's similarity or "Creative diversity" measure is. [06 §5](06-creative.md#5-what-is-not-known)
144. A recommended number of ads per ad set, and how different ads must be. [06 §5](06-creative.md#5-what-is-not-known)
145. Any frequency level or wear-out time for an ad, and the baseline behind "Creative limited" and "Creative fatigue". [06 §5](06-creative.md#5-what-is-not-known)
146. Meta's definition of hook rate and hold rate, and any format benchmarks. [06 §5](06-creative.md#5-what-is-not-known)
147. Meta's own evidence for practitioner figures (20% test budget, 45% after four exposures, 16 ads per ad set). [06 §5](06-creative.md#5-what-is-not-known)
148. How delivery uses personas in creative audience pairing. [06 §5](06-creative.md#5-what-is-not-known)
149. Partnership ads: what happens when a creator revokes permission, and which objectives and placements they support. [06 §5](06-creative.md#5-what-is-not-known)
150. Whether the Ad Library shows the "AI info" label. [06 §5](06-creative.md#5-what-is-not-known)
151. Whether the Advantage+ creative opt-out persists when a duplicate is made (Meta's statement against agency reports). [06 §5](06-creative.md#5-what-is-not-known)
152. User-generated content and production cost benchmarks. [06 §5](06-creative.md#5-what-is-not-known)
153. Whether the Facebook Stories design page exists, and which Advantage+ creative controls are on by default. [06 §5](06-creative.md#5-what-is-not-known)
154. Voiceover translation: English to Spanish only (developer page) or three languages (creator). [06 §5](06-creative.md#5-what-is-not-known)
155. Andromeda rollout dates as stated by practitioners. [06 §5](06-creative.md#5-what-is-not-known)
156. Whether generative-tool figures from 2024 (1 million advertisers, 15 million ads, +7% conversions) have been updated. [06 §5](06-creative.md#5-what-is-not-known)

### Catalog and commerce (07)

157. The match rate below which catalog ad delivery stops or is limited (Meta gives only recommendations of 75% and 90%). [07 §5](07-catalog-commerce.md#5-what-is-not-known)
158. How the model chooses products for a person, and the weight of each event type. [07 §5](07-catalog-commerce.md#5-what-is-not-known)
159. A learning threshold for catalog ad sets. [07 §5](07-catalog-commerce.md#5-what-is-not-known)
160. Rate limits for the Feed, Batch and Diagnostics APIs, and hard caps on products and catalogs. [07 §5](07-catalog-commerce.md#5-what-is-not-known)
161. Whether product-group events count toward the variant-level match rate. [07 §5](07-catalog-commerce.md#5-what-is-not-known)
162. A review turnaround for data-source approval beyond "typically a few days". [07 §5](07-catalog-commerce.md#5-what-is-not-known)
163. Feed specifications for automotive, property and travel catalogs, and item types for apps, articles, services and activities. [07 §5](07-catalog-commerce.md#5-what-is-not-known)
164. Whether feed formats include XLSX. [07 §5](07-catalog-commerce.md#5-what-is-not-known)
165. Whether the hotel catalog milestones of 9 July and 10 August 2026 were completed. [07 §5](07-catalog-commerce.md#5-what-is-not-known)
166. Whether in-app checkout and virtual card numbers launched, as reported in March and June 2026. [07 §5](07-catalog-commerce.md#5-what-is-not-known)
167. Whether Product Browsing was switched on for existing ads on 28 October 2026. [07 §5](07-catalog-commerce.md#5-what-is-not-known)
168. The status of checkout-related Graph API endpoints after v26.0. [07 §5](07-catalog-commerce.md#5-what-is-not-known)
169. Offer ads: the Help Centre pages were not found, and one search snippet says they were deprecated in 2021 (unverified). [07 §5](07-catalog-commerce.md#5-what-is-not-known)
170. Independent controlled tests of Advantage+ catalog ads, prospecting against retargeting, product video against static, and collaborative ads. [07 §5](07-catalog-commerce.md#5-what-is-not-known)

### Leads and messaging (08)

171. The performance goals each Leads conversion location offers in Ads Manager. [08 §5](08-leads-messaging.md#5-what-is-not-known)
172. Whether lead value optimisation ("Maximise value of conversions") is available and what it requires. [08 §5](08-leads-messaging.md#5-what-is-not-known)
173. Whether a website-lead campaign can optimise for a deeper event or a sequence of events. [08 §5](08-leads-messaging.md#5-what-is-not-known)
174. The learning period for ordinary lead campaigns, and whether the 50-in-7-days rule applies to CRM funnel events. [08 §5](08-leads-messaging.md#5-what-is-not-known)
175. How the qualified lead estimates are modelled. [08 §5](08-leads-messaging.md#5-what-is-not-known)
176. The effect of each lead quality tool (phone verification, work email, conditional logic, higher intent, rich creative). [08 §5](08-leads-messaging.md#5-what-is-not-known)
177. Advantage+ leads: quality outcomes on a Meta page, since the figures are Meta averages relayed by press. [08 §5](08-leads-messaging.md#5-what-is-not-known)
178. Call ads: dated results for 2025 and 2026. [08 §5](08-leads-messaging.md#5-what-is-not-known)
179. Cost per qualified lead by sector, and independent cost benchmarks for click-to-WhatsApp and click-to-Messenger. [08 §5](08-leads-messaging.md#5-what-is-not-known)
180. Eligibility for Instagram Direct purchase optimisation, and for WhatsApp purchase and lead optimisation. [08 §5](08-leads-messaging.md#5-what-is-not-known)
181. The effect of follow-up speed on lead outcomes. [08 §5](08-leads-messaging.md#5-what-is-not-known)
182. Whether the 2026 lead-form features (sequenced events, preferred answers, address validation and others) exist as described. [08 §5](08-leads-messaging.md#5-what-is-not-known)
183. WhatsApp Status and marketing message performance, and the Multi-Advertiser Ads setting. [08 §5](08-leads-messaging.md#5-what-is-not-known)
184. Whether catalogue lead ads run on Instagram (one feature table says yes, another says not supported). [08 §5](08-leads-messaging.md#5-what-is-not-known)
185. The cost per quality lead from CRM-connected forms: 15% (Meta post) against 21% (vendor test). [08 §5](08-leads-messaging.md#5-what-is-not-known)

### App (09)

186. The App promotion performance goals and their conditions. [09 §5](09-app.md#5-what-is-not-known)
187. A learning threshold for app campaigns other than the general rule. [09 §5](09-app.md#5-what-is-not-known)
188. Whether manual app campaigns exist outside iOS 14.5 and later. [09 §5](09-app.md#5-what-is-not-known)
189. Whether Meta uses AdAttributionKit, and its timeline. [09 §5](09-app.md#5-what-is-not-known)
190. How late SKAdNetwork or AEM data appears in Ads Manager. [09 §5](09-app.md#5-what-is-not-known)
191. Meta's supported mobile measurement partner list and the event-mapping steps. [09 §5](09-app.md#5-what-is-not-known)
192. The retention window for app-activity custom audiences. [09 §5](09-app.md#5-what-is-not-known)
193. Performance evidence for Advantage+ catalog ads for apps, web-to-app flows, and iOS against Android cost. [09 §5](09-app.md#5-what-is-not-known)
194. Subscription events: whether trial-start or subscribe is the better optimisation event. [09 §5](09-app.md#5-what-is-not-known)
195. How Meta decides an install happened (first open or store confirmation). [09 §5](09-app.md#5-what-is-not-known)
196. Whether the Advanced Data Sharing setting and the SKAdNetwork 4 toggle exist as described. [09 §5](09-app.md#5-what-is-not-known)
197. Whether the 7-day and 28-day view windows changed for apps, as a vendor says (the API change is official). [09 §5](09-app.md#5-what-is-not-known)

### Measurement (10)

198. Whether every new ad set is pre-filled with the documented default attribution setting (Meta's definition of the Results metric names 7-day click, 1-day view and 1-day engagement), whether the default differs by objective, and whether 28-day click can be set. [10 §5](10-measurement.md#5-what-is-not-known)
199. Whether engage-through applies to every format and placement, and the full definition of "link click". [10 §5](10-measurement.md#5-what-is-not-known)
200. The date basis Ads Manager uses on screen for conversions. [10 §5](10-measurement.md#5-what-is-not-known)
201. The definitions of first versus all conversions, and when reported results become final. [10 §5](10-measurement.md#5-what-is-not-known)
202. How modelled conversions are produced and calibrated, and what share of reported conversions is modelled. [10 §5](10-measurement.md#5-what-is-not-known)
203. The attribution history before March 2026 (dates conflict between an AI answer, a social post and Meta's post). [10 §5](10-measurement.md#5-what-is-not-known)
204. Incremental attribution: method, eligibility, the 1 April 2025 data start, and whether it beats standard attribution. [10 §5](10-measurement.md#5-what-is-not-known)
205. Conversion Lift: a required or maximum duration, whether spend and conversion thresholds are hard or soft, and how groups are chosen. [10 §5](10-measurement.md#5-what-is-not-known)
206. Brand Lift and holdout results pages, which were not read. [10 §5](10-measurement.md#5-what-is-not-known)
207. Whether Meta uses predictive incrementality in a product. [10 §5](10-measurement.md#5-what-is-not-known)
208. Whether the public GeoLift-Legacy code matches what Meta runs today (its current package is not public); whether the US market geography was replaced or added to. [10 §5](10-measurement.md#5-what-is-not-known)
209. Meta's current MMM guidance (only 2019 read), and the Robyn interpretation section. [10 §5](10-measurement.md#5-what-is-not-known)
210. Whether Meta sets an acceptable gap between Ads Manager and other tools, and how to reconcile Google Analytics. [10 §5](10-measurement.md#5-what-is-not-known)
211. Meta definitions for MER, new-customer CAC and contribution margin, and benchmarks. [10 §5](10-measurement.md#5-what-is-not-known)
212. Whether Meta's claims that other methods undervalue it (47%; 31% and 1.45x) hold up; the white paper's date is given as two different months. [10 §5](10-measurement.md#5-what-is-not-known)
213. Independent measurement of on-device measurement and of incremental attribution. [10 §5](10-measurement.md#5-what-is-not-known)
213a. Whether any Meta mechanism reverses or corrects a Purchase (cancellation, refusal, refund) for ads measurement; the pages read describe none. [10 §5](10-measurement.md#5-what-is-not-known)
213b. Whether Conversion Lift can hold out a retargeting audience alone; the lift guide read describes no such design and the lift-metrics glossary page returned no text. [10 §5](10-measurement.md#5-what-is-not-known)
213c. Published cancellation and return rates for cash-on-delivery orders in Vietnam by category, Meta CPM by month for Vietnam, and the effect of Tết, 11.11 and 12.12 on Meta costs; none found. [10 §5](10-measurement.md#5-what-is-not-known)

### Diagnostics (11)

214. A frequency ceiling, a CPM or CTR alarm level, a conversion-rate floor, and a tolerance for gaps between Ads Manager and store orders. [11 §5](11-diagnostics.md#5-what-is-not-known)
215. How many days to wait before judging a launch or an edit. [11 §5](11-diagnostics.md#5-what-is-not-known)
216. A scaling step size, a stop rule, and what breaks at each spend level. [11 §5](11-diagnostics.md#5-what-is-not-known)
217. The definition and trigger of "learning limited" beyond result volume. [11 §5](11-diagnostics.md#5-what-is-not-known)
218. What drives an advertiser's CPM, and a seasonal CPM series with its sample. [11 §5](11-diagnostics.md#5-what-is-not-known)
219. Whether a scheduled budget change, duplicating an ad set, or pausing an ad set restarts learning. [11 §5](11-diagnostics.md#5-what-is-not-known)
220. The recommended audience size, and the time the daily spending limit resets. [11 §5](11-diagnostics.md#5-what-is-not-known)
221. A method to tell tracking loss from a real decline, and the meaning of error 2859002. [11 §5](11-diagnostics.md#5-what-is-not-known)
222. The footnote and guide behind the "up to 68%" claim, and the Performance 5 page. [11 §5](11-diagnostics.md#5-what-is-not-known)
223. An appeal or document window for a disabled account. [11 §5](11-diagnostics.md#5-what-is-not-known)
224. The method, sample and period behind the 28% and 17.8% claims. [11 §5](11-diagnostics.md#5-what-is-not-known)
225. Whether "Creative Limited" applies to new ads in the first 48 hours, as one vendor says. [11 §5](11-diagnostics.md#5-what-is-not-known)

### Policy and privacy (13)

226. Which standard events a restricted health or financial source loses; the financial list was not found. [13 §5](13-policy-privacy.md#5-what-is-not-known)
227. The date Meta began restricting health and wellness sources (quoted notices of 2024 and vendor reports of January 2025). [13 §5](13-policy-privacy.md#5-what-is-not-known)
228. The measured effect of data-source restrictions and of Limited Data Use on delivery and reporting. [13 §5](13-policy-privacy.md#5-what-is-not-known)
229. How Meta decides a category for a site, and how long a category review takes. [13 §5](13-policy-privacy.md#5-what-is-not-known)
230. Appeal success rates, the appeal window for disabled accounts, and the full list of rejection reasons. [13 §5](13-policy-privacy.md#5-what-is-not-known)
231. The text of the Ad Creative Generative AI Terms and State-Specific Terms, and who is liable for AI-made changes. [13 §5](13-policy-privacy.md#5-what-is-not-known)
232. Whether Meta's AI business assistant can change a campaign, and whether the Ads MCP server confirms activation on the server. [13 §5](13-policy-privacy.md#5-what-is-not-known)
233. The current Help Centre article on App Tracking Transparency, and any Meta opt-in rate. [13 §5](13-policy-privacy.md#5-what-is-not-known)
234. The EU and UK less-personalised ads article, UK consent text, and any measured EU effect of the 2026 model. [13 §5](13-policy-privacy.md#5-what-is-not-known)
235. Whether the certification field for customer lists still has a live meaning in special categories. [13 §5](13-policy-privacy.md#5-what-is-not-known)
236. Meta's 3% product browsing claim and the 6 October 2026 Creative Studio announcement (press only). [13 §5](13-policy-privacy.md#5-what-is-not-known)
237. Whether Meta appealed the 30 October 2026 healthcare class certification, and whether the 13 November 2026 dismissal was with or without leave to amend. [13 §5](13-policy-privacy.md#5-what-is-not-known)
238. Whether the developer transparency rule for ad-buying solutions (effective 3 February 2027) applies to the reader's agency or vendor. [13 §5](13-policy-privacy.md#5-what-is-not-known)
239. Whether Meta honours robots.txt under the paused preview. [13 §5](13-policy-privacy.md#5-what-is-not-known)
240. Whether the consent guide linked from the Business Tools terms has rules beyond the general requirement. [13 §5](13-policy-privacy.md#5-what-is-not-known)
240a. Vietnam: whether the buyer-side VAT and corporate income tax withholding reported by tax advisers for 2026 applies to advertisers; only search summaries were read. [13 §5](13-policy-privacy.md#5-what-is-not-known)

## 6. What is most likely to change next

- Pixel "Measure conversions on customer devices" is reported as on by default from 12 November 2026 (trade press). Meta's own article has no date, so confirmation of the start date and of the EU and UK exclusion is still open. [Section 3](#3-changes-reported-by-practitioners-and-not-confirmed-on-a-meta-page)
- The AI Features clause in the Commercial Terms is on hold on Meta's pages (read 30 November 2026), with no new date. Its effective date moved from 30 October to 20 November 2026 before that. [Section 3](#3-changes-reported-by-practitioners-and-not-confirmed-on-a-meta-page)
- API v27.0 (4 November 2026) changes lookalike location and turns on reach expansion for eligible new Sales ad sets. Other API versions follow about 90 days later, date to be confirmed. [Section 2](#2-official-timeline-of-platform-changes-2024--2026)
- The Catalog Batch API is deprecated from v27.0 (4 November 2026); integrations should move to the Catalog Items Batch API. [Section 2](#2-official-timeline-of-platform-changes-2024--2026)
- Legacy Advantage+ shopping and app campaigns are blocked from edits from v26.0 (29 July 2026), which lists no end date ("available until TBD"). Campaigns using the existing-customer cap are paused. [Section 2](#2-official-timeline-of-platform-changes-2024--2026)
- Manual placement selection is being removed for Sales, Leads and App promotion. Meta describes the rollout as gradual and gives no date. [Section 2](#2-official-timeline-of-platform-changes-2024--2026)
- PCA Unification (22 October 2026) lets campaign groups opt in at creation. The field cannot be changed after creation, so a group's choice is permanent. [Section 2](#2-official-timeline-of-platform-changes-2024--2026)
- Creative audience pairing (19 October 2026) moves age and gender to the creative level, with persona fields. Meta says it is opt-in per ad set. [Section 2](#2-official-timeline-of-platform-changes-2024--2026)
- Video ads in Instagram search results (6 October 2026) are rolling out gradually to eligible accounts. [Section 2](#2-official-timeline-of-platform-changes-2024--2026)
- Purchase-event custom audiences can be kept for 730 days, as reported from 18 May 2026, although no Meta page confirms it. Section 3 records the report. [Section 3](#3-changes-reported-by-practitioners-and-not-confirmed-on-a-meta-page)

## 7. December 2026 extension

On 5 December 2026 the knowledge base was extended to the whole funnel (modules 20–27) and each module 00–13 (except 12) received an update supplement (`NN-…-update.md`). In December 2026 (roadmap card M-10) the update files were folded into their modules, and each module's replaced statements are listed in its changelog section. Sources for the extension, all read between 1 and 5 December 2026:

| Kind of source | Tag | Facts | Sources |
|---|---|---|---|
| Meta Help Centre articles (read in a browser; facts and short quotes only) and developer documentation | [M] | 8,874 | 629 pages |
| Practitioners, agencies and trade press, including 29 trade-press reports dated 5 November to 4 December 2026 | [P] | 1,504 | 122 pages |
| Creator videos, summarised with NotebookLM | [S] | 449 | 18 topic summaries |
| Meta's business assistant (Meta AI), including 31 follow-up questions on contradictions and gaps | [A] | 451 | about 70 questions |

Sixty-two Meta developer documentation pages (for example the affiliate partnership API) show no content even to a signed-in visitor; they appear to be open only to approved partners and are not covered. Meta's business news page had no item newer than 27 October 2026 when checked on 5 December 2026, and the items on Meta's Newsroom since 5 November were consumer news. Dated changes found in this round are listed where they belong: in section 0 ("Changes since 1 December 2026") of each update supplement, and, for trade-press reports of the last four weeks, in [27-recent-changes](27-recent-changes.md). The open questions this round could not settle are in each supplement's "What is still not known" list and in section 5 of each new module.

## 8. Changelog

### 2026-12-23: playbook headings

| Date | Where | Earlier | Now |
|---|---|---|---|
| 2026-12-23 | 17, section 2.9 | Each incident playbook began with a bold line | Each begins with a heading with the same words, so it can be opened and linked on its own. No text or fact changed |

### 2026-12-23: three source links

Three `Sources:` numbers led to a page other than the one their fact was read from. The facts and the module text were right and have not changed. Each correct page was opened again on 2026-12-23.

| Date | Where | Earlier link | Now |
|---|---|---|---|
| 2026-12-23 | 22-placements-brand-safety F25 (value-rule criteria) | A page on lebesgue.io | [Value rules](https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/value-rules), Meta's developer documentation |
| 2026-12-23 | 25-admin-billing F286 (VNPay in Vietnam) | A page on easysellapp.com | [Accepted payment options for Meta ads](https://www.facebook.com/business/help/212763688755026), Meta Business Help Centre |
| 2026-12-23 | 26-ai-tools-automation F52 (in the source map; no `Sources:` line uses it) | A page on smartads.tech | [Ads that click to Messenger](https://developers.facebook.com/documentation/ads-commerce/marketing-api/ad-creative/messaging-ads/click-to-messenger), Meta's developer documentation |

### 2026-12-18: Marketing API limits (M-01 part 2)

The [limits reference](reference/limits.md) now carries 72 new rows and 41 re-checked rows from Meta's Marketing API pages (rate limiting, Graph API rate limiting and batch requests, async requests, ad account, campaign, ad set, ad, ad creative, ad creative link data, ad image, ad videos, custom audience, the Custom Audiences, Lookalike Audiences and Insights best-practice guides), read by web fetch on 2026-12-18. 61 new facts were added. 35 existing rows agree with the API pages and now cite them with the new check date. 6 rows now show both values, each labelled: ads, ad sets and campaigns per regular ad account (5,000 on the Help Centre and the ad and ad set references against 6,000 on the ad account reference; Meta does not say whether they count the same objects), the Full Access error rate (10% from the CRM page's permission table that still shows the replaced 1,500 calls, against 15% on the rate limiting page), the Batch API row (1000 requests per call in the async requests page's Batch API section, 50 per batched request under its Batch requests heading), and carousel child_attachments (video ads guide 2 to 10; link data page 2 to 5, or up to 10 with multi_share_optimized, which is one rule). Of the 72 new rows, 5 are the second value of such a pair. The other new rows are marked Marketing API. API values can differ from Ads Manager values; check the tool you are using. The link between "bulk" and "managed" ad accounts is our reading, tagged [I]. Meta Help Centre pages could not be read this way, and the fetch tool summarises pages, so doubtful figures were asked twice. [M]

### 2026-12-18: front-door freshness

Internal check of the front pages (the root README, this folder's README, module 16) against the current files. Every link resolves and every module, maths page and reference page is listed. No research fact was added.

| Date | Where | Earlier statement | Now |
|---|---|---|---|
| 2026-12-18 | README 2 and root README | Modules 00–11 and 13 add an eighth section, a changelog | Modules 24 and 25 have one too: 00–11, 13, 24 and 25 |
| 2026-12-18 | README 5 | The `research/` folder holds one folder per topic (`T00`–`T15`) with a file per kind of source | This shared copy holds only `facts.jsonl` and `source-maps/`; the per-topic notes stay in the owner's working copy, as the root README says |
| 2026-12-18 | README 4 | The fact counts of the original build and the December extension, with no total | Adds that `facts.jsonl` holds 20,165 facts on 2026-12-18, more than those counts add up to |
| 2026-12-18 | README 1 | No mention of the decision trees folder | Adds a Decision trees line pointing to `trees/README.md` |
| 2026-12-18 | 16 | No pointer to the look-up and maths pages; no note that modules 00, 12, 17, 19 and 20 to 27 have no section; no changelog | Pointer line, coverage note and a changelog added; no resource changed |

### 2026-12-18: runbook freshness

Internal check of every step and node of the project runbook (module 17) against the modules and pages it points to, after the changes since it was last checked (M-11, the module updates to 08, 09 and 10, the renumbering of modules 21 and 26, and the task indexes). Every link and section label resolves. The renumbering of modules 21 and 26 was checked: no Meta runbook citation is affected. Each step below was corrected only from text already in the library; no new fact was added. Pointers to the limits and settings pages, the maths pages and the task index were added where a reader of that step needs them.

| Date | Where | Earlier statement | Now |
|---|---|---|---|
| 2026-12-18 | 17, section 4.2, website purchase value optimisation timing | Agrees on the volume; no Meta page found for the waiting time | Agrees for the volume and the waiting time: the page says it may take a few weeks before the option can be selected (04) |
| 2026-12-18 | 17, section 4.2, WhatsApp purchase optimisation | Needs 10 or more purchase events in 30 days; no Meta page found | Conflicts with the Help Centre page: more than 5 purchase events in 30 days, Messenger only; the WhatsApp leads page needs at least 1 lead or purchase event; read the figure in the account (08 section 2.9) |
| 2026-12-18 | 17, section 4.2, Conversion Lift duration | At least 28 days; no Meta page found: treat as a lead to test | Agrees with Meta's set-up page as a recommendation, with a USD 5,000 minimum budget, not a requirement (10 section 2.7) |
| 2026-12-18 | 17, node A7, incident on iOS delays, the 6-month app project and section 5 | Meta's pages give no delay figure for Ads Manager; Meta gives no figure | Meta's SKAdNetwork reporting page states delays of at least 24 hours and dates results by when they reach Meta; the 24 to 48 and 24 to 144 hour figures stay third-party descriptions; no page says how soon AEM data appears (09 section 2.6) |
| 2026-12-18 | 17, 2.7 phase 8 | Lift guide: USD 5,000, 500 conversions, Event Match Quality above 5 | Adds the set-up page's recommended 28 days and USD 5,000, and the best-practices page's USD 10,000, 10% holdout and more than 500 total conversions; the guide figures say whether a test can be set up, the best-practice figures what a well-powered one needs (10 section 2.7) |
| 2026-12-18 | 17, node S5 and the placement-exclusion incident | A placement exclusion turns the Advantage+ label off, with no mention of the 2026 change | Adds that Meta is gradually removing ad-set placement selection for Sales, Leads and App promotion; check whether the account still offers it, and exclusions may then exist only at account level (03 section 2.4; reference/settings, Placements) |
| 2026-12-18 | 17, header, 2 intro, nodes 0.3, S7, S8 and section 7 | No link to the limits and settings pages, the maths pages or the task index | Pointers added to reference/limits, reference/settings, maths/learning-phase-stats, bid-strategy-maths, attribution and lift-tests, the maths README and the task index |

### Earlier changes

| Date | Where | Earlier statement | Now |
|---|---|---|---|
| 2026-12-16 | 5, items 205 and 208 | Conversion Lift duration not known; the GeoLift method and repository could not be read | Meta's set-up page recommends a minimum length, so only a required or maximum one is open; GeoLift is read from its public repository, renamed GeoLift-Legacy ([10 §2.8](10-measurement.md#28-geo-tests)) |
| 2026-12-18 | Modules 21 and 26, section 2 | Seven sub-sections of module 21 (2.6, 2.8 to 2.13) and ten of module 26 (2.2 to 2.4, 2.6 to 2.12) each had two headings with the same number | Renumbering only, no text changed: the second headings are now 2.14 to 2.20 in module 21 and 2.15 to 2.24 in module 26; the one link that used a second heading's number, in the task index, was updated |

### 2026-12-18: task-index freshness

Internal check of the [task index](task-index.md) against the modules and pages merged since it was written. All 75 entries were checked: every link and section anchor resolves (including the renumbered sub-sections of modules 21 and 26), and the settings and limits rows the entries name exist in the sections they link to. No entry needed a corrected answer. No research fact was added.

| Date | Where | Earlier statement | Now |
|---|---|---|---|
| 2026-12-18 | Task index, entries 27, 28 and 32 | No pointer to the settings rows filled by M-02 | Settings rows added: Advantage+ creative enhancements, Placements (default Advantage+ placements) and Product data |
| 2026-12-18 | Task index, entry 15 | Link label "Chats from traffic goals" | Label matches the heading, "Click to message from traffic goals" |

### 2026-12-18: settings reference gaps (M-02 part 2)

The [settings reference](reference/settings.md) now fills 19 more defaults and a few more options, and carries 10 new rows. Sources are Meta's Marketing API reference pages (campaign, ad set, ad, ad creative link data, creative features, basic targeting), read on 2026-12-18, plus facts already in the library that earlier rows had not cited. Defaults that come from an API page are marked "Marketing API" in the row. Defaults are given only where a cited fact calls the value a default; where two Meta pages disagree (the campaign bid strategy creation default) both are shown. Three rows that repeated under two names were merged (the on/off switch for ad sets and ads into the campaign row, and "Advantage+ setup" into "Advantage+"). Meta Help Centre pages could not be read this way: they return only their title, so Help Centre defaults still depend on the earlier research rounds.

### 2026-12-18: Help Center screen defaults (M-02 part 3)

39 Meta Business Help Center pages were read in a browser that is not signed in to Meta, looking for sentences that call a setting a default. No new default was found for any row marked "Not stated": the sentences that do say "default" (instant form type, Advantage+ catalogue ads on for promotions, Maximise number of calls for call ads, Advantage+ placements) were already in the library and in their rows. Two rows now also cite the Help Center page itself: Placements (Advantage+ placements selected by default) and Product data (on by default for Sales with a catalogue). Wording such as "automatically" or "pre-selected" did not fill any Default cell. No row contradicted a page. Count of rows with a default stays 54. [M]
