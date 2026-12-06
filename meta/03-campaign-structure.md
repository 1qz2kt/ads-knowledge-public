# 03 — Campaign structure: objectives, locations, goals, budgets, placements and Advantage+

Verified on: 2026-11-30 · Tags: see [README](README.md#evidence-tags)

**Where this sits:** This is the fifth module in the chain. [01-system-model](01-system-model.md) explained how one ad opportunity is chosen and why an ad set needs enough results to learn; [02-signals](02-signals.md) explained how conversions reach Meta; [10-measurement](10-measurement.md) explained how they are credited. This module covers the choices you make when you build a conversion campaign (what to ask for, where, with how much money, in how many pieces, shown where, to whom), so that every later module (bidding, audiences, creative, catalog, leads, apps) can say which of those choices it refines.
**Read first:** [00-foundations](00-foundations.md) (campaign, ad set, ad), [01-system-model](01-system-model.md) (learning phase, overlap, fragmentation, daily budget flexibility), [02-signals](02-signals.md) (Pixel, Conversions API, dataset), [10-measurement](10-measurement.md) (attribution setting).
**After this you can:**
- Name the three settings that define a conversion campaign (objective, conversion location, performance goal) and say what each one changes in delivery.
- State exactly what makes a campaign "Advantage+", what turns it off, and which older campaign types have been retired and when.
- Decide between a campaign budget and ad set budgets, use spend limits, and work out how many ad sets a budget can feed.
- Explain what happened to manual placement control and the existing-customer budget cap, and what replaces them.
- Define and read the new, engaged and existing customer segments, and separate what Meta documents from what only practitioners report.

## 1. The idea in plain words

Imagine you sell running shoes online and you want more people to buy them. Before Meta will show a single ad, you have to answer three questions. What do you want to happen: a sale, a form filled in, an app installed? Where should it happen: on your website, in a messaging app, inside your app, over the phone? And which exact action should the system go and find: the purchase itself, or something earlier on the way, such as adding a pair to the basket? Those three answers tell the delivery system what a good result looks like. From then on it learns to find people who produce that result.

Next you decide how the money is organised. You can give each group of ads its own budget and keep control of the split, or give one budget to the whole campaign and let Meta move money towards whichever group is doing better. You can also fence in how much any one group may spend, or must spend.

Then comes the question of how many groups to run. Intuition says more groups means more control. Meta's position is the opposite: each group needs enough results to learn, so cutting a modest budget into many groups starves all of them. Module 01 explained why; this module turns it into structure.

Over the last two years Meta has also tied several of these choices together. If you leave budget, audience and placements to the system, the campaign is labelled Advantage+, and the older, separate automatic campaign types have been shut down. At the same time some manual controls have been taken away, the most recent being the option to choose where ads appear, for sales, leads and app campaigns.

Finally there is the question of who the ads reach: new people, people who have looked around but not bought, or people who have already bought. Meta can report that split for you if you tell it who counts as which. Without the report, a campaign meant to win new customers can quietly spend a large share of its money on people who might have bought anyway.

This module walks through each of these choices: what the system does with it, what Meta states, what practitioners report, and where the evidence runs out. Where a Meta page and the interface disagree, or Meta says nothing, the text says so.

### Key terms used in this module

Each term is given in plain words first, then precisely. Terms already defined in [01-system-model](01-system-model.md) (ad set, impression, result, learning phase, significant edit, daily budget, pacing) are used here without repeating the definition.

The three settings that define a conversion campaign come first.

- [**Objective**](14-glossary.md#objective). In plain words, the overall result you want from the campaign. Precisely, Ads Manager offers six simplified objectives: Awareness, Traffic, Engagement, Leads, App promotion and Sales `[M]`. Meta does not call any of them "lower funnel"; in this knowledge base a [**lower-funnel campaign**](14-glossary.md#lower-funnel-campaign) means a campaign optimised for a conversion, that is, Sales, Leads and App promotion `[I]`.
- [**Conversion location**](14-glossary.md#conversion-location). In plain words, the place where the person is meant to take the action. Precisely, the setting that says where the action happens, for example a website, an app, a messaging app, a phone call or an instant form `[M]`.
- [**Destination**](14-glossary.md#destination). In plain words, the place a person lands after tapping the ad. Precisely, where a person goes after the call to action: a website, an app, a phone call, a messaging app, an Instagram profile, a Facebook Page, an Instant Experience or a Facebook event; the options depend on the conversion location, ad format and creative `[M]`.
- [**Performance goal**](14-glossary.md#performance-goal). In plain words, the thing the system is told to go and get. Precisely, the outcome the delivery system bids on in the auction; it can differ from the objective (a Sales campaign can optimise for link clicks) `[M]`.
- [**Optimisation event**](14-glossary.md#optimisation-event). In plain words, the specific action that counts as a win, such as a purchase. Precisely, the event the ad set is optimised for; its predicted probability is the estimated action rate of [01-system-model](01-system-model.md) `[M]`.
- [**Instant form**](14-glossary.md#instant-form). In plain words, a form that opens inside Facebook or Instagram so a person can leave details without going to a website. Precisely, Meta's native lead form; the Leads objective is the only Facebook objective that allows it `[M]`.

Then the vocabulary of automation.

- [**Advantage+**](14-glossary.md#advantage-plus). In plain words, Meta's name for letting the system make a decision for you. Precisely, the prefix is used for several different things: an Advantage+ campaign (a Sales, Leads or App promotion campaign with three automations switched on, defined in 2.4), and settings or formats such as Advantage+ audience, Advantage+ placements, Advantage+ campaign budget, Advantage+ creative and Advantage+ catalog ads `[M]` `[P]`. Only the campaign types are "Advantage+ sales", "Advantage+ leads" and "Advantage+ app" campaigns.
- [**Lever**](14-glossary.md#lever). In plain words, one of the three switches that decide whether a campaign counts as Advantage+. Precisely, the budget, the audience and the placements; Meta's developer documents expose each as a read-only state flag `[M]`.
- [**Advantage+ audience**](14-glossary.md#advantage-plus-audience). In plain words, letting Meta find the people, using your input as a hint rather than a fence. Precisely, the advertiser gives **audience controls** (hard limits the system will not cross: location, minimum age, excluded custom audiences, language, and any account-level controls) and optional **audience suggestions** (custom audiences, lookalikes, age range, gender, detailed targeting), which are starting hints; the system delivers to matching people first and goes beyond them when it predicts better results `[M]`. Full treatment in [05-audiences](05-audiences.md).
- [**Placement**](14-glossary.md#placement). In plain words, a particular spot where an ad can appear, such as Facebook Feed or Instagram Stories. Precisely, a position within a platform (Facebook, Instagram, Messenger, WhatsApp, Threads, Meta Audience Network), and which ones are available depends on the objective and ad type `[M]`. **Advantage+ placements** means ads can run in all available placements and the system picks the most efficient opportunity for each impression `[M]`.
- [**Legacy campaign types**](14-glossary.md#legacy-campaign-types). In plain words, the older automatic campaign types that Meta has retired. Precisely, Advantage+ shopping campaigns (ASC, one ad set serving both new and existing customers) and Advantage+ app campaigns (AAC), which were the earlier versions of Advantage+ sales and Advantage+ app campaigns `[M]`.
- [**Existing-customer budget cap**](14-glossary.md#existing-customer-budget-cap). In plain words, a setting that limited how much of a legacy shopping campaign's money could go to people who had already bought. Precisely, the share (0 to 100) of the budget allowed on existing customers, a cap and not a floor; it is retired with the legacy type `[M]`.

Then money and structure.

- [**Campaign budget**](14-glossary.md#campaign-budget) (Meta's label: Advantage+ campaign budget). In plain words, one pot of money for the whole campaign that Meta splits across the ad sets. Precisely, a single budget set at campaign level that Meta distributes in real time to the ad sets with the best opportunities `[M]`. Practitioners call it CBO (campaign budget optimisation) `[P]`.
- [**Ad set budget**](14-glossary.md#ad-set-budget). In plain words, a separate pot for each ad set. Precisely, a daily or lifetime budget set on each ad set; each ad set spends only its own `[M]`. Practitioners call it ABO `[P]`. A **lifetime budget** is a hard cap over the whole run, not an average `[M]`.
- [**Spend limit**](14-glossary.md#spend-limit). In plain words, a floor or a ceiling on what one ad set may spend inside a campaign budget. Precisely, an ad set minimum (a target the system tries to reach, not a guarantee) or maximum (a cap over a Sunday-to-Saturday week), available only with a campaign budget `[M]`.
- [**Account controls**](14-glossary.md#account-controls). In plain words, rules set once for the whole ad account. Precisely, audience and placement limits (for example a minimum age, excluded locations, excluded placements) set in Advertising settings that apply to all active campaigns `[M]`.
- [**Audience segment**](14-glossary.md#audience-segment). In plain words, a label for how close a person already is to your business. Precisely, Meta reports sales results split into new audiences, engaged audiences and existing customers; the advertiser defines the engaged and existing groups from its own custom audiences, and everyone else counts as new `[M]`.
- [**Consolidation**](14-glossary.md#consolidation). In plain words, running fewer, larger pieces instead of many small ones. Precisely, combining ad sets (and campaigns) that share an objective, audience or creative so that each has enough results to learn; Meta's stated position `[M]`. **Liquidity** is Meta's word for the system having many options to choose among, which these combinations are meant to increase `[M]`.
- [**Omnichannel ads**](14-glossary.md#omnichannel-ads). In plain words, one sales campaign that tries to win both website and in-store purchases. Precisely, a sales optimisation that uses web events from the Pixel and in-store events sent through the Conversions API `[M]`. **Shops ads** are ads that let people browse products and build a cart on Facebook or Instagram, with checkout on the advertiser's own website `[M]`.

What the module does not claim: Meta publishes no numeric recommendation for the number of ad sets per campaign or ads per ad set beyond hard limits and one arithmetic formula; no controlled, independent comparison of Advantage+ against manual setups exists in the sources read; and several Ads Manager details (the state of placement controls, the segment look-back windows) are reported but not documented. Wherever it matters, the text says so.

## 2. Mechanics

### 2.1 The three settings that define a conversion campaign

**What it is.** In Ads Manager a campaign is defined by three settings: the objective (the overall result you want), the conversion location (where people take the action) and the performance goal (the outcome delivery is optimised for) `[M]`. They are chosen in that order, and each choice narrows the next: the objective and the conversion location together decide which performance goals appear in the list `[M]`.

**The six objectives, and the three that are conversion objectives.** Awareness, Traffic, Engagement, Leads, App promotion and Sales `[M]`. This module is about the last three of them (and the Sales and Leads variants that include messaging), because they are the ones whose delivery is tuned to conversions `[I]`.

| Objective | What Meta says it does | Notes |
|---|---|---|
| Sales | Finds people likely to purchase; maximises sales or conversions on a website, app or shop on Facebook or Instagram; increases conversions on WhatsApp; or reaches people likely to start a Messenger conversation. It can also optimise for other actions, such as adding an item to the basket `[M]` | Replaces the old "Conversions" and "Catalogue sales" objectives `[M]` |
| Leads | Lead generation; the only Facebook objective that allows instant forms. Campaigns can use instant forms, call ads, or click-to-message into Instagram Direct, Messenger or WhatsApp `[M]` | Detail in [08-leads-messaging](08-leads-messaging.md) |
| App promotion | App installs and app events `[M]` | Detail in [09-app](09-app.md) |

**How the old objectives map to the six.** Meta's mapping table (Help Centre, as described for Ads Manager) is useful when you read older articles, because many of them use the old names `[M]`.

| Old objective or goal | Where it went |
|---|---|
| Conversions | Sales, Leads or Engagement, depending on the conversion location (Sales: website, app, Messenger or WhatsApp; Leads: website or app; Engagement: website or app) |
| Catalogue sales | Sales; you choose a catalogue during setup, and Meta recommends Advantage+ catalog ads |
| Messages | Traffic, Engagement, Leads or Sales (Sales: Messenger or WhatsApp; Leads: Messenger) |
| Store traffic | Awareness (needs store locations switched on and a Page with store locations); not a conversion objective |
| Brand awareness, Reach, Video views | Awareness, with ad recall lift, reach or impressions, or ThruPlay or 2-second continuous video views as the goal |
| App installs | App promotion, no change |

**Why the system behaves this way.** The objective is a menu, not an engine. The thing that steers delivery is the performance goal: it is what the system bids on in each auction `[M]`, so the objective matters mainly because it decides which goals, conversion locations, ad types and placements you may pick `[M]`. This follows from [01-system-model](01-system-model.md): the estimated action rate is a prediction of the event you optimise for, so the event, not the label of the objective, decides which people the system favours `[I]`. A Sales campaign set to optimise for link clicks therefore behaves like a clicks campaign, not a purchase campaign `[I]`.

**History that explains the names.** Meta's outcome-based objectives (the "ODAX" set) became compulsory in stages: from Marketing API v19.0 (23 January 2024) ad copies must use them and legacy objectives return an error, and from v21.0 (2 October 2024) new campaigns, ad sets and ads cannot use legacy objectives, while existing ones keep running `[M]`. In the API the sales objective is `OUTCOME_SALES` and the leads objective `OUTCOME_LEADS` `[M]`. For app promotion Meta's pages give `APP_INSTALLS` in the creation steps and `APP_PROMOTION` in one example of the Advantage+ state field, and that example does not match its own step list; check the live API version before naming the value `[M]`.

**Where you see it.** Ads Manager, create flow: choose the objective, then the conversion location and performance goal at ad set level. In the API, a campaign is created with a name, an objective and a status (and the page does not say whether a live campaign's objective can be changed) `[M]`. The campaign level also holds the buying type (almost everyone uses auction) and, for conversion objectives, the budget strategy (2.5) `[M]`.

**Decision it drives.** Which result you are paying the system to find. Meta's own guidance is to set a clear objective per campaign and allocate budget according to it, because different objectives may need different budget strategies `[M]`.

**Common mistakes.** Choosing an objective by its name instead of by the goal it will allow; reading old guides without translating the old objective names; assuming the objective alone guarantees purchase-oriented delivery.

Sources: T03 official#F80–F86, F205–F206, F219, F255, F286, F222; official-dev#F2, F6, F9; changelog#F2, F8; practitioner#F99.

### 2.2 Conversion locations and destinations

**What they are.** The conversion location is where the person takes the action; the destination is where the person goes after the call to action. They are different settings, and the options for the destination depend on the conversion location, ad format and creative `[M]`. Example: with the conversion location "Website" the destination can be your main site address or a personalised destination such as a shop; with a messaging conversion location the destination is the messaging app itself, so no separate destination is set when you create the ad `[M]`.

**Why the system behaves this way.** The system can only learn from outcomes it can observe. The conversion location decides where the optimisation event happens and therefore which data source reports it: the dataset (Pixel and Conversions API, see [02-signals](02-signals.md)) for a website, the app SDK for an app, the lead record for a form, the conversation for messaging `[I]`. Meta states a related fact: some performance goals need a Pixel or SDK to supply the value `[M]`, and for leads the ad set's Conversion section is where the dataset is chosen, with Lead as the default event `[M]`.

**Which locations exist for each objective.** As described in Meta's Help Centre for Ads Manager (the page carries no date) `[M]`:

| Objective | Conversion locations |
|---|---|
| Sales | Website; App; Website and app; Website and shop (see 2.9 for its uncertain status); messaging apps (Messenger, WhatsApp); Calls; Website and in-store (omnichannel, 2.9). With Advantage+ catalog ads on, Meta selects the location `[M]` |
| Leads | Instant forms; Website; Website and instant forms; Website and calls; Instant forms and Messenger; Messenger and Instagram; WhatsApp; Calls; App `[M]` |
| App promotion | The app, through the app store `[M]` |

**Website details.** For the Website location the destination is set at ad level; you pick the main destination from a drop-down, and personalised destinations can add the shop, website destination optimisation, browser add-ons and product browsing `[M]`. With Advantage+ catalog ads off, the website conversion events you can optimise for are Add payment info, Add to wishlist, Add to cart, Purchase, Initiate checkout, Start trial and Subscribe `[M]`. From 8 October 2025 (API v24.0) "Optimize website destination" lets Meta choose which page of the advertiser's site each person is sent to, based on the address most likely to convert (read through `destination_spec` on the creative) `[M]`. Promotions (coupon codes shown in the ad) are available only with Website, or Website and app, as the conversion location and a goal of number or value of conversions; Advantage+ catalog ads is on by default under Sales `[M]`.

**Leads details.** A combined location such as "Website and instant forms" sends each person to the website or to the instant form, whichever Meta expects them to convert on, so you do not need two campaigns `[M]`. The combinations Meta lists are Website and instant forms, Website and calls, and Instant forms and Messenger; one ad set or campaign optimises for both, and value rules are available `[M]` (value rules are in [04-bidding-budget](04-bidding-budget.md)). Limitation: for multi-location campaigns cost per result cannot be split by conversion location; Ads Manager shows total leads across locations `[M]`. For website and instant forms, a value-rule choice lets you say conversions from different locations are worth the same or worth differently, with an adjustable percentage `[M]`. At ad level the destination is a website address plus an instant form you create or select, with optional quality filters (require SMS verification, require a work email) `[M]`. Meta's Marketing API stopped allowing new Messenger lead forms through the API on 8 October 2025; they can still be created in Ads Manager `[M]`. Phone one-time-code verification for lead forms was added to the API on 4 November 2026 (v27.0) `[M]`. Instant form content and CRM-based optimisation: [08-leads-messaging](08-leads-messaging.md).

**Where you see it.** Ad set level, "Conversion" section (location, dataset, performance goal); ad level, "Destination".

**Decision it drives.** Where the action happens and therefore which data you must have in place before launching: a Pixel or dataset for a website, an SDK for an app, a CRM link for qualified leads. Combined locations trade control for automation: Meta chooses the path per person, and you give up the cost-per-result split by location `[M]` `[I]`.

**Common mistakes.** Picking a location whose events you are not sending; expecting a separate cost per result for each part of a combined location; treating "destination" and "conversion location" as the same setting.

Sources: T03 official#F80, F83, F137, F186–F191, F196–F203, F205; changelog#F42, F52, F81; practitioner#F94.

### 2.3 Performance goals and what delivery optimises for

**What it is.** The performance goal is the outcome the delivery system bids on in the auction. It can differ from the campaign objective `[M]`. It is also what produces the "Results" and "Cost per result" columns for the ad set `[M]` (definitions in [00-foundations](00-foundations.md)).

**Why the system behaves this way.** In [01-system-model](01-system-model.md) the auction's score includes the estimated action rate, the predicted probability that this person takes the action the ad set is optimised for. The performance goal chooses that action. A goal like Landing page views therefore finds people likely to load the page, not people likely to buy `[I]`. Meta states the principle in two parts: the performance goal, not the objective, is what drives delivery, and conversion goals (purchases, leads, app events) tell the system to look for people likely to complete that event `[M]`.

**Goals offered, by objective and conversion location.** As listed in Meta's Help Centre (undated) `[M]`.

*Sales*

| Conversion location | Conversion goals | Other goals |
|---|---|---|
| Website | Maximise number of conversions; Maximise value of conversions | Landing page views; Link clicks; Daily unique reach; Impressions |
| Website and shop | Maximise number of conversions; Maximise value of conversions. Supports only the Purchase event and the click-through attribution setting | |
| App | Maximise number of app events | Link clicks; Daily unique reach; Impressions |
| Website and app | Maximise number of conversions | |
| Messaging apps | Maximise number of conversions; Maximise number of purchases through messaging | |
| Calls | Maximise number of calls | |
| Catalogue sales (no separate location) | Maximise number of conversions; Maximise value of conversions | Link clicks; Impressions |

*Leads*

| Conversion location | Goals |
|---|---|
| Website | Maximise number of leads; Maximise number of qualified leads |
| Instant forms | Maximise number of leads; Maximise number of qualified leads |
| Website and instant forms | Meta's pages disagree (see below) |
| Website and calls | Maximise number of qualified leads only |
| Instant forms and Messenger | Maximise number of leads only |
| Messenger and Instagram | Maximise number of leads; Maximise number of leads through messaging (gradual rollout) |
| WhatsApp | Maximise number of conversations; Maximise number of leads through messaging |
| Calls | Maximise number of calls |
| App | Maximise number of app events |

Across all lead locations the full list of goal names Meta gives is: conversions, landing page views, link clicks, daily unique reach, impressions, leads, qualified leads, leads through messaging (gradual rollout), calls and app events `[M]`. "Maximise value of conversions" also appears among the lead goals in one Help article, with a separate requirements page that does not mention leads (see [08-leads-messaging](08-leads-messaging.md)) `[M]`.

*App promotion* `[M]`

| Goal | Notes |
|---|---|
| App events | |
| App installs | |
| Value of conversions | In-app purchases, or in-app ad impressions (Android only) |
| Link clicks | |

For Advantage+ app campaigns Meta lists four goals with a primary measure each: Maximise number of app installs (cost per install, for installs optimisation with broad targeting); Maximise number of link clicks (cost per link click); Maximise number of app events (cost per event and return on ad spend); Maximise value of conversions (return on ad spend). Footnotes say the only optimisation event is purchase and the only bid type is lowest cost, and the footnote markers were not matched to rows in the source read `[M]`. Meta recommends testing the goals by keeping country, language and operating system the same and changing only the goal `[M]`.

**Meta's pages disagree about website plus instant forms.** One page says the only goal for combined website and instant forms is Maximise number of leads, with Lead as the only event; a second table says only Maximise number of qualified leads is supported; a third says Maximise number of qualified leads works with website and instant forms when the Conversions API supplies CRM data. The creation flow could not be observed, so the live answer is unconfirmed; check the goal list in Ads Manager `[M]`.

**What decision it drives: choosing the event.** The system needs enough results of the chosen event to learn: about 50 results within 7 days of the last significant edit is Meta's general anchor ([01-system-model](01-system-model.md), 2.7). Meta suggests that when an ad set cannot reach enough of the intended event, you consider optimising for a more frequent event, for example add to cart or landing page views `[M]`. Practitioners and creators report that this can lower the quality of what is delivered (sections 3 and 4). The mechanism is that the system finds people likely to do the event you ask for, not the event you want `[I]`.

**Worked example: volume against intent `[I]` (invented numbers).** An ad set has a budget of USD 100 a day, which is USD 700 a week. Cost per purchase is USD 40; cost per add to cart is USD 8. Purchases the budget can buy in a week: 700 ÷ 40 = 17.5, far under 50, so the ad set is likely to show "Learning limited". Add to carts: 700 ÷ 8 = 87.5, enough to exit learning. The daily budget needed for 50 purchases a week is 50 × 40 ÷ 7 ≈ USD 286 (about 7.1 × the cost per purchase). Moving to add to cart fixes the volume problem but changes what the system looks for: some people add to cart and never buy. Which side is better for you depends on how many carts become purchases; that figure is account-specific and no source gives it.

**Value goals.** "Maximise value of conversions" bids on the value attached to each conversion event instead of counting every conversion equally `[I]`; it needs events that carry a value, sent through the Pixel and Conversions API `[M]`. For leads, Meta's stated requirements for value optimisation are: at least 5 distinct values per event, at least 100 conversions in the past 14 days, a run of at least 3 weeks aiming for 50 or more conversions a week, a budget for at least 50 conversions a week, and typical peak performance after about two weeks `[M]`. Bid strategies built on value ("Highest value", ROAS goal): [04-bidding-budget](04-bidding-budget.md).

**Where you see it.** Ad set level, Conversion section, "Performance goal"; the list changes with the objective and location. In Ads Manager the Results column names the goal's event.

**Common mistakes.** Optimising for a cheap proxy (clicks, landing page views) and judging it on sales; moving down the funnel to hit volume without checking what share of the proxy converts; comparing cost per result across ad sets with different goals.

Sources: T03 official#F187, F192–F195, F219–F223, F246–F255; practitioner#F99–F100; T11 (too few conversions).

### 2.4 What makes a campaign Advantage+, and the retirement of the legacy types

**What it is.** Advantage+ sales campaigns and Advantage+ app campaigns are the updated, streamlined versions of Advantage+ shopping campaigns (ASC) and Advantage+ app campaigns (AAC). They use the same AI optimisation, and the full range of manual ad tools remains available `[M]`. An Advantage+ leads campaign is an automation-first leads setup that uses the same AI, with Advantage+ audience, placements and campaign budget; in Ads Manager, Advantage+ is on by default for the leads objective `[M]`.

**The rule: three levers, all on.** A Sales, Leads or App promotion campaign counts as Advantage+ only when all three levers are on together `[M]`:

| Lever | What must be true | What switches it off |
|---|---|---|
| Budget | The budget is set at campaign level (campaign budget) with a supported bid strategy: highest volume (recommended), cost per result goal, bid cap or ROAS goal | Several ad sets with no campaign budget. With a single ad set, ad set budget works like a campaign budget and keeps Advantage+ on |
| Audience | Advantage+ audience is used in at least one ad set: inputs act only as suggestions, with controls limited to location, minimum age, language and custom-audience exclusions | Removing suggestions (unticking "Use as a suggestion") may switch it off; adding suggestions, showing more controls or further limiting reach does not switch it off immediately |
| Placements | No placement targeting or placement exclusions at ad set level, so all placements are eligible | Excluding any placement in any ad set, or opting out of mobile or desktop devices |

Bid strategy names are in [04-bidding-budget](04-bidding-budget.md). If any one lever is off, the campaign is no longer labelled Advantage+ and keeps running as a manual campaign; Meta says it then loses some AI optimisations `[M]`. For leads, Meta spells out the audience lever as: at least one ad set has Advantage+ audience on, meaning no inputs or inputs only as suggestions, ages 18 and up, any location or language, only custom-audience exclusions, and account-level audience controls allowed `[M]`. When narrowing turns an Advantage+ leads campaign off, Ads Manager shows "Advantage+ Off" in the campaign opportunities section, and "Apply now" turns it back on `[M]`.

**Why the system works this way.** Meta's stated rationale is a principle it calls liquidity: the more options the system has to choose among (budget movable across ad sets, audiences it may go beyond, all placements), the more easily it can find the cheapest next result `[M]`. The three levers are exactly the three places where an advertiser could otherwise fence in that choice `[I]`. This is the same logic as consolidation in 2.6 and the breakdown effect in [01-system-model](01-system-model.md).

**How it is exposed.** Developer documentation has four read-only fields: `advantage_state` (introduced in API v23.0, 29 May 2025) and the three lever states (`advantage_budget_state`, `advantage_audience_state`, `advantage_placement_state`). If any lever state is `DISABLED`, `advantage_state` becomes `DISABLED`. The values are `ADVANTAGE_PLUS_SALES`, `ADVANTAGE_PLUS_APP`, `ADVANTAGE_PLUS_LEADS` (added to a developer page updated 17 June 2026; an earlier blog of 3 June 2025 lists only the first two) and `DISABLED`. You cannot set the state directly; you set the levers `[M]`. Meta says "Advantage+ on" means the campaign reached an optimal level of automation with the same performance as an Advantage+ sales or app campaign `[M]`.

**What does not change the state.** Account controls (described at the end of this section) do not turn Advantage+ off `[M]`. Placement exclusions made at ad account level are allowed, and the campaign stays eligible `[M]`. In the Ads Manager creation flow a campaign score appears while you draft and predicts how optimised the campaign is `[M]`; how the score responds to individual changes is reported only by creators (section 4).

**The definition is not fully settled.** One Meta marketing page says the most advanced AI optimisations apply when a sales campaign uses Advantage+ audience, placements, campaign budget and "Advantage+ destination", a term no page read defines and which is not in the API criteria; the documented rule is the three levers `[M]`. Practitioners also report cases that Meta's pages do not cover, such as whether removing the Threads platform or Audience Network changes the label (section 3).

**Streamlined creation.** From 29 May 2025 Meta extended its unified, streamlined structure to Sales and App promotion (developer blog dated 3 June 2025): advertisers no longer choose between an ASC and a manual campaign, and Advantage+ can be combined with the full range of ad features `[M]`. A developer page updated 16 June 2026 says a unified process is replacing separate Manual, ASC and AAC creation workflows `[M]`. For Leads, a Help Centre notice of April 2026 says that starting a Leads campaign in Ads Manager now starts an Advantage+ leads campaign `[M]`. If you keep the settings of an old ASC, AAC or manual campaign in the new format, Meta says performance does not change `[M]`. Meta also says to build regular campaigns with Advantage+ audience and campaign budget now, to avoid migrating later, with no impact on performance `[M]`.

**Retirement of the legacy types, in stages.** All dated `[M]`, from the Marketing API changelog and Meta's developer pages. Read the table as stages, not one date.

| Date | Stage |
|---|---|
| 29 May 2025 (v23.0) | `advantage_state` field available; streamlined structure extended to Sales and App promotion; age and gender suggestions added; new ad sets with the default audience setup are opted in to Advantage+ audience at creation |
| 8 October 2025 (v24.0) | Creating, duplicating or updating legacy Advantage+ shopping and app campaigns is blocked on v24.0 (developers could stay on v23.0 for ASC creation); the existing-customer budget cap is deprecated at the same time |
| 18 February 2026 (v25.0) | Creation, duplication and update no longer allowed; un-migrated campaigns can only use "Copy and migrate" or "Migrate only"; ASC that use the cap, and ASC with more than 50 ads per ad set, cannot be migrated and stay editable but cannot be duplicated |
| 19 May 2026 | The v25.0 restriction applies to all API versions |
| 29 July 2026 (v26.0) | All remaining legacy campaigns are blocked from edits and from migration; campaigns that use the existing-customer budget cap are paused at v26.0 |

What is not stated: a developer blog of 18 February 2026 said that all remaining legacy campaigns would be paused in v26.0 (estimated for September 2026), while the v26.0 changelog names only the campaigns that use the cap, and the v26.0 release summary lists no pause at all. No page read confirms whether the other legacy campaigns were paused; their status on 30 November 2026 is unknown `[M]`.

**Migrating.** In the API, one call copies a legacy campaign into a new Advantage+ campaign (returning the copy's ID) and another migrates in place and keeps the ID; AAC can be migrated but not copied and migrated `[M]`. ASC that use the cap cannot be migrated through the API: open them in Ads Manager and duplicate `[M]`. Copying or migrating forces the campaign into the learning phase, and Meta says there is no workaround for the lost learnings `[M]`. Meta rolls out the new experience per ad account, so one account can show both experiences, and Meta advises keeping your existing strategy `[M]`. A changelog entry dated 22 October 2026 adds a "PCA Unification" flag on campaign groups that enters a unified flow consolidating catalog, objective and creative configuration; it requires the sales objective and cannot be changed after creation. Meta does not expand the acronym `[M]`.

**Advantage+ app campaigns in brief.** One campaign with one ad set and many ads (manual app campaigns use one campaign with several ad sets); targeting is limited to operating system, country and language, with minimum age, location exclusions and custom-audience exclusions set in Advertising settings; people who installed or opened the app in the last 90 days are not eligible; campaigns cannot be filtered in Ads Manager; mobile app ads using Traffic, Engagement, Leads or Sales objectives are not supported `[M]`. Meta's pages disagree on two points: whether the operating system can be targeted (the API says no; the Help setup steps show "Devices and operating systems" in the placements step) and whether placement-level insights exist (one page says no because placement cannot be selected, another lists placement as a breakdown). Neither could be settled here `[M]`. Campaign limits per app, SKAdNetwork and Aggregated Event Measurement, and everything else app-specific: [09-app](09-app.md).

**Tailored campaigns.** A campaign setup preloaded with settings chosen for the objective, created on desktop only, not available to all advertisers, for Messages (Engagement), Sales, Leads and Traffic objectives; you still enter name, location, daily budget, dates, audience (Meta suggests at least 1 million people), creative and destination `[M]`.

**Account controls.** Account-level audience controls (a minimum age, location exclusions) and placement controls (excluded placements) are set once in Advertising settings and apply to all active campaigns, with changes taking up to 48 hours; they do not apply to social issue, election, political, financial, employment or housing ads `[M]`. They exist so that an advertiser using AI settings can still keep ads out of places wrong for the business `[M]`. As seen in Ads Manager on 30 November 2026, Advertising settings has an "Account controls" card (status "No account controls set" when none are set), an "Audience controls" card and a "Placement controls" card with the text "Set where you want your ads to appear"; the placement card's status text was not read `(UI)`.

**Where you see it.** Ads Manager creation: Create → Sales, App promotion or Leads → Continue; the top-right Advantage+ toggle shows On; Budget, Audience and Placements sections each show "Advantage+ on" by default `[M]`. In reporting, the opportunity section for leads and the Account overview.

**Decision it drives.** Whether to keep all three levers on. Meta's position is yes unless you have a business reason, because each narrowing reduces what the system can choose from `[M]`. What the evidence says about whether Advantage+ outperforms manual setups is in 2.10 and section 3.

**Common mistakes.** Turning a lever off for a small reason and not noticing the label has changed; applying old ASC rules (one ad set, up to 150 ads, an existing-customer cap) to the current format; assuming a legacy campaign was migrated automatically.

Sources: T03 official#F4–F12, F18–F21, F37–F47, F120–F125, F129–F132, F136–F139, F142, F156–F161, F164–F170, F241–F244, F256–F259, F265–F266; changelog#F26, F30–F32, F41, F68, F69, F75; official-dev#F13; ui#UI4-F2, F3; practitioner#F73.

### 2.5 Budget structure: campaign budget, ad set budgets and spend limits

**What it is.** A budget is the amount you are willing to spend on showing ads, and also a cost control in the way a bid strategy is `[M]`. For Sales, App promotion and Leads you choose the budget strategy at campaign level `[M]`:

| Choice | What it means | When Meta says it fits |
|---|---|---|
| Campaign budget (labelled "Advantage+ campaign budget", "Campaign budget", or "Budget" with Advantage+ on) | One central budget distributed in real time across ad sets with the best opportunities; ad set spend limits can be added | Campaigns with at least two ad sets; when you are flexible about the split across ad sets `[M]` |
| Ad set budget | Each ad set has its own budget; different bid strategies or budget schedules per ad set are possible | When you want more control: mixed optimisation goals and bid strategies, or large differences in audience size between ad sets `[M]` |

A campaign with one ad set works the same as an ad set budget `[M]`. In Ads Manager: campaign level → Budget → Budget strategy → Edit `[M]`. In the streamlined creation flow campaign budget is on by default `[M]`.

**Why the system behaves this way.** With a campaign budget the system treats the ad sets as options and spends where it expects the next result to be cheapest. This is the same mechanism as the breakdown effect in [01-system-model](01-system-model.md): spend across ad sets is not equal, and with two active ad sets Meta might put most of the budget into one if that gives the best overall results `[M]`. For that reason Meta says to analyse results at campaign level, not ad set level `[M]`. Example `[I]` (invented numbers): a USD 100-a-day campaign budget over a week is USD 700; if the campaign records 35 purchases, its cost per purchase is 700 ÷ 35 = USD 20, whatever the split between ad sets; an ad set that took USD 600 of the 700 and an ad set that took USD 100 are not "treated unfairly", they are options the system priced differently.

**Daily or lifetime.** A daily budget is an average over a Sunday-to-Saturday week, not a hard cap; it can run up to 75% above the daily amount on some days and less on others, with the week capped at seven times the daily budget; for campaigns shorter than seven days the total cannot exceed the daily budget times the duration `[M]` (the rule and its date, 8 October 2025, are in [01-system-model](01-system-model.md), 2.6). A lifetime budget is a hard cap over the whole run, not an average; it works best with flexibility on daily spend, and it lets you run ads on a schedule: the system still optimises across ad sets that have different start and end times `[M]`.

**What a campaign budget changes in the other settings** (developer documentation) `[M]`. The bid strategy and pacing type are set at campaign level and shared by all ad sets; with automatic bidding all ad sets in the campaign share one optimisation goal, which cannot be edited after ads have run; the available strategies are highest volume, cost per result goal, bid cap and ROAS goal; a ROAS goal cannot later be switched to another strategy. Turning the campaign budget off requires a budget on every ad set `[M]`. Bid strategies themselves: [04-bidding-budget](04-bidding-budget.md).

**Ad set limits on a campaign.** A campaign can include more than 70 ad sets, up to 200 including inactive ones. At 200 you cannot duplicate or add ad sets. Above 70 ad sets, after publishing, you cannot turn the campaign budget off or edit the campaign bid strategy (below 70 you can); the workaround is to duplicate the campaign or ad set, which may re-enter the learning phase. You cannot turn campaign budget on until the campaign has fewer than 70 ad sets `[M]`.

**Ad set budget sharing.** An option for campaigns using ad set budgets: Meta may move up to 20% of an ad set's budget to other ad sets in the same campaign when that is likely to improve performance `[M]`. The API field `is_adset_budget_sharing` was added on 18 August 2025, and from 8 October 2025 (v24.0) `is_adset_budget_sharing_enabled` is required when a budget is set at ad set level; Meta recommends setting it to true because the optimisation was designed for campaigns without a campaign budget `[M]`. Example: two ad sets at USD 100 a day each; if Meta sees more opportunity in ad set A, up to 20% of B's USD 100, that is USD 20 a day, may move to A `[I]`. Where the checkbox appears in Ads Manager, and how this option differs from a campaign budget with minimums and maximums, is described only by practitioners (section 3); Meta's pages read do not say.

**Spend limits (minimum and maximum per ad set).** Available only when campaign budget is on and "Advantage+ on" shows on the Budget card. Meta recommends the fewest limits, because they can stop the campaign budget from using the best opportunities `[M]`.

| | Maximum limit | Minimum limit |
|---|---|---|
| What it does | Caps an ad set's spend over a Sunday-to-Saturday week. One day can exceed it if the week stays within it; the week cannot exceed 7 × the maximum | A target range the system tries to reach, not a guarantee; must be the same as or lower than the campaign budget |
| Money rules | At least USD 1 when the charge metric is daily budget, highest volume or impressions; Meta may consider refunds for spend above an ad set's weekly maximum | No refunds for missing it; a cost per result goal or bid cap can make it unachievable |
| Use | Cap a fatiguing or over-spending ad set | Market-penetration tests |

Both limits on one ad set are not recommended; if both are used they must differ by at least 0.9% and at least USD 1 `[M]` (the stricter reading is that the gap must satisfy both, so on a USD 100 maximum the gap must be at least USD 1, because 0.9% is only USD 0.90 `[I]`). Pausing or deleting ad sets lowers the total maximum spend across the campaign: Meta's example is a USD 50 campaign with five ad sets at a USD 10 maximum; pausing one lowers the total to USD 40 `[M]`. Check: five maxima of USD 10 give 5 × 10 = USD 50 a day (350 over the week); four give USD 40 (280) `[I]`. Raising the campaign budget requires raising the maxima too, otherwise the extra money cannot be spent `[M]`. Changes take up to 15 minutes to take effect after publishing `[M]`. In Ads Manager: Budget and schedule → Ad set spending limits → Edit → set a minimum or maximum, as a percentage or a currency amount → Publish `[M]`. In the API: `daily_min_spend_target` and `lifetime_min_spend_target` (best-effort targets), `daily_spend_cap` and `lifetime_spend_cap` `[M]`.

*Why minimums exist (Meta's example).* A campaign budget concentrates spend on the cheapest short-term results. Meta's example uses California (strong) and New York (new market): without a minimum on New York, the budget favours California; a minimum ensures New York gets enough to be tested `[M]`. Illustration `[I]` (invented numbers): campaign budget USD 200 a day; without limits 190 may go to California; a 20% minimum on New York sets a target of 0.20 × 200 = USD 40 a day, which the system tries to meet unless the New York ad set's cost makes that impossible under its goals.

**How much budget.** Meta states two minimum-budget rules for two cases: with a cost per result goal, a daily budget of at least 5 times that goal; as a general recommendation, a daily budget of at least about 10 times the average cost of the optimised action (Meta's example: USD 5 per link click means at least USD 50 a day) `[M]`. The practical floor comes from the learning arithmetic (2.3 and 2.6). Details: [04-bidding-budget](04-bidding-budget.md).

**Budget changes.** Meta's guidance is to avoid sudden budget spikes (the cheapest opportunities are used first) and to let the campaign exit learning before changes `[M]`. Meta's list of significant edits is in [01-system-model](01-system-model.md); whether switching the budget structure of a running campaign restarts learning is not documented (a vendor's advice is in section 3).

**Where you see it.** Campaign level: Budget strategy; ad set level: "using campaign budget" or "using ad set budget"; Budget and schedule: Ad set spending limits; Insights: spend by ad set.

**Decision it drives.** Who decides the split between ad sets, you or the system. Choose a campaign budget when the ad sets share a goal and you accept an uneven split; choose ad set budgets when ad sets have different goals, bid strategies, schedules or audiences of very different size, or when you need a minimum learning budget for each `[M]` `[I]`.

**Common mistakes.** Judging an ad set by its share of campaign spend; putting limits on every ad set until the campaign budget cannot move; raising the campaign budget without raising maximum limits; setting a minimum above what a cost control allows; reading "minimum" as a promise.

Sources: T03 official#F54–F58, F114–F119, F143–F155, F220, F233–F234, F273–F280, F285; changelog#F37, F45, F46; practitioner#F65–F67, F76–F79, F105, F108.

### 2.6 Account structure, limits and consolidation

**What it is.** A campaign contains one or more ad sets; an ad set contains one or more ads (Meta's example: one traffic campaign with two ad sets split by age, each with different ads) `[M]`. What is set at each level `[M]`:

| Level | What is set there |
|---|---|
| Campaign | The objective; the buying type (most advertisers use auction); for conversion objectives, the budget strategy |
| Ad set | Audience, placements (where still selectable, 2.8), budget (daily or lifetime) and schedule (start and end date, time-of-day scheduling); every ad in the ad set shares them. Also the conversion location and performance goal |
| Ad | Format (single image or video, carousel, collection), creative (images, videos, text, headlines, links) and identity (Facebook Page and Instagram account) |

Status travels downwards: if a campaign is paused, archived or deleted, or has issues, every object under it inherits that status; the reverse does not hold, because a paused ad leaves its ad set and campaign as they were `[M]`. Deleting a campaign through the API is permanent; archived objects can only be renamed or moved to deleted, and up to 100,000 archived campaigns, ad sets and ads are kept per ad account. A deleted ad may still collect impressions, clicks and actions for 28 days after its last delivery `[M]`.

**Hard limits.** All `[M]` from Meta's Help Centre (undated) unless stated; limits count active and inactive objects.

| Limit | Regular accounts | Managed advertisers (with a Meta account manager) |
|---|---|---|
| Ads per ad set | 50 | 50 |
| Ad sets per campaign | 200 including inactive; with campaign budget, editing is restricted above 70 (2.5) | not stated |
| Campaigns per ad account | 5,000 | 10,000 |
| Ad sets per ad account | 5,000 | 10,000 |
| Ads per ad account | 5,000, of which 1,000 can use dynamic creative | 50,000, of which 1,000 can use dynamic creative |

Other limits `[M]`: ads running or in review per Facebook Page are limited by the Page's highest-spending calendar month: 250 ads under USD 100,000; 1,000 under USD 1 million; 5,000 under USD 10 million; 20,000 at USD 10 million or more; upgrades take about two to three days after qualifying spend within one calendar month, the limit applies globally regardless of industry, and the Page's limit is visible in Meta Business Suite. One person can manage up to 25 ad accounts, and an ad account can be assigned to up to 25 people; a new business starts with an ad account creation limit of one until a confirmed payment; closed ad accounts still count. When you reach a limit, delete an ad, ad set or campaign, or create new campaigns for each marketing period; deleted items are archived and cannot then be edited, duplicated or undeleted. The figure of 150 ads per ad set belonged to the legacy Advantage+ shopping campaign; the regular limit is 50 `[M]`. A legacy shopping ad set with more than 50 ads cannot be migrated (2.4).

**Why fragmentation hurts: the chain.** [01-system-model](01-system-model.md) (2.7 and 2.10) gives the full mechanism; the steps that matter for structure are these `[M]` `[I]`:

1. An ad set exits the learning phase after about 50 results in the week after its last significant edit.
2. Each additional ad set takes a share of the same budget, so each receives fewer results per week.
3. An ad set with fewer results per week stays longer in learning, where delivery is less stable and cost per result is usually higher, and more budget is spent before optimisation takes hold. Meta says this directly for ad sets: too many ad sets means each gets fewer learning opportunities, the learning phase lengthens and more budget is spent before optimisation; combining gives stable results sooner.
4. Splitting one audience across several ad sets also splits the total audience size, which Meta says can reduce performance.
5. Ad sets from the same advertiser that are eligible for the same person do not bid against each other; only the one with the highest total value enters the auction, so the others lose chances to deliver and learn (01, 2.10).

The same logic applies to ads: too many active ads means each ad delivers less often, fewer ads exit learning, and more budget is spent before optimisation, which can worsen performance `[M]`.

**What Meta says to do** `[M]`:

- Combine ad sets (and campaigns) that share an objective and creative; combine small geographies and languages into one ad set.
- Use Advantage+ placements and asset customisation instead of placement-specific ad sets.
- Use fewer ads per ad set with diverse assets (one ad can hold up to ten creative assets), and use multiple-text options instead of many ads. Meta's older guidance also names dynamic creative here; since June 2024, dynamic creative may not be selectable for new Sales and App promotion ad sets, and Meta recommends the flexible ad format `[M]` (see [06-creative](06-creative.md)).
- For catalogs, ads that show product media reduce the number of ads needed to advertise many products to the same audience (see [07-catalog-commerce](07-catalog-commerce.md)).
- For reporting by audience or other cuts, use breakdowns rather than separate ad sets.
- Consolidate to improve liquidity when two or more ad sets share variables (objective, audience or creative) while other variables differ.
- When Ads Manager predicts a high cost per result (when the expected cost may be about twice that of past or similar ads), Meta's listed fixes are: broaden the audience; avoid sudden budget spikes and let the campaign exit learning before changes; combine campaigns and ad sets; use Advantage+ placements; use campaign budget.
- Account overview recommendations to combine ad sets are being introduced gradually, and an automated rule can combine ad sets when audience fragmentation is detected `(UI)`.

**Worked example: how many ad sets can this budget feed? `[M]` formula, `[I]` numbers.** Meta's formula (from its 2026-10-21 peak-season post, set out in 01, 2.10): weekly budget ÷ (cost per result × 50) is the largest number of ad sets that budget can support, so that each can reach about 50 results a week. Take a daily budget of USD 400, which is USD 2,800 a week, and a cost per result of USD 35: 2,800 ÷ (35 × 50) = 2,800 ÷ 1,750 = 1.6, so one ad set (rounding down, because a second would receive less than 50 results a week). With a cost per lead of USD 8 and a daily budget of USD 150 (USD 1,050 a week): 1,050 ÷ (8 × 50) = 1,050 ÷ 400 = 2.6, so two ad sets. Turned round: one ad set needs a daily budget of about 50 × cost per result ÷ 7, about 7.1 times the cost per result; at USD 35 that is about USD 250 a day. If the budget supports 1.6 ad sets, it is a signal to run one, not to run two with half the learning each `[I]`.

**What Meta does not give.** Meta publishes no recommended number of ad sets per campaign and no recommended number of ads per ad set (its guidance is qualitative; the limits above are hard maxima); the formula is the only arithmetic. Specific numbers circulate (3 to 5 ad sets, up to 5 ads per ad set; 20 or more ads; 4 to 8 ads per ad set): all are practitioner opinions (sections 3 and 4).

**Where you see it.** Campaign and ad set tables in Ads Manager; the Delivery column ("Learning", "Learning limited"); Account overview recommendations; the Opportunity score (0 to 100; Meta says a high score does not reflect or guarantee performance, see 01, 2.12).

**Decision it drives.** How many campaigns, ad sets and ads to run for a given budget and cost per result; whether to merge ad sets; when to open a new campaign (a different goal, a different budget strategy, a hard business reason) rather than a new ad set.

**Common mistakes.** Splitting by audience only to read the report; one ad set per creative; running more ad sets than the formula allows; assuming inactive ad sets do not count against limits; applying the 150-ad ASC figure to a regular ad set.

Sources: T03 official#F87–F90, F113, F128, F209–F211, F224–F233, F268–F275, F287; official-dev#F30–F33; T01 (overlap, learning); T11 (budget arithmetic).

### 2.7 Audience segments, the existing-customer cap and customer lifecycle

**What it is.** Meta reports sales results split into three audience segments: new audiences, engaged audiences and existing customers. The advertiser defines the engaged and existing segments from its own custom audiences; everyone in neither segment counts as new `[M]`. Meta's wording as seen in Ads Manager on 30 November 2026: an engaged audience is people who are aware of the business or have interacted with its products or services but have not made a purchase; existing customers are people who have purchased the products or signed up for the services `(UI)`. Meta's developer labels use the same ideas: `ENGAGED_USERS` ("showed interest but are not customers") and `GENERAL_CUSTOMERS` `[M]`.

**Why it matters (the mechanism).** Advantage+ audience treats your inputs as suggestions and goes beyond them whenever it predicts better results `[M]`. People who already know or have bought from the business have a high estimated action rate, and a high estimated action rate raises an ad's total value in the auction (01, 2.2 and 2.3). So with no exclusions, spend can drift towards people who would convert anyway `[I]`. The segment breakdown is the instrument that makes the drift visible; it does not, by itself, change delivery `[I]`. Meta recommends building audience segments to enable reporting breakdowns for new, engaged and existing audiences `[M]`.

**Where you set and read it `(UI)`, as seen in Ads Manager on 30 November 2026.** Advertising settings (reached from the account's settings) has a "Creating ads" section that lists "Audience segments" alongside Creative features, Verifications and ad transparency, Datasets and pixels, Third-party reporting and Name templates. Cards for "Engaged audience" and "Existing customers" show the status "Not defined" until you set them. Expanding either row opens a box "Search existing Custom Audiences"; the Confirm button stays disabled until you pick one. The page says the segment settings apply to all sales campaigns in the ad account. To read the result, open the Breakdown menu and choose the Audience segments demographic; insights appear only after the audiences have seen ads from the campaign. Meta's pages read do not say who sees the breakdown or exactly when it first appears. Meta lists the sources a segment can be built from: website activity, app activity, offline activity, a catalog or a custom list `[M]`.

**What the sources do not define.** The look-back window for a purchase-based audience (how long ago someone must have bought to count as existing) is not stated on any Meta page read; the 720- and 730-day figures are reported by creators and a relayed notice only (section 4) `[M]`. The same custom audience can be read differently if its definition changes, because the breakdown labels follow the audiences you defined `[I]`.

**Example: reading a segment breakdown `[I]` (invented numbers).** A sales campaign spent USD 10,000 in 30 days. The breakdown shows new audiences USD 6,500, engaged USD 1,500, existing customers USD 2,000. Shares: 65%, 15%, 20%. Meta gives no acceptable share. Practitioner rules of thumb exist and disagree (section 4). The Meta-grounded reading is the mechanism above: 20% of spend reached people who had already bought, so check whether the campaign was meant to win new customers, and if so whether purchasers are excluded.

**The Customer lifecycle goal (API, ad set level).** For Sales ad sets only, the Marketing API has an `ad_set_goal` that states a lifecycle strategy `[M]`:

| Type | Name | What it does | Required fields |
|---|---|---|---|
| 0 | BROAD | No audience exclusions | none |
| 2 | EXCLUDE_EXISTING_CUSTOMERS | Exclude existing customers | `existing_customers_exclusions` |
| 1 | EXCLUDE_EXISTING_AND_ENGAGED_CUSTOMERS | Exclude existing and engaged customers | `existing_customers_exclusions` and `engaged_audiences_exclusions` |

An exclusion can name audience labels instead of audience IDs; a label excludes every custom audience in the ad account that carries it. Customer labels: `high_value_customers`, `low_value_customers`, `at_risk`, `disengaged`, `general_customers`; engaged labels (type 1 only): `qualified_leads`, `disqualified_leads`, `app_users`, `trial_users`, `engaged_users`. Labels are set when a custom audience is created through the API (`audience_labels` was added to customer-file, website and app custom audiences on 30 April 2026) `[M]`. For types 1 and 2 Meta can also exclude people who purchased recently on top of the listed audiences: `existing_customers_auto_exclusion_retention_days` accepts 30, 60, 90, 180 or 730 days back (0 means no automatic exclusion) `[M]`. A non-BROAD goal is not allowed in the special ad categories of housing, employment, financial products and services (which replaced "credit" on 14 January 2025), education, and online gambling and gaming (the goal resets to BROAD if a campaign moves into one) `[M]`. The developer guide gives no Ads Manager location for labels, and no source says whether Advantage+ sales ad sets expose this goal in Ads Manager; creator walkthroughs describe a "Customer lifecycle strategy" option there (section 4).

**The existing-customer budget cap, and what replaced it.** In the legacy Advantage+ shopping campaign, `existing_customer_budget_percentage` (0 to 100) set the maximum share of the budget spent on existing customers, defined as custom audiences; lower values might raise cost per conversion; it was a cap, not a floor `[M]`. Meta's current Help article says the cap is no longer available in Advantage+ sales `[M]`; the API deprecation is dated 8 October 2025, and campaigns that still used it were paused at v26.0 on 29 July 2026 (2.4). A developer page updated 16 June 2026 and an older Help page still describe the cap, which the later changelog entry overrides `[M]`. Meta's Help article gives two replacements, without expanding the steps in the text read: a new campaign that spends nothing on existing customers, or one that splits budget between new and existing customers `[M]`. The developer recipe, which is the only one with a documented mechanism, uses two ad sets under a campaign budget `[M]`:

1. Ad set 1 includes a custom audience of existing customers, with the custom-audience relaxation set to 0 (so it is a limit, not a suggestion), and both `daily_min_spend_target` and `daily_spend_cap` set to the same amount X.
2. Ad set 2 duplicates ad set 1 and excludes the same audience through `excluded_custom_audiences`.
3. The same creative runs in both. Meta describes this as not a native cap.

Worked example `[I]`: campaign budget USD 500 a day; you want about 10% of the money on existing customers. Set X = 0.10 × 500 = USD 50. Ad set 1 is then targeted at USD 50 a day and capped at USD 50 a day; ad set 2 gets the rest, about USD 450. The minimum is a best-effort target, not a guarantee (2.5), so the realised split can differ. Unresolved: the Help page on spend limits advises against both limits on one ad set and, if both are used, a gap of at least 0.9% and USD 1, while this recipe sets both to the same value; no page read reconciles the two `[M]`.

**Decision it drives.** Whether to exclude purchasers (and engaged non-buyers) from a campaign meant to win new customers, and whether to run a separate retention campaign. Audience construction in depth: [05-audiences](05-audiences.md).

**Common mistakes.** Leaving the segments "Not defined" and then trusting a breakdown that cannot separate people; defining "existing customers" with a window shorter than your repurchase cycle, so earlier buyers appear as new; following an article that still describes the cap as a campaign setting.

Sources: T03 official#F53, F61–F69, F74, F127, F135, F163, F238–F240, F242, F245, F281–F284; changelog#F60, F68; official-dev#F25; ui#UI4-F2, F4–F7.

### 2.8 Placements

**What it is.** A placement is a position within a platform where an ad can appear. Meta's Advantage+ placements automatically put ads where people spend time across its apps: Facebook, Reels, Instagram Stories, Instagram Feed, Messenger, marketing messages on WhatsApp, Threads and Meta Audience Network; which placements exist depends on the objective and ad type `[M]`. Advantage+ placements looks across all available placements for the most efficient opportunity for each impression `[M]`. Facebook in-stream video ads can appear in partner live streams; these can be excluded per campaign or ad, or in the account's brand safety controls `[M]`.

**Why the system behaves this way.** Placements are another set of options among which the system chooses, in the same way as ad sets under a campaign budget `[I]`. Meta recommends Advantage+ placements to reach more people and lower cost per result `[M]` and reports one experiment (2.10). The practical consequence is the breakdown effect of [01-system-model](01-system-model.md): in a placement breakdown a row with a higher average cost may be where the next dollar buys more, so a row is not a verdict `[I]`.

**What changed in 2026: manual placement selection is being removed for conversion objectives.** Meta's Help Centre (2026, exact date not on the page) says it is gradually rolling out changes to placement settings: ad sets for Leads, App promotion and Sales now default to Advantage+ placements and the option to make placement selections is removed from those ad sets; Awareness, Traffic and Engagement still allow manual placement selection `[M]`. Three cautions on what is established:

- The rollout is gradual, and a Meta article says the feature "may not be available yet" in an account `[M]`. Advertising settings as seen in Ads Manager on 30 November 2026 had a "Placement controls" card ("Set where you want your ads to appear") whose status text was not read `(UI)`.
- Other Help pages have not all been updated. The "Choose placements" article still says advertisers can manually choose placements; the setup article that describes the placement controls step was written before the removal, as Meta's own removal notice indicates `[M]`. The v26.0 release notes (29 July 2026) list placement items that are API-field changes and announce no change to manual choices in Ads Manager `[M]`.
- Practitioner reports (section 3) say Engagement also loses the control and that it began disappearing around 25 August 2026. Meta's page does not support the Engagement claim, and the dates are practitioner-only `[M]`.

**What still limits placements.** Account-level placement controls apply to every active campaign, including when Advantage+ placements is used; Meta recommends setting them if the business can only advertise on specific placements `[M]`. In the Marketing API the account-level exclusion list contains only `audience_network_classic`, `audience_network_rewarded_video`, `audience_network_instream_video`, `facebook_marketplace` and `facebook_rhc` (the right column); every other placement stays included `[M]` (that reference page was last updated on 24 April 2024 and lists API versions 22.0 to 25.0, so a newer list may exist). Practitioner and AI accounts of the alternatives that remain after the removal are in sections 3 and 4.

**What turns Advantage+ placements off (where the control still exists).** Excluding any placement in an ad set, or opting out of mobile or desktop devices, turns Advantage+ placements off, and with it the Advantage+ label of a Sales, Leads or App promotion campaign (2.4) `[M]`. For Sales, Leads and App promotion the option to select placements is removed, and ad sets default to Advantage+ placements; advertisers can still exclude devices, platforms and individual placements under Show more settings, and a setting ("Allow limited spending to excluded placements") can let up to 5% of budget go to excluded placements; whether it is on by default is not documented. Awareness, Traffic and Engagement keep manual selection `[M]`.

**The 5% allowance.** From API v24.0 (8 October 2025) the `placement_soft_opt_out` parameter lets up to 5% of spend go to placements you would otherwise exclude, when that is likely to improve performance; it works with Sales and Leads; a full opt-out is unchanged `[M]`. In Ads Manager the setting is "Allow limited spending to excluded placements", with "Manage excluded placements" to set it per placement `[M]`. Meta's pages word the 5% two ways: up to 5% of budget per excluded placement (one Help page) and up to 5% of the total budget on excluded placements (another). The date at which the allowance became a default in the interface is not on any Meta page (a practitioner's date is in section 3). Meta does not say how the allowance works once ad-set exclusions disappear.

**Editing many ad sets (UI).** Tick the ad sets, then Edit → Placements, then Actions (add a placement, remove a placement, or switch to automatic placements) and Publish. Only ad sets with manual placements can be edited this way `[M]`.

**Devices.** For Sales, selecting specific mobile devices can still reach people on other mobile devices when likely to improve performance; deselect "Reach more people across other mobile devices" to stop that `[M]`. From API v27.0 (4 November 2026, applying to all versions about 90 days later, date to be confirmed) that option is on by default for eligible new Sales ad sets (not for the Mobile App conversion location, and not in special ad categories) when targeting includes a device or operating system; set the device value to 0 to keep delivery to the chosen devices `[M]`.

**Placement changes, dated `[M]`.**

| Date | Change |
|---|---|
| 31 March 2025 | Notification placement added to `facebook_positions` |
| 15 August 2025 | Threads ads support video; Threads added as a publisher platform in the customisation spec |
| 8 October 2025 (v24.0) | Facebook video feed placement deprecated; delivery stops and spend moves automatically; Facebook Reels recommended. The 5% allowance parameter added |
| 9 October 2025 (all versions from 11 November 2025) | Messenger Inbox (`messenger_home`) can no longer be targeted for ad creation |
| 28 October 2025 | Advantage+ catalog ads for Threads: images and image carousels only |
| 17 February 2026 | App ads available for Threads |
| 29 July 2026 (v26.0) | Instagram Explore Feed placement no longer available through the API (creating or updating an ad set that names it returns an error); Messenger Stories removed from `messenger_positions` (all API versions from 27 October 2026; campaigns using it have it removed automatically). Advantage+ placements need no action |
| 6 October 2026 | Video ads in Instagram search results (`ig_search`) for eligible accounts, gradual rollout |

One page (undated) still says Advantage+ catalog ads run on Instagram Feed, Stories and Explore; whether Explore still appears in the Ads Manager interface for catalog ads is not confirmed `[M]`.

**Instagram-specific rules that affect delivery.** From Meta's Instagram ads developer pages (undated; written for the API, with API names for objectives: `LINK_CLICKS` corresponds to Traffic, `CONVERSIONS` to the older Conversions objective, now Sales or Leads, and `MOBILE_APP_INSTALLS` to App installs, now App promotion `[I]`) `[M]`. Ads Guide values change; [06-creative](06-creative.md) is the reference for creative specifications.

| Topic | Rule |
|---|---|
| Identity | An Instagram professional account can run ads; Meta recommends connecting a Facebook Page, and some tools require it |
| Feed images and video | Recommended ratio 1:1; 1.91:1, 4:5 and ratios between are accepted; minimum width 600 px |
| Stories | Recommended ratio 9:16; minimum width 600 px; videos are not cropped |
| Caption length | 2,200 characters. For Instagram-only ads, creation returns an error; for ads that target Instagram and Facebook, creation succeeds but the ad is not delivered on Instagram when the text is over the limit |
| Video in the feed stream | 3 to 60 seconds; Instagram loops the video, Facebook plays it once; file size up to 2.3 GB; check `is_instagram_eligible` on the video |
| Cropping | Videos cannot be cropped; images can; without a crop spec an image taller than 4:5 is cropped to 4:5 |
| Catalog product images | At least 600 px wide and high; smaller images create no error but the Instagram Advantage+ catalog ad is not delivered |
| Facebook Feed catalog ads on Stories | Not delivered on Instagram Stories when they contain map cards, catalog videos, category cards or collections, or when the objective is store visits |
| Carousel | At least 2 cards (3 for app objectives); only the first 5 attachments are used on the Instagram stream; Stories carousels up to 10 cards; Instant Experience elements are not supported |
| Mixed placements | One ad set can run on Facebook and Instagram placements, but every creative must work on both; `platform_customizations` allows one Instagram-specific alternative image or video, not different text |
| Text | Links in text are not active on Instagram; best practice is no more than 30 hashtags |
| Destination | Website-click ads must not link to the Facebook Page or Instagram profile; use the page-likes goal to promote a Page |
| Boosting posts | Eligible: single photo, video, carousel or reel feed posts, posts with product tags, and active Stories; IGTV posts and posts with copyrighted music or interactive elements cannot be boosted |

**Where you see it.** Ad set level, Placements section (shown for objectives that still allow it); Advertising settings → Placement controls (account level); Breakdown → By delivery → Placement.

**Decision it drives.** For Awareness, Traffic and Engagement: whether to restrict placements. For Sales, Leads and App promotion: whether to rely on account-level exclusions, creative that fits many formats, and placement breakdowns read at campaign level.

**Common mistakes.** Following a guide that tells you to exclude Audience Network at ad set level without checking Show more settings (for Sales, Leads and App promotion the selection option is removed, exclusions stay, and any exclusion turns the Advantage+ label off); treating an exclusion as absolute despite the 5% allowance; uploading a single-format creative and wondering why it does not deliver in some placements (an ad is not delivered where its media is unsupported); cutting a placement because its average cost per result looks high.

Sources: T03 official#F70–F72, F125–F126, F204, F212, F260–F263, F289–F300; official-dev-instagram#F1–F41; changelog#F28, F36, F49, F50, F53, F55, F58, F70, F73, F78; T0 and T3 notes on manual placements and Instagram identity.

### 2.9 Website and shop, website and app, and omnichannel

**Shops ads and Website and shop.** Shops ads are an additive enhancement to website-traffic campaigns: people discover products and build carts on Facebook and Instagram, and checkout happens on the advertiser's own website; Meta routes people to the website or to the shop depending on where it expects better performance `[M]`. Since September 2025 purchases from Shops complete on the seller's website; developer pages that describe Meta-processed payment or in-app offer redemption describe the earlier model `[M]`. Requirements Meta lists: a shop using offsite checkout with the in-app browser, a connected Facebook Page or Instagram account, a connected catalog, and commerce eligibility; a Sales campaign (`OUTCOME_SALES`) with an ad set whose destination type is the website; the targeting must include countries in which the shop's offsite checkout is enabled, and the placements at least one platform that supports it (currently Facebook and Instagram) `[M]`. Supported formats: carousel ads; image and video ads only for pixel-based campaigns; collection formats are not supported `[M]`. Catalog setup, product sets and match rate: [07-catalog-commerce](07-catalog-commerce.md).

*Is "Website and shop" still a conversion location?* Meta's Help table lists it for Sales and says it supports only the Purchase event and the click-through attribution setting; an older Help flow lists it as "(US only)"; developer pages still list a destination type for it, with Purchase the only supported event. After the September 2025 checkout change, practitioners and Meta's AI assistant say it was removed in favour of the Website location with Shops switched on under personalised destinations (section 4). No Meta page read confirms the removal, and the location was not observed in Ads Manager: treat it as listed in the Help Centre, probably retired, and unconfirmed `[I]`.

**Website and app.** In the current Sales goal table, the "Website and app" location offers one goal, Maximise number of conversions `[M]`. Under the legacy shopping campaign, the cross-channel version let one campaign optimise conversions on both: the app data sat in the ad set's `omnichannel_object`, which required the app SDK and the Pixel, and the same custom event type in both; the ad-level `applink_treatment` chose what happened when a person had the app (web only; deep link with web fallback; deep link with app store fallback) `[M]`. Whether the new flow keeps these parameters is not stated.

**Omnichannel ads.** Omnichannel ads is a sales optimisation that lets advertisers drive in-store and website sales with one Sales campaign `[M]`.

*Setup.* Create an Advantage+ sales campaign, choose the Sales objective, and select "Website and in-store" (or web, app and store) as the conversion location at ad set level; setup is officially supported only in the Ads Manager interface, and the Marketing API is used for creation `[M]`. Only eligible ad accounts can use it; others get error 3858449 `[M]`.

*Data requirements.* Offline events through the Conversions API plus web events through the Pixel; Meta advises an Offline data quality (ODQ) score of at least 8.5 (ODQ is scored out of 10: 8 to 10 high, 4 to 7 medium, 0 to 3 low; Event Match Quality is the web counterpart, out of 10); send data at least daily and preferably hourly, with at least 12 uploads in the previous 14 days; transaction data older than 3 days counts as stale; the data must cover the past 14 days to be eligible; catalog match rate above 90% is optimal `[M]`. Use only one offline signal source for ad set optimisation; several can be attached for ad-level measurement `[M]`. Deduplication: web Pixel and Conversions API events deduplicate on identical event name and event ID within 48 hours; offline events deduplicate only against other offline events, by `order_id` by default, within 7 days `[M]`. Event quality in depth: [02-signals](02-signals.md).

*What it supports.* Advantage+ catalog ads (including store-based local inventory catalogs), Advantage+ shopping campaigns and all Advantage+ creative features; value rules for conversion locations and the Incremental attribution model `[M]`. In the API the campaign must use `OUTCOME_SALES`; the ad set's `promoted_object` holds an `omnichannel_object` with the Pixel and offline objects; Purchase is the only event type; the attribution spec is limited to 7-day click and 1-day view; the optimisation goal is offsite conversions `[M]`. Adding a product catalog ID turns Advantage+ catalog ads on for the campaign `[M]`.

*Store location features* (nearest shop, optional store-based catalog prices, phone number, opening hours, directions or call buttons) are available only with the Awareness or Sales objective, and store Pages only to managed Facebook clients `[M]`.

*Evidence.* Meta's figures are in 2.10. No practitioner evidence on Website and shop or omnichannel was found in the sources read.

**Decision it drives.** Whether to unify channels in one campaign (one conversion location, shared optimisation) or to keep channels separate (separate budgets and reporting). The cost of unifying is the reporting limit already noted for combined locations: results by location may not be separable `[I]`.

**Common mistakes.** Choosing omnichannel without daily offline uploads and an adequate ODQ; attaching several offline sources for optimisation; reading developer pages about Meta-processed Shops checkout as current.

Sources: T03 official#F91–F106, F215–F218, F288; official-dev#F21–F24, F34–F41; changelog#F12; official#F249, F73; T07 (checkout change, Website and shop).

### 2.10 Meta's own performance claims for the automated campaign types

Every figure below is Meta's, published without a method in the sources read; the footnotes that Meta attaches were not readable, the baselines differ from row to row, and most pages carry no date. They cannot be compared, added or averaged, and none is a forecast for your account `[I]`.

| Claim (what and versus what) | Source and date | Tag |
|---|---|---|
| Advantage+ sales: 9% improvement in cost per conversion on average | Meta page, undated | `[M]` |
| Advantage+ sales: 20% lower cost per result on average ("businesses like yours") | Meta page, undated | `[M]` |
| Advantage+ sales: 22% average ROAS improvement in company data | Meta's developer announcement as reported by PPC Land, 2025-10-26; no method | `[P]` |
| Advantage+ shopping with no existing-customer budget cap: 5% lower cost per purchase | Older Meta page, undated | `[M]` |
| Advantage+ shopping launch (August 2022): 12% lower cost per purchase across 15 A/B tests, up to 150 creative combinations | Meta's launch figure as cited by PPC Land | `[P]` |
| Advantage+ placements: 11.7% lower cost per action on average than ad sets with manual placement settings | Meta page, undated; experiment design not on the page | `[M]` |
| Advantage+ leads (Advantage+ on versus off, early testing): 14% lower cost per lead, 10% lower cost per qualified lead | Meta announcement, undated on Meta's page | `[M]` |
| Advantage+ app: 7% improvement in cost per action on average | Meta page, undated | `[M]` |
| Tailored campaigns for leads, small businesses: 18% lower cost per result than similar campaigns in the manual leads flow | Meta page, undated | `[M]` |
| Website forms run together with instant forms: 60% lower cost per lead and 125% higher lead volume than website forms alone | Meta page, undated | `[M]` |
| Conversion leads goal with CRM data through the Conversions API: 15% lower cost per quality lead and 44% higher lead-to-quality-lead rate than the leads goal | Meta page, undated | `[M]` |
| Qualified-leads goal with instant forms and CRM data: 21% lower cost per quality lead than Maximise leads (website forms: 9.5%) | Meta page, undated | `[M]` |
| Lookalike used as a suggestion with a customer list (leads): 3% lower cost per qualified lead | Meta page, undated | `[M]` |
| Omnichannel ads: 15% lower median cost per omni purchase and 21% higher store incremental return on ad spend | Meta page, undated | `[M]` |

Meta also says that if you keep the settings of an old shopping, app or manual campaign in the Advantage+ format, nothing changes in performance, and that the format supports features otherwise limited to manual campaigns, with similar performance `[M]`. Meta calls Advantage+ sales its most efficient way for sales-objective advertisers to drive online sales, with the most advanced optimisations enabled when audience, placements and budget are all on `[M]`. Meta's earlier developer comparison table said a legacy shopping campaign tested up to 150 creative combinations against 50 for manual campaigns; no test conditions are given `[M]`. An independent comparison of Advantage+ with manual setups does not exist in the sources read; the two vendor data sets are in section 3.

Sources: T03 official#F20–F21, F48, F49, F71, F75, F133–F134, F136, F140–F141, F193, F208, F218, F264, F267, F299; official-dev#F26; practitioner#F5, F47.

## 3. Practitioner evidence

Everything here is `[P]`: named practitioners, agencies, vendors and trade press, with the conditions where given. Vendor and agency sources sell tools or services and are flagged "vendor" or "agency" where the sources read say so. None of it is a controlled, independent test, and the sources found for leads, app and website-and-shop structures are thin. Creator videos and social posts are in section 4, even where they cite data, because the sources read give no method for them.

### 3.1 Objectives and performance goals

Practitioners restate Meta's principle that the goal steers delivery, add opinions about secondary goals, and report on a leads update that Meta's pages describe without a date.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Loomer (named practitioner), 2026-06-16 | The objective does not drive delivery; the performance goal does. Optimised actions by goal: website purchase events, website lead events, instant form leads, app installs, ThruPlay views, landing page views | Explainer, no data | Agrees (2.1, 2.3) |
| Same | Secondary goals such as reach, clicks and engagement are cheap but usually low quality; a lead secondary goal is not cheap | Opinion, no data | Adds; consistent with the mechanism that the system finds people likely to do the goal event |
| Trade press relaying Meta's leads update, October 2025 | One option optimises for a single conversion event inside campaign creation; Conversions API onboarding was extended (Salesforce and Zapier mentioned); a lead-generation agent was being tested | Press summary; not checked against a Meta page | Adds; the website-and-instant-forms combination itself is documented by Meta (2.2), the date is the press's |
| Trade press, 2025-10-30 | The combined option pairs instant forms for quick submission with website forms for context | Press paraphrase | Agrees with 2.2 |

Sources: T03 practitioner#F94–F95, F99–F100.

### 3.2 What makes a campaign Advantage+

Practitioner guides mostly agree with Meta's three-lever rule and add interface details and edge cases that Meta's pages do not cover.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| PPC Land (trade press), 2026-09-04 | "Advantage+" is the name for the sales campaign type; Advantage+ creative, placements and catalog ads are settings or formats with the same prefix; Advantage+ budget is the plain name for campaign budget optimisation | Terminology piece | Agrees with the key terms |
| Practitioner guide, 2025-06-23 (Loomer) | The streamlined flow covers Sales, Leads and App promotion only; Budget, Audience and Placements are each on by default; the Audience section merges the former controls and Advantage+ audience; old labels (Advantage Custom Audience and others) are not shown; unticking suggestions turns Advantage+ off while changes to controls and suggestions do not; placement customisations sit under "see more settings" in five groups | Interface walkthrough; Meta's pages describe the same defaults | Agrees; adds detail |
| Same guide | Not every placement customisation turns Advantage+ off: Android-only on Wi-Fi, removing the Threads platform and excluding skippable videos did not; the author calls the Threads case a possible early-release oversight | One author's observations at the time | Differs from Meta's rule that excluding any placement turns it off; may reflect early behaviour; predates the placement removal |
| Same author | Delivery is no different between expanded inputs and suggestions | Unverified assertion | Not covered by Meta; unverified |
| Loomer, 2025-06-23 (Meta guidance as quoted by PPC Land) | An ad set that excludes nothing and opts out of neither mobile nor desktop is the same as Advantage+ placements; formats unsupported by a placement are excluded automatically | Quoting Meta guidance | Agrees with 2.4 and 2.8 |
| PPC Land, 2026-09-04 (reading of Meta developer documents) | Under Advantage+ audience, whatever the advertiser enters becomes a suggestion; location and minimum age remain the practical hard boundaries | Author's reading | Agrees with the canonical model in the key terms |
| Loomer | Turning Advantage+ off should be the exception, supported by recent data; the label itself adds no special effect | Advice | Consistent with Meta's position; no data |
| Same | On Sales or Leads the system can exploit ages 65 and up for cheap, low-quality leads; remove the age maximum as a suggestion if quality is low | Author observation | Adds; not in Meta's pages |
| Loomer | Advantage+ sales allows Advantage+ audience with suggestions and custom-audience exclusions, which Advantage+ shopping did not offer; shopping could not exclude custom audiences, so one-time buyers could not be excluded | Practitioner guide and blog | Agrees with Meta's description of the legacy type as having no targeting control beyond location |
| Segwise (vendor), 2026-11-02 | Legacy app campaigns cannot be created on any API version from v25.0; new app campaigns are standard campaigns with Advantage+ audience, budget and placements on | Vendor guide | Agrees with the changelog (2.4) |
| Adweek press call as relayed by a practitioner, 2025-02-06 | Meta began testing a streamlined setup merging manual and Advantage+ sales flows; a Meta vice president said use is not mandatory | Press call; not on a Meta page read | Agrees with the later Meta-dated 29 May 2025 extension |

Sources: T03 practitioner#F3, F7, F18–F19, F35, F45–F46, F53–F55, F58, F63–F64, F68–F73, F80, F101.

### 3.3 Advantage+ versus manual setups

Two vendor data sets, one agency report and one unexplained press figure exist. They point in different directions, none was controlled by an independent party, and none covers lead quality or app campaigns well.

| Who and when | What they found | Conditions | How it relates |
|---|---|---|---|
| Wicked Reports (vendor that sells attribution), article 2025-06-10, republished 2025-11-26 | Across 55,661 Meta campaigns, new-customer acquisition cost on Advantage+ rose from USD 257 (May 2024) to USD 528 (May 2025) while the manual figure fell; Advantage+ share of budget rose 4% year on year | Vendor panel; the sample period wording is ambiguous; no spend or vertical mix given | Not covered by Meta; vendor bias possible |
| Same | On Advantage+ campaigns, last-click ROAS ran well above first-click ROAS over the three months before June 2025, and first-click ROAS fell in May 2025; the author infers that Advantage+ optimises toward last-click conversions | Inference, not a test | Not covered by Meta; see [10-measurement](10-measurement.md) on attribution |
| Same (opinion) | Use Advantage+ for bottom-of-funnel retargeting and manual campaigns for cold traffic | Not test-backed | Contradicts Meta's framing of Advantage+ as serving new people |
| Haus (measurement vendor), as reported by AdExchanger, 2025-10-29 | 640 geo-lift tests over 18 months, brands averaging just over USD 1 million a month on Meta: Advantage+ outperformed manual in 42% of tests and manual in 58%; when Advantage+ won, gains were not large. Reported separately: Advantage+ delivered 12% lower incremental return on ad spend at 18% lower daily spend than manual, and 17% less lift in the post-test window | Geo experiments (see [10-measurement](10-measurement.md)); the number of tests per arm is not given and the article's wording on which arm is which is ambiguous; the findings predate later Andromeda personalisation updates | Contradicts Meta's claims (2.10) in direction; vendor bias possible |
| Haus presenter, Marketecture Live, October 2025 (as reported) | Meta drove almost 20% lift to a brand's primary KPI on average, including new-customer revenue; Meta's click-based attribution underreports it by about 15% | Presentation summary | Relates to measurement, not structure |
| ADDITIVE (agency), article 2026-06-04 | Across 25 hotel clients, Advantage+ leads campaigns compared with the agency's earlier lead strategy gave on average 20% more leads, 17% lower cost per lead, 48% more impressions and 10% more clicks | Hotels only; dates, method and sample detail limited; the part read reports no lead quality or downstream conversion | Direction agrees with Meta's 14% figure (2.10); not comparable |

Conclusion on this evidence: no independent controlled test of Advantage+ against manual setups was found, the two vendor data sets disagree, and Meta's own claims have no published method. Test in your own account (a split test or a Conversion Lift test, see [10-measurement](10-measurement.md)) `[I]`.

Sources: T03 practitioner#F20–F27, F90–F91.

### 3.4 Budget structure

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Segwise (vendor), 2026-03-27 | With a campaign budget one daily amount is spread across ad sets; with ad set budgets each spends only its own (example: USD 20 a day per ad set for creative tests). Illustration: a USD 100 daily campaign budget over three ad sets might split USD 70, 20 and 10. Advice: do not switch ad set budgets to a campaign budget mid-campaign because it can reset learning; start a new campaign with the winning creative | Vendor guide; the split is illustrative | Agrees with 2.5 on mechanism; Meta does not document the reset |
| Practitioner guide, 2025-06-23 | Campaign budget is on by default in the streamlined flow (it was off by default in the older manual flow); with it on, a cost-per-result goal cannot be set inside an ad set; switching to ad set budget with one ad set keeps Advantage+ on, with several it turns it off and lowers the campaign score | Interface walkthrough | Agrees with 2.4 and 2.5 |
| Same guide | The ad set budget sharing checkbox appears only when a new Advantage+ campaign is switched to ad set budget and has at least two ad sets, whatever the objective; example: two ad sets at USD 100 a day, up to USD 20 can move to the stronger one | One author | Adds the location of the setting; the 20% is Meta's |
| Same author | Sharing sits between campaign budget (where Meta may put about 99% into one ad set) and fixed ad set budgets; the difference from campaign budget with minimums and maximums is unclear | Opinion | Both undocumented by Meta |

Sources: T03 practitioner#F65–F67, F76–F79, F105, F107–F108.

### 3.5 Account structure and consolidation

Practitioner evidence agrees with Meta's direction and is mostly one account at a time. The rules of thumb below are opinions: Meta gives no number.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Loomer, 2026-06-23 | About 50 optimised events a week per ad set; each extra campaign or ad set divides the budget and can cause overlap and fragmentation; USD 100 a day in one ad set is more efficient, in theory, than USD 100 split across five; separate ad sets still make sense by location, age and gender (hard limits), but detailed targeting and lookalikes are now almost always suggestions, so separate ad sets for them segment nothing; separate ad sets for remarketing are not needed as a rule | Rule of thumb and reasoning; no data | Agrees with 2.6 |
| Loomer, 2026-06-23 | The budget and the expected cost per optimised action decide how many ad sets it can support (example: a free PDF lead at about USD 2, where USD 100 a day buys about 50 leads, 100 ÷ 2 `[I]`; professional services at USD 500 a lead, where USD 1,000 a day buys only about 2 leads and does not go far) | Examples | Same logic as Meta's formula |
| Loomer, 2026-06-16 | Start with one campaign; add another only for a valid reason, judged by total daily budget, the primary goal and its average cost per optimised action, and secondary goals | Method | Consistent |
| Seer Interactive (agency), 2023-09-19 | One client account consolidated: January to August 2022 versus the same months of 2023, cost per link click USD 1.01 to 0.59 (-42%), click-through rate 0.75% to 1.35%, cost per landing page view USD 1.62 to 0.79. Before, the account split initiatives by audience, used manual placements for Stories and Feed, and split ad sets by ad type; after (Advantage+ placements, several ad types per ad set) active ad sets fell 73% from the start of 2023 and cost per link click went from USD 0.71 (Q1 2023) to 0.57 (Q2 2023) | One account; not a controlled test; the period spans other changes; agency | Agrees in direction with 2.6; link-click metrics, not conversions |
| Seer, same article | Recommends 3 to 5 ad sets per campaign and up to 5 active ads per ad set at a time on any platform; more may raise costs and lower conversion volume | Agency recommendation, untested | Opinion; Meta gives no number |
| Practitioner ad-limit notes | Advantage+ shopping allowed up to 150 ads in its single ad set; Advantage+ sales can hold 150 or more ads by spreading them over ad sets; the regular limit is 50 | Author's reads | Matches Meta (2.6): 150 is historical |
| PPC Land, 2026-10-21 (reporting Meta's peak-season post) | Ad sets under about 50 conversions a week cost about 28% more per purchase; Meta published no method, period or sample for this figure; Meta advises fewer ad sets and fewer edits | Trade press report of Meta's post; also in [01-system-model](01-system-model.md) | Agrees |

Sources: T03 practitioner#F48–F50, F57, F82, F84–F89, F98.

### 3.6 Audience segments and the existing-customer cap

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| Loomer, 2025-06-23 and a 2025 article | The existing-customer budget cap was an Advantage+ shopping setting; "existing customers" were defined by audience segments | Guide | Agrees with 2.7 |
| Loomer, undated | A new Help Centre article says the cap is no longer available and that advertisers "can still do the same thing manually" | Quoted; not checked against Meta's page at the time | Agrees with Meta's Help article |
| Loomer | Two manual replacements: (1) a manual Sales campaign whose ad set excludes the existing-customer custom audiences (a 0% cap on a prospecting campaign); (2) a manual Sales campaign with two ad sets on original audiences, one for existing customers and one broad with customers excluded, with a spend limit because campaign budget splits budget | Needs checking; "original audiences" may not be selectable in the streamlined flow | Differs in detail from the developer recipe (2.7) |
| PPC Land on a Meta developer blog, 2026-02-13 or 18 | The cap has no equivalent in the new structure | Date reported two ways | Differs from the Help article's two replacement options |
| Loomer | A 0% cap would exclude all customers, including people who bought another product and may convert; editing the account-level Existing Customers segment to match campaigns is a poor workaround | Untested opinion | Not covered by Meta |

Sources: T03 practitioner#F14, F56, F59–F62, F80–F81.

### 3.7 Placements

Reports of the removal of manual placement control began before Meta's page described it. They agree with Meta on Sales, Leads and App promotion and disagree on Engagement.

| Who and when | What they found or do | Conditions | How it relates to section 2 |
|---|---|---|---|
| PPC Land, 2026-08-26 | Advertisers began reporting on 25 August 2026 that the ad set placements control was disappearing from Ads Manager, replaced by value rules allowing up to a 90% bid decrease; the source was a practitioner's LinkedIn post, whose author said he had not seen it himself; Meta had published nothing at the time | Second-hand | Later confirmed in part by Meta's page |
| Social Media Today, 2026-10-12, and Loomer, 2026-10-27 | Ad set placement controls (removing placements or platforms, isolating mobile or desktop) are removed for Sales, Leads, App promotion and Engagement; Awareness and Traffic keep them; the performance goal does not change this | Press and practitioner reports | Differs on Engagement: Meta's page says Awareness, Traffic and Engagement keep manual selection |
| Loomer, October 2026 (reporting Meta guidance) | Alternatives to ad set exclusion: customise media per placement inside the creative (multiple media with per-asset aspect ratio, text, link and delivery settings); placement value rules; account-level placement exclusions by objective. Value rules are limited to seven placements (an expanded list was tested); lowering Audience Network bids by 50% or 90% via a value rule is recommended because that placement is most associated with cheap, low-quality optimised actions on Traffic campaigns; value rules cannot target native, banner, interstitial or rewarded video separately | Reported; not checked against a Meta page | Meta confirms account controls and, under Show more settings, ad-set exclusions for Sales, Leads and App promotion, where any exclusion turns the label off (2.8); the rest is unverified |
| Practitioner (value rules), via PPC Land | Bid adjustments from +1,000% to -90% per rule; rule sets hold up to 10 rules with up to two criteria each (age, gender, operating system, geography, device platform, placement); the first matching rule applies; placement-level rules widened in July and August 2025; a -90% cut suppresses a placement but cannot block it | Practitioner reports; Meta's documented limits are in [04-bidding-budget](04-bidding-budget.md) | The counts differ from Meta's documented limits; use Meta's |
| PPC Land, 2026-08-26 | Meta's Help Centre placements page lists 21 named placements; earlier PPC Land documentation counted 25 | Counting differs | Not a Meta statement of a total |
| Loomer, 2025-06-23 | For Sales or Leads with link-click or landing-page-view goals, remove Audience Network placements | Recommendation | Applied before the removal; for Sales, Leads and App promotion the exclusion stays under Show more settings and turns the Advantage+ label off (2.8) |
| Practitioner, 2025-10-16 | A default appeared that allows up to 5% of budget to reach each excluded placement | Date unconfirmed | Meta's API change is dated 8 October 2025 (2.8) |

Sources: T03 practitioner#F12, F17, F28–F36, F75.

### 3.8 Conversion locations; Website and shop and omnichannel

No practitioner evidence on Website and shop or on omnichannel campaigns was found in the sources read. For leads, the one controlled practitioner test of instant forms against website forms is in [08-leads-messaging](08-leads-messaging.md).

Sources: T03 practitioner (no Website and shop or omnichannel entries found; leads cross-reference only).

## 4. Field hypotheses (untested)

Section 4.1 is `[S]`: social posts and creator videos, without disclosed data unless stated. Section 4.2 is `[A]`: answers from Meta's AI business assistant, which are not Meta pages. Each row is a hypothesis, not advice. The test designs are ours `[I]`; none has been run.

### 4.1 Social posts and creator videos `[S]`

**Objectives and performance goals**

| Who and when | Claim | How to test it | Relation to Meta's statements |
|---|---|---|---|
| Creator (agency, test account), 2026-10-14 | Sales is the objective to start with for website purchases; maximise conversion value suits a store with low-margin and high-value products so the system stops chasing the cheapest sales | Run two ad sets with the same budget, one on number and one on value of conversions, and compare revenue and margin after a full window | Consistent with the definition of value goals (2.3); no data |
| Creator, 2026 | Optimise for purchase and aim for about 50 purchases in 7 days; if that is not possible, move up to add to cart or initiate checkout | Use the volume arithmetic of 2.3 on your own numbers | Consistent with Meta's 50-in-7-days anchor and its suggestion of a more frequent event; the creator's figures are not Meta's |
| Creator, 2026 | Changing a live Advantage+ campaign before about day 21 resets learning; the first seven days can look rough | Make one change at day 10 and one at day 25 on matched campaigns and watch the Delivery status | Contradicts Meta's window (about 50 results in 7 days after the last significant edit, [01-system-model](01-system-model.md)) |

**What counts as Advantage+, and how it behaves**

| Who and when | Claim | How to test it | Relation |
|---|---|---|---|
| Japanese practitioner account, 2025-04-11 | The shopping campaign label changed to "Advantage+ Sales Campaign", and it delivers as such only when campaign budget, Advantage+ audience and Advantage+ placements are on | Read the label before and after turning each lever off in a test campaign | Agrees with the three-lever rule |
| Social authors, 2025-02-06 to 2025-03-05 | The shopping campaign was renamed "Advantage Sales Campaign" (abbreviation kept); classic and "business as usual" campaigns were merged in March 2025 | Not testable now | Meta's own dated stage is 29 May 2025 (2.4) |
| Social author, 2025-04-19 | Accounts auto-switched to Advantage+ sales often had Advantage+ budget off, so no audience expansion or automatic placement optimisation and the campaign behaved like a standard one ("9 in 10", no data) | Check the Budget card in your own campaigns | Meta's guide says campaign budget is on by default in the new flow; not reconciled |
| Social author, November 2026 | With Advantage+ audience off, different age and gender ranges can be set per video or image in one ad set | Look for the option in a new ad set | Fits Meta's changelog entry of 19 October 2026 on "creative audience pairing" (age and gender set on the creative) `[M]` |
| Creators, 2026 (Advantage+ score) | A fully Advantage+ campaign needs campaign budget, audience suggestions with "go beyond" on and all placements; any change lowers the score (about 93 in the example); splitting spend with ad set budgets removes the budget criterion; excluding Audience Network or running only Reels and Stories removes full Advantage+ status; keep the score above 90 | Note the score before and after each change | Meta confirms a score appears while drafting and the three levers; the specific score effects and the Audience Network claim are not on a Meta page read |
| Creators, 2026 | Partial Advantage+ is not less effective, it learns differently and keeps control; a separate retargeting campaign is still needed because Advantage+ does not reach the frequency wanted in 7 to 14 days (no data) | Run retargeting inside and outside the campaign for matched periods | Opposite of the claim attributed to Meta below |
| Creator summary of a Meta claim | Meta promises no separate retargeting campaign is needed because one campaign serves new people and people with purchase intent; Meta sequences ads inside one ad set, using some as top-of-funnel and others as retargeting | Compare spend by audience segment (2.7) with and without a retargeting campaign | Not found on any Meta page read; attributed second-hand |

**Advantage+ versus manual**

| Who and when | Claim | How to test it | Relation |
|---|---|---|---|
| Creator, 2026 | A well-set-up Advantage+ campaign beats manual by 20 to 30% on average (no data) | Split test the two setups with equal budgets and the same creative | Meta's claims range 9 to 22% (2.10); vendors disagree (3.3) |
| Social author, December 2025 (one account, 132 views) | Manual beat Advantage+ in summer 2025 tests, but Advantage+ did better after the Andromeda update | Repeat the test now | No data; consistent with Haus's note that its findings predate later updates |
| Agency CEO, 2024-07-09 (multi-account, no figures) | Running the shopping campaign alongside standard campaigns beat the shopping campaign alone, because it learns from pixel-wide conversions; this is "Meta's recommended setting" | Compare an account with and without standard campaigns | The "recommended by Meta" claim is on no Meta page read |
| Social authors, 2025 | Standard campaigns would be retired around the end of June 2025; advertisers were being forced into Advantage+ | None needed | No Meta page states a retirement date for manual campaigns; Meta says manual features remain available (2.4) |

**Budget structure**

| Who and when | Claim | How to test it | Relation |
|---|---|---|---|
| Creator, 2026-10-14 | Use campaign budget by default; choose ad set budgets only for specific audiences, offers or products | Compare outcomes with equal total budget | Consistent with Meta's guidance (2.5) |
| Creator, 2026-05-11 | Ad set budget with suggested amounts per ad set is a middle option when the split is unclear; ad set budgets suit cases where one age group has higher lifetime value | Run both | Practitioner preference |
| Creators, 2026-07-21 and 2026-10-05 | On a new ad set, set a 7-day minimum near one times the target cost per acquisition per day, keep combined minimums at or below 20% of total budget, then remove it; use a maximum on a fatiguing ad set (for example cut from 30% to 20% of total) | Compare an ad set with and without the minimum | Spend limits are Meta's tool (2.5); the percentages are the creator's |
| Social author, 2026-03-12 (single account) | Run at least three ad sets at all times, set minimum spend limits on each so Meta must spread spend, and keep any ad set under 40% of spend | Test on a comparable account | Meta says the minimum is a target, not a guarantee; this practice assumes it forces spread |
| Social author, 2025-09-26 | Campaign-budget minimums changed from fixed dollar amounts per ad set (for example USD 100 a day) to a percentage of the campaign budget (for example 25%; the author suggests 15% in practice), rolled out to more ad accounts | Check the spend limit dialog | Meta's pages describe a percentage or amount choice (2.5), with no date |
| Social authors, 2025-12-01 and later (vendor) | Keep cost controls away from daily ad set budgets; use a campaign budget high enough that cost controls, not daily caps, limit spend; ad set budgets with cost controls are a trap; refresh ad sets not spending against their cost controls every 7 to 10 days | Run cost-controlled ad sets under each budget type | Cost controls: [04-bidding-budget](04-bidding-budget.md); not covered by Meta here |
| Social author, November 2026 | Ads Manager refuses to publish a new or duplicated campaign until its budget meets a floor that varies by objective and country (advice: test the floor before peak season) | Try publishing a campaign at a very low budget | Not on any Meta page read; the floor, its source and its scope are unknown |

**Account structure and consolidation**

| Who and when | Claim | How to test it | Relation |
|---|---|---|---|
| Creator, 2026-10-14 | Splitting GBP 100 a day into ten ad sets of GBP 10 starves each; ten ad sets under one campaign budget lets the system pick the route | Run both for a full window | Agrees with Meta's fragmentation chain (2.6) |
| Creator, 2026-07-21 | One core Sales campaign per hero product or offer on campaign budget, one ad set per creative batch of about 4 to 8 ads; new creative goes in a fresh ad set because Meta may keep spending on historical winners | Compare a new ad set against adding ads to the old one | Opinion; Meta gives no number of ads |
| Creator, 2026-07-21 (one anonymised skincare account) | CPA halved and ROAS doubled after cutting many ad sets to two under one campaign, with no new creative | Not repeatable from the video; he notes other variables may have moved and that the on-screen total differs from the spoken figures | Anecdote; consistent in direction with Seer (3.5) |
| Ben Heath (creator), 2026-02-17 | Runs 20 or more ads in one ad set because Meta now handles them (linked to Andromeda); consolidate to as few campaigns and ad sets as possible, often one of each (example: 70 conversions a week over ten ad sets, about 7 each, struggle to leave learning; one ad set with 70 can); multiple ad sets are still needed for some content strategies and high-ticket offers | Test a larger ad set against a smaller one | Agrees on the arithmetic; the ad count is opinion, Meta's limit is 50 |
| Same creator | Auction overlap means one advertiser's campaigns or ad sets bidding against each other | Not testable from outside | Contradicts Meta: ad sets from one advertiser do not bid against each other; only the highest total value enters (01, 2.10) |
| Social authors, 2025 to 2026 | Keep ad sets broad, test and scale inside the same ad set rather than copying winners (a copy resets learning); ship ads in batches of five and switch off whole ad sets rather than single ads; a 1,000-ad or 2,500-ad account limit | Compare scaling by copy and by budget on matched ad sets | Copies resetting learning is consistent with Meta (copying forces learning); the 1,000 and 2,500 limits match neither the 5,000-ad nor the 1,000-dynamic-creative figure Meta gives |
| Social authors and creators, 2026 | Structure by geography (Europe grouped, US separate) or by country when running internationally; one creative-testing prospecting campaign plus one retargeting campaign | Compare | Meta allows combining small geographies in one ad set (2.6); keeping large markets separate is compatible |

**Audience segments**

| Who and when | Claim | How to test it | Relation |
|---|---|---|---|
| Phil Kiel (named analyst, social post), 2026-06-09 | In 76 accounts (about USD 90 million spend, January to May 2026), healthy accounts kept prospecting at 75% of spend or more; drift starts when engaged plus existing exceeds about 20%; existing-customer cost per thousand people reached ran at 7.4 times the new-audience figure; 13 of the 76 accounts had no segments defined. Remedies in order: exclude purchasers, email list, site visitors and social engagers from prospecting; consolidate overlapping campaigns; if existing-customer spend keeps climbing, run one retention ad set capped at about 1% of total spend | Read your own segment breakdown (2.7) | Author's dataset and thresholds; method not published; Meta gives no threshold. The sources read flag the analysis as vendor-neutral |
| Same | Existing customers convert at nearly three times the rate of cold audiences at half the CPA | None possible: no source given | Unsourced figure |
| Same | Engaged audience = custom audiences of people who interacted without buying (site visitors 30 to 180 days, non-purchasing email or SMS subscribers, app activity, lead form submissions, video viewers at meaningful thresholds); Existing = purchase-based audiences only; social media engagers cannot be placed in Engaged and are classed as new | Define both and read the breakdown | Meta's UI wording is shorter and gives no windows or sources; the engager rule is not on a Meta page read |
| Creators and a social author, 2026 | Purchase-based audiences can be kept up to 730 days (a relayed representative notice from 18 May 2026; a 2026 creator says the maximum is 730 days; another creator says 720); a 180-day segment counts buyers from seven months ago as new | Set the window to the longest offered and watch the "new" share | No Meta page read confirms any of the figures; the API's automatic exclusion field does list 730 days (2.7) |
| Creator, 2026-10-05 | A 30-day sales campaign of about USD 18,000 spend showed new customers under 50% of budget, engaged about USD 5,000, existing customers about 25%, with frequency near 25 among existing customers over 30 days; he has seen 40 to 50% on existing customers | Read your own breakdown | One account's reading |
| Creators, 2026 | Segmentation is worth testing from about USD 150 to 200 a day; at about USD 50 a day do not segment | Test | Own rule of thumb |
| Creator, 2026-02-17 | Separate cold and warm ad sets overlap, because warm audiences sit inside suggestions and Meta also targets beyond them; an experiment with warm and cold ad sets gave very similar splits across new, engaged and existing customers, read as Meta ignoring the inputs | Repeat the experiment with a tight definition of existing customers | Consistent with Meta's statement that suggestions are hints, not limits |
| Creators, 2026 | "Customer lifecycle strategy" at ad set level: "Acquire new customers" excludes existing (and optionally engaged) audiences; "Get conversions from all audiences" is used for retargeting; Meta's early-access programme lets an advertiser spend only on people who have never purchased (March 2026) | Look for the option in a new Sales ad set | The API goal exists for Sales ad sets (2.7); no source confirms the Ads Manager option for Advantage+ sales |
| Creator, 2026 | The engaged and existing definitions are set up by default when a campaign is created | Open Advertising settings in a new account | Contradicts Meta's screen, which showed "Not defined" until set (2.7) |
| Social author, November 2026 | Meta added recommendations to keep existing customers out of new-customer campaigns; one account went from 22% to 41% spend on engaged non-buyers in two months; predicted lifetime value per new customer can be sent through the Conversions API | Look in Account overview | Single-account report; not on a Meta page read |
| Creator advice on the cap, 2024-12-02 | Set the cap to 0% or leave it unset for broad prospecting; entering 0% aims at zero spend on existing customers | None now: the cap is retired | Describes the retired setting (2.7) |

**Placements**

| Who and when | Claim | How to test it | Relation |
|---|---|---|---|
| Creators, 2026 | Keep Advantage+ placements on unless one placement takes budget with no sales (example: 70% of spend on Instagram with no sales); editing placements is not recommended | Read the placement breakdown over a full week and compare with account-level exclusions | Consistent with Meta's recommendation; the breakdown caution in 01, 2.11 applies |
| Social author, November 2026 | Audience Network formats changed; Meta expects higher click-through, more delivery and a lower conversion rate per click there; check placements when click-through rises | Compare Audience Network conversion rate before and after | Not on a Meta page read |
| Social author, 2025-10-09 (relaying trade press) | A Marketing API update lets up to 5% of spend go to excluded placements when Meta predicts better results; legacy APIs to be deprecated in 2026 | None | The 5% parameter is confirmed (2.8) |

### 4.2 AI-assistant answers `[A]`

Answers from Meta's AI business assistant, not confirmed by a Meta page unless the Relation column says so. They are hypotheses to check in Ads Manager or the documentation.

| Topic | The answer | How to test it | Relation to Meta's pages |
|---|---|---|---|
| Advantage+ leads goals | Same goals as manual leads ("maximise number of leads or conversion leads") across instant form, website form, calling and click-to-message | Open a new leads campaign and read the goal list for each location | Meta's pages give three readings for website plus instant forms (2.3); "conversion leads" is the developer name for the qualified-leads goal (see [08-leads-messaging](08-leads-messaging.md)) |
| Advantage+ off triggers (leads) | Manually selecting placements or setting ad set budgets turns Advantage+ off | Change one at a time on a draft | Placements agree with Meta; Meta says a single ad set keeps it on and several turn it off, which the answer omits |
| Turning Advantage+ campaign budget on or off | A 2-hour minimum applies before it can be switched again | Switch twice in succession | Not on any Meta page read |
| Switching budget type | Switching from campaign budget to ad set budgets resets the spend limits | Set a limit, switch, check | Not on a Meta page read (the 15-minute delay for limit edits is on a Meta page) |
| Account limit error | Error number 1487809 at the limit | Hit the limit | Not on a Meta page read (the 100,000 archived-object figure is on Meta's developer page) |
| Multi-account limits | 10,000 active ad sets or campaigns, or one per USD 1 of typical daily spend, whichever is higher; consolidation raises the limit | Read the limit message | Meta's pages give 5,000 for regular and 10,000 for managed accounts; the USD 1 rule has no source |
| Advantage+ app consolidation | Consolidate when a campaign gets fewer than 88 installs a day, because reporting is likely to show null conversions | Check reporting at lower volumes | Not on a Meta page read; the 50-event learning anchor is Meta's |
| Advantage+ app rules | No exclusion, detailed, gender, device, lookalike or custom-audience targeting; minimum age 18 (21 in some countries); 90-day install exclusion; Traffic, Engagement, Leads and Sales cannot be used for mobile app ads with this type; up to 50 creative items and 5 texts | Compare with the setup screen | Matches the Meta pages read (2.4); no new claim |
| Existing-customer cap workaround in Ads Manager | A campaign budget with two ad sets; ad set 1 with a spending limit and the existing-customer audiences added with "Use as a suggestion" unticked; ad set 2 duplicating it and excluding the same audiences; the system aims to keep ad set 1 under the limit | Build it and read the segment breakdown | Matches the developer recipe in outline (2.7); the UI steps are not on a Meta page read |
| Segments | Meta does not define Engaged or Existing automatically; the advertiser adds custom audiences at account level; the breakdown is under Breakdown → By demographics → Audience segments; the "Acquire new customers" lifecycle option excludes existing (and optionally engaged) audiences | Open Advertising settings and the Breakdown menu | The first two agree with Meta's screen (2.7); the lifecycle option is unconfirmed for Advantage+ sales |
| Placements after the removal | Remaining controls for Sales, Leads and App promotion: (a) customise media per placement, up to 10 images or videos per ad; (b) placement value rules; (c) account-level exclusions by objective | Look for each control in the ad and Advertising settings | Meta confirms account controls (2.8); (a) and (b) are not on a Meta page read |
| Account-level exclusion list | Audience Network native, banner and interstitial; Audience Network rewarded videos; Facebook Marketplace; Facebook right column; available for all six objectives | Open Advertising settings → Placement controls | Meta's developer list names Audience Network classic, rewarded video and in-stream video, Marketplace and the right column; the naming and the "by objective" scope differ |
| Website and shop | The location "has been discontinued"; the same assistant elsewhere says Shops still works under the Website location through personalised destinations; Shops moved to website checkout in September 2025; Meta purchase metrics now show 0 (with up to 39 months of history), and you should track Website purchases and Shop-assisted purchases; draft campaigns were updated automatically; a Website and shop ad sending people only to the website needs an audience in a Shops country, a Feed, Stories or Reels placement, one of five conversion events and eligible product sets | Look for the location and the metrics in Ads Manager | The assistant contradicts itself; the checkout change agrees with Meta's pages (2.9); the metric claim and automatic update are not on a Meta page read |
| Non-conversion goals | Landing page views, link clicks, reach and impressions do not optimise for likely buyers, so they give more clicks or reach at lower cost but fewer, more expensive purchases; Meta recommends a conversion goal for website sales once the Pixel is installed | Same budget, two goals, compare cost per purchase | Consistent with the mechanism in 2.3; no figure |

## 5. What is not known

### 5.1 What Meta does not publish, or what no source read shows

| Area | Not published or not found |
|---|---|
| Structure numbers | A recommended number of ad sets per campaign or ads per ad set (Meta gives hard limits and one formula only); the overlap or fragmentation level at which harm begins |
| Campaign budget | How the system decides the distribution across ad sets; how much one ad set can receive; whether switching the budget structure of a running campaign restarts learning; whether a new-campaign minimum budget floor exists (one practitioner reading only, with no value, scope or Meta source) |
| Spend limits | How the developer recipe for the existing-customer cap (the same value for minimum and maximum) squares with the Help page's advice to keep a gap; the steps behind Meta's two Help-article replacements for the cap; whether the refund of overspend above a weekly maximum is automatic |
| Advantage+ definition | What "Advantage+ destination" means on Meta's marketing page; how partial states are reported; whether other legacy campaigns were paused at v26.0; what "PCA" stands for in the changelog entry |
| Performance goals | The goal list live in Ads Manager for combined website and instant forms, and for Advantage+ leads; whether Ads Manager shows lead value optimisation for every conversion location (its requirements are documented, 2.3); how delivery differs by goal for sales and leads (only practitioner explanations exist) |
| Placements | The exact date manual placement selection was removed; whether the rollout has reached every account; what controls remain for Sales, Leads and App promotion beyond the removed selection option, exclusions under Show more settings and account controls (selection stays for Awareness, Traffic and Engagement); how the 5% allowance behaves now; the current account-level exclusion list (the reference read was last updated in April 2024); the Ads Manager date of the allowance default |
| Segments | The look-back window for purchase-based segments (any figure beyond the API's retention-day options is practitioner-only); who sees the breakdown and when; how "new" is determined for people in neither segment; whether the customer lifecycle goal appears in Ads Manager for Advantage+ sales |
| Shops and omnichannel | Whether "Website and shop" is still selectable; its geographic limits (a "US only" note appears in an older flow); practitioner evidence for either location |
| Evidence | The method and baseline behind every Meta-reported performance figure (2.10); any independent, controlled comparison of Advantage+ with manual setups; lead quality under Advantage+ leads; outcomes of Advantage+ app campaigns beyond Meta's and a vendor's claims; evidence on consolidation beyond single accounts and agencies; evidence on structuring leads and app campaigns |

### 5.2 Unresolved conflicts that matter to a learner

| Topic | One side | Other side | Status |
|---|---|---|---|
| Is the existing-customer budget cap gone? | Help article: not available in Advantage+ sales; v26.0 changelog pauses campaigns that use it (29 July 2026) `[M]` | A developer page updated 16 June 2026 and an older Help page still describe it; a 2024 creator video describes it as active `[M]` `[S]` | The later dated changelog entry settles retirement; confirm in Ads Manager |
| Were all legacy campaigns paused at v26.0? | Developer blog (18 February 2026): all remaining will be paused in v26.0 `[M]` | Changelog (29 July 2026): only campaigns using the cap are paused; the release summary lists no pause `[M]` | Newer entry says cap campaigns only; actual status unknown |
| Which toggles define Advantage+? | Meta: all three levers; excluding any placement turns placements off `[M]` | Practitioner and creator edge cases (Threads, Android-only, skippable videos, Audience Network) `[P]` `[S]` | Meta's rule is the reference; edge cases are unconfirmed and predate the placement removal |
| Manual placement control after October 2026 | Meta: removed for Sales, Leads and App promotion; kept for Awareness, Traffic and Engagement; rollout gradual `[M]` | Practitioners: Engagement also loses it; Meta's other Help pages say placements can still be chosen manually; the placement card in Advertising settings was observed but its status unread `[P]` `[M]` `(UI)` | Meta's removal notice is newer than the pages that contradict it; exact date unknown |
| 5% allowance wording and date | Per excluded placement (one Help page) `[M]` | Of total budget (another Help page); API date 8 October 2025; practitioner UI date 16 October 2025 `[M]` `[P]` | Use 8 October 2025 for the API; UI date unverified |
| Goals for website plus instant forms | Maximise leads only `[M]` | Maximise qualified leads only; or qualified leads with CRM via the Conversions API `[M]` | Meta's pages disagree; the creation flow was not observed |
| Is "Website and shop" a live location? | Help table and developer pages list it `[M]` | Practitioners and the AI assistant report removal after the checkout change; the assistant also contradicts itself `[P]` `[A]` | Likely retired; not observed |
| Account limits | Regular 5,000 campaigns, ad sets and ads; managed 10,000, 10,000 and 50,000 `[M]` | AI answer: 10,000 active, or one per USD 1 of daily spend; social authors: 1,000 and 2,500 ads `[A]` `[S]` | Meta's figures are the only dated ones |
| Purchase-audience window | Not defined on any Meta page read; the API retention options go to 730 days `[M]` | 720 or 730 days in advertiser settings (creators; a relayed representative notice of 14 May 2026) `[S]` | Unconfirmed |
| Definition of the engaged segment | Meta's screen: aware of the business or interacted but not purchased `(UI)` | Practitioner rules with site-visit windows and exclusion of social engagers `[S]` | Use Meta's wording; the rest are advertiser choices |
| What a minimum spend limit does | Meta: a target, not a guarantee `[M]` | Practitioners: forces the system to spread spend `[S]` | Meta's description is the documented one |
| Operating system targeting for app campaigns | API: not supported `[M]` | Help setup steps show "Devices and operating systems" `[M]` | UI versus API; check Ads Manager |
| Placement insights for app campaigns | One page: not available | Another page: placement is a breakdown `[M]` | Unresolved |
| Is campaign budget on by default? | Help: yes in the new flow `[M]` | One practitioner: accounts auto-switched in 2025 often had it off `[S]` | Check the Budget card |
| Instagram Explore for catalog ads | API: removed 29 July 2026 `[M]` | Undated Instagram page: Explore is a placement `[M]` | Newer entry applies to the API; interface unconfirmed |
| Does Advantage+ beat manual? | Meta: 9% to 22% better on varied metrics `[M]` `[P]` | Vendor panels: new-customer cost up; geo tests: manual wins 58% `[P]` | No independent evidence; test in your own account |

### 5.3 Items waiting for verification

Meta's own percentages for each automated type (footnotes unread); the 22% ROAS claim (relayed); the 730-day purchase window and the "Customer lifecycle strategy" option (only relayed or creator sources); the November 2026 reports of a new-campaign budget floor, Audience Network format changes, per-creative age and gender ranges and lifetime-value inputs; the alternatives to placement exclusion as reported; the pause status of legacy campaigns; the present state of "Website and shop"; whether Explore still appears for Advantage+ catalog ads in the interface.

## 6. Check yourself

**1. Name the three settings that define a conversion campaign, and say which one steers delivery.**
Objective, conversion location and performance goal `[M]`. The performance goal is the outcome the system bids on in the auction, so it steers delivery; the objective mainly decides which locations, goals, ad types and placements you may choose `[M]` `[I]`.

**2. A sales campaign has a daily budget of USD 100 and a cost per purchase of USD 25. How many ad sets can it feed, and what would one ad set need to leave learning?**
Weekly budget 100 × 7 = USD 700. 700 ÷ (25 × 50) = 700 ÷ 1,250 = 0.56, so no more than one ad set, and even one will not reach 50 purchases: 700 ÷ 25 = 28 a week. To reach 50 it needs about 50 × 25 ÷ 7 = USD 178.57 a day. Options: raise the budget, optimise for a more frequent event (a trade-off in what the system finds), or accept "Learning limited" `[M]` `[I]`.

**3. A Sales campaign has campaign budget on and Advantage+ audience with suggestions, but one ad set excludes Audience Network at ad set level. The advertiser also excluded Marketplace at account level. Is it Advantage+?**
No: excluding a placement in an ad set turns the placements lever off, which makes the whole campaign non-Advantage+. The account-level exclusion alone would not have changed the state. (In accounts where the rollout has removed ad set placement selection for Sales, the ad set exclusion would not be possible at all.) `[M]`

**4. A campaign budget of USD 80 a day has four ad sets with a maximum of USD 20 each. One is paused. What is the most the campaign can spend per day, and per week?**
Three active ad sets at USD 20: USD 60 a day, and at most 7 × 20 = USD 140 per ad set a week, so USD 420 a week. The campaign budget is USD 80 a day (560 a week), so USD 20 a day of the budget cannot be spent unless the maxima are raised or the paused ad set is restored `[M]` `[I]`.

**5. You set a minimum spend limit of USD 50 a day on an ad set that also has a strict cost per result goal. The ad set spends USD 30. Do you get a refund, and was something broken?**
No refund and nothing broken: a minimum is a target the system tries to reach, not a guarantee, a cost goal or bid cap can make it unachievable, and Meta does not refund for missing it `[M]`.

**6. A segment breakdown for USD 12,000 shows existing customers at 38% of spend. What is the amount, what does Meta say about whether that is acceptable, and what would you check first?**
12,000 × 0.38 = USD 4,560. Meta gives no acceptable share. The first check is whether the campaign is meant to win new customers and whether purchasers are excluded or the "existing customers" segment is defined with a window so short that earlier buyers count as new. Mechanism: with suggestions rather than limits, people close to the business have a high estimated action rate and win the auction `[M]` `[I]`.

**7. You want about 15% of a USD 400 daily campaign budget to go to existing customers now that the cap is gone. Describe the documented method and give the amounts.**
Two ad sets under the campaign budget: ad set 1 includes the existing-customer custom audience as a limit (relaxation 0) with the daily minimum target and daily spend cap both set to X = 0.15 × 400 = USD 60; ad set 2 duplicates it and excludes that audience. The minimum is only a target, so the split can drift, and the same-value recipe sits uneasily with the Help page's advice to keep a gap between minimum and maximum `[M]` `[I]`.

**8. Which objectives lose manual placement selection, and what remains? A blog says Engagement loses it too. What do you conclude?**
Meta's page: Sales, Leads and App promotion default to Advantage+ placements and the option is removed from ad sets; Awareness, Traffic and Engagement keep it; rollout is gradual. Account-level placement controls still apply. The Engagement claim is practitioner-only and Meta's page contradicts it, so conclude that it is unconfirmed `[M]`.

**9. A guide tells you to exclude Audience Network at ad set level on your Sales campaign. What do you do?**
Check whether the control exists in your account; if it does, remember that an exclusion turns the Advantage+ label off and check whether the 5% allowance setting is on, since then up to 5% of spend may still reach excluded placements. If it does not, use account-level controls if the business needs the exclusion `[M]`.

**10. Meta shows 9% and 20% lower cost for Advantage+ sales on different pages. Can you average them to expect about 14.5%?**
No. Each is a Meta figure with an unread footnote, a different baseline and no published method; they cannot be compared, added or averaged, and no independent controlled test exists `[M]` `[I]`.

## 7. Connects to

- [04-bidding-budget](04-bidding-budget.md): bid strategies that campaign budget shares across ad sets, value rules, the 5-times and 10-times minimum-budget rules, scaling steps and the cost-control evidence build on 2.3 and 2.5.
- [05-audiences](05-audiences.md): Advantage+ audience controls and suggestions, custom audience windows, customer lists and lookalikes, and the ad set goal for customer lifecycle build on 2.4 and 2.7.
- [06-creative](06-creative.md): ad volume, flexible ads, per-placement media, creative specifications and Instagram format rules build on 2.6 and 2.8.
- [07-catalog-commerce](07-catalog-commerce.md): Advantage+ catalog ads, product sets, Shops and the checkout change build on 2.2 and 2.9.
- [08-leads-messaging](08-leads-messaging.md): instant forms, qualified-leads optimisation, messaging goals and Advantage+ leads build on 2.2 and 2.3.
- [09-app](09-app.md): Advantage+ app campaigns, SKAdNetwork and Aggregated Event Measurement limits build on 2.3 and 2.4.
- [11-diagnostics](11-diagnostics.md): learning-limited ad sets, fragmentation and spend drift to existing customers are the structure causes to check first.
- [12-playbooks](12-playbooks.md): the structure decisions here (one or two ad sets, campaign or ad set budget, segment definitions) are the starting layouts.
- [13-policy-privacy](13-policy-privacy.md): special ad categories restrict Advantage+ features and the customer lifecycle goal.
