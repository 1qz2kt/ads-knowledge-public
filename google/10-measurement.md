# 10 — Measurement and attribution

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (4 statements that said something was not known corrected from platform pages) · Corrected on: 2026-12-17 (G-09 lift-test requirements and certainty definition; 3 statements corrected from Google pages, G-08; earlier on 2026-12-16: duplicate sub-sections merged, 3 statements corrected; see section 8)

**Where this sits:** This module comes after you can set up conversion tracking and choose bidding, and it asks the next question: which of the results you are counting did the ads actually cause. It feeds the diagnostic order in module 11 and the recipes in module 12.
**Read first:** [01 — System model](01-system-model.md), [02 — Signals](02-signals.md), [04 — Bidding and budget](04-bidding-budget.md)
**After this you can:**
- Choose an attribution model and a conversion window for a conversion action, and say what each choice changes.
- Tell Primary from secondary conversions and read the conversion columns without mixing them up.
- Reconcile Google Ads with Google Analytics by separating expected differences from faults.
- Read a Conversion Lift result, including certainty and the confidence interval, and compute incremental CPA and iROAS.
- Explain where modeled conversions and marketing mix models fit, and what is not known about them.

## 1. The idea in plain words

Imagine a shopper who watches a video ad on Monday, clicks a banner on Wednesday, and clicks a search ad on Saturday, then buys. Your ads were all part of the story, but the purchase is only one event. Someone has to decide which ad gets the credit. That decision is attribution, and the rule that makes it is the attribution model. The rule does not change what happened. It changes which campaign looks good, and because bidding learns from those credited results, it changes what the system does next.

Credit is also limited by time. An ad only gets credit if the purchase happens soon enough after the click or the view, so you choose how long that window stays open. A longer window shows more conversions, but some of them would have happened anyway.

That is the catch. Even a sensible credit rule only shows which ads were in the path. It cannot show whether the shopper would have bought without the ads. To learn that, you run a test: show ads to one group, hold them back from a comparable group, and compare. The gap is the real effect of the ads.

Next come the practical headaches. Google Ads and Google Analytics measure different things on different dates, so their numbers never match exactly. Some conversions cannot be seen at all, because of privacy settings or because the shopper switched devices, so Google estimates them. And to see all channels together over a long period, some advertisers use a statistical model of total spend against total sales.

A beginner should care because every number you steer by, such as cost per result or return on spend, is built on these choices. If you do not know what is counted, how long it is counted for, and whether it is caused by the ads or merely near them, you can move budget toward the wrong campaign with full confidence.

### Key terms used in this module

