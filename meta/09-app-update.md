# 09 — App campaigns: December 2026 update

Verified on: 2026-12-05 · Supplement to [09 — App campaigns](09-app.md) (verified 2026-12-01) · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (2 statements that said something was not known corrected from platform pages)

**How to use this supplement:** read it after the module, or jump from a module section to the section with the same number here. It lists only what is new, changed or better supported since the module was verified.

## Summary of changes

- Section 2.7: from 4 November 2026 Meta began labelling previously unlabelled view-through claims as "engaged views" for iOS app installs measured through Aggregated Event Measurement (AEM); a partner reports Meta does not expect this to change Ads Manager reporting `[P]`.
- Section 2.7: AEM view-through counts events within 1 day after an impression, and a partner states Meta supports up to 1 day of view-through for install events; re-engagement campaigns using AEM report with 1-day attribution `[M]` `[P]`.
- Section 2.6: Meta's SKAdNetwork reporting page now gives a delay figure of at least 24 hours, dates results by when they reach Meta, and says modelling is not used for campaigns with a single ad or ad set `[M]`.
- Section 2.6: SKAdNetwork 4.0 is rolling out gradually; A/B tests run only at campaign level, and Ads Manager shows only the first postback (the Insights API reports later windows as coarse values) `[M]`.
- Section 2.1: the App Events API has an event-name cap of 1,000 per app, plus rules on the ad-tracking opt-out flag, server-side calls, de-duplication and hashing `[M]`.
- Section 2.4: value sets are completed (at least 4 consecutive, non-overlapping ranges, each using an event slot out of 63), with the effect on ROAS reporting and eligibility numbers such as 15 in-app purchases in 7 days `[M]`.
- Section 2.3: API rules for app ads on Threads (both `instagram` and `threads` publisher platforms, the `threads_stream` placement); playable ads show as video there `[M]`.
- Section 2.8: Meta states that its attribution window is generally larger than most measurement partners', which can explain higher install counts in Ads Manager; D2 and D7 retention need the 7-day or 28-day windows `[M]`.
- Section 2.5: for website campaigns on iOS 14.5 or later, no AEM setup steps are needed; a vendor says AdAttributionKit has no meaningful production adoption yet `[M]` `[P]`.
- Section 2.12 (new): a guide for automotive ads requires three events: Search, ViewContent and AddToWishlist `[M]`.
- Section 2.6: a Meta AI answer says SKAdNetwork configuration is no longer needed; no Meta page read says this and the SKAdNetwork pages say otherwise `[A]`.

### New terms

