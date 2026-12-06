# 12 — Playbooks: launching, running, scaling and rescuing a conversion campaign

Verified on: 2026-11-30 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (1 statement that said something was not known corrected from platform pages)

**Where this sits:** This is the last working module. Modules 00 to 11 explain what the system is, what each setting does and how to diagnose a change; this one turns them into procedures you can follow in order. It adds no new facts: every step names the reason for it, the evidence tier of that reason, and the sub-section that explains it.
**Read first:** [00-foundations](00-foundations.md), [01-system-model](01-system-model.md), [02-signals](02-signals.md), [03-campaign-structure](03-campaign-structure.md), [04-bidding-budget](04-bidding-budget.md), [10-measurement](10-measurement.md) and [11-diagnostics](11-diagnostics.md). The procedures for Leads and App promotion also lean on [08-leads-messaging](08-leads-messaging.md) and [09-app](09-app.md); creative steps lean on [06-creative](06-creative.md) and catalog steps on [07-catalog-commerce](07-catalog-commerce.md).
**After this you can:**
- Check, before spending a cent, whether the account, the event signal and (for catalog ads) the product feed are ready, and know which checks rest on Meta's own numbers.
- Launch a Sales, Leads or App promotion campaign with every setting chosen for a stated reason, and size the budget with Meta's formula.
- Run the first 14 days and a weekly review without making the edits that restart learning, and write down a verdict date before looking at the numbers.
- Test creative, scale spend and prepare for a peak season using Meta's documented guidance first, and practitioner methods as clearly labelled options.
- Work through a fall in results in a fixed order, and tell which steps in any playbook are Meta's rules and which are somebody's habit.

How to read a step. Each step has four parts: what to do, one sentence of reason, the evidence tier of that reason (see the table in the README), and a link to where the reason is explained. A step whose only support is a practitioner or a creator is marked `[P]` or `[S]` in its first words, and its number is an option, not a rule. Where Meta publishes a number, the step uses it; where Meta publishes none (waiting time, scaling step, frequency ceiling, number of ads), the step says so and offers the practitioner range as one choice among several.

## 1. The idea in plain words

A shop owner has decided to advertise on Facebook and Instagram and has been told a hundred things: start with a small budget, never touch the ads for three days, raise the budget by twenty per cent, keep the frequency under three, launch Black Friday ads in October. Some of these come from Meta. Most do not. The owner cannot tell which is which, and a wrong move costs real money, because some edits make the system start learning again from scratch.

This module is a set of checklists that sorts the advice. Before anything is spent, a short checklist asks whether the shop can measure a sale, whether the account is allowed to spend, and whether the shop's own sums say an ad can pay for itself. Then come three launch procedures, one for each kind of conversion campaign, each step carrying its reason. After launch there are two weeks in which the main skill is leaving things alone, then a weekly routine that looks at the same numbers in the same order every time, so that one bad day is not mistaken for a trend.

Later procedures cover how to test new creative without wasting budget, how to raise spend, how to prepare for the busy weeks before the holidays, and what to check, in order, when results fall. In each of them Meta's own statements come first. Where Meta says nothing, the module says so plainly and shows the range of what other people do, with a note on how good the evidence is.

One complete example runs a small shop through its first four weeks with real arithmetic: how many ad sets its budget can feed, what each day's budget should be, what the numbers may look like in weeks one and two, and what to decide at each review. The figures in it are invented to show the method; they are not forecasts.

The last sections are honest about limits. Some advice that is repeated everywhere rests only on social posts and videos; it is listed as a hypothesis with a way to test it in your own account. And some things cannot be turned into a procedure at all, because the facts are missing.

### Key terms used in this module

Every term below is defined in the module named beside it; this module defines none of its own and uses each as defined there.

