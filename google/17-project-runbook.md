# 17 — Running a full project: decision trees, campaign structure and runbook

Verified on: 2026-12-06 · Tags: see [README](README.md#evidence-tags) · Corrected on: 2026-12-18 (runbook freshness: budget and Learning statements, the lift-study minimums, the Target CPA and Target ROAS names from June 2026 and the AI Max upgrade brought in line with modules 04, 05 and 10; pointers to the limits, settings, search-matching, maths and task-index pages; see section 8 and 15, section 7); earlier on 2026-12-17 (order for a drop in results made the same as in 11 and 12; the trees themselves are unchanged since 2026-12-16); earlier on 2026-12-16 (source lists added to section 2; statements the facts do not support fixed or marked as ours; the August 2026 bidding update put in the past tense; see section 8)

**Where this sits:** This module comes after [12 — Playbooks](12-playbooks.md). Module 12 gives procedures for single moments (launch, the first weeks, the weekly review, testing, a drop in results); this module answers what comes before and around them: which campaign type, which optimisation event, which goal and structure to choose, and how to run a whole project for six months. It adds no new facts: every rule names its reason, the evidence tag of that reason and the module sub-section that explains it.
**Read first:** [00 — Foundations](00-foundations.md), [01 — System model](01-system-model.md), [02 — Signals and conversion tracking](02-signals.md), [03 — Campaign structure](03-campaign-structure.md), [04 — Bidding and budget](04-bidding-budget.md), [10 — Measurement and attribution](10-measurement.md), [11 — Diagnostics](11-diagnostics.md), [12 — Playbooks](12-playbooks.md), and the objective modules [07 — Catalog and commerce](07-catalog-commerce.md), [08 — Leads](08-leads.md) and [09 — App campaigns](09-app.md).
**After this you can:**
- Choose a campaign type and an optimisation event for a business, and test whether the budget can buy enough of that event for Smart Bidding to learn.
- Walk the decision tree for a shop (Sales), a lead business (Leads) or an app, node by node, and write down the choice and the reason at each node.
- Decide when calls or messages should be the conversion, and what Google can and cannot optimise on a call.
- Run several objectives in one account without campaigns fighting each other, and know which budget and strategy sharing tools are allowed for which campaign type.
- Name campaigns and keep a change log that lets you separate your own changes from outside effects.
- Say what would make you reopen each decision ("Revisit this tree if...").

How to read the numbers. The three businesses used throughout (a home-goods shop, a home-cleaning company and a subscription fitness app) and all their figures are invented and tagged [I]; the arithmetic is shown so you can redo it with your own numbers. A figure the platform itself publishes is tagged [M] and is given with the scope the platform gives it (which campaign type, which period). A rule that rests only on a practitioner is tagged [P], on a creator video or social post [S], on the platform's AI assistant [A] (a lead to check, never a rule). Where the platform is silent, the text says so and marks our own choice [I] with its reasoning.

## 1. The idea in plain words

Three people sit down on the same Monday to decide what to run on Google.

Mara sells home goods online. She has four hundred products, an online shop that can report each sale with its price, and about three hundred dollars a day to spend. Her first thought is "which campaign type?", but her adviser asks something else first: "How many sales can three hundred dollars buy in a month?" If the answer is a few hundred, the automatic bidding has plenty to learn from, and one big campaign is better than five small ones. If the answer were thirty, she would have to choose differently, perhaps count an earlier step such as "added to basket".

Tomas runs a cleaning company. People ask for a quote through a form or a phone call, and only later does a salesperson sign a contract. A form fill is not a customer. Tomas decides to start by counting leads, to feed the real outcomes back to Google once they flow, and to be honest that his budget buys fewer leads per day than Google would like, so he keeps the structure tiny.

Ines has a fitness app with a free trial. Her real goal is paying subscribers, but a payment happens a week after the trial starts, and many iPhone users cannot be followed at all. She decides to count "trial started", because it happens fast and in volume, and to keep the paid step as something she watches rather than something she bids on.

Each of them then does the same boring things in the same order: check that counting works, choose one thing to count, set a budget and a target that match what the business can afford, keep the number of campaigns low, write down every change, and leave things alone while Google's bidding settles. This module is their map: the questions, the answers, the reasons, and what to do if the answers change.

### Key terms used in this module

All terms below are already defined; this module defines nothing new.
- Campaign and goal choice: [campaign type](14-glossary.md#campaign-type), [campaign goal](14-glossary.md#campaign-goal), [Performance Max](14-glossary.md#performance-max), [Standard Shopping](14-glossary.md#standard-shopping), [Demand Gen](14-glossary.md#demand-gen), [App campaign](14-glossary.md#app-campaign), [asset group](14-glossary.md#asset-group), [consolidation](14-glossary.md#consolidation) (modules [03](03-campaign-structure.md), [07](07-catalog-commerce.md), [09](09-app.md)).
- Signals: [conversion action](14-glossary.md#conversion-action), [conversion goal](14-glossary.md#conversion-goal), [primary conversion](14-glossary.md#primary-conversion), [GCLID](14-glossary.md#gclid), [enhanced conversions](14-glossary.md#enhanced-conversions), [enhanced conversions for leads](14-glossary.md#enhanced-conversions-for-leads), [transaction ID](14-glossary.md#transaction-id), [offline conversion](14-glossary.md#offline-conversion) (modules [02](02-signals.md), [08](08-leads.md)).
- Bidding and budget: [Smart Bidding](14-glossary.md#smart-bidding), [Target CPA](14-glossary.md#target-cpa), [Target ROAS](14-glossary.md#target-roas), [learning period](14-glossary.md#learning-period), [bid strategy status](14-glossary.md#bid-strategy-status), [portfolio bid strategy](14-glossary.md#portfolio-bid-strategy), [shared budget](14-glossary.md#shared-budget), [average daily budget](14-glossary.md#average-daily-budget) (module [04](04-bidding-budget.md)).
- Leads and calls: [lead](14-glossary.md#lead), [qualified lead](14-glossary.md#qualified-lead), [lead quality](14-glossary.md#lead-quality), [lead form asset](14-glossary.md#lead-form-asset), [call conversion](14-glossary.md#call-conversion), [call reporting](14-glossary.md#call-reporting) (module [08](08-leads.md)).
- Measurement and checks: [conversion lag](14-glossary.md#conversion-lag), [incrementality](14-glossary.md#incrementality), [impression share](14-glossary.md#impression-share), [weekly review](14-glossary.md#weekly-review), [readiness check](14-glossary.md#readiness-check) (modules [10](10-measurement.md), [11](11-diagnostics.md), [12](12-playbooks.md)).

## 2. Mechanics

How to read a tree. Each tree is a list of nodes. A node is a question. Each answer leads to the next node or to a setting. Each answer carries the tag of its reason and a link to where that reason is explained, written as `(why: [04-bidding-budget, 2.5](04-bidding-budget.md))`; in tables the same is shortened to `[04, 2.5]`. Where a node is worked for one of the three businesses, the decision is in bold and carries a tag. For the limits and defaults a step relies on, `reference/limits.md`, `reference/settings.md` and `reference/search-matching.md` hold the full lists; the arithmetic behind bids, learning data volume, attribution and lift tests is in `maths/README.md`. Strategy names: from June 2026 Google Ads shows Target CPA and Target ROAS as standalone options, and the old labels "Maximize conversions with a Target CPA" and "Maximize conversion value with a Target ROAS" function the same and both appear during the transition `[M]` ([04, 2.2](04-bidding-budget.md)). Every tree ends with **"Revisit this tree if..."**: the concrete evidence that would change a branch. Trees choose; procedures live in module 12, and each tree points to them ("follow [12, 2.2](12-playbooks.md)").

### 2.1 Tree 0: which objective or campaign type, which optimisation event

Tree 0 is asked once per business, before any other tree. It has four nodes: what outcome you buy (T0.1), which event stands for that outcome (T0.2), whether the budget can buy enough of that event (T0.3, the volume test), and what to do if it cannot (T0.4).

```
T0.1 outcome you buy
   |-- products sold online from a feed ------> Tree S (2.2)
   |-- leads (forms, calls) -----------------> Tree L (2.3)  [+ 2.5 if calls matter]
   |-- app installs / in-app actions --------> Tree A (2.4)
   |-- reach, visual demand, store visits ---> outside this module (03, 2.7-2.9; 20)
        |
        v
T0.2 optimisation event = the conversion closest to the sale
     that still passes the volume test
        |
        v
T0.3 volume test: events per 30 days, budget multiple, per-campaign split
        |-- pass --> choose bid strategy in the tree (S4, L4, A3)
        |-- fail --> T0.4 options in order: budget, fewer units, earlier event, accept
```

#### T0.1 What outcome do you buy, and so which campaign type?

The campaign type cannot be changed after the campaign exists, so a wrong choice is rebuilt, not edited (why: [03-campaign-structure, 2.1](03-campaign-structure.md), [M]). The goal chosen at the first step decides which campaign types are offered, and the campaign type decides which bid strategies are available; Performance Max is offered for the Sales, Leads and Local store visits and promotions goals on one page; other pages add Website traffic or no goal at all (the pages differ) (why: [03, 2.1](03-campaign-structure.md), [M]). A Search campaign needs at least one conversion goal (why: [03, 2.1](03-campaign-structure.md), [M]).

| Outcome you buy | Campaign type to start with | Optimisation event (primary conversion action) | Bid strategies available | Why |
|---|---|---|---|---|
| Online sales of catalog products | Performance Max with a Merchant Center feed; Search for brand and non-brand text queries; Standard Shopping only where you need separate budgets or inventory targets | Purchase with value and currency | Maximize conversion value, optionally with Target ROAS; or Maximize conversions with optional Target CPA | A feed is the only way products reach Shopping ads [M] ([07, 2.10](07-catalog-commerce.md)); Standard Shopping is best when you need specific budgets or inventory targets [M] ([07, 2.10](07-catalog-commerce.md)) |
| Leads by form or phone | Search (with lead form assets and call assets); Performance Max for leads later; pay-per-lead Performance Max only if eligible | One lead stage: submitted lead, qualified lead or converted lead | Maximize conversions or Target CPA; with values, Maximize conversion value or Target ROAS | Google says to use qualified or converted lead goals when offline outcomes are measured [M] ([08, 2.1](08-leads.md)); pay-per-lead needs a US business with a verified Business Profile in an eligible category [M] ([03, 2.5](03-campaign-structure.md)) |
| App installs, in-app actions, pre-registration | App campaign (ACi for installs, ACe for engagement, ACpre for pre-registration) | Install, in-app action or in-app value | Target CPI [I] or Maximize conversions for installs; Target CPA for in-app actions; Target ROAS or Maximize conversion value for value | Three subtypes with different requirements [M] ([09, 2.1](09-app.md)); ACe needs an app with at least 50,000 installs [M] ([09, 2.1](09-app.md)) |
| Reach, visual demand creation, YouTube engagement | Demand Gen or Video | Outside the three businesses here | See [04, 2.12](04-bidding-budget.md) | Demand Gen runs image and video ads across YouTube, Discover and Gmail [M] ([03, 2.7](03-campaign-structure.md)) |
| Store visits, local actions | Performance Max for store goals, Local or Smart [I] | Offline or local conversions | See [03, 2.9](03-campaign-structure.md) | Store goals need a minimum of 10 business locations [M] ([03, 2.3](03-campaign-structure.md)) |

The three businesses: Mara's shop is the first row, Tomas's cleaning company the second, Ines's app the third. None of them needs the last two rows at the start.

Sources: F1–F26

#### T0.2 Which event do you optimise?

One rule governs the choice: pick the conversion closest to a sale or closed deal that still has at least 15 conversions in the last 30 days, bid toward a single stage of the funnel, and keep delay short (under 7 days where possible) (why: [04-bidding-budget, 2.5](04-bidding-budget.md) and [2.1](04-bidding-budget.md), [M]). Two things follow. First, the event must be a primary conversion action in a goal the campaign uses; a secondary action is recorded for observation and does not steer bidding (why: [02-signals, 2.1](02-signals.md), [M]). Second, Smart Bidding learns from every conversion action reported in the Conversions column, even across different goals and strategy types, so the set of primary actions in an account defines what the algorithm sees (why: [02, 2.1](02-signals.md), [M]). A "Website visits" action is for reporting and cannot be bid on (why: [04, 2.5](04-bidding-budget.md), [M]).

How the three ladders look, with the expected count per 30 days if the whole monthly budget is spent at the target cost [I]:

| Business | Early event | Middle event | Late event | Event chosen first |
|---|---|---|---|---|
| Shop | Add to cart | Begin checkout | **Purchase**: $9,000 ÷ $30 = 300 | Purchase [I] |
| Cleaning | **Lead (form or call)**: $4,500 ÷ $30 = 150 | Qualified lead (50% of leads): 150 × 0.5 = 75, at $30 ÷ 0.5 = $60 each | Signed contract (20% of qualified): 75 × 0.2 = 15, at $4,500 ÷ 15 = $300 each | Lead, then qualified lead [I] |
| App | Install | **Trial start**: $15,000 ÷ $12 = 1,250 | Paid subscription (35% of trials): 1,250 × 0.35 = 437.5, at $12 ÷ 0.35 = $34.29 each | Trial start [I] |

Why the early events are not chosen where a later one passes: a bid strategy buys more of whatever you count, so counting every form fill finds people who submit forms, including those who never become customers (why: [08, 2.1](08-leads.md), [I] reasoning on a [M] mechanism).

Sources: F27–F35

#### T0.3 The volume test

The volume test asks: can the budget buy enough of the chosen event for Smart Bidding to learn? Compute three numbers and compare each with the platform's figure for the scope you use.

1. Events per 30 days = monthly budget ÷ expected cost per event [I].
2. Budget multiple = average daily budget ÷ target cost per event, where the daily budget is the monthly budget ÷ 30.4 (why: the platform sets the monthly limit at 30.4 × the daily budget, [04, 2.11](04-bidding-budget.md), [M]).
3. Events per strategy = events divided across the campaigns or ad groups that share a strategy [I].

The platform's figures, each with its scope as the pages give it (none of them is a universal minimum; the modules say no page gives one minimum per strategy and campaign type, see [04, section 5](04-bidding-budget.md)):

| Figure | Scope the platform gives | Tag, link |
|---|---|---|
| At least 15 conversions in the past 30 days | Minimum history for Target ROAS on Search and Shopping, at conversion tracking level; also the bar for a lead goal to work as a bidding signal (account level) and for a Performance Max campaign to perform stably | [M] [04, 2.4](04-bidding-budget.md); [08, 2.1](08-leads.md); [07, 2.10](07-catalog-commerce.md) |
| At least 30 conversions a month per ad group | "If hitting your target consistently matters" (Target ROAS guidance) | [M] [04, 2.2](04-bidding-budget.md) |
| About 50 conversions | A new campaign getting through its initial learning period; also the amount for the system to build a foundational understanding | [M] [12, 2.7](12-playbooks.md); [04, 2.1](04-bidding-budget.md) |
| At least 50 conversions a week at campaign level per strategy | Target ROAS (alongside "give a strategy at least 15 days before evaluating") | [M] [04, 2.1](04-bidding-budget.md) |
| 10 conversions every day or 300 in 30 days | Minimum history for Target ROAS in App campaigns | [M] [04, 2.4](04-bidding-budget.md) |
| Daily budget at least 10 times target CPA | Smart Bidding in general with a suggested budget, and Demand Gen | [M] [04, 2.3](04-bidding-budget.md) |
| Daily budget at least 15 times target CPA | App campaigns for engagement, and one page that also covers video action campaigns | [M] [04, 2.3](04-bidding-budget.md) |
| 10 times target CPA (10 to 15 on one page) | In-app actions in install campaigns | [M] [09, 2.3](09-app.md) |
| 50 times target CPI | App campaigns optimising for install volume | [M] [09, 2.3](09-app.md) |
| Suggested budget at least 5 times the target baseline; at least $100 a day | Maximize strategies (the budget panel); $100 for Maximize conversions | [M] [04, 2.7](04-bidding-budget.md); [04, 2.2](04-bidding-budget.md) |
| Greater than 20 × (average conversion value ÷ tROAS) | Daily budget for value-based bidding | [M] [04, 2.4](04-bidding-budget.md) |
| 3 to 5 times target CPA | A practitioner suggestion | [P] [04, 3](04-bidding-budget.md) |

How fast results settle at a given multiple, from the page that gives the 15 times figure: above 15 times, 7 to 8 days; 10 to 15 times, 2 weeks; 5 to 10 times, 3 weeks (why: [04, 2.3](04-bidding-budget.md), [M]). How far cost per conversion may swing at a given volume: fewer than 30 conversions, up to 100%; 50, up to 50%; 100, up to 20%; 500, less than 20%; the period over which those are counted is not stated (our reading from silence, [I]) (why: [04, 2.5](04-bidding-budget.md), [M]). The Learning status itself never lasts more than 7 days and ads keep running during it (why: [01, 2.5](01-system-model.md), [M]). Google's guidance on an unchanged first period is still at least 2 weeks (why: [12, 2.7](12-playbooks.md), [M]).

Where the modules give no figure: no page found for Search gives a minimum conversion count for Target CPA (why: [04, 2.3](04-bidding-budget.md) and section 5, our reading from silence, [I]); other pages say to use Maximize Conversions or Maximize Clicks without a target until 15 to 30 conversions, and that campaigns under 15 leads a month stay on Maximize Conversions rather than Target CPA. Our rule for Search lead campaigns, used in Tree L: at least 30 conversions per 30 days for each unit that has its own strategy, so that the lead goal's 15 is cleared twice over [I].

**Worked: Shop.** The daily budget is $9,000 ÷ 30.4 = $296. At the $30 target that is 300 purchases a month, about 69 a week (300 × 7 ÷ 30.4). Tests: 15 in 30 days passes (300); 50 a week passes for one campaign (69), but two campaigns each at half would see about 35 a week and fail; the 10× multiple needs $300 and the budget is 9.9×, within $4 of the bar (treated as met, [I]); the 15× multiple needs $450 (fail); the value-bidding rule needs 20 × ($80 ÷ 2.667) = 20 × $30 = $600 (fail). **Decision S0: purchase is the event, and the shop runs as one value-bid campaign, not two [I]**, because the budget clears the 10× and 50-a-week bars once but not twice.

**Worked: Cleaning.** The daily budget is $4,500 ÷ 30.4 = $148. A lead at $30 gives 150 a month, about 35 a week. Tests: 15 in 30 days passes (150); 30 per ad group allows at most 150 ÷ 30 = 5 ad groups; the 5× panel multiple needs $150 and the budget is $148, 4.9×, within $2 of the bar (treated as met, [I]); the 10× multiple needs $300 (fail, 4.9×). A qualified lead (75 a month at $60) passes 15 in 30 days but its daily budget multiple is $148 ÷ $60 = 2.5×; a signed contract (15 a month) sits exactly on the 15 line with a delay of weeks. **Decision L0: lead (form and call, one stage) is the first optimisation event; qualified lead becomes the event after 2 to 3 conversion cycles of tracking [I]**, with the accepted compromise in T0.4.

**Worked: App.** The daily budget is $15,000 ÷ 30.4 = $493. A trial at $12 gives 15,000 ÷ 12 = 1,250 a month, about 41 a day. Tests: the chosen in-app action should be done by at least 10 different users a day (why: [09, 2.3](09-app.md), [M]): 41 passes; Google's budget multiple for in-app actions is 10 times the target CPA, and one page says 10 to 15 times (why: [09, 2.3](09-app.md), [M]); at the $12 target that is $120 and $180 [I], and $493 clears both (4.1 times the $120). With 60% of installs on iOS, a 60/40 split gives 25 trials a day on iOS and 16 on Android, each above 10. Paid subscriptions: 437.5 a month, 14.4 a day, above 10 a day, but a 7-day free trial means every paid event arrives at least 7 days after the install, while the pages prefer delays under 7 days where possible (why: [04, 2.1](04-bidding-budget.md), [M]). **Decision A0: trial start is the event; paid subscription is tracked as a secondary action and watched [I].**

Sources: F36–F75

#### T0.4 If the volume test fails: options in order

| Order | Option | What it costs you | When to prefer it |
|---|---|---|---|
| 1 | Raise the budget | Money. Move in steps of about 5 to 15% with a week between steps; the pages give 20%, 5 to 10% (no more than 15% a week) and 15% for leaving budget-constrained mode (why: [04, 2.11](04-bidding-budget.md), [M]; that no page says which governs is our reading from silence [I]; the safe reading, small steps with at least a week between, is [I]) | The business case supports it: the cost per event is below its value |
| 2 | Fewer campaigns, ad groups or asset groups | Less control and less reporting detail. Learning belongs to the campaign that collected it, so splitting gives each half less data and a fresh start; this is our inference, Google gives no consolidation rule (why: [03, 2.14](03-campaign-structure.md), [I]) | Always before option 3, because it costs nothing |
| 3 | An event earlier in the funnel | The event is a weaker proxy for the outcome. Counting form fills lets bidding chase leads that do not become customers (why: [02, 2.1](02-signals.md), [M]) | The late event has under 15 in 30 days or delays over 7 days (the 15 in 30 days is stated in [04, 2.5](04-bidding-budget.md) and the under-7-day delay is preferred in [04, 2.1](04-bidding-budget.md), [M]; using them as a switch point is our rule [I]). Then upload the later outcomes anyway as secondary data [I] |
| 4 | Accept limited learning, knowingly | Wider swings (up to 100% below about 30 conversions) and slower settling (up to 4 weeks of initial learning below 30 conversions; 3 weeks at a budget of 5 to 10 times the target CPA) (why: [04, 2.5](04-bidding-budget.md) and [2.3](04-bidding-budget.md), [M]) | Options 1 to 3 are used up. Write the decision down (the decision record in 2.8) |

**Worked: Cleaning.** Option 1: $300 a day is $9,120 a month (30.4 × $300), double the budget. Not available. Option 2: one campaign and no more than 5 ad groups (see above). Option 3: the lead is already the earliest event we would use. Option 4: accepted. **Decision L0a: run one Search campaign with at most 3 ad groups, start on Maximize conversions without a target, expect up to 3 weeks before judging, and set the rule "no judgement before 21 days and not before about 50 conversions" [I]** (21 days from the 5 to 10 times row (why: [04, 2.3](04-bidding-budget.md), [M]); 50 is the platform's figure for a new campaign (why: [04, 2.2](04-bidding-budget.md), [M]), at about 5 leads a day it arrives in about 10 days, so the 21 days is the binding limit). The other two businesses pass.

**Revisit this tree if...**
- the cost per event doubles or halves from the planned figure: recompute T0.3 (a shop at $60 per purchase sees 150 purchases, 34 a week, and no longer clears 50 a week [I]);
- the budget changes by more than 25% in either direction;
- Google's pages give a minimum per strategy and campaign type (module 04 says none exists today);
- the later event's delay falls under 7 days or its volume passes 30 in 30 days (then move down the ladder);
- the platform changes which campaign types a goal offers (03, 2.1).

Sources: F27, F35, F66, F76–F79

### 2.2 Tree S: Sales

Tree S is for a business that sells products online and has a product feed. It is worked for Mara's shop: average order value $80, gross margin 45%, so the break-even cost per purchase is $80 × 0.45 = $36; target $30; budget $9,000 a month; 400 products [I]. Break-even return on ad spend is $80 ÷ $36 = 2.22 (222%); the target return is $80 ÷ $30 = 2.67 (267%) [I] (formulas: maximum cost per conversion = order value × margin; break-even return = 1 ÷ margin, [00-foundations, 2.7](00-foundations.md), [I]). Launch procedure: [12, 2.1](12-playbooks.md) and [12, 2.3](12-playbooks.md).

**S1. Is the purchase signal ready?**

| Condition | Choice | Why |
|---|---|---|
| Purchase action exists, primary, with value and ISO currency | Keep exactly one Purchase action primary; set older duplicates to secondary | Google says to keep only one Purchase action primary and set older duplicates to secondary [M] ([02, 2.1](02-signals.md)); that two primary Purchase actions after a migration is a common mistake, and that it double counts the sale, is our reading [I]; value bidding needs two or more different values, and a tag currency code that is not a 3-letter ISO 4217 code is ignored in favour of the default value's currency [M] ([02, 2.6](02-signals.md), [04, 2.2](04-bidding-budget.md)) |
| Count setting | Every, with a transaction ID on each order | Every is meant for sales; the transaction ID, not the Count setting, is the recommended guard against double counting [M] ([10, 2.4](10-measurement.md), [02, 2.6](02-signals.md)) |
| Platform integration in place | Use the platform's own connector, remove legacy tags | A legacy tag left after adding a new one double counts [M] ([02, 2.1](02-signals.md), [2.16](02-signals.md)) |
| Click ID and matching | Auto-tagging on; decide enhanced conversions for web now (terms accepted in settings) | The GCLID is required for website conversion tracking; enhanced conversions add a second matching path [M] ([12, 2.1](12-playbooks.md)) |

**Shop S1: one primary Purchase action, Count = Every, transaction ID from the order number, auto-tagging on, enhanced conversions on, legacy tags removed [M rules, [I] bundle].**

Sources: F80–F92

**S2. Where does the conversion happen?**

| Condition | Choice | Why |
|---|---|---|
| Checkout is on your site | Web conversion action from the tag | Tag-based tracking is one of two set-up routes, and the Google tag with an event snippet is the recommended tag [M] ([02, 2.1](02-signals.md)); that it is the default route is our reading [I] |
| Some sales close in a store or by phone | Add store sales or offline import as a separate action | Offline outcomes need an import and an identifier [M] ([02, 2.11](02-signals.md), [08, 2.5](08-leads.md)) |
| Checkout is on a marketplace you cannot tag | You cannot optimise on it; use the nearest event you own | Google counts only where tracking is configured [M] ([09, 2.4](09-app.md) states this for apps; the same logic applies to web [I]) |

**Shop S2: web checkout only.**

Sources: F93–F98

**S3. Is the catalog ready?**

| Condition | Choice | Why |
|---|---|---|
| Merchant Center account not yet linked | Link the intended account before creating the campaign | The account cannot be changed after the campaign is created [M] ([12, 2.3](12-playbooks.md)) |
| Account-level issues open | Fix before launch | They must be resolved before a Shopping campaign can serve [M] ([07, 2.7](07-catalog-commerce.md)) |
| Product-level issues | Launch when at least 90% of the products you want advertised show no issues | Disapproved or out-of-stock products cannot serve [M] ([07, 2.7](07-catalog-commerce.md)); the 90% bar is our own [I] |
| Item IDs in the conversion tag | Must equal the feed id exactly | Mismatched IDs are flagged for comparison with Merchant Center IDs [M] ([07, 2.10](07-catalog-commerce.md)); that mismatches break reports is our reading [I] ([07, 2.2](07-catalog-commerce.md)) |

**Shop S3: link first; 0 account-level issues; at least 360 of 400 products (400 × 0.9) clean at launch; sale prices in the feed [I].**

Sources: F99–F105

**S4. Which goal and bid strategy?**

| Condition | Choice | Why |
|---|---|---|
| New campaign, no conversion history | Maximize conversions without a target first | Suggested start for a new campaign; value bidding needs at least 30 conversions in the previous 30 days [M] ([04, 2.2](04-bidding-budget.md)) |
| Baseline known, values differ, at least 30 conversions in 30 days and 3 to 4 weeks of value history | Maximize conversion value with a Target ROAS from your own history | Target ROAS needs history; first target from at least 30 days of data, relaxed (our reading, [I]); a target set too high limits traffic [M] ([04, 2.5](04-bidding-budget.md)) |
| Switching strategy later | Do it once, not repeatedly | Do it once is our rule [I]; a new bid strategy can show Learning for up to 7 days, and the biggest reset comes from changing the conversion goal [M] ([04, 2.5](04-bidding-budget.md), [01, 2.5](01-system-model.md)) |

**Shop S4: weeks 1 to 4 on Maximize conversions (about 300 purchases a month clears 30); week 5, one switch to Maximize conversion value with Target ROAS 250% [I].** Arithmetic: if the 4-week ROAS observed is 280%, a relaxed target about 10% lower is 252%, rounded to 250%. It sits between break-even (222%) and target (267%); 250% implies $80 ÷ 2.5 = $32 per purchase. The 10% is ours; Google gives no percentage (why: [04, section 5](04-bidding-budget.md), [M] silence).

Sources: F106–F115

**S5. Automated or manual?**

| Condition | Choice | Why |
|---|---|---|
| You want one goal, no keyword or product-group management | Performance Max with the feed: targets are measured across the whole campaign, not per channel | [M] ([12, 2.3](12-playbooks.md), [03, 2.3](03-campaign-structure.md)) |
| You need separate budgets or inventory targets | Standard Shopping for that subset | [M] ([07, 2.10](07-catalog-commerce.md)) |
| Same products in both | Google allows it, Ad Rank decides (our reading, [I]), and advises avoiding overlap; priority (Low, Medium, High) acts only between Shopping campaigns | [M] ([03, 2.3](03-campaign-structure.md), [2.4](03-campaign-structure.md), [2.6](03-campaign-structure.md)) |
| Brand queries deserve their own control | Search brand campaign, plus a brand exclusion on Performance Max | [M] ([05, 2.7](05-audiences.md)) |

**Shop S5: one Performance Max campaign with the feed; no Standard Shopping at launch [I]**, because a second campaign on the same products creates the overlap Google advises avoiding and splits the 69 purchases a week.

Sources: F9, F116–F125

**S6. How many campaigns, by budget tier?** The platform gives no number of campaigns per account (why: [03, 2.14](03-campaign-structure.md), our reading from silence, [I]), so tiers come from the 50-a-week figure for Target ROAS ([04, 2.1](04-bidding-budget.md), [M]): a Target ROAS campaign needs 50 × $30 = $1,500 a week, or $1,500 × 30.4 ÷ 7 = $6,514 a month [I].

| Monthly budget | Structure | Why |
|---|---|---|
| Under about $6,500 | One Performance Max campaign; accept fewer than 50 a week knowingly | Consolidate so the AI has data and history [M] ([07, 2.10](07-catalog-commerce.md)); T0.4 option 4 |
| About $6,500 to $13,000 | One value-bid Performance Max campaign; brand Search added when brand queries justify it, under 10% of budget | Two value campaigns would each fall under 50 a week [I] |
| Above about $13,000 | Two or more value-bid campaigns, each above 50 a week, split by margin or product family, plus brand Search | Each campaign is a learning unit [I] ([03, 2.14](03-campaign-structure.md)) |

**Shop S6: tier 2, one campaign; four asset groups by product family (400 ÷ 4 = 100 products each), no product in two groups [I].** Different product sets avoid listing group overlap, and each group may hold up to 1,000 listing groups (why: [03, 2.4](03-campaign-structure.md), [M]).

Sources: F46, F126–F129

**S7. Budget and targets.**

| Item | Value and arithmetic | Why |
|---|---|---|
| Daily budget | $9,000 ÷ 30.4 = $296 | For most campaigns the monthly limit is 30.4 × the daily budget [M] ([04, 2.11](04-bidding-budget.md)); the $296 is our arithmetic [I] |
| Spending limits | $592 on one day (2 × $296); $8,998 a month (30.4 × $296) | A day can reach 2 times the average and the monthly limit is 30.4 times it [M] ([04, 2.11](04-bidding-budget.md)) |
| Multiple check | $296 ÷ $30 = 9.9× | Google suggests at least 10× the target CPA [M] ([04, 2.3](04-bidding-budget.md)); 9.9× is 0.1× short, so round the budget up to $300 (10×) if the cost allows [I] |
| Change steps | At most about 15% a week: $296 to $340 | Pages differ (20%; 5 to 10%, 15% a week); the overlap is [I] ([04, 2.11](04-bidding-budget.md)) |
| Sale days | 3 × expected spend (2 × without history); seasonality adjustment at least 2 business days ahead, only for events shorter than the page's limit (7 days on most pages, 14 on one) | [M] ([04, 2.7](04-bidding-budget.md), [2.8](04-bidding-budget.md), [12, 2.7](12-playbooks.md)) |

Sources: F48, F77, F130–F141

**S8. Creative.** Performance Max asset groups need at least 7 images including one 1200 × 1200, or 4 or more unique images on another page; use the higher number (why: [03, 2.4](03-campaign-structure.md), [M], pages differ). An asset group can include up to 20 images on one page (others say 15) [M] ([12, 2.3](12-playbooks.md)). Add video: Google reports an average 12% conversion uplift with at least one video, its own average, not a promise [M] ([07, 2.10](07-catalog-commerce.md)). Wait about 2 to 3 weeks before reading Ad strength; upload new assets at least 3 days before a sale [M] ([03, 2.4](03-campaign-structure.md)). Module [06](06-creative.md) covers asset quality. **Shop S8: 8 images, 2 logos, 3 videos in 3 shapes (horizontal, vertical, square) [I]**, because the horizontal-vertical-square mix is Google's own suggestion [M] ([07, 2.10](07-catalog-commerce.md)).

Sources: F142–F149

**S9. Audiences and exclusions.**

| Condition | Choice | Why |
|---|---|---|
| Customer list of past purchasers exists | Use it as an audience signal | The most valuable signal; signals are hints, not limits [M] ([12, 2.3](12-playbooks.md), [03, 2.3](03-campaign-structure.md)) |
| New-customer bidding wanted | Wait until a purchaser list reaches 1,000 active members | Lifecycle goals need 100 members; NCA bidding needs 1,000 [M] ([03, 2.12](03-campaign-structure.md)) |
| Own-brand clicks inside Performance Max | Brand exclusion, not negatives | Stated for Performance Max [M] ([05, 2.7](05-audiences.md)) |
| Irrelevant queries | Negative keyword list (up to 10,000 per campaign); account-level negatives block other campaigns too | [M] ([03, 2.3](03-campaign-structure.md), [07, 2.10](07-catalog-commerce.md)) |

**Shop S9: signal = site visitors and the first purchaser list; New Customer Acquisition off for 8 weeks, then review; starter negatives (free, used, DIY, jobs) [I].**

Sources: F150–F158

**S10. Measurement checks before launch.** All must pass; each is read in the account.

| # | Check | Pass when | Why |
|---|---|---|---|
| 1 | Tag coverage and Tag Diagnostics | Checkout and thank-you pages listed (allow 24 hours); nothing urgent | [M] ([12, 2.1](12-playbooks.md), [02, 2.5](02-signals.md)) |
| 2 | Three test orders of $80 | Three conversions, $240 value, distinct transaction IDs, no GG_ prefix | A GG_ ID means the page sends no ID [M] ([02, 2.6](02-signals.md)) |
| 3 | Refresh a thank-you page | Count stays at three | Duplicate IDs are not counted twice [M] ([02, 2.6](02-signals.md)) |
| 4 | Conversion status | Recording, one primary Purchase | [M] ([02, 2.18](02-signals.md)) |
| 5 | Enhanced conversions diagnostics | Clean after 72 hours (pages say 48 and 72; use the longer) | [M] ([12, 2.1](12-playbooks.md)) |
| 6 | Week-1 reconciliation | Platform purchases do not exceed store orders in the same dates | Ad-attributed orders are a subset of all orders; more means double counting [I] |

**Revisit this tree if...**
- observed cost per purchase passes $36 for 3 conversion cycles (S4, S7);
- purchases fall under 50 a week for a value-bid campaign (S6);
- the feed's clean share falls under 90% (S3);
- a second sales channel (store, marketplace) appears (S2);
- a purchaser list reaches 1,000 (S9);
- Google publishes a campaign count or consolidation rule (03, 2.14).

Sources: F80, F159–F169

### 2.3 Tree L: Leads

Tree L is for a business where a person leaves contact details or calls, and the sale happens later outside Google. It is worked for Tomas's cleaning company: first-year contract value $1,800, gross margin 40% (gross profit $1,800 × 0.40 = $720); 50% of leads qualify and 20% of qualified leads sign; value per lead = 0.5 × 0.2 × $720 = $72; break-even cost per lead $72; target $30; budget $4,500 a month; a CRM and customer list exist; not a restricted or special category [I]. Launch procedure: [12, 2.2](12-playbooks.md) and [12, 2.6](12-playbooks.md).

**L1. What is a lead worth, and what is the ladder of stages?**

| Stage | Share | Count per 150 leads | Cost per stage at $30 per lead | Why it matters |
|---|---|---|---|---|
| Lead (form or call) | 100% | 150 | $30 | Raised a hand; quality varies [I] ([08, 2.1](08-leads.md)) |
| Qualified lead | 50% | 75 | $30 ÷ 0.5 = $60 | Your team judged it worth pursuing [I] ([08, 2.1](08-leads.md)) |
| Signed contract | 50% × 20% = 10% | 15 | $30 ÷ 0.10 = $300 | The business outcome; gross profit $720 each |

**Cleaning L1: value per lead $72; at $30 per lead the month returns 150 × $72 = $10,800 of expected gross profit for $4,500 of spend, a surplus of $6,300 [I].** Rule: value per lead = qualify rate × sign rate × gross profit per customer (formula [I], see [00-foundations, 2.7](00-foundations.md) for the same logic on sales). A target above break-even is what leaves profit.

**L2. How is the lead captured?**

| Route | Use when | Facts that decide it | Why |
|---|---|---|---|
| Landing-page form on your site | You control the site and can add a hidden field | Measured by your conversion tag; carries the GCLID in a hidden field; add reCAPTCHA and server-side checks | [M] ([12, 2.2](12-playbooks.md), [08, 2.5](08-leads.md)) |
| Lead form asset | You want the form inside the ad | Search or Performance Max with a Leads goal and a conversion-based strategy toward a Google lead form goal; only one lead form asset per account; leads stored 60 days, CSV covers 30; webhook for near-real-time delivery | [M] ([08, 2.2](08-leads.md), [2.3](08-leads.md)) |
| Phone call | The sale is closed by phone | Call assets with call reporting on; see 2.5 | [M] ([08, 2.7](08-leads.md)) |

**Cleaning L2: website form with a hidden GCLID field, plus call assets (2.5) [I]. The lead form asset is not used at launch: it is allowed only once per account, needs its own delivery route (a CRM webhook, email notifications or download) and terms-of-service acceptance before the first form goes live (some edits then trigger a policy review), and adds a second capture path before the first is verified [I].** Revisit it as an experiment after week 8 [I] ([12, 2.9](12-playbooks.md)).

Sources: F16, F94, F170–F181

**L3. How do outcomes return to Google?**

| Condition | Choice | Why |
|---|---|---|
| Website leads, CRM holds email or phone | Enhanced conversions for leads (hashed email or phone matched to the website lead); GCLID is still collected by the tag | Recommended for offline conversions from a website lead; does not require storing the GCLID in the CRM [M] ([12, 2.6](12-playbooks.md), [08, 2.4](08-leads.md)) |
| GCLID stored with the lead, no hashed data | GCLID offline conversion import; one method per action, not both | [M] ([12, 2.6](12-playbooks.md)) |
| Sales cycle longer than 90 days | Upload an earlier stage (qualified lead) | A GCLID is kept for 90 days only [M] ([12, 2.6](12-playbooks.md), [08, 2.5](08-leads.md)) |
| Uploads | Daily, through Data Manager (since 15 June 2026 uploads no longer run through the Google Ads API) | [M] ([12, 2.6](12-playbooks.md), [08, 2.5](08-leads.md)) |
| New outcome actions | Create as secondary for the first 2 to 3 weeks (Google's advice for the new enhanced conversions for leads action), then promote after the longer of 1 to 3 conversion cycles or 4 weeks, pages differ ([08, 2.4](08-leads.md)); lower-funnel actions in the wrong category are recategorized and tracked 2 to 3 conversion cycles before bidding uses them ([08, 2.1](08-leads.md)) | [M] ([08, 2.1](08-leads.md), [2.4](08-leads.md)) |

**Cleaning L3: enhanced conversions for leads on; three actions in the account: Lead (primary, from the tag), Qualified lead (secondary, uploaded when sales marks it) and Signed contract (secondary, uploaded when signed) [I].** Signed contracts take about 21 days from lead (invented), well inside 90. A 90% valid-row grade ("Excellent") is the upload quality bar (why: [02, 2.18](02-signals.md), [M]).

Sources: F182–F198

**L4. Which goal and bid strategy?**

| Condition | Choice | Why |
|---|---|---|
| Baseline cost per lead unknown | Maximize conversions, no target | Start with a Maximize strategy when baseline is unknown [M] ([04, 2.5](04-bidding-budget.md)) |
| 30 days of history | Target CPA slightly above the observed average; never an ambitious target | Relaxed first target from at least 30 days before the conversion delay; a target set too low may stop serving [M] ([04, 2.5](04-bidding-budget.md), [2.3](04-bidding-budget.md)) |
| Moving to qualified leads | Recategorize if needed, mark primary but do not yet use for bid optimization, track at least 2 to 3 conversion cycles, then switch and raise the CPA target to match (30 ÷ 0.5 = $60 [I]) | Google's published procedure; it may hurt performance temporarily [M] ([08, 2.1](08-leads.md)) |
| Both lead and qualified lead primary in bidding | Do not | Avoid goals from several Lead Journey Mapping stages [M] ([08, 2.1](08-leads.md)) |

**Cleaning L4: weeks 1 to 8 on Maximize conversions for Lead; then a new campaign with Target CPA on Qualified lead, started after 2 to 3 cycles and at least 15 qualified in the last 30 days, with the target at lead cost ÷ 0.5 [I].** Google's pages give two routes here: switch the goal on the live campaign after tracking 2 to 3 cycles ([08, 2.1](08-leads.md)) [M], or start a new campaign with the new goal, because changing the goal of a live campaign causes the biggest reset of learning ([04, 2.5](04-bidding-budget.md)) [M]. We take the new-campaign route [I]: the old campaign stays on Lead until the new one has left learning, then is paused; the project in 2.10 follows this route. The pitfall, our example [I]: leaving a $30 target on a stage one fifth as frequent asks for a result five times cheaper than is realistic (why: [08, 2.1](08-leads.md), [I] arithmetic on [M]).

Sources: F115, F197, F199–F209

**L5. Automated or manual?**

| Condition | Choice | Why |
|---|---|---|
| Default Search build | Broad match with Smart Bidding; no match-type buckets | 62% of Smart Bidding advertisers use broad match as primary; splitting by match type adds little [M], mechanism [I] ([12, 2.2](12-playbooks.md), [05, 2.2](05-audiences.md)); Google's page banner says campaigns using the campaign-level broad match setting are upgraded to AI Max automatically from September 2026, so check in the account whether that has happened [M] |
| Need to steer queries | Negative keywords and, for brand traffic, brand lists | [M] ([05, 2.3](05-audiences.md), [2.7](05-audiences.md)) |
| Performance Max for leads | A later test, not the start | Pages list lead goals for Performance Max (Contact, Submit lead form, Book appointment, Sign-up, Request Quote, Qualified lead, Converted lead) and allow lead forms there; that no page gives a full lead-specific setup is our reading from silence [I] (why: [08, 2.9](08-leads.md), [M]); keywordless targeting, not manual keywords; no portfolio strategies (why: [03, 2.3](03-campaign-structure.md), [04, 2.7](04-bidding-budget.md), [M]) |
| Pay-per-lead Performance Max | Only for US businesses with a verified Business Profile in an eligible category; a lead cannot be redefined as a form fill (our reading, [I]) | [M] ([03, 2.5](03-campaign-structure.md)) |

**Cleaning L5: one Search campaign, broad match plus Smart Bidding [I].** Pay-per-lead is not chosen because it requires phone calls as a primary conversion goal and pays for valid leads such as phone calls and messages, and our form leads are not named among them (our reading, [I]) (why: [03, 2.5](03-campaign-structure.md), [M]).

Sources: F11–F13, F16, F210–F221

**L6. How many campaigns and ad groups, by budget tier?** Using the 15-in-30-days bar and the 30-a-month-per-ad-group guidance ([04, 2.5](04-bidding-budget.md), [2.2](04-bidding-budget.md), [M]); the tiers are [I].

| Leads per 30 days | Structure | Why |
|---|---|---|
| Under 15 | Build data first: Maximize clicks or Manual CPC, then move up | Automated bidding lacks data [M] ([04, 2.5](04-bidding-budget.md)) |
| 15 to 59 | One campaign, one or two ad groups | 30 per ad group |
| 60 to 149 | One campaign, up to leads ÷ 30 ad groups (2 to 4) | [I] |
| 150 and above | One non-brand campaign; a brand campaign only if brand queries are material | [I] |

**Cleaning L6: 150 leads a month would allow 5 ad groups; we run 3 (recurring cleaning, cleaning service prices, maid service), about 50 leads each, because the daily budget multiple is under 5 and fewer units learn faster [I].** When the event becomes qualified lead (75 a month), the same arithmetic allows 75 ÷ 30 = 2.5, so merge to 2 ad groups at that switch.

Sources: F42, F75, F222

**L7. Budget and targets.**

| Item | Value and arithmetic | Why |
|---|---|---|
| Daily budget | $4,500 ÷ 30.4 = $148 | [M] ([04, 2.11](04-bidding-budget.md)) |
| Limits | $296 on one day; $4,499 a month | [M] ([04, 2.11](04-bidding-budget.md)) |
| Multiple | $148 ÷ $30 = 4.9× | The 10× bar fails; accepted knowingly (T0.4) |
| Floor | At or above $100 a day for Maximize conversions | [M] ([04, 2.2](04-bidding-budget.md)) |
| First target | From 30 days of history: if observed cost per lead is $34, first Target CPA $38 (12% above, our choice; pages give other figures for other settings: 20% above observed CPA for in-app events, within 15% of actual historical performance when adjusting a target) | [I] on [M] ([04, 2.5](04-bidding-budget.md)) |
| Change steps | At most about 15% a week, so $148 to $170 | [I] ([04, 2.11](04-bidding-budget.md)) |

Sources: F36, F60, F130, F200, F223–F227

**L8. Creative and landing page.** Every ad group should have at least one responsive search ad (one page says it is required only when text ads are selected), each with its own unique final URL, an ad will not serve in an ad group with no keywords, and headlines are limited to 30 characters with 3 to 15 used and 11 or more recommended (why: [12, 2.2](12-playbooks.md), [03, 2.2](03-campaign-structure.md), [M]). Add a call asset (2.5) and qualifying questions or checks at capture: reCAPTCHA, server-side validation (why: [12, 2.2](12-playbooks.md), [M]). **Cleaning L8: 12 headlines per ad group; the form asks postcode and cleaning frequency so the 50% that qualify can be told apart [I].** Module [06](06-creative.md) covers assets.

Sources: F228–F233

**L9. Audiences and exclusions.**

| Item | Choice | Why |
|---|---|---|
| Existing customers | Upload the customer list (at least 100 records; processing up to 48 hours) and use it as Observation or Exclusion; Exclusion is available to accounts with good policy and payment history | [M] ([05, 2.10](05-audiences.md)) |
| Search audiences for a new campaign | Observation, not Targeting | Google advises it for new Search campaigns to avoid restricting reach [M] ([05, 2.8](05-audiences.md)) |
| Negatives | Starter list from non-buyers (jobs, free, DIY, training, commercial) grown weekly from the search terms report | [M] mechanism, list and weekly pace [I] ([12, 2.2](12-playbooks.md), [2.8](12-playbooks.md)) |
| Location | A service area, not a tiny radius | Very small targets cause intermittent delivery [M] ([03, 2.1](03-campaign-structure.md)) |
| Schedule | Call assets only when phones are answered | [M] ([08, 2.7](08-leads.md)) |

Sources: F234–F245

**L10. Measurement checks before launch.**

| # | Check | Pass when | Why |
|---|---|---|---|
| 1 | Test lead through the form | One Lead conversion, correct category, Recording | [M] ([02, 2.18](02-signals.md)) |
| 2 | GCLID reaches the CRM | The CRM record shows the click ID or hashed email | [M] ([08, 2.5](08-leads.md)) |
| 3 | Dummy outcome upload | A Qualified lead upload row is accepted and shows in secondary conversions within the documented delay | Wait 4 hours after creating the action before the first upload [M] ([08, 2.5](08-leads.md)) |
| 4 | Enhanced conversions for leads diagnostics | No red items after 72 hours (pages say 48 and 72; use the longer; what counts as red is our check, [I]) | [M] ([12, 2.1](12-playbooks.md)) |
| 5 | Lead handling | Email or webhook alert to sales within minutes, a phone owner named | Speed matters because a lead is worth $72 only if contacted [I] |
| 6 | Call tracking | With call reporting on, test calls placed from a call asset or call-only ad on a Google forwarding number appear as Calls from ads (2.5); the pages give a minimum call length you set but no value (our reading of the silence, [I]), so the 3 calls of 90 seconds are our test design [I] | [M] ([08, 2.7](08-leads.md)) |

**Revisit this tree if...**
- cost per lead passes $72 for 3 conversion cycles, or the qualify rate drifts under 35% (the break-even moves: 0.35 × 0.2 × $720 = $50.40);
- qualified leads exceed 150 a month, so a second stage or a second campaign can be considered (L4, L6);
- the sales cycle exceeds 90 days (L3);
- the business becomes eligible for pay-per-lead (L5);
- the lead form asset test beats the website form by more than the noise at 30+ leads each (2.8);
- Google publishes a lead-specific Performance Max setup or a Search minimum for Target CPA.

Sources: F166, F168, F179, F246–F255

### 2.4 Tree A: App promotion

Tree A is for a business whose product is a mobile app. It is worked for Ines's subscription fitness app on iOS and Android: 7-day free trial; a mobile measurement partner (an App Attribution Partner, AAP) is installed; 35% of trials turn into paying users; first-year net revenue per paying user $60; value per trial = 0.35 × $60 = $21; target cost per trial $12; budget $15,000 a month; about 60% of installs on iOS; the app has about 20,000 installs (invented) [I]. Launch procedure: [12, 2.5](12-playbooks.md).

**A1. Is the app ready to be measured?**

| Condition | Choice | Why |
|---|---|---|
| App published, payment method linked, admin access | Required before creating the campaign | [M] ([09, 2.2](09-app.md)) |
| Measurement route | Firebase or a Google-approved AAP; advertisers on an AAP should use Google Analytics as a complement (module 12's reading, [I]) | [M] ([12, 2.5](12-playbooks.md)) |
| Value bidding wanted later | Target ROAS in App campaigns needs the Google Analytics for Firebase SDK | [M] ([09, 2.3](09-app.md), [2.5](09-app.md)); one advisor answer says an integrated partner may suffice [A], unconfirmed |
| iOS | ATT prompt before first_open; SKAdNetwork conversion value schema; on-device measurement | [M] ([09, 2.7](09-app.md)) |

**Fitness A1: keep the partner as the main measurement source and also install the Firebase SDK (version 6.32.2 or newer) so that value bidding stays possible [I].**

Sources: F256–F265

**A2. Which subtype?**

| Condition | Choice | Why |
|---|---|---|
| Want new users | App campaign for installs (ACi) | No strict requirements [M] ([09, 2.1](09-app.md)) |
| Want existing users back | Engagement (ACe): at least 50,000 installs, deep links, audience lists, tracking | [M] ([09, 2.1](09-app.md)) |
| App not yet released | Pre-registration (ACpre), Android only | [M] ([09, 2.1](09-app.md), [12, 2.5](12-playbooks.md)) |

**Fitness A2: ACi, one per operating system; ACe is out until 50,000 installs (20,000 now) [I].** The type cannot be changed after launch; a different goal is a new campaign (why: [09, 2.2](09-app.md), [M]).

Sources: F1, F266–F272

**A3. Which event, goal and bid strategy?**

| Condition | Choice | Why |
|---|---|---|
| The action is done by at least 10 different users a day | Usable for App campaign optimization | Below that it is not usable [M] ([09, 2.3](09-app.md)) |
| Event delay under 7 days | Prefer it for bidding | [M] ([04, 2.1](04-bidding-budget.md)) |
| More than one candidate action | Pick one | Selecting several for tCPA is not recommended [M] ([04, 2.3](04-bidding-budget.md)) |
| Target ROAS | At least 10 conversions every day or 300 in 30 days, and Firebase | [M] ([04, 2.4](04-bidding-budget.md), [09, 2.3](09-app.md)) |
| Unknown target CPA | Start from the CPA of other online campaigns for the app | [M] ([09, 2.3](09-app.md)) |

The pages disagree on tCPA in App campaigns: one lists it for installs and engagement campaigns, another says it is not currently supported (why: [04, section 5](04-bidding-budget.md)); we follow [09, 2.3](09-app.md), which lists it.

**Fitness A3: goal = in-app actions, event = trial start (41 a day), strategy = target cost per action [I].** Paid subscription (14.4 a day, delay at least 7 days) stays secondary; it is read as the outcome check (35% of trials). Trial start also fits better with iOS reporting limits: SKAdNetwork reports are aggregated, delayed and limited to 64 conversion values (why: [09, 2.7](09-app.md), [M]); that an early event fits the windows better than a day-7 event is our reasoning, because the windows are not stated [I].

Sources: F28, F47, F261, F273–F283

**A4. Measurement per operating system.**

| Item | Android | iOS | Why |
|---|---|---|---|
| Install attribution | AAP and Firebase | SKAdNetwork, on-device measurement, modeled conversions | [M] ([09, 2.7](09-app.md)) |
| On-device measurement | n/a | Implement both variants (first-party data and event data); inactive in the EEA, UK and Switzerland | [M] ([09, 2.7](09-app.md)) |
| Campaign count | Not limited on the pages (our reading of silence, [I]) | At most 8 install campaigns per iOS app without on-device event data (a recommendation, not a hard limit) | [M] ([09, 2.7](09-app.md)) |
| Web clicks | n/a | gbraid (iOS 14.5 and later clicks) and wbraid (iOS conversions) are used where the GCLID is not sent; auto-tagging on | [M] ([09, 2.7](09-app.md)) |

**Fitness A4: both partner and Firebase live; trial start mapped to its own SKAdNetwork conversion value; on-device measurement with event data implemented; at most 3 iOS install campaigns planned [I].**

Sources: F265, F284–F298

**A5. Split by operating system?** Separate campaigns carry the operating system in the name; picking the wrong operating system in an engagement campaign causes no error but ads may not serve (why: [09, 2.2](09-app.md) and [2.1](09-app.md), [M]). **Fitness A5: one campaign for iOS, one for Android [I]**, because reporting, SKAdNetwork limits and cost per trial differ by system and budget is easier to move between two than within one.

Sources: F299

**A6. How many campaigns, by volume?** Using the 10-a-day bar and 100 conversions before changing bids ([09, 2.3](09-app.md), [M]); tiers are [I].

| Trials per day (all campaigns) | Structure | Why |
|---|---|---|
| Under 10 | One campaign; consider an earlier event such as registration, or the install goal (daily budget at least 50 × target CPI) | Below 10 a day the in-app action is not usable for App campaign optimization [M] ([09, 2.3](09-app.md)) |
| 10 to 40 | One campaign per operating system | Each OS needs its own 10 [I] |
| Above 40 | Add one test campaign per OS (for Video Testing or a second event) | Video Testing works only for App campaigns for installs (ACi) [M] ([12, 2.9](12-playbooks.md)); the 40 threshold, one test campaign per OS and the need for volume are our rule, the pages give no figure [I] |

**Fitness A6: 41 trials a day sits at the edge of the 10 to 40 tier; two campaigns at launch, and a test campaign per OS only once volume holds above 40 (week 9 at the earliest) [I].** At 60/40: iOS 25 a day, Android 16, each above 10. Concurrent campaigns in the same location compete with each other, so a test campaign must not target the same people and place as a campaign under test (why: [09, 2.1](09-app.md), [M]).

Sources: F56, F273, F300–F304

**A7. Budget and targets.**

| Item | Value and arithmetic | Why |
|---|---|---|
| Daily budget total | $15,000 ÷ 30.4 = $493 | [M] ([04, 2.11](04-bidding-budget.md)) |
| Split | iOS 60% = $296, Android 40% = $197 | Start by install share [I] |
| Multiples | $296 ÷ $12 = 24.7×; $197 ÷ $12 = 16.4× | Above 10× the target CPA for in-app actions (one page says 10 to 15×) [M] ([09, 2.3](09-app.md)) |
| Day-one target | $14 (17% above $12), from $13.50 average on other paid sources (invented) | A relaxed first target [I] ([09, 2.3](09-app.md)) |
| Lowering the target | After at least 100 conversions; steps up to 20% of the target (our reading, [I]); wait 1 to 2 conversion cycles or 14 days | [M] ([09, 2.3](09-app.md)) |
| Budget steps | About 15% a week [I] | [M] pages differ: 20% is the page's bid-change limit; the geo experiments page says a budget change over 20% needs a new learning period (stated for geo experiment campaigns), while the Smart Bidding learning page says budget changes never trigger the Learning status; others say 5 to 10% and no more than 15% a week ([04, 2.11](04-bidding-budget.md), [2.6](04-bidding-budget.md)); the scoping of the 20% rule is in [01, 2.5](01-system-model.md) and [12, 2.7](12-playbooks.md) |

**Fitness A7: tCPA $14 in both campaigns, budgets $296 and $197, first review at day 14 and at least 100 conversions [I].** At $12 the value is $21 and the return per trial is $21 ÷ $12 = 1.75 (175%); at $14 it is 1.50 (150%) [I].

Sources: F36, F54, F77, F135, F305

**A8. Creative.** An ad group needs at least 2 headline ideas and 1 description idea; Google recommends up to 5 of each, and as many unique assets as you can (why: [09, 2.2](09-app.md), [M]). Video Testing works only for ACi and the campaign cannot already be in another experiment (why: [12, 2.9](12-playbooks.md), [M]). **Fitness A8: 5 headlines, 5 descriptions, 6 images, 3 videos per campaign, none with logos or buttons laid over images [I]**, per [09, 2.2](09-app.md) ([M], layout advice). Module [06](06-creative.md) covers assets.

Sources: F302, F306–F309

**A9. Audiences and exclusions.**

| Item | Choice | Why |
|---|---|---|
| Existing subscribers in install campaigns | Exclude using an AAP or Firebase segment or a Customer Match list | Supported exclusion lists for ACi; campaign level only, never account level [M] ([09, 2.1](09-app.md), [12, 2.5](12-playbooks.md)) |
| Languages and locations | Only languages your ads are written in; avoid over-restricting | Google does not translate ads [M] ([09, 2.2](09-app.md)) |
| Ad scheduling | Not available | [M] ([09, 2.1](09-app.md)) |
| Geographic changes while learning | Avoid major geographic changes before 100 conversions | [M] ([09, 2.2](09-app.md)) |

Sources: F310–F317

**A10. Measurement checks before launch.**

| # | Check | Pass when | Why |
|---|---|---|---|
| 1 | Test install and trial on Android and iOS devices | first_open and trial start appear in the partner and in Google Ads | first_open: [M] ([09, 2.4](09-app.md)); trial start is our own check [I] |
| 2 | Event counting | Trial start counts once per user; paid subscription is secondary | [I] on [M] ([09, 2.2](09-app.md)) |
| 3 | Primary set | Only trial start primary in the campaign's goals | [I] on [M] ([02, 2.1](02-signals.md)) |
| 4 | iOS schema | Conversion value schema saved; the ATT prompt is shown before first_open | [M] ([09, 2.7](09-app.md)) |
| 5 | Deep link (if used) | Validated in the Deep link validator | [M] ([12, 2.5](12-playbooks.md)) |
| 6 | Learning expectation | No change before 100 conversions; allow 1 to 2 conversion cycles or 14 days before evaluating | [M] ([09, 2.3](09-app.md), [12, 2.7](12-playbooks.md)) |

**Revisit this tree if...**
- trials a day fall under 10 in either campaign (A3, A6);
- the 7-day delay is cut, or paid events pass 30 a day with a shorter delay (move toward value: A3);
- the app passes 50,000 installs (engagement campaigns: A2);
- iOS campaigns exceed 8 or on-device event data is not available (A4);
- the partner stops supporting Google Ads postbacks or Google changes SKAdNetwork support (09, 2.7);
- cost per trial passes $21 for 3 conversion cycles.

Sources: F31, F263, F305, F318–F324

### 2.5 Calls and messages as the conversion

A short tree, used inside Tree S or Tree L. It answers: when should a call or a message be the conversion, and what can Google optimise on it?

**C1. Is the phone (or a message) a main route to the sale?**

| Business | Answer | Choice | Why |
|---|---|---|---|
| Cleaning company | Yes: contracts are sold by phone after the lead | Calls are a lead route and run through this tree | Many leads never fill in a form [M] ([08, 2.7](08-leads.md)) |
| Shop | Rarely | Do not make calls primary. If you show a number, track calls from ads as secondary so they appear in All conversions without steering bidding | Primary actions steer bidding; more than one primary stage is discouraged [M] ([02, 2.1](02-signals.md)) |
| App | No | Skip | Not an app route [I] |

Sources: F31, F207, F321

**C2. Which route counts the call?**

| Route | What it counts | Needs | What it cannot do |
|---|---|---|---|
| Calls from ads | Calls placed from the call button of a call ad or call asset | A call asset or call-only ad on a Google forwarding number; call reporting on at account level | Not available on Display call assets; manual dialing on a desktop or tablet counts only in All conversions and cannot be used for bidding [M] ([08, 2.7](08-leads.md), [2.8](08-leads.md)) |
| Calls to a number on your site | A visitor who clicked your Search ad, landed, then called the number shown | Google tag plus a phone snippet; exact number match with the page; counted for up to 60 days after the click | Only Search ad clicks; other sources need your own tracking [M] ([08, 2.7](08-leads.md)) |
| Clicks on a number on a mobile site | The tap, not the call | Tag and an on-click snippet | It cannot tell whether anyone answered [M] ([08, 2.7](08-leads.md)) |
| Imported call conversions | Outcomes of calls your own system tracked | Caller number and start time; calls match only if forwarding numbers were on and the call came from click-to-call or call-only ads | Manually dialed calls to the number in the ad are not counted [M] ([08, 2.7](08-leads.md)) |

Phone systems that play a menu or recording before the call is answered ("early media") are incompatible with call tracking and can cause missed calls to be reported (why: [08, 2.7](08-leads.md), [M]).

Sources: F254, F325–F341

**C3. What makes a call count?**

| Condition | Choice | Why |
|---|---|---|
| Recording is allowed and on | Google's AI qualifies the call; only qualified calls count | Available when both numbers are in the United States or Canada; off by default for healthcare and financial services; callers hear a notice; you must notify and obtain consent from participants [M] ([08, 2.8](08-leads.md)) |
| Recording is off or unavailable | The call counts if it lasts at least the minimum duration you set | Conversions fall back to call duration [M] ([08, 2.8](08-leads.md)) |
| Choosing the minimum length | Your own judgement; no page says what length is best | [M] silence ([08, section 5](08-leads.md)); choice [I] |

Sources: F342–F350

**C4. How is the call action set up for bidding?** Set Calls from ads as the primary conversion action for the campaign so call conversions are tracked (why: [08, 2.7](08-leads.md), [M]); after call reporting is on, new calls count under the default "Calls from ads" action and appear in the Conversions column automatically (why: [08, 2.8](08-leads.md), [M]). If several actions track the same calls, include only one in Conversions (why: [08, 2.1](08-leads.md), [M]). Turning call reporting off stops the tracking and can affect Smart Bidding (why: [08, 2.8](08-leads.md), [M]). A call lead is one stage with the form lead, so the two can both be primary at the "lead" stage without mixing funnel stages [I] (the platform warns against mixing stages, not against two routes to the same stage, our reading [I], [08, 2.1](08-leads.md)).

Sources: F207, F253, F351–F354

**C5. What can you not optimise, and what do you do about it?**

| You cannot | Because | Do instead |
|---|---|---|
| See that a call became a sale | Google sees the call, not your contract [I] | Record the caller number and start time in the CRM and upload them as an imported call conversion so Google matches them to the calls it tracked [M] ([08, 2.7](08-leads.md)); uploading the outcome (qualified or signed) is our design, the cited lines do not say it [I] |
| Judge quality outside recording markets | The AI qualification is limited to US or Canada calls | Use a minimum duration and the CRM outcome [M] ([08, 2.8](08-leads.md)) |
| Count on pay-per-lead for form leads | The pages name phone calls and messages as paid leads (such as) and list submitted lead forms only as a biddable conversion action, so a paid form lead is not confirmed (our reading, [I]) | Keep forms in Search (our advice, [I]) [M] ([03, 2.5](03-campaign-structure.md)) |
| Bid on messages as sales | Messages are a communication lead; the sale is later | Treat a message as a lead and upload the outcome [I] on [M] ([08, 2.2](08-leads.md): message leads are a biddable communication conversion) |

**Cleaning C-decisions: use Calls from ads on a call asset (scheduled to the hours phones are answered) and the website-number route; set the minimum call duration to 60 seconds, because a booking enquiry takes longer than a misdial or a wrong number [I] (no platform guidance exists, section 5 of module 08); record the caller number and start time in the CRM so call outcomes can be uploaded; use AI qualification if both numbers are in the United States or Canada, otherwise duration alone (why: [08, 2.8](08-leads.md), [M]).** Weeks 1 to 8: form leads and calls are both "Lead" stage actions and both primary; at the switch to qualified lead, call outcomes join the same Qualified lead action by upload.

**Revisit this tree if...**
- more than 40% of leads arrive by phone and many calls are under 60 seconds (test 45 and 90 seconds against the CRM outcome in a 4-week comparison, [12, 2.9](12-playbooks.md));
- call recording becomes available or unavailable for the business's country or category;
- the call asset stops matching the number on the page (calls go unreported);
- shop phone orders pass 10% of orders, then reconsider C1 for the shop.

Sources: F220, F244, F338, F340, F348, F355–F360

### 2.6 One account, several objectives

The three businesses are separate, but the situation is common: one owner or agency runs Sales, Leads and App campaigns side by side, in one account or several. This sub-section gives the rules for that. For single-objective accounts only the naming convention and the change log apply.

#### One account or several?

| Condition | Choice | Why |
|---|---|---|
| Different legal entities, currencies or billing | Separate accounts under a manager account | Currency and time zone are account properties; a campaign can be pasted only into an account with the same currency [M] ([00, 2.1](00-foundations.md), [03, 2.14](03-campaign-structure.md)) |
| Same brand, same currency, different objectives | One account is possible, with campaign-specific goals | Smart Bidding learns across all conversion actions reported in the Conversions column, even across goals, so the primary set is account-wide knowledge [M] ([02, 2.1](02-signals.md)) |
| Conversion tracking spans the manager and its children | Keep it at one level | Mixed manager-level and child-level tracking is not supported [M] ([02, 2.1](02-signals.md), [12, 2.1](12-playbooks.md)) |
| A shop platform's own connector | It links one Google Ads account only (Shopify's Google & YouTube app connects only one account of each product type) and cannot tag across a manager account (our reading, [I]) | [M] ([02, 2.16](02-signals.md)) |

**Decision for the three businesses as one owner's portfolio: three accounts under one manager account [I].** The reasons are in the rows above (different margins, different currencies of value, and the shared-learning effect). The rest of this sub-section applies when objectives share an account.

Sources: F30, F361–F367

#### Goals: account-level or campaign-level

New campaigns select all account-default goals automatically; a campaign-specific goal overrides it (why: [08, 2.1](08-leads.md), [M]). Google recommends optimising all campaigns toward the same set of goals so learning carries across them, and, when several standard goals track stages of one funnel, setting only one of them as an account default (why: [08, 2.1](08-leads.md), [M]). Both statements fit one objective. With several objectives they cannot both hold, so we choose [I]:

| Rule | Why |
|---|---|
| The account default holds only the main business outcome (for a mixed account, the objective with the most spend is our choice [I]; the pages give no rule) | One funnel stage per default [M] ([08, 2.1](08-leads.md)) |
| Every campaign of another objective uses campaign-specific goals | Otherwise it optimises toward the default [M] ([02, 2.1](02-signals.md)) |
| App campaigns set conversion actions at campaign level anyway; account-default goals do not apply to them | [M] ([09, 2.1](09-app.md)) |
| Check the Conversions column against All conversions after any goal edit | A goal not applied to a campaign shows only in All conversions [M] ([09, 2.1](09-app.md), [10, 2.4](10-measurement.md)) |
| Do not change the goal of a live campaign; start a new campaign | The biggest reset of learning [M] ([04, 2.5](04-bidding-budget.md)) |

Sources: F115, F364, F368–F375

#### Overlap and priority: who serves when two campaigns could

| Overlap | What decides | Our rule | Why |
|---|---|---|---|
| Search exact keyword identical to the query vs Performance Max | The exact-match Search keyword is prioritised over Performance Max | Put queries you want served as Search in exact keywords, not in Performance Max themes | [M] ([03, 2.2](03-campaign-structure.md)) |
| Search broad or phrase keyword vs Performance Max search theme | If identical, Ad Rank; if neither is identical, AI prioritisation then Ad Rank | Do not rely on keywords to hold queries; use brand controls for brand | [M] ([03, 2.4](03-campaign-structure.md)) |
| Performance Max vs Standard Shopping on the same products | Ad Rank (our reading, [I]); Google advises avoiding overlap; campaign priority (Low, Medium, High) acts only between Shopping campaigns | One of the two per product set, split by product (inventory filter) if both are needed [I]; the pages give no such rule | [M] ([03, 2.3](03-campaign-structure.md), [2.4](03-campaign-structure.md), [2.6](03-campaign-structure.md)); the pages differ on tone, the Shopping page treats shared products as allowed |
| Two Performance Max campaigns on the same products | Highest Ad Rank serves | Do not run them on the same products | [M] ([03, 2.3](03-campaign-structure.md)) |
| Brand searches | Brand exclusions on the campaign that should not serve them; brand inclusions in the Search campaign that should | Exclusions take priority when both exist | [M] ([05, 2.7](05-audiences.md)) |
| Two App campaigns for one app in one location | They can compete | Raise the bid and budget of the one that meets the immediate goal; do not run a second campaign in the same location as one under test | [M] ([09, 2.1](09-app.md)) |

About Standard Shopping priority: the module says the priority rules are described on one page (the highest-priority campaign places the bid) while another section notes that the help pages found do not describe in detail how priority orders campaigns containing the same product (our reading of silence, [I]) (why: [03, 2.4](03-campaign-structure.md) and [2.6](03-campaign-structure.md), [M], the pages differ). We therefore avoid relying on priority and prefer product separation [I].

Negative keywords need one more rule. Account-level negatives block those queries in all other campaigns (why: [07, 2.10](07-catalog-commerce.md), [M]). In a mixed account, a word added to protect the shop (for example "cleaning" in "carpet cleaning") would silently block the lead campaign. **Rule: negatives are campaign-level or list-level per objective; account-level negatives only for words no campaign in the account ever wants [I].**

Sources: F121, F124, F303, F376–F385

#### Shared budgets and portfolio bid strategies

| Item | Where allowed | Where not | Why |
|---|---|---|---|
| Shared budget | Search, Shopping, Display, Video | App, Performance Max, Demand Gen, Hotel (Commission), Smart Shopping; not with campaign total budgets | [M] ([04, 2.7](04-bidding-budget.md), [2.11](04-bidding-budget.md)) |
| Portfolio bid strategy | Search, Display and Shopping campaigns, cross-account if owned by the manager | Performance Max; Target ROAS for App installs, Shopping, Demand Gen; Promotion Mode | [M] ([04, 2.7](04-bidding-budget.md)) |
| A standard strategy on a campaign inside a shared budget | Flagged as "misconfigured" | Put all sharing campaigns in one portfolio strategy, or remove the shared budget | [M] ([04, 2.7](04-bidding-budget.md)) |
| Experiments | Not available for campaigns on a shared budget until it is removed; such campaigns also lack the Value-Based Bidding and Performance Max Ad Strength levers | | [M] ([04, 2.7](04-bidding-budget.md), [12, 2.9](12-playbooks.md)) |

Google recommends portfolio strategies with shared budgets mainly for a collection of Search campaigns, and reports about 13% more conversions on average for Search advertisers using both (Google internal data, global, January 2024 to March 2025); this is an average, not a promise (why: [03, 2.2](03-campaign-structure.md), [04, 2.7](04-bidding-budget.md), [M]). No page says how a shared budget divides spend among its campaigns day by day (why: [04, section 5](04-bidding-budget.md), our reading of silence, [I]).

**Rules [I]:** (1) never share a budget or a portfolio strategy across objectives: a pool that moves money to the cheapest conversions would feed the objective with the cheapest event, not the most valuable; (2) share only among Search campaigns with the same event and a similar target; (3) a campaign in a test cell never shares. **In our three projects none shares a budget:** the shop has one Performance Max campaign, the cleaning company has one Search campaign, and App campaigns cannot use shared budgets.

Sources: F218, F386–F400

#### Audiences shared across objectives

- Customer Match lists are uploaded and reused (our reading, [I]); a list needs at least 100 records and, to serve, 100 active users (for lists uploaded or refreshed on or after 1 February 2024); expect a 29% to 62% match rate; Customer Match needs a good policy and payment history (why: [05, 2.10](05-audiences.md), [M]). Accounts flagged for sensitive content may be restricted from Customer Match (why: [05, 2.10](05-audiences.md), [M]).
- Use each list for one clear purpose and label it in the name: a purchasers list is a signal for Sales, an exclusion for App install and Lead campaigns.
- Firebase audiences work in Google Ads only if the accounts are linked, and unlinking stops ad groups that target them (why: [12, 2.5](12-playbooks.md), [M]).
- Lifecycle goals and their lists must be configured in the manager account when cross-account conversion tracking is used; the stricter size is 1,000 active members for new-customer bidding (why: [03, 2.12](03-campaign-structure.md), [M]).
- Lead form audiences keep people 30 days by default (maximum 540); set the duration near the sales cycle (why: [08, 2.2](08-leads.md), [M]).

Sources: F153, F237, F401–F409

#### Budget split by marginal return

Performance Max optimises for the next dollar, not the average (why: [07, 2.10](07-catalog-commerce.md), [M]); we assume the other automated types do the same [I], so the split of a fixed total should follow the next dollar too [I]. Procedure:

1. For each objective, compute the value of one event and its break-even cost (Shop $36 per purchase; Cleaning $72 per lead; App $21 per trial, all [I]).
2. Measure the marginal cost: the extra spend divided by the extra events when the budget was last raised by one step [I]; Google's budget panel offers up to 3 budget levels with forecasts, and Performance Planner needs at least a week of live data and changes nothing until applied ([04, 2.11](04-bidding-budget.md), [M]).
3. Marginal surplus per dollar = (extra events × value − extra spend) ÷ extra spend.
4. Move money from the lowest surplus to the highest in steps of 5 to 10% and never above 15% with at least a week between steps (why: [04, 2.11](04-bidding-budget.md), [M] pages differ, safe reading [I]), then rerun the volume test (T0.3) on the objective you took money from.

Worked example, all numbers [I]. The owner raised each budget one step:

| Objective | Extra spend | Extra events | Marginal cost | Value of the extra events | Surplus per dollar |
|---|---|---|---|---|---|
| Shop | $300 | +7 purchases | $300 ÷ 7 = $42.86 (break-even $36) | 7 × $36 = $252 | ($252 − $300) ÷ $300 = −0.16 |
| Cleaning | $300 | +6 leads | $300 ÷ 6 = $50.00 (break-even $72) | 6 × $72 = $432 | ($432 − $300) ÷ $300 = +0.44 |
| App | $500 | +30 trials | $500 ÷ 30 = $16.67 (break-even $21) | 30 × $21 = $630 | ($630 − $500) ÷ $500 = +0.26 |

Order of attractiveness: Cleaning (+0.44), App (+0.26), Shop (−0.16). A cut to the shop of 5% is $296 × 0.95 = $281 a day (a $15 saving), which keeps the shop at $281 ÷ $30 = 9.4 times the target, close to the 10× bar; a cut of 15% to $252 would give 8.4× and fail it. So the first move is $15 a day from Shop to Cleaning ($148 to $163, +10%); the total stays at $296 + $148 + $493 = $937 a day. A bigger move needs a fresh volume test first.

Sources: F77, F410–F415

#### Account limits to design around

| Limit | Figure and scope | Tag, link |
|---|---|---|
| Daily and monthly spending | Daily limit 2 × average daily budget; monthly limit 30.4 × (most campaigns); pay-per-lead and pay-for-conversions campaigns have no daily limit | [M] [04, 2.11](04-bidding-budget.md), [03, 2.5](03-campaign-structure.md) |
| Lead form asset | One at account level | [M] [12, 2.2](12-playbooks.md) |
| Negative keywords | Up to 10,000 per campaign | [M] [12, 2.2](12-playbooks.md), [03, 2.3](03-campaign-structure.md) |
| Performance Max images and listing groups | 20 images per campaign; up to 1,000 listing groups per asset group | [M] [12, 2.3](12-playbooks.md), [03, 2.4](03-campaign-structure.md) |
| iOS install campaigns | 8 or fewer per iOS app without on-device event data | [M] [09, 2.7](09-app.md) |
| Merchant Center | The linked account cannot be changed after a Performance Max campaign is created; one Google Account signs up one Merchant Center account | [M] [12, 2.3](12-playbooks.md), [07, 2.1](07-catalog-commerce.md) |
| Shopping campaign budget type | Cannot be changed after creation | [M] [03, 2.6](03-campaign-structure.md) |
| Campaign copies | History and bid learning do not transfer; paste only into the same currency | [M] [03, 2.14](03-campaign-structure.md) |
| Campaigns or ad groups per account | No figure on any page (our reading of silence, [I]) | [03, 2.14](03-campaign-structure.md); our tiers in S6, L6, A6 are [I] |

Sources: F99, F129, F156, F175, F292, F361, F416–F423

#### Naming convention and change log

Names do the work of a filter later, so they are fixed before the first campaign [I]. The platform advises including the operating system in an App campaign name (why: [09, 2.2](09-app.md), [M]); the rest is our convention.

```
<OBJ>_<TYPE>_<MARKET>_<EVENT>_<BID>_<YYMM-start>[_<test-id>]
OBJ    S = sales, L = leads, A = app
TYPE   PMAX, SRCH, SHOP, DGEN, ACI, ACE
EVENT  PURCH, LEAD, QLEAD, TRIAL, INSTALL
BID    MAXC, MAXCV, TCPA<value>, TROAS<value>
examples:
S_PMAX_US_PURCH_TROAS250_2612
L_SRCH_US_LEAD_MAXC_2612
A_ACI_IOS_TRIAL_TCPA14_2612
```

Rules [I]: (1) the event and bid are in the name, so a change of strategy is a rename and a log entry, never a silent edit; (2) never reuse a name for a different campaign; (3) test campaigns carry a test id that matches the decision record.

Change log: every change to bids, budgets, goals, targeting, assets, feeds or conversion actions gets a line before it is saved, with date, who, campaign (by name), what, why, the number expected, the date the result will be read, and the rule that allowed it (for example "2.2 S7: budget step of at most 15%"). The platform keeps its own change history and lets you undo an applied recommendation within 30 days (why: [11, 2.8](11-diagnostics.md), [M]); our log adds the reason and the check date, which the platform does not (our reading, [I]). Separating your changes from outside effects is the stated purpose of the weekly review's last step (why: [12, 2.8](12-playbooks.md), [I]). A copy-ready template is in 2.8 (part 2 of this module).

**Revisit this tree if...**
- two objectives start to share an audience or a landing page, so one conversion can be credited to two campaigns;
- a marginal surplus changes sign in a later step (re-rank the split);
- Google publishes how a shared budget allocates spend, or a campaign count per account;
- a goal or default-goal rule changes in Google Ads settings (08, 2.1);
- an account is merged under a new manager account (the tracking level rule).

Sources: F299, F424

### 2.7 The project in phases

A project is a sequence of eleven phases, numbered 0 to 10. Each phase says when it may start, what to do (every step with its reason, the evidence tag of that reason and the sub-section that explains it), when it is finished, and the mistake that usually happens in it. The numbers in brackets such as "incident 12" point to the playbooks in [2.9](#29-incident-playbooks); "rule 7" points to [2.11](#211-rules-that-keep-a-project-smooth). Most avoidable losses in the three simulated projects of [2.10](#210-three-simulated-six-month-projects) came from starting a phase before the one before it was finished. [I]

Weeks are counted from the day the first ad is allowed to serve, so "week 1" begins in phase 4. A step that rests only on a practitioner or creator is marked [P] or [S] in its first words and is an option, not a rule.

| Phase | Name | Typical length | The gate before the next phase |
|---|---|---|---|
| 0 | Economics and targets | 1–2 days | Break-even, target and budget limits written down with arithmetic |
| 1 | Tracking and data | 2–7 days | Acceptance tests passed |
| 2 | Account health and policy pre-check | 1–5 days | Account can be charged; no policy blocker |
| 3 | Build | 1–3 days | Campaigns built from the trees, ads reviewed and eligible |
| 4 | Launch and learning | Weeks 1–2 | Day-14 verdict |
| 5 | Stabilise | Weeks 3–4 | A stable weekly level and a known reconciliation gap |
| 6 | Creative engine | From week 3, then every 3–4 weeks | A repeating batch of new assets |
| 7 | Scale | Months 2–3 | Marginal cost under break-even at the new level |
| 8 | Validate incrementality | When eligible | A measured lift, or a written reason for not measuring |
| 9 | Peak season | Start 6–8 weeks before the peak | Readiness repeated; set-up frozen |
| 10 | Steady state | Ongoing | Quarterly review done |

#### Phase 0: Economics and targets

**Enter when.** The business has decided to advertise and someone can state its margins.

1. Compute the value of one result and what it may cost at most. Shop: 80 × 0.45 = USD 36.00 gross profit per order, so break-even cost per purchase is USD 36.00 and break-even return on ad spend (ROAS, value ÷ cost) is 80 ÷ 36 = 2.22 (222%). Cleaning company: 0.5 × 0.2 × 720 = USD 72 per lead. Fitness app: 0.35 × 60 = USD 21 per trial. Why: the platform gives no definition of a good cost per result, so the only verdict is the business's own arithmetic. [I] (why: [00-foundations, section 5](00-foundations.md#5-what-is-not-known))
2. Set the target below break-even by the profit you want per result. Shop: USD 30 per purchase, target ROAS 80 ÷ 30 = 2.67 (267%), against a break-even ROAS of 2.22. Cleaning company: USD 30 per lead, leaving 72 − 30 = USD 42 to pay for follow-up and for error in the assumed rates. Fitness app: USD 12 per trial, leaving 21 − 12 = USD 9. The first targets set in the campaigns are one step easier than these (shop: Target ROAS 250% from week 5, Tree S4; app: Target CPA USD 14 from day one, Tree A7) [I]. Why: Smart Bidding works to a target that is an average, so a conversion costs about the target on average [M]; the target must therefore sit where the business is content, not where it merely survives [I]. (why: [04-bidding-budget, 2.3 and 2.4](04-bidding-budget.md))
3. Run the volume test of 2.1 with the platform's own multiples. Shop: the daily budget of USD 296 (9,000 ÷ 30.4) is 296 ÷ 30 = 9.9 times the USD 30 target against the general Smart Bidding figure of 10 times, which Tree 0 treats as met; against the value-bidding figure (more than 20 × average value ÷ target ROAS = 20 × 80 ÷ 2.667 = USD 600) it reaches half, so the shop runs one value-bid campaign, not two. Cleaning company: USD 148 a day (4,500 ÷ 30.4) is 4.9 times the target and reaches half of 10 × 30 = USD 300; at 5 times the target the platform's table gives about 3 weeks to optimise (it gives 7 to 8 days above 15 times and 2 weeks at 10 to 15 times), which Tree 0 accepts knowingly (decision L0a). Fitness app: USD 493 a day (15,000 ÷ 30.4) is 41.1 times the USD 12 target and buys about 493 ÷ 12 = 41 trials a day, far above the 10 users a day the pages ask of an optimised in-app action. [M] [I] (why: [04-bidding-budget, 2.3, 2.4 and 2.11](04-bidding-budget.md); [09-app, 2.3](09-app.md))
4. Write down what the budget can really cost in a month. For most campaigns a day can reach 2 times the average daily budget (campaigns billed on pay for conversions can exceed it), and the monthly limit is the average daily budget × 30.4. [M] Tree 0 sets each daily figure to the monthly plan ÷ 30.4, so the limit lands on the plan: shop 9,000 ÷ 30.4 = USD 296 a day and 296 × 30.4 = USD 8,998 against the USD 9,000 plan; cleaning company 4,500 ÷ 30.4 = USD 148 and 148 × 30.4 = USD 4,499; app 15,000 ÷ 30.4 = USD 493 and 493 × 30.4 = USD 14,987. Why: the figure in the budget box is not a ceiling for any single day, and the monthly limit is that figure × 30.4, so a business with a fixed monthly ceiling sets the daily figure to monthly ÷ 30.4. [M] (why: [04-bidding-budget, 2.11](04-bidding-budget.md))
5. Write down the number you will judge by and the record that will check it: the Conversions column (primary actions only), the attribution model and conversion window, and the outside record (store orders; CRM and phone log; subscription back end and the measurement partner). Why: Google Ads dates a conversion to the ad interaction (one page says the click date, another the ad impression date), other tools to the day it happened, and a conversion counts only inside its window, so different tools disagree even when nothing is broken. [M] (why: [10-measurement, 2.2 and 2.5](10-measurement.md))
6. Write down the price of learning. A new campaign needs about 50 or more conversions to get through its initial learning period, and Google advises leaving it unchanged for at least 2 weeks. [M] The first weeks usually cost more per result [I] (our reading; the pages give no figure). The shop's plan loses 46 × 36 − 2,072 = USD 416 in week 1 (see [2.10](#210-three-simulated-six-month-projects)). Why: a plan that cannot survive its first week is abandoned for the wrong reason. [I] (why: [12-playbooks, 2.7](12-playbooks.md))

**Exit when.** Every number on the one-page sheet has its arithmetic beside it.
**The usual mistake.** Skipping step 3 because "the platform will work it out". The cleaning company fails the multiple by half; that is a decision for Tree 0, not a reason to hide it. The conversion rates behind the USD 72 (50% and 20%) are assumed; plan to replace them with measured ones by week 8 (incident 23).

Sources: F43, F48, F62, F64–F66, F73, F273, F425–F434

#### Phase 1: Tracking and data

**Enter when.** Phase 0 is signed off. No ad is allowed to serve before this phase exits.

1. Turn on conversion tracking at one level (account or manager) and create the actions the trees call for. Mark only the action you will bid on as primary; everything else is secondary (a secondary action steers bidding only if you place it in a custom goal). Why: only primary actions in the campaign's goal drive bidding, and mixed-level tracking is not supported. [M] (why: [12-playbooks, 2.1](12-playbooks.md); [10-measurement, 2.4](10-measurement.md))
2. Install the Google tag (or Google Tag Manager), then open the tag coverage summary and Tag Diagnostics. The coverage summary can take up to 24 hours to update; clear anything rated urgent. [M] (why: [12-playbooks, 2.1](12-playbooks.md); [02-signals, 2.18](02-signals.md))
3. Turn on auto-tagging so every click carries the GCLID, and set up enhanced conversions (for web on the shop's checkout; for leads on the cleaning company's form). Diagnostics appear after about 48 to 72 hours, so plan the longer. [M] [I] (why: [12-playbooks, 2.1](12-playbooks.md); [02-signals, 2.7 and 2.8](02-signals.md))
4. Send a value and currency with every purchase, and a unique transaction ID that is not a placeholder. An ID starting with GG_ means the page is sending none. [M] (why: [02-signals, 2.6](02-signals.md))
5. Cleaning company only: the website form carries a hidden GCLID field and the GCLID is stored with each lead in the CRM; Tree L (2.3) chooses enhanced conversions for leads as the upload route (the other route is a GCLID import; one per action, not both). Since 15 June 2026, offline conversion import and enhanced conversions for leads uploads run through the Data Manager API, not the Google Ads API. [M] (why: [08-leads, 2.5](08-leads.md); [12-playbooks, 2.6](12-playbooks.md))
6. App only: connect an app attribution partner (and the Firebase SDK, as Tree A chooses) or track in-app conversions; set the iOS conversion value schema and on-device measurement, which recovers conversions lost after Apple's tracking prompt; show the tracking prompt before first open. [M] (why: [09-app, 2.4](09-app.md); [09-app, 2.7](09-app.md))
7. Run the acceptance tests below, wait the stated time, and write the result down.

| Test | Pass when | Wait |
|---|---|---|
| Shop: place a test order of known value | The order appears once in Conversions with the right value and currency, and the transaction ID is not GG_ | Up to 24 to 48 hours [M] ([10, 2.4](10-measurement.md)) |
| Shop: refresh the thank-you page | Still one conversion | Same |
| Shop: open Merchant Center Products and Issues | No account-level issue; no required attribute missing | Crawl: a few hours to a few days [M] ([07, 2.6](07-catalog-commerce.md)) |
| Cleaning: submit a test form and make a test call from an ad | Both appear; the GCLID is in the CRM record; call recording or the minimum duration is set | 24 hours |
| Cleaning: upload one test row | The row is accepted in the Results file (no time-zone error) | Not before 4 hours after creating the action [M] ([08, 2.5](08-leads.md)) |
| App: install and start a trial on a test Android and a test iOS device | The in-app event shows in the conversion action with the exact event name; the iOS schema is active | Up to 48 hours |
| All: Tag Diagnostics and conversion action status | Active or Recording; nothing urgent | Up to 48 hours after any fix [M] ([02, 2.18](02-signals.md)) |

**Exit when.** Every row passes and one full day of real orders, leads or installs matches the outside record within the gap you accept (write the gap down; the platform sets none [I]).
**The usual mistake.** Treating "the tag is installed" as "the tests passed". Most losses in the simulated projects began as a release that changed a page or an event name after this phase (incidents 1, 2 and 21; rule 3).

Sources: F159, F162, F165, F168–F170, F187, F191, F246, F250, F263, F322, F366, F435–F454

#### Phase 2: Account health and policy pre-check

**Enter when.** Phase 1 has passed.

1. Add a primary and a backup payment method and open the Billing summary. A bank-account payment can take up to 5 business days to verify, a card up to 24 hours. [M] Why: a declined payment can stop ads, and a backup method is charged only when the primary is declined. [M] (why: [25-admin-billing, 2.4](25-admin-billing.md); [11-diagnostics, 2.8](11-diagnostics.md))
2. Complete any advertiser-verification task shown on the Account page (status can take 5 to 7 business days to update). [M] (why: [13-policy-privacy, 2.3](13-policy-privacy.md))
3. Shop: clear every account-level issue in Merchant Center, because account-level issues must be resolved before a Shopping campaign can serve at all (the pages state this for Shopping; applying it to Performance Max on the same feed is our reading [I]), and link the intended Merchant Center account before the campaign is created (the link cannot be changed afterwards). [M] (why: [07-catalog-commerce, 2.7](07-catalog-commerce.md); [12-playbooks, 2.3](12-playbooks.md))
4. Read the ad and landing-page rules that touch your copy: the claims in the copy, image overlays such as "Install", and for the app the health and personalised-advertising rules. Check that robots.txt lets Google's AdsBot crawl every landing page. [M] (why: [13-policy-privacy, 2.2 and 2.4](13-policy-privacy.md))
5. Check users, two-step verification and who can see notifications. Why: a suspension has documented triggers (for example under-18 users, sanctions and related suspended accounts), a suspected compromise also leads to a temporary suspension, and a suspended account is read-only except for a short list of actions such as payment, appeal and security settings. [M] (why: [25-admin-billing, 2.13 and 2.14](25-admin-billing.md))

**Exit when.** The account can be charged, verification is done or scheduled, and a policy reader has signed off every ad and page.
**The usual mistake.** One card, no backup, no owner for notifications (incident 8).

Sources: F99–F101, F455–F474

#### Phase 3: Build

**Enter when.** Phases 0 to 2 are signed off.

1. Build exactly what the trees chose: Tree 0 (2.1), then Tree S (2.2), Tree L (2.3) or Tree A (2.4), with the naming convention and change log of 2.6. Why: names and logs are what let a later reader separate your changes from outside effects. [I] (why: [12-playbooks, 2.8](12-playbooks.md))
2. Set each campaign's budget to the amount you intend to spend before you set its goal; a goal changed later on a live campaign causes the biggest learning reset. [M] (why: [04-bidding-budget, 2.5](04-bidding-budget.md))
3. Add the controls that prevent known losses: a brand exclusion in Performance Max for the shop (a brand Search campaign with exact-match brand keywords is added once brand queries justify it, Tree S6); the starter negative list and an alert to sales for each new lead (cleaning company); an exclusion audience of existing users if you need one beyond the automatic exclusion (app). Brand exclusions stop cross-channel campaigns taking brand traffic that should go to Search, and an exclusion audience can be built from user IDs, emails or first_open users and applied in Audiences settings [M]; the exact-match brand keywords, the starter negative list and the sales alert are our choices [I]. (why: [03-campaign-structure, 2.2 and 2.3](03-campaign-structure.md); [12-playbooks, 2.2](12-playbooks.md); [10-measurement, 2.6](10-measurement.md))
4. Submit ads and allow review time (usually 1 to 2 business days); do not change budgets, bid strategies or ad text while an ad is under review, because any change resets the review clock. [M] (why: [13-policy-privacy, 2.2](13-policy-privacy.md))

**Exit when.** Every campaign shows Eligible, the Ad preview and diagnosis tool shows the ad for a test search, and the change log has its first entry.
**The usual mistake.** Editing ads under review, which restarts the review clock.

Sources: F115, F475–F481

#### Phase 4: Launch and learning

**Enter when.** Phase 3 has exited. Follow [12-playbooks, 2.2 to 2.5 and 2.7](12-playbooks.md) for the launch of the chosen campaign type; this module adds only the project view.

1. Launch on a Monday so the first full week is a calendar week. Why: weekly reviews compare whole weeks. [I]
2. Make no edit for 2 weeks except to fix a fault. The bid strategy status "Learning" never lasts more than 7 days and a new campaign needs about 50 conversions, but Google still asks for 2 weeks unchanged. During the learning period avoid changes to conversion settings, bids, optimization goals and location targeting; Google says CPA and ROAS targets can be changed as often as you like, though large changes still move spend (our reading, [I]). [M] Adding negative keywords from the search terms report is our allowance; the pages do not cover it [I]. (why: [12-playbooks, 2.7](12-playbooks.md); [04-bidding-budget, 2.5](04-bidding-budget.md))
3. Run only the daily fault check of [2.8](#28-operating-cadence).
4. On day 14, write the verdict: out of Learning or not, conversions counted, cost per result against break-even, gap against the outside record (the cleaning company judges at day 21 and about 50 conversions, decision L0a; the app waits for day 14 and at least 100 conversions, Tree A7). Do not move targets on this verdict. [I]

**Exit when.** The verdict is written. **The usual mistake.** Reacting to week 1, which is the most expensive and least informative week (incident 22; rule 6).

Sources: F43, F73, F482–F486

#### Phase 5: Stabilise (weeks 3 and 4)

**Enter when.** The day-14 verdict exists.

1. Read complete weeks only, and leave out the most recent days that conversion delay has not finished filling. [M] (why: [11-diagnostics, 2.8](11-diagnostics.md); [24-reporting, 2.8](24-reporting.md))
2. Compute the first target from at least 30 days of your own data (4 weeks of value history for a ROAS target), at or below what was achieved. Shop: weeks 3 and 4 bring 134 purchases on USD 4,144, which is 134 × 80 ÷ 4,144 = 2.59 (259%); the platform's example of about 20% below would be 207%, which is under the 222% break-even, so the shop uses Tree S4's 250% [I]. The cleaning company has no target before week 9 (Maximize conversions on Lead, Tree L4) and the app starts on Target CPA USD 14 (Tree A7). [M] (why: [04-bidding-budget, 2.4 and 2.5](04-bidding-budget.md))
3. Read the search terms report and add negatives; for Performance Max read the Insights page. [M] (why: [12-playbooks, 2.8](12-playbooks.md))
4. Store a reference week and the reconciliation ratio (Google Ads Conversions ÷ outside record). Why: later weeks are judged against it. [I]

**Exit when.** Two consecutive complete weeks have cost per result within 15% of each other (the Demand Gen page expects performance within about 15% of the effective target [M] ([03-campaign-structure, 2.7](03-campaign-structure.md)); using 15% as our exit test is a choice [I]) and the ratio is known.
**The usual mistake.** A first target above history (incident 9; rule 5).

Sources: F200, F487–F495

#### Phase 6: Creative engine

**Enter when.** Phase 5 is running (from week 3).

1. Plan one batch of new assets every 3 to 4 weeks and add it in one grouped edit on the same weekday. Why: Google says low-performing assets can be replaced after 3 to 4 weeks, but frequent changes cause fluctuations. [M] (why: [06-creative, 2.8](06-creative.md); [12-playbooks, 2.10](12-playbooks.md))
2. Add; do not delete everything. Never pause all assets of an ad group at once. [M] (why: [12-playbooks, 2.10](12-playbooks.md))
3. Read Ad Strength as a checklist of inputs, not a result (our reading, [I]); read asset performance ratings over at least the last 14 days (app). [M] (why: [06-creative, 2.3](06-creative.md); [09-app, 2.7](09-app.md))

**Exit when.** A batch has gone in on schedule at least twice. **The usual mistake.** Replacing creative at the first dip instead of reading the signature of fatigue (incident 18; rule 23).

Sources: F496–F499

#### Phase 7: Scale (months 2 and 3)

**Enter when.** Phase 5 has exited and the campaign is budget-constrained: it spends more than about 80% of its budget most days, or lost impression share (budget) is above zero (lost impression share (budget) above zero as the signal is our reading of the pages, and the 80% bar is our figure [I]) (why: [11-diagnostics, 2.4](11-diagnostics.md)). If it is not constrained, more budget cannot help; look at the target (incident 9).

1. Step the daily budget by about 10%, never more than 15% a week, and wait one to two conversion cycles before the next step. Why: Google's pages give 5 to 10%, 15% a week and 20% as limits and do not say which governs, so the safe overlap is used. [M] [I] (why: [04-bidding-budget, 2.11](04-bidding-budget.md))
2. Compute the marginal cost over two weeks: extra spend ÷ extra results, against the same weeks before the step. Keep the step only if it is under break-even. Shop example: a step from 296 to 326 a day adds USD 210 a week; if two weeks buy 9 more purchases than two weeks before, 420 ÷ 9 = USD 46.67 is above the USD 36 break-even, so step back. [I] (why: [00-foundations, section 5](00-foundations.md#5-what-is-not-known))
3. Change a target by about 20% at most, once, and wait a week (our rule [I]: the pages give 20% at most and a week between changes for bids, and for targets say to change them gradually, within 15 to 20% of historical averages; one page also says CPA and ROAS targets can be changed as often as you like, so one change and then a wait is stricter than Google asks). [M] (why: [04-bidding-budget, 2.3](04-bidding-budget.md))

**Exit when.** The last step's two-week marginal cost is under break-even, or the stop rule fired and the budget is back. **The usual mistake.** Judging a step on one week (incident 24; rule 8).

Sources: F77, F135, F486, F500–F505

#### Phase 8: Validate incrementality

**Enter when.** The project is stable (phase 5) and has volume enough to be tested.

1. Ask whether the account can run a lift study at all (it is not available for all accounts; contact the account representative), read the feasibility status at set-up, and do not run a study at Low. [M] (why: [10-measurement, 2.6](10-measurement.md))
2. Check the minimums: results need at least 150 treatment-group and 65 control-group conversions; a user-based study needs at least USD 5,000 and 1,000 observed conversions a month, and directional results appear with budgets above USD 5,000 and 1,000 conversions; a geo-based study shows a feasibility label and a minimum detectable iROAS at set-up, and no volume rule (see [maths/lift-tests](maths/lift-tests.md)); a geo study needs a single country and a larger budget than a user-based one. [M] (why: [10-measurement, 2.6](10-measurement.md))
3. Include all eligible campaigns, run to the end, and read the certainty of lift: 90% or more very good; 70 to 90% good; 50 to 70% directional; below 50% shown as no lift. [M] (why: [10-measurement, 2.6 and 2.7](10-measurement.md))
4. Compare incremental cost with break-even, never with the attributed target [I]. Incremental CPA = spend ÷ incremental conversions. [M] (why: [10-measurement, 2.6](10-measurement.md))
5. If a lift study is not possible, run a campaign experiment (2 to 12 weeks; read Experiment Power) and record why. [M] (why: [03-campaign-structure, 2.15](03-campaign-structure.md))

**Exit when.** A measured lift is entered in the targets, or the reason is recorded. **The usual mistake.** Setting targets from attributed cost per result and never asking how much of it would have happened anyway (incident 25).

Sources: F506–F517

#### Phase 9: Peak season

**Enter when.** A known peak is 6 to 8 weeks away.

1. Repeat the phase 1 acceptance tests and the phase 2 checks, because a peak amplifies every fault. [I] (why: [12-playbooks, 2.1](12-playbooks.md))
2. Create a seasonality adjustment at least 2 business days before the event, for a short event (the pages say 1 to 7 days, with a warning above 14), entering only a conversion-rate change you expect. [M] (why: [04-bidding-budget, 2.8](04-bidding-budget.md); [12-playbooks, 2.7](12-playbooks.md))
3. Raise the budget for key days: Google suggests 3 times the amount you expect to spend, or 2 times the target spend if the account has no previous-year benchmark; for most campaigns a day can still be billed at most 2 times the daily budget. [M] (why: [04-bidding-budget, 2.7](04-bidding-budget.md))
4. Submit new campaigns, offer ads and promotions at least 48 hours ahead; keep prices in the feed equal to the page when a sale ends. [M] (why: [04-bidding-budget, 2.11](04-bidding-budget.md); [07-catalog-commerce, 2.4](07-catalog-commerce.md))
5. Freeze structure and targets two weeks before the peak except for the planned budget change. [I]

**Exit when.** The peak plan is logged. **The usual mistake.** A structure edit inside the last fortnight (incident 22).

Sources: F137–F139, F141, F427, F518–F523

#### Phase 10: Steady state

**Enter when.** Phases 0 to 9 have each been done once. Run the cadence of [2.8](#28-operating-cadence) and, every quarter, re-read each "Revisit this tree if..." line of 2.1 to 2.5. **Exit when.** There is none; the quarterly review is the loop. **The usual mistake.** Drifting back to editing on impulse; the change log is the guard (rule 27).

### 2.8 Operating cadence

A project runs on four rhythms: a daily fault check that looks for breakage and decides nothing, a weekly review that decides, a monthly check that compares Google Ads with the outside world, and a quarterly review that revisits structure and targets. Fixing the rhythms matters because most accidental edits come from looking at numbers at random moments. [I] (why: [12-playbooks, 2.8](12-playbooks.md); [11-diagnostics, 2.8](11-diagnostics.md))

#### Daily: the 5-minute fault check

Look at yesterday and today so far. Never read cost per result as a verdict here: today's conversions are incomplete because Google Ads dates a conversion to the ad interaction (one page says the click date, another the impression date), so the newest days keep filling in. [M] (why: [11-diagnostics, 2.8](11-diagnostics.md); [24-reporting, 2.8](24-reporting.md))

1. Spend against plan for each campaign. For most campaigns a day can reach 2 times the average daily budget by design; read the week and the month, not the day. [M] (why: [04-bidding-budget, 2.11](04-bidding-budget.md))
2. Statuses at three levels: campaign (for example Eligible (limited) or Not eligible), bid strategy (for example Limited or Misconfigured) and ad (Disapproved, Under review); for the shop, the Needs attention tab of Merchant Center Products and the Product Issues column of the Products tab in Google Ads, where product issues show. [M] (the campaign status Not eligible and the ad status Under review are our wording, [I]) (why: [11-diagnostics, 2.3](11-diagnostics.md); [13-policy-privacy, 2.1](13-policy-privacy.md); [07-catalog-commerce, 2.7](07-catalog-commerce.md))
3. Billing: the red bar at the top of the account (critical alerts such as no ads running appear there; that it shows a declined payment is our reading, [I]) and the Billing summary for a declined payment. [M] (why: [25-admin-billing, 2.4](25-admin-billing.md))
4. Events arriving: the primary conversion action reads Active or Recording and today's count is not zero and not wildly off the same hours yesterday; compare with the store's, the CRM's or the back end's count for the same hours. [I] (why: [02-signals, 2.18](02-signals.md))
5. Custom notifications: set one that fires when "conversions" fall below a floor you choose (about half the normal day is our figure [I]) and one for a status change such as Limited by budget, so the fault finds you. A custom notification fires when a chosen value rises above or falls below a threshold you set, and push notifications must be turned on first. [M] (why: [11-diagnostics, 2.3 and 2.8](11-diagnostics.md))

Stop there. If something is wrong, open an incident record (template 3) and go to [2.9](#29-incident-playbooks); do not edit what is not a fault. [I]

Sources: F223, F395, F431, F447, F459, F524–F536

#### Weekly: the review

Follow [12-playbooks, 2.8](12-playbooks.md) in full (measurement alive, spend and statuses, search terms, Auction insights, recommendations, write down), on the same weekday, using complete days only. Add three project rules. First, compute the reconciliation ratio (Google Ads Conversions ÷ outside record) and do not take a scaling or target decision from a week where it moved. [I] (why: [10-measurement, 2.5](10-measurement.md)) Second, after any budget step, compute the marginal cost. [I] (why: [04-bidding-budget, 2.11](04-bidding-budget.md)) Third, read Change history for anything you did not do yourself, such as an applied recommendation (it can be undone within 30 days). [M] (why: [11-diagnostics, 2.8](11-diagnostics.md)) Template 2 is the form.

Sources: F424

#### Monthly

| Check | What to do | Reason |
|---|---|---|
| Reconcile | Compare the month's Conversions with store orders, CRM leads and sales, or the subscription back end and the measurement partner; read the trend of the ratio, not its size | One page says to contact Support when the gap between reporting sources is above 15-20%, after checking the common causes [M]; a drifting ratio means a counting change (our reading, [I]) ([10, 2.5](10-measurement.md)) |
| Quality, not count | Cleaning company: follow one week's leads to qualified and signed (a cohort). App: follow one week's trials to paid | Cost per lead or trial is not the business result [I] ([08, 2.10](08-leads.md), [09, 2.4](09-app.md)) |
| Creative audit | List assets by age and rating; check the share of spend in the oldest | Low-performing assets can be replaced after 3 to 4 weeks, but frequent changes cause fluctuations [M] ([06, 2.8](06-creative.md), [12, 2.10](12-playbooks.md)); grouping the changes in batches is our practice [I] |
| Account health | Billing history, users and two-step verification, verification tasks, Policy manager, Merchant Center issues, the optimization score recommendations (decide each one) | Suspensions have documented triggers; the optimization score does not have to reach 100% (the Partner badge asks 70%), and an applied recommendation can be undone within 30 days [M] ([25, 2.13](25-admin-billing.md), [11, 2.1 and 2.8](11-diagnostics.md)) |
| Policy and product changes | Read [15-sources-changelog](15-sources-changelog.md) for anything dated since the last check, and the help pages that touch your copy and set-up | Dated changes can move numbers without the business moving [I]; examples inside this module: the limited-by-budget bidding update that started on August 17, 2026 and finished rolling out worldwide on August 27, 2026 ([Google answer 17125145](https://support.google.com/google-ads/answer/17125145?hl=en)), the combined enhanced conversions setting from April 2026, and Data Manager API uploads from June 15, 2026 [M] ([04, 2.3](04-bidding-budget.md), [12, 2.1 and 2.6](12-playbooks.md)) |
| Targets and budgets | Recompute month-to-date cost per result against break-even; check the month's billed spend against the 30.4 limit | For most campaigns the monthly limit is the daily budget × 30.4 [M] ([04, 2.11](04-bidding-budget.md)) |

Sources: F130, F191, F424, F496, F537–F546, F658

#### Quarterly

1. **Structure review.** Re-run the volume test of 2.1 with actual costs; merge campaigns that cannot feed their bid strategy. Target ROAS performance generally improves when an account runs fewer, larger campaigns that gather more conversions [M]; the help pages give no rule for when to merge campaigns, so the merge rule is our own, and the volume test is our own use of the platform's budget multiples [I]. (why: [04-bidding-budget, 2.4](04-bidding-budget.md); [03-campaign-structure, 2.14](03-campaign-structure.md))
2. **Incrementality.** Run or read the phase 8 study and enter the result in the targets. (why: [10-measurement, 2.6](10-measurement.md))
3. **Targets reset.** Recompute break-even and target from measured margins and rates (phase 0), and write the new numbers beside the old. [I]
4. **Trees.** Read each "Revisit this tree if..." line of 2.1 to 2.5 and write a decision record (template 4). [I]

Sources: F48, F62, F547

#### Copy-ready templates

**Template 1: change-log entry**

```
CHANGE LOG ENTRY
Date and time:        2026-__-__ __:__ (account time zone)
Campaign / asset group / ad group: <exact names>
Who:                  <name>
Change:               <what was changed: from -> to>
Trigger (data):       <the numbers or event that caused it, with the window>
Expected outcome:     <what should move, by how much, by when>
Learning risk:        <budget change over 20%? goal, bid strategy or conversion
                      setting change? new campaign or copy? pause/resume?>  yes / no
Review date:          <date, at least one conversion cycle ahead>
Actual outcome:       <filled in on the review date>
Linked incident / decision: <ids>
```

**Template 2: weekly review sheet**

```
WEEKLY REVIEW - week of <date>   Reviewer: <name>   Window: <7 complete days>
1 Measurement alive:  conversion status __   Tag Diagnostics __   Conversions vs All conv. __
2 Reconciliation:     Google Ads __ | store/CRM/back end __ | ratio __ (last week __)
3 Spend and status:   spend vs plan __%   bid strategy status __   lost IS (budget) __   payment __
4 Per campaign:       name | results | cost per result | vs target | vs break-even | days since last edit
5 Search terms / insights: waste found __   negatives added __   brand terms in PMax __
6 Competition:        Auction insights: impression share __  overlap __  (last week __)
7 Marginal cost:      (new spend - old spend) / (new results - old results) = __ vs break-even __
8 Market context:     season / promotion / dated platform change __
9 DECISION (one grouped edit or "none"): ________   Change-log id __   Next review __
```

**Template 3: incident record**

```
INCIDENT RECORD  id: INC-<yyyymmdd>-<n>
Detected:             <date/time>   By: daily check / weekly review / notification / other
Symptom:              <what was seen, with numbers and window>
Playbook used:        <number in 2.9>
First check and result: <what was checked first and what it showed>
Cause found:          <cause, or "not found">   Evidence: <screens, exports>
Action taken:         <what, when, by whom>   Change-log id __
Cost estimate:        spend affected __   results lost __   (state the method)
Prevention:           <what changes so it does not recur>
Closed:               <date>   Reviewed at monthly check: yes / no
```

**Template 4: decision record**

```
DECISION RECORD  id: DEC-<n>   Date: ____
Question:             <e.g. "Move the bid goal from lead to qualified lead?">
Options considered:   A ... / B ... / C ...
Evidence for each:    <module and sub-section, with tag [M]/[P]/[S]/[A]/[I]>
Decision:             <option chosen>
Why this and not the others: <one or two sentences>
Revisit if...:        <concrete evidence that would change it>
Review date:          ____   Outcome on review: ____
```

### 2.9 Incident playbooks

Twenty-five incidents, each in the same six lines: what you see, the first check, the likely causes (the cheapest to rule out first), what to do, how to stop it recurring, and where the mechanism is explained. All of them follow the general order of [12-playbooks, 2.10](12-playbooks.md), the same order as [11-diagnostics, 2.8](11-diagnostics.md): is the drop real and what do Google's tools say, then payment, status of campaign and ads, feed and product status, is the budget limiting, location settings, is targeting too narrow, did competition change, is measurement broken, did you change something, is the system still learning. Steps that change nothing in the account come before steps that change something. Figures in the examples are the invented figures of [2.10](#210-three-simulated-six-month-projects). [I]

| # | Incident | Applies to | # | Incident | Applies to |
|---|---|---|---|---|---|
| 1 | Tracking breaks after a site, tag or app release | all | 14 | Sudden rise in cost per result | all |
| 2 | Double counting | shop, app | 15 | Reporting lag mistaken for a drop | all |
| 3 | Enhanced conversions data quality drops | shop, leads | 16 | Search terms that waste budget | leads, shop |
| 4 | Offline or CRM upload errors | leads | 17 | Performance Max takes brand traffic | shop |
| 5 | Product disapprovals and feed errors | shop | 18 | Creative or asset fatigue | all |
| 6 | Account or Merchant Center suspension | all | 19 | Policy, product or scheduled platform change | all |
| 7 | Ad disapproval | all | 20 | App measurement gap on iOS | app |
| 8 | Payment failure | all | 21 | Partner, Firebase and Google Ads disagree | app, shop |
| 9 | Under-delivery: target too tight | all | 22 | Unplanned learning restart | all |
| 10 | Under-delivery: budget or targeting too narrow | all | 23 | Lead quality collapses | leads |
| 11 | Spend above the average daily budget | all | 24 | A budget step did not scale | all |
| 12 | Bid strategy stuck on Learning | all | 25 | A lift study contradicts attributed results | all |
| 13 | Bid strategy Limited or Misconfigured | all | | | |

#### 1. Tracking breaks after a site, tag or app release
- **Symptom:** the primary conversion drops sharply for a few days while orders, leads or back-end trials do not (our reading of the pattern [I]); a verified conversion action reads "No recent conversions" until its page receives conversions, or Needs attention; a bid strategy can show Misconfigured, which with a missing Google tag often means no biddable conversions in the last 28 days. [M]
- **First check:** conversion action status, then Tag Assistant on the converting page (right tag ID and conversion label), then Tag Diagnostics and the coverage summary. Test with a real order, lead or install.
- **Likely causes:** the thank-you page was replaced; the Google tag sits below or outside the page; a consent banner blocks the tag; a label or ID changed; a custom pixel or an app event was renamed.
- **Action:** restore the event and test, and make no target or budget edit because of the dip (our rules [I]; the platform's pages give no rule for either); apply a data exclusion for the broken period, starting earlier by the conversion delay and ending when the problem ends; allow up to 48 hours for statuses and 1 to 2 conversion cycles before judging. [M]
- **Prevention:** repeat the phase 1 acceptance tests after every release; daily check item 4; a "conversions fall below" notification.
- **Link:** [02-signals, 2.18](02-signals.md); [04-bidding-budget, 2.8](04-bidding-budget.md); [12-playbooks, 2.10](12-playbooks.md); [11-diagnostics, 2.3](11-diagnostics.md).

Sources: F246, F452, F454, F502, F548–F553

#### 2. Double counting (Google Ads reports more than the store, CRM or back end)
- **Symptom:** Conversions run well above the outside record (25 to 30% in our simulation, not a Google figure [I]; shop: 84 against 66, ratio 1.27) and cost per result looks too good.
- **First check:** compare Conversions with All conversions and the outside record; in Tag Assistant count how many times the tag fires on one order; read the transaction ID.
- **Likely causes:** two tags for one event (a plugin on top of the manual tag; an app is our example [I]); a refreshed thank-you page with the count setting Every and no transaction ID; an imported Analytics action and a native action both primary; an old Universal Analytics action not set to secondary. [M] (why: [10-measurement, 2.9](10-measurement.md); [02-signals, 2.1](02-signals.md))
- **Action:** keep one source per event; add the transaction ID; set the duplicate to secondary; mark the dates; do not scale on those weeks; expect value-based bids to recalibrate and review the target after two weeks.
- **Prevention:** weekly reconciliation (it found this in the simulated shop); one tag per event; transaction ID on every purchase.
- **Link:** [02-signals, 2.1 and 2.6](02-signals.md); [10-measurement, 2.5 and 2.9](10-measurement.md).

Sources: F440, F554–F559

#### 3. Enhanced conversions data quality drops
- **Symptom:** the status reads "No recent data" (nothing recorded for 7 days), a missing-address-fields alert, or a low match rate. [M]
- **First check:** the diagnostics report and what customer fields the tag still sends.
- **Likely causes:** a form or checkout changed and no longer collects email or phone; a field name changed; blank fields left in the script (they must be removed, not left blank); consent now blocks the data.
- **Action:** restore the fields; wait 48 to 72 hours for the report (pages give both figures; plan the longer). Note that two help pages use different match-rate scales (LOW up to 15% on one; Low 6 to 25% on the other), so read the scale on your own screen. [M]
- **Prevention:** acceptance test of the enhanced conversions row; keep the parameter list in the build sheet.
- **Link:** [02-signals, 2.7, 2.8 and 2.18](02-signals.md); [12-playbooks, 2.1](12-playbooks.md).

Sources: F168, F560–F564

#### 4. Offline or CRM upload errors
- **Symptom:** the offline diagnostics grade falls (Excellent at 90% or more valid rows, Good 70 to 90%, Needs attention below 70%); a "Review row errors" alert (Needs attention when more than 25% and under 75% fail; Urgent at 75% or more). [M]
- **First check:** download the Results file and read the reason per row.
- **Likely causes:** no time zone in the conversion time ("conversion date precedes click"); the click is under 6 hours old; a row older than the window (90 days by GCLID, 63 for enhanced conversions for leads). [M] Our own checks [I] (the pages give no list): a template column removed; the conversion name's capital letters differ; a GCLID-only template while enhanced conversions for leads is on; the same file sent by two routes.
- **Action:** correct the file and re-upload with one extra day of data (duplicates are not counted); upload daily.
- **Prevention:** the pre-upload checklist of 02, 2.10; a test row at launch; keep the sales cycle under the window or upload an earlier stage.
- **Link:** [02-signals, 2.10 and 2.18](02-signals.md); [08-leads, 2.5](08-leads.md).

Sources: F193, F198, F565–F575

#### 5. Product disapprovals and feed errors
- **Symptom:** the Products tab shows Not eligible or Disapproved for many products; Performance Max or Shopping spend concentrates on fewer products; purchases fall within days of a feed or price change.
- **First check:** Products tab, Issues column, then account-level issues in Merchant Center (they must be resolved before a Shopping campaign can serve at all). [M]
- **Likely causes:** price or currency in the feed differs from the page (also shipping not set up correctly); a required attribute missing; a product paused more than 14 days (then disapproved); out of stock; a sale price left after the sale.
- **Action:** fix at the source, re-upload, request a review. Waits: re-crawl corrections 24 to 48 hours, the Needs attention page 24 to 72 hours, product status up to 3 to 5 business days. [M]
- **Prevention:** daily check item 2; test every feed or theme change on a small set first; keep price identical across feed, page and structured data.
- **Link:** [07-catalog-commerce, 2.4 and 2.7](07-catalog-commerce.md); [11-diagnostics, 2.5 and 2.6](11-diagnostics.md).

Sources: F101, F523, F530, F576–F583

#### 6. Account or Merchant Center suspension
- **Symptom:** a Suspended notice; ads stop in every location; a banner in Google Ads that Shopping cannot serve. [M]
- **First check:** the reason in the notice, the Billing summary, Policy manager, Merchant Center account issues.
- **Likely causes:** unpaid balance, a chargeback or a disabled declined payment method; policy violations (egregious ones suspend at once with no warning); links to a suspended account through the same email, payment method or manager. [M]
- **Action:** use the allowed actions (pay, add a payment method, appeal, complete verification); one appeal at a time with the 10-digit account ID, at most 3 a week; do not open a new account (it can be suspended too); after clearing a balance allow 24 to 48 hours. [M]
- **Prevention:** no chargebacks; one owner for notices; ad and feed pre-checks (phase 2).
- **Link:** [25-admin-billing, 2.13](25-admin-billing.md); [07-catalog-commerce, 2.1 and 2.8](07-catalog-commerce.md).

Sources: F470, F473, F539, F584–F599

#### 7. Ad disapproval
- **Symptom:** an ad or asset shows Disapproved or Eligible (limited) and stops or narrows serving.
- **First check:** hover over the status for the reason, then Policy manager.
- **Likely causes:** the copy or an image (for example "Install" superimposed on an image); the destination (robots.txt not letting AdsBot in, or an HTTP error to AdsBot); a business name that does not match the verified name; an unsupported language. [M]
- **Action:** edit the part named, save (review follows, usually 1 to 2 business days); appeal once after the fix, wait 24 hours between appeals, at most 3 per ad; if a repeat appeal fails make a minor edit to force a new crawl. [M]
- **Prevention:** phase 2 pre-check; test robots.txt after every site release.
- **Link:** [13-policy-privacy, 2.2](13-policy-privacy.md).

Sources: F467, F481, F529, F600–F611

#### 8. Payment failure
- **Symptom:** ads stop; the red bar says no ads are running; the Billing summary shows a declined payment. [M]
- **First check:** the decline details and reason on the Billing summary.
- **Likely causes:** card expired or at its limit; insufficient funds; the bank blocks international or online use; a new bank account not yet verified (up to 5 business days); a one-time card that has expired. [M]
- **Action:** ask the bank or card company (support cannot resolve a card decline), then Fix it or add a method; pay the balance; for a bank account, ads can run within 24 hours after processing, which normally takes up to 4 working days. [M]
- **Prevention:** a backup method (charged only when the primary declines); a reminder before card expiry; weekly look at notices.
- **Link:** [25-admin-billing, 2.4](25-admin-billing.md); [11-diagnostics, 2.8](11-diagnostics.md).

Sources: F456, F459, F532, F587, F612–F620

#### 9. Under-delivery: the target is too tight
- **Symptom:** spend well under budget for days; no "Limited by budget"; impressions and click-through rate flat; conversions fall. A target set too high may limit traffic and total conversion value [M]; the rest of the signature is our reading [I].
- **First check:** was a target changed (Change history; that it records target edits is our reading, [I]) and how does it compare with achieved cost or return over the last 30 days, leaving out the delay window.
- **Likely causes:** a Target ROAS above history or a Target CPA far below it (shop week 10: ROAS 400% against 259% achieved).
- **Action:** relax the target by about 20% in one step and wait a week or 1 to 2 conversion cycles; or remove the target. [M]
- **Prevention:** first target at or below history (rule 5).
- **Link:** [04-bidding-budget, 2.3 and 2.4](04-bidding-budget.md).

Sources: F135, F200, F491, F621–F628

#### 10. Under-delivery: budget or targeting too narrow
- **Symptom:** Eligible (limited), Limited by budget, lost impression share (budget) above zero (our reading, [I]); or low volume with budget unspent.
- **First check:** Budget pacing or the Status column; then keywords, locations, languages and audience size.
- **Likely causes:** a budget below the recommended amount, so ads do not show for every search [M]; a very narrow audience, location or keyword list (our reading [I]; the pages give no rule); Search keywords on low search volume status, which are inactive until traffic rises [M] (why: [01-system-model, 2.8](01-system-model.md)).
- **Action:** if limited by budget and the cost is reasonable, raise it by no more than 15%; if budget is unspent, widen keywords or locations. [M]
- **Prevention:** phase 0 volume test; quarterly structure review.
- **Link:** [11-diagnostics, 2.4 and 2.5](11-diagnostics.md); [04-bidding-budget, 2.11](04-bidding-budget.md); [01-system-model, 2.8](01-system-model.md).

Sources: F78, F527, F629–F636

#### 11. Spend above the average daily budget
- **Symptom:** one day shows about twice the daily budget (cleaning company: USD 287 on a USD 148 budget).
- **First check:** the month-to-date total against the daily budget × 30.4 (148 × 30.4 = USD 4,499).
- **Likely causes:** by design, for most campaigns a day may reach 2 times the average and you are not billed above the monthly limit. [M] Other causes: a shared budget used by several campaigns (our reading, [I]), or a budget changed on the same day (that day's limit uses the higher figure) [M] (why: [25-admin-billing, 2.11](25-admin-billing.md)); a second campaign is our guess [I].
- **Action:** none if the month is inside the limit; compare weekly, not daily.
- **Prevention:** rule 20; set the daily figure to monthly ÷ 30.4 if the ceiling is firm.
- **Link:** [04-bidding-budget, 2.11](04-bidding-budget.md); [25-admin-billing, 2.11](25-admin-billing.md).

Sources: F130, F223, F427, F637

#### 12. Bid strategy stuck on Learning
- **Symptom:** the status says Learning for days and performance swings.
- **First check:** Change history for recent edits (our rule [I]; the pages give no window); the status page says Learning never lasts more than 7 days at a time. [M]
- **Likely causes:** repeated edits (budget over 20%, which only the geo experiments page ties to a new learning period, while the Smart Bidding learning page says budget never triggers the Learning status ([01, 2.5](01-system-model.md)); goal, bid strategy, pause and resume, a copy); a new conversion action; too few conversions (a new campaign needs about 50).
- **Action:** stop editing; wait to 2 weeks or 50 conversions; if conversions are under 30 a month (our figure, [I]), consider fewer campaigns or an earlier event (Tree 0, 2.1).
- **Prevention:** rule 6.
- **Link:** [12-playbooks, 2.7](12-playbooks.md); [01-system-model, 2.5](01-system-model.md); [11-diagnostics, 2.3](11-diagnostics.md).

Sources: F43, F73, F136, F482, F638–F643

#### 13. Bid strategy Limited or Misconfigured
- **Symptom:** a Limited or Misconfigured label.
- **First check:** read which; Limited means the daily budget may limit the strategy; Misconfigured means the right conversions are not set up (often a missing tag). [M]
- **Likely causes:** budget below the target's need; no biddable conversion in 28 days; the action is not primary or not included in Conversions.
- **Action:** raise budget in a small step or fix conversions; do not change the target at the same time.
- **Prevention:** the status notification; phase 1.
- **Link:** [11-diagnostics, 2.3 and 2.4](11-diagnostics.md).

Sources: F78, F548, F644–F647

#### 14. Sudden rise in cost per result
- **Symptom:** cost per result up more than 20% for several complete days.
- **First check:** the Explanations tool, which names reasons for large changes (open it before manual searching), then the order of 12, 2.10: is the drop real, payment, status, feed, budget limits, location, narrow targeting, competition (Auction insights), measurement, your changes, learning. [M] The order itself is this knowledge base's arrangement [I]. If spend and clicks are steady and only conversions fell, go to measurement first (11, Step 6) [I].
- **Likely causes:** cheapest first, in the order of 12, 2.10: lag in the last days; a feed problem; competition near a peak; a tracking or double-count change; an edit; learning.
- **Action:** act only on the first cause found; write it in the incident record.
- **Prevention:** weekly review with the reference week.
- **Link:** [11-diagnostics, 2.8](11-diagnostics.md); [12-playbooks, 2.10](12-playbooks.md).

Sources: F488, F648–F650

#### 15. Reporting lag mistaken for a drop
- **Symptom:** yesterday's conversions look 40% low.
- **First check:** conversions are reported on the impression date, so the newest days are often incomplete [M]; an illustration [I]: if only 60% of a normal day's conversions have arrived, 12 ÷ 0.60 = 20, the usual figure.
- **Likely causes:** conversion delay; for the cleaning company, qualified-lead uploads arrive 3 to 10 days after the click.
- **Action:** wait (our rule [I]); compare only days old enough to be complete (evaluation leaves out recent days with less than 90% of conversions reported). [M]
- **Prevention:** rule 10; do not set alerts on the last 2 days.
- **Link:** [11-diagnostics, 2.8](11-diagnostics.md); [24-reporting, 2.8](24-reporting.md).

Sources: F432, F651

#### 16. Search terms that waste budget
- **Symptom:** the search terms report shows terms about jobs, free, do-it-yourself or other cities with spend and no result.
- **First check:** the search terms report sorted by cost, last 14 days.
- **Likely causes:** broad match with a thin negative list; no account-level negatives.
- **Action:** add negatives at campaign or account level (up to 10,000 per campaign); keep broad match with Smart Bidding (Google recommends it; you need not split keywords by match type). [M] (why: [05-audiences, 2.2](05-audiences.md))
- **Prevention:** a starter list; weekly review step 3.
- **Link:** [12-playbooks, 2.2 and 2.8](12-playbooks.md); [05-audiences, 2.2](05-audiences.md).

Sources: F156, F211, F652

#### 17. Performance Max takes brand traffic from Search
- **Symptom:** Performance Max returns look very strong while Search brand impressions and conversions fall; the search term categories show brand names.
- **First check:** Insights and search terms for brand share (our check [I]); the order of priority: an exact-match keyword identical to the term is the first tier, ahead of broad or phrase keywords and Performance Max; phrase and broad keywords (including AI Max) and search themes identical to the term form the second tier, where Ad Rank decides. [M]
- **Likely causes:** no brand exclusions; brand keywords only phrase or broad; overlap with Standard Shopping on the same products.
- **Action:** add brand exclusions to Performance Max and keep brand terms in a Search campaign (exact-match brand keywords are our choice [I]); re-read Performance Max's own return afterwards (it will be lower and more honest).
- **Prevention:** phase 3 step 3; avoid overlap of Shopping and Performance Max where possible. [M]
- **Link:** [03-campaign-structure, 2.2 and 2.3](03-campaign-structure.md); [12-playbooks, 2.3](12-playbooks.md).

Sources: F120, F125, F376, F653–F656

#### 18. Creative or asset fatigue
- **Symptom:** click-through rate falls and asset ratings turn Low while impression share and prices are steady.
- **First check:** ratings over the last 14 days; asset age.
- **Likely causes:** the same assets for more than 3 to 4 weeks; a seasonal offer ended.
- **Action:** add a batch of materially different assets in one edit and keep the originals (our practice [I]; more different assets give more combinations); never pause all assets at once, and replace low performers only after 3 to 4 weeks. [M]
- **Prevention:** phase 6 cadence.
- **Link:** [12-playbooks, 2.10](12-playbooks.md); [06-creative, 2.3](06-creative.md).

Sources: F496–F498

#### 19. A policy, product or scheduled platform change
- **Symptom:** a step change on a date with no edit of yours.
- **First check:** [15-sources-changelog](15-sources-changelog.md) for that date; Change history for applied recommendations.
- **Likely causes:** dated platform changes, for example the limited-by-budget bidding update that started on August 17, 2026 and finished rolling out worldwide on August 27, 2026 ([Google answer 17125145](https://support.google.com/google-ads/answer/17125145?hl=en)) (Google says it does not change budgets or targets automatically because of the update; reviewing budget-limited campaigns that beat their targets is our advice, [I]); the combined enhanced conversions setting from April 2026; the Data Manager API route for offline conversion import and enhanced conversions for leads uploads from June 15, 2026. [M]
- **Action:** write the date in the change log; hold targets for one conversion cycle; read the help page.
- **Prevention:** the monthly check.
- **Link:** [04-bidding-budget, 2.3](04-bidding-budget.md); [11-diagnostics, 2.4](11-diagnostics.md); [12-playbooks, 2.1 and 2.6](12-playbooks.md).

Sources: F191, F424, F542–F545, F624, F657

#### 20. App measurement gap on iOS
- **Symptom:** iOS trials in Google Ads are far below the back end (app example: 76 reported against 126 true in week 2), so iOS looks twice as expensive.
- **First check:** back-end trials by operating system for the same dates; the conversion value schema and on-device measurement status.
- **Likely causes:** only SKAdNetwork data (aggregated, 64 values, delayed); no tracking prompt before first open; schema not set; partner events not imported. [M]
- **Action:** finish the measurement set-up and judge iOS by the back end (our rules [I]); with Manual CPC bidding, do not adjust CPC bids for the iOS drop until reported iOS in-app conversions normalise. [M]
- **Prevention:** rule 1; phase 1 step 6; Google recommends 8 or fewer install campaigns per iOS app without on-device event data (not a hard limit). [M]
- **Link:** [09-app, 2.3, 2.4 and 2.7](09-app.md).

Sources: F263, F282, F292, F322, F659

#### 21. Partner, Firebase and Google Ads disagree
- **Symptom:** the attribution partner reports 15 to 20% fewer trials than Google Ads.
- **First check:** conversion windows on each side and the date each uses.
- **Likely causes:** different counting windows (our reading [I]); Google counts modeled conversions that partners do not receive [M]; dating by click against by conversion date (our reading, [I]).
- **Action:** align windows (not mandatory but it reduces gaps); compare trends; use the back end as judge.
- **Prevention:** write the window and the judge in phase 0 step 5.
- **Link:** [09-app, 2.7](09-app.md); [10-measurement, 2.5](10-measurement.md); [24-reporting, 2.8](24-reporting.md).

Sources: F525, F660–F662

#### 22. Unplanned learning restart
- **Symptom:** a dip with a Learning label right after a copy, a pause and resume, a goal or bid strategy change, or a budget change above 20% (the 20% rule is stated for geo experiment campaigns; the Smart Bidding learning page says budget changes never trigger the Learning status, [01, 2.5](01-system-model.md), [12, 2.7](12-playbooks.md)).
- **First check:** Change history.
- **Likely causes:** the edits above; pausing to "reset" spend.
- **Action:** hold; let it finish (up to 7 days; judge after 2 weeks).
- **Prevention:** rule 6; the change-log field "Learning risk".
- **Link:** [12-playbooks, 2.7](12-playbooks.md); [04-bidding-budget, 2.11](04-bidding-budget.md).

Sources: F136, F482, F638, F640–F642, F663–F665

#### 23. Lead quality collapses
- **Symptom:** leads stay at USD 30 each but the qualified share falls (assumed 50%, measured 42%) or junk and spam calls rise.
- **First check:** cohort by week from the CRM; call recording status; search terms.
- **Likely causes:** bidding on raw forms; call recording off (conversions fall back to call duration); no bot check on the form.
- **Action:** import the qualified event offline and choose Qualified lead in the goal dropdown [M]; bid on it in a new campaign (our set-up [I]); check call recording, which is on by default [M]; add reCAPTCHA and server-side validation. [M]
- **Prevention:** phase 5 cohort; rule 2.
- **Link:** [08-leads, 2.8 and 2.10](08-leads.md); [12-playbooks, 2.2 and 2.6](12-playbooks.md).

Sources: F171, F349, F666

#### 24. A budget step did not scale
- **Symptom:** spend up 10%, results up by a few.
- **First check:** two-week marginal cost against break-even.
- **Likely causes:** the extra budget buys lower-quality auctions; noise in a small week.
- **Action:** step back if marginal cost is above break-even (shop: 420 ÷ 9 = USD 46.67 against USD 36).
- **Prevention:** rules 7 and 8.
- **Link:** [04-bidding-budget, 2.11](04-bidding-budget.md).

#### 25. A lift study contradicts attributed results
- **Symptom:** attributed cost per trial USD 15.15; measured incremental cost USD 20.20.
- **First check:** certainty of lift and the minimum conversions (150 and 65).
- **Likely causes:** attribution credits conversions that would have happened anyway; an interval wide because volume is low.
- **Action:** compare incremental cost with break-even; reset the attributed target so that incremental cost sits where the business is content.
- **Prevention:** phase 8; rule 22.
- **Link:** [10-measurement, 2.6 and 2.7](10-measurement.md).

Sources: F508, F667

### 2.10 Three simulated six-month projects

Each project runs 26 weeks, Monday 1 June to Sunday 29 November 2026, with the phases of [2.7](#27-the-project-in-phases), the cadence of [2.8](#28-operating-cadence) and the playbooks of [2.9](#29-incident-playbooks). They show decisions, not results. Every number is invented [I] and recomputed here; none is a forecast or benchmark. "Results" are what the outside record shows (store orders, CRM leads, subscription back end) unless the Conversions column differs, which is then shown in brackets as "reported". Cost per result is spend ÷ results. Each project contains at least one bad decision that is caught and reversed. The starting set-up is the one Tree 0 (2.1) and the matching tree (2.2, 2.3, 2.4) lead to for the business; if those sub-sections differ in a detail, they govern.

#### Project 1: the shop (Sales)

**Starting point.** (All figures invented [I].) Average order value USD 80, gross margin 45%: gross profit USD 36 per order, break-even cost per purchase USD 36 (return 2.22), target USD 30 (return 2.67), budget USD 9,000 a month, so USD 296 a day (USD 2,072 a week; monthly limit 296 × 30.4 = USD 8,998). Tree 0 and Tree S (2.2) lead to one Performance Max retail campaign on the 400-product Merchant Center feed, with four asset groups by product family (100 products each), no Standard Shopping and no separate brand campaign at launch: one value-bid campaign, because about 69 purchases a week clear the 50-a-week bar once but not twice [I]. It runs Maximize conversions with no target for weeks 1 to 4, because the baseline is unknown, then one switch in week 5 to Maximize conversion value with Target ROAS 250% [M] [I] (why: [04-bidding-budget, 2.5](04-bidding-budget.md)). The purchase action is primary with value, currency, a transaction ID and enhanced conversions for web; the audience signal is site visitors and the first purchaser list, New Customer Acquisition is off for 8 weeks and a starter negative list is in place. The shop's own brand was not in Google's brand library at build, so the brand exclusion for Performance Max waited for the approval (the library answers a request in 3 to 6 weeks [M]) (why: [03-campaign-structure, 2.15](03-campaign-structure.md)); a brand Search campaign is added once brand queries justify it (Tree S6).

| Week | Spend (USD) | Purchases | Cost per purchase (USD) | Key event | Decision and rule |
|---|---|---|---|---|---|
| 1 | 2,072 | 46 | 45.04 | Launch; one Performance Max campaign on Maximize conversions; status "Learning" | Faults only (rule 6) |
| 2 | 2,072 | 60 | 34.53 | Learning cleared on day 6 | Hold |
| 3 | 2,072 | 66 | 31.39 | First clean week; reference week stored | Hold (phase 5) |
| 4 | 2,072 | 68 | 30.47 | Weeks 3 and 4: 134 × 80 ÷ 4,144 = 259% | Choose Target ROAS 250% for next week (Tree S4; rule 5) |
| 5 | 2,072 | 62 | 33.42 | One switch to Maximize conversion value with Target ROAS 250%; Learning | No other edit (rule 6) |
| 6 | 2,072 | 68 | 30.47 | Back at level | Hold |
| 7 | 2,072 | 70 | 29.60 | Review: brand terms in Performance Max categories; library approved the brand | Brand exclusion and a brand Search campaign from Monday (rule 13; incident 17) |
| 8 | 2,072 | 66 | 31.39 | Exclusion on; purchases split 50 Performance Max, 16 Search (before: all 70 credited to Performance Max) | Hold; read Performance Max honestly |
| 9 | 2,072 | 67 | 30.93 | Steady week; reference for the target check | Hold |
| 10 | 1,540 | 49 | 31.43 | Owner raises Target ROAS 250% to 400% on Monday; spend 55% of plan Monday to Wednesday | Thursday: back to 250% (incident 9; rule 5) |
| 11 | 2,000 | 61 | 32.79 | Recovering over 1 to 2 conversion cycles | Hold; decision record written |
| 12 | 2,072 | 66 | 31.39 | Level restored | Plan one budget step |
| 13 | 2,282 | 70 | 32.60 | Daily budget 296 to 326; marginal 210 ÷ 4 = 52.50 | Hold one more week (rules 7, 8) |
| 14 | 2,282 | 71 | 32.14 | Two weeks: 420 ÷ 9 = 46.67, above 36 | Step back to 296 (incident 24) |
| 15 | 2,072 | 67 | 30.93 | Lift-study feasibility shown as Low | Not run; reason recorded (rule 22) |
| 16 | 2,072 | 58 | 35.72 | Monday feed export: 148 of 400 products disapproved, price mismatch | Fix at source, re-upload (incident 5; rule 14) |
| 17 | 2,072 | 64 | 32.38 | Products return over about 3 days | Hold |
| 18 | 2,072 | 66 | 31.39 | Creative batch 2 added in one edit | Rule 23 |
| 19 | 1,960 | 60 (40 reported) | 32.67 (49.00) | Wednesday theme change removes the tag from the confirmation page for 3 days | Data exclusion, no edit (incident 1; rule 9) |
| 20 | 2,050 | 64 | 32.03 | Bids recovering; acceptance tests re-run | Rule 3 |
| 21 | 2,072 | 66 (84 reported) | 31.39 (24.67) | Tuesday a marketing app adds a second tag | Found at next review (incident 2) |
| 22 | 2,072 | 63 | 32.89 | Duplicate removed; transaction ID checked; value signal recalibrating | Hold target (rule 15) |
| 23 | 2,072 | 65 | 31.88 | Peak plan; offer ads submitted 48 hours ahead | Freeze structure from 9 Nov (rule 18) |
| 24 | 2,072 | 60 | 34.53 | Overlap with competitors up in Auction insights; cost up | Hold; accepted (incident 14) |
| 25 | 2,072 | 62 | 33.42 | Seasonality adjustment +20% created Tuesday for Thursday to Monday | Rule 18 |
| 26 | 2,692 | 88 | 30.59 | Budget 592 Thursday to Sunday (twice the 296 normal spend); marginal 620 ÷ 26 = 23.85 | Worth it (rule 8) |

Sources: F668

**Narratives of the six incidents.**

*Weeks 7 and 8: brand traffic (incident 17).* The weekly search-terms review showed brand names in Performance Max's search term categories. With one campaign, every purchase was credited to it: 70 × 80 ÷ 2,072 = 2.70 (270%). The brand request was approved in week 7; the next Monday the exclusion went on Performance Max and a brand Search campaign took USD 29 of the USD 296 a day (under 10%, Tree S6), leaving Performance Max USD 267. In week 8 Performance Max reported 50 purchases on USD 1,869 (50 × 80 ÷ 1,869 = 2.14, below the break-even 2.22) and Search 16 on USD 203 (USD 12.69 each). Total purchases barely moved (70 to 66); the brand buyers now showed up in Search, which cost far less per purchase. The 2.70 had been flattered by customers who would have found the shop anyway [I] (our reading; the pages say brand exclusions keep cross-channel campaigns off brand traffic that belongs to Search). (why: [03-campaign-structure, 2.2 and 2.3](03-campaign-structure.md); [05-audiences, 2.7](05-audiences.md))

Sources: F476, F655

*Week 10: the target set above history (bad decision, incident 9).* Seeing a 259% return, the owner "protected the margin" by moving Target ROAS from 250% to 400%, 54% above anything achieved. Spend ran at 490 against 888 planned from Monday to Wednesday, with the click-through rate flat: the signature of a target that limits traffic (a target set too high can limit impressions and conversions [M] ([04-bidding-budget, 2.4](04-bidding-budget.md)); the signature is our reading [I]). The daily check caught it on Tuesday and the owner agreed on Wednesday; the target went to 250% on Thursday. Weeks 10 and 11 earned 49 × 36 − 1,540 = USD 224 and 61 × 36 − 2,000 = USD 196, against 67 × 36 − 2,072 = USD 340 in week 9: a loss of 116 + 144 = USD 260 and 24 fewer purchases. The rule: first target at or below history (rule 5).

Sources: F622

*Week 16: the feed (incident 5).* A change to the feed export altered the price format, so 148 products no longer matched their pages. Eight purchases fewer than a normal week (66 − 58) at USD 36 each is about USD 288, and two fewer the next week about USD 72. The daily check (item 2) saw the issue on Tuesday; products returned over about 3 days as the re-crawl ran (24 to 48 hours after a corrected feed, more for status). [M] (why: [07-catalog-commerce, 2.4 and 2.7](07-catalog-commerce.md); [11-diagnostics, 2.6](11-diagnostics.md))

Sources: F580, F669

*Week 19: the tag (incident 1).* The new theme replaced the confirmation page, so Wednesday to Friday no purchase reached Google Ads: 40 reported against 60 true, a reported 1,960 ÷ 40 = USD 49.00 against a true 1,960 ÷ 60 = USD 32.67. The daily check saw the count at about a third of normal against unchanged store orders. The tag was restored on Saturday and a data exclusion was set for Monday 5 to Friday 9 October (the outage started on Wednesday 7; with a conversion delay of 2 days the exclusion starts 2 days earlier) [M] (why: [04-bidding-budget, 2.8](04-bidding-budget.md)). No target or budget was touched. Spend dipped to 1,960 and recovered by week 20 (invented figures [I]).

Sources: F552

*Weeks 21 and 22: the second tag (incident 2).* An app added its own Google tag; Conversions read 84 against 66 store orders, a ratio of 84 ÷ 66 = 1.27 instead of 1.0, and a reported USD 24.67 against a true USD 31.39. Only the weekly reconciliation could see it. The duplicate went, the transaction ID was confirmed, and the owner did not act on week 21 (rule 4).

*Weeks 23 to 26: the peak.* Offer ads were submitted at least 48 hours ahead; structure was frozen from 9 November; in week 24 competition raised cost to USD 34.53 (above the USD 30 target but under the USD 36 break-even) and the shop held. A seasonality adjustment of +20% (an [I] guess, since the shop has no previous season) covered Thursday 26 to Monday 30 November (5 days, inside the 1 to 7 days the pages describe); it was created 9 days ahead (the minimum is 2 business days). [M] (why: [04-bidding-budget, 2.8](04-bidding-budget.md)) Week 26 bought 88 purchases for 2,692; the extra 620 bought 26 more than week 25's 62, USD 23.85 each, under break-even.

Sources: F138

**What the shop's six months added up to.**

| Weeks | Spend | Purchases | Cost per purchase | Return (value ÷ spend) | Margin (gross profit − spend) |
|---|---|---|---|---|---|
| 1–4 | 8,288 | 240 | 34.53 | 2.32 | +352 |
| 5–8 | 8,288 | 266 | 31.16 | 2.57 | +1,288 |
| 9–12 | 7,684 | 243 | 31.62 | 2.53 | +1,064 |
| 13–16 | 8,708 | 266 | 32.74 | 2.44 | +868 |
| 17–20 | 8,154 | 254 | 32.10 | 2.49 | +990 |
| 21–25 | 10,360 | 316 | 32.78 | 2.44 | +1,016 |
| 26 | 2,692 | 88 | 30.59 | 2.62 | +476 |
| **26 weeks** | **54,174** | **1673** | **32.38** | **2.47** | **+6,054** |

Check: 1,673 × 80 = USD 133,840 of value; 133,840 ÷ 54,174 = 2.47; 1,673 × 36 = 60,228; 60,228 − 54,174 = USD 6,054. The cost per purchase reached the USD 30 target in one week only (week 7, 29.60); the average is 32.38 against break-even 36. Four avoidable losses add up to about 260 (week 10) + 96 (the step: 9 extra purchases × 36 = 324 against 420 extra spend) + 360 (feed) + 154 (tag) = USD 870, 14% of the margin. First orders only; repeat purchases are outside these figures. [I]

#### Project 2: the cleaning company (Leads)

**Starting point.** (All figures invented [I].) Recurring contracts sold by phone after a lead. Gross profit per contract USD 720; assumed 50% qualify and 20% sign, so USD 72 per lead break-even; target USD 30. Budget USD 4,500 a month, so USD 148 a day (USD 1,036 a week; monthly limit 148 × 30.4 = USD 4,499). At USD 30, 4,500 ÷ 30 = 150 leads a month (1,036 ÷ 30 = 34.5 a week), which clears Google's 15 a month for a bid goal, but the daily budget is 4.9 times the target, not the 10 times of the general multiple; Tree 0 accepts this knowingly (T0.4 option 4, decision L0a: no judgement before 21 days and about 50 conversions). [M] (why: [08-leads, 2.1](08-leads.md); [04-bidding-budget, 2.3](04-bidding-budget.md)) The set-up is the one Tree L (2.3) chooses: one Search campaign in broad match with three ad groups (recurring cleaning, cleaning service prices, maid service) and a starter negative list; the website form with a hidden GCLID field plus call assets (minimum call duration 60 seconds, recording on); no lead form asset at launch; enhanced conversions for leads on; three actions, Lead (primary: form submit or qualifying call), Qualified lead and Signed contract (both secondary, uploaded from the CRM); bidding Maximize conversions on Lead with no target for weeks 1 to 8, then one switch to Target CPA on Qualified lead.

| Week | Spend (USD) | Leads | Cost per lead (USD) | Key event | Decision and rule |
|---|---|---|---|---|---|
| 1 | 1,036 | 21 | 49.33 | Launch; junk searches seen on day 3 | Negatives added (rule 6 allows) |
| 2 | 1,036 | 27 | 38.37 | Learning cleared | Hold |
| 3 | 1,036 | 31 | 33.42 | First complete weeks; day-21 verdict (decision L0a) | Hold |
| 4 | 1,036 | 33 | 31.39 | Reference week stored | Hold |
| 5 | 1,036 | 34 | 30.47 | Wednesday spend USD 287 on a USD 148 budget; first qualified uploads | None needed (incident 11; rule 20) |
| 6 | 1,036 | 35 | 29.60 | Qualified lead tracked next to Lead, not yet used for bidding | Hold |
| 7 | 1,036 | 36 | 28.78 | 38% of uploaded rows rejected: no time zone | Fix the export (incident 4; rule 12) |
| 8 | 1,036 | 35 | 29.60 | Measured: 42% qualify, 20% sign; value per lead 60.48 | Targets reset (rule 28) |
| 9 | 1,036 | 34 | 30.47 | New campaign: Target CPA USD 71 on Qualified lead (30 ÷ 0.42); budget split | New campaign, not an edit (rule 2) |
| 10 | 1,036 | 31 | 33.42 | New campaign learning | Hold (rule 6) |
| 11 | 1,036 | 35 | 29.60 | Old campaign retired; new one at 148 a day | Hold |
| 12 | 770 | 17 | 45.29 | Owner changes the live campaign's goal to "signed contract" | Spend 74% of plan; found at review |
| 13 | 888 | 24 | 37.00 | Goal reverted Monday; learning again | Hold (incident 22) |
| 14 | 987 | 31 | 31.84 | Last 7 days look low on qualified leads (lag) | Wait (incident 15; rule 10) |
| 15 | 1,036 | 35 | 29.60 | Recovered | Plan a +10% step |
| 16 | 1,141 | 37 | 30.84 | Daily budget 148 to 163 | Hold one week |
| 17 | 1,141 | 38 | 30.03 | Two-week marginal 210 ÷ 5 = 42.00, under 60.48 | Keep 163 (rule 8) |
| 18 | 632 | 20 | 31.60 | Wednesday site migration blocks AdsBot; ads disapproved | Fixed Thursday, re-review (incident 7; rule 16) |
| 19 | 1,141 | 38 | 30.03 | Back at level | Hold |
| 20 | 815 | 26 | 31.35 | Tuesday card declined, no backup; ads off Wednesday and Thursday | Pay, add backup (incident 8; rule 17) |
| 21 | 1,141 | 37 | 30.84 | Phase 8: lift study not feasible (150 leads a month) | Reason recorded (rule 22) |
| 22 | 1,141 | 38 | 30.03 | Holiday demand starts | Hold |
| 23 | 1,253 | 38 | 32.97 | Budget 163 to 179 | Hold one week |
| 24 | 1,253 | 39 | 32.13 | Two weeks: 224 ÷ 2 = 112, above 60.48 | Step back (incident 24) |
| 25 | 1,141 | 36 | 31.69 | Back at 163 | Hold |
| 26 | 1,141 | 35 | 32.60 | Cost drifting up with seasonal competition | Quarterly review planned |

Sources: F224, F637, F670–F672

**Narratives of the six incidents.**

*Week 5: the high day (incident 11).* Wednesday spent USD 287, 1.94 times the USD 148 budget, and the owner phoned. For most campaigns a day may reach 2 times the average by design, and the month's total was inside 148 × 30.4 = USD 4,499. Nothing was changed. [M] (why: [04-bidding-budget, 2.11](04-bidding-budget.md))

Sources: F223, F427, F637

*Week 7: the upload (incident 4).* The CRM export had no time zone, so 38% of rows read as before the click and were rejected; the diagnostics grade fell below Good (62% valid is under 70%). The Results file named the reason; a time zone was added and the next upload passed. [M] (why: [02-signals, 2.10](02-signals.md))

Sources: F567, F673–F675

*Weeks 9 to 14: the goal (bad decision, incident 22).* At week 8 the measured rates were 42% qualified and 20% signed (value per lead 0.42 × 0.2 × 720 = USD 60.48), and 140 leads in 4 weeks at 42% gives about 59 qualified a month, well over the 15. The right move, a new campaign with the qualified-lead goal (Target CPA USD 71, lead cost 30 ÷ the measured 0.42), was made in week 9: changing the goal of a live campaign is a common mistake that causes the biggest learning reset, and the pages suggest starting a new campaign with the new goal. [M] (why: [04-bidding-budget, 2.5](04-bidding-budget.md)) In week 12 the owner, wanting "only contracts", changed the live campaign's goal to signed contracts: about 15 a month, with a delay of weeks. Spend fell to 770 and leads to 17. The review found the change in Change history; the goal went back on Monday of week 13. Weeks 12 to 14 earned 17 × 60.48 − 770 + 24 × 60.48 − 888 + 31 × 60.48 − 987 = USD 1,710 against 3 × 1,081 = USD 3,243 for three normal weeks (35 leads × 60.48 − 1,036): a loss of USD 1,533. Rules 2 and 11.

Sources: F115, F670, F676

*Week 14: the lag (incident 15).* Qualified leads reach the account 3 to 10 days after the click, so the last 7 days showed 6 qualified leads against a usual 15 (35 leads × 42%). The owner waited; the number filled in. No edit. [M] (why: [11-diagnostics, 2.8](11-diagnostics.md); [24-reporting, 2.8](24-reporting.md))

Sources: F525

*Week 18: AdsBot (incident 7).* A site migration set robots.txt to block crawlers; the ads were disapproved for the destination. The daily check saw spend stop on Wednesday; robots.txt was corrected on Thursday, and review took one business day. Spend 632, leads 20.

Sources: F677–F679

*Week 20: the card (incident 8).* The only card expired; ads stopped Wednesday and Thursday (815 spent, 26 leads). A backup card was added the same day. [M] (why: [25-admin-billing, 2.4](25-admin-billing.md))

Sources: F459, F680

**What the cleaning company's six months added up to.** Value per lead 60.48 throughout (measured in week 8; the first eight weeks only assumed).

| Weeks | Spend | Leads | Cost per lead | Margin (leads × 60.48 − spend) |
|---|---|---|---|---|
| 1–4 | 4,144 | 112 | 37.00 | +2,630 |
| 5–8 | 4,144 | 140 | 29.60 | +4,323 |
| 9–12 | 3,878 | 117 | 33.15 | +3,198 |
| 13–16 | 4,052 | 127 | 31.91 | +3,629 |
| 17–20 | 3,729 | 122 | 30.57 | +3,650 |
| 21–25 | 5,929 | 188 | 31.54 | +5,441 |
| 26 | 1,141 | 35 | 32.60 | +976 |
| **26 weeks** | **27,017** | **841** | **32.12** | **+23,847** |

Check: 841 × 60.48 = USD 50,864; 50,864 − 27,017 = USD 23,847. The margin is expected gross profit; contracts signed later are not in it. The cost per lead never beat the USD 30 target on average (32.12), and the largest avoidable loss is the goal change: USD 1,533, 6.4% of the margin. [I]

#### Project 3: the fitness app (App)

**Starting point.** (All figures invented [I].) Subscription app, 7-day free trial; trial-to-paid 35%; first-year net revenue per paying user USD 60; value per trial 0.35 × 60 = USD 21 (break-even), target USD 12. Budget USD 15,000 a month, so USD 493 a day (USD 3,451 a week; monthly limit 493 × 30.4 = USD 14,987). About 60% of installs on iOS, so the budget splits 60% iOS (USD 296 a day) and 40% Android (USD 197). Tree A (2.4) chooses two App campaigns for installs, one per operating system, with the goal set to in-app actions on the trial start event and Target CPA USD 14 in both (17% above the USD 12 target; the first review at day 14 and at least 100 conversions); paid subscription stays secondary, and the partner and the Firebase SDK are both live. The owner expects 493 ÷ 12 = 41 trials a day at target, far above the 10 users a day the pages ask. Tree A also asks (check A10.4) for the iOS conversion value schema and on-device measurement before launch; in this project that step was skipped, which is the first mistake of the story below. "Results" are trials counted by the subscription back end.

| Week | Spend (USD) | Trials | Cost per trial (USD) | Key event | Decision and rule |
|---|---|---|---|---|---|
| 1 | 3,451 | 190 (133 reported) | 18.16 (25.95) | Launch; iOS reports only 47 of 104 trials | Faults only |
| 2 | 3,451 | 230 (180 reported) | 15.00 (19.17) | iOS reported 76, Android 104; iOS looks 27.26 against 13.26 | Owner decides to pause iOS |
| 3 | 3,451 | 150 | 23.01 | iOS paused Monday; Android given all USD 493 | Bad decision (incident 20; rule 1) |
| 4 | 3,451 | 165 | 20.92 | Android saturating | Back-end check scheduled |
| 5 | 3,451 | 170 (128 reported) | 20.30 (26.96) | Reconciliation: iOS true 126 against 76 reported; iOS restarted Monday | Reverse (rule 1); new learning |
| 6 | 3,451 | 225 (190 reported) | 15.34 (18.16) | Conversion value schema and on-device measurement live | Hold |
| 7 | 3,451 | 235 (212 reported) | 14.69 (16.28) | Reported gap narrowing | Hold |
| 8 | 3,451 | 240 (228 reported) | 14.38 (15.14) | Stable; Target CPA USD 14 (set at launch) held against 14.38 achieved | Hold; no tighter target yet (Tree A7) |
| 9 | 3,969 | 262 | 15.15 | Budget 493 to 567 (+15%) after one clean week; marginal 518 ÷ 22 = 23.55 | Hold one more week (rule 8) |
| 10 | 3,969 | 270 | 14.70 | Two weeks: 1,036 ÷ 52 = 19.92, under 21 | Keep 567, no more steps (rule 8) |
| 11 | 3,969 | 268 | 14.81 | Image assets with "Install" overlay disapproved | Replace images (incident 7) |
| 12 | 3,540 | 215 (120 reported) | 16.47 (29.50) | Release renames the trial event on Android; 4 days lost | Data exclusion, fix event (incident 1; rule 9) |
| 13 | 3,969 | 250 | 15.88 | Recovering | Hold |
| 14 | 3,969 | 262 | 15.15 | Monthly check: partner 15% below Google Ads | Windows aligned (incident 21) |
| 15 | 3,969 | 266 | 14.92 | Stable | Hold; plan study |
| 16 | 3,969 | 264 | 15.03 | Geo study configured: 70% of geos treated | Rule 22 |
| 17–22 | 2,778 each | 203 each | 13.68 | Study running (6 weeks); control geos have no ads | No edits; read cost per trial with care |
| 23 | 3,969 | 258 | 15.38 | Study ended; ads back in all geos; incremental cost 20.20 | Learning in control geos |
| 24 | 3,780 | 250 | 15.12 | Target CPA 14 to 12.6 (−10%) | Rule 7 |
| 25 | 3,650 | 246 | 14.84 | Spend below budget at the tighter target | Hold |
| 26 | 3,640 | 250 | 14.56 | New Year plan drafted | Phase 9 starts |

Sources: F273, F322, F681

**Narratives of the incidents.**

*Weeks 1 to 5: iOS (bad decision, incidents 20 and 1).* In week 1 iOS counted 47 of 104 true trials and in week 2 76 of 126 true. With 2,072 of the spend on iOS (296 a day), reported iOS cost per trial was 2,072 ÷ 76 = USD 27.26 against 1,379 ÷ 104 = 13.26 on Android. The owner paused iOS and moved the whole USD 493 to Android, where more budget bought trials at a worsening price (150 trials for 3,451: USD 23.01). The back-end reconciliation in week 4 showed 126 true iOS trials. iOS was restarted in week 5 (pausing and resuming starts learning, so week 5 gave only 170) and the schema and on-device measurement went live in week 6. Cost: 2 × 230 − (150 + 165) = 145 trials in weeks 3 and 4, plus 230 − 170 = 60 in week 5: 205 trials, 205 × 21 = USD 4,305 of value at unchanged spend. [M] [I] (why: [09-app, 2.7](09-app.md))

Sources: F642

*Weeks 9 and 10: the budget step.* A +15% step (493 to 567) in week 9 bought 22 more trials for USD 518 more (USD 23.55 each, above 21). Two weeks later the figure was 1,036 ÷ 52 = 19.92, under break-even, so the step was kept and no further steps were taken.

*Week 11 to 12: assets and the event.* Image assets with the word "Install" laid over them were disapproved; other assets kept serving, and the images were replaced (not all assets were paused; that other assets keep serving is our reading, [I]). In week 12 an app release renamed the trial event on Android; for four days no Android trial was recorded (reported 120 against 215 true) and bids fell (spend 3,540). The daily check saw no Android trials recorded; the event name was restored, a data exclusion covered the outage, and Target CPA was left alone. [M] (why: [04-bidding-budget, 2.8](04-bidding-budget.md); [02-signals, 2.18](02-signals.md))

Sources: F560, F682

*Week 14: three counters (incident 21).* The attribution partner showed about 15% fewer trials than Google Ads. Windows differed; aligning them is not mandatory but reduces gaps, and Google counts modeled conversions the partner does not receive. The back end remained the judge. [M] (why: [09-app, 2.7](09-app.md); [10-measurement, 2.5](10-measurement.md))

Sources: F660, F662

*Weeks 16 to 23: the lift study (incident 25).* A geo-based Conversion Lift study (app campaigns may use geo studies on both iOS and Android; one country; that no personal data is needed is our reading, [I]) ran for 6 weeks with 70% of geos treated. Before the study the account made 262 trials a week, 183.4 in treated and 78.6 in control geos. Treated geos made 1,100 trials on USD 16,668 (6 × 2,778). Control geos, without ads, made 118 (above the 65 minimum; treatment 1,100 is above 150). Scaled 70 ÷ 30, the control implies 118 × 70 ÷ 30 = 275 treated-geo trials without ads, so 825 were incremental (75%). Attributed cost per trial 16,668 ÷ 1,100 = USD 15.15; incremental 16,668 ÷ 825 = USD 20.20, just under break-even 21. Certainty of lift was 85% (a good chance). The test itself cost almost nothing: 354 trials not made (about 472 − 118) are worth 354 × 21 = 7,434 against 7,144 not spent (0.3 × 3,969 × 6): USD 290. The decision was to tighten Target CPA by 10% (14 to 12.6; Tree A7 allows steps up to 20% after at least 100 conversions), the result in week 26 (spend 3,640 for 250 trials, USD 14.56). [M] [I] (why: [10-measurement, 2.6](10-measurement.md); [09-app, 2.3](09-app.md))

Sources: F300, F508, F511, F683

**What the app's six months added up to.**

| Weeks | Spend | Trials | Cost per trial | Margin (trials × 21 − spend) |
|---|---|---|---|---|
| 1–4 | 13,804 | 735 | 18.78 | +1,631 |
| 5–8 | 13,804 | 870 | 15.87 | +4,466 |
| 9–12 | 15,447 | 1,015 | 15.22 | +5,868 |
| 13–16 | 15,876 | 1,042 | 15.24 | +6,006 |
| 17–22 (study) | 16,668 | 1,218 | 13.68 | +8,910 |
| 23–26 | 15,039 | 1,004 | 14.98 | +6,045 |
| **26 weeks** | **90,638** | **5,884** | **15.40** | **+32,926** |

Check: 5,884 × 21 = USD 123,564; 123,564 − 90,638 = USD 32,926. The study weeks look cheap (13.68) only because 30% of geos got no ads but still produced 118 organic trials; read that block as a different kind of week. The cost per trial never reached the USD 12 target; the largest avoidable loss was the iOS pause (USD 4,305, 13% of the margin). [I]

### 2.11 Rules that keep a project smooth

Twenty-eight rules, ordered by how much money they saved or would have saved in the three simulated projects, then by how often the problem appears. [I] Numbers are the ones used in [2.7](#27-the-project-in-phases) to [2.10](#210-three-simulated-six-month-projects).

1. **Do not pause or re-bid iOS because of iOS in-app counts until the measurement set-up is finished; judge it by the back end.** The app lost USD 4,305 of value. [I] The pages describe iOS reporting as aggregated, delayed and limited to 64 values [M] but give no rule on pausing. ([09-app, 2.7](09-app.md))
2. **Never edit the goal of a live campaign; start a new campaign with the new goal.** Changing the goal of a live campaign is a common mistake that causes the biggest learning reset, and the pages suggest a new campaign with the new goal [M]; the cleaning company lost USD 1,533. ([04-bidding-budget, 2.5](04-bidding-budget.md))
3. **Re-run the acceptance tests after every site, checkout, tag or app release.** Both the shop's tag loss and the app's event rename came from releases. [I] ([12-playbooks, 2.1](12-playbooks.md))
4. **Reconcile Conversions with the outside record every week and do not act on a week where the ratio moved.** [I] ([10-measurement, 2.5](10-measurement.md))
5. **Set the first target relaxed against your own history (ROAS at or below, CPA at or above) and never so that it implies a loss.** [M] [I] ([04-bidding-budget, 2.3 to 2.5](04-bidding-budget.md))
6. **Make no edit for 2 weeks after a launch or restart, and never pause and resume to reset.** Learning lasts up to 7 days; about 50 conversions are needed. [M] ([12-playbooks, 2.7](12-playbooks.md); [04-bidding-budget, 2.11](04-bidding-budget.md))
7. **Move a budget or target one step (about 5 to 15%), then wait a week or one to two conversion cycles.** The pages differ on step size (5 to 10%, 15% a week; bid changes at most 20% per change); the overlap is our reading [M] [I]. ([04-bidding-budget, 2.11](04-bidding-budget.md))
8. **Judge every step by two-week marginal cost (extra spend ÷ extra results) against break-even.** The shop's step cost USD 96 net. [I] ([04-bidding-budget, 2.11](04-bidding-budget.md))
9. **Apply a data exclusion as soon as a conversion outage is identified, starting earlier by the conversion delay.** Do not backfill and do not remove it. [M] ([04-bidding-budget, 2.8](04-bidding-budget.md))
10. **Never read the last few days; compare complete days only.** Conversions are dated to the ad interaction (one page says the click, another the impression), so the newest days are often incomplete. [M] ([11-diagnostics, 2.8](11-diagnostics.md); [24-reporting, 2.8](24-reporting.md))
11. **Bid on one funnel stage with at least 15 conversions in 30 days and a short delay.** [M] ([04-bidding-budget, 2.5](04-bidding-budget.md))
12. **Upload offline conversions daily, with a time zone, within 90 days (63 for enhanced conversions for leads), and read the Results file.** [M] ([02-signals, 2.10](02-signals.md))
13. **Add brand exclusions to Performance Max [M]; keep brand terms in Search with exact-match keywords [I]; avoid Shopping and Performance Max on the same products [M].** Brand exclusions stop cross-channel campaigns taking brand traffic that should go to Search. ([03-campaign-structure, 2.2 and 2.3](03-campaign-structure.md); [12-playbooks, 2.3](12-playbooks.md))
14. **Check Merchant Center issues daily and treat every feed change as an edit with a test.** [I] The pages give diagnostics, issue meanings and wait times [M] but no daily check or test rule. ([07-catalog-commerce, 2.7](07-catalog-commerce.md))
15. **One tag per event, and a transaction ID on every purchase.** Avoid double tagging, which causes duplicate reporting [M]; Google recommends a transaction ID on purchases to avoid double counting [M]; "one tag per event" as a rule is ours [I]. ([02-signals, 2.6](02-signals.md))
16. **Test robots.txt for AdsBot and re-read ad rules at every site release.** [M] ([13-policy-privacy, 2.2](13-policy-privacy.md))
17. **Keep a backup payment method and read billing notices weekly.** The backup method is charged only when the primary is declined, and ads may stop if both fail [M]; the weekly reading is our habit, since payment alerts update throughout the day and no page sets a weekly check [I]. ([25-admin-billing, 2.4](25-admin-billing.md))
18. **Plan known events: a seasonality adjustment at least 2 business days ahead, for changes expected for 1 to 7 days; new campaigns and ads 48 hours ahead; no structure edits in the last fortnight [I].** The first two are stated [M]; the fortnight freeze is our rule. ([04-bidding-budget, 2.8 and 2.11](04-bidding-budget.md); [12-playbooks, 2.7](12-playbooks.md))
19. **Compare the daily budget with the platform's multiple of the target (10 times the target CPA for Smart Bidding with Target CPA or Target ROAS and for Demand Gen; 15 times for app campaigns for engagement) [M] and plan slower learning if you fall short [I].** ([04-bidding-budget, 2.3](04-bidding-budget.md))
20. **For most campaigns a day may reach twice the daily budget; read the month against daily budget × 30.4.** [M] ([04-bidding-budget, 2.11](04-bidding-budget.md))
21. **Fix, then appeal once; wait 24 hours between appeals (an ad can be appealed up to 3 times); one suspension appeal at a time, at most 3 a week for the account.** [M] ([13-policy-privacy, 2.2](13-policy-privacy.md); [25-admin-billing, 2.13](25-admin-billing.md))
22. **Run a lift study only when feasibility is not Low (Google does not recommend a study at Low) [M]; compare incremental cost with break-even, not with the attributed target [I].** The pages give no break-even rule, and a warning against comparing incremental CPA with an attribution-based target is our reading, [I]. ([10-measurement, 2.6](10-measurement.md))
23. **Replace low-performing assets after 3 to 4 weeks [M], in batches [I]; add, do not delete; never pause all assets of a group [M].** ([06-creative, 2.8](06-creative.md); [12-playbooks, 2.10](12-playbooks.md))
24. **Judge a strategy at the level it optimises, not by segments inside a campaign.** [M] ([04-bidding-budget, 2.5](04-bidding-budget.md))
25. **Use Google's own tools first: Explanations, custom notifications and Change history.** [M] ([11-diagnostics, 2.8](11-diagnostics.md))
26. **Treat a recommendation as a suggestion with a decision; the optimization score does not have to reach 100% [M].** An applied recommendation can be undone from Change history for 30 days. [M] ([12-playbooks, 2.8](12-playbooks.md); [11-diagnostics, 2.1 and 2.8](11-diagnostics.md))
27. **Log every change with its trigger, expected result and review date.** [I] ([12-playbooks, 2.8](12-playbooks.md))
28. **Every quarter recompute break-even and target from measured rates, not assumed ones.** The cleaning company's value per lead fell from USD 72 to USD 60.48. [I] ([08-leads, 2.10](08-leads.md))

Sources: F29, F43, F50, F53, F73, F77, F79, F84–F86, F113, F115, F121, F126, F131, F135, F138, F193, F202, F224, F282, F416, F440, F447, F458, F482, F488, F491, F497, F507, F525, F550, F571, F588, F597, F608, F627, F642, F655, F671, F674, F677, F680, F684–F707

## 3. Practitioner evidence

Structures and thresholds that practitioners and trade press describe for this platform, reused from the evidence blocks of modules 03, 04 and 12. All are [P]: one vendor blog, one trade-press site and a few single accounts, none a controlled test. The platform's own rules take precedence wherever the two differ.

| Structure or threshold | Who and when | Data and conditions | How it relates to the platform's guidance and to this module |
|---|---|---|---|
| Target ROAS for shops, Target CPA for leads | Vendor author (groas), November 2025 [P] | 312 accounts and USD 23.4 million over 22 months; e-commerce 31% better ROAS on Target ROAS (43 and 47 accounts); lead generation 20% lower acquisition cost on Target CPA (52 and 39 accounts); author sells a bidding tool | Fits the platform's split (values for Target ROAS; equal weights for Target CPA); the figures are the vendor's ([04, section 3](04-bidding-budget.md)). Used for the order of bid goals in the projects |
| Budget of 3 to 5 times the target CPA | Vendor article, November 2025 [P] | Opinion; region not stated | The platform gives 10 times for general Smart Bidding and Demand Gen and 15 for app engagement; phase 0 uses the platform's figures ([04, section 3](04-bidding-budget.md)) |
| Start targets 10 to 15% better than current; first week 30 to 40% worse | Same vendor, November 2025 [P] | Opinion, no sample; the two figures differ within the article | The platform gives no ratio; phase 0 step 6 uses the first-week loss as a planning figure, with the shop's own week 1 ([04, section 3](04-bidding-budget.md)) |
| A Target ROAS of 4.5 cut budget use to 67%; 3.8 restored full spend | Same vendor, one retailer, holiday period [P] | One account | Matches the platform's warning that a target set too high limits traffic; the shop's week 10 repeats the pattern with an invented 400% ([04, 2.4 and section 3](04-bidding-budget.md)) |
| At least 50 conversions a month before Target ROAS; wait 21 to 28 days | Same vendor [P] | Opinion | Stricter than the platform's 15 in 30 days for Search and Shopping, and equal to the platform's 50 conversions a week for judging, which is a weekly figure against this monthly one; used in phase 5 as the judging figure ([04, 2.4](04-bidding-budget.md)) |
| Merging similar campaigns needs little learning | Google search ads product manager as reported by PPC Land, February 2026 (page dated 23 September 2026) [P] | Trade-press report of a statement | The help pages say a copy starts learning; merging is a different action. The quarterly structure review relies on it only as an option ([12, section 3](12-playbooks.md)) |

## 4. Field hypotheses (untested)

Each item is a hypothesis with a test you could run inside one of the three projects. None is a rule here.

### 4.1 Creator videos and social posts [S]

| Hypothesis | Source | Test inside a project |
|---|---|---|
| A call-from-ads action should be primary, count one per click and use data-driven attribution | Creator video on call and lead-form tracking, via the research assistant [S] ([12, section 4](12-playbooks.md)) | Cleaning company, weeks 2 to 3: create the action that way and compare the count with the call log for two weeks |
| Standard Shopping and Performance Max on the same products at equal Target ROAS cannibalise each other | Creator video on an e-commerce audit [S] ([12, section 4](12-playbooks.md)) | Shop: in an experiment with a traffic split, compare total conversion value with and without Standard Shopping |
| Budget-limited Target CPA and Target ROAS campaigns landed closer to target after the 17 August 2026 update (rollout finished 27 August 2026); a 14-day hold follows | Creator videos on the update [S] ([04, section 4](04-bidding-budget.md)) | Shop weeks 13 to 14: note cost per purchase on the budget step for the 14 days after any step; the help pages do not state a hold |
| Lead businesses do better on Maximize conversion value with Target ROAS than on Target CPA | Creator video on bid strategies [S] ([04, section 4](04-bidding-budget.md)) | Cleaning company after week 15: a 4 to 6 week experiment with stage values against Target CPA |

### 4.2 AI-assistant answers [A]

| Hypothesis | Source | Test inside a project |
|---|---|---|
| The Learning label often clears in 3 to 4 days (the pages give 7 as the maximum) | Google advisor answer [A] ([04, section 4](04-bidding-budget.md)) | Record launch, restart and clear dates in the change log of all three projects |
| Budget, target, creative and location edits do not restart learning | Google advisor answer [A] ([04, section 4](04-bidding-budget.md)) | Shop week 13: note whether the status shows Learning after the budget step |
| Evaluate over 30 days leaving out recent days within the conversion lag | Google advisor answer [A] ([04, section 4](04-bidding-budget.md)) | Cleaning company weeks 14 to 15: compare a 7-day and a lag-adjusted view of qualified leads |

## 5. What is not known

Where the platform's pages do not settle a point, the tree or phase had to decide. Each choice below is [I].

- **A conversion count at which to start Target CPA or Target ROAS.** The pages give 15 in 30 days (Search, Shopping), 30 or 50 for judging, 10 a day or 300 in 30 days (app Target ROAS), but no single start figure. Choice: bid on the stage with at least 15 a month, judge at 30 or 50. ([04, section 5](04-bidding-budget.md))
- **The size of a "relaxed" first target.** Google gives about 20% below history for ROAS and no percentage for CPA. Choice: relaxed by a few percent up to about 10%, never below break-even (shop Target ROAS 250%, 3.5% under the 259% achieved; app Target CPA USD 14, 17% above the USD 12 target). ([04, section 5](04-bidding-budget.md))
- **Which step size governs.** Pages give 5 to 10%, 15% a week and 20%. Choice: about 10% a week. ([04, section 5](04-bidding-budget.md))
- **What restarts learning.** The pages disagree (the Smart Bidding learning page says budget changes never trigger the Learning status; the geo experiments page gives a 20% rule for geo experiment campaigns; Demand Gen differs again). Choice: treat a goal change, a bid strategy change, a copy, a pause and a budget change over 20% as restarts. ([01, 2.5](01-system-model.md); [12, 2.7](12-playbooks.md); [04, section 5](04-bidding-budget.md))
- **How long to report values before Target ROAS** (3 weeks or 1 to 2 cycles against 4 weeks or 3 cycles). Choice: the longer. ([04, section 5](04-bidding-budget.md))
- **An acceptable gap between Google Ads and the outside record.** No page sets one. Choice: write the ratio at phase 5 and watch its trend. ([10, section 5](10-measurement.md))
- **Whether a lift study is feasible at a given volume.** Pages give minimums (150 and 65 conversions; for a user-based study 1,000 observed conversions a month and USD 5,000) but no volume rule for a geo-based study. Choice: read the feasibility status; Low means do not run. ([10, section 5](10-measurement.md))
- **Which of two upload windows applies** (90 days by GCLID, 63 for enhanced conversions for leads). Choice: plan for 63 when that route is used. ([02, 2.10](02-signals.md))
- **The effect of the August 17, 2026 update (rollout finished August 27, 2026) and the conversion-cycle length.** Not published. Choice: no automatic action; review budget-limited campaigns that beat targets. ([04, section 5](04-bidding-budget.md); [11, section 5](11-diagnostics.md))

## 6. Check yourself

1. The shop sets Target ROAS at 400% after four weeks at 259%. What should you expect and what do you do?
2. A cleaning company wants to bid on signed contracts: 15 a month with a delay of weeks. What does the platform's rule say, and what do you do?
3. A day's spend is USD 287 on a USD 148 daily budget. Is something wrong, and what is the monthly limit?
4. The tag is lost for three days from Wednesday 7 October and the conversion delay is 2 days. Which dates does the data exclusion cover?
5. Reported iOS trials are 76 and back-end iOS trials 126. What is the reported to true ratio and what should you not do?
6. Over two weeks a budget step adds USD 420 of spend and 9 purchases. Break-even is USD 36. Keep it?
7. Why is a lift study not run for the cleaning company?
8. A feed price mismatch is fixed on Tuesday. When will products be back?
9. A study gives treated trials 1,100, control trials 118 (70% treated, 30% control) and treated spend USD 16,668. What is the incremental cost per trial?
10. Which comes first when results drop: the bid strategy or the tag?

<details>
<summary>Answers</summary>

1. Spend falls (a target set too high limits traffic), as in week 10 (490 against 888 planned from Monday to Wednesday); set it back to about the achieved level (250%) in one step and wait 1 to 2 conversion cycles. The cost was USD 260. (rule 5; [04, 2.4](04-bidding-budget.md))
2. Pick one stage with at least 15 conversions in 30 days and a short delay; signed contracts sit at the edge with a long delay. Use qualified leads, in a new campaign, not by editing the live one. (rules 2 and 11; [04, 2.5](04-bidding-budget.md))
3. Nothing is wrong: for most campaigns a day can reach 2 times the average. The monthly limit is 148 × 30.4 = USD 4,499. (rule 20; [04, 2.11](04-bidding-budget.md))
4. Monday 5 October (7 October minus the 2-day delay) to Friday 9 October. The exclusion works on click dates, not conversion dates. (rule 9; [04, 2.8](04-bidding-budget.md))
5. 76 ÷ 126 = 60%. Do not pause or re-bid iOS until measurement is complete; judge by the back end. (rule 1; [09, 2.7](09-app.md))
6. 420 ÷ 9 = USD 46.67, above USD 36: step back. (rule 8)
7. About 150 leads a month cannot reach the 150 treated plus 65 control conversions a study needs in a few weeks, and a user-based study needs 1,000 observed conversions a month. (rule 22; [10, 2.6](10-measurement.md))
8. Re-crawl corrections take 24 to 48 hours, store data 24 to 72 hours, product status up to 3 to 5 business days. (rule 14; [07, 2.4 and 2.7](07-catalog-commerce.md))
9. Counterfactual = 118 × 70 ÷ 30 = 275; incremental = 1,100 − 275 = 825; 16,668 ÷ 825 = USD 20.20. (rule 22; [10, 2.6](10-measurement.md))
10. The tag comes before the bid strategy: the bid strategy (learning) is last. The order is: is the drop real (complete days, Explanations), then payment, status, feed, budget, location, targeting, competition, then the tag (measurement), your own changes and learning. ([12, 2.10](12-playbooks.md); [11, 2.8](11-diagnostics.md))

</details>

## 7. Connects to

- [00-foundations](00-foundations.md): break-even and the limits of what is known (phase 0).
- [01-system-model](01-system-model.md): the auction and delivery behind budgets and Learning.
- [02-signals](02-signals.md): tags, enhanced conversions, transaction IDs and offline imports (phase 1; incidents 1 to 4).
- [03-campaign-structure](03-campaign-structure.md): campaign types, priority between campaigns, brand exclusions, consolidation.
- [04-bidding-budget](04-bidding-budget.md): strategies, targets, budgets, data exclusions, seasonality adjustments.
- [05-audiences](05-audiences.md), [06-creative](06-creative.md): signals, lists and assets used in phases 3 and 6.
- [07-catalog-commerce](07-catalog-commerce.md), [08-leads](08-leads.md), [09-app](09-app.md): the three businesses.
- [10-measurement](10-measurement.md): reconciliation and lift studies (phase 8).
- [11-diagnostics](11-diagnostics.md), [12-playbooks](12-playbooks.md): statuses, the order of diagnosis, launch and review procedures.
- [13-policy-privacy](13-policy-privacy.md), [25-admin-billing](25-admin-billing.md): disapprovals, suspensions, payments.
- [24-reporting](24-reporting.md): lag, discrepancies and scheduled reports.
- [20-awareness-reach](20-awareness-reach.md), [22-placements-brand-safety](22-placements-brand-safety.md): awareness and placement controls when a project adds them.
- [15-sources-changelog](15-sources-changelog.md): dated platform changes for the monthly check.
- [reference/limits](reference/limits.md), [reference/settings](reference/settings.md) and [reference/search-matching](reference/search-matching.md): every limit, default and matching rule the steps rely on, with the pages that state them.
- [maths/README](maths/README.md): the sums behind the steps: [bid-strategies](maths/bid-strategies.md), [learning-data-volume](maths/learning-data-volume.md), [ad-rank-pacing](maths/ad-rank-pacing.md), [attribution](maths/attribution.md), [lift-tests](maths/lift-tests.md), [meridian-mmm](maths/meridian-mmm.md) and [ranking-stack](maths/ranking-stack.md).
- [task-index](task-index.md): find the page for a work question.

## 8. Changelog

What changed in this module after its first check, newest first. F numbers are resolved in `research/source-maps/17-project-runbook.json`.

| Date | What changed | Where |
|---|---|---|
| 2026-12-23 | Each incident playbook now begins with a heading with the same words as its former bold line, so it can be opened and linked on its own. No text or fact changed | 2.9 |
| 2026-12-18 | Runbook freshness pass: the 20% budget rule is now given as the geo experiments page's rule next to the Smart Bidding page that says budget changes never trigger Learning (tree A node A7, incidents 12 and 22, section 5); the lift-study minimums name 1,000 observed conversions a month and USD 5,000 for a user-based study and say a geo study gives no number (phase 8, section 5, quiz 7); the Target CPA and Target ROAS names from June 2026 and the AI Max upgrade from September 2026 are noted; pointers to the limits, settings, search-matching, maths and task-index pages added | 2.1, 2.2, 2.7 phase 8, 2.9, 2.11, 5, 7 |
| 2026-12-17 | Card G-14: the order for diagnosing a drop in results, named in incident 14, in the 2.9 introduction and in quiz answer 10, now follows the one order shared with 11, 2.8 and 12, 2.10 (it was the old order of 12), and incident 14 names the tracking shortcut of 11, Step 6. Incident 14's likely causes follow it too. The decision trees were also published as data files in `trees/`; no tree text changed | 2.9, 6 |
| 2026-12-16 | Added a Sources line (F numbers) to each tree node, tree part, phase, cadence part, incident, project paragraph and the rules list that rests on a platform fact, and a source map of 707 facts that were already in the library. A list covers the whole block above it, not one sentence. The templates, the week-by-week tables and the closing tables of the three projects hold only our own design and invented arithmetic and have no Sources line | 2 |
| 2026-12-16 | Statements that no recorded fact supports are now marked `[I]` or "our reading" instead of `[M]`: for example the Ad Rank rule between Performance Max and Standard Shopping, that "Ad strength is a checklist", the lost impression share (budget) signal for a budget limit, the weekly pace of adding negatives, the per-system split of App campaigns, "only trial start primary", the 3 to 10 day lag of qualified-lead uploads and the "no page gives a minimum" claims | 2.1 to 2.11 |
| 2026-12-16 | The limited-by-budget bidding update was written as "starting August 17, 2026". It began on that date and Google finished the global rollout on 27 August 2026 ([Google answer 17125145](https://support.google.com/google-ads/answer/17125145?hl=en), read 2026-12-16); Google says it does not change budgets or targets automatically because of the update | 2.8 Monthly, 2.9 incident 19, 4.1, 5 |
| 2026-12-16 | The creator hypothesis and the not-known bullet about the 17 August 2026 update were in the future tense; they now say the rollout finished on 27 August 2026. The 14-day hold stays unverified | 4.1, 5 |
| 2026-12-16 | Performance Max was said to be offered only for the Sales, Leads and Local store visits and promotions goals, and the goal was said to decide the bid strategies. One page gives that list; other pages add Website traffic or no goal, and the campaign type decides which strategies are offered | 2.1 T0.1 |
| 2026-12-16 | "No page gives a minimum conversion count for Target CPA on Search" is now our reading: pages give 15 leads a month for staying on Maximize conversions and 15 to 30 conversions before a target in other settings | 2.1 T0.3 |
| 2026-12-16 | Two primary Purchase actions being a "listed common mistake", and tag-based tracking being the "default route", are our reading: Google says to keep one primary Purchase action, and tag-based tracking is one of two set-up routes | 2.2 S1, S2 |
| 2026-12-16 | The 50 conversions a week figure is stated for Target ROAS only, not for all value bidding; "up to 20 images" is an asset-group figure on one page and others say 15 | 2.2 S6, S8 |
| 2026-12-16 | The lead form asset needs delivery by CRM webhook, email notification or download, and terms-of-service acceptance before the first form goes live, with a policy review after some edits (earlier: a webhook and a form approval). New outcome actions are promoted after the longer of the conversion cycles or 4 weeks, and "2 to 3 weeks as secondary" is Google's advice for the enhanced conversions for leads action | 2.3 L2, L3 |
| 2026-12-16 | "No page gives a lead-specific Performance Max set-up, no keyword control" is now our reading: pages list lead goals for Performance Max and allow lead forms there. Pay-per-lead names calls and messages "such as" valid leads, so "fixed to calls and messages" and "forms do not count" are our reading | 2.3 L5, 2.5 C5 |
| 2026-12-16 | "No percentage is published" for a first Target CPA was wrong: pages give 20% above the observed CPA for in-app events and within 15% of historical performance when adjusting a target | 2.3 L7 |
| 2026-12-16 | App campaigns: the 10-users-a-day rule is for using an in-app action for App campaign optimization (the pages do not name tCPA there); wbraid is tied to iOS conversions, not web; only major geographic changes are to be avoided while learning; the 14 days is for evaluating after 1 to 2 conversion cycles | 2.4 A3, A4, A6, A9, A10 |
| 2026-12-16 | The call route "calls to a number on your site" no longer lists a verified domain, which no fact states | 2.5 C2 |
| 2026-12-16 | "Silently optimises toward the default" lost "silently"; the portfolio bid strategy row now lists Search, Display and Shopping; Customer Match lists are no longer "uploaded once" (the 100 active users rule applies to lists uploaded or refreshed on or after 1 February 2024); only Performance Max is stated to optimise for the next dollar; budget steps between objectives are 5 to 10%, never above 15% a week | 2.6 |
| 2026-12-16 | "Change a target by about 20% at most" is our rule: the 20% and a week between changes apply to bids, and one page says CPA and ROAS targets can be changed as often as you like | 2.7 Phase 7 |
| 2026-12-16 | "The platform sets no acceptable gap" between Google Ads and the outside record was wrong: one page says to contact Support when the gap is above 15 to 20%. The quarterly claim that fewer, larger campaigns perform better is limited to Target ROAS, and the pages do give budget multiples | 2.8 Monthly, Quarterly |
