# 11 — Diagnostics: finding out why results changed

Verified on: 2026-11-30 · Updated on: 2026-12-05 from later platform pages (sections 2.3, 2.9, 2.13, 2.15 to 2.17, 4.1, 4.2, 5.1, 6 and 7; what changed is in section 8) · Tags: see [README](README.md#evidence-tags)

**Where this sits:** This module teaches a method rather than a mechanism. It uses what the earlier modules explain (how ads are chosen, what signals feed the system, how bids and budgets work, what the metrics mean, what measurement can and cannot show) to answer one practical question: results changed, so what happened? It sits late in the chain because every earlier module supplies a suspect.
**Read first:** [00-foundations](00-foundations.md) (the metrics and the mug-shop example reused here), [01-system-model](01-system-model.md) (auction, pacing, learning phase, the breakdown effect), [02-signals](02-signals.md) (whether the conversion data is sound), [04-bidding-budget](04-bidding-budget.md) (cost controls and budget changes), [06-creative](06-creative.md) (creative fatigue), [10-measurement](10-measurement.md) (attribution and why tools disagree).
**After this you can:**
- Break a change in cost per result, or in return on ad spend, into four separable pieces (price of attention, click-through, conversion rate, order value) and say which one moved, with the arithmetic.
- Decide, before touching any setting, whether the numbers changed because reality changed or because the measurement did.
- Work through a "not spending" or "not delivering" case in a fixed order, and say how long to wait before judging a launch, an edit or a bad day.
- Explain what Meta documents about rising cost, learning limited, fragmentation and creative fatigue, and read the practitioner thresholds for each as a spread of opinions, not as rules.
- Recognise account-level causes (payment, spending limit, restriction, ad limit), seasonal effects and the breakdown trap.

## 1. The idea in plain words

A shop owner opens Ads Manager on Monday and sees that the cost of getting one customer has gone up by half since last week. Nothing was changed. What now?

The wrong move is to start pressing buttons: cut the budget, add new ads, switch the audience. Each is a guess, and several restart the system's learning. The right move is to ask narrow questions in a fixed order, so that each answer removes some possible causes.

The first question is whether anything real changed at all. Reports can move because tracking broke, because a number is still being filled in, or because Meta changed how it counts. If the shop's own order list did not change, the cause may be in the measurement, not in the ads.

The second question is whether the ads are actually running: is the account allowed to spend, was a payment refused, is an ad set stuck with an error?

The third question splits the cost into its parts. Getting a customer from an ad costs money at four steps: you pay to be seen, a share of the people who see the ad click, a share of those who click buy, and each buyer spends some amount. A customer costs more when being seen gets dearer or when fewer of the people who see the ad go on to buy; the return on spend also depends on what each buyer spends. Because these four are multiplied together, you can work out which one moved, and that tells you where to look: the auction, the ad, the website or the offer.

The last questions are about time and size. How many days must pass before a change deserves a verdict? Is the ad set getting enough results to be judged at all? Is the season to blame?

Meta publishes almost no numbers for any of this. The thresholds that circulate come from agencies, vendors and creators who disagree with each other. This module shows the method, shows the disagreement, and keeps Meta's few real statements apart from the rest.

### Key terms used in this module

Each term is given in plain words first, then precisely. Terms defined in earlier modules are used without being defined again: result, cost per result, CPM, CTR, ROAS, frequency, reach, impression, the learning phase, significant edit, learning limited, attribution setting, breakdown effect, creative fatigue and Event Match Quality. If one of them is unfamiliar, see [00-foundations](00-foundations.md) and [01-system-model](01-system-model.md).

**The method**

- [**Diagnosis**](14-glossary.md#diagnosis): in plain words, working out why a result changed before deciding what to do about it. Precisely, in this module, a fixed sequence of checks, ordered from the cheapest and most likely cause to the least, each of which removes a class of causes; the order is ours `[I]`, built from what Meta and practitioners document.
- [**Decomposition**](14-glossary.md#decomposition): in plain words, splitting one number into the parts that multiply to make it. Precisely, writing cost per result as CPM ÷ (1,000 × click-through rate × conversion rate), and return on ad spend as that chain with average order value added, so that each part can be compared between two periods `[I]`.
- [**Conversion rate**](14-glossary.md#conversion-rate): in plain words, the share of people who clicked who then did the thing you wanted. Precisely, results ÷ link clicks, as used in this module (results can include purchases without a click; see 2.1). Ads Manager shows it under the funnel columns "Results rate per link clicks" and "Purchases rate per link clicks" in the Advanced tab; the word "conversion rate" alone has no single Meta definition, so always say what the denominator is (clicks, landing page views or visits) `[M]` `[I]`.
- [**Average order value**](14-glossary.md#average-order-value) (AOV): the average amount a customer pays per order, defined in [00-foundations](00-foundations.md). Precisely, purchases conversion value ÷ purchases `[I]`.
- [**Noise**](14-glossary.md#noise): in plain words, the day-to-day wobble that happens by chance even when nothing changed. Precisely, random variation in a count of results; the fewer the results, the larger the swing as a share of the total `[I]`.
- [**Evaluation window**](14-glossary.md#evaluation-window): in plain words, the stretch of days you look at before you judge. Precisely, a period that starts after the last significant edit and is long enough to cover every weekday and the conversion delay of the attribution setting `[I]`.
- [**Reconciliation**](14-glossary.md#reconciliation): in plain words, comparing what Meta reports with what the shop or another tool recorded, to learn whether a movement is real. Precisely, a like-for-like comparison of the same period, currency and attribution rule `[P]`.

**What can go wrong**

- [**Under-delivery**](14-glossary.md#under-delivery): in plain words, an ad set that spends less than it was given, or buys fewer results than the budget should buy. Precisely, in this module, spend persistently below budget (or results below what budget ÷ cost per result implies) while the ads are approved and switched on; Meta's own use of the word is tied to cost controls and it gives no percentage `[I]`.
- [**Mix shift**](14-glossary.md#mix-shift): in plain words, the average changes because the blend changed, not because any part got better or worse. Precisely, a change in a blended figure (CPM, CTR) caused by spend moving between placements, audiences or ads whose own figures stayed put; it is the arithmetic behind the breakdown effect `[I]`.
- [**Seasonality**](14-glossary.md#seasonality): in plain words, a regular, calendar-linked change in demand and competition, such as the weeks before Black Friday. Precisely, a predictable rise or fall in auction prices and conversion behaviour tied to dates; Meta's own peak-season guidance is dated 21 October 2026, and measured seasonal figures come from practitioner panels `[M]` `[P]`.
- [**Restriction**](14-glossary.md#restriction): in plain words, Meta limiting what an account, Page or payment method may do. Precisely, an enforcement state ranging from lower daily spend and lower payment thresholds, through loss of advertising features, to the loss of the ability to advertise; the review path is Business Support Home `[M]`.
- [**Meta-set daily spending limit**](14-glossary.md#meta-set-daily-spending-limit): the most an ad account may spend per day, set by Meta (not the advertiser), starting low and rising with history; ads pause when it is reached and resume the next day `[M]`.
- [**Ad limit**](14-glossary.md#ad-limit): the number of ads, active or in review, that one Facebook Page may have running; going over it blocks ads with error 3253001 `[M]`.
- [**In-process ad object**](14-glossary.md#in-process-ad-object): a campaign, ad set, ad or creative whose request has been received and which is still in the background post-processing phase (`effective_status` value `IN_PROCESS`) `[M]`.
- [**With-issues ad object**](14-glossary.md#with-issues-ad-object): a campaign, ad set, ad or creative for which post-processing failed (`effective_status` value `WITH_ISSUES`, with the error in `issues_info`) `[M]`.

**Scaling**

- [**Scaling**](14-glossary.md#scaling): in plain words, spending more to get more. Precisely, raising spend while keeping the cost per result or return acceptable; **vertical scaling** raises the budget of what already works, **horizontal scaling** adds copies, audiences or ad sets (the words are practitioners', with no Meta definition) `[P]`.
- [**Scaling ceiling**](14-glossary.md#scaling-ceiling): in plain words, the spend level beyond which extra money buys results at a much higher price. Precisely, no Meta page names a ceiling; the only documented limit is that an ad set needs enough results to learn, which caps how many ad sets a budget supports `[M]` `[I]`.
- [**Rule of thumb**](14-glossary.md#rule-of-thumb): a number advisers repeat without a documented basis, such as "keep frequency under three". Every numeric diagnostic threshold in this module other than Meta's own is one `[I]`.

What the module does not claim: that any threshold below is correct, that Meta confirms the causes practitioners give for rising cost, or that a single check can settle a diagnosis. Meta publishes no numeric thresholds for frequency, CPM, CTR, waiting time, scaling step, audience size or the gap between Ads Manager and store orders.

## 2. Mechanics

### 2.1 The diagnostic chain: cost per result as four multiplied parts

**What it is.** Every cost per result Ads Manager shows can be rebuilt from a few counts that Ads Manager also shows. Cost per result is amount spent ÷ results, and CPM is amount spent ÷ impressions × 1,000 `[M]` (definitions in [00-foundations](00-foundations.md)). Those two facts, plus the funnel between impressions and results, give an identity: a statement that is true by arithmetic whatever the account `[I]`.

**Why it holds (the derivation, one step at a time) `[I]`.** Let N be the number of impressions in a period.

1. Amount spent = CPM × N ÷ 1,000 (this is the CPM definition turned around).
2. Link clicks = CTR × N (this is the definition of link CTR turned around; CTR here is the link click-through rate, link clicks ÷ impressions).
3. Results = conversion rate × link clicks, where conversion rate = results ÷ link clicks.
4. Cost per result = amount spent ÷ results = (CPM × N ÷ 1,000) ÷ (conversion rate × CTR × N).
5. N appears on top and bottom and cancels. What remains is:

> **cost per result = CPM ÷ (1,000 × CTR × conversion rate)**

CTR and conversion rate are written as decimals (2% = 0.02). The 1,000 is there only because CPM is a price per thousand impressions. The identity needs one consistent choice of click: if CTR is measured on link clicks, the conversion rate must be measured on link clicks too. Mixing "clicks (all)" in one and link clicks in the other breaks the equality `[I]`. Meta's own "result rate" (results ÷ impressions) is the product CTR × conversion rate `[M]` `[I]`: the identity can be read as cost per result = CPM ÷ (1,000 × result rate), which is how [01-system-model](01-system-model.md) section 2.13 states it. This module splits the result rate in two because the two halves point to different places.

**What this "conversion rate" really contains `[I]`.** The identity is exact, but one of its pieces is not what its name suggests. Results are counted under the ad set's attribution setting, and Meta's documented default counts a purchase within 7 days of a click, within 1 day of an impression, or within 1 day of another interaction with the ad `[M]` ([10-measurement, 2.2](10-measurement.md)). Only the first of those follows a link click. So "results ÷ link clicks" is not the share of clickers who bought: it also carries purchases by people who saw or engaged with the ad and never clicked. Two consequences for diagnosis. First, the conversion rate can move without anything changing on the website: if the share of view-through or engage-through results changes (the ads reach people who buy without clicking more or less often, or the attribution setting or Meta's definitions change, as on 12 January and 3 March 2026), the ratio moves with it. Second, before blaming the landing page for a falling conversion rate, split the results by attribution type with Compare attribution settings (1-day click, 7-day click, 1-day view, 1-day engagement as separate columns; [10-measurement, 2.5](10-measurement.md)). If the click-based results per link click are steady and only the view or engagement part fell, the website is not the cause. For a pure after-click rate, use 7-day click results ÷ link clicks.

**The extension to return on ad spend `[I]`.** Purchase ROAS = purchases conversion value ÷ amount spent `[M]`. Purchases conversion value = purchases × AOV. Therefore ROAS = AOV ÷ cost per purchase, and substituting the identity:

> **ROAS = AOV × 1,000 × CTR × conversion rate ÷ CPM**

This holds when every order is counted once and all values come from the same attributed purchases. It means ROAS has four levers, not three: a fall in AOV lowers ROAS while leaving cost per result untouched.

**Which term points where `[I]`.**

| Term | What it measures | A fall (or rise in CPM) usually points to | Where you read it |
|---|---|---|---|
| CPM | The price of 1,000 showings | The auction: competition, season, audience size, quality, placement mix, learning phase (see [01-system-model](01-system-model.md), "What moves CPM") | CPM column |
| CTR (link) | The share of showings that earn a link click | The ad itself: creative, message, audience fit, fatigue (see [06-creative](06-creative.md)) | CTR (link click-through rate) column |
| Conversion rate | The share of clickers who convert | What happens after the click: site speed, page, offer, checkout, price; also tracking (is the purchase being counted?) and the share of results that come without a click (view-through, engage-through; see the paragraph above the table) | Results rate per link clicks, Purchases rate per link clicks (Advanced tab) |
| AOV | What each order is worth | The mix of products bought, discounts, the value sent with the event | Purchases conversion value ÷ purchases (compute it) |

This division of labour is an interpretation, not a Meta statement: the sources read for this module name these causes under CPM and CTR, but Meta publishes no mapping from a metric to a cause `[I]`.

**Worked example: one shop, one running example.** The numbers continue the mug shop of [00-foundations](00-foundations.md), section 2.7 (invented figures, USD): a week with amount spent 500, 50,000 impressions, 1,000 link clicks, 25 purchases, purchases conversion value 1,500 `[I]`.

- CPM = 500 ÷ 50,000 × 1,000 = **10.00**
- CTR (link) = 1,000 ÷ 50,000 = **2.0%** (0.020)
- Conversion rate = 25 ÷ 1,000 = **2.5%** (0.025)
- AOV = 1,500 ÷ 25 = **60.00**
- Cost per result = 10 ÷ (1,000 × 0.020 × 0.025) = 10 ÷ 0.5 = **20.00** (and 500 ÷ 25 = 20.00 directly)
- ROAS = 60 × 1,000 × 0.020 × 0.025 ÷ 10 = 30 ÷ 10 = **3.00** (and 1,500 ÷ 500 = 3.00 directly)

For the break-even line, reuse [00-foundations](00-foundations.md) section 2.8: with a 40% gross margin assumed to hold throughout, break-even ROAS is 1 ÷ 0.40 = 2.50 and break-even cost per acquisition is AOV × 0.40 = 24.00 `[I]`.

Now let each term move in turn, holding the other three at the baseline and keeping the budget at 500 (invented numbers throughout `[I]`).

| Week | CPM | CTR | Conv. rate | AOV | Link clicks | Purchases | Cost per result | ROAS | Gross profit minus spend |
|---|---|---|---|---|---|---|---|---|---|
| Baseline | 10.00 | 2.0% | 2.5% | 60 | 1,000 | 25.0 | 20.00 | 3.00 | +100 |
| A. CPM +20% | **12.00** | 2.0% | 2.5% | 60 | 833 | 20.8 | 24.00 | 2.50 | 0 |
| B. CTR falls to 1.5% | 10.00 | **1.5%** | 2.5% | 60 | 750 | 18.75 | 26.67 | 2.25 | -50 |
| C. Conversion rate falls to 2.0% | 10.00 | 2.0% | **2.0%** | 60 | 1,000 | 20.0 | 25.00 | 2.40 | -20 |
| D. AOV falls to 48 | 10.00 | 2.0% | 2.5% | **48** | 1,000 | 25.0 | 20.00 | 2.40 | -20 |
| E. A, B and C together | **12.00** | **1.5%** | **2.0%** | 60 | 625 | 12.5 | 40.00 | 1.50 | -200 |

How each row is computed:

- **A.** Cost per result = 12 ÷ 0.5 = 24.00. Cost per result rose by the same 20% as CPM, because CPM enters the identity directly; ROAS = 60 × 0.5 ÷ 12 = 2.50. With the same 500, impressions fall to 500 ÷ 12 × 1,000 = 41,667, so clicks are 833 and purchases 20.8. Reading the signature: CPM up, CTR and conversion rate unchanged, so the problem is the price of attention, not the ad or the site.
- **B.** CTR falling by a quarter (2.0 to 1.5) lifts cost per result by one third, because 1 ÷ 0.75 = 1.333: 10 ÷ (1,000 × 0.015 × 0.025) = 26.67. A fall of x% in a divisor raises the result by more than x%, which is why modest-looking CTR declines hurt. Signature: CPM unchanged, CTR down, conversion rate unchanged, so look at the ad and its audience.
- **C.** Conversion rate 2.5% to 2.0% (a fall of one fifth) gives 10 ÷ (1,000 × 0.02 × 0.02) = 25.00 (up one quarter). Signature: CPM and CTR unchanged, conversion rate down, so people still click but fewer buy: look after the click.
- **D.** AOV 60 to 48: cost per result is still 20.00, which is below the old break-even of 24.00, so a cost-per-result report looks healthy. But ROAS = 48 × 0.5 ÷ 10 = 2.40, below 2.50, and profit is 25 purchases × 48 × 0.40 = 480 minus 500 = -20. Gross margin is assumed to stay at 40%; if the direct cost per order stayed at 36 instead, the margin would be only 25% and the loss larger. Lesson: judge value-driven businesses on ROAS, not only on cost per result.
- **E.** The three movements multiply, they do not add: 1.20 (CPM) × 1.333 (CTR) × 1.25 (conversion rate) = 2.00, so cost per result doubles from 20.00 to 40.00 although each part moved by "only" 20 to 33%. Purchases are 625 clicks × 0.02 = 12.5, and gross profit 12.5 × 60 × 0.40 = 300 minus 500 = -200.

**Reading it backwards.** In practice you start from the second week's numbers and ask which term differs from the first week. Divide each term by its earlier value. Then the ratio of cost per result equals the CPM ratio divided by (the CTR ratio × the conversion-rate ratio), and the ratio of ROAS equals the AOV ratio × the CTR ratio × the conversion-rate ratio ÷ the CPM ratio `[I]`. Rows A to E are the five patterns; real accounts show several at once, and the ratios tell you which is biggest.

**A further split of the conversion rate `[I]`.** Landing page views are clicks after which the page loaded successfully `[M]`. With the 00 example (1,000 link clicks, 700 landing page views, 25 purchases), conversion rate per click = 2.5% = (700 ÷ 1,000 = 70% of clicks that load) × (25 ÷ 700 = 3.57% of loaded pages that buy). A fall in the first factor is a speed or tracking problem (the page did not load, or the Pixel did not fire; the count relies on the Pixel on websites, background knowledge not confirmed by a Meta page read `[K]`); a fall in the second is a page, price or offer problem.

**Same signature, two different truths (why the first diagnostic question is about measurement).** Row C also fits this situation `[I]`: the site is unchanged, 25 people really bought, but the purchase event stopped reaching Meta for one in five of them, so Ads Manager records 20. Ads Manager then shows a conversion rate of 2.0%, cost per result of 25.00 and ROAS 2.40, identical to row C; the store's own records show no fall. The identity cannot tell these apart. Only a comparison with an outside record can (section 2.2).

**Where you see it.** CPM, CTR (link click-through rate), Results, Cost per result, Purchase ROAS and Purchases conversion value are columns in Ads Manager; the conversion rate columns are in the Advanced tab; AOV is computed `(UI, as recorded in 00-foundations)` `[M]`.

**Decision it drives.** It tells you which of four branches to investigate first, and stops you from fixing the ad when the problem is the price, or the site when the problem is the ad. It does not say why a term moved: it narrows the search.

**Common mistakes.** Mixing "clicks (all)" and link clicks; computing the conversion rate on a different click type from the CTR; judging by cost per result when the business is driven by order value; reading one term's change in isolation when two moved (row E); treating a small sample as a trend (section 2.5).

Sources: identity and examples are ours `[I]`; the attribution caveat uses the documented default (F1) and the Compare attribution settings columns (F2, F3); inputs are the definitions of CPM, CTR, cost per result, result rate and ROAS in the T0 definitions and [00-foundations](00-foundations.md); F4 (Darkroom's version of the same identity, section 3.1).

### 2.2 First question: did reality change or did the measurement?

**What it is.** Every number in the identity is a count recorded by a system. Impressions and spend are recorded by Meta's delivery; results are recorded from events that your Pixel, Conversions API or app send, then attributed to ads by the attribution setting `[M]`. So a fall in results can mean fewer people bought, or that fewer purchases were seen, or that fewer were credited to the ads. Meta states that Ads Manager, Ads Reporting and Events Manager differ by design, that exact matches should not be expected, and that it sets no acceptable gap `[M]` (see [10-measurement](10-measurement.md), section 2.10).

**Why it comes first `[I]`.** Every later check assumes the results column is true. If it is not, any fix aimed at the ads is aimed at the wrong thing, and any restart of learning costs real money. A reconciliation costs a few minutes and removes a whole class of causes.

**The five ways a reported number moves without the business moving `[I]`, with Meta's documented basis:**

| Cause | What happens | Basis |
|---|---|---|
| Events lost or doubled | The Pixel or server events stop arriving, arrive without a shared event ID (so one order counts twice), or fail to match a person; see the signal-health checklist in [02-signals](02-signals.md) section 2.17 | `[M]` for deduplication keys and checks |
| Late events | Events from a customer relationship management (CRM) system or a third party, or delayed uploads, reach Meta days later; Meta says its reporting data (Insights) refresh about every 15 minutes and stop changing after 28 days | `[M]` |
| Dating | Off-Meta conversions (website, app, store) are by default reported on the date the conversion happened, while on-Meta actions such as link clicks are reported on the date of the impression, so one day's spend and the same day's purchases do not describe the same people | `[M]` for the rule, `[I]` for the consequence |
| Counting rules changed | See the dated table below | `[M]` |
| Attribution setting or window changed | Switching windows changes the count without changing sales ([10-measurement](10-measurement.md), section 2.2) | `[M]` |

**Dated changes in Meta's counting or delivery that can move numbers with no edit by you `[M]`:**

| Date | Change | Effect on what you read |
|---|---|---|
| Changelog entry of 10 March 2025 (all API versions from 10 June 2025) | Ads Insights behaviour aligned with Ads Manager | API and screen figures agree more closely |
| Announced 13 October 2025; applies from 12 January 2026 | The 7-day view and 28-day view attribution windows return no data in Ads Insights | Any report relying on those windows is empty |
| 3 March 2026 (rollout varied by account) | Click-through attribution counts only link clicks; other interactions move to engage-through | Click-based counts can fall, engage-through counts can rise, with the same sales |
| 12 November 2026 (start date from trade press) | "Measure conversions on customer devices" matches more purchases, except in the EU and UK | More conversions appear in reporting; credit rules unchanged ([02-signals](02-signals.md), section 2.13) |
| Various, 2025 to 2026 | Placements removed or merged (for example Facebook video feed, delivery moved to Facebook Reels, all versions from 6 January 2026) and detailed-targeting consolidation (older campaigns stopped delivering from 15 January 2026 unless updated) | Delivery shifts between placements or stops with no edit |
| 4 November 2026 (API v27.0) | Reach across other mobile devices on by default for eligible new Sales ad sets without a device setting | New ad sets may deliver to a wider device mix |

**A practical procedure `[I]`.**

1. Fix the period: a closed week, one currency, one attribution setting.
2. Write down four numbers: the shop's orders; purchases Meta received (Events Manager); orders from Meta traffic by link tagging; purchases credited in Ads Manager. This four-number routine is a practitioner method (section 3.2) and the arithmetic is ours.
3. Compare this week's ratios with last week's, not with an ideal. A steady gap is normal (Meta sets no acceptable gap); a gap that moves is the signal.
4. Where the shop's orders are flat but Ads Manager fell, suspect events (see [02-signals](02-signals.md)); where both fell together, reality changed and the chain in 2.1 applies.

**Worked example `[I]`.** Last week: shop orders from Meta-tagged visits 30, Ads Manager purchases 25 (ratio 0.83). This week: orders 30, Ads Manager purchases 20 (ratio 0.67). Orders did not move, the ratio did: suspect tracking or attribution, not the ads. Alternative: orders 24, Ads Manager 20 (ratio 0.83): both fell and the ratio held, so reality changed.

**Decision it drives.** If measurement is suspect, repair the signal and do nothing to ads; changes made while the count is broken mislead the learning system as well as you. If reality changed, go on to 2.3.

**Common mistakes.** Comparing a day of one tool with a day of another; changing the attribution setting to make numbers match; "fixing" the ads when store orders never moved; forgetting that reporting changes (above) can also arrive without notice in your account.

Sources: F5 (change restarts learning; cost of a wrong instruction not shown), F6–F13; F14–F19; T10 official (Meta announcement of 2026-03-03); T10 notes (dating, freshness, March 2026 redefinition, view windows, on-device measurement); T2 notes (deduplication).

### 2.3 Not delivering or not spending: what Meta documents

**What it is.** Two different failures look alike in a report. In one the ads cannot run (nothing is spending); in the other they run but spend less than the budget or buy fewer results than the budget should (under-delivery, defined in section 1). The practitioner rule of thumb is the same split: a live ad that spends but does not convert is a funnel problem, a live ad that does not spend is a delivery problem `[P]`. Meta's pages give separate fixes for separate causes; no Meta page read for this knowledge base packages them into one checklist (an AI-assistant answer that offers a five-step "Meta checklist" is unverified, section 4.2) `[M]`.

**Why the system behaves this way.** An ad must pass three gates before it can win an auction: it must be allowed to run (review, status, errors), the account must be allowed to spend (limits, payment), and the ad set must be able to find enough auctions that fit its budget, bid and audience `[I]`. A failure at gate one or two means zero spend whatever the settings; a failure at gate three means the system is running but cannot find enough opportunities that meet your terms.

**Gate 1: can the ad run?**

- The Delivery column shows the status at campaign, ad set and ad level. "Not delivering" means the item is off or has finished its scheduled run, which is not a rejection `[M]`. "In review" means Meta is checking the ad (about 24 hours, sometimes longer) `[M]`. The full status table is in [00-foundations](00-foundations.md), section 2.10; this module adds only the points below.
- "Update required" appears when an issue stops delivery, for example an ended offer or a deleted Page. Meta's fixes include choosing another Page post, creating a new offer in a different ad set (offers cannot be updated), publishing the Page, editing the event, fixing a missing product ID or replacing the product, and adding products to the product set `[M]`. After the fix the ad set must be switched on again by hand; switching it on without fixing the error can show "active" and then return to "Update required" `[M]`.
- Error 3253001 ("ad limit reached"): each Page has an ad limit based on the advertiser's size, and active or in-review ads from any account count against it. Fix: use "Ad limits per Page" to see the excess, delete or turn off enough ads, then turn on the ads that showed the error. Page owners with full control can split the limit by ad account and business portfolio; a limit of 0 blocks the account. If the error persists while the Page is under its limit it may be stale, and turning the ads on again may clear it `[M]`.
- Campaign status shows only On or Off and can hide an error one level down, so inspect at ad level `[P]` (tutorial-level source, no account counts).

**Gate 2: can the account spend?**

- The Meta-set daily spending limit is distinct from the ad account spending limit (set by the advertiser) and from the daily budget; ads run until whichever of the three is reached first `[M]`. Check it under Payment settings, Current balance. It usually starts low and rises with advertising history, compliance with policies and spend approaching the limit; Meta may lower it for new assets, violated terms or low-quality or poorly received ads. At the limit, the advertiser waits for the reset at 12:00 or 00:00 in the account time zone; the page does not say which `[M]`. Monthly-invoicing accounts have no Meta-set limit `[M]`.
- If ads stay paused after a balance was paid, the Meta-set daily limit may have been reached `[M]`. Payment failures and restrictions are in section 2.9.

**Gate 3: can the ad set find enough opportunities?**

- Meta's delivery system can predict that an ad set will get none of its performance-goal conversions and tells the advertiser before the ad set runs `[M]`. Meta's order of fixes: first choose a more common conversion (add to cart or view content, because purchases are rarest), then optimise for landing page views. If still zero, targeting, creative and bid strategy may together be the cause `[M]`. Whether that substitution damages quality is disputed (section 2.6).
- Targeting fixes Meta lists: target every shippable location, combine ad sets to widen the audience, change "Narrow audience" or "Narrow further" criteria to "Include", avoid extra targeting on top of a custom or lookalike audience, consider targeting expansion, automatic placements and cross-border targeting. Meta adds that delivery aims at the people most likely to convert whatever the breadth, and that over-complex targeting that restricts delivery can hurt `[M]`.
- Bid strategy: with highest value and no bid cap, Meta says the bid strategy is unlikely to be the cause `[M]`; the same reasoning applies to highest volume, which also sets no limit on the bid `[I]`, because the system bids higher to spend the budget; with a bid cap or cost per result goal the amount may need to rise; a cost per result goal is an average the system aims near, a bid cap is the maximum bid in any one auction, and the actual cost can be below the bid `[M]`. See [04-bidding-budget](04-bidding-budget.md), section 2.2.7, for Meta's status-by-status fixes (not repeated here).
- Meta gives no audience-size threshold for diagnosis; its guidance is to target broadly, and one Meta page for tailored campaigns suggests an audience of at least 1 million people `[M]` (see [03-campaign-structure](03-campaign-structure.md)). Numbers that circulate (200,000, 500,000, one million) are in section 3.3.

**Platform changes that stop or move delivery without an edit by you `[M]`.** Facebook video feed placement was deprecated (delivery stops and spend moves automatically to Facebook Reels; all API versions from 6 January 2026); the Messenger Inbox placement can no longer be targeted (all versions from 11 November 2025); the Instagram Explore Feed placement is no longer available through the API and Messenger Stories was removed automatically (29 July 2026); campaigns created before 8 October 2025 with unconsolidated detailed targeting stopped delivering from 15 January 2026 unless updated. Duplicating an ad set removes its detailed-targeting exclusions except account-level exclusions (changelog entry of 21 January 2025, all versions from 21 April 2025). These come from Meta's developer changelog; the Ads Manager screens were not observed.

**A fixed order for a "not spending" case `[I]`.**

1. Status at all three levels; the Delivery column's message.
2. Dates: schedule, end date, "Today" as the date range.
3. Account: spending limit, payment, restrictions (section 2.9).
4. Errors: "Update required", ad limit, a disapproved ad.
5. Zero-conversion warning, then the optimisation event's frequency.
6. Budget, bid and cost control against Meta's fixes (04).
7. Audience and placements; platform changes above.

**Decision it drives.** Which gate to fix. Steps 1 to 4 need no experiment and no waiting; steps 5 to 7 change delivery and may restart learning, so make them one grouped edit (section 2.5).

**Common mistakes.** Editing the audience when the cause is a payment failure; overlooking an "Update required" ad set because its campaign shows "On"; assuming "Not delivering" is a rejection; raising the budget when delivery is bid-limited.

**In-process ad objects and with-issues ad objects.**

**What they are.** When you create or edit a campaign, ad set, ad or creative, the platform does not finish the work at once. It accepts the request and then carries out follow-up work in the background, called post-processing. An **[in-process ad object](14-glossary.md#in-process-ad-object)** is an object (campaign, ad set, ad or creative) whose request has been received and which is still in that post-processing phase. A **[with-issues ad object](14-glossary.md#with-issues-ad-object)** is an object for which post-processing failed. Both are named by the values `IN_PROCESS` and `WITH_ISSUES` of the field `effective_status`, which is the current delivery status of the object after processing. From version 4.0 of the Marketing API, `IN_PROCESS` stands for the post-processing phase after a request is received, and if post-processing fails the object becomes `WITH_ISSUES` and the error text appears in the field `issues_info` `[M]`.

**Why the system behaves this way.** Creating an ad touches several systems (review, delivery setup, creative rendering). Instead of making your request wait for all of them, the platform answers early and finishes later `[I]`. The consequence for diagnosis: an object that you just created or edited can legitimately show neither "active" nor "rejected" for a short time, and an object that never leaves the `WITH_ISSUES` state has an error that you must read and fix before it can deliver `[I]`.

**The full list of delivery statuses.** The allowed values of `effective_status` include `ACTIVE`, `PAUSED`, `DELETED`, `PENDING_REVIEW`, `DISAPPROVED`, `PREAPPROVED`, `PENDING_BILLING_INFO`, `CAMPAIGN_PAUSED`, `ARCHIVED`, `ADSET_PAUSED`, `WITH_ISSUES` and `IN_PROCESS` `[M]`. Before version 4.0, `effective_status` for campaigns and ad sets was the configured status or status, and for ads it was the pending-review value; the two new values are therefore what changed in v4.0 `[M]`. A separate field, `configured_status`, shows only whether the object is intended to be active; its allowed values are `ACTIVE`, `PAUSED`, `DELETED` and `ARCHIVED`, unchanged in v4.0 `[M]`. Read together: `configured_status` is what you asked for, `effective_status` is what the system is doing about it `[I]`. The field `status_name` gives the human-readable name of the status the object reached after processing `[M]`.

| Field | Answers the question | Values (as documented) |
|---|---|---|
| `configured_status` | Did I ask for this object to run? | ACTIVE, PAUSED, DELETED, ARCHIVED |
| `effective_status` | What state is it actually in? | The twelve values above, including IN_PROCESS and WITH_ISSUES |
| `issues_info` | Why did processing fail? | Error text, present when the status is WITH_ISSUES |
| `status_name` | What is the status in words? | Human-readable name |

**Getting notified instead of polling.** Developers can receive an event when an object finishes processing, through a webhook called `in_process_ad_objects` (and a matching one for objects with issues). The setup has these properties `[M]`:

1. Enabling the in-process webhook takes two API calls, and each call uses a different access token.
2. One call, "subscribed apps", uses an ad account admin token and connects one specific ad account to your app so that its events reach the app. It must be repeated for every ad account that should send events. The with-issues webhook has the same requirement.
3. When the subscription is created, your callback endpoint must send back the value of `hub.challenge`, or the subscription fails.
4. The event's `level` field says which kind of object it is about: `CAMPAIGN`, `AD_SET`, `AD` or `CREATIVE`.

**What to do when processing finishes.** An ad does not necessarily start by itself. After processing completes, you activate the ad by posting `status=ACTIVE` to the ad ID, and the parent ad set must also be activated with `status=ACTIVE` before delivery can begin `[M]`. This matches the "Update required" fixes above, after which the ad set must be switched on again by hand: an ad set left paused makes its active ads silent `[I]`.

**Where it appears.** In the API and in webhook payloads. The pages read describe the fields and events; they do not say how Ads Manager labels these states on screen (see section 5.1).

**Decision it drives.** If an object is `IN_PROCESS`, wait and re-read the status before changing anything. If it is `WITH_ISSUES`, read `issues_info` first; editing settings blindly can restart processing `[I]`. If it is `DISAPPROVED`, it is a review problem, not a processing problem, and the appeal path in 2.17 applies.

**Common mistakes.** Treating `IN_PROCESS` as a rejection; activating the ad but not its ad set; reading `configured_status` (what you intended) as proof that the ad can deliver; forgetting to repeat the subscription for each ad account.

**Publishing blocked by a missing destination (error 2061015).**

**What it is.** The destination is where a click or tap sends the person. Not choosing one can raise error 2061015 and block publishing; choosing a destination fixes it `[M]`.

**Why.** The destinations that are available depend on three things: the conversion location chosen at the ad set, the ad format, and the creative selections `[M]`. An ad cannot be built until it knows where it leads `[I]`. Where you pick it depends on the setup:

| Setup | Where the destination comes from |
|---|---|
| Sales objective, website as conversion location | Picked in the "Main destination" drop-down `[M]` |
| Engagement objective | You must choose a relevant call to action before the Destination option appears `[M]` |
| Carousel | Each card can have its own destination URL, set in Ad creative `[M]` |
| Collection ads | They normally open an Instant Experience, so no destination is chosen under Destination `[M]` |
| Message destinations as conversion location | No destination needs to be provided during ad creation `[M]` |

**Decision it drives.** If publishing fails with this error, check whether the conversion location, the call to action and the format leave the destination field empty or hidden; this is a setup error, not a delivery or policy one `[I]`.

**Common mistakes.** Looking for a destination field in a collection or messages setup where none is expected; choosing a conversion location, then changing the format and not re-checking the destination.

**Meta's troubleshooting topics for publishing and rendering.** The platform's Ads Manager troubleshooting page lists separate topics for these problems `[M]`:

- An ad stuck in publishing.
- Ad editing issues (error code 1860014).
- Ad preview issues.
- Ads that render incorrectly.
- Disabled or restricted accounts (see 2.9).

The pages read name the topics; the individual fix steps were not part of the facts read. They are therefore listed here as places to look, not as procedures `[M]`.

**Reading delivery-blocking errors with the Ads MCP tools.** Meta's Ads connector for AI assistants (the "Ads MCP server") offers two help tools `[M]`. `ads_get_errors` returns the errors that block delivery for campaigns, ad sets, ads or an ad account. `ads_get_help_article` searches the Meta Business Help Center for articles on advertising concepts, policies or troubleshooting. They give you in one place what the fixed order above has you collect from three status levels (steps 1 and 4) `[I]`.

Sources: F20–F42; F43–F45, F15–F17, F46, F19; F47; F48–F50; F51; F428–F437, F446, F447, F488, F489, F503–F511, F526–F531

### 2.4 Rising cost: what Meta documents, and what it does not

**What it is.** "Cost" can mean CPM (price of attention) or cost per result (price of the outcome). Section 2.1 separates them: a rise in cost per result is the product of a rise in CPM, a fall in CTR and a fall in conversion rate `[I]`. Meta's pages explain only parts of this.

**What Meta states `[M]`.**

- During the learning phase delivery is less stable and the cost per result is usually higher `[M]` (see [01-system-model](01-system-model.md), section 2.7).
- Meta's 2026 peak-season analysis (21 October 2026): ad sets with fewer than about 50 conversions a week ran about 28% more expensive per purchase. Meta published no method, sample or period for this figure `[M]`. An illustration of the arithmetic only `[I]`: if an ad set with 50 or more weekly results pays 20.00 per purchase, 28% more is 25.60. The figure is an average across accounts, not a prediction for yours.
- Splitting an audience across several similar ad sets can lower performance, because each ad set receives less data (section 2.6).
- With a cost per result goal or a bid cap, the bid may need to rise to win auctions `[M]`.
- Showing the same ad to the same people too often raises cost per result (creative fatigue, defined and measured in [06-creative](06-creative.md), section 2.8).
- A high CPM can be acceptable if the system is buying costlier impressions to get a cheaper result ([01-system-model](01-system-model.md), section 2.13, which lists what Meta states about CPM). Meta says the cost of leaving a wrong instruction running does not appear on screen `[M]`.
- Meta says advertisers with a Conversions API setup see an average 17.8% lower cost per result; the page gives no sample or period, so it is a self-report (see [02-signals](02-signals.md), section 3.2, for all Meta claims of this kind) `[M]`.

**What Meta does not state.** No Meta page found explains what drives an advertiser's CPM up in the sources read here beyond the auction logic in 01; seasonal CPM figures, causes of "algorithm repricing" and any CPM alarm level come from practitioners (section 3.4 and 3.5) `[I]`.

**How to use the identity here `[I]`.** Compute the three ratios first (2.1). If the CPM ratio is the largest and CTR and conversion rate are steady, the cost increase is a price effect: look at season, audience size, learning status, placement mix (2.10) and competition. If the CTR ratio is the largest, look at the ad. If the conversion-rate ratio is the largest, first split results by attribution type (2.1) to see whether the click-based part moved; if it did, look after the click, then at measurement (2.2). A rise in CPM that is exactly offset by a rise in CTR or conversion rate leaves cost per result unchanged: that is a normal market, not a problem.

**Worked example `[I]`.** From the table in 2.1: row A (CPM up 20%) and row C (conversion rate down from 2.5% to 2.0%) end with cost per result of 24.00 and 25.00, nearly the same. A CPM-based rule would flag A only, a conversion-rate rule C only; the identity flags both and separates them by what stayed unchanged.

**Seasonality.** Meta's own seasonal guidance is in section 2.11, and the measured seasonal CPM data (all from practitioner panels) in section 3.5.

**Decision it drives.** Whether to act at all (a CPM rise with cost per result stable needs no action) and where to look.

**Common mistakes.** Treating CPM as the scoreboard; blaming "the algorithm" without checking conversion rate and measurement; reading a platform-wide earnings figure as your own CPM trend (see 01, section 2.13).

Sources: F52, F36, F38, F53, F54, F5; F55, F56; F57 (AI answer, section 4.2 only).

### 2.5 Volatility and how long to wait

**What it is.** Results swing from day to day even when nothing is wrong. The question is how long to wait before a swing is worth acting on.

**What Meta states `[M]`.** The only wait-related anchor is the learning phase: an ad set usually leaves it after about 50 results in the week after its last significant edit, and its performance is less stable until then. Let an ad set leave learning before making a significant edit, or it can stay in learning longer and performance can suffer. A change to a campaign restarts learning and shows a warning; grouping changes means one learning phase instead of several. Only conversions inside the chosen attribution setting count toward the 50: with a 1-day click setting, a purchase three days after the click does not count. Meta gives no number of days to wait before judging, and no waiting time after an edit `[M]`.

**Why a window is needed (the mechanism) `[I]`.**

1. Small counts are noisy. At the mug shop's 25 purchases a week, one purchase more or fewer moves cost per result by about 4% (500 ÷ 24 = 20.83; 500 ÷ 26 = 19.23, against 20.00). At 3 to 4 purchases a day, a day with one fewer purchase on a spend of 100 moves cost per result by a third (100 ÷ 4 = 25.00; 100 ÷ 3 = 33.33).
2. Weekdays differ, so a window shorter than a week over-weights some days.
3. Conversions happen after the click, up to the length of the attribution window, and events can arrive late, so recent days are incomplete (2.2).
4. A new or edited ad set is in learning, when results are less stable by Meta's own statement.

**The inference that follows `[I]`.** Judge an ad set on at least one full seven-day window that starts after the last significant edit, so every weekday is included and the conversion delay allowed by the attribution setting has mostly passed. This is our reading of Meta's learning rule, not a Meta number. Practitioners' ranges run from three to fourteen days (section 3.8); a claim that learning lasts 24 to 48 hours contradicts Meta's page (section 4.1).

**Worked example of the dating effect `[I]`.** A shop launches an ad set on Monday that spends 100 and stops. With off-Meta conversions reported on the date of conversion, Monday's row shows spend 100 and perhaps 0 purchases (the buyers decide later), while Wednesday's row shows 4 purchases and no spend. Read day by day, Monday looks like a failure and Wednesday like a free win. Read as one week, spend 100 and 4 purchases give a cost per result of 25.00. The weekly roll-up is the fairer unit.

**Budget arithmetic: can the ad set ever exit learning? `[M]` `[I]`.** Meta's formula for the number of ad sets a budget can support is weekly budget ÷ (cost per result × 50). Turned around for one ad set: weekly budget needed = 50 × cost per result, so daily budget needed = 50 × cost per result ÷ 7 ≈ 7.1 × cost per result. Worked on the mug shop: cost per result 20.00, so the ad set needs 50 × 20 = 1,000 a week, or 142.86 a day (7.14 × 20). It spends 500 a week, which supports 500 ÷ (20 × 50) = 0.5 ad sets: it buys 25 results, about half of what it needs, so expect it to stay in or return to "Learning limited". Options (each a decision, not a rule): raise the budget to about 1,000, optimise for a more frequent event, or make sure it is the only ad set. Meta's separate minimum for a cost per result goal strategy is a daily budget of at least 5 × the goal, which is a different rule for a different purpose ([04-bidding-budget](04-bidding-budget.md), section 2.6.5); the "10 × cost per lead" rule that creators repeat is the same idea rounded up `[I]`.

**Edits during the window.** Meta recommends grouping changes. Whether a scheduled budget change or a boost avoids a restart, whether pausing an ad set for under seven days does, and whether duplicating an ad set restarts learning are not answered by any Meta page read (section 5); claims either way are social posts (section 4.1). Meta's list of significant edits and the budget examples are in [01-system-model](01-system-model.md), section 2.7.

**Where you see it.** The Delivery column ("Learning", "Learning limited"); a warning when you edit; the date range in the report.

**Decision it drives.** How long to leave an ad set untouched, and whether to batch changes. The window is longer than most beginners expect and shorter than the time a failing ad set loses, so the aim is a verdict made at a time chosen in advance.

**Common mistakes.** Judging on yesterday; editing a different setting every day (each edit can restart learning); comparing a day with a week; forgetting that the 50 counts only results inside the attribution setting; comparing a post-edit week with a pre-edit week as if both were learning-free.

Sources: F58–F60, F53, F61, F5; F62 (restates Meta); F63 (5 × goal minimum); T4 and T10 notes (5 × goal, attribution, dating, freshness); arithmetic ours.

### 2.6 Learning limited, fragmentation and ad volume: causes and fixes

**What it is.** "Learning limited" is the Delivery status of an ad set that did not get enough results to leave the learning phase; delivery continues but is less optimised, and it is not a penalty `[M]` `[I]` ([00-foundations](00-foundations.md), section 2.10). Meta gives no separate definition or trigger beyond the result volume. Fragmentation means the budget and audience are split across so many similar ad sets that none gets enough data (overlap is explained in [01-system-model](01-system-model.md), section 2.10). Ad volume is the number of ads running at once.

**Why the system behaves this way `[M]`.** Each impression and its outcome teach the system. Meta says that running many similar ad sets splits the total audience so each gets less data; that many ad sets at once give each fewer learning opportunities, so each spends longer in learning and more budget goes out before delivery is optimised; and that many ads at once mean each is shown less often, so fewer exit learning. Meta says splitting an audience across several ad sets "could decrease performance". Combining similar ad sets (same objective and creative) with a broader audience lets the system work more efficiently and reach stable results sooner. Meta's example merges three interest ad sets (dogs, dog toys, dog collars) into one.

**Worked example `[I]`.** Three ad sets with the same objective and creative each get 20 purchases a week. Under Meta's roughly-50 rule each is below the threshold and stays "Learning limited", and each is in a smaller feedback loop than necessary. Merged, they would have about 60 purchases in one ad set, which exceeds 50. The merge is not free: you give up separate budget control, and separate reporting by audience must come from breakdowns, which Meta advises (age, gender, country, region and business location) instead of splitting ad sets `[M]`.

**Meta's tactics `[M]`.**

- Combine ad sets so conversions arrive sooner; combine small geographic ad sets into larger areas; combine per-placement ad sets using Advantage+ placements and asset customisation; combine per-language ad sets into one with several languages.
- Decrease the number of ads per ad set but keep the creative assets diverse; one ad can hold up to ten creative assets; for text variants use one ad with multiple text options, and for creative variants one ad with dynamic creative. Since June 2024, however, Ads Manager may no longer let advertisers create dynamic creative ad sets for new Sales or App promotion; the flexible ad format is the replacement, and older Help text recommending dynamic creative is stale (see [06-creative](06-creative.md), section 2.5). The hard limit is 50 ads per ad set `[M]`.
- Monitor active ad volume and stay under the per-Page limit on running or in-review ads (section 2.3). Balance new creative and strategy tests against enough learning opportunity for each ad.
- An automated rule can combine ad sets when fragmentation is detected and can notify you when it is. Meta is introducing recommendations to combine ad sets in Account overview, visible in the opportunity score; Meta states that the opportunity score, including a high score, does not reflect or guarantee performance ([01-system-model](01-system-model.md), section 2.12).
- A Meta page on performance best practice lists "account simplification" (combine ad sets, minimise changes during learning) as one of five pillars; the page was not found by title, and its claim that advertisers with under 20% of spend in learning could cut cost per purchase by up to 68% is footnoted in a way that could not be read. Quote the figure as Meta's claim only `[M]`.

**When the event is too rare.** Meta's first remedy for too few results is to optimise for a more frequent event (add to cart, or landing page views). Practitioners and creators report that this can lower the quality of what is delivered `[P]` `[S]`. The mechanism `[I]`: the system finds people likely to do the event you ask for, not the one you want. Illustration with invented numbers `[I]`: optimising for add to cart at 4.00 each, if one add-to-cart in ten becomes a purchase the cost per purchase is 40.00; if the optimisation draws people of whom only six in a hundred go on to buy, it is 4.00 ÷ 0.06 = 66.67. Whether that happens in an account is a test to run, not a fact to assume; one creator suggests a one-month test (section 4.1).

**Where you see it.** The Delivery column; the opportunity score recommendations; Account overview.

**Decision it drives.** Whether to merge ad sets, cut ads, change the optimisation event or raise the budget (section 2.5 arithmetic). Merge only where products, markets and economics match `[P]`.

**Common mistakes.** Splitting a small budget into many "tests"; counting results outside the attribution setting; adding ads without removing any; treating "Learning limited" as an error that needs a budget raise on an unprofitable ad set; changing the optimisation event without checking quality downstream.

Sources: F58, F59, F34–F36, F64, F60, F65–F81; F82, F83; F84, F85; F86 (50 ads per ad set); meta-ai (section 4.2).

### 2.7 Under-delivery with cost controls

This is the same problem as 2.3 gate 3 seen through the bid strategy, and Meta's step-by-step guidance (what each status means and what to raise or lower by how much) is already laid out in [04-bidding-budget](04-bidding-budget.md), section 2.2.7. Only what the diagnostic order adds is stated here.

- **Meta's statement `[M]`:** with highest value and no bid cap, Meta says the bid strategy is unlikely to be the cause of too few results `[M]`; the same reasoning applies to highest volume, which also sets no limit on the bid `[I]`; with a cost per result goal, ROAS goal or bid cap, the entered amount may need to move. A cost per result goal is an average, a bid cap is a per-auction limit; neither is a guarantee.
- **Why a cost control can under-deliver `[I]`:** a goal tells the system which auctions are worth entering. If the goal is below what winning currently costs, the ad set enters fewer auctions, spends less, and may stay in learning limited because it gets fewer results. This follows from 04; Meta's pages do not describe the auction-entry mechanism in these words.
- **Test, do not guess `[I]`:** if the ad set is bid-limited, the identity shows it as unchanged CPM, CTR and conversion rate with spend (and therefore results) falling. LeadEnforce (2026-03-10) suggests raising the cap 20 to 40% above recent cost per result and removing caps during learning `[P]`; this is an unsourced opinion (section 3.3); an AI-assistant answer says to compare the cap with the 7 to 14 day cost per result and raise by 20 to 30% (section 4.2).
- **Other causes Meta does not list `[P]`:** an audience too small for the budget, ad set spend limits under a campaign budget, an optimisation event too rare, dayparting with a lifetime budget, a frequency cap on Reach campaigns (section 3.3; one source is from 2023, before current mechanics).

**Common mistakes.** Changing the goal and the budget in the same week (two tests at once); raising the cap without checking the audience size and the optimisation event.

Sources: F38; F87–F89; F90 (AI answer).

### 2.8 Creative fatigue as a diagnosis

**What it is.** [06-creative](06-creative.md), section 2.8 gives Meta's definition and the two Delivery-column labels ("Creative limited" and "Creative fatigue", relative to the cost per result of past ads, with no frequency threshold) and Meta's four steps. This section adds only how the diagnostic chain finds it.

**Where it shows in the identity `[I]`.** Fatigue means people who are most likely to respond have seen the ad already, so the share of showings that earn a click falls: CTR (the second term) falls first, frequency rises, CPM may stay flat, and cost per result rises through the CTR term (row B in 2.1). If CPM, CTR and conversion rate all hold and cost per result still rises, fatigue is not the explanation.

**How to compare frequency `[I]`.** Frequency = impressions ÷ reach `[M]`, and it depends on the window. The same 50,000 impressions delivered to 40,000 accounts in a single day give a daily frequency of 1.25; the same impressions in a week to 20,000 accounts give a weekly frequency of 2.5. A threshold quoted for one window cannot be applied to another, which is why a panel of daily campaign medians (section 3.7) is not comparable with 7-day or 30-day thresholds.

**Fatigue, ad fatigue, saturation `[P]`.** One vendor separates three problems: fatigue of one asset (recovers when swapped), decline across all ads in a set including new ones (a delivery or objective mismatch), and audience saturation (the pool is exhausted, reach falls and new creative fails at launch); replacing creative for saturation or widening the audience for fatigue are the wrong fixes. Meta's own word is audience saturation for a custom audience whose people no longer respond, with the suggestion to use it as the source for a lookalike `[M]`; the sources read give no Meta test to tell the three apart `[I]`. A vendor's five-step diagnosis ends with a swap test: replace the suspected creative in the same ad set and see whether results recover in three to five days (section 3.11).

**Meta's levers `[M]`.** Diverse creative so the system can match messages to people; fewer ads per ad set with diverse assets; dynamic or flexible ad formats; Advantage+ creative enhancements are not presented by Meta as a fatigue fix.

**Decision it drives.** Whether to bring in a distinctly different ad, widen the audience, or neither (when the cause is price or conversion rate).

**Common mistakes.** Calling every cost rise "fatigue"; applying a frequency cut-off from another window; pausing the whole ad set to remove one ad (Meta advises against pausing fatigued ads; pausing the whole ad set for seven days or longer counts as a significant edit `[M]`; a shorter pause is not listed, section 5).

Sources: F37, F39, F68, F71, F73, F74; F91; F92–F98; F99.

### 2.9 Account-level causes: payment, limits and restrictions

**What it is.** Problems that sit above any single campaign: a failed payment, a spending limit, an ad limit, a restriction. They are the cheapest to rule out and the most disruptive if missed.

**Payment failure `[M]`.** When the payment method used to run ads fails, ads are paused and the ad account is disabled until the amount due is paid; no additional charges accrue meanwhile; Billing and payments may show an "unsettled" error. The rule applies to ads on Facebook, Messenger, Instagram and Audience Network. Once the amount due is paid (or funds added), Meta resumes active and scheduled ads and tries to make up lost time to meet the original dates and budgets: an attempt, not a guarantee. Path: Billing and payments, select the account, Payment methods, Pay now (existing or new method); if it keeps failing try a different card; advertisers in India may not be able to use Pay now or Add funds while disabled. For accounts with available funds: Add funds; after adding funds to a disabled account it may take a while to return to a good state.

Meta lists reasons a payment fails (method not supported, card or recurring method not active, invalid expiry date, card could not be verified, charge could not be made, charge declined by the financial institution, connection error, insufficient funds), each with its own error. A card must have a CVV (3-digit on the back, or 4-digit on the front); the payment method must be connected to the phone that receives one-time passcodes; one payment method can usually be added to up to ten ad accounts. Meta recommends a backup payment method; Meta charges automatically when the payment threshold is reached and again on the monthly bill date for leftover costs, so keep enough funds on the card near the bill date; if a card caps the amount per transaction, lower the payment threshold to match; check cards are active and not restricted by the issuer and keep the one-time-passcode phone reachable; if failures continue, use "Contact support" in Business Support Home `[M]`.

**Why it matters to diagnosis `[I]`.** A payment failure looks like a CPM or delivery problem in any report, because impressions fall to zero while the campaign status reads "Active". A practitioner account notes that failed payments stall delivery while the campaign shows active; the billing tabs (Paid, Pending, Failed) are where to look `[P]`.

**Restrictions `[M]`.** Meta can restrict an ad account for policy violations, suspicious activity or incomplete verification. A restricted account is handled in Business Support Home: Account overview, select the account, follow "What you can do". Possible steps are confirming identity, completing verification, securing the account and requesting a review; only an account admin can request a review, so find out who the admins are before the six-month limit matters `[I]`. If an ad account is disabled for a policy violation and stays ineligible for reinstatement for six months, it can no longer be reinstated at all, and unused prepaid services may be forfeited where the law allows. Meta may also disable an account permanently before the six months end; the pages read give no list of those circumstances. Treat six months as a hard upper bound: finish any identity, verification or review step well before it, and move unused prepaid balances or services into use if the account is at risk; do not assume the full six months are always available `[I]`. Practitioners still cite the Account Quality page as the first step, and Leadsie (2026-10-19) reports that Business Support Home has replaced it for restriction review (change date not stated); Meta's help pages still use both names, so both names are in use and the interface may change `[M]` `[P]`. Triggers and appeals are covered in [00-foundations](00-foundations.md), section 2.10, and [13-policy-privacy](13-policy-privacy.md); this module adds only the diagnostic point that restrictions reset or disturb learning and raise cost on restart according to one vendor, with no data `[P]`. Meta gives no appeal or document window; the figures practitioners quote (30 days, 180 days) are in section 3.13.

**Decision it drives.** Check billing and account status before any structural change; fix the root cause before appealing (a vendor's advice).

**Common mistakes.** Opening a new ad account after a ban (practitioners say Meta can detect duplicates; one vendor treats it as circumvention); appealing before fixing the underlying issue; assuming ads that ran before a restriction restart by themselves (a vendor says they do not).

Sources: F100–F103, F26, F104–F112, F40–F42; F113–F129; F130–F132; F426, F427, F440–F442, F568–F570

### 2.10 The breakdown effect as a diagnostic trap

**What it is.** Defined and illustrated in [01-system-model](01-system-model.md), section 2.11: Meta's name for the misreading that a placement, ad or ad set is "wasting money" when the system is optimising the total. This section adds the diagnostic version.

**Why it fools a diagnosis: the mix shift `[I]`.** A blended CPM, CTR or cost per result is an average over rows; if spend moves between rows, the average moves although every row's own figure stayed put. Worked example with invented numbers: placement P1 (CPM 6.00) and placement P2 (CPM 16.00). Week 1: 30,000 impressions on P1 (180.00) and 20,000 on P2 (320.00): total 500.00, 50,000 impressions, CPM 10.00. Week 2: the system moves more spend to P2, where it expects results to be cheaper per result despite the higher CPM; P1 delivers 20,000 impressions (120.00) and P2 delivers 380.00 ÷ 16.00 × 1,000 = 23,750. Total 500.00 buys 43,750 impressions, CPM = 500 ÷ 43,750 × 1,000 = **11.43**, up 14% with no change in either placement's CPM. An observer who sees "CPM up 14%" and goes looking for a market cause will find none; the cause is the mix.

**Meta's rule `[M]`.** Evaluate at campaign level with Advantage+ campaign budget, at ad set level without it; with several ads in an ad set, at ad set level; do not judge a placement or ad alone; deciding from one placement's cost per result at an early or partial point may not match the final result. The breakdown icon (by object, time, delivery or action) offers placement, platform, time of day and media type; there is no explicit "breakdown effect" label `(UI, as recorded in 01-system-model)`.

**The diagnostic use `[I]`.** A breakdown is the right tool for finding a mix shift (do CPM and CTR differ sharply between placements, and did the spend share change?) and the wrong tool for deciding to cut. A named practitioner case shows both sides: when CPM and conversion rate both moved at once in a lead campaign, the placement breakdown showed Facebook feed (64% of spend in January and February) going to zero impressions while Instagram rose to 86% (section 3.3). Meta does not confirm the cause of that case.

**Decision it drives.** Look at the breakdown to explain a blended movement; judge cost at the level where the budget is decided and over a full week; turn a suspicion about one row into a test rather than a manual cut.

**Common mistakes.** Cutting the row with the highest cost per result; reading blended CPM as a market change.

Sources: F133, F134; F36 (broad delivery); F135; [01-system-model](01-system-model.md) sources for Meta's definition and rule; arithmetic ours.

### 2.11 Peak season and seasonality

**What it is.** Seasonality (defined in section 1) is why the same ad set can cost more in November than in October without anything wrong in the account. Cyber 5 is Meta's term for the five-day shopping window of Thanksgiving, Black Friday, Small Business Saturday, Cyber Sunday and Cyber Monday (Meta India post, 27 November 2025) `[M]`.

**What Meta says (2026) `[M]`.**

- Meta's peak-season post of 21 October 2026 frames every campaign set-up as a brief: the optimisation event is the ask, the budget is the constraint, the bid strategy is the definition of success, and the attribution setting is how the advertiser agrees to be judged. Three decisions follow: what to optimise for (volume or value), how hard to chase (bidding more for higher-value segments), and how results are counted (standard, incremental or custom attribution); the advertiser sets a blend, not one of three.
- Its operational advice: fewer ad sets so each reaches about 50 conversions a week (ad sets below that ran about 28% more expensive per purchase; method not published); work out how many ad sets the budget supports with weekly budget ÷ (cost per result × 50), and run it on the account before peak; a change restarts learning and shows a warning, so group changes; check that the largest campaign optimises for the outcome the business values and change it if not; run an A/B test or Conversion Lift study on the largest campaign and leave its set-up unchanged for a full month (October is named).
- Pre-peak set-up steps from Meta's 27 July 2026 announcement: confirm the Pixel is active in Events Manager (it now uses AI to add product and page detail with no extra set-up), enable the Conversions API through one-click set-up, and build a product catalogue for Advantage+ catalogue ads. A free Holiday Insights Center and a Holiday Playbook for small businesses were announced the same day; the Playbook covers data foundations, launching a first Advantage+ campaign, tracking peak results and scaling through January, "when ad costs are at their lowest" (Meta's words).
- Meta also reports that last peak season 42% of shoppers planned to spend less but spent 4.2% more (footnote unread).
- Meta gives no date by which to launch or freeze changes, and no CPM figure for the season.

**What practitioners add `[P]`.** Dated timing playbooks (launch, freeze), and measured CPM and cost-per-result series from several panels; they disagree on base month, panel and direction of cost per result, so they are in section 3.5 and 3.12, never merged.

**Worked example: three ratios, one missing `[I]`.** Lebesgue (2026-10-16) reports, for a median brand in Black Friday week 2025 against September 2025, CPM +59%, conversion rate +48% and cost per purchase -20% `[P]` (section 3.12). By the identity, cost-per-purchase ratio = CPM ratio ÷ (CTR ratio × conversion-rate ratio), so 0.80 = 1.59 ÷ (CTR ratio × 1.48), which gives a CTR ratio of 1.59 ÷ (0.80 × 1.48) = about 1.34: if the three medians were consistent with each other, click-through would have had to rise by about a third. The source does not report CTR, and medians of separate series need not multiply exactly, so this is a consistency check, not a finding. The lesson is the method: when a report gives three of four terms, the fourth is implied, and a headline such as "CPM up 59%" says nothing about cost per purchase on its own.

**Where you see it.** The CPM, CTR and conversion-rate columns plotted by day or week.

**Decision it drives.** Keep a dated log of changes (section 2.13) so that a December rise is read as the market where it is the market; set a freeze and a test window in advance, with Meta's one-month-unchanged test as the only official timing.

**Common mistakes.** Launching new ads in the middle of the peak and calling the learning-phase cost "the season"; comparing 27 November with the weekly average; reading the platform-wide figures Meta reports (for example a rise in average price per ad) as a CPM forecast.

Sources: F136–F142, F54, F61, F5, F143–F145; F146 (Meta's guidance as reported by Social Media Today, 2 August 2026); arithmetic ours.

### 2.12 Scaling: what Meta documents and what the identity predicts

**What it is.** Scaling (defined in section 1) means spending more. Meta documents the constraints but no step size and no stop rule `[M]`.

**What Meta says `[M]`.** A change restarts learning when it is significant, and the significance of a budget change depends on its size (Meta's examples in [01-system-model](01-system-model.md), section 2.7: 100 to 101 unlikely to restart learning, 100 to 1,000 may). Group several changes into one edit. The daily budget may be overspent by up to 75% on a single day with the week capped at seven times the daily budget (the Marketing API changelog dates the change to 8 October 2025, and the Help Centre says it is being introduced gradually to accounts). The ceiling formula for the number of ad sets is weekly budget ÷ (cost per result × 50). The "20%" step that circulates is a practitioner and AI-assistant rule of thumb, not a Meta threshold; Madgicx (2026) attributes a "10 to 20% every 24 to 48 hours" cap to Meta's documentation without a link, and no such page was found (section 3.15) `[M]` `[P]`.

**Why cost tends to rise with spend: marginal versus average `[I]`.** The system spends first where it expects results to be cheapest ([01-system-model](01-system-model.md), the breakdown example); extra budget therefore buys the next-cheapest results. The average cost per result shows only the average. Worked example with invented numbers on the mug shop: at 500 a week it buys 25 purchases (20.00 each). Raise the budget to 1,000 and suppose it buys 40 purchases: the average is 1,000 ÷ 40 = 25.00, and the extra 500 bought 15 purchases, a marginal cost of 500 ÷ 15 = 33.33. Whether 33.33 is acceptable depends on the break-even cost per acquisition (24.00 in the 2.1 example): at 33.33 the extra spend loses money even though the blended 25.00 is close to break-even. This is why scaling decisions are judged on the marginal result of the last step.

**Why the identity helps `[I]`.** After a budget increase, compare the three ratios (2.1). Practitioners describe rising CPM and falling conversion rate as delivery moving to weaker segments and more competitive auctions (mechanism described, not measured) `[P]`. If CPM rises with CTR and conversion rate flat, you have reached more expensive auctions; if conversion rate falls, you have reached people less likely to buy.

**Vertical and horizontal scaling.** Practitioners describe two routes: raising budgets in steps (vertical) and cloning winning ad sets, campaigns or accounts (horizontal). No Meta, controlled or published test settles which is better (section 5); Meta's position that near-identical ad sets fragment delivery (2.6) argues against cloning, and one practitioner reports that clones start their own learning and two identical campaigns rarely compete unless there are many copies. Both views are `[P]` with no data (section 3.10).

**Decision it drives.** The size and spacing of budget steps, and the marginal-result check. Meta's documented limit (about 50 results a week per ad set) tells you whether a budget increase should go into the same ad set or into consolidated structure.

**Common mistakes.** Judging a scale-up on the blended average; changing several things in one step; scaling an unprofitable ad set to leave "Learning limited"; assuming a step-size rule from a vendor is Meta's.

Sources: F77, F78, F61, F5; F147; F148; F149; F150; arithmetic ours.

### 2.13 Launch and review routines

**What Meta states `[M]`.** Prepare ads a few days before the planned launch; ads show "In review" in the Delivery column while checked (about 24 hours, sometimes longer); set the start date at least a few days ahead; start with broad audience selections and narrow over time; test and learn by varying creatives, placements and audiences, then look for patterns in what worked. Meta also advises running the ceiling formula and checking the largest campaign's optimisation before a peak season. Meta publishes no launch checklist with thresholds `[M]`.

**What it means for diagnosis `[I]`.** A routine reduces the need for diagnosis: a decision log (what changed, why, when to review) lets you separate your edits from outside changes, and a fixed review time turns "check constantly" into "check once, with a full week of data". A vendor's version (section 3.14) uses a six-column log and a 30-minute weekly review of the last seven days; it is one example, not the standard.

**Decision it drives.** What you record and when you look.

**Common mistakes.** No record of changes; a daily review that edits; a weekly review that ignores the log.

**Duplicating campaigns, ad sets and ads.**

**How it works.** In the Campaigns table you can duplicate several campaigns, ad sets or ads at once. For an ad set or ad you choose the destination: the original campaign, an existing campaign or a new one; you also choose how many copies to make `[M]`. A tick box carries existing reactions, comments and shares over to the new ads `[M]`. If a campaign is eligible, you can instead apply chosen recommendations or duplicate it with your current setup `[M]`.

**What is copied, and what is not.**

| Case | Behaviour |
|---|---|
| Advantage+ campaign | Duplicated with the Advantage+ settings turned on (see section 8) `[M]` |
| Ad with Placements with Advantage+ on | The duplicate also gets placements that became available after the original was created `[M]` |
| Creative customised for specific placements | Engagement can be carried to a duplicate only once `[M]` |
| Ad set that was deleted | Duplicating it creates a new ad set with the same settings that you can edit `[M]` |
| Ad originally generated with dynamic creative | Can be duplicated `[M]` |
| Ad not originally generated with dynamic creative | Dynamic creative cannot be applied to its duplicate `[M]` |
| Error 1487056 | The ad set may have been deleted, so only its name can be edited `[M]` |

Duplicating an ad set also removes its detailed-targeting exclusions, except account-level ones (2.3). Two effects follow from the table: a duplicate of an ad with Placements with Advantage+ on is not an exact copy of the original's delivery surface, so comparing the two mixes a placement change with whatever you meant to test `[I]`; and engagement carried over once means a second-generation copy starts without the social proof `[I]`.

**Copy and paste is a different tool.** Copy-and-paste works for one ad account, in one browser window, at a time. Copied ads cannot be pasted across ad accounts or across several browser windows, and the copied items are cleared when you refresh the Ads Manager tab, switch ad accounts or copy a new selection `[M]`. For a move between accounts, duplication is therefore not the answer `[I]`.

**After you create or edit through the API.** Post-processing (see 2.3) belongs in the routine: after sending a request, wait until the object leaves `IN_PROCESS`, check `issues_info` if it becomes `WITH_ISSUES`, and only then activate the ad and its ad set `[M]`. A budget change after creation is a POST request to the ad account's adsets endpoint with the new budget parameters `[M]`.

Every ad is reviewed against the Advertising Standards before it runs on Facebook or Instagram `[M]`, which is why a new duplicate shows "In review" like any other ad `[I]`.

**Decision it drives, for duplicates.** Log, for every duplicate, whether the placements and engagement differ from the original, so a performance difference is not blamed on the wrong change.

**Common mistakes with duplicates.** Pasting between accounts; assuming dynamic creative can be switched on for a copy of an older ad; treating a duplicate as identical to its original.


---

Sources: F151, F152, F61, F143; F153–F157; F425, F445–F452, F532–F541

### 2.14 The method assembled

The method, in order `[I]` (each step points to the section that explains it):

1. **Name the change.** Which number moved, by how much, over which period, at which level (account, campaign, ad set, ad)? Use the same window on both sides (2.5).
2. **Is it measurement?** Reconcile with the shop's orders; check the signal checklist and the dated reporting changes (2.2, [02-signals](02-signals.md), [10-measurement](10-measurement.md)).
3. **Is the ad able to run and the account able to spend?** Statuses, errors, limits, payment, restrictions (2.3, 2.9).
4. **Decompose.** Compute CPM, CTR, conversion rate, AOV for both periods and take the ratios (2.1).
5. **Look where the largest ratio points.** CPM: price, season, learning, mix (2.4, 2.10, 2.11). CTR: ad, audience, fatigue (2.8, [06-creative](06-creative.md)). Conversion rate: site, offer, tracking (2.1, 2.2). AOV: mix and values (2.1).
6. **Check structure and volume.** Results per ad set per week; ad sets and ads count (2.5, 2.6).
7. **Check the controls.** Cost controls and budget changes, one at a time (2.7, 2.12, [04-bidding-budget](04-bidding-budget.md)).
8. **Decide once, group the changes, log them, and set the review date** (2.5, 2.13).

What each step costs: steps 1 to 3 are free of side effects; steps 4 to 6 need only reports; steps 7 and 8 are the only steps that change the account.

Sources: the order and the arithmetic are ours `[I]`; each step points to the section that holds its sources.

### 2.15 Catalogue data feed troubleshooting

A **catalog data feed** is the file or connection that lists your products for catalog ads. When a feed upload fails or items are rejected, catalog ads can stop or show fewer products. This section covers where to read the errors, the common causes and the fixes `[I]`.

**Where to find upload errors.** Upload errors and warnings can be checked in the Diagnostics section of Commerce Manager or through the Feed API, and should be checked after each upload session `[M]`. Severity matters: a **fatal** error means Meta cannot ingest the item; a **warning** means some recommended attributes are missing or malformed `[M]`.

**The full error report through the API.** The Data Feed Upload Error Report API can request a full error report for any feed upload session. To download the full list for Commerce, you must first query the most recent upload session `[M]`. The steps and statuses:

1. Query the latest upload session and keep its `UPLOAD_SESSION_ID`; give it to a Meta representative if you need help with an upload `[M]`.
2. Request the error report. If it is not ready, repeat the last call after a few seconds `[M]`.
3. When `report_status` is `WRITE_FINISHED`, the field `file_handle` holds a CDN (content delivery network) address from which you download the report `[M]`.
4. If the status is `FATAL_ERROR`, Meta failed to prepare the report; request it again to retry `[M]`.
5. If the status is `ERROR_REPORT_OUTDATED`, the session is older than 30 days and its report is no longer available `[M]`.

Because reports expire, download and store them each time rather than relying on being able to fetch them later `[I]`.

**Fixing errors with rules.** Meta offers suggested rules that can fix errors in a data feed. A rule is applied by associating it with the feed through an HTTP POST call `[M]`. Limits and behaviours documented `[M]`:

| Rule type or behaviour | Limit or condition |
|---|---|
| Letter Case Rule | The `type` parameter must be `capitalize_first`, `capitalize_all`, `to_upper` or `to_lower` |
| Value Mapping Rule | At most 10 mappings; string length of 20 |
| Updating a rule | Parameters can be updated; changing the attribute or the rule type means deleting and re-creating the rule |
| Batch API | Rules cannot currently be used with it |
| Error "Cannot access an object not managed by the business owning this app" | The app must belong to your business |

**Data rules that cause errors.** Products need a price to run in ads, and a price must carry a cost and an ISO currency code: write `10 USD`, not `$10` `[M]`. Accepted GTIN (global trade item number) types are UPC, EAN, JAN and ISBN `[M]`.

**Product reviews feed.** Product review data is a separate feed. Its file must be CSV, follow the Product Review Feed Schema, and be under 100 MB `[M]`. You create the feed by posting to the `product_feed` edge with `feed_type` `PRODUCT_RATINGS_AND_REVIEWS` for the catalog, then upload the file with a POST request to the feed's uploads edge `[M]`.

**Ad-creation errors that name their own help topics.** Meta's Ads Manager troubleshooting page has a separate topic for each of these messages `[M]`:

| Error message | Code |
|---|---|
| "Something went wrong" | 1487470 |
| "The ad is not available" | 2446289 |
| Unsupported ad type or removed post | not stated |
| Ad processing error | several codes |
| "Facebook Page is missing" | 1443121 |
| "Pages don't match" | 1885029 |
| No promotion object found | 1815430 and 1487790 |
| Call-to-action buttons on ads from an existing post | 1815563 and 2446433 |
| Display formats error | 1815952 |
| Link failures | 2490193 |

The fix steps for each were not part of the facts read; use the code to find the topic `[M]`.

**Decision it drives.** Fatal errors first (they remove items), then price and currency format, then warnings. Re-check Diagnostics after each upload `[I]`.

**Common mistakes.** Writing prices with a symbol only; fetching an error report after 30 days; trying to apply rules to a Batch API feed.


---

Sources: F453–F473, F490–F502

### 2.16 Email deliverability for lead notifications

Some Meta emails (for example the one that authorises a setting or sends lead notifications) never arrive. The platform's help page gives the checks, and the order is from your own settings outward `[I]`.

1. Email notifications must be turned on, or the authorisation email will not arrive `[M]`.
2. Confirm that the address used for notifications and updates is the one you intend `[M]`.
3. If the email has not arrived after one hour, work through the remaining checks `[M]`.
4. Check the spam or junk folder `[M]`. Even when the mail host accepts the sender, clients such as Outlook may still mark the email as spam or junk `[M]`.
5. If you use an organisation's mail host, the email administrator must add `facebookmail.com` as a safe sender, and must enable Meta's listed origin server IP addresses so that the organisation does not reject mail from that domain `[M]`. Administrators are encouraged to set the safe sender centrally for everyone `[M]`.
6. With Microsoft Exchange, `facebookmail.com` can be enabled using the `Set-MailboxJunkEmailConfiguration` cmdlet; to stop mail being lost in Outlook Clutter, Exchange Online administrators can create two transport rules with the Exchange Online PowerShell cmdlet `[M]`.

**Why this order.** Steps 1 and 2 are things only you can have set; steps 4 to 6 involve your mail provider, which may be controlled by someone else, so asking for help comes last `[I]`.

**Decision it drives.** Whether to change a Meta setting or ask your own IT administrator.

**Common mistakes.** Waiting longer than an hour before checking; asking Meta about a missing email that a mail filter dropped.

Sources: F474, F475, F542–F549

### 2.17 Health and wellness policy rejections

When an ad is rejected under health and wellness, the cause is a specific claim, image, targeting age or product type in Meta's health and wellness policy `[I]`. All items below come from that policy page `[M]`.

**What is not allowed in any health ad.**

- Claims the policy prohibits.
- Clickbait tactics in health, weight loss and weight gain ads.
- Specific outcomes promised within a set timeframe, unless disclaimers or qualifiers are included. Dietary weight ads may include a clear indication of the time it takes to reach noticeable results.
- Ads claiming to cure, heal or eliminate listed incurable diseases or terminal illnesses, even when made by health professionals. The list includes diabetes, herpes, thyroid, psoriasis, Ebola, cancer, autism, Alzheimer's, Parkinson's, amyotrophic lateral sclerosis (ALS) and HIV. The ban does not cover claims about treating or managing symptoms of those conditions.
- Skin whitening or bleaching products that cause permanent skin colour change.

**Weight loss, weight gain and cosmetic ads.** Not allowed: a close-up of a body area with pinched fat; a claim that results come solely from wearable products; statements of inferiority about physical appearance (weight loss, weight gain or cosmetic ads).

Allowed only when the audience is aged 18 or older:

| Category | Examples named |
|---|---|
| Dietary weight loss or weight gain supplements or pills | Promotion allowed to those 18 and older |
| General cosmetic ads with before-and-after transformations | Allowed to those 18 and older |
| Cosmetic procedures | Breast augmentation, rhinoplasty |
| Skin and hair treatments | Hair restoration, dermal fillers, skin rejuvenation, injectable treatments, chemical peels |
| Device-based treatments | Micro-needling, non-ablative laser, laser or light treatments, micropigmentation |

**Sexual and reproductive health.**

- Not allowed: promoting the sale or use of adult sexual arousal products or services; products focused on sexual pleasure or enhancement (for example sex toys); adult sexual services (strip clubs, cabarets, adult cinemas); genital procedures focused on sexual pleasure (for example G-spot augmentation).
- Allowed to people aged 18 or older only if the focus is health and medical efficacy, not pleasure: sexual and reproductive health or wellness products.
- Reproductive genital surgeries may be promoted only for their medical benefits; the list is male circumcision, vaginoplasty, vasectomy and gender reassignment surgeries.
- Family planning items for those 18 and older include IVF and other artificial insemination procedures.

**If your ad was rejected.** You can request a review of an ad you believe was rejected incorrectly in Business Support Home `[M]`, and a disapproved ad can be appealed if you believe the disapproval was incorrect `[M]`. Compare the ad's text, image and age targeting against the lists above first; appealing before fixing a real violation wastes the appeal `[I]`.

**Decision it drives.** For a rejected ad, decide whether it is a claim problem (change the copy or image), an audience problem (set minimum age to 18) or a product problem (not promotable).

**Common mistakes.** Using a before-and-after image in a weight loss ad (not allowed) versus a general cosmetic ad (allowed to 18+); writing "cures cancer" when "helps manage symptoms" may be allowed.

Sources: F477–F485, F525, F550–F567

## 3. Practitioner evidence

Everything in this section is `[P]`: named practitioners, agencies and vendors. Meta publishes no numeric threshold for any metric below, so each table shows several sources side by side and a closing line on how far they spread. None of these numbers is Meta's, none was tested against a control, and several come from vendors who sell a tool (marked "vendor"). Creator-video and social-post figures without disclosed data are not here; they sit in section 4.1, where they widen the same ranges. Dates are those of the page or post where the sources give them; "n/d" means the source read has no date.

### 3.1 The identity and diagnostic order in practice

The evidence amounts to agreement on the arithmetic (every source below uses cost per result built from CPM, click-through and conversion rate) and disagreement on which cause to suspect first.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Darkroom, n/d `[P]` | CPA (cost per acquisition) = CPM ÷ (1,000 × CTR × CVR, the conversion rate). At CPM 20, CTR 1% and CVR 3%, CPA is 66.67; if CPM rises 30% to 26, CVR must reach 3.9% to hold CPA (26 ÷ (1,000 × 0.01 × 0.039) = 66.67) | Illustration; agency that sells paid media | Same identity as 2.1 (agrees) |
| Lebesgue, 2026-10-16 `[P]` | Diagnostic by signature: CPM up with cost per purchase flat or down, check conversion rate, margin, stock; CPM and CPC (cost per click) up with CTR down, check creative, message, audience, placements; CPM stable with conversion rate falling, check offer, landing page, cart; Meta ROAS up with profit flat, check discounts, product cost, returns | Vendor; "median brand" panels; no account counts for the diagnostic | Agrees with the table in 2.1; adds the profit check that 2.1 row D shows |
| Triple Whale, 2026-04-08 `[P]` | High CTR with low conversion rate: a message or trust gap after the click; low CTR with low conversion rate: attention breaks down at the ad; sustained conversion rate decline over seven days with no landing page or targeting change: investigate | Vendor | Agrees with 2.1 |
| Digital Applied (triage recorded under a Madgicx label in the sources read), 2026 `[P]` | CPM triage: CPM up 20% or more with CPA up and conversion rate stable means insufficient conversion signal (consolidate ad sets, broaden the event, raise budget briefly); CPM up 15 to 25% with frequency above 3 and falling CTR means fatigue (new variants); competitors' CPM rising means seasonality (accept it, push retargeting, check the landing page) | Vendor; low confidence; thresholds the author's own | Adds a causal label to each CPM pattern; Meta confirms none |
| Loomer, 2026-03-09 and 2026-03-17 `[P]` | Five causes of sudden drops in his order: randomness (most common; at about 10 conversions a day outcomes swing widely), recent changes (new campaigns, ad sets or ads that create overlap or restart the customer journey), competitive variables, the website, event delays; "logical" causes first, "weird stuff" last | Practitioner who runs lead campaigns over USD 20,000 a month; opinion | Matches 2.2 (events), 2.5 (noise), 2.6 (overlap) |
| Loomer, March 2026 `[P]` | Case, lead campaign over USD 20,000 a month, no edits: cost per lead rose from about 50 to over 100 overnight; CPM rose to 57 (about 42% above normal); conversion rate (leads over landing page views) fell from about 7% to just over 3%. Checking the placement breakdown found Facebook feed (64% of January and February spend) at zero impressions while Instagram rose to 86% with Advantage+ placements on. A value rule cutting Instagram bids by 50% moved spend to Facebook Marketplace; duplicating the earlier high-volume ad with minor edits restored feed delivery within a day and cost per lead fell back to about 46. Loomer calls it a last-resort "weird solution", isolated and not confirmed as a Meta bug | Single case | By the identity, a doubling of cost per lead with CPM only +42% means other terms moved too. The conversion rate fall alone (7% to 3%, a factor of about 2.3) would more than explain a doubling, but the 7% is leads over landing page views, not over link clicks, and the CTR is not reported, so the sources do not allow a full decomposition `[I]`. Illustrates the mix shift of 2.10 |
| MHI (agency panel), 2026 `[P]` | Weekly noise: across 50 direct-to-consumer (DTC) brands, June to October 2026, weekly cost per purchase moves about 7% typically; a jump of 20% or more happened in about one week in 17; the week after such a jump cost per purchase came back down 3 times in 4 (brands with at least 50 purchases a week, 947 week pairs). First checks after a jump: spend step too fast, an offer, site or stock change, one new ad taking budget | Agency panel, brands with at least 50 purchases a week | Quantifies noise (2.5); suggests one in four jumps is not noise |

**Spread.** No source disputes the identity; they differ on which cause to test first (conversion rate, creative, signal, season). Loomer's order puts chance first; vendors put creative or signal first.

Sources: F158, F159, F133, F160–F169, F4.

### 3.2 Reconciling Ads Manager with store orders

The evidence amounts to a method (compare the same closed period with four numbers) and a handful of thresholds, each the author's own. The wider table of structural causes is in [10-measurement](10-measurement.md), section 2.10.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Attribuly, 2026-02-11 `[P]` | Reconcile Shopify net revenue (gross less discounts, refunds and adjustments) with Meta purchases on 7-day click plus 1-day view at ad set level, same calendar range and currency. Targets: post-adjustment Meta revenue within about 10 to 15% of Shopify net; at least 95% of attributed orders with a valid join key; Event Match Quality of 7 or better on Purchase; 2 to 5% or fewer unmatched | Vendor; low confidence (own rules) | Adds a numeric tolerance where Meta gives none; Meta's Event Match Quality (EMQ) guidance is 6.0 or higher ([02-signals](02-signals.md)) |
| TrackBee, 2026-03-16 `[P]` | If Meta reports two or more times Shopify orders, check for unduplicated browser and server events; Ads Manager purchases include view-through, modelled and cross-device conversions while Shopify counts completed checkouts; Shopify shows more add-to-carts than Meta because Meta counts add-to-cart only from sessions with active tracking; revenue differs on refunds, cancellations, tax, shipping and discounts; illustration: switching 7-day click plus 1-day view to 1-day click cut reported conversions by 40% | Vendor; low confidence for ratios | Agrees with 10 on structural causes; the "two times" cut-off is the author's |
| Madgicx, 2026 `[P]` | Fewer purchases than store orders: orders not from Meta; browser-only events lost to ad blockers, consent or iOS privacy; buyers Meta cannot match. More purchases: view-through credit; email or search claiming the same order; Pixel and server events without a shared event ID; old Pixel code plus an app sending each purchase twice. Test order in Events Manager "Test events": one order should show one purchase with value and currency. Weekly method: pick a closed week, wait 7 days after it ends, use one attribution setting, pull four numbers (store orders, purchases Meta received, orders from Meta traffic by UTM (link tags that label each visit's source), purchases credited in Ads Manager) and track the ratios; "a steady gap is normal" | Vendor method; no benchmark | The method used in 2.2 |
| Madgicx, 2026-11-10 and 2026 `[P]` | Judge a period only after the click window has passed; monthly totals shift after month end; says Ads Manager dates a purchase by the ad impression day (Meta's Insights API example: ad seen 1 January, bought 2 January, reported 1 January) | Vendor | The impression-day statement differs from Meta's documented default for off-Meta conversions (reported on the date the conversion happened); the discrepancy is not resolved by any Meta page read |
| Codedesign, 2026-06-08 `[P]` | Before cutting budget after a reporting drop, check whether storefront sales and sessions held steady; if so the drop may be a reporting change | Agency; March 2026 counting change | Agrees with 2.2 |
| Opt (Japanese practitioner), 2025-08-29 `[P]` | Conversions are lost when an ad's landing page opens in the in-app browser and the visitor moves to Safari or Chrome, breaking the Pixel session; more common on iOS | Explanation, no measurement | Adds a signal-loss cause; see [02-signals](02-signals.md), section 3.3 |

**Spread.** Tolerances the sources give: 10 to 15% (Attribuly); "two or more times" as a duplication flag (TrackBee); "a steady gap is normal" with no number (Madgicx). Merchant tolerances (5 to 10%, 20 to 30%) are social-post figures in [10-measurement](10-measurement.md). Meta sets none.

Sources: F170–F178, F6–F12, F179, F180, F13, F181; F182.

### 3.3 Not delivering, under-delivery and audience size

The evidence amounts to a list of reasons an approved ad does not spend; the thresholds that appear (audience size, share of budget delivered) are single-author numbers.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Loomer, 2023 (updated 2025-03-01) `[P]` | Causes of under-delivery: audience too small for the budget; ad set spend limits under a campaign budget (advised against except extreme cases); cost per result goal or bid control set unrealistically low; optimisation event too rare; dayparting with a lifetime budget schedule; frequency cap on Reach campaigns (default one impression per 7 days) | Pre-2026 mechanics; opinion | Agrees with 2.3 gate 3 and 2.7; the Reach frequency cap is outside this module's lower-funnel scope |
| LeadEnforce, 2026-03-10 `[P]` | A purchase campaign may deliver only 30 to 60% of planned budget with approved ads (unsourced); the cause is too few auctions meeting cost, targeting and optimisation constraints. Example: a 25 cost cap with real CPA of 35 to 45 enters few auctions; raise the cap 20 to 40% above recent CPA and remove bid caps temporarily in learning | Vendor; illustrative; low confidence | Same mechanism as 2.7; the 20 to 40% is an opinion |
| LeadEnforce, 2026-03-10 `[P]` | Conversion campaigns with under about 200,000 to 300,000 reachable users are flagged; delivery often stabilises above 500,000 to 1,000,000 | Vendor; no source | Meta gives no audience-size threshold for diagnosis and advises broad targeting (one tailored-campaigns page suggests at least 1 million people `[M]`) |
| Coinis, 2026-03-16 `[P]` | A live, spending ad that does not convert is a funnel problem; a live ad that is not spending is a delivery problem (check bid, audience size, review status); 1 million or more suggested for ecommerce tests | Vendor | Matches the split in 2.3 |
| Máté Hunyor, 2026 (creator video with account case, USD 0 spend) `[P]` | Check campaign-budget minimum and maximum limits and the date range; a minimum ad set spend of about 20% can force spend; a maximum of about 50% diversifies spend; minimum spend rules can block delivery until removed | Creator with account screens; one account | Meta's definition of spend limits is in [03-campaign-structure](03-campaign-structure.md); the sources disagree on whether a minimum forces or blocks spend (section 5) |
| MJD Ai Wala, 2026 (checklist video, about 2,400 views) `[P]` | Set the date range to "Today" when diagnosing delivery; inspect at ad level; a low budget with a 10 km radius stalls spend; limit detailed targeting to 1 or 2 interests on low budgets or 3 or 4 on standard budgets; over-layered targeting halts delivery; mismatched objectives spend without results; check Paid, Pending and Failed tabs in billing | Tutorial level; no account counts | Agrees with 2.3 and 2.9 on order; the interest counts are the author's |
| Loomer, March 2026 `[P]` | The Facebook feed zero-impressions case in 3.1 | Single case | Illustrates a placement-level delivery failure |

**Spread.** Audience size: 200,000 to 300,000 flagged (LeadEnforce); 500,000 to 1,000,000 stable (LeadEnforce); 1,000,000 or more (Coinis; creator, section 4.1). Meta gives no diagnostic threshold; its tailored-campaigns page suggests at least 1 million.

Sources: F134, F47, F87–F89, F183; F184–F187, F48–F50, F188–F193, F132, F194–F196.

### 3.4 CPM change thresholds

The evidence amounts to five authors' cut-offs for "CPM has risen too much", with different periods, different baselines and different causes attached.

| Who and when | Threshold | Condition | Relation |
|---|---|---|---|
| Digital Applied, 2026-03-08 `[P]` | CPM week over week above 15% means "algorithm repricing" | Vendor; low confidence | No Meta basis |
| Digital Applied (same triage), 2026 `[P]` | CPM up 15 to 25% with frequency above 3 and falling CTR means fatigue; CPM up 20% or more with CPA up and conversion rate stable means insufficient signal | Vendor; low confidence | Each is a signature in the sense of 2.1 |
| Triple Whale, 2026-04-08 `[P]` | CPM drift of more than 18% over two weeks with no seasonal or competitive cause; CPM up 50 to 100% with CTR flat is called an "algorithmic penalty" | Vendor; low confidence | "Penalty" is the author's word; no Meta page describes a CPM penalty |
| Triple Whale, 2026-04-08 `[P]` | Review when key metrics are more than 15% below the 30-day average; flag when two or more metrics decline on two or more consecutive days over a 7-day window | Vendor | A comparison method more than a cut-off |

**Spread.** 15% (week over week), 18% (two weeks), 20% or more (with CPA up), 15 to 25% (with fatigue symptoms), 50 to 100% (called a penalty). The periods differ, so the numbers are not comparable.

Sources: F197, F198, F163, F165–F167.

### 3.5 What drives CPM, seasonal CPM series and benchmarks

The evidence amounts to a consistent shape (CPM climbs through November, peaks in the Black Friday and Cyber Monday window, and falls after mid-December) and non-comparable levels (different panels, different base months). Never read one level as "the" benchmark.

| Who and when | What they report | Panel and base | Relation |
|---|---|---|---|
| Lebesgue, 2026-10-16 `[P]` | 2025 CPM against September: flat within 7% to early November; +13% on 10 November; +27% on 20 November; +53% on 27 November; +84% on 28 November; +71% on 1 December; +20% on 3 December; 90% of brands paid at least 10% more per 1,000 impressions in Black Friday week | Median brand (vendor); September 2025 base | Seasonal shape; no Meta data to compare |
| Lebesgue, 2026-10-16 `[P]` | Category median CPM change in Black Friday week 2025: home and decor +116%, electronics and sporting goods +76%, fashion and footwear +66%, beauty, health and supplements +42%, other accessories and home +23%; single brands from -51% to +172%; one fashion brand spending 60% less than September still saw CPM +78% | Small groups, medium confidence | Shows that spend cuts do not stop price rises |
| Lebesgue, 2024 article (2024-06-05) `[P]` | The 2024 rise began earlier (first week at least 10% above September on 14 October 2024); average CPM peaks in November, drops in mid-December, January among the cheapest months; chart values not readable | More than 1,000 ad accounts; two seasons only | Consistent in shape with 2025 |
| Stackmatix, n/d `[P]` | Monthly CPM index, annual average = 100: January 72 to 82; February 78 to 88; March 88 to 96; April 92 to 100; May 95 to 103; June 98 to 106; August 82 to 90; September 100 to 110; October 108 to 120; November 130 to 165; December 120 to 150 (July not clean). Late-November pressure lasts 1 to 2 weeks; elevated period 5 to 6 weeks | Agency; no sample; dates conflict; low confidence | Consistent in shape; no sample, so no level should be relied on |
| GeistM, Q3 2025 `[P]` | Half-month CPM changes: mid-July +5%, late July stable, mid-August -6%; vertical changes -11% to +18% | Agency; no sample; low confidence | Summer movement is small |
| Triple Whale 2026 report, relayed by AdManage, 2026-07-10 `[P]` | Median CPM USD 15.06 overall; Baby 11.50; Books and Music 14.01; Health and Wellness 21.80 | More than 40,000 brands, August 2025 to July 2026; vendor; needs checking | A benchmark level; different panel from MHI |
| MHI DTC panel, October 2026 medians `[P]` | CPM 28.28; cost per purchase 64.14; first-purchase ROAS 1.54; link CTR 1.64%; link CPC 1.66; conversion rate 2.62% | Direct-to-consumer panel; medium confidence | Compare with Triple Whale's CPM: 15.06 against 28.28; panels, brands and months differ |
| Lebesgue, 2024 `[P]` | Facebook average CPM 12.15 against Messenger 3.64; retargeting CPM more than 100% above prospecting in 2022 and 2023 | Vendor; 2024 | Placement and audience affect CPM (01, 2.13) |
| Creator account data (YouTube), n/d `[P]` | Q4 CPM rose 21% from holiday demand in one account; high-CPM ad sets paid 66% more per impression and 8% more per lead in one test; ads from high-follower organic pages lowered CPM; poor landing page experience and high bounce rates raised CPM in one test; one landing page builder produced higher CPM than another in a split test | Tests shown on screen; no sample sizes | The landing page effect fits Meta's statement that quality includes the post-click experience (01, 2.4); Meta does not publish an effect size |

**Spread.** Black Friday week CPM change: +23% to +116% by category (Lebesgue); from -51% to +172% by brand; "+60%" (creator, section 4.1). November index 130 to 165 against a year (Stackmatix).

Sources: F199–F211; F212–F217.

### 3.6 CTR thresholds

| Who and when | Threshold | Condition | Relation |
|---|---|---|---|
| Coinis, 2026-03-16 `[P]` | CTR below 1% means a creative problem; above 2% passes; read creative signals first (day 7 to 10), then mid-funnel (add to cart, initiate checkout, landing page conversion), then profit | Vendor; medium confidence | No Meta threshold; the order matches the identity's sequence |
| Triple Whale, 2026-04-08 `[P]` | CTR below 1% is an action threshold for traffic campaigns; a 10 to 15% week-over-week decline is meaningful | Vendor | Relative decline is closer to the ratio method in 2.1 |
| MHI, October 2026 `[P]` | Median link CTR 1.64% | Panel | The median sits between the cut-offs above; cut-offs of 1% and 2% are not benchmarks |

**Spread.** 1% (two authors), 2% (pass), 10 to 15% fall week over week. A creator figure of 0.5% is in section 4.1. Different click definitions (all or link) are not stated in most sources, so levels are not comparable without that detail `[I]`.

Sources: F162, F166, F203.

### 3.7 Frequency thresholds

The evidence amounts to a cluster of cut-offs between 2.5 and 4, attached to different windows and campaign types; the only panel median measures a different window.

| Who and when | Threshold | Condition | Relation |
|---|---|---|---|
| Coinis, 2026-03-16 `[P]` | Frequency above 3.0 with CTR down more than 30% from peak means fatigued, not broken; scale only when frequency is below 2.0 | Vendor | No Meta threshold |
| Atria, 2026-06-03 `[P]` | Cold (top-funnel) campaigns above 2.5 to 3.0 | Vendor | No Meta threshold |
| Triple Whale, 2026-04-08 `[P]` | Refresh plan from 2.5, attributed to "Meta's own data" without a source; first-time impression ratio below 50% for top-of-funnel means saturation approaching (needs checking) | Vendor; low confidence | No Meta page read says 2.5; the first-time impression ratio is a Meta column but Meta publishes no threshold ([01-system-model](01-system-model.md), section 2.11) |
| LeadEnforce, 2026-03-10 `[P]` | Frequency of 3 to 4 within a few days in an audience of several million signals a ceiling | Vendor; low confidence | Window not comparable with a 7-day figure |
| ATTN, 2026-02-05 `[P]` | Above 3 to 4 within a 7-day window means over-saturation | Agency | |
| MHI, 8 January to 3 August 2026 `[P]` | Median daily campaign-level frequency 1.50 across 51 DTC brands; daily figures run below 7-day and 30-day figures, so compare your own on the same window | Panel | A benchmark for a different window from the cut-offs above (2.8) |

**Spread.** 2.0 (scale gate), 2.5 to 3.0, 3.0, 3 to 4. Panel median (daily) 1.50.

Sources: F218, F219, F94, F220, F221, F98, F222, F223.

### 3.8 How long to wait

| Who and when | Wait or window | Condition | Relation to Meta's anchor (about 50 results in 7 days) |
|---|---|---|---|
| Loomer, 2026-03-09 `[P]` | Ignore same-day results; evaluate on 7-day windows; do not shut down working ads for a bad day or two; at low volume expect inconsistency regardless of budget | Practitioner; one ad set that recovered after a week of below-average results | Agrees with the inference in 2.5 |
| Coinis, 2026-03-16 `[P]` | Days 1 to 7 watch only for catastrophic signals; days 7 to 14 the first real read; scale or cull from day 14; no kill before day 5; also a rolling 3 to 5 day window, decide every 2 to 3 days. The article contradicts itself on the window | Vendor; the source is internally inconsistent | Longer than Meta's one-week anchor on one reading, shorter on the other |
| Triple Whale, 2026-04-08 `[P]` | A single day swings with auction competition, weekday and variance; minimum 7 to 10 days before creative decisions | Vendor | Longer than a single learning week |
| MHI, 2026 `[P]` | Weekly cadence; seven days is the shortest trend window; refers to Meta's 50-in-7-days rule; confirmed the learning-phase page on 29 October 2026 | Agency | Restates Meta |
| Ben Radack, 2026-06-05 `[P]` | Run each test at least 3 days, usually 4; the top spender in an ad set should reach at least 3 conversions a day before a test is judged | Practitioner posts | Shorter than Meta's week; no Meta source |
| Madgicx, 2026-11-10 `[P]` | The most recent days look weak and then improve; judge a period only after the click window has passed | Vendor | Matches 2.2 |
| Account data (creator), n/d `[P]` | 74% of rapid budget increases raised lead cost by 29%; budget increases after a quiet week raised lead cost in 66% of cases; wait a few quiet days before raising; allow late conversions several days before judging | Creator account data; method and sample not given | Consistent with Meta's "changes restart learning", but no method |

**Spread.** Three days (Radack), 3 to 5 days (Coinis rolling), 5 days (Coinis no-kill), 7 days (Loomer, MHI), 7 to 10 days (Triple Whale), 7 to 14 days (Coinis). Meta gives no number of days.

Sources: F224–F227, F164, F62, F7; F228, F229; F230–F233.

### 3.9 Learning volume, structure and ad sets

The evidence amounts to agreement with Meta on the roughly-50-a-week figure (several authors restate Meta, so they are not independent), and disagreement on how many ad sets to run, which Meta answers only in direction (fewer).

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Loomer, 2023 (updated 2025-03-01) `[P]` | Budget high enough for at least 10 optimised actions a day (expected cost per action × 10) and up to 50 a week per ad set to exit learning; learning limited "often results in restricted delivery" | Quotes Meta, but the "10 a day" line is not on any Meta page read; unverified | The 50 a week matches Meta; the 10 a day is unverified (section 3.15) |
| Loomer, 2026-06-16 `[P]` | About 50 optimised actions in a week "generally takes to exit the learning phase, though there are exceptions"; under 50 results are less predictable; one campaign consolidating budget into one primary goal; secondary-goal campaigns "almost always a waste" unless the primary goal has enough volume; testing in separate campaigns wastes budget and causes overlap; a 10 a day budget across 10 campaigns hurts | Practitioner opinion | Agrees with Meta's consolidation direction (2.6) |
| Coinis, 2026-03-16 `[P]` | Daily budget of at least 5 × target CPA per ad set, below which the ad set stays in "learning limbo" | Vendor; low confidence | Meta's own arithmetic is about 7.1 × (2.5); 5 × is also Meta's minimum for a cost per result goal strategy |
| LeadEnforce, 2026-03-10 `[P]` | Under 30 to 50 conversions per week per ad set limits the model; use landing page views or add to cart early, initiate checkout while scaling, purchase once volume is sufficient; limit testing to 2 to 4 ad sets, six to eight simultaneous ad sets split learning | Vendor; no source; low confidence | The event ladder is the optimisation-event trade-off in 2.6 |
| Digital Applied, 2026 `[P]` | Check (a) conversions per ad set per week, under 50 means likely signal problem; (c) creative running over 4 weeks with frequency 3 or more means fatigue; (d) more than 5 to 6 ad sets for one audience means fragmentation; consolidate to 1 to 2 campaigns with 3 to 4 ad sets (Meta's CPA-recovery advice per the author; unconfirmed) | Vendor; low confidence | The 1 to 2 campaigns claim is attributed to Meta without a page |
| Common Thread, 2026-08-17 `[P]` | Consolidate prospecting and retargeting into one Advantage+ shopping campaign; plan 3 to 5 creator ad variants per campaign | Vendor | Meta's consolidation direction |
| Madgicx, 2026-11-03 `[P]` | Duplicated copies of a best ad can target overlapping audiences so reach does not grow; avoid overlaps of 20 to 30% or more (author's cut-off) | Vendor | Meta publishes no overlap threshold ([01-system-model](01-system-model.md), section 2.10) |
| Ben Radack, 2026-07-28 `[P]` | 30 ad sets in one ABO (ad-set-level budget); author calls it exhausting and does not recommend it; ABO test set-up: one ad set per angle, 2 to 4 ads each, budget 3 to 4 × target CPA per ad set | Practitioner post | Against Meta's fewer ad sets |
| Account data (creator), n/d `[P]` | 8 of 38 ad sets were learning limited in one account; ad sets spending 0.5 to 2.5 × cost per lead a day generated 4 to 18 leads a week | Account data shown on screen | Consistent with the 7.1 × arithmetic of 2.5: a daily budget of 0.5 to 2.5 × cost per lead buys about 3.5 to 17.5 results a week `[I]` |
| Forum thread, 2022 `[P]` | Top-of-funnel view-content campaigns cut sales from about 5 a day to under 3; turning them off and running purchase campaigns brought about 10 a day | Single anecdote; low confidence | Anecdote about optimisation event quality |

**Spread.** Budget per ad set per day: 5 × CPA (Coinis, Radack at 3 to 4 ×), 7.1 × (Meta arithmetic), 7 to 10 × (creator in section 4.1). Ad sets in a test: 2 to 4 (LeadEnforce; Radack 2 to 4 ads each), 1 to 2 campaigns with 3 to 4 ad sets (Digital Applied), 30 ad sets (Radack). Meta gives no recommended number of ad sets; it gives the formula weekly budget ÷ (cost per result × 50) (2.5) and says to combine.

Sources: F234, F235, F198, F236–F241, F84, F85; F242–F245; F246, F247.

### 3.10 Scaling steps, edit frequency, kill and scale rules

The evidence amounts to a wide spread of step sizes (10% to 30%) and spacings (24 hours to five days), with no controlled test and no Meta figure; some authors state mechanisms, none measured them.

| Who and when | Step, spacing or rule | Conditions | How it relates |
|---|---|---|---|
| Atria, 2026-07-29 `[P]` | Vertical: 10 to 20% budget increases, because large changes can be treated as significant edits; weekly before daily; do not change vertical and horizontal at once | Vendor; needs checking | Rests on Meta's "significant edits restart learning"; Meta gives no percentage |
| LeadEnforce, 2026-03-13 `[P]` | A 20 to 30% increase can raise CPA or CPM or lower conversion rate with no campaign change, as delivery moves to weaker segments and more competitive auctions (mechanism described, not measured); safer: raise 10 to 20%, wait 48 to 72 hours, confirm CPA and CPM are stable, repeat; ceiling signals: CPA rising faster than spend, frequency of 3 to 4 in a few days in an audience of several million, conversions flat while reach grows, falling CTR; example CPA 30 at 150 a day and 60 at 700 a day (single illustration) | Vendor; low confidence | The mechanism is the marginal-cost idea in 2.12 |
| TheOptimizer, 2026-04-30 `[P]` | Raise daily budget 15 to 30% at a time (automation uses 20 to 30%), no more than twice a week, after 3 stable days and with enough volume; budget changes need 2 to 3 days to stabilise; time changes at the start of the day in the account time zone (Meta-side claim not verified) | Vendor | |
| ATTN, 2026-02-05 `[P]` | 20 to 30% every 3 to 5 days; expand audiences and placements at the same time; tactics that work at 10,000 a month need rebuilding at 100,000 a month | Agency | |
| Coinis, 2026-03-16 `[P]` | 20 to 30% steps, then wait; scale conditions all required: CPA at or below target for 5 or more days, out of learning, CTR stable or rising, frequency below 2.0; to scale faster duplicate and raise the copy's budget; "any significant change restarts learning" is called practitioner belief | Vendor | |
| Ben Radack, 2024-02-09; 2026-06-05; 2026-07-28 `[P]` | 20% steps up or down tied to the last days' results; after 2 days of consistent CPA raise 20 to 30%; inside one ABO raise each winner 30% every 24 to 48 hours until CPA holds, to a ceiling per ad set of 300, 700 or 1,000 a day; reply (one client): scale down 20% Monday to Thursday and up 25 to 30% by weekend, net 5 to 10% a week | Practitioner posts; single client for the weekly pattern | |
| Madgicx, 2026-11-03 `[P]` | Example: a lead campaign at 100 a day made 10 leads at 10 CPA; at 500 a day it made 10 to 15 leads a day, CPA about 5 times higher; doubling the budget on a converting campaign produced almost no extra conversions | Vendor; illustrative | The marginal-cost point of 2.12 |
| Madgicx, 2026 `[P]` | Attributes to Meta's documentation a cap of 10 to 20% every 24 to 48 hours; no link | Vendor; unverified | No Meta page found says so (3.15) |
| Smart Marketer (agency, self-reported), 2024 `[P]` | Spend rose from 10,000 a month in January to 56,000 a month by November 2024, much in traffic campaigns; a sales campaign at 11 to 12 CPA and ROAS 7 combined several offers into one campaign before restructuring | Self-reported | One data point on growth by spend tier |
| TheOptimizer, 2026-04-30 `[P]` | Horizontal: clone a winning ad set; example rule: ad set return on investment (ROI) above 15% over the last 3 to 6 days and the last 1 to 2 days, clone twice, up to three times a week; scaling path ad set cloning, then campaign, then cross-account once spend passes about 50,000 a month; 50 to 200 a day is vertical, 500 to 2,000 a day horizontal then vertical per clone | Vendor; the "50 copies" overlap remark is unsourced | Against Meta's fragmentation direction (2.6) |
| Madgicx, 2026-11-03 `[P]` | Horizontal method: duplicate winners, change only targeting, widen lookalikes to 3 to 5% for scaling, exclude other funnel audiences | Vendor | |
| Atria, 2026-06-03 `[P]` | After a 1% lookalike shows rising CPM, falling CTR or creeping CPA, test 2 to 5% lookalikes in separate ad sets | Vendor | |
| Coinis, 2026-03-16 `[P]` | Kill rule: spent 3 × target CPA with zero purchases means pause, including during learning (target CPA 40, 120 spent); CPA at or below target for 3 or more days is a winner; 10 to 30% above is a grey zone, wait 3 days; 50% or more above after day 10 means kill; on day 10 pause the ad set, not the campaign, and test new creative or audience in a new ad set | Vendor | A stop rule where Meta publishes none |
| MHI, 2026-11-08 `[P]` | Decision matrix against break-even CPA: scale (under break-even two weeks running, frequency flat), keep, watch, replace (above break-even two weeks with enough purchases, or frequency rising while CTR falls), too early (live under seven days or too few purchases); reduce rather than pause; pause or rebuild only when learning limited persists for weeks or a structural error exists; budget moves once a week | Agency; panel and own accounts | Uses the break-even logic of [00-foundations](00-foundations.md), section 2.8 |
| Coinis, 2026-03-16 `[P]` | Edit during learning only for a confirmed tracking error, or when spend reaches 5 × target CPA with no conversions after about 500; CPA at 1.5 × target on day 3, or lower CTR on one ad, is normal variance (target CPA 40) | Vendor | |

**Spread, scaling step.** 10 to 20% (Atria; LeadEnforce every 48 to 72 hours; Madgicx attributed to Meta every 24 to 48 hours); 15 to 30% twice a week (TheOptimizer); 20 to 30% every 3 to 5 days (ATTN); 20 to 30% (Coinis); 20% (Radack, 2024); 30% every 24 to 48 hours (Radack, 2026). Creators add up to 20% every 3 to 5 days and 20% weekly (section 4.1).

**Spread, edit frequency.** Once a week (MHI; creators in 4.1), once a day (creator, 4.1), batch by planned periods. Meta's only statement: group changes.

**Spread, kill rule.** 3 × target CPA with no purchase (Coinis); 5 × target CPA with no conversions after about 500 (Coinis, for edits); 50% above target after day 10.

Sources: F248, F226, F235, F162, F249, F250, F218, F227, F219, F251–F258, F157, F259, F241, F260–F267, F222, F268, F269, F223, F270; F242, F271–F275.

### 3.11 Creative fatigue

| Who and when | What they found or do | Conditions | How it relates to 06 and 2.8 |
|---|---|---|---|
| Atria, 2026-06-03 `[P]` | Delivery labels: "Creative Limited" is cost per result above past ads but under 2 ×; "Creative Fatigue" is 2 × or more; Creative Limited can appear on new ads in the first 48 hours of ramp; labels show most reliably for single-creative ad sets or Advantage+ catalogue ads | Vendor | Meta's definition is documented in [06-creative](06-creative.md), section 2.8 (Meta says the measure applies to ad sets with one creative and not to Advantage+ catalogue ads); the "first 48 hours" and "catalogue ads" details differ from that page and are unverified |
| Atria, 2026-06-03 `[P]` | Early warnings (heuristics): CTR on a consistent 7-day drop; frequency above 2.5 to 3.0 for top-funnel; CPA trending up with no targeting change; ROAS plateau at stable budget; rising dismissal comments; falling thumbstop ratio comes earlier than CPA | Vendor; low confidence | The CTR-first signature of 2.8 |
| Atria, 2026-06-03 `[P]` | Five-step diagnosis: add the Delivery column and look for the labels; break ROAS, CPA and spend down to ad level; check frequency by placement for clustering in Feed with Stories and Reels under-served; rule out season, audience change, competitor spend, Meta changes; swap the suspected creative in the same ad set, and recovery within 3 to 5 days confirms fatigue | Vendor | A test for 2.8; the placement step is a mix-shift check (2.10) |
| Atria, 2026-06-03 `[P]` | Rotation cadence: direct-response every 1 to 2 weeks; brand awareness every 3 to 4 weeks; small retargeting pools faster; "no data"; pause the individual fatigued ad, not the ad set, because pausing the whole ad set "resets campaign learning" (needs checking) | Vendor | Meta's video advises not pausing fatigued ads; the learning claim is unverified |
| Coinis, 2026-03-16 `[P]` | Frequency above 3.0 and CTR down more than 30% from peak means fatigued, not broken; creative typically needs refreshing every 7 to 14 days | Vendor; low confidence | Cadence is the author's |
| Triple Whale, 2026-04-08 `[P]` | Tier 1 Watch: 10 to 15% decline in one or two metrics over 7 days and still above the 30-day baseline (prepare replacements); Tier 2 Refresh: 20 to 30% decline across two or more metrics over 7 days and below baseline (change 30 to 40% of elements if one component fails, full rebuild if several, reduce spend 50% during diagnosis); Tier 3 Replace: CTR down 40% or more, cost doubled, algorithm stopped spending (pause, relaunch with a new structural concept). Also: a previously strong ad losing more than 20% of its budget share inside a campaign with no manual change; "seen this ad 100 times" comments | Vendor; the 20% budget-share rule is low confidence | Graded response; no Meta basis |
| Madgicx, 2026-11-12 `[P]` | Creative exhaustion is the most common bottleneck; symptoms: CTR falling week on week with audience and budget steady, CPC and CPA rising, frequency climbing; other bottlenecks: audience reached too often, tracking that misses conversions, budgets changed too often or spread too thin | Vendor | The identity separates these (2.1) |
| Account tests (creator), n/d `[P]` | High frequency with falling CTR indicates fatigue; duplicating fatigued ads with 180-day engagement exclusions cut CPA by 10 and CPM by 50 in one account | Account data; no sample | |

**Spread.** Frequency 2.5 to 3.0 for top-funnel, 3.0 with a CTR drop of more than 30%, 3 to 4 with falling CTR (AI answer, 4.2). Decline tiers 10 to 15%, 20 to 30%, 40% or more. Rotation every 7 to 14 days (Coinis), every 1 to 2 weeks (Atria direct response).

Sources: F218, F92–F97, F220, F221, F276–F280; F281–F283.

### 3.12 Peak season: panels and timing playbooks

The evidence amounts to a consistent narrative (cost rises into Black Friday, spend is large on Cyber Monday and the week after, CPA is dearest in December) with panel levels that cannot be merged, and to timing playbooks that differ by weeks.

**Cost and return panels.**

| Who and when | What they report | Panel and base | Relation |
|---|---|---|---|
| Lebesgue, 2026-10-16 `[P]` | Black Friday week against September 2025 for a median brand: CPM +59%, conversion rate +48%, cost per purchase -20%, Meta-reported ROAS +19%; Black Friday day CPM +84% | Vendor; median brand; September base | The identity implies a CTR rise (2.11); cost fell although CPM rose |
| MHI, 2026 (Black Friday 28 November 2025) `[P]` | Median cost per purchase 48.77; median first-purchase ROAS 1.84; 26 of 27 brands recorded a purchase; interquartile range of cost per purchase 32.50 to 76.59; pooled 46.72. Cyber Monday (1 December): best median ROAS 2.05, median CPA 52.51, spend 2.7 × the October 2025 daily average | 27 DTC brands; panel-level, not a norm | Cost per purchase direction is the opposite of a rule that peak is always dearer |
| MHI, 2026 `[P]` | Daily spend index (October 2025 average day = 100): Black Friday pooled 194, Cyber Monday 266; every day from 2 to 7 December about twice October (lowest 196); median ROAS 1.43 to 1.54 on 2 to 5 December against 2.05 on Cyber Monday; highest CPA of the window 64.62 on 2 December. Weekly medians: Black Friday week (24 to 30 November) CPA 50.86, ROAS 1.65, spend index 146; Cyber Monday week CPA 50.07, ROAS 1.74, index 214; week of 15 to 21 December CPA 67.66; week of 3 November lowest CPA of the six weeks at 44.72 with spend 34% above October | 27 DTC brands | Seasonal CPA path |
| MHI, 35 fixed DTC brands, monthly medians `[P]` | Median Meta CPA: October 2025 53.09; November 57.99; December 66.24; January 2026 55.46; the December rise is the market and the log should say so | Panel | Different panel from the 27 brands above |
| MHI, Black Friday check rule `[P]` | CPA above the panel's 75th percentile (76.59) is dear for the brand; below the 25th percentile (32.50) a bigger 2026 budget may be justified | Panel comparison | A relative check |

**Direction of cost per result.** Lebesgue (median brand, Black Friday week 2025 against September 2025): -20%. MHI (35 brands, monthly medians): October 53.09 to November 57.99, +9%. MHI (27 brands): 44.72 in the week of 3 November to 50.86 in Black Friday week, +14%. Different panels and base months; the sources cannot be reconciled from what they publish `[I]`.

**Timing playbooks.**

| Who and when | What they recommend | Conditions | Relation to Meta |
|---|---|---|---|
| Social Media Today, 2026-08-02 (reporting Meta's holiday guidance) `[P]` | Black Friday is 27 November 2026; "start ads by mid-October to let Meta learn before the peak"; "lean in, not pull back" in the Black Friday to Cyber Monday window | Trade press relaying Meta | Meta's 21 October post asks for a month-long unchanged test starting in October |
| Darkroom, 2026-10-02 `[P]` | Build 8 to 6 weeks out (set up Q4 campaigns, first concepts, verify tracking; no restructures or bid-strategy changes after this); Load 3 to 1 weeks out (last new concepts; campaign set-up freezes about 10 days out); early access the week before Thanksgiving; Cyber 5 run with set-up untouched; launch Black Friday ads the week before Thanksgiving so they clear learning before the weekend; freeze order: offer first, then new concepts, then set-up; pre-peak tracking check: one test purchase per channel, deduplication, platform purchases against store orders | Agency that sells paid media; no data | Agrees with Meta's group-changes advice; dates are the author's |
| MHI, 2026-02-17 updated 2026-11-08 `[P]` | Have Black Friday creative live and through learning by the first week of November; hold the main uplift from Thanksgiving to Cyber Monday; plan 2 to 5 December as a tapering week with a planned step-down | Agency | |
| Lebesgue, 2026-10-16 `[P]` | Have offers, creative, landing pages and tracking ready by late October; use the pre-ramp weeks (lower CPM) to test prospecting; judge post-Cyber-Monday campaigns on actual acquisition cost because CPMs had not returned to normal by 3 December 2025 | Vendor | |
| Common Thread, 2026-08-17 `[P]` | Advantage+ shopping needs "6 to 8 weeks of learning" before Black Friday; mid-October launches enter with lower CPMs | Vendor; no source | Contradicts Meta's per-week unit (3.15) |
| Account examples (creator), n/d `[P]` | One brand launched Black Friday reminder ads 26 days before peak, prepare-your-basket ads 19 days out and sales 10 days out; another launched its first sale ad 4 days before peak | Shown on screen; no results | |
| Social posts (Adam Taylor, 2026-10-14; a creator-style staging post of 2026-10-14; Nick Theriot, 2024-10-25; Cody Plofker, 2025-09-13) `[P]` | Reuse winning ads with an offer banner, sticker or new first-frame hook; make seasonal versions in October, launch in early November at low spend; raise the account budget to 2 to 10 × normal at midnight on Black Friday and scale back during the day (opinion, no data); track CPMr (a CPM-related measure the source does not define) and net rolling reach before Black Friday and Cyber Monday (BFCM); run "sale is coming" ads before launch | Practitioner posts; no data | Meta's ceiling formula (2.5) bounds how much budget one structure can absorb |

**Spread, latest launch.** Late October (Lebesgue), first week of November (MHI, a staging post), week before Thanksgiving (Darkroom), 4 days before peak (one brand). **Spread, freeze.** About 10 days before (Darkroom, 17 November); 20 November (creator, 4.1); 3 to 7 days before (AI answer, 4.2).

Sources: F146, F284, F285, F234, F199–F202, F168, F286–F291, F203, F292–F294, F4, F295–F300; F301–F307; F308–F310.

### 3.13 Account restrictions and payment failures

| Who and when | What they found or do | Conditions | How it relates to 2.9 |
|---|---|---|---|
| MHI, 2026-02-17 updated 2026-10-29 `[P]` | Disabling causes: policy violations, failed or fraudulent payment method, suspicious activity flagged by fraud detection, identity verification not completed, Business Manager-level violations restricting all accounts under it, hacked account running violating content. First day: do not open a new ad account (Meta can detect duplicates); screenshot status and notices; identify which asset is restricted (personal ad account, Business Manager, Page or payment method), each with a different path. Payment-related disabling typically fixed in 1 to 3 days after fixing the payment method and clearing the balance; for policy disabling review disapproved ads from the last 30 to 60 days for a one-policy pattern; appealing before fixing the underlying issue wastes the appeal | Agency; own cases | Agrees with Meta's path; the 1 to 3 days is the author's |
| LeadEnforce, 2026-03-10 and 2026-04-28 `[P]` | Symptoms: repeated rejections even after edits, campaigns active but not delivering, billing or verification checks blocking activity, partial loss of access to assets. A restriction resets learning and raises cost on restart; unstable CPM in the first days after recovery (no data); find the root cause, check shared asset roles and recent changes, restart gradually | Vendor | |
| Leadsie, 2026-10-19 `[P]` | Business Support Home replaced the Account Quality page for restriction review (change date n/d); only admins can request manual review; documents within 180 days; most reviews finish in about 48 hours and a rejected review can be resubmitted without penalty; ads that ran before a restriction do not restart automatically; payment-related restrictions are handled by Meta's payments team by email, live chat or Support Inbox, often missed. Own sample (size not disclosed): policy violations 45%, payment issues 34%, compromised account 9%, inactive 7% (its text elsewhere gives 46% for one policy group; not reconciled) | Vendor with affiliate links | Agrees with Meta that Business Support Home is the path; the 180 days and the 48 hours are the author's |
| Graphed, 2025-12-21 `[P]` | First step for a disabled account is the Account Quality page, then Request Review; appeal window "usually 30 days"; triggers for holds: a login from a new country, a sudden large spend rise, many new campaigns in a short time; treats opening a new account after a ban as circumvention | Vendor | Contradicts Leadsie on the page; windows 30 or 180 days; Meta gives none |

**Spread.** Document or appeal window: 30 days (Graphed) against 180 days (Leadsie). Meta gives no window.

Sources: F113–F129.

### 3.14 Review routines

| Who and when | What they found or do | Conditions | Relation to 2.13 |
|---|---|---|---|
| MHI, 2026-02-17 updated 2026-11-08 `[P]` | 30-minute weekly review on a fixed day, last 7 days, fixed order: account snapshot (3 min), campaign read (5), creative read (10), audiences and exclusions (3), scaling decisions (4), next week's plan (5); decisions on live ads only in that session; the daily check looks for faults only (each campaign spending as planned, disapprovals, cost per purchase several times normal, which is "almost always" a tracking or checkout fault); monthly: creative angles, average ad lifespan, competitor ads, 30/60/90-day cohort value | Agency | A routine; no Meta standard |
| MHI `[P]` | Decision log with six columns: date, change, trigger data, expected outcome, review date, actual outcome; 90-day audit of tracking, structure, audiences, bidding, landing page and account health; weekly columns: spend, impressions, reach, frequency, link CTR, link CPC, CPM, landing page views, adds to cart, purchases, cost per purchase, purchase ROAS, and for video 3-second plays and ThruPlays | Agency | The identity needs exactly these columns |
| Loomer, 2026-02-09 `[P]` | Beginner checklist: one campaign with one ad set; avoid default changes; 10 to 20 a day has little effect; Conversions API and custom events can follow once ads run | Practitioner opinion | |
| Digital Applied, 2026 `[P]` | CPA recovery order: audit the Conversions API (signal loss above 20% degrades CPA), check deduplication, consolidate to 1 to 2 campaigns with 3 to 4 ad sets, use a campaign budget, wait 7 to 10 days | Vendor; low confidence | Follows 2.2 first, as 2.14 does |
| Account data (creator), n/d `[P]` | Check billing for failed payments and suspensions; audit accounts for learning ad sets and keep a "don't touch" list | Account examples | |

Sources: F198, F236, F153–F157, F269; F130, F311.

### 3.15 Claims attributed to Meta that no Meta page read confirms

These are practitioner statements that cite Meta. Each is a claim about Meta, not Meta's statement.

| Who and when | Claim | Check made | Status |
|---|---|---|---|
| Loomer, 2023 (updated 2025-03-01) | Meta says budget should support at least 10 optimised actions a day | Same as Meta's rule of thumb of a daily budget of about 10 times the cost of the optimised action `[M]` (see [00-foundations](00-foundations.md)) | Agrees with Meta |
| Madgicx, 2026 | Meta documentation caps budget increases at 10 to 20% every 24 to 48 hours | No link given; none found | Unverified |
| Triple Whale, 2026-04-08 | Meta's own data suggests a frequency above 2.5 triggers decline in cold campaigns | No source | Unverified |
| Digital Applied, 2026-03-08 | Meta rolled out an outcome-based delivery update in early March 2026 (CPM up 15 to 40%, week-one ROAS down 23%, unsourced) | No Meta changelog entry; the 3 March 2026 post that exists concerns click-through counting, not delivery | Unverified |
| Digital Applied, 2026-03-08 | Meta changed the default attribution window from 28-day click plus 1-day view to 7-day click plus 1-day view | See [10-measurement](10-measurement.md), section 2.2 for the documented options and the reported default | Not confirmed |
| TrackBee, 2026-03-16 | The 28-day click window was the default before Apple's tracking prompt | Not confirmed | Not confirmed |
| Atria, 2026-06-03 | Ads Manager shows "Creative Fatigue" at 2 × or more of past cost per result and "Creative Limited" under 2 × | The labels and the 2 × boundary appear in Meta's documentation read for [06-creative](06-creative.md) | Consistent with Meta; Atria's extra details unverified |
| Atria, 2026-06-03 | Pausing a whole ad set resets campaign learning; pausing single ads is safer | Not confirmed by a Meta page read | Unverified |
| Common Thread, 2026-08-17 | Advantage+ shopping needs 6 to 8 weeks of learning before Black Friday | Meta's unit is about 50 results a week | Unverified; contradicts Meta's unit |
| Darkroom, 2026-10-02 | Meta results: ad impressions +18% and price per ad +6% in Q4 2025; +14% and +12% in Q2 2026 | Global figures across all formats; not a holiday CPM; needs checking | Needs checking |

Sources: F284, F285, F93, F97, F197, F312, F220, F237, F261, F178, F294; section B of the topic file; F313.

## 4. Field hypotheses (untested)

Everything here is a hypothesis: a claim from a social post, a creator video without disclosed data, or an AI assistant's answer. None is advice. The "How to test it" column gives a way to check it in your own account without breaking the one-change-at-a-time rule of section 2.5.

### 4.1 Social posts and creator videos `[S]`

**Learning, waiting and restarts**

| Who and when | Claim | How to test it | Relation to Meta's statements |
|---|---|---|---|
| Creator video, n/d `[S]` | Learning lasts 24 to 48 hours after launch | Note when the Delivery column leaves "Learning" and how many results it had by then | Contradicts Meta: about 50 results in the week after the last significant edit, and a small ad set may not leave in 48 hours |
| Creator videos, n/d `[S]` | Budget scheduling raises spend "without resetting learning"; scheduled boosts avoid restarts; scheduled boosts expire automatically on 1 December | Schedule a boost on an ad set that is out of learning and watch for the warning that appears on edits | Meta says a significant change restarts learning and budget significance depends on size; no Meta page read answers for scheduled changes |
| Creator videos, n/d `[S]` | Manual budget increases over 20% reset peak-week learning; pausing an ad set for 7 days or more resets learning; adding a new ad set to an active campaign budget restarts campaign learning; adding new creative or changing objectives resets learning | Make one change at a time and check the Delivery column | Meta's own list of significant edits includes new creative, a pause of seven days or more and changes in budget of large size, and gives no 20% |
| Account posting under a "meta.ai" handle on Threads (not verified as Meta), n/d `[S]` | The 50-in-7-days figure is "official"; changes over 20% in audience, budget or creative trigger re-learning | The first is consistent with Meta's page; the second is unverified | The first matches Meta; the 20% is a rule of thumb |
| Creator videos, n/d `[S]` | Edit at most once a week; edit at most once a day; batch new creative in a weekly update; bulk-edit between midnight and 1 a.m. | Keep a decision log (3.14) and compare the weeks you edit with the weeks you do not | Meta says group changes; no cadence |
| Creator videos, n/d `[S]` | Match the report date range with the date of the last significant edit; audit accounts for learning ad sets and make a "don't touch" list | Use the Ads Manager date range from the edit date | Follows from the 2.5 inference |
| Creator video, n/d `[S]` | Wait 3 days before judging Black Friday results; two days of data is not enough (one social post, 2026-06-16) | Compare a 3-day with a 7-day verdict on past data | Shorter than the week that Meta's anchor implies |
| Forum thread, 2022 `[S]` | Meta gets the cheapest results first, then performance falls after a few days | Chart cost per result by day since launch | Consistent with the system spending first where results are cheapest (2.12); 2022, low confidence |

**Volume, structure and the optimisation event**

| Who and when | Claim | How to test it | Relation |
|---|---|---|---|
| Creator videos, n/d `[S]` | Learning limited occurs under 50 results; ad sets over 50 results a week never enter learning limited; ad sets in learning limited can run profitably; traffic needs 50 link clicks a week and sales 50 purchases a week; some ad sets exit with 20 to 40 results a week (the same source also says 50) | Record results per week against status for each ad set | Meta gives about 50 for the goal the ad set optimises; the link-click and purchase split is the creator's |
| Creator videos, n/d `[S]` | Combine 5 ad sets of 15 purchases each to reach 75; combine so total conversions reach 50 weekly; combine only when products, markets and economics match; keep separate ad sets for different margins or stock; five similar ad sets at 3,000 cause fragmentation | Merge two ad sets and compare weekly results and learning status | Meta advises combining similar ad sets; the margin and stock exception is the creator's |
| Creator videos, n/d `[S]` | Lead ad set at 20 a day exits learning only if lead cost is under 2.80; a budget of 7 to 10 × cost per lead (CPL); the "10 × CPL" rule with 72 a day at 10 and 180 at 25 | Check cost per lead against daily budget × 7 ÷ 50 (2.5) | The first figure is Meta's arithmetic (20 × 7 ÷ 50 = 2.80); the 72 and 180 correspond to 7.2 × the cost per lead, the same idea rounded |
| Creator videos, n/d `[S]` | Optimise for add to cart when purchases are sparse; test add to cart against purchase over one month; add-to-cart optimisation gave a CPA of 150 against 120 (single case, low confidence); landing page views do not signal purchase intent | Run the optimisation event test of 2.6 in a separate ad set | Meta recommends the fallback; creators disagree |
| Creator videos, n/d `[S]` | Optimising for leads gives higher volume but lower buyer quality; evaluate learning-limited lead ad sets by lead cost and quality | Compare lead quality, not only lead cost | Meta does not discuss quality in the pages read |
| Creator videos, n/d `[S]` | Broad lead audiences of at least 1,000,000; broaden with Advantage+ audience on small budgets; 1 or 2 ad sets at 50 to 100 a day, or at 30 to 50 a day, instead of many small ones | Compare audience sizes in your own account | Meta advises broad targeting and gives no size; the two budget ranges contradict each other |
| Creator video, n/d `[S]` | Ads Manager delivery plans often need 4 impressions within 48 hours; campaign stability helps Meta execute multi-impression plans | No test is evident | No Meta page read describes delivery plans in these terms |
| Creator video, n/d `[S]` | Meta charges lead campaigns on impressions, not leads; auction value combines bid, estimated action rate and quality | Compare spend per impression and per lead on a lead ad set | The second matches [01-system-model](01-system-model.md); no Meta page read states the billing basis for lead campaigns |

**Budget, scale and stop rules**

| Who and when | Claim | How to test it | Relation |
|---|---|---|---|
| Creator videos, n/d `[S]` | Raise budget by at most 20% every 3 to 5 days; 20% weekly in November | Raise by one step on one ad set; compare ratios in 2.1 | Meta gives no step size |
| Creator videos, n/d `[S]` | Do not raise budget when ROAS is 0.6 against a 3 target; do not raise budget to exit learning limited if the ad set is unprofitable; do not raise budget on expensive leads to chase "Active" | Compare marginal cost per result with break-even before each step (2.12) | Consistent with 2.12 |
| Creator videos, n/d `[S]` | Duplicate the ad set and raise the copy's budget so the original keeps its learning; duplicating is a safe way past the 20% rule; duplicated campaigns with the same ads compete and fragment data | Duplicate one ad set and compare overlap and cost with the original | Practitioners disagree (section 3.10); Meta's general view is that near-identical ad sets fragment delivery |
| Creator videos, n/d `[S]` | A minimum ad set spend of about 20% forces spend; minimum spend rules can block delivery until removed; unspent ad sets under a campaign budget (CBO) mean Meta favours top winners | Compare spend by ad set before and after setting a minimum | Meta says a minimum is a target the system tries to reach, not a guarantee; see [03-campaign-structure](03-campaign-structure.md) |
| Creator videos and social posts, n/d `[S]` | Ads Manager now refuses new or duplicated campaigns below a minimum budget (November 2026); Meta forces spend to new creatives above a budget threshold | Create a campaign at a low budget and note any message | Not found on any Meta page read |

**Thresholds for cost signals**

| Who and when | Claim | How to test it | Relation |
|---|---|---|---|
| Creator video, n/d `[S]` | CTR below 0.5% means fix creative and copy first; a high CPM is a concern only if CTR is above 1.5% and CPC is 10 to 15 | Compare to your own history, not to a threshold | No Meta threshold; the combination in the second claim is not explained |
| Creator videos, n/d `[S]` | CPM rises from auction competition, narrow audiences, low quality, seasonality; sudden CPM spikes signal more competitor entries; compare CPM with your own past data, not public benchmarks; CPM is a concern only if cost per lead stops being profitable; do not narrow audiences or disable placements to lower CPM; broad targeting with exclusions reduces CPM; doubling CPM from 10 to 20 halves reach at a fixed budget | The last is arithmetic: impressions = budget ÷ CPM × 1,000, so doubling CPM halves impressions at a fixed budget (reach also depends on frequency) `[I]` | The mechanism matches [01-system-model](01-system-model.md), section 2.13; no Meta numbers |
| Creator videos, n/d `[S]` | Weak ad hooks generate low algorithm signals and raise CPM; align creative with platform-native trends; overly aggressive landing page claims cause "high-CPM penalties"; negative engagement lowers Page quality score; ad quality ranking is available after 500 impressions | Compare CPM before and after a hook change | Meta says quality includes the post-click experience; no Meta page read gives a "Page quality score" or a 500-impression rule (the diagnostic page gives a 35-day window) |
| Creator videos, n/d `[S]` | Falling CTR over 3 days points to external events or holidays; reduce spend in high-CPM periods and scale when costs normalise; evaluate sudden cost spikes with at least 3 days of data | Log external events next to CTR | |
| Creator videos, n/d `[S]` | Troubleshoot one change at a time; check CPM against past data first, then frequency and placement; CPM is a diagnostic metric, not the scoreboard; high frequency with high CTR indicates audience overlap, not a CPM problem | Follow 2.14 | Matches the method here |
| Creator videos, n/d `[S]` | Fix creative fatigue by adding a distinctly different ad; limit creative testing to 2 to 5 creatives per ad set; mix 5 angles with 5 visual styles; avoid 5 to 6 creatives at 20 a day; fix broken landing pages or sold-out inventory immediately | Compare results with two and five creatives | Meta advises fewer ads with diverse assets; no number |

**Peak season**

| Who and when | Claim | How to test it | Relation |
|---|---|---|---|
| Creator videos, n/d `[S]` | Meta Black Friday CPMs cost 60% more than in October; US Black Friday conversion rates doubled the previous year; Meta recommends locking holiday budgets in September; 42% of shoppers plan to buy before November (a different statistic from Meta's 42% on planned spending); vertical videos cost 48% more against 61% for other formats (wording unclear) | Compare with your own prior-year data | Lebesgue's panel gives +59% for the week against September (3.5); the Meta link for the budget claim was not found |
| Creator videos, n/d `[S]` | Freeze Meta campaigns, creative and attribution from 20 November; leave conversion and attribution settings unchanged during peak week; new ads in late November reset learning in peak week; postpone site theme rebuilds and new app installs to December; exclude recent buyers from website retargeting pools | Plan a change freeze and record what you avoided | Meta gives no freeze date; the freeze logic matches "group changes" |

**Not delivering or not spending**

The reference is the fixed order of checks in 2.3 (status, dates, account, errors, then settings).

| Who and when | Claim | How to test it | Relation |
|---|---|---|---|
| Video "Facebook Ads Not Spending? 5 Reasons", December 2026 or earlier | A cost cap or bid cap set too low stops spending; raising a tight cap or switching back to the default highest-volume setting restores it | Raise the cap in one grouped edit and compare spend over a full day | Agrees with 2.3: a bid cap or cost goal may need to rise; the "default settings" advice has no Meta page |
| Same video | Broadening to a broad audience fixes non-spending; spreading a small budget over many ads stops effective spending; failed payment, reached account spending limit or an untrusted new account cause zero spend | Check payment and limit first (no test needed), then merge ad sets | Payment and limit agree with Gate 2 in 2.3; budget spreading and "untrusted new account" have no Meta page |
| Same video | Ads do not spend while the Delivery column shows in review or rejected | Read the Delivery column | Agrees with Gate 1 in 2.3 |
| Video "How to fix the Facebook Ads not delivering problem (step by step 2026)" | Delivery column shows the exact status; unpaid balances or declined payment methods halt delivery; ads in review are delayed until approved | Read the Delivery column; check Billing and payments | Agrees with 2.3 and 2.9 (status table, payment failure) |
| Same video | Adding locations, age ranges, interests or behaviours restores delivery; very low daily budgets or aggressive manual bids keep ads out of auctions; a small budget rise or automatic bidding restores it quickly | One change at a time, holding creative fixed, for a few days | Partly supported: Meta's targeting fixes and "bid may need to rise" are in 2.3; "aggressive manual bid" and "small budget rise restores delivery" have no Meta page |
| Same video | Repeated edits to targeting, budget or creative reset the learning phase and slow delivery; leaving the campaign alone for several hours fixes learning-phase delays | Log edits; compare delivery after a no-edit period | Agrees with the learning rule (significant edit restarts learning); "several hours" is not a Meta number |
| Same video | A broken Meta Pixel or missing conversion event setup confuses optimisation and cuts delivery; verify firing in Events Manager | Events Manager test events | Partly agrees; the measurement checks in 2.2 apply |
| Video "How to Fix Zero Impressions or No Delivery" | Advertisers with zero impressions, no delivery or under-delivery can submit Meta's support form with the ad account and issue | Submit the form; record the answer time | The form is described by the video only; the Meta page was not read |
| Video "How to Use Click to WhatsApp Ads" | Published click-to-WhatsApp campaigns need enough balance in the Meta Ads wallet | Check the wallet balance | Partly agrees with the payment rules in 2.9 |
| Video "How to connect app to Meta ad account in 2026" | A small test campaign after linking app assets prevents delivery errors | Run a small test after linking | No Meta page |
| Video "Meta Ads Aggregated Event Measurement" | Optimising for an event that is not prioritised can stop delivery to iOS 14.5+ users who opted out of tracking; frequent changes to event priority hurt delivery | Compare delivery by operating system before and after | First claim is not covered elsewhere in this module; second partly agrees with Meta's priority guidance (see module 02) |

**Account restrictions, email and policy rejections**

| Who and when | Claim | How to test it | Relation |
|---|---|---|---|
| Video "Click-to-WhatsApp Ads Tutorial: The Ultimate Agency Lead Gen Strategy" `[S]` | If the WhatsApp Business account is not connected to the Facebook Page, ads show an error saying the account is not connected | Connect the accounts, then re-open the ad | Partly supported; no Meta page read confirms the exact message |
| Video "Meta's Special Ad Category? What Insurance Agents Need to Know" `[S]` | Non-compliance with Special Ad Category rules risks a ban at ad account and advertiser level, including IP level; trying to bypass the requirements risks permanent suspension | Not testable without risking the account | No Meta page read says "IP level"; Meta's pages say only that accounts can be restricted or disabled |
| Video "Meta Insurance Special Ad Category" `[S]` | Running non-compliant ads risks a permanent ban at identity and IP-address level | Same | Partly supported (permanent disabling is documented, the IP detail is not) |
| Video "How to Fix Zero Impressions or No Delivery in Your Meta Ads" `[S]` | Completing Meta's troubleshooting support form connects advertisers directly with support staff about delivery problems | Submit the form and record the reply | The help pages read do not describe this form |
| Video "HOW TO FIX THE FACEBOOK ADS NOT DELIVERING PROBLEM" `[S]` | Ads recently rejected, limited or flagged see significantly reduced delivery | Compare delivery on a new ad after one was rejected | Partly supported; no Meta page read gives a delivery penalty |
| Video "Meta Ads Special Ad Categories" `[S]` | Not declaring a Special Ad Category when copy, creative or landing page cover regulated topics causes rejection | Declare the category and republish | Agrees with Meta's category requirements (module 13) |
| Video "Meta's Special Ad Category? What Insurance Agents Need to Know" `[S]` | Zip code fields in lead forms under a Special Ad Category cause rejection | Remove the field and resubmit | No Meta page read; related restrictions in module 13 |

**What the creator claims share.** The same numbers (20%, 50, 3 days, 1,000,000) recur across videos that do not cite data, which makes them familiar, not verified `[I]`.

Sources: F314–F316, F246, F317–F323, F230, F231, F324–F328, F232, F247, F329–F331, F212, F332–F380, F214, F215, F381–F383, F216, F384–F399, F233, F311, F400–F412, F438, F439, F443, F444, F476, F486, F487, F578–F599 (those tagged S); F243, F275, F303, F413–F416; section B of the topic file (U17–U24, U27).

### 4.2 AI-assistant answers `[A]`

These are answers from Meta's AI business assistant, collected for this knowledge base; they carry no date and no cited Meta page, so they are not Meta documentation.

| Who and when | Claim | How to test it | Relation |
|---|---|---|---|
| Meta AI business assistant, n/d `[A]` | A five-step "checklist" for an ad set that is not spending: (1) can it deliver (On, not Scheduled, In Draft or Completed; approved; the account can spend); (2) budget and bid (budget too low to exit learning, about 50 a week per ad set; bid or cost cap too low; with a campaign budget one ad set may take all spend); (3) audience too small, narrow or overlapping; (4) no active ad or all disapproved; placements off with one placement; (5) each significant edit restarts learning; learning limited means not enough results | Compare to the order in 2.3 | The content follows Meta pages on the individual points; the packaged "checklist" is not on any Meta page read |
| Meta AI business assistant, n/d `[A]` | Quick-fix order: confirm On, Approved and the account can spend; check end date and schedule; make sure the budget supports about 50 results a week; broaden the audience slightly; keep Advantage+ placements on and keep one active ad; avoid frequent edits | Same | |
| Meta AI business assistant, n/d `[A]` | CPM rises from more competition for the same audience (seasonal peaks, more advertisers, narrow targeting, overlapping ad sets), a small audience, rising frequency, learning limited, low relevance or engagement, creative fatigue, limited placements, a bid or cost cap set too high or low, a very competitive optimisation event, a budget increase without a broader audience, edits restarting learning. Diagnostic steps: check whether CPM rose across all ad sets or one; check audience size and frequency; frequency above 3 to 4 with falling CTR means fatigue; restricting both Advantage+ placements and Advantage+ audience raises CPM | Check each in your own account one at a time | The list matches Meta's statements on learning, fragmentation and fatigue; the frequency number and the last claim are not on any Meta page read |
| Meta AI business assistant, n/d `[A]` | Wait at least 3 to 7 days after a launch or major edit; do not judge on day 1 or 2; results unstable until about 50 per week; edits restart learning; do not make small edits daily; do not pause and restart | Test windows of 3 and 7 days on past data | The 7-day end matches the inference in 2.5; no Meta page gives 3 days |
| Meta AI business assistant, n/d `[A]` | Peak season: prepare 3 to 4 weeks ahead and get ads approved early; check payment method, daily spend limit and account status; have 2 to 3 creative variations ready; avoid major edits 3 to 7 days before and during peak; raise budget in 20 to 30% steps; keep Advantage+ on; judge over 3 to 7 day windows; scale down gradually after peak; "the same principles used every year" | Compare with 3.12 | Shorter lead time than Meta's own reported mid-October start; the 20 to 30% step is unverified |
| Meta AI business assistant, n/d `[A]` | A cost cap below what the auction currently needs limits spend; options: raise the cap 20 to 30%, switch to highest volume, broaden the audience; compare the cap with 7 to 14 day cost per result; wait 3 to 7 days after any change | Raise the cap by one step and compare spend and cost per result | Consistent with Meta's statement that the amount may need to rise; the percentages are unverified |
| Meta AI business assistant, n/d `[A]` | "Preparing" means the ad passed review and is being matched to a bid and audience; after at least 1 impression it enters learning or becomes active | Watch status after a launch | Cited to a Help Centre article, not read directly |
| Meta AI business assistant, n/d `[A]` | Learning limited means the ad set is unlikely to get about 50 optimisation events in the week after its last significant edit; low bids or cost controls can cause it; a tooltip on hover shows when; it is not a penalty and the ad set returns to Active once enough events arrive | Hover over the status; check events per week | Agrees with the "about 50 results" rule (2.6); the tooltip and "not a penalty" are unverified |
| Meta AI business assistant, n/d `[A]` | A real decline would show clicks, views and conversions falling together | Check all three in the same week | Meta AI's own heuristic; no Help Centre source |

Sources: F417–F422, F90, F572–F577; section B of the topic file (U1–U4).

## 5. What is not known

### 5.1 What Meta does not publish

No Meta page found for this knowledge base gives any of the following. Each is a number or a method a diagnosis would like to have.

- A frequency ceiling, a CPM or CTR alarm level, a conversion-rate floor, or an acceptable gap between Ads Manager and store orders.
- A number of days to wait after a launch or an edit before judging, or a statement of how long learning lasts in days (only "about 50 results in the week after the last significant edit").
- A scaling step size, a stop rule, or a statement of what the system does at higher spend; what breaks at each spend tier (one practitioner anecdote and one practitioner path only); which of vertical and horizontal scaling is better (no controlled test).
- A definition of "learning limited" beyond result volume (Meta's trigger is the expectation of fewer than about 50 results in the week after the last significant edit, see [01-system-model](01-system-model.md)).
- What drives an individual advertiser's CPM up beyond the auction logic in [01-system-model](01-system-model.md); a seasonal CPM series with a stated sample and monthly values (the practitioner series are in 3.5); Meta's own benchmark for cost per result.
- Whether a scheduled budget change counts as a change under the learning rule; whether duplicating an ad set restarts learning; whether pausing an ad set for under seven days restarts learning (Meta lists only pauses of seven days or longer as significant).
- A recommended number of ads per ad set (the hard limit is 50; Meta's guidance is "fewer, diverse" and one ad can hold up to ten creative assets); a recommended audience size for diagnosis (one Meta page suggests at least 1 million people for tailored campaigns).
- Which time the Meta-set daily spending limit resets (12:00 or 00:00 in the account time zone).
- A method to tell tracking loss from a real decline (only practitioner reconciliation methods; the worked examples there are hypothetical); a launch checklist with thresholds (only a practitioner's qualitative checklist); the meaning of "Resolve error No. 2859002", which the "Update required" page links.
- The footnote and guide behind the claim that under 20% of spend in learning could cut cost per purchase by up to 68%; the Meta page called "Performance 5" was not found by title; Meta's peak-season Help Centre guidance was not located (only Meta news posts).
- An appeal or document window for a disabled account.
- The method, sample and period behind Meta's "about 28% more expensive per purchase under about 50 conversions a week", and behind the 17.8% Conversions API claim.
- How Ads Manager labels in-process and with-issues states on screen, how long post-processing normally takes, and which errors appear in `issues_info`: the pages read describe API fields only.
- Fix steps for each Ads Manager troubleshooting topic (stuck in publishing, editing issues 1860014, preview, rendering, and the error codes listed in 2.15): only the topic names were read.
- The circumstances in which Meta permanently disables an account before six months, and the effective date of the six-month reinstatement rule.
- Effective dates for the Advantage+ duplication behaviour and the 30-day error-report expiry.
- Whether the learning-limited tooltip and "Preparing" definition given by Meta AI match the live Ads Manager (cited only through an AI answer).
- Whether the `[S]` claims that a Special Ad Category ban reaches IP level, or that ads lose delivery after a rejection, are true: no Meta page read says so.

Sources: T11 gaps G1–G19 and the Meta statements cited in sections 2 and 3.

### 5.2 Unresolved conflicts that matter to a learner

Each item shows the disagreeing sides and what separates them. None is resolved by a Meta page.

| Topic | Sides | Status |
|---|---|---|
| How long to wait | Meta: learning is about 50 results in 7 days after the last significant edit; practitioners 3 to 14 days (3.8); creators "24 to 48 hours" and "3 days" (4.1); AI answer 3 to 7 days | Meta gives no days; the inference in 2.5 (one full week after the edit) is ours |
| Frequency level | 2.0 to 4 across authors and windows (3.7) | No Meta number; windows differ |
| CPM change that signals a problem | 15%, 18%, 20%, 50 to 100% (3.4) | No Meta number |
| Budget step for scaling | 10% to 30%, every 24 hours to 5 days (3.10) | No Meta step; one "Meta documentation" attribution has no link |
| Duplicating ad sets to scale | Duplicate and raise the copy (Coinis and a creator), clones start their own learning and rarely compete (TheOptimizer), duplicates fragment data (creator); Meta says near-identical ad sets fragment delivery | Practitioner positions only, no data |
| Number of ad sets | 1 to 2 (creators), 2 to 4 (LeadEnforce), 30 in one ABO (Radack, not recommended) | Meta: fewer ad sets, each with enough conversions |
| Minimum spend on an ad set | Forces spend (creators, one practitioner), blocks delivery (creator) | Meta: a minimum is a target the system tries to reach, not a guarantee |
| Zero-conversion fallback event | Meta: choose a more common event; creators and practitioners: quality falls | Test; one creator suggests a month |
| Learning limited: warning or penalty | Creators: a volume warning that can run profitably; one practitioner quoting Meta: "often results in restricted delivery" | The status is not a penalty by Meta's wording on the Delivery column `[I]`; the quote is not on a Meta page read |
| Cost per result direction at peak | Lebesgue: -20% in Black Friday week; MHI: +9% October to November, +14% from early November | Different panels, different base months |
| Size of the Black Friday CPM rise | +59% (Lebesgue, week, against September) to +84% (day); 60% (creator, against October); November index 130 to 165 (Stackmatix, against annual average) | Base months differ; not comparable |
| Peak freeze and launch dates | See 3.12: from about 17 November to 27 November; late October to 4 days before | Meta gives only the month-long unchanged test starting in October |
| Account Quality page versus Business Support Home | Meta's path is Business Support Home; Account Quality still named in Meta's help pages and by practitioners; one vendor says it was replaced | Both live; change date not stated |
| Appeal or document window | 30 days (Graphed) against 180 days (Leadsie) | Meta gives none |
| Dating of purchases in Ads Manager | A vendor: by impression day; Meta's documented default for off-Meta conversions: by conversion date | Follow Meta's documented default; check your own report's setting |
| Dynamic creative availability | Meta: since June 2024 may be unavailable for new Sales and App promotion ad sets, flexible ad format is the replacement; older Help text still recommends it | The older text is out of date |
| Default attribution setting | Meta's definition of the Results metric gives 7-day click, 1-day view and 1-day engagement `[M]`; several authors give other defaults | See [10-measurement](10-measurement.md), section 2.2; this module does not rely on any |
| Whether the opportunity score reflects performance | Meta says its recommendations are "experimentally proven" and near real time and also says a high score does not reflect or guarantee performance | Take the second statement as the limit on reading it (see [01-system-model](01-system-model.md), section 2.12) |

Sources: T11 conflicts C1–C35, summarised in the table above.

### 5.3 Items waiting for verification

- Whether "Creative Limited" appearing on new ads in the first 48 hours, and the "single-creative or Advantage+ catalogue" detail attributed to one vendor, match Meta's behaviour (Meta's page says the measure applies to ad sets with one creative and not to Advantage+ catalogue ads).
- The Meta holiday guidance reported by trade press ("start ads by mid-October"): the original page was not read.
- The all-versions date of the v27.0 default reach expansion (about 90 days after 4 November 2026, date to be confirmed in the changelog).
- The start date of on-device measurement (12 November 2026 is from trade press).
- Whether the 3 March 2026 counting change is in your account yet (rollout varied by account).
- No Ads Manager screens were observed for this module: the statuses, the Business Support Home restriction flow and the Delivery-column labels quoted here come from Meta's pages and from screens recorded in earlier modules.

Sources: T11 conflicts C4, C17 and U9, and gap G13; the rulings for the 3 March 2026 and on-device dates.

## 6. Check yourself

**Q1. A shop's ad set shows CPM 15.00, link CTR 1.5% and a conversion rate of 3.0% (results ÷ link clicks). What is the cost per result? If the average order value is 90.00, what is the ROAS?**
Cost per result = 15 ÷ (1,000 × 0.015 × 0.030) = 15 ÷ 0.45 = 33.33. ROAS = AOV ÷ cost per result = 90 ÷ 33.33 = 2.70 (or 90 × 0.45 ÷ 15 = 2.70).

**Q2. Cost per result rose by 25% from last week. CPM and AOV are unchanged and CTR is unchanged. Which term moved, and by how much?**
The conversion rate fell. Cost per result is proportional to 1 ÷ conversion rate; if cost is 1.25 times higher, the conversion rate must be 1 ÷ 1.25 = 0.80 of its earlier value, a fall of 20%. In the mug-shop example, 2.5% to 2.0% gives 20.00 to 25.00. Before acting, check measurement (2.2): the same signature appears if one purchase in five stopped being recorded.

**Q3. Ads Manager shows purchases down by a fifth but the shop's orders from Meta-tagged visits are flat. What do you check first and what do you leave alone?**
Check measurement: deduplication and missing events (see [02-signals](02-signals.md)), dated reporting changes, late events, the attribution setting. Leave the ads, budget and audience alone: changing them while the count may be wrong costs money and can restart learning.

**Q4. CPM rose 30% and CTR rose 30% in the same week. Did cost per result get worse?**
No, if the conversion rate held steady. By the identity, cost per result = CPM ÷ (1,000 × CTR × conversion rate); the two 30% moves cancel (1.30 ÷ 1.30 = 1.00). A CPM alarm alone would fire on a week that did no harm.

**Q5. An ad set costs 30 per result and has a daily budget of 100. Can it leave the learning phase by Meta's rule? What are the options?**
It needs about 50 × 30 = 1,500 a week, or 214 a day (7.14 × 30). At 100 a day it buys about 100 × 7 ÷ 30 = 23 results a week, under half. Options: raise the budget to about 214 a day, optimise for a more frequent event (accepting the quality risk in 2.6), or merge it with similar ad sets. Meta's separate rule of at least 5 × the goal per day applies to a cost per result goal strategy and is a different test.

**Q6. A practitioner says "frequency above 3 means fatigue". How do you treat this?**
As a rule of thumb, not Meta's. Meta gives no frequency threshold. Check the window (a daily figure is not comparable with a 7-day one, 2.8), the campaign type, and whether CTR (the term fatigue acts on) has fallen with CPM and conversion rate steady; confirm with a swap test, not with the number alone.

**Q7. Why does Meta's learning rule suggest at least a week before judging an edit, and what does Meta not say?**
Learning is about 50 results in the week after the last significant edit, and performance is less stable until then; counts are noisy (one purchase is 4% at 25 a week); weekdays differ; conversions arrive after the click. Meta does not say how many days to wait; the week is our inference.

**Q8. A placement shows the highest cost per result and you want to switch it off. Why is that a trap?**
The system spends where it expects the next result to be cheapest, so the average of a placement need not equal its marginal cost, and a blended CPM can rise from a mix shift alone (11.43 from 10.00 in 2.10). Judge at the level where the budget is set (campaign with a campaign budget, otherwise ad set) over a full week.

**Q9. You raised the budget from 500 to 900 a week and purchases went from 25 to 38. Break-even cost per acquisition is 24. Was the increase worth it?**
Average cost = 900 ÷ 38 = 23.68, under 24. Marginal cost of the extra 400 = 400 ÷ 13 = 30.77, above 24, so the extra spend lost money even though the blended figure looks acceptable. Whether to keep it depends on other value (repeat purchases), not on the average.

**Q10. A campaign shows "On" but spends nothing. In what order do you look?**
Status at ad set and ad level (the campaign hides errors); schedule and dates; account (spending limit, payment, restriction); errors such as "Update required" and the Page ad limit; the zero-conversion warning; bid, budget and audience; platform changes (2.3). Steps one to four change nothing in delivery.

**Q11. An ad you just created through the API shows the status `IN_PROCESS`. Is it rejected, and what should you do?**
No. `IN_PROCESS` means the request was received and post-processing is still running. Wait and re-read the status before changing anything. If it becomes `WITH_ISSUES`, read `issues_info` first.

**Q12. After processing finishes, what must you activate for an API-created ad to start delivering?**
Both the ad (post `status=ACTIVE` to the ad ID) and its parent ad set (`status=ACTIVE`). An ad set left paused keeps its active ads silent.

**Q13. Publishing fails with error 2061015. What is the likely cause?**
No destination was chosen. The available destinations depend on the conversion location, the ad format and the creative selections, and some setups (collection ads, message destinations) are not expected to show a destination field.

**Q14. An ad account has been ineligible for reinstatement for six months. What is the position now?**
It can no longer be reinstated, and the loss of unused prepaid services is a consequence. Meta may also disable an account permanently before the six months end, so finish any review step well before then.

**Q15. Why is duplicating an ad with Placements with Advantage+ on not an exact copy for testing?**
The duplicate also gets placements that became available after the original was created, so comparing the two mixes a placement change with whatever you meant to test.

**Q16. You need a full catalog error report for an upload from 45 days ago. Can you get it?**
No. Reports for sessions older than 30 days return `ERROR_REPORT_OUTDATED` and are not available, so download and store each report when you need it.

## 7. Connects to

- [00-foundations](00-foundations.md): the definitions and the mug-shop numbers used for the running example; the unit-economics method (break-even ROAS and cost per acquisition) that decides which move is a problem.
- [01-system-model](01-system-model.md): the auction and learning phase that explain why each term moves; the breakdown effect (2.10 here adds the mix-shift arithmetic); the CPM drivers.
- [02-signals](02-signals.md): the signal-health checklist that decides whether the results column can be trusted (step 2 of the method).
- [04-bidding-budget](04-bidding-budget.md): the cost controls and budget changes that step 7 adjusts; Meta's status-by-status fixes for cost-controlled delivery.
- [06-creative](06-creative.md): Meta's creative fatigue statuses and the testing feature; this module carries only the diagnostic order.
- [07-catalog-commerce](07-catalog-commerce.md): background for the catalog data feed troubleshooting in 2.15.
- [10-measurement](10-measurement.md): why Ads Manager differs from the store, the attribution windows, and the experiments that test a hypothesis from section 4 properly.
- [12-playbooks](12-playbooks.md): the playbooks use the method here to decide what to look at first, and use the practitioner tables of section 3 as ranges to be tested, not rules.
- [13-policy-privacy](13-policy-privacy.md): policy background for the health and wellness rejections in 2.17.

## 8. Changelog

What changed in this module after its first check, newest first. A statement the module no longer makes is listed with what replaced it, the date of the page reading that replaced it and its source (F numbers are resolved in `research/source-maps/11-diagnostics.json`).

### 2026-12-05: later platform pages

**Statements replaced**

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 2.9 | If an ad account is disabled for a policy violation and stays ineligible for reinstatement for six months, unused prepaid services may be forfeited where the law allows | After six months of ineligibility the account can no longer be reinstated at all, and Meta may disable an account permanently before the six months end; forfeiting unused prepaid services is a consequence, not the whole rule | F426, F427, F440–F442, F568–F570 |

**Added**

The platform's pages do not give an effective date for most of the items below; the "Date" column says so where that is the case.

| Date | What changed | Where it matters (section) | Tag |
|---|---|---|---|
| Not stated (as of December 2026) | A catalog error report older than 30 days is no longer available; requesting it returns the status `ERROR_REPORT_OUTDATED`. Download reports within that window. | 2.15 (new section: catalog feed troubleshooting) | `[M]` |
| Not stated (as of December 2026) | Duplicating an Advantage+ campaign keeps its Advantage+ settings turned on. | 2.13 Launch and review routines | `[M]` |
| Not stated (as of December 2026) | An ad account that stays ineligible for reinstatement for six months can no longer be reinstated; the earlier text said only that unused prepaid services may be lost. Meta may also disable an account permanently before the six months end. | 2.9 Account-level causes | `[M]` |
| Not stated (as of December 2026) | New troubleshooting pages are available for ads stuck in publishing, "destination" error 2061015, and health and wellness policy rejections. | 2.3, 2.17 | `[M]` |
| From API v4.0 (documented as current in December 2026) | Two object states, in-process and with issues, describe the time between sending a create or edit request and the ad being usable. | 2.3, 2.13 | `[M]` |


---

Sources: F423, F425, F427, F431, F446, F447, F570
