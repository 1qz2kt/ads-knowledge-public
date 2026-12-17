# 04 — Bidding and budget

Verified on: 2026-12-05 · Tags: see [README](README.md#evidence-tags) · Updated on: 2026-12-05 (10 statements that said something was not known corrected from platform pages) · Corrected on: 2026-12-17 (what Google has published on the prediction behind Smart Bidding added by card G-07; the June 2026 names, Enhanced CPC for hotel campaigns and the bid-shortcut floors corrected by card G-05; earlier that day: the 1 June 2026 pacing sentence made exact, and the conversion-volume table, a 40-conversion example and the Learning status wording corrected; see section 8); earlier on 2026-12-16 (one sub-section moved; Enhanced CPC, the August 2026 change, ad-schedule pacing and stale unknowns corrected; see section 8)

**Where this sits:** This module comes after the machinery (01), the signals (02) and the campaign structure (03). It turns them into decisions: how much to pay, how much to spend, and how to protect what the system has learned.
**Read first:** [01 — System model](01-system-model.md), [02 — Signals](02-signals.md), [03 — Campaign structure](03-campaign-structure.md)
**After this you can:**
- Pick a bid strategy for a goal and say what it needs before it can work.
- Set a first Target CPA or Target ROAS from your own numbers instead of a wish.
- Use budgets, shared budgets and bid adjustments correctly, and know which ones Smart Bidding ignores.
- Choose between a seasonality adjustment and a data exclusion when an event distorts learning.
- Judge a bidding change at the right time, in the right size of step.

## 1. The idea in plain words

Imagine you hire a very fast buyer to shop for you at thousands of tiny auctions every minute. You cannot watch each one. So you give the buyer two things: a goal and a spending limit. The goal might be "get me as many customers as you can", or "get me customers at about this price", or "get me sales at about this return on what I spend". The spending limit is the budget.

The buyer then decides, for each auction, how much that one chance is worth. It looks at who is searching, on what device, at what time, and how often people like that have bought before. A promising chance gets a high offer. A poor one gets a low offer, or none. You never type a number for each auction. You only steer.

This only works if the buyer learns from true information. If your sales are not being counted, or every sale is counted as worth the same, the buyer learns the wrong lesson and shops badly for you. So a good part of this module is about feeding the buyer honest information, and about telling it when something unusual is coming, such as a big sale, or when something broke, such as a tracking tag.

There is also a patience rule. After a big change the buyer needs time to adjust, and the results of a click arrive late because people buy days later. A beginner who judges the result the next morning will often undo a good change. A beginner who changes the target every few days never lets the buyer settle.

Last, a target is a promise you ask the system to keep, so it should come from what your account has really achieved. A target that is far too ambitious makes the buyer so cautious that it buys almost nothing. Start close to reality, move in small steps, and give each step time.

### Key terms used in this module

- [**bid**](14-glossary.md#bid): the most you tell Google Ads you are willing to pay for one result of an ad, for example one click. [M]
- [**bid strategy**](14-glossary.md#bid-strategy): the rule set that decides what each bid is; which strategies you can pick depends on the campaign type or ad group. [M]
- [**Smart Bidding**](14-glossary.md#smart-bidding): the group of bid strategies in which Google's machine learning sets the bid for each individual auction, aiming at conversions or conversion value. [M]
- [**conversion**](14-glossary.md#conversion): a valuable action a person takes after an ad interaction, such as a purchase or a form submission; tracking records it. [M]
- [**Maximize conversions**](14-glossary.md#maximize-conversions): a strategy that aims for as many conversions as possible within the budget; an optional target CPA can be added. [M]
- [**CPA**](14-glossary.md#cpa): cost per action, meaning total cost divided by the number of conversions. [M]
- [**Target CPA**](14-glossary.md#target-cpa): a strategy that sets bids to win as many conversions as possible at or below the average cost per action you choose; the target is an average, not a ceiling on each conversion. [M]
- [**ROAS**](14-glossary.md#roas): return on ad spend, meaning conversion value divided by ad cost. [M]
- [**Target ROAS**](14-glossary.md#target-roas): a strategy that aims to get more conversion value at the return you set; it needs conversion values to be reported. [M]
- [**value-based bidding**](14-glossary.md#value-based-bidding): bidding on the value each conversion brings rather than on the count of conversions; it is most helpful when conversions differ in value or a specific ROAS target exists. [M]
- [**conversion value rule**](14-glossary.md#conversion-value-rule): a rule that changes the value recorded for a conversion when a stated condition (audience, location or device) is true; it feeds value-based bidding. [M]
- [**conversion window**](14-glossary.md#conversion-window): the number of days after an ad interaction during which a conversion is recorded. [M]
- [**manual CPC**](14-glossary.md#manual-cpc): bidding in which you set the maximum cost per click yourself; the bid stays what you typed until you change it. [M]
- [**enhanced CPC**](14-glossary.md#enhanced-cpc): an optional feature of manual CPC that adjusted click bids by the likelihood of a conversion; no longer available for Search and Display since the week of March 31, 2025. [M]
- [**bid adjustment**](14-glossary.md#bid-adjustment): a percentage by which you raise or lower a bid when a condition such as device, place, schedule or audience is true; not supported on Smart Bidding strategies, which set those bids themselves. [M]
- [**portfolio bid strategy**](14-glossary.md#portfolio-bid-strategy): one automated bid strategy with one set of targets applied to several campaigns at once. [M]
- [**shared budget**](14-glossary.md#shared-budget): one budget used across several campaigns. [M]
- [**average daily budget**](14-glossary.md#average-daily-budget): the amount you are willing to spend per day on average; a single day can reach 2 times it, and the monthly limit is the figure times 30.4. [M]
- [**campaign total budget**](14-glossary.md#campaign-total-budget): the maximum spent over a campaign's whole duration, with required start and end dates; it cannot be used with a shared budget. [M]
- [**seasonality adjustment**](14-glossary.md#seasonality-adjustment): a setting that tells Smart Bidding the conversion rate will change temporarily on specific dates, for example during a sale. [M]
- [**data exclusion**](14-glossary.md#data-exclusion): a setting that tells Smart Bidding to ignore data from a stated period because the data is wrong, for example after a tracking outage. [M]
- [**exploration**](14-glossary.md#exploration): Smart Bidding Exploration, a setting that lowers the effective Target ROAS by a tolerance you pick so the bidder tries new traffic it would otherwise skip. [M]

## 2. Mechanics

### 2.1 Smart Bidding overview

#### What a bid and a bid strategy are
A [**bid**](14-glossary.md#bid) is the most you tell Google Ads you are willing to pay for one result of an ad, for example one click. A [**bid strategy**](14-glossary.md#bid-strategy) is the rule set that decides what each bid is. You choose the strategy, and it sets the bids for every auction the campaign enters. Which strategies you can pick depends on the campaign type or ad group [M]. The right choice also depends on which networks the campaign targets and whether your goal is clicks, impressions, conversions or views [M].

If you set no specific bids for a targeting option, Google Ads uses the ad group's default bid [M].

A bid strategy can apply to one campaign (a standard strategy) or to several campaigns at once (a [**portfolio bid strategy**](14-glossary.md#portfolio-bid-strategy)). Google recommends the portfolio option [M]. Portfolios are covered in a later section of this module.

Sources: F145, F146, F147, F31, F188

#### What Smart Bidding is
[**Smart Bidding**](14-glossary.md#smart-bidding) is the group of bid strategies in which Google's machine learning sets the bid for each individual auction, aiming at conversions or conversion value. Google trains it on hundreds of billions of search queries and combinations of signals, and it uses those signals at auction time to set the bid [M]. It is one of several bidding methods in Google Ads [M]. Strategies named in the help pages include Target ROAS and Maximize conversion value (both optimize for value), and enhanced CPC (ECPC), which has since ended for Search and Display campaigns (section 2.6) [M]. The other strategies (Maximize conversions, Target CPA) are defined in the next sections.

Why it works this way: the system decides at the moment of each auction. A human cannot set a different bid for every combination of device, place, time and person. The algorithm can, so you give it a goal (a target or a "get the most" instruction) rather than a bid [I].

What Google's research says about the prediction behind it: Google authors have published papers on predicting the click-through rate of search ads (2013 and 2022) and on predicting conversions that arrive late (2021, tested on app-install ads) [E], and a March 2023 article by two Google engineers on Think with Google says Smart Bidding builds a predictive model of who is likely to convert [M]. None of the papers names Smart Bidding as the system it describes. Among the sources we read, we found no Google publication of which model Smart Bidding uses, the full list of signals it weighs, or how its prediction becomes a bid (see the [G-07 maths page](maths/ranking-stack.md)).

Sources: F2304–F2308, F2310

Smart Bidding is not the only way to bid. [**Manual CPC**](14-glossary.md#manual-cpc) means you set the maximum cost per click yourself; it is covered in section 2.6.

Sources: F161, F182, F27, F83, F208, F249, F1129

#### What you must have in place first
- **Conversion tracking.** Smart Bidding requires conversion tracking to be set up and enabled [M]. Without it, automated bidding is still available, and the option the help pages name is Maximize clicks [M]. A [**conversion**](14-glossary.md#conversion) is a valuable action a person takes after an ad interaction, such as a purchase or a form submission; tracking records it.
- **Conversion actions set as Primary.** Each conversion action is either primary (used for bidding) or secondary (observation only). Smart Bidding considers only primary actions, so the actions you want to optimize toward must be set as primary [M]. Misconfiguring this can stop Smart Bidding from optimizing well [M]. A related column rule: the Conversions column counts only primary conversions in your bidding goals, while All Conversions counts primary and secondary ones [M]. View-through conversions are left out of the main Conversions column [M].
- **Conversion value, for value strategies.** Value measurement must be set up before it can be used for insights or Smart Bidding [M]. If you track conversion values, Google recommends Maximize conversion value [M]. If you have a specific return-on-investment goal, use Target ROAS rather than Maximize conversion value [M].
- **Enough data.** Some Smart Bidding strategies need a minimum amount of past conversion data, and the amount depends on the campaign type [M]. You can turn Smart Bidding on without prior data, but Google recommends meeting certain conversion baselines first [M]. A campaign needs at least 50 conversions for the system to build a foundational understanding of which impressions succeed [M].
- **Fresh data.** Smart Bidding works best when up-to-date conversion data is imported regularly [M]. Online conversion tracking usually works better than offline import, because it has no delay [M].
- **Legal and policy compliance.** The advertiser is responsible for using Smart Bidding in line with applicable law and Google's personalized advertising policies [M].

Common mistake: after a conversion goal change, expecting results the next day. See "Learning" below.

Sources: F30, F184, F235, F236, F74, F84, F108, F136, F109, F50, F83, F208, F183, F195, F94, F166, F250, F185, F186

#### Signals the system uses at auction time
A signal is a piece of information about the person or the moment of the auction. Smart Bidding uses signals such as device, location, time of day, remarketing lists, browser and language to tailor each bid [M]. It lets you set performance targets and optimize to your chosen attribution model [M]; data-driven attribution (DDA, which splits credit for a conversion across the ad interactions that led to it) is built into Smart Bidding in Google Ads [M].

More signals named in the help pages:

| Signal | What the help pages say | Limits |
|---|---|---|
| Search query | Algorithms learn at the search query level, not the keyword level [M]. Query-level conversion data from across the whole account helps when individual keywords have little data [M]. | Search |
| Audience segments | Used as signals to bid more efficiently for conversions and conversion value [M]. You do not need to split audience segments by duration with automated strategies [M]. | Needs the audience to serve with the ad group; a Google Analytics list will not serve if Google signals is off [M] |
| Loyalty member lists | Customer Match lists of loyalty members are used to apply bid multipliers to loyalty shoppers [M]. | Retail setups |
| Product attributes, seasonality trends | Price, condition, brand and category can be used, and bids can adjust for seasonal trends [M]. | Shopping campaigns only [M] |
| Price competitiveness | Bidding signal [M]. | Shopping and Hotels only [M] |
| Hotel attributes, user itineraries | Bidding signals [M]. | Hotels only [M] |
| Ad schedule | Smart Bidding still follows the days and times of your ad schedule [M]. | All |

Location bid modifiers have no effect on Smart Bidding campaigns [M]. Bid adjustments in general are covered in section 2.6.

Because the signals are learned across the account at query level, you do not need to split keywords by match type to help Smart Bidding [M]. Google suggests pairing Smart Bidding with broad match keywords and responsive search ads to find additional queries [M], and recommends combining AI Max for Search campaigns with Smart Bidding [M].

Sources: F196, F197, F78, F160, F33, F32, F153, F154, F73, F99, F189, F190, F191, F192, F149, F117, F187, F162, F158

Two further features are described by Google as built in. Search Journey Awareness is an enhancement to Smart Bidding that needs no opt-in; all Search campaigns using Smart Bidding are automatically journey-aware. It requires the account to send conversion signals from the full user journey [M]. Smart Bidding also automatically ignores secondary conversion signals it predicts will not help performance [M].

Sources: F126, F127, F128, F133, F134

#### How the strategies relate to goals
No single page the platform publishes lists all strategies in one table, so this table is assembled only from the strategy names and goals that appear on its pages.

| Goal | Strategy named by the help pages | Note |
|---|---|---|
| Get as many conversions as possible | Smart Bidding conversion-based strategies [M] | Performance Max supports only conversion-based and value-based Smart Bidding [M] |
| Get the most conversion value | Maximize conversion value [M] | Recommended when conversion values are tracked [M] |
| Hit a specific return on ad spend | Target ROAS [M] | Use it instead of Maximize conversion value for a specific ROI goal [M] |
| Bid for store visits or store sales | Smart Bidding with offline goals [M] | Search, Shopping, Performance Max, and for visits also Demand Gen; you pick visits or sales, not both [M] |
| Clicks without conversion tracking | Maximize clicks [M] | Not Smart Bidding |
| Pre-registration app campaigns | tCPpre [M] | App campaigns for pre-registration |
| Pay-per-lead goals | Automated bidding only; manual bidding is not supported [M] | |

Two statements on the platform's pages do not fit together. One says which strategies are available depends on the campaign type or ad group; another says all bidding strategies are compatible with all campaign types [M]. This module follows the first, which is the more specific one; the second is listed under "What is not known".

Shopping is a case people often get wrong: Shopping campaigns can use Smart Bidding, and standard Shopping is not limited to manual bidding [M]. Smart Bidding also works for other types such as Video action campaigns [M].

Sources: F27, F83, F208, F145, F148, F190, F194, F34, F35, F55, F237, F238, F236, F43, F112, F113

#### Store visits and store sales as goals
Store visits are people who go to a physical shop after an ad; store sales are purchases made in a shop. Both are offline goals.
- You can use store visits or store sales as an account or campaign goal, but not both at the same time [M].
- Smart Bidding for store sales is available for Search, Shopping and Performance Max campaigns with omnichannel or offline marketing objectives [M]. Only Search, Shopping and Performance Max using store goals can bid on offline goals alone [M].
- Setting store sales as the account-default goal lets Smart Bidding optimize all eligible campaigns toward it [M]. To set it at campaign level, choose Campaign-specific goal settings in the Conversion goals drop-down [M].
- Google recommends a 1-week (7-day) conversion window for omnichannel Smart Bidding and for click-attributed store visits [M].
- When store sales or visits are added at account level, update the ROAS or CPA targets of existing Smart Bidding campaigns [M]. Smart Bidding reacts at once when store visits are added or removed as a goal [M]. When adding offline goals to online campaigns that use return targets, change the targets gradually [M].
- To favor store visits over other conversions in Search and Shopping, use a value-based strategy and give store visits a higher relative value [M].
- Google reports an average 23% rise in omni ROAS at a similar cost for advertisers using omnichannel Smart Bidding with store conversions [M]. This is Google's own figure; the pages give no sample size.

Sources: F35, F34, F101, F37, F41, F36, F100, F244, F242, F40, F239, F222, F103, F241, F243

#### Conversion goals: which actions the strategy optimizes
A conversion goal is a group of conversion actions of the same type (for example Purchase). Account-level goals are filled in by default and can be removed [M].
- Using one consistent conversion goal across campaigns typically gives the best performance [M]. Google recommends account-default goals over campaign-specific goals, because campaigns then learn from one another [M]. Changes to account-level goals do not reach campaigns that do not strictly use them [M].
- A custom goal may combine any primary and secondary actions, and every action in it is used for both reporting and bidding, whatever its primary or secondary mark [M]. A campaign can use only one custom goal, though it can combine custom and standard goals [M]. If you remove all actions from a campaign-specific goal, the campaign falls back to the account-default goals [M].
- Optimize to the deepest conversion goal set as primary (for example purchase rather than page view), and keep conversion delays under 7 days where possible [M]. When you use a deep goal such as purchases, set shallow goals in the account as non-biddable to speed up learning [M].
- Keep goals updated rather than repeatedly removing them [M]. Do not replace or remove existing conversion signals when restructuring, so Smart Bidding keeps learning from them [M].
- A campaign optimizes only for the goal of the selected strategy, not for other metrics [M].
- Book Appointment goals are not applied to campaigns automatically unless set as an account default, so add the goal to each campaign's goals [M]. Healthcare campaigns may not use the Book Appointment goal [M].
- If you set a rule that turns non-zero conversion values into 0 USD, that is allowed but may hurt Smart Bidding [M].
- Excluding or unchecking a campaign in the recommendations tool leaves its budget and bid strategy untouched [M].

Where in the product: Goals menu, Summary page for goals and custom goals; on the Goals page use the three-dot icon beside a conversion action and choose Change to another goal [M]. Individual campaigns have a Conversion goals setting [M].

Sources: F51, F38, F221, F220, F218, F219, F217, F216, F131, F96, F53, F132, F95, F105, F107, F85, F90, F130, F224, F225

#### Learning: what happens after a change
When you create a campaign or change its bid strategy, the system needs data to calibrate. The platform describes this as follows.
- A temporary Learning status can show for up to 7 days after major structural changes such as a new campaign or bid strategy; ads keep running [M]. The Learning status never lasts more than 7 days [M].
- Smart Bidding has an initial ramp-up of about 2 weeks before little management is needed [M]. When first testing it, let the campaign run at least 2 weeks before judging [M]. The initial learning period depends on conversion volume: up to 4 weeks with fewer than 30 conversions, up to 3 weeks at 50, and up to 2 weeks at 100 or 500 (section 2.5, step 4) [M].
- Smart Bidding starts optimizing toward a new target within minutes of the change [M], but it needs about 1 to 2 conversion cycles to adapt to new goals or actions [M]. A conversion cycle is the usual time between a click and the conversion; the pages do not define it [I].
- Evaluate over 2 conversion cycles or 2 weeks, whichever is longer [M]. Wait until all conversions are reported before judging, because a conversion is reported at the time of the click, so late conversions are credited back to earlier days [M].
- Target ROAS: give a strategy at least 15 days before evaluating, and aim for at least 50 conversions per week at campaign level per strategy [M].
- Temporary performance declines are normal while the algorithm learns [M].
- Do not make changes in the initial learning period [M]. Changing settings makes Smart Bidding relearn some or all of what it learned, and large changes can reset it fully [M]. Avoid excessive changes for roughly the first month [M].
- For a Display campaign already on Smart Bidding, make significant changes all at once to shorten learning [M].
- After a promotion with large target or budget changes, allow 1 to 2 conversion cycles to settle [M].
- When switching goals across many campaigns, move them in batches, starting with medium-sized campaigns [M]. Doing it at account level is recommended as a simpler workflow [M].
- A sudden rise or drop in conversion tag fires for an action used by Smart Bidding can reduce serving and spending [M]. Narrowing where Smart Bidding may find conversions risks missing high-ROI opportunities [M].
- A shorter conversion window shows results faster but misses part of the conversion impact [M].

Worked example [I]: a lead form campaign has a 5-day delay between click and lead. The 2-conversion-cycle rule gives 10 days; the 2-week rule gives 14 days; the longer, 14 days, is the earliest you should judge. For Target ROAS the 15-day minimum would be later still, so you wait 15 days.

Sources: F917–F920, F123, F87, F169, F75, F11, F228, F23, F62, F65, F68, F81, F104, F124, F125, F199, F207, F59, F60, F14, F92, F93, F97, F12, F120, F69, F66, F44, F46, F13, F2292, F2293

#### Common practices the platform recommends
- Smart Bidding works best when the budget is not limited by spend [M]. Automated bidding does not require a maximum-bid limit, because the budget controls spend [M].
- Remove frequency caps on Smart Bidding Display campaigns, because they can block auctions likely to convert [M].
- Segment ad groups only when necessary, and judge performance at campaign or account level, not by ad group [M]. Do not pause an ad group above the goal CPA when the campaign as a whole meets its goal [M]. Do not set individual Target ROAS targets per ad group [M].
- To scale, raise the CPA goal or lower the ROAS goal so the system can bid higher in each auction [M]. Expanding targeting gives it more impressions to bid on [M]. These expansion practices apply when the campaign meets its goals and gets at least 5 conversions per day over 14 days [M].
- With Smart Bidding you can still adjust targets, budgets, measurement and short-term seasonality changes [M]. Seasonality adjustments are for major, short conversion-rate shifts: do not use them if the period is expected to last more than 7 days or if only the mix of users changes, because Smart Bidding already accounts for those [M].
- Test one bid strategy variable at a time using Google Ads experiments on a large, long-running campaign [M]. Experiments with the standard 50/50 split make the experiment eligible 50% of the time; allow at least 1 week for both arms to recalibrate under automated bidding [M]. If an experiment arm ramps up slowly, lower ROAS targets are needed to raise auction eligibility [M].
- Optimized targeting can reduce or stop serving on your own targeting signals if it finds better-performing traffic [M].
- Heavy-up tests (tests of more spend) on Smart Bidding campaigns must use campaign duplication; arms may share a portfolio strategy with each other but never with the control campaign [M].

Sources: F19, F167, F20, F21, F22, F15, F181, F16, F17, F234, F77, F164, F165, F233, F163, F215, F214, F79, F24, F118, F119

#### Bid strategy status and where to find reports
Bid strategy statuses appear under Tools, then Bid strategies [M]. A Limited status has 4 possible causes [M]. Remedies the pages list: if limited by inventory, add relevant keywords, Dynamic Search Ads, broad match keywords or other targeting; if bid limits hold it back, raise the maximum or lower the minimum bid limit; if budget constrained, raise the budgets. When many keywords are budget limited, Google Ads may be unable to raise bids enough to meet goals; if limited by the strategy type, consider moving to a fully automated strategy [M]. Statuses are not available for Hotel campaigns [M].

To see strategy results, add the Bid strategy type column to the Campaigns table, or open reports from Tools then Bid strategies [M]. The performance chart compares up to 2 metrics [M].

Sources: F171, F170, F172, F173, F174, F175, F176, F198, F200, F201, F202, F203, F204

### 2.2 Maximize conversions and conversion value

Two of the automated bid strategies are the simplest to describe: you give Google a budget and a definition of success, and the bidder tries to get as much of that success as the budget allows. One counts conversions, the other adds up their value. This section explains what each does, how the optional target changes it, when Google's help pages recommend it, and what typically goes wrong.

Terms used here. A **conversion** is an action you decided is worth counting, such as a purchase, a lead form or a phone call. **Conversion value** is the number you assign to a conversion (for example $80 for a purchase). The **daily budget** is the average amount you allow a campaign to spend per day. Both strategies below are forms of [**Smart Bidding**](14-glossary.md#smart-bidding), Google's name for bid strategies that use machine learning to set the [**bid**](14-glossary.md#bid) (the maximum you are willing to pay for a click or other billable event) separately for every auction.

#### What each strategy does

| | [**Maximize conversions**](14-glossary.md#maximize-conversions) | **Maximize conversion value** |
|---|---|---|
| Goal | As many conversions as possible within the budget [M] | As much total conversion value as possible within the budget [M] |
| Without a target | Aims to spend the whole budget to get the most conversions [M] | Aims to spend the budget to get the most conversion value [M] |
| Counts | Each conversion equally | Each conversion at its assigned value; the value differs by conversion type [M] |
| Optional target | A target CPA (cost per action: the average you are willing to pay per conversion) | A target ROAS (return on ad spend: conversion value divided by cost) |
| With the target set | Described on the help pages as AI-powered bidding with an optional target CPA [M] | Behaves like a Target ROAS strategy [M] |

**Names from June 2026.** From June 2026 Google Ads shows Target CPA and Target ROAS as standalone options, separate from Maximize conversions and Maximize conversion value [M]. The rows above that say "with the target set" describe the strategies now labelled Target CPA and Target ROAS: the old labels "Maximize conversions with a Target CPA" and "Maximize conversion value with a Target ROAS" and the new ones function in the same way, and both appear during the transition, since the API, Google Ads Editor and mobile app change later [M]. No change in naming or behavior is planned for Maximize conversions and Maximize conversion value used without a target [M].

Both strategies set the bid automatically every time the ad becomes eligible to appear, within the daily budget [M]. Maximize conversion value predicts the conversion value of each click using the budget or target ROAS, contextual signals available at the moment of the auction, and query-level performance [M].

Why this behavior follows: the bidder does not look for cheap clicks or many clicks. It estimates, for each auction, how likely the click is to produce a conversion (or how much value it is likely to produce) and bids more where that estimate is high [I]. A worked example of the difference [I]:

- Click type A: 2% chance of a $100 sale, so about $2.00 of expected value per click.
- Click type B: 5% chance of a $20 sale, so about $1.00 of expected value per click.
- Maximize conversions ranks B higher (5% against 2% chance of a conversion). Maximize conversion value ranks A higher ($2.00 against $1.00). If every conversion has the same value, the two strategies pull the same way; they diverge only when values differ.

The help pages recommend both strategies over Target CPA when they are available for the campaign type [M]. Google also states that both are limited by budget by design, because they aim to spend the whole daily budget [M].

Sources: F434, F435, F473, F474, F487, F344, F315, F450, F485, F433, F471, F2295, F2296, F2297

#### Optional target and what it does

Adding a target turns "as much as possible" into "as much as possible at this price". A target CPA caps the average cost per conversion you accept; a target ROAS sets a minimum return. To use Target ROAS in the interface, choose Maximize conversion value and enter the target ROAS percentage [M].

- A target set too low can make the bidder skip clicks that could have converted, which reduces total conversions [M].
- A target set too high can limit impressions and conversions [M].
- If most of your clicks convert within 7 days, targets are expected to adjust to changes in conversion rate within about 7 days [M]. Changing a target before 100% of conversions are reported prevents correct assessment of performance [M].
- Switching from Target CPA or Target ROAS to Maximize conversions does not increase scale at the same goal: the strategy cannot find more volume at the same price simply because the target was removed [M].
- Maximize conversions and Target CPA both do best with as much flexibility as possible (for example broad targeting rather than narrow) [M].

Google's guidance on moving up the ladder: Target ROAS needs enough history, so start with Maximize conversions or Target CPA and switch once you have enough conversions [M]. If hitting your target consistently matters to you, aim for at least 30 conversions per month per ad group [M]. Maximize conversions with a Target CPA, or the simpler Maximize conversions alone, is also the suggested starting point for a new campaign or app to collect initial data [M].

Sources: F292, F353, F293, F294, F285, F343, F287, F288, F359, F377

#### Requirements before you can use them

| Requirement | What the help pages say | Applies to |
|---|---|---|
| Conversion tracking | Required, and must be set up first [M]. Other help pages say it is not required for Maximize conversions, though encouraged [M]. The pages disagree; treat tracking as required for the strategy to optimize for something real. | Maximize conversions |
| Transaction-specific values | Must be set up before using Maximize conversion value [M] | Maximize conversion value |
| Conversion history for value bidding | At least 30 conversions in the previous 30 days [M] | Value bidding |
| Budget size | Enough to acquire about 10 conversions per day for best results [M] | Maximize conversion value |
| Campaign types | Search, Shopping and Demand Gen only [M]; for Demand Gen the option cannot be selected until the minimum conversions are met [M] | Maximize conversion value |
| Consistency of measurement | Measure every valuable conversion action and include it in the Conversions and Conversion value columns [M]; pass all conversion events, not a subset [M] | Both |

Conversion value details that affect this strategy:

- If a conversion tag has no dynamic value code, the default value you entered is used for every conversion [M]. That makes every conversion look equal, so Maximize conversion value then behaves much like Maximize conversions [I].
- Conversion tag currencies must be 3-letter ISO 4217 codes such as EUR [M]. If the code is missing or invalid the default value's currency is used [M], and if no currency is selected for the default value, any code in the tag is ignored [M]. Google Analytics conversions can use a different currency from your billing currency and Google Ads converts them [M]. A wrong currency silently distorts the values the bidder learns from [I].
- If your conversion actions have different business values, Google recommends reporting them at account level and using Target ROAS or Maximize conversion value with different values per action [M]. You can set a value per conversion goal to steer bids [M].
- For Search and Shopping campaigns optimizing toward value, a store visit conversion value is required [M].
- When consent is not given, Google cannot see whether the conversion followed an ad interaction, so some conversions cannot be attributed to clicks [M]. Consent mode conversion modeling needs a threshold of 700 ad clicks over 7 days per country and domain grouping [M], and another page words it as 100 clicks per day, for basic consent mode only [M]; modeled conversions appear in the Conversions column and flow into all downstream reports [M].

Sources: F469, F282, F289, F414, F482, F338, F339, F483, F486, F319, F384, F350, F348, F349, F346, F345, F493, F519, F516, F305, F303, F304, F2302, F2303

#### How these strategies spend the budget

Because they aim to use the whole budget, a campaign switching from a low-spending setup may see spend rise sharply. Google states that if you currently spend much less than your budget, Maximize conversions or Maximize conversion value could increase spend significantly [M].

- **Do not read Lost IS (budget).** The column that reports impression share lost to budget is described as incompatible with Maximize conversions; use the budget simulator instead [M]. The reason is that the strategy always plans to use the whole budget, so "lost to budget" is not a meaningful problem signal [I].
- **Budget floors.** Help pages advise a minimum daily budget of $100 USD for Maximize conversions and say the Maximize strategies need $100 or more per day [M]. For video campaigns using Maximize conversions the daily budget should be at least 10 times the expected video CPA [M]. Worked example [I]: expected video CPA $15, so a daily budget of at least $150. The same rule gives $200 for an expected $20 CPA.
- **Lowering a budget.** The settings panel warns when a Maximize conversions budget is lowered below 80% of its original amount [M], and a yellow warning icon means the setting may limit delivery, slow learning or reduce conversions [M].
- **When the budget limits a campaign that is missing its target.** The Display help page says to use Maximize conversions or raise the budget [M]. A practitioner approach is narrower: raise the budget for a campaign limited by budget only when its CPA or ROAS is already on target. Both are true under different conditions: the first describes how to get volume at any price, the second describes how to scale profitably.
- **Channel priority.** With Maximize conversions or Maximize conversion value, High priority channels receive budget before Low priority channels, subject to any custom budget allocation [M]. Setting channels to High or Low priority is available for Search, Shopping, Performance Max and Demand Gen (rolling out as of December 2026), and Low priority channels receive a best-effort daily allocation percentage; spend inside those limits stays automated [M].

Sources: F470, F484, F472, F368, F365, F502, F409, F412, F284, F351, F468

#### When Google recommends them

| Goal | Strategy named on the help pages |
|---|---|
| As many conversions as possible within a set budget | Maximize conversions [M] |
| As much conversion value as possible within a set budget | Maximize conversion value [M] |
| More sales or leads at a fixed budget or fixed return | Maximize conversions or Target CPA [M] |
| Lead volume | A conversion-based strategy such as Maximize conversions [M] |
| Lead value | Value-based strategy such as Maximize conversion value, with or without a target ROAS [M]. Maximize conversions and Target CPA remain supported; a blanket switch of all lead accounts is not an official rule |
| Conversion values not tracked and all conversions equal | Maximize conversions [M] |
| Spending the full campaign budget | Maximize conversions or Maximize conversion value [M] |
| Tight budget when volume matters most | Maximize conversions [M] |
| Seasonal or promotional campaign, most conversions | Start with Maximize conversions [M] |
| New campaign or app | Maximize conversions or Target CPA to gather data [M] |
| Optimized targeting (site traffic goal) | Maximize conversions with site visits as conversion type [M] |
| Optimized targeting (conversion goal) | Maximize conversions or Target CPA, because they use your conversion data [M] |
| Local Ads | Maximize conversions or Maximize conversion value [M] |
| Pay-per-lead campaigns | Maximize Conversions is the default [M]; stay on it, not Target CPA, with fewer than 15 leads per month [M] |
| Fewer clicks matter less than getting clicks within a budget | Maximize clicks instead [M]; it is not suited to goals involving a specific Ad Rank or cost per conversion [M] |

Maximize conversions or Maximize conversion value also suits advertisers who are comfortable giving the bidder full control during a transition and who plan no large budget changes within 4-6 weeks [M]. Google reports an average of 14% more Search conversion value when the core Search campaign uses Maximize conversion value or Target ROAS [M].

Pairing with keyword match types: broad match keywords work particularly well with Maximize conversions, Maximize conversion value, Target CPA and Target ROAS [M]. Google also recommends comprehensive negative keywords to exclude unwanted search terms [M], which matters more when the bidder is free to chase volume [I].

Sources: F455, F454, F460, F367, F354, F352, F376, F364, F373, F503, F377, F301, F302, F300, F440, F397, F398, F399, F452, F426, F360, F361, F467, F461, F286

#### Campaign-type notes

| Campaign type | What applies |
|---|---|
| App (installs) | Uncheck the target cost per install box and select All users in the Bidding card to use plain Maximize conversions [M]; after a few weeks an effective cost per install shows, based on budget and installs [M]. Maximize conversions for in-app actions and Maximize conversion value are in beta for a limited number of advertisers [M]. |
| Video action | Can use Target CPA, Maximize conversions, Maximize conversion value or Target ROAS [M] |
| Display | Selectable Smart Bidding options include Target CPA and Maximize conversions [M]; if results are not found in the first 14 days, consider a higher bid or switching to Maximize conversions [M]; wait a couple of weeks before many bid changes [M] |
| Demand Gen | Options are Maximize conversions, Target CPA, Maximize conversion value, Target ROAS and Maximize clicks [M] |
| Travel (Search) | Supports the full Search Smart Bidding suite; Maximize conversions or value can use an optional target CPA or target ROAS [M] |
| Call campaigns | Default is maximize clicks; with call conversion tracking they can use Maximize conversions or Target CPA [M] |
| Store visits | Search supports Maximize conversions and Maximize conversion value, among others [M] |
| New Customer Only | Can use Target ROAS, Maximize conversion value, Maximize conversions or Target CPA [M] |
| Customer retention (loyalty) | Compatible only with Maximize conversions (target CPA) and Maximize conversion value (target ROAS) [M] |

Sources: F269, F333, F334, F335, F270, F332, F271, F312, F314, F420, F374, F278, F495, F464, F465, F445, F337, F391

#### Changing strategy, learning and testing

Starting a new bid strategy such as Maximize conversions triggers a learning phase, a period in which the bidder gathers data and its results are less stable [M]. Practical rules from the help pages:

1. Wait before judging: new campaigns need at least 50 conversions or 2 weeks [M]; after a learning-phase reset in Demand Gen allow 5 to 7 days or 50 conversions [M]; for Search after significant changes allow 1-2 conversion cycles [M]; with Maximize conversions on video wait at least 3 to 7 days before making changes [M].
2. Avoid edits during learning until the campaign has at least 50 conversions or has run 14 days [M].
3. If you exclude data after a conversion problem, exclude at least 90% of the clicks affected, allowing for conversion delay [M].
4. To test a switch, run an experiment for at least 4 to 6 weeks [M], excluding the ramp-up of 2 weeks or 1-2 conversion cycles, whichever is longer [M]. A capped budget is allowed when testing Maximize conversion value [M]. Never compare different conversion actions in one experiment [M]; compare the value the trial arm drives against the base arm [M].
5. The primary metric in an impact report is Conversions for Maximize conversions, Target CPA or Target CPI campaigns and Conversion Value for Maximize conversion value or Target ROAS campaigns [M].
6. New Broad Match experiments require a Smart Bidding strategy and are unavailable for campaigns using a portfolio strategy or shared budget, targeting the Display Network, using legacy features or with active trials [M].
7. Cross-account (portfolio) versions of these strategies exist for Search campaigns [M].

Common mistakes, derived from the above [I]: judging a strategy before 1-2 conversion cycles pass; using Lost IS (budget) to decide on budget; switching to Maximize conversions expecting more volume at the same cost; applying one value to every conversion and expecting value bidding to differentiate them; and changing the target before all conversions are reported.

Sources: F383, F299, F369, F357, F507, F410, F291, F281, F387, F381, F355, F356, F358, F388, F389, F390, F375, F274

### 2.3 Target CPA

#### What Target CPA does
A [**conversion**](14-glossary.md#conversion) is an action you have told Google Ads to count (a purchase, a form submission, a qualifying call). The [**cost per action (CPA)**](14-glossary.md#cpa) is total cost divided by the number of conversions. [**Target CPA**](14-glossary.md#target-cpa) is an automated [**bid strategy**](14-glossary.md#bid-strategy) (a rule that sets the [**bid**](14-glossary.md#bid), the maximum you are willing to pay for a click, for every auction) that sets bids to win as many conversions as possible at or below the average cost per action you choose [M]. You enter one number, the target, and the system chooses a different bid for every auction. The strategy is chosen when your aim is the most customer actions for your budget, and when you want an average CPA held across one campaign or a set of campaigns [M]. If you have a specific return-on-investment goal, the help pages say to use Target CPA instead of plain Maximize conversions [M].

Why it behaves this way: a click is only worth paying for if it is likely to turn into a conversion. For each auction the system predicts how likely this click is to convert, using signals available at the moment of the auction (such as the query and the context of the search) and the past performance of that query, and it also takes the target you set into account [M]. It weights recent data more heavily and allows for the length of your conversion cycle (the time between a click and the conversion) [M]. The help pages describe the strategy as using your conversion tracking data to avoid clicks unlikely to be profitable [M]. The exact formula is not published. A plain way to see the logic, which is my own simplification and not Google's formula, is: bid is roughly target CPA multiplied by the predicted chance the click converts [I]. Example: with a target of $40 and a predicted 2% chance of conversion, the bid would be about $40 × 0.02 = $0.80 for that click; with a predicted 5% chance it would be about $2.00 [I]. Treat that product as a floor, not a typical bid: the bid formula in Google's research model is proportional to the predicted chance, with a multiplier equal to the target plus a positive term when only the target limits spending [E], so the bid is at least the product when only the target limits spending (when the budget also binds it can be below it), and the work in the [bid strategy maths page](maths/bid-strategies.md) shows the multiplier can be a multiple of the target [I]. Google does not say its products use that formula. This is why one target produces many different bids.

The target is an average, not a ceiling on each conversion. Two conversions costing $2.00 and $4.00 give an average CPA of $3.00 [M]. Individual conversions will therefore cost more or less than the target.

Where it appears: in the labels used until June 2026, in the campaign settings, under Bidding, you select "Automatically maximize conversions" and tick the box to set a target cost per action, then enter the amount [M]. In those labels Target CPA was an option layered on Maximize conversions; from June 2026 Google shows it as a standalone Target CPA option that functions in the same way [M]. You can also set individual Target CPA values at ad group level, although the bidding strategy itself is controlled at the portfolio level when you use a portfolio strategy [M]. To change an ad group value, select the number in the Target CPA column, enter the new value and save [M]. Target CPA bids can also be adjusted by device (mobile, desktop, tablet), and device-specific targets can be set [M]. Conversion tracking is a requirement [M].

Sources: F2295, F2297, F2300, F536, F572, F661, F679, F552, F553, F554, F636, F670, F683, F602, F668, F669, F672, F673, F652

#### Which conversions the target counts
Smart Bidding, including Target CPA, optimizes only toward the actions reported in the Conversions column [M]. Under Target CPA (and Maximize conversions and Enhanced CPC) on Search and Demand Gen, every counted conversion action is weighted equally, so any conversion values you report are not used for bidding [M]. The page still names Enhanced CPC, which has since ended for Search and Display campaigns (section 2.6) [M]. This has four consequences.
- If some conversions are worth much more than others and you do not report values, the help pages suggest Target CPA with ad groups segmented by the more valuable conversions [M].
- Early-funnel actions you only want to watch should be tracked in conversion goals that are not used for optimization, so they stay secondary; adding them there changes "All conversions" but not "Conversions" [M].
- Bidding toward several funnel stages inside one Target CPA strategy can be duplicative and perform poorly [M].
- Calls dialed by hand after a user sees an ad on a computer are not counted by Target CPA or Target ROAS, while mobile calls and website call conversions still are [M].

Changes to conversion settings apply going forward only, not to past data [M]. Target CPA can bid toward click-based conversions only, or toward click- and view-based conversions; the option to pay for viewable impressions works only with the click-and-view choice and is in beta [M]. A [**conversion window**](14-glossary.md#conversion-window) is the number of days after an ad interaction during which a conversion is recorded [M]. A conversion delay longer than 7 days makes it harder for the system to predict conversion rate and meet a CPA or ROAS target [M].

If you add store visits to the conversions used for bidding, spend can rise under Target CPA and Target ROAS [M]. The recommended CPA target shown by Google is cost divided by all biddable conversions plus store visits [M].

Sources: F688, F701, F546, F630, F631, F577, F663, F697, F537, F538, F700, F541, F699, F698, F1129

#### Setting the first target from your own numbers
1. Pick the conversion action that matters most. For lead generation the help pages say to pick the most valuable conversion goal and set Target CPA close to the maximum acceptable cost per lead [M].
2. Compute your actual CPA over a recent period that excludes the most recent days (see the delay point above). Example: $6,000 spent and 120 conversions in the period gives $6,000 / 120 = $50 per conversion [I].
3. Compute the CPA you can afford. Example: a lead is worth $45 to you at most, so the ceiling is $45 [I].
4. Choose a starting target that is realistic against history. For a campaign with no conversion history on Display, the help pages say to use the CPA of your other Display campaigns or your business goals, and to keep the goal realistic against their historical average [M]. A target well below what the account achieves can starve the campaign: if the target is set too low for the market, ads may not serve [M], and lowering a target can significantly reduce volume [M].
5. Move toward the ceiling in steps. In the example, go from $50 to about $45 (a 10% step) rather than straight to a much lower figure [I]; the step sizes the help pages give are in the next sub-section.
6. If the campaign has too little conversion data, the help pages say to remove the target or start with Maximize conversions and add a Target CPA later [M]. No platform page found gives a single minimum number of conversions before Target CPA may be used on Search. Google's guidance on measuring Smart Bidding says to judge performance over periods with at least 30 conversions (50 for Target ROAS) [M].
7. If you later change a landing page and performance drops, the help pages say to consider moving the target closer to the actual CPA and letting the campaign re-learn [M].

Common mistake: setting the target at the ideal figure rather than the achievable figure. The mechanism is the one above: a bid is scaled to the target, so a target far below the actual CPA forces low bids, few auctions are won, and volume falls [I].

Sources: F575, F545, F733, F622, F540, F576, F866, F578

#### Budget needed for a target
Because a conversion costs about the target on average, a daily budget must be large enough to pay for several conversions a day, or the system has too little feedback. Google gives different multiples for different campaign types:

| Scope | Minimum budget as a multiple of target CPA | Source of the figure |
|---|---|---|
| Smart Bidding in general; Target CPA or Target ROAS with a suggested daily budget | daily budget of at least 10 times the target CPA | help pages on Smart Bidding and on the budget panel [M] |
| Demand Gen | daily budget at least 10 times the tCPA | Demand Gen troubleshooting page [M] |
| App campaigns for engagement | 15 times the target CPA | App campaign bidding page [M] |
| A help page that also covers video action campaigns | at least 15 times the target CPA | same page as the optimization times below [M] |

Worked example: a target CPA of $15 requires a daily budget of at least $150 [M]; with a $40 target the 10 times rule gives $400 a day and the 15 times rule gives $600 a day [I]. One practitioner suggests 3 to 5 times the tCPA in general; see the evidence section.

The page that gives the 15 times figure also ties the multiple to how long the system needs to optimize:

| Budget as a multiple of target CPA | Optimization time |
|---|---|
| Above 15 times | 7 to 8 days |
| 10 to 15 times | 2 weeks |
| 5 to 10 times | 3 weeks |

Example with a $40 target: a $700 daily budget is 17.5 times the target (7 to 8 days), $500 is 12.5 times (2 weeks), $300 is 7.5 times (3 weeks) [I]. Applying an investment strategy changes only average daily budgets, never Target CPA or Target ROAS settings, and budget recommendations for these strategies align with the targets [M].

Sources: F613, F614, F586, F589, F590, F530, F531, F532, F533, F632, F609, F610

#### Changing the target and judging results
Significant campaign changes can disrupt performance because the algorithm must re-learn the new settings [M]. The bidder reacts immediately to a changed target, but needs about one to two conversion cycles to reach the new level [M]. Lowering Target CPA (or raising Target ROAS) can significantly reduce volume [M]. The help pages say to change targets by about 20% at a time and wait a week between changes [M]; for video-focused campaigns the guidance is 10% to 15% steps: raise the target slowly if the campaign under-spends while meeting target, lower it slowly if it spends evenly but overshoots, watching conversion volume as you do [M]. Gradual changes are recommended in general, and several changes within one conversion cycle should be avoided unless there is a clear business need [M]. Changes to budget, targets, creatives or location targeting do not remove historical data or trigger the "Learning" status, according to the page on bid strategy statuses; Demand Gen is different, where major budget cuts, higher ROAS targets or full creative refreshes reset learning and the page says to allow 5 to 7 days or 50 conversions [M].

Procedure for evaluating a target:
1. Leave a new campaign unchanged for at least 2 weeks of initial learning, and monitor a target CPA campaign for 7 to 14 days before changing anything [M].
2. Look at trends over 14 to 30 days and exclude the most recent period so data can mature [M]. Evaluate trends over a longer period rather than incomplete recent data [M].
3. Look at conversion-related metrics (conversions, cost per conversion), which indicate performance better than cost per click and impressions for these campaigns [M].
4. Use the Target CPA and Target ROAS simulators to estimate the effect of a different target before you change it [M]; review a Target CPA recommendation for campaigns or portfolios on this strategy [M].
5. To test a change safely, run it as an experiment, which can be set to apply automatically if results are favorable [M]. An experiment copies the tested change into the original campaign when applied, and later changes to the original are not copied into the experiment [M].
6. Review changes in Change History [M].

If actual CPA is above target and volume is healthy, the target is probably fine; if the campaign is spending well under budget while meeting target, the target is likely too tight. The help pages say that to reach the same goal you can also stay on Target CPA and raise the CPA goal [M]. If traffic drops and conversions are under-reported, consider adjusting targets to offset the missing conversions [M]. When the gap between average target CPA and actual CPA in the bid strategy report is not statistically significant, the report suggests a longer date range [M].

Common mistakes: changing the target every few days; judging on yesterday's CPA when conversions arrive with a delay; and changing several settings (budget, creative, target) at once so the cause of any change cannot be told apart [I].

Sources: F539, F859, F540, F695, F696, F584, F629, F705, F544, F694, F603, F587, F567, F548, F616, F601, F667, F666, F606, F542, F681, F674

#### Recent changes to target-based strategies
- **Limited-by-budget adjustments, from August 17, 2026.** The help page "Fix Limited by budget bid adjustments" says an update starting August 17, 2026 covers budget-limited campaigns using Target CPA, Target ROAS or Target CPC (the last for Demand Gen only) across Search, Shopping, Performance Max, Demand Gen and Travel, and that you should review especially those beating their targets [M]. Practitioner video claims about what the update does to CPA are listed under hypotheses.
- **Video action campaigns.** From April 2025 Google Ads no longer lets advertisers create new Video action campaigns; existing ones can be upgraded by copy-and-paste, and the original then shows a Removed status [M]. These campaigns had to start with Target CPA or Maximize conversions before moving to Target ROAS or Maximize conversion value [M].
- **Consent modeling.** After the modeling launch, advertisers who had switched to Maximize bidding because of consent changes were advised to switch back to Target CPA or Target ROAS [M].
- **Demand Gen.** Use Target CPA or Target ROAS when there is a desired return for the campaign [M]; limit bid changes to plus or minus 15% to avoid swings [M]; if there is no spend, raise tCPA or lower tROAS by 20% to 30% [M].
- **Seasonality adjustments.** Currently available for Search, Standard Shopping and Display with Target ROAS or Target CPA, and for Performance Max and App (beta) campaigns with any bid strategy (see section 2.8) [M].
- **Moving between strategies.** Moving from a Target CPA campaign with an upper-funnel goal to a lower-funnel goal uses a separate upper-to-lower funnel workflow [M]. Target CPA or Target ROAS suits advertisers who will make large budget changes within 4 to 6 weeks [M].

Sources: F729, F593, F594, F570, F571, F549, F585, F600, F588, F691, F580, F581

#### Special cases
- **Local and lead campaigns.** With a target cost per lead, Target CPA adjusts bids to win local auctions; a target set too low for the local market may stop ads serving [M]. For local campaigns the help pages say to switch to Target CPA only after creation, only if the campaign consistently gets more than 15 leads a month and cost per lead is higher than you want, and warn it may restrict delivery, reducing local reach and lead volume [M].
- **App campaigns.** For installs the strategy is called target cost per install (tCPI); for in-app actions it is tCPA; for pre-registration, tCPpre [M]. For app campaigns that target users likely to perform an in-app action, the main metric stays target cost per install, and the tCPI bid should be set 20% higher than the baseline [M]. After data is collected, set the tCPA 20% higher than the actual CPA observed for the targeted event [M]. Selecting more than one conversion action for tCPA is not recommended, because it creates a blended target across actions of different value [M]. For iOS, bids 1.5 times higher than Android are recommended [M]. For App campaigns for engagement, set the target high enough to drive more than 100 conversions [M]. For Maximize conversions on in-app actions, leave the optional target box unticked [M].
- **Broad match.** With conversion-based Smart Bidding (Target CPA or Target ROAS), broad match can help find more conversions within your budget [M].
- **Settings and reach.** Changes in ad or product review status can affect performance, so check for disapprovals before blaming the target [M].

Sources: F621, F622, F623, F624, F555, F556, F557, F559, F560, F562, F561, F563, F565, F566, F591, F569

### 2.4 Target ROAS

#### What Target ROAS does
[**Return on ad spend (ROAS)**](14-glossary.md#roas) is the conversion value you receive divided by the ad cost. [**Target ROAS**](14-glossary.md#target-roas) is a bid strategy that aims to get more conversion value (revenue or another number you assign) at the ROAS you set [M]. It sets maximum bids per interaction to maximize conversion value while aiming for a return equal to your target [M].

Why it behaves this way: where Target CPA predicts whether a click converts, Target ROAS predicts how much value the click will produce, so it optimizes against predicted conversion value rather than predicted conversion rate, and it is based on cost per click [M]. It adjusts bids per search using real-time signals such as device, browser, location and time of day, and whether the user is on one of your remarketing lists [M]. A rough way to see the logic, my own simplification, is: bid is roughly predicted conversion value divided by target ROAS (as a ratio) [I]. Example: a click predicted to bring $60 of value under a 400% target (ratio 4.0) supports a bid of about $60 / 4.0 = $15 [I]; a click predicted to bring $10 supports about $2.50 [I]. As for Target CPA, treat these as floors: the research model's bid is proportional to the predicted value with a multiplier at least equal to one divided by the target ratio when only the target limits spending [E]; when the budget also binds the bid can be below that, and Google does not say its products use it.

The target is an average: single conversions may return more or less than the target [M], and Target ROAS may reduce the number of clicks [M]. When you measure conversion values and want more profit at a fixed budget or fixed return, the strategies to use are Maximize conversion value and Target ROAS [M]. Target ROAS suits campaigns with a specific return goal where conversions have different values [M]. Google reports that advertisers moving from Target CPA to Target ROAS saw on average 14% more conversion value at a similar return on ad spend [M].

Maximize conversion value is the same family without a target: it sets bids to get the most conversion value within the daily budget and tries to spend the average daily budget fully [M]. It does not use a Target ROAS number, and the optional target box should be left unticked when you want it [M]. In the campaign setup, you select Target ROAS as the bid strategy and set the target; where Google has a recommended value, the box is pre-checked with a suggestion based on historical data, and you can change or untick it [M].

Sources: F2301, F732, F850, F773, F861, F862, F863, F769, F776, F749, F831, F757, F868, F755, F743, F790, F789, F902

#### The conversion value requirement
Target ROAS needs conversion values: the value reported with each conversion must be set up and tracked before you start [M]. Only conversions with a value above 0 count toward eligibility [M]. Pass values for every campaign that shares conversion tracking, even if only a few campaigns will test Target ROAS [M]. If conversions differ in worth, the value should reflect that: for store sales goals, dynamic values give the most accurate picture of offline revenue [M]. If online conversions carry revenue data, store visits can be given a value too, to estimate in-store revenue; if online conversions are not valued as revenue, set the store visit value relative to how much you value online conversions [M]. With a Target ROAS, include the store visit value in the target to avoid unwanted spend changes, and note that conversion value includes the value of all selected conversion goals, so ROAS targets may need updating when you add goals [M]. The Target ROAS recommendation appears when campaigns measure 2 or more unique conversion values [M]. Better measurement helps: Google says advertisers bidding to conversion value who implement Enhanced Conversions see an average 8% incremental ROAS on Search [M].

For leads that are not sold online, the value must come from your own data (for example, average closed-deal revenue per lead type); the platform's pages describe the requirement, not a method [I]. Practitioner video claims about this are under hypotheses.

How long to report values before activating Target ROAS: Google's own pages disagree. "About Smart Bidding using value-based bidding for Search and Shopping" says to upload values for 3 weeks or 1 to 2 conversion cycles, whichever is longer; "Tips on measuring Smart Bidding performance" says 4 weeks or 3 conversion cycles. The pages disagree; the longer period is the safer choice [M]. For Search campaigns that recently started or changed value reporting, wait 1 to 2 conversion cycles before adopting Target ROAS [M].

Sources: F770, F844, F775, F811, F876, F877, F879, F880, F827, F805, F834, F848

#### Eligibility thresholds by campaign type
Google gives different minimum conversion histories by type:

| Campaign type | Minimum history for Target ROAS |
|---|---|
| Search and Shopping | at least 15 conversions in the past 30 days, at the conversion tracking level |
| Display | at least 15 conversions with valid values in the past 30 days, counted across all campaigns combined (switching typically needs 15 in 30 days, sooner for some advertisers with relevant history) |
| App campaigns | at least 10 conversions every day, or 300 in 30 days |
| Demand Gen | at least 50 conversions in the past 35 days including 10 in the past 7 days; alternatively 100 conversions in the past 35 days across all Demand Gen campaigns in the account |
| Video action campaigns | at least 30 conversions in the past 30 days (conversions from an old campaign older than 30 days do not count) |
| Hotel campaigns | at least 50 conversions per week at campaign level |
| Travel campaigns | at least 50 conversions in the past 7 days at campaign level |

All figures [M]. One page says moving to Target ROAS is best "once you have a stable volume, typically 30 or more conversions in 30 days" [M]. Campaigns that meet the requirement are allowlisted automatically [M]. Performance generally improves when an account runs fewer, larger campaigns that gather more conversions [M]. For store-visit test campaigns, the help pages ask for more than 100 store visits or store sales in the past 30 days when using a target ROAS, and more than 30 without one [M]. Target ROAS can be a standard strategy for one campaign or a portfolio strategy across several; portfolio Target ROAS is not available for Performance Max, Hotel or Travel campaigns [M].

Note that 15 (Search and Shopping, Display) is the minimum to be eligible, while Google's measurement guidance says to judge performance over periods with 50 conversions for Target ROAS, so eligibility and reliable evaluation are different bars [M]. A practitioner's 50-conversions-a-month rule is in the evidence section.

Sources: F780, F839, F840, F734, F841, F842, F843, F845, F748, F846, F847, F794, F860, F849, F740, F837, F838, F866

#### Setting the first target from a revenue figure
1. Take a recent period of at least 4 weeks or 3 conversion cycles, whichever is longer, with values reported, and drop the most recent days [M]. The recommended Target ROAS shown in the interface is calculated from actual ROAS over the last few weeks excluding the most recent days [M].
2. Compute historical ROAS: conversion value divided by cost. In the interface, turn on the conv. value/cost column and read it [M]. To get the target percentage, multiply by 100 [M]. Examples: $5 of value for $1 of spend is 500% [M].
3. Compute your own break-even. Worked example: spend $10,000, revenue $40,000, so ROAS is 4.0, or 400% [I]. If your margin before ad spend were 40%, the break-even return is 1 / 0.40 = 2.5, or 250% [I]; this arithmetic is explained in the evidence section.
4. Set the first target at or below historical ROAS, never above it [M]. Google's example sets 400% for a campaign achieving 500%, and the stated rule is about 20% below historical [M]. For the $40,000 / $10,000 example: 400% × 0.8 = 320% [I]. As a general rule, start close to current ROAS [M]. A low target can also encourage a new Performance Max or Shopping campaign to scale [M].
5. When a comparable campaign exists, use its achieved ROAS as the starting point [M]. When switching from Target CPA to Target ROAS in a test, set the target at or below the ROAS the CPA campaign achieved in the past 4 weeks [M]. Moving from Target CPA to Target ROAS does not require changing the conversion goal or primary conversion action, and one source says to keep using Target CPA for 1 to 2 conversion cycles while Smart Bidding learns the reported values [M].
6. Avoid bid or creative changes for the first 14 days after switching to value bidding [M].

Converting between the two: if a tCPA of $6 and an actual CPA of $3 are consistent, Google's page applies a similar 50% modifier to the prospective ROAS evaluation [M]. In plain terms, if your CPA target has been consistently looser than your actual CPA, tighten the equivalent ROAS in the same proportion [I].

Budget: for value-based bidding the page gives a daily budget greater than 20 times the expected average conversion value divided by tROAS [M]. Reading tROAS as a ratio, with an average conversion value of $100 and a 400% target, that is 20 × ($100 / 4.0) = $500 a day [I]. The 10 times rule for the budget panel also applies to a "target baseline" for these strategies [M]. A Target ROAS test campaign should not be budget constrained [M].

Sources: F766, F853, F836, F796, F854, F767, F835, F882, F751, F752, F754, F787, F788, F745, F795, F761, F582, F583, F750, F604, F605, F785, F632, F760

#### Changing the target and reading results
- **Direction.** To increase spend or volume, lower the ROAS target (or raise the CPA target) [M]; for example, lower from 300% to 200% to increase total conversion value [M]. A target set too high may limit traffic and total conversion value [M].
- **Size and timing.** Change by about 20% at a time and wait a week, as for Target CPA [M]. Avoid multiple target changes within one conversion cycle unless there is a true business need [M]. After a change, expect 1 to 2 conversion cycles to reach the new target; actual ROAS is expected to land within about 15% of the new effective target over that time [M]. A 10% lower ROAS lowers all ad group level targets by 10% [M]. Review data weekly rather than daily, especially with little traffic [M].
- **When to judge.** Wait until the campaign has at least 50 conversions before judging ROAS performance for Smart Bidding Exploration; for App campaigns Google recommends 1 to 2 conversion cycles or 14 days before evaluating, and at least 100 conversions before changing bids [M]. Measure Smart Bidding performance over periods with at least 30 conversions (50 for Target ROAS) [M]. Evaluate over 14 to 30 days and exclude the most recent period; exclude the most recent conversion delay period from the evaluation time frame [M].
- **Uniform effect.** A manual change to the target lowers or raises the target at campaign or ad group level and acts as uniform bidding that raises bids across all eligible traffic rather than being selective; lowering the target raises bids evenly across matched queries, which often does not add traffic diversity [M].
- **Testing.** Instead of saving a change, choose Save as experiment to compare against the original [M]. For Shopping tests, set up as a one-click experiment because step-by-step setup is not supported [M]. Allow 14 days to ramp up; the trial should show higher conversion value than the base at your desired ROAS or better [M].
- **Do not cap bids.** Setting a maximum bid limit with Target ROAS is not recommended, because it restricts AI bid optimization [M]. The limit is the highest CPC bid Google Ads may set [M].
- **Events and promotions.** Make ROAS target adjustments a few days before a key promotion day [M]. Promotion Mode requires a campaign using Target ROAS, lets you set a tolerance from 5% to 90%, and when the promotion ends targets and budgets return to their earlier settings [M].
- **Reporting.** The Average target ROAS column is supported only for Performance Max, Search and Shopping campaigns [M]. For ROAS, cost per conversion and conversion value / cost indicate performance better than clicks and impressions [M].

Sources: F736, F782, F858, F540, F783, F859, F800, F802, F768, F801, F866, F603, F579, F821, F822, F799, F864, F759, F762, F763, F855, F856, F786, F817, F818, F816, F857, F747

#### Special cases
- **Hotel and Travel.** Target ROAS uses Google AI in every Hotel Ads campaign; only booking values are compatible, and the conversion category must be Purchase for Smart Bidding [M]. Travel campaigns currently support only Maximize Conversion Value, which requires a Target ROAS percentage [M].
- **App campaigns.** App campaigns using Target ROAS need a conversion source of Firebase or Google Play Codeless, and Firebase events such as first_open or in_app_purchase must be firing correctly before you start [M]. Bid guidance for installs with tROAS is available only for Android apps [M].
- **Performance Max and store visits.** For advertisers with store visits, Target ROAS is the recommended strategy in Performance Max [M].
- **Measurement.** Target ROAS needs historical data to predict auction success [M]. Do not opt out of first-party cookies: it makes conversion measurement less accurate [M].

Common mistakes: starting above historical ROAS; reporting values for only a few weeks then changing them; counting an add-to-cart and a purchase with equal value; not allowing for conversion delay; changing the target several times in one cycle; and setting bid caps [I].

Sources: F764, F771, F772, F756, F792, F791, F746, F829, F793, F867

### 2.5 Choosing between strategies

Sections 2.2 to 2.4 described each Smart Bidding strategy on its own. This section turns them into a sequence of decisions: which conversion to bid on, which strategy fits what you know, what first target to set, how long to wait, and how to switch without wrecking what the system has learned. The platform publishes no single flowchart; the framework below is assembled from its separate help pages, and each step names the condition under which it holds. "As of December 2026" applies to all thresholds below.

#### Step 1: choose the conversion goal you will bid on

Automated bidding can only optimize toward a signal it can count. The help pages give these rules for choosing that signal:

1. Pick the conversion goal closest to a sale or a closed deal that still has at least 15 conversions in the last 30 days. [M] A goal near the sale reflects real business value; a goal that rarely fires gives the system too little to learn from. For lead businesses, the pages say to choose one lead-to-sale stage as the bid goal, with a short conversion delay (the gap between the click and the moment the conversion is recorded) and at least 15 monthly conversions. [M]
2. Bid toward a single stage of the sales funnel, not several at once. [M] Google also advises creating campaigns with single objectives and using accurate conversion data. [M]
3. The Website visits action is for reporting only and cannot be bid on. [M] To get more calls, directions or store visits, the bidding strategy must focus on conversions or conversion value. [M]
4. Check the setting called Include in Conversions. It decides whether a conversion action is counted in the Conversions and Conversion value columns that bid strategies use. [M] If it is set to No, change it to Yes so bid strategies can use the data; a removed conversion action shows a red X in Summary under the Goals menu and must be enabled with Edit and Enable. [M]
5. For video campaigns, the pages suggest optimizing for lightweight conversion events such as Add to cart or Site visit, and choosing a suitable conversion counting option. [M] For web campaigns you can choose in-app conversion actions to optimize for. [M]
6. Compare conversion counts from any third-party tool with Google Ads reporting and note the differences before setting a Target CPA or Target ROAS. [M] Otherwise the target is calibrated against numbers the system does not see.

Common mistake: changing the conversion goal on a live campaign. The pages say this causes the biggest reset of learning, so they suggest starting a new campaign with the new goal. [M] Set the campaign budget to the amount you intend to spend before switching conversion goals. [M]

Sources: F943, F944, F959, F1006, F999, F1000, F1013, F1009, F1008, F1030, F960, F921, F975, F1222

#### Step 2: pick the strategy by what you know

| Situation | What the help pages say | Condition or limit |
|---|---|---|
| You do not yet know your baseline CPA or ROAS | Start with a Maximize strategy (Maximize conversions or Maximize conversion value). [M] | After switching to Maximize conversions you may get more conversions, but at a higher and less efficient CPA. [M] |
| Automated bidding lacks enough historical data | Switch to Maximize clicks or Manual CPC first, to build conversion data. [M] | Manual CPC is explained in 2.6. |
| You know your baseline and want a cost per conversion limit | Target CPA (2.3). | Needs a target built from history (Step 3). |
| Conversions have different values and you know your baseline return | Target ROAS (2.4). | Keep using Target CPA for 1 to 2 conversion cycles first so the system can learn conversion value data. [M] |
| Display campaigns, or campaigns using Store visits or Store sales | Average CPA and ROAS targets are not currently supported. [M] | See 2.12 for Display. |
| Video Action Campaigns | Target ROAS is offered only with enough historical conversion volume. [M] | |
| Video campaigns | Manual CPC, Enhanced CPC and Maximize clicks are not available. [M] | |
| Hotel campaigns | Only Manual CPC, CPC% and Target ROAS are supported. [M] | |
| Local actions in Shopping | Can be bid on with Target ROAS, Maximize clicks or Manual CPC. [M] | |

Practitioner and creator views on this choice are in the evidence and hypotheses blocks at the end of this part.

Sources: F990, F915, F1140, F951, F1015, F962, F1088, F1141, F1153

#### Step 3: set the first target from your own numbers

A target is a promise you ask the system to keep, so it should come from what your account has actually achieved.

- Use at least 30 days of historical data, taken before the conversion delay, when calculating targets. [M] "Before the conversion delay" means leaving out the most recent days whose conversions have not all arrived yet.
- Start with a relaxed target, such as a slightly lower ROAS or higher CPA than usual, so the system can find customers more freely. [M] The pages do not give a percentage.
- When switching to Target ROAS, base the starting target on the prior 4 weeks of historical ROAS, excluding conversion delay. [M] The migration from Target CPA to Target ROAS needs at least 3 to 4 weeks of historical conversion value data. [M]
- When using omnichannel bidding with store visits or store sales, historical data must cover at least a 30-day period before the conversion delay. [M]

Worked example, CPA. A lead campaign spent $6,000 over the 30 days that ended before the conversion delay window, and recorded 120 conversions. Average CPA = $6,000 / 120 = $50 [I]. A relaxed first Target CPA is somewhat above this, for instance $55 [I]; the $55 is an illustration of the platform's "slightly higher CPA" wording, not a published figure.

Worked example, ROAS. The same kind of 30-day window shows $12,000 of cost and $48,000 of conversion value. ROAS = $48,000 / $12,000 = 4.0, shown as 400% [I]. A relaxed first Target ROAS is somewhat lower, for instance 360% [I] (again an illustration).

Common mistakes: using all-time averages instead of a recent window; including days with unfinished conversions, which makes CPA look better and ROAS look worse than they will end up [I]; and starting with an ambitious target, because a Target ROAS set too high may limit the traffic your ads get. [M]

Sources: F1031, F989, F952, F967, F983, F950

#### Step 4: know what to expect from your conversion volume

The platform publishes how results behave at different conversion volumes:

| Conversions in ad group or time period | How far CPA or ROAS may fluctuate | Reaction time to changes | Initial learning period |
|---|---|---|---|
| Fewer than 30 | Medium to high (up to 100%) | Slow, up to 2 weeks | Up to 4 weeks |
| 50 | Medium (up to 50%) | Medium | Up to 3 weeks |
| 100 | Low (up to 20%) | Fast | Up to 2 weeks |
| 500 | Very low (less than 20%) | Very fast, as few as 6 hours | Up to 2 weeks |

[M] The table counts conversions "in ad group or time period", so it is not tied to a month or a week, and it does not apply to all-time or multi-month periods. [M] The page does not say what "fluctuation" measures or how the percentages were found. [M] The related statement is that Smart Bidding performs closer to your Target CPA or ROAS when you evaluate periods with more conversions. [M] Campaigns with lower daily conversion volume also show more day-to-day variation purely by chance. [M] Frequent bid changes are only suggested for ad groups with more than 100 conversions per day. [M]

Reading the table with an example [I]: a campaign with 40 conversions in a month falls between the "fewer than 30" and "50" rows, and the table has no row for it, so it gives no figure for 40. As a reference only, the count alone, with nothing else changing, is uncertain by about ±31% at 40 conversions, so on a $2,000 spend, the true cost per conversion that is consistent with 40 conversions is about $37 to about $70 against a $50 target, without anything being broken ([G-04 maths page](maths/learning-data-volume.md), Example 6b, computed by script and not Google's method [I]). That is why a single bad day is not evidence of a bad strategy.

Sources: F917–F920, F914, F913, F976, F912, F2292, F2293

#### Step 5: change targets and judge results

- Google says you can change CPA and ROAS targets as often and by as much as you like. [M] Yet it also says a major change in targets can have a similarly sized impact on spend or volume. [M] The two statements are consistent: changes are allowed, but the size of the change passes through to the result. One AI-assistant answer adds that targets apply immediately, so gradual changes avoid sudden auction swings [A] (see hypotheses below). The platform's pages that give direct guidance on volume say to lower the target ROAS gradually to increase conversion volume. [M]
- To see the effect of a target before you set it, use Bid Simulator to see how different ROAS targets affect performance. [M] The Recommendations page also uses simulation data to flag CPA target changes that could bring more conversions. [M]
- Allow 1 to 2 weeks, or up to 6 weeks for complex setups or low conversion volume, to exit the learning phase before major changes. [M] Another page says to run a campaign for at least 3 weeks before judging its data. [M] The Demand Gen best-practices page says the campaign status shows Learning until the algorithm has gathered enough data [M], while the bid strategy status page says the Learning status never lasts more than 7 days [M]; the pages differ, and the 7-day cap is the more specific.
- To compare actual ROAS with the target in the Bid Strategy Report, wait 1 to 2 full conversion cycles and use a time frame of at least 2 full conversion cycles. [M] A conversion cycle is the typical time between an ad interaction and the conversion [I].
- Wait at least 5 days before backfilling conversion data that arrives late. [M] Send conversion data to Google as soon as it is available. [M]
- After starting or changing conversion value reporting on Search or Shopping, wait 1 to 2 conversion cycles before adopting it for bidding. [M]
- Average CPA or ROAS for individual segments inside a campaign can be misleading, so judge at the level at which the strategy optimizes. [M]

Sources: F169, F934, F923, F1035, F949, F1010, F1011, F1033, F961, F922, F942, F936, F957, F1224, F1293, F1185, F911, F991, F1020, F939

#### Step 6: switch strategies in a controlled way

1. Move campaigns to the new strategy in batches, starting with medium-sized campaigns that have reasonable spend and conversion volume. [M]
2. If you want to test rather than switch, a value-based bidding experiment needs the campaign to have at least 50 conversions in the last 30 days, and experiment sync should be turned on before it starts so changes apply to both arms. [M] You can choose to require statistical significance before the treatment arm is declared the winner. [M]
3. Do not duplicate a campaign as a shortcut. Duplicating starts a learning period because the copy has no historical data, while the original keeps its data. [M]
4. Expect disruption after major edits; see 2.7 for the budget-specific rules and the disagreement between pages about what resets learning.

Sources: F953, F947, F948, F1007, F986

### 2.6 Manual CPC, Enhanced CPC and bid adjustments

#### Manual CPC

**[Manual CPC](14-glossary.md#manual-cpc)** (manual cost per click bidding) means you, not the system, set the highest amount you are willing to pay for a click. That amount is the maximum CPC bid. [I] Other strategies set the bid for you per auction; with manual CPC the bid stays what you typed until you change it. [I]

Where it appears and how it is set:
- Manual CPC fits campaigns that target the Search Network, the Display Network, or both. [M] It can be chosen as the Display bidding strategy instead of Smart Bidding. [M] It is not available in video campaigns. [M]
- For Manual CPC and CPC% strategies, specific bid amounts are set at the ad group level, not at the campaign level. [M]
- In manual CPC, the ad group default bid applies to every keyword in a new campaign's ad group. [M] The help page's tip is that many advertisers start with a maximum CPC of US$1 when unsure. [M]
- The minimum bid limit is not the absolute lowest bid, because smart pricing can push maximum CPC bids below it. [M]
- Hotel campaigns support only Manual CPC, CPC% and Target ROAS. [M]
- Manual vCPM (viewable cost per thousand impressions) is probably not suitable when the goal is direct response such as purchases or form fills. [M]

Why choose it: the pages say that if automated bidding lacks enough historical data you can switch to Maximize clicks or Manual CPC to build conversion data first. [M] They also say that if conversion tracking cannot be set up, CPC bidding can still be optimized using bid adjustments. [M]

Common mistakes: bid adjustments stacked on Smart Bidding (below), and ad group bid overrides on a Smart Bidding campaign, which can reduce the usefulness of learnings shared between ad groups and can hinder performance. [M]

Sources: F1097, F1098, F1100, F1131, F1088, F1162, F1144, F1141, F1101, F1140, F1169, F1247

#### Enhanced CPC (retired)

**[Enhanced CPC](14-glossary.md#enhanced-cpc)** (ECPC) was an optional feature used with Manual CPC, not a standalone strategy. [M] It adjusted each click bid according to the likelihood of a conversion [M] and, when optimizing for conversions, could increase conversions while keeping or lowering cost per conversion. [M] Your maximum CPC stayed under your control. [M] The pages recommended it when there were few conversions, and Target CPA or Target ROAS otherwise. [M]

Status as of December 2026: Enhanced CPC is no longer available for Search and Display campaigns, effective the week of March 31, 2025. Campaigns not migrated before then now effectively use Manual CPC. [M] The help page for hotel campaigns still describes Enhanced CPC for hotel campaigns that use a Manual CPC or CPC% strategy [M], and says that starting Q4 2026 Hotel campaigns will migrate to new Search campaigns for Travel [M]; the pages read do not say when any one account migrates. Older help pages that still describe ECPC, including the recommendation above, describe the previous state. In Search campaigns for travel, Enhanced CPC and CPC% are not available at all. [M]

Sources: F1099, F1092, F1093, F1094, F1170, F1102, F1129, F2299, F2298, F1130, F1161

#### What a bid adjustment is

A **[bid adjustment](14-glossary.md#bid-adjustment)** is a percentage by which you raise or lower your bid when a specific condition is true, such as a device, a place, an hour or an audience. [I] The platform's page defines the rules as follows. Bid adjustments can be set only when using Enhanced CPC, Manual CPC or Viewable CPM bidding. [M] With Enhanced CPC ended for Search and Display campaigns, that leaves Manual CPC and viewable CPM there [I]; the hotel campaigns page still describes Enhanced CPC, and the same page announces the move of Hotel campaigns to Search campaigns for Travel from Q4 2026, where it is not available [M].

Adjustment types, ranges and levels as of December 2026:

| Type | Range | Level and notes |
|---|---|---|
| Device | -100% to +900% | Campaign or ad group. -100% stops ads on that device. If set at both levels, the ad group adjustment is used. A campaign-level -100% makes the ad group adjustment for that device unused. |
| Location | -90% to +900% | Campaign level. Cannot be set to -100%. If a country and a city both have adjustments, only the most specific (the city) applies to users in that city. |
| Ad schedule | not stated in the pages used | A custom ad schedule must be set up before schedule adjustments can be used. |
| Targeting method (topics, placements) | -90% to +900% | Campaign or ad group. |
| Remarketing list (Search ads) | -90% to +900% | Campaign or ad group. |
| Interaction (call) | -90% to +900% | Only in campaigns in the new Google Ads experience. |
| Demographic | -90% to +900% | Campaigns and ad groups in the new Google Ads experience. |
| Top content | Retired | No longer available. |

[M] Smart and App campaigns do not let you set manual bid adjustments, because Google AI adjusts bids for them. [M]

Where to see them: bid adjustments are viewed from the page menu on the left of the account, and a Bid adjustments column appears in the table of each relevant report page. [M] A bulk upload can edit the audience bid adjustment but not other audience attributes such as name or targeting setting. [M] A radius location is entered as distance, unit (mi or km), location, then an optional bid adjustment. [M]

Sources: F2299, F2298, F1096, F1103, F1104, F1105, F1106, F1107, F1119, F1125, F1108, F1109, F1110, F1111, F1112, F1113, F1114, F1127, F1128, F1057, F1058, F1059, F1129, F2284

#### How adjustments combine

Multiple adjustments are typically multiplied together, except device and location adjustments, which behave differently. [M] Combined adjustments cannot raise a bid by more than 900%, and the lowest possible combined adjustment is -90%. [M]

Worked example from the help pages: a $1.00 bid, +20% for California searchers and -50% for Saturday. The multipliers are 1.20 and 0.50, so $1.00 x 1.20 x 0.50 = $0.60 for a Saturday search from California. [M]

Second example [I]: a $2.00 bid with +25% for a remarketing list and -40% for a late-evening schedule gives $2.00 x 1.25 x 0.60 = $1.50. At the ceilings, a +900% combined adjustment means 10 times the base bid ($2.00 becomes $20.00), and the -90% floor means 0.1 times ($2.00 becomes $0.20) [I].

How the device and location rules "behave differently" is not spelled out in the pages used here; see "What is not known".

Common mistakes [I]: adding percentages instead of multiplying them (+20% and -50% is not -30%); and forgetting that a campaign-level device -100% silently disables any ad group device setting.

Sources: F1122, F1123, F1124, F1126, F1105, F1106

#### Bid adjustments with Smart Bidding

Manual bid adjustments are not supported on Smart Bidding strategies. [M] Google advises avoiding them with Smart Bidding, which sets bids to optimize for your conversion goals. [M] The reason given is that Smart Bidding considers signal combinations with a statistically significant effect on conversion rate that single bid adjustments may miss. [M] Smart Bidding also sets time-of-day bids itself, so manual time-of-day adjustments are not used. [M]

| Strategy | What happens to existing adjustments |
|---|---|
| Maximize conversions | Not used; device -100% can still be set; no need to remove them when switching. [M] |
| Maximize conversion value | Ignored, except device -100%; no need to remove them when switching because the system bypasses them. [M] |
| Target ROAS | Not used, except device -100%. [M] |
| Target CPA | A device adjustment changes the CPA target instead of the bid. [M] |
| Location adjustments | Not used by the listed Smart Bidding strategies. [M] |

When -100% is not possible for an adjustment type, Smart Bidding still considers its targeting and exclusions. [M] With a conversion-based automated strategy and overlapping segments, adjustments prioritize the attributed audience segment instead of adjusting bids. [M]

If you use adjustments on a Smart Bidding campaign anyway, a separate best-practice page says to keep them within plus or minus 15% across the campaign duration. [M] A related experiment guide says budget changes over 20% trigger a new learning period and bid modifiers under 20% do not cause a severe reset. [M]

Sources: F1117, F1048, F1061, F1121, F1147, F1148, F1149, F1150, F1151, F1142, F1143, F1118, F1119, F1120, F1134, F1073, F1261

#### Call bid adjustments

Call bid adjustments prioritize calls without bidding higher for clicks to your website. [M] Raise them to show call assets more often in campaigns that drive high-value call conversions. [M] In the help page's example, a +300% call bid adjustment raised call interaction coverage from 40% to 80%. [M] The +300% figure is a multiplier of 4 on the call bid [I]; the page does not state the base bid. Call adjustments exist only where manual bidding applies, per the rule above [I].

Sources: F1138, F1139, F1137, F1096

#### Special cases: travel and hotel campaigns

| Topic | Rule |
|---|---|
| Search campaigns for travel, bidding | Manual CPC uses entity-level bids with no per-night multiplication. [M] Search campaigns for travel support manual CPC at entity level and the full Search Smart Bidding suite. [M] CPC% and Enhanced CPC are not available; Commission (per conversion) and Max CPC percent are also not available. [M] |
| Length of stay | CPC is no longer multiplied by length of stay; use Length of booking bid adjustments. [M] |
| Adjustment range | -100% up to a +900% cap. [M] |
| Manual bid limit | At most 20,000 manual bids per ad group, counting item, keyword and adjustment bids. [M] |
| Hotel campaigns | Ad groups can set bid adjustments based on traveler itinerary. [M] With Target ROAS on hotel ads, all adjustments are ignored except a -100% device adjustment. [M] |
| Hotel strategy support | One page says bid adjustments can be combined with every hotel bid strategy [M]; another says they are supported only for commission, Target ROAS, ECPC and CPC strategies [M]. The pages disagree. |
| Local Services Ads | Legacy manual bidding and vertical-level bid adjustments from the old portal are not supported. [M] |

Sources: F1045, F1158, F1157, F1161, F1159, F1166, F1046, F1165, F1160, F1164, F1167, F1172, F1079

### 2.7 Portfolio strategies and shared budgets

#### Portfolio bid strategies

A **[portfolio bid strategy](14-glossary.md#portfolio-bid-strategy)** is one automated bid strategy, with one set of targets, that is applied to several campaigns at once so the system optimizes them together. [I] Contrast this with a standard strategy, which belongs to a single campaign. Target CPA is available either as a standard strategy in one campaign or as a portfolio strategy across multiple campaigns. [M] Maximize conversions can likewise be set at campaign level or as a portfolio strategy. [M]

Why share one: the platform reports that Search advertisers using shared budgets and portfolio bid strategies see about 13% more conversions on average (Google internal data, global, January 2024 to March 2025). [M] This is a Google average, not a promise for any one account.

Where it lives and how it behaves:
- Bid strategies are managed under Tools, Budgets and bidding, then Bid strategies. [M] A new portfolio strategy is saved in the Shared library, where you manage it and track performance. [M] The Status column in Bid strategies shows a portfolio strategy's status. [M]
- Campaigns can be added when the strategy is created or afterwards. [M]
- A new target CPA applies to all campaigns and ad groups using the strategy. [M] So a target change on one campaign cannot be made alone; move the campaign out first [I].
- The type of an existing portfolio strategy cannot be changed; you need a different or new one. [M]
- Bid limits are available only for Search and Shopping portfolio strategies, and when set they apply in Search Network auctions only. [M] Using a portfolio strategy with a maximum CPC bid limit is recommended as a safety net when moving to automated strategies such as Maximize conversions. [M] A separate best-practice page says not to apply CPC bid limits to the bidding strategy for Promotion Mode, because they restrict opportunistic bidding on new traffic. [M]
- Changes to one campaign in a portfolio can have a small performance impact on the other campaigns. [M]
- Portfolio strategies cannot be created or edited with the bulk upload spreadsheet, but when one is assigned by bulk upload its settings are added to the campaign automatically. [M]
- Across accounts: a cross-account portfolio strategy must be owned by the manager (MCC) account to attach a campaign or view its report, its currency cannot be changed after creation, and a Shopping campaign inside it still uses campaign-level targets. [M]

Where portfolio strategies are not available:

| Campaign or strategy type | Rule |
|---|---|
| Performance Max | Portfolio bid strategies cannot be used. [M] |
| Travel campaigns | Not supported. [M] |
| Target CPA "pay for conversion" campaigns | Not supported. [M] |
| Target ROAS for App install, Shopping, Demand Gen, Hotel or Travel | Portfolio strategies do not apply. [M] |
| Promotion Mode | Works only with campaign-level strategies, not portfolio strategies or shared budgets. [M] |

Reporting: opening the report from a campaign in a portfolio strategy shows the whole portfolio, not a campaign-level report. [M] The account-level bid strategies report covers all campaign types except App campaigns, includes only campaigns not in a portfolio, and is also available in manager accounts. [M] The newer account-wide report does not yet support portfolio strategies. [M] The campaign-level report applies only to Maximize conversion value, with or without a target ROAS, and is not available for Hotel ROAS campaigns. [M]

Sources: F1183, F1182, F1278, F1188, F1210, F1279, F1302, F1292, F1285, F1218, F1299, F1288, F1295, F1296, F1289, F1267, F1192, F1194, F1195, F1176, F1177, F1178, F1291, F1193, F1310, F1297, F1266, F1304, F1305, F1306, F1308, F1303, F1307, F1294

#### Shared budgets

Every campaign must have a budget. [M] A **[shared budget](14-glossary.md#shared-budget)** sets one budget across multiple campaigns. [M] Instead of each campaign having its own daily cap, the group draws from one pool. [I]

Availability:
- Shared budgets are available only on Search, Shopping, Display and Video campaigns. [M]
- They cannot be used with App, Hotel (Commission bid strategy), Performance Max or Smart Shopping campaigns. [M]
- Demand Gen does not offer shared budgets. Upgraded campaigns that keep one may show the status Bid strategy misconfigured; removing the shared budget is recommended, after which the campaign paces as a standard campaign, and a campaign reverted from shared cannot be switched back. [M]
- Campaigns with a shared budget cannot be used in an experiment until the shared budget is removed. [M] The new Broad Match experiment flow is likewise unavailable for campaigns with shared budgets or portfolio strategies. [M] Campaigns using a shared budget, portfolio strategy or campaign experiment are not eligible for the Value-Based Bidding or Performance Max Ad Strength levers. [M]

Setting one up and managing it:
- Adding a campaign to a shared budget adds that campaign's budget to the shared amount. [M]
- When creating a portfolio strategy, the option to create a shared budget is checked by default, and the budget amount is required even before campaigns are selected. [M] Enter the average daily budget for all campaigns in the strategy. [M] If campaigns were selected first, the amount pre-fills with the sum of their individual budgets; once you edit it, it does not pre-fill again. [M]
- Once linked, the shared budget stays linked to the strategy's campaigns, and adding or removing a campaign updates it automatically. [M] To unlink, uncheck "Use a shared budget with this portfolio bid strategy"; then you can add or remove campaigns directly from the budget. [M] If the edit icon is inactive, the strategy may have more than 500 campaigns. [M]
- A shared budget can be removed only when no campaign is using it. [M]
- When switching between individual and shared budgets mid-day, serving starts from the switch time as if the campaigns had spent $0 until then. [M]
- Google recommends using shared budgets with portfolio bidding [M]; only some accounts can currently link the two together. [M]
- Misconfiguration: a standard strategy on a campaign in a shared budget is misconfigured. Fix it by removing the shared budget from the campaign or putting all campaigns sharing that budget into one portfolio strategy. [M] For a portfolio strategy, remove the campaigns from their shared budgets or add them to the portfolio. [M]

What it means for spend: a heavy-up (deliberately higher-investment) Smart Bidding setup can use a shared budget so the top-serving campaigns spend without hitting individual daily caps. [M] Shared budgets and portfolio bidding may be used only within one test cell, never across cells, and are never recommended for go-dark tests (tests where advertising is switched off in some regions). [M] For capped test setups, use individual campaign budgets, not shared or portfolio ones. [M]

Sources: F1275, F1301, F1189, F1190, F1191, F1226, F1227, F1228, F1229, F1284, F1220, F1312, F1231, F1313, F1202, F1205, F1206, F1207, F1208, F1209, F1203, F1204, F1212, F1213, F1214, F1211, F1276, F1277, F1290, F1274, F1286, F1287, F1259, F1262, F1263, F1257, F1258, F1254, F1255

#### Budgets: how a daily budget works

- A campaign's average daily budget limits total spend. [M] Spend varies day to day, but you never pay more than the daily and monthly spending limits listed; billed cost never exceeds the limits, though in rare cases served cost can. [M] With Promotion Mode, standard spending limits still apply, so billing never exceeds twice the daily budget in one day. [M]
- Under pay for conversions in Display campaigns, a same-day budget change that lowers the budget stops ads serving for that day, and they resume the next day at the new budget. [M]
- Campaigns with limited budgets are more likely to see performance fluctuations. [M] Resolve any Limited by Budget status. [M]
- A campaign needs at least $5 per day to run, and is blocked from serving below that or with missing or paused ads, a shared budget error or missing conversion tracking. [M] Budget suggestions have a $15 per day floor. [M]
- For Maximize strategies, the panel's suggested daily budget should be at least 5 times the target baseline. [M] Worked example [I]: with a baseline CPA of $20, the suggested daily budget is at least 5 x $20 = $100, which leaves room for about five conversions a day at that CPA. The page does not say what the "baseline" is beyond the target baseline wording.
- Budget and bid together: the pages' example says a $100 budget with a $10 bid caps the campaign at 10 conversions per day at the target. [M] Check: $100 / $10 = 10 [I].
- For key promotion days, set a budget of 3 times the amount you want or expect to spend; if the account has no historical data or previous-year benchmark, set it 2 times higher than target spend. [M]
- When upgrading from Shopping to Performance Max, set Performance Max budgets similar to the existing Shopping budgets for the same products. [M]

Budget recommendations: a budget recommendation appears when simulations show a campaign may miss 5% or more of future weekly traffic at its current budget. [M] "Optimize your budgets" appears for campaigns or shared budgets with limited serving due to budget; "Adjust your budgets" appears where a relatively small increase could increase results. [M] Raising budget is not part of the current auto-apply recommendations, and auto-applying does not increase your budget. [M] Impact is shown as a 7-day rolling average over 28 days after the recommendation is applied, and reports are available only for those 28 days. [M] Manually changing the campaign's bid or budget afterwards stops impact reporting for that recommendation. [M]

Performance Planner plans, forecasts and simulates budget and target scenarios across up to 18 months. [M] Choosing only Increase budget adds budget to top campaigns without reducing spend elsewhere; adding Reallocate unused budget and Optimize existing spend moves existing spend from underutilized campaigns to top performers. [M] Select Apply all after checking the campaigns and budgets. [M]

Budget changes and learning: the platform's pages differ by scope. The Smart Bidding status page says changes to budgets, targets, creatives or targeting never remove historical data or trigger the Learning bid strategy status. The Demand Gen troubleshooting page says major edits in the last 72 hours, such as lower budgets, higher ROAS targets or creative refreshes, reset the learning phase, and to allow 5 to 7 days or 50 conversions. [M] An experiment guide says a budget change over 20% triggers a new learning period [M], and another page says major adjustments trigger a 7 to 14 day learning phase [M]. All are published as of December 2026; the thresholds belong to different contexts and the pages do not reconcile them.

Sources: F1282, F1300, F1186, F1187, F1268, F1311, F1216, F1269, F1271, F1270, F1272, F1246, F1232, F1233, F1200, F1280, F1249, F1250, F1184, F1047, F977, F1074, F1252, F1244, F1241, F1242, F1243, F1223, F1261, F1071

### 2.8 Seasonality adjustments and data exclusions

Smart Bidding learns from past clicks and conversions. Two events can make that history misleading. In the first, conversions will really behave differently for a short time, for example during a sale. In the second, the measurement was broken, for example the tracking tag stopped working. Google Ads has one tool for each case, and using the wrong one teaches the bidder the wrong lesson. This section explains both tools, how they differ, their limits, and a worked example.

#### Seasonality adjustment

A [**seasonality adjustment**](14-glossary.md#seasonality-adjustment) is a setting in which you tell [**Smart Bidding**](14-glossary.md#smart-bidding) (the bidding that sets each auction's bid automatically) that the conversion rate will change temporarily on specific dates. The conversion rate is the share of clicks that end in a conversion. The platform's help pages say to use it when you expect the conversion rate to change because of a sale or promotion [M]. They describe it for a major change expected for 1-7 days for an unprecedented reason, such as a promotion [M], and say it may work less well if used for more than 14 days at a time [M].

Why it exists: the bidder predicts the conversion rate of each click from past data. A flash sale is a change the past data cannot show it. Without a warning, the bidder would keep bidding as if conversions came at the normal rate and would underbid during the sale. With the adjustment, the campaigns optimize bids during the event and return to prior performance afterwards [M].

Where it appears and how to fill it in [M]:
1. Create a seasonality adjustment in Google Ads and enter the dates (start and end) of the event.
2. Under Conversion rate adjustment, enter the estimated conversion rate change for the event.
3. Choose the scope: all campaign types or selected campaign types.

Worked example. The help pages give this case: a 3-day sale in which you expect a 50% rise in conversion rates is entered as up to a +50% conversion rate adjustment [M]. With illustrative numbers [I]: if the normal conversion rate is 2.0% (2 conversions per 100 clicks), a +50% rise means you expect 3.0% during the sale (2.0 x 1.5). You enter +50%, not "+1 percentage point" and not a budget figure.

Limits and rules [M]:

| Item | Rule |
|---|---|
| Specific campaigns per event | Maximum 2,000; use campaign type selection to include more |
| Ad groups | Can be selected only in App campaigns |
| Travel campaigns | Not supported |
| Manager accounts | An adjustment created in one manager account can be applied to several client accounts. This is available only from manager accounts and currently linked client accounts, including those in sub-manager accounts |
| Accounts added later | A client account added to the manager account after the adjustment was applied does not inherit it automatically |
| Accounts that leave | A client account that leaves the manager account keeps showing the seasonality event |

Common mistakes [I]: entering a figure for a change you only hope for (the bidder then expects conversions that do not arrive); using it for a month-long season, which is outside the 1-7 day design and the 14-day warning; and expecting it to change the budget (the setting takes a conversion-rate estimate only, so budget stays your decision).

After the event, wait before judging the result. After a target change the bidder reacts immediately, but reaching the new level can take 1-2 conversion cycles because of conversion delay [M]. Conversion delay is the gap between a click and the conversion it leads to; a conversion cycle is the typical length of that gap. The help pages also advise a date range of several weeks, such as the last 30 days, and waiting for at least 30-50 conversions after a campaign change before evaluating [M].

#### Data exclusion

A [**data exclusion**](14-glossary.md#data-exclusion) tells Smart Bidding to ignore the data from a stated period when it learns, because that data is wrong, not because it is unusual. It affects only the data Smart Bidding uses; the excluded conversions stay visible in reporting [M]. The help pages recommend it for conversion data outages, including tracking and upload problems [M]. They also say a sudden change in conversion tracking pings or tag fires for an Autobidding conversion action can cause a drop in serving and spending [M]. A data exclusion is meant to stop the bidder from learning from that false drop.

Requirements and scope [M]:
- It works only with Smart Bidding strategies based on conversions or conversion value.
- It is available for Search, Display, Shopping and Performance Max campaigns, and not for Hotel and Travel campaigns.
- An account-wide exclusion excludes conversions for Search, Display, Shopping Network and Performance Max campaigns.
- It can target individual campaigns or the whole account, and can be applied at manager-account or sub-account level.
- You enter the start and end date and time; they follow the account's time zone.
- You can choose which devices to exclude, for example only mobile if only mobile tracking broke.

Why the dates must reach back before the outage. The exclusion applies to clicks, not to the day the conversion was recorded [M]. It must exclude the clicks that could have been credited with the affected conversions [M]. So conversion delay must be included when choosing dates [M].

Worked example, from the help pages: a data upload issue ran from October 15 to October 18 and the conversion delay was 5 days, so the exclusion runs from October 10 to October 18 [M]. The mechanism [I]: a click on October 10 could have converted on October 15, the first affected day, so that click's conversion is missing and must be left out of learning. Start 5 days earlier (October 15 minus 5 days is October 10) and end when the problem ended.

Timing [M]:
- Apply it as quickly as possible once a conversion data issue is identified.
- For past dates, fluctuations should begin to stabilize after a few days.
- For known outages or scheduled maintenance, set it ahead of time; it usually takes effect within a day.
- The Data exclusions tool is for issues caught within one week, and the help pages say not to use it for issues older than 14 days for Search and Display, or 60 days for Shopping.

What to do while it is active and after [M]:
- Bids and spend may still drop briefly during a conversion outage even with an exclusion. You may set the campaign budget closer to its historical spend to avoid overspending.
- After applying an exclusion, adjust CPA or ROAS targets to reach the desired performance while keeping budgets acceptable; after a temporary bid drop, readjust Target ROAS to prevent overspend. (CPA is cost per acquisition; ROAS is return on ad spend, conversion value divided by cost.)
- Do not remove the exclusion after it has been applied.
- Backfilling (uploading the missing conversions later) is generally not recommended, even after an outage, because it can hurt Search and Shopping bidding. If an exclusion was set, backfilling for reporting is possible only at least 5 days after the exclusion was applied, and the exclusion must stay.
- Do not use exclusions frequently or for long periods; this can hurt Smart Bidding performance.
- For day-to-day management, adjust budgets or targets instead of pausing, because unpausing can delay recovery.

Also see: the exploration tool in 2.10 can be turned off during a data-exclusion outage until performance stabilizes [M].

#### Which tool to use

| Question | Seasonality adjustment | Data exclusion |
|---|---|---|
| What is wrong? | Conversion rate will really change for a short time (sale, promotion) | Conversion data is wrong (website outage, tagging problem, upload issue) |
| When is it set? | Before the event | As soon as the issue is found, or before known maintenance |
| What does it change? | Tells the bidder to expect a different conversion rate | Tells the bidder to ignore clicks in the period |
| Typical length | 1-7 days (warning above 14) | Short; not for long periods |
| Date logic | Event dates | Click dates, extended back by the conversion delay |
| Reporting | Not described in the pages | Excluded conversions stay in reports |

Sources: F1319, F1320, F1321, F1322, F1323, F1324, F1325, F1326, F1327, F1328, F1329, F1330, F1331, F1332, F1333, F1334, F1335, F1336, F1338, F1339, F1340, F1341, F1342, F1343, F1344, F1345, F1346, F1347, F1348, F1349, F1350, F1351, F1353, F1354, F1355, F1364, F1381, F1382, F1383, F1384, F1389, F1390, F1414, F1415, F1431, F1432, F1433, F1434, F1435, F1436, F1437, F1438, F1439, F1440, F1589, F1709

### 2.9 Conversion value rules and value-based bidding

Bidding for value (for example Target ROAS or Maximize conversion value) works only as well as the values it is given. If every conversion is worth the same to the system but not to your business, the bidder cannot favor the better ones. This section covers how to give it better values: conversion value rules, values for store visits and new customers, and how to test value-based bidding.

#### What value-based bidding needs first

[**Value-based bidding**](14-glossary.md#value-based-bidding) means bidding on the value each conversion brings rather than on the count of conversions. The help pages say it is most helpful when conversions have different values for the business or when a specific ROAS target exists [M]. Its requirements [M]:

- It requires Google Ads conversion tracking with conversion values.
- It requires two or more different values reported to conversion goals; before switching to a value-based goal you need conversions with value enabled that have two or more differentiated values.
- With static (fixed) conversion values, measure at least 2 unique values across at least 2 different actions, none of them zero. When testing, the campaign must already measure conversion value with at least 2 unique non-zero values.
- Conversion delays under 7 days are recommended. If no conversion data arrives within 7 days of the click, or 100% of conversions take 7 or more days, ramp-up may take several months.
- The 50-conversion figure is not a minimum required to opt in to value-based bidding in general.
- To record a different value for each conversion, add dynamic values (values sent with each conversion) to the tracking code; use this when each sale or lead has a different value. Set values for each goal when conversions are worth different amounts to the business.
- Sharing actual sales, conversions, revenue, profit or customer lifetime value data with Google Ads is recommended so the AI optimizes for business results.
- Data-driven attribution models distribute conversion value across the customer journey more accurately.

How long to collect values before switching. The platform's own pages disagree. The page "About Smart Bidding using value-based bidding for Search and Shopping" says upload values for 3 weeks or 1-2 conversion cycles, whichever is longer, before activating value-based bidding, and to avoid backfilling historical value data. The page "Tips on measuring Smart Bidding performance" says 4 weeks or 3 conversion cycles [M]. The longer period is the safer choice. Another page says to report conversion values across all relevant campaigns for 4 weeks or 1-2 conversion cycles, whichever is longer, before setting a Target ROAS [M]. Also check conversion goals before enabling value-based bidding [M]. New conversion actions should not be marked primary or account default until their goal is set and values report correctly [M].

Worked check [I]: a shop whose purchases take 10 days from click to conversion has one conversion cycle of about 10 days. "3 weeks or 1-2 cycles, whichever is longer" gives 21 days (3 weeks) versus 10-20 days, so wait 21 days. "4 weeks or 3 cycles" gives 28 versus 30 days, so wait 30 days. The longer rule gives the longer wait.

Values are reported in the account's Google Ads billing currency. With cross-account tracking, they use the manager account's currency unless a different currency is set in the default value or the conversion tag. Reports convert other currencies using the average daily foreign exchange rate [M]. Negative conversion values (below $0 USD) are not supported [M].

#### Conversion value rules

A [**conversion value rule**](14-glossary.md#conversion-value-rule) changes the value Google Ads records for a conversion when a stated condition is true, so that, for example, a conversion from a high-value customer counts for more. The rule feeds value-based bidding in Target ROAS, Maximize conversion value and Performance Max, and Smart Bidding uses the rules in real time [M]. They affect both bidding optimization and reporting [M]. The help pages say this lets you apply a multiplication factor for higher-value customers, devices or locations [M].

Conditions [M]:

| Condition | What it adjusts |
|---|---|
| Audience | Gives a higher value to user types, using first-party and Google audience lists |
| Geographic location | Adjusts by the user's location |
| Device | Adjusts by the device used to convert |
| No condition | Available for select conversion goals |

Some conditions are unavailable for housing, employment or credit ads because of Google Ads policies [M]. Store visit and store sales conversion actions can have their own value rules [M].

Adjustment types and limits [M]:
- Multiply: multiply the value by a factor from 0.5x to 10x. The lowest allowed is 0.5x of the original; lower values cause an error.
- Add: the Add adjustment adds a positive value greater than 0 on top of the conversion value being passed.
- Adjustments can be entered as integers or percentages.
- You can create up to 500 rules, at campaign or account level.
- All value rules in an account must use the same condition types.

Which rule wins. Only one rule applies to a given conversion even when several match [M]. The tie-breakers [M]:
- Location: the most precise rule applies, so a California rule beats a United States rule.
- Audience: the existing audience attribution hierarchy decides: Customer Match first, then data segments, then affinity and in-market, then detailed demographics.
- Device: only one rule can apply, because device categories are mutually exclusive.
- Store visit or store sale rules take precedence over rules that apply to all conversions.
- Level: when rules exist at both levels, the campaign-level rule overrides the account-level rule. An account-level rule applies to all biddable conversion actions in the account; a campaign-level rule changes only the values reported in that campaign and does not change bidding or reported conversions in other campaigns.

Worked example [I]. A shop passes a $100 purchase value. (a) A device rule "mobile x0.8" turns a $100 mobile purchase into $80. (b) A US rule x1.1 and a California rule x1.3 both match a California buyer; only the more precise California rule applies: $100 x 1.3 = $130, not $100 x 1.1 x 1.3. (c) An Add adjustment of 10 turns $100 into $110. (d) A x0.3 rule would be rejected because it is below 0.5x. Because the bidder now sees $130 for the California buyer, a Target ROAS strategy will pay more for the clicks that look like them.

Where to find it: under the Conversions drop-down menu, under the Goals icon (the Value rules page in the Goals menu), where rules are reviewed [M]. If the account uses cross-account (manager-level) conversion tracking, rules must be set from the manager-level account [M].

Changes apply only going forward and do not change historical conversion values [M]. For store visits and store sales, all conversion columns currently include value rule adjustments [M].

Compatible campaign types. The pages list slightly different sets. All name Search, Shopping, Display and Performance Max [M]; several also name Hotel; one page says rules are not compatible with Travel campaigns, and another says itinerary value rules work only with Hotel and Performance Max campaigns for Travel goals, not with Travel campaigns [M]. Treat Travel campaigns as unsupported.

Common mistakes [I]: setting a multiplier below 0.5x; stacking several matching rules and expecting them to multiply; changing a rule and expecting last month's reported values to change.

#### Values for store visits, new customers and loyalty

- Store visits. The store visit conversion value equals the average in-store conversion rate multiplied by the in-store average order value [M]. Example: a dealership values a store visit at 4 times a lead form, so it sets the visit value to 1 and the lead form value to 0.25 [M]. To drive more store visits in value-based bidding, raise the visit value relative to other conversion actions [M]. In Shopping campaigns only value-based bidding such as Target ROAS takes store visits into account [M]. A value set for store visits, store sales or new customer acquisition applies to all campaigns in the account [M].
- Store sales. Rules can set static store sales values per campaign or multiply dynamic or static values by 0.5x to 10x. With dynamic values reporting, also set a static value as a backup. Without eligibility for dynamic values you must specify an average conversion value. With in-store transaction uploads or automated dynamic values reporting, Google Ads provides a modeled, dynamic value [M]. Store goal values can be discounted, balanced or full; avoid low values so the offline action is not undervalued [M].
- New customer acquisition (NCA). This goal attracts new users, and you assign an additional value to each new customer [M]. It is one of 2 customer lifecycle categories; customer acquisition prioritizes bidding for new customers [M]. By default the campaign bids equally for new and existing customers; the preference can make new or lapsed customers worth more, and can target new customers, keep existing customers engaged or re-engage lapsed ones [M]. Google recommends New Customer Value for all advertisers with purchase conversion goals [M]. Define existing customers with first-party data such as a customer list and the website tag [M]. Bidding for new customers requires an audience segment with at least 1,000 active members in at least one network [M]. With New Customer Only, set up a separate campaign for existing customers [M]. Do not combine NCA with Lookalike segments in one campaign; this can sharply reduce reach [M]. For store goals campaigns the only compatible mode is New customer only; choosing New customer value means the campaign runs as a standard Performance Max campaign [M]. Performance Max and Standard Shopping NCA campaigns can show 1st Order Promotions from Merchant Center to new users, only in the US, and the promotion must be created in Merchant Center [M].
- Retention. Three retention settings exist: Re-engagement, High Value Re-engagement and Loyalty Program Members. Lists of lapsed customers can be uploaded through Customer Match and given a higher bid value [M]. Loyalty member lists must be uploaded through Customer Match, with up to seven loyalty tiers matching the labels in Google Merchant Center; it works with Performance Max (with a linked Merchant Center account) and Shopping campaigns, and the setting is in the Customer retention section of the campaign's Settings tab. Campaigns already using Member Price or Member Shipping annotations must opt in manually [M]. Refresh Customer Match lists frequently [M].

#### Testing value-based bidding

Google's help pages give these rules for an experiment [M]:
- Change only one variable, the bid strategy.
- The campaign must already measure conversion value, with at least 2 unique non-zero values.
- Judge it mainly on conversion value and ROAS. Do not judge on CPA or clicks.
- ROAS targets and changes must match the CPA targets and changes in the control arm.
- Create the base and trial arms with the same start and end dates, a cookie split and a 50% split.
- The experiments screen may call results significant before the recommended timeline ends; follow the best practices instead.
- The Multi-campaign experiments beta lets you test several campaigns at once.

Why CPA and clicks mislead [I]: a value strategy deliberately pays more for valuable conversions, so cost per conversion can rise while total value rises more; ROAS shows that, CPA does not.

Sources: F1357, F1366, F1446, F1458, F1459, F1460, F1461, F1462, F1463, F1464, F1466, F1467, F1468, F1470, F1471, F1472, F1473, F1474, F1475, F1476, F1477, F1478, F1479, F1480, F1482, F1491, F1492, F1493, F1494, F1495, F1497, F1498, F1499, F1500, F1501, F1502, F1504, F1505, F1506, F1507, F1508, F1509, F1510, F1511, F1515, F1516, F1517, F1518, F1519, F1520, F1521, F1522, F1524, F1525, F1527, F1528, F1529, F1531, F1532, F1533, F1534, F1535, F1536, F1537, F1547, F1548, F1549, F1550, F1551, F1552, F1553, F1554, F1555, F1556, F1557, F1558, F1559, F1560, F1567, F1568, F1569, F1570, F1572, F1574, F1576, F1577, F1596, F1621, F1622, F1650, F1651, F1652, F1653, F1654, F1655, F1678, F1679, F1692, F1745, F1456, F1457, F1465, F1469, F1523

### 2.10 Smart Bidding Exploration and investment tools

Normally a Target ROAS strategy bids only where it predicts it can meet the target, so it can keep finding the same kinds of searches. Exploration lets it accept a lower return on some traffic to find new converting traffic. The investment tools help decide where extra money or a temporary lower target should go.

#### Smart Bidding Exploration

[**Smart Bidding Exploration**](14-glossary.md#exploration) (exploration) is a setting that lowers the effective Target ROAS by a tolerance you pick, so the bidder raises bids selectively on specific traffic slices it would otherwise skip [M]. In plain terms: you accept a lower return per click on some traffic in exchange for more varied converting traffic. The tolerance is set with a slider between 5% and 30% [M]; the help pages say to start at 10% [M]. The updated effective target appears in the bid strategy report [M].

What Google reports [M]: Search campaigns using exploration show on average 27% more unique converting users and 19% more conversions. Compared with a similar target reduction, exploration campaigns show on average 13% more unique search categories with conversions and 10% more total conversions. For the beta, traffic diversity is the key success metric, and all Target ROAS strategies can see traffic diversity reporting in the Bid Strategy report even with exploration off.

Worked example [I; assumes the tolerance is a relative cut, which a platform page confirms with numbers: a Target ROAS of 200% with a 10% tolerance gives an effective target of 180% [M] ([source](https://support.google.com/google-ads/answer/18743168?hl=en))]: with a Target ROAS of 400% and a 10% tolerance, the effective target becomes 400% x 0.9 = 360%. The pages say actual ROAS should land within about 15% of the tolerance-adjusted target [M]; 15% of 360% is 54 points, so roughly 306% to 414% [I].

Who it suits [M]:
- Search, Performance Max and Shopping campaigns with Target ROAS (not offered for Maximize conversion value).
- Advertisers with uncapped budgets who accept a lower ROAS to scale. It works only in strategies not limited by budget; if the budget becomes constrained it is disabled on the backend, so avoid budget capping. It is not recommended for campaigns with heavy budget constraints or for advertisers with rigid Target ROAS who will not adjust for incremental volume. Another page advises a daily budget greater than 20x your expected CPA for conversion-based bidding.
- Search traffic mostly opted into broad targeting (broad match, Dynamic Search Ads or AI Max). Set up AI Max first; after the campaign stabilizes, add exploration if you accept a 5% to 30% lower Target ROAS. Using it for keyword mining is discouraged.
- Campaigns with history: testing on a brand-new campaign with no history is strongly discouraged.
- Raising the ROAS target by about 10% and then enabling exploration is discouraged because it limits traffic diversity.

How to turn it on and manage it [M]:
1. In campaign Settings, check "Allow Smart Bidding to explore new traffic" and set the ROAS tolerance. Uncheck it to turn it off. It can also be set in portfolio bid strategy settings (Search only).
2. The change shows in change history (fully supported for Search only; Performance Max is planned).
3. Run it at least 6 weeks before judging, and before final budget or bid changes. Turn it on at least 6 weeks before major holiday sales.

Behavior [M]: it has no learning period, but bidding may take time to learn valuable sources because of conversion delay; convergence to the ROAS goal may take 1 to 2 conversion cycles. CPC bid limits are not recommended with it. It respects ad group ROAS targets, and the lowered allowance also applies to ad group overrides. It is compatible with seasonality adjustments and works with shared budgets for Search and Shopping, and with manager-level cross-account portfolios. It does not support portfolio strategies for Performance Max and Shopping; moving a standard Shopping campaign with exploration into a portfolio turns it off, so use campaign-level strategies there. For standard Shopping and Retail Performance Max with a Merchant Center feed, manage it in Google Ads, not Search Ads 360. After turning it off, Smart Bidding keeps using available historical data. During a conversion outage with a data exclusion you may turn it off until performance stabilizes. To create an experiment on a campaign using a shared budget, portfolio strategy or exploration, remove its shared budget first.

Adjusting targets, general guidance [M]: keep changes within plus or minus 15 to 20% of historical averages, and keep future bid or budget changes within +/- 15%. One page gives, as an example, ROAS target steps of 30% with 1-2 conversion cycles between changes. The pages do not reconcile these figures; read 15-20% as the cautious rule and 30% as an example for a deliberate, spaced change [I].

#### Recommended Investment Strategy

The Recommended Investment Strategy is a tab that proposes moving daily budget between your performance campaigns [M]. It is available when budget constraints limit at least one performance campaign. It does not adjust bid targets; it updates only average daily budgets. It works on a single Google Ads account, from Recommendations in the Campaigns menu, on the Investment Strategy tab at the top of that page. Eligible campaigns are selected by default, and Remove from plan excludes one you do not want changed [M]. Performance Planner is a separate tool (Tools menu) that can plan for one account or across accounts through manager accounts [M].

#### Promotion Mode

Promotion Mode is a Google Ads setting for short promotional events of 3 to 14 days; it is in open beta, so rules may change (as of December 2026) [M]. It temporarily lowers Target ROAS and can add an optional extra daily budget [M]. It works on standard Search, Shopping and Performance Max campaigns, and not on campaigns that have run earlier experiments [M].

How it works [M]:
1. For an existing campaign, run at least one full conversion cycle on a daily budget first.
2. Tick "Ramp up spend quicker on promotion dates" in the campaign's Promotion mode panel and set dates (3 to 14 days; once active, the start is locked, the end can change, and the flight cannot exceed 14 days).
3. Promotion Mode tolerance and exploration tolerance add together; 20% plus 20% gives 40%. Campaigns in an active promotion always use exploration, even if the standalone setting is off. In Performance Max it applies to Search and Shopping inventory only.
4. An active promotion shows "Budget: $X/day (Promotion mode on)" in the Budget column. Make Target ROAS and budget changes inside Promotion Mode settings.
5. End early by moving the end date earlier or turning Promotion Mode off. Changing the strategy type, for example Target ROAS to Maximize conversion value, turns it off.

Worked example from the help pages: a 5-day promotion with a 20% tolerance and a $50 extra daily budget raised a $100 daily budget to $150 [M]. With a Target ROAS of 400% and the 40% combined tolerance, the effective target would be about 240% (400% x 0.6) [I; relative cut assumed]. If the campaign is limited by its budget, exploration may stop working [M]. Promotion Mode reporting features are rolling out gradually [M].

Difference from a seasonality adjustment [I]: a seasonality adjustment changes the bidder's expected conversion rate (1-7 days); Promotion Mode lowers the target and adds budget for 3 to 14 days. They overlap for 3-7 day events; the pages do not say how they interact.

Sources: F1388, F1404, F1405, F1541, F1682, F1684, F1685, F1686, F1687, F1688, F1689, F1690, F1691, F1693, F1694, F1695, F1696, F1697, F1698, F1699, F1700, F1701, F1702, F1703, F1704, F1705, F1706, F1707, F1708, F1709, F1710, F1711, F1712, F1713, F1714, F1715, F1716, F1717, F1718, F1719, F1720, F1721, F1722, F1723, F1724, F1725, F1726, F1727, F1728, F1729, F1730, F1731, F1735, F1737, F1738, F1739, F1740, F1741, F1742, F1744, F1747, F1748, F1749, F1750, F1751, F1752, F1753, F1754, F1755, F1756, F1757, F1758, F1759, F1760, F1761, F1762, F1763, F1764, F1777

### 2.11 Budgets and total budgets

A budget is the amount of money you allow a campaign to spend. Bidding decides how much each auction is worth to you; the budget decides how much of that opportunity you are willing to buy in total. If the budget is too small for the bid strategy's goal, the campaign runs out of money before it has bought the traffic the strategy wanted, and the strategy has less to learn from. This section explains the two budget types, the exact limits Google applies, how a change takes effect, and how to read whether a budget is too small. It ends with a worked week.

Terms used here. A **conversion** is an action you count as a success (a purchase, a lead). **Cost per acquisition (CPA)** is spend divided by conversions. A **target CPA** is the average CPA you ask an automated strategy to aim for (covered in section 2.3). A **learning period** is the stretch after a campaign is created or significantly changed in which the bid system is still calibrating, so results swing more than normal.

#### Two kinds of budget

| | [**Average daily budget**](14-glossary.md#average-daily-budget) | [**Campaign total budget**](14-glossary.md#campaign-total-budget) |
|---|---|---|
| What you enter | The amount you are willing to spend per day, on average [M] | The maximum you will spend over the campaign's whole duration [M] |
| Dates | Optional end date; an end date is advised only for a short-term seasonal campaign or when you use a total budget [M] | A start date and an end date are required [M] |
| Daily behaviour | Spend can be below or above the entered figure on individual days [M] | Spent evenly over the campaign's duration while the campaign is optimized [M] |
| Hard limit | Daily spending limit and monthly spending limit (below) [M] | You never pay more than the total you set; billing is capped at it even if more views or impressions are served [M] |
| Shared budgets | Can be used | Cannot be used [M] |
| Extra daily budget option (for short demand spikes) | Available | Not available [M] |

A **shared budget** (defined in section 2.7) is one budget used by several campaigns; a campaign on a total budget cannot join one. A platform page states that campaign total budgets are available for Demand Gen, Search, Standard Shopping, Performance Max and YouTube campaigns with specific start and end dates [M] ([source](https://support.google.com/google-ads/answer/15137812?hl=en)).

Sources: F1780, F1788, F1791, F1793–F1795, F1814, F1815, F1850, F1858–F1860

#### The daily budget and the two limits above it

The number you type into the **Average daily budget** field is not a ceiling for any single day. Google's help pages describe two ceilings built from it [M]:

- **Daily spending limit** = average daily budget × 2 for most campaigns. This is the most a campaign can be billed on one day [M].
- **Monthly spending limit** = average daily budget × 30.4 for most campaigns. 30.4 is the average number of days in a month, so the average daily budget is also the monthly budget divided by 30.4 [M]. If an ad schedule turns off whole days of the week, the most a month can cost is daily budget × 2 × scheduled days when 15 or fewer days are scheduled, and daily budget × 30.4 when 16 or more are. Since 1 June 2026 pacing aims at the full 30.4 times the daily budget however many days the campaign runs, so with 15 days or fewer it is the daily limit that holds spend down: in Google's example a $100 budget on 10 scheduled days paces toward $3,040 but can spend at most $2,000 [M]. Google says campaigns scheduled for 15 days or fewer and limited by budget typically spend the maximum daily amount, though reaching it depends on inventory, competition and bid targets [M].

Worked example, from the platform's own illustration: an average daily budget of $100 gives a starting monthly budget of $3,040 ($100 × 30.4) [M]. Going the other way, a monthly budget of $1,000 is an average daily budget of about $32.89 ($1,000 ÷ 30.4), so the daily spending limit is about $65.79 [I].

Why the system behaves this way: auctions are not equally good every day. The help pages say spend can shift toward days with higher-value traffic, so Google may spend more on some days and less on others [M]. A single daily cap would waste good days and overspend poor ones; a loose daily limit with a firm monthly limit lets the bidder follow demand while the monthly bill stays predictable [I].

What is billed when the limit bites: if served costs on a day would reach $23 and the daily spending limit is $20, you are billed $20 [M]. You never pay more than the daily spending limit on a day or the monthly spending limit in a month [M]. One page describes a campaign spending up to 2 times its average daily budget when demand rises [M].

Exception: a campaign billed on the **pay for conversions** option (section 2.12) can spend more than 2 times its average daily budget on a day [M].

Sources: F1787–F1792, F1825, F1827, F1860, F1870–F1874, F1881, F1901, F2068, F2286, F2287, F2288, F2289, F2290, F2291

#### Worked week: a $50 daily budget

An advertiser sets an average daily budget of $50. The limits are therefore $100 per day (daily spending limit) and $1,520 per month ($50 × 30.4) [I, from the formulas above]. This assumes no ad schedule that turns off whole days [I].

| Day | Spend | Comment |
|---|---|---|
| Mon | $38 | Quiet auctions |
| Tue | $62 | Above the average, within the $100 limit |
| Wed | $97 | Strong demand; just under the $100 limit |
| Thu | $44 | |
| Fri | $51 [I] | |
| Sat | $70 | |
| Sun | $33 [I] | |
| Week total | $395 | $50 × 7 = $350, so this week is $45 above the average pace |

Daily average for the week: $395 ÷ 7 = $56.43 [I]. No day broke the $100 limit, so every day was allowed. If every week were like this one, a 30.4-day month would cost about $56.43 × 30.4 = $1,715, which is more than the $1,520 monthly limit. Since charges cannot exceed what the average daily budget allows over 30.4 days [M], later days in the month would have to run below average to bring the month back inside the limit [I]. The practical reading: a week above the daily average is normal, and the monthly limit is the figure to watch against your finance plan.

Sources: F1789, F1790, F1870–F1873 (limits); the table and totals are arithmetic [I].

#### Campaign total budget

A campaign total budget suits a campaign with a fixed flight, such as a four-week promotion with a fixed approved spend. You enter the total and the start and end dates; Google spends it evenly across the campaign while it is optimized, and you cannot be billed beyond the total [M].

Worked example: a total budget of $1,400 for a 14-day flight is paced at about $100 per day ($1,400 ÷ 14) [I].

Constraints from the help pages [M]:
1. Start and end dates are mandatory.
2. The campaign cannot use a shared budget.
3. The extra daily budget option (for a short promotional spike) is not available.
4. When a total-budget campaign is migrated mid-flight (for example from a Video action campaign to Demand Gen, section 2.12), spend already made is not counted in the new campaign. Google's advice is to wait for the flight to end, then run Demand Gen for the next flight.

A related note on end dates: from December 2025, Google Ads blocks extending campaign end dates past January 31, 2026, in the context of Video action campaign upgrades [M].

Sources: F1780, F1793–F1795, F1815, F1820, F1821, F1850, F1858, F1859, F2161

#### Account-level budgets

If your account is on monthly invoicing with an account budget, ads stop serving once total campaign spend exceeds that account budget [M]. This is separate from campaign budgets: a campaign can have room under its own budget and still stop because the account budget is used up [I].

Sources: F1886

#### How a budget change takes effect, and how fast to move

Changing a daily budget takes effect immediately, and the help pages say it does not trigger the Learning status or reset historical data [M]. That is different from pausing and resuming a campaign, or setting up a new one, which do start a learning phase [M].

Immediate effect on the setting is not the same as immediate effect on results. Automated bidding can take 7 to 14 days to reach efficiency [M], and after bid and budget changes the pages advise allowing up to 2 weeks for performance to stabilize [M]. Part of the delay is conversion lag: some users convert days or even weeks after an ad, so recent data can look weak [M].

Google's pages give different step sizes, and no page found says which governs [M]:

| Guidance | Page context |
|---|---|
| Change bids by at most 20 percent and wait a week between changes | Optimization advice [M] |
| Change bids and budgets by 5–10%, and no more than 15% per week | Demand Gen and best-practice advice [M] |
| Do not change budgets or targets significantly more than once every 1 to 2 weeks | App campaign advice [M] |
| To leave budget-constrained mode, raise the daily budget by no more than 15% | Best-practice advice [M] |

Where they overlap, the safe reading is small steps (about 5–15%) with at least a week between changes [I]. Worked example: a $200 daily budget raised 10% becomes $220; raising 15% gives $230 at most [I].

Sources: F1782–F1784, F1811, F1826, F1829, F1831, F1834, F1851, F1869, F1888, F2172

#### Reading whether a budget is too small

A campaign is **budget constrained** when it keeps reaching its spending limit and so misses traffic it could have bought. The help pages give these signals [M]:

- A healthy campaign spends about 80% or less of its daily budget while meeting its targets; consistently higher spend means it is budget constrained [M].
- For test campaigns, the ideal headroom is at least 30%: average daily spend over the past 7 days under 70% of the current budget [M].
- Budget recommendations appear when a campaign missed 5% or more of potential traffic last week [M]. The budget panel offers up to 3 daily budget levels with forecast performance [M].
- The Increase budget setting adds budget to constrained campaigns without reducing any existing campaign budget [M].
- Performance Planner forecasts do not change your account unless you apply the suggestion; use it only after a campaign has been live for at least one week [M].
- After a bid or budget recommendation is applied, Google Ads analyzes performance one week later; results appear after a 1–2 day processing delay and the Results tab can be filtered to Budget changes or Target changes [M].

Worked example: with a $100 budget, 7-day average spend of $65 is 65% of budget, so the campaign has the 30% headroom; $92 would be 92%, consistently above 80%, so treat it as constrained [I].

A different problem is the reverse: an ad group with very sparse conversions over more than a week lacks enough information to bid confidently and can cause spend spikes [M].

Sources: F1806, F1830, F1832, F1833, F1834, F1836, F1839–F1841, F1805, F1867, F1884, F1885

#### Budget size relative to the target

Automated strategies need enough conversion volume to learn from, which depends on budget divided by CPA. One help page recommends a daily or total budget of at least 15 times the target CPA for Target CPA campaigns [M]. Another page, on Demand Gen, gives at least 10 times the target CPA for the daily budget, and a page on app campaigns for engagement gives 15 times [M]. A practitioner suggests 3–5 times generally; see the evidence block below.

Worked example: target CPA $30. At 15 times, the daily budget is at least $450; at 10 times, $300; the practitioner range is $90–$150 [I]. The multiples answer different questions (how many conversions per day a strategy sees), so use the figure for your campaign type, not an average of them [I].

Sources: F1887, F1891

#### Budgets in experiments and geo tests

- A custom experiment lets you choose what percentage of the original campaign budget goes to the experiment [M].
- In a capped go-dark geo test, set the daily budget to the current budget times the historical percentage of spend in control geos [M].
- In a capped heavy-up test, raise the duplicated test campaign's daily budget, for example by 50% over its historical run rate [M]. The control campaign needs its own budget equal to the control geos' historical run rate [M].
- Do not raise the budget of go-dark campaigns during the cooldown phase [M].
- Exclude the learning period from the final analysis of a geo study [M].

Worked example: a campaign spends $400 a day, 60% in the control geos. The control campaign gets a $240 budget; a capped go-dark test campaign gets $400 × the share of spend in its geos [I].

Sources: F1844–F1849, F1868, F2199

#### Timing around budget changes

New and edited ads are reviewed before they serve: 1–2 days is typical, and changing a creative reactivates policy approval, taking about 24–48 hours [M]. For a promotion, set new campaigns up at least 48 hours ahead so ads are approved and ready [M]. So a budget raise on the first day of a sale cannot help if the creative is still in review [I].

Sources: F1835, F1852, F2202

#### Common mistakes

- Reading one high-spend day as a breach: spend can reach 2 times the average on a day by design [M].
- Making large, frequent budget jumps and judging the result in days rather than 1–2 weeks [M] [I].
- Applying a daily budget to a flight that needs a hard total, or the reverse [I].
- Pausing and resuming a campaign to "reset" spend, which starts a learning phase [M].

Sources: F1789, F1826, F1829, F2172

### 2.12 Bidding for Demand Gen and Display

Two campaign types sit outside Search and Shopping and have their own bidding behaviour. **Demand Gen** is Google's campaign type for reaching people on entertainment surfaces (YouTube, Discover, Gmail and Display inventory) with video, image and carousel ads. **Display** campaigns show ads on the Google Display Network, a collection of more than 3 million websites, videos and apps [M]. This section covers which bid options each supports, what is specific to each, and how to set budgets and targets for them.

Terms used here. **Impression** is one showing of an ad. **CPM** (cost per mille) is a price per 1,000 impressions. **vCPM** is a price per 1,000 *viewable* impressions (an impression counts as viewable when the ad had a chance to be seen, by the platform's definition). **CPV** (cost per view) is a price per video view. **CPC** is a price per click.

#### Demand Gen at a glance

| | Demand Gen | Video action campaign (old) |
|---|---|---|
| Inventory | YouTube, Google video partners (with opt-out), Discover, Gmail, Google Display Network; the guidance panel can also show Maps [M] | YouTube and Google video partners only [M] |
| Ad formats | Video, image, carousel [M] | Video only [M] |
| Devices | Mobile, desktop, tablet, connected TVs [M] | Not stated in the pages found |
| Reporting by format | In-Feed, Skippable In-Stream, Shorts [M] | Not stated in the pages found |

Video action campaigns were upgraded to Demand Gen: campaigns that took no action were upgraded automatically in Q2 2025; as of September 2025 accounts that spent on Video action in 2025 had all those campaigns upgraded; as of May 2026 all Video action campaigns were upgraded [M]. Since March 2025, channel controls cover all available ad surfaces [M].

Sources: F1892, F1953–F1957, F1962, F1972, F1975, F2006

#### Which bid goals Demand Gen uses

Demand Gen bids on a goal you choose [M]:

- **Conversion-based bidding** on a biddable conversion goal: the account default goals, or campaign-specific goals; the account default is ideal for simplicity [M]. When optimizing for a deep action such as a purchase, map shallow actions such as page views or add-to-carts as non-biddable at account level [M].
- **Maximize conversion value** suits campaigns where the priority is spending the budget, conversions have different values and there is no specific ROI target [M].
- **Maximize clicks** or **Target CPC** (a manual-style click bid) when the goal is clicks; Max clicks suits advertisers who run Demand Gen without conversion goals set up [M]. Target CPC can be set at campaign or ad group level [M]. Do not use click-based bidding to pursue conversion efficiency [M].
- Not available: the new customer acquisition bidding goal [M]; store sales bidding (currently unavailable for Video and Display campaigns, so store sales do not influence their bids) [M].

Mechanism: click-based bidding buys clicks whatever they do afterwards, so it can raise click volume while cost per conversion worsens; conversion-based bidding values each auction by the chance it ends in your counted action [I].

Video views as conversions: a view of at least 10 seconds counts as leading to a website conversion only if the conversion happens within 3 days of the engagement; if a user both clicks and views, only the click counts as the engagement [M].

Sources: F1812, F1917, F1923, F1932, F1934, F1959, F1965, F1994, F2013, F2022, F2046, F2047, F1876

#### Billing units across Demand Gen, Display and video

| Option | What you pay for |
|---|---|
| Demand Gen | A mix of CPM and CPC depending on surface and format; Gmail is billed on the teaser click (the first click that expands the ad); on Discover video an engaged view means a watch of 5 seconds or more plus a click to play or a link click [M] |
| Target CPV / CPV (video) | Per TrueView view; with CPV you also pay for other video interactions such as call-to-action overlay clicks, cards and companion banner clicks [M] |
| CPM / vCPM | Per 1,000 impressions / per 1,000 viewable impressions [M] |
| Manual vCPM (Display) | You set the highest amount per 1,000 viewable impressions on the Display Network [M] |
| Pay for conversions (eligible Display campaigns) | You are billed per conversion at your Target CPA, not per click, interaction or impression [M] |

Worked examples [I]: a vCPM of $8 means 2,500 viewable impressions cost $20 ($8 × 2.5). Under pay for conversions with a Target CPA of $25, 40 conversions bill $1,000 ($25 × 40) whatever the number of clicks.

Sources: F1864, F1987–F1989, F2010, F2019, F2059–F2061, F2012, F2021

#### Pay for conversions (Display)

Pay for conversions is only for eligible Display campaigns using Target CPA [M]. Charges are based on the CPA at the time of the impression [M]. Eligibility, as of December 2026 per the help page: more than 100 conversions in the last 30 days; at least 90% of conversions within less than 7 days after the click (the conversion delay cannot exceed 7 days); Target CPA on campaigns and ad groups below $200 or the local-currency equivalent; the Store visits conversion action excluded from reporting; and not used with shared budgets [M]. Meeting the listed fixes does not guarantee eligibility, which can change daily [M]. Daily spend may go more than 2 times the average daily budget, and the monthly budget (starting average daily budget × 30.4) is respected but pacing can be uneven, so a monthly budget can rarely run out before month end [M]. Choose it to reduce fluctuations in the target [M]. To use it, select Conversions under Pay for in campaign setup [M].

Sources: F1897, F1899, F2059–F2072, F2071

#### Setting targets and budgets for Demand Gen

| Question | What the help pages say |
|---|---|
| Target level | Google suggests Demand Gen targets about 30% looser than Search or Performance Max benchmarks [M] |
| Why campaigns under-deliver | Budget constraints are the main cause of low delivery in over 80% of Demand Gen campaigns, per Google [M] |
| Budget size | Daily budget at least 10 times the target CPA (Demand Gen troubleshooting page) [M] |
| When to judge | Not before 50 conversions [M]; let a campaign ramp at least 2 weeks or 50 conversions before changes [M]; test for a minimum of 4–6 weeks [M] |
| Pace of change | Change bids and budgets by 5–10% and no more than 15% per week [M] |
| Learning | When the guidance panel shows the campaign on track to exit learning, avoid unnecessary edits [M] |

Worked example [I]: if Search runs at a $40 target CPA, a "30% looser" Demand Gen target is $52 ($40 × 1.3, a higher CPA allowed). At 10 times that target, the daily budget should be at least $520. For a ROAS target, looser means a lower target.

Structure and creative [M]: merge an ad group generating fewer than 30 conversions in 30 days into another; run across all channels unless there is a specific reason not to (do not restrict channels); add new creative assets before removing old ones and pause low performers only after 14 days of ramp-up. Frequency caps can be counterproductive in a performance-optimized campaign like Demand Gen; Video Frequency Groups (alpha) are an alternative [M]. Use at least one ad per campaign with the benchmark image and video formats [M]. A Demand Gen campaign using a Merchant Center feed needs at least 4 approved, distinct, in-stock products from at least 4 different Group IDs (Google recommends at least 50 products) [M]. A campaign is not ready to run if it lacks a required budget, target bid, ad or ad group, verified conversion goal, linked YouTube channel or feed account [M]. To compare with social platforms, use the Conversions (Platform Comparable) metric [M].

Experiments [M]: in the multi-campaign experiments beta, split base and trial arms 50/50 (by cookie or by traffic) and let the experiment run uninterrupted for at least 30 days after ramp-up; the beta is not supported for Shopping campaigns.

Sources: F1809, F1811, F1935–F1941, F1943–F1946, F1963, F1964, F1990, F1991, F1993, F2005, F2009, F2147, F2148, F2151, F2152

#### Optimized targeting

**Optimized targeting** lets Google show ads beyond your chosen audience segments to people likely to convert. It is available for Demand Gen, Video action and Display campaigns; it is always on for App and Performance Max [M]. Even when on, ads stay within the countries, regions or radiuses you specified, to users who speak your targeted languages, and on manually selected placements [M]. Turn it on or off in the ad group's Settings tab under Optimized targeting [M]. To turn it off (to avoid finding new customers and use only your data segments): add targeting signals first, expand the Optimized targeting section and deselect the checkbox [M]. Google advises it on all prospecting campaigns combined with first-party seed lists [M]. Wait at least 2 weeks before evaluating it on existing campaigns [M]. For strict age or gender compliance, use the optimized targeting setting to only show within specifications rather than manual exclusions [M].

Sources: F1902–F1908, F1913, F1914, F1936, F1947, F1948

#### Migrating a Video action campaign and ramping budget

A migrated campaign inherits most settings; ads are treated as new and need approval; new features are off by default; spend already made is not recognized by the new campaign; the original must be deleted before the new one is unpaused; removed campaigns are not upgraded; upgraded campaigns are named "[Original name] #2" [M]. If a campaign cannot upgrade, the new Demand Gen campaign is paused for review before it spends [M]. For daily-budget campaigns, partial-day spend during migration can slightly disturb pacing [M].

Budget ramp: lower the Video action budget while raising the Demand Gen budget proportionally [M]. Most advertisers with shallow conversions ramp Demand Gen to 100% of the old budget; those with past ramp issues or deep conversions first go to 10% for 1–2 weeks, then 50% for 1–2 weeks [M]. Worked example [I]: a $200 daily Video action budget goes to Demand Gen at $20, then $100, then $200 per day.

Sources: F1818–F1824, F1950, F1969–F1971, F1974–F1979

#### Display campaigns and Display Expansion

Standard display campaign is the subtype when creating Display [M]. Display-specific points [M]:
- Maximum monthly charge = daily budget × 30.4; reporting can take up to 72 hours to appear. With an ad schedule that turns off whole days and leaves 15 or fewer, the most is daily budget × 2 × scheduled days [M].
- Web placement is a bidding signal available only for Display.
- Display campaigns use conservative auto-targeting by default.
- Store visits Smart Bidding in Display is limited to select advertisers.
- Responsive display ads: consider at least 5 images, 2 logos, 5 headlines, 5 descriptions and a video; ads are typically approved within one business day.

**Display Expansion** lets a Search campaign also serve on the Display Network. Google says Search campaigns with spare budget and Display Expansion can deliver up to 15% more conversions at similar CPA (a stated outcome, not a guarantee) [M]. It serves on Display only when Google predicts unused Search budget and no other Display or Universal campaign of yours competes for the same impressions [M]. It stays within the overall budget; the Display share is a best-effort percentage of average daily budget, set by account-level defaults or campaign overrides in Channel Prioritization [M]. To keep an existing configuration, set the Display Network to Low priority with a 50% daily budget allocation [M]. Google expects cost per conversion on Display to be similar to Search on average (an expectation, not a guarantee) and recommends Responsive Display Ads [M]. In setup: Networks section, View network settings, Include Google Display Network [M].

Sources: F1808, F1878–F1880, F1912, F1915, F1916, F1927–F1931, F2020, F2048, F2052–F2058, F2081, F1866, F1804, F2286, F2288

#### Common mistakes

- Setting a Demand Gen target at the Search benchmark and then calling it under-delivering: Google says targets should be about 30% looser [M].
- Evaluating before 50 conversions or 2 weeks [M].
- Using click-based bidding while expecting conversion efficiency [M].
- Restricting channels, which blocks full optimization [M].

Sources: F1935, F1946, F1991, F1993, F1994

## 3. Practitioner evidence

#### Starting Smart Bidding: data needs, targets and learning
Practitioner material is thin and comes from one vendor blog and one trade-press report. Treat the numbers as opinion unless the author shows a sample.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Trade press (PPC Land), reporting Google product managers, March 2026; article dated 23 September 2026 [P] | Advertisers no longer need a bank of conversion data before starting Smart Bidding, because it trains on every conversion in the account. | Reported statement, not a help page | Official pages still say some strategies need a minimum of past data and recommend baselines before starting; they say it can be turned on without data. |
| Vendor (sells a bidding tool), 17 November 2025 [P] | Early Smart Bidding performance is often 30-50% worse than later performance. | Opinion; no sample | No official page gives such a figure. Pages say only that temporary declines are normal. |
| Same vendor [P] | First-week performance is typically 30-40% worse than later performance. | Opinion; no sample; region not stated | Same as above. Note the two figures differ (30-50% vs 30-40%) within the same article. |
| Same vendor [P] | Start targets 10-15% better than current performance, not 50-100% better. | Opinion | Official pages cover raising or lowering targets to scale but give no starting ratio. |
| Same vendor [P] | Accounts using audience signals reached target performance in 16 days instead of 21, and beat targets by 12% on average. | Own test; sample size not stated | Official pages say audiences are used as signals; they give no timing. |
| Same vendor [P] | Cutting one landing page's load time from 6.2 to 2.1 seconds raised conversion rate 41% and lowered CPA from $73 to $52, with no bid changes. | One account | Not an official claim. Arithmetic [I]: $52 is about 29% lower than $73. |
| Same vendor [P] | 78% better performance when audiences, search terms, landing pages and ad copy were optimized alongside Smart Bidding. | Own test; sample and metric not stated; mixed verticals | Not covered by official pages. |

Sources: F259, F260, F264, F261, F262, F263, F265

#### Maximize conversions and value
Practitioner writing, all from one vendor blog post dated 17 November 2025, repeats Google's guidance about volume thresholds and adds a few of its own opinions.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor blog, 2025-11-17 | In lead generation accounts without conversion values, Target ROAS acts like Maximize Conversions, with worse results | Author's own test; lead generation accounts | Consistent with the help-page point that value bidding needs real values; no official page quantifies it |
| Vendor blog, 2025-11-17 | Use Maximize Conversions or Maximize Conversion Value until the account reaches the volume thresholds | Opinion | Matches the help pages' advice to start with these and move to Target ROAS later |
| Vendor blog, 2025-11-17 | With under 30 conversions per month, Maximize Conversions beats Target CPA during learning | Opinion | Close to the official 30-conversions guidance for target-based strategies; the official figure is per ad group for Target ROAS |
| Vendor blog, 2025-11-17 | If CPA or ROAS misses target by more than 15% after learning, the target or strategy may be wrong | Author's check after learning; region not stated | No official page gives a 15% threshold |
Sources: F521, F522, F523, F524, F288, F287

#### Target CPA targets and learning (section 2.3)
Practitioner accounts mostly agree with the official direction (do not set the target far below achievable CPA; give time), but they come from one vendor's blog and one-off accounts. Treat them as illustrations, not benchmarks.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor author (groas), November 2025 | One legal services account kept Target CPA between $68 and $72 for 18 months against a $70 target | one account; vendor | consistent with the target working as an average; no official equivalent |
| Same, November 2025 | One retailer with varying order values got many $15 conversions but missed $200+ orders under Target CPA | one retailer; varying order values | consistent with the official point that Target CPA treats all conversions equally and does not use values |
| Same, November 2025 | A small B2B service with 12 monthly conversions had actual CPA of $187 against a $95 target | one account, very low volume | no official page found says how low volume behaves; official guidance says remove the target when data is thin |
| Same, November 2025 | One account set Target CPA at $40 against a $78 historical CPA; spend fell to 60% of budget with a $45 CPA | one account | matches the official warning that lowering the target can sharply reduce volume (the author's example comes from a single account) |
| Same, November 2025 | Removing add-to-cart as a Target CPA conversion action and counting only purchases cut one account's CPA from $89 to $59 | one account | consistent with the official point that the strategy optimizes only toward counted conversions |
| Same, November 2025 | Wait 14 to 21 days for Target CPA to reach optimal performance; the author lists a minimum of 30 conversions in the last 30 days | opinion, no sample | official pages say 2 weeks learning and 30 conversions over the evaluation period |
| Same, November 2025 | When moving from Target ROAS to Target CPA, set Target CPA at 110% of actual CPA | opinion | no official figure for this switch |
| PPC Land, September 2026, citing Google guidance | Judge Target CPA over at least 30 conversions and Target ROAS over 50 | secondary report of Google guidance | the official measurement page says the same |

Sources: F713, F714, F717, F718, F719, F723, F716, F724, F725, F710, F866

#### Target ROAS versus Target CPA (section 2.4)
The same vendor reports a large test; the author sells a bidding tool and does not give full spend and results, so these are claims from a single interested source.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor author (groas), November 2025 | Across 312 accounts and $23.4 million combined spend over 22 months, Target ROAS won for 54% of accounts and Target CPA for 46% | own test, mixed verticals, region not stated | no official comparison; Google separately reports 14% more conversion value on average when moving from Target CPA to Target ROAS |
| Same | Target ROAS had 31% better ROAS and 34% more revenue than Target CPA in e-commerce ($15,000 to $75,000 monthly spend; 43 Target CPA and 47 Target ROAS accounts) | own test | in line with Target ROAS using values |
| Same | In lead generation Target CPA had 20% lower customer acquisition cost and more leads ($8,000 to $35,000 monthly; 52 Target CPA and 39 Target ROAS accounts) | own test | in line with Target CPA being suited to equal-value leads |
| Same | B2B SaaS: Target ROAS 14% lower customer acquisition cost ($20,000 to $100,000 monthly; 29 and 24 accounts); subscription: 46% better LTV/CAC ($10,000 to $50,000; 31 and 38 accounts); high-ticket services: 9% lower CAC ($25,000 to $150,000; 27 and 19 accounts) | own test | no official figure |
| Same | A subscription business assigning $120 per trial from lifetime value saw trial-to-paid rise from 14% to 29% under Target ROAS | one account | supports the idea that value setup drives results; one account |
| Same | One account's weekly ROAS rose from 2.9:1 in week one to 4.3:1 by week four after patience | one account | consistent with a multi-week learning period |
| Same | A retailer's 4.5:1 Target ROAS cut budget use to 67% in November to December; lowering to 3.8:1 restored full spend at 4.1:1 ROAS | one retailer, holiday period | matches the official warning that too high a target limits traffic |
| Same | A California region returned 4.8:1 against a 2.9:1 national average; moving 30% more budget there lifted overall ROAS from 3.4:1 to 4.1:1 | one retailer | no official equivalent |
| Same | At least 50 conversions per month with values before Target ROAS; wait 21 to 28 days to judge; daily budget allowing 50 clicks a day | opinion | Google's page sets 15 conversions in 30 days for Search and Shopping eligibility, so the 50 figure is stricter than the official minimum; Google's measurement guidance does use 50 for judging results |

Sources: F711, F712, F720, F883, F715, F721, F884, F885, F886, F889, F888, F890, F892, F716, F722, F887, F891, F895, F896

#### Margin-based targets (section 2.4)
A trade-press outlet reported in October 2026 a Target ROAS calculator seen being tested in Google Ads that asks for average profit margin excluding ad spend and suggests a target; its wider release is unconfirmed.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| TechWyse, 7 October 2026 | A Google Ads test of a margin-based Target ROAS calculator was seen publicly on 6 October 2026 | reported test, not a confirmed release | no official page found confirms it |
| Same | With a 40% pre-ad margin, break-even is 2.5 times, or 250% ROAS; a $100 sale at a 20% margin with $25 of ad spend (400% ROAS) leaves the campaign $5 short of break-even | simplified hypothetical, not a test result | plain arithmetic: $100 × 20% = $20 profit before ads, less $25 spend is -$5 [I] |
| Same | In a mixed catalogue ($900 at 20% margin plus $100 at 60% margin) the true margin is 24%, not the 40% from a simple average | hypothetical | arithmetic: ($180 + $60) / $1,000 = 24% [I] |
| Same | Target ROAS aims for an average return; an excessively high target can limit traffic; margin-based calculation does not change how reported values are measured | reported statements and opinion | consistent with official pages |

Sources: F897, F898, F899, F900, F901, F902, F903, F904

#### Choosing between strategies (2.5)
Practitioner evidence here comes from a single vendor article and is opinion plus one account example; none of it is a controlled test.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor (sells an automation tool), article of November 17, 2025 | When migrating from Target CPA to Target ROAS, start with a target 10% below the current achieved ROAS. | Opinion; migration advice. Example [I]: achieved ROAS of 400% gives a starting target of 360%. | Partly supported: the platform says start from the prior 4 weeks of historical ROAS and use a relaxed target, but gives no percentage. |
| Same vendor and date | When migrating from Target ROAS to Target CPA, start at 110% of current CPA. Example [I]: current CPA $50 gives a $55 target. | Opinion; migration advice. | No platform page found says anything about this direction of migration; it fits the "relaxed target" idea but the 110% is the author's figure. |
| Same vendor and date | Target ROAS needs 21 to 28 days to learn because it needs more conversion-value data. | Opinion; no sample given; region not stated. | Partly supported: the platform gives 3 to 4 weeks of value history for the migration and learning periods of 2 to 4 weeks by volume (table in Step 4). |
| Same vendor and date | Accounts with 100 or more monthly conversions reach optimal performance about 30% faster than accounts at the minimum data level. | Opinion; unsourced; no sample; region not stated. | No platform page found states this figure. |
| Same vendor and date | One lead generation service added 180 negative keywords and CPA fell from $84 to $61 with lead volume maintained. | Account data from one lead generation service; vendor author. | Partly related: it is a search-quality change rather than a strategy choice, so it does not test any bid strategy rule. |

Sources: F1037, F1038, F1039, F1040, F1041

#### Budgets and time-of-week spend (2.6 and 2.7)
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor, article of November 17, 2025 | One B2B service moved budget into Monday to Thursday, 9am to 5pm, where 67% of its conversions occurred, and CPA fell from $143 to $97. | Account data from one B2B service; vendor author. | No platform page found covers this. Note the platform says manual time-of-day adjustments are not used under Smart Bidding, so this kind of shift would be done through ad scheduling or manual bidding [I]. |

Sources: F1317, F1121

#### Smart Bidding Exploration and investment tools
One vendor-authored account shows a ROAS drop that a bidding change would not have fixed. It is a single case.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Vendor blog (Groas), 17 November 2025 [P] | One retailer's ROAS fell from 4.2 to 3.6, then recovered to 4.5 after refreshing images and ad copy, with no bidding change | Account data from one retailer; author sells a tool | No official page covers it; it suggests checking ads before lowering a target [I] |

Sources: F1779

#### Budget size relative to the target CPA
One practitioner article suggests a much smaller budget multiple than the platform's page for Target CPA campaigns; the platform's own figures vary by campaign type.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| A practitioner article (vendor of an AI ad tool), November 2025 | Recommends a Target CPA campaign budget of 3–5 times the target CPA | Opinion; region not stated | Both can be true under different conditions: Google gives budget multiples only for specific types (Demand Gen daily budget at least 10 times the target CPA; app engagement 15 times); the general Target CPA help page says 15 times |

Sources: F1887, F1891

## 4. Field hypotheses (untested)

#### Learning status and what restarts it (AI assistant answers)
These answers came from a Google AI assistant, not from a help page. Treat them as claims to check against the account's own Learning status.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google advisor answer [A] | The Learning label lasts up to seven days and often clears in three to four days. | Note the date of a change and the date the label clears across several campaigns. | The 7-day maximum matches the help pages; the 3 to 4 day typical figure is not in them. |
| Google advisor answer [A] | Ads keep serving during learning and do not pause. | Check impressions per day during the label. | Help pages say ads keep running during Learning. |
| Google advisor answer [A] | Only three kinds of major structural change restart learning. | Change a minor setting and watch whether the label appears. | Help pages give examples (new campaign or bid strategy) and do not say "only three". The same answer then lists five items, so the count is inconsistent. |
| Google advisor answer [A] | Creating a new bid strategy, reactivating a paused campaign, or applying a portfolio strategy restarts learning. | Reactivate a paused campaign and observe. | New campaign or bid strategy is in the help pages; the other two are not. |
| Google advisor answer [A] | Substantially adding, removing or changing campaigns, ad groups or keywords under a bid strategy restarts learning. | Compare the label before and after a large restructure. | Consistent with the help pages on large changes causing relearning. |
| Google advisor answer [A] | Significantly changing primary conversion actions or categories restarts learning. | Change the primary action and check. | Help pages say goal changes need 1 to 2 conversion cycles. |
| Google advisor answer [A] | Do not use seasonality adjustments for regular seasonality or for periods longer than 14 days. | Compare outcomes with and without an adjustment in an experiment. | The help pages give 7 days, not 14. The advisor answer disagrees; follow the help pages. |

Sources: F252, F253, F254, F255, F256, F257, F258

#### Data volume and evaluation (creator video claims)
These came from creator videos via a notebook tool; the figures are claims to test.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video on broad match [S] | Campaigns should have at least 30 conversions per month before enabling Smart Bidding. | Compare a campaign above and below that volume in an experiment. | Help pages cite 50 conversions for foundational learning and 50 per week for Target ROAS; they say it can be turned on without prior data. |
| Creator video on match types [S] | Google states Smart Bidding is critical whenever broad match keywords are used. | Run broad match with Smart Bidding versus manual bids in an experiment. | A help page states it is critical to use Smart Bidding with broad match [M] ([source](https://support.google.com/google-ads/answer/12159290?hl=en)). |
| Creator video on the "August 17 bidding change" [S] | Adjusted campaigns are held for a default 14-day evaluation window before further automated target changes. | Check change history on an adjusted campaign for 14 days. | No help page found gives this 14-day hold. The August 17 change itself is documented (section 2.3). |

Sources: F266, F267, F268

#### Budget and switching checks (creator video claims)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Optmyzr video, "How to Protect Your CPA and ROAS From Google's August 17 Bidding Change" | Flag campaigns with more than 5% budget impression share loss and at least 30 conversions beating targets over 7, 30 and 90 days | Apply the filter to your own account and compare the campaigns it flags with those you would have raised by judgment | Google's pages say to read the budget simulator, not Lost IS (budget), under Maximize conversions; this check applies to target-based campaigns |
| Same video | Set targets to 30-day actuals with a gap divisor of 1, or include non-budget-limited campaigns with a zero impression share floor | Set the target to the trailing 30-day actual CPA or ROAS on one campaign; keep another as control for 4-6 weeks | Not in any help page found |
| Video, "The 2026 Bid Strategy Secret: Shift to Max Value Target ROAS" | Lead generation accounts should move from Maximize Conversions with Target CPA to Maximize Conversion Value with Target ROAS | Run an experiment with lead values assigned, 4-6 weeks, compare value | Google recommends value-based bidding when lead value is the goal but keeps Maximize conversions and Target CPA supported; a blanket switch is opinion |
| Same video | Accounts should have at least 50 conversions over 3 to 4 months on Maximize Conversions before switching to Target ROAS | Count conversions in that window before switching | Google gives 30 conversions in 30 days for value bidding; the 50 over 3-4 months is not an official figure |
| Video, "The PMax Lie: Why Audience Signals Feel Like Control (But Aren't)" | Maximize Conversions makes Performance Max seek the cheapest available conversions | Compare cost per conversion and conversion mix before and after in an experiment | Not stated on the help pages found |
Sources: F525, F526, F527, F528, F529

#### AI assistant answer
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google advisor answer (not an official page) | Before changing targets or budgets, use the target and budget simulators on the settings page to model clicks, cost and conversion value | Open the simulators, note the forecast, then compare with actual results after one conversion cycle | Consistent with help pages saying simulators forecast cost, conversions, value, impressions and clicks at different targets or budgets |
Sources: F520, F462

#### Target CPA and Target ROAS use (creator videos)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video on broad match | When moving to Smart Bidding, start with uncapped Maximize conversions or Maximize conversion value before adding a Target CPA or Target ROAS cap | Run an experiment: uncapped for 4 weeks, then add a target at actual CPA or ROAS | Official pages say to start with Maximize conversions when data is thin and add a Target CPA later |
| Same video | Broad match works best with Smart Bidding that has a Target CPA or Target ROAS | Experiment broad match with and without a target | Official page says broad match with conversion-based Smart Bidding can find more conversions |
| Creator video on the August 17 update | Budget-limited Target CPA or Target ROAS campaigns will perform closer to their set targets, raising CPA or lowering ROAS; only campaigns currently beating target are affected | Compare CPA/ROAS for budget-limited campaigns for 2 to 4 weeks after the date | Official page lists the update's scope (all budget-limited campaigns on these strategies) and says to review especially those beating targets; no page found describes the size of the effect |
| Creator video on Smart Bidding strategies | Target ROAS needs strong historical data and aims for a set return, for example 500% | Check conversion counts against the thresholds in 2.4 | consistent with official pages |
| Creator video on max value | Value lead actions by dividing closed deal revenue by lead volume (form fills, calls of 60 seconds or more, appointments) | Compare value-per-lead against actual CRM revenue per source after 2 months | not stated in platform pages |
| Same video | Connect CRM offline conversion data (HubSpot, Salesforce) to send revenue into bidding | Import for 4 weeks and compare to online-only reporting | No platform page found describes this CRM setup for lead businesses |
| Creator video on Performance Max | Target ROAS makes Performance Max optimize for highest value return per unit cost rather than cheap conversions | Compare value and conversion counts against Maximize conversions | consistent with the definition of Target ROAS |

Sources: F576, F591, F726, F727, F728, F729, F905, F906, F907, F908

#### Google advisor answers (AI assistant)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google advisor chat answer | Daily budget, target CPA or ROAS, creative refresh and location edits do not restart learning or erase historical data | Make one change and check bid strategy status | official status page says budgets, targets, creatives and targeting changes do not trigger "Learning"; Demand Gen is an exception |
| Same | Change targets or budget in steps of 10% to 20% | Apply 15% step and compare a week later | official pages give 20% and 10% to 15% |
| Same | Raising target CPA or lowering target ROAS widens eligibility and increases spend | Lower target ROAS by 20% and compare spend | official pages say the same |
| Same | The most recent 7 to 14 days look under-reported because conversions backfill | Compare same days a month later | official pages cite conversion delay |
| Same | Evaluate over 30 days excluding recent days within your conversion lag | Use a 30-day window | official pages say 14 to 30 days |

Sources: F705, F706, F707, F708, F709

#### Choosing between strategies and changing targets
Creator-video claims ([S]) and one AI-assistant answer ([A]), to be tested, not followed.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "Google Ads Smart Bidding Strategies Explained (2026): Maximise Conversions vs Target CPA" [S] | Maximize conversions is best for new campaigns or low data because it targets the highest conversion volume within budget. | Run a new campaign on Maximize conversions for at least 3 weeks, record CPA, then compare with a Target CPA campaign in an experiment with experiment sync on. | Partly supported: the platform says to start with a Max strategy when the baseline is unknown, and warns CPA may be higher and less efficient. |
| Creator video "How to Protect Your CPA and ROAS From Google's August 17 Bidding Change" [S] | From August 17, budget-limited campaigns that beat their targets will drift back toward the set targets unless the targets are reset. | Compare a budget-limited campaign's actual CPA or ROAS against its target for the weeks before and after the date, using the Bid Strategy Report over at least 2 conversion cycles. | The source states no year. Google's pages describe a change of this kind from 17 August 2026 [M] (section 2.3); the creator's account of it stays a claim to test. |

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google advisor assistant answer [A] | Smart Bidding applies new targets immediately, so changing them gradually avoids sudden auction swings. | Change a target in two steps of equal size on a comparable campaign and compare day-to-day volatility with a single large step. | Consistent with the platform saying targets may be changed freely but large changes have similarly large effects, and that target ROAS should be lowered gradually for volume. |
| Google advisor assistant answer [A] | Use the conversions by conversion time columns to judge day-to-day volume without waiting for backfill. | Compare daily totals in both column types for a week and see how much they differ. | No platform page found here describes these columns; the platform says only to wait at least 5 days before backfilling. |

Sources: F1042, F1043, F1035, F1036, F915, F911, F990, F2283

#### Manual bidding
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Creator video "Broad Match Keywords: When to Use and When to Avoid" [S] | Broad match should not be used with manual CPC or Maximize Clicks because those strategies do not use Google AI Smart Bidding. | Run the same broad keywords under Manual CPC and a conversion-based strategy and compare the search terms report and CPA. | No platform page found here makes this claim; the platform pages say only that Maximize clicks and Manual CPC are not Smart Bidding conversion strategies. |
| Google advisor assistant answer [A] | Enhanced CPC can no longer be selected for new Search and Display campaigns; legacy ECPC campaigns now run on Manual CPC or Smart Bidding. | Check the bid strategy of a formerly ECPC campaign in the account. | Partly consistent: the platform says legacy campaigns now effectively use Manual CPC and does not mention conversion to Smart Bidding. |

Sources: F1175, F1174, F1129, F1130

#### Seasonality adjustments and data exclusions
Answers from Google's AI advisor (not an official page, undated). Treat them as claims to check against the help pages.

| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google advisor [A] | A conversion is reported on the date of the original click, not the date it happened | Compare a conversion's date in the report with its click date | Same as the official pages, which say phone call conversions are attributed to the click date and that exclusions apply to clicks |
| Google advisor [A] | Enter the expected percentage rise, for example +40%, for specific dates | Create an adjustment and check the stored value | Consistent with the +50% example |
| Google advisor [A] | The adjustment raises bids at event start and reverts automatically after the window, with no manual reset | Watch bids and effective target after the end date | Not stated in this form; the official pages say prior performance returns afterwards |
| Google advisor [A] | Suits events of one to seven days, such as flash sales | Match to event length | Consistent with 1-7 days |
| Google advisor [A] | A data exclusion keeps outage clicks and conversions out of model training so false drops do not reduce future bids; apply right after finding tag failures, broken checkout, outages or corrupted offline uploads | Check change history and bid levels after a known outage | Partly consistent; the official pages describe outages and upload issues |
| Google advisor [A] | Never use exclusions to hide real low-demand days, seasonal dips or sales periods | Compare excluded dates with true demand | Consistent with using exclusions for data problems; sales belong to seasonality adjustments |

Sources: F1399, F1449, F1450, F1451, F1452, F1453, F1454, F1455

#### Budget changes and learning (AI-assistant answers)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| Google advisor assistant answer (not a help page) | Full metric stabilization after learning typically takes one to two conversion cycles, even though the learning label clears within a week | Note the date the label clears, then track CPA daily for two conversion cycles (conversion cycle = typical time from click to conversion in your account) before judging | Partly consistent with help pages saying 7–14 days to efficiency and up to 2 weeks to stabilize |
| Google advisor assistant answer (not a help page) | Wait at least one to two conversion cycles, typically one to two weeks, between target or budget changes | Log every change date; make the next change only after that gap | Partly consistent with the help page advice of once every 1–2 weeks |

Sources: F1889, F1890, F1826, F1829, F1888

#### Setting first targets (creator video)
| Who and when | Claim | How to test it | Relation to the platform's statements |
|---|---|---|---|
| A creator video on a Smart Bidding update (before August 17), claim relayed by a notebook tool test | Review 30 days of performance and set targets 10% to 15% below actual performance | Split a campaign (experiment) with one arm at actual CPA or ROAS and one arm 10–15% tighter; compare conversion volume and efficiency over 4+ weeks | The platform's help pages support using your own recent results as the starting point; the specific 10–15% figure is not on a help page found here |

Sources: F2281

## 5. What is not known

- Which prediction model Smart Bidding uses, in the sources we read: Google's papers describe click and conversion prediction for the systems they name (search ads in 2013 and 2022, app-install ads in 2021), not Smart Bidding by name. Sources: F2307, F2308.
- No platform page found gives one canonical table of all Smart Bidding strategies with their data requirements; the table above is assembled from names on separate pages.
- The platform's pages disagree on strategy availability: one says availability depends on the campaign type or ad group, another says all bidding strategies are compatible with all campaign types. Section 2.1 follows the first.
- The platform's pages do not state the minimum conversion volume for each strategy and campaign type; they say only that it varies. They give 50 conversions for foundational learning, and 50 per week and 15 days for Target ROAS.
- No help page defines "conversion cycle" precisely; the pages say 1 to 2 cycles without giving a length.
- The four causes of a Limited bid strategy status are named as "4 factors"; the pages found list inventory, bid limits, budget and strategy type as remedies. The exact link between each cause and remedy is partly inferred.
- Whether the Learning status clears in 3 to 4 days (AI assistant answer) is unconfirmed by any help page.
- Whether seasonality adjustments are excluded after 7 days (help pages) or 14 days (AI assistant answer) is a disagreement; a help page states that seasonality adjustments should only be used for events shorter than 14 days [M] ([source](https://support.google.com/google-ads/answer/13505586?hl=en)), while the other help pages' 7 days is used here and the difference is not resolved.
- The 14-day evaluation hold that a creator video ties to the August 17 change is unverified; Google's page says to wait 1 to 2 conversion cycles before judging [M] ([source](https://support.google.com/google-ads/answer/17125145?hl=en)).
- Whether conversion tracking is strictly required for Maximize conversions: the platform's help pages disagree (some say it must be set up first, others say it is not required but encouraged).
- Which campaign types the "$100 daily budget" minimum applies to is not stated on the pages found, and no page found gives a minimum for Maximize conversion value alone.
- A platform page states that if a Target CPA is too low or a Target ROAS too high, targets should be adjusted to within 15% of actual historical performance [M] ([source](https://support.google.com/google-ads/answer/13826584?hl=en)); no platform page found gives a numerical threshold at which a target is "too low" or "too high", nor a deviation after which a strategy should be changed.
- A platform page states that Maximize conversions tries to spend your full average daily budget [M] ([source](https://support.google.com/google-ads/answer/7381968?hl=en)), so spend can rise significantly if you spend much less now; no platform page found says how much spend increase to expect when a low-spending campaign moves to Maximize conversions.
- Whether Demand Gen channel prioritization is available to every account (described as rolling out) is not confirmed.
- No platform page found gives a single minimum conversion count for Target CPA on Search; the only figures are for local campaigns (more than 15 leads a month), Demand Gen, App, and the general 30-conversion measurement guidance.
- Google's pages disagree on how long to report values before Target ROAS (3 weeks or 1 to 2 cycles versus 4 weeks or 3 cycles); the longer period is the safer choice.
- Two help pages disagree about tCPA in App campaigns: one lists tCPA as available for installs and engagement campaigns, another says App campaigns on tCPA are not currently supported.
- A page on setting a target CPA says a CPA above $200 shows a warning and that you are charged the higher CPA amount you set; the exact meaning and the campaign types it applies to are not clear from the page.
- The exact bidding formula, the size of the effect of the August 17, 2026 limited-by-budget update, and the length of the learning period are not published.
- The margin-based Target ROAS calculator is only a reported test as of October 2026.
- The budget multiple for Target CPA differs by campaign type (10 times for Demand Gen and the general guidance, 15 times for App engagement and one other page); no page found states a multiple for standard Search campaigns beyond the general 10 times.
- How a shared budget distributes spend among its campaigns day by day (which campaign gets priority, how it paces): no page found says. Only the effect on heavy-up setups is stated.
- How the device and location bid adjustments "behave differently" when combined with other adjustments: a platform page states that multiple adjustments that apply to the same location are not combined and the most specific one is used [M] ([source](https://support.google.com/google-ads/answer/2732132?hl=en)); how device adjustments combine is not stated in the pages used.
- Hotel campaigns: one page says bid adjustments combine with every hotel strategy, another lists only commission, Target ROAS, ECPC and CPC. The pages disagree and were not reconciled.
- The size of a "relaxed" first target (how much lower a ROAS or higher a CPA): no percentage is published.
- The period over which the conversion-volume accuracy table counts conversions, and the reaction speed for the 50 and 100 conversion rows: not stated.
- Which learning-reset rule applies to a given Search campaign when budgets change: the Smart Bidding status page, the Demand Gen troubleshooting page (72 hours, 5 to 7 days or 50 conversions), the experiment guide (over 20%) and the Learning Phase page (7 to 14 days) give different statements for different contexts.
- The ad schedule bid adjustment range and its exact behavior under manual bidding: not found in the pages used.
- Seasonality adjustments: a platform page states that all Maximize conversions bid strategies are compatible with them [M] ([source](https://support.google.com/google-ads/answer/16550675?hl=en)), and another that they are currently available for Search, Standard Shopping and Display campaigns using Target ROAS or Target CPA, and for Performance Max and App (beta) campaigns with any bid strategy [M] ([source](https://support.google.com/google-ads/answer/9352512?hl=en)); how large an adjustment is allowed beyond the +50% example is not stated in the pages found.
- No platform page found says how a seasonality adjustment and Promotion Mode interact when both cover the same days.
- Data exclusions: the pages give both "catch it within one week" and "not older than 14 days (Search and Display) or 60 days (Shopping)"; no page reconciles them. "A few days" to stabilize is stated with no number.
- Value-based bidding wait time: the platform's pages disagree (3 weeks or 1-2 cycles versus 4 weeks or 3 cycles); the longer one is the safe choice.
- Value rules: pages disagree on supported campaign types (Hotel listed on some; Travel both listed and excluded).
- Exploration: the 15-20% and 30% target-step guidance is not reconciled, and one page calls the feature a beta while another calls it generally available.
- Promotion Mode: open beta; reporting is rolling out; effects on learning are not described.
- Which campaign types support a campaign total budget differs by page. One lists Demand Gen, Search, Standard Shopping, Performance Max and YouTube, with a longest duration of 90 days for Search, Standard Shopping and Performance Max and one year for Demand Gen and YouTube [M] ([source](https://support.google.com/google-ads/answer/15137812?hl=en)). Another says the feature is designed for Search, Shopping and Performance Max, for 3 to 90 days [M] ([source](https://support.google.com/google-ads/answer/10487143?hl=en)).
- Why help pages disagree on step sizes for changes (20% with a week gap; 5–10% and no more than 15% a week; once per 1–2 weeks): no page found says which governs when they conflict.
- Whether the 80% healthy-spend rule and the 30% headroom rule describe the same threshold for all campaign types: they come from different pages with different contexts.
- The June 2026 bidding label change needs no action in your account, and Google's page says what was relabelled: Target CPA and Target ROAS became standalone labels for what was "Maximize conversions with a Target CPA" and "Maximize conversion value with a Target ROAS", with the same behavior [M] (F2295, F2297). What the pages do not say is the date by which every surface (API, Editor, mobile app) shows the new names.

**Bidding for Demand Gen and Display (2.12):**

- Platform pages state that Demand Gen bid strategy choices are Maximize conversion value, Target ROAS, Maximize Conversions, Target CPA and Maximize Clicks [M] ([source](https://support.google.com/google-ads/answer/13695389?hl=en)), and another page also lists Target CPC and value-based bidding [M] ([source](https://support.google.com/google-ads/answer/14509385?hl=en)); the minimums for these strategies are not given in these pages.
- A page lists thresholds for "Demand Gen eligibility" (at least 50 conversions with value in the past 35 days, including 10 in the past 7 days, or at least 100 across all Demand Gen campaigns in 35 days); a platform page states these thresholds apply to Target ROAS for a Demand Gen campaign [M] ([source](https://support.google.com/google-ads/answer/6268637?hl=en)).
- Pay for viewable impressions is in beta; terms come from a Google account representative.
- No page found gives a full rule for combining Display Expansion budget share with Search bids.

## 6. Check yourself

1. A shop has tracked purchases for months but gives every purchase the same value. It switches to Maximize conversion value and expects the system to favor big orders. Will it?
   **Answer:** No. If every conversion carries the same value, Maximize conversion value behaves much like Maximize conversions and cannot tell the better sales apart. Value strategies need real, differing values, and Target ROAS needs at least two different non-zero values.

2. Your campaign spent $6,000 over 30 days (before the conversion delay window) and recorded 120 conversions. How do you set a first Target CPA, and why not the lowest figure you would love?
   **Answer:** Actual CPA is $6,000 / 120 = $50, so a relaxed first target sits near or slightly above it, for example $55 as an illustration. A target far below what the account achieves makes bids so low that few auctions are won and volume falls.

3. A campaign has historical ROAS of 500%. Where should the first Target ROAS be set?
   **Answer:** At or below historical ROAS, never above it. Google's example is 400% for a campaign achieving 500%, about 20% below. A target set too high may limit traffic and total conversion value.

4. You add a +30% location bid adjustment to a campaign that uses Target ROAS. What happens?
   **Answer:** Nothing useful. Manual bid adjustments are not used with Smart Bidding, and location bid modifiers have no effect. The one exception is a device -100%. Smart Bidding already weighs signals such as device, location and time.

5. A $1.00 bid has a +20% adjustment for California and -50% for Saturday. What is the bid for a Saturday search from California?
   **Answer:** Adjustments are multiplied, not added: $1.00 x 1.20 x 0.50 = $0.60. Adding the percentages (-30%) would give the wrong answer.

6. A website's tracking tag was broken from October 15 to October 18, and conversions usually arrive 5 days after the click. What dates go into the data exclusion, and why not just the broken days?
   **Answer:** October 10 to October 18. The exclusion applies to clicks, not to the day the conversion was recorded, so it must reach back by the conversion delay to cover clicks whose conversions went missing.

7. A 3-day sale is coming and you expect the conversion rate to rise by half. Which tool fits, and what do you enter?
   **Answer:** A seasonality adjustment, set before the event, with the dates and a conversion rate adjustment of about +50%. The conversion rate really will change for a short time, so this is not a data problem. It takes a conversion-rate estimate and does not change the budget.

8. An average daily budget of $50 spends $97 on Wednesday. Is something wrong, and what is the most you can be billed in a 30.4-day month?
   **Answer:** Nothing is wrong. A day can reach 2 times the average, so the daily spending limit is $100. The monthly spending limit is $50 x 30.4 = $1,520, and you are never billed above it. If an ad schedule left 15 or fewer active days, the most would be $50 x 2 x that number of days [I].

9. Most conversions arrive about 10 days after the click. You raised a Target CPA yesterday and CPA looks worse. What should you do?
   **Answer:** Wait. The bidder reacts at once but needs 1 to 2 conversion cycles to reach the new level, and recent days are under-reported while conversions arrive late. Evaluate over 2 conversion cycles or 2 weeks, whichever is longer, and avoid several changes within one cycle.

10. When should you pick a campaign total budget instead of an average daily budget?
    **Answer:** When the campaign has a fixed flight with a fixed approved spend and known start and end dates. It is spent evenly over the flight and billing is capped at the total. It cannot be shared across campaigns and has no extra daily budget option.

## 7. Connects to

- [01 — System model](01-system-model.md): Ad Rank, max CPC, the daily budget with its 2 times limit, and the Learning status are the basis of every bidding and budget rule here.
- [02 — Signals](02-signals.md): the signals Smart Bidding uses at auction time are why manual adjustments mostly stop mattering.
- [03 — Campaign structure](03-campaign-structure.md): campaign type decides which strategies, portfolios and shared budgets you can use, and fewer, larger campaigns give the bidder more data.
- [10 — Measurement](10-measurement.md): conversion tracking, primary and secondary actions, values and conversion delay decide what the bidder learns from.
- [11 — Diagnostics](11-diagnostics.md): bid strategy status, Limited by budget and simulators are the tools for finding out why a campaign is not performing.

## 8. Changelog

What changed in this module after its first check, newest first.

| Date | What changed | Where |
|---|---|---|
| 2026-12-17 | Card G-07: the Smart Bidding overview explained the auction-time bid but not what Google has published about the prediction behind it. Added what Google's papers (2013, 2021, 2022) and its March 2023 Think with Google article say, and that none of the papers names Smart Bidding, in 2.1 and in section 5 | 2.1, 5 |
| 2026-12-17 | Card G-05: the lines that built Target CPA and Target ROAS on top of Maximize conversions and Maximize conversion value now carry the June 2026 labels. Target CPA and Target ROAS are standalone options with the same behavior, and the old labels appear during the transition | 2.2, 2.3 |
| 2026-12-17 | Card G-05: the open question on what the June 2026 label change relabelled is answered by Google's page, and the entry now says so | 5 |
| 2026-12-17 | Card G-05: the shortcuts "bid is about the target times the predicted chance" and "about predicted value divided by the target ratio" are now called floors when only the target limits spending (a binding budget can push the bid below them). The research model's multiplier is at least the target in that case, and the toy auctions of the maths page give a multiplier of twice the target. Both stay our own reasoning, not Google's formula | 2.3, 2.4 |
| 2026-12-17 | Card G-05: the hotel Enhanced CPC line said hotel campaigns still have it. Google's hotel page does describe it for Manual CPC or CPC% hotel campaigns, and the same page says Hotel campaigns migrate to Search campaigns for Travel starting Q4 2026, where it is not available. Both statements are now given | 2.6 |
| 2026-12-17 | Gave one figure (700 ad clicks over 7 days) as the consent mode modelling threshold. Google words it two ways; the second (100 clicks per day, basic consent mode only) is added | 2.2 |
| 2026-12-17 | Card G-04: the conversion-volume table now carries Google's own column header ("conversions in ad group or time period") and the reaction-time labels Medium and Fast, which were marked not stated. The page does state the unit, so the line saying it does not is removed. The 40-conversions example mixed two rows of the table; it now says the table has no row for 40 and gives the count-noise figures computed by script. The line that the Learning label shows until the algorithm has enough data now says it comes from the Demand Gen page and that the bid strategy page caps it at 7 days. The initial ramp-up line now gives the volume-dependent learning period | 2.1, 2.5 |
| 2026-12-17 | Said that from 1 June 2026 pacing tries to spend up to the monthly figure on a reduced schedule. Pacing aims at 30.4 times the daily budget; with 15 days or fewer the daily limit holds spend lower. Google's $100, 10-day example added | 2.11 |
| 2026-12-16 | Added the June 2026 rule for ad schedules that turn off whole days beside the 30.4 monthly limit | 2.11, 2.12, 6 |
| 2026-12-16 | Sub-section 2.12 sat after section 5; moved back into section 2. Their "not known" bullets stay in section 5 under the sub-section name. The move reworded nothing | 2.12, 5 |
| 2026-12-16 | Lines that named Enhanced CPC as current now say it ended for Search and Display in March 2025; hotel campaigns still have it | 2.1, 2.3, 2.6 |
| 2026-12-16 | The rule that lowering a budget stops ads for the rest of that day comes from the pay-for-conversions page, so it is now limited to Display pay for conversions | 2.7 |
| 2026-12-16 | The 17 August 2026 change was called unverified in places; Google's pages document it. The 14-day hold that a creator ties to it is still unverified | 4, 5 |
| 2026-12-16 | Removed two stale unknowns: Google's example shows the exploration tolerance is relative, and two pages list which campaigns take a total budget, not identically | 5 |
| 2026-12-16 | Removed a writer's note about "the next sections" | 5 |
