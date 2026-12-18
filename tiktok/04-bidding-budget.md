# 04 — Bidding and budget

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-18 (module consistency sweep, see the 15 changelog); earlier: 2026-12-18 (daily ROI protection, return figure and compensation formulas, T-09; bid strategy names, Bid Cap, minimum-ROAS rule, Catalog Sales note and bid-change figures, T-08; see section 8); earlier: 2026-12-17 (catch-all blocks folded into their topics, no statement changed; dynamic daily budget, CBO and pace setting added, T-06; see section 8); earlier: 2026-12-05 (3 statements that said something was not known corrected from platform pages)

**Where this sits:** Module 01 explains how an ad wins an auction and gets delivered; this module covers the two numbers you control in that auction, the bid and the budget. It comes after campaign structure (module 03) and before the commerce, measurement and diagnostic modules that depend on those settings.
**Read first:** [01 — How delivery works](01-system-model.md), [03 — Campaign structure](03-campaign-structure.md)
**After this you can:**
- Choose a bid strategy and enter the one number it needs.
- Pick a budget type and a starting budget, and decide when to use campaign-level budgeting.
- Raise spend in steps without sending a campaign back to square one.
- Use the protection and automatic budget tools in Smart+ and GMV Max, and know what voids them.
- Check the usual non-bid reasons why a budget is not being spent.

## 1. The idea in plain words

Imagine you hire someone to buy you customers at a market stall where the price changes every second. You can give them two kinds of instruction. The first is about price: how much a customer is worth to you, or the most you will pay for one. The second is about money: how much they may spend today, or in total.

Most beginners treat these as one decision and then change both at once when results disappoint. That is the first trap, because afterwards nobody can tell which change helped or hurt. The platform behaves like a new employee: in its first days it is still working out who buys, so it is jumpy, and big changes in your instructions make it start learning again from scratch.

So the sensible order is simple. First decide what hurts you more: not spending your money at all, or paying too much for each result. That choice points to a strategy. Some strategies want no number from you; others want a ceiling on cost, or a floor on return. Next, give the system enough money to learn. A budget far below the cost of a result gives it too little room to find anyone. Then be patient, and when you do raise spend, raise it in modest steps with gaps between them.

The platform also offers helpers. One lets it split a single budget across several ad groups for you. Others raise the budget on their own when things go well, or let you plan a bigger budget for a sale weekend. Some even promise you ad credit if early results come in far worse than the target you set. Each of these helpers has conditions, and many are cancelled by what looks like harmless tinkering, such as pausing a campaign midweek or trimming the budget on day two.

Finally, remember that a budget is only a ceiling. If the account is out of money, or a required signal is not arriving, raising the number achieves nothing. A beginner who understands these few ideas can read the rest of this module as a set of settings, each with a reason, instead of a list of rules to memorize.

### Key terms used in this module

