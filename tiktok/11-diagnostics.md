# 11 — Diagnostics

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (1 statement that said something was not known corrected from platform pages)

**Where this sits:** This module comes after you know how ads are delivered, bid, budgeted, and measured. It is what you use when something goes wrong: ads that do not show, or results that suddenly cost more. It leads into the playbooks, which combine these checks into step-by-step recipes.
**Read first:** [01 — How delivery works](01-system-model.md), [04 — Bidding and budget](04-bidding-budget.md), [10 — Measurement](10-measurement.md)
**After this you can:**
- Split cost per result into three numbers and say which one moved.
- Read an ad's delivery status and decide whether to wait, fix, or appeal.
- Use Ad Assistant diagnosis as a lead, and know its limits.
- Work through a low-impressions checklist, one change at a time.
- Find and fix catalog, appeal, permission and payment problems.

## 1. The idea in plain words

Imagine you open Ads Manager on Monday and your ads have stopped bringing in sales. Or they still run, but each sale now costs far more than last week. The tempting move is to start changing things: raise the budget, swap the video, widen the audience, all in one afternoon. Then, if things improve, you have no idea why, and if they get worse, you have no idea what to undo.

This module teaches the opposite habit: look first, then change one thing. The first look is the simplest. Is the ad even allowed to run? An ad that is waiting for review, out of money, or rejected is not an underperforming ad; it is a stopped ad, and the status label tells you so. Many "my ads are broken" moments end here, with a wait or a top-up.

If the ads are running but costly, the next step is arithmetic. The price of a result depends on three things in a row: what it costs to be shown, how many people who see the ad click, and how many who click go on to buy. When results get more expensive, one of those three usually moved more than the others. Find that one, and you know whether to look at the auction and budget, at the creative, or at what happens after the click on your website.

The platform also offers its own helper that points at likely causes. It is handy, but it makes no promise of being right, so you treat it as a lead, not a verdict.

After that come the specific trouble spots: very low impressions, product catalogs with errors, rejected shop ads that can be appealed, automated shop campaigns that seem to ignore some videos, people who cannot see an account because of a missing role, and payments that fail. Each has a short list of checks.

Why should a beginner care? Because most wasted ad money in the first months comes from fixing the wrong thing. A calm, ordered routine is cheaper than guessing.

### Key terms used in this module

