# Attribution and modelled conversions: how credit is assigned, and why reported and real numbers differ (TikTok)

Verified on: 2026-12-18 (TikTok Help Center pages read by web fetch on 2026-12-18, each dated by its own "last updated" line; one paper read on arXiv on 2026-12-18; older TikTok facts from 2026-12-05 to 2026-12-18) · Card T-11 · Review: pending (the writer of this page is not its reviewer) · Tags: `[M]` TikTok's own pages, `[E]` TikTok-affiliated research (one paper, with the system it names), `[T]` cited textbook or peer-reviewed theory (none is used), `[I]` our own inference or arithmetic (full list in the [evidence tags](../README.md#evidence-tags)). Every computed number is produced by [`examples/attribution.py`](examples/attribution.py), whose `--check` fails if a number, or a sentence that states an order or a comparison, disagrees with the script.

This page asks how a conversion count in TikTok Ads Manager is made: which touches exist, which one is credited, inside which window, on which day, what TikTok estimates when it cannot see the link, and why the total differs from the shop's, the app-tracking partner's and Google Analytics' counts. It follows the layout of the [Meta page](../../meta/maths/attribution.md) and the [Google page](../../google/maths/attribution.md).

**Read this first.**
- **TikTok publishes the rules of its settings, but no attribution formula and no modelling formula.** The credit rule is last touch with one credit per conversion `[M]` F1, F2; the windows are options `[M]`; modelling is described in words with no number F3. Every formula on this page is bookkeeping we wrote down `[I]`.
- **No textbook or peer-reviewed theory is relied on.** Last touch, first touch and linear credit are rules of bookkeeping, not results to prove; there is no `[T]` claim. Where the page reports research it is one paper by TikTok-affiliated authors, tagged `[E]`, and reported as that paper's own test (section 4.8).
- **The paper is not shown to be TikTok Ads Manager's attribution.** Its authors are TikTok-affiliated, and it says its method runs on top of an existing production attribution pipeline for paid-attributed daily new users; it does not mention Ads Manager and does not say advertisers can use it F4, F5.
- **TikTok's pages give a size for no cause of a difference.** The page names causes of gaps (windows, time zones, dating, matching, modelling) and gives no size for any of them F6, F7. The toy bridge in section 4.7 shows direction only `[I]`.
- **Three wordings the library flagged are dated here, not resolved** (section 4.3, with the MMP window toy in section 4.4): the MMP view-through window (48 or 24 hours), "more than" or "at least" six seconds, and a "June 2" with no year.
- The toy numbers are illustrative inputs, not a benchmark and not TikTok data. Where TikTok states a figure the page says so.

## 1. The question this page answers

1. **How does TikTok decide which ad touch gets the credit for a conversion?** Section 4.1.
2. **Which purchases are inside the window, and which settings exist?** Section 4.2.
3. **On which day does a conversion appear?** Section 4.3.
4. **Why does an app-tracking partner (MMP) or Google Analytics report a different number?** Section 4.4.
5. **How are copies of one event from the Pixel and the Events API kept from being counted twice?** Section 4.5.
6. **What does TikTok model, and what does it say about how modelled counts are shown?** Section 4.6.
7. **Starting from the shop's orders, how do they become the reported conversions, and what can be said about refunds?** Section 4.7.
8. **What does a TikTok paper on incrementality-corrected attribution report?** Section 4.8.
9. **What do GMV Max and Smart+ state about windows and modelling?** Section 4.9.