- [**Learning phase**](14-glossary.md#learning-phase), [**learning limited**](14-glossary.md#learning-limited), [**significant edit**](14-glossary.md#significant-edit): [01-system-model, 2.7](01-system-model.md).
- [**Results**](14-glossary.md#result), [**cost per result**](14-glossary.md#cost-per-result), [**ROAS**](14-glossary.md#roas), [**frequency**](14-glossary.md#frequency), [**CPM**](14-glossary.md#cpm), [**CTR**](14-glossary.md#ctr): [00-foundations, 2.7](00-foundations.md).
- [**Break-even CPA**](14-glossary.md#break-even-cpa), [**break-even ROAS**](14-glossary.md#break-even-roas), [**target CPA**](14-glossary.md#target-cost-per-acquisition), [**average order value**](14-glossary.md#average-order-value): [00-foundations, 2.8](00-foundations.md).
- [**Daily budget**](14-glossary.md#daily-budget), [**Delivery column**](14-glossary.md#delivery-column): [00-foundations, 2.9 and 2.10](00-foundations.md).
- [**Event Match Quality**](14-glossary.md#event-match-quality), [**event coverage**](14-glossary.md#event-coverage), [**deduplication**](14-glossary.md#deduplication), [**Conversions API**](14-glossary.md#conversions-api): [02-signals, 2.10 and 2.11](02-signals.md).
- [**Advantage+ campaign**](14-glossary.md#advantage-campaign), [**ad set budget**](14-glossary.md#ad-set-budget), [**campaign budget**](14-glossary.md#campaign-budget): [03-campaign-structure, 2.4 and 2.5](03-campaign-structure.md).
- [**Highest volume**](14-glossary.md#highest-volume), [**cost per result goal**](14-glossary.md#cost-per-result-goal), [**ROAS goal**](14-glossary.md#roas-goal), [**bid cap**](14-glossary.md#bid-cap): [04-bidding-budget, 2.2](04-bidding-budget.md).
- [**Attribution setting**](14-glossary.md#attribution-setting): [10-measurement, 2.2](10-measurement.md).
- [**A/B test**](14-glossary.md#a-b-test), [**creative fatigue**](14-glossary.md#creative-fatigue): [06-creative, 2.7 and 2.8](06-creative.md).
- [**Catalog match rate**](14-glossary.md#match-rate): [07-catalog-commerce, 2.4](07-catalog-commerce.md).
- [**Conversion leads optimisation**](14-glossary.md#conversion-leads): [08-leads-messaging, 2.5](08-leads-messaging.md).
- [**SKAdNetwork**](14-glossary.md#skadnetwork), [**Aggregated Event Measurement**](14-glossary.md#aggregated-event-measurement): [09-app, 2.6 and 2.7](09-app.md).
- [**Decomposition**](14-glossary.md#decomposition), [**evaluation window**](14-glossary.md#evaluation-window), [**scaling**](14-glossary.md#scaling), [**seasonality**](14-glossary.md#seasonality): [11-diagnostics, section 1](11-diagnostics.md).

## 2. Mechanics

Ten procedures, then one worked plan. Each procedure starts with when to use it. Step format: **Do** the action; *Why* in one sentence; the tier of that reason in backticks; the module sub-section that explains it. `[I]` marks reasoning or arithmetic of ours. A step marked `[P]` or `[S]` rests only on practitioner or creator opinion and is an option, not a rule.

The procedures are:

| # | Procedure | Use it when |
|---|---|---|
| 2.1 | Readiness checklist | Before the first spend, and again before any peak season |
| 2.2 | Launching a Sales campaign | A web shop, app shop or catalog wants purchases |
| 2.3 | Launching a Leads campaign | A business wants enquiries, forms, calls or conversations |
| 2.4 | Launching an App promotion campaign | An app wants installs, in-app events or in-app value |
| 2.5 | The first 14 days | Right after any launch or any significant edit |
| 2.6 | The weekly review | Every week, on a fixed day |
| 2.7 | Testing creative | New creative is due or fatigue is suspected |
| 2.8 | Scaling | The campaign is profitable and more spend is wanted |
| 2.9 | Peak season | Four to ten weeks before a seasonal peak such as Black Friday |
| 2.10 | When results drop | Cost per result rises or results fall |
| 2.11 | Worked plan | A small shop's first 28 days, with numbers |

### 2.1 Readiness checklist (before spending)

**Use it when** nothing has been spent yet, or before a peak season. It costs time, not money, and it removes the causes that make every later diagnosis uncertain: a result column that is wrong, an account that cannot spend, a feed that cannot match events. Steps 1 to 3 are the business's own sums; 4 to 9 are signal and account checks; 10 to 12 are set-up habits.

1. **Do:** Work out the break-even cost per acquisition (average order value × gross margin) and the target cost per acquisition (that figure minus the profit wanted per order); write both down. *Why:* Meta publishes no definition of a good cost per result, so the only verdict available is the business's own. `[I]` (why: [00-foundations, 2.8](00-foundations.md))
2. **Do:** For a lead or app business, write down the value of the event you will optimise for (what a lead, an install or a purchase is worth) before choosing the goal. *Why:* the same arithmetic as step 1 applies to any result, and the value is the yardstick for every later review. `[I]` (why: [00-foundations, 2.8](00-foundations.md), [08-leads-messaging, 2.8](08-leads-messaging.md))
3. **Do:** Count how many results per week the budget can buy at a realistic cost (weekly budget ÷ cost per result) and compare with 50. *Why:* an ad set usually leaves the learning phase after about 50 results in the week after its last significant edit, so a budget that cannot reach 50 will leave the ad set "Learning limited". `[M]` `[I]` (why: [01-system-model, 2.7](01-system-model.md), [04-bidding-budget, 2.6.5](04-bidding-budget.md))
4. **Do:** In Events Manager, confirm that the event you optimise for arrives with the right connection method, and that a purchase carries `value` and `currency`. *Why:* the system learns only from events it receives, and a missing value makes value optimisation impossible. `[M]` (why: [02-signals, 2.3 and 2.17](02-signals.md))
5. **Do:** If the same event is sent from the browser and from a server, send the same event name and the same event ID from both. *Why:* Meta treats the two as one event only if they arrive within 48 hours with matching name and ID; otherwise one sale counts twice. `[M]` (why: [02-signals, 2.10](02-signals.md))
6. **Do:** Check event coverage (target 75%, Meta's figure) and Event Match Quality (6.0 or higher on Meta's developer pages; the Help Centre gives no target) for the events you optimise for. *Why:* these are Meta's own health measures for how much of the real activity reaches the system and how well it can be matched to people. `[M]` (why: [02-signals, 2.11](02-signals.md))
7. **Do:** Make sure no `test_event_code` is left in production traffic. *Why:* events sent with a test code are real events, so test traffic would be counted as sales. `[M]` (why: [02-signals, 2.11](02-signals.md))
8. **Do:** Check consent handling, and that no prohibited or sensitive data is sent in events. *Why:* the advertiser, not Meta, is responsible for what is shared, and some data categories restrict which events may be used. `[M]` (why: [02-signals, 2.15](02-signals.md), [13-policy-privacy, 2.3 and 2.4](13-policy-privacy.md))
9. **Do:** Note that "Measure conversions on customer devices" is on by default and not active for people in the EU and UK; record how reported conversions compared with store orders before any change to counting. *Why:* the setting changes which conversions can be measured, not how they are credited, and a baseline is the only way to see its effect. Meta's page gives no start date (a trade-press date is 12 November 2026), and the baseline comparison is ours. `[M]` `[I]` (why: [02-signals, 2.13](02-signals.md))
10. **Do:** If the campaign uses a catalog, read the catalog match rate: 90% or higher is Meta's "optimised" band, 75% to under 90% "could be improved", under 75% "very low". Check that `content_type` is `product` or `product_group` to match the IDs and that a Pixel (Meta's website tracking code) or an app SDK (the app's tracking code) is connected to the catalog. *Why:* events that cannot be matched to an item cannot be used to show relevant products. `[M]` (why: [07-catalog-commerce, 2.4](07-catalog-commerce.md))
11. **Do:** Check that the account can spend: a working payment method, the Meta-set daily spending limit (it starts low and rises with history), the Page's ad limit, no restriction notice, and a special ad category declared where the ads fall under one. *Why:* a failure here means zero spend whatever the settings, and a missing category declaration is a policy breach. `[M]` (why: [11-diagnostics, 2.3 and 2.9](11-diagnostics.md), [13-policy-privacy, 2.2 and 2.9](13-policy-privacy.md))
12. **Do:** Write down the attribution setting you will judge by and keep the store's order export as the outside record; open a decision log. *Why:* Meta states that Ads Manager and a store's records differ by design and sets no acceptable gap, so the comparison needs a fixed starting point; results under different attribution settings cannot be compared. The six-column log (date, change, trigger data, expected outcome, review date, actual outcome) is an agency's format. `[M]` for the first reason, `[P]` for the log format (why: [10-measurement, 2.2 and 2.10](10-measurement.md), [11-diagnostics, 2.2 and 3.14](11-diagnostics.md))
13. **Do:** Upload the ads at least a few days before the planned start. *Why:* ads show "In review" for about 24 hours, sometimes longer, and Meta advises preparing in advance. `[M]` (why: [11-diagnostics, 2.13](11-diagnostics.md), [00-foundations, 2.10](00-foundations.md))

### 2.2 Launching a Sales campaign

**Use it when** the goal is purchases (or another sales-type event) from a website, app, shop or catalog. The sequence follows the order of the settings in Ads Manager. Meta's streamlined flow starts a Sales campaign with three automations on; the steps say what each one means and when you might change it.

1. **Do:** Choose the Sales objective, then the conversion location (website, app, and so on), then the performance goal for the event the business values (for a shop, usually purchases). *Why:* the performance goal is what the system bids on in each auction, so the event you pick decides which people it favours; the objective mainly decides which options appear. `[M]` `[I]` (why: [03-campaign-structure, 2.1 and 2.3](03-campaign-structure.md), [01-system-model, 2.3](01-system-model.md))
2. **Do:** Leave Advantage+ campaign budget, Advantage+ audience and Advantage+ placements on unless you have a reason to switch one off. *Why:* the campaign is labelled Advantage+ when all three are on, turning any one off makes it a manual campaign, and Meta's guidance is broad delivery. `[M]` (why: [03-campaign-structure, 2.4](03-campaign-structure.md))
3. **Do:** Decide the number of ad sets with Meta's formula: weekly budget ÷ (cost per result × 50), rounded down. For one ad set the daily budget needs to be about 50 × cost per result ÷ 7, which is 7.1 × cost per result. Use a cost per result a little above your target for the first week, because cost is usually higher during learning. *Why:* each ad set needs about 50 results a week to leave learning, and the formula is Meta's own. `[M]` `[I]` (why: [04-bidding-budget, 2.6.5](04-bidding-budget.md), [01-system-model, 2.7](01-system-model.md))
4. **Do:** Set the budget as a daily budget at the campaign level and accept that a day may spend up to 75% more than the daily amount, with the week capped at 7 × the daily budget. *Why:* this is Meta's daily-budget rule from 8 October 2025, rolling out gradually; it is a flexibility, not a way to raise spend. `[M]` (why: [01-system-model, 2.6](01-system-model.md), [03-campaign-structure, 2.5](03-campaign-structure.md))
5. **Do:** Choose highest volume as the bid strategy for the first two weeks or longer. *Why:* Meta's sequence is to start with highest volume to build cost history and add a cost per result goal or ROAS goal afterwards. `[M]` (why: [04-bidding-budget, 2.2.6](04-bidding-budget.md))
6. **Do:** In audience controls set only hard limits (location, minimum age, exclusions); treat custom audiences, lookalikes and interests as suggestions. *Why:* with Advantage+ audience on, suggestions are starting hints and the system goes beyond them when it predicts better results. `[M]` (why: [05-audiences, 2.2](05-audiences.md))
7. **Do:** If you exclude existing customers, use the audience segment controls, or a customer-list exclusion. For catalog ads Meta's own example excludes people who purchased in the last 10 days. *Why:* ad spend reaching people who would buy anyway inflates results; the window is Meta's example, not a requirement. `[M]` (why: [03-campaign-structure, 2.7](03-campaign-structure.md), [07-catalog-commerce, 2.6](07-catalog-commerce.md))
8. **Do:** Leave placements on Advantage+. Exclude a placement only for a stated reason and check whether "Allow limited spending to excluded placements" is on: if it is, up to 5% of budget may still go to excluded placements. *Why:* manual placement selection has been removed for Sales; only exclusion remains, and any exclusion turns the Advantage+ label off. `[M]` (why: [03-campaign-structure, 2.8](03-campaign-structure.md))
9. **Do:** Build the ads with different concepts, not copies of one idea, using the format that lets one ad hold several assets (up to ten). Keep the number of ads low. Meta gives no recommended number; the hard limit is 50 ads per ad set. Practitioner ranges (about 3 to 6) are in section 3.1. *Why:* too many ads means each is shown less often and fewer exit learning; diversity widens the set of people the system can match. `[M]` for the direction, `[P]` for any number (why: [06-creative, 2.2](06-creative.md), [01-system-model, 2.10](01-system-model.md))
10. **Do:** Pick the attribution setting you wrote down in 2.1, and leave it unchanged for the life of the ad set. The documented default is 7-day click, 1-day view and 1-day engagement `[M]` ([10-measurement, 2.2](10-measurement.md)); check what your ad set shows and record it before launch. *Why:* the setting decides which conversions are counted and optimised for; changing it changes the numbers without changing the business. `[M]` (why: [10-measurement, 2.2](10-measurement.md))
11. **Do:** Tag the destination URLs with a consistent set of UTM parameters (tags added to the link so analytics can recognise the source); Meta's own example uses `utm_source=facebook` and `utm_medium=cpc` or `cpm`. *Why:* it lets the store's analytics separate Meta traffic for the later reconciliation; other naming is preference. `[M]` (why: [10-measurement, 2.10](10-measurement.md))
12. **Do:** Before publishing, read any warning Ads Manager shows (for example that fatigue may occur in the first 7 days, or a predicted high cost per result) and treat the opportunity score as a prompt, not a promise. *Why:* Meta states a high score does not reflect or guarantee performance. `[M]` (why: [06-creative, 2.8](06-creative.md), [01-system-model, 2.12](01-system-model.md))
13. **Do:** Publish, then write the launch into the decision log with the review dates from 2.5. *Why:* a dated log separates your edits from outside changes later. `[P]` for the habit, `[I]` for the reason (why: [11-diagnostics, 2.13](11-diagnostics.md))

For a catalog campaign add: the catalog connected, product sets chosen, and the match rate checked (2.1 step 10) before step 1.

### 2.3 Launching a Leads campaign

**Use it when** the result is a person's contact details or conversation, not a sale. The difference from a Sales launch is that "a good result" is decided after the form, inside the business's own funnel, so two extra steps (lead handling and a quality check) matter as much as the settings.

1. **Do:** Before building anything, decide who contacts each lead, how quickly, and which funnel stage counts as a quality lead. *Why:* if the stage you later send back to Meta depends on slow follow-up, the system learns from a delayed picture. Meta publishes no study of speed against lead outcomes; the circulating figures are second-hand. `[I]` (why: [08-leads-messaging, 2.11](08-leads-messaging.md))
2. **Do:** Choose the Leads objective and the conversion location: instant forms (the form inside Facebook or Instagram), your website, messaging or calls. *Why:* the location decides what the system can observe: an in-app form is seen directly, a website form only through events you send. `[M]` (why: [08-leads-messaging, 2.2](08-leads-messaging.md))
3. **Do:** For the first campaign choose "Maximise number of leads" (or, on a website, the conversions goal with the lead event). Keep the qualified-leads goal for step 8. *Why:* the qualified-leads goal needs a CRM (customer-relationship software) connection and volume that a new account does not have. `[M]` (why: [08-leads-messaging, 2.2 and 2.5](08-leads-messaging.md))
4. **Do:** Accept that a new Leads campaign now starts as an Advantage+ leads campaign (Help Centre notice, April 2026), and keep audience, placement and budget automation on unless you have a reason. *Why:* with automation on, the system looks for the cheapest way to produce the event you named, which is why the event and the form's friction carry the weight. `[M]` `[I]` (why: [08-leads-messaging, 2.7](08-leads-messaging.md))
5. **Do:** Build the instant form. Choose the "higher intent" type, which adds a review step before submission, if lead quality matters more than volume; add a privacy policy link and treat it as required; keep questions few. *Why:* friction filters volume against intent; Meta's pages say an existing policy can be linked, and a privacy link has long been needed on forms. `[M]` for the form types, `[K]` for the privacy link (why: [08-leads-messaging, 2.3](08-leads-messaging.md))
6. **Do:** Send leads to a CRM immediately (direct integration, a connector or webhooks) and store the Meta lead ID with each record. *Why:* manual downloads delay follow-up, and the lead ID is the identifier that later lets the CRM report stages back. `[M]` (why: [08-leads-messaging, 2.3 and 2.5](08-leads-messaging.md))
7. **Do:** Size the budget with the same arithmetic as Sales: about 7.1 × the cost per lead per day for one ad set to reach 50 leads in a week, and weekly budget ÷ (cost per lead × 50) ad sets. *Why:* the learning threshold applies to the optimised event, here the lead. A creator's "7 to 10 × cost per lead" is the same idea, rounded up. `[M]` `[I]` for the arithmetic, `[S]` for the creator's range (why: [04-bidding-budget, 2.6.5](04-bidding-budget.md), [11-diagnostics, 2.5](11-diagnostics.md))
8. **Do:** Move to "Maximise number of qualified leads" only when all documented requirements are met: a CRM sending stage events through the Conversions API with the lead ID; at least about 200 leads a month; an optimised stage that happens within 28 days and converts at 1% to 40% of leads; at least 60% of leads with matching uploaded events and at least two stages sent; then a learning period which Meta's pages give as 2 to 4 weeks and also as 1 to 2 months. Do not change the dataset (the container that receives the events) during learning. *Why:* each requirement is Meta's condition for the goal to have training data; Meta's pages disagree on lead sources and on the learning period, so test in Ads Manager. `[M]` (why: [08-leads-messaging, 2.5](08-leads-messaging.md))
9. **Do:** Judge the campaign on cost per quality lead (cost per lead ÷ the share that reaches your chosen stage), not on cost per lead alone. *Why:* two ad sets with the same cost per lead can have different quality, and Meta's optimisation event decides which kind of lead the system favours. `[I]` (why: [08-leads-messaging, 2.6 and 2.1](08-leads-messaging.md))
10. **Do:** Leave "Maximise value of conversions" for leads alone unless you have confirmed in your account that it is offered and meets the general requirement (at least 100 events with at least 5 distinct values in the past 14 days). *Why:* Meta's list shows it for leads but its requirements page does not mention leads. `[M]` (why: [08-leads-messaging, 2.8](08-leads-messaging.md))

### 2.4 Launching an App promotion campaign

**Use it when** the goal is installs, in-app events or in-app value. The extra work is before the campaign: the app has to report to Meta, and on iOS the measurement method shapes what you can see.

1. **Do:** Register the app with Meta, implement the SDK (or connect a measurement partner), set up the events, and verify with the App Ads Helper and Test App Events. Do not start an App Installs campaign before the SDK is in the app. *Why:* installs and in-app actions happen outside Meta's sight and reach it only through code in the app. `[M]` (why: [09-app, 2.1](09-app.md))
2. **Do:** On iOS, find out whether each campaign is measured by SKAdNetwork or by Aggregated Event Measurement, and check the event limits (63 events per app under AEM; value-set ranges count as events). *Why:* each iOS 14+ campaign uses one of the two methods, and the method sets which events and reports exist. `[M]` (why: [09-app, 2.6 and 2.7](09-app.md))
3. **Do:** Choose the App promotion objective and the Advantage+ set-up; for iOS 14.5+ it is the only one Meta's Help Centre offers. *Why:* the manual set-up is not supported there, and advice to "start manual" predates this or concerns Android. `[M]` (why: [09-app, 2.3](09-app.md))
4. **Do:** Choose the depth of goal by the volume you can afford: installs first; an app event only when the budget can buy about 50 of that event a week. Use the arithmetic: weekly budget ÷ (cost per event × 50) ad sets. Example: at USD 40 per purchase one ad set needs about 7.14 × 40 = USD 286 a day. *Why:* a rarer event needs more data, and Meta's own fallback for too few results is a more frequent event. `[M]` `[I]` (why: [09-app, 2.4](09-app.md))
5. **Do:** For value optimisation, check Meta's Help Centre eligibility first: purchase events sending value and currency, and at least 15 in-app purchases with values in the last 7 days (or the ad-impression alternative). *Why:* the page lists these as the entry conditions; the attribution windows and signal source differ between Meta's pages, so verify in a live account. `[M]` (why: [09-app, 2.4](09-app.md))
6. **Do:** Start with highest volume. If you use a cost per result goal on an iOS 14+ campaign, schedule the ad set for at least three days. *Why:* these are Meta's app-specific statements; the target-cost strategy is not available for SKAdNetwork campaigns using a campaign budget. `[M]` (why: [09-app, 2.4](09-app.md), [04-bidding-budget, 2.2](04-bidding-budget.md))
7. **Do:** Expect your measurement partner's numbers, Meta's numbers and the app store's numbers to differ, and pick one as the judging source before launch. *Why:* different attribution rules and delays produce different counts; no source is "the true one". `[M]` `[I]` (why: [09-app, 2.8](09-app.md))
8. **Do:** Set up deep links (and deferred deep links) before sending people into the app. *Why:* without them people land on a generic screen rather than the product they saw; Meta's pages disagree on deferred deep links with SKAdNetwork, so check the current page. `[M]` (why: [09-app, 2.9](09-app.md))

### 2.5 The first 14 days: what to watch, what not to touch

**Use it when** a campaign has just been launched, or an ad set has just had a significant edit. The aim of these days is to let the system gather about 50 results and to keep your own edits from moving the finishing line. Meta gives no number of days to wait; the 14 days here are our evaluation window: a full week for learning, then a full clean week to judge. `[I]`

1. **Do:** On the day of launch write down two verdict dates (day 7 and day 14 from the last significant edit) and the numbers that would make you act (see the table below). *Why:* a verdict set in advance stops a bad day being read as a trend. `[I]` (why: [11-diagnostics, 2.5](11-diagnostics.md))
2. **Do:** Within the first day check that the ads have left "In review" and the ad set shows "Learning", and place one test order or lead to confirm the event arrives. *Why:* a status or tracking fault is the cheapest cause to remove and the most expensive to miss. `[M]` (why: [11-diagnostics, 2.3](11-diagnostics.md), [02-signals, 2.17](02-signals.md))
3. **Do:** On days 1 to 3 look only for faults: each campaign spending roughly as planned, no disapproved ads, no "Update required", cost per result not several times normal. *Why:* off-Meta conversions are reported on the date the conversion happened, so early days are incomplete and cannot be judged. The rule that a cost several times normal is "almost always" a tracking or checkout fault is one agency's. `[M]` for the dating, `[P]` for the rule (why: [10-measurement, 2.4](10-measurement.md), [11-diagnostics, 2.5 and 3.14](11-diagnostics.md))
4. **Do not:** Change targeting, creative, the optimisation event or the bid strategy; add an ad; pause the ad set for seven days or more; make a large change to the budget, goal amount or spend limit. *Why:* these are Meta's list of significant edits; each puts the ad set back into learning. `[M]` (why: [01-system-model, 2.7](01-system-model.md))
5. **Do:** If a fault must be fixed (confirmed tracking error, payment failure, disapproval, error status), fix it in one grouped edit and log it. *Why:* Meta advises grouping changes so that one learning phase is used instead of several. `[M]` (why: [11-diagnostics, 2.5](11-diagnostics.md))
6. **Do:** On day 7 read the Delivery column and add the Optimisation events column; compare results since launch with 50 and note whether the status is "Learning" or "Learning limited". Take no action on cost yet. *Why:* "Learning limited" means the ad set is unlikely to reach about 50 results, and cost per result is usually higher in learning, so a day-7 cost is not the settled cost. `[M]` (why: [01-system-model, 2.7](01-system-model.md))
7. **Do:** On day 7 compare Meta's purchases with the store's orders for the same dates and note the gap without acting on it. *Why:* a gap is normal and Meta sets no acceptable size; what matters is whether it stays stable. `[M]` `[I]` (why: [11-diagnostics, 2.2](11-diagnostics.md))
8. **Do:** On day 14 read the second full week as the first verdict, using the table below. *Why:* it is the first week that starts after learning and includes every weekday. `[I]` (why: [11-diagnostics, 2.5](11-diagnostics.md))
9. **Do not:** Add a cost per result goal or ROAS goal before about two weeks of highest volume, and when you do, change it no more than weekly. *Why:* Meta's sequence is cost history first; a new goal is itself a significant edit. `[M]` (why: [04-bidding-budget, 2.2.6](04-bidding-budget.md))
10. `[P]` **Option:** a kill rule for a budget that cannot afford to wait: pause an ad set that has spent 3 × the target cost per acquisition with no purchase. *Why:* one vendor's rule, with no data behind it, and it conflicts with the advice not to edit during learning; weigh it against the cost of one more learning restart. `[P]` (why: [11-diagnostics, 3.10](11-diagnostics.md))

**Day-14 verdict table** (the thresholds come from your own sums in 2.1, not from Meta) `[I]`:

| What you see in the second full week | Reading | Next action |
|---|---|---|
| 50 or more results, cost at or below target | Healthy | Hold; one more clean week, then consider scaling (2.8) |
| 50 or more results, cost above target but below break-even | Profitable, not at target | Hold; decide whether a cost goal can bind (2.11 shows the arithmetic) |
| 50 or more results, cost above break-even | Losing money at stable delivery | Run the order of checks in 2.10 before any edit |
| Fewer than 50 results, still "Learning" or "Learning limited" | Not enough data to judge | Work out budget ÷ cost per result; one grouped change from Meta's list (more budget, fewer ad sets, a more frequent event) |
| Cost per result several times normal | Likely measurement | Reconcile with the store first (2.10) |

### 2.6 The weekly review

**Use it when** the campaign has passed its first verdict and runs continuously. One fixed session replaces constant checking, which is how most accidental edits happen. Meta publishes no review routine, so the sequence is ours, built from Meta's definitions; the agency timings are an option. `[I]`

1. **Do:** Hold the review on the same day and time each week, and look at the last seven complete days that start after the last significant edit. *Why:* a seven-day window includes every weekday and lets conversions that follow clicks arrive. `[I]` (why: [11-diagnostics, 2.5](11-diagnostics.md))
2. **Do:** Do not judge the most recent days until at least the length of the attribution window has passed. *Why:* recent days keep filling in because off-Meta conversions are reported on the conversion date and Insights (Meta's reporting data) refresh about every 15 minutes and stop changing after 28 days. `[M]` `[I]` (why: [10-measurement, 2.4](10-measurement.md))
3. **Do:** Take an account snapshot: spend against budget, any status or error, payment, restrictions. *Why:* these are the gate-one and gate-two causes of zero or reduced spend. `[M]` (why: [11-diagnostics, 2.3](11-diagnostics.md))
4. **Do:** Reconcile purchases or leads with the store or CRM for the same period and keep the gap in a running table. *Why:* the only way to separate a real fall from a measurement fall. `[I]` (why: [11-diagnostics, 2.2](11-diagnostics.md))
5. **Do:** Compute for this week and the last: CPM, link CTR, conversion rate, average order value, cost per result and ROAS, then take the ratios. *Why:* cost per result = CPM ÷ (1,000 × CTR × conversion rate), so the ratios show which of the four parts moved. `[I]` (why: [11-diagnostics, 2.1](11-diagnostics.md))
6. **Do:** For each ad set read the status and the results per week against 50. *Why:* below about 50 the ad set is "Learning limited" and the cause is volume, not quality. `[M]` (why: [01-system-model, 2.7](01-system-model.md))
7. **Do:** Read the creative labels ("Creative limited", "Creative fatigue") and frequency over the same window as any threshold you compare it with. *Why:* frequency depends on the window, so a number quoted for one window cannot be applied to another. `[M]` `[I]` (why: [06-creative, 2.8](06-creative.md), [11-diagnostics, 2.8](11-diagnostics.md))
8. **Do:** Compare cost per result with the break-even CPA, and after any budget step compute the marginal cost of the extra spend (extra spend ÷ extra results). *Why:* the average hides what the last step bought. `[I]` (why: [11-diagnostics, 2.12](11-diagnostics.md))
9. **Do:** Decide once. Collect every change into one edit, write it in the log with the trigger, the expected outcome and the next review date. *Why:* grouping means one learning restart, and a log lets you tell your edits from the market's. `[M]` for grouping, `[P]` for the log format (why: [11-diagnostics, 2.13 and 3.14](11-diagnostics.md))
10. `[P]` **Option:** a 30-minute agenda from one agency: account snapshot 3 minutes, campaigns 5, creative 10, audiences and exclusions 3, scaling decisions 4, plan for next week 5; decisions on live ads only in that session; a daily glance for faults only. *Why:* it is one working routine, not a standard. `[P]` (why: [11-diagnostics, 3.14](11-diagnostics.md))

### 2.7 Testing creative

**Use it when** you want to learn which creative works, or a "Creative limited" or "Creative fatigue" label has appeared. Meta documents one test tool in full (the A/B test) and gives no numbers for how many ads to run, how different they must be or how much to spend on testing.

1. **Do:** Write a hypothesis and choose one variable from Meta's list (for example video length, video content, video aspect ratio, format). *Why:* if two things differ, a difference in result cannot be assigned to either. `[M]` `[I]` (why: [06-creative, 2.7](06-creative.md))
2. **Do:** Estimate the cost of the test: versions × events needed × cost per result. Meta says early results appear after at least 100 events; it does not say whether that is per version. *Why:* a test the budget cannot finish is a waste, and 2.11 shows a small shop that cannot afford one. `[M]` `[I]` (why: [06-creative, 2.7](06-creative.md))
3. **Do:** Duplicate the campaign or ad set, change only the variable, use the same budget for each version, and make sure the audiences do not overlap with your other ads. *Why:* a bigger budget buys the cheap results first and favours that version; overlap breaks the separation of segments. `[M]` `[I]` (why: [06-creative, 2.7](06-creative.md))
4. **Do:** Run at least 7 days (allowed 1 to 30; longer if customers take more than seven days to convert), and do not read the chart before the end. *Why:* weekdays differ and conversions arrive after clicks; tests under 7 days may be inconclusive. `[M]` (why: [06-creative, 2.7](06-creative.md), [10-measurement, 2.7](10-measurement.md))
5. **Do:** Read the winner on cost per result for the metric chosen at set-up, and note the confidence: Meta's threshold for an A/B winner is 65%, for a lift test (a randomised test that withholds ads from a control group) 90%. *Why:* 65% means "probably better", not proven. `[M]` `[I]` (why: [06-creative, 2.7](06-creative.md))
6. **Do:** Apply the result (turn off the loser), then test a different variable next. *Why:* repeating the same test on every new creative teaches nothing new; Meta's advice is to test a different variable. `[M]` (why: [06-creative, 2.7](06-creative.md))
7. **Do:** When new ads are added outside a test, add them in a batch, once a week or less, outside the first 14 days of an ad set, and keep ads low in number with diverse assets. *Why:* adding an ad is a significant edit, and too many ads thin out each ad's learning. `[M]` for adding an ad being a significant edit; `[I]` for the weekly batch and the 14-day window, which are our practical choice, not Meta's. (why: [01-system-model, 2.7 and 2.10](01-system-model.md), [06-creative, 2.2](06-creative.md))
8. **Do:** When a label appears, first check the signature: CTR falling first, frequency rising, CPM flat. If CPM, CTR and conversion rate are all steady and cost still rises, fatigue is not the explanation. *Why:* the labels compare cost per result with past ads, so any cause of rising cost can trigger them. `[M]` `[I]` (why: [06-creative, 2.8](06-creative.md), [11-diagnostics, 2.8](11-diagnostics.md))
9. **Do:** If it is fatigue, add an ad with a materially different image or video and keep the original active; widen the audience; do not pause the fatigued ad. *Why:* these are Meta's recommendations and the advice in its official video. `[M]` `[E]` (why: [06-creative, 2.8](06-creative.md))
10. `[P]` **Option:** a swap test: replace the suspected creative in the same ad set and see whether results recover within 3 to 5 days. *Why:* a vendor's five-step diagnosis; Meta describes no such test. `[P]` (why: [11-diagnostics, 3.11](11-diagnostics.md))
11. **Option** (`[M]` for the cell count, `[P]` for the rest): the creative testing feature splits delivery evenly between test ads. Meta's developer guide for creative tests allows 2 to 7 cells, one ad per cell `[M]`; a Help page and an API reference describe up to 5 versions `[M]`; practitioners report 2 to 5. Its winner logic and the budget share are practitioner reports `[P]`. *Why:* treat it as a convenience, not as a documented method for choosing the winner. (why: [06-creative, 2.7 and 3.7](06-creative.md))

### 2.8 Scaling

**Use it when** the campaign is profitable at the average and you want to spend more. Meta documents the constraints (learning, significance of edits, budget arithmetic) but publishes no step size and no stop rule; the practitioner methods are shown as options with their evidence level.

1. **Do:** Scale only an ad set that is out of learning, has at least about 50 results a week, and sits below the break-even cost. For a campaign using a cost per result goal or ROAS goal, run it at least three weeks first. *Why:* scaling an ad set that is learning limited or unprofitable multiplies the problem. The three weeks is Meta's rule for goal-based campaigns; for highest volume, Meta gives no minimum and the same caution is ours. `[M]` `[I]` (why: [04-bidding-budget, 2.8](04-bidding-budget.md))
2. **Do:** Check what the extra budget can feed: weekly budget ÷ (cost per result × 50) gives the number of ad sets that can each reach 50 results. If the budget supports fewer than one extra ad set, put the increase into the existing ad set. *Why:* a new ad set starts its own learning and splits the audience. `[M]` `[I]` (why: [04-bidding-budget, 2.6.5](04-bidding-budget.md), [03-campaign-structure, 2.6](03-campaign-structure.md))
3. **Do:** Raise the budget gradually and in one change. Meta gives no percentage; its own examples are USD 100 to USD 101 (unlikely to restart learning) and USD 100 to USD 1,000 (may). *Why:* the significance of a budget change depends on its size, and the exact boundary is not published. `[M]` (why: [01-system-model, 2.7](01-system-model.md), [04-bidding-budget, 2.8](04-bidding-budget.md))
4. `[P]` **Option:** pick a step from the practitioner range (10% to 30%) and a spacing (24 hours to 5 days, or weekly), using the table in section 3.3; none has been tested against a control. *Why:* the range exists because practitioners differ and Meta says nothing; the compounding is ours: 20% every 3 days takes 200 to about 498 in 15 days (five steps). `[P]` `[I]` (why: [11-diagnostics, 3.10](11-diagnostics.md), [04-bidding-budget, 2.8](04-bidding-budget.md))
5. **Do:** Change only one thing per step: not budget and bid together, and not budget and a new ad together. *Why:* each is a separate test and you could not tell which moved the result. `[I]` (why: [11-diagnostics, 2.7](11-diagnostics.md))
6. **Do:** After each step wait at least a full week before judging, and judge on the weekly average, not on the first day. *Why:* Meta's wording for bid changes is to wait at least seven days and judge on weekly averages; the first day after a change reflects the restart, not the effect. `[M]` (why: [04-bidding-budget, 2.8](04-bidding-budget.md))
7. **Do:** Compute the marginal cost of the step: (new spend − old spend) ÷ (new results − old results), and compare it with the break-even CPA. *Why:* the system buys the cheapest results first, so each extra dollar buys a dearer result; the average can look fine while the last step lost money. `[I]` (why: [11-diagnostics, 2.12](11-diagnostics.md))
8. **Do:** If cost rose, take the three ratios: CPM up with CTR and conversion rate flat means dearer auctions; conversion rate down means people less likely to buy. *Why:* practitioners describe the same mechanism, not measured. `[I]` `[P]` (why: [11-diagnostics, 2.1 and 2.12](11-diagnostics.md))
9. **Do:** If the marginal cost stays above break-even over a full week, hold or step back. *Why:* continuing means paying more than a sale is worth. Stop and kill rules in practitioner writing (for example one vendor's "50% above target after day 10") are options in section 3.4, not Meta's. `[I]` (why: [11-diagnostics, 2.12 and 3.10](11-diagnostics.md))
10. **Do:** When adding a cost per result goal to a profitable campaign, start 10% to 20% above the average cost of the last 30 days; for a ROAS goal start 10% to 20% below the average ROAS; keep the daily budget at least 5 × the goal; change the goal no more than weekly. *Why:* these are Meta's starting values; a goal is an average target Meta does not guarantee, and cost-goal delivery can under-spend. `[M]` (why: [04-bidding-budget, 2.2.3 to 2.2.6 and 2.6.5](04-bidding-budget.md))
11. `[P]` **Option:** horizontal scaling (copying a winning ad set, campaign or account). *Why:* practitioners disagree, no test exists, and Meta's position that near-identical ad sets fragment delivery argues against it; use it only after you have tested it against vertical scaling in your own account. `[P]` (why: [11-diagnostics, 2.12 and 3.10](11-diagnostics.md), [01-system-model, 2.10](01-system-model.md))

### 2.9 Peak season

**Use it when** a seasonal peak (for example Black Friday and Cyber Monday) is four to ten weeks away. Meta's 2026 guidance is short and has no dates for launch or freeze; the timing playbooks below it are practitioners' and differ by weeks. Black Friday 2026 was on 27 November; the timelines are expressed as weeks before the peak so they can be reused.

**A. Meta's 2026 guidance (peak-season post of 21 October 2026, and the announcement of 27 July 2026)**

1. **Do:** Run Meta's formula on the account before the peak: weekly budget ÷ (cost per result × 50) gives the number of ad sets the budget supports; reduce the ad set count to that number. *Why:* Meta says ad sets under about 50 conversions a week ran about 28% more expensive per purchase; no method, period or sample was published. `[M, 2026-10-21]` (why: [01-system-model, 2.7 and 2.10](01-system-model.md), [04-bidding-budget, 2.6.5](04-bidding-budget.md))
2. **Do:** Check that the largest campaign optimises for the outcome the business values, and change it if not. *Why:* Meta frames the optimisation event as the ask and the bid strategy as the definition of success. `[M, 2026-10-21]` (why: [11-diagnostics, 2.11](11-diagnostics.md), [04-bidding-budget, 2.2](04-bidding-budget.md))
3. **Do:** Group changes into as few edits as possible. *Why:* a significant change restarts learning and shows a warning. `[M]` (why: [01-system-model, 2.7](01-system-model.md))
4. **Do:** Run an A/B test or a Conversion Lift study on the largest campaign and leave its set-up unchanged for a full month (Meta names October). Meta's guide for a lift study is at least USD 5,000 of spend and 500 conversions in the period, and Event Match Quality above 5. *Why:* it measures a stable set-up against the alternative; the thresholds are guides, not hard rules. `[M]` (why: [10-measurement, 2.7](10-measurement.md))
5. **Do:** Confirm the Pixel is active in Events Manager, enable the Conversions API (Meta points to one-click set-up), and build a product catalog for Advantage+ catalog ads. *Why:* these are the pre-peak set-up steps in Meta's announcement of 27 July 2026. `[M]` (why: [02-signals, 2.6](02-signals.md), [07-catalog-commerce, 2.1](07-catalog-commerce.md))
6. **Do:** Repeat the readiness checklist (2.1), and check payment method, spending limit and account status again. *Why:* an account that cannot spend in the busiest week loses the most. `[M]` (why: [11-diagnostics, 2.3 and 2.9](11-diagnostics.md))
7. **Do:** Keep a dated log of changes, and write the market context next to cost movements. *Why:* seasonality raises prices without anything wrong in the account; a December cost rise should be read as the market where it is the market. `[I]` `[P]` (why: [11-diagnostics, 2.11](11-diagnostics.md))
8. **Do not:** Launch new ads in the middle of the peak and read the learning-phase cost as "the season". *Why:* it confuses your own restart with the market. `[I]` (why: [11-diagnostics, 2.11](11-diagnostics.md))
9. **Do:** Judge post-peak campaigns on actual acquisition cost, not on last year's benchmarks. *Why:* the practitioner panels show costs that stay high after the peak and that the base month changes the story. `[P]` (why: [11-diagnostics, 3.12](11-diagnostics.md))

Meta gives no date by which to launch or freeze changes and no CPM figure for the season. Meta's own Holiday Playbook (announced 27 July 2026) is said to cover scaling through January, "when ad costs are at their lowest" (Meta's words), but the playbook itself was not read for this knowledge base. `[M]`

**B. Practitioner timeline playbooks (all `[P]`, none tested against a control)**

| Who and when | Launch | Freeze | Notes | Relation to Meta |
|---|---|---|---|---|
| Social Media Today, 2 Aug 2026, relaying Meta's holiday guidance | Start by mid-October (about 6 weeks before Black Friday 27 Nov) so Meta learns before the peak | Not given | "Lean in" in the Black Friday to Cyber Monday window | Trade press relaying Meta; Meta's 21 Oct post asks for an unchanged month starting in October |
| Darkroom, 2 Oct 2026 (agency) | Build 8 to 6 weeks out; Black Friday ads live the week before Thanksgiving | Set-up freezes about 10 days before; order: offer first, then new concepts, then set-up | Pre-peak tracking check: a test purchase per channel, deduplication, platform purchases against store orders | Agrees with grouping changes; dates are the author's |
| MHI, updated 8 Nov 2026 (agency) | Black Friday creative live and through learning by the first week of November | Hold the main uplift from Thanksgiving to Cyber Monday; 2 to 5 December a tapering week | Planned step-down | Adds |
| Lebesgue, 16 Oct 2026 (vendor) | Offers, creative, pages and tracking ready by late October; test prospecting in the cheaper pre-ramp weeks | Not given | Judge post-Cyber-Monday on actual acquisition cost | Adds |
| Common Thread, 17 Aug 2026 (vendor) | "6 to 8 weeks of learning" for Advantage+ shopping before Black Friday | Not given | No source | Contradicts Meta's per-week unit of 50 results |
| Meta AI business assistant, undated `[A]` | Prepare 3 to 4 weeks ahead | Avoid major edits 3 to 7 days before and during peak | 20% to 30% budget steps | Unverified; see section 4.2 |

Spread: launch from mid-October to the week before Thanksgiving; freeze from about 10 days before to 3 to 7 days before. Cost panels point the same way in shape (CPM rises into late November and falls after mid-December) but cannot be merged: one panel puts cost per purchase down 20% in Black Friday week against September, another puts it up 9% to 14% (see [11-diagnostics, 3.12](11-diagnostics.md)). The use of these panels is as a prompt to compare with your own prior-year data, not as a forecast.

### 2.10 When results drop

**Use it when** cost per result rises or results fall and nothing obvious has changed. This is the order of checks of [11-diagnostics, 2.14](11-diagnostics.md); each step costs less than the next, and steps 1 to 6 change nothing in the account. Do not edit anything until step 8.

1. **Do:** Name the change: which number moved, by how much, over which period, at which level. Use the same window on both sides. *Why:* a one-day swing in small counts is noise: at 25 purchases a week one purchase moves cost per result about 4%. `[I]` (why: [11-diagnostics, 2.5](11-diagnostics.md))
2. **Do:** Check the measurement: reconcile with store orders, look at event health (2.1 steps 4 to 9), and read the dated reporting changes. *Why:* every later check assumes the results column is true; counting rules changed on documented dates (for example the attribution redefinition of 3 March 2026 and the end of 7-day and 28-day view windows on 12 January 2026). `[M]` `[I]` (why: [11-diagnostics, 2.2](11-diagnostics.md), [10-measurement, 2.2](10-measurement.md))
3. **Do:** If nothing is spending, follow the fixed order: status at all three levels; dates and schedule; account spending limit, payment, restrictions; "Update required", ad limit, disapproved ads; zero-conversion warning and the event's frequency; budget, bid and cost control; audience and placements, including platform changes. *Why:* an ad must pass three gates (allowed to run, account allowed to spend, enough auctions that fit). `[M]` `[I]` (why: [11-diagnostics, 2.3](11-diagnostics.md))
4. **Do:** Decompose: compute CPM, link CTR, conversion rate and average order value for both periods and take the ratios. *Why:* the largest ratio points to the part to investigate. `[I]` (why: [11-diagnostics, 2.1](11-diagnostics.md))
5. **Do:** Look where the largest ratio points. CPM: price, season, learning, placement mix. CTR: ad, audience, fatigue. Conversion rate: site, offer, tracking. Average order value: product mix and values sent. *Why:* this mapping is an interpretation; Meta publishes none. `[I]` (why: [11-diagnostics, 2.1, 2.4, 2.8, 2.10, 2.11](11-diagnostics.md))
6. **Do:** Check structure and volume: results per ad set per week, number of ad sets and ads, and whether a spike in the blended figure is a mix shift (the breakdown effect) rather than a worsening. *Why:* an ad set below about 50 results a week is learning limited, and a blended average can move although each part held. `[M]` `[I]` (why: [11-diagnostics, 2.6 and 2.10](11-diagnostics.md))
7. **Do:** Check the controls: cost goals, budget changes and the date of the last significant edit, one at a time. *Why:* a cost goal below what winning costs can under-deliver, and an edit in the last week may have restarted learning. `[M]` `[I]` (why: [11-diagnostics, 2.7](11-diagnostics.md), [04-bidding-budget, 2.2.7](04-bidding-budget.md))
8. **Do:** Decide once, group the changes, log them and set a review date. *Why:* grouping means one learning restart, and a date prevents daily tinkering. `[M]` `[I]` (why: [11-diagnostics, 2.5 and 2.14](11-diagnostics.md))

When the problem is the account (a restriction, a disabled account or a failed payment) the documented route is Business Support Home, then the account, then "What you can do" or a review request. Do not open a new ad account to get round it: creating accounts or moving assets to evade a restriction is itself a violation. `[M]` (why: [13-policy-privacy, 2.9](13-policy-privacy.md), [11-diagnostics, 2.9](11-diagnostics.md))

### 2.11 Worked plan: one shop, first 28 days

**The shop.** A web shop selling home goods, with a monthly advertising budget of USD 9,000 and an average order value of USD 80. All figures below are invented to show the method; they are not forecasts or benchmarks. `[I]`

**Step 1: the shop's own sums** (method: [00-foundations, 2.8](00-foundations.md)). Assume a 45% gross margin, so gross profit per order = 80 × 0.45 = USD 36.00. Break-even cost per purchase = USD 36.00; break-even ROAS = 1 ÷ 0.45 = 2.22. The owner wants USD 6.00 profit per order, so the target cost per purchase = 36 − 6 = **USD 30.00** and the target ROAS = 80 ÷ 30 = 2.67. `[I]`

**Step 2: budget per day and week.** USD 9,000 ÷ 30 days = USD 300 a day, USD 2,100 a week. With flexible daily spend a single day can reach 300 × 1.75 = USD 525, but the week cannot exceed 7 × 300 = USD 2,100. `[M]` `[I]`

**Step 3: how many ad sets the budget supports** (Meta's formula, weekly budget ÷ (cost per result × 50)). `[M]` `[I]`

| Assumed cost per purchase | Calculation | Ad sets supported | Daily budget one ad set needs (50 ÷ 7 × cost) |
|---|---|---|---|
| 30 (target) | 2,100 ÷ (30 × 50) = 2,100 ÷ 1,500 | 1.4, so 1 | 214.29 |
| 40 (learning week, higher than target) | 2,100 ÷ 2,000 | 1.05, so 1 | 285.71 |
| 47 (a poor learning week) | 2,100 ÷ 2,350 | 0.89, so not even 1 | 335.71 |

Decision: one campaign, one ad set, a daily budget of USD 300. Two ad sets at USD 150 a day each would give each 150 × 7 = 1,050 a week, so 35 purchases at USD 30 or 26 at USD 40: both below 50, both "Learning limited". `[I]`

**Step 4: settings** (procedure 2.2). Sales objective, website conversion location, performance goal purchases; Advantage+ campaign budget at USD 300 a day, Advantage+ audience with location and minimum age as the only limits, Advantage+ placements; highest volume; the attribution setting recorded; four ads of different concepts (a practitioner range, section 3.1); the readiness checklist (2.1) passed, including one test order. `[M]` `[P]` `[I]`

**Step 5: what to expect in weeks 1 and 2** (an illustrative scenario, not a prediction). `[I]`

| | Spend | Purchases | Cost per purchase | Value (× 80) | ROAS | Gross profit (× 36) minus spend |
|---|---|---|---|---|---|---|
| Week 1 (learning) | 2,100 | 48 | 43.75 | 3,840 | 1.83 | 1,728 − 2,100 = **−372** |
| Week 2 (after learning) | 2,100 | 62 | 33.87 | 4,960 | 2.36 | 2,232 − 2,100 = **+132** |
| Week 3 (hold) | 2,100 | 66 | 31.82 | 5,280 | 2.51 | 2,376 − 2,100 = **+276** |
| Week 4 (budget up 10% to 330 a day) | 2,310 | 70 | 33.00 | 5,600 | 2.42 | 2,520 − 2,310 = **+210** |
| 28 days | 8,610 | 246 | 35.00 | 19,680 | 2.29 | **+246** |

Week 1 is expected to lose money for a reason Meta documents: cost per result is usually higher during learning, and 48 purchases is just below the 50 that ends it. So a first week costing about 10% to 20% of its spend in margin is the price of learning, and the plan should budget for it. `[M]` `[I]`

**Step 6: the decision at each review** (using the verdict table of 2.5).

| Review | What the shop sees | Decision and reason |
|---|---|---|
| Day 3 | About USD 900 spent; about 20 purchases reported; status "Learning" | Faults only: spending as planned, no disapproved ads, the test order arrived, cost not several times normal. No edit and no verdict: counts are small, and purchases are dated on the day they happen, so early rows are incomplete. |
| Day 7 | 48 purchases, cost 43.75, status "Learning" or "Learning limited"; store orders within the usual gap | Hold. Cost is above break-even (36), but this is the learning week and the verdict date is day 14. Raising the budget to the 335.71 that a cost of 47 would need (+12%) would risk a restart and would feed an ad set that loses money at that cost. |
| Day 14 | Week 2: 62 purchases, cost 33.87, ROAS 2.36, status "Active" | Out of learning and profitable (below 36, above the 30 target). Hold. Do not add a cost goal yet: Meta's start value of 10% to 20% above the average (37.26 to 40.64, using week 2 because the shop has no 30-day history; our adaptation) is above break-even, so it would not protect profit, and adding it is a significant edit that restarts learning. Branch: if week 2 had cost 41 (ROAS 1.95), the ad set would lose money while stable, and the next action would be the order of checks in 2.10 before any edit. |
| Day 21 | Week 3: 66 purchases, cost 31.82, ROAS 2.51 | The second clean week confirms the level. One step of +10% (300 to 330 a day) is the option chosen from the practitioner range; Meta gives no step. Check: 2,310 ÷ (31.82 × 50) = 1.45, still one ad set, so the increase goes into the same ad set. |
| Day 28 | Week 4: 70 purchases, cost 33.00; marginal cost = (2,310 − 2,100) ÷ (70 − 66) = 52.50 | The average looks fine, but the extra USD 210 bought 4 purchases at 52.50 each, above break-even, and profit fell from +276 to +210. Four purchases is within the noise of a 66-purchase week, so one week cannot settle it. Hold at 330 for a second week and compare the two-week marginal cost; step back to 300 if it stays above 36. Reconcile the month's purchases with the store before judging. |

**What the shop cannot afford.** A Meta A/B test of two creative versions with 100 events each at about USD 33 costs 2 × 100 × 33 = USD 6,600, over three weeks of the whole budget; a split of one week's budget gives each version 1,050 and about 32 events. So the shop adds creative in a weekly batch (one grouped edit, logged, outside the first 14 days) instead of running a formal test, and accepts less certainty. `[I]` (why: [06-creative, 2.7](06-creative.md))

**What the plan shows.** The budget decides the structure (one ad set); the first week is a cost, not a verdict; the average cost can hide a bad marginal step; and each review has a decision fixed in advance. None of the numbers is Meta's except the 50-result threshold, the ad-set formula, the 75% daily rule and the cost-goal start values. `[M]` `[I]`

## 3. Practitioner evidence

Everything in this section is `[P]`: named practitioners, agencies and vendors who describe what they do. Each table is a menu of options for a step in section 2 where Meta gives no number. None of these numbers is Meta's, none was tested against a control, and several come from vendors who sell a tool. Where sources disagree the spread is shown, not an average. Peak-season timelines are in the table in 2.9. Details and sources are in [11-diagnostics, section 3](11-diagnostics.md) and [06-creative, section 3](06-creative.md).

### 3.1 How many ads and ad sets

The evidence amounts to a spread from a handful of ads to fifty, with no test behind any figure. Meta's only statements are the hard limit (50 ads per ad set), the direction (fewer ads, diverse assets, fewer ad sets) and the formula for ad sets.

| Who and when | What they do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Web Tonic, 21 Aug 2026 | 3 to 6 live ads per ad set for most budgets; consolidate rather than fragment | Vendor; low confidence | Agrees with Meta's consolidation direction (2.2 step 9) |
| Motion, Jan 2026 | Campaign budget, ad sets grouped by concept, 10 to 20 ad variations per ad set | Vendor; recommendation, no result shown | Within the 50-ad limit; more than the small-number view |
| Mile Marker, 28 Jan 2026 | 20 or more creatives per ad set is often counter-productive with a small budget | Agency opinion | Agrees with Meta's reasoning that more ads means fewer results per ad |
| Loomer, 19 Aug 2025 | One ad set with 50 ads; goes beyond a two- or three-ad minimum | Single practitioner | Disagrees with the small-number view |
| Radack, 2026 | A test ad set per angle, 2 to 4 ads each, budget 3 to 4 × target cost per acquisition per ad set | Practitioner post | Smaller test cells than the formula allows; Meta says combine |
| Digital Applied, 2026 | Consolidate to 1 to 2 campaigns with 3 to 4 ad sets | Vendor; attributes the advice to Meta without a page | Meta's page says "combine", with no number |

Spread: 2 to 50 ads per ad set; 1 to 4 ad sets. For the shop in 2.11 (one ad set), four ads sits within the low-number views, and the choice is an option, not a rule.

### 3.2 How long to wait and how often to edit

The evidence amounts to windows from 3 to 14 days, with some sources repeating Meta's 50 results a week.

| Who and when | What they do | Conditions | Relation |
|---|---|---|---|
| Practitioner ranges (several, see 11) | Judge after 3 to 14 days | Different spend levels; no controlled test | Meta gives about 50 results in the week after the last significant edit; our window (a full week after the edit) is inside the range |
| Digital Applied, 2026 | Wait 7 to 10 days in a recovery routine | Vendor; low confidence | Agrees with 2.5 |
| MHI, Nov 2026 | Budget moves once a week; decisions on live ads only in the weekly session | Agency | Agrees with 2.6 |
| Coinis, 16 Mar 2026 | Edit during learning only for a confirmed tracking error, or after spend of 5 × target cost with no conversions; cost at 1.5 × target on day 3 is normal variance | Vendor; low confidence | Consistent with 2.5 steps 3 to 5 |
| TheOptimizer, 30 Apr 2026 | Budget changes need 2 to 3 days to stabilise | Vendor | No Meta figure |

### 3.3 Scaling steps and spacing

The evidence amounts to a spread of steps (10% to 30%) and spacings (24 hours to five days, or weekly). Compounding, as in 2.8 step 4, makes the spread large: 20% every 3 days doubles a budget in about 12 days.

| Who and when | Step and spacing | Conditions | Relation |
|---|---|---|---|
| Atria, 29 Jul 2026 | 10% to 20% increases; weekly before daily | Vendor | Rests on "significant edits restart learning"; Meta gives no percentage |
| LeadEnforce, 13 Mar 2026 | 10% to 20%, wait 48 to 72 hours, confirm cost and CPM stable, repeat | Vendor; low confidence | Mechanism matches the marginal-cost idea in 2.8 step 7 |
| TheOptimizer, 30 Apr 2026 | 15% to 30%, no more than twice a week, after 3 stable days | Vendor | |
| ATTN, 5 Feb 2026 | 20% to 30% every 3 to 5 days | Agency | |
| Coinis, 16 Mar 2026 | 20% to 30%, then wait | Vendor | |
| Radack, 2024 and 2026 | 20% steps; or 30% every 24 to 48 hours inside one ad-set-budget campaign | Practitioner posts | |
| Madgicx, 2026 | Attributes a cap of 10% to 20% every 24 to 48 hours to Meta's documentation | Vendor; no link, no Meta page found | Unverified |

### 3.4 Stop and scale rules

The evidence amounts to a few vendor and agency decision rules, each tied to a target cost. They fill the gap where Meta publishes no stop rule.

| Who and when | Rule | Conditions | Relation |
|---|---|---|---|
| Coinis, 16 Mar 2026 | Scale only if cost at or below target for 5 or more days, out of learning, CTR stable, frequency under 2.0. Kill: 3 × target with no purchase; 50% or more above target after day 10 | Vendor | A stop rule where Meta has none; conflicts with not editing in learning |
| MHI, 8 Nov 2026 | Matrix against break-even cost: scale (under break-even two weeks running, frequency flat), keep, watch, replace (above break-even two weeks with enough purchases); reduce rather than pause | Agency; panel and own accounts | Uses the break-even logic of 2.1 |
| TheOptimizer, 30 Apr 2026 | Clone an ad set when return is above a threshold over the last 3 to 6 days and the last 1 to 2 days | Vendor | Against Meta's fragmentation direction |

### 3.5 Creative rotation and fatigue triggers

The evidence amounts to frequency and decline thresholds that differ by source, and a few small datasets; one dataset's click-through curve flattens, which weakens CTR as a single trigger. Meta's own signal is the "Creative limited" / "Creative fatigue" label and has no frequency level.

| Who and when | What they use | Conditions | Relation |
|---|---|---|---|
| Atria, 3 Jun 2026 | Frequency above 2.5 to 3.0 for top-funnel as a warning; rotate direct-response creative every 1 to 2 weeks | Vendor; low confidence | No Meta figure |
| Coinis, 16 Mar 2026 | Frequency above 3.0 with CTR down more than 30% from peak; refresh every 7 to 14 days | Vendor | |
| Triple Whale, 8 Apr 2026 | Tiers: watch at a 10% to 15% decline over 7 days; refresh at 20% to 30%; replace at 40% or more | Vendor | A graded response to 2.7 step 8 |
| Web Tonic, 2026 | CTR falls 5.5% from the first 100,000 impressions to the next 150,000, then flattens; CPA rises 19.6% by 500,000 to 1 million | 57 creatives, 13 brands; vendor | Questions CTR as a trigger |

### 3.6 Budget per ad set, by multiples of cost

| Who and when | Daily budget per ad set | Conditions | Relation |
|---|---|---|---|
| Meta's arithmetic | About 7.1 × cost per result | `[M]` `[I]` | The reference |
| Coinis, 16 Mar 2026 | At least 5 × target cost | Vendor | Equals Meta's minimum for the cost goal strategy |
| Radack, 2026 | 3 to 4 × target cost per test ad set | Practitioner | Below the learning arithmetic; trades learning for more cells |
| Creator rule `[S]` | 7 to 10 × cost per lead | Creator, no data | Same idea as Meta's arithmetic, rounded up |

## 4. Field hypotheses (untested)

Everything here is a hypothesis from a social post, a creator video without disclosed data, or an AI assistant's answer. None is advice. Each is a common practice that rests only on `[S]` or `[A]` evidence, with a way to test it in your own account without breaking the one-change-at-a-time rule.

### 4.1 Social posts and creator videos `[S]`

| Who and when | Claim | How to test it | Relation to Meta's statements |
|---|---|---|---|
| Creator video, n/d | Learning lasts 24 to 48 hours after launch | Note when the Delivery column leaves "Learning" and how many results it had by then | Contradicts Meta: about 50 results in the week after the last significant edit |
| Creator videos, n/d | Budget scheduling or scheduled boosts raise spend without resetting learning | Schedule a boost on an ad set that is out of learning and watch for the warning on edits | Meta says significance depends on size; no page found answers for scheduled changes |
| Creator videos, n/d | A budget increase of more than 20% resets learning; raise by at most 20% every 3 to 5 days | Raise by one step on one ad set; compare ratios in 2.1 of 11-diagnostics | Meta gives no percentage; 20% is a rule of thumb |
| Creator videos, n/d | Edit at most once a week; or at most once a day; bulk-edit at midnight | Keep the decision log and compare edit weeks with quiet weeks | Meta says group changes; no cadence |
| Creator videos, n/d | Duplicate the ad set and raise the copy's budget so the original keeps its learning | Duplicate one ad set; compare overlap, spend and cost with the original | Practitioners disagree; Meta says near-identical ad sets fragment delivery |
| Creator video, n/d | Wait 3 days before judging Black Friday results | Compare a 3-day and a 7-day verdict on past data | Shorter than the week our window implies |
| Creator videos, n/d | Freeze campaigns, creative and attribution from 20 November; new ads in late November reset learning in peak week | Plan a freeze and record what was avoided | Meta gives no freeze date |
| Creator videos, n/d | CTR below 0.5% means fix the creative first | Compare with your own history, not a threshold | No Meta threshold |
| Creator videos, n/d | A minimum ad set spend of about 20% forces spend into a new creative | Compare spend by ad set before and after | Meta says a minimum is a target, not a guarantee |
| Creator videos, n/d | Optimise for add to cart when purchases are sparse; test over one month | Run it in a separate ad set; compare cost per purchase | Meta recommends the fallback; creators and practitioners warn about quality |
| Creator videos, n/d | Broad lead audiences of at least 1,000,000; 1 or 2 ad sets at 50 to 100 a day | Compare audience sizes in your account | Meta advises broad targeting and gives no size |
| Creator videos, n/d | Limit creative testing to 2 to 5 creatives per ad set | Compare results with two and five creatives | Meta says fewer ads with diverse assets; no number |

### 4.2 AI-assistant answers `[A]`

These come from Meta's AI business assistant, undated and with no cited page, so they are not Meta documentation.

| Who and when | Claim | How to test it | Relation to Meta's statements |
|---|---|---|---|
| Meta AI business assistant, n/d | Wait at least 3 to 7 days after launch or a major edit; do not judge on day 1 or 2; do not pause and restart | Test 3-day and 7-day windows on past data | The 7-day end matches 2.5; no Meta page gives 3 days |
| Meta AI business assistant, n/d | For under-delivery with a cost cap: raise the cap 20% to 30% or compare with the 7 to 14 day cost per result | Raise by one step and compare spend and cost | Meta says the amount may need to rise; the percentages are unverified |
| Meta AI business assistant, n/d | Peak season: prepare 3 to 4 weeks ahead, avoid major edits 3 to 7 days before and during peak, raise budgets in 20% to 30% steps | Compare with the table in 2.9 | Shorter lead than Meta's October test and the agencies' playbooks |

## 5. What is not known

These items would be steps in a playbook if the facts existed. They cannot be turned into procedures because no Meta page or controlled test provides them. Wherever a step in section 2 needs one of them, the step says so and uses a window or step from the practitioner range.

- **A waiting time before judging.** Meta gives only about 50 results in the week after the last significant edit. Our seven-day window is an inference; practitioners run 3 to 14 days.
- **A scaling step, its spacing, and a stop rule.** Meta's examples (USD 100 to 101, 100 to 1,000) mark no boundary, and no test settles vertical against horizontal scaling.
- **Frequency ceilings, CPM or CTR alarm levels, and a gap tolerance between Ads Manager and store orders.** Meta publishes none; every figure is a practitioner's.
- **The number of ads, ad sets and the audience size.** Meta gives the limit (50 ads per ad set), a direction and a formula for ad sets; the rest is opinion.
- A Meta page says to avoid frequent budget changes because they can cause an ad set to re-enter the learning phase [M] ([source](https://www.facebook.com/business/help/112167992830700)); whether scheduled budget changes, pausing an ad set for under seven days, or duplicating an ad set restarts learning, and whether earlier data is discarded when an ad set re-enters learning, is still not known.
- **When to launch or freeze before a seasonal peak.** Meta's pages carry no date; the Holiday Playbook was not read.
- **How much a bad learning week costs.** Meta says cost is "usually higher"; no size is published, and the 28% figure for ad sets under 50 conversions has no published method.
- **Whether a new ad set is pre-filled with the default attribution setting, and whether that default differs by objective.** The documented default is in 2.2, step 10; the creation flow was not observed for this knowledge base, so check it in your own account.
- **How the creative testing feature chooses a winner,** and its length and budget.
- **Qualified-leads goal details.** Meta's pages disagree on lead sources, on whether website forms qualify, and on the learning period (2 to 4 weeks or 1 to 2 months); lead value optimisation is listed but not documented.
- **An appeal window for a disabled account.** Practitioners give 30 or 180 days; Meta gives none.
- **A method to tell tracking loss from a real decline,** other than reconciliation with an outside record.

## 6. Check yourself

1. **A shop has USD 1,400 a week to spend and an expected cost per purchase of USD 35. How many ad sets should it run, and why?** Weekly budget ÷ (cost per result × 50) = 1,400 ÷ 1,750 = 0.8, so one ad set, and even one falls short of 50 purchases (1,400 ÷ 35 = 40, which is 20% below 50). The options are a higher budget, a more frequent optimisation event, or accepting "Learning limited".
2. **On day 3 the cost per purchase is three times the target. Why is that not a verdict, and what is the one thing to check?** Early days are small and incomplete because purchases are dated on the day they happen and learning costs are higher; the check is measurement (a test order, event health), since a cost several times normal is often a tracking fault.
3. **Why does the plan add no cost per result goal at day 14 in the worked shop?** Meta's start value (10% to 20% above the average) lies above break-even, so it would not protect profit, and adding it is a significant edit that restarts learning.
4. **A budget step raised spend by USD 210 and purchases by 4. What is the marginal cost and what does it mean?** 210 ÷ 4 = USD 52.50, above the USD 36 break-even; the average may still look fine, but the step lost money at the margin. One week of 4 extra purchases is within noise, so hold and compare two weeks.
5. **Which edits restart learning, and which step order avoids repeated restarts?** Targeting, creative, optimisation event, a new ad, a pause of seven days or more, the bid strategy, and large changes to budget or goal amounts; group changes into one edit and log it.
6. **A blog says Meta caps budget increases at 20% every two days. How do you treat it?** As a claim about Meta, not Meta's statement: no Meta page says so; Meta says significance depends on size and gives examples only. Treat 20% as a practitioner option, and test it.
7. **What is the difference between a rule in section 2 marked `[M]` and one marked `[P]`?** `[M]` rests on a Meta page and can be applied; `[P]` is an option taken from a named practitioner, with a spread of views and no controlled test.
8. **In what order do you check a fall in results, and why that order?** Name the change; check measurement; check whether the account and ads can run; decompose into CPM, CTR, conversion rate and order value; look where the biggest ratio points; check structure and volume; check controls; then decide once. The order runs from cheapest and most likely to the steps that change the account.

## 7. Connects to

- [00-foundations](00-foundations.md): the metric definitions and the break-even arithmetic used in 2.1 and 2.11.
- [01-system-model](01-system-model.md): the learning phase, significant edits and the ad-set formula behind 2.2, 2.5 and 2.8.
- [02-signals](02-signals.md): the signal-health checklist that 2.1 and 2.10 draw on.
- [03-campaign-structure](03-campaign-structure.md) and [04-bidding-budget](04-bidding-budget.md): the settings, bid strategies and scaling guidance in 2.2, 2.3, 2.4 and 2.8.
- [05-audiences](05-audiences.md) and [06-creative](06-creative.md): audience controls and the creative tests and fatigue steps in 2.2 and 2.7.
- [07-catalog-commerce](07-catalog-commerce.md), [08-leads-messaging](08-leads-messaging.md) and [09-app](09-app.md): the readiness and launch steps for catalog, lead and app campaigns.
- [10-measurement](10-measurement.md): attribution settings and the experiments used in 2.7 and 2.9.
- [11-diagnostics](11-diagnostics.md): the full diagnostic method behind 2.5, 2.6 and 2.10 and the practitioner tables in section 3.
- [13-policy-privacy](13-policy-privacy.md): the policy and account steps in 2.1 and 2.10.
- [17-project-runbook](17-project-runbook.md): what comes before and around these procedures: decision trees for choosing objective, goal and structure, the project's phases and operating rhythm, incident playbooks, and three simulated six-month projects (the shop of 2.11 continues there).
- [14-glossary](14-glossary.md) and [15-sources-changelog](15-sources-changelog.md): definitions and dated changes.
