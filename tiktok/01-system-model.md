# 01 — How delivery works

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-18 (module consistency sweep, see the 15 changelog); earlier: 2026-12-18 (bid strategy names, Bid Cap, Catalog Sales note and bid-change figures, T-08); earlier: 2026-12-17 (auction inputs named by the glossary and bidding page; three answered items taken out of section 5; dynamic daily budget and pace setting added, T-06); earlier: 2026-12-05 (4 statements that said something was not known corrected from platform pages)

**Where this sits:** This module explains what happens between pressing "publish" and an ad reaching a viewer: the auction, budget spending, the learning phase and ad review. It builds on the account and campaign basics in module 00 and feeds the structure, bidding and diagnostic modules that follow.
**Read first:** [00 — Foundations](00-foundations.md)
**After this you can:**
- Explain in plain words how an ad gets into the auction and what you control there.
- Say what the learning phase is and how long to wait before judging results.
- Choose a budget size and change it without disturbing delivery.
- Follow the steps to fix a rejected ad.
- Spot where the platform's pages disagree and which reading is safer.

## 1. The idea in plain words

Imagine you open a small shop and want people walking past to come in. You cannot stand in the street and choose each visitor. Instead you tell TikTok what you want (for example, purchases on your website), how much you are willing to pay for one, and how much you can spend in a day. Then you hand over a creative and let the system work.

Every time someone opens the app, a slot for an ad appears and many advertisers want it. TikTok picks one ad for that slot. That contest is the auction. You never watch it happen; you only see its results afterwards.

At first the system knows nothing about who is likely to buy from you, so it tries different people. During this early stretch, results swing: some days are cheap, some are expensive. This is the learning phase. The most common beginner mistake is to panic during it, change the bid, change the budget, pause the ad, and so restart the system's learning. Waiting, and changing things in small steps, matters more than clever tweaking.

Your budget is the fence around all this. When it is used up, the ad stops for the day. How quickly it is used depends on settings you choose, and sudden big jumps can unsettle the system.

Before any of this starts, every ad has to pass a review. If it is rejected, you read the reason, fix it or accept a suggested repair, and send it again. Some advertisers skip the reading and apply fixes blindly; knowing what each tool does saves days.

There is also a second way to buy that skips the contest: you book delivery in advance. It is rarer and has its own rules.

Finally, be careful with the official pages. They explain the settings well but say very little about how the auction ranks ads, and in a few places they contradict each other. This module tells you where, so you know when to be cautious.

### Key terms used in this module