**The short answers (formulas are `[I]`; the rules are TikTok's):**

- <!--c:sent_credit-->On this four-touch path the last-touch rule gives all 120.00 to T4 (a view), while the rule that lets a click outrank a view gives all of it to T2 (a click); the two rules credit different touches, and every rule's credits add to 120.00, so the rules change who is credited and not how much.<!--/c--> TikTok's reporting uses last touch and gives each conversion to one touch point F1, F2; the Shop Ads page says clicks take precedence over views, the LIVE Shopping Ads page says the most recent click or view, and no page says which holds elsewhere F8, F9.
- <!--c:sent_win-->Of the 14 toy conversions the four settings credit 2, 6, 7 and 13; each wider setting credits more, and the widest credits 11 more than the narrowest with the same 14 purchases behind them.<!--/c-->
- <!--c:sent_date-->Both ways of dating total 7 conversions. Day 1 shows 3 by touch date and 1 by purchase date, which is higher by touch date; and the day-1 figure dated by touch grows from 1 on a day-1 pull to 3 on a day-6 pull, so a recent day dated by the touch is smaller when pulled early than when pulled late.<!--/c-->
- <!--c:sent_mmpview-->Of 7 toy view-then-install gaps a 24-hour MMP view window credits 3 and a 48-hour window credits 6, which is 3 more; the two TikTok pages name different upper limits, so which one applies changes the count.<!--/c--> <!--c:sent_cross-->If TikTok credits 10 installs and 3 of them have a later click on another network, a last-click MMP credits TikTok with 7, 3 fewer than TikTok's own count.<!--/c-->
- <!--c:sent_dedup-->The 6 cases carry 12 records of 6 real orders; with the stated rules 9 purchases are counted, more than the 6 real orders, because 3 of the cases fall outside a rule that matches the copies; with no deduplication at all 12 would be counted, 3 more than with the stated rules.<!--/c-->
- <!--c:sent_mod-->With 80 observed and 12 modelled conversions the reported figure is 92, 12 more than the observed count, and modelled conversions are 13.0% of the reported figure; TikTok's page states no such share and does not say how the two are told apart in reporting.<!--/c-->
- <!--c:sent_bridge-->The shop has 200 orders and the reported count is 126, 74 fewer than the shop count and equal to 63% of the shop count; spend of 3,000.00 gives 23.81 per reported conversion against 15.00 per shop order, so the first is higher than the second although both use the same spend.<!--/c-->

## 2. The idea in plain words

**Credit is a rule for naming one sale's owner.** The sale happened once. A rule looks back through the ad touches of that buyer and writes one ad's name on it. Change the rule and the same sale gets another name; Example 1 adds up each rule's credits `[I]`. TikTok says each conversion is credited to only one touch point, a click, a view or an engaged view F2, and its Events API lets a partner label a conversion with a model name such as last click, first click, linear or even weight and a credit share between 0 and 1 F10, F11.

**A window is a clock that starts at the touch.** A purchase counts only if it follows a touch of that kind within the window set for it F12, F13. The window decides which purchases count, whatever the buyers did; Example 2 counts them on a toy `[I]`.

**A date rule picks the day of the report.** TikTok's reports date a conversion by the ad impression time; other tools date it by the day it happened F14, F15. Example 3 totals the conversions both ways and lists the days.

**Modelling fills a gap in what can be seen.** For campaigns optimised for website events, TikTok may report modelled conversions when actual conversions are unobservable, and only when it is confident the conversion came from the campaign's interactions F16, F17. On iOS dedicated campaigns it models SKAN conversions at ad group and ad level F18.

**Counting is not causing.** All of the above counts who converted after a touch. How many converted because of the ad is a lift question, answered by [split tests and lift studies](lift-tests.md) `[I]`. Section 4.8 reports one paper that corrects an attribution count with experiments.

## 3. Notation

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| t_k | Hours between touch k and the purchase | hours | `[I]` |
| W_click, W_view, W_ev | Windows for click, view and engaged view | days | `[M]` F19, F20, F21 |
| s_k | Share of one conversion credited to touch k, adding to 1 | no unit | `[I]`; the field is `attribution_share` on TikTok's Events API F11 |
| O, M, R | Observed conversions, modelled conversions, reported conversions R = O + M | conversions | `[I]` |
| A | Nominal attributed volume of a channel and day in the paper | users | `[E]` F22 |
| Lift | Conversions with the ad minus without it | users | `[E]` F22 |
| C = 1 - Lift / A | Cannibalization rate | no unit | `[E]` F22 |
| H = A x C | Non-incremental part of the attribution | users | `[E]` F22 |

Sources: F19, F20, F21, F11, F22

## 4. The derivation, step by step

### 4.1 How credit is assigned

**TikTok states `[M]`.** TikTok reporting uses last-touch attribution: a lead, for example, is credited to the last ad the user interacted with F1. A touch can be a click, a view or, where offered, an engaged view, and each conversion is credited to one of them F2. Another TikTok page defines last-touch attribution as giving 100% of the credit to the last touchpoint before purchase F23. The attribution analytics view separates Referred Conversions (TikTok was the last interaction) from Assisted Conversions (TikTok appeared earlier and another channel was last), and its page states no lookback window F24. For Shop Ads an order is never attributed to more than one ad, and when a buyer both clicks and views, the order goes to the most recent ad interacted with, with clicks taking precedence over views F25, F8. For LIVE Shopping Ads, with multiple clicks or views the order goes to the most recent click or view F9. For GMV Max, all orders for the chosen products during the campaign are attributed to it whether or not there was a click or view (section 4.9).

**The developer documentation names the models a partner can report `[M]`.** The Events API ad object takes `attribution_model` examples even_weight, first_click, first_touch, last_click, last_touch and linear, and `attribution_value` is the conversion value times the credit share; the guide's own example is a 120 dollar order credited 25 percent under a linear model, giving 30.0 F10. Touch types listed are click, view, engaged_view, engaged_click, click_to_store, hybrid and other, and `attribution_method` examples include pixel, modeled and SKAN F26. These are fields a partner fills in; they do not say which rule TikTok's own reports use, which the pages above give as last touch `[I]`.

**Our arithmetic `[I]`.** A rule maps a path of touches to shares s_k that add to 1. Example 1 applies four rules to one path and to the 120 order of TikTok's example.

**Worked example 1.**

Inputs: the order value 120.00, the 25% linear share and the resulting 30.0 are TikTok's developer example F10. The path (four touches and their hours before the purchase) is an illustrative input, not a benchmark.

<!--table:credit-->
| Rule | T1 (view, 120 h before) | T2 (click, 72 h before) | T3 (engaged view, 30 h before) | T4 (view, 5 h before) | Total |
|---|---|---|---|---|---|
| Last touch (TikTok's reporting rule) | 0.00 | 0.00 | 0.00 | 120.00 | 120.00 |
| First touch | 120.00 | 0.00 | 0.00 | 0.00 | 120.00 |
| Linear (even weight) | 30.00 | 30.00 | 30.00 | 30.00 | 120.00 |
| Most recent click if any click exists (the Shop Ads page: clicks take precedence over views) | 0.00 | 120.00 | 0.00 | 0.00 | 120.00 |
<!--/table-->

- <!--c:sent_credit-->On this four-touch path the last-touch rule gives all 120.00 to T4 (a view), while the rule that lets a click outrank a view gives all of it to T2 (a click); the two rules credit different touches, and every rule's credits add to 120.00, so the rules change who is credited and not how much.<!--/c-->
- Linear gives <!--c:lin_share-->25%<!--/c--> to each of four touches, <!--c:lin_value-->30.0<!--/c--> of the <!--c:order-->120.00<!--/c-->, which is the figure in TikTok's example.

What the example cannot show `[I]`: the pages do not say how a click on one ad and a later view of another are ranked outside Shop Ads, and they do not publish any multi-touch weights.

Sources: F1, F2, F23, F24, F25, F8, F9, F10, F26

### 4.2 Windows: which purchases count

**TikTok states `[M]`.** TikTok credits a conversion to an ad when the click or impression happened within the lookback window set on the platform F12. At ad group level click-through can be set to 1, 7, 14 or 28 days and view-through to off, 1 or 7 days F19, F20; engaged view-through for app campaigns offers 1 and 7 days F21; the developer fields are `click_attribution_window` (OFF, ONE_DAY, SEVEN_DAYS, FOURTEEN_DAYS, TWENTY_EIGHT_DAYS), `view_attribution_window` (OFF, ONE_DAY, SEVEN_DAYS) and `engaged_view_attribution_window` (ONE_DAY, SEVEN_DAYS), with the click window not updatable once set F27, F28, F29. After moving to the Self-Attributing Network, new ad groups can set click-through to 1 or 7 days, engaged view-through to 1 or 7 days and view-through to off or 1 day F30. The full option list by campaign type is in the [settings reference](../reference/settings.md).

**Defaults, as stated.** Install or first-open conversions are tracked for 7 days after a click or 1 day after a view, and in-app conversions for 90 days after install or app open F31; the Lead goal F32 and Seller Center ad reports F33 default to 7-day click and 1-day view; Shop Ads count an order within 7 days of a click or 24 hours of a view F34, F35. No page read states the default for a standard web ad group `[I]`. Attribution settings lock when an ad group is published, and changing a window does not update past events F36, F37.

**What each touch counts.** View-through counts a conversion after a view without a click, within the window F38; TikTok recommends turning it on and a 24-hour window F39, F40. Engaged view-through counts when the user watched at least 6 seconds, or the whole video if shorter, without clicking; it covers app promotion, lead generation and sales objectives, and app promotion needs the Self-Attributing Network first F41, F42, F43. On iOS dedicated campaigns, SKAN view-through counts only impressions longer than 3 seconds and uses a fixed 24-hour window F44, F45.

**Our arithmetic `[I]`.** A conversion with touch kind k and gap t_k hours is credited if t_k is at most 24 times the window in days for that kind; the pages do not say whether a purchase exactly at the edge counts, so the toy keeps every gap away from an edge.

**Worked example 2.**

Inputs: the four settings use window lengths TikTok lists (1, 7 and 28 days for click; off, 1 and 7 for view; 1 and 7 for engaged view). The <!--c:n_conv-->14<!--/c--> conversions and their gaps are illustrative inputs, not a benchmark.

<!--table:windows-->
| Setting | Click conversions credited | View conversions credited | Engaged-view conversions credited | All credited | Not credited |
|---|---|---|---|---|---|
| 1-day click, view-through off | 2 | 0 | 0 | 2 | 12 |
| 7-day click, 1-day view (the default TikTok states for the Lead goal, Seller Center and installs) | 4 | 2 | 0 | 6 | 8 |
| 7-day click, 1-day view, 1-day engaged view | 4 | 2 | 1 | 7 | 7 |
| 28-day click, 7-day view, 7-day engaged view | 7 | 4 | 2 | 13 | 1 |
<!--/table-->

- <!--c:sent_win-->Of the 14 toy conversions the four settings credit 2, 6, 7 and 13; each wider setting credits more, and the widest credits 11 more than the narrowest with the same 14 purchases behind them.<!--/c-->
- The credited counts are <!--c:win_counts-->2, 6, 7, 13<!--/c--> in setting order; they show what the setting does to the count, not which setting is right. TikTok says the window should be chosen to fit how long customers take to decide F13 `[I]`.

**LIVE Shopping Ads.** The three windows TikTok lists are 7-day click, 1-day view and 30-minute click F46; the 30-minute window counts only orders placed inside the liveroom, and the 7-day and 1-day windows count orders for the same shop or showcases inside or outside it F47, F48. <!--c:sent_lsa-->Of TikTok's three LIVE Shopping Ads windows the 7-day click window is the longest (10,080 minutes) and the 30-minute click window the shortest (30 minutes); the longest is 336 times the shortest.<!--/c-->

Sources: F12, F19, F20, F21, F27, F28, F29, F30, F31, F32, F33, F34, F35, F36, F37, F38, F39, F40, F41, F42, F43, F44, F45, F13, F46, F47, F48

### 4.3 The conversion date: impression time or conversion time

**TikTok states `[M]`.** TikTok reports conversions by the impression time of the ad that led to them F14; Ads Manager dates a conversion by the day of the ad click or impression, while MMPs may date it by the day the conversion happened F15. The Real-time columns, switched on through Custom Columns, show data by when events occurred F49. Conversion Insights filters by ad impression time by default, has a real-time option based on when the event happens, and says to use impression time when comparing with Ads Manager F50, F51. The developer basic reports offer both: conversion and result metrics counted by impression time, and real_time_conversion and real_time_result counted by conversion time F52. For Shop Ads, a purchase made the day after a click is recorded on the day of the click in these reports F53 (module [10](../10-measurement.md), section 2.10).

**Time zones `[M]`.** The reporting time zone is set when the ad account is created and cannot be changed F54, F55; Ads Manager supports only offsets of a full or half hour and no daylight saving F56, F57. A time-zone mismatch between TikTok and a third-party tool can change the recorded metrics F58. Developer report dates are in the ad account time zone, or UTC+0 with `query_in_utc0` F59.

**Worked example 3.**

Inputs: seven conversions with the day of the ad touch and the day of the purchase are illustrative inputs, not a benchmark. The time zones and purchase moments are illustrative; the offsets are of the full-hour and half-hour kind TikTok supports.

<!--table:dating-->
| Day | Conversions dated by the ad touch (impression time) | Conversions dated by the purchase (conversion time) | Dated by touch, as pulled on day 1 | Dated by touch, as pulled on day 2 | Dated by touch, as pulled on day 3 | Dated by touch, as pulled on day 6 |
|---|---|---|---|---|---|---|
| Day 1 | 3 | 1 | 1 | 1 | 2 | 3 |
| Day 2 | 2 | 1 | - | 1 | 1 | 2 |
| Day 3 | 2 | 2 | - | - | 1 | 2 |
| Day 4 | 0 | 1 | - | - | - | 0 |
| Day 5 | 0 | 1 | - | - | - | 0 |
| Day 6 | 0 | 1 | - | - | - | 0 |
| Total | 7 | 7 | 1 | 2 | 4 | 7 |
<!--/table-->

- <!--c:sent_date-->Both ways of dating total 7 conversions. Day 1 shows 3 by touch date and 1 by purchase date, which is higher by touch date; and the day-1 figure dated by touch grows from 1 on a day-1 pull to 3 on a day-6 pull, so a recent day dated by the touch is smaller when pulled early than when pulled late.<!--/c-->

<!--table:zones-->
| Account time zone | Purchases on 1 December | Purchases on 2 December | Purchases on 3 December | Total |
|---|---|---|---|---|
| UTC+0 | 1 | 3 | 1 | 5 |
| UTC+8 | 0 | 2 | 3 | 5 |
| UTC+5:30 | 0 | 3 | 2 | 5 |
| UTC-5 | 2 | 2 | 1 | 5 |
<!--/table-->

- <!--c:sent_tz-->The same 5 purchases show 3 on 2 December in a UTC+0 account and 2 in a UTC+8 account, so a time-zone mismatch moves purchases between days; each zone still totals 5.<!--/c-->

**Three wordings the library flagged `[I]`.**
- **MMP view-through window.** The reporting-discrepancies page gives MMP view-through windows of 1 to 48 hours; the View-through Attribution page says most MMPs offer 1 to 24 hours; the pages do not reconcile them F60. <!--c:sent_page_mmp-->The page that gives MMP view-through windows of 1 to 48 hours is dated 2 months later than the page that says most MMPs offer 1 to 24 hours, so the 48-hour page is the newer of the two, though neither says it replaces the other.<!--/c-->
- **Six seconds.** The Engaged View-Through Attribution page words the rule as at least 6 seconds F61; the Self-Attributing Network page words it as more than six seconds F62. <!--c:sent_page_evta-->The page that says engaged view means more than six seconds (April 2025) is dated 19 months earlier than the page that says at least 6 seconds (November 2026), so the 'at least' wording is on the newer page.<!--/c--> The Marketing API metric engaged_view (6-second focused views) adds a third wording: at least 6 seconds, a full play if the video is shorter, or at least 1 engagement within the first 6 seconds F125; the pages read do not state whether that metric is what drives EVTA credit. Use "at least 6 seconds, or the whole video if shorter".
- **June 2.** The Performance Comparison page says the 90-day lookback "will start populating accurately after June 2nd" with no year F63. <!--c:sent_page_june-->The Performance Comparison page is dated November 2026; a June 2 in 2026 would be 5 months before that date and a June 2 in 2027 would be 7 months after it, so the earlier reading is the nearer one, but the page gives no year and the page cannot settle it.<!--/c-->

Sources: F14, F15, F49, F50, F51, F52, F54, F55, F56, F57, F58, F59, F60, F61, F62, F63

### 4.4 TikTok against an MMP and Google Analytics

**TikTok states `[M]`.** The reporting-discrepancies page lists four causes: attribution methodology (TikTok self-attributes within its lookback window, while MMPs mostly use last click and deduplicate across networks), time zone, lookback windows that may be set differently, and reporting timing F6. The Ads Manager window controls only Ads Manager reporting, not the MMP's, and TikTok says to keep the two the same F64, F65. Under the Self-Attributing Network the MMP keeps final attribution and SAN improves recognition and reporting in Ads Manager without affecting the MMP's final logic; the page does not describe how SAN deduplicates or how its counts differ from the MMP's F66. Engaged view-through conversions appear in MMP reports as click-through F67. For Google Analytics the conversion-discrepancies page names: session tracking (GA UTM tags are single-session, the TikTok Pixel multi-session, and TikTok credits conversions completed within 24 hours of the click), the in-app browser, GA measuring all channels with last click as its default, different matching methods, ad blocking and dating by impression time F7, F68, F69, F70, F71, F14. The Google Analytics connection can compare attribution results with TikTok for the purchase key event only F72. After a move to SAN, TikTok advises keeping the legacy integration active for at least 60 days and says conversions and clicks may fluctuate on the day of the transition F73.

**Our arithmetic `[I]`.** Three of these causes can be counted on a toy.

**Worked example 4.**

Inputs: the two MMP view-through limits (48 and 24 hours) are the two TikTok pages' wordings F60. The gaps and install counts are illustrative inputs, not a benchmark.

<!--table:mmpview-->
| Hours from the ad view to the install | Credited with a 24-hour MMP window | Credited with a 48-hour MMP window |
|---|---|---|
| 3 h | yes | yes |
| 10 h | yes | yes |
| 20 h | yes | yes |
| 26 h | no | yes |
| 40 h | no | yes |
| 47 h | no | yes |
| 60 h | no | no |
| Credited | 3 | 6 |
<!--/table-->

- <!--c:sent_mmpview-->Of 7 toy view-then-install gaps a 24-hour MMP view window credits 3 and a 48-hour window credits 6, which is 3 more; the two TikTok pages name different upper limits, so which one applies changes the count.<!--/c-->

<!--table:evta-->
| Touch kind | Ads Manager split | MMP split (engaged views shown as clicks) |
|---|---|---|
| Click-through | 5 | 9 |
| View-through | 3 | 3 |
| Engaged view-through | 4 | 0 |
| Total | 12 | 12 |
<!--/table-->

- <!--c:sent_evta-->For 12 toy installs the MMP shows 9 click-through installs against 5 in Ads Manager, higher by 4, because engaged views are shown as clicks; the totals are equal.<!--/c-->
- <!--c:sent_cross-->If TikTok credits 10 installs and 3 of them have a later click on another network, a last-click MMP credits TikTok with 7, 3 fewer than TikTok's own count.<!--/c--> TikTok's pages say MMPs mostly credit the last click and deduplicate across networks F74, which is the case this toy counts; they give no size.

Sources: F6, F64, F65, F66, F67, F7, F68, F69, F70, F71, F72, F73, F60, F74

### 4.5 Deduplication across the Pixel and the Events API

Module [02](../02-signals.md) section 2.7 holds the settled rule (T-10); this section only runs it.

**TikTok states `[M]`.** The developer page: events with the same event source ID, event name and `event_id` are duplicates; TikTok keeps the first and discards later ones received within 48 hours of it; a duplicate within 5 minutes is merged into the first where possible F75, F76, F77. The Help Center page words the Pixel-plus-server case as merged or deduplicated when the copy arrives more than 5 minutes after the first and within 48 hours, and its rendered text does not say what happens inside the first 5 minutes F78, F79. When the Events API sends no `event_id` but the `_ttp` cookie, TikTok tries cookie-based deduplication with a 5-minute window, dropping only Events API events F80, F81, F82. Different events split between the channels need no deduplication F83.

**Worked example 5.**

Inputs: the rule is the developer page's (48 hours, 5 minutes); the order IDs and gaps are illustrative inputs, not a benchmark. The pages say nothing about a copy arriving after the stated window, so the toy counts it as a second purchase and says so `[I]`.

<!--table:dedup-->
| Case (browser copy first) | Gap between the copies | Server copy carries | Purchases counted |
|---|---|---|---|
| Same event_id, 20 minutes apart (the module 02 order: 50.00 USD) | 20 min | event_id | 1 |
| Same event_id, 2 minutes apart | 2 min | event_id | 1 |
| Different event_id on the two copies | 20 min | event_id | 2 |
| Same event_id, 49 hours apart (outside the stated window) | 2,940 min | event_id | 2 |
| Server copy without event_id, 3 minutes after the browser copy, _ttp cookie sent | 3 min | no event_id | 1 |
| Server copy without event_id, 30 minutes after the browser copy, _ttp cookie sent | 30 min | no event_id | 2 |
<!--/table-->

- <!--c:sent_dedup-->The 6 cases carry 12 records of 6 real orders; with the stated rules 9 purchases are counted, more than the 6 real orders, because 3 of the cases fall outside a rule that matches the copies; with no deduplication at all 12 would be counted, 3 more than with the stated rules.<!--/c-->

Sources: F75, F76, F77, F78, F79, F80, F81, F82, F83

### 4.6 What TikTok models

**Web `[M]`.** The About Web Modeled Conversions page (last updated February 2025) covers campaigns optimised for website events: TikTok may report modelled conversions when actual conversions are unobservable F16. It says TikTok analyses ad interaction data and aggregated datasets to find additional unobserved conversions, bases modelled figures on actual conversion data where the link between ad interactions and the event is strong or the data partial, validates and refines the models against ground truth datasets, reports a modelled conversion only when confidence is high that it came from the campaign's interactions, and admits modelled solutions may not be perfect F84, F85, F17. It states no number, threshold or confidence level, does not say how modelled conversions are labelled or separated from observed ones in reporting, and names no opt-out F3. Google Analytics, for comparison, receives modelled conversions for some channels F86.

**iOS `[M]`.** On iOS 14 or later dedicated campaigns, Ads Manager reports SKAN data only, so it can differ from MMP reports F87. SKAN conversions for campaigns with more than one ad group are modelled from first-party ad engagement signals and statistical methods, only at ad group and ad level; the page says nothing about labels F18, F88. SKAN conversions can be delayed by a random period of up to 72 hours and are reported when TikTok receives them F89; TikTok advises waiting 72 hours after launch and after each adjustment and 72 more before judging overall performance F90. SKAN 4.0 has three windows (0-2, 3-7 and 8-35 days) and reporting up to 35 days F91, F92; the source_id data improves TikTok's modelling for ad groups and creatives F93. MMP-side modelling settings (Adjust's probabilistic modelling window, Kochava's modelled lookback window and similar) are named on the iOS real-time reporting page, which also says that turning off SKAN reporting removes SKAN data from Ads Manager and MMP reporting F94, F95, F96. Module [10](../10-measurement.md) section 2.6 gives the postback timing.

**AdAttributionKit and aggregated measurement: not stated.** The TikTok pages read do not mention Apple's AdAttributionKit F97, and the pages read describe no aggregated event measurement feature of TikTok's own.

**Other cases: not stated.** The pages read give no modelled-conversion rule for consent gaps, for offline events, for Smart+ or for GMV Max.

**Worked example 6.**

Inputs: the observed and modelled counts are illustrative inputs, not a benchmark; TikTok states no modelled share. The delays are illustrative, within the up-to-72-hour limit TikTok states F89.

- <!--c:sent_mod-->With 80 observed and 12 modelled conversions the reported figure is 92, 12 more than the observed count, and modelled conversions are 13.0% of the reported figure; TikTok's page states no such share and does not say how the two are told apart in reporting.<!--/c-->

<!--table:skan-->
| Hours after the installs | Conversions visible | Conversions not yet reported |
|---|---|---|
| 24 h | 4 | 8 |
| 48 h | 7 | 5 |
| 72 h | 12 | 0 |
<!--/table-->

- <!--c:sent_skan-->With delays of up to 72 hours, a report pulled at 24 hours shows 4 of 12 toy conversions and one pulled at 72 hours shows 12, 8 more.<!--/c-->

Sources: F16, F84, F85, F17, F3, F86, F87, F18, F88, F89, F90, F91, F92, F93, F94, F95, F96, F97

### 4.7 The bridge: from shop orders to reported conversions, and refunds

Each step below follows a cause TikTok's pages name; the sizes are illustrative `[I]`. TikTok's pages give the causes, never the sizes F6, F7.

1. **Orders in the shop** are not conversions: a conversion needs an ad touch inside the window (sections 4.1, 4.2).
2. **Orders with no TikTok touch** are not credited, except in GMV Max, which counts all orders for the chosen products (section 4.9) `[I]`.
3. **Orders outside the window** are not credited (section 4.2).
4. **Copies of one event** are counted once only if the deduplication rule matches them (section 4.5).
5. **Modelled conversions** are added where TikTok is confident (section 4.6).
6. **Refunds** are a different leg: nothing says reported ROI or gross revenue excludes them. The Maximize Net Sales goal is the only place in the pages read where refunds are subtracted `[I]`, and its own example is a gross ROI target of <!--c:net_example-->10 and a 10% refund rate give 9<!--/c--> (gross target and refund rate, then the Net Sales target) F98 `[I]`.
7. **Day and time zone** move conversions between days without changing the total (section 4.3).

**Worked example 7.**

Inputs: every number is an illustrative input, not a benchmark and not TikTok data, except the Net Sales example (a gross target of 10 and a 10% refund rate giving 9), which is TikTok's F98.

<!--table:bridge-->
| Step | What happens | Working | Conversions |
|---|---|---|---|
| 1 | Orders in the shop for the week | 200 | 200 |
| 2 | Remove orders with no TikTok ad touch at all | - 70 | 130 |
| 3 | Remove orders whose touch is outside the window | - 14 | 116 |
| 4 | Events received if the same orders arrive from Pixel and Events API with no event_id match | + 9 | 125 |
| 5 | Deduplication keeps one record per order | - 9 | 116 |
| 6 | Add modelled conversions (our assumed size) | + 10 | 126 |
<!--/table-->

- <!--c:sent_bridge-->The shop has 200 orders and the reported count is 126, 74 fewer than the shop count and equal to 63% of the shop count; spend of 3,000.00 gives 23.81 per reported conversion against 15.00 per shop order, so the first is higher than the second although both use the same spend.<!--/c-->
- <!--c:sent_refund-->If the reported revenue (6,300.00) is gross of refunds, a 10% refund rate leaves 5,670.00 net, so a return of 2.10 on gross revenue is 1.89 on net revenue, lower by 0.21; TikTok's pages read do not say whether the Product GMV Max ROI is gross of refunds.<!--/c-->

Reading `[I]`: the reported count is neither the real order count nor a count of sales the ads caused. It is a count of sales TikTok linked, or estimated, to follow an ad touch inside the window, with the dating and time-zone rules applied. Incrementality is the [lift-test](lift-tests.md) question; for the Net Sales goal and the return figure of GMV Max see the [GMV Max and Smart+ page](gmv-max-smart-plus.md).

Sources: F6, F7, F98, F99

### 4.8 A TikTok paper on incrementality-corrected attribution (reported as the paper's own test)

**Who and what `[E]`.** "Attributed, But Not Incremental: Cannibalization-Corrected Attribution for Large-Scale Advertising" (Li, Yuan, Yang, Chen and Song; accepted at ADKDD 2026; arXiv 2606.26690, submitted 25 June 2026). All five authors give TikTok as their affiliation. Its system is the paper's own: a correction layer on top of a production attribution pipeline for paid-attributed daily new users, with channels and markets that the paper does not define; it does not mention Ads Manager and does not say advertisers can use or see the output F100, F4, F5. This page therefore reports it as that paper's test and does not say TikTok's advertiser-facing reports use it.

**Method, as the paper states it `[E]`.** Let A be the nominal attributed volume; Lift the conversions with the ad minus without it; the cannibalization rate C = 1 - Lift / A; the non-incremental part H = A x C; and the corrected volume A x (1 - estimated C) F22. Because C cannot be observed in production, the first step (ETDC) predicts daily lift per channel from a proxy block for the organic baseline, a temporal block and a channel-state block, trained on sparse experiment lift with a Huber loss; the deployed predictor is a generalized linear model F101. The second step (HCA) splits a calibrated parent total among child nodes so that they sum to the parent and each child's share lies between 0 and its attributed volume, using propensity weights and redistributing any residual among siblings F102.

**Worked example 8 (the paper's formulas on toy numbers `[I]`).**

Inputs: the formulas are the paper's F22; the volumes and lifts are illustrative inputs, not the paper's data (it publishes none).

<!--table:cannib-->
| Channel | Attributed volume A | Measured lift | Cannibalization rate C = 1 - lift / A | Non-incremental part H = A x C | Corrected volume A x (1 - C) |
|---|---|---|---|---|---|
| Channel 1 | 100.0 | 60.0 | 0.40 | 40.0 | 60.0 |
| Channel 2 | 80.0 | 60.0 | 0.25 | 20.0 | 60.0 |
| Channel 3 | 50.0 | 20.0 | 0.60 | 30.0 | 20.0 |
| All three | 230.0 | 140.0 | 0.391 | 90.0 | 140.0 |
<!--/table-->

- <!--c:sent_cannib-->On the toy figures the overall cannibalization rate is 0.391; Channel 3 has the highest rate (0.60) and Channel 2 the lowest (0.25), so one overall rate would be too high for Channel 2 and too low for Channel 3.<!--/c-->
- The corrected volume A x (1 - C) equals the measured lift in each row, as the formula says; the paper's point is that C must be predicted for the days with no experiment F101.

<!--table:alloc-->
| Child | Attributed volume (cap) | Weight | Share by weight alone | Share with the cap and redistribution | Weight alone exceeds the cap |
|---|---|---|---|---|---|
| Child 1 | 10.0 | 0.5 | 45.0 | 10.0 | yes |
| Child 2 | 80.0 | 0.3 | 27.0 | 48.0 | no |
| Child 3 | 50.0 | 0.2 | 18.0 | 32.0 | no |
| Total | 140.0 | 1.0 | 90.0 | 90.0 |  |
<!--/table-->

- <!--c:sent_alloc-->By weight alone Child 1 would take 45.0, more than its attributed volume of 10.0; the cap holds it to 10.0 and the other 80.0 goes to its siblings, so the children still add to 90.0.<!--/c-->
- The proportional redistribution of the residual is our reading of "redistributed within the sibling set"; the paper's text fixes the constraints, not the exact rule F102 `[I]`.

**Data and results, as the paper reports them `[E]`.** The evaluation is forward in time on 18 rounds of channel-level A/B incrementality experiments covering up to eight markets, against Raw Attribution and a Device ML baseline; absolute lift values and per-round sizes are withheld F103. Table 1 gives an error index of 1.00 (Raw Attribution), 0.31 (Device ML, 69.11% reduction) and 0.09 (ETDC+HCA, 91.38% reduction), with a median signed relative error of 0.60% for ETDC+HCA F104. Table 2 gives signed relative errors on representative slices of 179% to 334% for Raw Attribution (an overestimate in every slice), -75% to 58% for Device ML and -7% to 10% for ETDC+HCA F105. <!--c:sent_paper-->From the printed indexes 1.00, 0.31 and 0.09 the reductions work out at 69.00% and 91.00%, against the printed 69.11% and 91.38%; the gaps (0.11 and 0.38 points) are within what rounding an index to two decimals allows (up to half a point), so the table is internally consistent.<!--/c-->

**Deployment, as the paper states it `[E]`.** The correction layer feeds net incremental ROI, budget allocation, channel diagnosis and campaign evaluation, and after deployment across multiple global TikTok markets the measured cannibalization rate fell by about <!--c:p_drop-->15<!--/c--> percentage points following budget and traffic adjustments; the paper gives no baseline period, no measurement method for that figure and no controlled comparison, so it does not show the correction caused the fall F4 `[I]`.

**Limits the paper states `[E]`.** Results depend on experiment quality and coverage; proxy variables need monitored relevance and approximate exogeneity; fine-grained outputs are calibrated allocations, not unit-level causal effects; negative cannibalization and spillover are diagnostics F106.

Sources: F100, F22, F101, F102, F103, F104, F105, F4, F106, F5

### 4.9 Leftovers from the GMV Max and Smart+ page

The [GMV Max and Smart+ page](gmv-max-smart-plus.md) (T-09) left four points for this page; module [07](../07-catalog-commerce.md) states the same facts.

| Point | What TikTok's pages say | Not stated |
|---|---|---|
| Windows, Product GMV Max | All paid and organic orders for the chosen products while the campaign runs are attributed, with or without a click or view; examples only: a purchase within 1 day of a view or click counts, one 3 days later does not F107, F108, F109 | A formal window, and what happens between 1 and 3 days |
| Windows, LIVE GMV Max | All paid and organic conversions in the chosen LIVE event, orders from all shops during the event; orders after the viewer leaves are not attributed F110, F111, F112 | A day-count window beyond the LIVE event itself F113 |
| Windows, LIVE Shopping Ads, for contrast | 7-day click, 1-day view and 30-minute click F46 | None |
| Smart+ (Web, App, Upgraded) | Read in full on 2026-12-18 (the fetch text ended after the page footer; the main article was complete): the Web page (March 2026), the App page (August 2026) and the Upgraded Smart+ page (October 2026) mention no attribution window, no view-through or engaged view-through and no modelled conversions, and do not define what ROAS, installs, conversions or cost per result count F114, F115, F116, F117, F118, F119 | Windows, what a Smart+ ROAS counts, and any modelled-conversion rule |
| Modelled conversions, GMV Max and Smart+ | No page read states one | Everything |
| Refunds in reported ROI | The Product GMV Max reporting page defines ROI as gross revenue over cost and does not say how refunds are treated F120; the Net Sales goal subtracts them F98 | Whether the ROI is gross of refunds |
| View-through | The Product GMV Max examples mention a view and a click alike F121; LIVE Shopping Ads have a separate 1-day view window | A view-through setting for GMV Max |

Sources: F107, F108, F109, F110, F111, F112, F113, F46, F114, F115, F116, F117, F118, F119, F120, F98, F121

## 5. What TikTok states, what is the paper's, what is not stated

**TikTok states `[M]`:**
- Last-touch reporting with one credit per conversion, Referred and Assisted Conversions, and the Shop Ads and LIVE Shopping Ads tie rules (section 4.1).
- Window options and defaults, the lock, view-through and engaged view-through definitions, and the SAN option set (section 4.2).
- Dating by impression time, the Real-time columns, and a fixed account time zone (section 4.3).
- Four causes of MMP differences and the causes of Google Analytics differences, with no size for any (section 4.4).
- The deduplication rule on the developer page, 48 hours and 5 minutes (section 4.5).
- That TikTok models web conversions only when confident, models SKAN conversions at ad group and ad level, and delays SKAN reporting by up to 72 hours (section 4.6).

**The paper's own test `[E]`:** the cannibalization-corrected attribution of section 4.8, its experiments, its error indexes and its deployment statement, none of them shown to be Ads Manager's reporting.

**Theory `[T]`:** none is used.

**Our reasoning `[I]`:** the credit-rule table, the window and date counts, the toy bridge, the toy modelled share and the toy allocation.

**Not stated by TikTok, so unknown:**
- any attribution formula or multi-touch weights;
- how a click and a later view on different ads are ranked outside Shop Ads and LIVE Shopping Ads;
- the default window of a standard web ad group;
- whether a purchase exactly at a window edge counts;
- which of the 48-hour and 24-hour MMP view-through limits is current, and the year of the "June 2";
- the share of conversions that is modelled, how modelled conversions are labelled in reporting, any opt-out, and any modelling rule for consent gaps, offline events, Smart+ or GMV Max;
- anything about AdAttributionKit;
- how the Self-Attributing Network's counts differ from the MMP's;
- whether reported ROI is gross of refunds, outside the Net Sales goal;
- whether the paper's method is used in any report an advertiser sees.

## 6. What this means in practice

Only where the sources support it; `[I]` marks our inference.
1. **Write the window, the date rule and the time zone next to every number.** Each moves the count with no change in sales (sections 4.2, 4.3) `[I]`.
2. **Compare TikTok with an MMP or Google Analytics only after matching the windows, date range and time zone**, as TikTok's own pages advise F65, F58.
3. **Send the same `event_id` from the browser and the server** so copies are kept once (section 4.5) F122.
4. **Wait before judging recent days**: a day dated by the touch keeps gaining conversions (section 4.3), and SKAN data arrives up to 72 hours late (section 4.6) F90 `[I]`.
5. **Do not read a reported conversion as a sale the ad caused**, and do not read a modelled conversion as an observed one `[I]`. Measure cause with a [lift test](lift-tests.md).
6. **Do not compare a GMV Max return with a Video or Product Shopping Ads return** without noting the different attribution; see the [GMV Max and Smart+ page](gmv-max-smart-plus.md).

## 7. Related pages

- [10 Measurement](../10-measurement.md): windows, MMP tracking, SKAN, Shop and Seller Center metrics.
- [02 Signals](../02-signals.md): Pixel, Events API, event ID and deduplication (section 2.7).
- [09 App promotion](../09-app.md): MMP and SAN set-up.
- [24 Reporting and brand measurement](../24-reporting-brand-measurement.md): modelled conversions, attribution analytics.
- [Settings reference](../reference/settings.md): window enums and options.
- [Split-test and lift-study statistics](lift-tests.md) and [GMV Max and Smart+](gmv-max-smart-plus.md).
- Counterparts: [Meta](../../meta/maths/attribution.md) and [Google](../../google/maths/attribution.md). Media-mix data from TikTok is left for card T-14.

## 8. Sources

TikTok Help Center pages read on 2026-12-18: About Web Modeled Conversions; How to view Performance Comparison analytics; About Engaged View-Through Attribution; About View-through Attribution (VTA); About reporting discrepancies between TikTok Ads Manager and MMPs; About conversion discrepancies; Self-Attributing Network and its best-practices page; How to view Assisted Conversions; Connect Google Analytics; Performance and Reporting Considerations for iOS 14 or Later Dedicated Campaigns; SKAN 4.0 and TikTok. Older TikTok facts, the developer-documentation facts (T-02 and T-10) and the GMV Max facts (T-09) keep their ids. The paper: Li, Yuan, Yang, Chen and Song, "Attributed, But Not Incremental: Cannibalization-Corrected Attribution for Large-Scale Advertising", arXiv 2606.26690 (ADKDD 2026), read on 2026-12-18. Facts are in `tiktok/research/facts.jsonl`; F numbers resolve through `tiktok/research/source-maps/maths-attribution.json`; the new facts have ids starting `t11-20261218`.

Sources: F16, F123, F61, F6, F7, F124, F73, F72, F18, F100