- [**bid**](14-glossary.md#bid): the number that tells the platform how much a result is worth to you, or how much you will pay for one. [I]
- [**bid strategy**](14-glossary.md#bid-strategy): the rule the platform follows to turn your goal and your number into the price it offers in each auction. [I]
- [**Lowest Cost**](14-glossary.md#lowest-cost): a strategy with no target number that spends the budget to get as many results as possible; also labelled Maximum Delivery, Maximum Results or Highest Volume on different pages. [M]
- [**Cost Cap**](14-glossary.md#cost-cap): a strategy where you enter the highest average cost per result you accept, and the platform bids to keep cost at or under it; called Target Cost per Result in campaign budget optimization. [M]
- [**value-based optimization**](14-glossary.md#value-based-optimization): optimizing for the value of purchases instead of their count, so a large order counts for more than a small one. [I]
- [**minimum ROAS**](14-glossary.md#minimum-roas): a return-on-ad-spend floor you enter, which the platform aims to stay above but does not guarantee (Target ROAS in app campaigns). [M]
- [**daily budget**](14-glossary.md#daily-budget): the amount a campaign or ad group may spend each day; it is a ceiling, not an exact spend. [M]
- [**lifetime budget**](14-glossary.md#lifetime-budget): the most you will spend over the whole scheduled run, spread across the period so daily spend varies. [M]
- [**Campaign Budget Optimization**](14-glossary.md#campaign-budget-optimization): one budget set at campaign level that the platform divides among the ad groups. [M]
- [**learning phase**](14-glossary.md#learning-phase): the early period when the system has too few results to predict who will convert, so delivery is less stable. [I]
- [**scaling**](14-glossary.md#scaling): increasing spend while holding cost per result or ROAS. [I]
- [**bid protection**](14-glossary.md#bid-protection): the Smart+ incentive that gives you ad credit if the first three days cost more per result than your target by a set margin. [I]
- [**ROI protection**](14-glossary.md#roi-protection): compensation in GMV Max Growth autopilot when an eligible 7-day cycle ends below the protection threshold; the daily ROI protection of section 2.7 works the same way on a single day. [M]
- [**CPA**](14-glossary.md#cpa): cost per acquisition, spend divided by the number of results of the type you optimize for. [I]
- [**ROAS**](14-glossary.md#roas): return on ad spend, the revenue credited to the ads divided by the spend. [I]
- [**GMV Max**](14-glossary.md#gmv-max): the TikTok Shop campaign type that optimizes for gross merchandise value, the total sales value of orders. [M]

## 2. Mechanics

### 2.1 What a bid is and how strategies work

#### What a bid is
Every time a person opens TikTok and an ad slot is available, the platform runs an auction among the advertisers who could fill it. A [**bid**](14-glossary.md#bid) is the number you give the platform that tells it how much a result is worth to you, or how much you are willing to pay for one. A [**bid strategy**](14-glossary.md#bid-strategy) is the rule the platform follows to turn the goal you chose (for example "purchases") and the number you gave into the actual price it offers in each auction. [I] The help pages never show the auction arithmetic itself; what they document is which strategies exist, which number you must enter for each, and which combinations are allowed. [I]

The reason there are several strategies is that advertisers care about different things. Some care about spending the whole budget, some about never paying more than a set price per result, some about the value of the purchases rather than their number. Each strategy fixes one of these as the priority and treats the others as consequences. [I]

#### The strategies you will meet in this module
Terms used in the table: **CPA** (cost per acquisition) is spend divided by the number of results of the type you optimize for. **ROAS** (return on ad spend) is the revenue the ads are credited with divided by the spend; a ROAS of 4 means 4 units of revenue per 1 unit spent. **VBO** is [**value-based optimization**](14-glossary.md#value-based-optimization), where the platform optimizes for the value of purchases instead of their count (sections 2.3 and 2.4).

| Strategy (name on the help page) | The number you enter | What the platform is told to prioritize | Where the pages mention it |
|---|---|---|---|
| [**Lowest Cost**](14-glossary.md#lowest-cost) (by our reading Maximum Results and Maximum Delivery are one no-bid setting under a newer and an older name [I]; Lowest Cost and Highest Volume appear on pages without a definition [M]) | none | Spend the budget and get as many results as possible [M] | Conversion campaigns where spending the full daily budget matters most [M] |
| [**Cost Cap**](14-glossary.md#cost-cap) (Target Cost per Result is the name on pages dated August and September 2026, for ad group and campaign budget optimization alike, and Cost Cap the name on older pages and the developer field; by our reading one setting under a newer and an older name [I]) | a maximum CPA | Keep cost per result at or under the number you entered [M] | Conversion campaigns where daily cost per result matters most; brand objectives (reach and video view) with the suggested bid; search campaigns; catalog listing ads [M] |
| Highest Value (Highest Gross Revenue on Shop pages) | none | Fully spend the budget while bidding for the highest purchase value [M] | Web and app VBO; default when no minimum ROAS is entered [M] |
| [**Minimum ROAS**](14-glossary.md#minimum-roas) (Target ROAS in app VBO) | a ROAS you want to achieve | Aim to stay above the ROAS you set; not guaranteed [M] | Web VBO; app VBO, where you also pick Day 0 or Day 7 ROAS [M] |

The help pages use the names side by side in some places (one page lists lowest cost, maximum delivery and highest volume as separate items) and interchangeably in others, so a reader should treat the names as belonging to one family of "no target number" strategies and check the exact label shown in the campaign being built. [I]

How the strategies differ in the facts:
- A campaign using campaign budget optimization (**CBO**, a campaign-level budget the platform splits across ad groups; section 2.5) offers Maximum Results or Target Cost per Result as its bid strategy. [M]
- Web and app VBO offer Highest Value or a ROAS target. Highest Value is what you get by default when you leave the minimum ROAS box empty. [M]
- Search campaigns offer Cost Cap or Maximum Delivery at ad group level. Keyword bidding exists only with Cost Cap and can be switched on for traffic objectives. [M]
- Catalog listing ads: under Bid strategy you enter your cost cap, which the page equates with your maximum CPA. [M]
- Bid Cap: defined in the glossary (November 2025) and used for the Click goal of app install campaigns (July 2025); the 2026 strategy pages read do not name it and it is not a developer `bid_type` value; no page says it was removed and Ads Manager was not read; see the statement at the end of section 2.2. [M]
- For app campaigns using attribution source optimization (section 2.9), the supported optimization goals are Install, In-app Event or VBO, and the supported strategies are Cost Cap, Max Delivery, Highest Value or target ROAS. [M]
- For Shop product ads with Highest Gross Revenue bidding, the help page gives a starting budget of 50 dollars or 20 times the expected cost per purchase, and says to raise the budget by 30% at most once per day while watching ROAS. The page does not say which of the two starting figures applies when they differ. [M]

#### How the choice shows up in a result
One brand case published by TikTok compared bidding strategies on Video Shopping Ads in Indonesia. It ran 15 ads over a month and reached 2M users with 8.8x ROAS; minimum ROAS bidding beat the brand's earlier Lowest Cost campaigns, with ROAS up to 19.4% higher and click-through rate (CTR, clicks divided by impressions) up to 201% higher. [M] The page states the figures apply only to that brand's campaign period. [M] Treat this as one example of the direction of the effect, not as a size you can expect.

#### What decision this drives
1. Decide which constraint hurts you more: not spending (choose a no-target strategy) or paying too much per result (choose Cost Cap, or minimum ROAS if you optimize for value). [I]
2. Enter the one number the strategy needs; sections 2.2 to 2.4 explain how to pick it.
3. If a Lowest Cost campaign underperforms, the Smart+ playbook suggests creating a new Cost Cap Smart+ campaign instead of continuing to edit the old one. [M] Raise the budget only after the "outperforming" tests in section 2.2 are verified. [M]

#### Common mistakes
- Entering a number the strategy does not use (a Cost Cap is a CPA ceiling, minimum ROAS is a ROAS floor; mixing them up inverts the meaning). [I]
- Spreading the budget over too many ad groups; the evidence block below shows what practitioners say about that.
- Giving an ad group too few creatives. The platform recommends 3 to 5 unique creatives per ad group. [M]

Sources: F1, F2, F3, F4, F5, F6, F7, F8, F9, F11, F12, F13, F17, F18, F19, F39, F62, F64, F65, F66, F551, F550, F552, F549, F553

### 2.2 Cost Cap and Lowest Cost

#### Lowest Cost (Maximum Delivery)
**What it does.** You give no target; the platform tries to turn the budget into as many results as it can. [M] The help page recommends Maximum Delivery for conversion campaigns when spending the full daily budget matters most. [M]

**How to set the number.** There is no bid number; the setting that matters is the budget (section 2.5).

**What goes wrong.** Because nothing limits the price, cost per result can rise as spend rises. [I] Official guidance accordingly suggests, for an underperforming lowest cost campaign, building a new Cost Cap campaign. [M] The Google Analytics optimization option for website campaigns works with lowest cost, maximum delivery or highest volume bidding on TikTok and Pangle traffic. [M]

#### Cost Cap
**What it does.** You enter the highest average CPA you accept. The platform bids so that, on average, cost per result stays at or below that number. [I] The help pages say to pick Cost Cap when controlling daily cost per result matters most, and brand-objective advertisers (reach and video view) should use it with the suggested bid. [M]

**Why it behaves this way.** A cap limits what the platform will offer in each auction. If the number is below what winning auctions currently cost, the ad wins few auctions and spends little. If it is above, the cap does not bind and results look like Lowest Cost. [I]

**How to set the number.**
- Conversion campaigns: set the bid equal to your target CPA. [M] The same rule applies to App Event Optimization. [M]
- A practitioner suggests going 20 to 30% above target CPA; the official guidance says to set it at target CPA, and that practitioner gave no test data (see evidence below).
- Promotion campaign settings page: do not switch on "Set target CPA" unless KPI performance is a hard requirement; if you do, set the starting target between 1 and 1.5 times the 7-day trailing average CPA. [M] If the campaign struggles to scale, raise the target CPA bid in steps. If it scales easily, lower the target in steps to keep improving. [M]
- The platform shows an estimate of delivery at your bid, called estimated delivery results (EDR). It may be missing or show error messages because of model capability and prediction accuracy, when the ad placement does not include TikTok, when the ad group has too few conversions, on the day you changed the bid, and for ad groups not yet in delivery. [M]

**Worked example: cap against actual CPA.** Target CPA 12.00 dollars, so Cost Cap 12.00.
| Day | Spend | Conversions | Actual CPA | Cap binding? |
|---|---|---|---|---|
| 1 | 96.00 | 8 | 12.00 | Right at the cap |
| 2 | 70.00 | 5 | 14.00 | Over cap on average; platform should bid lower and spend less |
| 3 | 55.00 | 5 | 11.00 | Under cap |
Actual CPA is spend divided by conversions (96 / 8 = 12.00; 70 / 5 = 14.00; 55 / 5 = 11.00). [I] A cap is a target the system works toward, not a refund guarantee, so a day above the cap is possible, which is what the protection in section 2.6 addresses. [I] If daily CPA stays under the bid, the platform suggests raising the budget. [M]

#### Smart+ outperforming and underperforming tests
TikTok defines underperforming as 0 conversions in the past 7 days plus a CPA higher, or ROAS lower, than the last 7-day average. [M] One outperforming criterion is a CPA lower than the 7-day average CPA for the same location and optimization event. [M] For a campaign or ad group with strong scaling potential, the platform suggests raising the cost cap. [M] It recommends setting an appropriate bid for Smart+ Cost Cap or target ROAS, uploading an appropriate number of creatives and using Recommended Creatives. [M] A Smart+ ad group can hold up to 1,500 creatives and a campaign 45,000 at the maximum structure. [M]

#### Protecting delivery in the first week
For a promotion campaign, do not pause, reduce the budget, lower the bid or change targeting during the first 7 days; keep the best ad groups active and pause weak ones; and refresh creatives regularly. [M] For Smart+ upgraded campaigns, consolidating budgets into fewer campaigns matters: with 300 creatives, no more than 30 Smart+ campaigns should be run, and many campaigns reusing duplicate creatives should be avoided. [M]

#### Bid changes in bulk
Bulk import can edit ad group name, targeting, delivery schedule, bid and budget at ad group level, and Bulk Edit fields vary by campaign type and can include status, name, budget, bid, age, gender, schedule, creative, text and destination link. [M]

#### Delivery pacing
Accelerated delivery spends the budget faster but does not increase the total budget used. [M]

#### What to check when spend stops
Confirm the payment method is valid with no error notification, and check balance and notifications under Payments and Transaction in Tools. [M] The account balance and budget must be sufficient for a campaign to continue through a cycle. [M]

#### Common mistakes
- Setting the cap below recent CPA and then reading low spend as a creative problem. [I]
- Changing bid and budget together, which hides which change caused the result. [I]
- Judging an ad group too early; section 2.8 gives the platform's numbers.

Sources: F3, F11, F19, F31, F32, F33, F29, F28, F30, F34, F35, F36, F37, F38, F39, F43, F44, F45, F46, F47, F49, F50, F53, F58, F56, F57, F40, F66, F67, F68, F69, F65, F64, F113

#### Smart+ outperforming criterion
The Smart+ playbook gives one criterion for an outperforming creative as at least 10 conversions over the past 28 days. [M] The playbook text available does not say which report or setting uses this threshold beyond that statement.

Sources: F433

#### One statement of the bid strategy names and bid-change figures
**One statement of the bid strategy names and bid-change figures (checked 2026-12-18).** TikTok's pages name the strategies differently by date. The Available bidding strategies page (September 2026) lists two, Target cost per result and Maximum Results, and mentions Maximum Delivery in its Maximum results note; the glossary (November 2025) and the developer field `bid_type` use Cost Cap and Maximum Delivery for what read as the same two settings, so treat them as an older and a newer name. No page says "renamed" [M] [I]. Bid Cap is defined in the glossary (November 2025) and named for the Click goal of app install campaigns (July 2025). The 2026 strategy pages read do not name it and the API has only `BID_TYPE_CUSTOM` and `BID_TYPE_NO_BID`; no page says Bid Cap was removed, no 2026 page read covers the Click goal of app install, and Ads Manager was not read [M]. Lowest Cost and Highest Volume appear on pages without a definition, and no page read says they equal Maximum Results [M]. Stabilized CPA Delivery is a limited-availability mode of Maximum Results, not a separate strategy [M]. The Minimum ROAS bid: Help Center pages (February 2025) say to base it on the actual ROAS of the past 7 days; "about 80% of that" is from one blog page published on 26 June 2022 [M]. Bid changes: for app event optimization no more than 10% during learning and never over 50% (August 2026); for Smart+ Web up to 15% every 2 days after the first 7 days (April 2025); for Gross Revenue no more than 20% every 2 days after 3 days (February 2025); for Target Cost per Result with low budget use, raise the bid by at least 20% (August 2026), which is a minimum step and not a cap; for web VBO keep each budget edit within 50% and wait for another 20 campaign conversions or one day after each change (February 2025), and the Budget best practices page (August 2026) says within 50% of the previous budget after learning [M]. The auction pages also say not to raise a bid during the day above 5 times the bid at the start of the day, and to keep the ad group daily budget at least 20 times the bid (August 2026) [M]. These limits belong to different campaign types and no page reconciles them; when unsure use the smaller figure [I]. Full table and the toy arithmetic: [maths of each bid strategy](maths/bid-strategies.md).

Sources: F549, F550, F551, F552, F553, F554, F555, F556, F557, F558, F559, F560, F561, F562, F563, F564, F565, F546, F541, F566, F567

### 2.3 Value-based optimization for web

#### What it is and how it differs from volume optimization
Standard conversion optimization counts purchases: a 10-dollar order and a 200-dollar order are each one result. [**Value-based optimization**](14-glossary.md#value-based-optimization) (VBO) tells the platform to optimize toward the purchase value instead, so it favours people likely to place larger orders. [I] On the web it optimizes toward complete payment events. [M] Its bidding strategy is Highest Value or Minimum ROAS, chosen from what you enter in the bid box. [M]

The two strategies:
- **Highest Value** aims to fully spend the budget while bidding for the highest possible purchase value; it is the default when no Minimum ROAS is entered. With it, ROAS may fall as cost rises. [M]
- **[Minimum ROAS](14-glossary.md#minimum-roas)** aims to stay above the ROAS you set, but this is not guaranteed. If you set the value too high, delivery may stop and the budget may not be fully spent. [M]

Why: a ROAS floor limits the auctions the platform will enter to those it predicts will return at least that multiple, so a high floor shrinks the pool of qualifying auctions. Highest Value has no such limit, so it keeps spending on weaker auctions as it chases value. [I]

#### Eligibility
1. The account needs at least 20 attributed unique complete payment events with value and currency in any 7 consecutive days before web VBO becomes available. [M]
2. Purchase events must be sent back with value and currency parameters, using custom event parameters, the Events API or the TikTok Event Builder. [M]
3. The Google Analytics optimization option is separate: it is available to some advertisers with eligible Sales campaigns, does not support App campaigns or Website and app campaigns, appears only after Google Analytics is connected in Events Manager, and can take up to 24 hours to show in campaign creation after a successful connection. [M] At ad group level you choose the TikTok Pixel mapped to the connected Google Analytics property, and in the Google Analytics optimization section you confirm the data source is on. [M]

#### Steps to set up
1. Choose Sales as the advertising objective. [M]
2. In the website or optimization location section choose External website. [M]
3. Select Purchase as the optimization event. [M]
4. In Bidding & Optimization set the optimization goal to Value. [M]
5. To use Minimum ROAS, enter the ROAS you want to achieve; leave it empty for Highest Value. [M]
6. Placement can be selected as one or a combination of TikTok, Pangle and the Global App Bundle. [M]

#### How to set a minimum ROAS number
No page found gives a formula for choosing the number. What the pages give:
- Base it on the actual ROAS of the past 7 days for the same market and goal (Web VBO tips, February 2025). [M] One blog page published on 26 June 2022 adds "about 80% of that"; the Help Center pages give no percentage. [M] Worked example [I]: a last-7-day ROAS of 3.0 gives a floor of 2.4 under the 2022 rule.
- A brand test in Indonesia compared minimum ROAS bids across a 5x to 10x range and found 8x gave the most consistent and balanced results for that brand; it also compared low versus high floors and a floor versus Lowest Cost. [M]
- TikTok suggests lowering the minimum ROAS target for high-margin products. [M]
- Live Shopping guidance: reduce daily budget when GPM is low, or set a minimum ROAS target to protect ROAS. [M] (The page uses GPM without defining it in the material available.)

Worked example [I]: a product sells at 50 dollars and ad spend is 100 dollars a day. Minimum ROAS 4 means the platform aims for at least 400 dollars of attributed revenue per 100 dollars spent, about 8 orders (400 / 50). Break-even ROAS is 1 divided by the margin rate: a 25% margin gives break-even ROAS of 4 (1 / 0.25), so a floor of 4 aims at roughly no loss before other costs. A floor of 8 aims at 800 dollars per 100 spent, but its stricter filter may stop delivery, as the help page warns.

#### Results of the brand test
The brand ran 15 Video Shopping Ads using VBO for a month, aiming to test VBO with a minimum ROAS strategy, and recorded 8.8x overall ROAS and a 5.8% CTR. [M] The Smart+ playbook reports that catalog-powered creative assets gave +16 higher ROAS than traditional video alone (the unit is not stated) and that campaigns with 57 creative assets on average deliver 1.5x stronger ROAS. [M]

#### Common mistakes
- Setting the floor above what the account has achieved, which can stop delivery. [M]
- Treating the floor as a promise; the platform says it is not guaranteed. [M]
- Switching on VBO before the account has about 20 purchase events carrying values in a 7-day window. [M]

Sources: F12, F42, F86, F87, F88, F89, F90, F91, F92, F93, F94, F95, F105, F109, F110, F111, F112, F121, F122, F123, F124, F125, F126, F127, F136, F137, F148, F197, F383, F27, F562, F556, F555

### 2.4 Value-based optimization for app

#### What changes for apps
App VBO uses the same idea as web (optimize toward value, section 2.3) but the value comes from an in-app purchase or from ad revenue the app earns, and measurement runs through the TikTok SDK (software development kit, code added to the app) or a mobile measurement partner (MMP, a third-party service that attributes installs and events). [I] The VBO bid strategy is Highest Value or Target ROAS. [M] With Target ROAS you choose Day 0 ROAS or Day 7 ROAS and enter the ROAS to achieve. Day 7 campaigns take longer to reach stable delivery than Day 0 because value is measured over the 7 days after install. [M]

#### Eligibility and prerequisites
| Value source | Requirement |
|---|---|
| In-app purchase (IAP) | At least one unique purchase conversion event with value in the last 365 days on TikTok or TikTok Ad Network [M] |
| In-app ad revenue (IAA) | Real-time ad revenue postback to TikTok enabled on an MMP; the IAA D7 VBO solution unlocks after at least one ad revenue postback with value and currency is configured and detected [M] |

Only TikTok IAA D7 VBO currently unlocks automatically on Android and iOS, once the SDK and postback criteria are met. [M] The MMPs supported for in-app ad revenue VBO are Adjust, Airbridge, AppFlyer, Singular and Tenjin (spelling as on the page). [M] A different page lists AppsFlyer, Adjust, Kochava and Singular as supported MMPs for signal postback. [M] The two lists belong to different pages and features, and no page found reconciles them. [I]

#### Steps
1. Choose App promotion as the objective and App install or App retargeting as the promotion type. [M]
2. For iOS, toggle on the iOS 14 dedicated campaign and select iOS App. [M] Each registered iOS app can have at most 15 dedicated campaign IDs. A dedicated campaign that runs out of budget or expires stays in use. One that you manually pause or delete takes 72 hours to become available again after reset, and it becomes available only if you paused or deleted it manually. [M]
3. Under Select value choose Purchase value or Ad revenue value. [M]
4. For Android, if the option is available, turn on the Smart+ setting. [M]
5. For custom events (usable only in App Event Optimization campaigns): implement the TikTok App Events SDK first, choose the app under Optimization and bidding in the ad group, and note that an event missing from the Events list may not yet have met the conversion threshold. [M]

#### Mini games guidance (phased)
Phase one: run a D0 ad revenue VBO campaign on Highest Value for the first 3 to 5 days. Phase two: combine Highest Value and Target ROAS, using phase-one insights to set budget and bid. [M]

#### Other app notes
- Highest value bidding suits advertisers who want to fully spend the budget and focus on higher-value purchases. [M]
- EDR does not support App Event Optimization or Value Optimization ad groups. [M]
- Custom product pages for App promotion support Lowest Cost, Cost Cap and Highest Value (VBO only) bidding, work with Smart+ and the App install objective, and can be used globally. [M]
- Automatic Placement is on by default and gives the widest audience across TikTok and the Global App bundle. [M]
- Campaign details from Ads Manager are not shown inside the in-app Promote tool. [M]
- Scheduled Budget Change is on the Edit Ad Group page in the Budget and Schedule module. [M]

#### Common mistakes
- Choosing Day 7 ROAS and judging stability at day 2; value is only measured after 7 days. [M] [I]
- Expecting VBO before the postback is configured and detected. [M]
- Assuming one MMP list applies to every app feature. [I]

Sources: F13, F48, F55, F96, F128, F142, F143, F144, F145, F146, F147, F149, F150, F151, F152, F153, F154, F155, F157, F158, F159, F160, F161, F163, F165, F166, F299, F342, F364, F365, F16

#### Requirements before some goal types work
- **Attribution source optimization** (letting the system optimize toward conversions credited by a chosen measurement source): the help page requires a complete and active signal postback integration with TikTok (the measurement partner or SDK reports each conversion back to TikTok). The Events API (a server-to-server way to send events) is supported on Android and not recommended for iOS. [M]
- **Google Analytics optimization for web campaigns**: Google Analytics must already be connected to TikTok Events Manager and mapped to an eligible TikTok Pixel. [M]
- **Custom events for app campaigns**: the event must be posted back to TikTok successfully through a mobile measurement partner (MMP), the SDK or the Events API. TikTok recommends at least 6 creatives per custom-event campaign. [M]
- **Value-based optimization with ad revenue for apps**: a real-time impression-level ad revenue postback must be shared with the MMP so that value reaches TikTok. [M]
- **Value-based optimization for mini games**: create separate campaigns for each target market and data center, and include at least 10 unique creatives per campaign. [M]
- **Value-based optimization for websites**: the option to choose products from a catalog during ad creation is available only for Manual campaigns. [M]

If the required signal is not arriving, the system has no conversion or value data to optimize toward, so a Cost Cap or minimum ROAS goal cannot be met however the number is set. [I]

Sources: F434–F436, F443, F444, F476, F484–F486

### 2.5 Budget types and Campaign Budget Optimization

#### Daily budget and lifetime budget
A [**daily budget**](14-glossary.md#daily-budget) is the amount you let a campaign or ad group spend each day. A [**lifetime budget**](14-glossary.md#lifetime-budget) is the most you will spend over the whole scheduled run. [M] A campaign budget is a set amount you are willing to spend, and the campaign stops running when it reaches it. [M]

| | Daily budget | Lifetime budget |
|---|---|---|
| What it caps | Each day's spending; choose it if you want a daily cap [M] | Total spending; the amount is spread across the whole scheduled period, so daily spend varies [M] |
| When it runs out | The day's delivery ends | Delivery pauses until more budget is added [M] |
| Control it gives | More control over each day's spending [M] | More control over total spending [M] |
| Ad group minimum | More than 20 USD per day [M] | 20 USD multiplied by the scheduled days [M] |

Worked example of the lifetime minimum: a 31-day schedule requires an ad group budget of at least 620 USD (31 x 20), which the help page gives as its own example. [M] Campaign-level daily and total budgets must each exceed 50 USD. [M] The pages say a minimum budget is needed for the ad to keep delivering continuously. [M]

Rules that fix the structure:
- After a campaign is published, the budget type cannot be changed at campaign or ad group level, and you cannot switch between daily and lifetime. [M]
- If the campaign uses a daily budget, its ad groups must also use a daily budget. If the campaign uses a lifetime budget, ad groups may use either. [M]
- To balance spending, one help page suggests copying the ad group and switching its budget from lifetime to daily. [M]

#### How much a daily budget actually spends
Daily spend is not exactly your number. The platform says it does not always spend close to 100% of the budget, to avoid overspending. [M] Daily spend will not exceed 125% of the highest daily budget for that day. [M] With a 50 dollar daily budget the average is 50 dollars a day and the most in a calendar week is 350 dollars. [M] On a single day the cap is 62.50 dollars (50 x 1.25). [I]

If you change a daily budget mid-week, spending adjusts using the new amount and the remaining data, and spending before and after the change is treated independently. [M] A change made mid-day is prorated and aimed at the rest of that day, as a target and not a guarantee. [M] Dynamic Daily Budget is available at campaign and ad group level when no campaign budget is set, or when a daily or lifetime campaign budget is chosen. [M]

#### How big should the budget be
The help pages give several multiples of cost per result. They apply to different campaign types and are not interchangeable.

| Situation | Starting budget guidance | Worked number [I] |
|---|---|---|
| Custom events for app (as of November 2026) | Daily budget at least 10 times business-as-usual CPA when CPA is under 200 dollars, or 5 times when over 200 [M] | CPA 15 dollars: at least 150 dollars a day. CPA 250: at least 1,250 |
| TikTok Shop Purchase | At least 10 times target CPA [M] | Target CPA 20: 200 dollars a day |
| Entertainment advertisers (promotion campaign settings) | Daily at least 200 USD (1,000 for optimal results) and more than 10 times the 7-day trailing average CPA [M] | CPA 30: more than 300 a day |
| Each ad group in a CBO campaign | At least 5 times target CPA [M] | Target CPA 20: at least 100 per ad group |
| Mini games (value-based) | Initial daily budget 300 times the CPA (Active) per ad group, minimum 100 dollars per ad group [M] | CPA (Active) 1.00: 300, since the minimum of 100 is lower |
| Product shopping ads, Highest Gross Revenue | 50 dollars or 20 times the expected cost per purchase [M] | Expected cost 10: 200 |

The pages disagree in scope rather than in value: the custom-events rule carries no 200-dollar minimum, while the entertainment page does set one for entertainment advertisers. [M] Which applies depends on the vertical and the page the campaign falls under.

#### Campaign Budget Optimization (CBO)
**What it is.** [**Campaign Budget Optimization**](14-glossary.md#campaign-budget-optimization) (CBO) means you set one budget at campaign level and the platform divides it among the ad groups. [M] Smart+ with CBO automatically shifts spend toward the best opportunities. [M] With CBO you can also set a spend target per ad group and the system works to hit it. [M]

**Why use it.** Without CBO you set a budget and a bid per ad group (the Ad Group Budget option) and you decide how money is split. [M] With CBO the platform decides, which helps when ad groups are similar and you cannot predict the winner. [I] No page found describes the rule by which CBO allocates between ad groups.

**Settings fixed by CBO.**
| Item | Rule |
|---|---|
| Bid strategy | Maximum Results or Target Cost per Result [M] |
| Delivery type | Always Standard, cannot be changed [M] |
| Objectives supported | Video View, Traffic, Catalog Sales, Lead Generation, Community interaction, App Promotion, Website Conversions, Reach [M]; the copy a campaign page (November 2025) lists catalog sales among "sunset" objectives, in a sentence that also names app install and conversion, which other pages keep as current objectives; the page does not define sunset; the catalog ads page (October 2026) runs Catalog Ads under the Sales objective; no page read gives a sunset date [M] |
| Optimization | All ad groups must use the same optimization goal and optimization setting [M] |
| Budget | Daily or lifetime; all ad groups share it [M] |
| Budget sum | The undated Smart+ playbook PDF says the campaign budget should equal the total of the ad group budgets under it [M]; the CBO page says all ad groups share one campaign budget [M]. The Copy a campaign page is about duplication only: when CBO is turned on during duplication, ad group budgets are removed [M]. No page found gives a general rule for per-ad-group budgets under CBO. When unsure, set the campaign budget. [I] |

**How many ad groups.** CBO needs at least 3 to 5 unique active ad groups, each with 2 to 3 unique creatives. It does not work when only one ad group is active. [M]

**Steps to turn it on.**
1. In campaign setup, switch Campaign budget optimization on (it is an on/off toggle, like Create split test). [M]
2. Select Campaign budget as the budget strategy and choose a daily budget at campaign level. [M]
3. Give each ad group at least 5 times target CPA of budget room. [M]
4. Keep all ad groups on the same optimization and bid strategy. [M]
5. Avoid dayparting (restricting delivery to certain hours of the day) while CBO is on. [M]
6. Wait at least 3 days or at least 50 conversions before new CBO adjustments, and keep each adjustment within 30% of the current daily budget. [M]

**Copying a campaign.** When CBO is turned on during duplication, ad group budgets are removed and all ad groups must share the same optimization location and bid strategy. When it is turned off during duplication, the campaign budget is removed and ad group budgets must be set. [M] Duplicating a campaign creates an auto-save draft instantly. [M] Duplicate is not available for the Product Sales objective and for sunset objectives such as app install, conversion, catalog sales and shop purchase. [M]

**Budget scheduling placement.** With CBO, the schedule toggle is at campaign level; without CBO, at ad group level. [M]

**Delivery estimates.** The estimated delivery results (EDR) for budget cannot be shown when the ad group does not use a daily budget, uses CBO, has a budget higher than its campaign budget (it should be lower), changed budget that day, or uses a scheduled budget. [M]

#### Structure recommendations
- Consolidate budgets, creatives and audiences into one campaign and one ad group where possible. [M]
- Use a 1-1-N structure: one campaign, one ad group and multiple assets, with different creative types in different asset groups. [M]
- Keep asset groups as unique as possible. [M]
- Use CBO and an appropriate daily budget. [M]
- Guided creation for new ad accounts offers budget packs that show an estimated daily budget, expected performance and a recommended duration. [M]
- Promote users who integrate gain ad-group-level budget management and access to CBO; funds are shared between Ads Manager and Promote. [M]

#### Funding problems that look like budget problems
- With automatic payment, leftover cash balance can only pay an existing invoice, not fund ad spend. [M]
- With auto balance allocation ads may stop at the pre-set limit; adjust the budget cap or raise the account budget. [M]
- After adding funds or changing budget settings, ads may take time to resume. [M]
- If an ad group has two purchases, do not judge it yet. [M]

#### Bulk edits
Bulk import can edit the campaign name and campaign budget at campaign level. Do not change the Campaign ID, Ad Group ID or Ad ID fields or the edit will fail. [M]

#### Common mistakes
- Using CBO with one active ad group; it does not work. [M]
- Giving ad groups less than about 5 times target CPA. [M]
- Reading a day that spends 125% of budget as a fault. [M]
- Ending a lifetime budget early because daily spend varies. [M]

Sources: F7, F10, F51, F114, F115, F167, F168, F169, F170, F171, F172, F173, F174, F176, F177, F178, F179, F180, F181, F182, F183, F184, F185, F186, F187, F188, F189, F190, F198, F199, F200, F201, F202, F205, F206, F207, F208, F209, F210, F211, F212, F213, F215, F216, F217, F218, F219, F220, F221, F222, F223, F224, F225, F226, F227, F228, F229, F230, F231, F232, F233, F234, F237, F242, F326, F327, F334, F335, F8, F106, F235, F239, F240, F563

#### Why a budget may not be spent: the account balance
A **daily budget** (the most a campaign may spend per day) is only a ceiling. Money must also exist in the account. The platform's help pages say that if ads are not spending, the first check is whether the account balance has fallen to $0. They also say to add money when the balance drops below three days of average spending. [M] With monthly invoicing (the platform bills later instead of drawing down a prepaid balance), the account must still have enough credit balance. [M]

Worked example [I]: a campaign averages $200 of spend per day. Three days of average spending is 3 x $200 = $600, so a balance under $600 is the point at which the platform advises topping up. A common mistake is to raise the daily budget while the balance is nearly empty: the budget rises but delivery stops when the balance reaches $0.

Shopping ads have a related delivery tip: keep at least one active campaign that uses All Products, to maximize the chance that the ad is shown. [M]

Sources: F448–F450, F487

#### Copying and editing campaigns when scaling in bulk
Copying a campaign is one way to test a new budget or bid without changing the original. The help pages set these limits: the duplicate feature is available for Auction and Reach and Frequency ads; campaigns with more than 20 ad groups, drafted campaigns and deleted campaigns cannot be duplicated; livestreaming ad groups are skipped (only the other ad groups are copied); and a campaign with split-test ad groups can be copied but publishes as a normal campaign with no split test. [M] Bulk Edit can update up to 200 campaigns, ad groups or ads at once. [M] Deleting required fields, deleting columns or changing headers in an exported bulk import file prevents it from importing. [M]

Sources: F451–F455, F468, F469, F488

#### Dynamic daily budget, CBO and the pace setting
**Dynamic daily budget.** The developer documentation defines it as the average daily budget over a week: daily cost will not exceed 125% of the average and weekly cost will not exceed 7 times it. [M] The Help Center says the week runs from Sunday to Saturday, that a day can spend up to 25% more where delivery is better, and gives 50 USD as its example (daily spend 37.50 to 62.50 USD, at most 350 USD a week). [M] It is generally available for Traffic, App Promotion, Web Conversions, Lead Generation and Product Sales (Video Shopping Ads only), and allowlist-only for Reach, Video Views and Engagement. [M] With CBO on, the campaign budget can be total, dynamic daily or daily, and the ad group budget settings are ignored. [M]

**CBO split.** The pages say it is normal for most of a CBO campaign's spend to come from one or two ad groups, because budget goes to predicted better performers. [M] They give no allocation rule. In the developer documentation the pace setting is ignored with CBO on and set to smooth. [M] The arithmetic of the caps and a toy allocation, labelled as theory and illustration, are on [the auction and pacing page](maths/auction-pacing.md). [I]

Sources: F516, F517, F518, F519, F520, F521, F522, F523, F524

### 2.6 Smart+ budget strategy and scheduling

#### How Smart+ handles budget
Smart+ is TikTok's AI-powered campaign solution with optional manual controls over targeting, creative, placements and budget. [M] The pages for the individual Smart+ types disagree on placements: the Smart+ Lead, App, Traffic and Web pages say Smart+ campaigns do not allow selecting placements and default to automatic placement; to exclude TikTok or Pangle you must use a non-Smart+ campaign (read 2026-12-05). [M] No page reconciles this with the overview's "optional manual controls over placements"; plan on automatic placement in Smart+ and see module 03 sections 2.2 and 2.3. [I] You choose a daily or lifetime budget and decide which budget decisions the system manages. [M] It is built for the objectives grow sales (with or without catalog), drive app engagement and generate quality leads. [M] Campaign setup offers three types: Manual, Search or Smart+. [M] TikTok reports that fully automated Smart+ campaigns had 2.3x higher incremental ROAS, 2.2x more unique buyers and 35% average time savings versus Smart+ campaigns with manual optimization. [M] Use one country per Smart+ campaign. [M] The platform also recommends keeping Automatic Placement on. [M]

When a Smart+ campaign underperforms, the platform suggests a new one with differentiated creatives; if the earlier recommendations were already tried, add at least one new creative to the existing campaign or ad group. [M] Smart+ limits: up to 30 ad groups per campaign, 30 asset groups per ad group and 50 creatives per asset group. [M]

The recommendation usage score runs from 0% to 100% and drives the recommendations shown for upgraded Smart+ campaigns. [M]

#### When to raise the budget
| Source on the help pages | Trigger | Size |
|---|---|---|
| Smart+ playbook | Campaign or ad group outperforming | Raise daily budget by 20% or more [M] |
| Shop product ads | Recent budget utilization above 80% and performance satisfactory | Not given in the same line [M] |
| Mini games | Daily targets met and more than 70% of the daily budget used | Increase by 20% [M] |
| Smart+ playbook | Scaling potential: budget utilization below 30% for Web or 60% for App and Lead | Part of the platform's definition of scaling potential [M] |

Budget utilization is spend divided by budget. A campaign that spent 85 of a 100-dollar daily budget has 85% utilization. [I] Raise the budget only after the outperforming criteria (section 2.2) are verified. [M]

#### Budget scheduling (planned increases)
**What it is.** Budget scheduling raises a campaign's daily budget during periods you choose, for example a sale weekend. It does not override TikTok's standard optimization and delivery models. [M]

**Where it works.** Only for the Sales objective, Smart+ type, daily budget, and Website, App, or Website and App destinations. It cannot be used with a lifetime budget. An active Smart+ Sales campaign is required. [M]

**Steps.**
1. Open the campaign (CBO on) or ad group (CBO off) and switch on Schedule budget increase. [M]
2. Add a period and choose either a fixed dollar amount added to the daily budget or a percentage increase. [M]
3. Confirm; the campaign budget then increases automatically in the scheduled periods. [M]
4. You can set up to 10 non-overlapping periods, up to three months in advance. The maximum increase is 8 times the base daily budget, which the page also states as 800%. [M]
5. Turning off the main toggle cancels all planned increases. If today's spend already exceeded the base budget the toggle or an active schedule may not be removable. [M]

Significant budget changes may still send an ad group back into the learning phase. [M] Only budget schedules set for a future date can be edited, and an edited budget must be higher than the amount already spent. [M]

**Scheduled Budget Change (a separate feature).** In the Ad Group List the pencil icon in the budget column opens the setup box. A scheduled ad group budget change takes effect about 12:00 AM the next day in the account time zone. To raise the budget on Saturday, schedule the change on Friday before 11:55 PM; next-day changes cannot be scheduled between 11:55 PM and 12:00 AM. A scheduled budget is edited via the pencil icon next to its notification. [M] The account time zone setting decides when it takes effect. [M]

#### Safe Budget Increase
Safe Budget Increase adds extra daily budget to a maximum results campaign, with a target cost per result for that extra spend. The extra is used only when performance supports scaling within that target. [M] The Increase budget by field sets the maximum extra daily budget. [M] Supported objectives include App Promotion, Lead Generation and Sales. [M]
- With CBO for App Promotion or Lead Generation, turn off Goal-based budget increase before enabling it. [M]
- It does not work with scheduled budget increases or automated rules that change budget. [M]
- If you already spent above base budget that day some changes wait until the next day. [M]
Worked example [I]: base daily budget 200, Increase budget by 100, target cost per result 15. The system may spend up to 300 that day but only on the extra 100 while it expects results at or under 15.

#### Smart+ protection incentive (bid protection)
The help pages call this the Smart+ incentive; it works as a [**bid protection**](14-glossary.md#bid-protection): if the first three days cost more per result than your target by a set margin, you receive ad credit. [I]

| Condition | Rule |
|---|---|
| Objectives | Web Conversions, App Promotion (Android or iOS) and Lead Generation [M] |
| Regions | Those shown as Global in Ads Manager [M] |
| Coverage period | First three full consecutive days after activation [M] |
| Minimum run | At least 3 full consecutive days from first impression [M] |
| Minimum results | At least 15 conversions in the coverage period [M] |
| Cost Cap trigger | Actual CPA over the first 3 days above 1.2 times the Cost Cap bid [M] |
| ROAS trigger | Actual spend over the first 3 days above 1.2 times target spend [M] |
| Disqualifiers | Decreasing campaign or ad group budget, or changing ad group minimum budget [M] |
| Change limits | Bid for at most 1 ad group and targeting for at most 1 ad group; creative changes unlimited and Smart+ budget changes unlimited [M] |
| Level | Sales-objective incentives are calculated at campaign level [M] |

**Worked example from the help page (Cost Cap).** Cost Cap bid 10 dollars, actual CPA 18, 25 conversions: 18 is above 12 (1.2 x 10), so the trigger is met. Expected spend is 250 (25 x 10), actual is 450 (25 x 18), and the ad credit is 200, which is the page's stated result. [M] [I]

**ROAS version.** The page states credit as expected spend minus actual spend, where expected spend is conversion value divided by the ROAS bid. Its example: ROAS bid 2, conversion value 100, actual spend 80, so expected spend is 50. [M] The example stops at expected spend; overspend here is 30 (80 minus 50). The wording as written would give a negative number, so confirm the sign convention on the live page before relying on it. [I]

#### Common mistakes
- Cutting the budget in the first three days, which disqualifies the incentive. [M]
- Counting fewer than 15 conversions and expecting credit. [M]
- Using Safe Budget Increase together with scheduled increases or budget rules. [M]
- Scheduling a next-day change after 11:55 PM. [M]

Sources: F14, F15, F59, F60, F61, F63, F130, F131, F132, F133, F175, F214, F243, F244, F245, F262, F263, F264, F265, F266, F267, F270, F271, F272, F273, F274, F276, F277, F278, F279, F280, F281, F282, F283, F284, F285, F286, F287, F288, F289, F295, F341, F343, F344, F345, F358, F359, F360, F361, F362, F363, F366, F367, F395, F164, F167, F238, F241, F247, F248, F421, F4, F235, F236, F582, F583, F584

### 2.7 GMV Max budget and ROI settings

#### Where GMV Max sits
GMV (gross merchandise value) is the total sales value of orders. GMV Max is the TikTok Shop campaign type that optimizes for it. From July 2025 GMV Max is the default and only supported campaign type for TikTok Shop Ads. [M] Product Shopping Ads are available to all TikTok Shops sellers in Indonesia, Malaysia, the Philippines, Singapore, Thailand, Vietnam, the US and the UK. [M] Product level reporting shows Purchases (Shop), Gross revenue (Shop) and Average order value (Shop), and can be filtered by Ad Account ID, SPU ID, SPU Name, Campaign ID and Campaign Name. [M] In one help-page example the campaign report shows 2 purchases totaling 92 dollars for the same activity that the product report splits by product. [M]

Evaluate results only after 10 to 20 purchases. After a budget increase, watch ROAS for 2 to 3 days to see whether it stabilizes. [M]

#### Auto budget increase
**What it is.** When ROI targets are met, the platform raises the campaign budget on its own during the day, so a campaign with demand is not stopped by its daily cap. [M] [I] **ROI** (return on investment) here is the ratio the campaign targets; the exact definition is on the Shop pages and is used as GMV divided by spend in the formula below. [I]

**The rule.**
- The first increase sets the campaign budget to the daily budget plus 50% of the daily budget. Each further increase adds another 50% of the daily budget to the previous campaign budget. [M]
- It raises the budget by 50% up to 10 times in the same day. [M] The increased budget resets to the original daily budget the next day. [M]
- It applies only when ROI targets are met. [M]
- It is switched on or off in the Optimization Goal; the daily increase rule cannot be changed. [M]
- Auto budget increase and Promotion Day can be on at the same time. [M]
- Before turning it on or off, the daily budget must be greater than current cost times 1.05. [M]

**Worked example [I].** Daily budget 200. After the first increase the campaign budget is 300 (200 + 100). Second, 400. After 10 increases the ceiling that day is 1,200 (200 + 10 x 100). The next day it is back to 200. To switch it on while 190 has been spent, the daily budget must exceed 199.50 (190 x 1.05), so 200 passes.

**Decision it drives.** Turn it on for a campaign that regularly hits its cap while ROI is on target, remembering the extra spend is capped at the rule above. [I] Turning it off stops increases. [M]

#### Growth autopilot and ROI protection
**What it is.** Growth autopilot is a Product GMV Max feature that optimizes product sales over a 7-day cycle. [M] It needs three settings: a 7-day ROI target, a 7-day budget and a Growth Investment setting; you must pick a Growth investment tier from the options offered. [M] The 7-day budget funds ROI-protected delivery, while Growth investment funds extra exploration for more growth opportunities. [M] After each cycle ends, the campaign automatically starts the next 7-day cycle. [M]

**Availability.** Only some advertisers in selected markets. It supports product-level campaigns, not livestream campaigns. [M]

[**ROI protection**](14-glossary.md#roi-protection) applies to eligible 7-day cycles when performance falls below the protection threshold. [M] It applies only when stability conditions are met and the final 7-day ROI is below the threshold. [M]

**How compensation is decided.**
1. Final 7-day ROI at or above 90% of the target: no compensation. [M]
2. Below 90% of target and the campaign stayed eligible: compensation is calculated. [M]
3. Compensation = 7-day spend minus (7-day GMV divided by (target x 0.9)) minus Growth Investment, and never below zero. [M]

**Worked example from the help page.** 7-day budget 1,500, Growth Investment 100, 7-day ROI target 5; spend 1,200, GMV 4,500. Threshold is 4.5 (5 x 0.9). Final ROI is 3.75 (4,500 / 1,200), below it. Compensation is 1,200 - 4,500 / 4.5 - 100 = 100, the page's stated result. [M] [I]

Two further cases [I] with the same budget and target:
- GMV 5,400 on spend 1,200: ROI 4.5, equal to the threshold, so no compensation.
- Spend 1,000, GMV 4,200: ROI 4.2 is below 4.5, but 1,000 - 4,200 / 4.5 - 100 = -33.33, so compensation is 0. [M] [I]

**Eligibility conditions (a campaign loses eligibility for the cycle if any occurs).**
| Event | Effect |
|---|---|
| Pausing or terminating the campaign | Loses eligibility [M] |
| Changing the 7-day ROI target during the cycle | Loses eligibility [M] |
| Editing campaign products during the 7-day cycle | Loses eligibility [M] |
| A daily budget so low it hits the budget cap, or hitting the cap from low account balance | Loses eligibility [M] |
| Budget adjustments | One adjustment on the first day of the cycle may be exempted; further adjustments may remove eligibility [M] |
| Insufficient account balance and budget to keep delivering through the cycle | Does not qualify [M] |
There is no minimum order threshold for compensation. [M] Keep settings unchanged during the 7-day window. [M] The cycle report shows the 7-day budget, spend, Growth Investment spend, GMV and ROI achievement for each cycle. [M]

#### Live shopping budgets
GPM can differ between LIVE hosts and livestream periods depending on host engagement and other factors. Increase the daily budget when GPM is high; reduce it when GPM is low, or set a minimum ROAS target. [M] About 40 conversions per TikTok Shop are needed to exit the learning phase, and the page suggests setting the entire campaign budget at 40 times the historical average CPA to do so. [M]

#### Common mistakes
- Editing products or the ROI target mid-cycle and expecting compensation. [M]
- Setting the 7-day budget so low the cap binds. [M]
- Treating the protection as covering Growth Investment spend; it is subtracted in the formula. [M]

Sources: F40, F41, F97, F98, F99, F100, F101, F102, F103, F104, F105, F112, F191, F192, F193, F194, F195, F196, F203, F204, F208, F300, F301, F302, F303, F304, F305, F306, F307, F308, F309, F310, F311, F312, F313, F314, F315, F316, F317, F318, F319, F321, F324, F325, F346, F347, F348, F349, F350, F351, F354, F355

#### Protection and compensation programs need an uninterrupted campaign
For GMV Max (the TikTok Shop campaign type that automates budget and bidding for sales value), the help page on ROI protection and compensation rules says a campaign must not be stopped, paused or terminated during the 7-day cycle to qualify. Its worked example gives a compensation of 100 only when the campaign was not paused or terminated during the cycle. [M] The practical consequence: pausing a campaign midweek for a creative or budget change can remove it from protection for that cycle.

A similar condition appears for incentive ad credits (credits granted by an offer): the campaign must stay live for the whole coverage period. The credits can only be used in the same ad account, cannot be withdrawn or transferred, and can be revoked for unusual behavior, fraud or terms violations. [M]

Sources: F439, F440, F490–F492

#### Daily ROI protection, what the ROI counts, and recommended ROI and budget (checked 2026-12-18)

**Daily ROI protection** is separate from the 7-day Growth autopilot compensation above. Its page (last updated December 2026) gives the ad credit as total cost minus total gross revenue divided by (daily ROI target times 0.9), for a day on which the ROI is below 90% of the daily target and the campaign has more than 20 daily orders [M]. TikTok's example (targets 10 and 5, revenue 200 and 100, costs 10 and 50) gives a daily target of 7.5 and a credit of 15.56 [M]. Raising the Target ROI by hand, or lowering it more than once, voids the day for Product GMV Max, and more than 2 manual adjustments void it for LIVE GMV Max; pausing, deleting, editing products and Max delivery also exclude the day [M]. Unlike the 7-day formula, the daily one has no Growth Investment term [I].

**What the ROI counts.** ROI is gross revenue divided by cost; gross revenue is the customer payment minus sales taxes, with platform discounts worded as added back on the gross revenue page and the Product GMV Max reporting page and as removed on the shop ads reporting page and the Maximize Net Sales page (no page reconciles them; check how your own report defines the figure) [M] [I], and for Product GMV Max it counts paid and organic orders attributed to the campaign [M]. The reporting page does not say how refunds are treated; the Maximize Net Sales goal counts revenue after refunds [M].

**Recommended ROI and budget.** Recommended ROI is historical non-LIVE GMV divided by historical ad cost, and the recommended budget is 2 times historical non-LIVE GMV divided by the ROI target; keep each ROI setting for at least three full days [M]. A lower target therefore gives a higher recommended budget [I]. The recomputations are in [maths/gmv-max-smart-plus](maths/gmv-max-smart-plus.md).

Sources: F568, F569, F570, F571, F572, F573, F574, F575, F576, F577, F578, F580, F581

### 2.8 Learning phase and budget changes

#### What the learning phase is
The [**learning phase**](14-glossary.md#learning-phase) is the early period in which the delivery system has too few results to predict who will convert, so delivery is less stable. [I] The platform's Smart+ and campaign pages treat passing it as a goal: follow recommended daily spending and use value-based or purchase optimization goals across 3 or more ads. [M]

Thresholds the pages give:
| Context | Conversions to exit learning |
|---|---|
| General auction conversion campaigns (troubleshooting page, Smart Performance, Smart+ App, app value-based optimization, automotive) | About 50 conversions in 7 days [M] |
| CBO campaign (learning defined at campaign level) | 50 installs or 20 deeper-funnel results; another 50 or 20 after each campaign adjustment [M] |
| Search Ads web conversion campaign | Over 20 conversions in the first week [M] |
| TikTok Shop live shopping | About 40 per TikTok Shop [M] |
| Flight shorter than 7 days (promotion campaign settings) | Aim for 25 conversions as fast as possible [M] |
| Volatility (Learning Phase page, June 2026) | Usually starts to decline after about 25 campaign results or 7 days; not a count for passing [M] |

Among the pages read, "Learning Limited" is found only on practitioner pages; no TikTok page read names such a status. [I] An earlier version of this table called 50 practitioner-only and gave 25 to 40 as the official figures; the TikTok pages above state 50, so that was wrong.

Minimum evaluation: with product shopping ads, evaluate results after 10 to 20 purchases, not earlier. [M]

#### What edits reset learning
| Change | What the pages say |
|---|---|
| Significant budget change | May send an ad group back into the learning phase [M] |
| Negative adjustments during learning | Avoid them [M] |
| Pausing, reducing budget, lowering bid or changing targeting in the first 7 days | Do not [M] |
| Many variable changes at once | Minimize them to isolate the Smart+ impact [M] |
| Budget or bid edits the platform defines as insignificant | No page found gives a number that does or does not reset; the pages say only "significant" |

[**Scaling**](14-glossary.md#scaling) means increasing spend while holding cost per result or ROAS. Using increases that are too large is the usual cause of a reset. [I]

#### A safe step size per the platform
- Per the platform's budget page (July 2026): during the learning phase raise the campaign budget by no more than 40% per adjustment; after it exits no more than 30%; adjust no more often than every two days. [M]
- CBO page: wait at least three days or 50 conversions before new adjustments and keep each within 30% of the current daily budget. [M]
- Shop product ads: with Highest Gross Revenue bidding raise budget 30% at most once a day and observe ROAS for 2 to 3 days. [M]
- Smart+ playbook: raise the daily budget by 20% or more when outperforming. Mini games: 20% when targets are met and more than 70% of budget is used. [M]
- Bidding best practices page: for Maximum Results after learning (conversion events only), raise the ad group budget by at least 20% at a time; this is a minimum step, not a maximum, so it is not a cap that the 30% maximum for the campaign budget contradicts (different budget levels). [I]
- Budget best practices page (August 2026): in a conversion campaign optimized for conversion make no budget change until it passes learning; after it, keep the budget within 50% of the previous budget. [M]
The numbers differ because they come from different pages for different campaign types. [I] When unsure, use the smaller figure: the 30% cap after learning, and no change in the first days of a conversion campaign. [I]

#### Worked week [I]
Setup: Cost Cap target CPA 20, daily budget 100 (5 times CPA, the per-ad-group figure for CBO).
| Day | Action | Reasoning |
|---|---|---|
| 1 | Launch at 100; change nothing | No pause, budget cut or targeting change in the first 7 days |
| 3 | Utilization 90%, CPA near 20, in learning: raise by 40% at most, to 140 [I] | Two days since launch; cap during learning is 40% |
| 5 | Two days later; raise 40% at most to 196 [I] | Same rule; no more often than every two days |
| 7 | Exit learning (about 50 conversions in 7 days for a general conversion campaign [M]; other campaign types differ, see the table above) | Check CPA before raising |
| 9 | Raise 30% at most, to 254.80 | After exit the cap is 30% |
Whether to use every step depends on whether CPA stays near target; stop raising if it rises. [I]

#### Budget scheduling and the learning phase
Large planned increases through budget scheduling (up to 8 times the base) can still trigger learning. [M] Scheduled changes for the next day cannot be made 11:55 PM to 12:00 AM. [M]

Auto budget increase raises the daily budget by 50% up to 10 times in one day, only when ROI targets are met. [M] It is a separate mechanism from the manual step sizes above, and no page found says whether its intraday increases reset learning. [I]

#### Lead times and setup notes
- Out of Phone campaigns need 3 to 4 weeks of activation after a signed IO (insertion order); retail pop-ups may need 6 to 8 weeks. Search Hub setup needs lead time for review, pricing, assets and delivery. [M]
- An ad can be turned off before publishing so that it does not deliver while it still moves past draft mode for review. [M]
- Attribution window: include at least a 1-day view in attribution window settings. [M]

#### Common mistakes
- Making several small edits in one day, which behaves like one big edit. [I]
- Reading a day-two result as a verdict. [M]
- Taking a practitioner no-increase rule as the platform rule; the platform allows capped increases. [M]

#### One statement of the thresholds and step sizes
**One statement of the learning-phase thresholds (checked 2026-12-18; the statistics are on the [learning-phase statistics page](maths/learning-phase-stats.md)).** TikTok's pages give result counts by context and no single rule. About 50 conversions in 7 days is the figure for judging and passing in general conversion campaigns (the troubleshooting page, Smart Performance, Smart+ App "up to 50", app value-based optimization, the automotive page) [M]. For a CBO campaign, learning is defined at campaign level; the CBO FAQ page says to expect stable performance after 50 campaign results for Installs and 20 for deeper-funnel objectives, and to wait for another 50 or 20 conversions after each campaign adjustment, while the CBO page itself says to wait at least three days or at least 50 conversions before new adjustments; the two pages word it differently [M]. A Search Ads web conversion campaign aims for over 20 conversions in the first week [M]. About 25 campaign results or 7 days is where volatility usually starts to decline (the Learning Phase page, June 2026), and 25 conversions is the aim for flights shorter than 7 days [M]. About 40 conversions per TikTok Shop is the LIVE shopping figure, with a campaign budget of 40 times the historical average CPA (a page last updated March 2026, which says GMV Max is now the only supported TikTok Shop Ads campaign type, so it may be superseded) [M]; this is not the 40% budget step. The number 10 is stated as a conversion count once, in "enough budget to pass the Learning Phase and get 10 conversions"; the same page gives the budget to reach 50 conversions as 10 times the target CPA [M]. No page says one of these is the rule for every campaign type, and none of the pages read names a "Learning Limited" status; among the pages read, that label is found only on practitioner pages [I]. For a conversion campaign, 50 conversions in 7 days is the figure the most pages state, so use it as the planning figure when no page covers your type [I].

**One statement of the budget step sizes (checked 2026-12-18).** About Budget (July 2026): during learning raise the campaign budget by no more than 40% per adjustment, after learning no more than 30%, and no more often than every two days; it gives no limit for decreases [M]. Budget best practices (August 2026): in a conversion campaign optimized for conversion, no targeting, bid or budget change until it passes learning; after learning keep the budget within 50% of the previous budget; wait at least 2 days between changes [M]. Best practices for bidding strategies (August 2026): for Maximum Results, conversion events only, after learning, raise the ad group budget by at least 20% at a time, which is a minimum step and not a cap [M]. CBO budget adjustments: within 30% of the current daily budget [M]. Value-based optimization for web: within 50% per change [M]. The "at least 20%" (ad group budget, Maximum Results) and "no more than 30%" (campaign budget, About Budget) figures are for different budget levels and are not shown to conflict [I]. The 40% during learning against "no budget change until it passes", and the 30% against the 50% after learning, do differ and no page says which wins [I]. When unsure, use the smaller: no budget change in the first days of a conversion campaign, then no more than 30% per adjustment, no more often than every two days [I].

Sources: F525, F526, F527, F528, F529, F530, F531, F532, F533, F534, F535, F352, F536, F350, F351, F537, F538, F539, F540, F541, F542, F543, F544, F545, F220, F546, F547, F548, F219

Sources: F45, F108, F339, F340, F343, F344, F345, F346, F347, F350, F351, F352, F354, F355, F356, F54, F52, F384, F367, F219, F220, F175, F214, F9

### 2.9 Attribution source optimization

#### What it is
When someone installs an app or buys after seeing an ad, two systems can record it: TikTok's own measurement (through its SDK or event API) and a third-party mobile measurement partner (MMP). **Attribution Source Optimization** lets you choose which of these records the campaign optimizes toward. [I] Final optimization results stay aligned with the attribution source you select. [M] It matters for bidding because the bid strategies in section 2.2 and 2.4 steer toward whatever count of results the chosen source reports. [I]

#### When it applies
- It requires the App Promotion objective (App Install or App Retargeting) and the upgraded Smart+ campaign type; it works only for campaigns in the upgraded Smart+ experience. [M]
- It is available on Android and iOS for all placements: TikTok, Pangle and Global App Bundle. [M]
- Supported optimization goals are Install, In-app Event or VBO, and supported strategies are Cost Cap, Max Delivery, Highest Value or target ROAS. [M]
- Supported MMPs for signal postback are AppsFlyer, Adjust, Kochava and Singular; Airbridge, Branch and Tenjin are not yet supported and support is planned. [M]
- If the Campaign budget option is used, attribution and data source must be identical for every ad group in the campaign. [M]

#### Setup steps and rules
1. Create the campaign with App promotion as objective and App install or App retargeting as promotion type. [M]
2. The attribution and reporting data source menus appear only after TikTok has received signal postbacks. [M]
3. Choose the attribution source and data source by platform:
| Platform and situation | Required choice |
|---|---|
| Android, choose MMP attribution | Data source is set to MMP signals automatically [M] |
| Android, signals only from the SDK or eAPI | SAN attribution must be the attribution source [M] |
| iOS, signals only from an MMP | MMP attribution must be the attribution source [M] |
| SKAN reporting (Apple's install attribution framework) | TikTok recommends the default: attribution and data source both set to the MMP [M] |
The pages used the abbreviation SAN without expanding it in the material available. [I]

#### Related attribution settings on other pages
- Promotion campaign settings: include at least a 1-day view in the attribution window. [M]
- The playbook recommends checking click-through and view-through conversions in Attribution Analytics to understand the conversion journey, and has a streamlined view to switch creatives on and off and check review status in one place. [M]
- Catalog listing ads: keep the iOS 14 toggle off; it applies only to app campaigns. [M]

#### Landing Page View as an optimization goal
A Landing Page View counts only when the ad is clicked and the landing page loads successfully; one clicked ad with five minutes of browsing across pages is one view. [M] Requirements: Auction buying type and Traffic objective at campaign level; promotion type Website at ad group level; ad group optimization goal set to Landing Page View (default is Clicks). [M] It is available to all global advertisers running auction ads and can be checked for all ad groups through a custom report (Custom Columns, Page Event, Landing Page View). [M]

#### Ad Assistant+
Ad Assistant+ is built into TikTok at no additional cost, is available only to eligible advertisers (varies by market, account, permissions and rollout stage), lets you review and edit campaign details before launch, and applies supported actions only after you approve; nothing goes live or spends until you confirm. [M]

#### Common mistakes
- Mixing attribution or data sources between ad groups of one CBO campaign. [M]
- Looking for the attribution menus before any signal postback is received. [M]
- Choosing an MMP that is on the unsupported list. [M]

Sources: F5, F297, F342, F380, F381, F382, F384, F385, F388, F389, F390, F391, F392, F393, F394, F379, F378, F157, F396, F397, F398, F399, F400, F401, F402, F403, F404, F70, F71, F138, F408

### 2.10 Automotive and other vertical campaign budgets

No help page found gives a vertical-specific budget number for these campaign types; the pages give set-up prerequisites. Case-study results belong with the evidence for section 3.

#### Automotive Ads
1. Before setting up Automotive Ads, set up signals and your catalog. [M]
2. The inventory locations in the catalog decide which countries you can target. [M]
3. For automotive promotions that require credit, choose Credit in the special ad categories section; targeting options may then be limited. [M]
4. Video Promotion requires an Inventory Card that takes users to the inventory page; you can choose which product fields appear on it. [M]
5. With Specific Products, select up to 20 products per creative for video and Carousel formats. Spark Ads can promote only Video, not Catalog Carousel. [M]

#### Entertainment advertisers
The one vertical with its own budget rule is entertainment: daily budget at least 200 USD (1,000 for optimal results) and more than 10 times the 7-day trailing average CPA, with a flight shorter than 7 days aiming for 25 conversions fast (section 2.5 and 2.8). [M]

#### Lead times for other formats
Out of Phone campaigns need 3 to 4 weeks after the signed IO, retail pop-ups may need 6 to 8 weeks, and Search Hub setup needs lead time for review, pricing, assets and delivery. [M]

#### Conversion Lift Study
Meet the signal prerequisites first; start with a single cell for baseline learnings and ensure enough spend and reach for multi-cell setups. [M] (A Conversion Lift Study is a measurement test that compares exposed and unexposed groups; the pages do not give a minimum budget.) [I]

Sources: F409, F410, F411, F412, F413, F386, F387, F333, F156, F129, F209, F352, F356, F54

## 3. Practitioner evidence

#### Bid and cost cap level (section 2.2)
Agency blogs suggest bids and caps that differ from the official wording; none shows test data.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Ecomdy Media (agency blog, 2026-03-22) | Set a cost cap 20 to 30% above target CPA to avoid restricting delivery [P] | Opinion; no test data or sample; region not stated | Contradicts the official rule to set the bid at target CPA for conversion campaigns [M] |
| AGrowth (agency that promotes its own service; undated) | If an ad keeps losing auctions because the bid is too low, raise the bid 20 to 30% above the average suggested range [P] | Opinion; applies when bid is too low for delivery | Official pages give a suggested bid and a target-CPA starting range of 1 to 1.5 times trailing CPA; the practitioner range is not stated by the platform |
| AGrowth (undated) | In the first 48 hours bid slightly above target CPA to win enough auctions for the first 50 conversions [P] | Opinion; no test data | A platform page states that raising the CPA bid or lowering the Minimum ROAS bid helps win more auctions [M] ([source](https://ads.tiktok.com/resources/help/article/tips-to-manage-your-ad-account-limit?lang=en)); no official page found supports the 48-hour timing; official guidance says not to change or lower the bid in the first 7 days |
| AGrowth (undated) | Use Standard pacing for consistent delivery; Accelerated only when necessary [P] | Opinion | Accelerated delivery spends faster but does not raise the total budget [M] |
Sources: F21, F66, F72, F73, F77

#### Budget size (sections 2.5, 2.1)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| AGrowth (undated) | Concentrate a 500 dollar budget in 2 or 3 ad groups, not 10 [P] | Opinion; no test data | Official CBO guidance asks for 3 to 5 active ad groups |
| AGrowth (undated) | Testing 10 small audiences splits data so none reaches 50 conversions [P] | Opinion | Consistent with the platform advice to consolidate |
| Ecomdy Media (2026-03-22) | Starting budget about 30 times target CPA [P] | Opinion; no sample | Official multiples vary from 5 to 300 times by context; 30 is not one of them |
| AGrowth (undated) | Common benchmark: daily budget 5 to 10 times target CPA during learning [P] | Benchmark; no sample | Matches the official CBO ad-group figure of 5 times and the 10 times figure for app custom events |
| AGrowth (undated) | Campaign minimum 50 dollars, ad group 20 dollars a day [P] | Author-stated; verify in Ads Manager | Same as the official minimums |
| AGrowth (undated) | Set the ad group start time 2 to 3 hours ahead to allow for review; if review stays pending after 24 hours, duplicate and resubmit [P] | Opinion | A platform page (a split-test how-to) states the ad group start time should be at least 2 hours after the campaign setup time shown in Ads Manager [M] ([source](https://ads.tiktok.com/resources/help/article/how-to-launch-a-google-analytics-optimization-split-test-in-tiktok-ads-manager?lang=en)); no page found covers the 3-hour margin or resubmitting after 24 hours |
Sources: F20, F78, F250, F251, F252, F254, F249

#### Scaling and learning (sections 2.8, 2.2)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Ecomdy Media (2026-03-22) | Raise budget in steps of 20 to 30% [P] | Opinion | Inside the official 30% to 40% limits |
| AGrowth (undated) | Limit changes to once per 48 hours, each within 20% [P] | FAQ guideline; no test data | Stricter than the official 40% and 30% per adjustment, every two days |
| AGrowth (undated) | Raising budget 20% every few hours will likely trigger a reset; large jumps frequently reset learning [P] | Opinion | Official pages say significant budget changes may reset learning; no number is given |
| Ecomdy Media (2026-03-22) | Raising from 100 to 300 is a major reset [P] | Illustrative example, not a test | The platform gives no reset threshold; a 200% rise is far above its 30 to 40% steps |
| AGrowth (undated) | Do not raise budget while an ad group is still in learning [P] | Opinion | Partly contradicted: About Budget allows up to 40% per adjustment during learning, every two days (July 2026) [M]; the Budget best practices page says no budget change until a conversion-optimized conversion campaign passes learning [M] |
| AGrowth (undated) | During early stabilization, duplicating winners into new audiences is safer than raising budgets [P] | Opinion | No official page found compares them |
| Ecomdy Media (2026-03-22) | Run at least 24 to 48 hours before decisions; ad group needs a 48 to 72 hour window of uninterrupted data (AGrowth) [P] | Opinion | Official guidance is longer: 7 days without pausing or cutting, 2 to 3 days after a raise |
| Ecomdy Media (2026-03-22) and AGrowth | Triggers that restart learning: new campaign or ad group, significant budget change, bid or ROAS target change, targeting change, strategy switch [P] | Opinion | Partly supported: significant budget changes may reset learning [M] |
| AGrowth (undated) | About 50 optimization events in 7 days for stable delivery, said to be TikTok's recommendation; fewer is "Learning Limited" [P] | Quotes the platform through a practitioner | Official pages state 50 conversions in 7 days for general conversion campaigns [M]; "Learning Limited" itself is not on the TikTok pages read |
| Ecomdy Media (2026-03-22) | About 50 conversions signals the campaign has passed learning [P] | Opinion | Consistent with the 50-conversion wait on the CBO page [M] |
| AGrowth (undated) | Account instability, not creative or bid, was the root cause in 35% of learning-limited cases audited [P] | Agency audits; sample size not given | Not covered by official pages |
| AGrowth (undated) | A crypto-education client's CPA fell 27% after moving to the agency's account with the same creative and offer; 50 conversions in 3.5 days, exit on day 4 [P] | One client; agency-published | Anecdote; no official counterpart |
| AGrowth (undated) | The same client type reached 55 conversions in 6 days but stayed Learning Limited [P] | One client | Shows the 50 count alone does not decide exit; no official page explains |
Sources: F22, F23, F74, F75, F76, F141, F253, F369, F370, F371, F372, F373, F374, F375, F376, F377

#### Value optimization (section 2.3)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| AGrowth (undated) | VBO needs more data signals than standard conversion bidding [P] | Opinion | Consistent with the 20-event minimum in 7 days [M] |
| AGrowth (undated) | On a fresh account start with Lowest Cost or Cost Cap to build pixel history before VBO [P] | Opinion; fresh account | No official page found says this |
Sources: F139, F140

#### Creative specification (side note)
AGrowth says video ads should be 9:16 vertical, free of logos or watermarks and at least 720p [P]; no official page in the material found states this. Source: F415

#### Learning phase and delivery
Two agency blog posts (the agency sells advertising services) give opinions, not test data. They are single-account observations.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| AGrowth agency blog, date not shown | An ad review can take a few hours and sometimes 24 hours or longer | Opinion; the agency promotes its own service | Supports the general point that new or edited ads may not deliver at once; platform pages state that new ads are reviewed automatically after setup, that most are reviewed within 24 hours, and that some take longer [M] ([source](https://ads.tiktok.com/resources/help/article/ad-review-faq?lang=en)) |
| AGrowth agency blog, date not shown | One client account was restricted twice and its pixel data was interrupted, so the agency says TikTok lost trust and the learning phase struggled | Diagnosis of a single client | No platform page found says restrictions or pixel gaps reduce trust; treat as a hypothesis |
| AGrowth agency blog, date not shown | With a new pixel, optimize for Add to Cart first, then move to Purchase | No test data given | No platform page found covers this sequence; the reasoning is that Add to Cart events occur more often and give the system data sooner [I] |

Sources: F513–F515

## 4. Field hypotheses (untested)

#### Bidding and budget claims from creator videos [S] (sections 2.1, 2.2, 2.5)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| "$0-$1k/Days" case study video | Use complete payment conversion with Lowest Cost to spend the budget fully [S] | Run two matched ad groups, Lowest Cost versus Cost Cap, same creative and budget, and compare spend and CPA over 7 days | Platform recommends Maximum Delivery when full spend matters most |
| Lookalike 5X ROAS tutorial | Optimize lookalikes for complete payment with Lowest Cost; keep CBO off with no campaign limit; 50 dollars daily per lookalike ad group [S] | Same lookalike, two budgets (50 and 20 dollars), same period | CBO is an official option; no page recommends against it for lookalikes |
| "Cut Ad Spend in Half" tutorial | Start with Highest Volume (Maximum Delivery); first campaign at ad group level, not CBO; CBO too advanced for first campaigns [S] | Compare the first two weeks of CBO versus ad group budgets on clean data | Platform pages list CBO as recommended but with at least 3 to 5 ad groups |
| "Cut Ad Spend in Half" tutorial | Keep each budget change within 50% and wait at least 2 days [S] | Log CPA after 30, 40 and 50% rises | Official steps are 40% during learning and 30% after; the 50% figure is above both |
| Bid ladder video ($164k/m) | Test bids with a ladder of 10 copied ad groups, high to low [S] | Run a 5-step ladder with equal budgets and compare cost per result at day 3 | No official page; copying ad groups splits data |
| Bid ladder video | Daily budget 100 per ad group because caps limit spending [S] | Compare 100 against 50 per rung | Official minimum is 20 USD; 100 is far above |
| Bid ladder video | Initial Cost Cap is half the selling price (15 on a 30 item) [S] | Compare against break-even CPA | Official: set the cap at target CPA |
| Bid ladder video | Turn on accelerated delivery for ladder ad groups [S] | Compare Standard against Accelerated on twin ad groups | Platform says it spends faster, not more [M] |
| Bid ladder video | Higher bids spent more on day one; a middle bid with lower bids found cheaper conversions [S] | Repeat the ladder at two prices | Not covered |
| Lookalike testing video | Scale with Cost Cap or manual bid on lookalike ad groups that have 3 to 4 winning creatives [S] | Test the same ad group with and without a cap | Partly consistent with raising Cost Cap for scaling [M] |
| Several videos | Minimum ad group daily budget: 20 USD [S] versus "20 euro or 25 dollars" [S] | Open the budget field in your account currency | Official page says more than 20 USD |
| Spark Ads tutorial (2026) | Up to 6,000 in ad credits for 10,000 spent in the first 30 days [S] | Check your account's offers page | The incentive described in section 2.6 is calculated from cost-per-result misses; this offer is a different claim |
Sources: F24, F25, F26, F79, F80, F81, F82, F83, F84, F85, F255, F256, F257, F258, F259, F260, F261

## 5. What is not known

- No page found describes how the platform allocates a CBO budget between ad groups; the pages say only that spend tends to concentrate in one or two ad groups.
- No page found gives the formula that turns a Cost Cap or minimum ROAS into the bid placed in each auction, or the size of a bid change that resets learning.
- The pages name Lowest Cost, Maximum Delivery, Maximum Results and Highest Volume without saying they are one setting everywhere.
- Official starting-budget multiples differ by page (5, 10, 20, 40 and 300 times CPA) and no page ranks them; the entertainment page sets a 200 USD minimum that the custom-events page does not.
- The ROAS incentive formula is stated as expected spend minus actual spend, which gives a negative number in the page's own example; the sign convention is unverified.
- Whether auto budget increase resets learning, and what units the playbook's "+16 higher ROAS" and "18 lower CPA" claims use, are not stated.
- The pages do not expand SAN or define GPM and do not reconcile the different MMP lists across features.
- No vertical-specific budget numbers were found for Automotive Ads or Conversion Lift Study.
- Practitioner claims in the evidence block carry no test data and most have no sample size; the 50-conversion learning rule is only a practitioner statement.
- The Smart+ playbook states a 10-conversions-in-28-days criterion for an outperforming creative but the pages found do not say where it is applied.
- The GMV Max compensation example uses a bare figure (100) with no currency or unit shown in the text found; see the GMV Max section for the full rule.
- No platform page found gives a review time for new ads; only an agency blog does.
- No platform page found says whether account restrictions or interrupted pixel data lengthen the learning phase.

## 6. Check yourself

1. You must choose between Lowest Cost and Cost Cap. What question should decide it?
   **Answer:** Which constraint hurts you more: not spending the budget (choose a no-target strategy) or paying too much per result (choose Cost Cap, or minimum ROAS if you optimize for value).

2. A Cost Cap campaign barely spends, and the creative gets the blame. What else could explain it?
   **Answer:** The cap may be set below what winning auctions currently cost, so the ad wins few auctions and spends little. A cap above that level does not bind and behaves like Lowest Cost.

3. Why can setting a minimum ROAS very high stop delivery?
   **Answer:** The floor limits the auctions the platform will enter to those it predicts will return at least that multiple, so a high floor shrinks the pool of qualifying auctions. The help page warns that delivery may stop and the budget may not be fully spent.

4. You are about to switch on value-based optimization for a website. What must be true first?
   **Answer:** The account needs at least 20 attributed unique complete payment events with value and currency in any 7 consecutive days, sent back with value and currency parameters.

5. A campaign has a 50 dollar daily budget. What is the most it can spend on one day and in a calendar week?
   **Answer:** One day can reach 62.50 dollars, since daily spend will not exceed 125% of the highest daily budget for that day. The calendar-week maximum is 350 dollars, an average of 50 a day.

6. Why does Campaign Budget Optimization not work with a single active ad group, and what does the platform ask for instead?
   **Answer:** CBO splits one budget across ad groups, so it needs several to choose between. The pages ask for at least 3 to 5 unique active ad groups, each with 2 to 3 unique creatives, and say it does not work with one.

7. During the learning phase you want to raise the budget. What step size does the platform allow, and what do practitioners say?
   **Answer:** The platform's budget page (July 2026) allows up to 40% per adjustment during learning and 30% after exit, no more often than every two days. Some practitioners say never to raise during learning, which the platform contradicts.

8. A Smart+ Cost Cap campaign has a bid of 10 dollars and an actual CPA of 18 over the first three days with 25 conversions. Is protection triggered, and for how much?
   **Answer:** Yes. 18 is above 12 (1.2 times 10). Expected spend is 250, actual spend is 450, so the ad credit is 200.

9. Name three things that make a GMV Max campaign lose ROI protection eligibility for a 7-day cycle.
   **Answer:** Any of these: pausing or terminating the campaign, changing the 7-day ROI target mid-cycle, editing the campaign's products during the cycle, a daily budget so low it hits the cap, or further budget adjustments beyond one exempted on the first day.

10. Ads are not spending even though the daily budget is generous. What should you check first?
    **Answer:** The account balance and payment method: the first check is whether the balance has fallen to zero, and the help pages advise adding money when it drops below three days of average spending. A higher budget does nothing if the balance reaches zero.

## 7. Connects to

- [01 — How delivery works](01-system-model.md): the auction and learning phase this module's bid and budget settings act on.
- [03 — Campaign structure](03-campaign-structure.md): objectives, Smart+ and GMV Max decide which bid strategies and budget options are available.
- [07 — Catalog and commerce](07-catalog-commerce.md): GMV Max, product shopping ads and live shopping use the budget and ROI settings described here.
- [10 — Measurement](10-measurement.md): attribution windows and sources decide which results your bid strategy steers toward.
- [11 — Diagnostics](11-diagnostics.md): when spend stops or cost rises, the checks here are the first items on the fix list.
- [12 — Playbooks](12-playbooks.md): recipes reuse these strategy, budget and scaling steps.

## 8. Changelog

What changed in this module after its first check, newest first. The same rows, with those of the other modules, are in [15 — Sources and changelog](15-sources-changelog.md), section 7.

### 2026-12-18: daily ROI protection, what the ROI counts, recommended ROI and budget (T-09)

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 04, section 2.7, new sub-section at the end | ROI protection described only for the 7-day Growth autopilot cycle | Daily ROI protection added: formula, eligibility, voiding edits, TikTok's example; the 7-day formula deducts Growth Investment and the daily one does not | F568, F569, F570, F571, F572 |
| 04, section 2.7, same sub-section | The ROI definition was "the exact definition is on the Shop pages" | ROI is gross revenue divided by cost; gross revenue counts paid and organic orders and excludes sales taxes; two pages add platform price discounts back and two word them as removed, unreconciled; refunds not stated | F573, F574, F575 |
| 04, key terms | ROI protection defined for the 7-day cycle only | Glossary term also covers the daily programme | F568, F579 |

### 2026-12-18: bid strategy names, Bid Cap, minimum-ROAS rule and bid-change figures (T-08)

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 04, section 2.1, strategy table and note | Maximum Delivery, Maximum Results, Lowest Cost and Highest Volume treated as one family; Target Cost per Result called the CBO name of Cost Cap | Maximum Delivery and Maximum Results read as one setting (older and newer name); Target Cost per Result is the newer name for ad group and CBO alike; Lowest Cost and Highest Volume undefined | F549, F550, F552, F553 |
| 04, sections 2.1 and 2.2 | Bid Cap absent | Bid Cap in the glossary (November 2025) and for the Click goal of app install (July 2025); not named on the 2026 strategy pages read; not a `bid_type` value; no page says it was removed | F550, F551, F549, F552 |
| 04, section 2.3 | "No page found gives a formula" for the minimum ROAS number | Past-7-day ROAS from Help Center pages (February 2025); about 80% from one blog page of 26 June 2022 | F562, F556, F555 |
| 04, section 2.5 CBO objectives | Catalog Sales listed without a note | Listed among "sunset" objectives (with app install and conversion) on the copy a campaign page (November 2025); Catalog Ads under Sales (October 2026); no date | F563 |
| 04, section 2.2, new sub-section at the end | Bid-change figures spread over modules | One statement of the names and bid-change figures | F558, F559, F560, F557, F561 |

### 2026-12-18: learning-phase thresholds and budget steps (T-07)

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 04, section 2.8, thresholds table and worked week | 50 conversions called practitioner-only; official figures given as 25 to 40; "Learning Limited" given as a definition | 50 conversions in 7 days is stated by TikTok pages (general conversion campaigns); CBO 50 or 20; Search Ads over 20; LIVE shopping about 40 per Shop; 25 for short flights and for volatility; "Learning Limited" not found on any TikTok page read | F525, F530, F535 |
| 04, section 2.8, step sizes | Step figures listed without saying how they relate | The 20% on the bidding best practices page is a minimum step for Maximum Results, not a cap; 40/30 against 50 and "no change until learning ends" are stated as unreconciled; the smaller figure is the advice when unsure | F545, F543|
| 04, section 2.8, new sub-section at the end; section 7 evidence rows | Two evidence rows said the platform contradicts or does not give 50 | Both rows corrected | F540|

### 2026-12-17: dynamic daily budget, CBO split and pace setting (T-06)

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 04, section 2.5, new sub-section at the end | Dynamic Daily Budget was named in one sentence (availability only) | Definition (average over a week, 125% day cap, weekly cap 7 times, Sunday to Saturday week), the 50 USD example, availability by objective, budget modes under CBO | F516, F517, F518, F519, F520, F521, F522 |
| 04, section 2.5, CBO split; section 5 | No page found describes how a CBO budget is allocated | Still no rule; the pages say spend concentrates in one or two ad groups, and the developer pace setting is ignored with CBO | F523, F524 |

### 2026-12-17: catch-all sub-sections moved to their topics (T-15)

No sentence, number or tag changed; only headings did, where shown. No section number changed, and the link `15-sources-changelog.md` uses into this module (`#5-what-is-not-known`) still works.

| Where | Earlier place | Now | Source |
|---|---|---|---|
| 04: Why a budget may not be spent: the account balance | 2.11 Supplementary rules that affect budget and delivery | Section 2.5, after "Common mistakes" | none: moved, text unchanged |
| 04: Protection and compensation programs need an uninterrupted campaign | 2.11 Supplementary rules that affect budget and delivery | Section 2.7, after "Common mistakes" | none: moved, text unchanged |
| 04: Requirements before some goal types work | 2.11 Supplementary rules that affect budget and delivery | Section 2.4, after "Common mistakes" | none: moved, text unchanged |
| 04: Smart+ outperforming criterion | 2.11 Supplementary rules that affect budget and delivery | Section 2.2, after "Common mistakes" | none: moved, text unchanged |
| 04: Copying and editing campaigns when scaling in bulk | 2.11 Supplementary rules that affect budget and delivery | Section 2.5, after "Why a budget may not be spent: the account balance" | none: moved, text unchanged |
