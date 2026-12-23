# 17 — Running a full project: decision trees, campaign structure and runbook

Verified on: 2026-12-01 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-18 (runbook freshness: 6 statements brought in line with modules 03, 04, 08, 09 and 10; pointers to the limits, settings, maths and task-index pages)

**Where this sits:** Module [12-playbooks](12-playbooks.md) gives procedures for single moments (launch, the first 14 days, the weekly review, scaling, peak season, rescue). This module answers what comes before and around them: which objective, goal, campaign type and structure to choose for a given business, and how to run a whole project for six months without surprises. It adds no new facts: every rule names its reason, the evidence tier of that reason and the sub-section that explains it.
**Read first:** [00-foundations](00-foundations.md), [01-system-model](01-system-model.md), [02-signals](02-signals.md), [03-campaign-structure](03-campaign-structure.md), [04-bidding-budget](04-bidding-budget.md), [10-measurement](10-measurement.md), [11-diagnostics](11-diagnostics.md) and [12-playbooks](12-playbooks.md), plus the objective module that applies: [07-catalog-commerce](07-catalog-commerce.md) for a shop, [08-leads-messaging](08-leads-messaging.md) for leads, [09-app](09-app.md) for an app. Audiences, creative and policy steps lean on [05-audiences](05-audiences.md), [06-creative](06-creative.md) and [13-policy-privacy](13-policy-privacy.md).
**After this you can:**
- Choose the objective, the conversion location and the optimisation event for a business from its own sums, and test before spending whether the budget can feed that event.
- Walk a decision tree for Sales, Leads or App promotion node by node, and arrive at a campaign structure that fits the budget tier, with the reason for every setting.
- Decide when messaging or calls are the right conversion, and what they let the system learn.
- Run Sales, Leads and App campaigns side by side without overlap, with one naming scheme, one change log and a budget split by marginal return.
- Tell, for every branch of every tree, which part rests on Meta's pages, which on a named practitioner and which on our own reasoning, and know the evidence that would change the branch.

How to read the numbers. Three example businesses run through the whole module. Every figure about them is invented to show the method; none is a forecast or a benchmark, and each is tagged `[I]` with its arithmetic shown. Meta's own figures (the learning threshold, the ad-set formula, the daily-budget rule, the start values for cost goals) are tagged `[M]`. A rule that rests only on a practitioner is marked `[P]` and is an option; one that rests only on a creator or a social post is marked `[S]`.

## 1. The idea in plain words

Three owners sit down on the same Monday to decide what to run on Facebook and Instagram.

The first owns a web shop that sells home goods. She has four hundred products, a checkout that already tells Meta when someone buys, and enough money each month to buy a few hundred sales if things go well. Her question is mostly about shape: one campaign or several, a catalog or not, and what to do about customers who would have bought anyway.

The second runs a home-cleaning company. Nobody buys a cleaning contract from an ad. They fill in a form, a salesperson phones them, and only some of them sign. His budget is smaller, and his risk is different: the ads could produce a lot of cheap forms from people who never answer the phone. His question is where the lead should be captured and how to tell Meta which leads turned out to be worth having.

The third owns a fitness app. A person must see the ad, install the app, start a free week and then decide to pay. On iPhones, Apple's privacy rules slow down and blur what Meta can see. Her question is how deep to ask the system to look (installs, free trials or paying customers), and whether iPhone and Android should be handled apart.

All three have been told hundreds of things, and the answer to each question turns out to depend on a short list of facts: how much one result is worth to the business, how many results the budget can buy in a week, which events the business can really send, and what the person does between the ad and the result. This module turns those facts into questions, put in order. Answer the first, and it points to the second, until the path ends in a setting and the reason for it.

The module also looks past the launch. A project lasts months: tracking gets built, ads get tired, a site update breaks an event, a peak season arrives. The decision trees here cover the choices made at the start; the rest of the module (the second half) covers how to keep the project calm after that. The first half ends with a question every business that runs more than one kind of campaign must answer: how to run them side by side without confusing the system, or themselves.

### Key terms used in this module

Every term below is defined in the module named beside it; this module defines none of its own and uses each as defined there.

