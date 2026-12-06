# 04 — Bidding and budget: December 2026 update

Verified on: 2026-12-05 · Supplement to [04 — Bidding and budget](04-bidding-budget.md) (verified 2026-12-01) · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (2 statements that said something was not known corrected from platform pages)

**How to use this supplement:** read it after the module, or jump from a module section to the section with the same number here. It lists only what is new, changed or better supported since the module was verified.

## Summary of changes

- **2.6 Budgets:** a Meta page now gives the lower side of daily flexibility: spend on a day may vary up to 75% above or below the daily budget (a USD 100 budget can land between USD 25 and USD 175). The module said no Meta page stated this `[M]`
- **2.6 Budgets:** the caps now sit in one table: up to 175% of the daily budget on a day, 7 times the daily budget in a Sunday-to-Saturday week, up to 210% a day with budget sharing, and a mid-week proration of up to 25%. Whether 25% is still current is unresolved `[M]`
- **2.6 Budgets:** Advantage+ campaign budget has new rules: publish first, wait 2 hours before switching it again, one budget type and one bid strategy across ad sets, up to 200 ad sets, on by default for sales, leads and app promotion `[M]`
- **2.6 Budgets:** daily budgets through the Marketing API need an ad set longer than 24 hours, and lifetime budgets need an end time. Daily budgets also exclude VAT, so the charge can be higher `[M]`
- **2.2 Bid strategies:** before a cost cap is based on the cost per optimisation event, wait for about 50 events since the last significant edit `[M]`
- **2.2 and 2.3 Bid strategies and value optimisation:** cross-channel conversion optimisation accepts only highest volume and bid cap, so there is no ROAS goal or cost cap with it `[M]`
- **2.8 Changes and learning:** judge cost per result on data since the last significant edit; doubling a budget at 22:00 leaves two hours to spend the increase; moving budget between ad sets under Advantage+ campaign budget does not restart learning `[M]`
- **2.9 Pacing and theory:** costs rise as cheap optimisation events are used up, so switching off the ad set that looks dearest can raise the campaign average; extending a schedule can slow delivery `[M]`
- **2.12 Ad editing errors (new):** the iOS 14 campaign error list, the roles, permissions and locks that decide whether an ad can be edited, and what can change after publishing `[M]`
- **2.13 Profile visit and multidestination ads (new):** both list only highest volume, bid cap and cost cap (no ROAS goal), bill on impressions, and Marketing API creation of profile visit ads is in limited availability `[M]`
- **2.14 App campaigns on iOS 14.5 or later (new):** limits that touch bids and budgets, including at most 24 campaigns per app, and two Meta pages that disagree on the ad set limit `[M]`
- **Evidence:** dated practitioner views on cost caps, bid caps and Min ROAS (CTC, Jon Loomer) and an agency's pacing alert thresholds, none from a randomised test `[P]`

### New terms

