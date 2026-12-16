# 11 — Diagnostics

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (2 statements that said something was not known corrected from platform pages) · Corrected on: 2026-12-17 (the 1 June 2026 pacing sentence made exact; the order for a drop in results made the same as in 12 and 17; see section 8); earlier on 2026-12-16 (August 2026 bidding change, June 2026 pacing and Enhanced CPC brought up to date; see section 8)

**Where this sits:** This module comes after you know how campaigns are built, bid and measured, and before the ready-made recipes. It teaches you to read the signals Google Ads gives you about your own account and to work through a performance drop in a fixed order.
**Read first:** [01 — System model](01-system-model.md), [02 — Signals and conversion tracking](02-signals.md), [04 — Bidding and budget](04-bidding-budget.md), [06 — Creative and assets](06-creative.md), [10 — Measurement and attribution](10-measurement.md)
**After this you can:**
- Read the optimization score and a list of recommendations without mistaking them for a performance report.
- Tell campaign, bid strategy and conversion statuses apart and say what each one implies.
- Recognise a campaign held back by budget and choose a sensible next step.
- Separate normal fluctuation from a real problem, including the effect of late-reported conversions.
- Work through a performance drop step by step, from cheap checks to complex ones.

## 1. The idea in plain words

Imagine you open your account on Monday morning and the numbers look worse. Conversions are down, spend is odd, and a banner says you could raise your score by applying a few suggestions. What do you do?

The temptation is to start changing things: raise a budget, switch a bid strategy, apply every suggestion. That is how a small problem becomes a big one, because you no longer know which change did what.

This module is about doing the opposite. First, you learn what the account is already telling you. There is a score, a list of suggestions, and labels on campaigns and bid strategies. Each one is useful, and each one is easy to misread. The score is a to-do meter, not a grade for your results. A suggestion is an estimate from past data, not a promise. A label such as "limited" points to a place to look, not to a verdict.

Second, you learn to ask whether the drop is real. Conversions are credited to the day the ad was shown, so the newest days always look incomplete. A single bad day, a ramp-up period after a change, or ordinary variation can all look like trouble when they are not.

Third, you learn to check causes in a sensible sequence. Start with the things that are common, cheap to confirm and able to stop everything: can the ads run at all, is payment working, what does the status say, is money the limit. Then look at who can see the ads, whether the tracking is correct, and what was changed recently. Only at the end do you suspect the automatic bidding itself.

A beginner should care because most expensive mistakes in an account come from acting on a wrong guess. A fixed order keeps you calm, keeps your changes few, and lets you say with confidence what you found.

### Key terms used in this module