- [**Objective**](14-glossary.md#objective), [**conversion location**](14-glossary.md#conversion-location), [**performance goal**](14-glossary.md#performance-goal), [**dataset**](14-glossary.md#dataset): [03-campaign-structure, 2.1 and 2.2](03-campaign-structure.md) and [02-signals, 2.5](02-signals.md).
- [**Learning phase**](14-glossary.md#learning-phase), [**learning limited**](14-glossary.md#learning-limited), [**significant edit**](14-glossary.md#significant-edit): [01-system-model, 2.7](01-system-model.md).
- [**Results**](14-glossary.md#result), [**cost per result**](14-glossary.md#cost-per-result), [**ROAS**](14-glossary.md#roas), [**frequency**](14-glossary.md#frequency), [**CPM**](14-glossary.md#cpm): [00-foundations, 2.7](00-foundations.md).
- [**Break-even CPA**](14-glossary.md#break-even-cpa), [**break-even ROAS**](14-glossary.md#break-even-roas), [**target CPA**](14-glossary.md#target-cost-per-acquisition), [**average order value**](14-glossary.md#average-order-value): [00-foundations, 2.8](00-foundations.md).
- [**Event Match Quality**](14-glossary.md#event-match-quality), [**event coverage**](14-glossary.md#event-coverage), [**deduplication**](14-glossary.md#deduplication), [**Conversions API**](14-glossary.md#conversions-api): [02-signals, 2.10 and 2.11](02-signals.md).
- [**Advantage+ campaign**](14-glossary.md#advantage-campaign), [**campaign budget**](14-glossary.md#campaign-budget), [**ad set budget**](14-glossary.md#ad-set-budget), [**audience segments**](14-glossary.md#audience-segments): [03-campaign-structure, 2.4, 2.5 and 2.7](03-campaign-structure.md).
- [**Advantage+ audience**](14-glossary.md#advantage-audience), [**custom audience**](14-glossary.md#custom-audience), [**lookalike audience**](14-glossary.md#lookalike-audience): [05-audiences, 2.2 to 2.5](05-audiences.md).
- [**Highest volume**](14-glossary.md#highest-volume), [**cost per result goal**](14-glossary.md#cost-per-result-goal), [**ROAS goal**](14-glossary.md#roas-goal), [**bid cap**](14-glossary.md#bid-cap), [**value optimisation**](14-glossary.md#value-optimisation): [04-bidding-budget, 2.2 and 2.3](04-bidding-budget.md).
- [**Attribution setting**](14-glossary.md#attribution-setting), [**Conversion Lift**](14-glossary.md#conversion-lift), [**A/B test**](14-glossary.md#a-b-test): [10-measurement, 2.2 and 2.7](10-measurement.md).
- [**Catalog**](14-glossary.md#catalog), [**catalog match rate**](14-glossary.md#match-rate): [07-catalog-commerce, 2.4](07-catalog-commerce.md).
- [**Instant form**](14-glossary.md#instant-form), [**conversion leads optimisation**](14-glossary.md#conversion-leads), [**lead ID**](14-glossary.md#lead-id), [**qualified lead**](14-glossary.md#qualified-lead): [08-leads-messaging, 2.3 to 2.6](08-leads-messaging.md).
- [**SKAdNetwork**](14-glossary.md#skadnetwork), [**Aggregated Event Measurement**](14-glossary.md#aggregated-event-measurement), [**mobile measurement partner**](14-glossary.md#mobile-measurement-partner), [**app event optimisation**](14-glossary.md#app-event-optimisation): [09-app, 2.4 to 2.8](09-app.md).
- [**Special ad category**](14-glossary.md#special-ad-category): [13-policy-privacy, 2.2](13-policy-privacy.md).
- [**Decomposition**](14-glossary.md#decomposition), [**evaluation window**](14-glossary.md#evaluation-window), [**scaling**](14-glossary.md#scaling): [11-diagnostics, section 1](11-diagnostics.md).

## 2. Mechanics

**How to read a tree.** Each tree in this module is a list of numbered nodes. A node is a question about the business or the account. Each possible answer sends you either to a later node or to a setting, and every answer carries the reason for the branch, the evidence tag of that reason and a link to the sub-section that explains it, in the form (why: [04-bidding-budget, 2.2.6](04-bidding-budget.md)). Where Meta's pages are silent the node says so, and the branch is either an option from a named practitioner (`[P]` or `[S]`) or our own choice (`[I]`, with the reasoning shown). Nodes that need a number from the business use the three example businesses, whose sums are repeated here so that every number can be checked.

| | Shop (Sales) | Cleaning company (Leads) | Fitness app (App promotion) |
|---|---|---|---|
| What is sold | Home goods, 400 products | Recurring home-cleaning contracts | Subscription, 7-day free trial |
| Value of one unit | Average order value USD 80, gross margin 45%, so gross profit per purchase 80 × 0.45 = USD 36 | First-year contract USD 1,800, margin 40%, so gross profit USD 720 | First-year net revenue per paying user USD 60 |
| Funnel rates | none needed | 50% of leads qualify; 20% of qualified sign | Trial to paid 35% |
| Value of the event we optimise | Purchase: USD 36 (break-even cost per purchase) | Lead: 0.5 × 0.2 × 720 = USD 72 (break-even cost per lead) | Trial: 0.35 × 60 = USD 21 (break-even cost per trial) |
| Target cost per event | USD 30 per purchase | USD 30 per lead | USD 12 per trial |
| Budget | USD 9,000 a month = USD 300 a day = USD 2,100 a week | USD 4,500 a month = USD 150 a day = USD 1,050 a week | USD 15,000 a month = USD 500 a day = USD 3,500 a week |

(Monthly budgets are divided by 30 days; weekly = daily × 7. All figures `[I]`.) For the limits and defaults a step relies on, `reference/limits.md` and `reference/settings.md` hold the full lists; the arithmetic behind the volume test, bids, attribution and lift tests is in `maths/README.md`. Every tree ends with **"Revisit this tree if…"**: the concrete evidence that would change a branch, so that the tree is a record of today's reasons and not a permanent rule.

### 2.1 Tree 0: which objective, which optimisation event

**Use it when** a project starts, and again whenever the business changes what it sells or Meta changes the options. This tree decides three things in order: the objective (and the conversion location inside it), the event the system will optimise for, and whether the budget can feed that event.

**Node 0.1. What outcome pays the business, and where does the person complete it?**

| The outcome that pays | Where the person completes it | Objective | Conversion location | Typical optimisation event | Example |
|---|---|---|---|---|---|
| A purchase | Website (checkout) | Sales | Website | Purchase (number or value of conversions) | Shop |
| A purchase | App | Sales | App | Purchase as an app event | An app with in-app shop |
| A purchase | Website and in the app | Sales | Website and app | Number of conversions | A brand with both |
| A purchase | A platform you do not own (a mini app inside a super-app, a marketplace shop, a chat) | Sales, if the account can use it; Meta documents no conversion location for it | Not documented; options in [02-signals, 2.18](02-signals.md) | An event at the last step you own, or a server Purchase sent from the platform's data (test in the account) | A seller whose checkout is inside a mini app |
| A purchase paid in cash when the parcel arrives (cash on delivery, COD) | Website or chat; payment at the door | Sales | Website or messaging | Purchase counts placed orders, not kept ones; see [10-measurement, 2.13](10-measurement.md) for events nearer a kept order and for judging on net orders | A seller in a cash-on-delivery market |
| A person's contact details, later sold to by staff | Form inside Facebook or Instagram, or on the website | Leads | Instant forms, website, or both | Lead, or qualified lead after the CRM (the business's own customer-records system) sends stages back | Cleaning company |
| A phone call or a chat that starts a sale | Calls; Messenger, Instagram Direct, WhatsApp | Leads or Sales | Calls; messaging apps | Calls of 60 seconds or more; conversations; leads or purchases through messaging | See 2.5 |
| A new user who may pay | App store, then the app | App promotion | App | Install, app event (for example start trial), or value | Fitness app |
| People who already have the app, brought back | The app | Sales, Leads, Traffic or Engagement | App | An app event | Fitness app, later |
| Awareness, reach, plain visits | | Awareness, Traffic or Engagement | | | Outside this module |

*Why.* Meta names six objectives. The objective is a menu that decides which conversion locations and goals appear; the performance goal is what the system actually bids on, so the event you choose decides which people the system favours `[M]` (why: [03-campaign-structure, 2.1 and 2.3](03-campaign-structure.md)). This module covers the three objectives whose delivery is tuned to a conversion (Sales, Leads, App promotion), which we call lower-funnel campaigns; "lower funnel" is our label, not Meta's `[I]` (why: [00-foundations, 2.2](00-foundations.md)). Messaging and calls are conversion locations inside Sales and Leads, not separate objectives, and get their own short tree in 2.5 `[M]` (why: [03-campaign-structure, 2.2](03-campaign-structure.md), [08-leads-messaging, 2.9 and 2.10](08-leads-messaging.md)).

**Node 0.2. Which event, how far down the funnel?** The funnel is the chain of steps between seeing an ad and the outcome that pays. The system finds people likely to do the event you ask for, not the event you want `[I]` (why: [01-system-model, 2.3](01-system-model.md), [03-campaign-structure, 2.3](03-campaign-structure.md)). So the rule is:

> Choose the deepest event that (a) the business can send reliably, (b) arrives soon enough to fall inside the attribution setting, and (c) passes the volume test in node 0.3.

*Why.* A deeper event is closer to the money, so the system aims at better people; a shallower event is more frequent, so the system gets enough examples to learn. The volume test is where the two pull against each other `[I]`. The ladders for the three businesses:

| Business | Deepest event | Middle | Shallowest | Notes |
|---|---|---|---|---|
| Shop | Purchase with value | Initiate checkout | Add to cart, view content | Purchase carries `value` and `currency`; checked in 12, 2.1 step 4 |
| Cleaning company | Contract signed (CRM stage) | Qualified lead (CRM stage) | Lead (form submitted) | Stages need the lead ID sent back by the CRM `[M]` (why: [08-leads-messaging, 2.5](08-leads-messaging.md)) |
| Fitness app | Purchase (paid subscription) with value | Start trial | Install | Start trial is an event inside the app; installs need only the SDK (the software kit inside the app that reports its events) `[M]` (why: [09-app, 2.4](09-app.md)) |

**Node 0.3. The volume test.** An ad set usually leaves the learning phase after about 50 results in the week after its last significant edit `[M]` (why: [01-system-model, 2.7](01-system-model.md)). Meta's formula for how many ad sets a budget can feed is weekly budget ÷ (cost per result × 50) `[M]` (why: [04-bidding-budget, 2.6.5](04-bidding-budget.md)); the learning thresholds for Shops (17 and 5 purchases) and the other figures are in [reference/limits](reference/limits.md), and the statistics behind the 50 are in [maths/learning-phase-stats](maths/learning-phase-stats.md). For one ad set:

- Results per week = weekly budget ÷ cost per event.
- The test passes when that figure is at least 50.
- The daily budget one ad set needs is 50 × cost per event ÷ 7, which is about 7.1 × the cost per event (7.14 to two decimals) `[I]`.

*Worked, all three businesses `[I]`.*

| Business and event | Cost per event | Weekly budget | Events a week | Passes (≥ 50)? | Daily budget for one ad set (50 × cost ÷ 7) | Ad sets the budget can feed |
|---|---|---|---|---|---|---|
| Shop, purchase | 30 (target) | 2,100 | 2,100 ÷ 30 = 70 | Yes | 50 × 30 ÷ 7 = 214.29 | 2,100 ÷ (30 × 50) = 1.4, so 1 |
| Shop, purchase | 47 (a poor learning week, from 12, 2.11) | 2,100 | 2,100 ÷ 47 = 44.7 | No | 335.71 | 0.89, so none |
| Cleaning, lead | 30 (target) | 1,050 | 1,050 ÷ 30 = 35 | **No** (70% of 50) | 214.29 | 1,050 ÷ 1,500 = 0.7, so none |
| Cleaning, qualified lead | 30 ÷ 0.5 = 60 | 1,050 | 1,050 ÷ 60 = 17.5 | No | 428.57 | 0.35 |
| Cleaning, signed contract | 30 ÷ (0.5 × 0.2) = 300 | 1,050 | 1,050 ÷ 300 = 3.5 | No (far below) | 2,142.86 | 0.07 |
| App, start trial | 12 | 3,500 | 3,500 ÷ 12 = 291.7 | Yes | 85.71 | 3,500 ÷ 600 = 5.83, so 5 |
| App, paid subscription | 12 ÷ 0.35 = 34.29 | 3,500 | 3,500 ÷ 34.29 = 102.1 | Yes | 244.90 | 3,500 ÷ 1,714.29 = 2.04, so 2 |

Two readings. First, the number of ad sets is a ceiling, not a target: the formula says how many ad sets could each reach 50 results, and Meta's direction is to run fewer `[M]` `[I]` (why: [03-campaign-structure, 2.6](03-campaign-structure.md)). Second, the paid-subscription event for the app passes the volume test on paper, but it happens at least a week after the ad (the free trial lasts 7 days), which on iPhone runs into Apple's reporting windows; node A2 in 2.4 uses that fact `[I]`.

**Node 0.4. If the test fails: the options, in the order to consider them.** Each has a cost; none is free. The running example is the cleaning company (35 leads a week against 50).

| # | Option | What it does | Trade-off | Arithmetic for the cleaning company `[I]` |
|---|---|---|---|---|
| 1 | Raise the budget until the event passes | Buys the missing results | Spends more before the economics are proven; the extra results may cost more than the average | 50 × 30 = 1,500 a week = 214.29 a day = about USD 6,429 a month, which is +64.29 a day (+43%) over 150. Each lead is worth USD 72 against a USD 30 cost, so the extra money pays if the extra leads cost under USD 72 |
| 2 | Run fewer ad sets | Puts all results in one place | Only helps when there is more than one ad set; loses the split | Already one ad set; nothing to merge |
| 3 | Lower the effort the event asks of the person (or choose a more frequent event earlier in the funnel, within the same objective) | More results per dollar | Meta suggests a more frequent event `[M]`; practitioners and creators report lower quality `[P]` `[S]`; the mechanism is that the system finds people for the event named `[I]`. For a lead event the "earlier event" is a lighter form, not a different event (see below) | Cost per lead must fall to 1,050 ÷ 50 = USD 21 (−30%) to reach 50 a week |
| 4 | Accept "Learning limited" knowingly | Delivery continues, less optimised | Meta says the status is not a penalty but delivery is less stable and cost usually higher `[M]`; Meta's figure of about 28% more cost per purchase below 50 conversions a week has no published method `[M, 2026-10-21]` | If cost per lead rose 28% to 30 × 1.28 = 38.40 (assuming the purchase figure holds for leads, which Meta does not say), profit per week = 35 × (72 − 38.40) = USD 1,176, still positive |

*Why these options, in this order.* They are the changes Meta's own pages list for an ad set that cannot reach enough results: more budget, fewer ad sets, or a more frequent event `[M]` (why: [03-campaign-structure, 2.3](03-campaign-structure.md), [04-bidding-budget, 2.2.7](04-bidding-budget.md), [12-playbooks, 2.5](12-playbooks.md)); the order is by what the decision costs and how reversible it is `[I]`. Option 4 is a decision, not a failure: the arithmetic shows whether the business can afford it.

*Option 3 for a lead business, worked `[I]`.* A lighter form (the "more volume" form type, fewer questions) produces more submissions per click but admits less serious people; Meta publishes no effect size for any form tool (why: [08-leads-messaging, 2.3 and 2.6](08-leads-messaging.md)). The test is what would have to be true. Suppose the lighter form brings cost per lead to USD 21 and 50 leads a week. Value per lead is q × 0.2 × 720 = 144q, where q is the share of leads that qualify. Break-even needs 144q ≥ 21, so q ≥ 14.6%. To earn the same weekly contribution as before (35 × (72 − 30) = USD 1,470) it needs 50 × (144q − 21) = 1,470, so 144q = 50.40 and q = 35%. So the lighter form is worth it only if the qualify rate stays at or above 35% (from 50%); below that, the extra volume does not replace the lost quality. The learning benefit is then the tie-breaker.

*The three businesses at node 0.3.*
- **Shop:** passes at target cost (70 a week) and at the break-even cost (2,100 ÷ 36 = 58.3), fails only in a poor learning week. Decision: Sales, website, purchases; one ad set (the shape is in 2.2).
- **Cleaning company:** fails at the first event. Decision `[I]`: Leads, optimise for the lead (not for qualified or signed, which fail by a larger margin), accept "Learning limited" for the first weeks (option 4, still profitable on the arithmetic above), and plan option 1 (about USD 214 a day) once the first month shows the cost per lead and the qualify rate. A second constraint comes from the CRM goal itself: 35 leads a week is 35 × 30 ÷ 7 = 150 leads a month, below the "about 200 leads a month" Meta's pages give for the qualified-leads goal `[M]` (why: [08-leads-messaging, 2.5](08-leads-messaging.md)); 200 leads a month at USD 30 needs USD 6,000 a month, or USD 200 a day.
- **Fitness app:** passes at trials (291.7 a week). Decision `[I]`: App promotion with the trial as the app event, once the event is verified in the SDK or measurement partner; installs first only if the event is not yet flowing or the iPhone delays hide it (node A2).

**Node 0.5. Gate before building.** Before the tree for the chosen objective, run [12, 2.1](12-playbooks.md) (signal, account, feed readiness). The trees below assume it has passed. *Why:* a tree decides settings; it cannot repair an event that does not arrive `[I]` (why: [02-signals, 2.17](02-signals.md)).

**Revisit this tree if:**
- Meta publishes a different learning threshold, or documents a threshold specific to an objective (Meta's pages today give one general figure of about 50 in 7 days, and separate figures for Shops ads: 17 website purchases and 5 Meta purchases in 7 days `[M]`).
- A Conversion Lift test or a holdout shows the campaign's results are mostly not incremental, which would change which event is worth optimising for.
- Event volume per ad set falls below 50 a week for four weeks running, or the cost per event moves by more than 25% from the planning figure (our trigger, not Meta's) `[I]`.
- Meta changes the list of objectives, conversion locations or performance goals (the current lists are in [03, 2.1 to 2.3](03-campaign-structure.md)).
- The business changes its margin, price or funnel rates: the break-even costs in the table above move, and so does the deepest event worth chasing.

Sources: F1–F17; F18–F36; F37–F44; F45–F63; T01 official (learning threshold); T11 (budget arithmetic); F64–F67 (platform-you-do-not-own and cash-on-delivery rows).

### 2.2 Tree S: Sales

**Use it when** the outcome that pays is a purchase (or another sales-type event) on a website, in an app, in a shop or through a catalog. The running example is the shop: USD 9,000 a month, USD 300 a day, target USD 30 per purchase, break-even USD 36. Take the nodes in order; each one uses the answer to the one before.

**Node S1. Is the signal ready?** Follow [12, 2.1](12-playbooks.md) in full before building. The four facts the tree depends on:

| Check | Pass condition | Why (tag, link) |
|---|---|---|
| The purchase event arrives with `value` and `currency` | Seen in Events Manager with a test order | The system learns only from events it receives; value optimisation needs value `[M]` (why: [02-signals, 2.3](02-signals.md), [04-bidding-budget, 2.3](04-bidding-budget.md)) |
| Browser and server copies carry the same event name and the same event ID | One sale counts once if both arrive within 48 hours | Deduplication rule `[M]` (why: [02-signals, 2.10](02-signals.md)) |
| Event coverage | At least 75%, Meta's target (Conversions API events as a share of Pixel browser events for the same event; the Pixel is Meta's website tracking code) | Meta's health measure `[M]` (why: [02-signals, 2.11](02-signals.md)) |
| Event Match Quality | 6.0 or higher, as recommended on Meta's developer pages; the Help Centre page gives no target | Meta's pages differ on the target `[M]` (why: [02-signals, 2.11](02-signals.md)) |

The shop's platform sends the Pixel and the Conversions API through a partner integration, one of Meta's four documented ways to set it up (one-click set-up, partner integration, Gateway, direct integration) `[M]` (why: [02-signals, 2.6](02-signals.md)). Two more checks belong here: no `test_event_code` left in production traffic (test events are real events), and a baseline of Meta purchases against store orders before anything changes `[M]` `[I]` (why: [12-playbooks, 2.1](12-playbooks.md)). The setting "Measure conversions on customer devices" is on by default and not active in the EU and UK; it does not change attribution windows or models `[M]` (why: [02-signals, 2.13](02-signals.md)).

**Node S2. Which conversion location?**

| If the purchase happens… | Choose | Why (tag, link) |
|---|---|---|
| On your website | Website | The system can only learn from outcomes it can observe; a website purchase reaches Meta through the Pixel and the Conversions API `[I]` (why: [03-campaign-structure, 2.2](03-campaign-structure.md)) |
| In your app | App | Reported by the app SDK or a measurement partner `[M]` (why: [09-app, 2.1](09-app.md)) |
| In either, depending on the person | Website and app | One goal, number of conversions; Meta lists it `[M]` (why: [03-campaign-structure, 2.3](03-campaign-structure.md)) |
| After a chat on Messenger or WhatsApp | Messaging apps | See 2.5; purchases through messaging need Messenger and more than 5 purchase events in 30 days per one Help Centre page `[M]` |
| After a phone call | Calls | See 2.5 |
| In a Meta shop | Not a separate choice any more | Since September 2025 purchases from Shops complete on the seller's own website; the "Website and shop" location is listed in some pages and reported removed by others, and was not observed in the product, so do not plan around it `[M]` (why: [07-catalog-commerce, 2.8](07-catalog-commerce.md)) |

Shop: **Website.**

**Node S3. Catalog or not?** A catalog is the list of products Meta draws ads from; Meta picks the products shown to each person from that person's activity, using events from the Pixel or SDK `[M]` (why: [07-catalog-commerce, 2.1 and 2.6](07-catalog-commerce.md)).

| Question | Answer | Branch |
|---|---|---|
| Many products, and people show product-level intent (view, add to cart)? | Yes (400 products; Pixel and Conversions API send content IDs) | Use a catalog with the sales campaign (ads showing product media, called Advantage+ catalog ads in the developer pages and dynamic ads in older articles) `[M]`. Why: it reduces the number of ads needed to advertise many products to one audience `[M]` (why: [03-campaign-structure, 2.6](03-campaign-structure.md)) |
| Few products, or no way to send content IDs? | Yes | Skip the catalog; use flexible ads with your own media. Meta publishes no minimum catalog size, so the cut-off is ours `[I]` |
| Is the feed ready? Match rate (the share of events whose product ID matches a catalog item over the last 28 days) | 90% or higher: "optimised"; 75% to under 90%: "could be improved"; under 75%: "very low" `[M]` | Fix the feed before launching a catalog campaign if under 75%; Meta states no level at which delivery stops, so this is a quality rule, not a gate (why: [07-catalog-commerce, 2.4](07-catalog-commerce.md)). The Help Centre treats `content_type` as optional on one page; treat it as required in practice (`product` or `product_group`), because a mismatch breaks matching `[M]` |
| Is a Pixel (or SDK) connected to the catalog? | Required for catalog ads and for match-rate reporting | Connect it first `[M]` (why: [07-catalog-commerce, 2.4](07-catalog-commerce.md)) |
| Is it one catalog? | Meta prefers a single catalog holding all products `[M]` | One catalog; separate catalogs only for different catalog types (why: [07-catalog-commerce, 2.2](07-catalog-commerce.md)) |

Where the feed or the product set is the weak point, the catalog is not "on or off": a campaign can use product media for some ads and the shop's own media for others (checked in the live account, as the combinations were not observed) `[I]`.

**Node S4. Performance goal: number of conversions or value?**

| Condition | Choose | Why (tag, link) |
|---|---|---|
| Purchase values are about the same, or `value` is missing or inconsistent | Maximise number of conversions | Value optimisation adds nothing when every order is worth about the same, and wrong values steer it wrongly `[I]` (why: [04-bidding-budget, 2.3](04-bidding-budget.md)) |
| Values differ a lot, `value` and `currency` are sent, one currency, and the volume requirement is met: at least 100 conversion events with at least 5 distinct values in the past 14 days (Meta's recommended figure for website events) | Maximise value of conversions, which makes highest value and the ROAS goal available | Meta says highest value works best when product values differ `[M]`; after the requirement is met it may take a few weeks before the option can be selected `[M]` (why: [04-bidding-budget, 2.3](04-bidding-budget.md)) |

Shop: prices differ across 400 products, and at 70 purchases a week the 14-day count would be 140, above 100 once the shop reaches that volume. Decision `[I]`: start on **number of conversions** (the plan in [12, 2.11](12-playbooks.md) uses highest volume), and test value against volume with an A/B test no earlier than week 8, when the weekly volume and the variety of values are proven. The reasoning: a value goal on an account that has not yet sent 100 events in 14 days may not be selectable at all, and adding it is a significant edit (changing the optimisation event) that restarts learning `[M]` `[I]` (why: [01-system-model, 2.7](01-system-model.md)).

**Node S5. Advantage+ sales campaign, or manual?** A Sales campaign carries the Advantage+ label only when three automations are on together: Advantage+ campaign budget, Advantage+ audience and Advantage+ placements. Turning any one off makes it a manual campaign `[M]` (why: [03-campaign-structure, 2.4](03-campaign-structure.md)). The default is Advantage+; a branch to manual needs a stated reason:

| Reason | What manual (or a partial opt-out) gives | Notes |
|---|---|---|
| The ads fall in a special ad category (financial products and services, employment, housing; social issues, elections or politics) | The category's own targeting rules apply | Not the case for the shop (see node L4 for the check) `[M]` (why: [13-policy-privacy, 2.2](13-policy-privacy.md)) |
| A strict limit on audience that Advantage+ audience only treats as a suggestion (for example a minimum age above 25; with Advantage+ audience the minimum-age control can be set only between 18 and 25) | Original audience options, where the inputs act as limits | `[M]` (why: [05-audiences, 2.2 and 2.3](05-audiences.md)) |
| A strict limit on placements | Placement exclusions turn the Advantage+ label off; if "Allow limited spending to excluded placements" is on, up to 5% of budget may still go there | Exclusions set once at account level (Advertising settings) do not turn the label off `[M]` (why: [03-campaign-structure, 2.4 and 2.8](03-campaign-structure.md)). In 2026 Meta is gradually removing ad-set placement selection for Sales, Leads and App promotion (ad sets default to Advantage+ placements); check whether the account still offers it before planning around exclusions `[M]` (why: [03-campaign-structure, 2.4](03-campaign-structure.md); defaults in `reference/settings.md`, Placements) |
| A structured test that needs separate cells (an A/B test of one variable) | Use Meta's A/B test tool; it does not need a manual campaign by itself | See node S10 |
| You want to compare Advantage+ with manual in your own account | A manual twin of the campaign, run as an A/B test or lift test | The two public data sets point in opposite directions (an incrementality vendor's 640 geo tests: Advantage+ better in 42%, manual in 58%; an attribution vendor's data: rising cost per new customer on Advantage+), and no independent controlled test was found `[P]`; so test it, as a decision of ours `[I]` (why: [03-campaign-structure, 3.3](03-campaign-structure.md)) |

Shop: **Advantage+ sales.** An existing-customer carve-out (node S6) keeps the label as long as Advantage+ audience is on in at least one ad set `[M]`.

**Node S6. Structure by budget tier.** The budget decides how many ad sets can reach 50 results a week; Meta's formula is weekly budget ÷ (cost per result × 50), and Meta's guidance is to consolidate `[M]` (why: [03-campaign-structure, 2.6](03-campaign-structure.md), [04-bidding-budget, 2.6.5](04-bidding-budget.md)). At the shop's target cost of USD 30 per purchase, one ad set needs 50 × 30 ÷ 7 = USD 214.29 a day, two need 428.57 and three need 642.86 `[I]`. The three tiers:

| Tier | Daily budget (at USD 30 a purchase) | Ad sets the budget can feed | What to do |
|---|---|---|---|
| A | Below 214.29 | None (one ad set cannot reach 50) | One campaign, one ad set. Options in order, from node 0.4: raise the budget to 214.29; accept "Learning limited" and keep highest volume; or move to a more frequent event, which Meta suggests and practitioners warn about. The cost goal strategy needs a daily budget of at least 5 × the goal `[M]`, so at USD 150 a day the goal could be at most 150 ÷ 5 = USD 30, which is the target itself and tighter than the market may allow; a cost goal is rarely wise at this tier `[I]`. Do not split by audience, placement or creative |
| B | 214.29 to 642.85 | 1 or 2 | One campaign, one ad set up to about 428; a second ad set only above 428.57 and only if there is a reason (a separate product set, a distinct geography, a structured test). New versus existing customers: use exclusions and segment reporting, not a separate ad set (below) |
| C | 642.86 or more | 3 or more (a ceiling, not a target) | Two campaigns: a core campaign with an existing-customer carve-out and a separate test campaign; ad sets by purpose, not by audience or placement |

These tiers use the target cost; with a planning cost of USD 36 (break-even) the thresholds become 257.14, 514.29 and 771.43 `[I]`. The ad-set count is a ceiling because Meta's own guidance is to combine ad sets that share an objective and creative, and because ad sets from the same advertiser that are eligible for the same person do not bid against each other; the loser delivers less and learns more slowly `[M]` (why: [01-system-model, 2.10](01-system-model.md)).

*How new and existing customers are handled now that the existing-customer budget cap is retired.* The legacy cap (a setting inside the old Advantage+ shopping campaign) was deprecated together with that campaign type's API, whose creation was blocked from API v24.0 (8 October 2025), and campaigns still using it were paused at v26.0 on 29 July 2026 `[M]` (why: [03-campaign-structure, 2.4 and 2.7](03-campaign-structure.md)). What exists now:

| Method | How it works | Use when | Cost |
|---|---|---|---|
| Hard exclusion | A purchaser list (customer-list custom audience) goes into the ad set's exclusions, which are limits, not suggestions; a list match score below 100% means some buyers are not excluded | Tier A and B; the goal is new customers | Needs an up-to-date list; Meta's catalog example excludes people who bought in the last 10 days `[M]` (why: [05-audiences, 2.7](05-audiences.md), [07-catalog-commerce, 2.6](07-catalog-commerce.md)) |
| Meta's two-ad-set recipe | Ad set 1 targets the existing-customer audience as a hard limit with its minimum and maximum daily spend both set to the same amount X; ad set 2 duplicates it and excludes that audience | Tier C; wants roughly a fixed share on existing customers | The minimum is a target, not a guarantee; Meta advises few spend limits; whether setting both limits equal is consistent with Meta's gap rule is unresolved `[M]` (why: [03-campaign-structure, 2.5 and 2.7](03-campaign-structure.md)) |
| Audience segments plus reporting | Define "engaged audience" and "existing customers" from custom audiences in Advertising settings; read results with the Audience segments breakdown | All tiers, as the instrument | Changes nothing in delivery; the breakdown follows the audiences you defined `[M]` (why: [03-campaign-structure, 2.7](03-campaign-structure.md)) |
| Customer lifecycle goal (API) | The ad set goal can be broad, exclude existing customers, or exclude existing and engaged; automatic exclusion of recent purchasers takes 30, 60, 90, 180 or 730 days | A tool or a developer is in the loop | Described for the API; the Ads Manager path was not observed `[M]` |

The size of the carve-out comes from the same arithmetic: a 10% share of a USD 428 budget is USD 43 a day, or 300 a week, which at USD 30 buys 10 purchases and can never leave learning. At USD 1,100 a day, 150 a day (about 14%) buys 35 purchases a week at USD 30, below 50 but acceptable because this ad set is judged by the segment report, not by leaving learning `[I]`.

**Structure A: the shop at USD 300 a day (Tier B, one ad set).** In the names inside the diagrams, CBO means the budget is set on the campaign and ABS means it is set on each ad set; the full naming code is in 2.6, point 7.

```
Ad account: Shop
└─ Campaign  S | WEB | PURCH | CORE | CBO | 2612          USD 300/day
   │   Objective Sales · location Website · goal number of conversions (Purchase)
   │   highest volume · Advantage+ budget, audience, placements all on
   │   catalog connected (match rate checked) · attribution setting recorded on day 1
   └─ Ad set  ALLPROD | ADV+AUD | US | 18+                 gets all 300/day (7 x 300 = 2,100/week)
      │   hard limits: location, minimum age, exclusion list = purchasers (customer list)
      │   everything else is a suggestion
      ├─ Ad 1  flexible ad, concept A
      ├─ Ad 2  flexible ad, concept B
      ├─ Ad 3  flexible ad, concept C
      └─ Ad 4  product media from the catalog (all products)
Expect at USD 30: 2,100 / 30 = 70 purchases a week (one ad set can reach 50)
```

**Structure B: the same shop at USD 1,500 a day (Tier C).**

```
Ad account: Shop
├─ Campaign  S | WEB | PURCH | CORE | CBO | 2612          USD 1,100/day (campaign budget)
│  │   highest volume (cost goal only if node S7 allows it) · Advantage+ on
│  ├─ Ad set  EXISTING | CUSTLIST                           min = max = USD 150/day (about 14%)
│  │     hard limit: purchasers list; the same creative as below
│  └─ Ad set  NEW+ENGAGED | ADV+AUD | excl. purchasers      the rest, about USD 950/day
│        all products + catalog; 4 to 6 proven ads (flexible ads, product media)
└─ Campaign  S | WEB | PURCH | TEST | ABS | 2612          USD 400/day (ad set budget)
   └─ Ad set  NEWCONCEPTS | ADV+AUD | excl. purchasers      one concept batch at a time
         winners move to the core campaign; losers are turned off
Check at USD 30: new and engaged ad set 950 x 7 / 30 = 221.7 purchases; test 400 x 7 / 30 = 93.3; carve-out 150 x 7 / 30 = 35
```

*Why this shape (all `[I]`, built from the sources in the links).* Adding a new ad is a significant edit that puts an ad set back into learning `[M]` (why: [01-system-model, 2.7](01-system-model.md)). The ad set carrying most of the money should therefore not receive new ads weekly; the test campaign takes the new concepts, and a concept moves up only after it has won. The cost of the design is overlap: the test ad set and the core ad set reach the same people, and when two ad sets are eligible for the same person only one enters the auction, so the test delivers less than its budget suggests `[M]` (why: [01-system-model, 2.10](01-system-model.md)). When a clean comparison matters, run the test through Meta's A/B test tool, which splits the audience, rather than as a standing campaign. The alternative, adding new ads to the core ad set in one weekly batch ([12, 2.7](12-playbooks.md) step 7), is simpler and appropriate at Tier B.

**Decision table: "if your situation is X, use structure Y".**

| If | Then | Reason |
|---|---|---|
| Daily budget below 7.1 × cost per purchase | One campaign, one ad set, highest volume; raise budget, or accept "Learning limited" knowingly | 50 results a week are out of reach `[M]` `[I]` (why: [04-bidding-budget, 2.6.5](04-bidding-budget.md)) |
| Budget 7.1 to 14.3 × cost per purchase a day | One ad set; purchasers excluded; one weekly creative batch | One ad set is all the budget can feed |
| Budget at least 14.3 × cost, and a reason for a second ad set (distinct product set, geography, structured test) | Two ad sets in one campaign, each at least 7.1 × cost a day | Each must be able to reach 50 `[I]` |
| Budget at least 21.4 × cost per purchase and repeat purchase is common | Structure B | Carve-out and test each stay above their own thresholds |
| You want a share spent on existing customers but the budget is Tier B | Do not carve out; read the segments report | A small carve-out cannot leave learning `[I]` |
| Catalog match rate under 75% | Fix the feed first; run the campaign with the shop's own media meanwhile | Events that cannot be matched cannot show relevant products `[M]` |
| Strict audience or placement limits are a business must | Manual set-up or account-level controls | Limits turn automation off `[M]` |
| The price spread is wide and 100 events in 14 days with 5 distinct values are reached | Test value optimisation against volume | Meta's eligibility and stated fit `[M]` |

(The multiples 14.3 and 21.4 are 2 × 7.14 and 3 × 7.14; the table in node S6 gives the same thresholds in dollars at USD 30.)

**Node S7. Bid strategy path.** Meta's sequence: start with highest volume for at least two weeks to build cost history, then add a cost per result goal or ROAS goal from that history; change bids no more often than weekly; run a goal-based campaign at least three weeks before scaling; judge on weekly averages `[M]` (why: [04-bidding-budget, 2.2.6 and 2.8](04-bidding-budget.md)). Starting values: a cost goal 10% to 20% above the average cost per result of the last 30 days; a ROAS goal 10% to 20% below the average ROAS; a daily budget of at least 5 × the cost goal `[M]` (why: [04-bidding-budget, 2.2.3 and 2.2.4](04-bidding-budget.md)).

*The check the start value needs, worked for the shop `[I]`.* Meta's rule is relative to history, not to the business's profit. So test the result against break-even before using it:

- Cost goal at +10%: break-even 36 ÷ 1.10 = 32.73, so the 30-day average must be at most 32.73 for the goal to stay at or below break-even; at +20% it must be at most 36 ÷ 1.20 = 30.00.
- The plan in [12, 2.11](12-playbooks.md) ends its 28 days with 8,610 ÷ 246 = USD 35.00 per purchase. Meta's start values would be 38.50 to 42.00, above the USD 36 break-even, so a goal set that way gives no protection.
- ROAS: the same 28 days give 19,680 ÷ 8,610 = 2.29. Ten to twenty per cent below gives 2.06 to 1.83, below the break-even ROAS of 1 ÷ 0.45 = 2.22. Again no protection.

Decision `[I]`: stay on highest volume until the 30-day average has fallen to about USD 32.73 or less; or set the goal at the break-even itself (36, which is 2.9% above the average of 35.00, narrower than Meta's advice) and watch for under-spending, which Meta says is the designed behaviour of a goal that is too tight `[M]` (why: [04-bidding-budget, 2.2.7](04-bidding-budget.md)). This rule, "never set a goal above break-even", is ours, and it conflicts with Meta's start value only when history is close to break-even. The bid-strategy sums are in [maths/bid-strategy-maths](maths/bid-strategy-maths.md); Meta's budget-change and bid-change limits are in [reference/limits](reference/limits.md).

*Bid cap.* Meta recommends the cost per result goal for controlling cost, and offers the bid cap only to someone who can calculate a bid that does not constrain delivery; a bid cap limits the bid in each auction, not the cost per purchase `[M]` (why: [04-bidding-budget, 2.2.5](04-bidding-budget.md)). Use it only in the case Meta's own example describes: the business can name a hard maximum it will pay per predicted purchase and accepts losing auctions above it `[I]`. None of the three example businesses needs one.

**Node S8. Attribution setting.** The attribution setting tells Meta which conversions to count and optimise for, by how long after which kind of interaction `[M]` (why: [10-measurement, 2.2](10-measurement.md)).

- *Options at ad set level (as of November 2026):* click-through 1-day or 7-day; view-through 1-day; engage-through 1-day. A 28-day click window can be shown only in reporting through "Compare attribution settings". The 7-day and 28-day view windows return no data from 12 January 2026 `[M]`.
- *Default:* Meta's Help Centre definition of the Results metric names 7-day click, 1-day view and 1-day engagement; the pre-filled value in the creation flow was not observed `[M]`.
- *The March 2026 redefinition:* click-through attribution now counts only link clicks; likes, shares, saves, comments and other non-link interactions, and video "engaged views", fall under engage-through (announced 3 March 2026) `[M]`. Numbers compared across that date are not like for like. The attribution sums are in [maths/attribution](maths/attribution.md); the defaults are in [reference/settings](reference/settings.md).
- *Decision:* record what the ad set shows on day 1 and keep it for the life of the ad set. If you want to choose rather than accept the default, read the delay between click and purchase in the store's own data first: if almost all buyers purchase within a day, 1-day click counts nearly everything; if many buy later, 7-day click is the setting that fits `[I]`. The reasons not to change it mid-flight: results and purchase value are counted under that setting, so any goal calibrated on the old setting means something else after the change `[M]` (why: [04-bidding-budget, 2.2.4 and 2.5](04-bidding-budget.md), [12-playbooks, 2.2](12-playbooks.md) step 10).

**Node S9. Creative set-up.**

| Item | Rule | Why (tag, link) |
|---|---|---|
| Number of ads | Meta gives no recommended number; the hard limit is 50 per ad set. Our starting range is 3 to 6 concepts per ad set (practitioner views run from 2 to 50) | Fewer ads with diverse assets so each exits learning `[M]` for the direction, `[P]` for the number (why: [06-creative, 2.2](06-creative.md), [12-playbooks, 3.1](12-playbooks.md)) |
| What counts as different | A different concept, not a copy with a new caption; use the format that lets one ad hold several assets (up to ten) | Diversity widens the set of people the system can match `[M]` `[I]` (why: [06-creative, 2.1 and 2.5](06-creative.md)) |
| Formats by placement | Vertical 9:16 for Stories and Reels; 4:5 or 1:1 for feed; roughly 125 characters of primary text, 40 headline, 25 description. Check the live Ads Guide, because Meta's pages give different values | `[M]` (why: [06-creative, 2.3](06-creative.md)) |
| Advantage+ creative | Each enhancement is an opt-in decision, made one by one since API v22.0 (21 January 2025). Preview AI-made creative before publishing; ads that use some generative features can carry an "AI info" label. Check in the live account whether product showcase is on by default for ads with a catalog (API v27.0, 4 November 2026) | Meta lists 30 enhancements, 16 marked as generative AI `[M]` (why: [06-creative, 2.4](06-creative.md)) |
| New ads after launch | A weekly batch, in one edit, outside the first 14 days | Adding an ad is a significant edit `[M]`; the weekly cadence is our choice `[I]` (why: [12-playbooks, 2.7](12-playbooks.md)) |

**Node S10. Measurement plan.** Decide at the start how the project will know it works.

1. *Reconciliation.* Every week, compare Meta's purchases and the store's orders for the same dates, and keep the gap in a running table; Meta sets no acceptable gap, so the aim is a stable gap `[M]` `[I]` (why: [10-measurement, 2.10](10-measurement.md), [12-playbooks, 2.6](12-playbooks.md)).
2. *A/B test* for one variable at a time: at least 7 days (1 to 30 allowed), early results after about 100 events, winner confidence 65% `[M]` (why: [10-measurement, 2.7](10-measurement.md), [06-creative, 2.7](06-creative.md)).
3. *Conversion Lift* (a randomised experiment that withholds ads from a control group). Meta's guide, not a hard rule: at least USD 5,000 of spend and 500 conversions in the period, and Event Match Quality above 5; the confidence level for a lift study is 90% `[M]` (why: [10-measurement, 2.7](10-measurement.md)). *When the shop qualifies `[I]`:* at 70 purchases a week it reaches 500 in 500 ÷ 70 = 7.1 weeks, having spent 500 × 30 = USD 15,000, so from about week 8 of the project.
4. *Blended view.* Read store revenue against total ad spend monthly, and keep the cost per new customer next to Meta's cost per purchase (see [10, 2.11](10-measurement.md)).

**Revisit this tree if:**
- Meta changes what makes a campaign Advantage+ (today: three automations on together) or restores manual placement selection for Sales.
- Meta publishes a threshold or number of ad sets per campaign, or a recommended number of ads per ad set.
- A lift test shows the existing-customer carve-out or the catalog retargeting is mostly capturing buyers who would have bought anyway.
- The catalog match rate stays under 75% for a month.
- The break-even cost moves (price, margin, discounts), which changes the goal ceiling in node S7.
- Meta documents a replacement for the retired existing-customer budget cap, or changes its two-ad-set recipe.

Sources: F68–F91, F1–F7, F92–F115, F8, F116–F119, F9–F12, F120–F153; F18–F20, F154–F164, F28, F29, F165–F171, F30–F32, F172–F178, F33–F36; F179–F185; F186–F208; T10 official (attribution settings, Conversion Lift); F209–F226; T02 official (deduplication, coverage, match quality); T11 (budget arithmetic); practitioner (Advantage+ versus manual).

### 2.3 Tree L: Leads

**Use it when** the result is a person's contact details or a conversation, and the money is made later, inside the business's own funnel. The difference from Tree S is that a "good result" is decided after the form, so the tree includes the loop that tells Meta which leads were good. The running example is the cleaning company: USD 150 a day, target USD 30 per lead, break-even USD 72 per lead (0.5 × 0.2 × 720), a CRM and a customer list available. Do [12, 2.1](12-playbooks.md) first; the lead ID, the dataset and the CRM link are part of readiness here (see [12, 2.3](12-playbooks.md) steps 1 and 6).

**Node L1. Where is the lead captured?** The conversion location decides what the system can see and learn `[I]` (why: [08-leads-messaging, 2.2](08-leads-messaging.md)).

| Location | What the system sees | What it lets the system learn | Costs and cautions |
|---|---|---|---|
| Instant forms (the form inside Facebook or Instagram) | The submission, directly | Who submits; with a CRM, who later reaches a stage | Submissions work only inside the Facebook or Instagram mobile app; the ease also admits less serious people `[M]` (why: [08-leads-messaging, 2.3](08-leads-messaging.md)) |
| Website | Only the events your page sends through the Pixel or Conversions API | Who completes your own form; a Pixel must be installed first | Extra step for the person; usually fewer submissions per click `[I]` (why: [08-leads-messaging, 2.4](08-leads-messaging.md)) |
| Website and instant forms | Both, in one ad set; Meta decides per person which path to show (a practitioner's report; Meta's page lists the location) | Both paths together | Cost per result cannot be split by location `[M]` `[P]`; which goals it supports is not settled across Meta's pages ([03, 2.3](03-campaign-structure.md)) |
| Calls | Calls of at least 60 seconds ("quality calls") | Who stays on the line | Mobile only; needs staff to answer during the hours the ads run `[M]` (why: [08-leads-messaging, 2.10](08-leads-messaging.md)) |
| Messenger, Instagram Direct, WhatsApp | The start of a conversation; deeper outcomes only if the inbox, labels or the Conversions API report them | Who starts a conversation; with signals, who shares details | Each has an eligibility rule for the leads-through-messaging goal (2.5) `[M]` |

*Decision for the cleaning company `[I]`:* **instant forms** as the first location, because the budget is short of volume (35 leads a week against 50) and the in-app form gives the most submissions per click, and because the CRM link is built for instant forms (node L3). Evidence on lead quality by source is one controlled test: in 2024 one practitioner found equal quality (about 29% for instant forms and for website leads) with a lower cost per quality lead for instant forms, in a single account with a free lead magnet `[P]` (why: [08-leads-messaging, 3.1](08-leads-messaging.md)). It is not a rule for cleaning contracts. A website location becomes the next test once volume allows two ad sets, and a call campaign (2.5) is the add-on to try, since the sale is made by phone.

**Node L2. Form type and verification.**

| Form type | What Meta says | Fit |
|---|---|---|
| More volume (the default) | Quick submission on mobile, larger number of leads | Volume is the constraint; use first |
| Higher intent | Adds a review screen where the person confirms the details; Meta says this stops submissions from people only marginally interested; Facebook Feed and Instagram feed, mobile only | When quality matters more than volume, or when staff time is the constraint |
| Rich creative | Brand context, benefits and promotions; an intro section is mandatory; Meta says it can raise quality; Facebook mobile app | When the offer needs explaining |

*Why.* A form is a filter with a price: each extra step removes some submissions, and if the people removed are mostly the uninterested, quality per lead rises while volume falls `[I]` (why: [08-leads-messaging, 2.3 and 2.6](08-leads-messaging.md)). Meta's own advice is fewer questions for more submissions, more multiple-choice questions for more quality leads, prefill, and an A/B test of form length `[M]`.

*Phone verification.* It asks the person to enter a one-off password before submitting; it is a separate feature from the higher-intent form type, and it is greyed out unless a phone number is a required field `[M]`. From Marketing API v27.0 (4 November 2026) the form field `phone_otp_verification_type` takes `NOT_ENABLED`, `OTP_REQUIRED` or `OTP_OPTIONAL` (the optional value only for eligible ad accounts), and the older `is_phone_sms_verify_enabled` still works if the new field is omitted `[M]` (why: [08-leads-messaging, 2.3](08-leads-messaging.md)). Meta does not publish what it does to lead volume or lead quality; its AI assistant says it can reduce volume and raise cost per lead `[A]`.

*Decision for the cleaning company `[I]`:* phone number as a required field (the salesperson phones), the more-volume type, two multiple-choice questions that qualify the lead (type of home and size), an up-to-date privacy policy link, treated as required (`[K]`; Meta's pages say an existing policy can be linked). Test phone verification and the higher-intent type one at a time, never together, and read each on cost per qualified lead. A concurrent A/B test at 35 leads a week needs 100 events a version, which is 200 ÷ 35 = 5.7 weeks, so run the tests in sequence, each for at least 3 weeks, and log the form change (a new form is a new creative, which is a significant edit) `[M]` `[I]`.

**Node L3. Goal path.** Three goals exist for leads; take them in order of the data they need.

| Goal | What it optimises | Requirements as Meta documents them | Where Meta's pages disagree |
|---|---|---|---|
| Maximise number of leads | People most likely to share contact details | Nothing beyond the form | The goal list for combined locations ([03, 2.3](03-campaign-structure.md)) |
| Maximise number of qualified leads (also called conversion leads optimisation) | People likely to reach a later stage in your own funnel | A CRM sending stage events through the Conversions API with the lead ID (15 to 17 digits); at least about 200 leads a month; the optimised stage reached within 28 days of the lead and converting at between 1% and 40% of leads; at least 60% of leads with matching uploaded events; at least two stages sent including the raw lead (three or more recommended); upload at least daily, up to 1,000 events a batch, event time after the lead's creation; do not change the dataset during learning. Since April 2026 a CRM through the Conversions API is required to create new campaigns with this goal, and existing campaigns were affected from August 2026 `[M]` | Lead source (instant forms only, or website forms too); learning period (2 to 4 weeks, or 1 to 2 months); whether the 200-lead minimum was removed (a snippet's report, unverified `[A]`) |
| Maximise value of conversions | People likely to become high-value leads, using values you send | Meta's lead-goals page: at least 5 distinct values, at least 100 conversions in the past 14 days, a run of at least 3 weeks aiming for 50 or more a week `[M]` | Listed among the lead goals in Ads Manager, but the general requirements page does not mention leads |

(why: [08-leads-messaging, 2.5 and 2.8](08-leads-messaging.md), [03-campaign-structure, 2.3](03-campaign-structure.md).) *The mechanism:* the auction's estimated action rate predicts the event the ad set is optimised for. With only the lead as the event, the system's examples are "submitted" and "did not submit"; with a stage event, the examples include "submitted and later reached the stage" against "submitted and did not", so it can find what separates them, if there are enough of each `[I]` (why: [08-leads-messaging, 2.5](08-leads-messaging.md)).

*The cleaning company's stages `[I]`.* The CRM records: lead (100% of leads), qualified (50%), signed (0.5 × 0.2 = 10%).

| Stage | Share of leads | Inside Meta's 1% to 40% band? | Weekly count at 35 leads a week | At 50 leads a week |
|---|---|---|---|---|
| Lead | 100% | Not an optimisation stage; it must still be sent | 35 | 50 |
| Qualified | 50% | **No**, above 40% | 17.5 | 25 |
| Signed | 10% | Yes, if signing happens within 28 days of the lead | 3.5 | 5 |

So qualified leads, though the natural choice, cannot be the optimised stage (50% is above 40%). Signed contracts fit the band only if the phone sales process closes within 28 days; at USD 150 a day that is 150 leads a month and about 15 signed contracts a month, a thin base. If the CRM can record an intermediate stage that falls between 1% and 40% of leads (for example a booked home visit, if one exists in the sales process), that is the better stage to optimise, and the three stages sent are lead, intermediate and signed `[I]`. If no stage fits, the honest alternative is the standard lead goal with a strong form and the business's own quality tracking (node L8).

*Decision `[I]`.* Phase 1 (weeks 1 to about 8): maximise number of leads, while the CRM loop is built and verified: store the lead ID with each CRM record, connect the CRM dataset in Events Manager, send the first stage events, wait for the first verification (about one to two days), configure the funnel, and let funnel analysis pass. Phase 2: switch the goal only when every requirement in the table holds. At USD 30 a lead the 200-leads-a-month requirement needs USD 6,000 a month (USD 200 a day), so the switch is conditional on the budget in node 0.4 `[M]` `[I]`.

**Node L4. Special ad category check.** Four categories are declared in Ads Manager: financial products and services, employment, housing, and social issues, elections or politics; a developer page on goal restrictions also names education and online gambling and gaming `[M]` (why: [13-policy-privacy, 2.2](13-policy-privacy.md)). The limits apply to advertisers in or showing ads to the US and its territories, Canada and certain European countries, and remove or restrict, depending on the page: location targeting, age, gender, detailed targeting and exclusions, Advantage+ lookalike, ZIP or postcode, lookalike audiences and saved audiences `[M]`. If the ads fall in a category and it is not declared, the ad may be rejected `[M]`.

*Decision `[I]`.* The pages read name the categories and not every product they cover. A cleaning service is not on the list, so the cleaning company runs without a category. Where the offer is close to a listed one (for example a lead ad for rental accommodation, a job, or a loan), read Meta's current definitions in the live Help Centre and declare when in doubt: the cost of declaring when it was not needed is the loss of the targeting tools above; the cost of not declaring when it was needed is rejection `[I]` `[M]`. The recheck belongs in the quarterly structure review.

**Node L5. Structure by budget and lead volume.** Meta's formula, weekly budget ÷ (cost per lead × 50), applies to the optimised event, here the lead `[M]` (why: [04-bidding-budget, 2.6.5](04-bidding-budget.md)). At USD 30 per lead: one ad set needs USD 214.29 a day, two need 428.57, three need 642.86 `[I]`.

| Tier | Daily budget (at USD 30 a lead) | Ad sets it can feed | Structure |
|---|---|---|---|
| A | Below 214.29 (the cleaning company today: 150, so 35 leads a week) | None | One campaign, one ad set, goal maximise leads, instant form. Options in order (node 0.4): raise the budget to 214.29; lighten the form (the 35% break-even test); accept "Learning limited". Do not add a second ad set |
| B | 214.29 to 642.85 | 1 or 2 | One campaign; one ad set up to about 428; add the qualified-leads goal once the CRM requirements hold. A call campaign (2.5) alongside, on its own lifetime budget |
| C | 642.86 or more | 3 or more | Not within the cleaning company's budget; the structure is as in Tree S, with ad sets by purpose |

The arithmetic for the cleaning company at USD 150 a day is in node 0.3: 35 leads a week, 70% of 50. At USD 214.29 a day, 50 a week and about 214 leads a month, which also clears the 200-a-month guide for the qualified-leads goal `[I]`.

**Structure A: the cleaning company at USD 150 a day (Tier A).**

```
Ad account: Cleaning company
└─ Campaign  L | IF | LEAD | CORE | CBO | 2612               USD 150/day
   │   Objective Leads · location Instant forms · goal Maximise number of leads
   │   highest volume · Advantage+ budget, audience, placements on
   │   no special ad category
   └─ Ad set  ALLAREAS | ADV+AUD | service area | 25+          gets all 150/day (1,050/week)
      │   hard limits: service-area location, minimum age; exclusion = current customers (CRM list)
      ├─ Ad 1  concept A + form "Quote" (phone required; 2 qualifying questions)
      ├─ Ad 2  concept B + the same form
      └─ Ad 3  concept C + the same form
CRM: lead ID stored with each lead; stage events sent daily once the CRM loop is live
Expect at USD 30: 1,050 / 30 = 35 leads a week (Learning limited, accepted knowingly)
```

**Structure B: the same company at USD 450 a day (Tier B, with the goal switched).**

```
Ad account: Cleaning company
├─ Campaign  L | IF | QLEAD | CORE | CBO | 2612             USD 350/day (2,450/week)
│  └─ Ad set  ALLAREAS | ADV+AUD | service area              goal Maximise number of qualified leads
│        CRM stage events flowing, lead ID stored, funnel configured, dataset never changed
│        3 to 5 ads, one form per ad
└─ Campaign  L | CALL | CALLS | TEST | LIFE | 2612          USD 100/day as a lifetime budget (700/week)
   └─ Ad set  STAFFED-HOURS | ADV+AUD | mobile                  call ads only in staffed hours
Check at USD 30: core 2,450 / 30 = 81.7 leads a week (above 50; capacity 2,450 / 1,500 = 1.6, so one ad set)
```

*Why a lifetime budget for the call test:* ad scheduling (running only in chosen hours) works only with lifetime budgets, and a call ad is worth little when nobody answers `[M]` (why: [04-bidding-budget, 2.7](04-bidding-budget.md), [08-leads-messaging, 2.10](08-leads-messaging.md)).

**Decision table: "if your situation is X, use structure Y".**

| If | Then | Reason |
|---|---|---|
| Leads a week at target cost below 50 | Structure A; options from node 0.4 in order | The learning threshold `[M]` |
| 50 or more leads a week, CRM loop working, 200 or more leads a month, a stage between 1% and 40% reached within 28 days | Switch to qualified leads (structure B) | Meta's documented requirements `[M]` |
| The only stage that fits is signed contracts and it closes after 28 days | Stay on maximise leads; track quality yourself (L8) | The stage would fall outside Meta's window `[M]` |
| Sales are made by phone and staff are on hand only part of the day | Add a call campaign on a lifetime budget with ad scheduling | Calls are optimised for 60 seconds or more; ads outside staffed hours waste spend `[M]` |
| Quality is the problem, not volume | Higher-intent form or phone verification, one at a time; read on cost per qualified lead | Friction filters volume against intent `[I]` |
| The offer is in or close to a special ad category | Declare it and plan without age, gender or postcode targeting | The category's rules `[M]` |
| The business has no CRM or cannot send stage events | Standard lead goal; weekly quality sheet kept by hand | The qualified goal needs the CRM `[M]` |

**Node L6. Bid strategy.** The same sequence as Sales: highest volume for at least two weeks, a cost per result goal later from history (10% to 20% above the 30-day average), and a daily budget of at least 5 × the goal; Meta says cost and ROAS goals work best with 50 to 100 or more conversions a week per ad set `[M]` (why: [04-bidding-budget, 2.2.3 and 2.2.6](04-bidding-budget.md)). *The cleaning company `[I]`:* with a 30-day average near USD 30 the start value would be 33 to 36, and 5 × that is 165 to 180 a day, above today's USD 150, and the volume (35 a week) is below the 50 to 100 Meta wants; so stay on highest volume. The goal ceiling is the break-even cost per lead, USD 72: any goal below it protects profit, so the start value is no problem here, unlike for the shop. Bid cap: not used (see node S7).

**Node L7. Sales cycle against the attribution window, and offline events.** The attribution setting counts conversions that happen within its window after an interaction; for the lead itself (the form submission) the delay between click and form is short, so the default setting fits and should be left alone (node S8) `[M]` `[I]`. The weeks between lead and contract are not handled by the attribution window at all: they are handled by CRM events sent back with the lead ID, and the rule that matters is Meta's 28 days between the lead and the optimised stage `[M]` (why: [08-leads-messaging, 2.5](08-leads-messaging.md)). Three timing rules for what the CRM sends: upload at least once a day, ideally in real time; events must be stamped after the lead's creation time; a backfill reaches back up to 7 days `[M]`. For events that happen outside the CRM (for example a signed paper contract), the route is the Conversions API to a dataset; the standalone Offline Conversions API was announced for discontinuation in May 2025, so nothing new should be built on it `[M]` (why: [02-signals, 2.14](02-signals.md)). *Our check `[I]`:* open the CRM, take 20 signed contracts and list the days from lead to signature; if most fall beyond 28 days, no later stage can be optimised and the plan is the standard goal with a quality sheet.

**Node L8. The lead-quality loop.** Meta has no single measure of lead quality; the "Qualified leads" metric in Ads Manager is an estimate built from your own CRM events `[M]` (why: [08-leads-messaging, 2.6](08-leads-messaging.md)). So the loop is the business's own:

| What | Why | How often |
|---|---|---|
| Send lead, qualified and signed (and any stage in between) with the lead ID | At least two stages including the raw lead are required, three or more recommended `[M]` | Daily upload |
| Check match coverage (at least 60% of leads with matching events) and the Diagnostics tab | Missing events starve the goal `[M]` | Weekly |
| Compute cost per qualified lead = cost per lead ÷ qualify rate, and cost per signed contract = cost per lead ÷ (qualify rate × sign rate) | The only honest yardstick; two ad sets with the same cost per lead can differ in quality `[I]` | Weekly, on leads at least 14 days old |
| Check how quickly the phone follow-up happens | If the stage sent back depends on slow follow-up, the system learns from a weaker, delayed picture; Meta publishes no study of speed against outcome `[I]` (why: [08-leads-messaging, 2.11](08-leads-messaging.md)) | Weekly |

*Worked.* At USD 30 per lead, a 50% qualify rate and a 20% sign rate: cost per qualified lead = 30 ÷ 0.5 = USD 60; cost per signed contract = 30 ÷ (0.5 × 0.2) = USD 300, against USD 720 of gross profit per contract, so the margin is USD 420 per contract `[I]`.

*When quality drops (qualify rate falls from 50% to 30%, cost per lead unchanged at 30).* Value per lead becomes 0.3 × 0.2 × 720 = USD 43.20; profit per lead falls from 72 − 30 = 42 to 43.20 − 30 = USD 13.20; cost per qualified lead rises from 60 to 100 `[I]`. Check in this order, cheapest first (the order of [11, 2.2 and 2.14](11-diagnostics.md)): (1) is the CRM sending events and are the stage definitions unchanged (a measurement change, not a real change); (2) did follow-up slow down; (3) did the form change (a new form or a new question changes the filter); (4) did a new creative bring a different audience; (5) did delivery drift towards a cheap segment (one practitioner reports Advantage+ sending budget to cheap leads from people aged 65 and over, and an age maximum inside Advantage+ audience is only a suggestion `[P]`); (6) only then change the goal or the form. Group the changes into one edit and log it `[M]` `[I]` (why: [11-diagnostics, 2.2 and 2.14](11-diagnostics.md), [08-leads-messaging, 2.7](08-leads-messaging.md)).

**Revisit this tree if:**
- Meta settles which lead sources the qualified-leads goal accepts, or publishes a single learning period (today its pages give 2 to 4 weeks and 1 to 2 months).
- Meta removes or changes the 200-leads-a-month guide or the 1% to 40% band for the optimised stage.
- Meta documents lead value optimisation requirements that include leads on the general page.
- A holdout shows that many of the leads would have contacted the business anyway.
- The qualify rate or the sign rate moves by more than a third of its value, which moves the break-even cost per lead.
- Special ad category definitions change, or the offer changes.

Sources: F227–F229, F37, F230, F231, F38, F232–F239, F39–F44, F240–F244; F245–F289; F290, F8, F116–F119, F9–F12; F291–F295; F154–F160, F296–F302; F303–F308.

### 2.4 Tree A: App promotion

**Use it when** the goal is installs, in-app events or in-app value. The running example is the fitness app: USD 500 a day, a 7-day free trial, trial-to-paid 35%, break-even USD 21 per trial (0.35 × 60), target USD 12, about 60% of installs on iOS. The extra work comes before the campaign: the app must report to Meta, and on iPhone the measurement method shapes what you can see.

**Node A1. Readiness.**

| Check | Pass condition | Why (tag, link) |
|---|---|---|
| App registered, SDK or measurement partner in the app, app events set up | App Ads Helper shows a full green circle for each platform; Test App Events shows the events in real time | Installs and in-app actions happen outside Meta's sight and reach it only through code in the app `[M]` `[I]` (why: [09-app, 2.1](09-app.md)) |
| SDK version | Facebook SDK v8.0 or above for app event optimisation | `[M]` (why: [09-app, 2.4](09-app.md)) |
| Measurement method per iOS 14+ campaign | You know whether each campaign uses SKAdNetwork or Aggregated Event Measurement (the API field `campaign_attribution` takes `SKADNETWORK` for SKAdNetwork or `AEM` for Aggregated Event Measurement); a campaign uses one | `[M]` (why: [09-app, 2.5 to 2.7](09-app.md)) |
| Event configuration | Events are added in Events Manager before they can be selected for SKAdNetwork campaigns; 63 events per app (Meta's SKAdNetwork limit); a purchase event with five value ranges counts as five | `[M]` (why: [09-app, 2.4 and 2.7](09-app.md)) |
| Deep links and deferred deep links | Tested before sending people into the app; Meta's pages disagree on deferred deep links with SKAdNetwork | `[M]` (why: [09-app, 2.9](09-app.md)) |
| Judging source | One source named in advance (the measurement partner or the store), because Meta's, the partner's and the store's numbers will differ | `[I]` (why: [09-app, 2.8](09-app.md)) |

What is unavailable or different on iPhone, as Meta documents it `[M]`: for iOS 14.5+ the manual set-up is not offered and only the Advantage+ set-up is; the target-cost (cost per result goal) strategy is not available for SKAdNetwork campaigns with a campaign budget; cost-per-action billing is not available for SKAdNetwork; non-inline conversion metrics (installs, purchases) cannot be aggregated across iOS 14 and other campaigns; and no Meta page read mentions Apple's AdAttributionKit, so whether and how Meta supports it is not known (why: [09-app, 2.3, 2.5 and 2.6](09-app.md)). The Aggregated Event Measurement protocol now also covers app promotion campaigns, in a gradual rollout `[M]`.

**Node A2. Goal path: install, then app event, then value.** Each rung asks for a rarer outcome and needs more data `[I]` (why: [09-app, 2.4](09-app.md)).

| Rung | What Meta says it does | Volume arithmetic for the fitness app `[I]` | Condition to move up |
|---|---|---|---|
| App installs | Finds people likely to install; Meta recommends it for most people at the lowest cost per install | Needs only the SDK; cost per install = cost per trial × install-to-trial rate | The deeper event is verified in the SDK or partner and passes the volume test |
| App events (here Start Trial) | Shows install ads to people likely to take the chosen in-app action | 3,500 ÷ 12 = 291.7 trials a week (node 0.3) | At least 50 a week at the planned cost; the event arrives within the attribution window |
| Value (Maximise value of conversions) | Finds people likely to bring the most purchase value | 102 paying users a week (3,500 ÷ 34.29) | Eligibility below |

*Value optimisation, as Meta's Help Centre records it `[M]`:* a purchase event that sends a value and currency, and at least 15 in-app purchases with values in the last 7 days (or, for ad-monetised apps, 15 ad impressions with at least 2 distinct values in the last 28 days). The fitness app has 102 paying users a week, far above 15. Three points to check in the live account, because Meta's pages disagree or are silent: the attribution windows (the API page says 1-day or 7-day click; the Help Centre says 1-day, 7-day and 28-day click, with 28-day for in-app purchases only and used for return on ad spend from day 14); whether the app SDK or the Conversions API must send the value signal; and whether a subscription event counts as a purchase event (the page names the purchase event; a "Subscribe" standard event exists but Meta does not say it qualifies). Through the API, value optimisation for apps is limited to partners and allow-listed advertisers `[M]` (why: [09-app, 2.4](09-app.md)). Also, if every paying user sends the same USD 60, the value goal has nothing to separate people by; plans with different prices give the distinct values it needs `[I]`.

*Why the trial, not the paid event, is the first deep event on iPhone `[I]`.* The trial begins in the first days after the install, so the event can be reported in Apple's first conversion window; the first payment comes after the 7-day trial and falls into later windows, which, as third-party descriptions of Apple's design state, carry only a coarse value `[P]` (why: [09-app, 2.6](09-app.md)). Meta's pages give no delay figure for Ads Manager; treat this as the reason to measure trial starts, not as a documented limit.

*Decision `[I]`.* Weeks 1 to 2: installs, only until the trial event is verified end to end (a test install on each platform, the event visible in Events Manager and in the partner), because Meta states no minimum history for app event optimisation in the pages read and practitioners' usual progression is installs, then purchase, then value `[P]` (why: [09-app, 3.3](09-app.md)). Then switch to the trial event; a goal change is a significant edit that restarts learning, so make it once, in one grouped edit. Move to value only after the paying-user event arrives with value, the eligibility holds for four weeks, and the plan prices differ.

*Illustration of the install rung (a round number, not the app's data).* If one install in four starts a trial (25%), a target cost per trial of USD 12 corresponds to a cost per install of 12 × 0.25 = USD 3, and the weekly installs the budget buys are 3,500 ÷ 3 = 1,167 `[I]`. Replace 25% with the app's own rate.

**Node A3. Advantage+ app campaign or manual?** For iOS 14.5+ Meta's Help Centre says only the Advantage+ set-up is available, so there is no choice there `[M]`. For Android the choice is yours, and the public evidence is thin: a 2023 test on one client found no cost-per-install gain, a 640-test geo study and an attribution-vendor panel are about shopping, not apps, and one measurement-partner vendor advises manual at small spend and a hybrid at larger spend with no test shown `[P]` (why: [09-app, 3.2](09-app.md)). Decision `[I]`: Advantage+ for both platforms; a manual Android campaign only as a deliberate creative-discovery test on its own budget, on the practitioner pattern of testing on Android and carrying the winners to iOS `[P]`. Meta's developer page describes one ad set per Advantage+ app campaign; Meta's pages do not say whether that still holds for the unified Advantage+ campaign, so the structure below uses one ad set per campaign and puts the variety in the ads `[M]`.

**Node A4. iOS and Android together or apart?**

| Source | What it says |
|---|---|
| Meta `[M]` | iOS 14+ campaigns use SKAdNetwork or Aggregated Event Measurement; their conversion metrics cannot be aggregated with other campaigns'; campaign limits per app are given as 9 (developer SKAdNetwork page) or 24 (Help Centre), neither dated. Whether the operating system can be chosen in the Advantage+ setup is not settled (the API says no; the Help setup steps show a devices and operating systems step) |
| Practitioners `[P]` | Test creatives on Android, where measurement is faster, then carry about ten winners to iOS (one vendor's playbook); no test data is shown |

Decision `[I]`: **apart, one campaign per platform**. The reasons: the two have different measurement methods and delays, so a combined campaign would blend a fast and a slow signal into one number; Meta says iOS 14 conversion metrics cannot be mixed with other campaigns'; and each platform must be able to pass the volume test alone. Split the budget in proportion to the install share to start (60% iOS) and move it later by marginal return (2.6). The test: each campaign needs at least 7.14 × cost per trial a day, which is USD 85.71, so the split needs at least USD 214.29 a day in total (Android's 40% share must reach 85.71: 85.71 ÷ 0.4 = 214.29). At USD 500 a day: iOS 300 a day = 2,100 a week = 175 trials, Android 200 a day = 1,400 a week = 116.7 trials, both above 50 `[I]`. At USD 200 a day the split would fail on Android (80 × 7 ÷ 12 = 46.7 trials), so below about USD 215 a day a combined campaign is the rule `[I]`.

**Node A5. Structure by budget.** At USD 12 per trial:

| Tier | Daily budget | Ad sets or campaigns it can feed | Structure |
|---|---|---|---|
| A | Below 85.71 | None | One campaign (one platform first, Android, where the read is faster); goal installs, or trials and accept "Learning limited" |
| B | 85.71 to 257.13 | 1 or 2 | One campaign per platform only if each has at least 85.71; below about 215 a day, one combined campaign |
| C | 257.14 or more | 3 or more (ceiling) | One campaign per platform; add re-engagement and a value test as separate campaigns once the core campaigns are stable |

The fitness app at USD 500 a day is Tier C: the ceiling is 3,500 ÷ (12 × 50) = 5.83 campaigns, but the structure uses two, because the capacity formula is a ceiling and Meta's guidance is to consolidate `[M]` `[I]`.

**Structure: the fitness app at USD 500 a day.**

```
Ad account: Fitness app
├─ Campaign  A | IOS | TRIAL | CORE | CBO | 2612            USD 300/day (2,100/week)
│  └─ Ad set  ADV+APP | iOS 14.5+                            one ad set; measurement method noted (SKAdNetwork or AEM)
│        goal: app event Start Trial · highest volume (a cost goal only with a 3-day schedule)
│        6 to 10 ads, vertical video first
├─ Campaign  A | AND | TRIAL | CORE | CBO | 2612            USD 200/day (1,400/week)
│  └─ Ad set  ADV+APP | Android                              same goal and creative as iOS
│        also the first read on which creative wins (faster measurement)
└─ (later) Campaign  A | REENG | PAID | TEST | 2612         carved out of both, from month 3
       Sales or Engagement objective, conversion location App, lapsed trial users; deep links tested first
Check at USD 12: iOS 2,100 / 12 = 175 trials; Android 1,400 / 12 = 116.7 trials
```

**Decision table.**

| If | Then | Reason |
|---|---|---|
| Daily budget below 7.14 × cost per trial | One campaign; installs, or trials with "Learning limited" accepted | 50 a week out of reach `[M]` `[I]` |
| Daily budget at least USD 215 and installs are verified | One campaign per platform; trial event | Each side passes the volume test `[I]` |
| The trial event is not verified on iOS yet | Run installs on both for up to two weeks | A goal needs events to learn from `[I]` |
| 15 or more purchases with values in 7 days and plans with different prices | Test value optimisation as a separate campaign | Meta's eligibility `[M]` |
| People who installed or opened the app in the last 90 days are not eligible for Advantage+ app prospecting | Re-engagement runs as its own campaign | Meta's app-campaign rule `[M]` |

**Node A6. Bid strategy.** Highest volume first; on an iOS 14+ campaign, if you use a cost per result goal, schedule the ad set for at least three days; the target-cost strategy is unavailable for SKAdNetwork campaigns using a campaign budget and for SKAdNetwork ad sets `[M]` (why: [09-app, 2.4](09-app.md), [04-bidding-budget, 2.2](04-bidding-budget.md)). Meta's start values apply (10% to 20% above the 30-day average cost per result; 10% to 20% below the average ROAS for a ROAS goal; daily budget at least 5 × the goal). The fitness app, if its 30-day average were USD 12: 12 × 1.10 = 13.20 to 12 × 1.20 = 14.40, both well under the USD 21 break-even; the budget floor is 5 × 13.20 = 66 to 5 × 14.40 = 72 a day, met by both campaigns `[I]`. The ceiling rule from node S7 applies: never set a goal above break-even.

**Node A7. iOS measurement delays, and how to read them.** As third-party descriptions of Apple's SKAdNetwork state, results arrive late and coarse: a postback comes 24 to 48 hours after the first window and 24 to 144 hours after later ones, and the data in it depends on how many people share an identifier (crowd anonymity); small campaigns fall into the lower tiers more often `[P]` (why: [09-app, 2.6](09-app.md)). Meta's SKAdNetwork reporting page states delays of at least 24 hours and dates results by when they reach Meta, not when they happened `[M]` (why: [09-app, 2.6](09-app.md)). Aggregated Event Measurement is Meta's own protocol; no page states how quickly its data appears `[M]`.

Rules to read an iOS campaign `[I]` (each follows from the delays above and from [11, 2.5](11-diagnostics.md)):
1. Do not judge iOS in its first week; take no cost verdict before day 7 and then on weekly totals at campaign level.
2. Use one judging source for money decisions (the partner or the store) and Meta's figures for comparisons inside a campaign, because the three sources apply different windows and rules `[M]` (why: [09-app, 2.8](09-app.md)).
3. Read Android first for which creative is winning, and confirm on iOS a week later.
4. Do not change the conversion-value map or the promoted object while a campaign runs; a live SKAdNetwork campaign cannot be edited that way `[M]`.
5. Define the events the same way in the SDK, the partner and Meta, or the counts differ `[A]`.

**Node A8. Re-engagement.** To reach people who already have the app, use Traffic, Engagement, Leads or Sales with the app as conversion location, aimed at installers or an audience built from app activity (up to 180 days of retention on the developer page); Advantage+ app prospecting does not reach people who installed or opened the app in the last 90 days `[M]` (why: [09-app, 2.2 and 2.10](09-app.md), [03-campaign-structure, 2.4](03-campaign-structure.md)). For the fitness app: lapsed trial users who never paid; a deferred deep link to the paywall; a separate budget and a separate judging metric (paying users re-won) `[I]`.

**Revisit this tree if:**
- Meta documents support for Apple's AdAttributionKit, or states a delay figure for iOS results.
- Meta publishes an app-specific learning threshold (today it gives the general 50 in 7 days).
- Meta settles whether the operating system can be chosen in Advantage+ app campaigns, or whether one ad set per campaign still holds.
- Value optimisation for apps is opened beyond partners and allow-listed advertisers, or Meta says a subscription event qualifies.
- A holdout shows the app's paid conversions are mostly people who would have subscribed anyway.
- The trial-to-paid rate or first-year value moves enough to change the break-even cost per trial.

Sources: F309–F326, F45–F63, F327–F372; F373–F385; F386–F389; T04 official (goal values, 2.2).

### 2.5 Messaging and calls as the conversion

**Use it when** the sale, or the first step of it, happens in a chat or on the phone. Messaging and calls are conversion locations inside the Sales and Leads objectives, not objectives of their own `[M]` (why: [03-campaign-structure, 2.2](03-campaign-structure.md)). The question is whether the conversation is the product of the campaign or a detour from it.

**Node M1. Is the chat or the call where the business actually closes or qualifies?**

| Business | Fit | Reason (tag, link) |
|---|---|---|
| Shop, checkout on its website, average order USD 80 | Weak. A chat adds a step to a purchase that the website completes on its own; click-to-message for sales suits purchases that need advice | Meta's purchases-through-messaging goal is documented for Messenger and needs more than 5 purchase events in 30 days `[M]`; the fit judgement is ours `[I]` (why: [08-leads-messaging, 2.9](08-leads-messaging.md)) |
| Cleaning company, sale made by phone after the form | Good for calls: a call ad puts the phone number first and skips the form. Good for chat if customers write rather than ring | The sale already happens on the phone; call ads are optimised for calls of at least 60 seconds `[M]` `[I]` (why: [08-leads-messaging, 2.10](08-leads-messaging.md)) |
| Fitness app | No | The conversion is an app event, not a conversation `[I]` |

**Node M2. Can someone answer when the ads run?** A call ad is delivered on mobile only; a chat needs a reply. Call ads and chat ads outside staffed hours waste spend. Ad scheduling works only with lifetime budgets `[M]` (why: [04-bidding-budget, 2.7](04-bidding-budget.md)). Callback requests (the person picks a time) are an Ads Manager option for calls `[M]`. If calls are answered only in set hours, Meta suggests an instant-form or click-to-message campaign for the other hours `[M]` (why: [08-leads-messaging, 2.10](08-leads-messaging.md)).

**Node M3. Which goal, and what must already exist?**

| Goal | What it optimises | Eligibility as documented `[M]` |
|---|---|---|
| Conversations | People most likely to start a chat | A connected account |
| Maximise number of leads through messaging (Leads objective) | People likely to share contact details in the chat | Messenger: inbox data sharing on, and leads reported through the Leads Centre or automations; Instagram Direct: at least 5 lead events in 30 days from labels or lead detection; WhatsApp: at least 1 lead or purchase event from the ad's chats within 7 days of the click. Gradual rollout |
| Maximise number of purchases through messaging (Sales) | People likely to buy after a chat | Help Centre: Messenger only, more than 5 purchase events in 30 days; later WhatsApp pages describe purchase optimisation too, so Meta's pages disagree |
| Maximise number of calls (Calls) | People likely to place a call; Meta optimises for calls of at least 60 seconds | Mobile; the audience must be 18 or older and the number in the same country as the audience |

(why: [08-leads-messaging, 2.9 and 2.10](08-leads-messaging.md).) Multiple destinations (Messenger plus Instagram Direct, with at least 5 lead signals in the last 30 days) are not available for combinations that include WhatsApp `[M]`.

**Node M4. What can and cannot be optimised.** Meta sees the chat start; what happens inside it (a phone number given, an order, a payment) is invisible unless the business reports it through inbox labels, automations or the Conversions API `[I]` (why: [08-leads-messaging, 2.9](08-leads-messaging.md)). So the goal you can use is limited by the signals you can send, and each eligibility rule above is a minimum number of such signals. The measurement is the funnel arithmetic of 08: spend USD 1,500, 1,200 conversations started, so USD 1.25 each; if 25% leave a phone number, 300 leads at USD 5.00; if 20% of those qualify, 60 qualified leads at USD 25.00 `[I]`. For the cleaning company, one qualified lead is worth 0.2 × 720 = USD 144 of gross profit, so a USD 25 cost per qualified lead leaves USD 119 `[I]`. Judge a messaging campaign on that last figure, not on cost per conversation.

**Node M5. Costs to know.** WhatsApp charges per delivered message since 1 July 2025, by category and country; messages from a click-to-WhatsApp entry point opened in the mobile app are free for up to 7 days for four categories, and from 1 October 2026 some service and utility messages become chargeable `[M]` (why: [08-leads-messaging, 2.9](08-leads-messaging.md)). Read the live rate table before budgeting messages.

**Decision for the cleaning company `[I]`:** a small call campaign on its own lifetime budget with ad scheduling in staffed hours (structure B in 2.3), judged on cost per call of 60 seconds or more and then on cost per signed contract through call tracking, which Meta does not provide and practitioners suggest tools for `[P]`; chat only if customers already write to the business.

**Revisit this tree if:** Meta settles the purchases-through-messaging conflict between Messenger and WhatsApp; the 60-second rule for calls changes; messaging eligibility minimums change; or call-tracking data show that calls from ads convert at a rate far from the form leads.

Sources: F390–F451, F242, F452; F296–F300; F453–F460.

### 2.6 One account, several objectives

**Use it when** one owner runs Sales, Leads and App campaigns side by side. To show the rules on numbers, treat the three example businesses as one owner's portfolio with a pool of USD 28,500 a month (9,000 + 4,500 + 15,000). That is an illustration: three real businesses would not share a budget, but the rules are those that govern any account that mixes objectives, and the arithmetic of the split is the same `[I]`.

1. **One ad account per business, several objectives inside it.** Different businesses go in different ad accounts, each with its own dataset, payment method and spending limit. Meta allows one person to manage up to 25 ad accounts and one ad account to be assigned to up to 25 people; a new business starts with an ad account creation limit of one until a payment is confirmed, and closed ad accounts still count `[M]`. Reason for separation: a restriction, a disapproval wave or a payment failure then stops one business, not three `[I]` (why: [03-campaign-structure, 2.6](03-campaign-structure.md), [13-policy-privacy, 2.9](13-policy-privacy.md)).
2. **One objective per campaign.** Meta says to set a clear objective per campaign and allocate budget according to it, because different objectives may need different budget strategies `[M]` (why: [03-campaign-structure, 2.1](03-campaign-structure.md)).
3. **Overlap costs delivery, not a bidding war.** When two ad sets from the same advertiser are eligible for the same person, only one enters the auction: Meta's pages word the choice two ways (the one with the highest total value; or the one with the best performance history), and the consequence is the same: the other loses chances to deliver and learns more slowly `[M]` (why: [01-system-model, 2.10](01-system-model.md)). Meta publishes no threshold for an acceptable overlap rate `[M]`. Across objectives the same logic means a Sales prospecting ad set and an app re-engagement ad set aimed at the same people compete for the same impressions `[I]`.
4. **Shared exclusions keep each campaign to its job.** Put people who must never see an ad (employees, past complainers) in an account-level audience exclusion in Advertising settings; it applies to all campaigns and takes up to 48 hours to apply `[M]` (why: [03-campaign-structure, 2.4](03-campaign-structure.md)). Exclude purchasers from shop prospecting, current customers from lead prospecting, and installers from install campaigns; Advantage+ app prospecting already leaves out people who installed or opened the app in the last 90 days `[M]` (why: [05-audiences, 2.7](05-audiences.md), [09-app, 2.3](09-app.md)). A practitioner reads Meta's terms as allowing a customer list to be shared between ad accounts in one business portfolio only when everyone with campaign-management permission uses the same business email domain, and not at all across portfolios `[P]` (why: [13-policy-privacy, 2.4](13-policy-privacy.md)); check the live terms before relying on it.
5. **The budget split follows marginal return.** The average hides what the last dollar bought, so compare campaigns on the return of their last step: marginal return per dollar = gross profit per result ÷ marginal cost per result, where marginal cost = extra spend ÷ extra results `[I]` (why: [11-diagnostics, 2.12](11-diagnostics.md), [12-playbooks, 2.8](12-playbooks.md) step 7). Worked, with the last step of each business (invented):

| Campaign | Last step | Gross profit per result | Marginal cost per result | Return per dollar |
|---|---|---|---|---|
| Shop | +USD 210 a week bought +4 purchases (from 12, 2.11) | 36 | 210 ÷ 4 = 52.50 | 36 ÷ 52.50 = 0.69 |
| Cleaning | +USD 350 a week (150 to 200 a day) bought +11 leads | 72 | 350 ÷ 11 = 31.82 | 72 ÷ 31.82 = 2.26 |
| App | +USD 700 a week (+100 a day) bought +50 trials | 21 | 700 ÷ 50 = 14.00 | 21 ÷ 14 = 1.50 |

   Rule: move money from the lowest return to the highest until the returns are close, subject to three guards `[I]`. (a) Every ad set keeps at least 7.14 × its cost per event a day, or it falls out of learning. (b) A return below 1.00 means the step lost money at the margin. (c) One week of a few extra results is noise: the shop's USD 52.50 rests on four purchases, so hold for a second week before acting (as [12, 2.11](12-playbooks.md) does). Moving USD 210 a week from the shop's last step to the cleaning company: the shop loses 4 purchases, 4 × 36 = USD 144 of gross profit; the cleaning company gains 210 ÷ 31.82 = 6.6 leads, 6.6 × 72 = USD 475; net +USD 331 a week with total spend unchanged. Two cautions: a lead is worth USD 72 only after the phone sale and the contract, months later, while a purchase pays at once, so equalise the time horizon before comparing; and gross profit is not cash `[I]`.
6. **Respect the account limits.** 50 ads per ad set; 200 ad sets per campaign, including inactive ones, with editing restricted above 70 when a campaign budget is on; 5,000 campaigns, 5,000 ad sets and 5,000 ads per ad account for regular accounts; and a cap on ads running or in review per Facebook Page that depends on its highest-spending month (250 under USD 100,000 of monthly spend, 1,000 under USD 1 million) `[M]` (why: [03-campaign-structure, 2.6](03-campaign-structure.md)). Inactive objects still count; archive and delete old test ads each quarter `[I]`.
7. **Name everything by one convention.** Use the same fields in the same order for every campaign: `OBJ | LOCATION | GOAL | PURPOSE | BUDGET TYPE | START MONTH`, for example `S | WEB | PURCH | CORE | CBO | 2612`, `L | IF | LEAD | CORE | CBO | 2612`, `A | IOS | TRIAL | CORE | CBO | 2612`. Codes: objective S, L, A; location WEB, APP, IF (instant form), CALL, MSG, IOS, AND; goal PURCH, LEAD, QLEAD, TRIAL, VALUE; purpose CORE, TEST, EXISTING, REENG; budget CBO (campaign budget), ABS (ad set budget), LIFE (lifetime). Ad sets carry purpose, audience and area; ads carry a concept number, a version and the format. Ads Manager's Advertising settings has a "Name templates" card that can store such a pattern `(UI as seen in Ads Manager on 30 November 2026)`. *Why:* a consistent name makes the breakdown and the log readable, and it is the only way to filter by objective across many campaigns. The convention itself is ours `[I]`; the change and decision logs it feeds are in [11-diagnostics, 2.13](11-diagnostics.md) and section 2.8 of this module.
8. **Keep one change log for the account.** Every edit is written down with date, change, trigger data, expected outcome, review date and actual outcome (the six columns of [12, 2.1](12-playbooks.md) step 12), and the campaign's name carries its start month. Templates are in 2.8. *Why:* with several objectives, the log is what separates your own edits from outside changes `[P]` for the format, `[I]` for the reason (why: [11-diagnostics, 2.13 and 3.14](11-diagnostics.md)).
9. **One dataset per source, read per objective.** The Pixel's ID is the dataset ID for website events; the same dataset feeds Sales and Leads campaigns, so event names must stay stable, and CRM events go to their own dataset connected for the CRM loop `[M]` (why: [02-signals, 2.5](02-signals.md), [08-leads-messaging, 2.5](08-leads-messaging.md)). A change to a dataset during a qualified-leads learning period restarts training `[M]`.

**Revisit this tree if:** Meta publishes an overlap threshold or a recommended number of campaigns per account; account limits change; a lift test shows that one objective's results are mostly the same people another objective already reached; or the businesses stop being separate (one pool of budget, one funnel).

Sources: F68–F76, F92–F96, F461, F120–F132, F462–F466, F141–F143; T01 official (overlap); F179, F180, F467, F181, F185; F468, F346; F469, F470; T11 (marginal cost, review routines).

### 2.7 The project in phases

A project is a sequence of eleven phases, numbered 0 to 10. Each phase has a goal, a rule for when it may start, numbered tasks with their reasons, what you hand over at the end, a rule for when it is finished, and the problems that usually appear in it (the numbers refer to the incident playbooks in [2.9](#29-incident-playbooks)). The phases overlap in calendar time only where stated; most of the avoidable losses in the three simulated projects of [2.10](#210-three-simulated-six-month-projects) came from starting a phase before the previous one was finished. `[I]`

How to read the tasks. Each task has one sentence of reason, the tag of that reason and a link to the sub-section that explains it, exactly as in [12](12-playbooks.md). A task resting only on practitioner or creator opinion is marked `[P]` or `[S]` in its first words and is an option, not a rule. Weeks are counted from the day the first ad is published, so "week 1" begins in phase 4.

| Phase | Name | Typical length | The gate before the next phase |
|---|---|---|---|
| 0 | Economics and targets | 1–2 days | Break-even and target written down |
| 1 | Tracking and data | 2–7 days | Acceptance tests passed |
| 2 | Account health and policy pre-check | 1–3 days | Account can spend; no policy blocker |
| 3 | Build | 1–3 days | Ads uploaded and cleared review |
| 4 | Launch and learning | Weeks 1–2 | Day-14 verdict |
| 5 | Stabilise | Weeks 3–4 | A stable weekly level and a reconciliation gap |
| 6 | Creative engine | From week 3, then weekly | A repeating weekly batch |
| 7 | Scale | Months 2–3 | Marginal cost under break-even at the new level |
| 8 | Validate incrementality | When eligible | A measured lift, or a recorded reason for not measuring |
| 9 | Peak season | 4–10 weeks before a peak | Readiness repeated; set-up frozen |
| 10 | Steady state | Ongoing | Quarterly review done |

#### Phase 0: Economics and targets

**Goal.** Know, in the business's own money, what one result may cost, and how many results the budget can buy a week.
**Enter when.** The business has chosen to advertise and someone can state its margins.

1. **Do:** Compute the value of one result and the break-even cost of it. Shop: 80 × 0.45 = USD 36.00 gross profit per order, so break-even cost per purchase USD 36.00 and break-even ROAS 1 ÷ 0.45 = 2.22. Cleaning company: value per lead 0.5 × 0.2 × 720 = USD 72, so break-even cost per lead USD 72. Fitness app: value per trial 0.35 × 60 = USD 21, so break-even cost per trial USD 21. *Why:* Meta publishes no definition of a good cost per result; the only verdict available is the business's own arithmetic. `[I]` (why: [00-foundations, 2.8](00-foundations.md))
2. **Do:** Set the target below break-even by the profit you want per result. Shop: 36 − 6 = USD 30 (target ROAS 80 ÷ 30 = 2.67). Cleaning company: target USD 30 per lead, leaving 72 − 30 = USD 42 of margin to cover follow-up and error in the assumed rates. App: target USD 12 per trial, leaving 21 − 12 = USD 9. *Why:* the target is where the business is content; break-even is where it stops losing, and the gap pays for mistakes in the estimates. `[I]` (why: [00-foundations, 2.8](00-foundations.md))
3. **Do:** Run the volume test: weekly budget ÷ (target cost per result × 50). Shop: 2,100 ÷ (30 × 50) = 1.4, so one ad set. Cleaning company: 1,050 ÷ (30 × 50) = 0.7, so not even one ad set reaches 50 leads a week (1,050 ÷ 30 = 35 leads, 30% below 50). App at the trial event: 3,500 ÷ (12 × 50) = 5.8, so up to five ad sets could each reach 50. *Why:* an ad set usually leaves the learning phase after about 50 results in the week after its last significant edit, and Meta's formula gives the number of ad sets a budget can feed. `[M]` `[I]` (why: [04-bidding-budget, 2.6.5](04-bidding-budget.md), [01-system-model, 2.7](01-system-model.md))
4. **Do:** Write down which attribution setting you will judge by and which outside record is the judge (store orders, CRM, measurement partner). *Why:* results under different attribution settings cannot be compared, and Meta sets no acceptable gap between its numbers and an outside record. `[M]` (why: [10-measurement, 2.2 and 2.10](10-measurement.md))
5. **Do:** Write down the price of learning: the first week usually costs more per result, so budget a first-week loss (the shop's plan in [12, 2.11](12-playbooks.md) loses USD 372 in week 1). *Why:* Meta says cost per result is usually higher during learning, and a plan that cannot survive that week is abandoned for the wrong reason. `[M]` `[I]` (why: [01-system-model, 2.7](01-system-model.md))

**Deliverables.** A one-page sheet per business: value per result, break-even, target, weekly budget, results per week at target, number of ad sets supported, judging attribution setting, judging record.
**Exit when.** Every number on the sheet has an arithmetic line next to it.
**Problems that usually appear.** The volume test fails (cleaning company: 35 against 50). That is a decision for [Tree 0](#21-tree-0-which-objective-which-optimisation-event), not a reason to skip the test: raise the budget, run fewer ad sets, use a more frequent event, or accept "Learning limited" knowingly. A conversion rate assumed from memory (the cleaning company's 50% and 20%) is the weakest number on the sheet; plan to replace it with measured rates by week 8 (incident 16).

Sources: rulings.md (sections 1 and 2); modules 00-foundati (2.8); 01-system-mo (2.7); 04-bidding-bud (2.6.5); 10-measurem (2.2, 2.10); 12-playbo (2.11).


#### Phase 1: Tracking and data

**Goal.** Make every event that will be optimised or judged arrive complete, once, and matched.
**Enter when.** Phase 0 is done, because the sheet names the events.

1. **Do:** Build the connection that fits the business: Pixel plus Conversions API for the shop (through the platform's partner integration), instant form plus CRM connection through the Conversions API for the cleaning company, SDK or measurement partner plus the app events for the app. *Why:* the system learns only from events it receives, and each location has its own signal path. `[M]` (why: [02-signals, 2.6 and 2.14](02-signals.md), [09-app, 2.1](09-app.md))
2. **Do:** Pass the acceptance tests in the table below before any ad is built. *Why:* a fault found now costs an hour; the same fault found in week 3 costs a learning phase and a month of confused numbers. `[I]` (why: [02-signals, 2.17](02-signals.md))
3. **Do:** Confirm there is no `test_event_code` in production traffic and that consent handling and the data sent follow the rules. *Why:* events sent with a test code are real events, and the advertiser is responsible for what is shared. `[M]` (why: [02-signals, 2.11 and 2.15](02-signals.md), [13-policy-privacy, 2.4](13-policy-privacy.md))
4. **Do:** Record the baseline of the outside record before the first ad (orders per week, leads per week, installs and trials per week from other channels). *Why:* without it you cannot tell later what the ads added, and the reconciliation gap has no starting point. `[I]` (why: [10-measurement, 2.10](10-measurement.md))

**Acceptance tests.**

| Test | Shop | Cleaning company | Fitness app | Reason and source |
|---|---|---|---|---|
| One real test event arrives with the right name | Test purchase with `value` and `currency` | Test lead through the form; the CRM record holds the Meta lead ID (15–17 digits) | Install, trial and purchase on both operating systems; Test App Events | The event must exist before it can be optimised `[M]` ([02, 2.17](02-signals.md), [09, 2.1](09-app.md)) |
| Counted once | Same event name and event ID from browser and server; one purchase appears once (48-hour window) | One lead appears once in the CRM and once in Meta | Measurement partner and SDK do not both send the same event | Deduplication `[M]` ([02, 2.10](02-signals.md)) |
| Health | Event coverage at or above 75%; Event Match Quality at or above 6.0 on the developer pages for purchase | Match quality of the lead event and, once stages exist, of the stage events | Events within the 63-event limit on iOS | Meta's own targets; the Help Centre gives no match-quality target `[M]` ([02, 2.11](02-signals.md), [09, 2.6](09-app.md)) |
| Judge record ready | Store export by day with the campaign link tag (UTM) | CRM export by lead source and stage with timestamps | Measurement-partner report by network | Reconciliation `[I]` ([10, 2.10](10-measurement.md)) |
| Catalog only | Match rate 90% or higher; `content_type` set; Pixel connected | Not applicable | Not applicable | Meta's "optimised" band `[M]` ([07, 2.4](07-catalog-commerce.md)) |
| On-device setting noted | "Measure conversions on customer devices" is on by default and not active in the EU and UK; note it | Same | Not applicable | Changes what can be measured, not how it is credited `[M]` ([02, 2.13](02-signals.md)) |

**Deliverables.** A signed-off acceptance sheet with the date of each test.
**Exit when.** Every row that applies shows pass, or a written exception with the reason.
**Problems that usually appear.** A theme or checkout script that removes the browser event (incident 1); event IDs that differ between browser and server (incident 2); lead IDs damaged on the way into the CRM (incident 17); an app event renamed in a release (incident 1, app case).

Sources: rulings.md (sections 1 and 2); modules 02-sign (2.6, 2.10, 2.11, 2.13, 2.14, 2.15, 2.17); 07-catalog-comme (2.4); 09- (2.1, 2.6); 10-measurem (2.10); 13-policy-priv (2.4).


#### Phase 2: Account health and policy pre-check

**Goal.** Make sure the account can spend and that nothing in the ads, the destination or the data invites a restriction.
**Enter when.** In parallel with phase 1; it must finish before phase 3 uploads ads.

1. **Do:** Check payment: a method that works and is connected to the phone receiving one-time codes, the account spending limit, the daily spending limit set by Meta, the Page's ad limit. *Why:* a failed payment pauses ads and looks like a delivery problem in every report. `[M]` `[I]` (why: [11-diagnostics, 2.9](11-diagnostics.md))
2. **Do:** Turn on two-factor authentication for every admin, and decide who holds admin on each asset. *Why:* not meeting two-factor requirements is one of the reasons Meta names for restricting an account, and only an admin can request a review. `[M]` (why: [13-policy-privacy, 2.9](13-policy-privacy.md))
3. **Do:** `[P]` **Option:** complete business verification and use a payment method whose name matches the business. *Why:* an agency lists these as prevention steps; Meta's pages read do not make them a condition for these three projects. `[P]` (why: [13-policy-privacy, 2.9](13-policy-privacy.md))
4. **Do:** Check the special ad categories: financial products and services, employment, housing, and social issues, elections or politics. None applies to the shop, the cleaning company or the app. *Why:* a declared category removes targeting options; a missing declaration is a policy breach (see incident 22). `[M]` (why: [13-policy-privacy, 2.2](13-policy-privacy.md), [05-audiences, 2.9](05-audiences.md))
5. **Do:** Read the rules that touch the copy: no assertion about the viewer's personal attributes (including health), no deceptive claims; for the fitness app also the rule that weight-loss and cosmetic offers must be targeted to people 18 and over, and the data-source categories that can restrict which events may be sent (health and wellness). *Why:* rejections and restrictions come from these rules, and the destination page is reviewed as well as the ad. `[M]` (why: [13-policy-privacy, 2.3 and 2.8](13-policy-privacy.md))
6. **Do:** Write down the review route before you need it: Business Support Home, then the account, then "What you can do" or a review request; never open a replacement account. *Why:* creating accounts or moving assets to evade a restriction is itself a violation. `[M]` (why: [13-policy-privacy, 2.9](13-policy-privacy.md))

**Deliverables.** A one-page account sheet: admins, payment method, limits, categories checked, review route.
**Exit when.** A test ad has cleared review, or a rejection is understood and fixed.
**Problems that usually appear.** A copy line that asserts a condition about the viewer (incident 5); a payment method that fails at the first charge (incident 7); a restriction triggered by a missing two-factor setting (incident 6).

Sources: rulings.md (sections 1 and 2); modules 05-audien (2.9); 11-diagnost (2.9); 13-policy-priv (2.2, 2.3, 2.8, 2.9).


#### Phase 3: Build

**Goal.** Turn the decision trees into a built account with every setting chosen for a stated reason.
**Enter when.** Phases 0 to 2 are finished.

1. **Do:** Walk the tree for the objective: [Tree 0](#21-tree-0-which-objective-which-optimisation-event), then [Tree S](#22-tree-s-sales), [Tree L](#23-tree-l-leads) or [Tree A](#24-tree-a-app-promotion); write the answer at each node into the build sheet. *Why:* a recorded answer can be revisited when the evidence that supports it changes. `[I]` (why: [03-campaign-structure, 2.1 and 2.3](03-campaign-structure.md))
2. **Do:** Name campaigns, ad sets and ads with the convention of [2.6](#26-one-account-several-objectives), and open the change log ([2.8](#28-operating-cadence), template 1). *Why:* a name that carries objective, goal and date lets a report be read without opening the campaign; a log separates your edits from the market's. `[P]` for the formats, `[I]` for the reason (why: [11-diagnostics, 2.13 and 3.14](11-diagnostics.md))
3. **Do:** Upload the ads at least a few days before the planned start. *Why:* ads show "In review" for about 24 hours, sometimes longer. `[M]` (why: [00-foundations, 2.10](00-foundations.md), [11-diagnostics, 2.13](11-diagnostics.md))
4. **Do:** Keep the number of ad sets at or below what the volume test allows, and keep ads few and different from each other (Meta gives no number; the hard limit is 50 ads per ad set). *Why:* each ad set needs its own 50 results a week, and near-identical ads divide delivery. `[M]` for the direction, `[P]` for any number (why: [01-system-model, 2.10](01-system-model.md), [06-creative, 2.2](06-creative.md))

**Deliverables.** The build sheet and the first change-log entry.
**Exit when.** Ads are approved and the readiness checklist of [12, 2.1](12-playbooks.md) passes.
**Problems that usually appear.** Ad sets created "to test audiences" that split a budget too small for them (incident 11); a placement exclusion that switches off the Advantage+ label (incident 20).

Sources: rulings.md (sections 1 and 2); modules 00-foundati (2.10); 01-system-mo (2.10); 03-campaign-struct (2.1, 2.3); 06-creat (2.2); 11-diagnost (2.13, 3.14); 12-playbo (2.1).


#### Phase 4: Launch and learning

**Goal.** Let the system gather about 50 results per ad set without your own edits moving the finishing line.
**Enter when.** Phase 3 is finished and a start day has been chosen (not a Friday, so that a fault is seen during a working day). `[I]`

1. **Do:** Follow the launch procedure of the objective: [12, 2.2](12-playbooks.md) (Sales), [12, 2.3](12-playbooks.md) (Leads) or [12, 2.4](12-playbooks.md) (App), then [12, 2.5](12-playbooks.md) for the first 14 days. *Why:* the procedures already carry the reasons and the evidence tags. `[M]` `[I]`
2. **Do:** On launch day write the verdict dates (day 7 and day 14) and the numbers that would make you act, using the table in [12, 2.5](12-playbooks.md). *Why:* a verdict fixed in advance stops a bad day being read as a trend. `[I]` (why: [11-diagnostics, 2.5](11-diagnostics.md))
3. **Do:** Run the 5-minute fault check of [2.8](#28-operating-cadence) every day, and do nothing else. *Why:* faults (status, spend, tracking) are cheap to find and expensive to miss; judgement waits for the verdict date. `[I]` (why: [11-diagnostics, 2.3](11-diagnostics.md))

**Deliverables.** A launch entry in the change log and, at day 7 and day 14, a weekly review sheet.
**Exit when.** The day-14 verdict has been written.
**Problems that usually appear.** An edit "to help" in week 1 (incident 24); a cost several times normal on day 3, which is usually measurement (incidents 1 and 12); "Learning limited" because the budget cannot reach 50 (incident 11).

Sources: rulings.md (sections 1 and 2); modules 11-diagnost (2.3, 2.5); 12-playbo (2.2, 2.3, 2.4, 2.5).


#### Phase 5: Stabilise (weeks 3 and 4)

**Goal.** Find the level the campaign settles at, and the size of the gap between Meta's count and the outside record.
**Enter when.** The day-14 verdict says the ad set is out of learning, or says exactly what is missing.

1. **Do:** Hold the set-up for one more full week, then judge on the last seven complete days that start after the last significant edit. *Why:* a seven-day window includes every weekday and lets delayed conversions arrive. `[I]` (why: [11-diagnostics, 2.5](11-diagnostics.md))
2. **Do:** Start the reconciliation table (Meta count against store, CRM or partner count, per week) and keep it for the life of the project. *Why:* Meta sets no acceptable gap, so only the stability of your own gap carries information. `[M]` `[I]` (why: [10-measurement, 2.10](10-measurement.md), [11-diagnostics, 2.2](11-diagnostics.md))
3. **Do:** Compute the four-part decomposition (CPM, the cost per thousand impressions; link CTR, the share of impressions that get a link click; conversion rate; average order value or lead quality) once and store it as the reference week (the week's four numbers, kept for comparison). *Why:* cost per result = CPM ÷ (1,000 × CTR × conversion rate), so a stored reference makes every later change attributable to a part. `[I]` (why: [11-diagnostics, 2.1](11-diagnostics.md))
4. **Do not:** Add a cost per result goal or ROAS goal before about two weeks on highest volume. *Why:* Meta's sequence is to build cost history first; a new goal is itself a significant edit. `[M]` (why: [04-bidding-budget, 2.2.6](04-bidding-budget.md))

**Deliverables.** The reference week and the first four rows of the reconciliation table.
**Exit when.** Two consecutive weeks differ by less than the noise you can expect at your volume (at 25 results a week one result moves cost about 4%; at 65 a week about 1.5%). `[I]` (why: [11-diagnostics, 2.5](11-diagnostics.md))
**Problems that usually appear.** A cost goal set at the target instead of above history (incident 8); a gap that moves from week to week (incidents 2, 15 and 19).

Sources: rulings.md (sections 1 and 2); modules 04-bidding-bud (2.2.6); 10-measurem (2.10); 11-diagnost (2.1, 2.2, 2.5).


#### Phase 6: Creative engine

**Goal.** Replace guessing about creative with a weekly routine that adds new, different ads without restarting learning every week.
**Enter when.** From week 3; the engine runs weekly for the rest of the project.

1. **Do:** Keep a concept backlog (what idea, for whom, which format per placement) and add new ads in one batch a week or less, outside the first 14 days of an ad set. *Why:* adding an ad is a significant edit, and too many ads thin out each ad's learning; the weekly batch and the 14-day rule are a practical choice, not Meta's. `[M]` `[I]` (why: [01-system-model, 2.7 and 2.10](01-system-model.md), [06-creative, 2.2](06-creative.md))
2. **Do:** Make new ads differ in idea, not in colour: Meta advises materially different image or video, keeping the original ad active when fatigue appears. *Why:* diverse assets widen the set of people the system can match, and the original keeps its history. `[M]` `[E]` (why: [06-creative, 2.8](06-creative.md))
3. **Do:** Treat Advantage+ creative enhancements as opt-in decisions, one feature at a time, recorded in the log. *Why:* since API v22.0 (21 January 2025) features are opted in individually, and some change how the ad looks to the viewer. `[M]` (why: [06-creative, 2.4](06-creative.md))
4. **Do:** When a "Creative limited" or "Creative fatigue" label appears, first check the signature: CTR falling first, frequency rising, CPM flat. *Why:* the labels compare cost per result with past ads, so any cause of rising cost can trigger them. `[M]` `[I]` (why: [06-creative, 2.8](06-creative.md), [11-diagnostics, 2.8](11-diagnostics.md))
5. **Do:** `[P]` **Option:** a formal test only when the budget can afford it: versions × events needed × cost per result. For the shop, 2 × 100 × 33 = USD 6,600, which is more than three weeks of its whole budget. *Why:* Meta says early results appear after at least 100 events; it does not say whether that is per version. `[M]` `[I]` (why: [06-creative, 2.7](06-creative.md), [12, 2.11](12-playbooks.md))

**Deliverables.** The backlog and a weekly batch entry in the change log.
**Exit when.** Never; the phase is a routine.
**Problems that usually appear.** Fatigue (incident 14); a batch added in the middle of an ad set's first 14 days (incident 24); a disapproved new ad (incident 5).

Sources: rulings.md (sections 1 and 2); modules 01-system-mo (2.7, 2.10); 06-creat (2.2, 2.4, 2.7, 2.8); 11-diagnost (2.8); 12-playbo (2.11).


#### Phase 7: Scale (months 2 and 3)

**Goal.** Spend more only while each extra dollar still buys a result worth more than a dollar.
**Enter when.** An ad set is out of learning, has about 50 or more results a week and sits below break-even; for a campaign with a cost per result goal or ROAS goal, after at least three weeks. `[M]` `[I]` (why: [12, 2.8](12-playbooks.md), [04-bidding-budget, 2.8](04-bidding-budget.md))

1. **Do:** Before any step, work out what the extra budget can feed: weekly budget ÷ (cost per result × 50). If it supports fewer than one more ad set, put the increase into the existing ad set. *Why:* a new ad set starts its own learning and splits the audience. `[M]` `[I]` (why: [04-bidding-budget, 2.6.5](04-bidding-budget.md))
2. **Do:** Raise the budget in one change and judge after a full week on the marginal cost: (new spend − old spend) ÷ (new results − old results). Meta gives no step size (its examples are USD 100 to 101 and USD 100 to 1,000); a step of 10% to 20% is the practitioner choice used in the simulated projects. *Why:* the average hides what the last step bought. `[M]` `[P]` `[I]` (why: [11-diagnostics, 2.12](11-diagnostics.md), [01-system-model, 2.7](01-system-model.md))
3. **Do:** Add a cost per result goal only after history exists: 10% to 20% above the average cost of the last 30 days, with the daily budget at least 5 × the goal, and change it no more than weekly. *Why:* these are Meta's starting values; a goal set at the target, below what winning costs, under-delivers. `[M]` (why: [04-bidding-budget, 2.2.3 and 2.2.6](04-bidding-budget.md))
4. **Do:** If the marginal cost stays above break-even for a full week, step back to the previous budget. *Why:* continuing means paying more than a result is worth; the stop rule is a practical choice, because Meta publishes none. `[I]` (why: [11-diagnostics, 2.12](11-diagnostics.md))

**Deliverables.** A scaling table: date, old and new budget, extra results, marginal cost, decision.
**Exit when.** The budget has reached the level at which the marginal cost equals break-even, or the planned level.
**Problems that usually appear.** A step that did not scale (incident 23); under-delivery from a goal set too tight (incident 8); a cost rise that is the market, not the step (incident 13).

Sources: rulings.md (sections 1 and 2); modules 01-system-mo (2.7); 04-bidding-bud (2.2.3, 2.2.6, 2.6.5, 2.8); 11-diagnost (2.12); 12-playbo (2.8).


#### Phase 8: Validate incrementality

**Goal.** Learn how much of the reported result the ads caused, not merely followed.
**Enter when.** The campaign is stable and the spend and event counts approach Meta's guide for a lift study: at least USD 5,000 of spend and 500 conversions in the period (scaled for longer periods), and Event Match Quality above 5. These are guides, not hard rules. Meta's set-up page also recommends at least 28 days and a USD 5,000 minimum budget, and its best-practices page advises at least USD 10,000, a 10% holdout and more than 500 total conversions for a well-powered test; the "as a guide" figures say whether a test can be set up, the best-practices figures say what a well-powered one needs. `[M]` (why: [10-measurement, 2.7](10-measurement.md); sums in [maths/lift-tests](maths/lift-tests.md))

1. **Do:** Check eligibility with arithmetic. Shop: about 270 purchases a month at USD 9,000 is below 500, so a four-week lift study is not supported; a longer period or the peak weeks may reach it. Cleaning company: about 200 leads a month is below 500; use the CRM instead (below). Fitness app: about 1,300 trials a month and USD 15,000 of spend clear both guides on paper. *Why:* a lift study that cannot reach its sample returns an answer too wide to use. `[M]` `[I]` (why: [10-measurement, 2.7](10-measurement.md))
2. **Do:** Where a lift study is not possible, record what is possible: for the cleaning company, signed contracts by lead source from the CRM against the baseline of phase 1; for the shop, the total store orders in weeks with and without a pause in a matched region `[P]`, treated as a hint only. *Why:* Meta's attribution counts conversions that followed ads; only a withheld control group measures what the ads caused. `[M]` `[I]` (why: [10-measurement, 2.1 and 2.7](10-measurement.md))
3. **Do:** Do not change the structure, budget or creative of the tested campaign during the test, and do not average the result with Meta-reported gains from other sources. *Why:* a test measures a stable set-up; Meta's own gains come from different periods and scopes. `[M]` `[I]` (why: [10-measurement, 2.7](10-measurement.md))

**Deliverables.** A lift result with its confidence, or a one-paragraph record of why none was possible and what was done instead.
**Exit when.** The result is entered in the quarterly target reset ([2.8](#28-operating-cadence)).
**Problems that usually appear.** A test started too small; a test disturbed by an edit (incident 24); a result that disagrees with the reported ROAS (incident 15).

Sources: rulings.md (sections 1 and 2); modules 10-measurem (2.1, 2.7).


#### Phase 9: Peak season

**Goal.** Enter a seasonal peak with a set-up that can deliver and will not be edited at the worst moment.
**Enter when.** Four to ten weeks before the peak. That window is a practitioner timing, not a Meta figure `[P]`; Meta's own peak guidance gives no date, only fewer ad sets, grouped changes and a month-long unchanged test on the largest campaign `[M]` (why: [11-diagnostics, 2.11](11-diagnostics.md)).

1. **Do:** Follow [12, 2.9](12-playbooks.md): reduce ad sets to what weekly budget ÷ (cost per result × 50) supports, check the optimisation event matches what the business values, group changes, repeat the readiness checklist, and keep a dated log with the market context next to cost movements. *Why:* these are Meta's 2026 guidance and its reasons; the launch and freeze dates are practitioners' and differ by weeks. `[M]` `[P]` (why: [11-diagnostics, 2.11](11-diagnostics.md))
2. **Do:** Decide in advance what you will accept: a cost above target in the dearest weeks, or a lower budget. Compute the budget at which the ad set would fall below 50 results a week; do not cut below it. *Why:* cutting below the learning threshold raises cost further, so cutting is not free. `[I]` (why: [01-system-model, 2.7](01-system-model.md))
3. **Do not:** Launch new ads in the middle of the peak and read the learning-phase cost as "the season". *Why:* it confuses your own restart with the market. `[I]` (why: [11-diagnostics, 2.11](11-diagnostics.md))

**Deliverables.** A peak plan page: dates, freeze, accepted loss, budget path.
**Exit when.** Two weeks after the peak, judged on actual acquisition cost.
**Problems that usually appear.** A CPM surge (incident 13); a payment limit reached in the biggest week (incident 7); a disapproval of the offer ad (incident 5).

Sources: rulings.md (sections 1 and 2); modules 01-system-mo (2.7); 11-diagnost (2.11); 12-playbo (2.9).


#### Phase 10: Steady state

**Goal.** Keep the account healthy and the targets true with a fixed routine and a quarterly look at structure.
**Enter when.** Phases 4 to 8 have each run once.

1. **Do:** Run the cadence of [2.8](#28-operating-cadence): daily fault check, weekly review, monthly reconciliation and audit, quarterly structure review. *Why:* one fixed session replaces constant checking, which is how most accidental edits happen. `[I]` (why: [12, 2.6](12-playbooks.md))
2. **Do:** Each quarter reset the targets from measured rates (conversion rates, lifetime value, margins) and record any change in the decision log. *Why:* the break-even was computed from assumptions; measurement replaces them. `[I]` (why: [00-foundations, 2.8](00-foundations.md))
3. **Do:** Revisit each tree at its "Revisit this tree if..." line. *Why:* a decision recorded with its evidence can be changed when the evidence changes. `[I]`

**Deliverables.** A quarterly record: structure, targets, what changed in Meta's pages.
**Exit when.** The project ends or the business changes.
**Problems that usually appear.** A definition change that moves the numbers without moving the business (incident 15); a tool that stops working because an API version was retired (incident 21).

Sources: rulings.md (sections 1 and 2); modules 00-foundati (2.8); 12-playbo (2.6).


### 2.8 Operating cadence

A project runs on four rhythms: a daily fault check that looks for breakage and decides nothing, a weekly review that decides, a monthly check that compares Meta's numbers with the outside world, and a quarterly review that revisits structure and targets. The point of fixing them is that most accidental edits come from looking at numbers at random moments. `[I]` (why: [12, 2.6](12-playbooks.md), [11-diagnostics, 2.13](11-diagnostics.md))

#### Daily: the 5-minute fault check

Look at yesterday and today so far, never at cost per result as a verdict. Today's conversions are incomplete because off-Meta conversions are reported on the date they happened and Insights keep filling in. `[M]` (why: [10-measurement, 2.4](10-measurement.md))

1. Spend against plan for each campaign (roughly on plan; a day may spend up to 75% above the daily budget, with the week capped at 7 × the daily budget). `[M]` (why: [01-system-model, 2.6](01-system-model.md))
2. Status at all three levels (campaign, ad set, ad): any "Rejected", "Update required", error or "Limited by account spending limit". `[M]` (why: [11-diagnostics, 2.3](11-diagnostics.md))
3. Payment and account notices in Business Support Home. `[M]` (why: [11-diagnostics, 2.9](11-diagnostics.md))
4. Events arriving: today's count of the optimised event is not zero and is not wildly different from the same hour yesterday; for the shop, the store's order count for the same hours. `[I]` (why: [02-signals, 2.17](02-signals.md))
5. Cost per result not several times normal over the day. If it is, suspect measurement before the market. `[I]` (why: [11-diagnostics, 2.2](11-diagnostics.md))

Stop there. If something is wrong, open an incident record (template 3) and go to the playbook in [2.9](#29-incident-playbooks). Do not edit anything that is not a fault.

Sources: rulings.md (sections 1 and 2); modules 01-system-mo (2.6); 02-sign (2.17); 10-measurem (2.4); 11-diagnost (2.2, 2.3, 2.9).

#### Weekly: the review

Follow [12, 2.6](12-playbooks.md) in full: same day, last seven complete days after the last significant edit, account snapshot, reconciliation, the four-part decomposition, ad set status against 50 results, creative labels, marginal cost after any budget step, and one grouped decision written in the log. The review sheet (template 2) is the form of it. `[I]`

Sources: rulings.md (sections 1 and 2); modules 12-playbo (2.6).

#### Monthly

| Check | What to do | Reason |
|---|---|---|
| Reconciliation | Compare the month's Meta results with the store, the CRM or the measurement partner; update the gap table and read its trend, not its size | Meta sets no acceptable gap; a gap that drifts means a counting change `[M]` `[I]` ([10, 2.10](10-measurement.md)) |
| Lead and subscriber quality | Cohort by week (the leads or trials that arrived in one week, followed together): qualified share and signed share of leads; paid share of trials | Cost per result at the form or the trial is not the business result `[I]` ([08, 2.6](08-leads-messaging.md), [09, 2.4](09-app.md)) |
| Creative audit | List ads by spend and age; check labels and the share of spend in the oldest ads | Fatigue shows first in CTR and frequency `[M]` `[I]` ([06, 2.8](06-creative.md)) |
| Account quality | Read Business Support Home for notices, the payment history, admins and two-factor status | Restrictions have documented triggers `[M]` ([13, 2.9](13-policy-privacy.md)) |
| Policy and terms | Read the ads rules that touch your copy, and Meta's current terms page (as of 30 November 2026 the October 2026 update to the ad terms is on hold, outcome unknown) | Rules change and the advertiser answers for the ads `[M]` ([13, 2.10](13-policy-privacy.md)) |
| API and tools | Read the API changelog for version retirements and field changes; confirm each tool you use still works on a supported version | Old versions are blocked or retired on dated schedules `[M]` ([03, 2.4](03-campaign-structure.md), [15, section 2](15-sources-changelog.md)) |
| Reporting definitions | Note any change to attribution windows or definitions (7-day and 28-day view windows returned no data from 12 January 2026; click-through counted link clicks only from March 2026) | A definition change moves the numbers without moving the business `[M]` ([10, 2.2](10-measurement.md)) |

Sources: rulings.md (sections 1 and 2); modules 03-campaign-struct (2.4); 06-creat (2.8); 08-leads-messag (2.6); 09- (2.4); 10-measurem (2.2, 2.10); 13-policy-priv (2.9, 2.10); 15-sources-change (section 2).

#### Quarterly

1. **Structure review.** Re-run the volume test (weekly budget ÷ (cost per result × 50)) against actual costs and compare with the number of ad sets; merge ad sets that cannot reach 50 results a week. *Why:* costs and budgets drift, and Meta's position is to consolidate. `[M]` `[I]` (why: [03-campaign-structure, 2.6](03-campaign-structure.md))
2. **Incrementality.** Run or read the experiment of phase 8; enter the result in the targets. `[M]` (why: [10-measurement, 2.7](10-measurement.md))
3. **Targets reset.** Recompute break-even and target from measured margins and rates (phase 0), and write the new numbers with the old beside them. `[I]` (why: [00-foundations, 2.8](00-foundations.md))
4. **Trees.** Read each "Revisit this tree if..." line and decide yes or no in a decision record (template 4). `[I]`

Sources: rulings.md (sections 1 and 2); modules 00-foundati (2.8); 03-campaign-struct (2.6); 10-measurem (2.7).

#### Copy-ready templates

**Template 1: change-log entry** (an agency's six-column log, extended with two fields added for this module `[P]` `[I]`)

```
CHANGE LOG ENTRY
Date and time:        2026-__-__ __:__ (account time zone)
Campaign / ad set:    <exact names>
Who:                  <name>
Change:               <what was changed: from -> to>
Trigger (data):       <the numbers or event that caused it, with the window>
Expected outcome:     <what should move, by how much, by when>
Significant edit?:    yes / no / unsure   (Meta's list: targeting, creative, optimisation
                      event, new ad, pause of 7+ days, bid strategy, large budget or goal change)
Learning restart expected until: <date>
Review date:          <date>
Actual outcome:       <filled in on the review date>
Linked incident / decision: <ids>
```

**Template 2: weekly review sheet** (the sequence of [12, 2.6](12-playbooks.md))

```
WEEKLY REVIEW - week of <date>   Reviewer: <name>   Window: <7 complete days after last edit>
1 Account snapshot:   spend vs plan __%   status/errors __   payment __   restrictions __
2 Reconciliation:     Meta results __  | store/CRM/partner __  | ratio __  (last week __)
3 Decomposition:      CPM __ (last __)  link CTR __ (__)  conv. rate __ (__)  order value or quality __ (__)
                      cost per result __ (__)   ROAS or value per result __ (__)
4 Ad sets:            name | results this week | vs 50 | status | days since last edit
5 Creative:           labels __   frequency (same window) __   oldest ad age __
6 Marginal cost:      (new spend - old spend) / (new results - old results) = __   vs break-even __
7 Market context:     season / promotion / known Meta change __
8 DECISION (one grouped edit or "none"): ________   Logged as change-log id __   Next review __
```

**Template 3: incident record**

```
INCIDENT RECORD  id: INC-<yyyymmdd>-<n>
Detected:             <date/time>   By: daily check / weekly review / alert / other
Symptom:              <what was seen, with numbers and window>
Playbook used:        <number in 2.9>
First check and result: <what was checked first and what it showed>
Cause found:          <cause, or "not found">   Evidence: <screens, exports>
Action taken:         <what, when, by whom>   Logged as change-log id __
Cost estimate:        spend affected __   results lost __   (state the method)
Prevention:           <what changes so it does not recur>
Closed:               <date>   Reviewed at monthly check: yes/no
```

**Template 4: decision record**

```
DECISION RECORD  id: DEC-<n>   Date: ____
Question:             <e.g. "Add a cost per result goal?">
Options considered:   A ... / B ... / C ...
Evidence for each:    <module and sub-section, with tag [M]/[P]/[S]/[I]>
Decision:             <option chosen>
Why this and not the others: <one or two sentences>
What would make us change it (revisit if...): <concrete evidence>
Review date:          ____   Outcome on review: ____
```

Sources: rulings.md (sections 1 and 2); modules 12-playbo (2.6).

### 2.9 Incident playbooks

Twenty-five incidents, each in the same six lines: what you see, the first check, the likely causes in the order of how cheap they are to rule out, what to do, how to stop it recurring, and where the mechanism is explained. All of them follow the general order of [12, 2.10](12-playbooks.md): name the change, check the measurement, check whether the account can run, then decompose. Steps that change nothing in the account come before steps that do. Numbers in the examples are the invented figures of the shop, the cleaning company and the app. `[I]`

| # | Incident | Applies to | # | Incident | Applies to |
|---|---|---|---|---|---|
| 1 | Tracking breaks after a site, theme or app release | all | 13 | CPM surge | all |
| 2 | Deduplication fails (Meta reports more than the store) | shop, app | 14 | Creative fatigue | all |
| 3 | Match quality or coverage drops | all | 15 | Attribution setting or a definition changes | all |
| 4 | Catalog feed errors, match rate drops | shop | 16 | Lead quality collapses | cleaning |
| 5 | Ad disapproval | all | 17 | CRM upload rejected or poorly matched | cleaning |
| 6 | Account or ad account restriction | all | 18 | App postbacks delayed or missing (iOS) | app |
| 7 | Payment failure | all | 19 | Measurement partner and Meta disagree | app, shop |
| 8 | Under-delivery: cost goal too tight | all | 20 | Advantage+ label lost after an exclusion | shop, app |
| 9 | Under-delivery: audience too narrow | all | 21 | API version retirement breaks a tool | all |
| 10 | Spend above the daily budget | all | 22 | Special ad category misdeclared | all |
| 11 | "Learning limited" | all | 23 | Budget increase did not scale | all |
| 12 | Sudden cost-per-result spike | all | 24 | Unplanned learning restart | all |
| 25 | Standard Purchase drifts above a custom order event or the store's orders | shop | | | |

#### 1. Tracking breaks after a site, theme or app release
- **Symptom:** Meta-reported purchases, leads or trials fall sharply from one day while store, CRM or partner counts do not; the ratio of Meta to outside count drops (shop: from about 1.12 to under 0.9); cost per result spikes with CPM and CTR flat.
- **First check:** Events Manager: counts of the event by source (browser, server) day by day; place a test order or test lead. `[M]` (why: [02-signals, 2.17](02-signals.md))
- **Likely causes:** the browser event no longer fires after a theme or checkout change; the server event stopped; an event name or the `value` and `currency` parameters changed; a consent banner now blocks the tag; an app release renamed an event.
- **Action:** restore the event, confirm with a test, write the broken dates in the log, and make no campaign edit because of the dip (it is measurement, not demand). Do not read those days in the decomposition. `[I]`
- **Prevention:** repeat the phase 1 acceptance tests after every site, theme, checkout or app release; daily check item 4.
- **Link:** [02-signals, 2.2 and 2.6](02-signals.md); [11-diagnostics, 2.2](11-diagnostics.md).

#### 2. Deduplication fails (Meta reports more than the store)
- **Symptom:** the ratio of Meta to outside count jumps (shop: 1.12 to 1.49) and cost per result looks too good (USD 23.86 reported against about USD 31.82 true).
- **First check:** compare the event name and event ID sent by the browser and by the server for the same order; look at event coverage. `[M]` (why: [02-signals, 2.10 and 2.11](02-signals.md))
- **Likely causes:** event ID missing or in a different format on one side after an integration update; event names that differ in spelling or case; the same event sent by two senders (an app's SDK and its measurement partner). Meta treats two events as one only with the same name and ID within 48 hours.
- **Action:** align name and ID, wait for the 48-hour window to pass, mark the affected days, and do not use that week to justify a scaling step.
- **Prevention:** acceptance test of the deduplication row; weekly reconciliation (it is the check that found this in the simulated shop).
- **Link:** [02-signals, 2.10](02-signals.md); [10-measurement, 2.10](10-measurement.md).

#### 3. Match quality or coverage drops
- **Symptom:** Event Match Quality falls below 6.0 (developer pages) or event coverage below 75% for the optimised event; attributed results thin out slowly.
- **First check:** which customer parameters arrive with the event (email and click ID are Meta's highest tier; phone, browser ID and others are medium; the 2026 best-practice page also stresses IP address and user agent). `[M]` (why: [02-signals, 2.8 and 2.11](02-signals.md))
- **Likely causes:** the form or checkout stopped collecting email or phone; hashing broken; the click ID lost in a redirect; consent choices reducing what may be sent; a gateway or partner setting changed.
- **Action:** restore the parameters, send click ID and browser ID from the server event, re-check after a day.
- **Prevention:** a weekly look at both numbers; keep the parameter list in the build sheet.
- **Link:** [02-signals, 2.8 and 2.11](02-signals.md).

#### 4. Catalog feed errors and a match-rate drop
- **Symptom:** catalog ads show fewer products or none; match rate falls from the 90%-or-higher band to "could be improved" (75% to under 90%) or "very low" (under 75%).
- **First check:** Commerce Manager: the last upload summary (feed level), then item issues, then policy status. `[M]` (why: [07-catalog-commerce, 2.3](07-catalog-commerce.md))
- **Likely causes:** the feed file moved or could not be fetched (feed-level error); required fields missing; item IDs in the events differ from feed IDs or `content_type` is wrong; edited titles, descriptions or images sent items back to review (price and availability changes do not); out-of-stock items archived instead of marked out of stock.
- **Action:** clear feed-level errors first, then item errors, then warnings; fix the IDs in the events; re-save or re-upload the file; check again after the next scheduled fetch. `[M]` `[I]`
- **Prevention:** compare event IDs with feed IDs after any theme or app change; hourly or daily fetch; read diagnostics weekly.
- **Link:** [07-catalog-commerce, 2.3 and 2.4](07-catalog-commerce.md).

#### 5. Ad disapproval
- **Symptom:** an ad shows "Rejected" and stops delivering; sometimes an email.
- **First check:** the reason in Business Support Home; then the copy, the image and the destination page (the page is reviewed too). `[M]` (why: [13-policy-privacy, 2.8](13-policy-privacy.md))
- **Likely causes:** copy that asserts or implies a personal attribute of the viewer; deceptive pricing or claims; a landing page that does not match the ad; a rule for health and wellness offers (18+ targeting); a missing special ad category.
- **Action:** if the ad truly breaches a rule, edit it (it is reviewed again automatically); if the rejection looks wrong, request a review (Meta aims to decide within 48 hours). Do not delete a rejected ad to remove it (it may remove the ability to request review) and do not resubmit identical ads. Repeated violations can restrict the account.
- **Prevention:** upload ads days before use; check copy against the personal-attributes rule; keep the landing page consistent.
- **Link:** [13-policy-privacy, 2.8](13-policy-privacy.md); [00-foundations, 2.10](00-foundations.md).

#### 6. Account or ad-account restriction
- **Symptom:** a banner or email says an account, Page or portfolio is restricted; ads are disabled.
- **First check:** Business Support Home: which layer (business portfolio, ad account, Page, personal profile) and what the notice says. `[M]` (why: [13-policy-privacy, 2.9](13-policy-privacy.md))
- **Likely causes:** policy violations; unusual payment activity or failed payments; a compromised asset; two-factor requirements not met.
- **Action:** follow the documented route: account overview, the account, "What you can do" (confirm identity, verification, secure the account, request a review; only an admin can); typical review time 48 hours. Do not open a replacement account or move assets: that is itself a violation. A disabled account not reinstated within six months may forfeit unused prepaid funds where the law allows.
- **Prevention:** two-factor authentication for all admins; a healthy payment method; clean ads; a named second admin.
- **Link:** [13-policy-privacy, 2.9](13-policy-privacy.md); [11-diagnostics, 2.9](11-diagnostics.md).

#### 7. Payment failure
- **Symptom:** impressions go to zero while campaigns read "Active"; billing shows an unsettled or failed charge.
- **First check:** Billing and payments: the failed and pending tabs and the account spending limit. `[M]` `[P]` (why: [11-diagnostics, 2.9](11-diagnostics.md))
- **Likely causes:** card expired, declined, not verified or without funds; the spending limit reached; the method not connected to the phone that receives one-time codes.
- **Action:** pay the amount due or add funds; Meta then resumes active and scheduled ads and tries to make up lost time, which is an attempt and not a guarantee. If delivery was off for seven days or more, expect a learning phase again, because a pause of that length is a significant edit (Meta's list names ad sets; applying it to a billing stop is a reading, not Meta's). `[M]` `[I]`
- **Prevention:** a second payment method; calendar the card expiry; raise the spending limit before a peak week; daily check item 3.
- **Link:** [11-diagnostics, 2.9](11-diagnostics.md); [00-foundations, 2.9](00-foundations.md).

#### 8. Under-delivery: cost goal too tight
- **Symptom:** spend runs at 50% to 60% of budget; results fall; CPM, CTR and conversion rate are unchanged. The shop's week 9 in [2.10](#210-three-simulated-six-month-projects).
- **First check:** the date and size of the last change to the bid strategy or goal amount. `[M]` (why: [04-bidding-budget, 2.2.7](04-bidding-budget.md))
- **Likely causes, cheapest first:** the cost per result goal below what winning currently costs; a ROAS goal above what is being achieved; a daily budget under 5 × the goal; a bid cap that is too low.
- **Action:** raise the goal to 10% to 20% above the average cost of the last 30 days (Meta's starting value) or return to highest volume; change nothing else that week. A goal is an average target Meta does not guarantee. `[M]` (why: [04-bidding-budget, 2.2.3 and 2.2.7](04-bidding-budget.md); [11-diagnostics, 2.7](11-diagnostics.md))
- **Prevention:** start every goal from history, not from the target.
- **Link:** [04-bidding-budget, 2.2.3, 2.2.6 and 2.2.7](04-bidding-budget.md).

#### 9. Under-delivery: audience too narrow or controls too tight
- **Symptom:** spend under budget with a rising CPM and a high frequency; the status does not show a fault.
- **First check:** the hard limits on the ad set: location, minimum age, exclusions, placement exclusions, language. `[M]` (why: [05-audiences, 2.2 and 2.3](05-audiences.md); [11-diagnostics, 2.3](11-diagnostics.md))
- **Likely causes:** a small location set; long customer-list exclusions; stacked exclusions; Advantage+ audience switched to the original options with narrow detailed targeting; a placement exclusion that removes volume.
- **Action:** keep only the limits you need; treat custom audiences, lookalikes and interests as suggestions, which the system goes beyond when it predicts better results; make one change and wait a week. `[M]`
- **Prevention:** the build sheet states a reason for every hard limit.
- **Link:** [05-audiences, 2.2, 2.3 and 2.8](05-audiences.md).

#### 10. Spend above the daily budget
- **Symptom:** a day spends well above the daily budget (for a USD 300 budget up to USD 525, which is 300 × 1.75).
- **First check:** the weekly total (Sunday to Saturday) against 7 × the daily budget. `[M]` (why: [01-system-model, 2.6](01-system-model.md))
- **Likely causes:** Meta's daily flexibility, up to 75% above the daily budget on one day with the week capped at 7 × the daily budget (since 8 October 2025, rolling out gradually). It is not a fault.
- **Action:** none if the week is within 7 × daily. If the week exceeds it, check for a lifetime budget, overlapping campaigns on the same account, or a recent budget edit, then ask support.
- **Prevention:** plan cash by the week, not the day. A figure of 25% circulates in some answers; Meta's current page gives 75%.
- **Link:** [01-system-model, 2.6](01-system-model.md); [04-bidding-budget, 2.6.1](04-bidding-budget.md).

#### 11. "Learning limited"
- **Symptom:** the Delivery column shows "Learning limited" for an ad set.
- **First check:** results per week for the ad set against about 50, and how many ad sets share the budget. `[M]` (why: [11-diagnostics, 2.6](11-diagnostics.md); [01-system-model, 2.7](01-system-model.md))
- **Likely causes:** a budget below 7.1 × the cost per result a day; too many ad sets; an optimisation event that is too rare; repeated significant edits; a narrow audience.
- **Action:** Meta's options are more budget, fewer ad sets, or a more frequent event. The third has a cost: the system finds people likely to do the event you ask for, not the one you want. The fourth option is to accept the status knowingly and judge on cost per result; the status is not a penalty. `[M]` `[I]`
- **Prevention:** the volume test in phase 0 and again each quarter.
- **Link:** [01-system-model, 2.7](01-system-model.md); [04-bidding-budget, 2.6.5](04-bidding-budget.md).

#### 12. Sudden cost-per-result spike
- **Symptom:** cost per result rises sharply over days (several times normal on day 3 of a launch is common).
- **First check:** reconcile with the outside record before anything else; then read the dated reporting changes. `[M]` `[I]` (why: [11-diagnostics, 2.2](11-diagnostics.md))
- **Likely causes:** a tracking break (1) or deduplication fault (2); a payment or status fault (7); a learning restart from an edit (24); a definition change (15); a dearer market (13); fatigue (14); a conversion-rate fall on the site.
- **Action:** follow [12, 2.10](12-playbooks.md) in order and edit nothing until step 8; at 25 results a week one result moves cost about 4%, so small counts are noise. `[I]`
- **Prevention:** a stored reference week with the four-part decomposition.
- **Link:** [11-diagnostics, 2.1, 2.4 and 2.14](11-diagnostics.md).

#### 13. CPM surge
- **Symptom:** CPM up 20% or more with link CTR and conversion rate flat; cost per result up by the same ratio.
- **First check:** the decomposition ratio, then the calendar (peak season) and your own log for edits in the last week. `[I]` (why: [11-diagnostics, 2.1 and 2.11](11-diagnostics.md))
- **Likely causes:** seasonal competition (a vendor panel of more than 1,000 accounts, 2024, reports CPM peaking in November and dropping in mid-December `[P]`; other panels use different samples and cannot be merged); a learning restart; a change of placement mix.
- **Action:** if no edit explains it, hold. Decide in advance whether to accept a thinner margin or cut budget; do not cut below the budget at which the ad set falls under 50 results a week. Do not launch new ads in the middle of the peak. `[M]` `[I]`
- **Prevention:** the peak plan names the accepted loss; judge after the peak on actual acquisition cost.
- **Link:** [01-system-model, 2.13](01-system-model.md); [11-diagnostics, 2.11](11-diagnostics.md); [12, 2.9](12-playbooks.md).

#### 14. Creative fatigue
- **Symptom:** a "Creative limited" or "Creative fatigue" label; link CTR falls first, frequency rises, CPM stays flat.
- **First check:** that signature over the same window. If CPM, CTR and conversion rate are steady while cost rises, fatigue is not the explanation. `[M]` `[I]` (why: [06-creative, 2.8](06-creative.md))
- **Likely causes:** the same ads for many weeks; a narrow audience; one concept carrying most of the spend.
- **Action:** add an ad with a materially different image or video and keep the original active; widen the audience; do not pause the fatigued ad. Frequency ceilings (2.5 to 3.0 and others) are practitioners' options, not Meta's. `[M]` `[E]` `[P]`
- **Prevention:** the weekly batch of phase 6 and a monthly creative audit.
- **Link:** [06-creative, 2.8](06-creative.md); [11-diagnostics, 2.8](11-diagnostics.md).

#### 15. Attribution setting changed, or Meta changes a definition
- **Symptom:** a step change in results on one date with no change in spend, creative or tracking; the ratio of Meta to outside count moves.
- **First check:** the change log for any edit of the attribution setting; then Meta's dated changes: 7-day and 28-day view windows return no data since 12 January 2026; click-through counts link clicks only and other interactions moved to engage-through (rollout from 3 March 2026, varying by account). `[M]` (why: [10-measurement, 2.2](10-measurement.md))
- **Likely causes:** a person changed the setting; the redefinition reached your account; a script reads a removed window.
- **Action:** compare only periods with the same definition; use "Compare attribution settings" to see the old basis; do not change the setting mid-flight; record the date in the log and in the reconciliation table. `[M]` `[I]` (why: [10-measurement, 2.5](10-measurement.md))
- **Prevention:** monthly check of Meta's changes; a fixed judging setting from phase 0.
- **Link:** [10-measurement, 2.2, 2.4 and 2.5](10-measurement.md).

#### 16. Lead quality collapses
- **Symptom:** cost per lead steady or lower while the qualified share falls (cleaning company: 50% to 27%); sales say the leads are poor.
- **First check:** cohort by week (qualified share by the week the lead arrived), then the median time to first call. `[I]` (why: [08-leads-messaging, 2.6 and 2.11](08-leads-messaging.md))
- **Likely causes, cheapest first:** slow follow-up or no sales capacity; a form made easier (a more-volume form instead of a higher-intent form); a new offer that attracts the wrong people; optimising for the lead rather than a later stage; fake leads (reported by a vendor, not confirmed by any Meta page). `[M]` `[P]`
- **Action:** fix the process first; revert the form change; judge on cost per qualified lead (cost per lead ÷ qualified share); move to the qualified-leads goal when every documented requirement is met. `[M]` `[I]` (why: [08-leads-messaging, 2.3 and 2.5](08-leads-messaging.md))
- **Prevention:** a weekly cohort table; follow-up speed in the review sheet.
- **Link:** [08-leads-messaging, 2.3, 2.5, 2.6 and 2.11](08-leads-messaging.md); [12, 2.3](12-playbooks.md).

#### 17. CRM upload rejected or poorly matched
- **Symptom:** stage events are rejected or only a minority of leads match (cleaning company: 38%, against the 60% Meta's requirements list for the qualified-leads goal).
- **First check:** open ten CRM records and read the Meta lead ID: 15 to 17 digits, intact. `[M]` (why: [08-leads-messaging, 2.5](08-leads-messaging.md))
- **Likely causes:** the ID passed through a spreadsheet step and became a rounded or exponent number; the ID not stored for leads that arrived by webhook; timestamps outside the allowed range; events sent to a different dataset; a batch with an invalid event (Meta's pages differ on whether the whole batch is then discarded, so test).
- **Action:** store the ID as text, re-send, check match after a day; do not change the dataset during learning. `[M]` `[I]` (why: [02-signals, 2.14](02-signals.md))
- **Prevention:** an acceptance test with ten real leads before the first upload.
- **Link:** [02-signals, 2.14](02-signals.md); [08-leads-messaging, 2.5](08-leads-messaging.md).

#### 18. App postbacks delayed or missing (iOS)
- **Symptom:** the iOS ad set shows few results for the last days, then the numbers fill in; the cost per result looks high on day 3 and normal on day 9.
- **First check:** which measurement method the campaign uses (SKAdNetwork or Aggregated Event Measurement) and the event's age. `[M]` (why: [09-app, 2.5 and 2.6](09-app.md))
- **Likely causes:** SKAdNetwork postbacks arrive after a randomised delay (described by third parties as 24 to 48 hours for the first window and 24 to 144 hours for the others); Ads Manager reports only the first postback that carries a fine value; small campaigns fall into low privacy tiers that carry less; an event not configured within the 63-event limit; an SDK version below the requirement. The 24 to 48 and 24 to 144 hour figures are third-party descriptions `[P]`; Meta's page states only "at least 24 hours"; the postback, privacy-tier and 63-event facts are Meta's `[M]`.
- **Action:** judge iOS on a window that has had time to fill (seven days at the least); never cut budget on three days of iOS data; compare with the measurement partner. `[I]`
- **Prevention:** the verdict dates for iOS are set later than for Android.
- **Link:** [09-app, 2.5, 2.6 and 2.7](09-app.md); [10-measurement, 2.4](10-measurement.md).

#### 19. Measurement partner and Meta disagree
- **Symptom:** the partner reports 340 trials in a week, Meta 292 (ratio 1.16).
- **First check:** attribution window of each event on each side; whether both the SDK and the partner send the same event. `[M]` (why: [09-app, 2.8](09-app.md))
- **Likely causes:** different windows and credit rules; view-through and engage-through credit; SKAdNetwork delay and thresholding; duplicate events; cross-device installs that a partner can attribute and a link cannot.
- **Action:** choose one judging source (phase 0), keep the ratio in the reconciliation table, and act only on movement in the ratio. Meta says the two can differ because windows differ per event. `[M]` `[I]`
- **Prevention:** decide the judge before launch; align event definitions in both tools.
- **Link:** [09-app, 2.8](09-app.md); [10-measurement, 2.10](10-measurement.md).

#### 20. Advantage+ label lost after an exclusion
- **Symptom:** a campaign that was labelled Advantage+ no longer is.
- **First check:** which of the three automations is off: campaign budget, audience, placements. `[M]` (why: [03-campaign-structure, 2.4](03-campaign-structure.md))
- **Likely causes:** a placement exclusion (it turns the label off); a switch to ad set budgets; the original audience options chosen.
- **Action:** first check whether the account still offers ad-set placement selection for this objective: Meta is removing it for Sales, Leads and App promotion in a gradual 2026 rollout, and exclusions may then exist only at account level `[M]` ([03-campaign-structure, 2.4](03-campaign-structure.md)); then decide whether the exclusion is worth it; the campaign still runs as a manual campaign and nothing is penalised. Check the "Allow limited spending to excluded placements" setting: when it is on, up to 5% of budget may still go to an excluded placement. `[M]` (why: [03-campaign-structure, 2.8](03-campaign-structure.md))
- **Prevention:** record the reason for any exclusion in the build sheet.
- **Link:** [03-campaign-structure, 2.4 and 2.8](03-campaign-structure.md).

#### 21. API version retirement breaks a tool
- **Symptom:** a dashboard, script or connector returns errors, empty rows or stale numbers.
- **First check:** the API version the tool uses, against Meta's changelog. `[M]` (why: [03-campaign-structure, 2.4](03-campaign-structure.md); [15-sources-changelog, 2](15-sources-changelog.md))
- **Likely causes:** a retired version; a removed field (7-day and 28-day view windows return no data since 12 January 2026; most "unique" metrics removed on 30 October 2024); a legacy campaign type blocked in stages (v24.0 on 8 October 2025, v25.0 on 18 February 2026, v26.0 on 29 July 2026).
- **Action:** upgrade the tool or its version, check each field against the new reference, and fill the gap by hand from Ads Manager exports. Do not trust a number the tool returns until it reconciles. `[M]` `[I]`
- **Prevention:** monthly changelog check; list every tool and its version in the account sheet.
- **Link:** [03-campaign-structure, 2.4](03-campaign-structure.md); [15-sources-changelog, 2](15-sources-changelog.md).

#### 22. Special ad category misdeclared
- **Symptom:** an ad is rejected for a category reason, or targeting options you expected are missing.
- **First check:** read the offer against the four categories: financial products and services, employment, housing, social issues, elections or politics. `[M]` (why: [13-policy-privacy, 2.2](13-policy-privacy.md))
- **Likely causes:** a new offer that touches a category (for example the cleaning company adding a financing offer through a lender); a category declared in one campaign and not in another.
- **Action:** declare the category on the campaign and accept the limits: for example age, gender and postcode targeting are unavailable and some lookalike and detailed options are removed. A declared category is not a penalty. `[M]` (why: [05-audiences, 2.9](05-audiences.md))
- **Prevention:** the phase 2 category check repeated whenever an offer changes.
- **Link:** [13-policy-privacy, 2.2](13-policy-privacy.md).

#### 23. Budget increase did not scale
- **Symptom:** spend rose by 10% and results barely moved (shop: spend +USD 210 a week, purchases +4, so USD 52.50 each).
- **First check:** the marginal cost, (new spend − old spend) ÷ (new results − old results), against break-even. `[I]` (why: [11-diagnostics, 2.12](11-diagnostics.md))
- **Likely causes:** the step restarted learning; the cheapest results were already taken (the system buys cheapest first); rising frequency or fatigue; a dearer market; noise (four results is inside the noise of a 66-result week).
- **Action:** hold one more full week and compare two-week marginal cost; step back if it stays above break-even. `[M]` `[I]` (why: [04-bidding-budget, 2.8](04-bidding-budget.md))
- **Prevention:** one change per step; judge on weekly averages; no step before the ad set is out of learning.
- **Link:** [12, 2.8](12-playbooks.md); [11-diagnostics, 2.12](11-diagnostics.md).

#### 24. Unplanned learning restart
- **Symptom:** an ad set returns to "Learning" with no planned edit; cost per result rises for a week.
- **First check:** the change log, then any edits made by tools, partners or accepted recommendations. `[M]` `[I]` (why: [01-system-model, 2.7](01-system-model.md); [13-policy-privacy, 2.10](13-policy-privacy.md))
- **Likely causes:** someone changed targeting, creative, the optimisation event or the bid strategy; added an ad; paused for seven days or more; made a large budget or goal change; an automatic feature or recommendation applied a change.
- **Action:** make no further edit; let the ad set finish learning; write the incident; judge the next full week after it ends. `[M]`
- **Prevention:** one person edits; every edit is logged; review which automatic features and recommendations are on, because the advertiser pays for and answers for the ads. `[I]`
- **Link:** [01-system-model, 2.7](01-system-model.md); [12, 2.5](12-playbooks.md).

#### 25. Meta's standard Purchase drifts above a custom order event (or the store's orders)
- **Symptom:** the standard Purchase count in Ads Manager runs above a custom event that fires on a later step (for example "order confirmed"), or above the store's own order count, and the gap widens or differs by day.
- **First check:** Events Manager, by source: which events arrive from the browser and which from the server, and for each its name and event ID; the Event Deduplication and Event coverage tabs; then in Ads Manager use Compare attribution settings to see whether the gap changes between windows; then check on which step the standard Purchase fires (the order form, the thank-you page or the confirmed order). `[M]` (why: [02-signals, 2.10 and 2.11](02-signals.md); [10-measurement, 2.5](10-measurement.md))
- **Likely causes:** Purchase fires on a different, earlier step than the custom event (the order form submit rather than the confirmed order); browser and server events with different IDs counted twice; the attribution setting counts view-through or engagement conversions that the shop cannot see; in a cash-on-delivery market, placed orders that were later refused or cancelled, which Meta documents no way to reverse ([10-measurement, 2.13](10-measurement.md)); test events left in production.
- **Action:** align the Purchase with the step that means a real order, or optimise on the custom event if it arrives in time; fix IDs and names; record the gap as a weekly ratio and compare placed with kept orders. Make no campaign edit because of the gap alone. `[I]`
- **Prevention:** repeat the acceptance test of the deduplication row after each checkout change; keep a weekly paid-attributed versus total orders comparison; define in the project log which step counts as "an order".
- **Link:** [02-signals, 2.10 and 2.18](02-signals.md); [10-measurement, 2.10 and 2.13](10-measurement.md).

Sources (incident 25): T14 official#F1–F2, F16, F30–F35; practitioner#F8–F13.

Sources: rulings.md (sections 1 and 2); modules 00-foundati (2.9, 2.10); 01-system-mo (2.6, 2.7, 2.13); 02-sign (2.2, 2.6, 2.8, 2.10, 2.11, 2.14, 2.17); 03-campaign-struct (2.4, 2.8); 04-bidding-bud (2.2.3, 2.2.6, 2.2.7, 2.6.1, 2.6.5, 2.8); 05-audien (2.2, 2.3, 2.8, 2.9); 06-creat (2.8); 07-catalog-comme (2.3, 2.4); 08-leads-messag (2.3, 2.5, 2.6, 2.11); 09- (2.5, 2.6, 2.7, 2.8); 10-measurem (2.2, 2.4, 2.5, 2.10); 11-diagnost (2.1, 2.2, 2.3, 2.4, 2.6, 2.7, 2.8, 2.9, 2.11, 2.12, 2.14); 12-playbo (2.3, 2.5, 2.8, 2.9, 2.10); 13-policy-priv (2.2, 2.8, 2.9, 2.10); 15-sources-change.

### 2.10 Three simulated six-month projects

Each project below runs 26 weeks with the same discipline: the phases of [2.7](#27-the-project-in-phases), the cadence of [2.8](#28-operating-cadence) and the playbooks of [2.9](#29-incident-playbooks). They are written to show decisions, not results. Every number is invented `[I]` and recomputed here: cost per result is spend ÷ results, ROAS is value ÷ spend, "margin" is gross profit minus spend (for the shop and the cleaning company) or the value of the results minus spend (for the app). Nothing in them is a forecast, a benchmark or a claim about how Meta performs. Each project contains at least one bad decision that is caught and reversed, because that is how real projects go. Each decision cites the rule it follows: a phase or an incident of this module, rule N of [2.11](#211-rules-that-keep-a-project-smooth), or a procedure in [12](12-playbooks.md) or a module explaining the reason.

#### Project 1: the shop (Sales)

**Starting point.** The home-goods shop of [12, 2.11](12-playbooks.md): average order value USD 80, gross margin 45%, so gross profit USD 36 per order, break-even cost per purchase USD 36 (ROAS 2.22), target USD 30 (ROAS 2.67), budget USD 9,000 a month or USD 300 a day. One campaign, one ad set, Advantage+ campaign budget, Advantage+ audience, Advantage+ placements, highest volume, four ads, Pixel plus Conversions API through a partner integration, 400 products in a catalog that is connected but not used for the first campaign. Weeks 1 to 4 are exactly those of the worked plan in module 12. For placing the peak, week 1 is taken to start on Monday 1 June 2026, so that week 26 is Black Friday week (Black Friday was 27 November 2026); the calendar is a device and nothing here happened. The usual store-to-Meta gap is a ratio of Meta-reported purchases to store orders carrying the Meta UTM tags of about 1.12, stable. `[I]`

| Week | Spend (USD) | Results (purchases) | Cost per result (USD) | Key event | Decision and rule followed |
|---|---|---|---|---|---|
| 1 | 2,100 | 48 | 43.75 | Launch; test order arrived; status "Learning" | Faults only; no edit (rule 3; [12, 2.5](12-playbooks.md)) |
| 2 | 2,100 | 62 | 33.87 | Day-14 verdict: out of learning, below break-even | Hold; no cost goal yet (phase 5; [12, 2.11](12-playbooks.md)) |
| 3 | 2,100 | 66 | 31.82 | Second clean week; reference week stored | Plan one +10% step (phase 7; rule 8) |
| 4 | 2,310 | 70 | 33.00 | Budget 300 to 330 a day; marginal cost 52.50 | Hold one more week (rule 5; [12, 2.11](12-playbooks.md)) |
| 5 | 2,310 | 68 | 33.97 | Two-week marginal cost 70.00, above break-even | Step back to 300 (rule 9; incident 23) |
| 6 | 2,100 | 65 | 32.31 | Back at the week-3 level | Hold; schedule creative batch 1 (phase 6; rule 18) |
| 7 | 2,100 | 67 | 31.34 | Best week of the quarter | Hold; batch goes in on Monday (rule 18) |
| 8 | 2,100 | 64 | 32.81 | Batch 1: two new concepts, one grouped edit | No verdict this week (rule 5) |
| 9 | 1,450 | 40 | 36.25 | Owner adds a cost per result goal of USD 30; spend about 55% of plan on Monday and Tuesday | Wednesday: goal removed, back to highest volume (incident 8; rule 7) |
| 10 | 2,040 | 55 | 37.09 | Second learning restart; cost of the mistake about USD 550 | Hold; no edits (rule 3) |
| 11 | 2,100 | 64 | 32.81 | Out of learning again | Write the decision record: no goal (template 4) |
| 12 | 2,100 | 64 (52 reported) | 32.81 (40.38 reported) | Wednesday: order-confirmation page replaced; browser and server events lost for 3 days | Restore events; no campaign edit; days marked (incident 1; rule 1) |
| 13 | 2,100 | 63 | 33.33 | Post-fix reconciliation back to 1.12 | Hold (rule 2) |
| 14 | 2,100 | 66 | 31.82 | Lift-study eligibility checked: about 270 purchases a month, below 500 | Not eligible; record why (phase 8; rule 24) |
| 15 | 2,100 | 66 (88 reported) | 31.82 (23.86 reported) | Partner app update changes server event IDs; duplicates for about 5 days | Found in the week-16 review (incident 2) |
| 16 | 2,100 | 65 | 32.31 | Ratio 1.49 found; IDs aligned | Do not use week 15 to scale (incident 2; rule 2) |
| 17 | 2,100 | 64 | 32.81 | Link CTR starts to fall; frequency rising | Watch; no edit (rule 19) |
| 18 | 2,100 | 60 | 35.00 | "Creative limited"; CTR down, frequency up, CPM flat | Plan batch 2, 3 concepts (incident 14) |
| 19 | 2,100 | 58 | 36.21 | Batch 2 added on Monday; learning dip | Hold (rules 3 and 18) |
| 20 | 2,100 | 65 | 32.31 | Recovered; peak plan drafted | Hold (phase 9) |
| 21 | 2,100 | 63 | 33.33 | Meta's peak guidance read; readiness checklist repeated | No edits; one ad set already (rule 4; [12, 2.9](12-playbooks.md)) |
| 22 | 2,100 | 58 | 36.21 | Black Friday offer ads added in one grouped edit | Accept the learning dip (rule 21) |
| 23 | 2,100 | 66 | 31.82 | Recovered | Hold |
| 24 | 2,100 | 54 | 38.89 | CPM up 22%, CTR and conversion rate flat | Hold; accepted loss, no cut (incident 13; rules 10 and 21) |
| 25 | 2,100 | 56 | 37.50 | Set-up frozen from Monday 16 November | Hold (rule 21) |
| 26 | 2,800 | 84 | 33.33 | Black Friday week; budget 400 a day from Monday; marginal cost 25.00 | Worth it; stop rule not triggered (rule 8) |

**Narratives of the six incidents.**

*Weeks 4 and 5: the step that did not scale (incident 23).* The week-4 step from USD 300 to 330 a day cost USD 210 more and bought 4 more purchases than week 3: marginal cost 210 ÷ 4 = USD 52.50. Four purchases is inside the noise of a 66-purchase week, so the shop held at 330 for a second week, as the worked plan prescribes. Week 5 gave 68 purchases. Over the two weeks the extra spend was 2 × 210 = USD 420 and the extra purchases were (70 + 68) − 2 × 66 = 6, so the marginal cost was 420 ÷ 6 = USD 70.00, nearly twice the break-even of USD 36. The shop stepped back to USD 300 in week 6. The step cost USD 204 of margin over the two weeks: the extra purchases were worth 6 × 36 = USD 216 and the extra spend was USD 420. `[I]` The rule used: judge a step on the marginal cost after a full week, and step back if it stays above break-even ([12, 2.8](12-playbooks.md), steps 6, 7 and 9; [04-bidding-budget, 2.8](04-bidding-budget.md)).

*Week 9: the cost goal set at the target (incident 8).* The owner, reading week 8's cost of USD 32.81, decided to "protect the margin" by adding a cost per result goal of USD 30 on Monday. The goal is an average target, and USD 30 is below what winning had cost for six weeks (the 30-day average of weeks 5 to 8 was 8,610 ÷ 264 = USD 32.61). The ad set entered fewer auctions: on Monday and Tuesday spend ran at about 55% of the plan while CPM, CTR and conversion rate did not move, which is the signature of a bid-limited ad set. The daily check caught it on Tuesday. Meta's starting values would have been 10% to 20% above the 30-day average, USD 35.87 to 39.13, and the upper part of that range is above break-even, so a goal could not have protected profit anyway; the shop removed the goal on Wednesday, going back to highest volume. Both the addition and the removal are bid-strategy changes, so the ad set was in learning twice (weeks 9 and 10). Compared with two ordinary weeks (65 purchases and a margin of USD 240 each), weeks 9 and 10 had a margin of −10 and −60: 2 × 240 − (−70) = USD 550 forgone. The rules: start any goal from history, never from the target, and only after two weeks on highest volume and three weeks before scaling ([04-bidding-budget, 2.2.3 and 2.2.6](04-bidding-budget.md); [12, 2.5 step 9](12-playbooks.md); incident 8; rule 7). `[M]` `[I]`

*Week 12: the order-confirmation page (incident 1).* On Wednesday the theme was updated and the order-confirmation page template was replaced. Both the browser tag and the partner's server trigger lived on that page, so for three days no purchase events reached Meta. Meta reported 52 purchases for the week against 64 true (store orders carrying the Meta tags, 57, times 1.12), so the reported cost per purchase was 2,100 ÷ 52 = USD 40.38 against a true 2,100 ÷ 64 = USD 32.81. The daily check showed purchases at a third of the same hours the day before and the store's orders unchanged; the ratio fell to 0.91. The shop restored the page, placed a test order, wrote the three days in the log, and edited nothing in the campaign. The only cost was three days of weaker learning signal; week 13 recovered to 63. The rule: tracking is repaired, not worked around, and a measurement dip is never answered with a budget or bid change (rule 1; incident 1; [02-signals, 2.17](02-signals.md)). `[I]`

*Week 15: duplicate events (incident 2).* A partner-app update changed the format of the event ID on the server side only, so for about five days the browser and server copies of each purchase no longer matched and Meta counted many orders twice. Meta reported 88 purchases against about 66 true (59 store orders × 1.12), a reported cost of 2,100 ÷ 88 = USD 23.86 against a true USD 31.82. The weekly reconciliation found a ratio of 88 ÷ 59 = 1.49 against the stable 1.12; the daily check could not, because daily Meta counts looked plausible. The IDs were aligned, the 48-hour window was allowed to pass, and week 15 was excluded from the scaling table: a decision to scale on USD 23.86 would have been made on a number that was not true. The rule: the reconciliation ratio is the instrument, and only movement in it carries information (rule 2; incident 2; [02-signals, 2.10](02-signals.md)). `[I]`

*Weeks 17 to 19: creative fatigue (incident 14).* Link CTR fell from 1.35% to 1.20% in week 17, then the "Creative limited" label appeared in week 18 with frequency up and CPM flat; conversion rate was steady. That is the fatigue signature, so the shop did not look for another cause. In week 19 it added three materially different concepts in one grouped edit and kept the original ads active, as Meta advises. Week 19 was in learning (58 purchases) and week 20 had recovered (65). The rule: read the signature before replacing creative, add different ads, keep the originals, batch the edit (rules 18 and 19; [06-creative, 2.8](06-creative.md)). `[M]` `[I]`

*Weeks 21 to 26: the peak (incident 13).* The peak plan followed [12, 2.9](12-playbooks.md). The readiness checklist was repeated and passed. The ad-set count was already one: 2,100 ÷ (33 × 50) = 1.27, so one. A lift study was not possible: about 270 purchases a month against Meta's guide of 500 (phase 8, task 1). Black Friday offer ads went in as one grouped edit in week 22 (learning dip to 58), set-up was frozen from 16 November, and the only planned change was the budget. In week 24 CPM rose 22% with CTR and conversion rate flat, so cost per purchase rose to USD 38.89 (above break-even, margin −USD 156) and week 25 stayed at USD 37.50 (margin −USD 84). The shop had decided in advance to accept that rather than cut: at USD 300 a day it was making 54 to 56 purchases a week, and a cut of even 10% would have brought it down towards 50, where cost rises further (rules 10 and 21). In Black Friday week the budget went to USD 400 a day, a one-week step of +33% with a stop rule (if Wednesday's reading showed a marginal cost above USD 36, step back). Marginal cost was (2,800 − 2,100) ÷ (84 − 56) = USD 25.00, below break-even, and the stop rule was not triggered. Meta gives no step size and no peak-week budget rule; this step is the shop's own option and was not tested against a control (rule 25). `[I]`

**What the shop's six months added up to.**

| Weeks | Spend | Purchases | Cost per purchase | ROAS | Margin (gross profit − spend) |
|---|---|---|---|---|---|
| 1–4 | 8,610 | 246 | 35.00 | 2.29 | +246 |
| 5–8 | 8,610 | 264 | 32.61 | 2.45 | +894 |
| 9–12 | 7,690 | 223 | 34.48 | 2.32 | +338 |
| 13–16 | 8,400 | 260 | 32.31 | 2.48 | +960 |
| 17–20 | 8,400 | 247 | 34.01 | 2.35 | +492 |
| 21–25 | 10,500 | 297 | 35.35 | 2.26 | +192 |
| 26 | 2,800 | 84 | 33.33 | 2.40 | +224 |
| **26 weeks** | **55,010** | **1,621** | **33.94** | **2.36** | **+3,346** |

Check: 1,621 × 80 = USD 129,680 of value; 129,680 ÷ 55,010 = 2.36; 1,621 × 36 = 58,356 of gross profit; 58,356 − 55,010 = USD 3,346. The margin is thin because the cost per purchase never reached the USD 30 target (the best week was USD 31.34, the average USD 33.94, against a break-even of USD 36) and the peak weeks cost more; the two avoidable losses (week 9 and 10: USD 550; the week 4 and 5 step: USD 204) are 23% of the six-month margin. Only first orders are counted; repeat purchases would change the picture but are outside the figures given for this shop. `[I]`

Sources: rulings.md (sections 1 and 2); modules 02-sign (2.10, 2.17); 04-bidding-bud (2.2.3, 2.2.6, 2.8); 06-creat (2.8); 12-playbo (2.5, 2.8, 2.9, 2.11).

#### Project 2: the cleaning company (Leads)

**Starting point.** Recurring home-cleaning contracts sold by phone after a lead form. First-year contract value USD 1,800 at a 40% gross margin (gross profit USD 720). 50% of leads qualify and 20% of qualified leads sign, so the value per lead is 0.5 × 0.2 × 720 = USD 72, which is the break-even cost per lead; the target is USD 30. Budget USD 4,500 a month, which is USD 150 a day and USD 1,050 a week; at USD 30 per lead that is 1,050 ÷ 30 = 35 leads a week, below the 50 of the volume test (phase 0, task 3). The tree for this business ([Tree L](#23-tree-l-leads), nodes L3 and L5, and the options of [Tree 0](#21-tree-0-which-objective-which-optimisation-event)) puts it in Tier A: 150 a day is below the USD 214.29 a day one ad set needs, and about 150 leads a month is below the 200-a-month guide for the qualified-leads goal. Qualified leads (50% of leads) are above Meta's 1% to 40% band for the optimised stage, so the tree optimises on an intermediate CRM stage or on signed contracts, and keeps the standard lead goal until the CRM loop is verified. The company starts with the cheapest option that works: one ad set, instant form of the higher-intent type, goal "maximise number of leads" ([12, 2.3](12-playbooks.md)), the CRM storing the Meta lead ID, and the knowledge that the ad set will be "Learning limited" until the budget rises. The budget plan is to reach the volume test by raising spend later, once cost and quality are measured. `[I]`

| Week | Spend (USD) | Results (leads) | Cost per result (USD) | Key event | Decision and rule followed |
|---|---|---|---|---|---|
| 1 | 1,050 | 26 | 40.38 | Launch; status "Learning limited"; median time to first call 5 hours | Faults only (phase 4; rule 3) |
| 2 | 1,050 | 33 | 31.82 | Day-14 verdict on cost; qualified share of the first cohort 45% | Process fix: first call within 1 hour (incident 16; [12, 2.3](12-playbooks.md)) |
| 3 | 1,050 | 36 | 29.17 | Median first call 1.5 hours; qualified share 47% | Hold |
| 4 | 1,050 | 35 | 30.00 | Month 1: qualified 46.7%, expected cost per signed contract USD 346 | Owner wants more volume; asks for a form change |
| 5 | 1,050 | 46 | 22.83 | Form changed to the more-volume type on Monday | Mistake begins (incident 16; rule 6) |
| 6 | 1,050 | 49 | 21.43 | Cohort of week 5: qualified 28%, cost per qualified lead 81.54 against 60.00 | Revert on Monday after the weekly review (rule 6) |
| 7 | 1,050 | 31 | 33.87 | Higher-intent form restored; learning again | Hold (rule 3) |
| 8 | 1,050 | 35 | 30.00 | Qualified back to 49% | Decision record: judge on cost per qualified lead |
| 9 | 1,050 | 37 | 28.38 | Volume arithmetic for the qualified-leads goal | Plan 150 to 180 to 215 a day (phase 7; rule 8) |
| 10 | 1,260 | 42 | 30.00 | Budget 180 a day; first stage upload: only 38% of leads matched | Find the cause (incident 17) |
| 11 | 1,260 | 43 | 29.30 | Lead IDs stored as text; new leads match at 91% | Hold (rule 17) |
| 12 | 1,505 | 49 | 30.71 | Budget 215 a day; requirements checked: 49 × 4.29 = 210 leads a month, match 91%, two stages, stage rate 30% | Switch the goal next Monday (rule 16) |
| 13 | 1,505 | 40 | 37.62 | Goal changed to the qualified-leads goal, stage "estimate booked"; dataset unchanged | Hold; judge on cost per signed contract (rule 6) |
| 14 | 1,505 | 44 | 34.20 | Still learning; qualified 53% | Hold (rule 27) |
| 15 | 1,505 | 46 | 32.72 | Qualified 55% | Hold |
| 16 | 1,505 | 48 | 31.35 | Qualified 57% | Hold |
| 17 | 1,505 | 47 | 32.02 | Stable | Hold |
| 18 | 1,160 | 37 | 31.35 | Friday: card declined; ads off about a day and a half | Fix payment; no restart expected, off under 7 days (incident 7; rule 12) |
| 19 | 1,505 | 46 | 32.72 | Delivery back to normal | Hold |
| 20 | 1,505 | 49 | 30.71 | Phase 8: signed contracts by lead source against the phase 1 baseline | Record (phase 8; rule 24) |
| 21 | 1,505 | 47 | 32.02 | Stable | Hold |
| 22 | 1,505 | 48 | 31.35 | Stable | Hold |
| 23 | 1,505 | 47 | 32.02 | Sales team short-staffed; median first call 19 hours | Not yet visible in Meta numbers |
| 24 | 1,505 | 45 | 33.44 | Cohort read: qualified share of week 23 is 31% | Temporary call handler; no Meta edit (incident 16; rule 6) |
| 25 | 1,505 | 48 | 31.35 | Qualified back to 52% | Hold |
| 26 | 1,505 | 49 | 30.71 | Quarterly review: targets reset from measured rates | Phase 10; rule 29 |

**Narratives of the six incidents.**

*Weeks 1 to 3: follow-up speed (incident 16).* The first cohort's median time to the first call was 5 hours. Meta publishes no study of follow-up speed against lead outcomes, so this was a judgement based on the mechanism: the stage later sent back to Meta depends on someone reaching the lead (rule 6; [12, 2.3 step 1](12-playbooks.md); [08-leads-messaging, 2.11](08-leads-messaging.md)). The process was changed, not the campaign: calls within an hour. No Meta setting was touched in weeks 2 and 3. `[M]` `[I]`

*Weeks 5 to 7: the form switch (incident 16).* After month one, the owner saw 35 leads a week against the 50 of the volume test and asked for a form that was easier to fill in, without running the break-even test that Tree 0 gives for this option (a lighter form needs about 35% of leads to qualify to match the earlier weekly contribution of USD 1,470; here the week-5 cohort reached 28%, and 46 × (144 × 0.28 − 22.83) = USD 805 a week). The change from the higher-intent type to the more-volume type raised leads to 46 and 49 a week and lowered the cost per lead to USD 22.83 and USD 21.43, apparently a good result. The cohort of week 5, read after a week's follow-up, was 28% qualified against the usual 50%: cost per qualified lead 22.83 ÷ 0.28 = USD 81.54 against 30.00 ÷ 0.50 = USD 60.00 before. The campaign's own number (cost per lead) improved and the business's number (cost per qualified lead, and with it cost per contract) got worse: expected cost per contract USD 408 to 412 against USD 300 to 346. Higher intent adds a review step before submission; filtering volume against intent is the trade-off the form type controls (rule 6; [08-leads-messaging, 2.3 and 2.6](08-leads-messaging.md)). It was caught at the weekly review that included the cohort table, and reverted on Monday of week 7, a restart (31 leads that week). The weeks 5 to 7 margin was USD 805, 785 and 1,093 against about USD 1,470 a week at the old level: 3 × 1,470 − 2,683 = USD 1,727 forgone. `[M]` `[I]`

*Weeks 10 and 11: lead IDs (incident 17).* The first upload of stage events matched 38% of leads, below the 60% that Meta's requirements for the qualified-leads goal list. Ten CRM records showed that the lead ID of half of them had lost digits: a spreadsheet step in the webhook had turned the 15 to 17 digit number into an exponent. The ID was stored as text, the uploads re-sent, and new leads matched at 91% in week 11. The qualified-leads goal had not yet been started, so nothing was damaged; with the acceptance test of phase 1 using ten real leads, it would have been found in week 0 (rule 17; [02-signals, 2.14](02-signals.md); [08-leads-messaging, 2.5](08-leads-messaging.md)). `[M]` `[I]`

*Weeks 9 to 13: the budget and the goal switch.* This was a planned decision, not an incident. The qualified-leads goal needs at least about 200 leads a month: at 35 a week the company had about 150. Tree L puts the switch at USD 200 a day at a cost of USD 30 per lead; the project's measured cost was nearer USD 31 to 32, so it used USD 215. At USD 30 to 32 per lead, 200 leads a month needs about 1,445 a week at USD 31 (200 ÷ 4.29 = 46.6 leads a week, times 31); USD 215 a day is 215 × 7 = 1,505 a week, and 1,505 ÷ 31 = 48.5 leads a week, which is 48.5 × 4.29 = 208 a month. USD 215 a day also meets the volume test for the lead event (50 × 30 ÷ 7 = USD 214.29). The step from 150 to 215 is +43%; Meta gives no percentage, so it was taken in two steps (150 to 180, then 180 to 215) one and a half weeks apart, and each was judged on the marginal cost per lead (week 10: (1,260 − 1,050) ÷ (42 − 37) = USD 42.00 per extra lead, which is above the target of 30 but far below the USD 72 value per lead, so the step was kept; week 12: (1,505 − 1,260) ÷ (49 − 43) = USD 40.83). The optimised stage was "estimate booked", which was 30% of leads (qualified share 50% × a 60% booking rate), inside Meta's 1% to 40%, and it happens within 28 days. Signed contracts (10% of leads) would have been inside the range too but too thin. The goal was switched on Monday of week 13 with the dataset unchanged for the learning period (rule 27). One caution: 49 leads × 30% = about 15 booked stages a week, far below the 50-a-week threshold of the learning phase. Meta's lead-goal pages do not say how that rule applies to this goal, so the company expected a "Learning limited" status, accepted it knowingly, and judged by cost per signed contract (rule 30; [08-leads-messaging, 2.5](08-leads-messaging.md); [01-system-model, 2.7](01-system-model.md)). `[M]` `[I]`

*Week 18: the declined card (incident 7).* On Friday the card was declined. Impressions went to zero while the campaigns still showed "Active". The daily check on Saturday found the zero and the notice in Business Support Home; the backup payment method was added the same day; delivery returned on Sunday. Spend that week was 1,160. Because the stop lasted under seven days, no learning restart was expected, and none showed (week 19 had 46 leads at USD 32.72). The rule: keep a second payment method and calendar the expiry (rule 12; [11-diagnostics, 2.9](11-diagnostics.md)). `[M]` `[I]`

*Weeks 23 and 24: sales capacity (incident 16).* Two staff members were away. The median time to first call rose from 1 hour to 19 hours and the qualified share of the week-23 cohort fell to 31% (34% for week 24), while cost per lead was unchanged at about USD 32 to 33. Nothing in Meta was wrong. The cohort table showed it in the week-24 review; a temporary call handler fixed it, and week 25 was back at 52%. The qualified-leads goal learns from the stages that come back, so a long slow patch may weaken its signal; no Meta number says by how much, so the company watched for a drift in cost per lead in the following weeks and found none. Expected first-year gross profit lost in the two weeks: (47 + 45) × 0.57 × 0.2 × 720 − (47 × 0.31 + 45 × 0.34) × 0.2 × 720 = USD 3,250. `[I]`

**What the cleaning company's six months added up to.** Expected contracts are leads × qualified share × 20%; many of the later ones will sign after week 26, so the figures count expected signings and the margin is first-year gross profit (USD 720 per contract) minus advertising spend, before sales salaries.

| Weeks | Spend | Leads | Cost per lead | Qualified share | Expected contracts | Cost per contract | Margin |
|---|---|---|---|---|---|---|---|
| 1–4 | 4,200 | 130 | 32.31 | 46.7% | 12.1 | 346 | 4,542 |
| 5–6 (form switch) | 2,100 | 95 | 22.11 | 27.0% | 5.1 | 410 | 1,589 |
| 7–8 | 2,100 | 66 | 31.82 | 49.1% | 6.5 | 324 | 2,563 |
| 9–12 | 5,075 | 171 | 29.68 | 49.7% | 17.0 | 298 | 7,175 |
| 13–16 (new goal, learning) | 6,020 | 178 | 33.82 | 53.9% | 19.2 | 314 | 7,801 |
| 17–22 | 8,685 | 274 | 31.70 | 57.7% | 31.6 | 275 | 14,064 |
| 23–24 (capacity) | 3,010 | 92 | 32.72 | 32.5% | 6.0 | 504 | 1,291 |
| 25–26 | 3,010 | 97 | 31.03 | 54.0% | 10.5 | 287 | 4,536 |
| **26 weeks** | **34,200** | **1,103** | **31.01** | **49.0%** | **108.0** | **317** | **43,561** |

Cost per lead stayed near USD 31 throughout, which is the number Meta's own columns show, and cost per signed contract moved between USD 275 and USD 504, which is the number the business lives on. From weeks 9 to 12 (USD 298 per contract) to weeks 17 to 22 (USD 275) the cost per contract fell 7.7%; that is a mixed signal of the new goal, a stable sales process and ordinary variation, and it is much smaller than the 21% and 15% reductions in cost per quality lead that Meta cites without a method (those figures were not assumed in this simulation). The expected margin is a first-year figure and rests on the 20% signing rate staying constant, which the company should replace with the measured rate at the quarterly review. `[I]`

Sources: rulings.md (sections 1 and 2); modules 01-system-mo (2.7); 02-sign (2.14); 08-leads-messag (2.3, 2.5, 2.6, 2.11); 11-diagnost (2.9); 12-playbo (2.3).


#### Project 3: the fitness app (App)

**Starting point.** A subscription app on iOS and Android with a 7-day free trial, a measurement partner installed, a trial-to-paid rate of 35% and first-year net revenue per paying user of USD 60. Value per trial = 0.35 × 60 = USD 21 (break-even cost per trial); target USD 12, which is a cost per paying user of 12 ÷ 0.35 = USD 34.29. Budget USD 15,000 a month, about USD 500 a day and USD 3,500 a week: 3,500 ÷ 12 = about 292 trials and about 102 paying users a week at target. About 60% of installs are on iOS. The simulation reuses the illustrative install-to-trial rate of 25% from [Tree A](#24-tree-a-app-promotion), node A2, for the first two weeks (a cost per install of USD 3.00 gives a cost per trial of 3.00 ÷ 0.25 = USD 12.00); the later weeks use the rate the simulated app measures (28% to 29%, because the system finds trial-likely people once the goal is the trial). Following node A4 and the structure of node A5, the app runs one campaign per platform: iOS at USD 300 a day (2,100 a week, 175 trials at target) and Android at USD 200 a day (1,400 a week, 116.7 trials), each above 50. Both start on the installs goal and move to the trial event after at most two weeks, then to value on the platform where the volume and the measurement allow it. `[I]`

| Week | Spend (USD) | Results (goal event) | Cost per result (USD) | Cost per trial (USD) | Key event | Decision and rule followed |
|---|---|---|---|---|---|---|
| 1 | 3,500 | 1,000 installs | 3.50 | 16.67 (210 trials) | Launch; SDK and partner verified; both campaigns learning | Faults only (rule 3) |
| 2 | 3,500 | 1,150 installs | 3.04 | 12.07 (290) | Trial event verified on both platforms; trials a week: iOS about 174, Android about 116, both over 50 | Switch both to the trial event on Monday, one grouped edit (node A2; rule 30) |
| 3 | 3,500 | 262 trials | 13.36 | 13.36 | Goal switched; installs fall to 900 (cost per install 3.89) | Hold; learning (rule 3) |
| 4 | 3,500 | 305 trials | 11.48 | 11.48 | Installs 1,060; 28.8% of installs start a trial | Hold; iOS read only after 7 days (rule 11) |
| 5 | 3,500 | 312 trials | 11.22 | 11.22 | | Hold |
| 6 | 3,500 | 318 trials | 11.01 | 11.01 | Both campaigns out of learning | Reference week stored (phase 5) |
| 7 | 3,500 | 319 trials | 10.97 | 10.97 | | Hold |
| 8 | 3,500 | 320 trials | 10.94 | 10.94 | | Hold |
| 9 | 2,750 | 210 trials | 13.10 | 13.10 | Wednesday: iOS shows USD 19 per trial on 3 days of data; iOS budget cut from 300 to 150 | Mistake (incident 18; rule 11) |
| 10 | 3,200 | 262 trials | 12.21 | 12.21 | Day 8: iOS numbers filled in at USD 11.90 per trial; cut reversed on Wednesday | Restore 300; second restart (rules 3 and 11) |
| 11 | 3,500 | 310 trials | 11.29 | 11.29 | Out of learning | Decision record: iOS judged after 7 days |
| 12 | 3,500 | 312 trials | 11.22 | 11.22 | Month 3 reconciliation: partner 362 trials against Meta 312, ratio 1.16 | Judge by the partner; track the ratio (incident 19; rule 2) |
| 13 | 3,500 | 315 trials | 11.11 | 11.11 | Weekly creative batch | Hold (rule 18) |
| 14 | 3,500 | 318 trials | 11.01 | 11.01 | Below target for several weeks | Plan a +15% step (phase 7) |
| 15 | 4,025 | 352 trials | 11.43 | 11.43 | Budget 500 to 575 a day; marginal cost 15.44 | Below the value of a trial (21): keep (rule 8) |
| 16 | 4,025 | 356 trials | 11.31 | 11.31 | | Hold |
| 17 | 4,025 | 354 trials | 11.37 | 11.37 | | Hold |
| 18 | 4,025 | 340 trials (255 reported) | 11.84 (15.78 reported) | 11.84 | iOS release renamed the trial event; iOS trials missing for 5 days | Hotfix the app; no campaign edit (incident 1; rule 1) |
| 19 | 4,025 | 335 trials | 12.01 | 12.01 | iOS campaign recovering | Hold |
| 20 | 4,025 | 350 trials | 11.50 | 11.50 | Lift study eligible on paper | Schedule for week 28, after the goal change settles (phase 8) |
| 21 | 4,025 | 352 trials | 11.43 | 11.43 | Android paid conversions about 49 a week | Check the value-goal conditions |
| 22 | 4,025 | 355 trials | 11.34 | 11.34 | Android paid conversions at or above 50 for two weeks | Switch the Android campaign to value on Monday (rule 30; [09-app, 2.4](09-app.md)) |
| 23 | 4,025 | 331 trials | 12.16 | 12.16 | Android on value; learning | Hold; judge by revenue per trial |
| 24 | 4,025 | 345 trials | 11.67 | 11.67 | Android value per trial up 6% | Hold |
| 25 | 4,025 | 348 trials | 11.57 | 11.57 | Reporting script fails: API version retired | Manual exports for 3 days; upgrade the tool (incident 21; rule 26) |
| 26 | 4,025 | 352 trials | 11.43 | 11.43 | Quarterly review | Reset targets; plan the iOS value test and the lift study (rule 29) |

**Narratives of the six incidents.**

*Weeks 9 and 10: the iOS delay and the cut (incident 18).* On Wednesday of week 9 the iOS campaign's reported cost per trial was USD 19 on three days of data, against a target of 12. A team member halved the iOS budget (USD 300 to 150 a day). The cause was the measurement, not the campaign: iOS results arrive late and coarse. Meta's SKAdNetwork page states delays of at least 24 hours, and third parties describe the first postback window as returning after a randomised delay of 24 to 48 hours and later windows after 24 to 144 hours; Ads Manager reports only the first postback that carries a fine value; and a small campaign falls into low privacy tiers that carry less ([09-app, 2.6](09-app.md); the delay figures are practitioner descriptions of Apple's design, not Meta's; see also node A7 of [Tree A](#24-tree-a-app-promotion)). On day 8 the iOS numbers had filled in at about USD 11.90 per trial, at target. The cut was reversed on Wednesday of week 10. A cut of 50% is a significant edit, so the iOS campaign went into learning twice. Weeks 9 and 10 had 210 and 262 trials against about 318 expected: 164 trials fewer. At USD 21 a trial the value lost was 164 × 21 = USD 3,444, partly offset by USD 1,050 less spend; the net loss was (318 × 2 × 21 − 7,000) − (472 × 21 − 5,950) = 6,356 − 3,962 = USD 2,394. The rules: judge iOS only on data that has had time to fill, never cut on three days, and set later verdict dates for iOS in advance (rule 11; incident 18). `[P]` `[I]`

*Week 12: the partner and Meta disagree (incident 19).* The monthly reconciliation showed the measurement partner at 362 trials a week and Meta at 312, a ratio of 1.16. Meta says an MMP's numbers differ because the attribution window of each event differs; the team also checked that the SDK and the partner did not both send the same event (they did not) ([09-app, 2.8](09-app.md)). The team chose the partner as the judging source for Android and kept both for iOS, and wrote the ratio into the reconciliation table. From that day the signal was the movement in the ratio, not its size (rule 2). The ratio stayed at 1.15 to 1.17 in weeks 13 to 17, so the week-18 break was visible as a change in the ratio. `[M]` `[I]`

*Weeks 15 to 17: a step that did scale.* Several weeks of cost per trial of about USD 11, below the target of 12, with both campaigns out of learning, led to a +15% step (USD 500 to 575 a day). The extra USD 525 a week bought 352 − 318 = 34 more trials: marginal cost 525 ÷ 34 = USD 15.44, above the target of 12 but well under the USD 21 value of a trial, so the step was kept. Weeks 16 and 17 confirmed it (USD 11.31 and USD 11.37). A second step was not taken because the marginal cost of a larger one had not been measured and other work had priority (rule 8). It is included to show that a step can scale; the shop's did not. `[I]`

*Week 18: a renamed event (incident 1).* A release of the iOS app renamed the trial event in the code. For five days the iOS campaign received almost no trial events, so Meta reported 255 trials for the week while the measurement partner, reading a different event field, counted about 340. The partner-to-Meta ratio jumped from 1.16 to 1.33 and the daily check showed the iOS trial count close to zero with installs normal. The app team shipped a hotfix, nothing in the campaign was edited, and week 19 recovered to 335 trials as the iOS campaign re-learned. Reported cost per trial for the week was 4,025 ÷ 255 = USD 15.78 against a true 4,025 ÷ 340 = USD 11.84. The rule: the acceptance tests of phase 1 are repeated after every release (rule 1). `[I]`

*Weeks 22 and 23: the move to value on Android (rule 30).* Value optimisation for apps needs a purchase event that sends a value and currency, at least 15 in-app purchases with values in the last 7 days, and prices that differ (monthly and annual plans) so that the goal has something to separate people by ([09-app, 2.4](09-app.md); node A2). The app had about 102 paying users a week at target, so the first condition held from week 6, long before it was used. Meta's pages differ on which attribution windows the value goal offers, and a paying user's purchase happens when the 7-day trial ends, so the team first confirmed in the live account that a click window long enough to include day 7 was offered; had it not been, the value goal would have been judged unworkable for this app. The volume rule decided the platform: Android trials are about 40% of 355, which is 142 a week, and 35% of them pay, about 50 paid conversions a week (iOS: 60% × 355 × 0.35 = about 75, but arriving late and coarse; incident 18). Node A5 suggests a separate value campaign; here the Android budget (USD 200 a day) could not feed two Android campaigns above 50 results a week each, so the existing Android campaign was changed instead, which is the project's own choice and not a rule. The iOS value test was postponed to the next quarter. Android moved to value in week 23 with learning, and its revenue per trial was 6% higher over weeks 24 to 26 (21.00 to 22.26). That is one platform for three weeks and not a conclusion. `[M]` `[I]`

*Week 25: the retired API version (incident 21).* The weekly reporting script, written against an older API version, started to return errors. The team exported the three days by hand from Ads Manager, upgraded the tool to a supported version, and listed every tool's version in the account sheet (rule 26). `[M]` `[I]`

**What the app's six months added up to.** The value of a trial is USD 21; the margin is that value times trials minus spend, which treats first-year revenue as received and ignores the cost of serving subscribers.

| Weeks | Spend | Trials | Cost per trial | Value of trials minus spend |
|---|---|---|---|---|
| 1–2 (installs goal) | 7,000 | 500 | 14.00 | 3,500 |
| 3–8 (trial goal) | 21,000 | 1,836 | 11.44 | 17,556 |
| 9–10 (iOS cut and reversal) | 5,950 | 472 | 12.61 | 3,962 |
| 11–14 | 14,000 | 1,255 | 11.16 | 12,355 |
| 15–22 (budget +15%) | 32,200 | 2,794 | 11.52 | 26,474 |
| 23–26 (Android on value) | 16,100 | 1,376 | 11.70 | 12,796 |
| **26 weeks** | **96,250** | **8,233** | **11.69** | **76,643** |

Check: 8,233 × 21 = USD 172,893; 172,893 − 96,250 = USD 76,643. The cost per trial was within the target of 12 in 19 of 26 weeks, and the largest avoidable loss was the iOS cut (USD 2,394, 3.1% of the margin). Moving the goal from installs to trials lowered the cost per trial from USD 14.00 to USD 11.44 even though the cost per install rose (from 3.04 to 3.89 in the switch week), which is the mechanism of [09-app, 2.4](09-app.md): the system finds people likely to do the event you ask for. `[I]`

**What the three projects share.** Two of the three bad decisions came from reading the wrong number at the wrong time (a cost per lead without its quality; three days of iOS data) and the third from a number the owner liked (a goal at the target). The reversals were possible because the change log said what had been changed and when, and the weekly review was where decisions were made. `[I]`

Sources: rulings.md (sections 1 and 2); modules 09- (2.4, 2.6, 2.8).

### 2.11 Rules that keep a project smooth

Thirty rules, ordered by how much money they saved or would have saved in the three projects of [2.10](#210-three-simulated-six-month-projects) and in the playbooks of [2.9](#29-incident-playbooks). Each is one line with its tag and the sub-section that explains it. The order is a judgement `[I]`; the rules marked `[P]` are options.

1. **Prove tracking before spending and after every site, theme, checkout or app release.** A test order or lead, one event counted once, no test code in production. `[M]` ([02-signals, 2.10, 2.11 and 2.17](02-signals.md))
2. **Reconcile with the outside record every week and act only on movement in the ratio.** Meta sets no acceptable gap, so only the stability of yours carries information. `[M]` `[I]` ([10-measurement, 2.10](10-measurement.md))
3. **Do not edit during learning except to fix a confirmed fault, and group changes into one edit.** Meta's list of significant edits restarts learning. `[M]` ([01-system-model, 2.7](01-system-model.md))
4. **Set the number of ad sets from the volume test:** weekly budget ÷ (cost per result × 50), rounded down. `[M]` ([04-bidding-budget, 2.6.5](04-bidding-budget.md))
5. **Judge on a full week that starts after the last significant edit,** never on day 1 to 3. `[I]` ([11-diagnostics, 2.5](11-diagnostics.md))
6. **Judge by the business's money, not by the platform's cheapest number:** cost per qualified lead and per signed contract, per trial and per payer, per purchase against break-even. `[I]` ([00-foundations, 2.8](00-foundations.md); [08-leads-messaging, 2.6](08-leads-messaging.md))
7. **Start a cost per result goal from history, 10% to 20% above the 30-day average, after two weeks on highest volume; keep the daily budget at least 5 × the goal.** `[M]` ([04-bidding-budget, 2.2.3 and 2.2.6](04-bidding-budget.md))
8. **Scale by the marginal cost** (extra spend ÷ extra results) against break-even, one change per step, judged after a full week. Meta gives no step size; 10% to 20% is a practitioner choice. `[M]` `[P]` `[I]` ([12, 2.8](12-playbooks.md))
9. **Step back when the marginal cost stays above break-even for a full week.** The stop rule is a practical choice; Meta publishes none. `[I]` ([11-diagnostics, 2.12](11-diagnostics.md))
10. **Never cut a budget below the level at which the ad set can reach about 50 results a week;** cutting there raises cost further. `[M]` `[I]` ([01-system-model, 2.7](01-system-model.md))
11. **Judge iOS app results only on data that has had time to fill; set later verdict dates for iOS in advance.** `[P]` `[M]` ([09-app, 2.6](09-app.md))
12. **Keep payment healthy:** a second method, the card expiry on a calendar, the spending limit raised before a peak week. `[M]` ([11-diagnostics, 2.9](11-diagnostics.md))
13. **Secure the account:** two-factor authentication for every admin, a second admin, and never open a replacement account to get round a restriction. `[M]` ([13-policy-privacy, 2.9](13-policy-privacy.md))
14. **Upload ads days before use, check copy against the personal-attributes rule, edit rather than delete a rejected ad.** `[M]` ([13-policy-privacy, 2.8](13-policy-privacy.md))
15. **Fix the attribution setting you judge by and never change it mid-flight;** compare only periods with the same definition. `[M]` ([10-measurement, 2.2](10-measurement.md))
16. **Switch to a CRM-stage goal only when every documented requirement holds,** and optimise a stage inside Meta's 1% to 40% band. `[M]` ([08-leads-messaging, 2.5](08-leads-messaging.md))
17. **Store the Meta lead ID as text and test ten real records before the first upload.** `[M]` `[I]` ([02-signals, 2.14](02-signals.md))
18. **Add creative in one weekly batch, outside the first 14 days of an ad set, materially different from what runs, keeping the originals.** `[M]` `[I]` ([06-creative, 2.2 and 2.8](06-creative.md))
19. **Read the fatigue signature (CTR falls first, frequency rises, CPM flat) before replacing creative.** `[M]` `[I]` ([06-creative, 2.8](06-creative.md))
20. **Decompose cost per result into CPM, CTR, conversion rate and order value before blaming the account;** the market moves CPM. `[I]` ([11-diagnostics, 2.1](11-diagnostics.md))
21. **Write the peak plan in advance: accepted loss, budget path, freeze date; launch no new ads in the middle of the peak; judge afterwards on actual acquisition cost.** `[M]` `[P]` ([12, 2.9](12-playbooks.md))
22. **Exclude a placement only for a recorded reason;** any exclusion turns the Advantage+ label off and, if the 5% allowance setting is on, up to 5% of budget may still go to it. `[M]` ([03-campaign-structure, 2.8](03-campaign-structure.md))
23. **Keep a change log, one editor and a list of automatic features and accepted recommendations.** `[P]` `[I]` ([11-diagnostics, 2.13](11-diagnostics.md); [13-policy-privacy, 2.10](13-policy-privacy.md))
24. **Check eligibility arithmetic before an experiment:** Meta's guide for a lift study is USD 5,000 and 500 conversions; do not start one that cannot reach it. `[M]` ([10-measurement, 2.7](10-measurement.md))
25. **Treat every practitioner number as an option, label it, and test it in your own account.** `[I]` ([11-diagnostics, section 3](11-diagnostics.md))
26. **Read Meta's changelog monthly and know the API version of every tool you use.** `[M]` ([15-sources-changelog, 2](15-sources-changelog.md))
27. **Do not change the dataset during a CRM goal's learning period.** `[M]` ([08-leads-messaging, 2.5](08-leads-messaging.md))
28. **Record every structural decision with its evidence and a "revisit if..." line, and revisit it when that evidence appears.** `[I]` (trees in [2.1 to 2.6](#21-tree-0-which-objective-which-optimisation-event))
29. **Reset targets every quarter from measured rates,** not from the assumptions of week 0. `[I]` ([00-foundations, 2.8](00-foundations.md))
30. **Optimise for the event the business values; take a more frequent event only knowingly,** because the system finds people likely to do the event you ask for. `[M]` `[I]` ([04-bidding-budget, 2.2](04-bidding-budget.md); [09-app, 2.4](09-app.md))

Sources: rulings.md (sections 1 and 2); modules 00-foundati (2.8); 01-system-mo (2.7); 02-sign (2.10, 2.11, 2.14, 2.17); 03-campaign-struct (2.8); 04-bidding-bud (2.2, 2.2.3, 2.2.6, 2.6.5); 06-creat (2.2, 2.8); 08-leads-messag (2.5, 2.6); 09- (2.4, 2.6); 10-measurem (2.2, 2.7, 2.10); 11-diagnost (2.1, 2.5, 2.9, 2.12, 2.13, section 3); 12-playbo (2.8, 2.9); 13-policy-priv (2.8, 2.9, 2.10); 15-sources-change.

## 3. Practitioner evidence

Everything in this section is `[P]`: named practitioners, agencies and vendors who describe what they do. The rows are reused from modules [03](03-campaign-structure.md), [04](04-bidding-budget.md), [07](07-catalog-commerce.md), [09](09-app.md), [11](11-diagnostics.md) and [12](12-playbooks.md); none was tested against a control, several come from vendors who sell a tool, and none can be averaged with another. Each theme is a menu of structures that the trees of [2.1 to 2.4](#21-tree-0-which-objective-which-optimisation-event) and the projects of [2.10](#210-three-simulated-six-month-projects) use or reject; where Meta publishes a position it is stated in the last column.

### 3.1 Consolidated single-campaign set-ups

The evidence amounts to agreement with Meta's direction (fewer campaigns and ad sets, each with enough results) and disagreement on the number: from one ad set to three or four.

| Who and when | What they do | Conditions | How it relates to Meta's guidance |
|---|---|---|---|
| Loomer, 23 Jun 2026 ([03, 3.5](03-campaign-structure.md)) | Start with one campaign; about 50 optimised events a week per ad set; each extra campaign or ad set divides the budget; separate ad sets for remarketing are not needed as a rule | Rule of thumb with reasoning; no data | Agrees: Meta's position is to consolidate `[M]` |
| Seer Interactive, 19 Sep 2023 ([03, 3.5](03-campaign-structure.md)) | One account consolidated; active ad sets down 73%; cost per link click USD 1.01 to 0.59 across two periods | One account; not controlled; other changes in the period; agency | Agrees in direction; not a test |
| Digital Applied, 2026 ([12, 3.1](12-playbooks.md)) | One to two campaigns with three to four ad sets | Vendor; attributes it to Meta without a page | Meta's page says combine, with no number |
| Loomer, 23 Jun 2026 ([03, 3.5](03-campaign-structure.md)) | The budget and the expected cost per optimised action decide how many ad sets it can feed (a USD 2 lead: USD 100 a day buys about 50; a USD 500 lead: USD 1,000 a day buys about 2) | Examples | Same logic as Meta's formula; used in 2.7 phase 0 |

Sources: rulings.md (sections 1 and 2); modules 03-campaign-struct (3.5); 12-playbo (3.1).

### 3.2 Testing campaigns plus scaling campaigns

The evidence amounts to a split between a small, cheap testing structure and a larger structure that receives the winners; the splits and budgets are opinion, and the usual testing budgets are below Meta's learning arithmetic.

| Who and when | What they do | Conditions | How it relates |
|---|---|---|---|
| Radack, 2026 ([12, 3.1 and 3.6](12-playbooks.md)) | A test ad set per angle, 2 to 4 ads each, daily budget 3 to 4 × the target cost | Practitioner post | Below the learning arithmetic (about 7.1 × cost); trades learning for more cells; Meta says combine |
| Segwise, 27 Mar 2026 ([03, 3.4](03-campaign-structure.md)) | Ad set budgets for creative tests (USD 20 a day each); start a new campaign with the winning creative rather than switch budget type mid-campaign | Vendor guide | Agrees on the mechanism of budget types; the "reset" is not documented by Meta |
| Adapty, Feb to Mar 2026 ([09, 3.2](09-app.md)) | Discover creative with manual install campaigns on Android (about 200 creatives), carry about ten winners to iOS | Playbook; no result shown | Meta's Help Centre offers only the Advantage+ set-up for iOS 14.5+ `[M]`, so this applies to Android |
| Linkrunner, Apr 2026 ([09, 3.2](09-app.md)) | Manual at small spend; a hybrid with 60% to 70% Advantage+ at larger spend; at least 10 active creatives first | Vendor; no test data | Structure advice without evidence |
| Haus via AdExchanger, 29 Oct 2025 ([03, 3.3](03-campaign-structure.md)) | 640 geo tests: Advantage+ outperformed manual in 42%; where it won, incremental return was 12% lower at 18% lower spend | Incrementality vendor; mostly shopping; arm labels ambiguous | Not controlled by an independent party; test in your own account `[I]` |

Sources: rulings.md (sections 1 and 2); modules 03-campaign-struct (3.3, 3.4); 09- (3.2); 12-playbo (3.1, 3.6).

### 3.3 Cost-goal ladders

The evidence amounts to a ladder (highest volume, then a cost goal, then a tighter goal) that matches Meta's sequence, plus the largest public audit showing that a cost goal is an average that is often missed. Meta gives starting values; the practitioners give the rest.

| Who and when | What they do or found | Conditions | How it relates |
|---|---|---|---|
| Meta's sequence `[M]` ([04, 2.2.6](04-bidding-budget.md)) | Highest volume for at least two weeks, then a cost or ROAS goal from history; change no more often than weekly | The reference | |
| Adapty, 2026 ([09, 3.3](09-app.md)) | Installs first, then purchase, then value; an overly aggressive goal or bid cap delivers little or no spend | Playbook | Consistent with Meta; the under-delivery of incident 8 |
| RocketShip, Mar 2026 ([09, 3.3](09-app.md)) | ROAS goal 10% to 20% below recent ROAS; wait at least 7 days after an adjustment | Agency; repeats Meta | Agrees |
| Common Thread Collective, 6 Aug 2026 ([04, 3.1](04-bidding-budget.md)) | Cost goals delivered about 140% of target and ROAS goals about 96% in a set of 253 accounts and about USD 200M; its later write-ups give different figures | Agency; self-reported; method partly published | Agrees that a goal is an average; the size of the miss has no Meta counterpart `[M]` |
| TheOptimizer ([04, 3.1](04-bidding-budget.md)) | Test strategies with two identical campaigns for 14 days; do not change strategy mid-campaign | Vendor | Adds a test design |
| Coinis, 16 Mar 2026 ([12, 3.4 and 3.6](12-playbooks.md)) | Budget at least 5 × target cost; scale only if cost is at or below target for 5 or more days and the ad set is out of learning | Vendor | The 5 × figure equals Meta's minimum for the cost goal strategy |

Sources: rulings.md (sections 1 and 2); modules 04-bidding-bud (2.2.6, 3.1); 09- (3.3); 12-playbo (3.4, 3.6).

### 3.4 Separate catalog retargeting

The evidence amounts to disagreement about whether to split prospecting and retargeting at all, and by how much; the common ground is that a retargeting set needs enough purchases to learn.

| Who and when | What they do | Conditions | How it relates |
|---|---|---|---|
| TGM ([07, 3.2](07-catalog-commerce.md)) | A product set needs about 50 purchases a week; below that run one broad set; exclude purchasers for 7 days (apparel) or about 25 days (consumables) | Agency; attributed to Meta by the agency | The 50 is Meta's general figure; Meta's example excludes purchasers for 10 days |
| Marpipe, 10 Jun 2026 ([07, 3.2](07-catalog-commerce.md)) | Under about 50 purchases a week stay on retargeting; above that put 20% to 30% of budget into broad prospecting | Vendor; no test data | Opinion |
| ATTN, 23 Mar 2026 ([07, 3.2](07-catalog-commerce.md)) | Prospecting about 60% and retargeting about 40% of budget; another post gives three tiers | Agency rule of thumb | The two splits differ; Meta gives none |

Sources: rulings.md (sections 1 and 2); modules 07-catalog-comme (3.2).

### 3.5 iOS and Android split

The evidence amounts to vendor playbooks that split by platform for measurement reasons and a few that combine at small budgets; none shows a test.

| Who and when | What they do | Conditions | How it relates |
|---|---|---|---|
| Airbridge, Mar 2026 ([09, 3.3](09-app.md)) | About 50 events a week per ad set; a fitness-app example: 70 subscribe events spread over 4 ad sets is 17 each, so use a "qualified trial" event (about 140 a week after filtering about 30% impulse cancellers) for 2 to 3 ad sets | Vendor; low confidence | Illustrates the budget arithmetic; the filtered event is a trade-off between volume and signal |
| RocketShip, Mar 2026 ([09, 3.3](09-app.md)) | About 30 conversions a day ideal; daily budget = cost per conversion × conversions per day | Agency rule of thumb | At USD 40 per purchase that is USD 1,200 a day, above Meta's about USD 286 for 50 a week |
| Adapty, Sep 2026 ([09, 3.3](09-app.md)) | At USD 100K or more a month, about 10 optimisation events a day per ad set | Author's rule | 10 × 7 = 70 a week, slightly above 50 `[I]` |
| Meta `[M]` ([09, 2.5](09-app.md)) | Each iOS 14+ campaign uses SKAdNetwork or Aggregated Event Measurement; their conversion metrics cannot be aggregated with other campaigns' | The reference | The reason Tree A, node A4, separates platforms |

Sources: rulings.md (sections 1 and 2); modules 09- (2.5, 3.3).

## 4. Field hypotheses (untested)

Everything here is a hypothesis from a social post, a creator video without disclosed data, or an AI assistant's answer. None is advice. Each row names a test that fits inside one of the three projects of [2.10](#210-three-simulated-six-month-projects) without breaking the one-change-at-a-time rule.

### 4.1 Social posts and creator videos `[S]`

| Who and when | Claim | How to test it | Relation to Meta's statements |
|---|---|---|---|
| Creator videos, n/d (reused from [12, 4.1](12-playbooks.md)) | Learning lasts 24 to 48 hours | Shop: after a planned edit, record the date the Delivery column leaves "Learning" and the results count then | Contradicts Meta: about 50 results in the week after the last significant edit `[M]` |
| Creator videos, n/d ([12, 4.1](12-playbooks.md)) | A budget rise above 20% resets learning; raise at most 20% every 3 to 5 days | Shop weeks 4 to 5: a +10% step, then a +20% step on an identical ad set later, noting any restart warning | Meta gives no percentage; significance depends on size `[M]` |
| Creator videos, n/d ([12, 4.1](12-playbooks.md)) | Budget scheduling or scheduled boosts raise spend without resetting learning | App: schedule one boost on a stable campaign in week 20 and watch for the warning | No Meta page found answers for scheduled changes |
| Creator videos, n/d ([12, 4.1](12-playbooks.md)) | Optimise for add to cart when purchases are sparse | Shop: not needed at 64 purchases a week; test only in a catalog set below 50 | Meta recommends the fallback; practitioners warn about quality `[M]` `[P]` |
| Creator videos, n/d ([12, 4.1](12-playbooks.md)) | Freeze campaigns, creative and attribution from 20 November | Shop week 25: freeze from 16 November (a date chosen for this example) and record what was avoided | Meta gives no freeze date |
| Creator videos, n/d ([12, 4.1](12-playbooks.md)) | Broad lead audiences of at least 1,000,000 with 1 or 2 ad sets at USD 50 to 100 a day | Cleaning company: compare two audience sizes in the location limits, one change at a time, after week 12 | Meta advises broad targeting and gives no size |
| Creator videos, n/d ([12, 4.1](12-playbooks.md)) | CTR below 0.5% means fix the creative first | Any project: compare with its own reference week, not a threshold | No Meta threshold |
| Creator videos via AI summaries, n/d ([09, 4.3](09-app.md)) | Delay the trial event until a user has stayed past the cancellation window | App: after week 14, send a "qualified trial" event for one campaign and compare cost per paying user | A trade-off between volume and signal; no Meta statement |

Sources: rulings.md (sections 1 and 2); modules 09- (4.3); 12-playbo (4.1).

### 4.2 AI-assistant answers `[A]`

These are answers from Meta's AI business assistant, given on 1 December 2026. They are often out of date and are not Meta documentation, so each one is only a lead to test in the account, never a rule.

| Question (short) | What the assistant said (paraphrased) | Status against Meta's pages | Where it matters (node or section) |
|---|---|---|---|
| Catalog and non-catalog ads in one campaign or two | Keep them in separate Advantage+ sales campaigns, because one campaign shares budget and learning between the two | no Meta page found: treat as a lead to test | Node S3 (catalog or not) |
| Manual or Advantage+ sales campaign | Choose manual when strict audience or placement control, per-ad-set budgets or isolated tests are needed, or when a category restricts Advantage+ | no Meta page found: treat as a lead to test (Meta says the Advantage+ format offers features once limited to manual campaigns) | Node S5 |
| Advantage+ sales cost per conversion | Advantage+ sales cut cost per conversion by about 9% on average | agrees with Meta's page (Meta's own claim of a 9% improvement, no method given) | Node S5; 2.10 Project 1 |
| Fewer than 50 purchases a week | Optimise for a more frequent event, such as add to cart, until purchases are enough | agrees with Meta's page (Meta suggests a more frequent event when the intended one is too rare) | Node S4; 2.9 incident 11 |
| When to switch to purchases | Switch once about 50 purchases a week, or more than 100 in two weeks, are reliable | no Meta page found: treat as a lead to test (the 50-a-week guide matches Meta's page; the 100-in-two-weeks rule does not) | Node S4 |
| Existing-customer spend after the cap | Replace the removed cap with two ad sets, one excluding existing customers; a percentage cap scales with the budget | agrees with Meta's page (the two-ad-set replacement); the scaling detail is not on a Meta page read | Node S5 |
| Website purchases: value optimisation requirements | A Conversions API connection and a Pixel are needed, with a purchase event that sends value and currency | contradicts Meta's page (Meta's says any one active integration is enough: Conversions API, Pixel, SDK or MMP, plus value and currency) | Node S4 |
| Website purchases: volume and timing | At least 100 conversions with 5 distinct values in 14 days; the option can take a few weeks to appear | agrees with Meta's page for the volume and for the waiting time ([04-bidding-budget, 2.3](04-bidding-budget.md): it may take a few weeks before the option can be selected) | Node S4 |
| Lead campaigns: when to move to qualified leads | Start with Maximise number of leads; move once the CRM sends lead-stage events through the Conversions API | agrees with Meta's page | Node L3 and L8 |
| Lead campaigns: learning period | Learning takes about 1 to 2 weeks, with stable delivery at about 50 qualified events a week | contradicts Meta's page (Meta's developer pages say 2 to 4 weeks, and another says 1 to 2 months) | Node L3; section 5 (what is not known) |
| Higher-intent instant form | It adds an inline follow-up notice and an extra review screen, and appears only in Facebook and Instagram feeds on mobile | agrees with Meta's page | Node L2 |
| Lead campaigns: value optimisation | Needs at least 100 conversions with 5 values in 14 days, then about 3 weeks at 50 or more a week | agrees with Meta's page | Node L3 |
| Advantage+ app or manual App promotion | Advantage+ app campaigns suit installs, app events and value with broad targeting and up to 50 creatives | no Meta page found: treat as a lead to test (the 50-creative figure is not on a Meta page read) | Node A3 |
| iOS and Android in one campaign or two | Keep them apart for installs and in-app actions, because iOS measurement and costs differ | no Meta page found: treat as a lead to test (Meta's rules on iOS 14+ measurement are in module 09) | Node A4 |
| App value optimisation volume | At least 15 in-app purchases with values in 7 days, or 15 impressions with 2 values in 28 days | agrees with Meta's page | Node A2 |
| Budget of USD 300 a day at USD 30 a purchase | One campaign, and at most two ad sets of about 35 results a week each | contradicts Meta's page (Meta's formula gives 1.4 ad sets for this budget, so one) | Node S6; 2.10 Project 1 |
| Black Friday sale | Build a new campaign by duplicating the best performer, and launch the sale ads after a small teaser budget | no Meta page found: treat as a lead to test | 2.7 phase 9; 2.9 incident 13 |
| Learning limited: order of fixes | Combine overlapping ad sets, widen the audience, raise the budget, raise a too-low bid or cost control, then choose a more frequent event | no Meta page found: treat as a lead to test (Meta lists the causes, not this order) | Node 0.4; 2.9 incident 11 |
| WhatsApp purchase optimisation | Needs 10 or more purchase events in 30 days from ad-driven chats | conflicts with Meta's Help Centre page, which says more than 5 purchase events in 30 days and names Messenger only; its WhatsApp leads page needs at least 1 lead or purchase event ([08-leads-messaging, 2.9](08-leads-messaging.md)); read the figure in the account | Node M3 |
| Conversion Lift eligibility | At least USD 5,000 of spend in a campaign started within the past year, and 500 conversions | agrees with Meta's page | 2.7 phase 8 |
| Conversion Lift duration | The study should run at least 28 days | agrees with Meta's set-up page (a recommendation with a USD 5,000 minimum budget, not a requirement; [10-measurement, 2.7](10-measurement.md)) | 2.7 phase 8 |

Sources: Meta AI business assistant answers of 1 December 2026; Meta Help Centre and developer pages as cited in rulings.md (sections 1 and 2); modules 04, 08, 09, 10 and 12 for the matching statements.

## 5. What is not known

Only the items that block a project decision are listed; the full list of open questions is in [15-sources-changelog, section 5](15-sources-changelog.md).

- **Whether the 50-a-week learning rule applies to a CRM-stage lead goal.** The cleaning company's optimised stage gives about 15 events a week; Meta's lead-goal pages do not say how the learning phase applies, and its pages differ on the learning period (2 to 4 weeks or 1 to 2 months). Decision blocked: whether to accept a permanent "Learning limited" status or to choose a more frequent stage. See [08-leads-messaging, section 5](08-leads-messaging.md).
- **Whether lead sources other than instant forms qualify for the qualified-leads goal.** A Meta page states that the qualified-leads goal needs Instant forms or Website as the standalone conversion location, and also that for website and instant forms the only goal listed is Maximise number of leads with Lead as the only conversion event [M] ([source](https://www.facebook.com/business/help/1438863853809586)); which of the two statements applies is still not known. Decision blocked: the goal path for a company that mainly uses website forms.
- **Which attribution windows the value goal for apps offers, and whether a subscription event counts as a purchase event.** A Meta page states that iOS 14+ campaigns using AEM as the attribution method get longer 7-day click attribution windows, for app event optimisation and value optimisation campaigns [M] ([source](https://www.facebook.com/business/help/721422165168355)); the full list of windows and the subscription-event question are still not known. Decision blocked: the move to value for an app with a 7-day trial. Check in the live account first. See [09-app, section 5](09-app.md).
- **A scaling step, a spacing and a stop rule.** Meta gives examples only; every step in 2.10 is the practitioner choice. See [11-diagnostics, section 5](11-diagnostics.md).
- **Whether a pause of an ad set for under seven days, a billing stop, scheduled budget changes or duplicating restart learning, and whether earlier data is discarded.** A Meta page states that frequent budget changes can send an ad set back into the learning phase [M] ([source](https://www.facebook.com/business/help/112167992830700)); the effect of a short pause, a billing stop, scheduled changes, duplicating, and whether earlier data is discarded are still not known. Decision blocked: how much to fear a planned pause.
- **How long iOS results take to fill in Ads Manager.** Meta's SKAdNetwork page says at least 24 hours and no upper figure; the longer delays used here are third-party descriptions of Apple's design. No page says how soon AEM data appears ([09-app, section 5](09-app.md)).
- **A gap tolerance between Meta's numbers and an outside record.** None is published; each project needs its own baseline.
- **When to launch and freeze before a peak.** Meta's pages carry no date; the practitioner timelines differ by weeks.
- **Whether Meta's lift and attribution claims apply to a small account.** Meta's reported gains have no published method; the eligibility guide is the only documented gate.

Sources: rulings.md (sections 1 and 2); modules 08-leads-messag (section 5); 09- (section 5); 11-diagnost (section 5); 15-sources-change (section 5).

## 6. Check yourself

1. **The cleaning company has USD 150 a day and a cost per lead of USD 30. How many leads a week, and what are the options?** 150 × 7 = 1,050 a week; 1,050 ÷ 30 = 35 leads, 30% below 50. One ad set needs 50 × 30 ÷ 7 = USD 214.29 a day. Options in order: raise the budget; lighten the form only if the lighter form's qualified share clears the break-even test; accept "Learning limited" knowingly.
2. **The qualified stage is 50% of leads. Can it be the optimised stage of the qualified-leads goal?** No. Meta's band for the optimised stage is 1% to 40% of leads. Use an intermediate stage (estimate booked at 30%) or signed contracts (10%).
3. **A week's step raised spend from USD 2,100 to USD 2,310 and purchases from 66 to 70. What is the marginal cost and the decision?** 210 ÷ 4 = USD 52.50, above the USD 36 break-even. Four purchases is inside the noise, so hold one more week and compare two weeks; over two weeks 420 ÷ 6 = USD 70.00, so step back.
4. **A cost per result goal of USD 30 is added when the 30-day average is USD 32.61. Spend falls to 55% of plan. What went wrong and what should the goal have been?** The goal was below what winning costs, so the ad set entered fewer auctions. Meta's start values are 10% to 20% above the average: 32.61 × 1.10 = 35.87 to 32.61 × 1.20 = 39.13. The top of that range exceeds the USD 36 break-even, so a goal would not have protected profit; the better choice was no goal.
5. **The Meta-to-store ratio has been 1.12 for months and is 1.49 this week, with a cost per purchase that looks better than ever. What is the likely cause and the first check?** Duplicate counting (incident 2): compare event name and event ID between browser and server. 88 reported against 59 × 1.12 = 66 true purchases, so the true cost is 2,100 ÷ 66 = USD 31.82, not USD 23.86.
6. **On Wednesday of week 9 the app's iOS campaign shows USD 19 per trial on three days of data. Why is cutting its budget wrong?** iOS results arrive after randomised delays and in coarse form, so the first days are incomplete; the cut is a significant edit that restarts learning. On day 8 the cost was USD 11.90. The cut lost (318 × 2 × 21 − 7,000) − (472 × 21 − 5,950) = USD 2,394.
7. **At USD 500 a day and USD 12 per trial, how many trials a week and how many campaigns can each reach 50?** 3,500 ÷ 12 = 291.7 trials; 3,500 ÷ (12 × 50) = 5.83, so up to five could reach 50 each; the project uses two (iOS 2,100 ÷ 12 = 175, Android 1,400 ÷ 12 = 116.7), because Meta's guidance is to consolidate.
8. **Why can the shop not run a Conversion Lift study in October?** Meta's guide is at least USD 5,000 of spend and 500 conversions in the period; the shop buys about 270 purchases a month (about 64 × 4.2), below 500, so the study would not reach its sample.
9. **Why not cut the shop's budget in the dear weeks before Black Friday?** At USD 300 a day it gets 54 to 56 purchases a week, close to 50; a cut of 10% would give about 49 to 50 and push the ad set towards "Learning limited", raising cost further. The shop decided in advance to accept a thin margin (USD −156 and −84 in weeks 24 and 25).
10. **A rule says "raise the budget 20% every 3 days". How do you treat it?** As a practitioner option, not Meta's: Meta gives examples (USD 100 to 101, USD 100 to 1,000) and says significance depends on size. At 20% every 3 days a budget of 100 reaches 100 × 1.2⁵ = about 249 after five steps; judge each step by marginal cost, and step back if it stays above break-even for a full week.

Sources: rulings.md (sections 1 and 2); this module, as cited in the text.

## 7. Connects to

- [12-playbooks](12-playbooks.md): the single-moment procedures (launch, first 14 days, weekly review, scaling, peak, rescue) that the phases of 2.7 call; the worked 28-day plan that the shop project continues.
- [00-foundations](00-foundations.md) and [10-measurement](10-measurement.md): break-even arithmetic, attribution settings, reconciliation and the experiments of phase 8.
- [01-system-model](01-system-model.md), [04-bidding-budget](04-bidding-budget.md) and [11-diagnostics](11-diagnostics.md): learning, the ad-set formula, bid strategies, scaling and the diagnostic order behind the incident playbooks.
- [02-signals](02-signals.md), [07-catalog-commerce](07-catalog-commerce.md), [08-leads-messaging](08-leads-messaging.md) and [09-app](09-app.md): the acceptance tests and the goal paths of phase 1 and the trees.
- [13-policy-privacy](13-policy-privacy.md): account health, ad review and special categories (phase 2, incidents 5, 6 and 22).
- [14-glossary](14-glossary.md) and [15-sources-changelog](15-sources-changelog.md): definitions, dated changes and the open questions of section 5.
- [reference/limits](reference/limits.md) and [reference/settings](reference/settings.md): every limit and default the steps rely on, with the pages that state them.
- [maths/README](maths/README.md): the sums behind the steps: [learning-phase-stats](maths/learning-phase-stats.md), [bid-strategy-maths](maths/bid-strategy-maths.md), [auction-pacing](maths/auction-pacing.md), [attribution](maths/attribution.md), [lift-tests](maths/lift-tests.md), [robyn-mmm](maths/robyn-mmm.md) and [ranking-stack](maths/ranking-stack.md).
- [task-index](task-index.md): find the page for a work question.

Sources: rulings.md (sections 1 and 2); modules 00-foundati; 01-system-mo; 02-sign; 04-bidding-bud; 07-catalog-comme; 08-leads-messag; 09-; 10-measurem; 11-diagnost; 12-playbo; 13-policy-priv; 14-gloss; 15-sources-change.