- [**value set**](14-glossary.md#value-set): a group of at least four distinct purchase ranges, each with a minimum and maximum, that lets Meta see roughly how big a purchase was when exact amounts are hidden `[M]`
- [**AEM view-through**](14-glossary.md#aem-view-through): crediting an install to an ad someone saw but did not tap, counting events within 1 day after an impression `[M]` `[P]`
- [**App Events API**](14-glossary.md#app-events-api): Meta's older programming interface that lets an app's server send in-app events to Meta, no longer recommended for new integrations `[M]`

## What changed, section by section

### 0 Changes since 1 December 2026
**Module section:** [09 — App campaigns, all of section 2](09-app.md) · **What changed:** new rules and limits, one change to reporting wording, one new section

Meta's pages and the trade sources below were read again for this supplement. Most Meta pages carry no change date, so the table says "not dated" rather than guessing. Where an item says "new to the module", the module did not record it; that does not prove Meta changed the page after 1 December 2026.

| Date | What changed | Where it matters (module section) | Tag |
|---|---|---|---|
| 27 October 2025 | A measurement partner (Singular) began rolling out **view-through** results for iOS app promotion campaigns that qualify for Aggregated Event Measurement (AEM), reporting up to 1 day of view-through for install events. | 2.7 | `[P]` |
| 4 November 2026 (expected finished by end of November 2026) | Meta began labelling view-through claims that had no label as **engaged views** for iOS app installs measured through AEM. A qualifying engaged view is a video view of at least 5 seconds followed by an app conversion with no click. Meta does not expect the relabelling to change Ads Manager reporting. A partner (Branch) reported this on 9 November 2026. | 2.7 | `[P]` |
| Not dated | An app can have at most 1,000 different app event names; after that no new event types are logged. | 2.1 | `[M]` |
| Not dated | The app's own ad-tracking opt-out setting must persist across launches; for opted-out users the install or conversion event is used for reporting only, not for optimisation. | 2.1, 2.5 | `[M]` |
| Not dated | Meta is rolling out support for SKAdNetwork version 4.0 gradually, so some accounts may not have it. With 4.0, A/B tests are available only at campaign level, and Ads Manager shows only the first postback. | 2.6 | `[M]` |
| Not dated | SKAdNetwork reporting delays are at least 24 hours, and results are dated by when they reach Meta. | 2.6 | `[M]` |
| Not dated | Meta states that its attribution window is generally larger than most mobile measurement partners', which can explain higher install counts. | 2.8 | `[M]` |
| Not dated | API rules for app ads on Threads (placements, creative fields, unsupported formats). | 2.3 | `[M]` |
| Not dated | A new page lists three required events for automotive ads (Search, ViewContent, AddToWishlist). | 2.12 (new) | `[M]` |
| Not dated | A Meta AI answer says app promotion campaigns no longer need SKAdNetwork event configuration and get near real-time reporting. No Meta page read says this, and pages below say SKAdNetwork is configured in Events Manager. | 2.6 | `[A]` |

Sources: F1–F3, F11, F12, F15–F17, F19, F110–F111, F131, F141, F145, F14, F53, F161

### 2.1 What has to exist before a campaign can optimise
**Module section:** [09 — App campaigns, section 2.1](09-app.md) · **What changed:** new rules (App Events API limits, test steps, product-media events, event slots)

The module explains the four prerequisites and says the **App Events API** (Meta's older programming interface that lets an app's server send in-app events to Meta, instead of the app's code doing it) is no longer recommended for new integrations. This supplement adds the rules that still apply to anyone running it or inheriting it.

#### Limits and privacy rules on the App Events API
- **Event-name cap.** An app can have at most 1,000 different event names. When the cap is reached, no new event types are logged and logging can return an invalid-parameter error `[M]`. Why this matters: every free-text event name you invent (for example one per product or per screen) uses one of the 1,000 for good, so keep names few and put variable detail in parameters `[I]`.
- **Ad-tracking opt-out.** Each event must carry `advertiser_tracking_enabled` (1 = person allows ad tracking on iOS 14.5+, 0 = not). The app must fetch the person's setting and send it so Meta can decide whether the data may be used for optimisation or conversions. An in-app opt-out must persist across app launches. For an opted-out person, Meta uses the install or conversion event for reporting only, not for optimising delivery `[M]`. Meta also says it uses partner event data for ad reporting, fraud detection and product improvement but does not use data about an opted-out individual to personalise that person's ads `[M]`. Older iOS versions (before iOS 6) default the flag to 1 `[M]`.
- **Server rules.** Before calling the API you need the advertiser ID (Android advertising ID or Apple IDFA). The app access token must stay on the server, never in the client app. Server-to-server calls must send the device's IP address in the `X-Forwarded-For` header `[M]`. Conversion events use `event=CUSTOM_APP_EVENTS`, and every individual event sets `advertiser_tracking_enabled` `[M]`.
- **Which campaigns receive the claims.** Cross-campaign app-event claims are sent unless the campaign objective is mobile app install or mobile app engagement `[M]`.
- **Install de-duplication.** Report only one install per user and de-duplicate at ID and user level. De-duplication of events uses `event_id` together with `event_name`; an inaccurate `event_id` can cause real conversions to be dropped as duplicates `[M]`.
- **Hashing and formats.** All user data must be SHA256-hashed (a one-way scrambling that turns text into a fixed code) or Meta ignores it. Normalise before hashing: phone digits only with country and area code; first name lower-case letters; gender `f` or `m` or blank; birth date digits as year, month, day; city lower-case with spaces removed; state a lower-case two-letter code; ZIP digits only; country a lower-case two-letter code. `external_id` can be any unique advertiser ID such as a loyalty or user ID `[M]`.
- **Device information (`extinfo`).** If used, all values are required, comma-separated in the indexed order; the version value is `a2` for Android and `i2` for iOS `[M]`. Mobile cookies must not be used for retargeting, and the attribution parameter that carries a mobile cookie works only for Android and iOS earlier than iOS 6 `[M]`.
- **Purchase and subscription fields.** `fb_mobile_purchase` uses item count, content type, content ID and currency, with the purchase price as the value to sum; Subscribe uses order ID and currency with the subscription price. Currency is required whenever a value to sum is sent, and must be an ISO 4217 code such as EUR, USD or JPY `[M]`. A product object inside `fb_content` needs `id` and `quantity` `[M]`. `fb_payment_info_available` is 1 for yes, 0 for no `[M]`.

Worked example of the cap: an app that logs one custom event per product page, with 1,200 products, would hit the cap after 1,000 products and fail to log the other 200 `[I]`. Logging one `ViewContent` event with the product ID as a parameter uses a single name.

#### Testing events
Open Events Manager, click Data sources (left side), pick the data source by name and ID, click Test events, and for an app select the App channel; then open the app on a phone and use it so the events appear in the Test events tab `[M]`.  The tool checks that app and browser events are configured and received correctly `[M]`. See 2.12 for how long test data stays and what clearing it does.

#### Event slots and priority IDs
Up to 63 individual or bundled app conversion events can be configured, each defined by a priority ID from 1 to 63; the cap is 8 events per domain on the web side `[M]`. A value set (2.4) consumes at least four of the 63 slots. A purchase event with five value ranges counts as five events, not six, because the purchase event itself is not counted `[M]`. The module's worked example (10 events + 5 ranges = 15 slots) matches this rule.

#### Catalogue ("product media") ads in apps
Ads that show products need: a catalogue in Commerce Manager (inside a business portfolio) holding the products to advertise; a Meta pixel on the website with the required events; and, for a mobile app, the Meta SDK with the required app events. The pixel or SDK must be connected to the catalogue `[M]`. Three app events are required: view a product, add to basket, purchase. Their SDK names are `FBSDKAppEventNameViewedContent`, `FBSDKAppEventNameAddedToCart`, `FBSDKAppEventNamePurchased` on iOS and `EVENT_NAME_VIEWED_CONTENT`, `EVENT_NAME_ADDED_TO_CART`, `EVENT_NAME_PURCHASED` on Android `[M]`. The module lists the `FB_MOBILE_*` names used by the testing tool; the two sets are the code constants versus the event names the tool displays `[I]`. If you use a measurement partner, it must pass these events on to Meta `[M]`.

If registration, SDK or ad-account connection requirements are not met, the ad optimises for link clicks and the install metric shows zero results `[M]` (the module already says the fallback exists).

Sources: F1–F3, F21–F24, F26–F30, F32–F36, F38–F39, F40, F42–F43, F47–F49, F93–F94, F123, F169–F193, F233

## Practitioner evidence on these changes

#### What must exist before a campaign can optimise
One vendor-relayed claim contradicts the module's learning figure, and nothing official supports it.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendors relayed by a trade site (PPC Land), page dated 23 September 2026; the vendor reports are from June 2024 | Meta's learning threshold fell to 10 events for purchase and app install campaigns | Vendor reports; Meta published no documentation for it | Disagrees with the module, which gives about 50 results in the week after the last significant edit as Meta's figure. Treat 10 as unconfirmed. |
Sources: F51

#### Advantage+ app campaigns and value optimisation
Agency playbooks give budget and creative starting points; Meta's own announcement figures are single-source and not a controlled test.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Admiral Media (agency), 2026 framework | Baseline stage: two Advantage+ App Campaigns at EUR 300 to 1,000 per day each, with 4 to 6 creative concepts per campaign | Opinion; no sample or period | Meta gives no such figures |
| Admiral Media, 2026 | Scale stage: 70% of budget in Advantage+ App Value campaigns with minimum-ROAS bidding from month 4; elsewhere 60 to 80% of total budget in Advantage+ once proven, manual Value campaigns taking the rest | Opinion; no sample | Meta advises gradual change for ROAS-goal campaigns (see 2.4) |
| Meta announcement, 3 November 2025, relayed by trade press (PPC Land) | Value optimisation gave 29% higher ROAS than optimising for conversion volume; Meta says the 29% comes from internal experiments and similar results are not guaranteed. An earlier 4 June 2025 expansion was reported at 12% | Meta internal result; app and gaming advertisers, global | The module already records 29% and 12%; the addition is Meta's own caveat |
| FunPlus UA manager and Banditos Studio, quoted in the same announcement | FunPlus said value optimisation was over 20% better than volume; Banditos put 85% of its Meta user-acquisition budget into value optimisation over 90 days for one RPG title | Single advertisers, not controlled tests | Illustrative only |
| Same article | Value optimisation does not support campaigns already using ROAS goals, bid caps, or maximise-value goals alongside other manual bid strategies | Meta documentation as cited by the article; not checked against a Meta page | Unverified here; check the live page before relying on it |
| Same article, example from Meta's announcement | 10 purchases at USD 9.99 versus 15 at USD 1.99 shows value optimisation favours revenue over purchase count | Illustrative example | Already in the module |
Sources: F58–F60, F91, F118, F283, F285–F288

#### Optimising for installs, app events or value
Agency numbers for when to move up the ladder and what costs to expect; none are Meta figures and none give samples.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Admiral Media (agency), 2026 | Moving from install bidding to value optimisation typically needs 30 to 50 weekly purchase or subscription events per campaign; below roughly 30 to 50 weekly conversions per ad set, value optimisation without a ROAS floor usually beats Target ROAS | Opinion; the same article also says 30 to 50 per ad set elsewhere | Meta's app minimum is 15 purchases in 7 days to select value; Meta gives no separate Target ROAS figure |
| Same | Target ROAS can follow value optimisation once cohort ROAS has been steady for 21 days; exit test: hit or beat target ROAS at current spend for 14 consecutive days | Opinion | No Meta equivalent |
| Same | Raise spend 20 to 30% every 4 to 7 days on winners, watching cohort ROAS not blended ROAS; apply increments to ad sets, not campaigns | Opinion | Both true under different conditions: Meta advises, for ROAS-goal campaigns, a budget that does not limit delivery, at least three weeks before scaling, gradual raises and bid changes only after one week |
| Same | Exiting learning (30 to 50 events per ad set) typically takes 3 to 10 days at a proper budget; CPI and D7 ROAS stabilise around weeks 2 to 3; baseline can advance when CPI stays within plus or minus 15% week over week; CPI should not rise more than 15 to 25% as budget scales | Opinion | Meta says ad sets usually exit learning after about 50 results in the week after the last significant edit; value optimisation learning typically lasts at least a week. The agency's 3 to 10 days is its own estimate |
| Same | Benchmarks after learning, Tier 1 Western markets (US, UK, Germany, France), blended Advantage+ and manual: eCommerce apps CPI EUR 2 to 6, D7 ROAS 0.50 to 1.20, D30 ROAS 1.30 to 2.50; health and productivity subscription CPI EUR 3 to 8, D7 0.15 to 0.30, D30 0.45 to 0.70; dating CPI EUR 2 to 6, D7 0.20 to 0.40, D30 0.55 to 0.85; casual gaming CPI EUR 1 to 4, D7 0.10 to 0.25, D30 0.35 to 0.55; mid-core gaming CPI EUR 4 to 12, D7 0.15 to 0.35, D30 0.55 to 0.90; fintech CPI EUR 5 to 20 (focus on cost per lead, no D7 target) | Agency analysis of live campaigns | Meta publishes no category benchmarks. D7 means return after 7 days, D30 after 30 `[I]` |
| Same | Meta blended CPI about 20 to 35% below Google UAC in most Western markets (subscription and consumer apps); Meta takes 40 to 70% of paid install volume for most such apps | Agency portfolio data; period and region not given | No official comparison |
| Same | Creative: test one variable per ad set; retire the bottom 25% of creatives weekly; 40 to 80 new variants a month at EUR 30K to 250K spend, 150 to 300 at EUR 500K+; top 20% of creatives drive 80% of cost-efficient installs; fatigue after 10 to 14 days on frequent placements; creative-stage exit test: at least three creatives with CPI 30% below baseline, stable over 14 days | Opinion; the 80/20 split comes from analysis across 150+ mobile brands, period not given | Meta gives no creative volume rule |
| Same | Quarterly incrementality tests separate true Meta lift from organic and retargeting overlap | Opinion | Not covered by Meta's pages read |
| Singular (vendor) webinar Q&A, 24 March 2026 | Meta's Ads Manager reports modelled conversions from its own attribution logic, while MMPs measure cross-channel installs and downstream events | Vendor; Meta and MMP differences | Agrees with 2.8 |
Sources: F83, F88–F90, F92, F254–F258, F259–F263, F264–F265, F271–F281, F282, F284

#### Why iOS is different
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Admiral Media (agency), 2026 | IDFA (Apple's advertising ID) opt-in hovers around 25% in 2026 | Opinion; no source cited | The module only has 2021 opt-in figures (historical); Meta publishes no 2026 opt-in rate |
| Admiral Media, no period given | Scaling iOS in the United States: +1,253% iOS revenue and +824% iOS active subscriptions | Agency case study; one client | Illustrative; cannot be generalised |
| Singular (vendor), 24 March 2026 | SKAdNetwork 4 still main framework; AdAttributionKit has no meaningful production adoption | iOS apps | Meta says nothing on AdAttributionKit in pages read |
Sources: F99, F117, F119, F291

#### SKAdNetwork
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Admiral Media (agency), 2026 | Exit test for a measurement set-up: conversion-value mapping should match server-side revenue within 5% | Opinion; no sample | Meta gives no such test |
| Admiral Media, 2026 | Advertisers who configure AEM priority events, SKAdNetwork value mapping and server-side APIs usually recover 70 to 90% of pre-ATT measurement accuracy | Opinion; no sample | No Meta figure |
| Singular (vendor), 24 March 2026 | SKAdNetwork 4 is still the main Apple framework for most advertisers and networks | iOS apps | Consistent with Meta rolling out 4.0 |
Sources: F115–F116, F119

#### Aggregated Event Measurement for apps
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Branch (MMP, vendor), 9 November 2026 | Engaged-view labelling from 4 November; eligibility, set-up and delay guidance as in the list above | Vendor help page; iOS AEM | Meta's own page for this labelling was not found |
| Singular (vendor), 21 October 2025 | Began view-through results for AEM-eligible iOS app promotion on 27 October 2025; Meta supports up to 1 day of view-through for installs under AEM | Vendor blog quoting Meta | Consistent with Meta's 1-day view-through definition |
Sources: F15–F19, F131–F142

## Field hypotheses (untested)

#### What must exist before a campaign can optimise
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video (How to connect app to Meta ad account in 2026), via NotebookLM `[S]` | To track app performance, assign app assets in Events Manager and link the ad account before launching | In Events Manager, check the app is listed and linked to the ad account before the campaign | Meta's pages say the app must be registered with Meta and connected to the ad account for installs to be attributed (see 2.4) |
| Meta AI answer `[A]` | Deferred deep linking requires Facebook SDK integration and is used for Mobile App Install ads | Open the Meta help article on app deep links and compare | Consistent with the module's 2.9 on deep links; not independently verified |
Sources: F52, F50

### 2.3 Advantage+ app campaigns
**Module section:** [09 — App campaigns, section 2.3](09-app.md) · **What changed:** new feature rules (Threads app ads via the API) and more evidence on value optimisation

The module records that app ads became available on Threads on 17 February 2026 and describes the unified Advantage+ campaign. What it does not give are the technical rules for creating a Threads app ad.

#### Threads app ads: API rules
1. In the ad set, include both `instagram` and `threads` under `publisher_platforms` and use the `threads_stream` placement. The Instagram stream placement must also be selected `[M]`.
2. In the creative's `object_story_spec`, include both `instagram_user_id` and `threads_user_id` `[M]`.
3. A successful creation request returns the new ad creative ID `[M]`.

What is supported: mobile app install and app engagement ads; not desktop app install ads. Playable app ads (interactive demo ads) are not supported on Threads and are shown as video ads instead `[M]`. Decision it drives: if your app campaign includes a playable creative, expect its Threads delivery to be video, so make sure the video version is a good ad on its own `[I]`.

Sources: F53–F57, F168

#### Advantage+ app campaigns and value optimisation
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video (Copy This Meta Ads Campaign Setup for App Installs), via NotebookLM `[S]` | Manual app campaigns can exclude ages under 25 at ad-set level, while Advantage+ campaigns need account-level app settings (minimum age) | Open the ad set targeting for each type and look for the age control | Both true under different conditions: Meta's page for iOS 14.5+ app promotion says manual set-up is not supported there, so the manual age control can apply only outside iOS 14.5+ |
| Same video `[S]` | Starting manual app install campaigns with 3 to 5 creatives per ad set is ideal because Meta concentrates spend on one or two | Run 3 to 5 creatives and read spend share per ad | Meta gives no creative count for app ad sets |
Sources: F61, F20

### 2.4 Optimising for installs, app events or value
**Module section:** [09 — App campaigns, section 2.4](09-app.md) · **What changed:** number added (web value-set rules, website thresholds), new rule (value-set limits, ROAS reporting effect), more evidence

The module covers value optimisation for apps, value sets under SKAdNetwork and the app eligibility numbers. Several facts below add conditions or cover web events.

#### Value sets, completed
A **[value set](14-glossary.md#value-set)** is, in plain words, a group of price bands that lets Meta see roughly how big a purchase was when it cannot see exact amounts. Precisely, it is at least four distinct purchase ranges, each with a minimum and a maximum value `[M]`.

| Rule | Value |
|---|---|
| Minimum ranges | 4 distinct ranges; custom value sets need at least 4 ranges per event, event bundle and currency |
| Shape | Consecutive and not overlapping |
| Web events | Range count can be adjusted from 4 up to 8 per event; the ranges themselves cannot be customised |
| App events | Ranges can be customised, but only if the SKAdNetwork app event configuration is customised; otherwise they are set automatically |
| Slots | Each range uses one event slot; a value set takes at least four of the 63 priority IDs |
| Where available | Website purchase events prioritised in the AEM configuration; app purchase events prioritised in the SKAdNetwork configuration; value sets need not be enabled for app events sent through AEM |
| Reuse | The same range can be used across purchase events or bundles, but then falls in different value sets |
`[M]` for all rows. More ranges may make measurement more precise `[M]`, at the cost of slots `[I]`.

**Why this affects ROAS reporting.** If value optimisation is off, Meta may be unable to report return on ad spend (ROAS) for people who may not have given App Tracking Transparency (ATT) permission; if it is on, Meta may be able to report ROAS for events on all iOS 14 devices `[M]`. Using maximise value of conversions for an event outside the iOS 14.5 priorities, without turning it on, may stop reaching people who did not give ATT permission `[M]`. For SKAdNetwork, the steps are: turn maximise value on in Events Manager, enable a value set per purchase event to maximise, and also turn it on in the app event configuration for SKAdNetwork; events sent through AEM do not need it `[M]`. It needs at least four value ranges and an eligible integration so Meta has data to set a value set; results then show in the ROAS column `[M]`.

Worked example: a purchase event with five ranges plus three other bundled events uses 5 + 3 = 8 of 63 slots `[I]`.

#### Eligibility numbers by event type
| Goal | Minimum, as Meta states | Window |
|---|---|---|
| Website conversions (standard and custom events), value optimisation | At least 100 conversion events with at least 5 distinct values (recommended) | Past 14 days |
| Website conversions, predicted lifetime value (pLTV) | At least 100 conversion events per week with at least 5 distinct values | Past 28 days |
| In-app purchase value | At least 15 in-app purchases with values | Last 7 days |
| In-app ad impression value | At least 15 impressions with at least 2 distinct values | Last 28 days |
`[M]`. pLTV has its own separate requirements. App events must be configured in Events Manager with maximise value turned on, and the conversion event must send both value and currency `[M]`. After the requirements are met, it can take a few weeks before the maximise-value goal can be selected `[M]`. An active integration is required: Conversions API, Meta pixel, Facebook SDK or a mobile measurement partner `[M]`. Reported conversions in Ads Manager may look as if they meet the thresholds before the system has enough usable data, because events with partial or missing data may not count `[M]`. To keep optimising for value on iOS 14.5+ people, switch it on in the SKAdNetwork event configuration `[M]`.

#### Where the numbers come from, and the 30-day endpoint
The attribution endpoint (the server interface that returns installs and conversions) returns results based on ad clicks within 30 days `[M]`. Ads Manager reports use a 1-day view through 28-day click model, so figures can differ between the two `[M]`. Setting `consider_views=TRUE` returns view-through attribution for installs within 1 day of an impression `[M]`. For iOS 14+ install campaigns using Meta's attribution, reporting uses 1-day or 7-day click, depending on the setting `[M]`. Installs are attributed only if the app is registered with Meta and connected to the ad account `[M]`.

Sources: F4, F5, F10, F41, F62–F77, F80–F87, F95, F98, F106, F157, F238–F244, F247–F248

#### Optimising for installs, app events or value
Creator-video claims (via NotebookLM summaries); treat as claims to test.
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video (Copy This Meta Ads Campaign Setup for App Installs) `[S]` | Meta recommends 50 conversion events per ad set per week for the algorithm to work well | Count weekly events per ad set against 50 | Matches Meta's general 50-results learning figure |
| Same `[S]` | An initial setup with a USD 10K budget should consolidate into one campaign and one ad set; add ad sets only at enough volume, such as 100 trials per week per ad set at USD 20 per trial | Compare one versus split structure on the same total budget | Consistent with Meta's consolidation advice; the numbers are the creator's |
| Same `[S]` | Meta optimises for only one event and has visibility only up to that milestone | Check the single optimisation event in the ad set | Consistent with the module's one-event API form |
| Same `[S]` | Optimising for cheap cost per trial often targets 18 to 24 year olds who convert poorly for USD 60 to 70 a year products; tracking 3 to 5 early-funnel signals is enough as a value proxy | Break down results by age against paid conversion | Account data from one source |
| Same `[S]` | Video creatives scale on Instagram Reels with younger users; static images on Facebook Feed with older users | Placement and age breakdown by creative format | No Meta statement |
Sources: F20, F292–F298

### 2.5 Why iOS is different
**Module section:** [09 — App campaigns, section 2.5](09-app.md) · **What changed:** new rule (web AEM needs no setup), more evidence

#### What the pages now say
- For website conversion campaigns aimed at iOS 14.5 or later, no setup steps are needed to use AEM. Older advice to configure AEM to keep iOS delivery is outdated `[M]`. The module's section is about apps; if you read older guides for a mixed web-and-app business, this changes the web half.
- As more devices update to iOS 14 or later, audiences built from app activity, and website and app connections, may shrink. Suggested alternatives: a broad inclusion audience or targeting expansion. Creating an iOS 14+ campaign may require changes to ad accounts, campaigns and ad sets `[M]`.
- `advertiser_tracking_enabled` is 1 if the person enabled ad tracking on an iOS 14.5+ device, 0 if disabled `[M]`. See 2.1 for what Meta does with the setting.
- Meta's iOS 14+ install reporting under its own attribution uses 1-day or 7-day click per the chosen setting `[M]`.
- AdAttributionKit (Apple's newer attribution framework): the module notes that no Meta page read states Meta's support, and that is still the case. One vendor (Singular, March 2026) says there is no meaningful production adoption of Apple's AdAttributionKit yet, and that SKAdNetwork 4 is still the main Apple attribution framework for most advertisers and networks `[P]`.

Sources: F93, F95–F98, F119, F245–F246, F291

#### Why iOS is different
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video (Copy This Meta Ads Campaign Setup for App Installs) `[S]` | On iOS, deep-funnel events such as trial-to-paid cannot be tracked in Ads Manager because of SKAdNetwork limits | Look in Ads Manager for the later event on an iOS SKAN campaign; compare with your MMP | Partly supported: Meta says SKAdNetwork limitations apply to installs and other app events on iOS 14+ |
Sources: F120, F46

### 2.6 SKAdNetwork
**Module section:** [09 — App campaigns, section 2.6](09-app.md) · **What changed:** number changed (a Meta delay figure now exists), new rules (reporting scope, postbacks, tests)

The module says Meta's pages give no delay figure for Ads Manager and that SKAdNetwork (Apple's delayed, thresholded reporting system) results arrive late. Meta's SKAdNetwork reporting page now supplies figures, and more.

#### What Meta says about SKAdNetwork reporting
| Topic | What Meta says | Tag |
|---|---|---|
| Delay | Reporting has delays of at least 24 hours | `[M]` |
| Dating of results | Results are dated by when they reach Meta, not when they occurred | `[M]` |
| Level | Apple reports to Meta aggregated at campaign level; statistical modelling may be used to estimate results at ad set and ad level | `[M]` |
| Modelling limits | Modelling is not used when the campaign has only a single ad or ad set; creative-level reporting is not supported when an ad has more than one creative element | `[M]` |
| Attribution windows | SKAdNetwork does not support 1-day, 7-day or 28-day click or view windows, so results use the SKAdNetwork window | `[M]` |
| Version 4.0 | Meta is rolling out SKAdNetwork 4.0 gradually, so some accounts may not have it | `[M]` |
| A/B tests under 4.0 | Only at campaign level, not ad set or ad level | `[M]` |
| Postbacks in Ads Manager | Only the first 4.0 postback, which carries a fine conversion value, is included. The first postback with a coarse value, and the second and third postbacks, are not | `[M]` |
| Postbacks in the Insights API | Events received in the second and third postback windows are reported as coarse conversion values in Meta's Ads Insights API | `[M]` |
| What it does not touch | Reporting for Android and iOS 13 and below does not depend on SKAdNetwork data; limits do not apply to impressions and link clicks or to AEM campaigns. Limits do apply to installs and other app events for iOS 14+ SKAdNetwork campaigns | `[M]` |

The two postback rows can look contradictory. They concern different surfaces: Ads Manager excludes the second and third postbacks, while the Insights API (the reporting interface for scripts) reports those windows as coarse values. The pages do not explain further, so check both surfaces in your account `[I]`. What the reader should do differently: do not judge a SKAdNetwork 4.0 campaign's later-stage events in Ads Manager (only first-window fine values appear there), and give results at least a day before reading them. The module's advice not to judge a campaign on its first two days stands, now with a Meta-stated floor of 24 hours `[I]`.

**Set-up and slots.** To use SKAdNetwork for iOS 14+ app promotion, prepare the app setup first, then configure SKAdNetwork in Meta Events Manager `[M]`. Each value range uses one event slot, so turning on value optimisation uses at least four `[M]`. Value set ranges are set automatically unless the SKAdNetwork app event configuration is customised `[M]`. The conversion event must send both a value and a currency `[M]`. Under SKAdNetwork the attribution setting for iOS 14+ install campaigns is reported as From Apple's SKAdNetwork `[M]`. Value sets are available for app purchase events prioritised in the SKAdNetwork configuration `[M]`.

**Campaign ID limit.** A Meta AI answer says the figure of 9 is Apple's SKAdNetwork campaign ID limit per app, separate from Meta's Ads Manager limit `[A]`; the module already gives Meta's developer-page figure of 9 SKAdNetwork campaigns per app ID, and the new answer is explanation, not confirmation.

Sources: F11–F13, F45–F46, F100–F113, F114, F130, F250–F251

#### SKAdNetwork
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video (Copy This Meta Ads Campaign Setup for App Installs), account data via NotebookLM `[S]` | SKAdNetwork under-reports app trials by 40% or more against the actual uplift in product analytics | Compare Ads Manager trial counts with your product analytics for the same iOS cohort | Meta says only that results are delayed, aggregated and sometimes modelled |
| Same `[S]` | Even with Meta's modelling, under-reporting is still 10 to 20% | Same test; compare before and after modelled results | Meta does not publish error rates |
| Same `[S]` | Deep-funnel events such as trial-to-paid cannot be tracked in Ads Manager on iOS | See 2.5 | Partly supported |
| Meta AI answer `[A]` | App promotion campaigns no longer need SKAdNetwork event configuration and get near real-time reporting with 1-day and 7-day click attribution | Check Events Manager for the SKAdNetwork configuration page and the reporting delay | Disagrees with Meta's SKAdNetwork pages above (configuration in Events Manager, at least 24 hours delay, no 1-day or 7-day windows). The 1-day and 7-day click figures resemble the AEM rules in 2.7, so the answer may be describing AEM `[I]` |
Sources: F14, F120–F122

### 2.7 Aggregated Event Measurement for apps
**Module section:** [09 — App campaigns, section 2.7](09-app.md) · **What changed:** new feature (engaged-view labelling, AEM view-through), new rules on eligibility and re-engagement

Reminder: **Aggregated Event Measurement** (AEM) is Meta's privacy-limited measurement for iOS 14.5+ people who declined tracking. This supplement adds **AEM view-through**: in plain words, crediting an install to an ad that someone saw but did not tap. Precisely, view-through attribution counts events within 1 day after an impression of your ad `[M]`, and a partner states Meta supports up to 1 day of view-through for install events under AEM `[P]`.

#### Campaign types, attribution choice and reporting
- For iOS 14+ app promotion campaigns the attribution method is either AEM or Apple's SKAdNetwork `[M]`. If Meta finds the app eligible for AEM, AEM appears as the default option when creating campaigns (a vendor's description of Meta's flow) `[P]`.
- For iOS 14+ app **re-engagement** campaigns (ads to people who already have the app) using AEM, reporting uses 1-day attribution `[M]`. The first setup step is to check whether the app is eligible for AEM; an eligible app can run iOS 14+ re-engagement and app promotion campaigns `[M]`. Reporting for these campaigns can differ from other campaign types, and some campaign types do not offer every attribution setting `[M]`. SKAdNetwork's limitations do not apply to AEM campaigns `[M]`.
- Partner descriptions of coverage `[P]`: mobile app install campaigns on the app promotion objective are included; mobile app engagement campaigns are covered only when the destination is a mobile app (sales with catalogue on or off, leads and engagement), and need deep linking configured in the app.
- What Meta uses data for: reporting, fraud detection and product improvement, not personalising ads for opted-out individuals `[M]`.

#### Engaged views, from 4 November 2026
Meta began labelling previously unlabelled view-through claims as **engaged views** on 4 November 2026 for iOS app installs measured through AEM, expecting to finish by the end of November 2026 `[P]`. The partner's definition: a video view of at least five seconds followed by an app conversion with no click `[P]`. Meta does not expect the relabelling to change Ads Manager reporting `[P]`. A shift from "view-through" to "engaged view" in reports does not by itself mean more or fewer conversions, and an engaged view is not a click `[P]`. How it relates to the module: [10 — Measurement](10-measurement.md) records that "engage-through" (1 day, a video played for 5 seconds or an interaction with no link click) replaced the name "engaged-view" from March 2026. The 4 November relabelling is a separate step reported only by a partner for app installs; the pages read do not say whether it uses the same rule as the engage-through definition `[I]`. What the reader should do: when an iOS install report moves some results from view-through to engaged view, do not treat it as a performance change. Check totals first.

#### Set-up with a measurement partner (vendor guidance)
- Meta must enable AEM on its side for the account before AEM can be activated in the partner's dashboard; enable it in Meta first or event data shows Ineligible `[P]`.
- Setting install and post-install events to the same preferred connection method in Meta (for example MMP) can improve AEM eligibility `[P]`.
- Allow up to 24 hours for event configuration changes to propagate, and 24 to 48 hours after the first AEM campaign for meaningful data `[P]`.
- Selecting AEM when creating a campaign is not required for the partner Singular to show AEM reporting `[P]`.
- The module says no Meta page states AEM speed. A vendor says AEM reporting is significantly faster than SKAdNetwork's 24 to 72 hour delay, with no test data `[P]`; Meta's own SKAdNetwork page says delays of at least 24 hours (2.6).

Sources: F7, F15–F18, F123–F135, F137–F142

#### Aggregated Event Measurement for apps
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video (Copy This Meta Ads Campaign Setup for App Installs) `[S]` | For subscription apps, the trial start is the main in-app event to track when launching initial Meta campaigns | Compare cost per trial start to paid conversion in your product analytics | Meta lists Start Trial among optimisable events (module 2.4) but gives no priority advice |
Sources: F143

### 2.8 Measurement partners
**Module section:** [09 — App campaigns, section 2.8](09-app.md) · **What changed:** new rule (Meta-stated reason for count gaps), new feature (retention windows, metrics columns)

The module says Meta's pages describe no Meta-side reasons for MMP-versus-Ads-Manager gaps beyond different attribution windows. They now state one more: Meta's attribution window is generally larger than most MMPs', which can explain higher install counts in Ads Manager `[M]`. Meta also says an MMP's results can differ slightly from Ads Manager, and that different attribution windows for each app event are the usual cause `[M]`.

#### Attribution models and settings
- Meta currently supports standard and incremental attribution models when creating an ad set; attribution settings can be chosen only with the standard model; not all settings are available for every campaign type `[M]`. Some campaign types do not offer every setting for iOS 14.5+ ads `[M]`.
- Click-through attribution counts events within 1 or 7 days after a link click; engage-through counts events within 1 day after a non-link click action, and for video also a play of 5 seconds (97% if the video is shorter than 5 seconds); view-through counts events within 1 day after an impression `[M]`. Custom attribution lets you share granular data from an external analytics tool with Meta `[M]`.
- App results can be measured in Ads Manager or with an MMP. Results, Reach and Cost are available for every app ad; the app-specific metrics depend on app category, objective and optimisation settings, and are added via Columns, then the App engagement column group `[M]`.
- **Retention windows.** Mobile app D2 retention (people still active two days after install) is available only with the 7-day and 28-day attribution windows; D7 retention only with the 28-day window `[M]`.
- **Reattribution and exclusion.** Meta's page says Advantage+ app campaigns use a 90-day exclusion window automatically: people who installed or opened the app in the past 90 days are not shown ads. A trade report says Adjust and Singular users get 180 days by default, and AppsFlyer users can set a reattribution window from 0 to 180 days that Meta applies; no Meta page confirms the 180-day default `[P]`. Meta says extending exclusion from 90 to 180 days led to 20% fewer acquired users who did not meet the advertiser's new-user definition `[P]` (Meta's internal result, via trade press).
- Android attribution mobile cookie: a random 22-character alphanumeric string `[M]`.

Sources: F8–F9, F144–F158, F234–F237, F289–F290

#### Measurement partners
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video (How to connect app to Meta ad account in 2026), via NotebookLM `[S]` | To connect an app, start in Meta Business settings, open the app section, enter the app ID and verify the connection on Meta's developer platform | Follow the steps and look for the app in Events Manager | Meta says the app must be registered and connected to the ad account (see 2.4) |
Sources: F159–F160

### 2.12 Automotive ad events (new)
**Module section:** [09 — App campaigns](09-app.md), no matching section · **What changed:** new page (a section not in the module)

Meta published a guide for **automotive ads**: ads that show vehicles to people who showed interest on your site or in your app. It requires three events, sent by the Meta pixel on a website or the SDK in an Android or iOS app: Search, ViewContent and AddToWishlist, each with code samples `[M]`. If a measurement partner is used, it must pass these events to Meta `[M]`. The `event_name` parameter is required for all three `[M]`.

#### Before you start
The pixel setup assumes the Facebook pixel is already installed. The pixel base code must load before any event fires; with a tag manager, the tag containing the pixel code must be on every page, and the base tag must come before the tag with the event code. Meta Ads Data Advisor is the recommended tool to validate the pixel setup `[M]`.

#### When each event fires
| Event | Fires on | `content_ids` |
|---|---|---|
| Search | Search results page for vehicle or inventory searches | Recommended |
| ViewContent | Pages where key content is tracked: vehicle detail, model, offer or incentive pages | Required; on pixel an array of vehicle IDs; on Android the content id of the vehicle shown |
| AddToWishlist | When a vehicle is added to a wishlist | Required; on Android the content id of the vehicle added |
`[M]`. `content_ids` is an array of strings. If `content_type` is sent in a pixel event its value must be `vehicle`; it is recommended for all three events `[M]`.

#### Parameters and their allowed values
| Parameter | Rule |
|---|---|
| `price` | Recommended; up to 2 decimal places |
| `preferred_price_range` | A minimum,maximum pair of floats with up to 2 decimals; one page line calls it optional and another recommended, so treat it as optional-to-recommended |
| `currency` | Required if price and preferred price range are used; the same for both; ISO 4217 such as USD |
| `country` | Full name, no abbreviations, for example United States |
| `mileage.value` | Vehicle mileage in km or miles; 0 for new vehicles |
| `mileage.unit` | `MI` for miles or `KM` for kilometres |
| `state_of_vehicle` | Recommended: New, Used or CPO |
| `transmission` | Automatic, Manual or Other |
| `body_style` | One of the listed styles, from Convertible to Other |
| `fuel_type` | Diesel, Electric, Flex, Gasoline, Hybrid or Other |
| `drivetrain` | AWD, FOUR_WD, FWD, RWD, TWO_WD or Other |
| `condition_of_vehicle` | Optional: Excellent, Good, Fair, Poor or Other |
| `vin` | Recommended string, at most 17 characters |
`[M]`. Send multiple values as a JSON-encoded array, not comma-joined text. On Android, if a recommended parameter is not used, remove it from the code rather than leave it empty `[M]`.

#### Testing with the test events tool
The test events tool in Events Manager checks that app and browser events are configured and received correctly, shows which web events are processed and which are deduplicated, and detects unusual activity. Steps: Data sources, select the source by name and ID, click Test events. For web, enter the site URL and click Open website; web activity is recorded only while the test events page is open. For apps, open the app on your phone and use it. Use the filter icon to choose activity types and filter by URL, parameters, active errors and warnings `[M]`. Click Clear activity when finished; cleared test activity still appears in Events Manager, Ads Reporting and Audience Creation results, so test with care `[M]`. Test information stays 24 hours or until cleared. Data may take 30 minutes or more to appear in analytics, so use the tool in the meantime. If events do not show, troubleshoot the error messages `[M]`. A Meta Technical Pro may be available for step-by-step help `[M]`.

Sources: F6, F30–F34, F146, F161–F167, F194–F232

## What is still not known

- No Meta page read gives a date for the 1,000 event-name cap, the SKAdNetwork reporting wording or the Threads app-ad rules, so the table in section 0 cannot say when they took effect.
- Whether the 4 November 2026 engaged-view labelling uses the same rule as the March 2026 engage-through definition; only a partner page was found.
- A Meta page states the second and third SKAdNetwork 4.0 postbacks are not included in Ads Manager reporting, and events in those windows are reported as coarse conversion values in the Ads Insights API [M] ([source](https://www.facebook.com/business/help/584603712214119)).
- Whether the SKAdNetwork 4.0 rollout has reached all accounts; Meta says only "gradually".
- No Meta page confirms a 180-day exclusion default for Adjust or Singular users; Meta's page says 90 days for Advantage+ app campaigns.
- Meta has published no documentation for a 10-event learning threshold; the vendor claim stays unverified.
- A developer page lists the minimum-ROAS bid strategy (LOWEST_COST_WITH_MIN_ROAS) as for value optimisation only, so a ROAS goal is not excluded [M] ([source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/overview/bid-strategy.md)); whether value optimisation excludes campaigns with bid caps is still not stated there.
- Meta AI's claim that SKAdNetwork configuration is no longer needed has no matching Meta page.
- Whether `preferred_price_range` is optional or recommended in the automotive guide (the page says both).
- Meta's position on AdAttributionKit remains unpublished in the pages read.

## Open questions from the module, now answered

Checked on 2026-12-05: open questions listed in [09-app](09-app.md) that a platform page read for this knowledge base does answer, fully or in part.

- **Open question:** The module said the conditions on each App promotion performance goal were not read. A platform page states the goals are app events, app installs, value of conversions (in-app purchases, or in-app ad impressions on Android only) and link clicks [M] ([source](https://www.facebook.com/business/help/355670007911605)), and another states Advantage+ app campaigns offer four goals with targeting conditions and primary KPIs: installs (broad targeting), link clicks, app events and value of conversions (any targeting) [M] ([source](https://www.facebook.com/business/help/675259936395308)).
- **Open question:** The module said only the opening sections of the SDK pages were read, so Conversions API and App Events API details for app events were not covered. A platform page states that an opted-in iOS 14.5+ event should carry the Advertiser Tracking Enabled flag, true when ATT permission is granted and false when not, and that Meta may restrict use of events without it [M] ([source](https://developers.facebook.com/documentation/app-events/guides/advertising-tracking-enabled.md)). Still not known: other app-event details.
- **Open question:** The module said the scope of the 8-event limit was not reconciled with the 63-per-app limit. A platform page states a maximum of eight events per domain and 63 events per app, with each value set range counting as one event slot [M] ([source](https://www.facebook.com/business/help/378857770047703)).
- **Open question:** The module said custom-event optimisation was reported as only in the older App Installs objective versus usable for app promotion, because objective names changed. A platform page states the original App installs objective maps to App promotion with no changes [M] ([source](https://www.facebook.com/business/help/1438417719786914)), and another states custom events are usable for app promotion or sales objectives [M] ([source](https://en-gb.facebook.com/business/help/235457266642587)).
- **Open question:** The module said the SDK and the Conversions API sources for value optimisation may describe different integrations. A platform page states value optimisation needs an active integration (Conversions API, Meta pixel, Facebook SDK or MMP) plus a conversion event that sends value and currency [M] ([source](https://en-gb.facebook.com/business/help/571188993373447)).
- **Open question:** The module said SKAN campaigns showing only reach, impressions, clicks and spend was an assistant answer still to check in an account. A platform page states SKAN campaigns have delivery information for reach, impressions, clicks and spend, with no results figure listed [M] ([source](https://www.facebook.com/business/help/1153577308409919)). What a live account shows is still not known.
- **Open question:** The module said it was unknown whether ROAS goals and value rules are available for app campaigns. A platform page states maximise value of conversions can also optimise app promotion campaigns for purchase values [M] ([source](https://www.facebook.com/business/help/296463804090290)), and another says the 28-day click window is for in-app purchases only and used for ROAS from day 14 [M] ([source](https://www.facebook.com/business/help/330074040129013)). Whether value rules exist for apps in the form practitioners describe is still not known.
- **Open question:** The module said it was unknown whether 28-day click windows and the Incremental setting apply to app campaigns. A platform page states iOS 14+ app install campaigns using Meta attribution report 1-day or 7-day click, and iOS 14+ re-engagement campaigns report 1-day attribution depending on the setting [M] ([source](https://www.facebook.com/business/help/460276478298895)). Whether 28-day click applies to other app campaigns, and the Incremental setting, are still not known.

## Check yourself

1. What is the maximum number of different event names an app can have under the App Events API, and what happens at the cap?
   **Answer:** 1,000. After that no new event types are logged, and logging can return an invalid-parameter error. Keep names few and put variable detail in parameters.
2. What is a value set, and how many event slots does it use?
   **Answer:** At least four distinct, consecutive, non-overlapping purchase ranges, each with a minimum and maximum. Each range uses one of the 63 priority-ID slots, so a value set uses at least four.
3. What did Meta begin doing on 4 November 2026 for iOS app installs measured through AEM?
   **Answer:** It began labelling previously unlabelled view-through claims as "engaged views" (a video view of at least 5 seconds followed by an app conversion with no click). A partner reports Meta does not expect this to change Ads Manager reporting.
4. Which SKAdNetwork 4.0 postback does Ads Manager show, and where do later windows appear?
   **Answer:** Only the first postback, which carries a fine conversion value. Events from the second and third postback windows are reported as coarse conversion values in the Ads Insights API.
5. What is the minimum delay Meta states for SKAdNetwork reporting, and how are results dated?
   **Answer:** At least 24 hours, and results are dated by when they reach Meta, not when they occurred.
6. Which three events do automotive ads require?
   **Answer:** Search, ViewContent and AddToWishlist, sent by the Meta pixel on a website or the SDK in an Android or iOS app.

## Connects to

- [09 — App campaigns](09-app.md): the module this supplement updates
- [04 — Bidding and budget](04-bidding-budget-update.md): bidding and budget changes that relate to value optimisation
- [10 — Measurement](10-measurement-update.md): measurement changes, including the engage-through definition
- [02 — Signals](02-signals-update.md): signal and event-sending changes