- [**auction**](14-glossary.md#auction): the contest that decides which ad appears in a slot. Many advertisers compete at the moment an ad opportunity appears, and the platform decides which ad is shown. [M]
- [**bid**](14-glossary.md#bid): the price you give the system. The amount you tell it you are willing to pay, either per result (for example a target cost per action) or implicitly by asking for the most results your budget can buy. [M]
- [**budget**](14-glossary.md#budget): your spending fence. The maximum the platform may spend on a campaign or ad group; delivery pauses automatically when an ad group reaches it. [M]
- [**delivery**](14-glossary.md#delivery): your ad actually being shown. The process of showing an ad to viewers in the auction. [I]
- [**pacing**](14-glossary.md#pacing): how spending is spread. How the system spreads the budget across the day or the campaign. [I]
- [**learning phase**](14-glossary.md#learning-phase): the early, bumpy stretch. The first part of an ad group's delivery, while the system is still working out which people are likely to take your chosen action; cost per action varies and ROAS is not yet accurate. [I] [M]
- [**reservation**](14-glossary.md#reservation): booking instead of bidding. A buy that books a defined delivery in advance; money is set aside rather than bid per auction, and ads can be sequenced. [I]
- [**ad review**](14-glossary.md#ad-review): the check before an ad can serve. An ad under review cannot be activated, and creatives must pass it before they count toward a booking. [I] [M]
- [**impression**](14-glossary.md#impression): one showing. One display of your ad to one viewer. [I]
- [**frequency**](14-glossary.md#frequency): how often one person sees your ad. The number of times the same person is shown it; on reservation campaigns the frequency setting, flight duration and ad review status together determine each ad's impressions. [M] [I]
- [**CPA**](14-glossary.md#cpa): cost per action. The amount you pay per desired action such as a purchase. [M]

## 2. Mechanics

### 2.1 How the TikTok auction works

#### Two ways to buy: auction and reservation
TikTok sells advertising in two buying types, called Auction and Reservation. [M] In an [**auction**](14-glossary.md#auction), many advertisers compete at the moment an ad opportunity appears, and the platform decides which ad is shown. In a [**reservation**](14-glossary.md#reservation), the advertiser books delivery in advance instead of competing moment by moment; this is covered in 2.7. [I] Most of what follows in this module is about the auction buying type, because most day-to-day settings (bid, budget, learning) belong to it.

#### What you give the auction
The pages describe four inputs that you control and that shape what happens in the auction. [I]

1. **A [**bid**](14-glossary.md#bid)** is the amount you tell the system you are willing to pay, either per result (for example, a target cost per action) or implicitly by asking for the most results your budget can buy. Section 2.2 lists the bid strategies. [M]
2. **A [**budget**](14-glossary.md#budget)** is the money you allow the system to spend; it is described in 2.4. [M]
3. **Targeting and creative** decide which people and which ads are eligible. [I]
4. **An optimization goal** (for example Conversion) tells the system which user action to look for. [M]

#### What decides the outcome
The platform's help pages say that actual results depend on real-time auction dynamics, campaign settings and user behaviour, and not on the estimate shown in the planning tool (the estimate is called Estimated Delivery Results, "EDR", and is explained in 2.2). [M] Two other pages name the inputs: the Ads Manager glossary says the system evaluates an auction ad on its bid, its quality and the context of the user's view, compares all available auction ads, shows those it finds likely to succeed and does not show non-competitive ones, and the bidding methods page says the auction ranks ads on bid price and the relevance an ad might have to people. [M] No platform page found states how these inputs are combined into a ranking, what quality is made of, or what price the winner pays. The plain-language walk-through below therefore uses only the parts the pages do name, and it should be read as an outline, not as the scoring formula. [I] Auction theory that fills the gap, kept apart and labelled as theory, is on [the auction and pacing page](maths/auction-pacing.md). [I]

#### A walk-through of one campaign's auction life
Suppose a shop wants website purchases at about 20 USD each. [I]
1. The advertiser picks the Conversions objective and the Conversion optimization goal, and a bid strategy (see 2.2). [M]
2. Before launch, the platform can suggest a bid. The suggestion considers category, conversion objective, bidding method and targeting, and also the account's historical cost per thousand impressions (CPM) and cost per video view (CPV). [M] After the ad exists, its current delivery data is combined to suggest a new best bid. [M]
3. As the ad group runs, the system enters the ad into auctions and gradually learns who is likely to act. During this period results swing (2.6). [M]
4. Each day the budget caps spend (2.4), and the delivery type decides whether spend is spread out or front-loaded (2.4). [M]
5. Results on any day depend on competing advertisers and users, so the same settings can give different results on different days. [M]

#### What the pages recommend when auction delivery disappoints
- Give auction ads a full 7 days to reach 50 conversions before judging underperformance. [M]
- For underperforming ads, try raising the bid or switching to Maximum Results (see 2.2). [M]
- Combine active ad groups with similar targeting into one ad group. [M] The reason the pages give is not stated; a plausible reading is that ad groups with similar targeting compete against each other and split the learning data. [I]
- A higher daily budget may win auctions early but may not be sustainable. [M]
- Choosing Smart Performance (see 2.2) makes TikTok supply multiple creatives and bids for auction ads. [M]

#### Common mistakes
- Judging an ad group after one or two days, before 50 conversions have arrived. [M]
- Treating the planning estimate (EDR) as a promise. [M]

Sources: F12, F20, F21, F22, F23, F24, F61, F62, F84, F197, F414, F415, F416, F417

### 2.2 Bidding strategies in the auction

A **bid strategy** tells the auction what you want: the most results for the money you give it, or results at or below a cost you set. Module 04 has the full detail; this section defines each in one paragraph. [I]

#### Maximum Results
Maximum Results is a spend-based strategy that aims for the highest conversion volume within your budget. [M] It does not aim at your target cost per action ([**CPA**](14-glossary.md#cpa), the amount you pay per desired action such as a purchase), so CPA fluctuates to some degree. [M] Pages list it as supported for Traffic, Reach, Video Views, App Installs, Conversions, Lead Generation and Catalog Sales objectives; the page on copying a campaign (November 2025) lists catalog sales among "sunset" objectives in a sentence that also names app install and conversion, which other pages keep as current (the page does not define sunset), and the catalog ads page (October 2026) runs Catalog Ads under the Sales objective; no page read gives a sunset date, and the September 2026 strategies page lists Catalog Sales for Maximum Results only. [M] If you set or change Maximum Results part-way through a day, you may get a spending discount based on the effective delivery hours that remain. [M]

#### Target cost per result
Target cost per result aims for the CPA you enter, and the actual CPA can land slightly above or below it. [M] The pages also say it keeps the average cost per result at or below the amount you specify regardless of budget, and that daily cost may vary while the average stays near the bid. [M] These two statements are not identical (at or below versus near); no platform page found reconciles them, so treat "near the bid, with day-to-day variation" as the safe reading. [I] It can be billed as oCPM (optimized cost per thousand impressions), CPC (cost per click), CPM (cost per thousand impressions) or CPV (cost per view). [M] The pages list these supported objectives: App Installs, Community Interactions (Page Views), Conversions, Lead Generation, Reach, Traffic and Video Views. [M] Inside a Conversions campaign, it can be chosen only when the optimization goal is Conversion. [M] It is the default strategy for reach and video view campaigns. [M]

Worked example: with a target CPA of 20 USD, three days of actual CPA of 18, 22 and 21 USD average 20.33 USD, which is "near the bid" even though two days were above it. [I]

#### Cost cap and target bids on other objectives
For Traffic campaigns, Cost Cap is used by entering a target bid in the Bidding and Optimizations section of ad group setup. [M] For Web Conversion in search ads, only Target CPA is supported, entered at ad group setup. [M] With oCPM and Cost Cap, the pages say to set the bid at or above the three-day rolling average CPA for the same optimization event. [M] To use Maximum Delivery for Traffic campaigns, leave the bid price empty. [M] ("Maximum Delivery" is the glossary (November 2025) and developer name for the no-bid setting and "Maximum Results" is the name on the pages of August and September 2026, one Search page carrying both; no page says "renamed", so treating them as one setting is our reading.) [I]

#### Keyword bids in search ads
Under the Traffic objective, keyword-level bids are available, with reporting by match type. [M] Keyword bidding is based on cost cap bidding, and it appears only when the bidding module has a valid bid. [M] A keyword bid can be left blank to follow the ad group bid or set to a value. [M] Keyword bids and match types can be set at campaign creation or in the ad group. [M] If keyword bids are above the ad group bid, the reported ad group cost per click may exceed the ad group bid. [M]

#### Suggested bid
The suggested bid considers category, conversion objective, bidding method and targeting, plus the account's historical CPM and CPV. [M] After an ad is created, current delivery data is combined to suggest a new optimal bid. [M] It is calculated only after you pick the reach or video view objective. [M] It is at most 5 times your historical cost per result under similar targeting. [M]

#### Estimated Delivery Results (EDR)
Bid EDR predicts the cost for the current day (day T) for Target cost per result ad groups after a bid change. [M] Budget EDR predicts day T impressions and conversions for Maximum Results ad groups after a budget change. [M] EDR is currently visible for ad groups in delivery with mobile app install, Web Conversions or Lead Generation objectives. [M] Estimated daily impressions exclude audiences under 18. [M] An [**impression**](14-glossary.md#impression) is one display of your ad to one viewer. [I] Real results can differ from EDR. [M]

#### Smart Performance, streaming and value bidding
Choosing smart performance makes TikTok supply multiple creatives and bids for auction ads. [M] Add at least 3 creatives to each Smart Performance Campaign, pick the goal closest to your main KPIs, and use Value-based Optimization (VBO, which optimizes for the value of conversions rather than their count) when you measure against return on ad spend (ROAS). [M] For streaming ads, use Conversions as the optimization goal aimed at the lowest-funnel standard event passing back to TikTok; you may optionally set a target CPA or CPC cap if you prioritise performance over scale. [M]

#### Common mistakes
- Expecting a fixed CPA from Maximum Results. [M]
- Setting a target bid below the recent rolling CPA, which the pages advise against for oCPM and Cost Cap. [M]
- Raising the bid sharply within a day (see 2.3). [M]

Sources: F11, F20, F21, F37, F40, F41, F42, F43, F44, F45, F46, F47, F48, F51, F56, F57, F58, F59, F60, F61, F62, F64, F71, F72, F114, F17, F18, F19, F178, F209, F250, F260, F263, F284, F143, F340, F12, F463, F453, F450, F452

**One statement of the bid strategy names and bid-change figures (checked 2026-12-18).** TikTok's pages name the strategies differently by date. The Available bidding strategies page (September 2026) lists two, Target cost per result and Maximum Results, and mentions Maximum Delivery in its Maximum results note; the glossary (November 2025) and the developer field `bid_type` use Cost Cap and Maximum Delivery for what read as the same two settings, so treat them as an older and a newer name. No page says "renamed" [M] [I]. Bid Cap is defined in the glossary (November 2025) and named for the Click goal of app install campaigns (July 2025). The 2026 strategy pages read do not name it and the API has only `BID_TYPE_CUSTOM` and `BID_TYPE_NO_BID`; no page says Bid Cap was removed, no 2026 page read covers the Click goal of app install, and Ads Manager was not read [M]. Lowest Cost and Highest Volume appear on pages without a definition, and no page read says they equal Maximum Results [M]. Stabilized CPA Delivery is a limited-availability mode of Maximum Results, not a separate strategy [M]. The Minimum ROAS bid: Help Center pages (February 2025) say to base it on the actual ROAS of the past 7 days; "about 80% of that" is from one blog page published on 26 June 2022 [M]. Bid changes: for app event optimization no more than 10% during learning and never over 50% (August 2026); for Smart+ Web up to 15% every 2 days after the first 7 days (April 2025); for Gross Revenue no more than 20% every 2 days after 3 days (February 2025); for Target Cost per Result with low budget use, raise the bid by at least 20% (August 2026), which is a minimum step and not a cap; for web VBO keep each budget edit within 50% and wait for another 20 campaign conversions or one day after each change (February 2025), and the Budget best practices page (August 2026) says within 50% of the previous budget after learning [M]. The auction pages also say not to raise a bid during the day above 5 times the bid at the start of the day, and to keep the ad group daily budget at least 20 times the bid (August 2026) [M]. These limits belong to different campaign types and no page reconciles them; when unsure use the smaller figure [I]. Full table and the toy arithmetic: [maths of each bid strategy](maths/bid-strategies.md).

Sources: F449, F450, F451, F452, F453, F454, F455, F456, F457, F458, F459, F460, F461, F462, F463, F464, F445, F175, F465, F85

### 2.3 Auction integrity and suspicious behavior

The platform publishes a help page about avoiding "suspicious behaviors" in auctions. It lists settings and account actions that look abnormal. What the platform does when it flags one is not stated on any page found (see "What is not known"). [M] The numeric rules below mostly guard against a mismatch between bid, budget and account balance. [I]

#### Rules about bids
| Rule | Number | Worked example |
|---|---|---|
| Suggested bid ceiling | at most 5 times your historical cost per result under similar targeting [M] | historical cost per result 4 USD gives a suggested bid of at most 20 USD [I] |
| Intraday bid increase | avoid raising a bid during the day by more than 5 times the bid at the start of that day [M] | a day that starts at a 3 USD bid should not reach above 15 USD [I] |
| Target cost per result and budget | the budget should be reasonable relative to the bid [M] | see the 20-times rule in 2.4 |

#### Rules about budget, balance and money movement
- Avoid frequent large withdrawals together with small top-ups within one day. [M]
- Keep the account balance at least 10% of the total unspent budget of active ad groups; details and an example are in 2.4. [M]
- During delivery, avoid frequent changes to the campaign budget mode or to ad group or campaign budgets; do not adjust the budget more often than every two days. [M]

#### Rules about account structure
- When an ad group's performance declines, adjust its targeting, bid or creative rather than creating a new ad group. [M]
- Duplicating ad groups is not recommended; run diverse ad groups at the same time on one account instead. [M]
- Small product sets can limit delivery and reduce performance, so avoid over-segmenting. [M]
- Creative exploration needs room: set a sufficient budget and avoid an overly restrictive return-on-ad-spend goal. [M]

#### Common mistakes
- Raising a bid several times in one day while the budget stays flat. [I]
- Letting the balance run low relative to what active ad groups can still spend. [M]

Sources: F37, F38, F39, F69, F90, F91, F68, F158, F70, F73, F74

### 2.4 Budget basics and delivery

#### What a budget is
A **budget** is the maximum the platform may spend on a campaign or ad group. TikTok requires minimum budget thresholds at both campaign and ad group level for stable delivery. [M] Ad delivery pauses automatically when an ad group reaches its allocated budget. [M] **Delivery** here means the process of actually showing an ad to viewers in the auction; **pacing** means how the system spreads the budget across the day or the campaign. [I]

#### Daily versus lifetime budget
| | Daily budget | Lifetime budget |
|---|---|---|
| Meaning | amount per day | total for the whole schedule [I] |
| Spread | standard delivery spreads it evenly over the campaign [M] | may not be spread evenly by day, but total spend will not exceed it by campaign end [M] |
| Ad group minimum | a minimum daily budget applies [M] | total days (including past days) times the minimum daily budget [M] |
| Advice from the pages | use a daily budget for the ad group; start with daily to watch performance before choosing lifetime [M] | cannot be switched to or from daily once the ad group is live [M] |

Worked examples from the pages: a 31-day ad group with a 20 USD minimum daily budget needs a lifetime budget of at least 620 USD (31 x 20). [M] A 1 USD bid over 30 days needs a lifetime budget of at least 600 USD (20 x 1 x 30). [M] A 30-day campaign with 3,000 USD of unspent lifetime budget counts as 100 USD per day (3,000 / 30). [M] You can edit budget amounts after launch. [M]

#### Campaign budget versus ad group budget
- Leave the campaign budget open at first and set a daily budget at ad group level. [M]
- The campaign budget should equal the total budget of all its ad groups, and must be at least 10% of that total. [M] The two statements are on the same help page and are not reconciled there: one reads as a target, the other as a floor. [I]
- The campaign budget should not be lower than the ad group budget, or delivery problems can occur. [M]
- Campaign Budget Optimization (CBO) can allocate budget between ad groups. [M]

#### Starting-budget rules by context
Different help pages give different multiples. They apply to different campaign types or to different checks, so they are not contradictions; where two pages cover the same situation, both are shown. [I]

| Context (page) | Rule | Example at CPA 12 USD or bid 2 USD [I] |
|---|---|---|
| Ad group daily budget vs bid (suspicious-behavior page) | at least 20 times the bid [M] | bid 2 USD: at least 40 USD per day |
| Search ads health check | daily budget at least 5 times the bid [M] | bid 2 USD: at least 10 USD per day |
| Streaming ads | daily budget ideally 30 times average CPA, no less than 10 times [M] | 360 USD ideal, 120 USD minimum |
| Deep conversion campaign | 10 x current CPA, or 200 USD (or equivalent) if no CPA yet [M] | 120 USD |
| Shallow conversion or non-conversion high-funnel campaign | 50 x current CPA/CPR, or 100 USD (or equivalent) if no CPA yet [M] | 600 USD |
| Install campaign | 20 x current CPA, or 200 USD (or equivalent) if no CPA yet [M] | 240 USD |
| App promotion with an App Profile Page | at least 20 times estimated cost per install to pass learning [M] | 12 USD cost per install: 240 USD |
| Search ads starting point | daily budget about 20 times the target CPA [M] | target CPA 10 USD: 200 USD |

"Deep" and "shallow" conversion are not defined on the page found; read them as an event far down the funnel (such as purchase) versus one higher up (such as add to cart). [I] Also required for iOS 14.5+ app event optimization campaigns: each should return at least 90 daily app installs. [M]

#### Delivery type: standard versus accelerated
Standard delivery spends the budget as evenly as possible within the delivery period. [M] It is available only with Target cost per result or Maximum Results. [M] Accelerated delivery is available only for Target cost per result ad groups with lead generation, website conversion, or app promotion objectives (Android mobile app install and app-event or minimum-cost optimization only). [M] It can cause large swings in cost per action in the first three days, and cost-sensitive advertisers should avoid very high ad group budgets with it. [M] CPA and delivery stabilize no later than the fourth day after launch. [M] The choice is made in the Budget & Optimization section during ad group creation. [M]

#### Turning delivery off
Turning off a campaign, ad group or ad stops it appearing and stops budget use. [M] An ad under review cannot be activated. [M]

#### Common mistakes
- Setting a budget that is only a few multiples of the bid. [M]
- Changing budget mode or amounts repeatedly during delivery. [M]
- Choosing a lifetime budget before knowing the daily rhythm. [M]

#### Dynamic daily budget, pace setting and a spent budget
A dynamic daily budget is the average daily budget over a week: a day can spend up to 125% of it and a week no more than 7 times it. [M] The Help Center says the week runs from Sunday to Saturday and gives 50 USD as its example, with daily spend from 37.50 to 62.50 USD and at most 350 USD a week. [M] In the developer documentation the pace is a setting: smooth spreads the budget evenly in the scheduled time (the standard pace) and fast spends as soon as possible; with Campaign Budget Optimization on, the setting is ignored and set to smooth. [M] When an ad group reaches its budget its delivery pauses, and a campaign stops at its campaign budget; a lifetime budget stays paused until more is added. [M] The arithmetic of these caps, with a script, is on [the auction and pacing page](maths/auction-pacing.md). [I]

Sources: F419, F418, F420, F427, F426, F421, F105, F425, F423, F424

Sources: F79, F82, F84, F85, F86, F87, F88, F89, F91, F92, F93, F95, F96, F97, F98, F99, F100, F101, F102, F103, F104, F105, F106, F107, F108, F109, F110, F111, F112, F141, F142, F144, F179, F173, F218, F257, F261, F262, F49, F50, F83

### 2.5 Time-based budget controls and scheduling

#### Time-based budget pacing
Time-based budget pacing lets an advertiser set how the daily budget is spread over hourly windows, as percentages of the daily budget. [M] As of December 2026 it is available only to app advertisers in the upgraded Smart+ experience. [M] It supports the mobile app install (MAI), app event optimization (AEO), value-based optimization (VBO) and Highest-Value optimization goals. [M]

Where and how: it sits in the Budget and schedule section of ad group settings. It can apply to one date or several dates in a flight, and the + Add time period button sets a different delivery schedule for each date. [M] Hourly timeframes follow the ad account time zone, so check the account time zone before going live, especially with custom flighting time zones. [M]

Rules and cautions:
- Budget edits or mid-flight changes affect only future delivery. [M]
- With AEO or VBO, let the campaign scale and exit the learning phase before applying a custom pacing schedule. [M]
- Extreme short-window and high-volume allocations may raise cost per action. [M]

Worked example: a 240 USD daily budget with 25% allocated to a 6-hour evening window spends 60 USD in those 6 hours (240 x 0.25). [I]

#### Budget scheduling (planned increases)
- Budget schedules with overlapping dates cannot be saved. [M]
- A scheduled budget increase cannot exceed 8 times (800%) of the base budget. [M] If a base budget change pushes a scheduled increase above 8 times, the schedule must be edited before the campaign can run. [M]
- A sudden large budget increase can send the ad group back into the learning phase (see 2.6). [M]

#### Partial days
For Max Delivery on a product, if fewer than 24 hours remain in the schedule day, the daily budget is spent in proportion to the hours remaining. [M] Example: a 120 USD daily budget with 6 hours left gives 30 USD (120 x 6 / 24). [I] Whether other campaign types apply the same proportion is not stated.

#### Switching delivery on and off
The On/Off switch in Ads Manager deactivates delivery of campaigns, ad groups or ads at any time. [M]

Sources: F79, F80, F94, F124, F150, F151, F152, F153, F154, F155, F156, F160, F163, F169, F170, F259, F310

### 2.6 Learning phase

#### What it is and why it exists
The [**learning phase**](14-glossary.md#learning-phase) is the first stretch of an ad group's delivery, while the system is still working out which people are likely to take your chosen action. [I] The pages say cost per action varies during it until the system finds likely converters, and that conversion campaigns often fluctuate before passing it, which may cause a high CPM. [M] A return on ad spend (ROAS) calculated before the ad group passes the learning phase is not accurate. [M] Volatility usually starts to decline after about 25 campaign results or 7 days in the learning phase. [M]

#### How many results are needed
The pages give different numbers for different campaign types. [M]

| Situation | Figure the pages give |
|---|---|
| General auction ads | 50 conversions within 7 days before judging underperformance [M] |
| Scaling conversion campaigns | at least 50 conversions in a week, and performance metrics met [M] |
| Smart Performance Campaign | 50 conversions to pass without adjustments [M] |
| CBO campaign (learning defined at campaign level) | 50 installs or 20 deeper-funnel results; another 50 or 20 after each campaign adjustment [M] |
| Flight shorter than 7 days | aim for 25 conversions as fast as possible [M] |
| TikTok Shop LIVE shopping ads | about 40 conversions per TikTok Shop [M] |
| Volatility starts to fall (Learning Phase page, June 2026) | about 25 campaign results or 7 days; this is where volatility usually starts to decline, not a count for passing [M] |
| New Search Ads campaign | typically 3 to 7 days to calibrate (optimization page); about 5 days (reporting page); aim for over 20 conversions in the first week [M] |

The 3-to-7-day and 5-day figures for search come from two different help pages; no page found says which to prefer. [I] For search, the pages say to exclude the first 5 days of learning from reporting. [M] If search learning thresholds are not on pace, broaden targeting, raise bids or budgets, or temporarily use the Traffic objective and then return to Web Conversion. [M] For other ad groups that do not pass, optimize the creative, broaden targeting, or increase the bid. [M]

#### What to avoid during learning
- Pausing campaigns or ad groups, edits that retrigger the learning phase, and unreasonable budgets or creative volumes. [M]
- Changing bids, audiences or creatives during the first 7 days of delivery (streaming ads page). [M]
- In a conversion campaign optimized for conversion, any targeting, bid or budget change until it passes learning. [M]
- Waiting less than 2 days between targeting, bid or budget changes. [M]
- After a significant change, further edits before the learning phase has finished. [M]

#### Budget changes: the numbers
As of the About Budget page (July 2026): during the learning phase, raise the campaign budget by no more than 40% per adjustment; after exit, no more than 30%; and adjust no more often than every two days. [M] This is the platform's most specific statement. Two other pages differ in detail: the Budget best practices page says that after the learning phase the budget should stay within 50% of the previous budget, and that conversion campaigns optimized for conversion should make no budget change at all until learning ends. [M] The pages therefore disagree: the About Budget page allows 30% after learning, the Budget best practices page allows 50%. Use the stricter 30% when unsure. [I] The "at least 20% at a time" on the bidding best practices page is a minimum step for Maximum Results, not a cap, so it does not conflict with the 30% maximum, which is for the campaign budget (different levels). [I] (see the statement at the end of this section) A sudden large budget increase can send the ad group back into learning. [M]

Worked example: an ad group in learning spends 100 USD per day. Under the About Budget rule the next step is at most 140 USD (100 x 1.4). Doubling it to 200 USD in one edit exceeds the 40% limit by a wide margin and is the kind of sudden large increase that can send it back into learning. [I] After it exits learning, the next step from 140 USD is at most about 182 USD (140 x 1.3), not before two days have passed. [I]

#### Account-level habits
- Run an equal number of learning-phase and post-learning-phase ad groups on one account, and do not keep most in learning at once. [M]
- Avoid bulk copying many ad groups at once, especially on accounts with weak past performance, and do not bulk copy an ad group that was just created. [M]
- Conversions and performance metrics do not carry over between ad accounts. [M]
- With AEO or VBO, let the campaign scale and exit learning before applying a custom pacing schedule. [M]
- TikTok recommends 3 to 5 active ad groups per account and 3 to 5 ad versions per ad group. [M]

#### Common mistakes
- Judging results or ROAS during learning. [M]
- Making several small edits in succession instead of waiting. [M]

#### One statement of the thresholds and step sizes
**One statement of the learning-phase thresholds (checked 2026-12-18; the statistics are on the [learning-phase statistics page](maths/learning-phase-stats.md)).** TikTok's pages give result counts by context and no single rule. About 50 conversions in 7 days is the figure for judging and passing in general conversion campaigns (the troubleshooting page, Smart Performance, Smart+ App "up to 50", app value-based optimization, the automotive page) [M]. For a CBO campaign, learning is defined at campaign level; the CBO FAQ page says to expect stable performance after 50 campaign results for Installs and 20 for deeper-funnel objectives, and to wait for another 50 or 20 conversions after each campaign adjustment, while the CBO page itself says to wait at least three days or at least 50 conversions before new adjustments; the two pages word it differently [M]. A Search Ads web conversion campaign aims for over 20 conversions in the first week [M]. About 25 campaign results or 7 days is where volatility usually starts to decline (the Learning Phase page, June 2026), and 25 conversions is the aim for flights shorter than 7 days [M]. About 40 conversions per TikTok Shop is the LIVE shopping figure, with a campaign budget of 40 times the historical average CPA (a page last updated March 2026, which says GMV Max is now the only supported TikTok Shop Ads campaign type, so it may be superseded) [M]; this is not the 40% budget step. The number 10 is stated as a conversion count once, in "enough budget to pass the Learning Phase and get 10 conversions"; the same page gives the budget to reach 50 conversions as 10 times the target CPA [M]. No page says one of these is the rule for every campaign type, and none of the pages read names a "Learning Limited" status; among the pages read, that label is found only on practitioner pages [I]. For a conversion campaign, 50 conversions in 7 days is the figure the most pages state, so use it as the planning figure when no page covers your type [I].

**One statement of the budget step sizes (checked 2026-12-18).** About Budget (July 2026): during learning raise the campaign budget by no more than 40% per adjustment, after learning no more than 30%, and no more often than every two days; it gives no limit for decreases [M]. Budget best practices (August 2026): in a conversion campaign optimized for conversion, no targeting, bid or budget change until it passes learning; after learning keep the budget within 50% of the previous budget; wait at least 2 days between changes [M]. Best practices for bidding strategies (August 2026): for Maximum Results, conversion events only, after learning, raise the ad group budget by at least 20% at a time, which is a minimum step and not a cap [M]. CBO budget adjustments: within 30% of the current daily budget [M]. Value-based optimization for web: within 50% per change [M]. The "at least 20%" (ad group budget, Maximum Results) and "no more than 30%" (campaign budget, About Budget) figures are for different budget levels and are not shown to conflict [I]. The 40% during learning against "no budget change until it passes", and the 30% against the 50% after learning, do differ and no page says which wins [I]. When unsure, use the smaller: no budget change in the first days of a conversion campaign, then no more than 30% per adjustment, no more often than every two days [I].

Sources: F22, F428, F195, F429, F430, F431, F432, F190, F183, F433, F434, F435, F436, F437, F438, F439, F176, F177, F440, F175, F174, F441, F442, F443, F444, F445, F446, F447, F448

Sources: F16, F22, F73, F163, F164, F165, F166, F167, F168, F169, F171, F172, F174, F175, F176, F177, F183, F184, F185, F186, F187, F188, F189, F190, F191, F193, F195, F196, F217, F370, F371

### 2.7 Reservation delivery: Reach and Frequency

A [**reservation**](14-glossary.md#reservation) buy books a defined delivery in advance. Money is set aside rather than bid per auction, and ads can be sequenced. [I] Reach & Frequency is a reservation product; it is currently limited to qualified customers, and you contact a sales representative for access. [M] Module 20 has the detail. **[Frequency](14-glossary.md#frequency)** means how many times the same person is shown your ad; on these campaigns the frequency setting, flight duration and ad review status together determine each ad's impressions. [M] [I]

#### Booking
A budget counts as booked only when both booking conditions hold at least 5 minutes before delivery. [M] One condition is that at least one creative has passed ad review and is not paused; the other condition is not spelled out in the pages found. [M] An ad group shows Reserved status when, 5 minutes before delivery, it has at least one approved active creative. [M] Selecting a reservation method triggers a notification if the balance cannot cover the estimated cost. [M] A notification appears on the Dashboard if the budget becomes frozen. [M] Terminating delivery releases the unused frozen budget within one hour. [M]

#### Ad sequencing
When an ad group has multiple ads (up to 20), you choose a sequencing and schedule strategy. [M] Sequenced and Scheduled delivery need you to set the order; Standard and View-optimized delivery need no extra setup. [M] To re-order, use Edit Ad Schedule in the ad list module on the ad group page. [M] If an ad is disapproved, the system adjusts the sequence and schedule automatically. [M]

#### What can be changed
| Stage | Allowed |
|---|---|
| Before the budget is booked | all ad group settings editable; all ads can be deleted [M] |
| After booking | at ad group level only the name can be edited [M] |
| During delivery | a delivering ad group must always have one ad delivering; a sole delivering ad cannot be deleted, paused or edited; several ads can be deleted one by one but not all at once [M] |
| To change a delivering ad | duplicate it, edit the duplicate, submit it for review, and once approved pause the original (otherwise the ad group will pause) [M] |
| Changing targeting, budget, schedule or frequency | may affect cost and requires resubmitting the order [M] |
| Copy or duplicate | at ad group level only; blocked when the account is rejected, suspended, under review or has no contract [M] |
| Closed, Completed or Deleted ad groups | cannot be edited at ad group level [M] |

Campaigns and ad groups can be deleted before and after delivery but not during delivery. [M]

#### Pausing and stopping: the pages disagree
One page says Reach & Frequency campaigns cannot be paused, withdrawn or terminated. [M] Another passage on the same help page says that before delivery an ad group can be withdrawn but not terminated, that during delivery it cannot be paused, and that terminating releases frozen budget. [M] No platform page found resolves this; treat withdrawal before delivery as possible and pausing during delivery as not possible, and check the order status in Ads Manager. [I]

#### Takeover (a reservation format)
Takeover video ads are at most 5 seconds. [M] With a poor network or an older device, a static image replaces the video. [M] After TikTok reviews a takeover ad, its URL content cannot be revised, or the ad is taken down without compensation. [M] Auto-play on the click-through landing page is not supported. [M] Creative specifications for takeover are module 20 material.

#### Common mistakes
- Editing a booked ad group and expecting the same freedom as before booking. [M]
- Pausing the sole ad of a delivering ad group. [M]

Sources: F6, F36, F54, F55, F129, F130, F131, F132, F133, F134, F135, F136, F137, F138, F139, F199, F200, F201, F202, F203, F204, F205, F206, F207, F215, F245, F246, F247, F248, F309, F329, F330, F397, F398

### 2.8 Ad review and rejected ads

#### What ad review is
[**Ad review**](14-glossary.md#ad-review) is the check an ad goes through before it can serve. [I] The pages say that an ad under review cannot be activated, that creatives must pass review before they count toward a booking, and that App Profile Pages are also reviewed and must follow TikTok ad creative and industry policies. [M] Private, rejected, deleted or suspended-account videos cannot be used in ads. [M] The Ad review FAQ says new ads are reviewed automatically after setup, most within 24 hours, and some take longer; it also says only edits to previously approved ads or ad groups trigger a new review, naming a change of ad group targeting location or of an ad's creative (read 2026-12-05). [M] The field-by-field table of which edits trigger review (targeting, video, display name, profile image and tracking do; budget, schedule, bidding and optimization do not) is in [module 22 section 2.9](22-placements-brand-safety.md). [M]

#### Seeing and reading a status
Click View beside a status to open an action card with recommended steps; for a disapproved item the card shows the policy reason and fix suggestions. [M] You can filter ads by primary status with the search and filter bar or the column header. [M]

#### Steps to fix a rejected ad
1. Open the status action card and read the policy reason. [M]
2. If a gray star icon sits beside the ad status, the ad is eligible for Smart Fix. [M]
3. In the Ad Review Center, turn on the Smart Fix available only filter to list ads that have a ready repair. [M]
4. Review the suggested repair first; applying it replaces the original ad and automatically sends the new version to review. [M]
5. Otherwise, fix the creative or text manually and resubmit. To change an ad that is already delivering in a reservation campaign, duplicate it, edit the copy and submit that for review. [M]
6. Wait for the new review. Smart Fix improves approval chances but cannot guarantee approval, and every repaired ad is reviewed again before it can serve. [M]

#### Smart Fix
Smart Fix uses generative AI to repair eligible video ads rejected for policy violations. [M] TikTok states that its approval rate is over 95%; this is the platform's own statement, and the page also says results vary by policy issue and creative. [M] It is available globally to eligible advertisers, but not for suspended accounts or for ads created through the Marketing API (MAPI). [M] It generally does not cover policy issues for industries such as gambling, tobacco, alcohol and adult products and services. [M] The option appears only if the account, ad type, rejection reason and ad content are supported and an eligible repair suggestion has been generated. [M]

- **Bulk review:** Apply all acts only on the current page. [M]
- **Automatic mode:** replaces each eligible rejected ad with its repaired version and resubmits it for review; the toggle can be turned off at any time. [M] Repaired videos that pass a stricter quality check are saved to My creatives in Creative Library. [M]
- **History:** all repairs, manual or automatic, are listed in the Smart Fix history tab of Ad Review Center. [M]
- **GMV Max:** repairs can be previewed and shared by link but not yet downloaded or applied. [M]

#### Do not confuse Smart Fix with Auto-Fix
Auto-Fix is a different tool in the Import Ads module; it corrects errors in an import file, not policy rejections. It must be turned on there; it changes the billing method to oCPM because oCPC is no longer available, and adds a prefix to Ad Group or Campaign IDs that lack one. [M] Errors it does not support must be fixed manually in the import file. [M]

#### Common mistakes
- Applying Smart Fix without reading the repair (it replaces the original). [M]
- Expecting Smart Fix for restricted industries. [M]

Sources: F53, F218, F219, F222, F223, F224, F225, F226, F227, F228, F229, F230, F231, F232, F233, F234, F235, F236, F237, F238, F239, F240, F241, F242, F244, F246, F247, F311, F345, F346, F347, F466, F467, F468, F469, F470, F471

### 2.9 Delivery issues in LIVE and Streaming campaigns

#### Background
GMV Max campaigns (GMV is gross merchandise value, the total sales amount) come in Product and LIVE versions. [I] By default delivery runs in a Target ROI mode (aim for a return-on-spend target), and an optional Max Delivery mode spends a separate budget to push volume. [M] Streaming ads are catalog-based ads that rely on standard events passed back through the TikTok Pixel or the Events API. [M] [I]

#### Max Delivery rules
- Only one delivery mode can run at a time on a LIVE GMV Max campaign. [M]
- Max Delivery uses its own independent budget, set by the seller for that mode; during a Max Delivery schedule only that budget is spent, and the Target ROI budget is not used. [M]
- It takes effect only while the LIVE room is active. [M]
- With a start time and continuous run, the Max Delivery budget is spent in that window each day; with a start and end time, between those times each day. [M]
- Max Delivery has no fixed time limit and can be turned on or off at any time. [M]
- It is turned on in Seller Center or TikTok Ads Manager. [M] For Product GMV Max it is set per product and can be turned on again while the campaign stays active; for LIVE GMV Max it applies at campaign level. [M]
- Maximum delivery prioritises delivery and budget use while pacing spend within the campaign schedule. [M]

#### Symptom, cause, fix
| Symptom | Cause | Fix |
|---|---|---|
| Spend near the end of a LIVE session is below the intended amount | budget change made too late in the session [M] | make budget changes at least several hours before the session ends [M] |
| Spend differs from what you expected after a budget change | the system aims to spend the updated amount (for example 500 USD raised to 800 USD), but actual spend depends on when the change happens [M] | change early; do not expect the full difference to be spent [I] |
| Max Delivery stopped | pausing the LIVE GMV Max campaign stops it immediately [M] | resume the campaign and, if needed, turn Max Delivery on again [I] |
| Campaign unexpectedly returned to Target ROI | the Max Delivery schedule with an end time ended, or optimization stopped early; for products the product reverts automatically [M] | set a new Max Delivery schedule [I] |
| Campaign stays in Max Delivery when you want Target ROI | no end date was set, so it does not revert [M] | delete the Max Delivery setting manually [M] |
| Ads run under Target ROI after Max Delivery ends | by design: ads keep running under Target ROI until the campaign ends or is paused [M] | none needed [M] |
| Videos not appearing in the video report | private, rejected, deleted or suspended-account videos cannot be used; the scoring filter prioritises best-performing and most recent videos over Not Active ones [M] | review creatives needing authorization, rejected, unavailable, excluded or inactive, and fix those where possible [M] |
| Stalled creative exploration (Product GMV Max) | budget too small or ROI goal too restrictive, or too few fresh creatives [M] | set a sufficient budget, relax the ROI goal, and upload fresh creatives regularly [M] |

Conversions in the liveroom while a LIVE GMV Max campaign is active count toward gross revenue in real time. [M] The LIVE GMV Max video report can show 10, 20 or 50 videos at a time. [M] Creative exploration metrics and recommendations are currently available only in Product GMV Max, where Accelerate testing helps newer or promising creatives get tested faster and Creative Boost, when available, helps promising creatives gain more exposure. [M]

#### Streaming ads
- Use Conversions as the optimization goal on the lowest-funnel standard event that is passing back; optionally set a target CPA or CPC cap if you prioritise performance over scale. [M]
- Keep targeting as broad as possible. [M]
- Start with broad product sets, ideally 100+ products; small sets can limit delivery. [M]
- Do not change bids, audiences or creatives in the first 7 days. [M]
- Set the daily budget ideally at 30 times average CPA, never less than 10 times. [M]
- Exclude past purchasers unless you want to re-engage them. [M]
- Standard events need a data connection through the TikTok Pixel or the Events API; if you have a website, TikTok recommends using both API integrations and the Pixel together. [M]

#### Common mistakes
- Forgetting to set an end date and then expecting the campaign to revert to Target ROI. [M]
- Raising the budget minutes before the session ends. [M]

Sources: F10, F40, F41, F70, F81, F95, F159, F171, F222, F254, F255, F256, F267, F268, F52, F270, F271, F272, F273, F274, F275, F276, F277, F278, F279, F280, F281, F282, F283, F288, F289, F290, F291, F292, F293, F294, F311, F313, F344, F145, F317, F74, F374, F375

### 2.10 Delivery of search and creative formats

#### Search ads: how keywords and creatives are matched
Keyword match types set how closely a search query must match a keyword; there are three. [M]
- **Broad:** the query must relate to the keyword; highest reach, lowest relevance. [M]
- **Phrase:** the query must include the keyword's meaning, explicitly or implicitly; a query with several possible intents can still match if one intent matches. The keyword should be equal to or broader than the query. [M]
- **Exact:** the query must closely match; lowest reach, highest relevance. It also covers related syntax, reordered words, added or removed function words, synonyms and paraphrases. [M]

The pages advise starting with Broad match at launch to capture intent variants, because overly strict match types can limit volume; later move proven terms to Exact or Phrase to improve efficiency, and add negative keywords for irrelevant queries found in the Search Terms report. [M] To reach medium or high search volume, add more than 20 keywords and use broad match. [M] A health status of relevant requires more than 50% of keywords to be relevant to at least one ad in the ad group. [M]

Search ads choose creatives by relevance between the user's query, the ad's keywords and the creative content. [M] An ad group can hold several creatives, each one video or one carousel image ad, in the same formats as in-feed campaigns, so creatives can be reused. [M] Each creative and keyword has its own score rather than a group average. [M] TikTok recommends grouping keywords for one product or service in an ad group and testing creatives tailored to those keywords; search ads do not need frequent refreshes while they stay relevant and keep performing. [M] Smart thumbnail mode is selected automatically unless a thumbnail is chosen manually (a custom upload or a chosen frame); Spark Ads always use Smart thumbnail mode. [M]

#### Formats that change delivery
- **Download Card:** a free add-on for app download ads, available with Auction Traffic, App installs or Conversions objectives, working with Spark and non-Spark ads. It appears lower left 2 seconds after the video starts, and clicking it opens the app download page. [M] **Spark Ads** are ads built from an organic post; they use the video account's profile. [M] [I]
- **Travel Ads:** delivery is optimized toward the best-performing eligible format. Hotel Image-to-Video is only for supported hotel catalog advertisers, applies only to ads created after the feature becomes available to you, and can produce up to one video per catalog product. [M]
- **Smart Video:** up to 10 videos and 20 images, durations of 10, 20 or 30 seconds. [M]
- **Creative Library:** covers video, single image, carousel and playable ads for Auction and Reservation buying types. [M]

Limits for in-feed creative, such as aspect ratios and safe zones, belong to the creative modules and are not repeated here.

Sources: F2, F3, F14, F29, F30, F31, F32, F63, F120, F197, F208, F210, F212, F298, F303, F316, F318, F319, F320, F324, F325, F326, F332, F333, F334, F335, F337, F249, F338, F339, F353, F354, F355, F331, F399, F400, F401, F402, F412

## 3. Practitioner evidence

No practitioner evidence was found for this module.

## 4. Field hypotheses (untested)

#### Budget and learning
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "My $173k/m TikTok Ads Testing Strategy (Smart Performance Campaigns)", own test, via NotebookLM [S] | Set the initial daily budget at 300 to 400 USD, calculated as the number of creatives times 50 or 100 USD each. | Compare cost per result and learning exit time at this level with a budget of 30 times CPA. | Not stated on any platform page found; the platform's multiples are tied to CPA or bid (2.4). |
| Same video [S] | Smart Performance Campaigns need about 3 days of learning, with day 1 poor and day 3 the judging point. | Log daily CPA for the first 5 days and note when it stabilizes. | The platform's pages cite 50 conversions for Smart Performance and up to 7 days for general ads. |
| Same video [S] | Setting the campaign start time to midnight stops TikTok from spending the daily budget too fast. | Launch two similar campaigns, one starting at midnight, and compare hourly spend. | No platform page found says this; the pages describe standard delivery as spreading spend evenly. |
| Creator video "How To Run TikTok Ads That Are NOT Expensive in 2026", own test [S] | Negative comments make the algorithm raise ad spend to reach view and sales targets. | Compare spend pacing between ads with and without negative comments, controlling for creative. | No platform statement found. |
| Creator video "STOP Wasting Money on TikTok Ads", quotes platform [S] | Campaign Budget Optimization needs a minimum daily budget of 20 USD. | Enter a lower value in CBO setup and read the message. | Partly supported: a help page uses a 20 USD minimum daily budget in an example. |
| Same video [S] | Campaign Budget Optimization spreads the campaign budget across all ad groups automatically. | Compare spend per ad group over 3 days. | Consistent with the platform's statement that it can allocate budget between ad groups. |
| Creator video "TikTok Business Center & Ads Manager Setup Tutorial", quotes platform [S] | Business Center verification takes about 72 hours, after which daily spend limits are unlocked (the claim of no limit is unverified). | Time your own verification and note the limit before and after. | Not covered by any platform page found. |

Sources: F146, F147, F148, F149, F161, F295, F348, F257, F103, F82, F195, F22

#### Review time and creative volume
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "STOP Wasting Money on TikTok Ads", own test [S] | Automated review of a published campaign takes about 4 to 5 to 10 minutes (the range is unclear). | Record submission and approval timestamps for 10 ads. | The platform's Ad review FAQ gives a longer figure: most ads are reviewed within 24 hours and some take longer (read 2026-12-05). [M] The minutes figure is one own test; plan on the platform's 24 hours and treat minutes as a best case. [I] |
| Creator video "The NEW Way To Run TikTok LEAD Ads" [S] | Run at least 3 to 7 creative variations to avoid fast ad fatigue. | Run 3 versus 7 variations with equal budget and compare frequency and cost. | Partly supported: pages recommend 3 to 5 ad versions per ad group and at least 3 creatives per Smart Performance Campaign. |

Sources: F252, F349, F371, F250, F466

## 5. What is not known

- The auction's inputs are named (bid, quality and the context of the user's view; bid price and relevance), but the scoring rule (how they combine, what quality is made of, what the winner pays) is not on any platform page found. ByteDance's research papers describe retrieval and ranking for Douyin, Douyin Ads and other ByteDance systems, not for TikTok's ad auction, so they do not fill this gap; see [the ranking-stack page](maths/ranking-stack.md). [I]
- What the platform does when it flags suspicious auction behavior (reduced delivery, warning, account action) is not stated.
- The definitions of "deep" and "shallow" conversion campaigns, and whether Lowest Cost and Highest Volume are the same as Maximum Results, are not stated; Maximum Delivery and Maximum Results read as one setting under an older and a newer name [I], but no page says so (section 2.2).
- The Budget best practices page and the About Budget page disagree on post-learning budget increases (50% versus 30%); the two search learning-phase pages disagree on duration (3 to 7 days versus about 5 days).
- The second booking condition for a Reach & Frequency reservation is not stated.
- Which exact edits retrigger the learning phase is not listed; only a sudden large budget increase is named.
- A platform page states that certain edits to already approved ads or ad groups trigger a new review [M] ([source](https://ads.tiktok.com/resources/help/article/changes-trigger-review-process?lang=en)); the full list is in module 22 section 2.9. Ad review duration is given only as a typical figure (most ads within 24 hours, some longer); no page gives a shortest or guaranteed time, and the one creator video that gives minutes is an own test. [M] (F466)
- Whether the proportional-hours budget rule for partial days applies beyond Max Delivery on Product GMV Max is not stated; the LIVE GMV Max Max Delivery page, read on 2026-12-17, describes a daily time window and no proportional rule. [M] (F278)

Sources: F452, F453, F450

## 6. Check yourself

1. Name the four things you give the auction, and say which one tells the system what action to look for.
   **Answer:** A bid, a budget, targeting and creative, and an optimization goal. The optimization goal (for example Conversion) tells the system which user action to look for.
2. A colleague says the planning estimate shows 40 conversions tomorrow, so that is guaranteed. What do the pages say?
   **Answer:** The estimate (Estimated Delivery Results) is not a promise. Actual results depend on real-time auction dynamics, campaign settings and user behaviour, and real results can differ from the estimate.
3. An ad group has run for two days with few conversions. Should you judge it?
   **Answer:** No. The pages say to give auction ads a full 7 days to reach 50 conversions before judging underperformance.
4. An ad group in learning spends 100 USD a day. What is the largest next increase under the About Budget rule, and what happens if you double it?
   **Answer:** At most 40% per adjustment, so 140 USD, with edits no more often than every two days. Doubling to 200 USD is the kind of sudden large increase that can send the ad group back into learning.
5. After the learning phase, the two budget pages allow different increases. What are they, and which should you use when unsure?
   **Answer:** One page allows 30%, the other 50%. Use the stricter 30% when unsure.
6. Your bid is 2 USD. What daily budget does the suspicious-behavior page suggest, and how does the search ads health check differ?
   **Answer:** At least 20 times the bid, so 40 USD per day. The search ads health check says at least 5 times the bid, so 10 USD. The two apply to different checks, so they are not contradictions.
7. What is the difference between a daily and a lifetime budget, and can you switch between them?
   **Answer:** A daily budget is an amount per day, and standard delivery spreads it evenly. A lifetime budget is a total for the whole schedule and may not be spread evenly by day. It cannot be switched to or from daily once the ad group is live.
8. An ad is rejected and shows a gray star beside its status. What does that mean and what should you do before applying the repair?
   **Answer:** The ad is eligible for Smart Fix. Read the suggested repair first, because applying it replaces the original ad and sends the new version to review. Approval is improved but not guaranteed.
9. How is Smart Fix different from Auto-Fix?
   **Answer:** Smart Fix uses generative AI to repair eligible video ads rejected for policy violations. Auto-Fix is in the Import Ads module and corrects errors in an import file, not policy rejections.
10. Why is a booked Reach and Frequency ad group less flexible than an auction ad group?
    **Answer:** After booking, only the ad group name can be edited, a sole delivering ad cannot be deleted, paused or edited, and changing targeting, budget, schedule or frequency may affect cost and requires resubmitting the order. To change a delivering ad, duplicate it, edit the copy, submit it for review, and pause the original once the copy is approved.

## 7. Connects to

- [00 — Foundations](00-foundations.md): the account structure and core metrics that this module's settings sit inside.
- [03 — Campaign structure](03-campaign-structure.md): the objective and campaign type decide which bid strategies and delivery options are available.
- [Retrieval and ranking in ByteDance research](maths/ranking-stack.md): what ByteDance's papers report about retrieving and ranking ads and recommendations, each tagged with the system the paper names.
- [04 — Bidding and budget](04-bidding-budget.md): the full detail on choosing a bid strategy, setting a budget and scaling safely.
- [11 — Diagnostics](11-diagnostics.md): what to check when ads do not deliver or cost rises.
- [13 — Policy and privacy](13-policy-privacy.md): which ads and products are allowed, and how ad review and account review work.
- [20 — Awareness and reach](20-awareness-reach.md): reservation buying and Reach and Frequency in full.