- [**optimization score**](14-glossary.md#optimization-score): a number from 0% to 100% that shows how many of the improvements Google can see for you are still open; precisely, an estimate of how much of its potential a campaign or account is using, not a measure of clicks, conversions or profit. [M]
- [**recommendation**](14-glossary.md#recommendation): a change Google Ads suggests, with an estimate of its effect; precisely, a suggestion built from your past performance, settings and trends across Google, carrying a score uplift. [M]
- [**auto-apply**](14-glossary.md#auto-apply): you let Google Ads make a chosen type of recommendation by itself; precisely, a setting where selected recommendation types are applied without you pressing Apply, which you can change or turn off at any time. [M]
- [**bid strategy status**](14-glossary.md#bid-strategy-status): a label in the Status column when a bid strategy has an issue that could affect performance, such as Limited or Misconfigured. [M]
- [**Smart Bidding**](14-glossary.md#smart-bidding): bidding where Google sets each auction's bid for you from your goal. [M]
- [**limited by budget**](14-glossary.md#limited-by-budget): a campaign whose budget, not its bids or targeting, stops it from showing in auctions it could have entered; in Budget pacing, one that missed out on 5% or more of its potential traffic in the previous week. [M]
- [**impression share**](14-glossary.md#impression-share): the share of the auctions you were eligible for in which your ad actually showed. [I]
- [**fluctuation**](14-glossary.md#fluctuation): a change in a metric from one period to the next; many are normal. [M]
- [**diagnosis**](14-glossary.md#diagnosis): finding the cause of a performance problem by checking possible causes one at a time in a fixed sequence, instead of changing settings at random. [I]

## 2. Mechanics

### 2.1 Optimization score

#### What the score is
The [**optimization score**](14-glossary.md#optimization-score) is a number from 0% to 100% that Google Ads shows for a campaign or an account. Precisely: it is an estimate of how much of its potential an account or campaign is using, where 100% means the campaign can perform at its full potential [M]. It is a to-do-list meter, not a performance metric: it does not measure clicks, conversions or profit. It measures how many of the improvements that Google can see for you have not yet been dealt with.

The score exists at three levels: campaign, account and manager account (a manager account is one account that oversees many client accounts) [M]. It is shown only for active campaigns of these types: Search, Display, Video Action, App, Performance Max, Demand Gen and Shopping [M]. A paused or removed campaign has no score. While you build a new Search or Performance Max campaign, a score and recommendations are also shown, calculated in real time from the settings you have chosen so far and the account's statistics [M].

Sources: F7, F8, F9, F39, F40, F189

#### How it is calculated
The platform's help pages say the score is recalculated in real time from four things: campaign statistics, campaign settings and status, the impact of the recommendations currently available, and the recent history of recommendations [M]. Each [**recommendation**](14-glossary.md#recommendation) (a suggested change that Google Ads shows you, covered in 2.2) carries a score uplift: the amount the score would rise if you applied it. The uplift shown runs from under 0.1 percent up to 100 percent [M]. Google says it ranks the recommended actions by potential impact, using historical performance, auction simulations and Google AI [M]. Recommendations with a higher score are predicted to have the largest impact on performance [M].

Why the system behaves this way: the score is built from the open recommendations, so it moves whenever the list of open recommendations moves. Changing campaign settings or applying recommendations changes the account's overall score [M]. Applying or dismissing a recommendation also changes the account score [M]. The help pages do not say in which direction a dismissal moves the score or by how much; the Hypotheses part at the end of this file lists an AI assistant's claim to test.

Two details stop you from adding the numbers up by hand:
- Total score can add up to more than 100, because applying some recommendations makes other recommendations invalid [M].
- The help page's own example: applying all recommendations of a type that shows a 7 percent uplift raises the account score by 7 percent and marks that recommendation completed [M]. The page does not say whether this means 7 percentage points or 7 percent of the current score. Reading it as points, an account at 62% would move to 69% [I].

What the score assumes about your goal: if a campaign is not on a fully automated [**Smart Bidding**](14-glossary.md#smart-bidding) strategy (bidding where Google sets each auction's bid for you from your goal), its goal is inferred from the Smart Bidding strategy that Google recommends from the account and campaign data. You can override the inference by choosing your own objective: maximize conversions, maximize conversion value, target CPA, target ROAS or target impression share [M]. You can also change which conversions are used for optimization through the Include in conversions setting [M]. So a wrong inferred goal or a wrong conversion setting can make the score suggest the wrong things; check both before acting on score-driven advice.

Sources: F10, F14, F15, F41, F42, F43, F44, F45, F48, F54, F147, F213, F214

#### What the score does not measure
- It does not guarantee results. An applied recommendation can help even if your metrics fall because of other changes, seasonality or other factors [M]. Equally, a rising score does not prove performance rose.
- It does not require 100%. For the Google Partner badge, the requirement is an optimization score of at least 70% on the registered manager account, and partners do not need to apply every recommendation or reach 100% [M].
- It is not a judge of your business goals. Not every recommendation fits every campaign, so each should be reviewed before applying (see 2.2) [M].

Sources: F1, F51, F102

#### Where it appears and what decision it drives
- In the Google Ads web interface, at campaign, account and manager level, with the uplift on each recommendation [M].
- In the Google Ads mobile app, recommendations and the score are on the Recommendations page in the bottom navigation bar [M].
- For agencies: the Partner badge Performance requirement is measured with the score. The Badge status page shows the score details in its Performance section [M]. Google informs partners if they stop meeting the 70% minimum or other requirements, and there is a grace period before status is at risk; partners who lose status can regain it by meeting the requirements again [M].

Decision it drives: the order in which you review recommendations. Sort by uplift so the biggest predicted gains are looked at first [M], then judge each against your goal.

Common mistakes:
1. Treating 100% as the target. The score is a prioritisation aid; the Partner rule itself accepts 70%.
2. Judging an applied recommendation after a day or two. The help pages tell you to wait some time before judging [M].
3. Reading a score drop as a performance drop. The score can fall when new recommendations appear, with no change in your results [I], because new open recommendations are one of its inputs.

Sources: F14, F49, F50, F51, F52, F53, F55, F56, F72, F217, F218

### 2.2 Recommendations

#### What a recommendation is and where it comes from
A [**recommendation**](14-glossary.md#recommendation) is a change that Google Ads suggests for your account, with an estimate of its effect. The Recommendations page builds them from your account's past performance, your campaign settings and trends across Google, and uses past account data to estimate how each might change your results [M]. They are estimates from history, not promises [I].

The Recommendations page groups them into All recommendations, Bidding & Budgets, Ads & assets, Keywords & Targeting, and Repairs [M]. Google regularly finds new ones and launches new types [M].

Why you may see none:
- They are not always shown for every campaign [M].
- They do not appear if the account has no billing information, or has no campaigns, ad groups or ads [M].
- A new account or new ads may show none yet; check back later [M].
- A manager account with more than 1,000 accounts cannot show recommendations for all campaigns; select a lower-level account instead [M].
- A recommendation disappears if it is already applied, its campaign is paused, or its benefit is no longer significant [M].

Sources: F62, F63, F64, F65, F100, F143, F144, F146, F153, F159

#### Examples of recommendation types
| Type | What it does or needs | Detail |
|---|---|---|
| Budget | Suggests a new average daily budget; can apply to Enhanced CPC, Manual CPC, Target CPA, Target Impression Share and Target ROAS campaigns [M]. Enhanced CPC has since ended for Search and Display campaigns [M] | Shown only when the current budget would cost at least a 5 percent drop in future weekly traffic [M]; see 2.4 |
| Maintain Your Ads | A set that Google can apply for you: keyword, targeting and ad optimizations [M] | Never increases or changes the campaign budget [M] |
| Brand recommendations | Generated by Google AI from account history, campaign settings and Google-wide trends; not currently scored; 5 categories [M] | Viewed under Recommendations in the Campaign menu [M] |
| Missing deep links (app campaigns) | Needs the Google Ads account linked to the Google Analytics property, an active app data stream and eligible campaign spend [M] | A deep link is a link that opens a specific place inside an app [I] |
| Misconfigured deep links | Given when deep links need fixing; produces a downloadable report of broken deep links; the version with engagement data needs an active web stream in the same Analytics property for each deep-linked domain [M] | Links with the highest mobile web engagement rank highest [M] |

Because brand recommendations are not scored, they do not move the optimization score [I]. One brand recommendation raises tCPM bids (target cost per thousand impressions, a bid setting for video ads [I]) so video ads show more often [M]; its suggested budget is based on viable traffic from the last week [M].

Sources: F85, F86, F87, F90, F105, F106, F107, F113, F114, F116, F117, F118, F119, F252, F314, F319, F885

#### Applying a recommendation
1. Open the Recommendations page of the account [M].
2. Select View on a recommendation, then Apply [M]. To apply every recommendation of one type, use Apply all [M].
3. For a budget recommendation, the average daily budget can be set to the recommended amount or a custom amount, then Apply is selected [M].
4. For a brand recommendation, select View recommendation for the option and follow its details [M].
5. If you are unsure, research it further or test it with a small part of the budget [M]. Save as experiment tests a bid or budget recommendation against the original setup before it goes to the whole campaign [M].
6. Wait before judging the result [M].

Cautions from the help pages: partial application of a recommendation cannot be undone [M]. A recommendation card is removed only after all of its bundled recommendations are applied or dismissed [M]. Check your recommendations at least once a week [M].

In the mobile app, the Recommendations page is opened with the icon at the bottom of the screen [M]. Custom notifications let you choose which recommendations trigger alerts [M]; they are set up in the app's Settings, and push notifications deliver performance, feature and recommendation updates [M].

Sources: F72, F66, F71, F101, F103, F108, F145, F148, F149, F150, F156, F157, F161, F223, F251

#### Dismissing a recommendation
- One recommendation: hover over its top-right corner and select the X [M].
- All of one type: use the 3-dot icon on the card and select Dismiss all [M].
- A dismissed recommendation stays hidden for 30 or 60 days depending on the reason you gave [M]. It can reappear after a recommendation-specific period if the campaign is still eligible [M].
- Dismissing at campaign level dismisses all recommendations of that type for that campaign [M]. Dismissing at account level hides it from every campaign in the account for a preset period [M].
- If you dismiss one as not currently relevant, give feedback, because it may resurface when it becomes relevant [M].
- For brand recommendations, removing one takes it off your list without applying it, and Dismiss all removes all recommendations from the view [M].

Common mistake: dismissing in bulk to tidy the list. Dismissal changes the optimization score [M] and hides the item only for a limited time, so it does not settle the question either way.

Sources: F42, F67, F68, F69, F70, F111, F112, F151, F152, F160

#### Auto-apply
[**Auto-apply**](14-glossary.md#auto-apply) means you allow Google Ads to make a chosen type of recommendation on its own, without you pressing Apply each time. You choose the types; the selection can be changed or opted out of at any time [M].

How to turn it on and check it:
1. Open Auto Apply from the Recommendations page [M], or, for brand recommendations, select it on the right side of the Recommendations screen [M]. The Select all button there applies all recommendations of one type automatically [M].
2. Select Save for each bundle or recommendation you choose [M].
3. Review subscriptions in Admin > Account settings > Auto-apply [M].
4. The account's change history shows who turned on auto-apply and when [M]. The History tab shows how many times an auto-applied recommendation was applied in the past week, when it was last applied and when it was first turned on [M]. Ones that were turned off show a red dot in the History tab [M].
5. Weekly summary emails need campaign maintenance notifications turned on in preferences [M].

Maintain Your Ads is the main auto-apply set described. Opting in lets Google apply keyword, targeting and ad optimizations when they are most beneficial [M]. They are applied only when relevant, so some may apply often and others never [M]. Applied ones can be reviewed in the weekly performance email or in the History tab [M]. You can change settings or turn off a specific recommendation at any time [M]. Google also states that it does not change daily budgets or bid targets automatically because of the bidding update described in 2.4 [M].

Risks, with the mechanism: an auto-applied change takes effect without your review, so you learn of it afterwards, from the History tab or the weekly email. Because recommendations are estimates based on past data [M] and not every one fits every campaign [M], a change can be wrong for your goal. The checks above (history, email, red dot) are how you catch it. An AI assistant's view on which kinds of recommendation are riskiest is in the Hypotheses part below.

Sources: F73, F74, F75, F76, F77, F78, F85, F86, F87, F88, F89, F99, F102, F100, F104, F109, F110, F207

#### Testing a change first: custom experiments
A custom experiment lets you propose and test changes to Search, Display, Demand Gen and Video campaigns before applying them [M]. A better-performing experiment can be applied to the original campaigns manually or automatically [M]. A single experiment can include multiple campaigns [M]. A campaign can be selected only if it is active, uses an individual daily budget and uses a standard bidding strategy [M]; a campaign on a shared budget may not appear as an option [M]. Standard custom experiments are not supported for App campaigns; use App asset uplift experiments (Android apps only, not iOS) instead [M]. You can convert an experiment into a new campaign with the same dates and budget and pause the originals [M].

Unsupported features include ad customizers, ad schedule, auction insights, bid landscapes, shared budgets and several others [M]. Experiment sync may revert treatment-arm changes to match the base campaign; turn it off to keep distinct settings [M]. Performance Max campaigns should use Uplift experiments to test alternate URLs [M].

Sources: F3, F4, F79, F80, F81, F82, F91, F170, F172, F225, F328

### 2.3 Statuses

A status is a label that Google Ads attaches to a campaign, a bid strategy or a conversion action to say whether it is working. There are three separate families, and they sit in different places. Do not mix them up: a campaign can be "Eligible (limited)" while its bid strategy status is "Learning".

#### Campaign status
The campaign Status column is on the Campaigns page, next to the Daily budget column [M]. A campaign's status applies to all ad groups and ads inside it [M]. The campaign Overview page also shows status and required actions before new campaigns start spending, but only for Search and Video campaigns [M].

| Status | Meaning | Next step |
|---|---|---|
| Eligible (limited) | The campaign is active but shows ads only occasionally, because of budget or a limited bid strategy [M] | Read the bid strategy status and the budget checks in 2.4 |
| Not eligible | The campaign is inactive because it has no active ad groups, ads or keywords [M] | Add or enable at least one active ad group with ads and keywords [I] |
| Ended | The campaign has passed its end date, so its ads no longer run [M] | Review the campaign's end date [I]; no page found says more |
| Paused | Turned off by you; to turn a campaign off, pause it instead of removing it [M] | Re-enable when ready [I] |
| Removed | Permanently deleted; it cannot be resumed [M] | Create a new campaign; this cannot be undone |

Sources: F197, F200, F205, F206, F211, F254, F255, F264, F322

#### Bid strategy status
The [**bid strategy status**](14-glossary.md#bid-strategy-status) is a label that appears in the Status column when a bid strategy has an issue that could affect performance [M]. A bid strategy is the rule that sets your bids toward a goal (for example a target cost per conversion). Known values in the help pages:

| Status | Meaning | Next step |
|---|---|---|
| Limited | The set daily budget may be limiting the strategy [M] | Follow 2.4 |
| Misconfigured | Applies to Enhanced CPC (since ended for Search and Display campaigns [M]), Target CPA and Target ROAS when the right conversions are not set up [M]. With a missing Google tag it often means no biddable conversions were recorded in the last 28 days [M] | Check conversion setup and the Google tag, then the conversion statuses below |
| Learning | The help pages name this status but, in the pages used here, do not define it. In plain terms it means the strategy is still adjusting after a change [I]; see Hypotheses below for what an AI assistant says triggers it | Avoid further changes; judge only after it clears [I] |

The help pages tell you to make sure bid strategy and optimization goal settings match your business objectives before troubleshooting [M]. For a recently created experiment, check whether the bid strategy status is Learning [M].

You can set a notification that fires on a status change, such as Limited by budget [M]. An ad-group-level custom notification can cover ad groups from only one account, and one notification can include ad groups from several campaigns in the same account [M].

Sources: F167, F168, F169, F187, F196, F198, F199, F224, F256, F885

#### Conversion statuses
A conversion action is the thing you count as a result (a purchase, a form). A verified conversion action shows "no recent conversions" until the page receives conversions, then changes to "Recording" [M]. For a new campaign, allow enough time to gather conversion data before judging conversion status [M]. Inactive conversion actions: since July 12, 2021 the conversions table offers to remove all of them [M]; Remove archives them, and those inactive longer than 13 months are archived automatically [M]. Removed ones are archived and can be re-enabled at any time [M]. A separate page dated July 30, 2021 says actions with no recorded data for 13 months are removed [M]. With manager-account-level conversion tracking, conversion actions in the serving account are marked inactive [M].

Sources: F5, F173, F174, F175, F176, F364, F365

### 2.4 Budget limits

#### What "limited by budget" means
A campaign is [**limited by budget**](14-glossary.md#limited-by-budget) when its budget, not its bids or targeting, stops it from showing in auctions it could have entered. Google Ads marks a campaign "Limited by budget" when it is underperforming due to a limited budget, and also when it uses Maximize Clicks bidding and traffic could rise with a budget change [M]. In Budget pacing (an account-level view on the Insights page) each campaign gets one of three statuses: Limited by budget, Budget remaining, or On track [M]. A campaign is Limited by budget when it missed out on 5% or more of its potential traffic in the previous week [M]. "Projected to be limited by budget" means simulations show a likely miss of 5% or more of future weekly traffic at the current budget [M]. Budget pacing monthly forecasts rest on historical performance, seasonality and market trends [M].

Sources: F238, F239, F240, F241, F242, F279, F280

#### How a daily budget works
Your average daily budget is what you are willing to spend per day on average, not a cap on any single day. The mechanism:
- Delivery is spread through the day so that spend does not exceed the average daily budget by more than 2 times [M].
- When budget is insufficient, Google Ads reduces how often ads appear so the budget lasts longer [M]. If the budget is below the recommended amount, ads can still show but not for every search [M].
- A campaign is not billed more than its spending limits [M]. For a month, the limit is the daily budget times 30.4 [M]. If an ad schedule turns off whole days of the week, the most a month can cost is daily budget × 2 × scheduled days when 15 or fewer days are scheduled, and daily budget × 30.4 when 16 or more are. Since 1 June 2026 pacing aims at the full 30.4 times the daily budget however many days the campaign runs, so with 15 days or fewer it is the daily limit that holds spend down: in Google's example a $100 budget on 10 scheduled days paces toward $3,040 but can spend at most $2,000 [M]. Google says campaigns scheduled for 15 days or fewer and limited by budget typically spend the maximum daily amount, though reaching it depends on inventory, competition and bid targets [M].
- Budgets can be changed at any time, as often as you want, and doing so changes spending limits and how often ads serve [M].

Worked example: a $10 average daily budget gives a daily spending limit of $20 (2 times) and a monthly limit of $304 (10 x 30.4) [M]. Going the other way, a $50 monthly budget converts to $50 / 30.4 = about $1.64 per day [I], because the help pages say to divide a monthly budget by 30.4 [M].

Smart campaigns (a simplified campaign type) work from a maximum monthly budget: an average daily budget is multiplied by 30.4, total monthly spend will not exceed it, and you pay only for clicks received, so fewer clicks than budgeted costs less [M]. You can choose the recommended amount or enter your own, and edit it from the Budget card at any time [M].

Sources: F35, F258, F259, F260, F262, F272, F284, F285, F286, F287, F288, F289, F290, F291, F292, F297, F298, F358, F882, F883, F884, F886, F887

#### Where you can see the problem
| Place | What it shows |
|---|---|
| Campaigns table, Status column | Eligible (limited) when the campaign shows only occasionally because of budget [M] |
| Bid strategy status | Limited when the daily budget may limit the strategy [M] |
| Recommended budget | Appears when budget limits traffic [M]; none appears if the campaign rarely meets its budget or has limited data [M]. It is based on recent performance, the current budget, the keyword list and targeting settings [M] |
| Lost impression share (budget) | [**Impression share**](14-glossary.md#impression-share) is the share of the auctions you were eligible for in which your ad actually showed [I]. Search Lost IS (budget) is the percentage of time ads were not shown on the Search Network due to insufficient budget [M]. These columns exist only at campaign level [M] |
| Budget pacing | See above [M] |
| Budget report | Only for campaigns with average daily budgets, and the date range must include the current month [M]. Budget Explorer lets you change the target or budget and see the forecast change at once [M]. Changes to the average daily budget show as arrows on the affected days [M]. Ad schedules are not reflected in the forecast and an alert may appear [M]. Performance Max campaigns currently cannot use budget reports [M] |
| Budget simulator and Performance Planner | Project extra conversions and cost per acquisition (CPA) changes from a budget increase or decrease [M] |

A custom column can flag the problem: an if formula with the or function returns true when either the Search or Display lost impression share (budget) column is above zero [M]. Set the column's data format to True/False before saving [M].

Sources: F11, F229, F230, F231, F238, F254, F263, F264, F270, F281, F295, F296, F299, F300, F301, F355, F362, F383, F384, F198

#### Reading average daily cost correctly
The average-daily-cost column shows average cost per day over the previous 7 days, excluding today, whatever the table's date range [M]. For a fixed 7-day view set the filter date range to Last 7 days and apply [M]. The report uses All conversions, not Conversions, because Conversions counts only actions with Include in conversions checked [M].

Sources: F84, F227, F228

#### Deciding what to do
| What you see | The page's guidance | Why |
|---|---|---|
| Budget runs out quickly, a limited-by-budget alert shows, and conversions cost a reasonable CPA | Raising the budget can capture more demand [M] | More budget lets the campaign enter auctions it was skipping [I] |
| Spend is well below budget and ads show less than budget allows | Consider expanding the keyword list or adding locations [M] | The limit is the number of eligible auctions, not money [I] |
| Spending below full budget without being limited by bid strategy | Bids or CPA/ROAS targets may be too restrictive [M] | Targets (the cost per conversion, or return on ad spend, you ask for) set the bid ceiling [I] |
| Not sure what a larger budget would bring | Use the budget simulator in the campaigns table [M] | |
| Unsure about a recommendation | Test with a small part of the budget, or use Save as experiment [M] | |

How bids and budgets interact: raising bids for locations, devices or audiences can make ads eligible for more auctions, which can push a campaign into limited by budget [M]. Target CPA and Target ROAS can require higher bids, and an insufficient budget can then cause the status [M]. Most automated bidding strategies ignore location, time, audience, call and demographic bid adjustments, except Maximize clicks [M]. Budget and target adjustments take effect immediately in the auction [M]. Check regularly for campaigns limited by budget or with leftover spend, because a limited budget can mean fewer clicks and impressions [M].

Example from the help pages: a campaign with a US$100 daily budget may need US$150 per day to capture all clicks from new traffic [M], an extra US$50 per day, or US$1,520 more over a 30.4-day month [I] (50 x 30.4).

Sources: F235, F236, F251, F223, F261, F265, F266, F268, F269, F270, F271, F353

#### The August 17, 2026 change for budget-limited campaigns
On August 17, 2026, Google changed its bidding systems for campaigns that are limited by budget, and the rollout finished on August 27, 2026 [M]. The platform's help pages say the update covers budget-limited campaigns using Target CPA, Target ROAS or Target CPC (Demand Gen only) across Search, Shopping, Performance Max, Demand Gen and Travel, and that you should review especially those beating their targets [M]. Google does not automatically change daily budgets or bid targets because of this update [M]. The change also applies to Demand Gen campaigns managed in Display & Video 360 and Search Ads 360 [M]. The practical consequence for diagnosis is that spend and traffic patterns in budget-limited campaigns can differ from before that date [I]; compare periods on either side of it with care.

Sources: F207, F237, F267, F352, F881

#### After you change a budget
Wait before judging. Google advises giving Smart Bidding 1 to 2 conversion cycles (the usual time from click to conversion) after target or other significant changes before assessing performance; App campaigns: 1 to 2 cycles or 14 days; Demand Gen after a learning reset: 5 to 7 days or 50 conversions [M]. An AI assistant gave a single figure of about 14 days; see Hypotheses.

Sources: F306

### 2.5 Not running or low traffic

Two different problems look alike: a campaign that is not serving at all (zero impressions) and one that serves but gets little traffic. Work from the cheapest check to the most specific. The help pages used here give no single complete checklist per campaign type, so the table below collects every check they do state, grouped by where it applies, and marks the gaps in the Unknown part.

#### Checks that apply to any campaign
1. Campaign status. Not eligible (no active ad groups, ads or keywords), Ended (past its end date) and Removed (permanently deleted) all stop delivery [M]; see 2.3.
2. Status and required actions. The Overview page shows these before a new campaign starts spending, but only for Search and Video campaigns [M].
3. Budget. Eligible (limited), Limited by budget and a budget below the recommended amount all reduce how often ads show [M]; see 2.4. A budget recommendation appears only when it shows at least a 5 percent drop in future weekly traffic at the current budget [M], so no recommendation does not prove the budget is adequate [I].
4. Bids and targets. A campaign limited by bids gets too little traffic; raise the target CPA or ROAS [M] (the page says this about test assets, and the mechanism is the same for any campaign [I]).
5. Diagnostics. Use diagnostics insights to find out why a campaign is not serving [M], and the Ad preview and diagnosis tool from the Troubleshooting menu in the section menu [M] (it shows whether and how your ad appears for a search [I]).
6. Disapprovals. Ads that use a click tracker that no longer meets certification requirements are disapproved [M] (see 2.7).

#### Checks by campaign type
| Campaign type | What the help pages say to check |
|---|---|
| Performance Max | A newly enabled campaign can take time to start serving impressions [M]. Do not judge a single day (see 2.6) |
| Search, with dynamic search ads (DSA, ads generated from your site's pages) | If the DSA language setting does not match the page language, DSA cannot serve [M] |
| Video (tCPM) | The recommendation to raise tCPM budgets appears when video ads could drive more traffic to Google video partners, and raising them can give more potential traffic and impressions [M] |
| App (engagement) | An App Campaign for engagement is disapproved if the app does not open from a valid universal link [M] |
| Vehicle / local inventory ads | A local-only vehicle ad with no valid store code in the product data source is disapproved [M]; offers tied to store codes not found in the linked location group are not eligible to show [M]. After fixing issues, wait 3 to 5 business days for the product status to update [M] |
| Smart campaigns | You pay only for clicks received, so fewer clicks than budgeted costs less, not an error [M] |
| Experiments (any supported type) | See below |

Sources: F46, F134, F179, F211, F255, F262, F314, F315, F317, F318, F320, F322, F340, F357, F358, F385, F405, F410, F482, F197

#### Low traffic in experiments
- If an experiment stops serving or has zero impressions, use the troubleshooters to see what is affecting it [M].
- During the learning period avoid changes, and review for ad rejections, low Ad Strength and targeting-versus-content-rating conflicts [M].
- Consent Mode must be active for traffic from the European Economic Area (EEA) in a custom experiment [M].
- A 50/50 traffic split only controls auction eligibility; impressions and spend are still driven by Ad Rank and the bidding strategy, and one side can get more exposure because each ad slot is a new auction [M].
- You choose the run length and the share of traffic and budget the experiment uses [M].
- App uplift experiments: if the campaign is limited by budget the test assets are unlikely to get enough traffic, so raise the budget [M]; if limited by bids, raise the target CPA or ROAS [M]; a low budget gives few conversions and limits optimization [M]. A confidence level set too high for the budget can make the experiment run longer than it should; lower it [M].

Sources: F245, F246, F307, F308, F309, F310, F311, F312, F315, F316

#### Low data in insights and charts
Topic coverage in insight tools varies with location and audience demographics, and low-volume topics may return no results [M]. Charts based on limited data may not reflect long-term performance, so review a longer date range before acting [M]. Google Ads shows results only for the date range you select [M].

Sources: F278, F313, F324, F474

### 2.6 Performance fluctuations

A [**fluctuation**](14-glossary.md#fluctuation) is a change in a metric (clicks, cost, conversions) from one period to the next. Many are normal. A [**diagnosis**](14-glossary.md#diagnosis) is the step-by-step process of finding which cause explains a change you cannot ignore. The fixed order for diagnosing a drop is in the next part of this module (2.8); this section lists the causes and the checks the help pages support.

#### What is normal
- Some variation in Performance Max campaign performance is normal [M].
- Smart Bidding in Performance Max can cause fluctuations as the system optimizes [M], and Smart Bidding keeps learning in the background as data is collected [M].
- Do not judge on single-day data. Assess over a longer period such as 2 weeks or a full conversion cycle before major changes [M]. Google gives the same advice for experiments: exclude the ramp-up period when evaluating them [M].
- Insight tools that use Differential Privacy (a method that adds small random noise to protect users) can show slight data fluctuations [M].
- Conversions reported can lag clicks. Conversion delay estimates account for conversions that happen after a click, giving a clearer return on ad spend (ROAS) picture [M]. A recent period can therefore look weaker than it will end up [I].

Sources: F329, F334, F335, F336, F354, F411, F459

#### Causes the help pages tie to a change in delivery
| Cause | Mechanism | Where it is described |
|---|---|---|
| Budget becoming binding | More eligible auctions (from higher bids, or new traffic) pushes a campaign past its budget; example: US$100 a day may need US$150 [M] | 2.4 |
| Target changes | Target CPA/ROAS can require higher bids; an insufficient budget then limits the campaign [M] | 2.4 |
| Bidding system change | From August 17, 2026 for budget-limited campaigns [M] | 2.4 |
| Conversion tracking problems | Conversion-based bidding needs conversion tracking that works correctly [M]; Misconfigured status, missing Google tag [M] | 2.3, 2.7 |
| Recent structural change | The learning period: avoid changes and review [M] | 2.5 |
| Applied or auto-applied recommendations | A change you did not make by hand may appear in the History tab [M] | 2.2 |
| Data quality or approvals | Product status can take 3 to 5 business days to update after fixes [M] | 2.5 |
| Reporting setup | Date range, device filters and thresholds, covered below [M] | this section |

The Performance Max help page lists nine common areas that can affect delivery and performance [M]; the pages used here do not name them.

Sources: F77, F198, F237, F256, F265, F266, F337, F340, F353, F460

#### Setting up alerts and views for changes
A performance change notification needs a metric, a change threshold, and a daily, weekly or monthly measurement period [M]. A status notification instead fires on a status change (2.3) [M]. For manual comparisons the help pages show a custom column approach: filter one Clicks column to Mobile phones and another to Desktop in the Device section of the filter panel, then compare them with a formula where parentheses make the division compute before the comparison [M].

Sources: F224, F327, F330, F331, F332

#### Before you act on a drop
1. Check that the date range is the one you meant [M] and that the data is not limited [M].
2. Wait for ramp-up and learning periods to end, and for the conversion cycle to pass [M].
3. Confirm that bid strategy and goal settings match your business objectives [M].
4. Only then work through causes in the order given in 2.8.

Sources: F187, F278, F324, F336, F354, F474

### 2.7 Click tracking and data insights

#### Click tracker rules
A click tracker (also called a click-tracking service) is a third-party service that records a click on your ad and then redirects the user to your page [I]. Google certifies these services and disapproves ads that use one that no longer meets the requirements [M]. If you diagnose disapprovals or odd tracking numbers, check these rules.

| Rule | Detail |
|---|---|
| Application window | Applications are accepted only in an annual window from September 1 to November 30 [M]. Google limits certification applications to one quarter per year [M] |
| Contact | Use an email address on the organization's domain; personal addresses may be delayed or rejected [M] |
| Transparency parameter | Tracking URLs should have a visible query parameter naming the next hop in the redirection chain [M]. The tracker must follow that parameter, not another redirect target set on its backend [M] |
| Server-side checks | The service may add validation that blocks unexpected redirection targets [M] |
| Intermediate hops | No unspecified intermediate tracking domains or subdomains unless the organization owns and operates them [M]. Moving from http to https within the same domain is allowed [M] |
| Nested trackers | Allowed, but each nested tracker must itself be certified [M] |
| Parameters | The tracker may add its own non-foreign parameters only if they do not change the redirection target of nested trackers; it must share all non-foreign parameters with Google in the initial application and contact Google promptly when adding more [M]. Foreign parameters such as UTM tags are allowed only if already in the next-hop transparency URL, and cannot be added to the final URL after rendering [M] |
| Paths | Using a path where transparency parameters do not work removes the tracker's certification status [M] |
| Not required for | Display & Video 360, Shopping or Hotel Ads, and YouTube Reservation Campaigns (currently) [M] |
| Consequences | Ads using a non-compliant tracker are disapproved; failure can lead to decertification and removal from the certified list [M] |

Common mistake: adding UTM tags to the final URL after the tracker has rendered it. The rule above says they must already be in the next-hop transparency URL.

Sources: F185, F186, F244, F393, F394, F395, F396, F397, F398, F399, F400, F401, F402, F403, F404, F405, F406

#### Making sure tracking data arrives
- Set up the Google tag on every website that should send data [M]. Data may be missing because the tag is not connected to a destination [M].
- Set up conversion tracking to see what customers do after interacting with ads [M].
- If you use the Google & YouTube app on Shopify for conversion tracking and a consent management platform (CMP) is set up, consent mode should work automatically [M]; Shopify's cookie banner needs regions chosen and Activate [M]. In Square Online, choose the included partner cookie banner under Site Preferences and Save [M].
- Chrome planned, as of May 2023, to deprecate third-party cookies for one percent of users in Q1 2024 and offers the Attribution Reporting API as a measurement alternative [M]. No later page in the material used here states the current position as of December 2026, so check the platform's current page.
- Conversion delay estimates give a clearer ROAS picture [M].

Sources: F407, F408, F411, F412, F413, F414, F417, F418, F480

#### Data insights for your audience lists
Open Tools, then Shared library, then Audience manager, and click the Your data insights tab [M]. The report has two sections, Audience distribution and Relevant audiences, and can be downloaded from the top right [M]. Requirements: a list needs at least 1,000 active users in the previous 30 days [M]; Customer Match seed lists need at least 1,000 Gmail users [M]. Website and app visitor data (via Google Analytics or the global site tag) is a supported segment [M]; segments based on mobile device IDs get none [M]. Some countries are not supported, so some segments may get no insights, and some segments receive fewer dimensions after the change [M].

Sources: F462, F463, F464, F465, F466, F467, F468, F469, F470, F471

#### Insights Finder and YouTube Insights
These are research tools for market and audience trends, not account diagnostics [I]. Read them with their data limits:

| Item | Insights Finder (older) | YouTube Insights (newer) |
|---|---|---|
| Access | Must be available in your country; contact your Google account representative to confirm eligibility; log in with the email linked to your Google Account [M] | Account qualifies if it spent at least $10,000 USD in the last 3 months (rolling 90 days) [M] |
| Countries | 22: Australia, Brazil, Canada, France, Germany, Hong Kong, India, Indonesia, Italy, Japan, Mexico, Netherlands, South Korea, Singapore, Spain, Taiwan, Thailand, Turkey, United Arab Emirates, United Kingdom, United States, Vietnam [M] | 26: the same list plus Argentina, Chile, Israel and Sweden [M][I] |
| Refresh | Search data monthly, typically 1 to 2 weeks into the next month, 3-year lookback; audience data weekly with a 30-day look-back; Creator Insights monthly with daily creator metrics [M] | Views monthly, up to 3-year lookback; audience weekly, 30 days; Creator monthly with daily channel metrics; Trending twice per week, rolling 30 days; monthly Audience snapshots typically final around the 14th to 15th [M] |
| Privacy and sharing | Differential Privacy; date ranges up to 11 months back; data marked CONFIDENTIAL; agencies may share with a brand only under an NDA with Google [M] | Cards below monthly activity or privacy thresholds are hidden and listed in a banner; sharing 1:1 needs an active NDA among Google, agency and brand [M] |
| Filters | Audience definitions do not apply to Search Insights or topic-level YouTube views [M] | Same for Search insights and topic-level views; search data usually country level only [M] |
| Other | No guarantee of campaign performance [M] | No guarantee; trend data is generated by Google AI analysing video transcripts; paid views follow engaged-view rules (10+ seconds on Shorts, or 30+ seconds or a click on In-Stream, excluding bumper and non-skippable ads); Download to CSV exports raw tables; during the transition, Switch to previous Insights Finder is available [M] |

Search Insights trends show indexed search volume over the past 3 years [M]. Scale is a 0 to 100 relative view-volume score where 100 is the highest-viewed trend in the selected category [M].

Sources: F32, F177, F366, F367, F368, F369, F370, F371, F372, F373, F374, F375, F376, F377, F378, F379, F380, F438, F439, F440, F441, F442, F445, F446, F447, F448, F449, F450, F451, F452, F454, F455, F456, F457

#### Product category insights
Product category insights are available at account level and campaign level; for campaign level, use the Workspace filter to choose Shopping or Performance Max campaigns [M]. Each insight describes a change over the last 7 or 28 days [M]. For a category with rising search interest and falling performance, check Product Diagnostics and Issues and fix them first [M].

Sources: F92, F247, F415, F416

### 2.8 Diagnostic order

A [**diagnosis**](14-glossary.md#diagnosis) is the act of finding the cause of a performance problem by checking possible causes one at a time, in a fixed sequence, instead of changing settings at random. The platform's help pages do not publish one single "performance drop checklist". The order below is built by joining separate help-page statements about tracking, billing, status, budget, targeting and bidding. The sequence itself is an arrangement made for this knowledge base `[I]`; each individual check is a platform statement. The logic of the order is: first make sure the drop is real, then check whether ads are able to run at all, then check how much they are allowed to spend, then who can see them, then whether measurement is correct, then what was changed, and only last the bidding system's own behaviour. Cheap, easy-to-confirm causes come first so you do not rebuild a strategy over a billing problem `[I]`. This is the one order of the library: [12 — Playbooks, 2.10](12-playbooks.md#210-when-results-drop) and [17 — Project runbook, 2.9](17-project-runbook.md#29-incident-playbooks) use it in the same sequence (12 lists the changes and the learning of Step 7 as two checks, and Step 8, "I cannot make the change", is not a cause of a drop). No help page gives an order, so the sequence is ours `[I]`; the one step whose reason is a platform statement is Step 0, because conversions are dated to the impression and the newest days are incomplete `[M]`, but putting it first is still our choice `[I]`. If clicks and spend are steady and only conversions fell, Step 6 says to test the tracking first.

#### Step 0. Decide what "drop" means and read the data fairly
Write down which number fell (impressions, clicks, conversions, cost, cost per conversion), over which dates, compared with which equally long earlier dates. This step prevents chasing a false drop `[I]`.

Two platform rules make recent data look worse than it is:
- Conversions are reported on the date of the **impression** (the ad being shown), not the date the conversion happened, so the newest days are often incomplete. [M]
- This delay (conversion lag) can make cost per action (CPA, cost divided by conversions) look higher and return on ad spend (ROAS, conversion value divided by cost) look lower than they really are. [M] Google recommends using the platform's conversion delay estimates together with its impact estimates when planning. [M]
- When evaluating a bidding test, the help pages say to leave out recent days where less than 90% of conversions have been reported. [M]

Worked example `[I]`: a campaign normally gets 20 conversions a day. Yesterday's report shows 12. If only about 60% of yesterday's conversions have been reported, 12 / 0.60 = 20 is the likely final figure, so there may be no drop at all. Compare only days that are old enough to be complete.

Sources: F585, F586, F587, F772

#### Step 1. Ask the platform's own tools first
The **Explanations** tool identifies reasons for large performance changes in one click. [M] Open it before any manual search, and treat what it names as the first lead to check below. Also, check campaign performance regularly: at least once a week, and watch notifications. [M] After any budget change, check performance again afterwards. [M]

Custom notifications give an early warning so the drop is noticed sooner. A custom notification triggers when a chosen value rises above or falls below a threshold you set. [M] Custom notifications need push notifications turned on first. [M] Advanced settings let you choose how often, on which day and at what time the check is made. [M] A campaign-level custom notification can cover campaigns from only one account. [M] If notification toggles are hidden on a phone, tap a category first and then tap Show notifications. [M]

Worked example `[I]`: set a notification for "conversions fall below 10" on a campaign that normally gets 20. The alert fires on the day the figure crosses 10 instead of on the day you next open the account.

Sources: F488, F489, F494, F497, F508, F526, F529, F535

#### Step 2. Can ads run at all? Billing and review
No spending means no traffic, so check whether the account is able to charge you.

1. **New accounts and bank payment.** On a new account, ads run only after the bank account payment method is verified. [M] A bank account (direct debit) payment can take up to 5 business days to process. [M] A credit card payment can take up to 24 hours to show; after 24 hours, contact Google. [M]
2. **Failed deposit.** After a failed test deposit, the help pages suggest re-entering the bank information to check for a typo. [M] Incorrect or unverified bank account information cannot currently be edited in the account. [M] Causes listed include a wrong account number or bank code, a bank outside the country set in the account, an account that cannot receive incoming transfers, an IBAN entered where domestic details were needed (Italy excepted), or a bank code changed by a merger. [M]
3. **Postpay charges.** With postpay (pay after the ads have run), Google Ads charges when the account reaches the payment threshold and on the first day of the month. [M] Charges can happen several times a month, based mainly on thresholds. [M] The first-of-month charge can be larger than the threshold. [M] The charge equals current costs plus any outstanding balance. [M] Example from the help pages: with a $250 USD threshold and $275 USD of August spend, $250 is charged in August and the remaining $25 USD on September 1. [M] Another: $49 USD of August spend with a $50 USD threshold is charged as $49 USD on September 1. [M]
4. **One-time use cards.** Google may make a small test charge to check the card is valid. The test charge is deducted from the payment, so the card pays the total minus the test amount: a $300 USD payment including a $1 USD test charge leaves $299 USD to run ads. [M] When such a card expires or reaches its limit, generate a new one and enter its details for future payments. [M]
5. **New campaigns and ads.** A new campaign or ad can take up to 24 hours to be reviewed and start serving. [M] New Dynamic Search Ads campaigns can take up to 24 to 48 hours. [M] Do not treat zero traffic inside these windows as a fault. `[I]`

Where a payment is slow, the help pages give typical processing times by method, for example iDEAL typically within 2 hours, boleto about 3 business days after submission at a bank (a boleto expires after eight days, then a new one must be generated), and a money transfer typically 5 business days (up to 30 days in some cases). [M] The pages list many methods with different times and some pages give more than one figure for the same method; check the table for your payment method and country.

Sources: F514, F518, F519, F520, F527, F694, F703, F704, F705, F706, F707, F708, F739, F740, F741, F743, F789, F804, F805, F816, F820, F821, F822, F823, F825, F826, F836

#### Step 3. What status does the campaign or ad show?
Open the status of the campaign and ad. An **Eligible (Limited)** status caused by policy must be fixed by editing ads or targeting so that they comply. [M] A recommendation that was applied in error can be undone from the Change history page within 30 days. [M] Dismissed recommendations can come back later if they become relevant again. [M] For how statuses are defined, see the earlier part of this module. For a shop, product status in the feed belongs to this step as well: it is check 4 of [12, 2.10](12-playbooks.md#210-when-results-drop) `[I]`.

Sources: F522, F533, F788

#### Step 4. Is money the limit?
- The monthly spending limit is the maximum a campaign can cost over a month, and Google never charges more than the account's monthly spending limit. [M] If spend stopped near the end of a month at a round figure, compare cost with this limit before anything else. `[I]`
- In an experiment, if one side reaches its daily budget limit first, it stops showing ads for that day. [M] So an uneven split of spend between the two sides can be a budget effect, not a quality effect. `[I]`
- In the experiment Health Check, "Budget too low" is given as an example of a moderate (yellow) issue to fix on a best-effort basis; severe (red) issues, such as using an iOS app, should be fixed before creating the experiment. [M]
- After changing a budget, check performance regularly. [M]

Sources: F490, F494, F495, F496, F574, F873

#### Step 5. Who can see the ads? Location targeting
The default Location options setting targets people who are in, regularly in, or have shown interest in the included locations. [M] To show ads only to people likely to be physically in the targeted locations, set Location options to Presence: People in or regularly in your targeted locations. [M] An ad targeting a whole country may still show to people searching on that country's Google domain even when their IP addresses are outside the selected area, and ads are not shown to people whose IP address can be resolved only to the country level. [M] A change of this setting therefore changes who is counted, which can move traffic and conversion numbers without any change in the ads. `[I]`

When you want to see an ad yourself, the Ad Preview and Diagnosis tool has limits: ads eligible only for the second page of results or later may not appear, and ad assets may not always display. [M] Absence in the tool is not proof the ad is not serving. `[I]`

Two more checks belong to this step because they also change who sees the ads: whether audience, location, language or keyword targeting has become very narrow, and whether competition changed in Auction insights. Both are written out in [12, 2.10](12-playbooks.md#210-when-results-drop), checks 7 and 8 `[I]`.

Sources: F794, F795, F796, F797, F798, F799, F801, F802

#### Step 6. Is measurement correct?
If traffic is steady but conversions fell, test the tracking before the ads.

1. Open the tag coverage summary to see where your Google tag was found. [M]
2. If Tag Assistant cannot find the tag, check that the correct measurement ID was added and that the code is live; browser developer tools show what code has loaded. [M] When a tag is not connected, connect the destination to an existing Google tag or create a new one. [M]
3. When starting a Tag Assistant session, enter a landing or home page URL, not the conversion page URL. [M] Finish the session with Finish; closing the browser window instead stops it closing correctly and it times out. [M] Conversion actions verified in a debug session appear as updated in the account after about 30 minutes. [M]
4. If you edited a conversion column formula, the help pages say to replace placeholder names with the exact conversion action names in the account, separated by commas, and that the example threshold of 100 is only a placeholder. [M]
5. Re-apply Step 0: conversion lag may be the whole explanation. [M]

Sources: F500, F501, F502, F545, F546, F547, F556, F558, F559, F585, F600

#### Step 7. What was changed, and what did the system do in response?
List every change made before the drop: budgets, bids, targeting, ads, applied recommendations. The Change history page records applied recommendations, and an erroneous one can be undone within 30 days. [M] To restore a dismissed recommendation, select Undismiss all from the 3-dot menu on a dismissed card. [M]

Then consider the bidding system. Smart Bidding keeps learning in the background. [M] When testing automated bidding, the help pages advise:
- change only one variable at a time and do not test new ads or landing pages during the same test; [M]
- use the largest campaign you are comfortable testing, with experiment splits that would get at least 30 conversions in the last 30 days; [M]
- treat days 1 to 14 as ramp-up (2 weeks or 3 conversion cycles, whichever is longer), then let the test run uninterrupted for at least 30 days (days 14 to 44). [M]
For custom experiments, allow 7 to 14 days for the treatment arm to stabilize, and for reliable results base campaigns should have more than 100 daily conversions. [M]

Worked example `[I]`: a bid strategy is changed on day 1. A dip on day 5 sits inside the 14-day ramp-up, so the right action is to keep observing rather than to reverse the change; a dip still present at day 44 is evidence worth acting on.

Sources: F533, F534, F538, F540, F544, F700, F766, F767, F768, F769, F770, F771

#### Step 8. If the problem is "I cannot make the change"
Some failures to edit are verification checks, not performance faults. Bulk edits or spreadsheet uploads that change ad destination URLs may require a Confirm it's you verification. [M] It triggers only when a Final URL uses a domain never before used on that specific account; after verification, further bulk edits within 60 minutes do not trigger another challenge. [M] History is not shared across a manager account or sibling accounts, so each account needs its own verification. [M] Cancelling or failing the challenge ends the bulk operation with no partial edits saved, and net-new domain rows in unattended scheduled uploads fail. [M] Support agents cannot bypass or allowlist the check; the user must complete the 2-step verification or passkey prompt. [M] For login or blank-page problems, first use the latest version of Google Chrome. [M]

Sources: F516, F517, F730, F731, F732, F733, F736, F737

#### The order in one list
1. Confirm the drop is real and the days compared are complete (Step 0).
2. Open Explanations and check notifications (Step 1).
3. Billing, payment verification and review time (Step 2).
4. Status of campaign and ads, and product status for a shop (Step 3).
5. Budget and monthly spending limit (Step 4).
6. Location settings, narrow targeting, competition and how you are viewing the ad (Step 5).
7. Tag coverage and conversion tracking (Step 6).
8. Change history, recommendations and bidding tests (Step 7).
9. Access and verification blocks if edits fail (Step 8).

Sources: F494, F497, F522, F526, F585, F700

## 3. Practitioner evidence

No practitioner evidence was found for this module.

## 4. Field hypotheses (untested)

#### Optimization score (AI assistant answers)
These claims come from an AI assistant answer, not a platform page. Treat them as things to test.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google's AI advisor [A], date not recorded | The score runs 0% to 100% and estimates how well an account is set up compared with Google's automated recommendations | Open an account with no open recommendations and see whether the score is near 100% | Same range as the help pages; the "compared with recommendations" wording is not on a help page |
| Same answer [A] | The score is recalculated continuously from campaign settings, active bid strategies, conversion history and auction trends | Change one setting (for example a bid strategy) and watch the score move | The help pages name statistics, settings and status, recommendation impact and recommendation history; the extra inputs named here are not listed there |
| Same answer [A] | Dismissing a recommendation raises the score just as applying does | Note the score, dismiss one low-uplift recommendation, note the score again | The help pages say only that dismissing changes the score |
| Same answer [A] | A score of 100% can be reached simply by dismissing suggestions that do not fit your goals | On a test account, dismiss every recommendation and read the score | Consistent with the 7-percent example only if dismissal counts like application; unconfirmed |
| Same answer [A] | The score is only a diagnostic guide and has no direct effect on auctions, Quality Score or Ad Rank | Compare auction metrics (impression share, average position changes) before and after a score change with no other edits | No platform page found says the score enters the auction; none says it does not |

Sources: F57, F58, F59, F60, F61

#### Recommendations and auto-apply (AI assistant answers)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google's AI advisor [A], date not recorded | Recommendations are algorithmic forecasts from historical simulations and aggregate trends, not guaranteed results | Apply one low-risk recommendation as an experiment and compare forecast with outcome | Consistent with the help pages saying estimates use past account data |
| Same answer [A] | Many recommendations suggest higher daily budgets, broad match or higher target CPAs to scale volume | Count the recommendations in your account by type | Not stated on a help page |
| Same answer [A] | Adopting scaling recommendations without checking efficiency can raise acquisition costs or bring non-converting traffic | Apply one in an experiment; track cost per conversion | No platform page found says this; the help pages advise testing with a small part of the budget |
| Same answer [A] | Prioritise recommendations that fix measurement gaps or add missing creative assets; dismiss arbitrary budget increases or untargeted keyword expansion | Compare outcomes of both groups on a test campaign | The help pages say only to review each before applying |

Sources: F163, F164, F165, F166

#### Statuses, budget limits and waiting times (AI assistant answers)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google's AI advisor [A], date not recorded | The Learning status is triggered only by major structural changes: creating or reactivating a strategy, adding or removing ad groups or keywords, or changing primary conversion goals | Make one change type at a time and watch the bid strategy status | Not defined on the pages used here |
| Same answer [A] | Avoid further structural changes while Learning | Compare a campaign you leave alone with one you edit | Matches the help pages' advice to avoid changes during learning in experiments |
| Same answer [A] | Routine daily budget and bid target edits do not restart the Learning label | Edit the budget by a small amount and watch the status | Not stated; the platform says only that adjustments take effect immediately |
| Same answer [A] | Google Ads slows delivery when a budget is limited so it does not run out early in the day | Check hourly spend on a limited campaign | Matches the help pages on delivery being spread through the day |
| Same answer [A] | If a limited campaign meets its return targets, raise the budget; use the budget simulator first | Raise by a small step; compare results | Matches the help pages |
| Same answer [A] | If the budget cannot rise, pause non-converting search terms or narrow location and schedule settings | Compare cost per conversion after narrowing | Not stated on a help page |
| Same answer [A] | After Learning clears, evaluate over one to two conversion cycles (about 14 days) before further changes | Compare results at 7, 14 and 28 days | The platform says 1 to 2 conversion cycles for Smart Bidding; for App campaigns 1 to 2 cycles or 14 days; for Demand Gen after a learning reset 5 to 7 days or 50 conversions. The single 14-day figure is true only for App campaigns |

Sources: F220, F221, F222, F302, F303, F304, F305, F306

#### Bidding learning period
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| AI assistant answer, no date given | The "Learning" label stays visible for up to seven days. [A] | After a bid strategy change, note the date the label appears and the date it disappears in the campaign status column, across several campaigns. | The platform pages used here give a 14-day ramp-up for bidding tests and 7 to 14 days for custom experiment stabilization; a platform page also states that major changes such as creating a new campaign or bid strategy may show a temporary Learning status for up to 7 days [M] ([source](https://support.google.com/google-ads/answer/15137812?hl=en)). |

Sources: F540, F770, F880

## 5. What is not known

- Platform pages state that launching a new campaign or bid strategy triggers a temporary Learning status [M] ([source](https://support.google.com/google-ads/answer/16559211?hl=en)), that it is a reminder that the campaign configuration recently changed, and that it never lasts more than 7 days [M] ([source](https://support.google.com/google-ads/answer/6263057?hl=en)).
- The help pages do not say whether the 7 percent example for optimization score means 7 percentage points or 7 percent of the current score, nor in which direction dismissing a recommendation moves the score.
- The formula the score uses to turn recommendation uplifts into a total is not published; only inputs are named.
- Dismissed recommendations hide for "30 or 60 days" depending on the reason; which reasons give which period is not stated. Re-appearance periods are "recommendation-specific" and not listed.
- No page found gives a complete checklist per campaign type for campaigns that are not serving; the Performance Max page lists nine areas but the pages used here do not name them.
- Google's pages say the August 17, 2026 bidding change keeps budget-limited campaigns closer to their targets and does not directly increase spend [M] ([source](https://support.google.com/google-ads/answer/17125145?hl=en)); they give no figure for how far a given campaign's results will move.
- Whether the Ended status can be reversed, and how, is not stated.
- The current status of Chrome's third-party cookie plan after the May 2023 statement is not in the pages used here.
- The statement that certification applications are limited to one quarter per year and the September 1 to November 30 window are both given; the pages do not explain how they combine.
- No platform page found says that the order above is the official order; it is arranged from separate help pages.
- No platform page found gives one set of "normal" time-to-recover figures after a performance drop.
- The help pages give differing processing times for some payment methods, in different sections of the same page (for example money transfers listed as 3, 5, 10 or 10 to 15 days); which applies depends on country and method and the page does not reconcile them.
- No platform page found states how long the Learning label lasts.
- How an Explanations result ranks or weighs causes is not described in the pages used here.

## 6. Check yourself

1. Your optimization score is 62% and a colleague says the campaigns are underperforming. Is the score evidence of that?
   **Answer:** No. The score is a to-do-list meter: it does not measure clicks, conversions or profit. It reflects how many of the improvements Google can see have not been dealt with.
2. Why might the optimization score fall even though your results did not change?
   **Answer:** New open recommendations are one of the score's inputs, so the score can fall when new ones appear with no change in performance.
3. The Google Partner badge asks for a certain score. Does that mean every account should aim for 100%?
   **Answer:** No. The requirement is a score of at least 70% on the registered manager account, and partners do not need to apply every recommendation. Treating 100% as the target is a common mistake.
4. A teammate dismisses every recommendation in bulk to tidy the list. What is wrong with that?
   **Answer:** Dismissing changes the optimization score and hides items only for a limited time, 30 or 60 days depending on the reason, so it settles nothing. They can come back.
5. What is the main risk of auto-apply, and how do you catch a bad change?
   **Answer:** A change takes effect without your review, and recommendations are estimates from past data that do not fit every campaign. You catch it through the change history, the History tab, the weekly summary email and the red dot on turned-off items.
6. A campaign shows "Eligible (limited)" and its bid strategy shows "Learning". Are these the same thing?
   **Answer:** No. Campaign status, bid strategy status and conversion status are three separate families in different places. A campaign can be Eligible (limited) while its bid strategy is in Learning.
7. A budget of $10 a day is set. What are the most the campaign can spend on one day and in a month?
   **Answer:** Delivery is spread so that spend does not exceed the average daily budget by more than 2 times, so up to $20 in a day. The monthly limit is the daily budget times 30.4, so $304.
8. A campaign normally gets 20 conversions a day, and yesterday's report shows 12, with about 60% of the day's conversions reported so far. Is this a real drop?
   **Answer:** Probably not. Conversions are reported on the date of the impression, so 12 divided by 0.60 gives about 20. Compare only days old enough to be complete.
9. In the diagnostic order, why do billing and status checks come before bidding?
   **Answer:** The order puts cheap, common, easy-to-confirm causes first. If ads cannot run or the account cannot be charged, nothing else matters, and you avoid rebuilding a strategy over a billing problem.
10. You changed a bid strategy and see a dip on day 5. Should you reverse the change?
    **Answer:** Not yet. Days 1 to 14 are ramp-up, and the help pages advise letting a test run at least 30 days. A dip still present at day 44 is evidence worth acting on.

## 7. Connects to

- [01 — System model](01-system-model.md): the auction and delivery ideas explain why a campaign shows only occasionally when budget or bids limit it.
- [02 — Signals and conversion tracking](02-signals.md): conversion tracking and the Google tag are the first suspects when traffic is steady but conversions fall.
- [04 — Bidding and budget](04-bidding-budget.md): Smart Bidding, targets and budgets are the causes behind the limited and learning labels.
- [06 — Creative and assets](06-creative.md): disapprovals, ad strength and policy limits decide whether ads can show at all.
- [10 — Measurement and attribution](10-measurement.md): conversion lag and attribution explain why recent days look worse than they are.
- [12 — Playbooks](12-playbooks.md): the ready-made recipes use these checks, for example in the first weeks of a new campaign.

## 8. Changelog

What changed in this module after its first check, newest first.

| Date | What changed | Where |
|---|---|---|
| 2026-12-17 | Card G-14: the diagnostic order is now stated as the one order of the library, shared with 12, 2.10 and 17, 2.9. Added pointers to the product-status, narrow-targeting and competition checks that 12 holds, and said which step is first because of a platform statement (Step 0) and which of the order is our own [I]. No step was renumbered and no fact was added | 2.8 |
| 2026-12-17 | Said that from 1 June 2026 pacing tries to spend up to the monthly figure on a reduced schedule. Pacing aims at 30.4 times the daily budget; with 15 days or fewer the daily limit holds spend lower. Google's $100, 10-day example added | 2.4 |
| 2026-12-16 | Enhanced CPC, named in two recommendation rows, is marked as ended for Search and Display campaigns | 2.2, 2.3 |
| 2026-12-16 | Added the June 2026 rule for ad schedules that turn off whole days beside the monthly limit | 2.4 |
| 2026-12-16 | The 17 August 2026 change is now in the past tense with its completion date. The unknown is the size of the effect, not what the change does | 2.4, 5 |