- [**Min ROAS**](14-glossary.md#min-roas): the older name of the ROAS goal, a floor for return on ad spend (purchase value divided by spend) that the system tries to keep on average `[M]`
- [**multidestination ad**](14-glossary.md#multidestination-ad): one ad that can send the person who clicks to more than one place; Meta uses the word for profile visit ads (Instagram profile or Facebook Page) and for messaging ads (Messenger, WhatsApp or Instagram Direct) `[M]`
- [**profile visit ad**](14-glossary.md#profile-visit-ad): an ad whose goal is to bring people to an Instagram profile or a Facebook Page rather than to a website `[M]`
- [**budget sharing**](14-glossary.md#ad-set-budget-sharing): lets an ad set lend up to 20% of its daily budget to the other ad sets of the same campaign `[M]`

## What changed, section by section

### 0 Changes since 1 December 2026

**Module section:** [04 — Bidding and budget, whole module](04-bidding-budget.md) · **What changed:** new rules and new limits found on pages that carry no date, plus dated practitioner evidence

Four terms recur below. A [**Min ROAS**](14-glossary.md#min-roas) goal is the older name of what the module calls the ROAS goal: a floor for return on ad spend (purchase value divided by spend) that the system tries to keep on average. A [**multidestination ad**](14-glossary.md#multidestination-ad) is one ad that can send the person who clicks to more than one place; Meta uses the word for two different products, explained in 2.13. A [**profile visit ad**](14-glossary.md#profile-visit-ad) is an ad whose goal is to bring people to an Instagram profile or a Facebook Page rather than to a website. [**Budget sharing**](14-glossary.md#ad-set-budget-sharing) lets an ad set lend up to 20% of its daily budget to the other ad sets of the same campaign.

None of the Meta pages read for this update shows a publication date, so the first column says "undated" for them. They were read on 5 December 2026, four days after the module was verified, so "new" here means "not yet in the module", not "changed this week".

| Date | What changed | Where it matters (module section) | Tag |
|---|---|---|---|
| Undated Meta Help Centre page, read 2026-12-05 | One page now states, side by side, the daily cap of 175% of the daily budget, the weekly cap of 7 times the daily budget, up to 210% a day with budget sharing, and a mid-week proration of up to 25% of the daily budget. Another page says daily spend may vary up to 75% above or below the daily budget. The module said no Meta page gives the lower side | 2.6.1, 2.6.3, 5.2 | `[M]` |
| Undated, read 2026-12-05 | Advantage+ campaign budget has rules the module lacks: publish first, wait 2 hours before switching off, one budget type and one bid strategy across ad sets, up to 200 ad sets, switched on by default for sales, leads and app promotion | 2.6.2 | `[M]` |
| Undated developer pages, read 2026-12-05 | Daily budgets through the API need an ad set longer than 24 hours when an end time is set; lifetime budgets need an end time | 2.6.1 | `[M]` |
| Undated Help Centre page, read 2026-12-05 | Before setting a cost cap from the cost per optimisation event, wait for about 50 events since the last significant edit | 2.2.3 | `[M]` |
| Undated developer pages, read 2026-12-05 | Cross-channel conversion optimisation accepts only highest volume and bid cap | 2.2, 2.3 | `[M]` |
| Undated developer pages, read 2026-12-05 | New for the module: profile visit and multidestination ads list only three bid strategies (no ROAS goal), bill on impressions, and Marketing API creation of profile visit ads is in limited availability | 2.13 | `[M]` |
| Undated developer error list, read 2026-12-05 | Full list of iOS 14 campaign errors and the account and app limits behind them | 2.12, 2.14 | `[M]` |
| 2026-03-04 | Jon Loomer dates his view that manual bid controls give inconsistent delivery and sees them as most viable for purchase campaigns | 2.2, 4.1 | `[P]` |
| 2026-08-25 | CTC recommends Min ROAS and target ROAS as the starting point for Meta and Google, and says cost caps suit specific situations | 2.2, 3.1 | `[P]` |
| 2026-10-27 | A B2B software agency publishes pacing alert thresholds (15% daily, 10% weekly, three days in a row) | 2.9, 3.7 | `[P]` |

Sources: F4–F10, F13–F19, F42, F62–F66, F81–F83, F108–F111, F121, F141–F149, F164–F166, F173–F180, F185, F270–F274, F341.

### 2.2 The five bid strategies, one by one

**Module section:** [04 — Bidding and budget, section 2.2](04-bidding-budget.md) · **What changed:** new rule (a data condition for cost caps), new restriction (cross-channel conversion optimisation), more evidence

The module's five strategies are highest volume, highest value, cost per result goal (the cost cap), ROAS goal (Min ROAS) and bid cap. Most of what the new pages say about them repeats the module. Three things are new.

#### A data condition before you set a cost cap
**What the module says.** Enter a cost per result goal 10 to 20% above the average of the last 30 days, or run highest volume for two weeks if there is no history `[M]`.

**What Meta's page on editing and learning adds.** Before you use the cost per optimisation event as the basis of a cost cap, wait until the ad set has about 50 optimisation events since its last significant edit `[M]`.

**Why this makes sense `[I]`.** A cost per event is spend divided by events. With few events, one extra event moves the average a lot. Take USD 200 spent. With 5 events the average is 200 ÷ 5 = USD 40; one more event gives 200 ÷ 6 = USD 33.33, a change of 17%. With USD 1,000 spent and 50 events the average is USD 20; one more event gives 1,000 ÷ 51 = USD 19.61, a change of 2%. A cap copied from a 5-event average can therefore sit far from the cost the ad set will really have.

**What to do differently.** Check the event count in the ad set since the last significant edit (2.8) before you copy its cost per result into a cap. If the count is below about 50, either wait or use the 30-day account average as the module advises.

#### Which strategies cross-channel conversion optimisation accepts
Cross-channel conversion optimisation (module 03, section 2.9) lets one campaign optimise conversions that happen on a website and in an app. The developer page says that with or without Advantage+ campaign budget it supports only two bid strategies, `LOWEST_COST_WITHOUT_CAP` (highest volume) and `LOWEST_COST_WITH_BID_CAP` (bid cap) `[M]`. The cost cap and the ROAS goal are therefore not listed for it. The page adds that it works only with the sales (conversions) objective, with the optimisation goal `OFFSITE_CONVERSIONS`, and billing on impressions; it is not available on Audience Network, Messenger, Facebook Instant Articles or Placement Asset Customization `[M]`. Practical effect: if you plan a ROAS floor, you cannot combine it with this setup, as far as the page shows `[I]`.

#### Bid strategy values on destination-specific ad types
The developer pages for click to Instagram, multidestination messaging and profile visit ads each list the same three allowed values: `LOWEST_COST_WITHOUT_CAP`, `LOWEST_COST_WITH_BID_CAP` and `COST_CAP`, and say `bid_amount` is required for the bid cap and the cost cap `[M]`. The ROAS goal value is not on those lists. Details are in 2.13.

#### Creative testing and bid strategy
One AI-assistant answer says creative testing works only with highest volume and does not support cost cap or bid cap. It is tabled below as a claim to test, because no Meta page found says it `[A]`.

Sources: F28–F31, F42, F43, F44, F81–F85.

### 2.3 Value optimisation

**Module section:** [04 — Bidding and budget, section 2.3](04-bidding-budget.md) · **What changed:** new restriction (bid strategies under cross-channel optimisation), more evidence, one arithmetic correction

#### What is new
Only one Meta fact here is new for the module: the developer page for cross-channel conversion optimisation says it supports only highest volume and bid cap, so a ROAS goal and a cost per result goal are not available with it (see 2.2 for the full conditions and the event list) `[M]`. The page lists 11 supported events: purchase, complete registration, add payment info, add to cart, initiated checkout, search, content view, lead, add to wishlist, subscribe and start trial `[M]`. For app-promoted objects the custom event type must be one of these `[M]`. Value optimisation in the SKAdNetwork case still needs the value set turned on in Events Manager (module 2.3 and 09-app) `[M]`. Everything else found for this section agrees with the module (a change to a ROAS goal may or may not be significant, depending on size).

Sources: F81–F83, F88, F90, F92.

### 2.6 Budgets

**Module section:** [04 — Bidding and budget, section 2.6](04-bidding-budget.md) · **What changed:** number changed (the lower side of daily flexibility), new rules (Advantage+ campaign budget, API rules, VAT), new guidance on which budget type suits which case

#### Daily spend can also be lower than the daily budget
**What the module says.** A day may reach 75% above the daily budget; "no Meta page read states a lower bound" (3.5 and 5.1).

**What is true now.** The Help Centre page on troubleshooting delivery says that on a given day spend may vary up to 75% above or below the daily budget `[M]`. Worked example `[I]`: on a USD 100 budget a day can land between USD 25 and USD 175. Meta also says uneven delivery across ad sets or ads under Advantage+ campaign budget is normal `[M]`, and that spend may concentrate on one ad set rather than split equally `[M]`.

**What to do differently.** Do not diagnose a day at 30% of budget as a fault by itself. Judge the week against the weekly cap (7 times the daily budget). The lower side was previously only a practitioner's observation.

#### The caps in one place, and the mid-week figure
The "daily budget" Help Centre page states the following `[M]`.

| Cap | Without budget sharing | With budget sharing (20% shared) |
|---|---|---|
| Spend on one day, ending at midnight | up to 175% of the daily budget (USD 175 on USD 100) | up to 210% of the daily budget (USD 210 on USD 100) |
| Spend in a Sunday-to-Saturday week | up to 7 times the daily budget (USD 700) | up to USD 840 on a USD 100 budget |
| Mid-week start or change | Meta prorates the rest of the week; spend may rise by up to 25% of the daily budget for the rest of that week | Not stated |

Arithmetic behind the sharing column `[I]`: 20% of USD 100 is USD 20 shared, so (100 + 20) × 1.75 = USD 210 a day and (100 + 20) × 7 = USD 840 a week. This matches the module's USD 10 example scaled up by ten. The page's example assumes the daily budget stays the same all week `[M]`.

**Conflict still open.** The module said the mid-week example "probably predates" the 75% change and that the current figure is not confirmed. The same page now states 175% for a day and 25% for mid-week proration together. The page is undated, so it cannot settle whether 25% is still current for mid-week changes. Treat 25% as the stated mid-week figure, and 75% as the figure for ordinary days, until Meta separates them.

#### Daily and lifetime budgets in the Marketing API
These rules are new for the module and appear on the click to Instagram, multidestination and profile visit developer pages `[M]`.

- Either `daily_budget` or `lifetime_budget` must be greater than 0, in the account currency.
- A `daily_budget` is allowed only if the ad set lasts longer than 24 hours, measured as `end_time` minus `start_time`. If you set `end_time` to 0 or leave it empty, a daily-budget ad set runs with no end date.
- If you set a `lifetime_budget` you must also set an `end_time`.

Worked example `[I]`: an ad set from 09:00 to 20:00 the same day (11 hours) cannot take a daily budget of USD 50; give it a lifetime budget of USD 50 and an end time instead, or extend it past 24 hours. The minimum budget applies whether the ad set uses a daily or lifetime budget `[M]`. In Ads Manager, spend limits on budgets can be set or updated after publishing `[M]`.

**VAT.** Daily budgets exclude value-added tax charged on ad purchases, so the amount charged can be higher than the daily budget `[M]`. Example `[I]`: with 20% VAT, a USD 100 daily budget leads to a charge near USD 120 for the budgeted spend. The rate is the reader's own; the page gives none.

#### Advantage+ campaign budget: rules the module lacks
The module explains what the setting is (2.6.2). These conditions are new `[M]`.

1. Turning it on requires the campaign and all its ad sets to be published first.
2. After it is switched on or off there is a minimum wait of 2 hours before it can be switched again. If it was turned on less than 2 hours ago and must come off, pause the campaign and create a new one with ad set budgets.
3. All ad sets must use the same budget type (daily or lifetime), the same bid strategy (highest volume, bid cap or cost per result goal) and standard delivery. With highest volume they must also share the same delivery optimisation event. If selected ad sets mix daily and lifetime budgets, their budgets cannot be adjusted together.
4. More than 70 ad sets are allowed in one campaign, up to a maximum of 200. (The module already states that above 70 the bid strategy and the budget switch cannot be changed.)
5. Sales, leads and app promotion campaigns have it switched on by default.
6. It can be a daily budget (per day the campaign runs) or a lifetime budget; with a lifetime budget you can run ads on a schedule and budget optimisation still applies across ad set times.
7. At creation, switch on its toggle and choose daily or lifetime.

**How to judge it.** Do not judge the distribution by the average cost per optimisation event of each ad set; judge by the total results and the average cost per event for the whole campaign, and review results at campaign level `[M]`. Meta's example: a USD 30 campaign budget, 15 opportunities to show the ad across three ad sets, and 12 optimisation events for the USD 30 at campaign level; that is USD 2.50 per event on average `[I]`. Eligible advertisers may see experimentally proven Advantage+ campaign budget recommendations in opportunity score `[M]`.

**Why this matters.** Ad sets under it do not re-enter learning merely because budget moves between them; the first learning period takes as long as under ad set budgets; adding an ad set does not send the others back into learning `[M]`. A change to the campaign budget or the campaign bid strategy can send several ad sets back to learning (2.8).

#### Which budget type suits which case
The module said Meta gave no recommendation on budget type for scaling. Meta's comparison page does say who each option suits, without naming scaling `[M]`.

| Option | Suits you if |
|---|---|
| Ad set budgets | The value of your ad sets differs greatly and manual bidding cannot express it; your ad sets have mixed optimisation goals or bid strategies; you need much tighter control over spend by ad set |
| Advantage+ campaign budget | You accept flexible spending across ad sets; you measure at campaign level; you want simpler setup; you value all ad sets equally. It lets you set minimum and maximum spend per ad set |
| Ad set budget sharing | You have budget constraints but want to optimise for the best opportunities; you want delivery to favour higher-performing ads without separate budgets. The shared 20% moves up or down in real time |

Meta recommends Advantage+ campaign budget for campaigns with at least two ad sets `[M]`.

#### Ad set budget sharing: additions
The module's 2.6.3 is correct on the 20% and the examples. Add: sharing is set up by choosing Budget strategy "Ad set budget" in campaign setup; it needs at least two ad sets in the same campaign; it does not apply when only one ad set is still running after the others end; turning it on or off does not change total campaign-level spend; and it may not be available to every advertiser yet `[M]`.

Sources: F15, F16, F17, F108–F120, F121–F129, F130–F136, F137–F139, F141–F149, F153–F158, F159–F163, F164–F166, F168–F172, F173–F180, F185–F186, F188–F198, F341.

### 2.8 Budget and bid changes, scaling and the learning phase

**Module section:** [04 — Bidding and budget, section 2.8](04-bidding-budget.md) · **What changed:** more evidence, new details on what does not restart learning

The module's list of significant edits and its timing rules (15 minutes, seven days, USD 100 to USD 101 versus USD 100 to USD 1,000) are all confirmed by the pages read. These are the additions.

#### What does not restart learning under Advantage+ campaign budget
Moving budget between ad sets inside a campaign does not send ad sets back into learning; adding an ad set to the campaign does not send the others back; the first learning period takes as long as with ad set budgets `[M]`. Adjusting the campaign budget or switching the campaign bid strategy, however, can send several ad sets back at once `[M]`.

#### Changing the bid strategy or goal after publishing
The Help Centre page on editing says the optimisation goal and the bid strategy can be changed after publishing `[M]`. This sits beside the module's limits: a ROAS-goal campaign under Advantage+ campaign budget cannot switch strategy, and a bid strategy change is a significant edit. Read it as "the field is editable in general, and the result is a learning restart". The exact cases that are locked are those in module 2.2.

#### Pausing and late-day edits
Extensive pausing can interfere with the system's ability to optimise delivery and budget, and the system works to catch up and adapt over time `[M]`. Meta's example for late edits: doubling the daily budget at 22:00 leaves the system only two hours to spend the increase `[M]`. Arithmetic `[I]`: from USD 100 to USD 200, the extra USD 100 has 2 of 24 hours (8.3% of the day) in which to be spent. The practical rule is to make budget changes early in the day and judge the day after.

#### Where to look when delivery slows
Use breakdowns in Ads Manager to see when delivery slowed or stopped, and check the campaign activity history for setup changes made just before `[M]`. For a boosted Instagram ad, changing the goal, audience or creative means ending the ad and creating a new one (see 2.12) `[M]`.

Sources: F167–F172, F91, F241–F246.

### 2.9 Pacing and bidding theory

**Module section:** [04 — Bidding and budget, section 2.9](04-bidding-budget.md) · **What changed:** new rule (extending a schedule), more evidence from one agency's pacing practice

#### Extending a campaign schedule
The module's pacing section is about research. One practical rule is new: extending the campaign schedule can make the delivery system re-evaluate pacing and slow delivery `[M]`. The mechanism is the module's: pacing spreads the budget over the remaining time, so a new end date changes the plan `[I]`. Example `[I]`: a lifetime budget of USD 700 with 3 days left is planned at about USD 233 a day; extending the end date by 4 days moves the plan to about USD 100 a day, and the system may spend less per day than before. Meta gives no figure for the slowdown. If you must extend a campaign, do it early and expect a few days of different delivery.

Sources: F269.

### 2.11 Dated changes that affect bidding and budget

**Module section:** [04 — Bidding and budget, section 2.11](04-bidding-budget.md) · **What changed:** no new dated change found

No fact for this part adds a dated change to the module's table. One developer page lists, among iOS 14 errors, a maximum iOS version for this campaign type, but the page text shows a placeholder and no number `[M]`, so nothing can be dated. The undated rules found for this update are in section 0. The module's table stays as it is.

Sources: F275.

### 2.12 Ad editing errors and error codes (new)

**Module section:** not in module 04 (new); related: [09-app](09-app.md) · **What changed:** new feature (error list and edit rules)

This section lists the errors that stop you from creating or editing an app install campaign for iOS 14 and later, and the plain rules for editing ads. Error code 1860014 has no description in the sources read, so it is not described here (see the unknown list).

#### iOS 14 campaign errors and what each means
Developer pages list errors that appear when you create or edit an iOS 14 campaign through the Marketing API `[M]`. In plain words, "iOS 14 campaign" means an app install campaign for people on iOS 14.5 or later, where Apple's tracking prompt limits measurement (module 09, sections 2.6 and 2.7).

| Error or message | What it says | Reading `[I]` of what to do |
|---|---|---|
| 1870125 | App activity Custom Audiences cannot be used for inclusion when you create or edit an iOS 14 campaign | Remove the app activity audience from the inclusion targeting |
| 1870141 | App connections cannot be used for iOS 14 campaigns because of iOS 14.5 changes | Remove app-connection targeting |
| iOS apps only | iOS 14 campaigns can only promote iOS apps | Use a separate campaign for Android |
| Ad account limit | Meta limits how many ad accounts can promote one app in iOS 14 campaigns (the number is not given) | Check the Apps section of Advertising settings |
| iTunes app ID | An iOS 14 campaign requires an iTunes app ID | Enter the App Store ID |
| Target cost | Target cost bid strategy is not available for iOS 14 campaigns | Use highest volume, optionally with a bid cap |
| Objective | All iOS 14 campaigns must use the app installs objective | Choose it |
| Buying type | To reach iOS 14 devices with app installs, the campaign buying type must be auction | Do not use reservation |
| Deferred deep links | Not available for this ad because of Apple's iOS 14 policy | Use a standard deep link or none |
| Ownership | App ownership must be verified before you create a campaign with that app ID | Verify the app |
| Minimum days | A cost cap or ROAS goal needs a campaign scheduled for at least a minimum number of days (a placeholder in the page) | The Help Centre says to run for at least three days; see 2.14 |
| Value optimisation | The value set must be turned on in Events Manager first | Turn it on there |

Sources for this table: the error list `[M]`. A placeholder in the page text means Meta's page shows no number; do not assume one.

#### Editing ads and the rules that decide it
- To edit ads in Ads Manager from a business Instagram account, that account must be linked to a Facebook Page `[M]`.
- You need an ad account admin role, or an admin must give you admin or advertiser role. Anyone with advertiser or admin role can publish, edit or delete ads, including ads they did not create; people and roles are managed in ad account settings `[M]`. Changing a budget requires admin access `[M]`.
- For ads about social issues, elections or politics, changing the ad disclaimer counts as a significant edit and restarts learning `[M]`.
- Active Instagram ads can have budget or duration edited from the Instagram app or instagram.com. In the app: Professional dashboard, then Ad tools, then View Insights below the ad. On instagram.com: Dashboard, then Edit under Manage ads `[M]`. An active Instagram ad's budget can only be increased; to lower it, end the ad and create a new one `[M]`.
- After you publish, a new ad is reviewed and shows the status PENDING_REVIEW, then ACTIVE once approved; pausing a campaign makes its ad sets and ads show CAMPAIGN_PAUSED `[M]`. For app campaigns, insert the link that matches the destination: website link, iOS deep link or Android deep link `[M]`.

Sources: F1–F3, F5–F14, F32, F40, F90, F276–F280, F328, F329, F337–F340.

### 2.13 Profile visit and multidestination ads (new)

**Module section:** not in module 04 (new); related: [08-leads-messaging](08-leads-messaging.md), [03-campaign-structure](03-campaign-structure.md) · **What changed:** new feature (budget and bid limits for these ad types)

**What they are.** A [**profile visit ad**](14-glossary.md#profile-visit-ad) is an ad whose result is a visit to an Instagram profile (destination `INSTAGRAM_PROFILE`), a Facebook Page (destination `FACEBOOK_PAGE`), or either one chosen per person (destination `INSTAGRAM_PROFILE_AND_FACEBOOK_PAGE`) `[M]`. The either-one version is a [**multidestination ad**](14-glossary.md#multidestination-ad) in the profile-visit sense: Meta sends each clicker to the Instagram profile or Facebook Page it predicts that person is most likely to engage with `[M]`. Meta uses "multidestination" a second time for messaging ads (click to multidestination), where one ad lets people start a conversation in Messenger, WhatsApp or Instagram Direct, set by the destination `MESSAGING_INSTAGRAM_DIRECT_MESSENGER_WHATSAPP` `[M]`. The two products share a name and billing rules, and differ in goal.

**Why the bid and budget rules look the same.** All of these ad sets bill when the ad is shown, so `billing_event` must be `IMPRESSIONS` on every page read `[M]`. That is the same unit as the module's bid arithmetic (2.1): the bid strategy turns your goal into a per-impression bid `[I]`.

#### Bid strategy and amount
For click to Instagram, multidestination messaging and Facebook Page and Instagram profile visit ad sets, the allowed `bid_strategy` values are `LOWEST_COST_WITHOUT_CAP`, `LOWEST_COST_WITH_BID_CAP` and `COST_CAP`. `bid_amount` is required for the bid cap and the cost cap `[M]`. The ROAS goal (`LOWEST_COST_WITH_MIN_ROAS`) is not on any of these lists. Reading `[I]`: for these ad types there is no documented way to set a Min ROAS goal, which fits their goals (conversations, profile visits) having no purchase value to defend. Example `[I]`: a profile visit ad set with `COST_CAP` and a `bid_amount` of 2.00 in account currency asks for about USD 2.00 per profile visit on average; with the bid cap the 2.00 would be the most paid per predicted visit.

#### Optimisation goal, objective and other required settings
| Ad type | Allowed objective | Optimisation goal | Other required settings |
|---|---|---|---|
| Click to Instagram | `OUTCOME_ENGAGEMENT`, `OUTCOME_SALES` or `OUTCOME_TRAFFIC` | Not fixed on the page read | `destination_type` `INSTAGRAM_DIRECT`; `promoted_object.page_id`; `special_ad_categories` field required |
| Click to multidestination (messaging) | Same three | `CONVERSATIONS` | `page_id`; WhatsApp needs a business number connected to the Page; Instagram needs a business account connected to the Page; special ad categories must be NONE or empty; default greeting "Hello! Can I get more info on this?" |
| Facebook Page visit | `OUTCOME_ENGAGEMENT` or `OUTCOME_TRAFFIC` | `PROFILE_VISIT` when the objective is traffic; `PROFILE_AND_PAGE_ENGAGEMENT` when it is engagement | `destination_type` `FACEBOOK_PAGE`; call to action `VISIT_PROFILE` |
| Instagram profile visit | `OUTCOME_ENGAGEMENT` or `OUTCOME_TRAFFIC` | As above | `destination_type` `INSTAGRAM_PROFILE`; Page must have a connected Instagram business account; call to action `VIEW_INSTAGRAM_PROFILE`; can be built from an existing Instagram post |
| Multidestination profile visit | `OUTCOME_ENGAGEMENT` or `OUTCOME_TRAFFIC` | As above | `INSTAGRAM_PROFILE_AND_FACEBOOK_PAGE`; both calls to action; `asset_feed_spec` type `UNIFIED_PROFILE_VISIT_DESTINATION` |

All are `[M]`. Special ad categories (housing, credit, employment, politics) are not supported for profile visit or multidestination ads, so the field must be NONE or an empty array `[M]`. Messaging multidestination creatives need `asset_feed_spec` type `DOF_MESSAGING_DESTINATION`, an `instagram_user_id`, and call-to-action entries matching the ad set destination `[M]`.

#### Budget limits
The daily and lifetime rules of 2.6 apply: a budget above 0 in account currency; a daily budget only for ad sets longer than 24 hours; a lifetime budget needs an end time `[M]`. An active Instagram ad promoted from the app can have its budget increased but not decreased; to decrease it, end the ad and create a new one `[M]`. Which performance goal needs a bigger budget follows Meta's rule that some results cost more (a conversion costs more than a landing page view) `[M]`; for a profile visit goal the daily budget rule of about ten times the cost of the performance goal applies by extension `[I]`: at USD 0.50 per profile visit, about USD 5 a day.

#### Availability
Creating profile visit ads through the Marketing API is in limited availability and rolling out gradually; advertisers without access can contact their Meta representative or create profile visit ads in Ads Manager `[M]`. Whether the budget and bid limits differ in Ads Manager is not stated.

#### Mistakes
Using `bid_strategy` ROAS goal for these ad types; leaving `end_time` empty with a lifetime budget; setting a daily budget on a same-day flight; assuming "multidestination" always means messaging.

Sources: F4, F28–F31, F108–F120, F181, F183, F281–F329.

### 2.14 App campaigns on iOS 14.5 or later (new)

**Module section:** not in module 04 (new); related: [09-app, sections 2.6 and 2.7](09-app.md) · **What changed:** new feature (limits that apply to bidding and budget in iOS 14+ campaigns)

**What it is.** App campaigns for iOS 14.5 or later are app install campaigns where Apple's tracking prompt means Meta measures results with Aggregated Event Measurement or SKAdNetwork instead of individual tracking (module 09). This section collects the limits that touch bids and budgets.

#### Strategy and structure rules
Meta's Help Centre recommends: use highest volume (lowest cost), optionally with a bid cap; if you use a cost cap, schedule ad sets for at least three days; use Advantage+ app campaign ads and an Advantage+ campaign budget, and test creative in other campaigns `[M]`. The developer error list adds that target cost is not available for iOS 14 campaigns, the objective must be app installs and the buying type auction (2.12) `[M]`. Sales, leads and app promotion campaigns have Advantage+ campaign budget on by default `[M]`. Standard limits for campaigns, ad sets and ads still apply to iOS 14+ audiences `[M]`.

The pages differ in names, so one question is open: the Help Centre allows a cost cap with three days, while the developer list says target cost is unavailable. A developer page states that target_cost was deprecated from Marketing API v9, that cost cap is to be used instead, and that campaigns on target_cost were paused `[M]` ([source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/overview/bid-strategy.md)). No page says target cost and cost cap are the same strategy, so read them as different `[I]`.

#### Account and campaign limits
- Each app can have at most 24 campaigns for iOS 14+ app promotion `[M]`.
- An account running iOS 14+ campaigns can also run campaigns for iOS 13.7 or earlier and for Android; the iOS 14+ changes do not apply to those people `[M]`.
- You choose Aggregated Event Measurement or SKAdNetwork as the attribution method for iOS 14+ campaigns; create specific iOS 14+ campaigns when planning `[M]`.
- If the app sends events server to server, SKAdNetwork events are not sent automatically: set up the SKAdNetwork API in Events Manager `[M]`.
- The app must use Facebook SDK 8.0 or later and a minimum version of the measurement partner's SDK (no number on the page) `[M]`.
- The ad account needs permission from the app owner to run app installs for that app, and must have access to every app and pixel promoted object used in cross-channel setups `[M]`. Repeat the subscribed-apps call once for each ad account that should send events `[M]`. Some accounts cannot yet create iOS 14 campaigns; Meta says permission is coming `[M]`.
- Check running app campaigns in the Apps section of Advertising settings `[M]`.

Sources: F7–F14, F22–F24, F32, F39–F41, F199, F330–F347.

### 2.6 Budgets (further points)
**Module section:** [04 — Bidding and budget, sections 2.6.1–2.6.4](04-bidding-budget.md) · **What changed:** new rules and definitions (spending limits, budget-level choice, pausing and billing, how a campaign budget spreads money)

#### Spending limits: the daily and weekly limits Meta applies
The module (2.6.4) names Meta's own daily spending limit as one of three "limits" and says only that you may have reached it if ads are paused with budget left. Meta's help pages say more. The **daily spending limit** is the most Meta may spend in one day when better opportunities exist, and the **weekly spending limit** is the most Meta may spend in a Sunday-to-Saturday week `[M]`. The week is the same Sunday-to-Saturday week that the module's flexibility rule uses `[I]`. For ad set budget sharing, Meta states that the maximum weekly ad set spend includes the shared budget per week as well as the shared budget per day, which is the arithmetic the module already shows (USD 84 in its example) `[M]`.

What to do differently: when spend stops with budget left, check the weekly limit as well as the daily one; a day-by-day check misses a week that has already used its allowance `[I]`.

#### Pausing an ad and the bill that still arrives
Pausing an ad stops new charges, but a bill for charges already accrued may still arrive `[M]`. Such a bill covers only what was accrued before the ad stopped and does not mean the ad is running again `[M]`. Reading `[I]`: a bill dated after a pause is not by itself evidence that the pause failed; compare the date of the charges with the date of the pause in the billing view.

#### Where to change the budget, and which level to choose
- If the budget is not set at campaign level, it is changed at the ad set level `[M]`.
- Meta says ad set budgets suit you when you want to control how much each ad set spends, and when audience sizes differ a lot between ad sets `[M]`. This adds Meta's own reasons to the module's trade-off in 2.6.2, which until now carried the practitioner view only.
- On the campaign setup screen, the three-dot icon in the top right corner creates an ad set; after choosing the budget strategy you still finish creating the ad sets and ads `[M]`.
- After publishing, a campaign's name can be changed and its spending limit can be set or updated; the currency amount of a budget can be changed only while campaign budget optimisation is turned off `[M]`. Meta does not say on that page whether "turned off" refers to bulk editing or to every edit path, so the module's rule (campaign-level budgets are changed through Advantage+ campaign budget) stands until a page says otherwise `[I]`.

#### How a campaign budget spreads money across ad sets
Meta adds four statements to the module's description of Advantage+ campaign budget `[M]`:
- Spend can shift toward better ad sets and away from underperforming ones.
- Optimisation still happens when the active ad sets have different start and end times.
- Spend across ad sets may not be equal.
- Most of the budget may go to one ad set if that gives the best overall results.

The mistake this prevents: reading an uneven split as a fault and adding minimum spend targets to force equality. The module already warns that minimums are a best-effort floor `[I]`.

#### Opportunity score and budget recommendations
Meta says that when an account is eligible, the opportunity score can give budget recommendations that are "experimentally proven" `[M]`. Meta also says a high score does not by itself predict actual or future performance `[M]`. The two statements fit together only as follows `[I]`: the recommendation was tested as a type of change, but the score for your account is not a forecast of your results. The module's 2.8 rule (do not treat the score as a guarantee) is unchanged.

Sources: F417, F418, F421–F425, F426, F427, F441, F442, F444, F463–F465, F474–F477.

### 2.8 Budget and bid changes, scaling and the learning phase (further points)
**Module section:** [04 — Bidding and budget, section 2.8](04-bidding-budget.md) · **What changed:** new rule (how to read costs after a change) and added troubleshooting steps

#### Reading cost per result after an edit
When you judge cost per optimisation event against a cost control, Meta says to look at data since the last significant edit, not the whole life of the ad set `[M]`. If the last significant edit was seven days ago, the most useful reporting range is the last seven days `[M]`. About 50 optimisation events since that edit indicate that current costs are more stable `[M]`. The module already gives 50 results as the learning threshold; the new point is the second use of the same number: it is also Meta's marker for when a cost reading can be trusted `[M]`.

Why this matters `[I]`: a report range that reaches back before the edit mixes two different delivery states, so the average describes neither. Worked example: a cost per result goal was changed 7 days ago; the 30-day average cost is USD 42, but the last 7 days show USD 31 over 55 events. The 7-day figure is the one to compare with the goal; the 55 events exceed 50. (Numbers invented for the illustration.)

#### Choosing the optimisation goal when delivery is stuck
- An ad set's performance goal can differ from the campaign's ad objective `[M]`. Some performance goals exist only with a specific objective and conversion location, and Ads Manager lists them `[M]`.
- A higher-funnel event, such as link clicks instead of conversions, is an option when an ad set cannot reach enough events `[M]`. The cost is that the system then optimises for the easier action, which may be less valuable `[I]`; the module covers this in 2.2.7.
- To improve performance, Meta may prioritise higher-quality clicks `[M]`.
- Creative limited or Creative fatigue can appear in the Delivery column of an ad set or ad; increasing audience size can help avoid audience fatigue; if you are still stuck, troubleshoot at a different level of the campaign structure (campaign, ad set or ad) `[M]`.

#### One edit does not reset the rest
Meta says an edit made at the ad set level does not cause other ad sets in the same campaign to re-enter learning `[M]`. The module already states this, so there is no change.

Sources: F450, F455–F457, F459–F462, F478–F480.

### 2.9 Pacing and bidding theory (further points)
**Module section:** [04 — Bidding and budget, section 2.9 and 2.1](04-bidding-budget.md) · **What changed:** new explanation (why costs rise as cheap results run out)

#### Why the average cost rises as cheap optimisation events are used up
Within an ad set, optimisation events do not all cost the same. Meta says that as the cheap events are used up, spending moves to more expensive ones so that the budget keeps being spent `[M]`. The number of events, and the ratio of cheap to expensive ones, varies from ad set to ad set, and advertisers usually cannot see the total number of opportunities per ad set or the cost of each result when running reports `[M]`.

This is the mechanism behind the module's statement (2.8) that costs rise as you scale: more budget buys the next-best events `[I]`. Meta's own example shows a consequence that surprises people. In the example, ad set A gets two optimisation events for USD 5 each when budgets are split evenly, the campaign's average cost per optimisation is USD 2.50, and switching off the ad set that looks most expensive would reduce results, so Meta does not recommend it. With ad set A turned off, the average cost per optimisation rises to USD 2.73 `[M]`.

Why switching off the dearest ad set can raise the average `[I]`: an ad set's average hides the cheap events it also buys first. Removing the ad set removes those cheap events along with the expensive ones, and the remaining budget is pushed onto the next, dearer events elsewhere. The page does not give enough figures to rebuild the USD 2.50 and USD 2.73 from scratch, so treat the mechanism as the point and the numbers as illustrations.

What to do differently: judge an ad set by whether total results fall when you remove it, not by its average cost alone `[I]`.

#### Pacing seen in one account (practitioner)
See the evidence table below for a 30-day audit of three campaigns in a B2B software account where spend ran 30% under plan in one week and 34% over in the next.

Sources: F428–F434; evidence table below: F520–F535.

### 2.12 Ad editing errors and error codes (further points)
**Module section:** new section in this supplement; the module has no editing section, but 2.6.1 and 2.8 mention what a change does · **What changed:** new feature (what blocks an edit)

#### What you need before you can edit an ad
- **Page role.** To edit ads on a Facebook Page you must be a Page admin or have an admin assign you a Page role `[M]`. Changing the Page that represents an ad needs admin or advertiser permission `[M]`.
- **Pixel permission.** You need permission to any pixel used in an ad before you can edit that ad; an admin can grant it `[M]`.
- **Where the ad was made.** An ad created from Meta Business Suite or a Facebook Page cannot be edited, deleted or duplicated in Ads Manager; it must be handled in the tool where it was created `[M]`.
- **Deleted post.** An ad that uses a Page post which was later deleted from the Page cannot be edited; you need a new ad or a different post `[M]`.
- **Boosted content.** Once a post, story or reel is boosted, its ad goal, audience and creative cannot be changed `[M]`.

#### What can change after publishing
Published and draft campaigns can both be edited, but after publishing only a short list of settings can be changed and most others are locked `[M]`. The page lists these as changeable: a campaign's name and spending limit; the currency amount of a budget (only while budget optimisation is off); an ad's name; an ad's creative (headline, text, image and call to action) `[M]`. The call-to-action button cannot be edited on any ad that uses an existing post `[M]`. If selected ad sets use different saved audiences, editing the audience creates a new audience `[M]`. Changes to a campaign can take up to 15 minutes to take effect, as the module says for budgets `[M]`.

Campaigns with more than 70 ad sets face limits on which edits can be made after publishing `[M]`. The module already records that such a campaign cannot change its bid strategy or turn the campaign budget off.

#### API error: "Creative Must Provide enroll_status for Standard Enhancements"
On API v17.0 and later, this error means you must follow Meta's Standard Enhancements guide when creating the creative `[M]`. The sources give no more detail on what the field contains.

#### Ad recommendations webhook
A **webhook** is a web address of yours that Meta calls when something happens. To receive ad recommendations this way, you make a subscription call with an app access token that registers the `ad_recommendations` field and sets your callback URL `[M]`. Meta then sends a verification GET request to the callback URL, and your endpoint must echo `hub.challenge`; otherwise the subscription does not succeed `[M]`.

Sources: F370, F400–F402, F435–F449, F454, F458.

### 2.13 Profile visit and multidestination ads (further points)
**Module section:** new section in this supplement · **What changed:** new feature (set-up fields and limits; no bid limits published)

A **profile visit ad** sends people to a Facebook Page or an Instagram profile; a **multidestination ad** offers several destinations (for example, messaging apps and a profile) from one ad. The facts below come from Meta's developer pages for building them through the API.

#### Fields shared by the profile visit pages
| Level | Rule | Page it comes from |
|---|---|---|
| Campaign | `status` accepts PAUSED or ACTIVE. A PAUSED campaign pauses its active ad sets and ads, which then show the effective status CAMPAIGN_PAUSED `[M]` | Facebook Page visit and multidestination profile visit |
| Ad set | `bid_strategy` is optional and is chosen to suit the advertiser's goals `[M]` | Facebook Page visit |
| Ad set | If `start_time` is empty the ad set starts at the current time; if `status` is empty it is ACTIVE; allowed values are ACTIVE, PAUSED, DELETED, ARCHIVED `[M]` | Facebook Page visit |
| Ad set | `promoted_object` must include `page_id`, the Page that receives the traffic `[M]` | Facebook Page visit |
| Ad set | `targeting` is required `[M]` | Facebook Page visit |
| Creative | `object_story_spec` must include the `page_id` (Facebook Page visit) or the `instagram_user_id`, the Instagram business account that receives the traffic (Instagram profile visit) `[M]` | both |
| Creative | To reuse a Page post, `object_story_id` takes the form postOwnerID_postID `[M]` | Facebook Page visit |
| Multidestination | Each `call_to_actions` entry needs a `type` and a `value` holding the destination link `[M]` | multidestination profile visit |
| Ad | Needs a creative: an existing `creative_id` or a new creative with all required fields; `status` is required `[M]` | all |

You also need permission to advertise for the Page you use, and images or videos must be uploaded to Meta servers before use `[M]`.

Bid limits: the one bid-related statement in these pages is that `bid_strategy` is optional (above). No page found gives a minimum or maximum bid, a default strategy or a cost goal range for profile visit or multidestination ads `[I]`. The module's rules for the five strategies (2.2) are therefore the only guidance; the pages do not say whether any strategy is excluded.

#### Click-to-Instagram messaging ads
- Allowed optimisation goals depend on the campaign objective: ENGAGEMENT can optimise for CONVERSATIONS or LINK_CLICKS; SALES for CONVERSATIONS, OFFSITE_CONVERSIONS, LINK_CLICKS, IMPRESSIONS or REACH; TRAFFIC for CONVERSATIONS, LANDING_PAGE_VIEWS, LINK_CLICKS, IMPRESSIONS, REACH or POST_ENGAGEMENT `[M]`.
- The app user needs the permissions ads_management, pages_manage_ads, pages_read_engagement and pages_show_list; the creative needs `instagram_actor_id`, the Instagram Account ID `[M]`.
- The greeting message is customised with `page_welcome_message` under `object_story_spec`; the greeting and automated response can use the placeholders user_first_name, user_last_name, user_full_name and page_name `[M]`.
- When a post is used as an ad, the IABP ID can be given as `object_id` instead of `page_id` `[M]`.
- An ad is published through the API by a POST to `/<AD_ID>` with status ACTIVE; if no ad set status is given it defaults to ACTIVE `[M]`.

#### Click-to-multidestination messaging ads
Optimisation goals again depend on the objective. `start_time` defaults to the current time and ad set `status` to ACTIVE `[M]`. Inside `page_welcome_message`, icebreaker titles must be 80 characters or fewer, icebreaker responses 300 or fewer, and the message text 300 or fewer `[M]`. Each ad requires a creative (an existing `creative_id` or a new one with all required fields) `[M]`.

Sources: F361–F365, F366–F369, F371–F380, F381–F399.

### 2.14 App campaigns on iOS 14.5 or later (further points)
**Module section:** new section in this supplement; see also [09-app](09-app.md) · **What changed:** new rules (error-code list; website and app events counted together); two Meta pages disagree on the ad set limit

#### Error conditions for iOS 14 campaigns
Meta's iOS 14 error-code reference lists conditions that stop a campaign from saving or publishing `[M]`:

| Condition | Rule |
|---|---|
| Campaign type | Cannot be changed after the campaign is published |
| Store link | An iTunes URL is required |
| Optimisation | All ad sets in one campaign must use the same ad delivery optimisation; link clicks optimisation is not supported |
| Billing | App installs cannot be both the billing event and the delivery optimisation |
| Size | A maximum of 5 ad sets in one campaign |
| App | The app promoted in each ad set must be the app the campaign promotes |
| Minimum version | iOS 14.0 is the earliest version allowed |
| App events | App events optimisation needs app events set up in Events Manager first; a selected event must be set up as an available conversion event or chosen again there |
| Measurement partner | Support for apps that use a third-party mobile measurement partner is still in progress |
| Web events | Every domain must be associated with a pixel event pair and an ad before the ad can publish; if a published ad set's event is not set up on a domain, duplicate the ad set before choosing a new event |
| Waiting time | After conversion events are updated and the ad is paused, the ad must wait 72 hours before it can run again |

All of these are `[M]`. As of December 2026 the reference carries no dates for the individual rules.

#### The help page for iOS 14+ campaigns says something different about size
Meta's Help Centre states that each iOS 14+ campaign can have only one optimisation type; that each Advantage+ app campaign can contain only one ad set with one fixed optimisation choice; that manual setup is not supported for these campaigns (only Advantage+ setup); and that only auction buying is available, not reservation buying `[M]`. It advises consolidating (grouping campaigns and ad sets, using an existing product catalogue, avoiding audience overlap, using placement asset customisation and working with Meta business partners) and warns that creating such a campaign may mean adjusting ad accounts, campaigns and ad sets `[M]`.

The two pages disagree on the number of ad sets: the developer error reference says up to 5 per iOS 14 campaign, the Help Centre says one per Advantage+ app campaign. Neither page says which applies to which campaign type, so for an Advantage+ app campaign plan on one ad set and treat 5 as a ceiling from the error reference only `[I]`.

#### Website and app conversions counted together
Meta's page on omnichannel conversion optimisation says that when one impression leads to a website conversion, an in-app conversion, or both, all of those conversions count as optimised events `[M]`. Set-up rules on the same page: every `custom_event_type` in the app and the pixel must be the same event; every object store URL must be associated with the app ID in the app settings at developers.facebook.com; an ad needs a `tracking_specs` entry, and its `pixel_id` and `application_id` must match those in `promoted_object`; ad creation needs a creative as an ID or a spec; only one of ios, ipad or iphone may appear in `platform_specs` `[M]`. For Advantage+ catalog ads, `template_url_spec` sets deep links and can use dynamic fields such as product URL or ID; manual upload ads use `omnichannel_link_spec`, whose web URL must equal the link in `link_data` and whose `application_id` must match the one in `omnichannel_object` inside `promoted_object` `[M]`. Advertisers must insert the link matching their destination: a website link, an iOS deep link or an Android deep link `[M]`. Support for the SUBSCRIBE and START_TRIAL events is still under consideration, not confirmed `[M]`.

Sources: F349–F360, F403–F416, F466–F473.

## Practitioner evidence on these changes

#### Evidence that moved since the module (summary)
Three practitioner items carry dates that the module did not have or that sharpen what it says. They are tabled in full under 2.2 and 2.9.

| Who and when | What they found or do | Conditions | Relation to the module |
|---|---|---|---|
| Jon Loomer, 2026-03-04 | Manual bid controls would likely cause very inconsistent delivery and results; he sees them as most viable when the campaign optimises for purchases | Opinion; podcast answer; no data | Adds a date and a condition to the module's undated statement in 4.1 |
| CTC, 2026-08-25 | Use Min ROAS and target ROAS as the starting point; cost caps and cost-per-result bidding are for specific situations, not the base of an account | Agency view from its own portfolio; says account results vary | Agrees with the module's note that CTC defaults to ROAS floors |
| Tripledart (agency), 2026-10-27 | Pacing alerts at 15% daily and 10% weekly, after three consecutive days | Opinion; no sample | New; see 2.9 |

Sources: F63–F66, F273–F274.

#### Cost caps, bid caps and minimum ROAS
Practitioners mostly repeat the module's cautions (a cap guarantees nothing) and add three kinds of new material: the CTC audit's headline numbers, bid-shock recipes for new ad sets, and advice on running creative tests under a ROAS goal. None of the new numbers comes from a randomised test.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| AdManage (vendor), 2026-02-11 | A cost cap or bid cap guarantees neither cost per acquisition, profit nor full delivery; a hard cost goal can leave budget unspent; a restrictive bid cap cuts the auctions you can enter; raising the budget does not fix an unreachable goal and does not make a cap a spending limit; save settings and read delivery diagnostics before changing a cap; use a native experiment because duplicating a campaign is not randomised; log bid strategy, amount, budget, IDs and dates | Opinion, no sample | Agrees with the module (2.1, 2.2.3, 2.2.5, 2.6.4) |
| AdManage (vendor), 2026-02-11 | Do not change bids, audiences, creative and budget together and then credit one of them | Opinion | Agrees with the module's "each is a separate test" |
| agrowth.io (author), no date | Keep a manual bid cap at 3 to 5 times target CPA until the ad set gets past early auction resistance; then lower it in 10 to 15% steps, only while hourly spend stays above USD 10 an hour; run a new ad set on highest volume for its first 4 to 6 hours | Opinion; no data shown | Adds to the module; Meta gives no formula for a first cap. Example `[I]`: a USD 25 target CPA gives a starting cap of USD 75 to 125; a USD 100 cap lowered once by 10 to 15% becomes USD 85 to 90 |
| Strike Social (agency), updated August 2025 | If a cost cap must stay, raise it gradually, starting with +20% | Opinion; Instagram ads | Compatible with Meta's "increase or remove the cap"; the 20% is the author's. Example `[I]`: a USD 40 cap becomes USD 48 |
| CTC (agency), 2026-08-06 | Study of USD 200 million across 253 accounts, March 2025 to July 2026, DTC ecommerce. Min ROAS campaigns delivered 96.5% of target weighted by spend, but 67% of accounts were more than 5% below target when measured one at a time. In one account an average bid of USD 78 gave about USD 108 per result under a cost per result goal. Bid cap delivered 123% of target in a USD 3 million subset, which the author calls a limitation. CTC then made bid cap its default | Self-reported; method partly published | Numbers already in the module (3.1); the new items are the account-by-account versus weighted split and the stated limitation |
| CTC (agency), 2026-08-25 | In a sample of 320 Meta accounts from March to June 2026, Min ROAS landed within several points of target at portfolio scale. The author recommends Min ROAS and target ROAS as the starting point, and cost caps and cost-per-result bidding for specific situations, not as the base of a structure; account-level results vary | Agency view from its own portfolio | Same sample as the module's 3.1 row. The source calls this "the Meta study"; the figures come from CTC and the 320 accounts advertise on Meta. It does not contradict the 96.5% (several points of 100% is compatible with 96.5%) |
| CTC author, 2026-08-06 | The cost per result goal does not adjust for the mix of order values in a catalogue, which the author links to its overshoot | Author explanation of the study; no test | Adds a mechanism. Illustration `[I]`: two purchases of USD 30 and USD 300 both cost USD 100 to win; a cost goal sees one result each, a ROAS goal sees ROAS 0.3 and 3.0 |
| CTC author, 2026-08-25 | Worked example: with a need of 2.0 ROAS and an incrementality factor of 1.2, set the on-platform target near 1.8 | Worked example, not data | Check: 2.0 ÷ 1.2 is 1.67, not 1.8 `[I]`. Use 1.67 if you accept the author's method |
| Jon Loomer, 2026-03-04 | Even when optimising for purchases, manual bid controls would likely cause very inconsistent delivery and results; they are most viable when the campaign optimises for purchases | Opinion; podcast; no data | Disagrees in tone with CTC's bid-cap default; Meta advises caution with bid caps too (2.2.5) |
| Segwise (vendor blog), no date | In tROAS campaigns most new ads in a batch get almost no spend over a full month (operators report it, no sample). Test new creatives in a separate ABO (ad set budget optimisation, meaning each ad set has its own budget) campaign; never set a tROAS target on a testing campaign; use cost caps or cost-per-result goals for tests; add a winner as a new ad inside the existing tROAS ad set rather than rebuilding it; tROAS suits proven winners with variable order values or large catalogues, not discovery | Opinion; quotes Gencomm and Kynship | Adds practice the module lacks. Meta says adding an ad is a significant edit (2.8), so the "add a winner" step carries a learning cost |
| Segwise (vendor blog), no date | Budget about USD 750 per creative concept for a purchase test at a USD 25 CPA aiming for 30 conversions; give testing 20 to 30% of spend; an overly strict tCPA or very high tROAS target can throttle bids and cut delivery (quoting Gencomm) | Author calculation, no own sample | Arithmetic checks: 25 × 30 = 750 `[I]`. The throttling statement agrees with Meta's note that a tight goal can stall delivery (2.2.7). Example `[I]`: 25% of a USD 10,000 month is USD 2,500 |

Sources: F25, F27, F45–F54, F55–F66, F67–F75, F93, F94.

#### Value goals and ROAS
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| CTC author, 2026-08-06 | A cost per result goal ignores the mix of order values, which the author ties to its overshoot | Author explanation | Adds a reason why a value-based goal can hit its target more closely; the module's 2.3 argument (expected value per impression) points the same way `[I]` |
| CTC author, 2026-08-25 | Incrementality worked example: 2.0 ROAS needed, factor 1.2, target "about 1.8" | Not tested data | Arithmetic gives 1.67 `[I]` |
| growwithsakib.com (blog), 2026-06-11 | Some accounts saw ROAS fall 15 to 40% during the Andromeda rollout (Meta's ad-retrieval system update), which the author blames on attribution changes | Unsourced claim attributed to the platform; no sample | No Meta page read says this; treat as unverified |
| PPC Land (trade press), 2026-09-23 | One unnamed advertiser's ROAS rose from 1.8 to 3.2 after merging three USD 50-a-day ad sets into one USD 150-a-day Advantage+ campaign | One account; period not stated | Consistent with Meta's advice to consolidate (2.8); one case only. The budget is unchanged in total (3 × 50 = 150 `[I]`) |

Sources: F93–F96.

#### Budgets
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| agrowth.io (author), no date | Fresh or unverified accounts that launch campaigns with high daily budgets trigger Meta's automated risk filter | Author claim; no data | No Meta page read says this; the module cannot confirm it |
| Tripledart (agency), 2026-10-27 | For a saturated ad set, cut the daily budget to about 60 to 70% of the original to match what the audience can deliver | Opinion, FAQ-level, no sample | Not stated by Meta; example `[I]`: USD 100 becomes USD 60 to 70 |
| AdManage (vendor), 2026-02-11, quoting Meta's guide | With Advantage+ campaign budget, set the bid strategy at campaign creation and enter the control amount in each ad set's Performance goal section | Quotes Meta; UI may change | Agrees with the module (2.2) |

Sources: F216–F218.

#### Scaling, learning resets and tracking
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| growwithsakib.com (blog), 2026-06-11 | Each learning reset costs about 5 to 15% ROAS for the following week; learning-phase CPAs are typically 20 to 50% above post-learning averages; budget changes above 20% always reset; some accounts see resets below 20% after Andromeda; the April 2026 Andromeda update tightened what counts as a significant edit; pausing 7 or more days resets; raise budgets in 20% steps every 3 to 4 days and never more than 20% in one edit; Event Match Quality (EMQ) below 6.0 slows learning exit (the same article elsewhere recommends 7.0) | Opinion; no sample or source; self-contradictory on EMQ | Meta gives no percentage (module 2.8); the seven-day pause agrees; the rest is unsupported. Example `[I]`: 20% steps on USD 200 give USD 240, then USD 288 |
| PPC Land (trade press), 2026-09-23 | Meta treats targeting, placement, optimisation event or bid strategy changes, a new ad, pausing over seven days, and large budget or bid changes as significant edits | Quotes Meta documentation; ad set level | Agrees with the module |
| Segwise (vendor blog), no date | Editing budget, audience or bid on a live ad set resets learning; moving a winning creative from a test campaign to a scaling campaign resets learning on both campaigns (quoting Kynship); about 50 optimisation events in 7 days exit learning | Opinion; the 50 quotes Meta guidance | The 50 agrees; "any edit resets" is stronger than Meta's size-dependent rule |
| Strike Social (agency), updated August 2025 | Switch from a manual bid or cost cap to highest volume when ads are not delivering; significant edits to targeting, creative or bidding in learning reset it; about 50 events in 7 days to exit | Opinion; Instagram | Agrees with Meta's "increase or remove" advice for stalled caps |
| Tripledart (agency), 2026-10-27 | Advantage+ bid strategy on prospecting campaigns caused 34.7% over-delivery when auction competition dropped, by widening the audience; over-delivery is fixed with bid or budget caps, under-delivery with audience expansion or creative refresh | Author's B2B software accounts; no sample size or period | Not stated by Meta; "Advantage+ bid strategy" is not a Meta strategy name in the module |
| agrowth.io (author), no date | A deduplication error rate above 5% makes Meta discard server signals; event_id must match 100% between browser and server events; a browser-only pixel can lose up to 50% of conversion signals | Opinion; no data | Not stated by Meta in the pages read; the signal rules belong to [02-signals](02-signals.md) |
| AdManage (vendor), 2026-02-11 | Log the bid strategy, control amount, budget, IDs, dates and every later change | Opinion | Agrees with the module's "keep a dated change log" (3.6) |

Sources: F26, F248–F264, F265, F266.

#### Pacing alerts and spend variance
One agency (Tripledart, a B2B software agency, article of 2026-10-27) describes a pacing practice. All numbers are from its own accounts and no sample size or period is given.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Tripledart (agency), 2026-10-27 | Week-over-week spend variance was 37% for campaigns with unmonitored pacing and under 8% for accounts monitored by AI | Author's own accounts; sample not stated | Not stated by Meta; no control group |
| Tripledart, 2026-10-27 | In one account after a 3-week audit, a weekly pacing report cut spend variance from 37% to under 8% within 7 days | One B2B software account | A single before-and-after; no control |
| Tripledart, 2026-10-27 | In the same account the lookalike ad set took 60% of the prospecting budget and the interest-based ad set 40%, which campaign-level pacing hid | Two ad sets under one campaign | Consistent with Meta's statement that spend may concentrate on one ad set; Meta says judge at campaign level (2.6), so this practice disagrees in emphasis |
| Tripledart, 2026-10-27 | Use a 15% spend-variance alert for daily checks and 10% for weekly roll-ups; trigger it only after three consecutive days over threshold | Opinion; no sample | The thresholds are the author's. Meta's daily flexibility is up to 75% either way (2.6), so a 15% daily alert will fire often unless the three-day rule is used `[I]`. Example: expected spend USD 1,000 a day, alert outside USD 850 to 1,150 |

Sources: F270–F274.

#### Starting values, audience size and under-delivery
What the evidence amounts to: practitioners add numeric thresholds that Meta does not publish (audience floors, tracking scores, warm-up spend); none shows test data. Treat them as habits to test, not rules.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Agrowth.io author (undated) `[P]` | Estimated audience under 100,000 triggers a bidding penalty; 50,000 is the absolute floor for hyper-niche offers, below which delivery halts; shrinking below 100,000 raises CPM 150% to 300% compared with broad targeting in the same country | Author claims, no data; standard conversion campaigns, and restricted offers for the 50,000 figure | No official page in this supplement gives an audience floor; the module says only that a small audience can limit delivery |
| Same author `[P]` | Collect 20 to 30 micro-conversions on a higher-funnel event, then switch the ad set back to the main event | Method, no data | Partly agrees with Meta's option of a higher-funnel event (2.8) |
| Same author `[P]` | 72-hour warm-up at USD 20 to USD 50 a day on a new or unverified account before higher spend | New or unverified accounts; no data | Not in any official page here |
| Same author `[P]` | Event Match Quality below 6.0 is "critical" and triggers silent throttling; adding hashed email, hashed phone, fbc and fbp to an IP and user-agent setup lifts EMQ from about 4.2 to 8.5 or higher | Single example, no test data | Meta says better match quality gives better results, with no threshold |
| growwithsakib author, 2026-06-11 `[P]` | Recommends EMQ above 7.0 before launch (the same article also cites 6.0) | Opinion | Meta sets no pre-launch EMQ threshold; this is advice, not a rule |
| Triple Whale blog, 2026-02-06 (vendor) `[P]` | Do not overhaul tracking when EMQ falls only 0.5 to 1 point, especially if conversion volume and ROAS are normal | Opinion | Compatible; no official figure |
| growwithsakib author, 2026-06-11 `[P]` | Audience of 500,000 to 2 million for standard campaigns | Opinion | No official figure |
| AdManage (vendor), 2026-02-11 `[P]` | A test arm that spends little may not produce enough data to judge | Opinion | Agrees with the module's learning arithmetic (2.6.5) |
| Jon Loomer podcast answer, 2026-03-04 `[P]` | A USD 10 cost per result goal does not guarantee reaching USD 10; if cost per purchase cannot be held at the goal, expect throttled delivery | Opinion, no data | Agrees with Meta that goals are not guarantees (2.2.3) |

Sources: F481, F482–F488, F503, F505, F508, F509, F536.

#### Learning phase, creative testing and review (practitioner)
What the evidence amounts to: one case study and several unsourced timing claims; the learning threshold itself matches Meta's.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| growwithsakib author, 2026-06-11, agency-reported `[P]` | A professional services client with 8 to 12 qualified leads a week ran a Landing Page View campaign to build a retargeting pool, then a Lead campaign to that pool; the warm pool converted at 12% to leads, gave 50+ leads a week, left learning in under a week, and cost per lead fell 40% | One client; region not given | Consistent with Meta's advice to use an easier event when volume is low (2.2.7); single case |
| Same author `[P]` | Learning exit went from 4 to 7 days to 7 to 14 days after Andromeda (the author dates its global rollout to January 2026); Advantage+ Shopping exits in 3 to 5 days against 7 to 14 for manual | Opinion, no sample; the date has no source | Not stated in official pages here |
| Same author `[P]` | AddToCart, InitiateCheckout and ViewContent events do not count toward a Purchase-optimised ad set's threshold | Opinion | Consistent with Meta counting only the optimised event `[I]` |
| Same author `[P]` | For a GBP 40 target CPA a Purchase ad set needs about GBP 285 a day; frequency above 3 to 4 signals fatigue; 6 to 10 distinct creative concepts per campaign | Opinion | The GBP figure is (40 x 50) / 7 = 285.7 `[I]`, the same arithmetic as 2.6.5 |
| Segwise author `[P]` | Cut a creative that shows nothing after 48 to 72 hours and USD 50 to USD 100 of spend; Kynship (quoted) cuts after two weeks; purchases are often only 1 to 5 percent of clicks, so purchase creatives get little signal | Opinion, no sample | Not in official pages here |
| Strike Social author, article updated August 2025 `[P]` | Ad review usually takes up to 24 hours; request manual review after 48 hours; editing an ad under review resets review; widen a lookalike to 3% to 5% instead of 1%; a custom audience under 1,000 may be too small; check text over 20% of an image (an older Meta rule, unsourced); delivery starts within a few hours of approval | Instagram ads; opinion | Review time agrees with Meta's help pages; the rest has no official counterpart here |

Sources: F485, F494–F500, F502, F504, F506, F507, F510–F519.

#### Pacing seen in one account
What the evidence amounts to: one agency's 30-day audit of a B2B software account (3 campaigns, USD 300 a day combined) shows pacing swinging both ways; the thresholds the agency draws from it are its own.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| TripleDart (agency), 2026-10-27 `[P]` | Prospecting averaged USD 134.72 a day against a USD 100 budget; retargeting spent only USD 72.41 against USD 100 | 14 days; 3 campaigns, USD 300 a day | The overspend is consistent with the daily flexibility rule (up to 75% above the daily budget); retargeting under-spend is not explained by any official page `[I]` |
| Same `[P]` | Week two total USD 1,460 against a USD 2,100 target (30% under); week three USD 2,808 (34% over) | Days 5-11 and 12-18 of a product launch | 7 x USD 300 = USD 2,100 `[I]`; 1,460 is 69.5% and 2,808 is 133.7% of it `[I]`. The module's rule is that a week never exceeds seven times the daily budget, so a 34% overshoot would conflict with it; the source does not explain the gap (see What is not known) |
| Same `[P]` | Prospecting CPA went from USD 48 (week two) to USD 113 (week four) while spend ran over plan; CPM rose from USD 17.11 to USD 20.88 in week three | Same account | Illustrates Meta's statement that costs rise as cheap events are used up (2.9) |
| Same `[P]` | Retargeting frequency reached 2.25 by week four while spend fell; the team cut retargeting from USD 100 to USD 60 a day and moved USD 40 a day to the lookalike ad set with the best CPA (USD 48) | Week four | An example of reallocating by hand what a campaign budget would do automatically |
| Same, as the agency's rules `[P]` | Investigate a CPM rise above 20% over the trailing 7-day average; flag an ad set when weekly frequency rises more than 0.3 or CPM rises more than 20% week on week; retargeting frequency above 2.0 a week and prospecting above 2.5 signal saturation; track frequency per ad set because campaign averages hide an ad set at 2.5; review ad-set spend variance under 15% | Author's rules of thumb, no sample | No official thresholds exist |
| Same `[P]` | In over 90% of audited cases under-delivery was caused by frequency above 2.0, narrow targeting or creative fatigue | Agency's own claim, sample not stated | Partly agrees with Meta's list of fatigue causes (2.2.7) |

Sources: F520–F535.

## Field hypotheses (untested)

#### Cost controls and creative testing
Claims from creator videos and one AI-assistant answer. Treat them as hypotheses.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "Inside The Ad Account: How To Do Creative Testing In 2026" `[S]` | Cost-based bidding (cost cap, bid cap) and value-based bidding (highest value, ROAS goal) each need their own campaign | Run one campaign per type for 14 days on the same product and compare delivery | Meta says all ad sets under Advantage+ campaign budget share one bid strategy, which partly agrees; nothing says to avoid mixing across campaigns |
| Same video `[S]` | With cost controls running, set the campaign budget (CBO, campaign budget optimisation) 30 to 50% above the daily spend you are willing to pay; without cost controls, budgets can be scaled 20 to 30% safely, or 50 to 100% when targets are far exceeded | Compare outcomes of two step sizes on matched campaigns | Meta gives no step size (2.8). Example `[I]`: a wanted spend of USD 1,000 gives a budget of USD 1,300 to 1,500 |
| Creator video "Why We Turned OFF Flexible Ads & Cost Caps in 2026" `[S]` | Cost caps, bid caps and maximise conversion value enter different auctions, giving horizontal scaling for accounts above USD 300,000 a month; run cost caps in a separate ad account to avoid conflicts with maximise-conversion-value campaigns; cost-cap-only strategies damaged about half of the accounts of eight-figure brands in the creator's audit; cost caps alongside maximise conversion value were said to take conversions and last-click credit | Split spend between two accounts and compare incremental results with a holdout | No Meta page says the strategies enter different auctions or that a separate account helps; the audit is the creator's own |
| Meta AI assistant `[A]` | Creative testing works only with highest volume; cost cap and bid cap are not supported for creative testing | Open the creative testing setup in Ads Manager with a cost cap on the ad set and see whether it is refused | No Meta page found says this; compare with Segwise above, who recommends cost caps for tests |

Sources: F43, F44, F76–F80.

#### ROAS and creative decisions from creator videos
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video on Advantage+ audience `[S]` | Value rules change bidding for segments by raising or lowering conversion value without limiting who sees the ad | Compare delivery with and without a rule on one segment | Agrees with the module's 2.4 |
| Creator video on product sets `[S]` | Advantage+ catalog ads featuring specific product sets gave the highest ROAS | Run a product-set ad set and an all-products ad set on the same budget | Not stated by Meta |
| Creator video "Inside The Ad Account..." `[S]` | In the creator's account Meta spent 4 times more on ads at 2.63 ROAS than on ads at 3.4 ROAS, because the lower-ROAS ads reached 61% new visitors at lower cost per thousand impressions | Split ad spend by new versus returning visitors and compare | Consistent with 2.2 of module 01 (the system optimises its own estimate, not your reported ROAS) `[I]` |
| Creator video "Meta Spends More Budget on Your WORST Ads?" `[S]` | Turn off top-spending ads whose ROAS is more than 30% below the campaign average, unless their frequency is more than 30% below average; keep them on if ROAS is less than 30% below, unless frequency is more than 30% above. A test: turning off a 0.72-ROAS top ad raised account ROAS from 1.57 to 2.91 in two days; another, a 1.22-ROAS ad, lifted monthly campaign ROAS from 3.84 to 4.26 while spend rose | Apply the rule to matched campaigns, one with and one without it | Not stated by Meta. Example `[I]`: with a campaign average of 3.0, "30% below" means under 2.1. CTC reported that stop-loss rules had no discernible effect (module 3.8), which disagrees |
| Creator video "The Meta Creative Testing Framework for 2026" `[S]` | Set an automated rule to flag a 15% ROAS drop to catch creative fatigue | Compare detection time with and without the rule | Compatible with the module's rule examples (2.10) |
| Creator video "This NEW Meta Ads Strategy Increased Our ROAS by 95%..." `[S]` | Switching from separate testing and scaling campaigns to one CBO campaign raised ROAS from 0.70 to 1.37 at equal spend, reported as 94.84% | Same budget, two structures, same period | Arithmetic: 1.37 ÷ 0.70 is +95.7%, not 94.84%, so the inputs are probably rounded `[I]`. Consistent with Meta's advice to consolidate |
| Creator video "Meta Ads Case Study: Doubling ROAS in 2 Months..." `[S]` | Merging two ad accounts into one "doubled" ROAS from 16 to 30 while cutting spend by 25% | Not designed as a test | 16 to 30 is +87.5%, not a doubling `[I]`; single case |
| Creator video "Why We Turned OFF Flexible Ads & Cost Caps in 2026" `[S]` | Cost caps run beside maximise conversion value take conversions and last-click credit | See 2.2 | Not stated by Meta |

Sources: F97–F107.

#### Budgets: creator videos and AI answers
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "Do Custom Audiences Still Work in Meta Ads 2026?" `[S]` | Fully Advantage+ campaigns require the budget at campaign level | Try to create one with ad set budgets | Agrees with Meta's default of campaign budget for sales campaigns |
| Creator video on Advantage+ catalog `[S]` | Advantage+ catalog campaigns for sales use a campaign budget, a website location, maximum conversions and the purchase event | Follow the setup | Agrees; see module 07 |
| Creator video on catalog setup (2025) `[S]` | Advantage+ shopping campaigns use one ad set and one campaign budget; manual campaigns allow several ad sets with separate budgets | Open both setups | Partly agrees; legacy shopping campaigns are being retired (module 03) |
| Creator video on turning off Advantage+ audience in lead campaigns `[S]` | Keeping Advantage+ on in lead campaigns wastes budget on low-quality leads | Run leads with it on and off, judge by qualified leads | Meta says Advantage+ leads campaigns use Advantage+ budget, audience and placements by default and in early testing averaged 14% lower cost per lead and 10% lower cost per qualified lead than with it off (Meta claim, test conditions not given); the quality complaint is opinion |
| Creator video "Inside The Ad Account..." `[S]` | Letting CBO spread budget across creatives did better than forcing spend with ABO or minimum ad set budgets | Same creatives, two budget structures | Agrees with Meta's description that distribution is by opportunity; compare the module's note that minimums are best effort |
| Meta AI assistant `[A]` | Budget type, amount and campaign budget on or off can be changed after creation | Edit a live campaign | Partly agrees; Meta's pages add a 2-hour wait and publish-first rule |
| Meta AI assistant `[A]` | A high demand period's total budget cannot exceed 8 times the daily budget (USD 800 on USD 100); delivery can spend up to 75% above the daily budget on a day but averages to the daily budget over a week | Create a period above 8 times and read the error | The module notes the 8-times figure and that it is unclear whether it includes the base budget; this answer does not settle that |

Sources: F211–F215, F219–F223.

#### Scaling and structure (creator videos)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "This NEW Meta Ads Strategy... (Post Andromeda)" `[S]` | A 30% testing and 70% scaling split failed after Andromeda because of data fragmentation and audience overlap; consolidating up to 32 to 50 active creatives into one CBO ad set improved learning and budget distribution | Same total budget, one structure versus two, compared for two weeks | Meta says too many active ads reduce delivery per ad and the hard limit is 50 ads per ad set (module 2.8); 32 to 50 sits near that limit |

Sources: F267, F268.

#### Bid conflicts (creator video)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "Why We Turned OFF Flexible Ads & Cost Caps in 2026" `[S]` | Run cost caps in a separate ad account so they do not conflict with maximise-conversion campaigns | Compare delivery with the two campaign types in one versus two accounts | Not stated by Meta; the 24-campaign limit above applies per app, not per account `[I]` |

Sources: F348.

#### Budgets, structure and testing (video claims `[S]`)
These are claims from creator videos, retrieved through an AI notebook tool; test them before relying on them.
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Video on Advantage+ Audience, 2026 `[S]` | Value rules can raise bids 30% for ages 18-24 and lower them 20% for ages 45+ | Run a value rule set on one ad set against a control with the same budget; compare cost per result and value per result | Example values only; Meta's developer limits are in 2.3 and 3.3 |
| Video with Jon Loomer on creative testing, 2026 `[S]` | Adding budget to winners with a low sample size will not keep the same performance rate | Raise the budget on a test winner by a small step and compare against its earlier cost over 7 days | Consistent with Meta's advice to scale gradually (2.8) |
| Video on custom audiences, 2026 `[S]` | Spend no more than 1% to 2% of budget on Audience Network | Exclude Audience Network in one ad set and compare | No official share is stated here |
| Video "Inside the Ad Account", 2026 `[S]` | One CBO (campaign budget) campaign per product or offer; raise the budget 100% to 200% if efficiency is double the target, at most 50% if it only meets target; forcing ABO (ad set budget) spend on creatives that CBO rejected failed in 100% of the presenter's tests | Two matched campaigns, one letting CBO choose and one forcing spend; same period | Meta gives no step size (2.8); the presenter's steps are far above the practitioner steps in 3.6 |
| Video on Advantage custom audiences, 2026 `[S]` | Expanding 30-day website visitors raised conversions 14% and cost per lead 5% (still profitable); expanding a 2-year customer list raised conversions 41% and cost per lead 37% (unprofitable); turn expansion on only after the campaign is profitable | Expansion on/off on the same list for 14 days; compare cost per lead against the break-even cost | Single-presenter tests; see the audiences module |
| Video on consolidation, 2026 `[S]` | Consolidating ad accounts raised purchases 32% and cut cost per purchase from USD 135 to USD 77 | Merge overlapping ad sets and compare 4 weeks before and after | Direction matches Meta's advice to combine ad sets (2.8); the 43% fall is `[I]` arithmetic from 135 to 77 |

Sources: F537–F546.

## What is still not known

- Error code 1860014: no text for it in the pages read; what triggers it is not known.
- Some numbers behind the iOS 14 limits are not given on the pages read: a Meta page states that for a cost per result goal or ROAS goal delivering to iOS 14.5+ users, the ad set should be scheduled for at least three full days `[M]` ([source](https://en-gb.facebook.com/business/help/491846184627504)); still not given are the maximum number of ad accounts per app, the minimum measurement-partner SDK version, and the maximum iOS version.
- No page read gives a recommended bid or budget for these ad types, or a cost benchmark for a profile visit.
- No page read says whether a ROAS goal is available for them in Ads Manager; the developer lists omit it.
- Which optimisation goal click to Instagram requires is not stated on the page read.
- Whether target cost and cost cap are the same strategy under two names is not stated by Meta.
- What "standard limits" means for iOS 14+ audiences is not spelled out on the page read.
- Error 1860014, the maximum number of ad accounts per app and the minimum SDK versions have no figures on the pages read (see 2.12).
- Whether the 25% mid-week proration is current is unresolved (2.6).
- Whether Meta's "lower side" of daily flexibility (25% to 175% of budget) applies to lifetime budgets is not stated.
- No page found gives a minimum or maximum bid, a default strategy, or which strategies are allowed for profile visit and multidestination ads; the only bid statement is that `bid_strategy` is optional.
- The Meta developer error reference (up to 5 ad sets per iOS 14 campaign) and the Help Centre (one ad set per Advantage+ app campaign) disagree or apply to different campaign types; neither says which.
- Support for iOS 14 campaigns with a third-party measurement partner, and for the SUBSCRIBE and START_TRIAL events, is described as in progress or under consideration; no date is given.
- Meta's example of switching off an ad set (average cost per optimisation USD 2.50 rising to USD 2.73) gives too few figures to rebuild.
- It is not stated whether "the currency amount can be changed only while budget optimisation is off" covers every edit path or only one editing screen.
- The editing and iOS 14 pages carry no dates, so when these rules took effect is unknown.
- Audience-size floors (100,000; 50,000), pre-launch EMQ thresholds, warm-up spend, the Andromeda rollout date and learning-exit times come from practitioners only; no Meta page found states them.
- One agency audit reports a week at 134% of the weekly target, which conflicts with the module's seven-times-daily-budget weekly cap; the source gives no explanation (it may mean the budgets changed during the week).
- Meta does not publish how the daily and weekly spending limits are set for an account.

## Open questions from the module, now answered

Checked on 2026-12-05: open questions listed in [04-bidding-budget](04-bidding-budget.md) that a platform page read for this knowledge base does answer, fully or in part.

- **Open question:** The module said Meta states no formula for the auction total value and no weights. A Meta engineering blog post on the Variance Reduction System (VRS) states that total value is bid × estimated action rate × ad quality [E] ([source](https://ai.meta.com/blog/advertising-fairness-variance-reduction-system-vrs/)). Still not known: what a winner pays, the weights, and the units.
- **Open question:** The module said Meta does not state what happens at day level or whether the average covers a different period. A Meta page states that the ROAS goal keeps the weekly average near the goal over the campaign lifetime, that daily ROAS fluctuates, and that results should be judged on weekly averages after waiting at least 7 days following an adjustment [M] ([source](https://www.facebook.com/business/help/1113453135474912)). Still not known: what the system does within a single day.
- **Open question:** The module said it was unconfirmed whether incremental results and incremental attribution are two features. The attribution dialog in Ads Manager states that incremental attribution (under Advanced option) enables optimisation and reporting based on incremental conversions that models predict, and that this prediction sets how much value conversions get [M] (seen on the screen; no public page found). Still not known: whether this is separate from the incremental results reporting metric.
- **Open question:** The module said turning on budget sharing mid-flight was listed as a feature but also as not supported, so it was unsupported until Meta confirmed. A Meta page states that budget sharing is enabled at campaign creation, that turning it off mid-flight is supported, and that turning it on mid-flight is listed as not supported [M] ([source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/guides/adset-budget-sharing.md)).
- **Open question:** The module said the removal of ad-set placement options was reported only by CTC and not confirmed on a Meta page. A Meta page states that Meta is gradually rolling out, during 2026, a change for the Leads, App promotion and Sales objectives: they default to Advantage+ placements and ad sets no longer offer placement selection, while Awareness, Traffic and Engagement still allow it [M] ([source](https://www.facebook.com/business/help/175741192481247), [source](https://www.facebook.com/business/help/196554084569964)). Still not known: the exact date (2026-08-21 is unconfirmed), and the Threads, assistant and location-fee items.
- **Open question:** The module said a lifetime-budget rule (new amount at least the amount spent plus 10% of the last two days' spend) came from a practitioner and was not read on a Meta page. A Meta Help Centre page states that when lowering a lifetime budget, the new amount must be at least the amount spent so far plus 10% of the amount spent in the past two days; for example USD 300 spent, of which USD 100 in the past two days, gives a minimum of USD 310 [M] ([source](https://en-gb.facebook.com/business/help/203183363050448)).

## Check yourself

1. A day's spend on a USD 100 daily budget lands at USD 30. Is that a fault by itself, and what should you judge instead?
   **Answer:** Not by itself. Meta says daily spend may vary up to 75% above or below the daily budget, so USD 25 to USD 175 is possible. Judge the week against the weekly cap of 7 times the daily budget.
2. With a USD 100 daily budget and budget sharing at 20%, what are the daily and weekly caps?
   **Answer:** Up to USD 210 a day, from (100 + 20) × 1.75, and up to USD 840 a week, from (100 + 20) × 7.
3. An ad set has had 5 optimisation events since its last significant edit. Should you copy its cost per result into a cost cap?
   **Answer:** Not yet. Meta says to wait for about 50 events since the last significant edit. With few events, one more event moves the average a lot, so the cap could sit far from the real cost.
4. Which bid strategies can you use with cross-channel conversion optimisation, and which can you not?
   **Answer:** Only highest volume and bid cap. The cost cap and the ROAS goal are not listed for it.
5. You are at 21:00 and want to double a daily budget. Why is that a poor time?
   **Answer:** Meta's own example says doubling at 22:00 leaves the system only two hours to spend the increase. Make budget changes early in the day and judge the day after.
6. Why can switching off the ad set that looks most expensive raise the campaign's average cost per optimisation event?
   **Answer:** An ad set's average hides the cheap events it also buys first. Removing it removes those events, and the budget is pushed onto dearer events elsewhere. In Meta's example the average rises from USD 2.50 to USD 2.73.

## Connects to

- [04 — Bidding and budget](04-bidding-budget.md): the module this supplement updates
- [09 — App](09-app.md): iOS 14.5 or later campaigns, sections 2.6 and 2.7 (this supplement's 2.12 and 2.14)
- [08 — Leads and messaging](08-leads-messaging.md): messaging and multidestination ads (2.13)
- [03 — Campaign structure](03-campaign-structure.md): cross-channel conversion optimisation and multidestination ads (2.2, 2.13)
- [02 — Signals](02-signals.md): event match and deduplication rules behind the practitioner tracking claims
- [14 — Glossary](14-glossary.md): definitions of the new terms