- [**attribution**](14-glossary.md#attribution): deciding which earlier ad interactions get credit for a conversion. Precisely, it is the process of assigning that credit; it does not create or remove real purchases. [I]
- [**attribution model**](14-glossary.md#attribution-model): the rule that splits the credit. It is set per conversion action and changes the Conversions columns and any bid strategy that uses them. [M]
- [**data-driven attribution**](14-glossary.md#data-driven-attribution): a model that gives each contributing ad interaction a share of the credit based on the account's own data. Google describes the method but publishes no formula or numeric weights. [M]
- [**conversion**](14-glossary.md#conversion): the valuable action you want, such as a purchase or a lead. [M]
- [**conversion window**](14-glossary.md#conversion-window): how many days after an ad interaction a conversion can still be credited to it. It is set per conversion action, from 1 to 90 days for clicks. [M]
- [**view-through conversion**](14-glossary.md#view-through-conversion): a conversion by someone who saw an ad but did not click or engage, within the view-through window. Usually reporting only, not in the main Conversions column. [M]
- [**key event**](14-glossary.md#key-event): an action the business defines as valuable, counted after someone interacts with an ad or a free product listing. [M]
- [**transaction ID**](14-glossary.md#transaction-id): a unique order number sent with a sale so repeated reports of the same order are removed as duplicates. [M]
- [**CPA**](14-glossary.md#cpa): cost per acquisition, meaning cost divided by conversions. [M]
- [**ROAS**](14-glossary.md#roas): return on ad spend, meaning conversion value divided by cost. [M]
- [**customer acquisition cost (CAC)**](14-glossary.md#customer-acquisition-cost-cac): ad cost divided by customers won; usually higher for new customers than for returning ones. [M]
- [**incrementality**](14-glossary.md#incrementality): the share of results that happened because of the ads and would not have happened without them. [I]
- [**lift**](14-glossary.md#lift): the measured difference between a group allowed to see the ads and a comparable group that was not. [I]
- [**holdout**](14-glossary.md#holdout): the group kept from seeing ads, also called the control group; the group that sees ads is the treatment group. [I]
- [**geo experiment**](14-glossary.md#geo-experiment): a test split by geography instead of by person, where some locations see the ads and comparable locations do not. [I]
- [**modeled conversion**](14-glossary.md#modeled-conversion): a conversion Google estimates statistically because it cannot be directly linked to an ad interaction, typically due to browser restrictions, consent choices or cross-device behavior. [M]
- [**marketing mix model**](14-glossary.md#marketing-mix-model): a statistical model that estimates what each channel contributed to sales from aggregate historical data, without tracking individual people. [I]
- [**Meridian**](14-glossary.md#meridian): Google's open-source marketing mix model; see section 2.10. [M]

## 2. Mechanics

### 2.1 Attribution models

#### What attribution is and why it needs a rule
A buyer rarely sees one ad and buys. A typical path might include a video on YouTube, a click on a Display ad, and a click on a Search ad, with the purchase coming days later. [**Attribution**](14-glossary.md#attribution) is the process of deciding which of those earlier ad interactions gets credit for the [**conversion**](14-glossary.md#conversion) (the valuable action you want, such as a purchase or a lead). An [**attribution model**](14-glossary.md#attribution-model) is the rule that splits that credit. The model does not create or remove real purchases. It changes which ad, campaign or keyword is shown as responsible for them, and so it changes the numbers that reports and automated bidding use. [I]

Where the setting lives and what it touches, as the platform's help pages describe it:
- The Attribution model setting is chosen per conversion action, and it applies only to the action it is set on. It applies to website and Google Analytics conversion actions. [M]
- To change it, open the conversion action, choose Edit settings, open the Attribution model drop-down and pick a model. With cross-account conversion tracking at manager-account level, the model must be selected in the manager account. [M]
- The model changes how conversions are counted in the Conversions and All conversions columns. It also affects any bid strategy that uses the Conversions column. For automated strategies that optimize for conversions, the model changes how bids are optimized; manual bidders can use it to help set bids. [M]
- The Conversions column reports only conversion actions marked Primary, and the primary conversion columns use last click or data-driven attribution depending on the model set for each action. [M]
- Conversions are assigned to the date of the ad click, not the date of the conversion. [M]

#### Which models exist (as of December 2026)
| Model | Status | What the platform's pages say |
|---|---|---|
| Last click | Supported | Can be chosen instead of the retired models. [M] |
| Data-driven attribution | Supported; default for most conversion actions | Gives value to each contributing ad interaction. [M] |
| First click, linear, time decay, position-based | No longer supported | Conversion actions that used them were upgraded to data-driven attribution. [M] A trade-press source dates the removal to September 2023 and says it applied to Google Ads and GA4. [P] |

Two special cases. Store sales conversions (in-store purchases uploaded to Google Ads) can use either Last click or Data-driven. [M] Store visits for App campaigns always use last click, even when the account is set to data-driven attribution. [M] Key events for Smart Campaigns are calculated with the "Ads-preferred last click" model before import into Google Ads. [M] When Demand Gen is looked at in isolation, credit goes to the last click first, then the last engaged view, then the last view. [M] Each conversion is credited to only one Demand Gen touchpoint, so credit is not duplicated. [M]

The pages do not describe the rules of the retired models. They are therefore not worked through below. If you meet them in an old report or an old article, treat them as history.

#### Last click
A **last click conversion** is credited to the ad interaction that occurred directly before the conversion. [M] Everything earlier in the path gets nothing.

Why it is a problem: ads that start a path but are rarely the last thing clicked, such as video, look weak. The platform's pages say last-click models can undervalue Video compared with Search and Shopping. [M] A trade-press author claims last click misses 60–85% of B2B revenue because B2B journeys have 8–14 touches, but names no source, so treat that as an opinion (see the evidence block). [P]

#### Data-driven attribution
**Data-driven attribution** (DDA) gives each contributing ad interaction a share of the credit, based on the account's own data rather than a fixed rule. [M] It analyzes all clicks and video engagements on Search, YouTube, Display and Demand Gen ads. [M] The platform's pages describe it as able to add conversions at the same cost per acquisition ([**CPA**](14-glossary.md#cpa), meaning cost divided by conversions). [M] Google describes the idea in words: the model compares the paths of customers who convert with the paths of customers who do not, and gives more credit to the interactions that prove valuable. [M] The Analytics Help page adds that the model is counterfactual, comparing users who saw an ad with similar users in a holdback group, and lists its inputs (time from the event, device, number of interactions, order of exposure, creative type). [M] Google's "Data-driven attribution methodology" PDF (linked from the Help article) adds that the model has two parts, conversion probability models from converting and non-converting paths and then an algorithm that assigns fractional credit; that it adapts survival analysis and trains on randomized-trial data with a holdback group; and that it uses time between the ads and the conversion, format type, device type and other query signals. [M] Google publishes no formula or numeric weights, so the shares themselves cannot be reproduced (see "What is not known" and the [attribution maths page](maths/attribution.md)).

Channels credited depend on where the conversion is set up. In Google Ads, DDA credits interactions on Search (including Shopping), YouTube, Display and Demand Gen ads. For conversions set up in other Google products such as Google Analytics, creditable channels may include paid and organic channels. Both statements are true, each under its own condition. [M]

Because credit is shared, one conversion can be split into fractions, for example 0.4 and 0.6. Fractional conversions come from DDA and are expected. [M] Switching from last click to any non-last-click model makes Conversions and All conv. show decimal values. [M]

**Eligibility and data volume.** Two pages give different figures, and both are true under their own conditions:
- "About data-driven attribution": every conversion action is eligible regardless of volume. For best performance, have at least 200 conversions and 2,000 ad interactions in a 30-day period. [M]
- "About Switch to DDA": some action types need 3,000 ad interactions and 300 conversions over 30 days to become eligible, and then 2,000 interactions and 200 conversions every 30 days to stay eligible. [M]
- DDA still works with less data, but more volume lets it identify patterns and assign credit more precisely. [M]

**Switch to DDA.** The Switch to DDA tab is at the top of the Attribution page under the Goals menu. It lists only conversion actions currently supported by attribution in Google Ads, and its DDA eligibility column shows whether each can use the model. It lets you move eligible actions from rules-based models such as Last click to DDA. [M] The Overview attribution report also has an upgrade banner that can switch the model. [M] To switch one action yourself, pick Data-driven in its Attribution model drop-down and click Save. [M] Account admins receive an email 30 days before conversion actions are switched automatically. [M] You can review projected changes to conversion metrics before saving; the projection uses data from the past 15 days. [M] If you hide the switch recommendation, it reappears after a set time. [M] If DDA causes problems or you prefer another method, you can choose another available model. [M]

#### Worked journey under each available model
One buyer, one $100 purchase:
1. Day 1: the buyer engages with a YouTube video ad.
2. Day 3: the buyer clicks a Display ad.
3. Day 6: the buyer clicks a Search ad and buys for $100. [I]

| Model | YouTube | Display | Search | Total |
|---|---|---|---|---|
| Last click | 0 conversions ($0) | 0 conversions ($0) | 1.0 conversion ($100) | 1.0 ($100) |
| Data-driven (illustrative split) [I] | 0.2 ($20) | 0.3 ($30) | 0.5 ($50) | 1.0 ($100) |

The data-driven split above is invented to show the shape of the result; the real split comes from the model and is not published. [I] Under last click, only Search appears to work, so a budget decision based on it would starve YouTube and Display. Under DDA the three campaigns each show fractional conversions, and the total stays one purchase. [I] If this journey were inside Demand Gen alone, the order would be last click, then last engaged view, then last view. [M]

#### Changing a model safely
1. Test a new non-last-click model first and assess its effect on return on investment before relying on it. [M]
2. Change the model on the conversion action. Past data in the Conversions columns is not re-counted; the change affects future counting. [M] Switching between models can change conversion data. [M]
3. Update bids and targets for every conversion counted in the Conversions column. For Target CPA, change the campaign CPA target by the same percentage as the change in Cost / conv. [M] Example from the help pages: cost per conversion falling from $1.25 to $0.89 means lowering the target CPA by 29%. [M] The arithmetic is (1.25 − 0.89) ÷ 1.25 = 0.288, about 29%. [I]
4. Expect performance to move for typically 1–2 conversion cycles while Google Ads learns. [M] Frequent manual changes to budgets, targets or goals reset the standard 7–14 day learning period, so avoid stacking other edits on top. [M]
5. Before judging, wait until the average days to conversion have passed, and exclude the most recent few weeks from the analysis to avoid time-lag effects. [M]

Common mistakes: judging the switch after a few days; leaving the old CPA target in place when the cost per conversion has moved; reading Current-model columns as if every number in them follows the model, when they include data the model does not affect, such as Display Network pay-for-conversions data. [M]

#### Why Google Ads totals differ from other tools (preview)
The platform says differences of often up to 20% between Google Ads and third-party analytics are expected because of different attribution models. [M] A visitor who leaves before the page fully loads is still counted as a click in Google Ads but produces no Analytics session. [M] Google Ads cookies expire 90 days after a click while the Analytics cookie lasts up to 2 years. [M] Section 2.5 returns to this.

Sources: F8–F13, F14, F16–F19, F25, F31, F32, F50–F52, F55–F58, F60–F66, F67–F70, F72, F73, F74, F75, F76, F77, F78, F79, F80, F81, F82, F83, F86, F89–F93, F96, F108, F110, F155, F242, F257, F295, F400, F403, F919, F920, F921, F932, F933, F934

### 2.2 Conversion windows and view-through

#### What a conversion window is
A [**conversion window**](14-glossary.md#conversion-window) (also called a lookback window) is the number of days after an ad interaction during which a conversion can still be credited to that ad. [M] With a 30-day window, conversions within 30 days after an interaction are tracked. [M] A conversion is not counted in Google Ads unless an ad interaction preceded it within its window. [M] Each conversion action has its own window, set in Tools > Measurement > Conversions. [M]

Why there is a ceiling: Google Ads cookies expire 90 days after a click, and the help pages say conversions can be reported up to 90 days after the click; a window can be set from 1 to 90 days. [M] The link between the cookie life and the 90-day ceiling is a plain consequence rather than something the pages state. [I]

Worked example: a shopper clicks an ad on 1 March and buys on 28 March. With a 30-day window the purchase counts and is dated 1 March (the click date). With a 14-day window it does not count at all. [I] A shorter window records fewer conversions for that action. [M]

#### The three kinds of window
| Window | What starts it | Range or default stated in the platform's pages |
|---|---|---|
| Click-through | A click on the ad | 1–90 days. [M] App campaigns default to 30 days if not customized. [M] The default store visit window is 30 days and can be shortened. [M] |
| Engaged-view-through | A video watched for more than 10 seconds (see below) | 1–30 days for Search, Shopping and Display campaigns. [M] YouTube follow-on views use 3 days. [M] |
| View-through | An ad impression with no click | Typically 24 hours unless the advertiser sets another. [M] The recommended primary view-through window is 1 day. [M] App campaigns default to 24 hours. [M] |

The conversion windows page states the defaults when a window is not customised: 30 days click-through, 3 days engaged-view and 1 day view-through. [M] YouTube follow-on views use a 30-day click-through and a 3-day engaged-view window. [M] To change a window, update it in Settings and save for each window changed. [M] Windows may not be editable in Google Ads for conversions imported from Google Analytics. [M]

Other stated settings: the Demand Gen advice is to set the attribution window to more than 28 days. [M] The recommended window for target ROAS on ad revenue campaigns is 7 to 30 days. [M]

#### Choosing a window length
- Longer windows give more conversions but may capture fewer incremental organic conversions, which lowers tracking accuracy. Shorter windows are advised for campaigns edited often; longer windows for campaigns edited less often. [M]
- Use the Days to conversions feature, which shows how long actions take to convert in each ad group, and the conversion lag reporting, which shows conversion delay for CPA and ROAS. [M]
- Example: if the report shows 95 of every 100 conversions arrive within 14 days, a 14-day window loses about 5% of conversions, while a 90-day window mostly adds conversions that might have happened anyway. [I]
- When comparing with other platforms, choose conversions that use the same attribution window on every platform. Windows can differ between Google Ads and third-party reporting, which changes counts. [M]

Operational points: offline conversions uploaded later are recorded within the configured window, up to 90 days for GCLID (the Google click ID that Google Ads adds to the landing-page address to tie a visit to a click). [M] The GCLID must not be altered or dropped by the website, for example by redirects. [M] When adding a new tag, or replacing old ones, keep the old tag for the full window length; do not remove old conversion actions or tags until the window has passed or conversions may be lost. [M] Changing conversion tracking or window settings can affect App campaigns already running. [M] Reporting can take 3 to 24 hours to update, and lags up to 24–48 hours are normal. [M]

#### Engaged-view conversions
An **engaged-view conversion** counts when a user watches a video ad for more than 10 seconds and then converts; video bumpers use video completion instead. [M] They apply only to video. [M] Segmenting conversions by Ad event type separates click-through conversions (Clicks) from engaged-view conversions (Interactions). [M] The engaged-view conversion rate is engaged-view conversions divided by engagements; Google Ads does not report it, so you calculate it. [M] Example with invented numbers: 30 engaged-view conversions from 12,000 engagements gives 0.25%. [I]

Limits: Offline Conversion Import based on GCLID, wbraid or gbraid does not work for engaged-view conversions. [M] Performance Max counts engaged-view conversions, which Google Analytics does not count as key events by default. [M] In Video campaigns a conversion counts only if the user was counted as a view. [M] In Google Analytics, engaged-view conversions cannot be measured; the page says they average 50% of all conversions. [M] That gap is one cause of mismatches covered in 2.5.

#### View-through conversions
A [**view-through conversion**](14-glossary.md#view-through-conversion) (VTC) is a conversion by someone who saw an ad but did not click or engage, then converted within the view-through window. [M] A **view-through conversion window** is the period after the impression in which this is recorded; longer windows usually mean more recorded VTCs. [M] VTCs apply to text, image and video creative. [M]

How it is counted:
- An ad view counts when at least 1 pixel of the ad is on-screen. [M] (On the Google Display Network, a separate Active View measure counts only when at least 50% of the ad is displayed for at least one continuous second. [M] The pages give both; they describe different measures.)
- For Display Network and video ads, the last impression before a conversion gets the view-through credit. [M]
- VTCs automatically exclude people who also interacted with any of your other ads. [M]
- VTCs from browsers that block cross-site cookies cannot be reported. [M]
- A conversion is recorded once, under the highest-ranking ad event type: click, then engaged-view, then impression. [M]
- On Android, a VTC is counted when a conversion request matches a view within 24 hours. [M]
- VTCs are not supported for Google Analytics properties, although engaged-view conversions are. [M]

Where they show up. Except for Performance Max for store goals, App and Demand Gen campaigns, VTCs are for reporting only and are not in the Conversions column. [M] The primary conversion columns exclude VTCs and their values. [M] A VTC column exists and shows VTCs from both biddable and non-biddable actions. [M]

**VTC optimization** lets chosen campaigns bid on VTCs. It is in Open Beta for all interested advertisers. [M] Enable it by checking Include view-through conversions under the Conversions Optimization dropdown. [M] Rules: it supports only online web conversions from Google Ads and Display & Video 360 Floodlight tracked by Google website tags, and not offline conversions, store visits or Offline Conversion Import. [M] Once enabled, VTCs are counted in the conversion column as biddable conversions and appear under Ad event type as Impression. [M] Longer windows produce a surge in reported primary VTCs, so review VTC windows before turning it on. [M] Impression-based metrics such as EVC and VTC are not exported, so backend systems do not show the added conversions. [M] For Demand Gen the help pages disagree on the default: one says VTC optimization bidding is off by default, and another says newly created Demand Gen campaigns have it on. [M] Check the setting on each campaign. [I] App Connect VTCs are reporting only and not biddable on Display channels. [M]

Worked example using the help pages' base figures of $1000 spend and $100 per conversion. [M] Suppose 8 click conversions: value $800, ROAS 0.8. Add 4 VTCs: value $1,200 (12 conversions), ROAS 1.2. The counts are invented. [I] The ROAS rose because credit was added, not because anything more happened, which is why VTCs should not be treated as proof the ads caused sales (see 2.6).

Common mistakes: counting the VTC column as extra sales; comparing a VTC-optimized account with an exported backend total; enabling VTC optimization without changing target CPA or ROAS, since the Conversions column now includes more conversions. [I]

#### What counts as a video "view"
The platform's pages give two answers under different conditions. A view counts after 30 seconds of an in-stream ad (or the full ad if shorter), 10 seconds of in-feed or Shorts autoplay, or a click. The skippable in-stream ads page says cost-per-view billing occurs at 30 seconds or an interaction. [M]

Sources: F53, F55, F72, F85, F119, F124, F127–F130, F133, F139, F144, F145, F151, F156, F157, F158, F168, F178–F191, F194–F204, F208, F210–F214, F218–F221, F228, F230, F231, F233, F234, F244–F251, F253, F254, F263, F265–F268, F306, F337, F351, F390, F817, F922, F923, F924

### 2.3 Attribution reports

#### What the reports are for
The attribution reports show the paths of ad interactions that led to conversions and let you compare how different models would credit them. Open Attribution under the Goals menu. [M] The reports describe association, not cause: the platform's own guidance says attribution shows correlation, not causation, so it cannot tell whether a user would have converted anyway without the ad. [M] Testing cause is the job of experiments (sections 2.6 and 2.7).

#### Report settings and coverage
| Setting or scope | What the help pages say |
|---|---|
| Lookback window | Can be set to 30, 60 or 90 days; most reports open at 30. [M] The Model comparison "Default lookback" option sets each conversion's lookback to its own conversion window. [M] |
| Date range | Can start no more than 2 years back; older path and credit data is deleted and cannot be restored. [M] |
| Conversions included | By default all conversion actions marked Primary. [M] |
| Networks | Search Network, YouTube including Google video partners, Google Display Network and Discover. [M] |
| Campaign types | Search, Shopping, Video, Display (not pay for conversions) and Demand Gen. App campaigns are not supported yet. [M] |
| Video formats | Ad sequence, Bumper, Non-skippable in-stream, Skippable in-stream. [M] Video impressions from YouTube and Demand Gen campaigns are included. [M] |
| Conversion sources | Google Ads conversion tracking, Google Analytics goals and imports, offline conversion imports, call conversions and app conversions. [M] |
| Labels | Performance Max campaigns appear as Cross-Network; Demand Gen campaigns as Google owned channels. [M] |
| Manager accounts | With cross-account conversion tracking, use the reports from the manager account. [M] |

#### Reports and how to read them
**Overview.** Has an upgrade banner that can switch the model to data-driven. [M]

**Model comparison.** Shows two attribution models side by side. [M] To open it, choose Attribution in the Goals menu, then Model comparison. [M] Use the Cost / conv. and Conv. value / cost columns to compare CPA and ROAS ([**ROAS**](14-glossary.md#roas): return on ad spend, conversion value divided by cost) across models. [M] It excludes conversions from Search Partner Network, Gmail and App campaigns, and hides any network or campaign without enough data. [M] If the account only recently became eligible for cross-network attribution, historical data may be partial. [M] Because only Last click and data-driven attribution remain as selectable models, the comparison you can make today is mainly those two. [I]

Worked reading (invented numbers). A Video campaign spent $3,000. Under last click it shows 60 conversions (CPA $50.00); under data-driven it shows 90 (CPA $33.33). The campaign was undervalued by last click, consistent with the platform's statement about Video. Note the Search campaign in the same table may move the other way, because credit moved between them. [M][I] Do not conclude the budget should move; the shift shows credit, not additional sales. [I]

**Current-model columns.** In the Attribution section of the Columns menu; they show conversions, cost, rate, value and value per conversion under the selected model. They exclude actions not marked primary, include cross-device conversions by default, and include data the model does not affect, such as Display Network pay-for-conversions data. [M]

**Path metrics.** The Measure from menu measures time from the first or the last ad interaction, and the Measure in menu switches the unit between Days and Hours. [M] A click and view assist is an earlier ad interaction that helped a conversion without being the one immediately before it. [M]

**Paid and organic report.** Requires a linked Search Console account; if the Google Ads account is not an owner, the Status column shows Requested until the owner grants access. [M]

**Conversion lag.** Shows conversion delay for CPA and ROAS. [M] It is the report to use when deciding how long to wait before judging a change (see 2.1).

**Ad destination report (Report Editor).** In Insights & Reports > Report Editor, add Ad destination as a row of a custom table to compare web and app traffic on conversion rate, cost per conversion and conversion value. [M]

**Performance Max reports.** Performance Max data can split across multiple rows when combined with Campaign or Campaign ID dimensions; use the Campaigns tab, and remove incompatible filters before viewing a campaign report. [M] Channel performance reporting for Performance Max was in beta globally as of May 2025. [M]

**Store visits.** Store visit data can take up to 5 days to appear. Individual store visit metrics show in separate columns only after you add those columns. [M]

#### Timing rules that surprise people
Attribution reports process only conversions within the last 7 days, and an offline conversion uploaded more than 7 days after the event is skipped by attribution reports although standard reporting still records it. Upload within 7 days to appear fully in both. [M] The page wording is terse; read it as an import-timing rule. [I] Results for some changes may take up to 10 days to appear. [M] Primary conversion columns are dated by the click, not the conversion. [M]

#### Mismatch with Analytics (preview)
The Google Ads help page for Analytics comparisons says GA4 does not use "ads greedy attribution", which the page says contributes to an average loss of 40% of conversions. The page does not define the term in the material found, so the number cannot be unpacked here. [M] For a fair comparison with other platforms, use a similar campaign structure between the campaigns compared. [M]

Sources: F12, F15, F72, F80, F288, F289, F291, F292, F293, F294, F299, F307–F322, F324, F325, F327–F332, F337, F387, F393, F404, F405, F213, F70, F332

### 2.4 Conversion columns

#### The column family
Google Ads reports conversions in several columns that look similar but follow different rules. Mixing them is a frequent source of "the numbers are wrong".

| Column | What it counts | Notes |
|---|---|---|
| Conversions | Only actions set as Primary, by the selected counting method and attribution model | Used for bidding optimization and shown in the main reporting columns. [M] Dated by the click, not the conversion. [M] |
| All conversions | Primary plus secondary actions | Secondary actions are observed only: they show in All conversions but not in Conversions and are not used for bidding. [M] Store visit conversions appear only here. [M] |
| Conversions (by conversion time) | The same conversions placed on the date they happened | Data available from March 2019. [M] Store visit and store sales conversions are not included. [M] That the date is the conversion date follows from the name. [I] |
| View-through conversions | Conversions after an impression with no click | Not in the primary Conversions column unless VTC optimization is on (see 2.2). [M] |
| Platform Comparable conversions | Demand Gen only; the last Demand Gen campaign in the path gets full credit, view-through conversions included | Reporting-only. [M] |
| Current-model columns | Conversions under the model chosen in the Attribution section of the Columns menu | See 2.3. [M] |

A dash replaces a conversion total in aggregated views that combine campaign types with unique conversion measurement methods. [M] Standard reporting columns include conversions from the Search Partner Network, Gmail and App campaigns by default. [M] For the ad_impression conversion action (used for ad-revenue measurement) the In_app actions, Conversions and All Conversions columns show 0, which is expected. [M]

#### Primary versus secondary
A conversion action set to Primary is used in bidding optimization and in reporting; a Secondary action is only observed. [M] Conversion actions created in the Google Analytics interface default to Secondary; to use an imported conversion for bidding, change its optimization settings in Google Ads. [M] A conversion action set to Primary in Google Ads has read-only settings in Google Analytics. [M] Changing an action between primary and secondary changes how it is bid toward everywhere that goal is used. [M] The "Include in conversions" box is selected by default. [M] Unchecking the account-default conversion goals setting leaves an action out of the Conversions column. [M] New campaigns use the account-default goal automatically; Performance Max campaigns optimize for all account-default primary goals unless locked to campaign-specific goals. [M] Mistake to avoid: setting non-purchase actions such as Page view or Add to cart as Primary with assigned values, which double-counts. [M]

Only conversions, not GA4 key events, are eligible for bidding and reporting in Google Ads. To count a key event as a conversion, label it as one in your Google Ads account. [M]

#### Counting method: One or Every
The count setting decides how many conversions one ad interaction can produce. Every counts each conversion after an interaction and is meant for sales; One counts only one and is meant for leads and sign-ups. [M] The default is "every", so all conversions from one ad interaction within the window are counted, including repeat purchases. [M]

Worked example: one shopper clicks an ad once and buys three times in the window at $40 each. With Every: 3 conversions, $120 value. With One: 1 conversion, $40. [I] Using One on a purchase action would hide repeat sales and bias bidding; using Every on a lead action would count the same person repeatedly. [I] The Platform Comparable column currently counts every conversion and ignores the One setting. [M]

#### Platform Comparable conversions (Demand Gen only)
Purpose: compare Demand Gen with other platforms that count view-through conversions and give the last touch full credit. Facts: it is reporting-only and does not change optimization or bidding. [M] It applies only to conversion actions a Demand Gen campaign bids toward, currently only biddable web conversions from Ad Words Conversion Tracking; GA4 and Floodlight conversions show only primary column values. [M] No data exists before the column launched in the account. [M] Do not use it to compare Demand Gen with Display, Search or Performance Max; use the original primary columns for that. [M] The primary Google conversion metrics exclude VTCs, which is why the two columns differ. [M] Conv. value / cost (Platform Comparable) is likewise available only for Demand Gen. [M]

Worked example (invented). A Demand Gen campaign spent $1,000. Primary Conversions: 8 at $100 = $800, ROAS 0.8. Platform Comparable: 12 including 4 view-through = $1,200, ROAS 1.2. Both are correct for their own rule. [I]

#### Lifecycle goal columns (new versus existing customers)
The new customer acquisition goal lets you value and bid for new customers versus existing ones while maximizing conversions. [M] Reporting starts only after the goal is activated; earlier data is unavailable. [M] It covers only conversions classified as purchase, so non-purchase conversions are classified as additional conversions. [M] Categories include Re-engaged (repeat purchases by lapsed customers within the window) and Unknown (conversions that cannot be identified because of iOS measurement limits or user personalization settings). [M] With count set to One, repeat purchases are not counted. [M] For Demand Gen, a new-conversion CAC (customer acquisition cost) is Total Cost divided by New Conversions; CAC columns are not otherwise available for Demand Gen at this time. [M] Example from the pages: 5 acquisition conversions at a $25 assigned value give a new customer lifetime value of $125. [M] Illustration: $500 cost over 5 new conversions gives CAC of $100. [I] Original conversion value shows the value before value rules or lifecycle adjustments. [M] For accuracy, set the new vs. existing customer parameter in the conversion tag. [M]

#### Missing or odd numbers: checklist
- No recent conversions can mean no paid clicks produced conversions in the last 7 to 14 days; it is not always a tracking error. [M]
- After tags are newly implemented or changed, wait 24 to 48 hours. [M]
- If conversions are Inactive after a model change, verify tags on all relevant pages, especially thank-you and confirmation pages. [M]
- If a call conversion is missing, check call reporting is on and the minimum call length is not too high. [M]
- Google Analytics data usually appears in Google Ads within an hour after import. [M]
- Cross-account setups: moving to manager-level tracking moves campaigns that targeted a specific action to the manager account's default goals, and an account cannot use account-specific and cross-account actions at the same time. [M]
- Consent mode helps maintain conversion tracking and audience targeting when consent choices reduce data. [M]

Sources: F33, F54, F72, F143, F156, F159, F160, F161–F165, F215–F217, F252, F235, F255, F261, F300, F301, F326, F345–F349, F354, F364–F383, F385, F386, F394–F399, F400–F412, F362, F410, F384, F120, F150, F256, F259, F260, F162, F306, F162, F409, F408

### 2.5 Google Ads versus Google Analytics

Google Ads is the system where you buy ads and where automated bidding learns from your conversions. Google Analytics 4 (GA4) is a separate Google product that records what people do on your website or app, whichever channel brought them. Because the two products count different units, date events differently and filter traffic differently, their numbers differ even when nothing is broken [I]. The aim of this section is to tell structural differences (expected) from faults (fixable).

#### Concept: why the two tools disagree

The causes below are structural: each is a rule of how a tool counts, not an error. Compare the two tools only after you have ruled these out.

| Cause | What each tool does | Effect on the numbers | Check |
|---|---|---|---|
| Unit counted | Google Ads counts clicks; Google Analytics counts sessions [M] | Click and session totals differ even for the same traffic | Compare trends, not equality |
| Invalid traffic | Google Ads filters invalid clicks out of its reports and does not charge for them [M]; click protection can filter them so they are not charged [M] | Ads shows fewer clicks than a raw count of visits | Do not expect a raw-visit count to match |
| Charging rule | Auto-tagging adds a unique identifier to the final URL of each click; Google charges at most once per unique auto-tag, and only for valid clicks [M]. Repeat clicks still count in Ads statistics unless the pattern looks like abuse [M] | A reloaded landing page is one billable click in Ads, but third-party software may count it as extra clicks [M] | Check that auto-tagging is on |
| Date assigned | Google Ads attributes a conversion to the click date [M]; another help page says it dates conversions by ad impression date, while other tools date them by conversion date, a difference called conversion delay [M]. The two Google pages word the date differently; both agree that Ads dates the conversion to the ad interaction and other tools to the day the conversion happened | A conversion lands on a different day in each tool | Compare whole periods that ended several days ago |
| Reporting lag | Imported Analytics data can take up to 24 hours to be fully updated in Google Ads [M]; Google advises waiting 24 to 48 hours for synchronization before comparing [M]; data can take up to 7 days to fully appear after significant changes or account linking [M] | Recent days look low in one tool | Do not compare the last few days |
| Linking period | Imported Analytics data exists in Google Ads only for the period during which the accounts have been linked [M]; Analytics starts storing Ads-specific data as soon as the accounts are linked [M]. A long date range can include unlinked time and cause a mismatch [M] | Totals differ before the link date | Note the link date. Example from the help pages: accounts linked on May 1 show data back to May 1 even if the import started on May 15 [M] |
| Ads interaction required | Google Ads reports a conversion only if there was an interaction, such as a click, from the same Google Ads account [M] | Analytics counts conversions from every channel; Ads counts only its own | Filter Analytics to the google / cpc source or medium |
| Cross-device | Conversions from users who interact with an ad on one device and convert on another are modeled [M] | Part of the Ads count is estimated | See section 2.8 |
| Consent | EU cookie consent banners limit conversion tracking, especially when not implemented correctly with consent mode [M] | Fewer observed conversions in both tools | Check consent implementation |
| Old conversions removed | Invalid conversions are removed if they are spam or invalid traffic, or have been invalid for longer than 13 months [M] | Past totals can shift | Re-pull when comparing old periods |
| Observation-only actions | Secondary conversion actions do not affect bidding and may not appear in default reports [M] | A conversion you see in Analytics may be absent from the default Ads columns | Check the action's primary or secondary status |
| Duplicate tags | Leaving duplicate tagging in place can cause duplicate tracking, inaccurate data and a negative impact on campaign optimization [M] | Counts too high | See the duplicate-tag check below |

Sources: F442, F502, F506–F510, F537–F541, F534–F536, F538–F539, F546–F547, F573, F692, F507, F708–F712, F479

#### Worked example: clicks, sessions and dates

Suppose Google Ads reports 1,000 clicks for a campaign in the week of 1–7 December, and Analytics shows 892 sessions from the google / cpc source or medium. The ratio is 892 / 1,000 = 89.2% [I]. This is plausible: some visitors leave before the page loads, some clicks are filtered or counted differently, and one click can start zero or one session [I]. A 10% to 15% gap is not a defect by itself. A gap that suddenly doubles is worth investigating, starting with auto-tagging and duplicate tags.

For dates, suppose someone clicks an ad on 1 December and buys on 3 December. Google Ads credits the conversion to the ad interaction (1 December) [M]; Analytics, which dates by conversion, shows it on 3 December [I]. A report for 1–2 December therefore shows the sale in Ads but not in Analytics. Reports for periods that ended well over a week ago remove this effect.

Sources: F538, F442, F708, F709

#### Concept: auto-tagging and the click identifier

**Auto-tagging** is the setting that lets Google Ads add a unique identifier to the final URL of every ad click; Analytics reads it to link the visit to the ad [M]. It is on by default for new Google Ads accounts [M], and creating a Google Analytics account turns it on automatically [M]. Creating a new key event action also turns it on automatically unless you already use cross-account conversion tracking, in which case you must turn it on manually in each child account [M]. It is required for businesses that want to track offline conversions [M]. In GA4, auto-tagging takes priority over manual tagging because GA4 has no override option, and some browsers require auto-tagging to track conversions [M]. If your website uses redirects, the click identifier (GCLID) must be passed to the final landing page, or conversions cannot be tracked [M].

Where to find it: the setting is a box labelled "Tag the URL that people click through from my ad" in the Google Ads account settings [M].

A small percentage of websites reject unknown URL parameters and show an error page when auto-tagging is on; if that happens, turn it off in Google Ads [M]. The cost is that the click can no longer be linked to the ad in Analytics, so fix the site's handling of parameters where possible [I].

Common mistakes: turning auto-tagging off to cure one error page and then forgetting that Analytics and offline conversion import now lose the link [I]; relying on manual tags in GA4 (they do not override auto-tagging) [M].

Sources: F508–F509, F521–F528, F725

#### Procedure: import Analytics key events into Google Ads

1. Link the Google Ads account to the Google Analytics account, and turn on auto-tagging in Google Ads [M].
2. Make sure you have at least the Marketer role in Google Analytics and admin access to the Google Ads account [M].
3. In Google Analytics, mark the event as a key event; an event cannot be imported until it is [M].
4. In Google Ads, choose to import and select Google Analytics 4 properties in the "Select what you want to import" section; for GA4 choose App (Firebase) or Web from the dropdown [M].
5. Wait. Conversion data can take up to 24 hours to appear after the import, and Analytics conversions are imported up to 24 hours after they occurred [M].
6. Expect no history: Google Ads does not include Analytics data from before the import date [M].

Things to know: Analytics conversions can be filtered out on import by invalid clicks detection [M]; renaming a key event or property updates the name in Google Ads only after a customer completes that key event [M]; the import feature may not be available for every property [M]; if a GA4 property is not linked to Google Ads, its conversions cannot be imported [M]. A key event that is also marked as a conversion appears in the conversion performance report in the Advertising section of Google Ads [M]. Google Analytics data can be viewed in Google Ads only as far back as May 2016, and only after you enable auto-tagging, link the accounts and choose which Analytics views to import [M].

Sources: F432, F436–F437, F512–F520, F533–F534, F707

#### Concept: the move from Universal Analytics to GA4 (history)

Universal Analytics (UA) was the earlier Analytics product. It measured 5 goal types and counted one conversion per session per goal, while GA4 counts every instance of a conversion event, so their conversion metrics differ [M]. Previously, advertisers imported UA goals into Google Ads; if you have not switched, UA conversion data stops recording in Google Ads [M], and UA 360 properties had to be migrated manually before they stopped processing data on 1 July 2024 [M]. What matters now is what this left behind in accounts:

- Replace each imported UA conversion with an equivalent GA4 conversion action (a GA4 key event) [M]. Google Ads recommends new action optimization settings that prioritize GA4 conversion actions; you can also swap the settings by hand [M]. To avoid double counting, set action optimization to Secondary for any conversion still imported from UA [M]. The page that recommends switching says the recommendation appears when both UA and GA4 conversions are imported, and once GA4 conversions have been imported for 15 days [M].
- Expect temporary performance changes while Google Ads learns after the switch, for a few key event cycles while the bid strategy adjusts; during migration of Smart Bidding campaigns a temporarily limited budget is acceptable and can be raised afterward [M].
- Custom goals must be updated by hand: unselect Universal Analytics under Conversion source and select Google Analytics 4 conversions [M].
- Audiences: campaigns targeting a UA audience were automatically moved to an equivalent GA4 audience segment [M]; not all audience types were configured automatically, so Google recommended manual migration [M]. New audiences cannot be set up through a UA property [M]. Before creating a GA audience in Google Ads, link the GA4 account, ensure the Ads account has at least Marketer access to the property, and have auto-tagging set up; a property that reached its audience limit cannot create a new audience [M].
- GA4 property IDs contain only numbers [M]. The deadline to opt out of the automatic migration of GA4 key events and audiences into Google Ads was 30 April 2023 [M].

The practical lesson is that a conversion action that still reads from UA is a leftover, and a GA4 action and a UA action measuring the same event can double count [I].

Sources: F425–F429, F430–F433, F435, F443–F451, F456–F461, F463, F676–F677, F699–F700, F574

#### Concept: apps and Analytics

App conversions must be tracked through GA4, server-to-server tracking, third-party app analytics, or codeless tracking with Google Play (Android only) [M]. With codeless Google Play tracking new Android users count as installs; new iOS users are tracked through first opens [M]. Count only one of installs or first opens as a conversion when measuring new users, or the same person is counted twice [M]. An iOS and Android data stream can be added to any GA4 property to compare app performance with the website [M]. Advertisers already using a Google-approved App Attribution Partner should use GA4 as a complementary measurement solution [M]. Until a feature the app playbook calls ICM is implemented, modeled Google Ads conversion data is not shared with third-party SDKs (software kits inside the app), which causes reporting gaps [M]. For tROAS (target return on ad spend) bidding on ad-revenue campaigns the app must import the ad_impression event from Google Analytics and bid on Google Analytics events; to compare, use Total Ad Revenue or Ad Revenue filtered to the google / cpc source or medium [M].

Google states that deep linking, which sends an ad click straight to a page inside the installed app, gives on average 2.8 times higher conversion rates for clicks landing in an app than on a mobile website [M]. One other Google page gives the figure as two times [M]. The pages disagree, so treat it as "roughly two to three times, in Google's own examples" and test it in your account [I]. Google Ads does not support redirects or third-party deep linking solutions that use redirects [M]. Custom scheme deep links work only with App campaigns for engagement, lead to the app store if the app is not installed, and can be claimed by anyone because they need no authorization [M]. A Deep Link Impact Calculator exists to find missing deep links and estimate the gain from fixing them [M].

Sources: F419, F421, F465–F467, F469–F470, F476–F477, F529–F530, F548, F648–F649, F656–F658, F684–F686

#### Checks: a diagnosis order

1. Is auto-tagging on, and does the landing page keep the click identifier through redirects? [M]
2. Are the accounts linked, and is the date range inside the linked period? [M]
3. Has enough time passed (24 to 48 hours at least; up to 7 days after changes)? [M]
4. Is the Analytics view filtered to google / cpc, and are you comparing clicks to sessions rather than clicks to clicks? [M]
5. Is each conversion counted by one tag only? Use Google Tag Assistant to test a conversion and confirm tags fire correctly [M]. Automatically created conversion goals cannot be mapped to Google Tag Manager conversion tags [M].
6. On Shopify, after moving measurement to the Google & YouTube app, remove duplicate tags: search the code editor for gtag, UA-, AW-, GTM-, google-analytics.com, googletagmanager.com and googleadservices.com, and in theme.liquid look for manually added code the app now handles [M]. If you bid on custom pixel-tracked Shopify conversions, switch the bid to the action measured by the Google & YouTube app [M]. Third-party platforms must have the correct Google conversion ID and label integrated [M].
7. Compare with third-party click counters only knowing that most gaps arise because third-party tracking misses some clicks, usually cannot link Google Network clicks to Google, and counts reloaded pages as extra clicks; Google Ads records clicks whether or not JavaScript is enabled [M]. Google does not analyze or validate third-party data in invalid traffic investigations; invalid clicks can be reported with the Click Quality Form [M].
8. In GA4, the % Engaged sessions metric counts a session as engaged after a default of 10 seconds of activity, so it is not comparable to Ads click metrics [M].

Sources: F440–F441, F478–F481, F501–F507, F511, F532, F545, F687

### 2.6 Conversion Lift

Attribution reports tell you which ads were in a conversion's path; they cannot tell you whether the person would have converted anyway [I]. **Incrementality** is the share of results that happened because of the ads and would not have happened without them ([**incrementality**](14-glossary.md#incrementality)). **Lift** is the measured difference between a group that was allowed to see the ads and a comparable group that was not ([**lift**](14-glossary.md#lift)). The group kept from seeing ads is the **holdout**, also called the control group ([**holdout**](14-glossary.md#holdout)); the group that sees the ads is the treatment group [I]. Google's help pages describe a lift study as automatically splitting the audience into a treatment group that sees the ads and a control group that does not [M]. In a **geo experiment** the split is by geography instead of by person: some locations see the ads and comparable locations do not ([**geo experiment**](14-glossary.md#geo-experiment)) [I].

Google's pages say the best Conversion Lift methodology depends on the campaign types and measurement goals [M], and that lift is not guaranteed, so a test-and-learn approach is recommended [M].

Sources: F634, F681, F702

#### Requirements

| Requirement | Detail |
|---|---|
| Access | Conversion Lift is not available for all Google Ads accounts; advertisers without access must contact their Google account representative [M] |
| Campaign types (geo-based) | App, Demand Gen, Discovery, Display, Video, Search, Shopping and Performance Max [M] |
| Conversion action | At least one compatible conversion action tracked, or offline data provided to the account team, for geo-based Conversion Lift [M] |
| Geography | For a geo-split study, campaigns must target a single country [M] |
| One study at a time | A campaign can be in only one Conversion Lift study at a time [M] |
| Feasibility | The set-up shows a feasibility status. High gives the best chance of significant results; Google does not recommend running a study at Low feasibility: raise the budget per the recommendation and check again [M] |
| Budget | Geo-based studies typically need a higher budget than user-based ones [M] |
| Holdback and go-dark studies | Available only in the Conversion Lift beta [M] |
| Minimums, user-based | At least 1,000 observed conversions a month and a budget of at least $5,000 USD [M]. Quality minimum 150 treatment-group and 65 control-group conversions [M] |
| Holdback | 1% to 50% of the audience; 30% when the study runs together with Brand Lift and Search Lift [M] |
| Duration | As short as 7 days, with more than 14 recommended; a study under 14 days with a long conversion lag can lose up to 17% of the absolute lift; extendable up to 56 days; conversion actions should have fired for 7 to 14 days before the study [M] |
| Demand Gen | Conversion Lift is supported in Demand Gen [M]; Brand Lift is not supported for the Google Display Network in Demand Gen [M] |
| Demand Gen migration | Do not use the Display-to-Demand-Gen migration tool during a running lift study [M] |
| Include all eligible campaigns | Otherwise control-group users may still see your ads, which dilutes the results [M]. Focus on conversion actions most directly influenced by your advertising [M] |

The minimum detectable iROAS shown at set-up is the effect size the test needs to have a high chance of detecting significant lift [M]. For apps, user-based incrementality testing is available only on Android because of tracking limits on iOS, while geo-based testing (Geo-Lift) is available for Android and iOS app campaigns and does not need personally identifiable information [M].

Sources: F571, F581–F588, F590, F600, F650–F652, F626, F673–F674, F697, F646, F937, F938, F939, F940, F941, F942, F943, F785

#### Set-up steps

1. In Google Ads, open Campaigns, then Experiments, then Lift Studies; or go to Goals, then Measurements, then Lift measurement [M].
2. Select the plus button and choose Conversion Lift; under the "Based on Geo" section choose Conversion Lift for a geography-based study [M].
3. Choose the campaigns (all eligible ones, see above) and the conversion action, then read the feasibility status and the minimum detectable iROAS [M].
4. If feasibility is Low, change the budget as recommended and recheck [M].
5. Launch and wait. Google recommends waiting until the end of the study for the most accurate results [M].

Google's set-up page gives the holdback range, the duration limits and the minimum volume; they are in the requirements table above. Two details an AI assistant gave (a typical 10% to 20% control group and a duration of 2 to 4 weeks) are not stated by Google; see the Hypotheses below. For how conversions, holdback and days decide the smallest lift a study can find, see the [lift tests maths page](maths/lift-tests.md).

Sources: F584, F586–F587, F589, F591, F599, F606

#### Metrics and formulas

All formulas below follow Google's definitions where cited; the relative lift formula is the standard reading of those definitions and is our own reasoning [I].

- **Incremental conversions** = conversions in the treatment group minus the conversions the treatment group would have had without ads, estimated from the control group scaled to the same size [I].
- **Relative lift** = incremental conversions / expected conversions without ads [I]. It can theoretically range from -1 to infinity [M]. It is easy to make high when control conversions are very low, so compare relative lift across studies with care [M].
- **Incremental CPA** = spend / incremental conversions. Example from the help pages: $10,000 spend and 800 incremental conversions give $12.50 [M].
- **Incremental ROAS (iROAS)** = incremental conversion value / spend. For user-based Conversion Lift, iROAS is incremental conversion value divided by total spend, reported only if values are assigned to conversion actions [M]. Example: $5,000 spend and $10,000 incremental revenue give an incremental ROAS of 200% [M]; an iROAS of 2 means every $1 invested generated $2 of net new conversion value [M].

#### Worked lift calculation (our own reasoning)

Illustrative input, not a benchmark and not a real advertiser: a geo test runs for four weeks in one country, spending $10,000 in the treatment regions. Treatment regions record 2,000 conversions. Control regions, scaled to the same size by their pre-test relationship, imply that 1,200 conversions would have happened without ads [I].

1. Incremental conversions = 2,000 - 1,200 = 800 [I].
2. Relative lift = 800 / 1,200 = 66.7% [I].
3. Incremental CPA = $10,000 / 800 = $12.50 [I], matching the format of Google's example.
4. If each conversion is worth $25, incremental value = 800 x $25 = $20,000, so iROAS = $20,000 / $10,000 = 2.0 [I].
5. Compare with ordinary reporting: if the platform attributed 1,900 of the 2,000 conversions to the ads, the attributed CPA would be $10,000 / 1,900 = $5.26 [I]. If all 800 incremental conversions are among the 1,900 credited ones (an assumption neither Google nor this module states) [I], 1,100 (about 58%) of the credited conversions would have happened anyway [I]; separately, 1,200 of the 2,000 conversions in the treatment regions (60%) would have happened anyway [I]. The first share is the one that explains the gap between $5.26 and $12.50; the earlier wording mixed the two bases [I]. The geo page divides by incremental cost and the user-based page by total spend; here they agree only because all $10,000 is incremental cost [I]. The script behind this example is on the [lift tests maths page](maths/lift-tests.md).

The decision it drives: whether to scale spend, and which of the two CPAs your target should be compared with [I]. A common mistake is comparing incremental CPA with an attribution-based target set from attributed CPA [I].

Sources: F592, F593, F594, F572, F602, F678, F944, F594

#### Reading results

Results do not appear until the 4th reporting day of the study [M]. Geo-based study results appear during the study, but waiting until the end is recommended [M]. Projected conversions are included by default where available, and projected results appear in the report on the last day of the study [M]. Delayed incremental conversions, which are conversions that arrive late, after the ad was seen [I], are currently available only for Demand Gen only studies, where they are included by default [M]. View-through conversion (VTC) optimization is expected to have no effect on conversion lift tests [M]. The Platform Comparable column does not change Brand Lift, Search Lift, Experiments or Conversion Lift results [M].

**Certainty of lift** is 1 minus the p-value, and Google also calls it statistical significance or confidence [M]. For example, a 5% lift with a p-value of 0.35 means a 35% chance of seeing a 5% lift from random noise [M]. Under Google's Frequentist method certainty is 1 minus the p-value; under its Bayesian method Google reads it as the probability that the campaign increased conversions [M]. Which method an account sees depends on the transition to Bayesian [M]. Reading it:

| Certainty of lift | Meaning |
|---|---|
| 90% or higher | A very good chance the results were caused by the ads [M] |
| 70% to 90% | A good chance [M] |
| 50% to 70% | Moderate evidence; use directionally [M] |
| Below 50% | Not reported; shown as "No lift". Set up a new test [M] |

Certainty is rounded down to the nearest 5% increment [M]. Lift measurement aims to detect lift at the highest certainty of 90% [M]. One help page says results are shown for studies starting at 50% certainty or higher; another says results appear in the Reporting tab only when certainty is above 50% [M]. The pages differ only at exactly 50%.

Confidence interval. Lift confidence intervals are 80% two-sided intervals for the true lift [M]. In plain terms, 10% of the probability sits above the interval and 10% below, so the lower bound means a 90% chance the lift is greater than that bound; this explains why Google speaks of 90% as the highest certainty [M, I]. When certainty is below 90%, the lower bound is below 0 [M]. Example: a study measures relative lift of 18% with an 80% interval from -3% to +39%. The lower bound is below 0, so certainty is below 90%, but the point estimate is positive [I]. In Bayesian results, the true lift has an 80% probability of falling within the credible interval [M]. Interval graphs are capped at 0; exact values appear when you hover in tables [M]. You can discard results below a higher limit such as 80% but cannot set a minimum certainty below 50% [M].

Minimum data: Not enough data means the conversion values in the selected date range are below the minimum needed; rerun at the recommended budget for High feasibility [M]. Results need a minimum quality of 150 treatment-group conversions and 65 control-group conversions [M]. Directional results (below 90% confidence) are available with budgets above $5,000 USD and 1,000 conversions [M]. Low survey, query or conversion counts lead to low power and low certainty [M].

What to do with a result:
- No overall lift: look at specific conversion slices and focus on segments with positive lift [M].
- Do not conclude that the segment with the highest certainty of lift performs best; certainty reflects size and noise as well as effect. To compare segments use Relative Lift (for Search Lift) or absolute lift or cost per lifted user (CPLU) (for Brand Lift) [M].
- Shallow conversions may be easier to lift than deep ones, and busy conversion actions can be noisy [M]. For Brand Lift, lift below 2% is hard to detect with high certainty [M]. For Search Lift choose keywords closely related to the ad and avoid generic ones [M].
- To see incremental conversions and relative lift for all biddable conversions in table view, use Campaigns, then Experiments, then Lift Studies; click a study under Lift measurement for the Details page [M].

Sources: F572, F595–F599, F601, F603–F625, F627–F631, F642–F647, F593, F678, F618–F620, F945, F946, F947

#### Related incrementality tools for apps

App install campaigns automatically exclude existing app users using their ADID (Android) or IDFA (iOS) device identifiers, but users who opt out of iOS app tracking may still see install campaigns because their IDFA cannot be excluded [M]. An Exclusion Audience can be built from user IDs, emails, or users who completed first_open, and applied in the Audiences settings [M]. The App campaign influence report in Insights and reports measures incremental revenue from paid app users acquired through app campaigns by linking their web performance [M]. Google recommends running a Geo-Lift or Conversion Lift study to measure how many new users campaigns deliver beyond those who would have come organically [M].

Sources: F559, F561–F563, F568

#### Lifecycle goals

Google Ads does not support incrementality testing of lifecycle goal settings; Conversion Lift tests can be used instead [M]. With Google auto-detection, a person counts as a new customer if they have not purchased in the last 540 days; if the conversion tag sends the new-versus-existing customer parameter, Google uses that instead [M]. Reports on periods before the goals were selected may be inaccurate [M].

Sources: F471–F472, F632–F633

### 2.7 Experiments

An experiment is a test where you change one thing for a randomly chosen part of your audience and compare the outcome with the part left unchanged [I]. Randomization matters because it makes the two groups alike in everything except the change, so a difference in results can be credited to the change [I].

#### Types

| Type | What is compared | Notes |
|---|---|---|
| Conversion Lift, user-based | Users who may see the ads against users who are held out | Details in 2.6. Google's pages describe the audience as split automatically into a treatment group that sees the ads and a control group that does not [M] |
| Conversion Lift, geo-based | Regions that get the ads against regions that do not | Typically needs a higher budget than user-based [M]. Available for Android and iOS app campaigns and needs no personally identifiable information [M] |
| Brand Lift and Search Lift | Survey answers (Brand Lift) or brand-related searches (Search Lift) between exposed and unexposed groups | Brand Lift is not supported for the Google Display Network in Demand Gen [M]; a campaign can be in only one lift study at a time [M] |
| Demand Gen experiments | A/B testing of campaign settings | A/B testing through Demand Gen experiments is supported [M] |
| Holdback and go-dark | Ads switched off for part of the audience | Only in the Conversion Lift beta [M] |

User-based incrementality for app campaigns is only available on Android because of tracking limits on iOS [M].

Sources: F568, F582, F583, F588, F651, F673–F674, F681, F691, F697

#### Set-up

Lift studies are found under Experiments in the campaign menu (also described as Goals, then Measurements, then Lift measurement) [M]. Follow the steps in 2.6. No help page found gives set-up steps for other experiment types beyond naming them.

Sources: F606, F681

#### Statistics: what the numbers mean

- Treatment and control are compared; the gap is the lift [M]. Low conversion counts give low measurement power, which is the chance that a real effect is detected, and so low certainty [M, I].
- Lift results use 80% two-sided confidence intervals [M]; Bayesian results describe an 80% probability that true lift lies in the credible interval [M].
- Because the interval is wide when data is thin, a result of "No lift" means "not shown with at least 50% certainty", not "the ads do nothing" [M, I].
- The platform's own advice is to wait for the end of the study for the most accurate result [M].

How to read a result: use the certainty table in 2.6, check the minimum conversions (150 treatment and 65 control) were met [M], and when results disagree with attribution reports, trust the experiment for the question "did the ads cause it?" and the attribution report for "where in the path were they?" [I].

Sources: F591, F617, F621, F643, F646, F613

### 2.8 Conversion modeling

Not every conversion can be observed. When a browser blocks the cookie, a user declines consent, or a person clicks on a phone and buys on a laptop, the ad system sees a sale but cannot tie it to the ad [I]. **Modeled conversions** are conversions that Google estimates statistically for those cases instead of observing directly ([**modeled conversion**](14-glossary.md#modeled-conversion)). Google Ads uses modeling for conversions that cannot be directly linked to ad interactions, typically due to browser restrictions and cross-device behavior [M]. Conversion modeling uses Google AI to analyze observable data and historical trends [M].

#### What is modeled

| Situation | What the platform says |
|---|---|
| Cross-device | Conversions are modeled for users who start on one device with an ad interaction and convert on another [M] |
| Browser restrictions | Modeling is used for conversions that cannot be directly linked to ad interactions [M] |
| Consent | EU cookie banners limit conversion tracking, especially when not implemented correctly with consent mode [M]. Advanced consent mode provides an advertiser-specific model, which gives improved modeling compared with basic consent mode [M] |
| iOS app users who opt out of Apple's App Tracking Transparency (ATT) prompt | SKAdNetwork (Apple's privacy-preserving install reporting) gives aggregated post-install data and conversion modeling estimates the rest [M] |

#### How it appears in reports

- Google says modeled conversions appear in the Conversions column together with observed ones, and in Conversion value when values are tracked, and that they can take up to 5 days to finish processing and stabilize. [M] No page found says how to tell the two parts apart in a report, so treat a conversion column as observed plus estimated [I]. Google reports a modeled conversion only when it is highly confident, and for some users reports none. [M] The click threshold for consent mode modelling is worded two ways on two pages (700 ad clicks over 7 days, and 100 clicks per day for basic consent mode); both are in [02 section 2.13](02-signals.md#213-consent-mode), and the arithmetic is in the [attribution maths page](maths/attribution.md).
- Conversions dated by ad impression (or click) date can keep arriving: conversion data can take up to 7 days to fully appear after significant changes or account linking [M], so do not pull reports covering the Days To Conversion period, because conversions are still arriving for that time [M].
- Example [I]: a campaign reports 500 conversions for a week; if 60 are modeled, 12% of the total is estimated (60 / 500). A stable total can hide a falling observed share, so check tag health and consent settings, not only the total.

Decisions it drives: whether to implement consent mode carefully (the advanced mode gives improved modeling) and whether to wait before judging a recent period [M, I].

Sources: F573, F695, F698, F703–F705, F708–F709, F712, F925, F926, F927, F928, F929, F930, F931

### 2.9 Metrics to track and ignore

This section holds the platform's guidance on what to count; practitioner opinions are under Evidence below.

#### Conversion value, counting and secondary actions

- **Conversion value**: the amount you assign to each action that matters to the business, for example $5 for calls and $20 for sign-ups [M]. Worked example [I]: 10 calls and 4 sign-ups in a week are worth 10 x $5 + 4 x $20 = $130; on $50 of spend, ROAS = $130 / $50 = 2.6. Transaction-specific values (an order total) still need a code change to pass dynamically [M].
- **Counting setting**: use Every for sales and One for leads, so page refreshes do not create duplicate lead counts [M]. Example [I]: a person refreshes a thank-you page three times; with Every this is 3 leads, with One it is 1.
- **Lighter actions**: track lighter actions such as add to cart to give the AI more signals and reach desired conversions faster [M]. Create a secondary conversion action for a more frequent event and set Campaign-level conversion goals to optimize for it [M]. Secondary actions are for observation only and do not affect bidding by default [M].
- **Leading events**: track the events leading up to the main conversion, not only the primary goal such as a purchase [M]. For app customer lifetime value, track engagement and quality events before purchase, such as user_registration, add_payment_info, search and content_view [M]. The SDK must be fully implemented and track first_open and key post-install events [M].
- **Cost per acquisition by platform**: Google's example says a customer acquisition cost of $10 may suit Android while iOS may justify $25 if iOS users have a lifetime value 2.5 times higher [M]. Check: $10 x 2.5 = $25 [I].
- **New customers**: see 2.6 for the 540-day detection rule; lowering the new customer value adjustment and raising tROAS may reduce the proportion of new customers [M].
- **Store visits**: store visit conversions count users who visited up to 30 days after clicking a Search or Display ad [M]; reporting needs enough clicks, impressions and visit data, with thresholds not publicly disclosed [M]. Local actions can measure directions, clicks, calls, orders, menu views and website visits [M]. Store visit reporting for App Campaigns at initial launch excluded YouTube, Display and Discover Feed inventory [M].
- **Video views**: a view counts when someone watches the whole ad, at least 30 seconds, or clicks on part of it [M].
- **Engaged sessions in GA4** count after 10 seconds of activity by default [M].

Sources: F422, F482, F532, F570, F653, F680, F717–F718, F720–F723, F726–F727, F560, F471, F500, F719

#### How results are counted, and which numbers mislead

This sub-section covers how Google Ads decides what counts as a result, which counts to trust, and which numbers should not drive decisions on their own. The terms below build on the attribution and conversion-window ideas from earlier parts of this module.

#### What counts as a result: key events and double counting
A **[key event](14-glossary.md#key-event)** is an action that the business has defined as valuable and that is counted after someone interacts with an ad or a free product listing. [M] Everything else in this sub-section (cost per result, return on spend, new-customer counts) divides money by these counted actions, so what is counted decides every ratio.

Counting goes wrong when one sale is recorded twice, for example when the same purchase fires from a page and from an app, or fires again when a customer reloads the confirmation page. The platform's help pages give two controls. First, send a **[transaction ID](14-glossary.md#transaction-id)** (a unique order number sent with the sale) so repeated reports of the same order are removed as duplicates. Second, set only bottom-of-funnel actions (the final purchase or lead, not an early page view) as Primary, meaning the action is used for reporting and bidding. [M] Mistake to avoid: marking several steps of one journey as Primary inflates the count, because one customer then produces several counted results. [I] If a business uses more than one app SDK (software kit that sends app events), only one SDK's purchase events should be primary and used in web campaign bidding, to avoid double counting. [M]

Sources: F877, F878, F734

#### New customers: what the column counts and what it does not
The **[New Customers](14-glossary.md#new-customer-acquisition)** column counts distinct new customers, and it does so regardless of how often they buy again. [M] "Distinct" means a person who buys five times is one new customer, not five. [I]

Why this matters for decisions: the **[customer acquisition cost](14-glossary.md#customer-acquisition-cost-cac)** (CAC, ad cost divided by customers won) is usually higher for new customers than for returning ones, so the help pages say to consider lifetime value (what a customer is worth over their whole relationship with the business) when judging performance. [M] Worked example, with made-up figures: $2,000 of spend that wins 25 new customers gives a CAC of $80 [I]. If those customers are each expected to bring $240 over their lifetime, the lifetime value is three times the CAC [I]. Judging that spend only by a first-purchase return would hide this.

To bid more for new customers while keeping the same return target (**target ROAS**, the revenue-to-cost ratio the bidder aims for), raise the new customer value adjustment and leave the target ROAS unchanged. [M] Common mistake: expecting a "new customers only" setting to be airtight. The help pages say such ads may sometimes also be shown to returning customers, for privacy and technical reasons. [M]

Sources: F787, F788, F789, F790

#### Budget as a measurement input
The **[daily budget](14-glossary.md#daily-budget)** is the average amount you are willing to spend per day. Set it no higher than that average, regardless of CPA or ROAS targets. [M] Actual spend on a single day can reach up to 2 times the daily budget. [M] Worked example: a $50 daily budget can produce a $100 day [I]; the daily figure is therefore not a hard cap on any one day, and a report comparing one day's spend to the budget will not always match.

Two adjustment rules from the help pages: raise or lower the budget when the allotted spend is lower than the actual average daily spend, and adjust bid targets in line with any rise or fall in key event volume. [M] Changes during the **learning period** (the early stretch in which the bidder is still calibrating) should be single adjustments rather than cycling bids up and down, and top-performing ad assets should stay active without edits. [M] The platform also says you can adjust budget and targets to mitigate performance fluctuations. [M] Mistake to avoid: reading a day-to-day swing during learning as proof that a setting works or fails.

Sources: F768, F769, F770, F771, F765, F889, F890

#### Metrics that mislead when read alone
- **Cost per view (CPV).** A low CPV is expected when the bid strategy does not focus on CPV as its success metric, so the page tells advertisers not to judge a campaign by it. [M]
- **Filtered Performance Max reports.** Filters such as Ad group, Campaign terms and Campaign content are incompatible with Performance Max and can show incorrect stats. [M]
- **Default store sales value.** It is not used when automatic store sales values are being received, so a fixed default value in the account does not explain reported store sales value in that case. [M]

Sources: F763, F764, F891

#### Offline and store measurement: requirements
Store sales measurement is available in Google Ads and Search Ads 360 (SA360) for eligible Search, Shopping and YouTube advertisers. [M] Store visit reporting needs physical store locations linked to the account through location assets or affiliate location assets; for location assets at least 90% of the linked locations must be verified in Google Business Profile. [M] It is available only in eligible countries and not for business locations in sensitive categories such as healthcare or religion. [M] Store visits and in-app purchases generated by an app install campaign are both attributed to that campaign. [M] Decision this drives: if your locations cannot meet these conditions, store visits will not appear, and a missing store-visit column is a eligibility fact, not a performance result. [I]

Sources: F757, F872, F873, F874, F875, F751

#### Consent and tracking gaps (apps)
Consent mode controls how Google's software kits behave before and after a user answers a consent banner. For apps, Basic consent mode blocks the SDKs from loading until the user interacts with the banner and takes more implementation work than Advanced. [M] Advanced consent mode loads the SDKs when the app opens and updates the consent status only after the user answers. [M] Advertisers must build a banner that protects user privacy and meets regulatory standards. [M] The reporting consequence, by plain reasoning, is that under Basic mode no measurement signals exist for users who have not yet answered, so counts for those sessions cannot be reported as such. [I]

Sources: F791, F792, F793, F794

#### Attribution settings that change counts
The switch to data-driven attribution can happen on a schedule. With no action the scheduled switch occurs; the Switch to DDA page lets an account opt out or switch earlier. [M] Adding a manager account ID to the opt-out form does not opt out the individual accounts linked to it. [M] Effect on measurement: conversion credit by campaign can shift on the switch date, so keep a note of it when comparing periods. [I]

View-through conversion (VTC) optimization applies to video assets only, on YouTube, Display and Discover Feed. [M] One page says newly created Demand Gen campaigns have it on by default, while another says it is off by default for Demand Gen (see 2.2). [M] It can be enabled at campaign level, and VTC optimized bidding can be turned on or off when building or editing a campaign. [M] A **[view-through conversion](14-glossary.md#view-through-conversion)** is a conversion that follows an ad view without a click. [I] Reading consequence: a Demand Gen campaign created today may be bidding toward view-based conversions without anyone having switched that on, so check the setting. [I]

Sources: F758, F772, F816, F817, F818, F819, F201

#### Reading intervals and study length
The 1.3 to 3.5 interval is Google's example on the geo-based Conversion Lift measurement page: an iROAS estimate of 2.2 with an interval from 1.3 to 3.5, which is not symmetric around the estimate [M]. The 56 days is the longest a Conversion Lift study can be extended to raise certainty [M]. Earlier versions of this module said the pages did not say which study type these lines belong to.

Sources: F784, F785

### 2.10 Meridian and marketing mix modelling

A **marketing mix model (MMM)** is a statistical model that relates total spend in each channel over time to total outcomes such as sales, so it can estimate each channel's contribution without tracking individual people ([**marketing mix model**](14-glossary.md#marketing-mix-model)) [I]. **Meridian** is Google's open-source marketing mix model ([**Meridian**](14-glossary.md#meridian)). Google says it is built to answer three questions: each channel's historical ROI and contribution, each channel's response curve, and how to allocate a future budget. [M] It is a Bayesian geo-level hierarchical model: each channel's effect is a coefficient times a carry-over (adstock) curve and a saturation (Hill) curve of its media, every parameter has a prior, and the model is fitted by MCMC sampling, so the answer is a posterior distribution shown as ROI estimates with credible intervals, response curves and budget recommendations. [M] Google's Meridian page says it takes campaign data from Google Ads and Display & Video 360 through Google's MMM Data Platform, offers reach and frequency modelling for video and search query volume for paid search, and that Meridian GeoX turns experiment results into priors so the model can be calibrated with incrementality tests. [M] Meridian's CalibrationBuilder merges experiments after widening each for differences in spend, age and duration. [M] Its code is on GitHub (Apache-2.0, active; the older LightweightMMM repository is archived). [E] The formulas, defaults and worked examples are on the [Meridian maths page](maths/meridian-mmm.md); a step-by-step run guide is not covered here.

What the platform's pages do say:
- Incrementality test results can be used to calibrate and validate a marketing mix model [M]. The mechanism [I]: an experiment gives a causal figure for one channel in one period; the model, which is based on correlations over time, can be adjusted until its estimate for that channel agrees with the experiment.
- If the media mix includes app install or engagement campaigns, measure them as distinct inputs in the model and calculate their differentiated ROIs (returns on investment) [M], because their goals differ [I].
- An MMM Data Platform API was announced as coming soon, to deliver granular Google data more frequently (announcement dated 21 May 2025) [M].

How they complement each other [I]: experiments are precise but cover one channel and one period; mix models cover all channels and long periods but rely on correlations; use experiments to check the model, and the model to decide where experiments are worth running.

A practitioner point about break-even returns, which a mix model could be used to test, is under Evidence below [I].

Sources: F729–F731, F935, F936, F948, F949, F950, F951, F952, F953, F954, F955, F956, F957, F958, F959, F960, F961

## 3. Practitioner evidence

#### Attribution models and benchmarks (2.1)
Trade-press and agency sources add dates and rules of thumb to what the platform publishes; none is a controlled test.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Swydo (agency reporting vendor) blog, 2025 or later | In September 2023 Google removed First Click, Linear, Time Decay and Position-Based models from Google Ads and GA4. [P] | Date reported by the author | The platform's pages confirm the removal and upgrade to data-driven but give no date; the date is unconfirmed. |
| Same source | Google Ads now offers only Data-Driven Attribution and Last Click as meaningful models; affected accounts moved to Data-Driven. [P] | Time-sensitive, no date | Matches the platform's pages. |
| Same source | Use DDA when an account has about 3,000 ad interactions and 300 conversions in 30 days. [P] | Opinion built on the platform's threshold | Matches the "Switch to DDA" figures; the "About data-driven attribution" page recommends 2,000 and 200. |
| Same source | Google says all actions are eligible regardless of volume and recommends 200 conversions and 2,000 interactions over 30 days. [P] | Quotes the platform | Matches one of the two platform pages; the other page sets higher entry figures. |
| Same source | Last click misses 60–85% of B2B revenue because journeys have 8–14 touches. [P] | B2B lead generation; no source named | No platform page gives these numbers; treat as unverified opinion. |
| Focus Digital analysis of 5,000+ accounts, quoted by Swydo, 2025 | Directional ROAS of 5.17:1 for Search, 2.57:1 for Performance Max, 1.72:1 for Smart campaigns, 0.12:1 for Standard Display. [P] | Secondary analysis; ROAS depends on the attribution model and conversion values used | No platform equivalent. Display's low figure is consistent with last click undervaluing it, but that is an inference. [I] |
| Triple Whale 2025 data, quoted by Swydo | 13 of 14 e-commerce verticals saw ROAS decline; only Pets & Animals rose, by 2.5%. [P] | E-commerce | No platform equivalent. |

Sources: F104, F105, F108, F109, F110, F111, F112, F113

#### Conversion windows (2.2)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| LocaliQ 2025 search benchmarks, quoted by Swydo | Cross-industry average conversion rate 7.52%. [P] | Search advertising | Not an official figure. Conversion rate depends on the conversion definition and windows used. [I] |
| Swydo, no date | About 7.5% average Search conversion rate, depending on conversion type. [P] | Source and period not named | Same as above. |
| Swydo, no date | Financial services has the lowest conversion rate of any major vertical at 2.55%, with volatile cost per lead. [P] | Source not named | No platform equivalent. |

Sources: F276, F280, F282

#### Attribution reports (2.3)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Swydo, no date | Performance Max shows conversion contribution by channel (Search, YouTube, Display, Discover, Gmail, Maps, Search Partners) and a channel timeline. [P] | "Now", date not stated | The platform page lists channel performance reporting as beta as of May 2025; the channel list is from the author. |
| Advertiser observations summarized by Swydo, late 2025 | A column called Original Conversion Value appeared and shows value before value rules, new-customer multipliers and lifecycle bonuses. [P] | Account observations | Matches the platform's description of original conversion value. |
| Swydo, no date | Some advertisers lost 90% of reported conversions overnight after failing Consent Mode V2 compliance. [P] | Anecdote, no sample; EEA and UK | The platform says consent mode helps maintain tracking; the 90% figure is not official. |
| Swydo, no date | Expect Google Ads to over-report conversions by 10–30% compared with Shopify or HubSpot. [P] | Opinion, no sample or period | The platform says only that differences of often up to 20% versus third-party analytics are expected. |

Sources: F283, F339, F341, F342

#### Conversion columns and consent (2.4)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Advertiser reports summarized by Swydo, from July 2025 | EU advertisers with missing or non-compliant Consent Mode V2 signals reported disabled personalization, remarketing and conversion tracking. [P] | EU | The platform's pages describe consent mode but do not state this enforcement. |
| Swydo, no date | Consent Mode V2 is mandatory for EEA and UK traffic; without it Google disables conversion tracking, remarketing and personalization. [P] | Opinion | Same as above. |
| Swydo, no date | Enhanced Conversions coverage of 50% or more is the aim; below 30% signals an implementation problem; check it in Goals > Conversions > Diagnostics. [P] | Author guidance, no sample | No platform threshold found. |

Sources: F279, F281, F417, F418

#### Metrics to track and ignore
Practitioner evidence is thin and mostly opinion from one vendor's blog (a reporting-tool vendor); several figures have no named source. Treat them as prompts to check your own data.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Reporting-tool vendor blog, date not stated | Says only about 25% of Google's auto-counted calls are real qualified inquiries [P] | Opinion; local services; source and sample not stated | No official page found covers it; check call quality in your own recordings or CRM |
| Same blog | Unnamed research found only 8% of Vehicle Listing Ad clicks came from core VLA placements in some campaigns [P] | Automotive; unnamed research; some campaigns | No official page covers it |
| Same blog | Average cost per lead about $70 across industries; Auto Repair $28, Restaurants $30, Pets $32 [P] | Source and period not named | No official page covers it; use only as a rough sanity check |
| Same blog | Triple Whale's 2025 dataset of 18,000+ brands put blended Google Ads ROAS for e-commerce at 3.68:1, down 10% year over year [P] | E-commerce; 2025; quoted by the author | No official page covers it |
| Same blog | Quality Score is not a key performance indicator and should not be optimized or aggregated; do not report account-average Quality Score [P] | Quotes Google documentation | Matches the platform's stated position |
| Same blog | Before chasing Search impression share toward 100%, check the extra spend still meets CPA, ROAS or profit targets [P] | Opinion; non-brand terms | No official page covers it |

Sources: F551–F554, F669–F671, F728

#### Conversion modeling
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Same blog, date not stated | Modeled conversions need properly implemented Consent Mode V2 plus at least 700 ad clicks per week per country and domain [P] | Author-stated threshold; EEA and UK; the blog flagged it for checking, and Google's page, in the next column, gives the click figure | A platform page states that consent mode conversion modeling needs a threshold of 700 ad clicks over a 7 day period, per country and domain grouping [M] ([source](https://support.google.com/google-ads/answer/10548233?hl=en)); the platform also says advanced consent mode gives better modeling |
| Same blog | Modeled conversions can recover 10 to 20% or more of conversions for accounts with EEA or UK traffic [P] | No sample given | No official page covers it |

Sources: F715, F716

#### Metrics to track and ignore: returns and break-even
Practitioner sources agree on one idea: judge spend against profit, not against revenue. The margin arithmetic is shown in the third row. The benchmarks are cross-industry averages with sources and periods that the quoting article often does not name, so they are rough context, not targets.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Profitmetrics guide, quoted by an agency blog (Swydo); date not stated | Profit on ad spend (POAS) break-even is 1.0; typical targets are 1.4 for controlled growth and 2.0 or more for maximum profitability [P] | Margin-aware e-commerce; vendor (sells a profit tool); no sample or period | No official page found gives POAS targets. The official pages only say consider lifetime value when judging new customers [M] |
| Agency blog author (Swydo); date not stated | Healthy LTV:CAC (lifetime value to acquisition cost) is 3:1 or higher, top quartile 5:1 or better [P] | SaaS and subscription brands; source not named | No official benchmark found; the official page only says to consider lifetime value [M] |
| Agency blog author (Swydo); date not stated | At 25% gross margin a business needs about 4:1 ROAS to break even before fixed costs [P]. Check: 1 divided by 0.25 is 4 [I] | Worked calculation by the author; ignores fixed costs | Consistent with a POAS break-even of 1.0 [P]; a $100 sale at 25% margin yields $25 of gross profit, so ad cost of $25 equals break-even [I] |
| Agency blog, 2025 benchmarks (sources mostly not named) | Cross-industry average cost per action $70.11, up 5.13% year over year; average CPC $5.26, up 12.88%; average CTR 6.66%, up 3.74%; CPCs rising for five straight years at about 12 to 13% [P] | Cross-industry; the CPC figure is attributed to a Search Engine Journal analysis; other figures have no named source | None; the platform does not publish industry averages in the pages used |
| Agency blog, 2025 and 2026 (Mega Digital quoted for 2026) | Average Performance Max ROAS about 2.5:1 versus about 5:1 for Search [P]. Average YouTube CPM about $3.50 to $3.53, Shorts about $4, Connected TV $10 to $38 [P] | Cross-industry; period of the ROAS figure not named | Illustration only: a 2.5:1 ROAS at 25% margin returns $0.625 of gross profit per $1 spent, below break-even [I] |

Sources: F892, F893, F894, F895, F896, F903, F904, F911, F912, F913, F914, F915, F918

#### Metrics to track and ignore: diagnosing lost impression share and quality
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Agency blog (Swydo); Google Ads Liaison statement cited | Ad Strength is not used in Ad Rank and has no effect on auction performance [P] | Responsive search ads | Agrees with the platform statement as relayed; the agency article, not a platform page, is the source here [P] |
| Same author | When Search lost impression share is caused by rank, extra budget will not fix it; improve Quality Score components, raise bids or fix creative [P] | Diagnostic framework | A platform page states that a low Ad Rank can be caused by low Quality Score, insufficient bids or restrictive targeting [M] ([source](https://support.google.com/google-ads/answer/7378077?hl=en)); no page found says extra budget will not fix it |
| Same author | For lost share due to budget, raise the budget only if CPA or ROAS is already on target [P] | Practitioner rule | The platform's Display Smart Bidding page says that if a campaign is limited by budget and performing worse than its target CPA or target ROAS, use Maximize conversions or raise the budget [M]. Both hold under different conditions: the practitioner protects efficiency, the page addresses a campaign missing its target |
| Same author | Aim for 60 to 80% impression share on priority non-brand keywords and 90% or more on brand keywords [P] | No sample or period given | No official target exists in the pages used |
| Same author | Quality Score 10 gets about a 50% CPC discount versus baseline, Quality Score 7 about 29% cheaper, Quality Score 3 about 67% more expensive, Quality Score 1 a 400% premium [P] | Source of the multipliers not stated | No official page found publishes these multipliers; treat as unverified |

Sources: F897, F907, F898, F909, F908, F910, F905, F906

#### Metrics to track and ignore: budget control and tracking infrastructure
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Agency blog (Swydo); the word "still" suggests time-sensitive; date not stated | Advertisers cannot manually reallocate Performance Max budget across channels; allocation is algorithmic [P] | Performance Max | The platform's page on channel prioritization and budget allocation says Search, Shopping, Performance Max and Demand Gen campaigns (rolling out) let you set channels to High or Low priority and give Low-priority channels a best-effort daily budget allocation percentage; spend within those limits stays automated [M]. The practitioner claim is therefore too absolute as of December 2026 |
| Same author | Consent Mode V2 has been mandatory for EEA and UK traffic since March 2024 [P] | EEA and UK | Reported from the platform by the author; the platform page used in this part describes app consent modes only [M] |
| Same author | Server-side Google Tag Manager extends Safari ITP cookie life from 7 days to a full year [P] | Author states the claim; not tested by author | No official statement found; the platform states only that the Google tag gateway is globally available (as of 21 May 2025) [M] |
| Same author | Google will not sign a business associate agreement (BAA), so stock Analytics and Google Ads are not HIPAA-compliant [P] | Healthcare advertisers; author claim | Unverified; confirm with Google before relying on it |
| Same author | Financial services advertisers need G2RS Financial Services Verification and non-compliant disclosures get campaigns disapproved [P] | Finance vertical | Part of the point only is supported by the platform; no policy page was in this material |

Sources: F899, F916, F900, F917, F806, F901, F902

## 4. Field hypotheses (untested)

#### Attribution models and windows: video claims [S] to test
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Practitioner in a live Google Ads conversion tracking tutorial (phone calls and lead form) | Call-from-ads conversion actions should use data-driven attribution rather than last click. [S] | Run both models on the action; compare Cost / conv. in Model comparison after a full conversion cycle | Model choice per action is supported; the call-specific advice is opinion. |
| Same video | For call-from-ads conversions, the click-through window can be extended up to 60 days; call-from-website actions support up to 60 days with DDA. [S] | Open the action's settings and see the maximum offered | The platform's pages give 1–90 days generally and no call-specific maximum. |
| Same video | The submit lead form action defaults to data-driven attribution. [S] | Create the action and read the default | Data-driven is the default for most actions per the platform. |
| Same video | The same action defaults to a 90-day click-through window. [S] | Same | Not stated in pages found. |
| Same video | The same action has a 3-day maximum engaged-view window and a 1-day view-through window. [S] | Same | The platform gives 1–30 days for engaged-view on Search, Shopping and Display and 1 day as the recommended VTC window; the "3-day maximum" is not confirmed. |

Sources: F114, F115, F116, F284, F285, F286, F287

#### Attribution models and windows: AI-assistant answers [A] to verify
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google AI advisor answer | Recommends at least 200 conversions and 2,000 interactions over a rolling 30 days; a recommendation, not a hard requirement. [A] | Check the Switch to DDA tab eligibility column | Same as the "About data-driven attribution" page. |
| Same | All conversion actions are eligible for DDA regardless of volume. [A] | Same | Same page; the other page sets higher entry figures for some types. |
| Same | Conversion credit goes to the date of the click, not the conversion. [A] | Compare Conversions with the by-conversion-time column | Agrees with the platform. |
| Same | Google Ads DDA only divides credit among Google paid ad touchpoints. [A] | Read the creditable channels next to the model setting | Partly right for Google Ads. |
| Same | GA4 DDA evaluates the whole cross-channel journey, including organic search, social, referral, email, direct and paid. [A] | Compare a GA4 model report with Google Ads | Platform: for conversions in other Google products such as Analytics, creditable channels may include paid and organic; not stated for all those channels. |
| Same | Attribution models and lookback windows can be checked and changed on the settings page. [A] | Open conversion action settings | Location is vague; the platform names Edit settings. |
| Same | Click-through window defaults to 30 days, range 1–90. [A] | Create a web action and read the default | Range matches the platform; the web default is not stated in pages found. |
| Same | View-through window defaults to 1 day, range 1–30. [A] | Same | The platform gives "typically 24 hours" and a 30-day example; the 30-day maximum is not confirmed. |
| Same | Engaged-view window for video defaults to 3 days. [A] | Same | Matches YouTube follow-on views; the general default is not confirmed. |
| Same | Native Google Ads tags record view-through conversions after an unclicked display or video view. [A] | Check the VTC column | Agrees. |
| Same | Conversions imported from GA4 do not include VTCs. [A] | Compare imported and native action | Agrees with the platform's note that VTCs are not supported for Analytics properties. |
| Same | GA4 key conversions (purchases, leads) default to a 90-day lookback, settable to 30 or 60. [A] | Check the GA4 property setting | Not covered by Google Ads pages found. |
| Same | To line up Google Ads with GA4, use the by-conversion-time column. [A] | Compare the two for one week | Consistent with the click-dating rule. [I] |

Sources: F98, F99, F100, F101, F102, F103, F271, F272, F273, F274, F275, F415, F416

#### Google Ads versus Google Analytics
Claims from an AI assistant (Google's advisor inside the product, date not stated). No creator-video claims were supplied.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| AI assistant answer, date not stated | In GA4 the default lookback window for acquisition events such as first open and first visit is 30 days [A] | Find the setting in GA4 Admin and check the displayed default | No official page found states it |
| AI assistant answer | GA4 records key conversion events on the calendar day the conversion completed [A] | Complete a test conversion and see which day GA4 shows it | Partly supported: official pages say other tools date conversions by conversion date |

Sources: F549, F550

#### Conversion Lift
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| AI assistant answer | Campaigns in a study must keep an aggregated budget of at least $5,000 USD over the study [A] | Check the feasibility panel for your study | Confirmed: the set-up page states the $5,000 minimum budget, and the Bayesian page the directional-results figure |
| AI assistant answer | A study requires at least one compatible conversion action tracked with enhanced conversions turned on, for web or leads [A] | Check set-up eligibility messages | Partly: official pages require a compatible action |
| AI assistant answer | Search, Performance Max, Display, Video, Demand Gen and Android App campaigns are supported; iOS App and travel ads are not [A] | Try to add each campaign type | Consistent with official pages for the supported list and with Android-only user-based app testing |
| AI assistant answer | A campaign can be in only one lift study at a time across Brand Lift, Search Lift and Conversion Lift [A] | Try adding one campaign to two studies | Consistent |
| AI assistant answer | The holdback percentage can be set from 1% to 50% [A] | Check the set-up form | Confirmed: the set-up page gives a holdback of 1% to 50%, and 30% when run with Brand Lift and Search Lift [M] |
| AI assistant answer | Standard tests typically use a 10% to 20% control group [A] | Compare power for two splits on historical data | Not stated by Google: the set-up page gives a range of 1% to 50% and the tool suggests a holdout size; the 10% to 20% remains the advisor's own figure |
| AI assistant answer | A study should run at least 14 days, typically 2 to 4 weeks, to gather conversions and account for lag [A] | Compare certainty at day 14 and day 28 | Partly contradicted: Google says as short as 7 days, with more than 14 recommended, and up to 56 days; "2 to 4 weeks" is not stated |
| AI assistant answer | The account must record at least 1,000 observed conversions per month [A] | Check feasibility with fewer conversions | Confirmed: the set-up page states at least 1,000 observed conversions a month |
| AI assistant answer | Lift studies sit under Experiments, on the Lift studies tab, or on the insights page [A] | Open the menu | Partly consistent with official navigation |

Sources: F660–F668, F694, F714

No video or AI-assistant claims were supplied for these sections.

## 5. What is not known

- The platform publishes no description of how data-driven attribution calculates each interaction's share. No page found gives the model's inputs.
- The platform's pages disagree on data-driven attribution volume: "About data-driven attribution" says all actions are eligible, recommending 200 conversions and 2,000 interactions in 30 days; "About Switch to DDA" says some action types need 3,000 interactions and 300 conversions to become eligible. Which action types need the higher figures is not stated.
- No platform page found states the default click-through window for ordinary web actions, or the maximum view-through window.
- A platform page states that Google no longer supports the first click, linear, time decay and position-based attribution models [M] ([source](https://support.google.com/google-ads/answer/6259715?hl=en)); the rules of these retired models are not described in the pages found, and the retirement date comes only from trade press.
- The platform page says GA4 lacks "ads greedy attribution" and attributes an average 40% loss of conversions to it; the term is not defined in the pages found.
- What "attribution reports process only conversions within the last 7 days" means exactly is terse in the source.
- Which models Model comparison offers now that only two remain is not stated.
- Whether the 3-day engaged-view maximum on lead form actions generally applies is unconfirmed.
- Meridian and marketing mix modelling: Google's documentation gives its model, inputs, default priors, calibration, outputs and optimiser (section 2.10 and the [maths page](maths/meridian-mmm.md)). Not found: a tested accuracy figure against experiments, and default channel bounds for the optimiser. A step-by-step run guide was not read.
- A platform page states that Google Ads reports conversions on the ad impression date, while other reporting tools use the conversion date, a difference called conversion delay [M] ([source](https://support.google.com/google-ads/answer/7457111?hl=en)); official pages still disagree on the average conversion-rate gain from deep linking (2.8 times on most pages, two times on one).
- Pages differ at exactly 50% certainty of lift (shown at "50% or higher" versus "above 50%").
- The exact thresholds for store visit reporting are not publicly disclosed.
- Google names its methods (Bayesian with priors for user-based Conversion Lift; Trimmed Match Design, time-based regression and TBR with matched markets for geo studies) and cites papers for the geo ones, but publishes no sample-size formula, power level or significance test for Conversion Lift beyond the 80% two-sided intervals, the minimums and the feasibility labels; see the [lift tests maths page](maths/lift-tests.md).
- No page found says how modeled conversions are shown separately from observed ones in report columns. The volume needed for consent mode modeling is stated two ways (700 ad clicks over 7 days; 100 clicks per day, basic consent mode only); both are given in section 2.8.
- The official figures on how large the click-to-session gap between Google Ads and Analytics should be are not published.
- The recommended control-group size for Conversion Lift is not stated; Google gives the holdback range (1% to 50%) and the duration limits (7 days minimum, more than 14 recommended, up to 56 days).
- Announced but unreleased features dated 21 May 2025 (reduced-threshold incrementality testing in the Google Ads interface, attributed branded searches, MMM Data Platform API) had no later status in the pages found.
- No platform page found sets a POAS target, LTV:CAC target, impression-share target or Quality Score cost multiplier; all such figures above are single-author claims.
- The figures for cross-industry CPA, CPC, CTR, YouTube CPM and Performance Max ROAS come from an agency article that mostly does not name its source or period.
- The Performance Max channel prioritization rollout covers Demand Gen "rolling out"; which accounts have it as of December 2026 is not stated.
- Whether the HIPAA and G2RS claims hold currently is not confirmed by any platform page in this material.

## 6. Check yourself

1. A buyer sees a YouTube ad, clicks a Display ad, then clicks a Search ad and buys. Why might last click lead you to cut YouTube and Display, and what does the attribution model actually change?
   **Answer:** Under last click only the Search ad gets credit, so the other two look as if they did nothing. The model does not create or remove purchases; it changes which ad, campaign or keyword is shown as responsible, and so the numbers reports and automated bidding use. Data-driven attribution would share the credit, with fractional conversions.
2. You switch a conversion action to data-driven attribution. How do you handle bids and judge the result?
   **Answer:** Past data is not re-counted. Update targets for every conversion counted in the Conversions column, for example change the target CPA by the same percentage as the change in cost per conversion. Expect movement for typically one to two conversion cycles, and wait until the average days to conversion have passed, excluding the most recent weeks, before judging.
3. A shopper clicks an ad on 1 March and buys on 28 March. Is the purchase counted with a 30-day window? With a 14-day window? Which date is it given?
   **Answer:** It counts with a 30-day window and is dated 1 March, the click date. With a 14-day window it does not count at all.
4. Why is it a mistake to treat the view-through conversion column as extra sales?
   **Answer:** A view-through conversion adds credit for people who saw an ad and did not click. In the worked example, adding 4 view-through conversions raised ROAS from 0.8 to 1.2 because credit was added, not because anything more happened. It is not proof the ads caused the sales.
5. What is the difference between the Conversions and All conversions columns, and why does it matter?
   **Answer:** Conversions counts only actions set as Primary and is used for bidding. All conversions adds secondary actions, which are observed only and not used for bidding. Setting early steps such as page view or add to cart as Primary with values double-counts.
6. Google Ads shows 1,000 clicks and Analytics shows 892 sessions from google / cpc. Is something broken? What do you check first if the gap suddenly doubles?
   **Answer:** Not necessarily. Ads counts clicks and Analytics counts sessions, and the two date conversions differently, so a gap is expected. If the gap suddenly doubles, start with whether auto-tagging is on and whether duplicate tags exist, then the link period and timing.
7. Attribution reports can show that Video gets more conversions under data-driven than under last click. Why can't they tell you whether to move budget?
   **Answer:** The reports show correlation, not causation. They show credit moving between campaigns, not additional sales, and cannot tell whether the user would have converted anyway. Experiments answer the causal question.
8. A geo test spends $10,000 and treatment regions record 2,000 conversions, while control regions imply 1,200 would have happened anyway. What are the incremental conversions, relative lift and incremental CPA?
   **Answer:** Incremental conversions are 2,000 - 1,200 = 800. Relative lift is 800 / 1,200 = 66.7%. Incremental CPA is $10,000 / 800 = $12.50, versus $5.26 if 1,900 conversions were attributed to the ads.
9. A lift study shows "No lift". Does that mean the ads do nothing? How do you read certainty of lift?
   **Answer:** No. It means lift was not shown with at least 50% certainty, and thin data gives wide intervals. Certainty of 90% or higher is a very good chance the ads caused the result, 70% to 90% a good chance, and 50% to 70% moderate, to be used directionally. Results also need at least 150 treatment and 65 control conversions.
10. Why do some conversions in your reports come from a model, and how does that change what you check?
    **Answer:** When a browser blocks the cookie, a user declines consent, or someone clicks on one device and buys on another, Google estimates the conversion. A stable total can hide a falling observed share, so check tag health and consent settings, not only the total, and wait before judging recent days. Advanced consent mode gives better modeling than basic.

## 7. Connects to

- [01 — System model](01-system-model.md): the auction and learning period explain why changing a model or target moves performance for a while.
- [02 — Signals](02-signals.md): tags, enhanced conversions, consent mode and offline data produce the conversions this module counts and models.
- [04 — Bidding and budget](04-bidding-budget.md): automated bidding optimizes on the Conversions column, so the model, window and Primary setting change what it learns.
- [11 — Diagnostics](11-diagnostics.md): the order for checking missing or mismatched conversions and the Ads versus Analytics gap carries into a performance-drop investigation.
- [12 — Playbooks](12-playbooks.md): recipes for switching attribution models and running a lift test rely on the steps given here.

## 8. Changelog

What changed in this module after its first check, newest first.

| Date | What changed | Where |
|---|---|---|
| 2026-12-17 | Card G-10: said how Meridian is run and what it outputs is not covered, and that no page read gives its outputs in detail or a run guide. Meridian's documentation gives its model (geo-level, adstock, Hill), inputs, default priors, calibration with experiments, outputs and budget optimiser, so section 2.10 states them and links the new maths page; the open question is narrowed to accuracy against experiments and the optimiser's default bounds | 2.10, 5 |
| 2026-12-17 | Card G-09: said the Conversion Lift holdback range, duration and 1,000-conversion minimum came only from an AI assistant. The set-up page states them (holdback 1% to 50%, 30% with Brand and Search Lift; as short as 7 days, more than 14 recommended; up to 56 days; 1,000 conversions a month; $5,000), so the requirements table now holds them and five hypotheses rows are marked confirmed, partly contradicted or not stated. Certainty of lift now carries Google's definition (1 minus the p-value). The 1.3 to 3.5 interval and the 56-day extension are tied to the geo and user-based pages. The retailer example is labelled illustrative and its closing share corrected (1,100 of 1,900 credited conversions, about 58%, not 1,200 of 2,000) | 2.6, 4, 5 |
| 2026-12-17 | Said Google does not publish how data-driven attribution divides credit. Google's methodology PDF (linked from the Help article) describes two parts, survival analysis, holdback training and the features used; only the formula and numeric weights are unpublished. Glossary and changelog wording changed to match | 1, 2.1 |
| 2026-12-17 | Said no page describes Meridian. Google's Meridian page gives its data sources, reach and frequency modelling and GeoX calibration | 1, 2.10, 5 |
| 2026-12-17 | Said Google does not publish how data-driven attribution works. Google describes the method in words (compare converting and non-converting paths; Analytics Help calls it counterfactual); only the formula is unpublished | 2.1 |
| 2026-12-17 | Said no page states the default click-through window. The conversion windows page does: 30 days click-through, 3 engaged-view, 1 view-through | 2.2 |
| 2026-12-17 | Said no page says how modeled conversions appear in reports. Google says they sit in the Conversions column with observed ones and take up to 5 days to stabilize. Added the second wording of the modelling threshold (100 clicks per day) and a link to the new attribution maths page | 2.8, 5 |
| 2026-12-16 | Numbers 2.9 and 2.10 each appeared twice. 2.9 is now one sub-section: the first copy, then the second. 2.10 keeps the first copy; the second copy's statement that no source describes Meridian or its calibration contradicted it and is removed | 2.9, 2.10 |
| 2026-12-16 | Gave the Demand Gen view-through optimisation default as off in one place and on in another. The two help pages disagree, and both readings are now stated in both places | 2.2, 2.9 |
| 2026-12-16 | Two unknowns about Meridian are now one, matching what section 2.10 says | 5 |
| 2026-12-16 | Called the 700-click modelling figure a practitioner claim and left it to be checked. Google states it | 4, 5 |
