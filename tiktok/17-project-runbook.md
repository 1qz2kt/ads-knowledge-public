# 17 — Running a full project: decision trees, campaign structure and runbook

Verified on: 2026-12-06 (2027 API dates and event deduplication: 2026-12-17) · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-18 (runbook freshness: stale steps corrected against modules 00, 01, 04, 06, 07, 09, 10 and 12; pointers to the limits, settings, maths and task-index pages; see the changelog) · earlier: 2026-12-17 (one section pointer updated and one summary node marked as such; the 2027 API dates and the deduplication rule restated from TikTok's developer pages)

**Where this sits:** This module comes after [12 — Playbooks](12-playbooks.md). Module 12 gives the procedure for single moments (readiness, launch, the first 14 days, the weekly review, testing, scaling); this module answers what comes before and around them: which objective, which optimization event, which goal and which structure suit a given business, and how to run the whole project for six months without surprises. It rests on the other modules: every rule names its reason, the evidence tag of that reason and the sub-section that explains it, and the Sources line under each part lists the facts behind it.
**Read first:** [00 — Foundations](00-foundations.md), [01 — How delivery works](01-system-model.md), [02 — Signals](02-signals.md), [03 — Campaign structure](03-campaign-structure.md), [04 — Bidding and budget](04-bidding-budget.md), [10 — Measurement](10-measurement.md), [11 — Diagnostics](11-diagnostics.md), [12 — Playbooks](12-playbooks.md), and the objective modules [07 — Catalog and commerce](07-catalog-commerce.md), [08 — Leads and messaging](08-leads.md) and [09 — App promotion](09-app.md).
**After this you can:**
- Choose the objective and the optimization event for a business, and test in advance whether the budget buys enough of that event for the bidding system to learn.
- Walk the Sales, Lead generation and App promotion decision trees node by node, from readiness of the data to the checks before launch, and say why each answer is right.
- Decide between an upgraded Smart+ campaign and a manual campaign, and know what the modules do and do not say about the future of manual flows.
- Decide when calls and chat conversations make sense as the result, and what can and cannot be optimized on them.
- Run several objectives in one account without the campaigns competing, with a naming convention, a change log and a budget split based on the return of the last dollar.

How to read the numbers. The three businesses in this module (a home-goods web shop, a cleaning company that sells by phone after a lead, and a subscription fitness app) and every figure about them are invented for illustration and tagged [I]; the arithmetic is shown so you can redo it with your own figures. Figures that the platform's own pages give (thresholds, step sizes, minimums) are tagged [M] and carry their scope, because a figure for one campaign type is not a figure for all. A rule that rests only on a practitioner is tagged [P], one that rests only on a creator video or post is tagged [S], and a choice made by us where the platform is silent is tagged [I] with its reasoning shown.

## 1. The idea in plain words

Three owners sit down with TikTok's ad tool on the same Monday. One sells home goods from a web shop. One runs a cleaning company that wins customers by phone. One has a fitness app with a free week. Each has a monthly budget and a feeling that "we should try TikTok".

The first thing they learn is that the tool does not start with a budget. It starts with a question: what counts as a win? For the shop it is an order. For the cleaning company it is a person who leaves a phone number. For the app it is someone who starts the free week. The tool will hunt for more of whatever win they name, so the choice of win is the most important choice they make.

The second thing is that the tool learns from repetition. A win that happens ten times a day teaches it quickly. A win that happens twice a week teaches it almost nothing. So each owner does some arithmetic before building anything: with my budget, and the price I hope to pay per win, how many wins a week will I get? The shop owner finds plenty. The cleaning-company owner finds fewer than the tool likes, and has to decide whether to accept that or choose a smaller win. The app owner finds that the iPhone half of the audience needs a minimum number of installs a day before Apple's privacy rules let any information come back.

Then come the smaller choices: automated campaign or hand-built one, one campaign or three, which audience, how many videos, which checks before spending a cent. None of these is hard alone. The danger is making them in the wrong order, or making them once and never writing down why.

So the owners decide to work from decision trees, one for each kind of business, and to keep a log of every change. When results move, they will be able to say what they changed and what they expected. The rest of this module is those trees, followed later by the calendar for six months of running them.

### Key terms used in this module

This module defines nothing new. The terms below are explained where they first matter.

- [**objective**](14-glossary.md#objective), [**optimization goal**](14-glossary.md#optimization-goal) and [**conversion location**](14-glossary.md#conversion-location): what a campaign asks the system to find, and where the result happens ([03-campaign-structure, 2.1 and 2.9](03-campaign-structure.md)).
- [**learning phase**](14-glossary.md#learning-phase) and [**scaling**](14-glossary.md#scaling): the early period of unstable results and the safe way to add spend ([01-system-model, 2.6](01-system-model.md), [04-bidding-budget, 2.8](04-bidding-budget.md)).
- [**Smart+**](14-glossary.md#smart-plus), [**campaign type**](14-glossary.md#campaign-type) and [**budget protection**](14-glossary.md#budget-protection): automated versus manual campaigns, and the automatic budget features ([03-campaign-structure, 2.2 to 2.4](03-campaign-structure.md)).
- [**TikTok Pixel**](14-glossary.md#tiktok-pixel), [**Events API**](14-glossary.md#events-api), [**event deduplication**](14-glossary.md#event-deduplication) and [**Advanced Matching**](14-glossary.md#advanced-matching): the data connection ([02-signals](02-signals.md)).
- [**catalog**](14-glossary.md#catalog), [**GMV Max**](14-glossary.md#gmv-max) and [**TikTok Shop**](14-glossary.md#tiktok-shop): product feeds and shop campaigns ([07-catalog-commerce](07-catalog-commerce.md)).
- [**Instant Form**](14-glossary.md#instant-form), [**lead quality**](14-glossary.md#lead-quality), [**CRM**](14-glossary.md#crm) and [**deep funnel optimization**](14-glossary.md#deep-funnel-optimization): the lead loop ([08-leads](08-leads.md)).
- [**mobile measurement partner**](14-glossary.md#mmp), [**SAN**](14-glossary.md#san), [**SKAN**](14-glossary.md#skan) and [**TikTok App ID**](14-glossary.md#tiktok-app-id): app measurement ([09-app](09-app.md)).
- [**Value-Based Optimization**](14-glossary.md#value-based-optimization), [**ROAS**](14-glossary.md#roas), [**Cost Cap**](14-glossary.md#cost-cap) and [**Campaign Budget Optimization**](14-glossary.md#campaign-budget-optimization): bidding and budget ([04-bidding-budget](04-bidding-budget.md)).
- [**split test**](14-glossary.md#split-test), [**incrementality**](14-glossary.md#incrementality), [**attribution window**](14-glossary.md#attribution-window) and [**weekly review**](14-glossary.md#weekly-review): measurement and routine ([10-measurement](10-measurement.md), [12-playbooks](12-playbooks.md)).

## 2. Mechanics

A decision tree here is a list of nodes. Each node is a question in bold. Under it, a table lists the conditions you may find, the choice each leads to, and the reason, written as `(why: module, section)`, linked to that module with the evidence tag of that reason in front of the link. An answer either sends you to the next node or fixes a setting. Where the platform's pages are silent the table says so and gives our own choice tagged [I] with its reasoning, or a practitioner option tagged [P] or [S]. Each tree ends with "Revisit this tree if…", the concrete evidence that should make you walk it again. Decisions for the three shared businesses are written in bold under the table of the node they belong to; module 12 holds the procedures that follow the decisions ([12, 2.1 to 2.9](12-playbooks.md)). To look up a figure or a setting, use `reference/limits.md` (every threshold, minimum, cap and time window, with the date checked) and `reference/settings.md` (where a setting sits, its choices and its default; the page warns that a language model sorted the rows and none was seen on screen). The sums behind the tests are on the pages in `maths/README.md`.

### 2.1 Tree 0: which objective or campaign type, which optimization event

Tree 0 is the first tree for every project. It has seven nodes: the business outcome (0.1), where it happens (0.2), the optimization event (0.3), the volume test (0.4), what to do when the test fails (0.5), automated or manual (0.6) and what the modules say about the future of manual flows (0.7). It ends in a campaign type and an event; Trees S, L and A (2.2 to 2.4) then fix everything else.

```
Outcome you pay for ──► 0.1 objective ──► 0.2 where the result happens (= data source)
        │
        ▼
0.3 deepest event you can measure ──► 0.4 volume test ── pass ──► 0.6 Smart+ or manual ──► Tree S / L / A
                                         │
                                       fail
                                         ▼
                      0.5 raise budget → fewer campaigns → earlier event → accept limited learning
```

**0.1 What outcome do you pay for?**

| Outcome | Objective and campaign type | Why |
|---|---|---|
| A sale on your own website | Sales, with Website as destination; the automated version is Smart+ Web | [M] Sales campaigns optimize for Website or App, and the website version defaults to the Conversion goal and needs a pixel first (why: [03-campaign-structure, 2.1](03-campaign-structure.md), [2.3](03-campaign-structure.md)) |
| A sale inside TikTok Shop | Sales with TikTok Shop as destination, which is GMV Max (branch in 2.2) | [M] Shop-destination Sales ads are created as GMV Max (why: [07-catalog-commerce, 2.6 and 2.7](07-catalog-commerce.md)) |
| A contact detail, a chat or a call | Lead generation, optimization location Instant Form, Website, TikTok Direct Messages, Instant Messaging Apps or Phone Calls | [M] (why: [08-leads, 2.1](08-leads.md)) |
| An install or an action inside an app | App promotion, type App Install or App Retargeting | [M] (why: [09-app, 2.1](09-app.md)) |
| Reach, views, clicks to a page, followers | Not in this tree: awareness and traffic objectives are in [20](20-awareness-reach.md) and [21](21-traffic-engagement.md) | [M] (why: [20-awareness-reach, 2.1](20-awareness-reach.md), [21-traffic-engagement, 2.1](21-traffic-engagement.md)) |

The platform's pages use "Sales", "Product Sales", "Web Conversions" and "Conversion" for what looks like one family and do not say how the names map; read the label in your own Ads Manager [M] (why: [03-campaign-structure, 2.1](03-campaign-structure.md)).

**Decisions.** Shop: **Sales, Website**. Cleaning company: **Lead generation**. Fitness app: **App promotion, App Install type**.

Sources: F1, F2, F3, F4, F5, F6, F7, F8, F9, F10, F11, F12, F13, F14

**0.2 Where does the result happen, and who reports it?** The system can only learn from a result it can see, so the location of the result needs a matching data source (website tracking code, app tracking code or the lead form) for the system to observe it [M] (why: [03-campaign-structure, 2.9](03-campaign-structure.md)).

| Location | Who reports the result | Build first |
|---|---|---|
| Website (sale or website form) | Pixel and Events API, with event ID for deduplication | Tree S node S1; for web forms Tree L node L2 |
| Instant Form | The form itself; no pixel event is needed | Tree L node L3 |
| TikTok Direct Messages, messaging apps | The chat, or a Messaging Partner | Section 2.5 |
| Phone calls | Not an optimizable result in the modules (section 2.5) | Section 2.5 |
| App | A mobile measurement partner, the App Events SDK or the App Events API | Tree A node A1 |
| TikTok Shop | TikTok itself (the shop is on the platform) | Branch S-Shop in 2.2 |

Sources: F15, F16, F17, F18

**0.3 Which event does the system optimize for?** Pick the deepest event on the funnel that (a) you can send reliably and (b) passes the volume test in 0.4. An event deeper than that gives the system too few examples; an event shallower than needed gives it plenty of examples of people who do not matter to you [I] (why: [01-system-model, 2.6](01-system-model.md), [09-app, 2.1](09-app.md)). The ladders for the three businesses:

| Business | Funnel ladder, shallow to deep | Value per step |
|---|---|---|
| Shop | View Content, Add to Cart, Complete Payment, Complete Payment with value | A purchase is worth USD 80 × 45% = USD 36 gross profit [I] |
| Cleaning company | Form submission, reached by phone, qualified, signed | A lead is worth 0.5 × 0.2 × 720 = USD 72 [I] |
| Fitness app | Install, Registration, Start Trial, Purchase | A trial is worth 0.35 × 60 = USD 21 [I] |

The platform's own advice for new advertisers: a new e-commerce advertiser starts with at least 3 pixel events, a first website campaign is recommended to optimize for Add to Cart, and in its worked example an advertiser moves to Complete Payment after 100 View Content events [M] (why: [03-campaign-structure, 2.9](03-campaign-structure.md)); for an app, the first event goal should be an early-funnel event such as Registration [M] (why: [09-app, 2.1](09-app.md)); for leads, deeper events are for longer funnels and need enough signal volume [M] (why: [08-leads, 2.6](08-leads.md)). For a new e-commerce web-conversion advertiser with zero Add to Cart conversions, one help page's example optimizes for View Content instead; the threshold is not stated [M] (why: [03-campaign-structure, 2.1](03-campaign-structure.md)).

Sources: F19, F20, F21, F22, F23, F24, F25

**0.4 Volume test: can the budget buy enough of this event for the bidding to learn?** The platform gives several figures. Each has its own scope; use the one that matches your campaign, not the most convenient one.

| Figure | Scope (as the pages state it) | Where |
|---|---|---|
| About 50 conversions | General auction ads: about 50 conversions within 7 days is the main sign of having passed the learning phase | [M] [01-system-model, 2.6](01-system-model.md), [12-playbooks, 2.6](12-playbooks.md) |
| At least 50 conversions in a week | Scaling conversion campaigns | [M] [01-system-model, 2.6](01-system-model.md) |
| 50 conversions | A Smart Performance Campaign, to pass without adjustments | [M] [01-system-model, 2.6](01-system-model.md) |
| About 25 results or 7 days | Where volatility usually starts to decline (Learning Phase page, June 2026); not a count for passing | [M] [01-system-model, 2.6](01-system-model.md) |
| 50 installs or 20 deeper-funnel results | A campaign budget optimization (CBO) campaign, where learning is defined at campaign level; the same count again after each campaign adjustment | [M] [01-system-model, 2.6](01-system-model.md) |
| Over 20 conversions in the first week | A Search Ads web conversion campaign | [M] [04-bidding-budget, 2.8](04-bidding-budget.md) |
| About 40 per TikTok Shop | Live shopping budgets | [M] [04-bidding-budget, 2.8](04-bidding-budget.md) |
| 25 conversions | Flights shorter than 7 days | [M] [04-bidding-budget, 2.8](04-bidding-budget.md) |
| 10 to 20 purchases | Minimum before evaluating product shopping ads | [M] [04-bidding-budget, 2.8](04-bidding-budget.md) |
| 20 attributed unique Complete Payment events with value and currency in any 7 consecutive days | Web Value-Based Optimization becomes available | [M] [04-bidding-budget, 2.3](04-bidding-budget.md) |
| More than 50 signal postbacks within 14 days (TikTok recommends this figure, F35) | Stable optimization on CRM signals; the funnel is built after 30 or more CRM events | [M] [08-leads, 2.6](08-leads.md) |
| More than 90 installs a day per campaign | iOS 14+ campaign meeting Apple's privacy threshold for in-app event postbacks | [M] [09-app, 2.6](09-app.md) |
| 9 days of spend and 10 attributed events in the past 9 days | Custom Event Optimization for apps (SDK only) | [M] [10-measurement, 2.4](10-measurement.md) |

No page says that one of these is the rule for every campaign type. [04-bidding-budget, 2.8](04-bidding-budget.md) holds one statement of the thresholds and the step sizes, the [learning-phase statistics page](maths/learning-phase-stats.md) shows what each count buys statistically, and [reference/limits.md](reference/limits.md) lists every threshold, minimum and cap with its date [I].

Budget multiples, which the platform gives per context: deep conversion campaign 10 × current CPA (or USD 200 with no CPA yet); shallow or high-funnel campaign 50 × CPA (or USD 100); install campaign 20 × CPA (or USD 200); app with an App Profile Page 20 × estimated cost per install; each ad group in a CBO campaign 5 × target CPA; lead generation 10 × expected cost per result per ad group; custom app events 10 × CPA when CPA is under USD 200; at least USD 30 a day for the ad group of a first e-commerce web campaign [M] (why: [01-system-model, 2.4](01-system-model.md), [03-campaign-structure, 2.4](03-campaign-structure.md), [04-bidding-budget, 2.5](04-bidding-budget.md), [08-leads, 2.1](08-leads.md)). For Smart+ the modules give no minimum conversions or budget; a vendor blog says 50 conversions a week and USD 20 a day [P] (why: [03-campaign-structure, 3](03-campaign-structure.md)). Our working rule where no figure is given is 50 conversions in 7 days, the same working number module 12 uses [I] (why: [12-playbooks, 2.6](12-playbooks.md)).

The test, in five lines [I]:
1. Cost per event: use the target cost per result; then repeat with 1.5 × the target as the pessimistic case.
2. Events in 7 days = 7 × daily budget ÷ cost per event.
3. Budget needed for 50 events in 7 days = 50 × cost per event ÷ 7.
4. Daily budget ÷ cost per event = the multiple; compare it with the multiple for your context.
5. Pass if the event count reaches the threshold for your scope and the multiple is met in the base case; "soft pass" if only the pessimistic case fails.

| Business (all figures [I]) | Daily budget | Cost per event | Events in 7 days | Budget needed for 50 | Multiple | Result |
|---|---|---|---|---|---|---|
| Shop, purchases | 9,000 ÷ 30 = 300 | 30 / 36 / 45 | 70 / 58.3 / 46.7 | 214.3 / 257.1 / 321.4 | 300 ÷ 30 = 10 × | **Pass** at 30 and 36; soft pass at 45 |
| Cleaning company, form leads | 4,500 ÷ 30 = 150 | 30 | 35 (70 in 14 days) | 214.3 | 150 ÷ 30 = 5 × against 10 × | **Fail**: 10 days to reach 50 |
| App, Android, Start Trial | 200 | 12 | 116.7 | 85.7 | 200 ÷ 12 = 16.7 × | **Pass** |
| App, iOS, Start Trial | 300 | 12 | 175 | 85.7 | 300 ÷ 12 = 25 × | **Pass**, but see the 90-install test below |

The app's iOS test uses an assumed install-to-trial rate of 25% [I] (invented), which gives a target cost per install of 12 × 0.25 = USD 3.00. At USD 300 a day that buys 300 ÷ 3.00 = 100 installs, above the 90 the platform asks for; the budget stops passing when cost per install exceeds 300 ÷ 90 = USD 3.33. The split of the app budget (60% iOS, 40% Android, so USD 300 and USD 200 of USD 500 a day) follows the install share and is our starting point, to be revised by marginal return in 2.6 [I].

Sources: F26, F27, F28, F29, F30, F31, F32, F33, F34, F35, F36, F37, F38, F39, F40, F41, F42, F43, F44, F45, F46, F47, F48, F49, F50, F51

**0.5 If the test fails, what do I change, in what order?**

| Order | Option | Trade-off | Why |
|---|---|---|---|
| 1 | Raise the budget | Costs money; only worth it if the extra spend still returns more than it costs. At the cleaning company the budget needed is 214.3 a day, USD 6,429 a month, 43% above USD 4,500 [I] | [M] For some campaign types the help pages set budget minimums as multiples of cost per result, for example more than 10 times the 7-day average CPA for Entertainment promotion campaigns (why: [04-bidding-budget, 2.5](04-bidding-budget.md)); the second half is arithmetic [I] |
| 2 | Fewer campaigns or ad groups, so the same money feeds one learning process | Less segmentation and less side-by-side testing | [M] TikTok recommends consolidating budgets, creatives and audiences into one campaign and one ad group where possible, a 1-1-N structure (why: [04-bidding-budget, 2.5](04-bidding-budget.md)) |
| 3 | An event earlier in the funnel (Add to Cart for Complete Payment, Registration for Start Trial) | The system finds people who do the cheaper action, who may not buy; you must watch quality downstream | [M] The platform advises an early-funnel first event (why: [09-app, 2.1](09-app.md)); [I] the quality loop is ours |
| 4 | Accept limited learning knowingly | Wider swings, slower exit from learning, judged on a longer window; write it in a decision record | [I] Several pages say only to avoid edits and wait (why: [01-system-model, 2.6](01-system-model.md)); the 14-day window is ours |

Option 1 is first because it removes the cause; options 2 and 3 change what you ask for; option 4 changes how long you wait.

**Decision for the cleaning company: option 4.** The owner cannot raise the budget, the campaign is already one ad group, and the form submission is already the earliest event. At the target cost of USD 30 the ad group reaches 50 leads in 10 days (50 ÷ 5 a day), so it is judged on day 10 to 14, not day 7 [I]. If the real cost per lead comes in at USD 20, 150 ÷ 20 = 7.5 leads a day gives 52.5 in 7 days and the test passes by itself.

Sources: F22, F26, F27, F52, F53, F54, F55, F56, F57, F58

**0.6 Upgraded Smart+ or manual campaign?**

| Situation | Choice | Why |
|---|---|---|
| Objective is Traffic, Sales, Lead generation or App promotion, and you can supply KPIs, creative assets, geography and language | Upgraded Smart+ (the default for new work) | [M] The system assembles ads from your videos and texts, shifts budget to the best creatives and pauses poor ones (why: [03-campaign-structure, 2.2](03-campaign-structure.md)) |
| You must choose or exclude placements (for example the TikTok Ad Network, formerly Pangle) | Manual | [M] Smart+ campaigns cannot select placements; duplicating an ad group does not change this (why: [03-campaign-structure, 2.3](03-campaign-structure.md)) |
| Ad groups need different goals, events or bid strategies | Manual | [M] Manual campaigns can differ per ad group (why: [03-campaign-structure, 2.3](03-campaign-structure.md)) |
| You need Spark Ads and non-Spark ads in one campaign | Manual | [M] Smart+ Web and Smart+ App cannot mix them (why: [12-playbooks, 2.2](12-playbooks.md), [03-campaign-structure, 2.2](03-campaign-structure.md)) |
| The account does not show the upgraded experience | Manual | [M] The pages say the experience, asset groups and ad-level creative management may not yet be available to every advertiser; no page says which advertisers have it (why: [03-campaign-structure, 2.2](03-campaign-structure.md)) |
| Niche targeting or creative experiments | Manual | [P] A vendor blog recommends Smart+ for broad reach and manual for these (why: [03-campaign-structure, 3](03-campaign-structure.md)) |
| Unsure | Smart+ for the main campaign, manual only for a bounded job | [I] The platform reports that fully automated Smart+ campaigns had 2.3 × higher incremental ROAS than Smart+ with manual optimization (why: [04-bidding-budget, 2.6](04-bidding-budget.md)); this is the platform's own figure for its own comparison, not a promise |

The modules contradict each other on two points here, and we chose as follows. On placement: [03-campaign-structure, 2.2](03-campaign-structure.md) says Smart+ does not allow manual placement selection, while [04-bidding-budget, 2.6](04-bidding-budget.md) describes Smart+ as having optional manual controls over placements; we follow module 03, the more specific page, and check the Manual Mode button in the account. On catalog: [03-campaign-structure, 2.3](03-campaign-structure.md) says that the older Website campaign setup page (April 2025) limits the catalog toggle to Manual campaigns, while the Amazon product set catalog ads page (March 2026) turns on Use catalog for a Smart+ catalog ad; we treat Smart+ Catalog Ads as the current route, because that page is the newer one, and verify the toggle in the account [I].

Sources: F59, F60, F61, F62, F63, F64, F65, F66, F67, F68, F69, F70, F71, F72, F73, F74, F75, F76, F77, F78, F79

**0.7 What do the modules say about the future of manual (legacy) campaign flows?** One change is dated, and it concerns the API. TikTok's developer page, read on 17 December 2026, says that from 1 January 2027 five API endpoints (/campaign/create/, /campaign/copy/task/create/, /adgroup/create/, /ad/create/ and /ad/aco/create/) stop creating or copying non-Search legacy manual campaigns for the Sales, App Promotion and Lead Generation objectives; creating ad groups, standard ads and Smart Creative ads under them stops too, and such requests return an error [M] (F682 to F687) (why: [15-sources-changelog, 2](15-sources-changelog.md)). The page names the upgraded Smart+ endpoints as the replacement [M]. It lists create and copy endpoints only, so it does not say that existing campaigns stop running or can no longer be edited, and the page gives no end date for manual campaigns in Ads Manager [I]. If your own tool or an agency platform creates or copies manual campaigns through the API, move it before that date [I].

Apart from that date, what the modules report is a pattern in which specific older flows are retired while the automated flow takes their place:

| Observed change | What the page says | Where |
|---|---|---|
| Smart Performance Campaign replaced by upgraded Smart+ | Four objectives are covered; a Manual Mode button switches budget, placement, targeting, catalog and creative back to manual for Lead Generation, App Promotion and select Sales campaigns [M] | [03-campaign-structure, 2.2](03-campaign-structure.md) |
| Older objectives called "sunset" | Campaign duplication is not available for the Product Sales objective and for sunset objectives such as app install, conversion, catalog sales and shop purchase [M] | [04-bidding-budget, 2.5](04-bidding-budget.md) |
| Shop ads | With TikTok Shop as destination, LIVE, Product and Video Shopping Ads can no longer be created, edited or duplicated; Sales ads with TikTok Shop as destination are created as GMV Max campaigns; a merged Sales objective is rolling out in phases [M] | [07-catalog-commerce, 2.6 and 2.7](07-catalog-commerce.md) |
| Deep funnel optimization | Becomes an automated backend strategy with no standalone option; new or duplicated campaigns follow the new flow, older ones keep running unless you opt in [M] | [08-leads, 2.6](08-leads.md) |
| App measurement | Apps on the legacy MMP integration lost in-app event sharing after 31 March 2025, and new campaign creation is suspended until the app moves to SAN [M] | [09-app, 2.3](09-app.md) |
| Event names | ClickButton and PlaceAnOrder keep working until retired in 2027 [M] | [03-campaign-structure, 2.9](03-campaign-structure.md) |

From the pattern, and only as our own reading [I]: a retired flow stops being creatable, may keep running for a while (the shop ads of 2025 stayed active: [07-catalog-commerce, 2.9](07-catalog-commerce.md)), and cannot be duplicated or edited like before. So: build new work on the upgraded Smart+ where the objective supports it; use manual campaigns for the bounded jobs in 0.6, not as a large estate; write in each manual campaign's decision record which feature makes it manual, so that a retirement notice can be answered in minutes; and read the changelog each month ([15-sources-changelog](15-sources-changelog.md)). No study in the modules compares Smart+ with manual setups across advertisers; a single platform success story reports 76.83% more conversions and 22.99% lower CPA for one advertiser's Smart+ campaign [M] (why: [06-creative, 2.11](06-creative.md)), which shows direction for one account, not your result.

**Decisions.** Shop: **upgraded Smart+ Web with the catalog on**. Cleaning company: **Smart+ Lead Generation with an Instant Form**. Fitness app: **Smart+ App on Android; on iOS a Smart+ App campaign with the iOS dedicated toggle if the account is eligible for real-time reporting, otherwise a manual dedicated campaign** [I] (why: [03-campaign-structure, 2.2](03-campaign-structure.md), [09-app, 2.7](09-app.md)). All three are the main campaign; no manual campaign is needed yet.

Sources: F4, F59, F67, F682, F683, F684, F685, F686, F687, F81, F82, F83, F84, F85, F86, F87, F88, F89, F90, F91, F92, F93, F94, F95, F96, F97

**Revisit this tree if…** the cost per event rises by 50% or more for two weeks (rerun 0.4); the budget changes by 30% or more; an event you did not have becomes available (for example VBO after 20 purchases with value in 7 days); a split test of Smart+ against a manual setup shows a difference larger than its stated significance (10 and 12 explain how to read it: [10-measurement, 2.7](10-measurement.md)); the account gains or loses the upgraded experience; a platform notice retires a flow named in 0.7.

Sources: F34, F71, F98

### 2.2 Tree S: Sales

Tree S has ten nodes, S1 to S10, plus a separate branch (S-Shop) for sellers who sell on TikTok Shop. The worked business is the home-goods web shop: average order value USD 80, gross margin 45%, so break-even cost per purchase is 80 × 0.45 = USD 36 and the target is USD 30; budget USD 9,000 a month, about 9,000 ÷ 30 = USD 300 a day; 400 products [I].

**S1 Is the signal ready?** Do this before anything else; module 12 holds the checklist ([12-playbooks, 2.1](12-playbooks.md)).

| Condition | Choice | Why |
|---|---|---|
| Only the Pixel, or only the Events API | Use both: choose "TikTok Pixel + Events API" | [M] Sending from browser and server maximizes the events sent; Smart+ Web needs both (why: [02-signals, 2.2 and 2.6](02-signals.md), [12-playbooks, 2.1](12-playbooks.md)) |
| Both channels send the same event | Send the same `event_id` (for example the order number) from both | [M] TikTok's developer page says that events with the same event source, event name and `event_id` are kept as the first copy, that later copies arriving within 48 hours of the first are dropped, and that a copy arriving within 5 minutes is merged into the first where it can, for example adding an email the first lacked (F694, F695). Its guide for the Adobe Events API extension agrees on the two time windows (F104). The help-centre deduplication page words the window differently: it says events are merged or deduplicated when they arrive after 5 minutes and within 48 hours (F106); we follow the developer page, which states both cases [I] (why: [02-signals, 2.7](02-signals.md)) |
| The purchase event has no value or currency | Send a number above 0 and a valid currency code | [M] Value-Based Optimization and ROAS need them (why: [02-signals, 2.12](02-signals.md), [04-bidding-budget, 2.3](04-bidding-budget.md)) |
| Events built only with Event Builder | Check which parameters arrive; for a catalog, rebuild with custom code, the Events API or the partner integration | [M] TikTok's pages disagree: the catalog match-rate page (marked last updated February 2025) says Event Builder events send no parameters (F679), while the Event Builder page (April 2025) says it sets value, currency, content ID and content type without code (F680); matching needs those parameters (why: [07-catalog-commerce, 2.4](07-catalog-commerce.md)). We treat the catalog warning as the safer reading [I] |
| A shop-platform integration exists | Use the standard integration at the Enhanced or Maximum data-sharing level, with Advanced Matching on | [M] Those levels add the Events API and Advanced Matching (why: [02-signals, 2.7](02-signals.md)) |

**Decision (shop):** **Pixel and Events API through the e-commerce platform's standard integration; `event_id` is the order number; Complete Payment carries value and currency; Advanced Matching on; install 14 days before launch.** The 14 days are our choice [I]: match rates are computed from events of the last 7 days ([07-catalog-commerce, 2.4](07-catalog-commerce.md)), and organic traffic gives the account an event history before any money is spent.

Sources: F34, F99, F100, F101, F102, F103, F104, F105, F106, F107, F108, F109, F110, F111, F112, F113, F114, F115, F116, F117, F679, F680, F694, F695

**S2 Where does the sale happen?**

| Condition | Choice | Why |
|---|---|---|
| Orders are placed on your own website | Sales with Website destination (this tree) | [M] (why: [03-campaign-structure, 2.3](03-campaign-structure.md)) |
| Orders are placed inside TikTok Shop | Branch S-Shop below | [M] (why: [07-catalog-commerce, 2.9](07-catalog-commerce.md)) |
| Both | Run both, keep the same product out of both, and never compare their numbers directly | [M] A product in an active Product GMV Max campaign pauses Video Shopping Ads on it, and GMV Max counts organic and affiliate orders that paid-only reports do not (why: [12-playbooks, 2.3](12-playbooks.md)) |

**Decision (shop):** **own website only.**

Sources: F2, F4, F83, F118, F119, F120, F121, F122

**S3 Is a catalog needed, and is it healthy?**

| Condition | Choice | Why |
|---|---|---|
| Many products with their own pages | Catalog and Smart+ Catalog Ads (Use catalog on); at least 6 videos | [M] The platform recommends at least 6 videos; above 20 products it matches products to videos and you must check the mapping (why: [03-campaign-structure, 2.3](03-campaign-structure.md)) |
| One product or a handful | No catalog; Smart+ Web with page URLs | [I] The catalog's value is matching many products; with a few, the extra connection adds failure points |
| Catalog and pixel sit in different Business Centers | Move them into one; share by partner access | [M] They must be owned by the same Business Center (why: [07-catalog-commerce, 2.4](07-catalog-commerce.md)) |
| Match rate below 90% | Fix before launch (content ID format, one catalog, parameters on every event) | [M] The pages say to keep it above 90% for Video Shopping Ads (why: [07-catalog-commerce, 2.4](07-catalog-commerce.md)); for Smart+ Catalog no figure is given, so we use the same gate [I] |

**Decision (shop):** **one catalog of 400 products, in the same Business Center as the pixel, content IDs sent by the integration, match rate above 90% for 7 days before launch; Smart+ Catalog Ads.** The 400 products are above 20, so the product-to-video mapping needs a manual check. Because the platform asks for cohesive selections (same range or complementary items), we use three product sets (kitchen, bedroom, living room) as three asset groups, each with its own videos ([07-catalog-commerce, 2.6](07-catalog-commerce.md), [03-campaign-structure, 2.2](03-campaign-structure.md)) [I]. Modules 07 and 12 now agree: both give 90% for Video Shopping Ads only and state no target for other ad types ([12-playbooks, 5](12-playbooks.md)), so the same gate for Smart+ Catalog is ours.

Sources: F79, F111, F123, F124, F125, F126, F127, F128, F129, F130, F131, F132

**S4 Which goal and which bid strategy?**

| Condition | Choice | Why |
|---|---|---|
| Orders are similar in size, or the account is new | Conversion on Complete Payment with Cost Cap | [M] For conversion campaigns, set the bid equal to the target CPA; choosing Complete Payment for similar-size orders or new accounts is our rule [I]. The pages of August and September 2026 call the setting Target Cost per Result, and by our reading it is the same setting [I] (why: [04-bidding-budget, 2.2](04-bidding-budget.md); the [bid strategy maths page](maths/bid-strategies.md) settles the names by page and date) |
| Order sizes differ widely, and at least 20 attributed unique Complete Payment events with value and currency occurred in any 7 consecutive days | Value goal: Minimum ROAS or Highest Value | [M] (why: [04-bidding-budget, 2.3](04-bidding-budget.md)) |
| You want to spend the full budget whatever the price | Lowest Cost (Maximum Results on the 2026 strategy pages, Maximum Delivery on older pages and in the API; by our reading one no-bid setting [I]) | [M] Cost per result can rise as spend rises (why: [04-bidding-budget, 2.2](04-bidding-budget.md)) |
| A ROAS floor is set above what the account achieves | Do not | [M] Delivery may stop (why: [04-bidding-budget, 2.3](04-bidding-budget.md)) |
| No history for the cap | Start the cap at break-even and lower it in steps | [I] The platform says to lower the target gradually if a campaign scales without issue ([12-playbooks, 2.9](12-playbooks.md)); a first cap below the market price starves delivery ([04-bidding-budget, 2.2](04-bidding-budget.md)) |

Shop arithmetic [I]: break-even ROAS = 80 ÷ 36 = 2.22 (the same as 1 ÷ 0.45, the rule in [00-foundations, 2.8](00-foundations.md)); target ROAS = 80 ÷ 30 = 2.67. **Decision (shop): Conversion on Complete Payment, Cost Cap 36 at launch, lowered to 33 and then 30 once the ad group has left learning and shown three stable days; test the Value goal with Minimum ROAS 2.67 in a split test from week 5.** A split test halves the budget per arm, so each arm should still get about 10 times the target a day (USD 300) [I]; at USD 390 a day each arm gets USD 195, and the test may end without a winner, as it does in 2.10.

Sources: F34, F43, F133, F134, F135, F136, F137, F138, F139, F140

**S5 Automated or manual campaign?** Follow node 0.6. **Decision (shop): upgraded Smart+ Web with the catalog.** Facts to keep in view: placements are TikTok, TikTok Pangle (in available markets), Search and Lemon8 (in available markets); Stabilized CPA Delivery does not support Click optimization or VBO, and Hybrid Bidding does not support TikTok Shop or VBO; Spark and non-Spark ads cannot be mixed; run at least 7 days; use a split test to measure its lift against your current setup [M] (why: [12-playbooks, 2.2](12-playbooks.md)).

Sources: F70, F141, F142, F143, F144, F145

**S6 How many campaigns and ad groups for this budget?** The platform's multiples let you count how many separately learning units a budget can feed. Units = daily budget ÷ (10 × target CPA), using the deep-conversion multiple of 10 ([01-system-model, 2.4](01-system-model.md)) [I].

| Units | Structure | Why |
|---|---|---|
| Less than 1 (under 10 × CPA a day) | One campaign, one ad group; optimize the next shallower event until the multiple is met | [M] multiples (why: [01-system-model, 2.4](01-system-model.md)); [I] the ordering |
| 1 | One Smart+ campaign, one ad group, several asset groups (1-1-N) | [M] TikTok recommends consolidating and a 1-1-N structure (why: [04-bidding-budget, 2.5](04-bidding-budget.md)) |
| 2 to 3 | Add a retargeting campaign: add to cart in 30 days, excluding purchasers of the last 7 days | [M] The platform's own example of a retargeting audience (why: [05-audiences, 2.8](05-audiences.md)); [I] the split by units |
| 4 or more | Add a creative-test campaign (10% to 15% of budget) and one campaign per product line | [I] Each unit needs its own 10 × CPA a day to learn |

Shop: 300 ÷ (10 × 30) = 1 unit, so **one Smart+ campaign, one ad group, three asset groups.** Two other pages in the modules pull the other way: 3 to 5 active ad groups per account and 3 to 5 ad versions per ad group ([01-system-model, 2.6](01-system-model.md)), and CBO needing 3 to 5 ad groups at 5 × CPA each ([04-bidding-budget, 2.5](04-bidding-budget.md)). Three ad groups at 5 × 30 = 150 would need USD 450 a day, so at USD 300 they cannot all hold; we chose consolidation [I].

Sources: F43, F49, F53, F54, F146, F147, F148, F149

**S7 What daily budget, and which automatic features?**

| Condition | Choice | Why |
|---|---|---|
| Starting budget | Daily budget, set at ad group level; 300 here, above the USD 20 minimum and the USD 30 first-campaign figure | [M] (why: [01-system-model, 2.4](01-system-model.md), [03-campaign-structure, 2.4](03-campaign-structure.md)) |
| Goal-based automatic budget increase | Turn it off at launch for a fixed monthly budget | [M] It is on by default for new and copied campaigns and adds 20% of the original per step, up to 10 times a day: 300 × (1 + 0.2 × 10) = 900 on a good day (why: [03-campaign-structure, 2.4](03-campaign-structure.md)); [I] our decision |
| Dynamic daily budget | Accept it, but remember the daily cap | [M] A day can reach 125% (375 here) and a week cannot exceed 7 × the daily budget (why: [04-bidding-budget, 2.5](04-bidding-budget.md); [03-campaign-structure, 2.4](03-campaign-structure.md)) |
| A hard monthly limit is needed | Budget Manager cap on the ad account | [M] It pauses all ads at the cap (why: [00-foundations, 2.9](00-foundations.md)); [I] cap 9,500, above the 9,150 that four weeks at 2,100 plus two days at 375 can reach |
| Raising spend later | At most 40% a step in learning and 30% after, not more often than every two days | [M] (why: [01-system-model, 2.6](01-system-model.md)); follow [12, 2.9](12-playbooks.md). Other pages say to make no change until a conversion campaign passes learning and to stay within 50% after it, and no page says which wins, so use the smaller figure [I] (why: [04-bidding-budget, 2.8](04-bidding-budget.md)) |

Every budget minimum, cap and step in one list: [reference/limits.md](reference/limits.md). Where each budget setting sits and its default: [reference/settings.md](reference/settings.md), whose rows were sorted by a language model and none was seen on screen [I].

Sources: F50, F150, F151, F152, F153, F154, F155, F156, F157, F158, F159, F160, F161

**S8 How many creatives, and which kind?**

| Condition | Choice | Why |
|---|---|---|
| Smart+ Web or Smart+ Catalog | At least 6 assets; 8 videos here; the platform recommends 3 to 5 creatives per ad group | [M] (why: [12-playbooks, 2.2](12-playbooks.md), [01-system-model, 2.6](01-system-model.md)); [I] 8 leaves room when two fail review |
| Own ads and creator posts | One kind per campaign | [M] Spark and non-Spark cannot mix in Smart+ Web (why: [12-playbooks, 2.2](12-playbooks.md)) |
| Refresh | Add 2 to 5 videos when raising the budget or when fatigue shows | [M] (why: [12-playbooks, 2.8](12-playbooks.md)) |

**Decision (shop): 8 own videos split across the three asset groups, no Spark in the first campaign; Spark Ads from creators go into a separate campaign when the budget gives a second unit.** Check the common review failures in [13-policy-privacy, 2.2](13-policy-privacy.md) before submitting.

Sources: F70, F123, F148, F162, F163, F164

**S9 Which audiences and exclusions?**

| Condition | Choice | Why |
|---|---|---|
| Starting | Broad targeting, no interests | [M] TikTok recommends starting broad and validating each narrowing against a broad baseline (why: [05-audiences, 2.1](05-audiences.md)) |
| Excluding existing customers | Upload a customer file as an exclusion if at least 1,000 identifiers match | [M] (why: [05-audiences, 2.5](05-audiences.md)); [P] a vendor reports match rates of 30% to 70% |
| Retargeting | Only when node S6 gives 2 units | [I] (see S6) |

Shop: a customer export of 3,000 rows [I] gives 900 to 2,100 matched at 30% to 70%; 1,000 matched needs at least 1,000 ÷ 3,000 = 33.3%. **Decision: upload it, check the matched count; if it is under 1,000, run without the exclusion and rely on the store's returning-customer share to be read in the monthly reconciliation.**

Sources: F165, F166, F167, F168, F169

**S10 What must pass before launch?**

| Check | Pass when | Why |
|---|---|---|
| Test purchase (100% coupon or test card) | One Complete Payment appears in Test Events with value, currency and `event_id` | [M] (why: [02-signals, 2.12](02-signals.md)) |
| Pixel Helper and Diagnostics | The pixel fires; no open errors; test event code removed | [M] A test code left in place stops events being recorded (why: [02-signals, 2.12](02-signals.md)) |
| Deduplication | A real order counted once across browser and server, only when both send the same event_id for the same event | [M] (why: [02-signals, 2.7](02-signals.md)) |
| Catalog match rate | Above 90% | [M] The pages say to keep it above 90% for optimal Video Shopping Ads performance and give no duration (why: [07-catalog-commerce, 2.4](07-catalog-commerce.md)) |
| Attribution window | 7-day click and 1-day view, set before publishing because it locks afterwards | [M] The window cannot be changed once published (why: [10-measurement, 2.2](10-measurement.md)); [I] our values |
| Reconciliation sheet | A daily table of store orders against Ads Manager purchases with the UTM tags on all URLs | [M] The two count by different rules (why: [10-measurement, 2.5](10-measurement.md), [11-diagnostics, 2.8](11-diagnostics.md)) |
| Account | Verified Business Center if the spend threshold applies (the pages give no figure: it varies by country or region and the notification states it); payment method valid [I] (the cited pages do not address payment methods) | [M] (why: [00-foundations, 2.2](00-foundations.md), [25-admin-billing, 2.7](25-admin-billing.md)) |

Sources: F102, F107, F128, F170, F171, F172, F173, F174, F175, F176, F177, F178, F179, F180, F181, F182

**Branch S-Shop: sellers who sell on TikTok Shop.** Our shop does not sell on TikTok Shop; the branch is worked with the platform's formulas and invented numbers [I].

| Node | Question | Choice | Why |
|---|---|---|---|
| SS1 | Is the surface open to you? | Product GMV Max is in Ads Manager for Indonesia, Malaysia, the Philippines, Thailand, Vietnam, Singapore and the United States, and in Seller Center also the United Kingdom | [M] (why: [12-playbooks, 2.3](12-playbooks.md), [07-catalog-commerce, 2.9](07-catalog-commerce.md)) |
| SS2 | Is access set? | Shop connected to the Business Center; Admin or Advertising Manager on the shop; operator or admin on the ad account; the ad account authorized; one primary ad account, and changing it pauses the old campaigns | [M] (why: [07-catalog-commerce, 2.9](07-catalog-commerce.md)) |
| SS3 | Which type? | Product GMV Max for products, LIVE GMV Max for livestreams (it pauses when the room is offline). Shop-destination Video, Product and LIVE Shopping Ads cannot be created | [M] (why: [03-campaign-structure, 2.10](03-campaign-structure.md), [07-catalog-commerce, 2.7](07-catalog-commerce.md)) |
| SS4 | ROI target and budget? | Recommended ROI = historical non-LIVE GMV ÷ historical ad cost; recommended budget = 2 × historical non-LIVE GMV ÷ ROI target. New shop or product: Max Delivery for the first 3 to 5 days | [M] (why: [07-catalog-commerce, 2.9](07-catalog-commerce.md), [03-campaign-structure, 2.10](03-campaign-structure.md)) |
| SS5 | What is read and protected? | Judge by ROI achievement; do not compare with Video or Product Shopping Ads; ROI protection needs more than 20 orders a day and no manual target raises | [M] (why: [12-playbooks, 2.3](12-playbooks.md)) |

**API dates for GMV Max.** Only for a tool or script that calls TikTok's API [M] (F688 to F693): from 15 January 2027 campaign-level customized posts end for GMV Max, TikTok says to use shop-level customized posts instead and to leave `custom_anchor_video_list` unspecified when creating or updating campaigns (F688 to F691); from 28 February 2027 the legacy `/campaign/status/update/` endpoint no longer enables, disables or deletes GMV Max campaigns, TikTok says to use `/campaign/gmv_max/status/update/` instead (F692, F693). Nothing in Ads Manager is changed by these two dates as far as the page says [I]. A tool that does either should be changed before those dates [I].

Worked example [I]: last period non-LIVE GMV 9,600 (120 orders × 80), ad cost 2,400. Recommended ROI = 9,600 ÷ 2,400 = 4.0; recommended budget = 2 × 9,600 ÷ 4.0 = 4,800 for the same period. Break-even ROI on the 45% margin is 1 ÷ 0.45 = 2.22 before Shop fees, which the modules do not give, so a target of 4.0 has headroom. At 120 orders in 30 days the shop has 4 orders a day, far below the 20 that ROI protection needs, so it would not be eligible. What the ROI and gross revenue figures count, and how daily ROI protection is worked out, are in [04-bidding-budget, 2.7](04-bidding-budget.md), [07-catalog-commerce, 2.9](07-catalog-commerce.md) and the [GMV Max and Smart+ maths page](maths/gmv-max-smart-plus.md).

Sources: F83, F122, F183, F184, F185, F186, F187, F188, F189, F190, F191, F192, F193, F194, F195, F196, F197, F688, F689, F690, F691, F692, F693

**Revisit Tree S if…** catalog match rate falls below 90% for 7 days; purchases fall below 50 a week for two weeks (rerun node 0.4); cost per purchase stays above USD 36 for 14 days; average order value moves by 25% or more (reconsider the Value goal); the store counts fewer orders than Ads Manager by more than the usual gap (the incident playbook for double counting is in 2.9); the shop opens a TikTok Shop; or the platform changes a flow named in 0.7.

### 2.3 Tree L: Leads

Tree L has ten nodes, L1 to L10. The worked business is the cleaning company: recurring contracts sold by phone after a lead; first-year contract value USD 1,800 at 40% gross margin, so gross profit is 1,800 × 0.40 = USD 720; 50% of leads qualify and 20% of qualified leads sign, so value per lead is 0.5 × 0.2 × 720 = USD 72, which is also the break-even cost per lead; target USD 30; budget USD 4,500 a month, about 4,500 ÷ 30 = USD 150 a day; a customer list and a CRM exist; not a restricted category [I]. At the target, a signed contract costs 30 ÷ (0.5 × 0.2) = USD 300 against USD 720 of gross profit [I].

**L1 Are the account and access ready for lead ads?**

| Condition | Choice | Why |
|---|---|---|
| You will use automatic messages or auto lead capture | Verify the TikTok account as a Verified Business Account | [M] Verification unlocks those features (F198, F201) and is optional for the account itself (F199). Auto lead capture is offered only to accounts registered in Indonesia, Singapore, Malaysia, Philippines, Thailand or Vietnam (F203) (why: [08-leads, 2.2](08-leads.md)) |
| You will use an Instant Form only | The pages do not say that verification is needed to run one | [M] In the material reviewed, the pages do not say that an Instant Form campaign requires business verification (why: [08-leads, 2.2 and 5](08-leads.md)) |
| Spend may pass the Business Center or ad account threshold | Verify the Business Center before launch so a mid-month stop cannot happen | [M] Verification becomes mandatory at a threshold that varies by country or region and is stated in the notification, and no amount is given (why: [00-foundations, 2.2](00-foundations.md), [25-admin-billing, 2.7](25-admin-billing.md)); [I] our precaution |
| A salesperson needs the leads | Give them the CRM, not a TikTok role | [M] Only Admin members can download lead data; Analyst cannot create lead ads (why: [08-leads, 2.2](08-leads.md)) |
| Privacy policy | A link is required on every lead ad | [M] (why: [08-leads, 2.3](08-leads.md)) |

The modules look contradictory on verification (12 says it becomes required at a spend threshold, 08 says it is optional) because they speak of different objects: account verification for features (optional) and Business Center or ad account verification at the threshold (mandatory) [I]. **Decision (cleaning company): verify the Business Center now; verify the TikTok account only if direct messages are added later.**

Sources: F182, F198, F199, F200, F201, F202, F203, F204, F205, F206, F207, F208, F209, F210, F211, F212

**L2 Where is the lead collected?**

| Condition | Choice | Why |
|---|---|---|
| The sales team wants a phone number fast, and the audience is mobile | Instant Form | [M] It opens inside TikTok, loads faster than a typical landing page and can pre-fill fields; no pixel event is needed (why: [08-leads, 2.1](08-leads.md), [12-playbooks, 2.4](12-playbooks.md)) |
| You need long pre-qualification, a pricing page or retargeting from page visits | Website form with a pixel lead event | [M] Website leads optimize on a pixel event; they are not synced to Leads Center (why: [03-campaign-structure, 2.1](03-campaign-structure.md), [08-leads, 2.5](08-leads.md)) |
| Customers prefer to chat, and someone can answer within minutes | Direct messages or messaging apps | See 2.5 |
| Customers prefer to call | Phone calls | See 2.5 |
| Several at once | Smart+ Lead Generation accepts several locations, delivered on a CPM basis, not per channel | [M] (why: [08-leads, 2.1](08-leads.md), [03-campaign-structure, 2.9](03-campaign-structure.md)) |

**Decision (cleaning company): Instant Form.** The sales team needs a phone number, volume is thin at about 5 leads a day, and a website form would add a pixel build and a second place where leads can fail [I].

Sources: F18, F213, F214, F215, F216, F217, F218, F219, F220

**L3 How is the form built?**

| Condition | Choice | Why |
|---|---|---|
| Volume is thin | Form type More Volume (default); Higher Intent adds a review screen and a CAPTCHA, which cuts submissions | [M] (why: [08-leads, 2.3](08-leads.md)); [I] the choice for thin volume |
| You want to label good leads | One multiple-choice custom question as Qualifying Question; avoid Exit Form | [M] Exit Form may raise cost per lead (why: [08-leads, 2.3](08-leads.md)) |
| A phone number is the product | Phone in Personal Information; country-match toggle on; activity verification only where supported | [M] Format and country checks are automatic or optional; activity checks exist in a listed set of countries (why: [08-leads, 2.4](08-leads.md)) |
| Layout | Question Card, one question a page | [M] One platform case reports 9% more leads and 11% lower cost per lead against a Blank Form; one advertiser, not a benchmark (why: [08-leads, 2.1](08-leads.md)) |
| Editing later | Treat the published form as final; build and submit it before launch | [M] It cannot be edited or deleted once published; review takes up to 24 hours (why: [12-playbooks, 2.4](12-playbooks.md)) |

**Decision (cleaning company): a Question Card form with name, phone and postal code (Personal Information) and one multiple-choice qualifying question about cleaning frequency; More Volume; country match on; no Exit Form; a Higher Intent copy kept as a later test, not run at launch** [I]. After 28 days at 5 leads a day the account holds about 28 × 5 = 140 leads, enough to compare the share that qualify between two forms only if the gap is large; module 10 explains testing power ([10-measurement, 2.7](10-measurement.md)).

Sources: F221, F222, F223, F224, F225, F226, F227, F228, F229, F230, F231, F232, F233, F234, F235, F236, F237

**L4 Where do leads go, and how fast is the first call?**

| Condition | Choice | Why |
|---|---|---|
| Any Instant Form | Connect a CRM before launch; the form must exist first, and a live campaign is not needed | [M] (why: [12-playbooks, 2.4](12-playbooks.md), [08-leads, 2.5](08-leads.md)) |
| Retention | Leads expire 90 days after collection; Leads Center downloads work on a computer only | [M] (why: [08-leads, 2.5](08-leads.md)) |
| Field names | Give each field a custom name equal to the CRM field | [M] (why: [08-leads, 2.5](08-leads.md)) |
| Speed | A written rule for the first call | [I] A lead waiting in a file goes cold ([12-playbooks, 2.4](12-playbooks.md)); the platform's 3-minute figure is for chat replies, not calls ([08-leads, 2.8](08-leads.md)) |

**Decision (cleaning company): connect the CRM through one of the supported tools (HubSpot, Salesforce Sales Cloud, Zoho CRM, Google Sheets, Zapier, LeadsBridge or Albato, as the CRM allows), send one test lead through the form preview, check every field, store the TikTok Lead ID in the CRM record, and call every new lead within 15 minutes of opening hours** (15 is our number [I]).

Sources: F238, F239, F240, F241, F242, F243, F244, F245

**L5 What is the optimization goal?**

| Condition | Choice | Why |
|---|---|---|
| Instant Form location | Form submissions (the default) | [M] (why: [03-campaign-structure, 2.1](03-campaign-structure.md)) |
| Website location | A pixel event (lead, complete registration, view content, contact) | [M] (why: [03-campaign-structure, 2.1](03-campaign-structure.md)) |
| CRM outcomes available | Deep funnel optimization runs in the background from Stage 2 onward; no toggle, no target-CPA control, account-wide | [M] (why: [08-leads, 2.6](08-leads.md)) |

**Decision (cleaning company): Form submissions as the goal, with CRM signals as a second layer (L6).**

Sources: F217, F246, F247, F248, F249, F250

**L6 Do you close the loop with CRM outcomes?** Lead quality optimization suits longer funnels with several trackable events; it does not guarantee results [M] (why: [08-leads, 2.6](08-leads.md)).

| Condition | Choice | Why |
|---|---|---|
| Matching | Store the TikTok Lead ID; or send hashed email or phone with an event type and a timestamp | [M] (why: [08-leads, 2.6](08-leads.md)) |
| Route | CSV (.CSV, UTF-8, upload weekly), the Events API (`event_source` crm), or a partner tool; one primary postback method | [M] Do not send the same event by a second route unless deduplication is in place (why: [08-leads, 2.6](08-leads.md)) |
| Time | `event_time` in GMT as a Unix timestamp; events sent only when the action happened | [M] (why: [08-leads, 2.6](08-leads.md)) |
| Volume | TikTok recommends more than 50 signal postbacks in 14 days (F35) (the page does not say per stage; we apply it to each stage [I]); up to 3 CRM events per stage; the funnel is built after 30 CRM events | [M] (why: [08-leads, 2.6](08-leads.md)) |

The volume arithmetic [I]: 5 leads a day for 14 days is 70 leads. If 80% are reached by phone (invented), that is 56 events, above 50; 50% qualified is 35, below 50; 20% of those signed is 7, far below. The modules do not say what Stages 1 to 4 stand for ([08-leads, 5](08-leads.md)), so we assign them ourselves: Stage 1 form submitted, Stage 2 reached by phone, Stage 3 qualified, Stage 4 signed. **Decision (cleaning company): keep the optimization start at Stage 2, the default; do not move it to Stage 3 or 4, which would feed the system 35 and 7 events; upload outcomes weekly by CSV at first, then through the CRM tool.**

Sources: F23, F35, F36, F248, F251, F252, F253, F254, F255, F256, F257, F258, F259, F260, F261, F262, F263, F264, F265

**L7 Automated or manual?** Follow node 0.6. Smart+ Lead Generation suits performance-focused advertisers, uses broad targeting and automatic placement, and the platform suggests an Instant Form for it [M] (why: [03-campaign-structure, 2.2](03-campaign-structure.md), [08-leads, 2.1](08-leads.md)). **Decision (cleaning company): Smart+ Lead Generation, Instant Form, no edits to bid, audience or creative in the first 7 days** [M] (why: [08-leads, 2.7](08-leads.md)). The platform also suggests launching 3 to 5 ad groups with different targeting and creative; at USD 150 a day that gives each USD 30 to 50, far below the 10 × cost multiple, so we run one ad group [I].

Sources: F51, F63, F266, F267, F268, F269, F270

**L8 Which budget and bid?**

| Condition | Choice | Why |
|---|---|---|
| Daily budget | At least 10 × expected cost per result per ad group | [M] The pages set at least 10 × the expected cost per result, per ad group for lead generation, and at least 10 × average daily CPA in the optimization-goal page; the figures are ours [I]: 10 × 30 = USD 300 needed; we have USD 150, which is 5 × (why: [08-leads, 2.1 and 2.7](08-leads.md)) |
| Cost Cap (by our reading the older name of Target Cost per Result [I]; see [04-bidding-budget, 2.2](04-bidding-budget.md)) | Based on the last 7 days of data | [M] (why: [08-leads, 2.7](08-leads.md)); with no data we start at 1.5 × target = USD 45, well under the USD 72 break-even [I] |
| Raising budget later | 30% a step after learning, every two days | [M] Another lead page allows 50% a day; we follow the stricter figure. Other pages say to make no change until a conversion campaign passes learning and to stay within 50% after it, so the smaller figure is used [I] (why: [01-system-model, 2.6](01-system-model.md), [08-leads, 2.7](08-leads.md), [04-bidding-budget, 2.8](04-bidding-budget.md)) |
| New creatives | Add 2 to 5; never more than 10 at once | [M] (why: [08-leads, 2.7](08-leads.md)) |

**Decision (cleaning company): one ad group at USD 150 a day, Cost Cap 45, lowered in steps of about 10% every three days after learning (45, 40, 36, 33, 30), judged from day 10 to 14 as decided in 0.5.**

Sources: F51, F160, F161, F271, F272, F273, F274, F275

**L9 Which audiences, and what do the location rules say?**

| Condition | Choice | Why |
|---|---|---|
| Start | Broad targeting; narrow only if lead quality falls | [M] (why: [08-leads, 2.1](08-leads.md), [05-audiences, 2.11](05-audiences.md)) |
| Location includes any of the EEA countries, Switzerland or the United Kingdom | The audience must be above 1,000 people or the ad group cannot be created, even if other locations are listed | [M] (why: [08-leads, 2.10](08-leads.md)) |
| Excluding existing customers | Customer file; at least 1,000 identifiers must match | [M] (why: [05-audiences, 2.5](05-audiences.md)) |

For the cleaning company [I]: a metro area outside the EEA, Switzerland and the UK; a customer list of 2,400 rows matches 720 to 1,680 at 30% to 70% ([P] range, [05-audiences, 3](05-audiences.md)), and the 1,000 minimum needs 1,000 ÷ 2,400 = 41.7%. **Decision: try the exclusion; if the matched count is under 1,000, flag existing customers in the CRM instead.** Had the company served a city in the UK, a 900-person engagement audience there would block the ad group.

Sources: F167, F168, F169, F276, F277, F278, F279

**L10 What must pass before launch?**

| Check | Pass when | Why |
|---|---|---|
| Test lead | The test lead reaches Leads Center and the CRM with every field mapped | [M] (why: [08-leads, 2.5](08-leads.md)) |
| Signal test | One CSV row (or Events API event) shows matched events above 0 within 10 minutes | [M] Postback data can take about 10 minutes to sync; after a CSV upload most leads appear within 15 minutes and all within 2 hours (why: [08-leads, 2.6](08-leads.md)) |
| Attribution window | 7-day click and 1-day view, set before publishing | [M] That is the default the pages give for the Lead optimization goal; they state none for Instant Form campaigns, so the choice is ours [I] (why: [10-measurement, 2.2 and 2.4](10-measurement.md)) |
| Consent and privacy | Policy link, consent box default on, SMS consent if you text | [M] (why: [08-leads, 2.3 and 2.10](08-leads.md)) |
| Export | A calendar entry to export before day 90 | [M] (why: [08-leads, 2.5](08-leads.md)) |
| Weekly reconciliation | Leads in TikTok against leads in CRM; qualified rate by week | [I] (why: [10-measurement, 2.4](10-measurement.md): lead goal counts are contact signals, not customers) |

Sources: F177, F210, F240, F280, F281, F282, F283, F284, F285, F286, F287, F288, F289, F290, F291, F292, F293

**Revisit Tree L if…** cost per lead stays above USD 45 for 14 days; the qualified rate falls below the planned 50% for two weeks (recompute value per lead: at 35% it is 0.35 × 0.2 × 720 = USD 50.4, so the break-even moves down); fewer than 50 postbacks reach the chosen stage in 14 days; spam leads rise (consider Higher Intent); sales capacity changes; the budget reaches USD 300 a day (rerun 0.4 and allow two or three ad groups); a platform notice changes forms or CRM flows.

### 2.4 Tree A: App promotion

Tree A has ten nodes, A1 to A10. The worked business is the subscription fitness app on iOS and Android with a 7-day free trial and a mobile measurement partner already installed; trial-to-paid is 35% and first-year net revenue per paying user is USD 60, so a trial is worth 0.35 × 60 = USD 21; target cost per trial USD 12 (12 ÷ 21 = 57% of the value); budget USD 15,000 a month, about 15,000 ÷ 30 = USD 500 a day, starting 60% on iOS (USD 300) and 40% on Android (USD 200) [I]. Where an install-level figure is needed we assume 25% of installs start a trial (invented), so the target cost per install is 12 × 0.25 = USD 3.00 [I].

**A1 Is app measurement ready?** Nothing else in this tree works without it ([09-app, 2.1 to 2.4](09-app.md)).

| Condition | Choice | Why |
|---|---|---|
| The app is not yet in Events Manager | Register it; an Admin of the ad account generates the TikTok App ID, one per operating system; it must match the app ID or the SDK will not initialize | [M] (why: [09-app, 2.2](09-app.md), [12-playbooks, 2.5](12-playbooks.md)) |
| New app, or app on an older MMP integration | SAN integration, which is mandatory for new apps; legacy integrations lost event sharing after 31 March 2025 | [M] (why: [09-app, 2.3](09-app.md)) |
| In-app events not yet set in the MMP | Configure them first; without them conversion data is not measured | [M] (why: [09-app, 2.1](09-app.md)) |
| Optimizing on organic and other-network behavior | Turn on unattributed events in the MMP after verifying ownership with the App ID | [M] TikTok uses them in its models and for retargeting audiences (why: [09-app, 2.3](09-app.md)) |
| No MMP | The pages recommend the Traffic objective and click tracking | [M] (why: [10-measurement, 2.5](10-measurement.md)) |

**Decision (app):** **SAN integration through the existing MMP; one App ID per operating system; Start Trial, Registration and Purchase (with value and currency) postbacked; unattributed events on.**

Sources: F89, F294, F295, F296, F297, F298, F299, F300, F301, F302, F303, F304

**A2 Which operating systems, and which campaign types?**

| Condition | Choice | Why |
|---|---|---|
| Android | Smart+ App: automatic placement (TikTok, Lemon8, TikTok Ad Network where available); bid strategies Target Cost per Result and Maximum Results | [M] (why: [03-campaign-structure, 2.2](03-campaign-structure.md)) |
| iOS 14.5+ users | A dedicated iOS campaign: App Install or Catalog Sales objective, the dedicated toggle at ad group level, an MMP that supports SKAdNetwork, a verified app | [M] (why: [09-app, 2.7](09-app.md)) |
| iOS and eligible for real-time reporting | Smart+ App is recommended | [M] (why: [03-campaign-structure, 2.2](03-campaign-structure.md)) |
| Limits | Each iOS app: 15 active dedicated campaigns, 5 ad groups per campaign, 72 hours before a freed slot can be reused; another page says 30 in total (15 for the TikTok placement, 15 for the TikTok Ad Network) and no page says which applies, so plan on 15 and 5 | [M] [I] (why: [09-app, 2.7](09-app.md)) |
| One campaign for both systems | Do not: one ad tracks one app, so data are lost | [M] (why: [09-app, 2.1](09-app.md)) |

**Decision (app):** **two campaigns, Android Smart+ App and one iOS dedicated campaign, each with one ad group to start.** One ad group per campaign leaves room under the limit of 5 ad groups per campaign (F313); SKAN conversions are modeled only at ad group and ad level (F319) [M] ([09-app, 2.6](09-app.md)).

Sources: F96, F305, F306, F307, F308, F309, F310, F311, F312, F313, F314, F315, F316, F317, F318, F319, F320

**A3 Install, App Event Optimization or Value-Based Optimization?**

| Condition | Choice | Why |
|---|---|---|
| First goal | An early-funnel event such as Registration, no narrow targeting | [M] (why: [09-app, 2.1 and 2.5](09-app.md)) |
| The trial event is supported | Start Trial is supported for event optimization and for retargeting | [M] (why: [09-app, 2.4](09-app.md)) |
| iOS dedicated with in-app events | The event unlocks after at least one corresponding SKAN event at App ID level; the campaign also needs more than 90 installs a day | [M] (why: [09-app, 2.5 and 2.6](09-app.md)) |
| Value-Based Optimization | Needs Purchase with value and currency; availability differs between two pages (Android only, or both systems) | [M] (why: [09-app, 2.5](09-app.md), [12-playbooks, 2.5](12-playbooks.md)); check Ads Manager |
| Custom events | Only for AEO; Custom Event Optimization needs 9 days of spend and 10 attributed events in 9 days | [M] (why: [10-measurement, 2.4](10-measurement.md)) |

**Decision (app): AEO on Start Trial, with Registration as the bridge on any system where Start Trial is not yet unlocked.** Value-Based Optimization is not chosen: it reads Day 0 or Day 7 value after install ([04-bidding-budget, 2.4](04-bidding-budget.md)), and the first payment comes only when the 7-day trial ends, so most of the value lands at or after the end of the Day 7 window [I]. Revisit it once purchase postbacks arrive inside the window.

Sources: F22, F39, F40, F41, F321, F322, F323, F324, F325, F326, F327, F328, F329, F330, F331

**A4 Does the budget feed the event?** Rerun node 0.4 with the app's figures: Android 200 ÷ 12 = 16.7 trials a day, 116.7 in 7 days against 50; iOS 300 ÷ 12 = 25 a day, 175 in 7 days; the budget needed for 50 in 7 days is 50 × 12 ÷ 7 = USD 85.7 a day. Install-level multiples: install campaign 20 × CPA = 20 × 3 = USD 60 a day; deep event 10 × CPA = 10 × 12 = USD 120 a day [M] (why: [01-system-model, 2.4](01-system-model.md)). Both campaigns clear them.

| Condition | Choice | Why |
|---|---|---|
| iOS installs at the target cost per install reach 90 a day | Keep AEO on iOS: 300 ÷ 3.00 = 100 a day | [M] (why: [09-app, 2.6](09-app.md)); arithmetic [I] |
| Cost per install on iOS rises above 300 ÷ 90 = USD 3.33 | Raise the iOS share of the budget, or optimize on Install until volume returns | [I] Below 90 installs a day many installs arrive with null conversion values ([09-app, 2.6](09-app.md)) |

Sources: F37, F39, F43, F46, F332

**A5 Which bid strategy?**

| Condition | Choice | Why |
|---|---|---|
| Android | Target Cost per Result, bid equal to the target CPA of that event | [M] (why: [09-app, 2.5](09-app.md), [04-bidding-budget, 2.2](04-bidding-budget.md)) |
| iOS dedicated | Check what Ads Manager offers: one page gives Maximum Results only; another gives Target Cost per Result only on cost per install | [M] The pages disagree (why: [09-app, 2.5 and 5](09-app.md)); [I] we start on Maximum Results if no cap is shown |
| Bid changes | At most 10% during learning; minor afterwards and never above 50% | [M] (why: [09-app, 2.5](09-app.md)) |
| No history | Start the cap near break-even and lower it in steps | [I] Break-even is USD 21 per trial; a cap of USD 18 is 86% of it (18 ÷ 21 = 0.857) |

**Decision (app): Android Target Cost per Result at USD 18, lowered after learning in steps of 10% or less (18, 16.2, 14.6, 13.1, then 12); iOS Maximum Results with the budget as the control.**

Sources: F333, F334, F335, F336, F337, F338

**A6 How are budgets and ad groups arranged?**

| Condition | Choice | Why |
|---|---|---|
| Budget split | Start at install share, 60% to iOS (300) and 40% to Android (200); review by marginal return in 2.6 | [I] |
| Group count | One ad group each; no CBO with one ad group | [M] CBO does not work with one active ad group (why: [04-bidding-budget, 2.5](04-bidding-budget.md)) |
| SKAN changes | After moving to SKAN 4.0, keep the budget steady for a week; limit changes in the first 7 days | [M] (why: [09-app, 2.6](09-app.md)). Another page says no adjustments for 72 hours after launch and after each change, then 72 hours more before judging; the pages differ, so wait 7 days when unsure [I] (why: [09-app, 2.6](09-app.md)) |

Sources: F339, F340, F341

**A7 Which creative?** Smart+ App allows automatic placement only and cannot mix Spark and non-Spark ads [M] (why: [03-campaign-structure, 2.2](03-campaign-structure.md)). The platform recommends 3 to 5 unique creatives per ad group [M] (why: [04-bidding-budget, 2.1](04-bidding-budget.md)); a Playable ad needs at least 6 video assets and an audience at least Fairly Broad [M] (why: [09-app, 2.10](09-app.md)). **Decision (app): 5 videos per ad group at launch (workout in use, trial offer, results in the app), no Playable until week 4; any weight-loss or health claim checked against the restricted lists first** ([13-policy-privacy, 2.5](13-policy-privacy.md)). Deferred deep links are not supported for iOS 14.5+ dedicated campaigns on one page ([09-app, 2.7](09-app.md)), so the iOS onboarding opens at the app's start screen [I].

Sources: F66, F69, F342, F343, F344, F345

**A8 Which audiences, and retargeting?**

| Condition | Choice | Why |
|---|---|---|
| Prospecting | Broad | [M] (why: [05-audiences, 2.1](05-audiences.md)) |
| Retargeting lapsed or trial-only users | Not at launch; activation in Events Manager cannot be reversed | [M] (why: [09-app, 2.8](09-app.md)); [I] we wait until week 6 |
| Audience size when it starts | Keep audience above 30,000 and matched above 5,000 | [M] (why: [05-audiences, 2.8](05-audiences.md)) |

Sources: F346, F347

**A9 What must pass before launch?**

| Check | Pass when | Why |
|---|---|---|
| SDK test (if the SDK is used) | Test-events mode shows the events; debug mode is off at release; test events are not used for reporting | [M] (why: [09-app, 2.4](09-app.md)) |
| MMP test install | A test install shows in the MMP and TikTok; Start Trial and Purchase arrive with value and currency | [M] (why: [10-measurement, 2.5](10-measurement.md)) |
| SKAN | The MMP's SDK is SKAN 4.0 ready; updated schemas for all three postbacks; Upgrade to SKAN 4.0 selected; one SDK writes the conversion value | [M] (why: [09-app, 2.4 and 2.6](09-app.md)) |
| Attribution window and count method | 7-day click, 1-day view; count method Once for Start Trial | [M] Once is used for Install plus AEO on non-purchase events (why: [10-measurement, 2.2](10-measurement.md)); [I] the day values |
| Source of truth | One named source (the MMP) for weekly reconciliation | [M] (why: [10-measurement, 2.5](10-measurement.md)) |
| Monitoring | The SKAN privacy-withheld metric on the dashboard | [M] (why: [09-app, 2.6](09-app.md)) |

Sources: F325, F348, F349, F350, F351, F352, F353, F354, F355, F356, F357, F358, F359, F360, F361, F362, F363, F364, F365

**A10 Decisions summary (app).** A summary of the decisions in A2 to A9, with no new claim [I]. Android: Smart+ App, AEO on Start Trial, Target Cost per Result 18 stepping to 12, USD 200 a day. iOS: dedicated campaign (Smart+ App if eligible), AEO on Start Trial or Registration, Maximum Results, USD 300 a day, SKAN 4.0. Both: one ad group, 5 videos, broad, 7-day click and 1-day view.

**Revisit Tree A if…** iOS installs fall below 90 a day for three days; cost per trial passes USD 21 for 14 days; Start Trial volume falls below 50 a week on either system; trial-to-paid moves from 35% (recompute: at 28% a trial is worth 0.28 × 60 = USD 16.8); purchase postbacks start arriving within the Day 7 window (reconsider VBO); the MMP or SKAN version changes; the account becomes eligible for Smart+ App on iOS.

### 2.5 Calls and messages as the conversion

Some customers want to talk before they buy: a cleaning contract, a custom order, a high-priced item. For them the result you want is a conversation or a call, not a form. This short tree decides whether that fits, and it ends with what the platform can and cannot optimize on.

**M1 Do customers want to talk first, and can you answer while ads run?**

| Condition | Choice | Why |
|---|---|---|
| Customers buy without talking | Stay on Tree S, L or A | [I] A chat adds a step that a form or a checkout does not need |
| They want to talk and a person can reply within about 3 minutes | Messaging or call campaign | [M] TikTok recommends replying within 3 minutes to keep a conversation going (why: [08-leads, 2.8](08-leads.md)) |
| Nobody can reply during the ad hours | Use an Instant Form (Tree L); if you do run messages, set dayparting to your hours | [M] Dayparting is on by default in the ad group (why: [08-leads, 2.8](08-leads.md)) |

Sources: F244, F366

**M2 Which channel, and is it open to your account?**

| Channel | Conditions the modules state | Why |
|---|---|---|
| TikTok Direct Messages | The direct message permission must be Everyone; automatic messages need a Verified Business Account; the Leads goal needs auto lead capture and is limited to listed markets | [M] (why: [08-leads, 2.2, 2.4 and 2.8](08-leads.md)) |
| Messaging apps (WhatsApp, Messenger, Zalo, LINE) | A Messaging Partner for Conversations (the goal is offered for Messenger, WhatsApp and Zalo); a WhatsApp number not used on any other WhatsApp account; partner fees may apply; available in some regions | [M] (why: [08-leads, 2.8](08-leads.md)) |
| Phone calls | Phone Calls is listed as a Lead generation location; Call Ads need the Lead generation objective with the Smart+ toggle off; ads targeting US users need a US-based number | [M] (why: [08-leads, 2.1](08-leads.md), [03-campaign-structure, 2.2 and 2.7](03-campaign-structure.md)) |
| Traffic with a phone or messaging location | Traffic campaigns list Instant Messaging Apps and Phone Call as locations | [M] (why: [03-campaign-structure, 2.9](03-campaign-structure.md)) |

The market lists disagree. One page limits the Leads goal for direct messages to six Southeast Asian markets ([03-campaign-structure, 2.7](03-campaign-structure.md)); another lists ten Asia Pacific markets ([08-leads, 5](08-leads.md)); a third gives a long region table for the Lead optimization goal ([10-measurement, 2.4](10-measurement.md)). We take the narrowest list as the rule and accept a wider one only if the account shows the goal [I].

Sources: F6, F201, F202, F367, F368, F369, F370, F371, F372, F373, F374, F375, F376, F377, F378, F379, F380, F381, F382, F383

**M3 What can and cannot be optimized?**

| Result | Can the system optimize for it? | Why |
|---|---|---|
| A direct-message lead | Yes in listed markets (Lead goal); Smart+ Lead offers a Conversations goal for direct messages and messaging apps | [M] (why: [08-leads, 2.7](08-leads.md), [03-campaign-structure, 2.2](03-campaign-structure.md)) |
| A click to a chat | Yes: Clicks, for all instant messaging apps | [M] (why: [08-leads, 2.7](08-leads.md)) |
| A conversation started in Messenger, WhatsApp or Zalo | Yes: Conversations, after the Messaging Partner is integrated | [M] (why: [08-leads, 2.7 and 2.8](08-leads.md)) |
| A phone call | Call Ads support the Click goal only | [M] (why: [03-campaign-structure, 2.7](03-campaign-structure.md)) |
| An answered call, call length, a booking or a sale after a call or chat | Not stated for any call or chat goal | [M] The modules give no such goal; the pages on offline events and CRM signals describe measurement and quality signals only (why: [02-signals, 2.11](02-signals.md), [08-leads, 2.6](08-leads.md)) |

What you can do with outcomes the platform cannot optimize on: bring them back as data. Phone and in-store outcomes can be uploaded as offline events (event name plus an email or phone property; results can take a couple of hours; the page cites both 50 MB and 10 MB, so keep CSVs under 10 MB as our safe choice [I]) [M] (why: [02-signals, 2.11](02-signals.md)); outcomes of Instant Form leads go back as CRM signals (L6). Whether offline events also change delivery for a call campaign is not said, so treat them as measurement [I].

Sources: F7, F23, F373, F381, F382, F383, F384, F385, F386, F387, F388, F389, F390, F391, F392

**M4 What is the volume test and the quality loop?** Count the conversation (or the call click) as the event and run node 0.4 in 2.1. Then judge the channel by the share of conversations that become qualified in your CRM, not by cost per conversation: a counted lead is contact details someone gave, not yet a customer ([10-measurement, 2.4](10-measurement.md)) [I].

Sources: F292, F393

**M5 Which rules apply to the content?** Messaging ads fall under the policies on harmful products, services and behaviors through direct messages, and the advertiser is responsible for legal compliance and disclosures on regulated goods [M] (why: [08-leads, 2.8](08-leads.md), [13-policy-privacy, 2.8](13-policy-privacy.md)).

**Decisions.** Cleaning company: **no messaging or call campaign in the first three months.** The form already gives the phone number the sales team wants; the budget is 5 × the lead cost, not the 10 × the platform advises ([2.1, node 0.4](#21-tree-0-which-objective-or-campaign-type-which-optimization-event)); the market lists are unclear; and the owner cannot promise a 3-minute reply on every message. Shop and app: **none**; their customers do not need a conversation.

Sources: F394, F395

**Revisit this tree if…** the budget reaches USD 300 a day; the cleaning company can staff a reply within 3 minutes for all ad hours; the account shows the Lead goal for direct messages; sales reports that more than 30% of qualified leads ask to talk by chat first (our trigger [I]); the platform adds a call-outcome goal.

### 2.6 One account, several objectives

This section is for the moment one operator, or one company, runs Sales, Leads and App campaigns side by side. To keep the arithmetic concrete we treat the three shared businesses as one portfolio of USD 9,000 + 4,500 + 15,000 = USD 28,500 a month [I]; in real life each owner holds their own money, but the same rules decide how a company's own lines compete.

**One ad account or several?**

| Condition | Choice | Why |
|---|---|---|
| Different owners, pixels, apps or products | One ad account per business, all inside one Business Center | [M] Conversions and performance metrics do not carry over between ad accounts, and quotas are per account (why: [01-system-model, 2.6](01-system-model.md), [00-foundations, 2.9](00-foundations.md)) |
| One brand with several objectives and small budgets | One ad account, one campaign family per objective | [I] Fewer places for settings to drift |
| iOS dedicated app campaigns | Reuse the existing account; the pages suggest one account and no more than 2 or 3 | [M] (why: [07-catalog-commerce, 2.3](07-catalog-commerce.md)) |

Sources: F396, F397, F398, F399

**Overlap and priority rules.** No module describes a priority setting between campaigns that can win the same impression, so the rules below keep campaigns apart by design [I].

| Rule | Reason |
|---|---|
| One campaign per result and audience: never two ad groups with the same targeting, product and creative | [M] Similar ad groups compete with each other (why: [07-catalog-commerce, 2.11](07-catalog-commerce.md)) |
| A product belongs to one shopping system at a time | [M] An active Product GMV Max campaign pauses Video and Product Shopping Ads on its products, and the pause does not lift when it ends (why: [07-catalog-commerce, 2.9](07-catalog-commerce.md)) |
| Deeper stage excludes the shallower: prospecting excludes customers; retargeting excludes recent purchasers | [M] The platform's own example excludes purchasers of the last 7 days (why: [05-audiences, 2.8](05-audiences.md)) |
| Keep learning and settled ad groups in balance; do not start many at once | [M] (why: [01-system-model, 2.6](01-system-model.md)) |
| Copy ad groups one at a time, not in bulk, especially new ones | [M] (why: [01-system-model, 2.6](01-system-model.md)) |

Sources: F119, F147, F400, F401, F402, F403, F404, F405, F406, F407

**Shared budgets and audiences.** Budgets are not shared across campaigns in any module: CBO moves money between ad groups of one campaign that share goal, event and target CPA ([04-bidding-budget, 2.5](04-bidding-budget.md)) [M], and the only cross-campaign limit is the Budget Manager cap on the whole ad account ([00-foundations, 2.9](00-foundations.md)) [M]. Audiences can be shared between ad accounts in a Business Center, but the receiver can only attach them to ad groups ([05-audiences, 2.5](05-audiences.md)) [M]; catalogs, pixels and apps follow ownership by one Business Center ([07-catalog-commerce, 2.4](07-catalog-commerce.md)) [M].

Sources: F126, F157, F408, F409, F410, F411, F412

**Budget split by marginal return.** The question is not which campaign has the best average cost but what the next dollar buys. Compute the incremental cost per result over a 3-day test of a 30% budget rise: (new spend − old spend) ÷ (new results − old results) [I] (why: [12-playbooks, 2.9](12-playbooks.md) for the 30% step and 3-day wait). With invented test results:

| Line | Spend a day: before → after | Results a day: before → after | Incremental cost | Value per result | Return on next USD 1,000 |
|---|---|---|---|---|---|
| Shop (its weeks 4 and 6 in 2.10, per day) | 300 → 390 | 9.7 → 12.9 | 90 ÷ 3.2 = 28.1 | 36 | 1,000 ÷ 28.1 × 36 = 1,281, so 1.28 |
| Leads | 150 → 195 | 5 → 6 | 45 ÷ 1 = 45 | 72 | 1,000 ÷ 45 × 72 = 1,600, so 1.60 |
| App | 500 → 650 | 41.7 → 51.1 | 150 ÷ 9.4 = 16 | 21 | 1,000 ÷ 16 × 21 = 1,312.5, so 1.31 |

[I] Rule: add money where the return per dollar is highest, in steps of at most 30% two days apart ([01-system-model, 2.6](01-system-model.md)); stop when it nears 1.0; do not add where it is below 1.0. Here all three lines are above 1.0, so all three may grow: leads first (1.60), then the app (1.31), then the shop (1.28). Repeat the test after every step: a line whose return falls below 1.0 stops there, because its next dollars cost more than the result is worth (for the shop, more than the order's USD 36 gross profit). Two cautions: the values count first-order or first-year profit only, not repeat purchases or returns ([00-foundations, 2.8](00-foundations.md)); and each budget has a floor from node 0.4 (the shop's USD 300 is exactly 10 × its USD 30 target), so money cannot be cut below the floor without failing the volume test.

Sources: F160, F161, F413

**Budget protection and automatic increases** ([03-campaign-structure, 2.4](03-campaign-structure.md); the pacing sums are on the [auction and pacing maths page](maths/auction-pacing.md)).

| Feature | What the platform says | Decision |
|---|---|---|
| Dynamic daily budget | A day can reach 125% (50 becomes 62.50); a week cannot exceed 7 × the daily budget [M] (why: [04-bidding-budget, 2.5](04-bidding-budget.md); [03-campaign-structure, 2.4](03-campaign-structure.md)) | Accept it; judge spend per week |
| Goal-based budget increase | Needs Target Cost per Result or Target ROAS bidding; both conditions (cost within target, 90% of budget spent) must hold; adds 20% of the original budget per step, up to 10 steps a day; on by default for new and copied campaigns under CBO or at ad group level [M] (why: [03-campaign-structure, 2.4](03-campaign-structure.md)) | Off for Shop and Leads (fixed monthly budgets); off for the app for 30 days, then test on Android: 200 × (1 + 0.2 × 10) = 600 on a very good day [I] |
| Safe Budget Increase | Optional, for Maximum Results; extra budget is used only when results stay within a target; not every account has it [M] (why: [03-campaign-structure, 2.4](03-campaign-structure.md)) | Not used |
| Smart+ Bid Protection | Credit when actual cost passes 1.2 × the bid; the campaign needs a minimum number of conversions a day (5 in the ad group for Sales and app installs, 2 for lead generation); budget cuts and some bid edits void a day, and the number of bid changes that does so differs by programme; wording of its window differs between pages [M] (why: [03-campaign-structure, 2.4](03-campaign-structure.md), [00-foundations, 2.5](00-foundations.md); the [GMV Max and Smart+ maths page](maths/gmv-max-smart-plus.md) compares the programmes) | Read the conditions in the account; do not design around it. Thresholds if present: shop 1.2 × 36 = 43.2; leads 1.2 × 45 = 54; Android app 1.2 × 18 = 21.6 [I] |

Sources: F151, F152, F153, F154, F155, F156, F414, F415, F416, F417, F418, F419, F420, F421, F422, F423, F424, F425, F426

**Copying campaigns** ([03-campaign-structure, 2.6](03-campaign-structure.md)).

| Situation | Rule | Why |
|---|---|---|
| Copy an ad group | Only after it passed review; one at a time, up to 20 copies | [M] (why: [03-campaign-structure, 2.6](03-campaign-structure.md)) |
| Copy a campaign | Allowed for auction campaigns of 20 ad groups or fewer; a draft is saved at once; not for Product Sales or sunset objectives; an iOS dedicated campaign cannot be copied as a whole campaign (F431, F434) | [M] (why: [04-bidding-budget, 2.5](04-bidding-budget.md)); module 03 says no page describes copying a whole campaign, so we follow the more specific page 04 [I] |
| A copy under CBO | The goal-based budget increase starts on: switch it off before activating | [M] (why: [03-campaign-structure, 2.4 and 2.6](03-campaign-structure.md)) |
| Smart+ and manual | Not in the same copy action; up to 30 ad groups into a Smart+ campaign | [M] (why: [03-campaign-structure, 2.2](03-campaign-structure.md)) |
| What a copy is for | Testing one change next to the original, or a different placement | [I] A copy keeps targeting, budget, bid and goal; whether it keeps learning is not stated, so treat it as a new learning start |

Sources: F82, F151, F427, F428, F429, F430, F431, F432, F433, F434, F435, F436

**Account limits.** The base quota of active Smart+ campaigns and of active ad groups follows the highest monthly spend in the past 12 months: under USD 1,500, 50; USD 1,500 to under USD 150,000, 200; USD 150,000 or more, 1,000; a notice appears at 80% [M] (why: [03-campaign-structure, 2.2](03-campaign-structure.md), [00-foundations, 2.9](00-foundations.md)). A new account has no spend history and so starts in the lowest tier, and every business here would be in the second tier after its first month [I]. Our projects use two to five active ad groups, far below either quota. Other limits: 15 dedicated iOS campaigns per app, 5 ad groups each, though another page says 30 in total (A2) [M] (why: [09-app, 2.7](09-app.md)); TikTok recommends 3 to 5 active ad groups per account [M] (why: [01-system-model, 2.6](01-system-model.md)).

Sources: F148, F313, F397, F437, F438, F439, F440, F441

**Naming convention.** The platform allows names up to 512 characters and a naming template at ad group level ([00-foundations, 2.5](00-foundations.md)) [M]. Our pattern keeps names short and sortable [I]:

```
Campaign:   OBJ_EVENT_TYPE_GEO_YYMM_vN      SAL_CompletePayment_SmartWeb_US_2612_v1
                                            LEAD_FormSubmit_SmartLead_US_2612_v1
                                            APP_StartTrial_iOSDed_US_2612_v1
Ad group:   AUD_BID_YYMM                    Broad_CC36_2612   Broad_MaxRes_2612
Asset/ad:   CONCEPT_FORMAT_HOOK_vN          Kitchen_UGC15s_Hook2_v3
```

A copy gets the next version number and the month it was made; a name never changes meaning, so reports and the change log can be joined on it.

Sources: F442

**Change log.** The platform records changes at account, campaign, ad group and ad level and lets you export them by category and time range ([00-foundations, 2.10](00-foundations.md)) [M]. It says what changed, not why. Keep your own log with one row per change: date and time in the account's time zone; who; object and ID; field, old value, new value; reason and the rule it follows; expected effect; review date; result at the review date. One change per campaign at a time, and after three days of delivery no more than 20% per change to bid or budget on the page that gives that figure ([00-foundations, 2.10](00-foundations.md)) [M]. The step sizes in the modules differ by page (20%, 30%, 40%, 50%); we use 30% after learning and 40% in learning, the About Budget figures, as the working rule [I] (why: [01-system-model, 2.6](01-system-model.md)). Part 2 gives a copy-ready template in 2.8.

Sources: F159, F160, F443, F444, F445, F446

**Revisit this section if…** a second ad account is opened; a campaign's incremental cost passes its break-even; a copy shows delivery to the same people as the original (overlap in the audience report); the account moves to a new quota tier; a feature in the table above changes its defaults.

### 2.7 The project in phases

A project is easier to run when you know which phase you are in, because each phase has its own question and its own way to fail. There are eleven phases (0 to 10). Each one below has an entry condition (what must be true before you start it), the steps (linked to where they are explained), an exit condition (what must be true before you leave it) and the usual mistake. Do not skip ahead: every exit condition protects the phase after it.

```
Phase 0  Economics and targets        -> one-page numbers
Phase 1  Tracking and data            -> acceptance tests passed
Phase 2  Account health, policy       -> account approved, payment tested
Phase 3  Build                        -> structure matches the trees
Phase 4  Launch and learning          -> learning passed or limited knowingly
Phase 5  Stabilise (weeks 3-4)        -> cost steady, numbers reconciled
Phase 6  Creative engine              -> new creative flows every week
Phase 7  Scale (months 2-3)           -> steps of 30% or less, marginal cost checked
Phase 8  Validate incrementality      -> a number for "what would have happened anyway"
Phase 9  Peak season                  -> planned, capped, returned to baseline
Phase 10 Steady state                 -> monthly and quarterly loop (2.8)
```

#### Phase 0: Economics and targets
- **Entry:** you know what you sell and what one sale, lead or paying user is worth.
- **Steps:** (1) Compute the break-even cost per result: the most you can pay for one result without losing money (why: the break-even and maximum cost per acquisition are our own arithmetic [I], [00, 2.8](00-foundations.md)). (2) Set a target below it, to leave room for lag and mistakes [I]. (3) Compute the daily budget as a multiple of the target: the platform's pages give multiples that depend on the campaign type, for example 10 times the current cost per result for a deep-conversion campaign and 10 times the expected cost per result per ad group for lead generation (why: [M], [01, 2.4](01-system-model.md); [08, 2.1 and 2.7](08-leads.md)). (4) Divide the budget by the target to get results per week and compare with the 50 conversions within 7 days that the platform cites for general auction ads before judging underperformance (why: [M], [01, 2.6](01-system-model.md)); the division is our own arithmetic [I]. (5) Run the volume test in [2.1](#21-tree-0-which-objective-or-campaign-type-which-optimization-event). (6) Write the stop-loss: the weekly cost per result above which you stop scaling (we use break-even) [I].
- **Exit:** a one-page sheet with break-even, target, daily budget, expected results per week and stop-loss.
- **Usual mistake:** choosing the budget first and discovering later that it cannot buy enough results to learn.

The three sheets, with arithmetic (all figures invented, [I]):

| | Shop | Cleaning company | Fitness app |
|---|---|---|---|
| Value of one result | gross profit per order = 80 x 0.45 = USD 36 | value per lead = 0.5 x 0.2 x 720 = USD 72 | value per trial = 0.35 x 60 = USD 21 |
| Break-even cost | USD 36 | USD 72 | USD 21 |
| Target | USD 30 (6 below break-even, 17%) | USD 30 | USD 12 |
| Daily budget | 9,000 / 30 = USD 300 | 4,500 / 30 = USD 150 | 15,000 / 30 = USD 500 |
| Budget as a multiple of target | 300 / 30 = 10 times | 150 / 30 = 5 times | 500 / 12 = 41.7 times |
| Results per day / per week | 300 / 30 = 10 / 70 | 150 / 30 = 5 / 35 | 500 / 12 = 41.7 / 292 |
| Verdict on the volume test | 70 is above 50: passes; at break-even cost 300 / 36 = 8.3 a day = 58 a week, still passes | 35 is below 50 and 5 times is below the 10 times guidance: **fails**, see Tree 0 and the project in 2.10 | 292 trials a week passes in total; split by system (iOS and Android) and by paid event it is tighter, see 2.10 |

Sources: F27, F43, F51

#### Phase 1: Tracking and data
- **Entry:** Phase 0 sheet exists; you hold admin rights on the ad account, the pixel, the catalog (or the CRM and the measurement partner) (why: an integration cannot finish without them [M], [12, 2.1](12-playbooks.md)).
- **Steps:** build the signal the tree chose: Pixel plus Events API with a shared event ID (why: both channels give the most complete count, and without the shared ID the two copies of one sale are not merged [M], [02, 2.6 and 2.7](02-signals.md)); purchase events with a numeric value above 0 and a currency code (why: value-based bidding and ROAS need them [M], [02, 2.3 and 2.12](02-signals.md)); Advanced Matching on (why: more events can be linked to a person [M], [02, 2.7](02-signals.md)); catalog connected and the content ID in the same format as the catalog's SKU ID (why: unmatched events cannot teach the system which product to show [M], [07, 2.4](07-catalog-commerce.md)); for leads, an Instant Form connected to the CRM and a CRM event set (why: later outcomes can be sent back [M], [08, 2.6](08-leads.md)); for the app, the app registered with its TikTok App ID, the measurement partner and SDK connected, and the SKAN 4.0 transition done for iOS (why: iOS 14.5+ campaigns are dedicated ones built around SKAN [M], [09, 2.4 to 2.7](09-app.md)).
- **Acceptance tests:** run all that apply and write each result down.

| # | Test | Pass means | Why |
|---|---|---|---|
| A1 | Open the site with the Pixel Helper extension | page view, view content, add to cart, checkout and purchase fire once each | [02, 2.12](02-signals.md) [M] |
| A2 | Send one server event with the test event code, then **delete the code** | the event shows in Test Events; after the code is removed, live events are recorded | events carrying the test code are not recorded as live [M], [02, 2.12](02-signals.md) |
| A3 | Place a test order with a 100% coupon or a test card | purchase appears with `value` > 0 as a plain number and a valid `currency` | [02, 2.3 and 2.12](02-signals.md) [M] |
| A4 | Compare the event ID in the browser copy and the server copy of the same test order | identical | dedup depends on it [M], [02, 2.7](02-signals.md) |
| A5 | Place 10 test orders and count them in Events Manager after waiting | exactly 10, not 20 (allow up to 2 hours for status, up to 24 hours for full data) | [02, 2.2](02-signals.md) [M]; the 10-order test is our own [I] |
| A6 | Check Advanced Matching and that every server event has at least one identifier | on; email and phone hashed | [02, 2.7](02-signals.md) [M] |
| A7 | Catalog: compare content IDs with SKU IDs; read the match rate | same format; rate above 90% (the pages state this for Video Shopping Ads; the same gate for other catalog ads is ours [I]) and about steady over 7 days | [07, 2.4](07-catalog-commerce.md), [02, 2.12](02-signals.md) [M] |
| A8 | Leads: submit 5 test leads; upload one CSV row of CRM outcomes | leads reach the CRM with the Lead ID; matched events above 0 within about 10 minutes; file saved as UTF-8, time in seconds, GMT | [08, 2.6](08-leads.md) [M] |
| A9 | App: install on a test device, trigger the trial event | event reaches the measurement partner and TikTok; purchase postback carries revenue and currency | [09, 2.4 and 2.5](09-app.md) [M] |
| A10 | Read the event list for prohibited data (health or financial details) | none | [02, 2.12](02-signals.md) [M] |

- **Exit:** every applicable test passed and is recorded in the change log (2.8).
- **Usual mistake:** declaring the signal done after the Pixel Helper shows green. The Helper checks the browser only; it cannot show double counting or a missing value.

Sources: F107, F128, F170, F172, F173, F176, F253, F255, F261, F262, F284, F310, F325, F354, F356, F447, F448, F449, F450, F451, F452, F453, F454, F455, F456, F457, F458, F459, F460, F461, F462, F463, F464, F465, F466, F467, F468, F469

#### Phase 2: Account health and policy pre-check
- **Entry:** Phase 1 passed; the Business Center owns the ad account, pixel and catalog (our setup choice [I]; the pages state that the catalog and the pixel or app must belong to the same Business Center account, and a partner can be given access to share them [M], [07, 2.4](07-catalog-commerce.md)).
- **Steps:** (1) Submit the account for approval and fix the promoted web address if it cannot be verified (why: ads do not run until approval; most reviews take under 24 hours [M], [25, 2.7](25-admin-billing.md)). (2) Check whether business verification is needed now or will be at a spend threshold the pages do not state, and prepare documents that match exactly, valid for at least 30 days (why: the most common cause of rejection is the wrong document type; documents must be valid for at least 30 days from submission and the legal name and licence ID must match exactly [M], [25, 2.7](25-admin-billing.md)). (3) Read your ads and landing page against the common failures: claims that disagree with the site, no return policy, a broken page, audio problems (why: [M], [13, 2.2](13-policy-privacy.md)); read the restricted lists for your category (weight-loss claims for a fitness app; [13, 2.5](13-policy-privacy.md)). (4) Choose the billing option knowingly: automatic payment cannot be changed back to manual (why: [M], [25, 2.2](25-admin-billing.md)); test the payment method, fund a prepaid balance above the alert level, and read the balance alert rule (it turns on at three times the average daily spend of the last 7 days [M], [25, 2.2](25-admin-billing.md)). (5) Set roles by least access (why: [25, 2.6](25-admin-billing.md), [00, 2.4](00-foundations.md)).
- **Exit:** account approved, account health Good, payment tested, every launch creative pre-read against policy (the shop has 8, the cleaning company 6, the app 5 per ad group).
- **Usual mistake:** meeting ad review for the first time on launch day.

Sources: F126, F127, F470, F471, F472, F473, F474, F475, F476, F477, F478, F479

#### Phase 3: Build
- **Entry:** Phase 2 exit.
- **Steps:** build exactly what the trees chose ([2.1](#21-tree-0-which-objective-or-campaign-type-which-optimization-event) to [2.6](#26-one-account-several-objectives)); apply the naming convention and open the change log with the build entry; submit ads for review at least a day before launch because most ads are reviewed within 24 hours and some take longer [M], [13, 2.1](13-policy-privacy.md) (a lead form review can take up to 24 hours [M], [12, 2.4](12-playbooks.md)); set a calendar block named "hands off" for the first 7 days (why: significant changes before the learning phase finishes are listed as a risk of restarting it [M], [01, 2.6](01-system-model.md)).
- **Exit:** the structure matches the tree; every ad is approved; the "hands off" block exists.
- **Usual mistake:** building more ad groups than the budget can feed. With a campaign budget, each ad group needs at least 5 times the target cost per result [M], [04, 2.5](04-bidding-budget.md): USD 300 a day at a USD 30 target feeds at most 2 ad groups (300 / 150); Tree S (2.2) chose one.

Sources: F49, F56, F57, F236, F480, F481

#### Phase 4: Launch and learning
- **Entry:** Phase 3 exit and the tracking tests recorded.
- **Steps:** follow [12, 2.2 to 2.5](12-playbooks.md) for the launch of your campaign type and [12, 2.6](12-playbooks.md) for the first 14 days. Add the daily 5-minute fault check from [2.8](#28-operating-cadence). Do not change bid, audience, creative or budget in the first 7 days; do not pause.
- **Exit:** the campaign type's learning figure is reached (the pages give 50 conversions within 7 days for general auction ads, at least 50 in a week for scaling conversion campaigns, and over 20 in the first week for new Search Ads [M], [01, 2.6](01-system-model.md)) and three days of stable cost have passed (our own condition [I]); or you have written "limited learning accepted" with the reason (Tree 0).
- **Usual mistake:** reading cost per result on day 2 as a verdict (why: ROAS and cost before exit are not accurate [M], [01, 2.6](01-system-model.md)).

Sources: F27, F28, F30, F57, F482, F483, F484, F485

#### Phase 5: Stabilise (weeks 3 and 4)
- **Entry:** learning passed.
- **Steps:** monitor cost per result over three days (why: [M], [12, 2.6](12-playbooks.md)); decompose any change into CPM, CTR and CVR before touching anything (why: each term points to a different cause [I], [11, 2.1](11-diagnostics.md)); run the first reconciliation of platform numbers with the store, the CRM or the measurement partner (2.8, monthly); make the first budget step only if three stable days are on record.
- **Exit:** cost per result within 10% of target for three days in a row [I]; the reconciliation gap explained.
- **Usual mistake:** raising the budget before the numbers reconcile, which scales a measurement error.

Sources: F486

#### Phase 6: Creative engine
- **Entry:** Phase 5 exit (a stable baseline lets you see what a new creative changes).
- **Steps:** use at least 6 assets in Smart+ Web and add a new creative about once a week or when fatigue shows, and 2 to 5 videos when you raise the budget or see fatigue (why: [M], [12, 2.8](12-playbooks.md)); test one variable at a time, with the split-test settings in [06, 2.10](06-creative.md); bring in creator posts as Spark Ads with an authorization long enough to outlast the ad's end date and with disclosure switched on (why: [M], [06, 2.3](06-creative.md), [23, 2.8](23-creators-branded-content.md)); keep Spark and non-Spark ads in separate Smart+ Web campaigns because they cannot be mixed in one (why: [M], [12, 2.2](12-playbooks.md)).
- **Exit:** a standing weekly cycle: brief, make, upload, review by creative.
- **Usual mistake:** waiting for fatigue before making anything. The platform's signs of fatigue (cost per result twice the campaign's, or a falling click rate or conversion rate over 2 days [M], [00, 2.7](00-foundations.md)) arrive after money has been wasted.

Sources: F70, F162, F164, F487, F488, F489, F490, F491, F492

#### Phase 7: Scale (months 2 and 3)
- **Entry:** three stable days after learning, plus the creative engine running.
- **Steps:** follow [12, 2.9](12-playbooks.md): at most 30% per step after learning, no more often than every two days, observe 2 to 3 days, add 2 to 5 creatives with each increase. After each step compute the **marginal cost**: extra spend divided by extra results. If it exceeds break-even, stop (why: the average can look fine while the last dollar loses money [I]). Add a new campaign only for a new job (retargeting, catalog, a new objective), not to split data.
- **Exit:** the marginal cost reaches the stop-loss, or the budget limit from Phase 0 is reached.
- **Usual mistake:** raising a budget in one move to "use the good days" (see the Shop project, week 8).

Sources: F160, F164, F493, F494

#### Phase 8: Validate incrementality
- **Entry:** stable spend for at least 4 weeks; reconciliation clean.
- **Steps:** attribution only credits touches the platform sees, so ask what would have happened anyway. The platform's tools: a split test compares two ways of running ads against each other on non-overlapping audiences. The Ads Manager toggle, set when you create a campaign, compares two ad groups (at least 7 days and at most 60, estimated power of at least 80%, results at 90% confidence [M], [06, 2.10](06-creative.md)); the campaign-level flow in Experiment Manager (Alpha) compares two campaigns entered by their Campaign IDs, and its page says only that the estimated power must be sufficient, with no figure [M], [10, 2.7](10-measurement.md); the pages do not say whether it is the same as the Custom option [I]. The [split-test and lift-study statistics page](maths/lift-tests.md) sets out the sums. A split test tells you which setup is better, not whether ads beat no ads. A Conversion Lift Study compares exposed people with a holdout (our definition [I]); the platform says eligibility needs a minimum ad spend that depends on objectives and study scope, gives no figure, and advises starting with a single cell [M] (why: [04, 2.10](04-bidding-budget.md), [10, 5](10-measurement.md)); asking your account manager is our suggestion, since the pages name that route only for Brand Lift [I]. A post-purchase survey (shop sales only) gives the customer's own answer (why: [M], [10, 2.9](10-measurement.md)). For leads and apps, where no lift tool is documented here, use an intake question or an organic-baseline comparison and call it a weak signal [I]. A media mix model works on totals over time instead; TikTok offers data for one on request, and [TikTok data for media mix models](maths/mmm-data.md) says what the request offers and what the pages leave unstated (why: [10-measurement, 2.1](10-measurement.md), [24-reporting-brand-measurement, 2.7](24-reporting-brand-measurement.md)).
- **Exit:** one written number (for example "80% of attributed purchases are extra") and a decision that follows from it.
- **Usual mistake:** running an underpowered test and treating a gap that is probably noise as a result.

Sources: F495, F496, F497, F498, F499, F500, F501, F502

#### Phase 9: Peak season
- **Entry:** a calendar of the peak dates, set 4 weeks ahead.
- **Steps:** prepare creative and landing pages early; use a planned budget schedule rather than live edits (a scheduled increase cannot exceed 8 times the base budget, and large planned jumps can still trigger learning [M], [04, 2.8](04-bidding-budget.md)); do not treat the 8 times cap as a target, keep steps near 30% [I]; check payment limits and balance for the higher spend; freeze structural changes; plan capacity for the extra leads or support.
- **Exit:** budget back to the baseline; peak results logged separately from baseline.
- **Usual mistake:** judging the baseline by peak weeks, or the reverse.

Sources: F481, F503, F504

#### Phase 10: Steady state
- **Entry:** Phases 0 to 9 done at least once.
- **Steps:** run the cadence in [2.8](#28-operating-cadence); each quarter review structure, redo the incrementality check and reset targets from fresh economics; retire the weakest ad groups before approaching the account's active ad group quota (why: [M], [00, 2.3](00-foundations.md)); keep the catalog active (a catalog with no advertising activity for 28 days is frozen [M], [11, 2.5](11-diagnostics.md)).
- **Exit:** none; it is a loop.
- **Usual mistake:** leaving the project alone because it "works", until the creative, the feed or the policy has drifted.

Sources: F505, F506, F507

### 2.8 Operating cadence

Four rhythms keep a project calm: a short daily check for faults, a weekly review for decisions, a monthly reconciliation for truth, and a quarterly review for structure and targets. The daily check finds breaks; it does not optimise. Most expensive mistakes come from optimising on a day's data (why: results arrive with a delay and cost before learning is inaccurate [M], [01, 2.6](01-system-model.md), [02, 2.2](02-signals.md)).

Sources: F485, F508

#### Daily: the 5-minute fault check
Do it at the same time each day, in the account's time zone (why: scheduling and reporting follow the account time zone, which cannot be changed [M], [10, 2.5](10-measurement.md)). Act only on faults.

1. **Spend against budget**, per campaign. A single day may differ from the budget; for a USD 50 budget the platform allows USD 37.50 to 62.50 a day inside a weekly cap (why: dynamic daily budget [M], [03, 2.4](03-campaign-structure.md)). Zero spend, or spend far outside this band, is a fault.
2. **Status column**: any ad, ad group or campaign in a review, approval or balance status, such as rejected or Insufficient account balance (why: these statuses stop delivery [M], [11, 2.2](11-diagnostics.md)). Another label that is not Active, such as Partial delivery, deserves a look [I]; Under Review needs no action.
3. **Count check**: platform purchases or leads for yesterday against the store, CRM or measurement partner for the same day. The platform may not report more than the store counted in total. If it does, suspect double counting (why: [02, 2.7](02-signals.md) [M]; the daily comparison is our own [I]).
4. **Balance and payment**: balance against the alert level (at or below three times the average daily spend of the last 7 days [M], [25, 2.2](25-admin-billing.md)); card expiry in the next 30 days [I].
5. **Signal health**: Events Manager shows the data connection as Active (event data in the past 7 days) and the Diagnostics section has no open errors (why: [02, 2.2 and 2.12](02-signals.md) [M]; checking it daily is our own routine [I]).
6. **Notices**: account health, Ad Assistant diagnosis, email from the platform (why: a jump from Good to Poor can mean unpaid payment or account risk [M], [13, 2.2](13-policy-privacy.md)).
7. **Log**: write "no change" or the fault in the change log.

Sources: F102, F156, F174, F176, F414, F509, F510, F511, F512, F513, F514, F515, F516, F517, F518, F519, F520, F521

#### Weekly: the review
Run the checklist in [12, 2.7](12-playbooks.md) first (saved custom report, last 7 days against the previous 7, learning status, the metric that matches the objective, score and diagnosis, creative age, audience width, at most one change per campaign). Then add the items this module needs:

- **Decompose the movement.** CPA = (CPM / 1,000) / (CTR x CVR); rank the three changes by size and act on the largest (why: [11, 2.1](11-diagnostics.md) [I]).
- **Marginal cost** after any budget step: extra spend / extra results. Compare with break-even (why: [I], [2.7](#27-the-project-in-phases), Phase 7).
- **Funnel table for leads**: leads, qualified, contracts, from the CRM, not only the platform (why: [08, 2.6](08-leads.md)).
- **Mature cohorts for iOS**: read installs from at least 4 days ago, because the first SKAN postback matures on day 4 and the second on day 14, and a conversion can still arrive up to 72 hours late (why: [M], [10, 2.6](10-measurement.md)).
- **Open incidents and decisions**: close or carry forward each one.

Sources: F522, F523, F524, F525

#### Monthly: reconcile, audit, check changes
1. **Reconcile** platform results with the store (orders), CRM (leads and contracts) or measurement partner (installs and trials) for the same dates, time zone and attribution window. Differences have structural causes: dating by click or impression time against event time, different windows, last-click models in measurement partners, and conversions that TikTok models when it cannot see them (why: [M], [10, 2.5 and 2.10](10-measurement.md); the [attribution maths page](maths/attribution.md) works a bridge from store orders to reported conversions). Write the gap as a ratio and track it; investigate when it moves by more than 10 percentage points month on month [I].
2. **Creative audit**: age, spend share and cost per result for each creative; keep a pipeline of at least the next 4 to 6 assets ready (our own working size [I]; the platform's Account Optimization recommendations, which not every account gets, give as one example at least 12 videos a month in Smart+ or GMV Max campaigns [M], [00, 2.12](00-foundations.md)).
3. **Account health**: status, active ad group count against the quota [M], [00, 2.3](00-foundations.md), roles, and the expiry dates of verification documents, cards and Spark authorizations (these checks are our own list [I]), and feed freshness (a feed not updated in 7 days raises an issue [M], [11, 2.5](11-diagnostics.md)).
4. **Policy and product changes**: read [15-sources-changelog](15-sources-changelog.md) and the Help Center notices; write down any change that touches a setting you use.
5. **Billing**: invoices against spend; check that the billing threshold and bill date behave as expected (why: [M], [25, 2.2](25-admin-billing.md)).

Sources: F506, F526, F527, F528, F529, F530, F531, F532, F533, F534, F535, F536

#### Quarterly: structure, incrementality, targets
1. **Structure review**: which ad groups spend very little (under 1% of the account is our threshold [I]); pause or delete them when you approach the ad group quota (F505) (why: [M], [00, 2.3](00-foundations.md)); compare the structure with the trees, which may point elsewhere after growth.
2. **Incrementality**: repeat the Phase 8 check or read the last one against what changed.
3. **Targets reset**: recompute margin, conversion rates and values from the last 90 days and reset the target and stop-loss (why: the economics drift [I]).

Sources: F505

#### Templates
Copy these into your own sheet or document. Keep one line per change.

```
CHANGE-LOG ENTRY
Date and time (account time zone):
Who:
Level and object (account / campaign / ad group / ad / data): 
Name (follows the naming convention):
What changed (from -> to):
Why (the rule or reason, with module link):
Expected effect and when to read it:
Learning-phase status before the change (in learning / passed / n.a.):
Reversal plan (how to undo, and the cost of undoing):
Next review date:
```

```
WEEKLY REVIEW SHEET
Week of:            Reviewer:
Campaign | Spend | Results | Cost per result | Target | In learning? 
Previous 7 days comparison (spend, results, cost):
CPM | CTR | CVR this week vs last (which moved most?):
Platform vs store / CRM / measurement partner (ratio):
Marginal cost of last budget step:
Creative: oldest active asset, new assets added, fatigue signs:
Account health, balance, notices:
Open incidents:
The one change per campaign this week (or "none") and its change-log number:
```

```
INCIDENT RECORD
ID:                 Opened (date, time):        Owner:
Symptom (what number moved, by how much, since when):
First check made and result:
Causes ruled out (cheapest first):
Cause found:
Action taken (change-log numbers):
Money or results lost (estimate, with arithmetic):
Prevention added (rule, test, alert):
Closed (date) and how we know it is fixed:
Playbook row used (2.9 number):
```

```
DECISION RECORD
Date:               Decision owner:
Question:
Options considered (at least two):
Evidence for each (with tag [M] [P] [S] [A] [I]):
Rule followed (module and section) or why we depart from it:
Choice made:
What would prove us wrong, and when we will look:
Reversal plan:
```

### 2.9 Incident playbooks

Every incident has the same shape: **symptom** (what you see), **first check** (the cheapest look that splits the problem in two), **likely causes** (cheapest to rule out first), **action**, **prevention**, **link**. Open an incident record (2.8) before you start, and make one change at a time so you know what worked (why: several simultaneous edits hide the cause [I], [11, 2.1](11-diagnostics.md)). Where the platform does not say what happens (for example whether lost events are backfilled), the line says so and gives a choice tagged [I].

#### A. Signals and data

#### 1. Tracking break after a site change.
- Symptom: purchases or leads fall to near zero within a day while the store still takes orders; Events Manager shows no recent event.
- First check: Events Manager for events recording in the last 24 hours, then the Pixel Helper on the checkout and thank-you pages. Remember that status can lag up to 2 hours and full data up to 24 hours (why: [M], [02, 2.2](02-signals.md)); compare with the store before alarming.
- Causes: a test event code left on server events (events then are not recorded) [M]; and, from our own checklist [I]: the theme or checkout update removed the Pixel code or loaded it twice; an event rule tied to a page address that changed; an expired access token or a disconnected partner integration; a consent banner blocking the Pixel (why: [02, 2.2 and 2.12](02-signals.md)).
- Action: restore the signal first; do not edit campaign settings while the signal is down. The platform does not say whether missed events are recovered, so assume not and mark the dates in the change log [I].
- Prevention: re-run tests A1 to A5 (2.7) after every site, theme, checkout or integration change, and log the change.
- Link: [02, 2.2 and 2.12](02-signals.md).

Sources: F172, F460, F461, F537, F538, F539, F540

#### 2. Double counting (the platform reports more than the store or CRM).
- Symptom: platform purchases exceed total store orders for the same day; cost per result looks too good.
- First check: take one order number and look for two purchase events in Test Events; compare the event ID of the browser copy and the server copy.
- Causes: the server made its own event ID instead of reusing the browser's [M]; two Pixels installed (an old integration left on) [M]; a partner integration and a custom server both sending; overlapping URL keywords in an event rule firing twice [M] (why: [02, 2.7](02-signals.md)).
- Action: make both copies carry the same ID; remove the duplicate; recompute cost per result for the affected dates from store data; note that the system learned from the inflated signal and expect a short settling period [I].
- Prevention: test A4 and A5; the daily count check (2.8).
- Link: [02, 2.7](02-signals.md).

Sources: F102, F176, F541, F542

#### 3. Match or data-quality drop.
- Symptom: counts look normal but Events Manager diagnostics warn, or CRM and catalog matching falls.
- First check: Events Manager diagnostics; whether Advanced Matching and first-party cookies are still on.
- Causes: a settings reset after a partner-integration update; server events without email, phone or IP and user agent; email sent raw or badly formatted instead of normalised and hashed [P, vendor guide]; consent changes (why: [02, 2.7 and 2.8](02-signals.md)). The platform publishes no match-quality score or target, so judge by the trend [I].
- Action: restore the identifiers and re-test (A6).
- Prevention: after any integration update, repeat A6.
- Link: [02, 2.7](02-signals.md).

Sources: F543, F544, F545, F546

#### 4. Feed or catalog errors.
- Symptom: products not showing, "unavailable" products, Errors in the Diagnostics tab.
- First check: Catalog Manager Diagnostics (total, available, active products); download the issue report as CSV.
- Causes: images under 500 x 500 pixels; image link not ending in .jpeg or .png; image host blocking TikTok's addresses; a link that does not start with http; emoji in text; a feed not updated in 7 days; a catalog frozen because it had no advertising activity for 28 days; missing GTIN; a disapproval (why: [M], [11, 2.5](11-diagnostics.md)).
- Action: fix at the source, not item by item; re-upload; if the display looks stale, add &reset_cache=1 to the page address; appeal only a disapproval you believe is wrong.
- Prevention: schedule the feed daily; monthly check (2.8); do not leave the catalog idle for weeks.
- Link: [11, 2.5](11-diagnostics.md), [07, 2.3](07-catalog-commerce.md).

Sources: F507, F533, F547, F548, F549, F550, F551, F552, F553

#### 5. Catalog match-rate drop.
- Symptom: the match rate falls by about 20 points or more against last week; catalog ads under-deliver.
- First check: Catalog Manager, Event Sources, for which event type fell; export the unmatched content IDs and compare them with the catalog's IDs.
- Causes: the ID format changed after a theme or platform update (for example SKU-1001 against 1001) [I]; variants sent where the catalog holds product groups; items missing from the catalog; events without a content ID (events built with Event Builder may send none: node S1); products split across several catalogs [M] (why: [07, 2.4](07-catalog-commerce.md)).
- Action: send exactly the catalog's value; keep one catalog; wait for new events, because the rate moves only as events arrive.
- Prevention: test A7 after any site change and read the match rate weekly (our routine [I]); the platform says the match rate should stay about the same over a 7-day window and that a change of plus or minus 20% can indicate a misconfiguration [M], [02, 2.10](02-signals.md).
- Link: [07, 2.4](07-catalog-commerce.md), [02, 2.10](02-signals.md).

Sources: F109, F111, F129, F464, F554, F555, F556, F557

#### 6. Offline or CRM upload errors.
- Symptom: matched events show 0; "No recent activity" after a week; leads upload but do not match.
- First check: file saved as .CSV in UTF-8; each row has an event type, a timestamp in seconds in GMT, and a Lead ID, or email or phone; wait 10 minutes (sync) to 2 hours (full upload) before concluding.
- Causes: local time instead of GMT; wrong encoding; no identifier; the same event sent by two routes; an event sent before the action happened (why: [M], [08, 2.6](08-leads.md)); statuses not mapped to funnel stages is our own guess [I].
- Action: correct and re-upload; send updates weekly.
- Prevention: test A8 before launch and after any CRM change.
- Link: [08, 2.6](08-leads.md), [02, 2.11](02-signals.md).

Sources: F254, F255, F262, F263, F558

#### 7. App measurement gaps on iOS.
- Symptom: iOS trials near zero or erratic for days; many installs with no conversion value.
- First check: how many days since the install week (the first postback starts to appear on day 3 and matures on day 4; the second starts day 9 and matures day 14; a conversion can also be delayed by up to 72 hours, and TikTok advises waiting 72 hours after launch and after each adjustment) [M] (why: [10, 2.6](10-measurement.md)); the "SKAN Privacy Withhelds" metric; installs per day for the dedicated campaign.
- Causes: reading data too early; fewer than 90 installs a day, so Apple withholds the conversion value; a schema not ready for SKAN 4.0; a pause that froze the source identifier; the first week after the move to SKAN 4.0 (4 to 5 days of volatility, no budget changes for a week) [M] (why: [09, 2.6 and 2.7](09-app.md), [10, 2.6](10-measurement.md)).
- Action: wait for maturity; add budget so installs reach 90 a day; confirm the schema with the measurement partner.
- Prevention: size the budget as installs a day (at USD 3 per install, 90 installs need USD 270 a day [I]); read mature cohorts only.
- Link: [09, 2.6 and 2.7](09-app.md), [10, 2.6](10-measurement.md).

Sources: F37, F39, F365, F525, F559, F560, F561, F562, F563

#### 8. App event break after a release.
- Symptom: the trial event vanishes from TikTok (and perhaps the measurement partner) after a new app version while installs continue.
- First check: the measurement partner's event dashboard; Events Manager app event status (recording within the last 7 days, or "No recent event").
- Causes: the event was renamed or dropped in the build; an SDK upgrade; a TikTok App ID that no longer matches the app ID (the SDK then does not initialise) [M] (why: [09, 2.2 and 2.4](09-app.md), [10, 2.5](10-measurement.md)).
- Action: ship a fix; leave the optimisation event unchanged so you do not reset learning.
- Prevention: add "events arrive in the measurement partner and TikTok" to the release checklist (test A9).
- Link: [09, 2.4](09-app.md).

Sources: F296

#### B. Policy, account and payment

#### 9. Ad disapproval.
- Symptom: an ad shows Not approved and does not serve.
- First check: open the status action card and read the policy reason; a grey star means Smart Fix is available [M] (why: [01, 2.8](01-system-model.md)).
- Causes: a claim that disagrees with the website ("up to 50% off" against 30%), symbols in place of letters, poor or missing audio, a broken landing page, no return policy, a weight-loss claim [M] (why: [13, 2.2](13-policy-privacy.md), [01, 2.8](01-system-model.md)).
- Action: fix and resubmit; read a Smart Fix repair before applying it because it replaces the original; appeal only when sure (an appeal re-reviews the whole ad group and a One Click Appeal is allowed once per ad group [M], [11, 2.6](11-diagnostics.md)); do not edit an ad under review.
- Prevention: the Phase 2 pre-read; keep spare approved creatives live (at least 6 assets in Smart+ Web) so one rejection does not stop delivery.
- Link: [01, 2.8](01-system-model.md), [13, 2.2](13-policy-privacy.md).

Sources: F476, F477, F478, F479, F564, F565, F566, F567, F568, F569, F570, F571, F572, F573

#### 10. Account suspension or restriction.
- Symptom: account health shows Poor or an alert says the account is suspended; all ads stop.
- First check: Account health, then Suspension Details for the reason.
- Causes: repeated violations (Poor health leads to suspension), a severe violation (immediate), a payment-policy breach, suspected takeover, missing Brand Check documents, tax ID validation not finished in 30 days [M] (why: [25, 2.8](25-admin-billing.md)).
- Action: for a first violation you have 30 days to fix or appeal before the suspension becomes permanent; file one appeal per incident through Submit Appeal, answer any request within 48 hours, and do not open new ad accounts meanwhile [M] (why: [25, 2.8](25-admin-billing.md)). A suspended account can change only delivery status, so plan the weeks without it [M] (why: [25, 2.8](25-admin-billing.md)).
- Prevention: clear every "Attention needed" task before its deadline; keep rejected ads low; two-person review of new creative.
- Link: [25, 2.8](25-admin-billing.md), [13, 2.2](13-policy-privacy.md).

Sources: F519, F521, F574, F575, F576, F577, F578, F579, F580, F581, F582, F583, F584, F585

#### 11. Business verification block.
- Symptom: a notice with a countdown, or a rejected verification, with campaigns at risk of pausing.
- First check: Account Setup, Basic Information, Account Status, for the stated reason.
- Causes: wrong document type; the legal name or number not matching the profile exactly; a document already linked to another account; two identical submissions; a document valid for fewer than 30 days from upload [M] (why: [25, 2.7](25-admin-billing.md)).
- Action: submit one matching document; review takes 1 to 5 business days on one page and up to two business days on another, so plan for up to 5 and act on the first day of the countdown [M] [I]; finishing before the deadline keeps campaigns running (why: [M], [25, 2.7](25-admin-billing.md)).
- Prevention: prepare documents in Phase 2; the spend threshold is not stated, so treat it as possible from the first day [I].
- Link: [25, 2.7](25-admin-billing.md), [00, 2.2](00-foundations.md).

Sources: F182, F204, F471, F475, F586, F587, F588, F589, F590, F591, F592

#### 12. Payment failure.
- Symptom: ads stop with an insufficient-balance or payment-failed message.
- First check: Payment management: balance against the daily budget, card status, payment limit.
- Causes: an expired card; a bank authorisation failure; a payment limit reached; a card that does not support 3D Secure, or a VPN or pop-up blocker stopping the 3D Secure page (why: [M], [11, 2.7](11-diagnostics.md), [25, 2.2](25-admin-billing.md)). Under automatic payment, an unpaid balance pauses campaigns and can suspend the account [M].
- Action: fix the method, add funds, then re-check status. A pause of more than 24 hours can send some campaign types back into learning (value-based and gross-revenue campaigns are named) [M] (why: [12, 2.2 and 2.6](12-playbooks.md)), so look at cost for a week afterward [I].
- Prevention: a backup method on file; calendar the card expiry; the daily balance check (2.8).
- Link: [25, 2.1 and 2.2](25-admin-billing.md).

Sources: F521, F593, F594, F595, F596, F597, F598, F599, F600, F601

#### 13. Policy or product change.
- Symptom: a setting moves or disappears, a new requirement appears, a feature changes name.
- First check: [15-sources-changelog](15-sources-changelog.md) and the Help Center notice.
- Causes: a platform change. One example the pages state: from January 2026 new campaigns must link a real TikTok account instead of a custom identity [M] (F602) ([03, 2.9](03-campaign-structure.md)). Not affected for now: the Branded Mission objective, Sales with TikTok Shop, campaigns with Smart Creative on, manual campaigns using a catalog, and campaigns placed only on Pangle or the Global App Bundle (F603) [M].
- Action: test in a draft; update the checklist and write a change-log entry.
- Prevention: the monthly change check (2.8).
- Link: [15-sources-changelog](15-sources-changelog.md).

Sources: F602, F603

#### 14. Spark Ads authorization expires or is revoked.
- Symptom: an ad stops delivering and shows an error code such as 4025 (expired), 900010 (ends before the ad's end time) or not_public_video.
- First check: the authorization end date against the ad's end date.
- Causes: a short duration chosen (7, 30, 60 or 365 days are the options), so the authorization ends before the ad; the post code or video was deleted; the post is not public [M] (why: [06, 2.3](06-creative.md)). A creator revoking the authorization is our assumption, not a platform statement [I].
- Action: the creator extends or reissues the code; or pick another post.
- Prevention: request 60 days or longer, calendar every end date, keep two spare posts per ad group.
- Link: [06, 2.3](06-creative.md), [23, 2.8](23-creators-branded-content.md).

Sources: F488, F489, F604, F605, F606

#### C. Delivery and cost

#### 15. Under-delivery.
- Symptom: spend far below budget; few impressions.
- First check: the status column, then balance and budget (the checklist in [11, 2.4](11-diagnostics.md) runs in this order).
- Causes: status or review; balance; schedule with the account time zone [M] (why: [11, 2.4](11-diagnostics.md), [04, 2.2](04-bidding-budget.md)). Other pages add a bid that is too low (F609, F140) and targeting that is too narrow (F612) [M]. Weak creatives, too little budget and a lifetime budget can also limit spending [I]: when spending is low, one page suggests new creatives, a gradually higher budget, or a daily budget instead of a lifetime one (F610, F611) [M].
- Action: one change at a time. For a cost cap, raise it toward the target in steps [I]; the platform says to set the bid equal to the target cost per result, and that a low bid leads to insufficient delivery [M].
- Prevention: Tree 0 volume test; set the cap at the target or above it (Tree S starts at break-even and steps down), not below the target.
- Link: [11, 2.4](11-diagnostics.md), [04, 2.2](04-bidding-budget.md).

Sources: F133, F140, F510, F512, F513, F607, F608, F609, F610, F611, F612

#### 16. Spend above the daily budget.
- Symptom: a day's spend of 120% to 150% of the budget.
- First check: is it inside the 25% band and the weekly cap of 7 times the budget (dynamic daily budget)? Is goal-based budget increase on (20% of the original budget per step, up to 10 steps a day, so up to 3 times the entered budget)? Is Safe Budget Increase, a schedule or a GMV Max auto increase active? [M] (why: [03, 2.4](03-campaign-structure.md), [12, 2.9](12-playbooks.md)).
- Causes: any of the above; the goal-based increase is on by default for new and copied daily-budget campaigns under CBO [M] (why: [03, 2.4](03-campaign-structure.md)).
- Action: read spend by week, not by day; switch off the tool if you do not want it.
- Prevention: write the tool settings into the change log when a campaign is created or copied.
- Link: [03, 2.4](03-campaign-structure.md).

Sources: F151, F152, F153, F156, F414, F504, F613, F614

#### 17. Learning phase not passed.
- Symptom: weeks of learning status or fewer than 50 conversions in 7 days; volatile cost.
- First check: conversions in the last 7 days; budget against 10 times the cost per result; the number of ad groups sharing the budget.
- Causes: budget too small for the event; too many ad groups; a narrow audience; an event too deep in the funnel; repeated edits restarting learning; a cap set too tight (why: [01, 2.6](01-system-model.md), [12, 2.6](12-playbooks.md)).
- Action, in the platform's words: optimise the creative, broaden targeting or increase the bid [M] (why: [12, 2.6](12-playbooks.md)); the options in Tree 0 follow if the volume test failed: raise the budget, merge ad groups, move to an earlier event, or accept limited learning knowingly.
- Prevention: do the volume test before launch.
- Link: [01, 2.6](01-system-model.md), [2.1](#21-tree-0-which-objective-or-campaign-type-which-optimization-event).

Sources: F49, F56, F407, F615, F616, F617

#### 18. Sudden rise in cost per result.
- Symptom: cost per result up 20% or more against the previous equal period.
- First check: the change log (what did we change?), then learning status, balance and signal health; then the decomposition.
- Causes: CPM up (auction, budget or audience change, season) points to delivery settings; CTR down points to creative; CVR down points to the page, price or tracking (why: [11, 2.1](11-diagnostics.md) [I]).
- Action: act on the largest term only.
- Prevention: weekly decomposition.
- Link: [11, 2.1](11-diagnostics.md).

#### 19. Reporting lag mistaken for a drop.
- Symptom: yesterday or the last two days look broken; iOS looks empty; CRM outcomes are missing.
- First check: is the dip only in the latest 1 to 3 days? Compare complete days only.
- Causes: event data is not real-time; conversions are dated to the click or impression day, so earlier days gain results later; SKAN postbacks mature in days (why: [M], [02, 2.2](02-signals.md), [10, 2.5 and 2.6](10-measurement.md)).
- Action: wait and do nothing; check the real-time columns if you must.
- Prevention: the daily check reads faults, not cost; the weekly review excludes the last day.
- Link: [10, 2.5](10-measurement.md).

Sources: F525, F528, F618

#### 20. Cannibalisation between campaigns.
- Symptom: a new campaign "works" while the old one falls, and total results do not rise.
- First check: total spend and total results for the account before and after.
- Causes: prospecting and retargeting without exclusions; the same product in two campaign types (a product in an active GMV Max campaign pauses its Video Shopping Ad [M]); the same audience in two Lead campaigns (our own reasoning, not a platform statement [I]) (why: [05, 2.8](05-audiences.md), [12, 2.3](12-playbooks.md)).
- Action: add exclusions (the platform's example removes purchasers of the last 7 days from a retargeting audience); give each campaign one job; judge by the combined cost.
- Prevention: the priority rules in [2.6](#26-one-account-several-objectives).
- Link: [05, 2.8](05-audiences.md).

Sources: F119

#### 21. Creative fatigue.
- Symptom: click rate or conversion rate falling over 2 days; cost per result rising; the platform names a cost per result twice the campaign's as a strong sign [M] (why: [00, 2.7](00-foundations.md)).
- First check: results by creative and the age of the oldest asset.
- Causes: the same people seeing the same ad; too few assets; a narrow audience.
- Action: add 2 to 5 new videos, not more than 10 at once for lead campaigns [M]; replace the first seconds of a tired video (creator report, [S]); consider Smart Creative (why: [00, 2.7](00-foundations.md), [06, 2.9](06-creative.md), [12, 2.8](12-playbooks.md)).
- Prevention: a weekly creative cycle (Phase 6).
- Link: [06, 2.9](06-creative.md).

Sources: F164, F275, F491, F492, F619, F620

#### 22. An oversized budget or bid edit resets learning.
- Symptom: cost jumps within two days of a large edit; status returns to learning.
- First check: the change log for the step size.
- Causes: more than 40% in learning or 30% after it (other pages say no change until learning passes and within 50% after, [04, 2.8](04-bidding-budget.md)), or, as practitioners report, several small edits in one day [P]; the platform says to avoid frequent budget changes during delivery (F622) [M] (why: [01, 2.6](01-system-model.md), [04, 2.8](04-bidding-budget.md)). For the bid one page goes further: on App Event Optimization, no change above 10% during learning (F337) [M]. Otherwise no figure below those steps was found, only "significant" [M].
- Action: stop editing; wait through stabilisation; decide whether the loss per day justifies a step back, because a cut is itself an edit (see the Shop project, week 8).
- Prevention: step size limits in the change-log template.
- Link: [04, 2.8](04-bidding-budget.md).

Sources: F159, F160, F337, F481, F621, F622

#### 23. GMV Max reporting counts organic orders. (Applies when the product is also sold through TikTok Shop.)
- Symptom: GMV Max shows more orders than a paid-only view; it beats other campaign types on paper.
- First check: the attribution rule: all orders for the advertised products, including organic and affiliate orders, are credited to Product GMV Max [M] (why: [12, 2.3](12-playbooks.md)).
- Causes: the counting rule, not an error. Video Shopping Ads and Product Shopping Ads count paid performance only (why: [12, 2.3](12-playbooks.md), [10, 2.10](10-measurement.md)).
- Action: judge GMV Max by ROI achievement against its target, never against other campaign types; reconcile against Seller Center, which reports same-day sales against Ads Manager's 7-day window [M] (why: [12, 2.3](12-playbooks.md), [10, 2.10](10-measurement.md)).
- Prevention: write the counting rule on the weekly sheet.
- Link: [12, 2.3](12-playbooks.md), [10, 2.10](10-measurement.md).

Sources: F120, F121, F122, F195, F623

#### 24. Scheduled platform change.
- Symptom: none yet; a dated change is announced. Examples in the modules: an agency blog says post-roll placement ended for brand auction reach and video view campaigns on March 31, 2026, which no platform page found confirms [P] ([03, 3](03-campaign-structure.md)); the move to SKAN 4.0 brings 4 to 5 days of volatility [M] ([10, 2.6](10-measurement.md)).
- First check: the changelog calendar.
- Action: put the date in the change log; prepare creative or structure ahead; for SKAN, hold the budget steady for a full week [M] (why: [10, 2.6](10-measurement.md)).
- Prevention: the monthly change check.
- Link: [15-sources-changelog](15-sources-changelog.md), [09, 2.6](09-app.md).

Sources: F561, F624, F625

#### 25. Leads stop reaching the CRM.
- Symptom: Leads Center shows leads, the sales team sees none.
- First check: the CRM connection for the specific form.
- Causes: the form was replaced (each form has its own page ID and connection); the connection was deleted; an access token expired [I] (why: [12, 2.4](12-playbooks.md), [08, 2.5](08-leads.md)).
- Action: reconnect; export missed leads from Leads Center (admins only; lead data stays 90 days [M]) (why: [08, 2.5](08-leads.md)).
- Prevention: after any form change, submit a test lead.
- Link: [08, 2.5](08-leads.md).

Sources: F240, F626, F627, F628, F629

#### 26. Lead quality collapses.
- Symptom: cost per lead is fine, few leads qualify.
- First check: the CRM by form, ad and day.
- Causes: the More Volume form type; unreachable phone numbers; broad targeting; slow call-back (a business cause, not the platform's) [I].
- Action: try the Higher Intent form (review screen and CAPTCHA, fewer and more real leads [M]); turn on country match for phone numbers; activity verification exists only in listed countries; send quality signals back (why: [08, 2.3, 2.4 and 2.6](08-leads.md)).
- Prevention: monthly qualified-rate check by form.
- Link: [08, 2.4](08-leads.md).

Sources: F222, F223, F228, F277, F388, F630, F631

#### 27. A split test cannot be read.
- Symptom: no winner, or a winner that disappears.
- First check: the testing-power estimate; whether anyone edited a campaign mid-run; whether both sides used the same attribution window.
- Causes: low power (the pages give no minimum count; the ad-group tool wants at least 80%, and the campaign-level Experiment Manager page gives no figure [M]); edits during the run; unequal windows or budgets (why: [10, 2.7](10-measurement.md), [06, 2.10](06-creative.md)).
- Action: do not declare a winner; extend or rerun with more budget.
- Prevention: check power before starting.
- Link: [10, 2.7](10-measurement.md).

Sources: F496, F632

### 2.10 Three simulated six-month projects

Each project runs 26 weeks. All figures are invented [I]; every cost per result is spend divided by results and has been recomputed. The projects are not rosy: each contains a bad decision that is caught and reversed. In the tables, "(12/2.6)" means [12, 2.6](12-playbooks.md), "(11/2.1)" means [11, 2.1](11-diagnostics.md), and "(here 2.9 #2)" means incident 2 in [2.9](#29-incident-playbooks). The starting structure of each project is the one chosen in the decision trees (2.1 to 2.4).

#### Project S: the shop (Sales)

**Setup.** Break-even USD 36, target USD 30, USD 300 a day (USD 2,100 a week) at the start. Structure at launch, as chosen in Tree S (2.2): one upgraded Smart+ Web campaign with the catalog on (Smart+ Catalog Ads; Sales, Website, Conversion goal on Complete Payment), one ad group (300 / (10 x 30) = 1 unit), three asset groups (kitchen, bedroom, living room) with 8 own videos, no Spark, broad targeting, attribution 7-day click and 1-day view. Bid: Cost Cap 36 (break-even) at launch, lowered to 33 and then 30 once the ad group has left learning and shown three stable days. The goal-based automatic budget increase is off, and a Budget Manager cap of 9,500 covers the first month and is raised with each budget step. The signal is the Pixel and the Events API through the store platform's standard integration, with the order number as event ID, installed 14 days before launch; the catalog holds 400 products with a match rate above 90% before launch. A budget of USD 300 feeds at most two ad groups at 5 times target each, so one is the choice (rule: [04, 2.5](04-bidding-budget.md)). Tree S also plans a split test of the Value goal (Minimum ROAS 2.67 = 80 / 30) from week 5; the table gives both arms combined. Weeks 1 to 4 are Phases 4 and 5; scaling starts in week 5 (Phase 7).

| Week | Spend | Purchases | Cost per purchase | Key event | Decision and the rule it follows |
|---|---|---|---|---|---|
| 1 | 2,100 | 51 reported, 36 true | 41.18 reported, 58.33 true | Launch. Day 3: platform shows 36 purchases, store shows 17 orders in total | Fix the event ID on day 4; touch nothing else (here 2.9 #2; 12/2.6) |
| 2 | 2,100 | 52 | 40.38 | Learning; cost above break-even | Hold: cost before exit is not reliable (01/2.6) |
| 3 | 2,100 | 64 | 32.81 | 152 true purchases so far; exit about day 12 | Hold three more days (12/2.6) |
| 4 | 2,100 | 68 | 30.88 | Three stable days; first monthly reconciliation (store 190 orders, platform 68, ratio 36%) | Lower the cap 36 to 33 on day 5 (Tree S, S4); raise the budget 30% next week (12/2.9) |
| 5 | 2,730 | 86 | 31.74 | Budget 300 to 390 a day (+30%); Value-goal split test starts, Cost Cap campaign against Minimum ROAS 2.67, 195 a day each (Tree S, S4; the flow is not named: the ad-group toggle and the campaign-level Experiment Manager Alpha differ, [06, 2.10](06-creative.md), [10, 2.7](10-measurement.md) [I]) | Observe 2 to 3 days; add 2 videos (12/2.9) |
| 6 | 2,730 | 90 | 30.33 | Stable; marginal cost vs week 4 = (2,730 - 2,100) / (90 - 68) = 28.64; split test ends after 14 days with no winner at 90% confidence (each arm at 195 is under 10 times the target, 300) | Keep the Cost Cap; below break-even: step again (2.7, Phase 7) |
| 7 | 3,500 | 114 | 30.70 | Budget 390 to 500 (+28%); marginal = 770 / 24 = 32.08 | Hold at 500 a day |
| 8 | 4,700 | 102 | 46.08 | **Bad decision:** budget 500 to 900 (+80%) on day 1; cost jumps; learning again | Day 4: cut back to 500 (here 2.9 #22; 04/2.8) |
| 9 | 3,500 | 103 | 33.98 | Settling | Hold; read cost over three days (12/2.6) |
| 10 | 3,500 | 119 | 29.41 | Stable | Lower the cap 33 to 30 on day 3 (Tree S, S4); add a retargeting campaign next week, new money: 800 / 300 = 2.7 units (S6; 05/2.8) |
| 11 | 5,600 | 158 | 35.44 | Retargeting campaign (add to cart in 30 days, purchasers of the last 7 days excluded, shown from the same catalog) day 1 at USD 300 a day: main 118 purchases (29.66), retargeting 40 (52.50) | Hold the new campaign 7 days (12/2.2) |
| 12 | 5,600 | 151 | 37.09 | Catalog match rate falls 91% to 58%; retargeting 31 purchases (67.74), main 120 (29.17) | Fix IDs at the source (here 2.9 #5; 07/2.4) |
| 13 | 5,600 | 167 | 33.53 | IDs fixed day 1; retargeting 55 (38.18); main 112 (31.25), click rate down 3 days | Add 4 videos to the main campaign (12/2.8) |
| 14 | 5,600 | 166 | 33.73 | Main 100 (35.00); retargeting 66 (31.82) | Hold 7 days; commission 6 creator videos (06/2.3) |
| 15 | 7,000 | 209 | 33.49 | New Spark Ads web campaign at USD 200 a day: 28 purchases (50.00); main 113 (30.97), retargeting 68 (30.88) | Hold the new campaign 7 days; separate campaign because Spark and non-Spark cannot mix (12/2.2) |
| 16 | 7,000 | 229 | 30.57 | Spark 41 (34.15); marginal vs week 14 = 1,400 / 63 = 22.22 | Hold |
| 17 | 7,000 | 231 | 30.30 | Stable at USD 1,000 a day | Stop scaling until Phase 8 gives a factor; ask for a lift study; start the survey (10/2.9) |
| 18 | 7,000 | 228 | 30.70 | Survey collecting; account manager says a single-cell study is possible | Prepare the study; no campaign edits during it |
| 19 | 6,600 | 216 | 30.56 | Spark authorization (30 days) ends day 2; Spark paused 2 days (400 spend lost) | Creators reissue with 365 days (here 2.9 #14; 06/2.3) |
| 20 | 7,000 | 226 | 30.97 | Survey: 63 of 210 answers say TikTok = 30%; store orders 540; lift study starts | No edits (10/2.7) |
| 21 | 7,000 | 223 | 31.39 | Study running | No edits |
| 22 | 7,000 | 222 | 31.53 | Study running | No edits |
| 23 | 7,000 | 230 | 30.43 | Study ends: 88% of attributed purchases are extra | Stop-loss moves to a platform cost of 36 x 0.88 = 31.68 (here 2.7, Phase 8) |
| 24 | 8,233 | 266 | 30.95 | Peak starts, schedule +30% (1,000 to 1,300 a day); card declines on day 2, ads off about 16 hours | Fix the method; do not edit campaigns (here 2.9 #12) |
| 25 | 7,900 | 243 | 32.51 | Cost passes 31.68 on day 3 (116 purchases at 33.50), schedule ended early | Back to 1,000 a day on day 4 (127 purchases at 31.50) |
| 26 | 7,000 | 229 | 30.57 | Baseline; quarterly review | Reset target to a platform cost of 28 (2.8, quarterly) |

**Result.** Spend USD 137,193; true purchases 4,228; blended cost 32.45. On platform numbers, gross profit = 4,228 x 36 = 152,208, minus spend = 15,015. With the lift factor, 4,228 x 0.88 x 36 = 133,943, minus spend = a loss of about 3,250 [I]. The lesson: most of the profit came from the first 10 weeks, and the later scaling ran at about break-even once incrementality was counted. The repeat purchases the business may get from customers are not in the brief's economics, so they are not counted.

**Incident narratives.**

*S1, week 1, double counting.* The shop's platform connection sent the browser event, and a separately configured server connection sent its own purchase with a new event ID. On day 3 the platform showed 36 purchases while the store had 17 orders in total from every source: the count check in the daily routine (2.8, item 3) caught it. The fix was to make the server reuse the browser's ID. The first three days stay inflated: reported 30 purchases against 15 true. True week-1 cost was 2,100 / 36 = 58.33, not 41.18. Why it happened: tests A4 and A5 (2.7, Phase 1) had been skipped. Cost of the mistake: the system learned for three days from double signals, so learning ran roughly a few days longer [I].

*S2, week 8, the bad decision.* After week 7 the operator saw cost at 30.70 and raised the budget from 500 to 900 a day in one edit, a rise of 80% against a limit of 30% after learning exit (04/2.8). Cost rose to 55.10 on days 1 to 3 (2,700 / 49). On day 4 the operator cut back to 500 (a cut is itself an edit, but at 55 against a break-even of 36 each purchase lost about 19). Week 8 cost 4,700 for 102 purchases, which is 4,700 - 102 x 36 = 1,028 above break-even. By week 10 cost was back at 29.41. The rule that would have saved this: [12, 2.9](12-playbooks.md) step 3 and rule 2 in 2.11.

*S3, weeks 12 and 13, catalog match rate.* A theme update dropped the "SKU-" prefix from the content ID on 420 of every 1,000 events. Match rate fell from 910 / 1,000 = 91% to 580 / 1,000 = 58%, a fall far beyond the platform's plus or minus 20% signal. Retargeting purchases, the campaign that shows people the products they viewed, dropped to 31 against about 55 expected; the main campaign, which draws on the same catalog, held its cost [I]. The weekly review (2.8) found it; the fix was to send exactly the catalog's value. Prevention added: test A7 after any theme change.

*S4, weeks 13 to 15, creative fatigue and Spark Ads.* Click rate fell for 3 days and the main campaign's cost rose from 29.17 to 35.00. Added 4 videos (inside the platform's 2 to 5), then built a separate campaign for the creator videos because Spark and non-Spark ads cannot be mixed in one Smart+ Web campaign. Marginal cost of the new campaign was 22.22 in week 16, below break-even.

*S5, week 19, authorization lapse.* The creators had authorized the posts for the default shown to them, 30 days; the ad ran longer. The ads paused on day 2 (error: authorization ends before the ad's end time). Two days of Spark spend (2 x 200 = 400) went unspent and 8 purchases were lost against the run rate. The creators reissued for 365 days.

*S6, weeks 17 to 25, validation and peak.* The survey and the lift study both said the platform over-credits (0.72 and 0.88). The platform number is higher than the survey's because the survey measures stated discovery and the platform credits 7-day clicks and 1-day views [I]. The stop-loss was translated into platform terms: break-even 36 x 0.88 = 31.68. In the peak the cost passed that line on day 3 of week 25 (33.50), so the schedule was cut early, which is exactly the use of a stop-loss.

Sources: F47, F54, F102, F160, F176, F454, F557

#### Project L: the cleaning company (Leads)

**Setup.** Break-even USD 72 a lead, target 30, USD 150 a day (USD 1,050 a week). The volume test fails: 150 / 30 = 5 leads a day = 35 a week, below 50, and 5 times the target is below the 10 times guidance for lead campaigns. Of the options in Tree 0 (2.1) the project chose to accept limited learning knowingly (judged on day 10 to 14), keep one ad group, and raise the budget later. Structure, as chosen in Tree L (2.3): one Smart+ Lead Generation campaign, one ad group, optimisation location Instant Form, goal Form submissions, broad targeting inside the service area (a metro area outside the EEA, Switzerland and the UK), 6 creatives. The form is a Question Card form with name, phone and postal code and one qualifying question about cleaning frequency, type More Volume, country match on, no Exit Form; a Higher Intent copy is kept for a later test. Bid: Cost Cap 45 (1.5 x target), lowered about 10% every three days after learning (45, 40, 36, 33, 30). The Business Center is verified at the start, the attribution window is 7-day click and 1-day view, every new lead is called within 15 minutes of opening hours, the form is connected to the CRM, and CRM outcomes go back as a weekly CSV with the optimisation start stage kept at Stage 2 (Stage 1 form submitted, Stage 2 reached by phone, Stage 3 qualified, Stage 4 signed). With 80% of leads reached by phone [I], Stage 2 reaches the 50-in-14-days guidance at 63 leads in 14 days (50 / 0.8); Stage 3 (qualified) only at about 100 (50 / 0.5).

| Week | Spend | Leads | Cost per lead | Key event | Decision and the rule it follows |
|---|---|---|---|---|---|
| 1 | 600 | 14 | 42.86 | Account approval fails day 1 (promoted address redirects to a staging page); live day 4; Business Center verification submitted | Correct address, resubmit (here 2.9 #11; 25/2.7) |
| 2 | 1,050 | 29 | 36.21 | 4.1 leads a day; limited learning accepted; verification: first document rejected (legal name differs) | Hold the campaign; resubmit a matching document (here 2.9 #11; 25/2.7) |
| 3 | 1,050 | 33 | 31.82 | Leads reach the CRM; verification approved on day 5 of review; Cost Cap 45 to 40 on day 15, to 36 on day 18, to 33 on day 21 | Step the cap down every three days (Tree L, L8) |
| 4 | 1,050 | 34 | 30.88 | First outcome CSV: matched events 0; Cost Cap 33 to 30 on day 24 | Fix the file (here 2.9 #6; 08/2.6) |
| 5 | 1,050 | 35 | 30.00 | Re-upload matches; first 110 leads: 36 qualified = 33% against plan 50% | Investigate by form and ad (11/2.1) |
| 6 | 1,050 | 35 | 30.00 | 24% of leads have unreachable numbers | Switch to Higher Intent form, country match on (08/2.4) |
| 7 | 1,050 | 31 | 33.87 | New form live; about half a day paused; CRM not attached to the new form for 2 days, 9 leads exported by hand | Reconnect; test lead after every form change (here 2.9 #25) |
| 8 | 1,050 | 27 | 38.89 | Higher Intent: fewer leads, as the platform warns | Hold (08/2.3) |
| 9 | 1,050 | 28 | 37.50 | Stable | Hold |
| 10 | 1,050 | 29 | 36.21 | Cohort weeks 8 to 10: 84 leads, 44 qualified = 52% | Hold |
| 11 | 1,365 | 38 | 35.92 | Budget 150 to 195 (+30%); cost per signed contract = 35.92 / (0.52 x 0.2) = 345 | Raise: well under 720 (12/2.9) |
| 12 | 1,365 | 39 | 35.00 | Stage 3 (qualified) events in 14 days: (38 + 39) x 0.52 = 40, under 50; Stage 2 (reached by phone): 77 x 0.8 = 62, above 50 | Keep the start stage at Stage 2 (Tree L, L6); wait for volume |
| 13 | 1,365 | 22 | 62.05 | **Bad decision:** start stage set to Stage 4 (customers) in Events Manager; Stage 4 events about 8 in 14 days | Day 4: back to Stage 2 (here 2.9 #17; 08/2.6) |
| 14 | 1,365 | 29 | 47.07 | Recovering | No other edits (01/2.6) |
| 15 | 1,365 | 36 | 37.92 | Back near baseline | Hold |
| 16 | 1,750 | 46 | 38.04 | Budget 195 to 250 (+28%) | Observe (12/2.9) |
| 17 | 1,750 | 48 | 36.46 | Stable | Hold |
| 18 | 1,750 | 44 | 39.77 | Click rate down 2 days | Add 3 videos (inside 2 to 5; 12/2.8) |
| 19 | 1,750 | 49 | 35.71 | Recovered; Stage 3 events in 14 days (44 + 49) x 0.52 = 48, just under 50; Stage 2: 93 x 0.8 = 74 | Ask account manager about a lift study |
| 20 | 1,750 | 50 | 35.00 | Answer: minimum spend not met; weak fallback: ask on every call "have you searched for us before?" | Start intake question (10/2.8; [I]) |
| 21 | 1,750 | 50 | 35.00 | Stable | Hold |
| 22 | 2,275 | 56 | 40.62 | Spring: scheduled +30% (250 to 325 a day) | Cap two weeks (04/2.8) |
| 23 | 2,275 | 54 | 42.13 | Call-back time 15 minutes to 2 hours; cohort weeks 22 to 23: 110 leads, 45 qualified = 41% | Return to 250 on schedule |
| 24 | 1,750 | 47 | 37.23 | Back at 250 | Hold |
| 25 | 1,750 | 50 | 35.00 | Intake: 36% of signed customers had searched for the company before | Weak incrementality factor 0.64 [I] |
| 26 | 1,750 | 51 | 34.31 | Quarterly review | Reset target to 36; stop-loss from value per lead (2.8) |

**Result.** Spend USD 37,175; leads 1,004; blended cost 37.03. Qualified: 180 x 0.33 + 824 x 0.52 = 488. Signed: 488 x 0.2 = 97.6 contracts, so cost per contract = 37,175 / 97.6 = 381. Gross profit = 97.6 x 720 = 70,255, minus spend = 33,080. With the weak 0.64 factor: 70,255 x 0.64 = 44,963, minus spend = 7,788, still positive [I].

**Incident narratives.**

*L1, week 1, account approval.* The promoted web address redirected to a staging page, so the platform could not verify it. Ads do not run until approval and most reviews take under 24 hours. A corrected address and a second review gave a launch on day 4: 4 x 150 = 600 spent.

*L2, weeks 4 and 5, CRM upload.* The first CSV matched 0 events because times were local, not Unix seconds in GMT, and the file was not UTF-8. After correction the file matched within about 10 minutes. The CSV was then sent every week. The first reconciliation showed 33% qualified.

*L3, weeks 5 to 9, lead quality.* Investigation by form and ad showed that 24% of leads had unreachable numbers. The More Volume form was replaced by the Higher Intent copy kept ready since launch; country match for phone numbers was already on and stays on (activity verification is only in listed countries and is not assumed). Replacing a form on a live campaign can pause delivery and raise cost per lead, and the platform says so, so the change was done once. While the changed ad group relearned, cost per lead (about 37) stayed above the Cost Cap of 30; the pages give no rule for how far a cap can be passed in that case, so the cap was left alone and the cost watched [I]. Value per lead rose from 0.33 x 0.2 x 720 = 47.52 to 0.52 x 0.2 x 720 = 74.88 while cost per lead rose from 30 to about 37. The CRM was not attached to the new form for 2 days: test lead after every form change.

*L4, weeks 1 to 3, business verification.* Tree L (L1) verifies the Business Center before launch so that a mid-month stop cannot happen. The first document was rejected for a legal-name mismatch; a matching document was approved on day 5 of the review, inside the 1 to 5 business days the pages state, so no campaign was ever at risk.

*L5, week 13, the bad decision.* The operator set the optimisation start stage to Stage 4 because "we only want customers". Stage 4 events: leads in 14 days (38 + 39 = 77) x 0.52 x 0.2 = 8, against the more-than-50 guidance. The setting is account-wide. Week 13 produced 22 leads at 62.05 and week 14 29 at 47.07: 17 + 10 = 27 leads lost against the 39-lead run rate. Reversed on day 4.

*L6, weeks 22 and 23, spring peak and capacity.* The platform delivered 56 and 54 leads; the phone team's call-back time rose from 15 minutes to 2 hours and the qualified share fell to 41%. Lead cost is not the constraint here; the team is. The cap of two weeks was set in advance.

Sources: F47, F626, F631, F633, F634

#### Project A: the fitness app (App)

**Setup.** Value per trial USD 21; target cost per trial 12; budget USD 500 a day, USD 3,500 a week. Assumptions [I]: cost per install USD 3.00 and install-to-trial 25%, so cost per trial = 3.00 / 0.25 = 12.00. iOS gets USD 300 a day (100 installs) and Android USD 200 a day (about 67 installs). Structure, as chosen in Tree A (2.4): one Android campaign (Smart+ App, one ad group) and one iOS 14.5+ dedicated campaign with SKAN 4.0 (one ad group; a manual campaign here, because the account is not eligible for Smart+ App on iOS, the case Tree A allows), never two iOS campaigns, because the dedicated campaign needs at least 90 installs a day to meet the privacy threshold (09/2.6). Optimisation event: Start Trial (App Event Optimization) on both, with Registration as the bridge on iOS until Start Trial unlocks; the paid event fails the volume test (Android about 40 paid users a week at the start, under 50). The iOS event unlocks only after at least one Start Trial SKAN event reaches the app ID. Bid: Android Target Cost per Result at USD 18, lowered after learning in steps of 10% or less (18, 16.2, 14.6, 13.1, then 12); iOS Maximum Results with the budget as the control. Both campaigns start with 5 videos per ad group, broad targeting, attribution 7-day click and 1-day view, count method Once for Start Trial, the measurement partner as the source of truth; no Playable ad and no retargeting before weeks 4 and 6 (none is used in this run). Results are read from mature cohorts only: iOS first postback matures on day 4, so each weekly figure was read 4 or more days after the week closed.

| Week | Spend | Trials | Cost per trial | Key event | Decision and the rule it follows |
|---|---|---|---|---|---|
| 1 | 3,500 | 168 | 20.83 | Launch; iOS starts on Registration until Start Trial unlocks (Tree A, A3) | Read mature cohorts only (10/2.6) |
| 2 | 2,600 | 150 | 17.33 | Day 3 iOS shows about 0 trials; **bad decision:** operator pauses iOS on day 5 (4 x 300 + 7 x 200 = 2,600) | Day 8: reactivate; log (here 2.9 #7) |
| 3 | 3,500 | 190 | 18.42 | iOS learning again | Hold; no other edits (01/2.6) |
| 4 | 3,500 | 246 | 14.23 | Exiting | Hold |
| 5 | 3,500 | 276 | 12.68 | 2 of 5 iOS videos rejected (a weight-loss claim) | Edit claims, resubmit (here 2.9 #9; 13/2.2); Android cap 18 to 16.2 (Tree A, A5) |
| 6 | 3,500 | 220 | 15.91 | New Android build renames the trial event; found day 4 by the count check; fixed day 7 | Hotfix; optimisation event unchanged (here 2.9 #8) |
| 7 | 3,500 | 262 | 13.36 | Recovering | Hold |
| 8 | 3,500 | 285 | 12.28 | iOS cost per install 3.40: 300 / 3.4 = 88 installs a day; withheld values 8% to 31% | Raise both budgets 30% next week (09/2.6; 12/2.9) |
| 9 | 4,550 | 358 | 12.71 | 650 a day; iOS 390 / 3.4 = 115 installs; withheld falls to 12%; marginal = 1,050 / 73 = 14.38 | Observe; no other edits |
| 10 | 4,550 | 370 | 12.30 | Stable | Android cap 16.2 to 14.6 (Tree A, A5) |
| 11 | 4,550 | 352 | 12.93 | Click rate down 2 days | Commission 6 creator videos, authorization 60 days (06/2.3) |
| 12 | 4,550 | 330 | 13.79 | Videos in review | Add 4 existing variants meanwhile (12/2.8) |
| 13 | 4,550 | 372 | 12.23 | Creator Spark ads live in the iOS campaign (a manual one, so it can mix Spark and non-Spark ads; Smart+ App on Android cannot) | Android cap 14.6 to 13.1 (Tree A, A5) |
| 14 | 4,550 | 380 | 11.97 | Android at 260 a day: 260 / 12 = 21.7 trials a day, x 0.35 = 7.6 paid a day = 53 a week; two arms would have 26 each | Do not run the split test (power; 06/2.10); keep Start Trial |
| 15 | 4,550 | 384 | 11.85 | New Year plan: +30% for weeks 19 to 21 | Schedule it (04/2.8); Android cap 13.1 to 12 (Tree A, A5) |
| 16 | 4,550 | 388 | 11.73 | Creatives for peak ready | Hold |
| 17 | 4,550 | 390 | 11.67 | Balance and payment checked for 845 a day | Hold |
| 18 | 4,550 | 392 | 11.61 | Pre-peak | Hold |
| 19 | 5,915 | 440 | 13.44 | Schedule 650 to 845 a day (x1.3) | Hold (12/2.9) |
| 20 | 5,915 | 452 | 13.09 | Mature cohort: trial-to-paid 28%, value per trial 0.28 x 60 = 16.80 | Plan the step back (2.7, Phase 9) |
| 21 | 5,915 | 430 | 13.76 | Margin per trial 16.80 - 13.76 = 3.04 | Back to baseline on schedule |
| 22 | 4,550 | 380 | 11.97 | Baseline | Refresh creative |
| 23 | 4,550 | 388 | 11.73 | | Hold |
| 24 | 4,550 | 392 | 11.61 | | Hold |
| 25 | 4,550 | 396 | 11.49 | | Hold |
| 26 | 4,550 | 399 | 11.40 | Quarterly review; cohort W22 to W25 trial-to-paid 33% | Keep target 12; value per trial 0.33 x 60 = 19.80 (2.8) |

**Result.** Spend USD 113,095; trials 8,790; blended cost 12.87. Value = trials x trial-to-paid x 60: 8,790 trials with 28% in weeks 19 to 21 and 35% otherwise gives 179,038, minus spend = 65,943 [I]. On incrementality: when paid spend rose 30% in week 9, organic installs stayed at about 60 a day and 61 a day, so there was no sign of cannibalisation. That is weak evidence, not a lift test [I].

**Incident narratives.**

*A1, week 2, SKAN lag and a bad pause.* On day 3 Ads Manager showed about 0 trials for iOS because the first postback starts to appear on day 3 and matures on day 4. The operator paused iOS on day 5, froze the source identifier and lost 3 days. Reactivated on day 8, the campaign relearned: week 3 cost 18.42. The rule: wait for the mature cohort before judging (10/2.6).

*A2, week 5, rejection.* Two of the five iOS launch videos promised a set amount of weight loss in a week, which the pre-launch claim check in Tree A had not caught. The policy pages restrict weight-loss products, services and claims ([13, 2.5](13-policy-privacy.md)), so the copy was changed to describe the programme and resubmitted without an appeal. With three approved videos live, delivery continued. Cost 12.68.

*A3, week 6, tracking break after a release.* The Android build renamed the trial event, and the count check (MMP trials against Ads Manager trials) caught it on day 4. A hotfix shipped on day 7. The optimisation event stayed as it was. Cost rose to 15.91 because the system lost its signal for three days.

*A4, weeks 8 and 9, iOS under 90 installs.* At 3.40 per install, 300 a day buys 300 / 3.4 = 88 installs, below 90, so Apple withheld the conversion value on 31% of installs. Budget rose 30% (iOS 390 a day = 115 installs), withheld values fell to 12%.

*A5, weeks 11 to 13, fatigue.* Click rate fell for 2 days, the platform's own sign. Creator videos shown as Spark ads in the iOS dedicated campaign (a manual campaign here, so it can hold Spark and non-Spark ads together; Smart+ App on Android cannot), with an authorization of 60 days (longer than the flight) and disclosure on, restored cost to 12.23.

*A6, weeks 19 to 21, New Year.* The first mature peak cohort converted at 28% from trial to paid. Value per trial fell to 16.80, so the stop-loss moved from 21 to 16.80. The schedule ended on plan.

Sources: F39, F323, F569, F635, F636, F637

### 2.11 Rules that keep a project smooth

Thirty rules, one line each, ordered by how much money they usually save (the order is our own judgement [I]). Each names its reason, the tag of that reason and where it is explained.

1. **Test tracking end to end before spending, and count test orders.** Weak or wrong signals make optimisation worse (why: [M], [02, 2.1](02-signals.md); the 10-order count test is [I], [2.7](#27-the-project-in-phases) test A5).
2. **Give the browser copy and the server copy of an event the same event ID.** Otherwise one sale is counted twice (why: [M], [02, 2.7](02-signals.md)).
3. **After learning, raise a budget by 30% or less per step, at most every two days; during learning 40% or less.** For Shop product ads with Highest Gross Revenue one page says 30% at most once a day (F639), and another says to change budget or bid by no more than 20%, at most once every two days, after the first three days (F641) [M]. Bigger steps can send the ad group back to learning; where pages differ (40% in learning against no change until learning is passed, 30% against 50% after it) taking the stricter is our choice [I] (why: [M], [04, 2.8](04-bidding-budget.md), [01, 2.6](01-system-model.md)).
4. **Make no edit to bid, audience, creative or budget in the first 7 days, and do not pause.** Edits and pauses can restart learning (why: [M], [01, 2.6](01-system-model.md), [12, 2.6](12-playbooks.md)).
5. **Never pause a value-based campaign for more than 24 hours; treat 24 hours as the limit for all campaigns.** The pages say a pause over 24 hours sends a value-based campaign back to learning when it restarts, and may send a gross-revenue campaign back; the limit for all other campaigns is our precaution (why: [M] for those two, [I] for the rest, [12, 2.2 and 2.6](12-playbooks.md)).
6. **Fund the daily budget by the multiple the platform gives for your campaign type, and at least 5 times the target cost per result for each ad group in a campaign-budget (CBO) campaign.** Examples: 10 times the current cost per result for a deep-conversion campaign; 10 times the expected cost per result per ad group for lead generation; 10 times the usual cost per result for app custom events when it is under USD 200. Where no multiple is given, 10 times is our working rule [I]. Fewer results a day leaves the system too little to learn from (why: [M], [01, 2.4](01-system-model.md), [04, 2.5](04-bidding-budget.md), [08, 2.1](08-leads.md)).
7. **Send the purchase value as a plain number above 0 with a currency code.** Value-based bidding and ROAS need it (why: [M], [02, 2.3 and 2.12](02-signals.md)).
8. **Remove the test event code before going live.** Events with the test code are not recorded as live (why: [M], [02, 2.12](02-signals.md)).
9. **Compare yesterday's platform count with the store, CRM or measurement partner every day.** The platform cannot have more purchases than the store has orders (why: [I], [2.8](#28-operating-cadence)).
10. **After every budget step compute the marginal cost.** An average can look fine while the last dollar loses money (why: [I], [2.7](#27-the-project-in-phases) Phase 7).
11. **Turn an incrementality number into a platform-side stop-loss.** Break-even 36 x 0.88 = 31.68 (why: [I], Project S in [2.10](#210-three-simulated-six-month-projects)).
12. **Set a cost cap at the target cost per result; with no history, start above it (Tree S starts at break-even) and step down, never start below the target.** The platform's guidance is to set the cap at the target; that a cap under winning costs spends little is our reading, since the pages give no figure for it [I] (why: [M] and [I], [04, 2.2](04-bidding-budget.md)).
13. **Keep a backup payment method on file and watch the balance alert.** Unpaid balances pause campaigns and can suspend the account (why: [M], [25, 2.2](25-admin-billing.md)).
14. **File one appeal per incident, inside the 30 days, and open no new account meanwhile.** A first violation turns permanent after 30 days without a fix or appeal (why: [M], [25, 2.8](25-admin-billing.md)).
15. **Submit the right type of verification document, matching the profile exactly and valid at least 30 days.** The wrong document type is the most common cause of rejection (why: [M], [25, 2.7](25-admin-billing.md)).
16. **Read every ad against the common failures before launch.** An ad claim that disagrees with the website, a website that does not work or shows a 404, no clear return policy and poor or missing audio fail review (why: [M], [13, 2.2](13-policy-privacy.md)).
17. **Keep the content ID in the catalog's format and read the match rate weekly.** An unmatched event cannot teach the system which product to show (why: [M], [07, 2.4](07-catalog-commerce.md)).
18. **Keep all products in one catalog per pixel.** Several catalogs on one pixel lower each match rate (why: [M], [07, 2.4](07-catalog-commerce.md)).
19. **Do not change the CRM optimisation start stage unless that stage has more than 50 events in 14 days.** The setting is account-wide (why: [M], [08, 2.6](08-leads.md)).
20. **After any form change, send a test lead and check it reaches the CRM.** Each form has its own page ID and CRM connection (why: [M], [12, 2.4](12-playbooks.md)).
21. **Read iOS results only from mature cohorts and never pause a dedicated campaign because data is late.** The first postback matures on day 4, the second on day 14, and a conversion can be delayed by up to 72 hours on top, so TikTok advises waiting 72 hours after launch and after each adjustment (why: [M], [10, 2.6](10-measurement.md)).
22. **Size an iOS dedicated campaign at 90 or more installs a day.** The platform's recommended daily target is 90 or more per iOS 14+ campaign and its SKAN privacy threshold is stated as more than 90, so aim a little above; too few installs lead Apple to withhold some conversion values (why: [M], [09, 2.6](09-app.md)).
23. **Add a new creative about once a week or when fatigue shows, add 2 to 5 videos when you raise the budget or see fatigue, and keep at least 6 assets in Smart+ Web.** Fatigue lifts cost before you notice (why: [M], [12, 2.8](12-playbooks.md)).
24. **Request a Spark authorization longer than the flight, and calendar its end.** An authorization that ends before the ad does stops the ad (why: [M], [06, 2.3](06-creative.md)).
25. **Keep Spark and non-Spark ads in separate Smart+ Web campaigns.** They cannot be mixed in one (why: [M], [12, 2.2](12-playbooks.md)).
26. **Split-test one variable, at least 7 days, power of at least 80% (the ad-group tool; the campaign-level Experiment Manager page gives no figure), and no edits mid-run.** Otherwise the result is noise (why: [M], [06, 2.10](06-creative.md), [10, 2.7](10-measurement.md)).
27. **Judge GMV Max by its ROI target and never against Video or Product Shopping Ads.** It counts organic orders too (why: [M], [12, 2.3](12-playbooks.md)).
28. **Plan peaks 4 weeks ahead and keep steps near 30% even though a schedule may go to 8 times.** Large planned jumps can still trigger learning (why: [M] and [I], [04, 2.8](04-bidding-budget.md)).
29. **Decompose a cost change into CPM, CTR and CVR before acting.** Each term points to a different cause (why: [I], [11, 2.1](11-diagnostics.md)).
30. **Log every change with a reversal plan.** A log lets you tell a self-inflicted problem from a platform one (why: [I], [00, 2.10](00-foundations.md) and [2.8](#28-operating-cadence)).

Sources: F35, F37, F39, F43, F47, F49, F51, F56, F57, F70, F107, F111, F120, F121, F129, F133, F159, F160, F161, F162, F164, F172, F176, F195, F273, F282, F388, F445, F452, F470, F475, F476, F477, F478, F479, F482, F483, F487, F488, F491, F494, F495, F496, F516, F521, F525, F555, F568, F579, F580, F584, F586, F598, F599, F600, F601, F626, F633, F638, F639, F640, F641, F642, F643, F644, F645, F646, F647, F648, F649, F650, F651

## 3. Practitioner evidence

These rows come from practitioners and vendors quoted in modules 03, 04, 10, 12 and 08. They show what some operators do; none is a controlled test. The last column says how each relates to the platform's guidance and to this module's rules. Module 11 carries no practitioner evidence.

| Who and when | What they found or do | Conditions | How it relates to the platform's guidance |
|---|---|---|---|
| Vendor blog, 16 Jan 2026 [P] ([03, 3](03-campaign-structure.md)) | Start with a budget that delivers at least 50 conversions a week for Smart+ | Opinion, no sample | Platform gives no minimum for Smart+ but 50 conversions as the learning figure; our volume test uses 50 (Phase 0) |
| Vendor blog, 16 Jan 2026 [P] ([03, 3](03-campaign-structure.md)) | Campaigns under USD 100 a day often struggle to collect data | Opinion | For daily budgets the platform requires more than USD 50 for a campaign and USD 20 for an ad group (F681, F150); its best-practice page gives USD 100 or 200 as the minimum when there is no cost history, depending on the optimization (F44, F46) [M]; our cleaning project (USD 150 a day) is in this grey zone and accepted limited learning [I] |
| Agency blog AGrowth, undated [P] ([04, 3](04-bidding-budget.md)) | Concentrate a USD 500 budget in 2 or 3 ad groups, not 10 | Opinion | Same direction as the platform's advice to consolidate and its 5-times figure per ad group |
| Agency blogs, 2026 [P] ([04, 3](04-bidding-budget.md)) | Raise budgets in 20 to 30% steps, once per 48 hours | Opinion | Inside the platform's 40% and 30% limits; used in all three projects |
| AGrowth, undated [P] ([04, 3](04-bidding-budget.md)) | Do not raise a budget while an ad group is learning | Opinion | Partly contradicted by the platform's 40% allowance in learning (About Budget, July 2026), though another page says to make no change in a conversion campaign until it passes learning; we raise only after exit in all three projects as a cautious choice [I] |
| Agency blog, Mar 2026 [P] ([04, 3](04-bidding-budget.md)) | Set a cost cap 20 to 30% above target | No data | Contradicts the platform's "bid equals target"; we follow the platform (rule 12) |
| AGrowth, undated [P] ([04, 3](04-bidding-budget.md)) | Account instability, not creative or bid, caused 35% of learning-limited cases audited | Agency audits, sample not given | Not covered by the platform; we treat it as a reason to check structure first [I] |
| Pattern blog, Nov 2026 [P] ([12, 3](12-playbooks.md)) | GMV Max reporting counts every order of an advertised product, including organic and affiliate | TikTok Shop, US | Same as the platform rule (incident 23, rule 27) |
| Two Minute Reports (vendor), Oct 2026 [P] ([12, 3](12-playbooks.md)) | If CPC is more than 20% above your industry median over 30 days, do not scale yet | Opinion | No platform rule; our marginal-cost test replaces it with our own break-even [I] |
| Tikadsuite (vendor), Dec 2025 [P] ([12, 3](12-playbooks.md)) | Add placement as a dimension in custom reports | How-to | Platform describes custom reports; used in the weekly sheet |
| Triple Whale (vendor), Mar 2026 [P] ([10, 3](10-measurement.md)) | Median TikTok ROAS 1.46 across 6,000 shops; last-click reporting may undercount organic lift | Platform-reported, period label doubtful | Consistent with the platform's limited windows; our shop result (0.72 and 0.88 factors) went the other way, which is a reminder that direction depends on the shop [I] |
| LeadsBridge (vendor), 30 Oct 2026 [P] ([08, 3](08-leads.md)) | Higher Intent gives fewer, more genuine leads; budget at least 10 times expected cost per lead | Vendor blog | Same as the platform; used in Project L |

Sources: F26, F44, F46, F49, F51, F54, F120, F133, F150, F159, F160, F222, F633, F652, F653, F654, F655, F656, F657, F658, F659, F660, F661, F662, F663, F664, F665, F666, F667, F668, F669, F670, F681

## 4. Field hypotheses (untested)

Each hypothesis is a claim from outside the platform's pages, turned into a test that fits one of the three projects. None is advice.

### 4.1 Creator videos and social posts [S]

| Claim [S] (module) | Where to test it | How | Pass means |
|---|---|---|---|
| Replace only the first 2 to 3 seconds of a fatigued video and it performs like a new ad ([06, 4](06-creative.md)) | Project S, week 14, when the main campaign's cost is 35.00 | Make a variant with a new opening for the tired video; run beside a wholly new video in the same Smart+ Web campaign; read after 7 days | Variant cost per purchase at or below the new video's |
| Test organic videos for 1 to 2 weeks to find winners before paying ([09, 4](09-app.md)) | Project A, week 11 | Post 6 candidates; promote the top 2 as Spark ads; compare against 2 untested creatives | Promoted pair cost per trial at least 10% lower |
| Schedule lead forms to business hours only ([08, 4](08-leads.md)) | Project L, week 22 | Two ad groups (one all day, one in staffed hours); equal budgets | Qualified share at or above 52% with cost per lead no more than 15% higher |
| A business profile must show who you help and the next step within 5 seconds ([08, 4](08-leads.md)) | Project L, weeks 8 to 10 | Two profile versions; compare clicks to the form | Click-through to the form higher by a margin the data supports |
| Scale 3 to 4 winning creatives in lookalike ad groups with a cost cap ([12, 4](12-playbooks.md)) | Project S, week 17 | Duplicate winners into a lookalike ad group with a cap at the target; do not touch the best campaign | Marginal cost below 31.68 |
| Keep each budget change within 50% and wait 2 days ([04, 4](04-bidding-budget.md)) | Project S, weeks 12 to 15, on the retargeting campaign only | One +30% step against one +50% step, two weeks apart | Cost within 10% of before in the 3 days after |
| Wait 2 to 3 days before judging low-budget campaigns ([09, 4](09-app.md)) | Project A, weeks 1 and 2 | Log iOS trials read at day 3 and at maturity | Day-3 read within 10% of the mature read; our expectation is that it is not (SKAN lag) |
| App store downloads exceeded the ad account's count ([09, 4](09-app.md)) | Project A, monthly | Compare store, measurement partner and Ads Manager for the same days | A stable ratio you can explain |

Sources: F525, F620, F671, F672, F673, F674, F675, F676, F677, F678

### 4.2 AI-assistant answers [A]

No [A] items appear in the modules used for this platform; none were used here.

## 5. What is not known

Each line is something the trees and projects had to decide without the platform's guidance, with the choice made.

- **Minimum conversions for Smart+ Web.** The platform gives none; we used about 50 in 7 days (the general learning figure) [I].
- **First-review window for GMV Max.** Not stated; we used the general learning guidance [I].
- **Business verification spend threshold.** No figure; the About business verification page says it varies by country or region and is stated in the notification you receive, so we assume it can apply from day one and prepare documents early [I].
- **Conversion Lift Study minimum spend and app or lead support.** Eligibility needs a minimum ad spend not published, and the modules do not show lift tools for lead or app campaigns; we ask the account manager and use a weak fallback (intake question, organic baseline) labelled weak [I].
- **Split-test sample size.** Only "power must be sufficient" (the ad-group tool wants 80%; the campaign-level Experiment Manager page gives no figure); we do not run tests whose arms have fewer than about 50 conversions in the window [I].
- **Budget step after learning.** 30% on one page, 50% on another, and a third says no change until learning is passed ([04-bidding-budget, 2.8](04-bidding-budget.md)); we use 30% [I].
- **Whether missed events are backfilled after a tracking break.** Not stated; we assume not [I].
- **What a small budget or bid edit does.** The platform says only "significant"; we use step limits [I].
- **What counts as a safe reconciliation gap.** Not published; we investigate when the platform-to-store ratio moves more than 10 percentage points in a month [I].
- **How long a pause is safe.** Stated only for value-based and gross-revenue campaigns (24 hours); we apply 24 hours to all [I].
- **What the CRM funnel stages stand for.** The pages let you map statuses; in Project L we mapped Stage 2 to "reached by phone", Stage 3 to "qualified" and Stage 4 to "signed" [I].
- **A fatigue threshold.** The platform gives one for app campaigns (cost twice the campaign's, or a falling click or conversion rate for 2 days); no frequency threshold exists; we use the app signs for all types [I].
- **Number of source identifiers for SKAN.** The quota is not stated; one iOS campaign per app avoids the question [I].
- **Seasonal cost rises.** Not published; peak plans use a stop-loss instead of a forecast [I].
- **Whether the order of the first campaigns matters for learning.** Not stated; the shop, the cleaning company and the Android app start with a cost cap above the target and step it down, and the iOS dedicated campaign starts on Maximum Results (Trees S, L and A) [I].

## 6. Check yourself

1. The shop's break-even cost per purchase and its daily purchases at USD 300 with a USD 30 target?
2. An ad group in learning spends USD 100 a day. What are the largest allowed budgets for the next two raises in learning, and for the first raise after exit?
3. Yesterday the platform reported 36 purchases and the store had 17 orders from all sources. What is the first thing to check?
4. Why does the cleaning company accept limited learning, and what did Tree 0 offer instead?
5. An iOS dedicated campaign costs USD 3.40 per install. What is the smallest daily budget that reaches the 90 installs the platform asks for?
6. Why was setting the optimisation start stage to Stage 4 a mistake in Project L?
7. A Spark ad stops with an error that the authorization ends before the ad's end time. What is the fix and the prevention?
8. A lift study shows 88% of attributed purchases are extra and break-even is USD 36. What is the platform-side stop-loss?
9. Why do you read iOS trial counts only from mature cohorts?
10. Why is a split test with 26 paid users per arm a poor idea?

<details>
<summary>Answers</summary>

1. 80 x 0.45 = USD 36. 300 / 30 = 10 purchases a day, 70 a week, above the 50 needed (rule 6, 2.7).
2. Learning: 100 x 1.4 = 140, then 140 x 1.4 = 196, each at least two days apart. After exit: 196 x 1.3 = about 255 ([12, 2.6](12-playbooks.md)).
3. Double counting. Compare the event ID on the browser and server copies of one order and look for two Pixels (2.9 incident 2).
4. 150 / 30 = 5 leads a day = 35 a week, under 50, and 5 times target is under the 10 times guidance. Tree 0 offered more budget, fewer ad groups, an earlier event or accepting limited learning; with one ad group already and a form submit already the earliest event, the project accepted it and raised budget later.
5. 90 x 3.40 = USD 306 a day.
6. Stage 4 (customers) had about 8 events in 14 days against the more-than-50 guidance, and the setting applies to the whole account ([08, 2.6](08-leads.md)).
7. The creator extends or reissues the authorization. Prevention: request 60 days or more, or 365, and calendar the end date ([06, 2.3](06-creative.md)).
8. 36 x 0.88 = USD 31.68 on the platform's cost per purchase.
9. SKAN postbacks arrive late: the first starts on day 3 and matures on day 4, the second matures on day 14, and a conversion can be delayed by up to 72 hours more ([10, 2.6](10-measurement.md)).
10. Power: 26 paid users per arm are far below the roughly 50 conversions the delivery figure suggests, so a gap would probably be noise ([06, 2.10](06-creative.md)).

</details>

## 7. Connects to

- [00 Foundations](00-foundations.md): break-even arithmetic, roles, the ad account limit, change logs.
- [01 How delivery works](01-system-model.md): budget multiples, the learning phase, ad review.
- [02 Signals](02-signals.md): Pixel, Events API, event ID, matching, the signal-health checklist.
- [03 Campaign structure](03-campaign-structure.md): Smart+ types, dynamic daily budget, automatic increases.
- [04 Bidding and budget](04-bidding-budget.md): cost cap, value-based bidding, step sizes, lift studies.
- [05 Audiences](05-audiences.md): exclusions and overlap.
- [06 Creative](06-creative.md): Spark Ads, authorization codes, fatigue, split tests.
- [07 Catalog and commerce](07-catalog-commerce.md): catalog health and match rate, GMV Max.
- [08 Leads](08-leads.md): Instant Forms, quality, CRM signals.
- [09 App](09-app.md): app events, SKAN, iOS dedicated campaigns.
- [10 Measurement](10-measurement.md): windows, reconciliation, Experiment Manager, lift, surveys.
- [11 Diagnostics](11-diagnostics.md): the decomposition, statuses, under-delivery, appeals.
- [12 Playbooks](12-playbooks.md): launch, first 14 days, weekly review, creative and scaling steps.
- [13 Policy and privacy](13-policy-privacy.md): ad review, account health, restricted categories.
- [14 Glossary](14-glossary.md): [learning phase](14-glossary.md#learning-phase), [split test](14-glossary.md#split-test), [event ID](14-glossary.md#event-id), [match rate](14-glossary.md#match-rate), [SKAN](14-glossary.md#skan).
- [15 Sources changelog](15-sources-changelog.md) and [16 Learning resources](16-learning-resources.md): where platform changes are tracked.
- [20 Awareness and reach](20-awareness-reach.md), [21 Traffic and engagement](21-traffic-engagement.md), [22 Placements and brand safety](22-placements-brand-safety.md): objectives other than sales, leads and app, and the placement controls Smart+ does not offer.
- [23 Creators and branded content](23-creators-branded-content.md): creator posts, disclosure.
- [24 Reporting and brand measurement](24-reporting-brand-measurement.md): custom reports and scheduled reports for the weekly sheet.
- [25 Admin and billing](25-admin-billing.md): payment, verification, suspension and appeals.
- [reference/limits.md](reference/limits.md) and [reference/settings.md](reference/settings.md): every threshold, minimum and cap with its date, and where a setting sits with its default.
- [maths](maths/README.md): the sums behind the tests, the learning thresholds, the bid strategies, pacing, attribution, GMV Max and Smart+, and the media mix data request.
- [Task index](task-index.md): which module answers which task.

## 8. Changelog

What changed in this module after its first check, newest first. A statement the module no longer makes is listed with what replaced it, the date of the page reading behind the replacement and its source (F numbers are resolved in `research/source-maps/17-project-runbook.json`).

### 2026-12-23: playbook headings

Each incident playbook in section 2.9 now begins with a heading with the same words as its former bold line, so it can be opened and linked on its own. No text or fact changed.

### 2026-12-18: runbook freshness

Internal check of every step and node of the [project runbook](17-project-runbook.md) against the modules and pages it points to, after the changes since it was last checked (T-02 parts 2 to 4, T-05 to T-14, the two consistency sweeps and the task indexes). Every link and section label resolves. Each step below was corrected only from text already in the library; no new fact and no source-map entry was added, and the fixes cite module sections. Pointers to the limits and settings pages, the maths pages and the task index were added where a reader of that step needs them.

**Statements replaced**

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 2.1, node 0.4 | Learning threshold row: about 25 results or 7 days | Where volatility usually starts to decline (Learning Phase page, June 2026), not a count for passing; added the 50 installs or 20 deeper-funnel results (CBO) and over 20 Search Ads conversions in the first week rows, and a note that no single rule holds | 01 §2.6, 04 §2.8 |
| 2.2, node S3 | Modules 07 and 12 contradict each other on the Video Shopping Ads share | The two now agree: 90% for Video Shopping Ads only | 12 playbooks, 07 |
| 2.2, node S4 | Cost Cap named only as Cost Cap; "Lowest Cost (Maximum Delivery)" as one name | Notes the August and September 2026 name Target Cost per Result; Maximum Results on the 2026 strategy pages, Maximum Delivery on older pages and the API, by our reading one no-bid setting [I] | 04 §2.1 |
| 2.2, node S7 | Budget step after learning stated once | Other pages say no change until learning passes and within 50% after; use the smaller figure | 04 §2.8 |
| 2.2, node S10 and 2.3, node L1 | Verification threshold quoted as a figure | Varies by country or region and the notification states it; no figure | 01 §2.8 |
| 2.4, node A2 | Account limit stated as 15 and 5 | Another page says 30 in total (15 TikTok placement, 15 Ad Network); plan on 15 and 5 | 01 |
| 2.4, node A6 | SKAN postback delay of 72 hours | Adds the page that says 72 hours for both postbacks against the 7-day page | 09 §2.6 |
| 2.6, Smart+ Bid Protection row | Protection stated without conditions | Minimum conversions per day (5 for Sales and app, 2 for leads) and programme-dependent voiding | 00 §2.5 |
| 2.7, phase 8; 2.9, incident 27; 2.11, rule 26 | One split-test power rule (at least 80%) for every split test | Scoped: the ad-group toggle flow has at least 7 days, at most 60, power at least 80% and 90% confidence; the campaign-level Experiment Manager Alpha flow compares two campaigns by Campaign ID and gives no power figure | 06 §2.10, 10 §2.7 |
| 2.9, incident 7; 2.11, rule 21; 2.8, weekly bullet | Mature cohorts read after the postback window | Adds the delay of up to 72 hours and the 72-hour advice | 09 §2.6 |
| 2.11, rule 3 | One step size | Adds "pages differ" on step sizes | 04 §2.8 |
| 3, evidence rows for the AGrowth claim | Conflicts with the platform | Partly contradicted by the platform's 40% allowance; another page says no change until learning passes | 04 §2.8 |
| 2.1, node 0.6 | Quote "only Manual campaigns can turn on a catalog" | The two dated pages: April 2025 Website campaign setup page against the March 2026 Amazon product set catalog ads page | 07 §2.9 |
| 2.9, incident 11 | Verification review time | 1 to 5 business days on one page and up to two on another; plan for up to 5 | 01 §2.8 |
| 5 and 6 | Verification threshold, split-test sample size and budget-step lines; answer 9 | Updated to the same wording as above; answer 9 adds the 72-hour delay | 01, 06, 09 |
| 2, 7 | No link to the limits and settings pages, the maths pages, `maths/mmm-data.md` or the task index | Pointers added in the section 2 intro, S4, S7, S-Shop, the budget-protection heading, phase 8, the monthly reconcile and section 7 | `reference/limits.md`, `reference/settings.md`, `maths/*`, `task-index.md` |

### 2026-12-17: 2027 API dates and the deduplication rule from TikTok's developer pages (T-03, part 2)

**Statements replaced**

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 2.1, node 0.7 | The 1 January 2027 API change rests on the developer page as read on 6 December 2026 | The same change, restated from the page read on 17 December 2026; it lists create and copy endpoints only; it gives no end date for Ads Manager [I] | [breaking-changes page](https://business-api.tiktok.com/portal/docs/breaking-changes-and-deprecation-timeline/v1.3), read 2026-12-17; F682 to F687 |
| 2.2, branch S-Shop | No dated GMV Max API change | Added: 15 January 2027 (campaign-level customized posts end; use shop-level posts) and 28 February 2027 (the legacy status-update endpoint stops handling GMV Max; use the GMV Max one), for tools that call the API | the same page; F688 to F693 |
| 2.2, node S1 | The 5-minute and 48-hour rule is TikTok's statement for the Adobe extension guide, and using it for other setups is our assumption | TikTok's developer page states the rule generally: the first copy is kept, later copies within 48 hours are dropped, and a copy within 5 minutes is merged where it can be. The assumption wording is removed; the help-centre page that words the window differently is still named | [deduplication developer page](https://business-api.tiktok.com/portal/docs/event-deduplication/v1.3), read 2026-12-17; F694, F695 |

### 2026-12-17: section pointer updated

**Statements replaced**

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 2.6, copying campaigns | The copy limits were pointed to 04-bidding-budget, 2.5 and 2.11 | Pointed to 04-bidding-budget, 2.5: the former 2.11 sub-section on copying campaigns moved into 2.5 (T-15), text unchanged | none: pointer only |
| 2.4, node A10 | The decisions summary had no evidence tag and no Sources line | It says it summarizes A2 to A9 and adds no claim [I] | none: tag only |

### 2026-12-16: source lists and corrections

**Statements replaced**

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 2.1, node 0.7 | No module reports a date, or an announcement, that manual campaigns will be removed | From 1 January 2027 the APIs stop creating and copying non-Search legacy manual campaigns for Sales, App Promotion and Lead Generation; no end date for Ads Manager is reported | [developer page](https://business-api.tiktok.com/portal/docs/breaking-changes-and-deprecation-timeline/v1.3), read 2026-12-06 |
| 2.2, node S1 | The same event and `event_id` are merged when the second copy arrives after 5 minutes and within 48 hours | Within 5 minutes the copy is merged and a later copy within 48 hours is dropped, as the Adobe extension guide states; applying that to other setups is our assumption; the main page describes only the after-5-minutes case | [Adobe extension guide](https://ads.tiktok.com/resources/help/article/tiktok-adobe-eapi-implementation-guide?lang=en) and [deduplication page](https://ads.tiktok.com/resources/help/article/event-deduplication?lang=en), read 2026-12-16 |
| 2.2, node S1 | Event Builder events send no parameters | TikTok's pages disagree: the match-rate page says so, the Event Builder page says it sets value, currency, content ID and content type | [match-rate page](https://ads.tiktok.com/resources/help/article/how-to-troubleshoot-catalog-match-rate-issues?lang=en) and [Event Builder page](https://ads.tiktok.com/resources/help/article/about-event-builder-2?lang=en), read 2026-12-16 |
| 2.9, incident 13 | The pages do not list the exceptions to the January 2026 Custom Identity rule | The page lists five | [Custom Identity page](https://ads.tiktok.com/resources/help/article/about-changes-coming-to-custom-identity?lang=en), read 2026-12-16 |
| 2.9, incident 15 | A too-low bid, stale creative, lifetime budget and narrow audience are our own reading, which the pages do not state as causes | Pages state a low bid and narrow targeting as causes. For weak creatives, budget size and a lifetime budget they only suggest fixes, so those stay our reading | [troubleshooting checklist](https://ads.tiktok.com/resources/help/article/campaign-optimization-checklist-troubleshooting?lang=en), [Smart+ app page](https://ads.tiktok.com/resources/help/article/best-practices-for-smart-plus-app-campaigns?lang=en), [targeting and delivery page](https://ads.tiktok.com/resources/help/article/auction-ad-campaigns-optimization-levers?lang=en) and [diagnosis page](https://ads.tiktok.com/resources/help/article/ad-assistant-diagnosis-best-practices?lang=en), as read 2026-12-05 |
| 2.9, incident 22 | No figure safe or unsafe below the 40% and 30% steps | One page gives 10% for bid changes during learning on App Event Optimization | [bid strategies page](https://ads.tiktok.com/resources/help/article/available-bid-strategies-for-app-event-optimization?lang=en), read 2026-12-16 |
| 3, vendor-blog row on budget | The platform gives multiples of cost per result, not a dollar floor | It gives dollar floors for daily budgets, and dollar minimums when there is no cost history | [daily budgets page](https://ads.tiktok.com/resources/help/article/about-daily-budgets?lang=en) and [budget best practices](https://ads.tiktok.com/resources/help/article/budget-best-practices?lang=en), as read 2026-12-05 |
| 2.1, node 0.4 | TikTok Shop purchase 10 × target CPA, in the list of budget multiples | Removed: no cited fact holds this figure (module 04 still lists it) | none found |
| 2.3, node L1 | Direct messages need a Verified Business Account | The pages say so for automatic messages and auto lead capture, and limit auto lead capture to six markets | [auto messages page](https://ads.tiktok.com/resources/help/article/navigate-auto-message-business-accounts?lang=en) and [auto lead capture page](https://ads.tiktok.com/resources/help/article/how-to-use-smart-lead-creation-for-business-accounts?lang=en), as read 2026-12-05 |
| 2.3, node L6 | More than 50 postbacks in 14 days per stage | The page does not say per stage; applying it per stage is our reading | [signal postback page](https://ads.tiktok.com/resources/help/article/about-signal-postback-for-lead-quality-optimization?lang=en), read 2026-12-16 |
| 2.4, node A2 | 5 ad groups keeps modeled SKAN reporting at ad group level | 5 is the ad group limit; SKAN conversions are modeled at ad group and ad level | [iOS bidding considerations](https://ads.tiktok.com/resources/help/article/bidding-optimization-considerations-ios14?lang=en) and [iOS reporting considerations](https://ads.tiktok.com/resources/help/article/performance-reporting-considerations-ios14-dedicated-campaigns?lang=en), as read 2026-12-05 |
| 2.5, node M4 | The pages say Lead-goal counts are contact signals, not customers | Our own reading, not a platform statement | none |
| 2.6, copying campaigns | No exception for iOS dedicated campaigns | A dedicated campaign cannot be copied as a whole campaign | [copy an ad](https://ads.tiktok.com/resources/help/article/how-to-copy-an-ad-from-an-ios-14-5-dedicated-campaign?lang=en) and [copy an ad group](https://ads.tiktok.com/resources/help/article/how-to-copy-an-ad-group-from-an-ios-14-5-dedicated-campaign?lang=en) from a dedicated campaign, as read 2026-12-05 |
| 2.8, quarterly review | Retiring ad groups under 1% of spend is the platform's advice | 1% is our threshold; the platform's tip is to pause or delete low-spending ad groups near the quota | [account limit page](https://ads.tiktok.com/resources/help/article/tips-to-manage-your-ad-account-limit?lang=en), as read 2026-12-05 |
| 2.11, rule 3 | For Shop product ads with Highest Gross Revenue, only the page saying 30% once a day | A second help page says no more than 20% per change, at most every two days after day 3 | [product shopping considerations](https://ads.tiktok.com/resources/help/article/considerations-for-product-shopping-ads?lang=en) and [gross revenue best practices](https://ads.tiktok.com/resources/help/article/best-practices-for-gross-revenue-optimization-for-tiktok-shop-ads?lang=en), as read 2026-12-05 |
| 2.1, volume table | More than 50 signal postbacks within 14 days, shown like a requirement | TikTok recommends this figure | [signal postback page](https://ads.tiktok.com/resources/help/article/about-signal-postback-for-lead-quality-optimization?lang=en), as read 2026-12-05 |

**Added**

- A Sources line under each tree node, runbook part and table in sections 2 to 4 that rests on a platform, practitioner or video fact. Parts that hold only our own decisions or arithmetic have none. A list covers the whole block above it, not one sentence; most corrected statements also carry their F numbers in the sentence.