- [**diagnosis**](14-glossary.md#diagnosis): Working out why an account behaves as it does before you change anything: identify which measured quantity moved, then look only at the settings that can move it. [I]
- [**decomposition**](14-glossary.md#decomposition): Splitting one number into smaller numbers that multiply together to make it, so you can see which one changed. [I]
- [**CPA**](14-glossary.md#cpa): Cost per acquisition: money spent divided by the number of conversions (the actions you want, such as purchases). [I]
- [**CPM**](14-glossary.md#cpm): Cost per mille, what you pay for every 1,000 impressions; it reflects the auction price of attention. [I]
- [**CTR**](14-glossary.md#ctr): Click-through rate: clicks divided by impressions; it reflects whether the ad and its audience attract a click. [I]
- [**CVR**](14-glossary.md#cvr): Conversion rate, measured here per click: conversions divided by clicks; it reflects what happens after the click. [I]
- [**delivery status**](14-glossary.md#delivery-status): The label Ads Manager shows to say whether an ad, ad group or campaign is being shown and, if not, why; the Status column may add a status detail. [M]
- [**under-delivery**](14-glossary.md#under-delivery): An ad, ad group or campaign shows fewer impressions or spends less than its budget and bid should allow. [I]
- [**suggested action**](14-glossary.md#suggested-action): The platform's recommended fix attached to a status or issue, shown for example as a Fix card or in an action panel. [M]
- [**appeal**](14-glossary.md#appeal): A request that the platform re-review something it rejected or disapproved because you believe the decision was wrong. [M]
- [**Ad Assistant**](14-glossary.md#ad-assistant): The in-product helper in Ads Manager that surfaces performance insights and recommendations; its Diagnosis feature reports likely causes of problems. [M]
- [**CBO**](14-glossary.md#cbo): Campaign budget optimization: the budget is set once at campaign level and shared among ad groups. [M]
- [**catalog**](14-glossary.md#catalog): The product feed you give the platform so product ads can show your items; its Diagnostics tab lists issues, and an Error must be resolved. [M]
- [**GMV Max**](14-glossary.md#gmv-max): The campaign type that automates delivery for Shop sales (GMV is gross merchandise value, the total value of orders); it maximizes total GMV within your ROI target. [M]
- [**GMV Pay**](14-glossary.md#gmv-pay): A payment method that funds ads from Shop earnings; it needs Finance Specialist permission in Seller Center and Finance Manager permission in Business Center. [M]
- [**Post Purchase Survey**](14-glossary.md#post-purchase-survey): A brief, no-cost questionnaire shown to customers right after a purchase on the website. [M]

## 2. Mechanics

### 2.1 The diagnostic chain

When ads do not deliver, or when results get more expensive, the quickest way to waste time is to change many settings at once. A **[diagnosis](14-glossary.md#diagnosis)** is the structured act of working out why an ad account behaves as it does before changing anything: you identify which measured quantity moved, then look only at the settings that can move that quantity. This module teaches that routine. Section 2.1 gives the arithmetic. Later sections cover the statuses you read first, the platform's own diagnosis tool, and fixes for specific problem areas.

#### Decomposition: splitting cost per result into three terms

**[Decomposition](14-glossary.md#decomposition)** means splitting one number into the smaller numbers that multiply together to make it, so you can see which one changed. The number most advertisers care about is cost per acquisition (**[CPA](14-glossary.md#cpa)**): money spent divided by the number of conversions (the actions you want, such as purchases). It splits into three terms [I]:

- **[CPM](14-glossary.md#cpm)** (cost per mille): what you pay for every 1,000 impressions (times an ad is shown). It reflects the auction price of attention.
- **[CTR](14-glossary.md#ctr)** (click-through rate): clicks divided by impressions. It reflects whether the ad and its audience attract a click.
- **[CVR](14-glossary.md#cvr)** (conversion rate, measured here per click): conversions divided by clicks. It reflects what happens after the click: landing page, offer, price, tracking.

The chain is: CPA = (CPM ÷ 1,000) ÷ (CTR × CVR). Why it holds: spend per impression is CPM ÷ 1,000; each impression yields CTR clicks on average; each click yields CVR conversions; so each impression yields CTR × CVR conversions; spend per impression divided by conversions per impression is spend per conversion. [I]

Worked example. A week of ads is compared with the next week. All numbers are illustrative. [I]

| | Impressions | Spend | CPM | Clicks | CTR | Conversions | CVR | CPA |
|---|---|---|---|---|---|---|---|---|
| Week 1 | 100,000 | $500 | $5.00 | 1,000 | 1.0% | 25 | 2.5% | $20.00 |
| Week 2, case A | 100,000 | $650 | $6.50 | 1,000 | 1.0% | 25 | 2.5% | $26.00 |
| Week 2, case B | 100,000 | $500 | $5.00 | 800 | 0.8% | 20 | 2.5% | $25.00 |

Check of week 1: ($5.00 ÷ 1,000) ÷ (0.010 × 0.025) = 0.005 ÷ 0.00025 = $20.00, equal to $500 ÷ 25. [I]

In case A, CTR and CVR did not move; only CPM rose from $5.00 to $6.50, a factor of 1.3, and CPA rose by the same factor (20 × 1.3 = 26). Impressions got more expensive, which points to the auction, the budget and bid settings, or audience size rather than to the creative or the website. In case B, CPM did not move but CTR fell from 1.0% to 0.8%, so the same impressions produced fewer clicks and fewer conversions (CPA × 1.25 = 25). That points to the creative or to who sees it. If only CVR had fallen, the problem sits after the click. [I]

Where the numbers appear: impressions, clicks, spend, CPM, CTR, CVR and CPA are all columns you can show in the Ads Manager reporting table; the decomposition is a calculation you do on them. The platform's help pages give one starting point for a High CPA result: review any recent edits to targeting, bids or creatives [M]. Reading that against the three terms: a targeting or bid edit mostly moves CPM, a creative edit mostly moves CTR, and any of them can move CVR through who arrives [I].

Common mistakes: comparing periods of different length; comparing a period inside the learning phase with a settled one; and stopping at the first term that moved by a little when another moved by a lot. Always rank the three changes by size. [I]

#### Not every "no delivery" is a performance problem

Some zero-delivery reports have mundane causes the platform's pages describe: a status of Under Review means the ad is not delivering and no action is required yet [M]; when the account balance is insufficient, delivery stops until you add funds [M]; and a campaign may be paused for an insufficient daily budget or a too-low ad account balance [M]. Check the status first (section 2.2) before running the decomposition, because a decomposition needs impressions to exist.

#### Time lag in automated rules

An automated rule is a saved instruction that checks a metric and acts when a threshold is crossed. Because results arrive with a delay, the platform advises setting the rule's threshold lower than the value you actually want [M], and a rule checks at most every 30 minutes, so a threshold can be exceeded between checks [M]. Example: if you want to pause an ad group when spend reaches $100, a rule set at exactly $100 may fire only after spend is $104 or $110 because of the lag and the 30-minute gap; setting it at $90 leaves room. The $104 and $110 are illustrative. [I]

#### What the diagnosis tool does and does not promise

TikTok does not guarantee the accuracy of the information the Diagnosis feature generates, or the outcomes of following its recommendations [M]. Treat its output as a lead to check against your own decomposition, not as a verdict.

Sources: F1, F2, F3, F4, F9, F18, F128

### 2.2 Ad and ad group statuses

A **[delivery status](14-glossary.md#delivery-status)** is the label Ads Manager shows to say whether an ad, ad group or campaign is currently being shown to people and, if not, why. The Status column shows the primary delivery status and may add a status detail explaining it [M]. Read the status before anything else: it tells you whether the problem is "waiting", "blocked by you", or "blocked by the platform".

| Status or situation | What it means | What to do |
|---|---|---|
| Active | The ad is running as expected; for a parent (campaign or ad group) it means at least one child ad is [M] | Nothing; if results are poor, move to the decomposition in 2.1 |
| Partial delivery | Only some child campaigns, ad groups, ads or regions are delivering [M] | Open the children and find which are not delivering, then read each status |
| Under Review | Not delivering, and no action is required yet [M] | Wait. Do not edit the ad, because changes can trigger a new review (see below) [M] |
| Insufficient account balance | Delivery stops until you add funds [M] | Add funds, sized against the daily budget (2.7) [M] |
| Account failed review | All ads are paused until the issue is resolved [M] | Resolve the account issue shown; see verification in 2.7 [M] |
| Not Delivering-Not Approved (appeal pending) | An appeal is in progress [M] | Wait; the ad group and ads cannot be edited meanwhile (2.6) [M] |
| Creator authorization revoked | The ad is paused and you must select another video [M] | Choose a different video for the ad [M] |
| Creative asset paused because the Shop published an active product GMV Max campaign | The asset is paused by that publication [M] | See 2.6 [M] |
| LIVE shopping ad before the stream starts | LIVE shopping ads do not run until the livestream has started [M] | Start the livestream, or align the ad schedule with it [M] |

Four things can change an ad's status or trigger a new review: policy compliance, completed scheduled runs, reaching the set budget, and closing or deleting an ad group or campaign [M].

A **[suggested action](14-glossary.md#suggested-action)** is the platform's recommended fix attached to a status or issue. Two forms appear in the facts available: a Fix card, which helps resolve issues that may prevent or limit delivery, such as a rejected creative or a disconnected pixel (the pixel is the tracking code on your website) [M]; and an action panel, in which more than two recommended actions on one row may be grouped by category [M]. If Zalo (a messaging service some advertisers connect) is not connected to Ads Manager, you must log in to the Zalo official account to check authorization [M].

Appeals: submitting an appeal re-reviews the whole ad group, even if you appealed only one ad [M]. A successful appeal starts the ads running and changes their delivery status to Active [M].

Related care for a strong ad group: for a top-performing ad group, keep core settings stable to maintain performance [M].

Sources: F3, F4, F5, F6, F7, F25, F26, F27, F28, F29, F42, F43, F44, F61, F62, F115, F127

### 2.3 Ad Assistant diagnosis

**[Ad Assistant](14-glossary.md#ad-assistant)** is the in-product helper in Ads Manager that surfaces performance insights and recommendations. Its Diagnosis feature reviews ad group performance and reports likely causes of problems.

What it reports and how to open it:
- It can be opened as a shortcut plugin in Ad Assistant to review ad group performance insights [M].
- It can trigger automatically when the system detects meaningful deviations or delivery constraints [M].
- Best-practice pages pair named results with checks. For a High CPA result, review recent edits to targeting, bids or creatives [M]. For insufficient spending, see the checks in 2.4 [M].

Further practices the best-practice pages state: add account balance so funds are sufficient relative to the daily budget [M]; align the optimization goals of all ad groups within the same CBO campaign (CBO is campaign budget optimization, where the budget is set once at campaign level and shared among ad groups) [M]; for a top-performing ad group, keep core settings stable [M].

How to act: read the named result, run the matching check from the list above, make one change, then wait and compare against your decomposition (2.1) before the next change. [I]

Limits. The platform does not guarantee the accuracy of the information or the outcomes of its recommendations [M]. Its own pages also describe the coverage differently:
- The page "How to use the Diagnosis feature with Ad Assistant" says it currently works only on the English interface and supports performance auction campaigns at the ad group level, and notes it is available for performance auction ad groups only [M].
- The page "About Ad Assistant Diagnosis" lists it as available for auction campaigns across all supported objectives [M].

The platform's pages disagree on whether it covers all auction objectives or only performance auction ad groups; check the Diagnosis feature in your own account before relying on it for a given objective.

Sources: F1, F2, F12, F13, F25, F31, F32, F33, F92, F126

### 2.4 Low impressions

**[Under-delivery](14-glossary.md#under-delivery)** means an ad, ad group or campaign shows fewer impressions or spends less than its budget and bid should allow. The checklist below runs from cheapest check to most involved. Work top to bottom and change one thing at a time. [I]

| # | Check | Why it matters | Fix |
|---|---|---|---|
| 1 | Status (2.2) | Review, balance and approval states stop delivery outright [M] | Wait or resolve as in the table in 2.2 |
| 2 | Account balance and daily budget | A too-low balance can pause a campaign, as can too small a daily budget [M] | Add funds so they are sufficient relative to the daily budget [M] |
| 3 | Schedule and time zone | Ad scheduling must follow your account's time zone [M] | Align the schedule with the account time zone [M] |
| 4 | Livestream ads | Livestream ads need the stream to be live when ads are scheduled [M] | Check livestream hours align with the ad delivery schedule [M] |
| 5 | Budget type | With insufficient spending on a lifetime budget, switching can help [M] | Consider switching from a lifetime budget to a daily budget [M] |
| 6 | Bid | A bid that is too low may be the cause of low impressions [M] | Consider increasing it [M] |
| 7 | Competitiveness | The ad may be losing the auction to others [M] | Refresh creatives or gradually increase the budget [M] |
| 8 | Video resolution | The checklist page includes a resolution check | The page states the check as confirming the resolution is below 640 x 640 pixels [M]; this reads oddly, since low resolution is normally the problem, so verify against the live page before acting |

Mechanism for rows 6 and 7: each impression is sold in an auction in which your bid and the ad's expected quality are compared with competitors'. A bid below what winning impressions cost, or a stale creative that people skip, means you win few auctions, so impressions stay low. [I]

Common mistakes: raising the budget sharply while the bid is the real limit; editing many fields at once so you cannot tell which helped; ignoring the time zone when the account was opened for another location.

Sources: F4, F8, F18, F34, F35, F36, F69, F92, F93

### 2.5 Catalog issues and diagnostics

A **catalog** is the product feed you give the platform so product ads can show your items. The Diagnostics tab lets you view total products, available products, and active products in ad delivery [M]. A catalog **Error** is an issue that affects ad performance and must be resolved [M]. Clicking Download in the Diagnostics tab exports a full issue report with the affected items as a CSV file [M]. A "suggested action" is the fix the platform lists beside each issue (see 2.2).

| Issue | Rule | Suggested action |
|---|---|---|
| Image too small | Catalog product images must be at least 500 by 500 pixels [M] | Replace with larger images |
| Image link format | The link must end with .jpeg or .png [M] | Fix the link |
| Image cannot be downloaded | TikTok cannot fetch it | Whitelist the listed TikTok IP addresses on your image host [M] |
| Product links | Must begin with https:// or http:// [M] | Correct the URL |
| Text content | Emojis and control characters are not allowed in product data [M] | Remove them |
| Feed file format | Upload in CSV, XML, TSV or GZIP [M] | Re-export in a supported format |
| Stale feed | A feed not updated in the last 7 days triggers an issue [M] | Update or schedule the feed |
| Frozen catalog | Frozen when there has been no advertising activity in the last 28 days; product review slows or halts [M] | Resume advertising activity |
| No data source | A catalog must be connected to a pixel or app [M] | Connect one |
| Missing GTIN | Products missing a GTIN (global trade item number, the barcode number) need one [M] | Add the GTIN |
| Disapproved for prohibited content | Can be appealed if you believe it is a mistake [M] | Appeal (see 2.6) |

If the issue persists after fixing, an Ads Manager display cache can be cleared by adding &reset_cache=1 to the end of the URL after logging in [M].

Decision this drives: fix Errors first, since they affect performance; then warnings. Mistake to avoid: leaving a catalog idle for weeks and then wondering why products are not approved (28-day freeze). Download the CSV, filter by issue, fix at the feed source rather than item by item, then re-upload. [I]

Sources: F11, F43, F45, F46, F47, F48, F49, F50, F51, F52, F53, F54, F55, F56, F70, F71, F132

### 2.6 Shop Ads appeals and GMV Max fixes

An **[appeal](14-glossary.md#appeal)** is a request that the platform re-review something it rejected or disapproved because you believe the decision was wrong. GMV is gross merchandise value, the total value of orders. GMV Max is the campaign type that automates delivery for Shop sales.

#### One Click Appeal for Shop Ads
- Listed for the Sales objective and LIVE Shopping Ads [M].
- Each ad group can receive only one One Click Appeal review request [M].
- Steps: (1) on a rejected ad group or ad, click the warning icon; (2) View More; (3) Appeal; (4) in the Ad Group Appeal pop-up, enter an appeal reason and supporting materials; (5) Submit [M].
- Pending: the lists show Not Delivering-Not Approved, the Appeal button disappears from the Suggestions module and a "This Ad Group/Ad is under review" message appears [M]. Ad groups and ads cannot be edited [M].
- Outcome: success changes the status to Active [M]; failure shows a disapproved result in the Suggestion module [M], after which you create new ad groups that follow the Advertising Policies [M].
- Mistake: appealing a single ad re-reviews the entire ad group [M], and only one appeal is possible [M], so fix obvious problems in your evidence first.

#### GMV Max creative automation
Why many creatives show Not Delivering: GMV Max retrieves all available videos, including older or lower-quality ones [M]. It maximizes total GMV within your ROI target rather than the highest ROI per creative [M], so exposure is not equal across creatives [M]. Videos with higher spend but lower ROI can still generate more overall GMV and reach [M]. High-performing videos receive more budget, while weaker ones are deprioritized to protect ROI [M]. Only a small part of the campaign budget is reserved for exploring new creatives [M], and spend depends on both quantity and quality of creatives [M].

Example (illustrative [I]): video X spends $800 at ROI 3.0 and returns $2,400 GMV; video Y spends $100 at ROI 5.0 and returns $500. Y has higher ROI but X contributes far more GMV, so GMV Max favors X.

What to do: evaluate creatives by GMV or cost rather than ROI alone [M]. Use Max Delivery mode to boost cold-start campaigns and increase initial delivery [M]. Creative Boost or Accelerate New Creative Testing can prioritize high-potential videos for exploration [M]. A creative asset is paused when its Shop publishes an active product GMV Max campaign [M].

#### Maximize Net Sales
- The account must be eligible and whitelisted [M].
- It is a campaign-level Optimization goal, not changeable after creation [M]. Maximize Net Sales and Maximize Gross Revenue must run in separate campaigns [M].
- No daily budget is needed and account-level budgets do not apply [M].
- A shop that has used it can keep using it for future campaigns even if it no longer meets the entry criteria [M].
- Monitor Cost, Cost per order, Refunded cost and Refund GMV [M]. When an order is refunded, its ad cost is automatically returned to the seller billing account [M].

#### Refunds of ad payments
To fix an unsuccessful refund, click Update Now and enter correct bank account information [M]. A successful refund request is expected to arrive within 60 days [M].

#### GMV Pay
GMV Pay is a payment method that funds ads from Shop earnings. It needs Finance Specialist permission in Seller Center and Finance Manager permission in Business Center [M]. A person given Finance Specialist does not need to be a Seller Center admin [M], and Finance Manager is granted in Business Center without Business Center admin status [M]. Fixes: for an Insufficient balance message, Available to withdraw balance in Seller Center must exceed the amount you want to add [M]; if insufficient, try a longer auto-withdrawal duration [M]; for a mismatched-account message, the ad account email must match the Seller Center contact info [M].

#### Commission Savings eligibility
- Applies only to orders placed through active campaigns [M].
- For ROI-based offers, the campaign ROI target must be at or below the value in the offer [M].
- A shop under punishment status for policy violations may be temporarily ineligible [M].
- Some shop-level waivers depend on the 30-day advertising Take Rate; a Take Rate below the required threshold does not qualify [M]. The threshold itself is not given in the pages available.
- In Seller Center, the Commission Savings banner on the homepage has a Check Details button for product-level details [M]; the Ineligible Products tab lists reasons [M].

Sources: F14, F15, F16, F19, F29, F62, F63, F64, F65, F66, F67, F68, F71, F72, F73, F74, F75, F76, F77, F78, F79, F80, F81, F82, F83, F84, F85, F86, F87, F88, F89, F90, F91, F108, F116, F117, F119, F120, F121, F122, F134, F135, F136

### 2.7 Access and permission problems

Problems that look like "no delivery" are often access problems: the wrong person, wrong role or wrong payment setup.

| Problem | Required or fix |
|---|---|
| Cannot open the new Web Business Suite | The Business Center needs Manage account permission [M]. Deliver ads alone does not grant access [M]. If a TikTok account shows Deliver ads, upgrade it to Manage account [M] |
| Cannot publish or manage community there | Operator or Admin role [M] |
| Cannot see a TikTok account | Standard Business Center members cannot see accounts not assigned to them [M] |
| Change not working | Most permission changes typically take effect within 5–10 minutes [M] |
| Market Scope | Currently available only to a limited number of brands [M]. Admin: full access [M]. Standard: view and edit except private and sensitive account information [M]. Analyst: pages by enabled access, excluding that information [M]; brand perception, merchandise, audience, post-campaign report and Brand Diagnosis are on by default and can be toggled off [M]. Saving may require identity verification [M] |
| GMV Pay | See 2.6 |

Payment failures: ensure funds or available credit cover the payment [M]; verify bank or payment institution information and retry [M]; check you have not reached your payment limit [M]; confirm the card is valid and unexpired [M]; retry with a card that supports 3D Secure Verification (3DS) [M]; disable any VPN or pop-up blocker because it can stop the 3DS page loading [M]. Add funds so they are sufficient relative to the daily budget [M].

Account verification: the email entered must be the same one used to register [M]; TikTok may send a 6-digit code to the account's email or phone [M]; check all folders including spam and trash [M]; if no code arrives, register again with a different email [M].

Salesforce lead integration: selecting anything other than TikTok Leads under App Exchange can cause an error [M]; turn off Prevent Cross-Site Tracking and Block All Cookies, use Google Chrome, and do not run an ad blocker [M].

Bulk export: export ads on a stable network and limit each export to 999 rows [M].

Sources: F10, F17, F57, F92, F94, F95, F96, F97, F98, F99, F100, F101, F102, F103, F104, F105, F106, F107, F109, F129, F130, F131, F137, F138, F139, F140, F141

### 2.8 Post purchase survey and reconciling store orders

A TikTok **Post Purchase Survey** (PPS) is a brief, no-cost questionnaire shown to customers right after a purchase on the website [M]. It is available to all Shopify advertisers and selected WooCommerce, BigCommerce and other advertisers [M]; supports English, French, German, Spanish and Portuguese [M]; and its third question can be a custom multiple-choice question shown as radio buttons, with free-text options [M]. Only one PPS solution can run at a time, so stop another first [M]. Measurement detail is in module 10.

A short reconciliation routine, built from the stated rules [I]:
1. Pull orders from the store for a date range, and ad-attributed orders from Ads Manager for the same range and time zone (ad scheduling follows the account time zone [M]).
2. Subtract refunds: for Maximize Net Sales campaigns, refunded cost returns to the seller billing account [M], so compare Cost and Refunded cost [M].
3. Exclude orders not placed through active campaigns when checking Commission Savings [M].
4. For any date during the outage of 25 to 27 January (caused by a winter storm at a U.S. data center), rely on the fully processed data rather than what was visible then [M].
5. Compare PPS answers with platform attribution as a cross-check, not a replacement.

Sources: F113, F114, F122, F123, F124, F125, F15, F78, F93, F118, F133

## 3. Practitioner evidence

No practitioner evidence was found for this module.

## 4. Field hypotheses (untested)

#### Delivery and budget causes (creator video claims)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video, "Outside of Schedule" (undated) | Low balance pauses campaigns and they may not restart automatically after top-up | Add funds and check the status after 30 minutes | Official pages say delivery stops until funds are added; the restart claim is not stated |
| Creator video, "How To Fix TikTok Ads Not Delivering ! (2025)" | Depleted budgets give zero impressions | Compare spend with budget in the table | Consistent with budget pausing |
| Creator video, "TikTok Ads not delivering? ..." | Manual-payment accounts halt at zero balance | Check Billing balance | Consistent with official balance rule |
| Same video | A date range before campaign start looks like non-delivery | Set the range to include the start date | Not stated in official pages |
| Same video | Future-scheduled ad groups or time-zone mismatch give zero impressions | Compare schedule and account time zone | Official pages say scheduling must follow the account time zone |
| Same video | Depleted daily budget halts delivery; raising it resolves it | Raise the daily budget moderately | Partly supported |
| "Outside of Schedule" video | Lifetime budget exceeded causes Outside of Schedule | Compare spend with lifetime budget | Official status pages found do not define this status |
| Same video | Time zone differing from real location stops expected delivery | Check hour-by-hour delivery | Partly supported |
| Same video | Widening a narrow audience (ages 25-30 in LA to 20-40, or adding San Diego) fixed delivery in one example | Widen one variable and compare delivery | Not stated officially; single example |
| Same video | Full account review for new accounts takes up to 24 hours; submit ads 24 to 48 hours before launch | Note submit and approval times | Not stated in the official facts available |
| Same video | Editing an ad during review restarts review; copyrighted music, misleading claims or inappropriate content are flagged | Do not edit during review; compare | Partly supported |
| "TikTok Ads not delivering? ..." video | Landing pages need terms, business license, contact info, policies, mobile-friendliness; review takes up to 24 hours and checks landing page, app quality, messaging and language; text, captions, subtitles, audio and landing-page language must match the target location | Audit those items | Partly supported |
| Same video | Symbols, gimmicky spelling or conflicting-language multi-country targeting cause rejection or delays | Simplify text; split by country | Not stated officially |

#### Payment claims (creator video)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| "5 Reasons & Solutions TikTok Ads Payment Unsuccessful [Part 1]" | Low balance causes payment failure; top up under Billing > Add Funds | Follow the path | Partly supported |
| Same video | Billing address mismatch fails payment; update under Billing | Match the address to the card issuer | Not stated officially |
| Same video | Payments are rejected for unsupported methods, wrong details or fraud flags; unverified card or PayPal details are declined | Verify details; try another method | Partly supported |
| "How To Fix TikTok Ads Not Delivering ! (2025)" | Manual payment: add balance under Tools > Settings > Payment > Ad Balance | Follow the path | Not stated officially |

Sources: F20, F21, F22, F23, F24, F30, F37, F38, F39, F40, F41, F58, F59, F60, F110, F111, F112, F142, F143, F144, F145, F146, F147, F148, F149, F150, F151, F152

## 5. What is not known

- Whether Diagnosis covers all auction objectives or only performance auction ad groups: the page "How to use the Diagnosis feature with Ad Assistant" states that Diagnosis is available for performance auction ad groups only [M] ([source](https://ads.tiktok.com/resources/help/article/how-to-use-the-diagnosis-feature-with-ad-assistant?lang=en)); the wording of "About Ad Assistant Diagnosis" was not rechecked.
- No page found lists every Diagnosis result category and its exact trigger thresholds.
- The Take Rate threshold for the shop-level Commission Savings waiver is not given.
- The 640 x 640 pixel low-impression check on the optimization checklist page reads as a maximum rather than a minimum; wording awaits verification.
- No official page found defines an Outside of Schedule status.
- How PPS answers reconcile with store orders is not described.

## 6. Check yourself

1. Write the chain that links CPA to CPM, CTR and CVR, and say why it holds.
   **Answer:** CPA = (CPM ÷ 1,000) ÷ (CTR × CVR). Spend per impression is CPM ÷ 1,000; each impression yields CTR × CVR conversions on average; spend per impression divided by conversions per impression is spend per conversion.

2. In a week-over-week comparison, CPM rose from $5.00 to $6.50 while CTR and CVR stayed the same. By what factor does CPA rise, and where do you look?
   **Answer:** CPA rises by the same factor, 1.3 (from $20 to $26). Impressions got more expensive, which points to the auction, budget and bid settings, or audience size rather than the creative or the website.

3. CPM is unchanged but CTR fell from 1.0% to 0.8%. What does that suggest, and what if only CVR had fallen?
   **Answer:** Fewer clicks from the same impressions, pointing to the creative or to who sees it. If only CVR fell, the problem sits after the click.

4. Why check the status before running a decomposition?
   **Answer:** Some zero-delivery cases are mundane (Under Review, insufficient balance, a paused campaign), and a decomposition needs impressions to exist.

5. An ad shows Under Review. What should you do, and what should you avoid?
   **Answer:** Wait, since no action is required yet. Do not edit the ad, because changes can trigger a new review.

6. Why should an automated rule's threshold be set lower than the value you actually want?
   **Answer:** Results arrive with a delay and a rule checks at most every 30 minutes, so spend can pass the threshold between checks.

7. How should you treat the output of Ad Assistant's Diagnosis, and what do the platform's pages disagree on?
   **Answer:** As a lead to check against your own decomposition, because the platform does not guarantee accuracy or outcomes. The pages disagree on whether it covers all auction objectives or only performance auction ad groups, so check it in your own account.

8. Why can appealing a single rejected ad be risky?
   **Answer:** The appeal re-reviews the whole ad group, and each ad group can receive only one One Click Appeal, so fix obvious problems in your evidence first.

9. Why do some creatives in a GMV Max campaign show Not Delivering, and how should you judge them?
   **Answer:** GMV Max maximizes total GMV within the ROI target, not the highest ROI per creative, so exposure is unequal and weaker videos are deprioritized. Evaluate creatives by GMV or cost rather than ROI alone.

10. A catalog has had no advertising activity for several weeks and its products are not being approved. What is the likely cause and fix?
    **Answer:** A catalog is frozen after no advertising activity in the last 28 days, and product review slows or halts. Resume advertising activity.

## 7. Connects to

- [01 — How delivery works](01-system-model.md): auction, learning phase, pacing and ad review explain many of the statuses and cost movements read here.
- [02 — Signals](02-signals.md): disconnected pixels and tracking problems show up as Fix cards and as a falling CVR.
- [04 — Bidding and budget](04-bidding-budget.md): the bid and budget settings behind CPM movements and under-delivery checks.
- [06 — Creative](06-creative.md): a falling CTR points to the creative; rejected creatives need fixing or appeal.
- [07 — Catalog and commerce](07-catalog-commerce.md): the catalog and Shop setup whose issues and GMV Max behavior are diagnosed here.
- [10 — Measurement](10-measurement.md): the reporting columns used in decomposition, and Post Purchase Survey detail.
- [12 — Playbooks](12-playbooks.md): recipes that combine these checks into step-by-step routines.
