# 04 — Bidding and budget: how you tell the system what to pay and how much to spend

Verified on: 2026-11-30 · Updated on: 2026-12-05 from later platform pages (sections 2.2, 2.3, 2.5, 2.6, 2.8, 2.9, 2.11 to 2.14, 3, 4, 5 and 6; what changed is in section 8) · Corrected on: 2026-12-15 (sections 2.9 and 5.1, the Variance Reduction System wording; see section 8) · Tags: see [README](README.md#evidence-tags)

**Where this sits:** This module follows [01-system-model](01-system-model.md). That module explains how one ad is chosen in one auction; this one covers the two inputs the advertiser controls most directly, the price attached to a result (the bid and its strategy) and the money available (the budget), and how they behave over days and weeks.
**Read first:** [00-foundations](00-foundations.md) (objectives, hierarchy, cost per result), [01-system-model](01-system-model.md) (auction, total value, pacing, daily flexibility, the learning phase), [02-signals](02-signals.md) (how conversion events and their values are sent), [10-measurement](10-measurement.md) (attribution settings and windows), [03-campaign-structure](03-campaign-structure.md) (campaign, ad set, Advantage+ campaign budget).
**After this you can:**
- Say what each of the five bid strategies tells the system, pick one from your situation, and choose a first number for a cost per result goal, a return-on-spend (ROAS) goal or a bid cap with the arithmetic shown.
- Work out from a budget and a cost per result how many ad sets can reach the learning threshold, and what the minimum daily budget of an ad set is.
- Explain the difference between a daily and a lifetime budget, between a campaign budget and an ad set budget, and what budget sharing, spend limits, budget scheduling and ad scheduling each change.
- Decide whether a budget or bid change is likely to be a significant edit, and describe what Meta says about scaling and what no source measures.
- Judge a claim about bid strategies, value rules, incremental attribution or benchmarks by its source, sample and method rather than by how confident it sounds.

## 1. The idea in plain words

Every time Meta decides which ad to show, it needs to know how much a result is worth to you. If you say nothing, it assumes the answer is "as much as it takes to spend your whole budget and collect as many results as possible". That is a reasonable default, but it has a cost: when the cheap opportunities run out, the system keeps buying more expensive ones, because you told it to spend. Most of this module is about telling the system something more specific.

You can give a number in three ways. You can name the average price you want to pay per result and let the system bid up and down around it. You can name the return you want per unit of money. Or you can put a ceiling on the bid itself, which is stricter and easily misunderstood, because the thing you cap is not the thing you pay.

The budget decides how many chances the system gets. A budget too small for the price of your result starves the system of examples, so it never learns well. A budget large relative to a tight price target leaves the system free to be selective, so it may spend less than you allowed. Spend does not arrive evenly either: the system spends more on days that look promising, within published limits, and the week is the unit held to your number.

Because the system learns from what it sees, changing a number often is itself a cost. A small nudge is usually harmless; a big jump can send an ad set back to the start of its learning. That is why advice about scaling is mostly about the size and spacing of changes, and why most of the figures you will see online about step sizes, budget floors and "the best" strategy are somebody's habit, not a measured rule.

Some tools act for you: rules that raise a budget when results are cheap, schedules that lift spend for a sale, and rules that pay more for some audiences. Each has documented limits.

### Key terms used in this module

Each term is given in plain words first, then precisely. Terms already defined in [01-system-model](01-system-model.md) (**auction**, **total value**, **estimated action rate**, **optimisation event**, **result**, **learning phase**, **significant edit**) are used here without repeating their definitions.

**Bid.** In plain words, the price you are willing to put on what you want. Precisely, the [**bid**](14-glossary.md#bid) is the amount you will pay for the desired outcome, set directly or through a bid strategy; the bid that wins may be lower than the maximum you set `[M]`. In the developer terms, bid_amount is the amount you will spend to acquire one event of the chosen optimisation goal `[M]`.

**Bid strategy.** In plain words, the instruction that says how the system should turn your goal into bids. Precisely, a [**bid strategy**](14-glossary.md#bid-strategy) is the ad set (or, with Advantage+ campaign budget, campaign) setting that controls how spend on the optimisation event is managed `[M]`. Meta groups the strategies into spend-based (highest volume, highest value), goal-based (cost per result goal, ROAS goal) and manual (bid cap) `[M]`.

**Cost control.** In plain words, any setting that limits how much you pay per result instead of leaving the price entirely to the system. Precisely, [**cost control**](14-glossary.md#cost-control) is the umbrella Meta's pages use for the strategies in which you enter an amount: cost per result goal, ROAS goal and bid cap `[M]`. (Highest volume and highest value need no amount.)

**Highest volume** (older name: lowest cost; application programming interface (API) value `LOWEST_COST_WITHOUT_CAP`). In plain words, "get me as many results as possible for this budget". Precisely, [**highest volume**](14-glossary.md#highest-volume) spends the full budget and does not control the cost per result, which can rise or fall with competition; it is the default when no cost control is entered `[M]`.

**Highest value** (API: value optimisation without a ROAS floor). In plain words, "get me the most purchase value for this budget". Precisely, [**highest value**](14-glossary.md#highest-value) spends the budget while bidding for the highest possible purchase values and needs conversion values to be sent `[M]`.

**Cost per result and cost per result goal** (older name: cost cap; API value `COST_CAP`). In plain words, the cost per result is what one result costs you on average, and the goal is the average you want. Precisely, cost per result is amount spent ÷ results under the ad set's attribution setting `[M]`; a [**cost per result goal**](14-glossary.md#cost-per-result-goal) tells the system to get as many results as possible while keeping the average cost per result around the amount entered, and Meta does not guarantee that the average will be met `[M]`.

**ROAS.** In plain words, how much purchase value you get back for each unit of money spent. Precisely, [**ROAS**](14-glossary.md#roas) (return on ad spend) is purchase conversion value ÷ amount spent; a ROAS of 1.100 means USD 110 back per USD 100 spent `[M]`.

**ROAS goal** (older name: minimum ROAS; API value `LOWEST_COST_WITH_MIN_ROAS`). In plain words, "keep my return around this number". Precisely, a [**ROAS goal**](14-glossary.md#roas-goal) tells the system to keep the average return on ad spend around the entered floor `[M]`.

**Min ROAS.** In plain words, the older name of the ROAS goal. Precisely, [**Min ROAS**](14-glossary.md#min-roas) is a floor for return on ad spend (purchase value divided by spend) that the system tries to keep on average `[M]`.

**Profile visit ad and multidestination ad.** In plain words, an ad that brings people to an Instagram profile or a Facebook Page, and an ad that can send the person who clicks to more than one place. Precisely, a [**profile visit ad**](14-glossary.md#profile-visit-ad) is an ad whose goal is to bring people to an Instagram profile or a Facebook Page rather than to a website; a [**multidestination ad**](14-glossary.md#multidestination-ad) is one ad that can send the person who clicks to more than one place, and Meta uses the word for profile visit ads (Instagram profile or Facebook Page) and for messaging ads (Messenger, WhatsApp or Instagram Direct) `[M]` (2.13).

**Bid cap** (API value `LOWEST_COST_WITH_BID_CAP`). In plain words, a ceiling on what the system may bid. Precisely, a [**bid cap**](14-glossary.md#bid-cap) is the highest bid the system may place in any auction; it limits the bid per estimated action, not the cost per result you end up paying `[M]`.

**Bid-constrained and budget-constrained.** In plain words, whether the price or the money is what holds delivery back. Precisely, Meta's troubleshooting pages describe an ad set as limited by its bid (the bid is too low to win enough auctions, shown by a "Bid limited" status) or by its budget (the budget is fully spent) `[M]`.

**Value optimisation.** In plain words, asking the system to find people likely to spend more, not just people likely to buy. Precisely, [**value optimisation**](14-glossary.md#value-optimisation) is the performance goal "Maximise value of conversions", in which delivery is optimised toward the sum of the `value` sent with conversion events; it needs a conversion event that sends value and currency and a minimum recent volume of events with different values `[M]`.

**Value rule.** In plain words, an instruction to bid more or less for people who match a description, such as a location or a device. Precisely, a [**value rule**](14-glossary.md#value-rule) raises or lowers the bid by a percentage for people matching up to four criteria (age, gender, location, operating system, device platform, audience label, placement, conversion location); rules are collected in a rule set saved on the ad account and attached to ad sets `[M]`. The older feature it replaces is called [**bid multipliers**](14-glossary.md#bid-multiplier).

**Attribution setting and incremental attribution.** In plain words, the rule for which conversions count as yours, and an alternative model that tries to count only the ones the ad caused. Precisely, the [**attribution setting**](14-glossary.md#attribution-setting) at ad set level tells Meta which conversions to count and optimise for, by how long after which kind of interaction they happened; [**incremental attribution**](14-glossary.md#incremental-attribution) is an attribution model chosen at ad set level that optimises delivery for conversions a model predicts the ad caused `[M]`. Windows and definitions are in [10-measurement](10-measurement.md).

**Daily budget.** In plain words, roughly what you are willing to spend per day. Precisely, the [**daily budget**](14-glossary.md#daily-budget) is the approximate amount to spend per day, averaged over the calendar week (Sunday to Saturday); spend on one day may reach up to 75% above it, but the week will not exceed seven times the daily budget `[M]`.

**Lifetime budget.** In plain words, the total you are willing to spend over the whole run. Precisely, a [**lifetime budget**](14-glossary.md#lifetime-budget) is the amount for the whole run of a campaign (with Advantage+ campaign budget) or an ad set, spread over the selected dates, with more spent on better days and less on weaker ones `[M]`.

**Advantage+ campaign budget and ad set budget.** In plain words, whether one pot of money is set for the whole campaign and shared out by the system, or each ad set gets its own. Precisely, with [**Advantage+ campaign budget**](14-glossary.md#advantage-campaign-budget) (developer pages: Advantage campaign budget; formerly campaign budget optimisation) the budget and one bid strategy are set at campaign level and Meta distributes the money across ad sets in real time; otherwise each ad set has its own [**ad set budget**](14-glossary.md#ad-set-budget) `[M]`.

**Ad set budget sharing.** In plain words, letting ad sets that have their own budgets lend each other a little money. Precisely, [**ad set budget sharing**](14-glossary.md#ad-set-budget-sharing) lets an ad set share up to 20% of its daily budget with other ad sets in the same campaign, for campaigns that do not use a campaign budget `[M]`.

**Spend limit and minimum spend target.** In plain words, a floor or ceiling on what one ad set may take from a campaign budget. Precisely, with Advantage+ campaign budget an ad set can carry a [**minimum spend target**](14-glossary.md#minimum-spend-target) (best effort, not a guarantee) and a maximum spend cap `[M]`. These are separate from the account spending limit and from Meta's own daily spending limit, which pause ads when reached `[M]`.

**Pacing** (see [01-system-model](01-system-model.md)). In plain words, deciding when to spend and how hard to bid. Precisely, [**pacing**](14-glossary.md#pacing) turns budget and goals into a bid for each impression and adjusts it continually; it has a budget aspect (spread spend over the schedule) and a bid aspect (adjust the bid auction by auction), which Meta says work as one process `[M]`. **Accelerated delivery** (API `no_pacing`) removes the pacing adjustment from the bid `[M]`.

**Budget scheduling and ad scheduling.** In plain words, one raises your budget for chosen high-demand periods, the other limits the hours the ads run. Precisely, [**budget scheduling**](14-glossary.md#budget-scheduling) adds a higher budget for defined periods and works only with daily budgets; [**ad scheduling**](14-glossary.md#ad-scheduling) controls the hours and days ads can run and works only with lifetime budgets `[M]`.

**Scaling.** In plain words, spending more while keeping results acceptable. Precisely, [**scaling**](14-glossary.md#scaling) means raising spend (and with it results) on a campaign or ad set; Meta publishes guidance on how to do it for goal-based strategies (gradually, after a stable period) but no step size `[M]`.

**Automated rule.** In plain words, a standing instruction that Meta carries out for you when a condition is met. Precisely, an [**automated rule**](14-glossary.md#automated-rule) is an account-level object with conditions and an action (turn off or on, notify, adjust budget, adjust a manual bid), checked on a schedule or, through the API, triggered by changes `[M]`.

## 2. Mechanics

### 2.1 What a bid is, and how a bid strategy turns a goal into bids

**What it is.** A bid is the price you put on the outcome you want. Two settings are easy to confuse. The **optimisation goal** (what you ask Meta to go and get, such as a purchase or a link click) sets the *unit* the price applies to; the **bid strategy** sets *how* the spend on that unit is controlled `[M]`. Meta's own example of the unit mattering: an app campaign with the same amount entered costs about USD 10 per 1,000 daily unique views if the goal is reach, but USD 10 per install if the goal is installs `[M]`. The actual cost per result is usually around or below the amount you enter, depending on the strategy `[M]`.

**Why the system behaves this way.** In each auction Meta works out an *effective bid* from three things: the bid strategy, the amount you entered and the probability that this person achieves the optimisation goal; an ad wins only when a result is likely within constraints such as your cost per result `[M]`. For the bid cap, Meta states the arithmetic: the bid per impression equals the bid per estimated action multiplied by the estimated action rate `[M]`. This is the same "bid × estimated action rate" term that appears in the auction formula in [01-system-model](01-system-model.md#22-the-auction-and-total-value). The consequence, step by step `[I]`: you enter one number per result; the system turns it into a different number per impression for each person, high for people it predicts will act and low for people it predicts will not; so a single entered amount never means "pay this much per impression".

**Formula and worked example `[I]`** (numbers invented to show the arithmetic; the estimated action rate is not displayed anywhere in Ads Manager).

| | Person X | Person Y |
|---|---|---|
| Amount the system is willing to pay per purchase (bid) | USD 40 | USD 40 |
| Estimated action rate for a purchase | 0.05% (0.0005) | 0.01% (0.0001) |
| Bid per impression = 40 × estimated action rate | USD 0.02 | USD 0.004 |
| Same figure per 1,000 impressions | USD 20 | USD 4 |

The same USD 40 becomes a USD 20-per-1,000-impressions bid for the likelier person and a USD 4-per-1,000 bid for the unlikelier one. In the auction each of these then competes with other ads' total values; a bid that is too low for the person's predicted rate simply loses. This is also why a bid or goal set below what the market needs does not make results cheaper: it makes the ad lose the auctions in which it would have found its results `[I]`.

**Three families of strategy.** Meta groups the strategies by what you control `[M]`:

- *Spend-based* (highest volume, highest value): you give no price; the system spends the budget and maximises results or value.
- *Goal-based* (cost per result goal, ROAS goal): you give an average target; the system raises and lowers bids around it.
- *Manual* (bid cap): you give a ceiling; the system never bids above it.

**Names and what each tells the system.** Use the Ads Manager name; the older name and the developer (API) value are given once.

| Ads Manager name | Older name | API value | What it tells the system |
|---|---|---|---|
| Highest volume | Lowest cost | `LOWEST_COST_WITHOUT_CAP` | Spend the budget and get as many results as possible; no cost control |
| Highest value | — | value optimisation with no ROAS floor | Spend the budget and get the highest total purchase value |
| Cost per result goal | Cost cap | `COST_CAP` | Get as many results as possible while keeping the *average* cost per result around the amount entered |
| ROAS goal | Minimum ROAS | `LOWEST_COST_WITH_MIN_ROAS` | Keep average return on ad spend around the entered floor |
| Bid cap | — | `LOWEST_COST_WITH_BID_CAP` | Never bid above the entered amount in any auction |

The Help Centre uses the first column as the user-facing names; the API values are developer enumerations `[M]`. The date of each rename is not stated in any source read for this knowledge base (section 5). A practitioner article updated on 2026-10-31 and Meta's AI assistant describe "cost per result goal" as the current name for cost cap `[P]` `[A]`; the 2022 creator thread and one sentence in Meta's pages disagree about which name is the newer one, which is why a cost control may appear under either name in older material.

**The key distinction.** A cost per result goal is an *average* target that Meta does not guarantee; a bid cap limits the *bid* in each auction, not the cost per result `[M]`. For controlling cost, Meta recommends the cost per result goal and not the bid cap `[M]`.

**Where you see it in Ads Manager.** In ad set creation, the Performance goal section holds the cost control. Entering an amount there selects Cost per result goal automatically; "Show more options" switches to bid cap; leaving the field empty uses highest volume `[M]`. With Advantage+ campaign budget, the bid strategy is chosen at campaign creation and the amount is entered in each ad set's Performance goal section (for a ROAS goal, the ROAS value per ad set) `[M]`.

**Requirements and combinations.**

- A cost per result goal requires the ad set performance goal "Maximise number of conversions"; a ROAS goal requires "Maximise value of conversions" and its eligibility (2.3); highest value needs a working Meta Pixel or software development kit (SDK) and the same eligibility `[M]`.
- A ROAS goal is entered as a number; 1.00 is break-even. The Help Centre gives the range as 0.001 to 1,000.00 and the developer reference as 0.01 to 1,000.0; check what Ads Manager accepts `[M]`.
- For iOS 14.5+ audiences, Meta's Help Centre recommends that cost per result goal and ROAS goal ad sets run at least three full days, and the developer page makes three days a requirement for `COST_CAP` and `LOWEST_COST_WITH_MIN_ROAS` `[M]`.
- Developer requirements for a cost cap: billing event `IMPRESSIONS`, standard pacing, and a compatible optimisation goal. A bid cap is not an option for the legacy Advantage+ shopping campaigns; the developer pages list it only for campaigns with Advantage+ campaign budget `[M]`.
- With Advantage+ campaign budget, one bid strategy applies to the whole campaign, so strategies cannot be mixed across ad sets. A ROAS-goal strategy cannot be switched after creation; switching between cost cap and bid cap is allowed with a separate amount per ad set; under automatic bidding all ad sets must share one optimisation goal, which cannot be edited once running; a campaign with more than 70 ad sets cannot change its bid strategy or turn the campaign budget off `[M]`.
- An ad's own bid amount was removed on 2024-03-11; the ad set's amount is the source of truth `[M]`.

**Decision it drives.** Whether you want the system to maximise something without a price (volume or value), to hold an average (cost or return), or to stay under a ceiling (bid cap); and at which level (ad set or campaign) the choice is made.

**Common mistakes.** Treating the entered number as a limit on cost per result (only the bid cap limits anything, and it limits the bid); treating the cost per result goal as a guarantee; entering a goal tighter than the market allows and reading the resulting drop in spend as "efficiency".

Sources: F1–F25; F26–F41; F42–F45.

### 2.2 The five bid strategies, one by one

#### 2.2.1 Highest volume

**What it is.** The default strategy. It aims to get the most results possible from the budget and does not optimise for cost per acquisition (CPA), so the cost per result can rise or fall with competition `[M]`.

**Why it behaves this way.** The system spends the full budget and has no price to hold, so when the cheapest opportunities are used it keeps buying dearer ones; Meta says costs can rise as cheap opportunities run out or as the budget rises `[M]`. That follows directly from "spend everything, maximise count" `[I]`.

**Where.** Leave the cost-control field empty in the Performance goal section `[M]`.

**When Meta recommends it.** When you want the full budget spent and the most results, and have no CPA or ROAS target `[M]`. It is also the strategy Meta recommends to start with when you have no cost history: run it for at least two weeks, then use the cost per result it reports as the starting point for a cost per result goal (2.2.6) `[M]`.

**Mistakes.** Expecting a stable cost per result; assuming it protects you when acquisition costs spike (it does not, because it has no cost control).

Sources: F2, F46, F4, F13, F18, F19, F47.

#### 2.2.2 Highest value

**What it is.** Spends the budget while bidding for the highest possible purchase values; it needs value optimisation (2.3) and tries to spend the full budget by the end of the ad set's schedule `[M]`.

**Why.** It is the volume strategy applied to value: the unit being maximised is the sum of purchase values, so an expensive order counts for more than a cheap one `[I]`.

**When Meta recommends it.** When full spend matters most and the products have different values; Meta says it works best when product values differ `[M]`. With the optimisation goal VALUE the developer value `LOWEST_COST_WITHOUT_CAP` shows up in Ads Manager as "Highest value" `[M]`.

**Mistakes.** Using it without a good spread of values sent by the Pixel or SDK; expecting a particular return (use a ROAS goal for that).

Sources: F48–F53, F18; F40.

#### 2.2.3 Cost per result goal

**What it is.** A target average cost per optimisation event (for example cost per purchase or per lead), designed to scale conversions with a cost guardrail. The system dynamically raises or lowers its bid per auction and keeps the weekly average near the goal over the campaign's life `[M]`.

**Why it behaves this way.** Because the bid per impression is the goal multiplied by the estimated action rate (2.1), the goal sets the average price the system is willing to pay per result. In a competitive market the person-by-person prices that would meet your goal may lose too many auctions, and then the system spends less than the full budget to protect the target; Meta says exactly this, and that adherence to the goal is not guaranteed `[M]`. In steps `[I]`: a goal below what the market charges for your kind of customer → bids lose → fewer impressions → fewer results and less spend, not cheaper results.

**Starting value.** Meta's rule: enter 10–20% above the average cost per result of the last 30 days; Meta's own example: a USD 20 average gives a USD 22 goal `[M]`. With no history, run highest volume for at least two weeks first `[M]`. Meta's alternative wording: start from the cost per purchase that keeps you profitable on average, and raise it if the system predicts zero conversions `[M]`.

**Worked example: choosing the number `[I]`** (arithmetic on invented numbers, using Meta's rule). In the last 30 days an ad set spent USD 6,000 and recorded 200 purchases under its attribution setting. Average cost per purchase = 6,000 ÷ 200 = USD 30. Meta's 10–20% above gives a goal between 30 × 1.10 = USD 33 and 30 × 1.20 = USD 36.

**Worked example: why one bad day is not a failed goal `[I]`.** Goal USD 40. The ad set spends USD 100 a day for a week and records 3, 2, 4, 1, 3, 2 and 2 purchases. The daily costs per purchase are USD 33.33, 50, 25, 100, 33.33, 50 and 50. The weekly figure is 700 ÷ 17 = USD 41.18, about 3% above the goal. Meta says to judge goal-based strategies on weekly averages and to wait at least seven days after any adjustment before re-evaluating `[M]`.

**Volume Meta says it needs.** At least 50 to 100 or more conversions a week per ad set for cost per result and ROAS goals to work best; below that Meta suggests broadening the audience, raising the budget or raising the goal `[M]`.

**Where.** Ad set → Performance goal → cost per result goal field; "Cost per result" and "Amount spent" columns show the outcome; the Delivery column shows whether the ad set is learning or "Bid limited" `[M]`.

**Decision it drives.** Whether to accept a lower volume in return for a cost guardrail, and the size of the guardrail. The goal is a trade: tighter goal, lower volume `[I]`.

**Mistakes.** Setting the goal to the business target rather than to what the account currently achieves (Meta's rule is relative to the last 30 days); changing it daily; reading unspent budget as an error rather than as the strategy protecting the goal; leaving a goal on an ad set that cannot reach 50 results a week.

**A data condition before you set a cost cap.**

**What Meta's page on editing and learning adds.** Before you use the cost per optimisation event as the basis of a cost cap, wait until the ad set has about 50 optimisation events since its last significant edit `[M]`.

**Why this makes sense `[I]`.** A cost per event is spend divided by events. With few events, one extra event moves the average a lot. Take USD 200 spent. With 5 events the average is 200 ÷ 5 = USD 40; one more event gives 200 ÷ 6 = USD 33.33, a change of 17%. With USD 1,000 spent and 50 events the average is USD 20; one more event gives 1,000 ÷ 51 = USD 19.61, a change of 2%. A cap copied from a 5-event average can therefore sit far from the cost the ad set will really have.

**What to do differently.** Check the event count in the ad set since the last significant edit (2.8) before you copy its cost per result into a cap. If the count is below about 50, either wait or use the 30-day account average (2.2.3).

Sources: F54–F56, F3, F46, F57–F64, F47, F65–F68; F69; F617–F620, F631–F633, F670–F674.

#### 2.2.4 ROAS goal

**What it is.** A target average return on ad spend. ROAS is purchase value ÷ spend, so 1.100 means USD 110 of purchase value for every USD 100 spent. The goal is entered as a number `[M]`.

**Why.** The system bids more for impressions it predicts will lead to larger or likelier purchases and less otherwise, to keep the average value-per-spend near the floor. Like the cost per result goal, it prioritises staying near the target over spending the whole budget in a competitive market, so it may spend less than the budget `[M]`.

**Starting value.** Meta's rule: 10–20% below the average ROAS of the account's history (an average of 1 gives 0.8 to 0.9), based on a ROAS column and the attribution window you use for reporting; with no history, run highest value for at least two weeks and use the ROAS it gives `[M]`.

**Worked example `[I]`.** Last 30 days: USD 9,000 spent, USD 27,000 of purchase conversion value. ROAS = 27,000 ÷ 9,000 = 3.00. Meta's rule gives a goal between 3.00 × 0.80 = 2.40 and 3.00 × 0.90 = 2.70. A goal of 2.50 means: for each USD 100 spent the system tries to keep about USD 250 of purchase value. A week at USD 700 spend and USD 1,610 of value is 1,610 ÷ 700 = 2.30, below the goal; as with the cost goal, Meta does not guarantee adherence and says to judge on the weekly average.

**What the goal should relate to `[I]`.** The break-even ROAS is 1 ÷ gross margin: at a 60% gross margin every USD 1 of revenue leaves USD 0.60, so USD 1.67 of revenue per USD 1 of ad spend is needed to cover the ad spend. Ignoring any later purchases by the same customer, a goal below break-even is a deliberate loss `[I]`. (One practitioner gives the same formula; section 3.)

**Requirements.** Maximise value of conversions, value optimisation eligibility (2.3), purchase value sent with each event. Because the strategy optimises the values it receives, wrong values steer it wrongly `[I]`.

**Mistakes.** Setting a goal above the account's recent average and reading the resulting delivery stall as the market's fault; changing the attribution setting after calibrating (results and purchase value are counted under that setting, so the same goal then means something else `[I]`; 2.5); leaving the goal unchanged after the account's average order value (AOV) or margin changes.

Sources: F6, F7, F70, F12, F71, F53, F60, F72, F73, F24, F25; F41, F74; F75.

#### 2.2.5 Bid cap

**What it is.** The most the system may bid in any auction. It is a *manual* strategy: the bid is the cap, not a dynamic value around a target. It is not a cost cap: the cap is the most you will pay to enter the auction, and the cost per optimisation event that Ads Manager reports is usually below the bid `[M]`.

**Why.** The cap applies to the bid per estimated action; per impression the system bids the cap multiplied by the estimated action rate (2.1), and it may bid lower than the cap when bidding at the cap would spend the budget too fast `[M]`. So the cap does not set an upper limit on cost per result; it sets an upper limit on what the system will pay for one predicted action `[I]`.

**Worked example `[I]`, building on Meta's own case.** Meta describes a skin care brand that treated conversions above USD 40 as losses and tested a USD 50 bid cap; the cap cut the days with conversions above USD 40 without cutting spend much `[M]`. With that cap, the most the system will bid per impression is: for a person with an estimated action rate of 0.10%, 50 × 0.001 = USD 0.05; for 0.02%, 50 × 0.0002 = USD 0.01. It will bid more for the likelier person but never more than USD 50 per predicted action. Because the winner usually pays less than its maximum (2.5 of 01), the cost per purchase is usually below USD 50. If the cap is low relative to competition, the ad loses most auctions and delivery stalls; Meta says delivery can stall if the cap is too tight `[M]`.

**Meta's advice.** Use a bid cap only when you understand predicted conversion rates and can calculate a bid that does not constrain delivery; to control cost, use a cost per result goal instead `[M]`. Meta gives no rule for the first number beyond starting from your historical cost per optimisation event; practitioner formulas are in sections 3 and 4.

**Where.** Ad set → Performance goal → "Show more options" → bid cap; or the campaign's bid strategy with Advantage+ campaign budget `[M]`. A low cap shows as a "Bid limited" status `[M]`.

**Mistakes.** Reading the cap as a ceiling on cost per result; setting it with no headroom above the most you could pay per result (Meta's own example uses a cap of USD 50 against a loss threshold of USD 40); comparing it to a cost per result goal without noting that one limits the bid and the other steers an average.

Sources: F9–F11, F76, F14–F17, F19, F65, F68; F34, F38.

#### 2.2.6 Choosing and sequencing

**Meta's recommendations `[M]`.**

| Situation | Strategy | What to expect |
|---|---|---|
| No CPA or ROAS target; want the full budget spent and the most results | Highest volume | Cost per result floats with the auction |
| Want the full budget spent and the most purchase value; product values differ | Highest value | Value maximised; no return floor |
| Want to control cost per result | Cost per result goal | May spend less than the budget in a competitive market; average target, not a guarantee |
| Want to keep a specific return | ROAS goal | Same caveat |
| You understand predicted conversion rates and can calculate a non-constraining bid | Bid cap | Strict ceiling; may win few auctions |

**Sequence `[M]`.** Start with highest volume (or highest value) for at least two weeks to build cost history, then add a cost per result or ROAS goal starting from the results. Change bids no more often than weekly; judge goal-based campaigns on weekly averages; run at least three weeks before scaling a goal-based campaign `[M]`.

**Which strategies cross-channel conversion optimisation accepts.** Cross-channel conversion optimisation (module 03, section 2.9) lets one campaign optimise conversions that happen on a website and in an app. The developer page says that with or without Advantage+ campaign budget it supports only two bid strategies, `LOWEST_COST_WITHOUT_CAP` (highest volume) and `LOWEST_COST_WITH_BID_CAP` (bid cap) `[M]`. The cost cap and the ROAS goal are therefore not listed for it. The page adds that it works only with the sales (conversions) objective, with the optimisation goal `OFFSITE_CONVERSIONS`, and billing on impressions; it is not available on Audience Network, Messenger, Facebook Instant Articles or Placement Asset Customization `[M]`. Practical effect: if you plan a ROAS floor, you cannot combine it with this setup, as far as the page shows `[I]`.

**Bid strategy values on destination-specific ad types.** The developer pages for click to Instagram, multidestination messaging and profile visit ads each list the same three allowed values: `LOWEST_COST_WITHOUT_CAP`, `LOWEST_COST_WITH_BID_CAP` and `COST_CAP`, and say `bid_amount` is required for the bid cap and the cost cap `[M]`. The ROAS goal value is not on those lists. Details are in 2.13.

**Creative testing and bid strategy.** One AI-assistant answer says creative testing works only with highest volume and does not support cost cap or bid cap. It is tabled in 4.2 as a claim to test, because no Meta page found says it `[A]`.

Sources: F52, F56, F11, F53, F73, F77, F13, F17, F47, F66, F78.

#### 2.2.7 Delivery problems and Meta's suggested fixes

When a cost-controlled ad set does not spend or does not hold its goal, Meta's Help Centre first asks you to diagnose whether the bid or the budget is the limit, and to troubleshoot at the level where the budget is set (campaign level with Advantage+ campaign budget, ad set level otherwise, then individual ads) `[M]`.

| What you see | Meta's reading | Meta's suggested first step |
|---|---|---|
| "Bid limited" status; budget not spent | The bid is too low | Increase or remove the bid control; broaden the audience; improve creative |
| A significant part of the weekly budget unspent | Bid-constrained | Cost per result goal: raise by 5–10% as a start. ROAS goal: lower by 5–10% |
| Underspending with cost per result above target | Too few results per ad set | Consolidate ad sets toward 50–100+ weekly conversions |
| Budget fully spent, cost or ROAS still good | Budget-constrained | Increase the budget and adjust the target after one week |
| Budget fully spent, cost per result well above target | Goal too loose | Lower the cost goal by 5–10% (ROAS well below target: raise the ROAS goal by 5–10%) |
| More budget adds no conversions | The goal limits delivery | Cost goal: raise it, update creative or expand the audience. ROAS goal: lower it, update creative or expand the audience |
| Warning that the ad set is predicted to get no goal conversions | The goal event is too rare for this setup | Choose a more common event (such as add to cart or landing page views); remove unneeded targeting narrowing; consolidate similar ad sets; consider broader targeting or automatic placements |

All the steps come from Meta's Help Centre `[M]`. Practitioners and creators report that choosing a more frequent event can lower the quality of what is delivered `[P]`; the mechanism is `[I]`: the system finds people likely to do the event you ask for, not the one you want (see [11-diagnostics](11-diagnostics.md)). For a maximise-conversions goal Meta says the goal conversion should happen about 50 times a week, and a conversion counts toward that only inside the chosen attribution setting: with 1-day click, a purchase three days after the click does not count `[M]`.

**Common mistakes.** Tightening and loosening in the same week; making a goal change and a budget change together (each is a separate test); ignoring that "spent less than the budget" is the designed behaviour of the goal-based strategies.

Sources: F8, F76, F79–F84, F67, F85–F91, F68, F92.

### 2.3 Value optimisation

**What it is.** Value optimisation is the performance goal "Maximise value of conversions". Instead of counting every result as equal, the system optimises toward the total of the values sent with the conversion events. Two bid strategies sit on top of it: highest value (no floor) and ROAS goal (a floor) `[M]`. Since 2025-05-01 (API v22.0 and later) an ad set's promoted object carries a `value_semantic_type` field that sets the intended meaning of value for campaigns that maximise total value `[M]`.

**Why the system behaves this way.** A prediction model can estimate two different things for each impression: the chance of a purchase and the expected value of that purchase. Volume optimisation uses only the first; value optimisation uses their product. The mechanism is the same bid arithmetic as in 2.1, with the unit changed from "per result" to "per unit of value" `[I]`. Meta says highest value works best when product values differ, which is exactly when the second quantity differs between people `[M]`.

**Worked example `[I]`** (invented numbers).

| | Person A | Person B |
|---|---|---|
| Chance of a purchase after the ad | 2.0% | 0.5% |
| Typical order value | USD 20 | USD 200 |
| Expected purchase value per impression | 0.020 × 20 = USD 0.40 | 0.005 × 200 = USD 1.00 |
| Per 1,000 impressions | 20 purchases, USD 400 | 5 purchases, USD 1,000 |

Volume optimisation prefers A (four times as many purchases). Value optimisation prefers B (2.5 times the purchase value). If your goal is revenue and the sources do not mislead the system about order values, the second behaviour is the one you want; if every order is worth about the same, the two behave alike `[I]`.

**Eligibility, as Meta documents it `[M]`.**

| Case | Requirement |
|---|---|
| Website | An active integration (Conversions API, Meta Pixel, Facebook SDK or a mobile measurement partner) and a conversion event that sends value and currency |
| Website standard and custom events | At least 100 conversion events with at least 5 distinct values in the past 14 days (recommended) |
| Website predicted lifetime value (pLTV) events | At least 100 conversion events a week with at least 5 distinct values over the past 28 days |
| App, in-app purchase value | At least 15 in-app purchases with values in the last 7 days |
| App, in-app ad impression value | At least 15 in-app ad impressions with at least 2 distinct values in the last 28 days |

After the requirements are met it may take a few weeks before the option can be selected, and some events may not count because of partial or missing data, so a count can look above the threshold early `[M]`. For iOS 14.5+ app campaigns using SKAdNetwork (Apple's app-install measurement), "Maximise value of conversions" is turned on in the SKAdNetwork configuration in Events Manager; Aggregated Event Measurement events need no such setting `[M]`. Value sets (at least four purchase value ranges, each with a minimum and maximum) apply to SKAdNetwork purchase events; the page that still states "8 events per domain" for the web is out of date, because Meta's hub page says event prioritisation is no longer required for web conversion optimisation and value sets are not required for value optimisation `[M]`. App specifics and SKAdNetwork are in [09-app](09-app.md). For leads, "Maximise value of conversions" appears in the list of lead goals in Ads Manager, but Meta's value-optimisation requirements page does not mention leads (see [08-leads-messaging](08-leads-messaging.md) and section 5).

**Value rule limits and predicted lifetime value requirements (developer pages, read 1 December 2026).** Two limits and one gap matter when you plan value-based bidding. *Value rules.* A rule set is created through the `value_rule_set` endpoint and holds up to 10 rules; an ad account can hold up to 6 rule sets. Each rule raises the bid by 1 to 1,000% or lowers it by 1 to 90%. The documented criteria are age, gender, operating system type, device platform, location, placement and audience label; rules are applied in order and the first matching rule wins; people who match no rule get an unadjusted bid `[M]`. The page's introduction also speaks of conversion locations, but its criteria list does not include one, so check the live page `[M]`. There is no criterion for a new or a repeat customer, and no Meta page read documents a way to pay more for a first purchase through a value rule; the nearest levers are an audience label, an audience, or the existing-customer budget cap in Advantage+ shopping campaigns `[M]`; to bid higher for new customers by rule you would need a segment that stands in for them, and whether that works is untested `[I]`. *Predicted lifetime value (pLTV).* [**Predicted lifetime value**](14-glossary.md#predicted-lifetime-value) (pLTV) is a forecast of how much a customer will be worth over time, which you compute yourself and send with the event. Meta's pLTV optimisation needs a web Conversions API integration (app events are not supported), one conversion event per dataset, a validated model, at least 5 distinct positive values whose maximum is at least 3 times the minimum, and at least 100 attributed conversion events a week for the last 4 weeks `[M]`. The value can be sent in real time in `custom_data.predicted_ltv`, or later as a delayed value event that must arrive within 7 days of the conversion event; Meta says that sending pLTV faster does not currently improve performance and that the conversion event itself should not be held back to wait for the forecast `[M]`. Worked example `[I]`: a forecast that ranges from USD 12 to USD 30 has a maximum of 2.5 times the minimum and fails the 3-times rule; one that ranges from USD 12 to USD 40 (3.3 times) passes it. Quoted volume thresholds for value optimisation differ across vendor blogs (30 to 50 or 100 or more purchases a week); Meta's own figures are those in the table above and in this paragraph `[M]`; the vendor figures quoted are `[P]`.

Sources: F93–F99; F100, F101.

**Where you see it.** Ad set → Performance goal → Maximise value of conversions; a greyed-out option means the requirements are not yet met `[A]`. Purchase conversion value and Purchase ROAS appear as columns; how to send `value` is in [02-signals](02-signals.md).

**Decision it drives.** Whether the business should be paid in order count (volume) or in order value; whether you have the signal quality (value on every purchase, in one currency) to support it.

**Common mistakes.** Sending a fixed or missing value on events; sending value in more than one currency; choosing value optimisation when almost every order has the same price (the system gets no useful extra signal); expecting the option to appear the day the threshold is crossed.

**Cross-channel conversion optimisation.** The developer page for cross-channel conversion optimisation says it supports only highest volume and bid cap, so a ROAS goal and a cost per result goal are not available with it (see 2.2 for the full conditions and the event list) `[M]`. The page lists 11 supported events: purchase, complete registration, add payment info, add to cart, initiated checkout, search, content view, lead, add to wishlist, subscribe and start trial `[M]`. For app-promoted objects the custom event type must be one of these `[M]`. Value optimisation in the SKAdNetwork case still needs the value set turned on in Events Manager (see above and 09-app) `[M]`.

Sources: F48–F50, F102–F114; F115; F116 (AI answer); F670–F672, F677, F679, F681

### 2.4 Value rules

**What it is.** A value rule pays more or less per result for people who match a description, without building a separate campaign for each audience. The developer page read in full on 1 December 2026 lists seven criteria (age, gender, operating system type, device platform, location, placement, audience label) `[M]`; another Meta page lists conversion locations (app, instant form, phone call, website) as a criterion as well `[M]`. Check the live ad set editor. Each criterion has a type and the only operator is "contains" `[M]`.

**Why the system behaves this way.** A value rule multiplies the advertiser's bid term for matching people by a fixed percentage `[M]` `[P]`. From the auction arithmetic in 2.1, the bid per impression for those people rises or falls by the same percentage `[I]`. A higher bid wins more auctions for those people, so more of the budget goes to them; Meta notes that more conversions may come from the preferred audiences, but that overall cost per result may rise `[M]`.

**How rules are built `[M]`.** A rule set is saved on the ad account and attached to ad sets. Each rule has between 1 and 4 criteria, and two criteria in one rule cannot be of the same type. Adjustments are an increase of 1 to 1,000% or a decrease of 1 to 90%; the default adjustment is 1.0 (no change). Rules in a set are checked in order, and if rules overlap only the first applicable rule adjusts the bid. A rule set can hold up to 10 rules.

**Worked example `[I]`** (a rule set on a base bid of USD 40 per purchase).

| Rule order | Criteria | Adjustment |
|---|---|---|
| 1 | Operating system = iOS and age 25–34 | increase 50% |
| 2 | Location = a region where shipping is costly | decrease 30% |

| Person | Rules matched | Bid per predicted purchase | Bid per impression at an estimated action rate of 0.05% |
|---|---|---|---|
| Matches only rule 1 | 1 | 40 × 1.50 = USD 60 | USD 0.030 |
| Matches only rule 2 | 2 | 40 × 0.70 = USD 28 | USD 0.014 |
| Matches both | 1 and 2 | Only rule 1 applies: USD 60 (not 40 × 1.5 × 0.7 = USD 42) | USD 0.030 |
| Matches neither | none | USD 40 | USD 0.020 |

The limits mean the most a rule can do to USD 40 is raise it to USD 440 (+1,000%) or lower it to USD 4 (−90%).

**Where you see it.** In the ad set editor, in the Conversion section, tick "Apply a rule set"; Ads Manager also has a value rules page under advertising settings, and reporting offers a breakdown by the rule applied `[M]`. Rule sets with more than two criteria, custom age ranges, or the placements FB_MARKETPLACE, FB_SEARCH, FB_VIDEO and IG_EXPLORE are read-only in the Ads Manager interface and editable only through the API `[M]`. From 22 June 2026 the location criterion `LOCATION_DMA` was replaced by `LOCATION_COMSCORE_MARKET`; rules still using DMAs are not active after that date `[M]`.

**Value rules versus bid multipliers.** Value rules replace the older bid multipliers. An ad set cannot use both. To migrate through the API, attach the rule set and send an empty `bid_adjustments` in the same call; this deletes the old parameter set and cannot be undone. The bid multipliers API ends in 2027, and not every ad set can yet be migrated `[M]`.

**Where Meta draws a line.** Where regulation requires a constraint, use audience controls, not value rules; use audience suggestions to guide delivery without paying a premium `[M]`. Keep targeting as broad as the business allows `[M]` (see [05-audiences](05-audiences.md)). Meta's pages do not say which bid strategies accept value rules; the limits (10 rules per set, 6 sets per account) and the criteria list are in 2.3, and the open points are discussed in sections 3 and 5.

**Decision it drives.** Whether segments you already know to differ in value (for example by lifetime value from your customer relationship management (CRM) system) are worth a bid premium, and how large.

**Common mistakes.** Stacking rules and expecting the adjustments to multiply (only the first applicable rule applies); using a premium on a segment that is a large share of the audience, which can exhaust the budget earlier in the day `[P]`; applying rules without evidence that the segments differ in value `[P]`.

Sources: F117–F136; F137–F140.

### 2.5 Incremental attribution, and the attribution setting as the optimisation window

**What the setting does.** The attribution model is chosen at ad set level in Ads Manager: standard, incremental or custom. Under *standard*, delivery is optimised for the selected windows and behaviours (click-through, view-through, engage-through; these settings exist only under the standard model). Under *incremental*, delivery is optimised for incremental conversions, using models that predict whether an ad caused the conversion. Under *custom*, attribution data from an external analytics tool is shared with Meta `[M]`.

**Windows available for optimisation (as of November 2026).** Click-through counts a conversion within 1 or 7 days of a link click; view-through, 1 day after an impression; engage-through, 1 day after another interaction with the ad. A 28-day click window is not an optimisation option; it can only be shown in reporting through "Compare attribution settings". The default is 7-day click, 1-day view and 1-day engagement (the window now called engage-through): Meta's Help Centre definition of the Results metric names it `[M]`, and a practitioner reports the same three as the pre-filled choice for a new ad set `[P]`. Meta redefined click-through and engage-through in a post of 3 March 2026 (click-through now counts link clicks only; other interactions count as engage-through), and the 7-day and 28-day view windows return no data from 12 January 2026. The definitions and their consequences are in [10-measurement](10-measurement.md) `[M]`.

**Why it matters for bidding.** The attribution setting defines what "a result" is. Every number in this module that has "per result", "ROAS" or "50 results a week" in it is counted inside the chosen setting `[M]`. Meta's example: with 1-day click, a purchase three days after the click does not count toward the 50-per-week threshold `[M]`. Results cannot be compared in the overview table across ad sets with different attribution models; Meta points to the compare attribution settings feature `[M]`.

**Worked example `[I]`** (invented numbers). An ad set spends USD 1,400 in a week. Purchases by delay after the click: 20 within one day, 12 more on days two to seven.

| Setting | Results counted | Cost per result | Counts toward 50 a week? |
|---|---|---|---|
| 1-day click | 20 | 1,400 ÷ 20 = USD 70.00 | No (20 of 50) |
| 7-day click | 32 | 1,400 ÷ 32 = USD 43.75 | No (32 of 50), but closer |

The same ads and the same spend yield a USD 70.00 or a USD 43.75 cost per result depending on the setting. A cost per result goal or ROAS goal calibrated under one setting is therefore not valid under the other `[I]`.

**Incremental attribution versus "incremental results".** Meta's pages describe two different things. *Incremental attribution* is an attribution model chosen at ad set level that optimises delivery for conversions the model predicts the ad caused. *Incremental results* is a reporting metric, labelled estimated and in development, that counts only the results the campaign caused; it is estimated per campaign with a model trained on earlier randomised lift tests, uses data-driven attribution rather than the account's attribution setting, and covers Facebook, Instagram, Audience Network and Messenger only `[M]`. In Ads Manager (as seen on 30 November 2026) the incremental attribution comparison sits under Columns → Compare attribution settings → advanced options → Incremental attribution, and it is offered as an optimisation choice for some campaigns `(UI)`. How the estimate is calibrated is not published. The launch is reported as mid-2025 (trade press; sources give April, 4 June and "just rolled out" in June 2025) `[P]`; no Meta page read gives a date.

**Illustration of the reporting difference `[I]`.** A campaign spends USD 7,000 and reports 200 conversions under the standard setting: USD 35 per conversion. If the incremental model estimates 140 of them were caused by the ads, the cost per incremental result is 7,000 ÷ 140 = USD 50. Neither figure is wrong; they answer different questions, and goals set for one do not carry over to the other.

**Decision it drives.** Which window to optimise for (a short window biases toward people who act quickly; a longer one includes slower deciders, per Meta's AI assistant `[A]`, section 4), whether to test incremental attribution at all, and which setting must stay fixed while you calibrate a goal.

**What the attribution dialog says.** In the attribution dialog in Ads Manager, incremental attribution (under Advanced option) enables optimisation and reporting based on incremental conversions that models predict, and this prediction sets how much value conversions get `[M]` (seen on the screen; no public page found). Whether this is separate from the incremental results reporting metric is still not stated (5.1).

**Common mistakes.** Changing the attribution setting while evaluating a bid strategy; comparing results across ad sets with different settings; reading "incremental results" as a setting you can optimise for.

Sources: F141–F151, F89; F152, F153; F154–F161.

### 2.6 Budgets

The auction, the pacing logic and the daily flexibility rule (up to 75% above the daily budget on one day, never more than seven times the daily budget in a Sunday-to-Saturday week) are explained, with a full worked week, in [01-system-model](01-system-model.md#26-pacing-and-daily-spend). This section covers the choices you make around them.

#### 2.6.1 Daily and lifetime budgets, and changing them

**What they are.** A budget is set in the account currency's smallest unit in the API (for USD, `daily_budget` = 2000 means USD 20) `[M]`. A daily budget is the approximate amount to spend per day, averaged over the calendar week; a lifetime budget is the total over the run of the ad set (or the campaign, with Advantage+ campaign budget), spread over the selected dates `[M]`.

**Why they behave differently.** Meta says the delivery system spends the average daily budget each day, or the whole lifetime budget over the run, by bidding in auctions `[M]`. With a daily budget each day is paced separately, within the flexibility rule; with a lifetime budget the system paces across the whole run and may spend more on days with better opportunities and less on weaker days `[M]`. Meta's developer example: a lifetime budget of USD 250 over five days may spend 50, 50, 75, 25 and 50 `[M]`; the days differ, the total does not exceed the budget.

| | Daily budget | Lifetime budget |
|---|---|---|
| Use when | You have a daily spend goal | You do not want to exceed a total and can accept uneven days `[M]` |
| Pacing | Each day, within the flexibility rule | Across the whole run |
| Ad scheduling (hours and days) | Not available | Available `[M]` |
| Budget scheduling (higher budget for chosen periods) | Available | Not available `[M]` |
| Ad set budget sharing | Available | Not available `[M]` |
| Ends | Runs until you stop it if there is no end date `[M]` | At the end date |

**Old figure in one developer page.** An undated developer page on budgets still says a daily budget may be exceeded by up to 25% (its example: USD 10 can spend USD 12.50). Meta's changelog dates the change to 75% at 2025-10-08 (API v24.0), gradually rolled out; the 25% is the earlier rule `[M]`.

**Changing a budget mid-week and mid-day `[M]`.**

- *Mid-week.* Meta prorates the rest of the week. Its undated Help Centre example for a mid-week budget change still shows 25% extra flexibility: USD 100 changed to USD 50 at 00:00 on Wednesday caps Wednesday to Saturday at USD 212.50 plus what was spent from Sunday to Tuesday. Arithmetic: four remaining days × USD 50 = USD 200, plus 25% of USD 50 = USD 12.50 `[I]`. General daily flexibility has been 75% since 8 October 2025 (see section 2.11), but the same undated page now also states 175% for a day, so it does not settle whether 25% is still current for mid-week changes (caps table below and section 5).
- *Mid-day.* Meta sets a new spending target for the rest of the day; the limit for the rest of that day is 75% above the highest daily budget in place that day. Spend made before the change does not alter the target for the rest of the week. Reading `[I]`: raising a USD 100 budget to USD 200 at 14:00 puts the day's ceiling at 1.75 × USD 200 = USD 350; Meta gives no worked example for this rule, so verify before relying on it.
- *Timing.* An updated budget takes about 15 minutes to apply. If you paused the ad set to change its budget, unpausing can run it on the old budget for 15 minutes. Wait 15 minutes after a budget change before changing the bid, because a bid change is recognised 15 to 20 minutes after a budget change. A budget changed late in the day gives the system little time, so spend may fall short that day and catch up the next `[M]`.

**Daily spend can also be lower than the daily budget.**

The Help Centre page on troubleshooting delivery says that on a given day spend may vary up to 75% above or below the daily budget `[M]`. Worked example `[I]`: on a USD 100 budget a day can land between USD 25 and USD 175. Meta also says uneven delivery across ad sets or ads under Advantage+ campaign budget is normal `[M]`, and that spend may concentrate on one ad set rather than split equally `[M]`.

**What to do differently.** Do not diagnose a day at 30% of budget as a fault by itself. Judge the week against the weekly cap (7 times the daily budget). Before this Help Centre page, the lower side rested on a practitioner's observation only (4.1).

**The caps in one place, and the mid-week figure.** The "daily budget" Help Centre page states the following `[M]`.

| Cap | Without budget sharing | With budget sharing (20% shared) |
|---|---|---|
| Spend on one day, ending at midnight | up to 175% of the daily budget (USD 175 on USD 100) | up to 210% of the daily budget (USD 210 on USD 100) |
| Spend in a Sunday-to-Saturday week | up to 7 times the daily budget (USD 700) | up to USD 840 on a USD 100 budget |
| Mid-week start or change | Meta prorates the rest of the week; spend may rise by up to 25% of the daily budget for the rest of that week | Not stated |

Arithmetic behind the sharing column `[I]`: 20% of USD 100 is USD 20 shared, so (100 + 20) × 1.75 = USD 210 a day and (100 + 20) × 7 = USD 840 a week. This matches the USD 10 example in 2.6.3 scaled up by ten. The page's example assumes the daily budget stays the same all week `[M]`.

**Conflict still open.** The same page now states 175% for a day and 25% for mid-week proration together. The page is undated, so it cannot settle whether 25% is still current for mid-week changes. Treat 25% as the stated mid-week figure, and 75% as the figure for ordinary days, until Meta separates them.

**Daily and lifetime budgets in the Marketing API.** These rules appear on the click to Instagram, multidestination and profile visit developer pages `[M]`.

- Either `daily_budget` or `lifetime_budget` must be greater than 0, in the account currency.
- A `daily_budget` is allowed only if the ad set lasts longer than 24 hours, measured as `end_time` minus `start_time`. If you set `end_time` to 0 or leave it empty, a daily-budget ad set runs with no end date.
- If you set a `lifetime_budget` you must also set an `end_time`.

Worked example `[I]`: an ad set from 09:00 to 20:00 the same day (11 hours) cannot take a daily budget of USD 50; give it a lifetime budget of USD 50 and an end time instead, or extend it past 24 hours. The minimum budget applies whether the ad set uses a daily or lifetime budget `[M]`. In Ads Manager, spend limits on budgets can be set or updated after publishing `[M]`.

**VAT.** Daily budgets exclude value-added tax charged on ad purchases, so the amount charged can be higher than the daily budget `[M]`. Example `[I]`: with 20% VAT, a USD 100 daily budget leads to a charge near USD 120 for the budgeted spend. The rate is the reader's own; the page gives none.

**Lowering a lifetime budget.** A Meta Help Centre page states that when lowering a lifetime budget, the new amount must be at least the amount spent so far plus 10% of the amount spent in the past two days; for example USD 300 spent, of which USD 100 in the past two days, gives a minimum of USD 310 `[M]` ([source](https://en-gb.facebook.com/business/help/203183363050448)).

**Where.** In Ads Manager, hover over the ad set or campaign, choose Edit, change the budget and Publish; you must be an ad account admin; a campaign-level budget is changed through Advantage+ campaign budget. In the mobile app: Edit, then Budget (or Budget and schedule), then Publish `[M]`.

**Where to change the budget, and which level to choose.**

- If the budget is not set at campaign level, it is changed at the ad set level `[M]`.
- Meta says ad set budgets suit you when you want to control how much each ad set spends, and when audience sizes differ a lot between ad sets `[M]`. These are Meta's own reasons, beside the practitioner view in 2.6.2 and 3.5.
- On the campaign setup screen, the three-dot icon in the top right corner creates an ad set; after choosing the budget strategy you still finish creating the ad sets and ads `[M]`.
- After publishing, a campaign's name can be changed and its spending limit can be set or updated; the currency amount of a budget can be changed only while campaign budget optimisation is turned off `[M]`. Meta does not say on that page whether "turned off" refers to bulk editing or to every edit path, so the rule above (campaign-level budgets are changed through Advantage+ campaign budget) stands until a page says otherwise `[I]`.

**Decision it drives.** Daily versus lifetime follows from whether you need hour-based ad scheduling (lifetime) or scheduled budget increases and budget sharing (daily), and from whether the total or the daily rate is your real constraint.

**Common mistakes.** Treating a day at 1.75 times the daily budget as an error; making several budget edits in one day; changing a budget late in the day and judging that day.

Sources: F162–F176; F177–F180; F181; F604–F606, F697–F728, F730–F738, F742–F755, F757–F769, F774, F775, F777–F787, F930.

#### 2.6.2 Campaign budget versus ad set budget

**What they are.** With Advantage+ campaign budget on, Meta continually finds the best opportunities across ad sets and distributes the campaign budget in real time; if it is off, you give each ad set its own budget `[M]`. A campaign using it has one bid strategy for all its ad sets (2.1) and its pacing is set at campaign level (standard, accelerated delivery or ad scheduling) `[M]`.

**Why it behaves this way.** Moving money to the ad set where results cost least raises the total results for the same spend; the cost is that an ad set that is currently worse gets little, which may starve a test `[I]`. A practitioner makes the same trade-off statement (section 3).

**Controls on ad sets inside a campaign budget `[M]`.** A minimum spend target (daily or lifetime) is a best-effort floor, not a guarantee; a spend cap is a ceiling; both need a campaign-level budget. Worked example `[I]`: a campaign budget of USD 300 a day over three ad sets, with ad set A given a minimum target of USD 60 and a cap of USD 150: the system tries to give A at least USD 60 a day, never more than USD 150, and distributes the rest by opportunity.

**Advantage+ campaign budget: further rules.** These conditions apply as well `[M]`.

1. Turning it on requires the campaign and all its ad sets to be published first.
2. After it is switched on or off there is a minimum wait of 2 hours before it can be switched again. If it was turned on less than 2 hours ago and must come off, pause the campaign and create a new one with ad set budgets.
3. All ad sets must use the same budget type (daily or lifetime), the same bid strategy (highest volume, bid cap or cost per result goal) and standard delivery. With highest volume they must also share the same delivery optimisation event. If selected ad sets mix daily and lifetime budgets, their budgets cannot be adjusted together.
4. More than 70 ad sets are allowed in one campaign, up to a maximum of 200. (Above 70 the bid strategy and the budget switch cannot be changed.)
5. Sales, leads and app promotion campaigns have it switched on by default.
6. It can be a daily budget (per day the campaign runs) or a lifetime budget; with a lifetime budget you can run ads on a schedule and budget optimisation still applies across ad set times.
7. At creation, switch on its toggle and choose daily or lifetime.

**How to judge it.** Do not judge the distribution by the average cost per optimisation event of each ad set; judge by the total results and the average cost per event for the whole campaign, and review results at campaign level `[M]`. Meta's example: a USD 30 campaign budget, 15 opportunities to show the ad across three ad sets, and 12 optimisation events for the USD 30 at campaign level; that is USD 2.50 per event on average `[I]`. Eligible advertisers may see experimentally proven Advantage+ campaign budget recommendations in opportunity score `[M]`.

**Why this matters.** What does and does not send ad sets back into learning under this setting is in 2.8.

**Which budget type suits which case.** Meta's comparison page says who each option suits, without naming scaling `[M]`.

| Option | Suits you if |
|---|---|
| Ad set budgets | The value of your ad sets differs greatly and manual bidding cannot express it; your ad sets have mixed optimisation goals or bid strategies; you need much tighter control over spend by ad set |
| Advantage+ campaign budget | You accept flexible spending across ad sets; you measure at campaign level; you want simpler setup; you value all ad sets equally. It lets you set minimum and maximum spend per ad set |
| Ad set budget sharing | You have budget constraints but want to optimise for the best opportunities; you want delivery to favour higher-performing ads without separate budgets. The shared 20% moves up or down in real time |

Meta recommends Advantage+ campaign budget for campaigns with at least two ad sets `[M]`.

**How a campaign budget spreads money across ad sets.** Meta adds four statements to the description of Advantage+ campaign budget above `[M]`:
- Spend can shift toward better ad sets and away from underperforming ones.
- Optimisation still happens when the active ad sets have different start and end times.
- Spend across ad sets may not be equal.
- Most of the budget may go to one ad set if that gives the best overall results.

The mistake this prevents: reading an uneven split as a fault and adding minimum spend targets to force equality. As noted above, minimums are only a best-effort floor `[I]`.

**Opportunity score and budget recommendations.** Meta says that when an account is eligible, the opportunity score can give budget recommendations that are "experimentally proven" `[M]`. Meta also says a high score does not by itself predict actual or future performance `[M]`. The two statements fit together only as follows `[I]`: the recommendation was tested as a type of change, but the score for your account is not a forecast of your results. The rule in 2.8 (do not treat the score as a guarantee) is unchanged.

**Where Meta stops.** Meta's pages describe the mechanics, and one comparison page says who each budget type suits (table above), but they name no budget type for scaling; practitioners disagree (section 3, section 5).

**Mistakes.** Treating a minimum spend target as a guarantee; adding minimums everywhere (a practitioner advises avoiding them except in extreme cases, section 3); not noting that a campaign with more than 70 ad sets cannot change its bid strategy or turn the campaign budget off `[M]`.

Sources: F182–F184, F31–F37; F185, F186.

#### 2.6.3 Ad set budget sharing

**What it is.** A setting for campaigns that do not use a campaign budget, in which an ad set can share up to 20% of its daily budget with other ad sets in the same campaign, so budget can flex up or down when more opportunities exist (partial automation) `[M]`.

**Why.** It gives some of the benefit of moving money toward opportunity while leaving most of each ad set's budget fixed `[I]`. Compared with a campaign budget, budget sharing controls most of the budget and flexes up to 20% (daily budgets only); a campaign budget is fully automated and can take ad set minimum and maximum limits `[M]`.

**Meta's worked example `[M]`.** An ad set with a daily budget of USD 10 and the 75% daily flexibility shares USD 2 a day (USD 14 over a week); its maximum daily spend is (10 + 2) × 1.75 = USD 21 and its maximum weekly spend (10 + 2) × 7 = USD 84. A USD 20 ad set shares USD 4 a day, with a maximum of USD 42 a day and USD 168 a week.

**Limits `[M]`.** Daily-budget campaigns only; all objectives; all ad sets must use the same bid strategy; it affects only new and duplicated campaigns; with only one active ad set no sharing is applied. The field `is_adset_budget_sharing_enabled` is required when ad set budgets are used from API v24.0 (2025-10-08); it was added to campaign creation on 2025-08-18. Meta's page states that it is enabled at campaign creation, that turning it off mid-flight is supported, and that turning it on mid-flight is listed as not supported `[M]` ([source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/guides/adset-budget-sharing.md)).

**Set-up and limits.** Sharing is set up by choosing Budget strategy "Ad set budget" in campaign setup; it needs at least two ad sets in the same campaign; it does not apply when only one ad set is still running after the others end; turning it on or off does not change total campaign-level spend; and it may not be available to every advertiser yet `[M]`.

**Where.** Campaign creation (ad set budgets); there is no separate path in the sources beyond the API field.

**Mistakes.** Confusing the 20% (how much an ad set shares) with the 75% (daily flexibility); expecting it in a campaign with Advantage+ campaign budget (they cannot be combined).

Sources: F187–F192; F193, F194.

#### 2.6.4 Spend limits

Three different limits are called "limits" and each does something different `[M]`:

1. *Ad set spend limits* (minimum target, cap) inside a campaign budget (2.6.2).
2. The *account spending limit* the advertiser sets; ads pause for the day when the lowest applicable limit is reached.
3. *Meta's own daily spending limit*, set from account history; if ads are paused and the budget is unspent, you may have reached it.

**Spending limits: the daily and weekly limits Meta applies.** Meta's help pages say more about Meta's own daily spending limit (limit 3 above). The **daily spending limit** is the most Meta may spend in one day when better opportunities exist, and the **weekly spending limit** is the most Meta may spend in a Sunday-to-Saturday week `[M]`. The week is the same Sunday-to-Saturday week that the flexibility rule uses `[I]`. For ad set budget sharing, Meta states that the maximum weekly ad set spend includes the shared budget per week as well as the shared budget per day, which is the arithmetic already shown in 2.6.3 (USD 84 in its example) `[M]`.

What to do differently: when spend stops with budget left, check the weekly limit as well as the daily one; a day-by-day check misses a week that has already used its allowance `[I]`.

**Pausing an ad and the bill that still arrives.** Pausing an ad stops new charges, but a bill for charges already accrued may still arrive `[M]`. Such a bill covers only what was accrued before the ad stopped and does not mean the ad is running again `[M]`. Reading `[I]`: a bill dated after a pause is not by itself evidence that the pause failed; compare the date of the charges with the date of the pause in the billing view.

A cost per result goal or a bid cap is not an aggregate spend limit: it limits price, not money, and an affordable budget must be set separately `[P]`; the mechanism is that price limits act per auction `[I]`.

Sources: F168; F195; F196 (AI answer); F1006, F1007, F1010–F1016, F1030, F1031, F1033, F1052–F1054, F1063–F1066.

#### 2.6.5 Minimum budgets and the learning arithmetic

**What Meta says.** Two rules of thumb are both official and apply to different cases: with a cost per result goal, a daily budget of at least 5 times that goal; as a general recommendation elsewhere, about 10 times the average cost of the chosen performance goal `[M]`. Both come from Meta's Help Centre: the first article gives the example of a USD 5 goal needing at least USD 25 a day, the second a USD 5 link click needing at least USD 50 a day. A third quantity comes from the learning phase: an ad set usually leaves it after about 50 results in the week after its last significant edit (see [01-system-model](01-system-model.md#27-the-learning-phase)) `[M]`.

**Meta's formula for how many ad sets a budget supports `[M]`.** Number of ad sets = weekly budget ÷ (cost per result × 50). Rearranged, one ad set needs a daily budget of about 50 × cost per result ÷ 7, which is about 7.1 × cost per result, to reach 50 results a week `[I]`. The "5 times" rule is the minimum for the cost per result goal strategy, not the learning arithmetic; the practitioner rule "10 times the cost per lead" is the same idea rounded up `[I]`.

**Worked example `[I]`** (invented cost). Cost per result USD 30.

| Rule | Daily budget for one ad set |
|---|---|
| 5 × goal (cost per result goal) | 5 × 30 = USD 150 |
| About 10 × cost of the optimised action | 10 × 30 = USD 300 |
| Learning arithmetic: 50 × 30 ÷ 7 | USD 214.29 |

With a campaign budget of USD 600 a day (USD 4,200 a week), the formula gives 4,200 ÷ (30 × 50) = 2.8: two ad sets can each reach 50 results a week, and a third would reach about 0.8 × 50 = 40 `[I]`. If the cost per result rises to USD 45 on the same budget, the figure falls to 4,200 ÷ 2,250 = 1.87, so one ad set reaches the threshold and a second does not.

**The technical minimum.** Ads Manager shows a hard alert when a budget is below Meta's minimum, and a softer recommendation when it may be too low; Meta says minimums depend on business vertical, budget type, buying type, bid strategy, optimisation, currency and schedule `[M]` (see [00-foundations](00-foundations.md)), and practitioners add objective and country `[P]`. A technical minimum of about one currency unit a day for some goals is reported by a practitioner and by Meta's AI assistant `[P]` `[A]`; no Meta page read gives a figure. The practical floor is set by the arithmetic above, not by the technical minimum `[I]`.

**Decision it drives.** How many ad sets to run for a given budget; whether to choose an easier optimisation event (2.2.7) or to accept a learning-limited ad set (defined in 01-system-model).

**Common mistakes.** Splitting a budget across more ad sets than the arithmetic supports, so none reaches the threshold; using the 5 times rule as the learning requirement; forgetting that cost per result changes with the attribution setting (2.5).

Sources: F57, F60, F63, F88; F197–F199; F200 (AI answer); T11 budget arithmetic; T00 minimum-budget section (not read for this topic); F201.

### 2.7 Budget scheduling and ad scheduling

**Budget scheduling.** It raises a campaign or ad set budget for chosen high-demand periods (times of day, days of the week, calendar dates or promotions). Each period has a start, an end and a budget value that is an absolute increase or a multiplier `[M]`. It works only with daily budgets. Limits: at most 50 periods per campaign or ad set; the total budget for a period cannot exceed 8 times the daily budget (Meta's example: a USD 100 daily budget gives a USD 800 maximum); each period lasts at least three hours; periods must not overlap (an AI answer, `[A]`). Meta may refund spend above the maximum allowed; the maximum depends on whether the period covered a full day or part of a day `[M]`. In the API, schedules are created and read on a `budget_schedules` edge; the developer page says the edge cannot be updated or deleted `[M]`. With Advantage+ campaign budget on, the setting is at campaign level, otherwise at ad set level `[A]`.

**Why it exists `[I]`.** Meta spreads a daily budget by the day; a promotion creates a short stretch with many more good opportunities, and a scheduled increase tells the system in advance that it may spend more there, rather than waiting for the daily flexibility to stretch.

**Ad scheduling.** It controls the hours and days of the week when ads can run; it works only with lifetime budgets, and outside the scheduled hours there is no spend `[M]`. In the API, `ad_schedule_start_time` and `ad_schedule_end_time` on ads are available for manual sales, manual app and Advantage+ app campaigns from 2024-06-24 `[M]`. For campaign budget pacing, the API's `day_parting` is described as ad scheduling; the developer page also describes ad scheduling there as individual start and end times, so the terms overlap in the sources (section 5). Details of standard pacing, accelerated delivery and day-parting rules are in [01-system-model](01-system-model.md#26-pacing-and-daily-spend).

**Where.** Ad set schedule (desktop): select the ad set, Edit, Budget and schedule, then set a start or stop date, specific days and times, no end date, or extend the end date of a completed ad `[M]`. In the mobile app: Edit, Schedule, Publish. An edit to an ad whose ad set has passed its end date fails with error 1487007; extend the ad set's end date to fix it `[M]`.

**Decision it drives.** Whether a known high-demand period justifies a scheduled raise; whether hour-of-day limits are worth losing the daily budget's flexibility.

**What is not known.** Whether a scheduled increase restarts the learning phase: Meta's AI assistant says it does not `[A]`, a practitioner says he does not know `[P]`, and no Meta page read answers it (section 5).

**Mistakes.** Using ad scheduling with a daily budget; expecting scheduled periods to overlap; assuming ad scheduling credits conversions outside the scheduled hours (unverified).

Sources: F202–F205, F162, F206–F211; F184; F212; F213–F216; F217.

### 2.8 Budget and bid changes, scaling and the learning phase

**What it is.** Scaling is raising spend while keeping results acceptable. Meta publishes guidance for goal-based strategies but no step size `[M]`.

**What Meta says counts as a change that matters.** Editing certain details of a campaign, ad set or ad may restart the learning phase or send an ad back to review `[M]`. For budgets and bids, the effect depends on size: a change to the budget amount, bid control, cost per result goal or ROAS goal may or may not be significant, and Meta's examples are USD 100 to USD 101 (unlikely to restart learning) and USD 100 to USD 1,000 (may cause the ad set, or several ad sets under a campaign budget, to re-enter it) `[M]`. Meta gives no percentage or amount that marks the boundary; the "20%" figure circulates among practitioners and in an AI assistant's answer and is a rule of thumb, not a documented threshold (section 3). Switching bid strategy is always a significant edit, as are any change to targeting, creative or optimisation event, adding a new ad and pausing for seven days or longer (the full list is in [01-system-model](01-system-model.md#27-the-learning-phase)) `[M]`. Whether the data an ad set gathered before a significant edit is kept or discarded is not stated.

**What Meta says to do `[M]`.**

1. Set a budget high enough that it does not limit delivery.
2. Run a goal-based campaign for at least three weeks before scaling it.
3. Increase the budget gradually.
4. Change bids only after one week, and judge on weekly averages; wait at least seven days after an adjustment before re-evaluating.
5. Group several changes into one edit, rather than editing repeatedly.
6. Combine ad sets so more conversions exit learning sooner, and keep ad volume down while creative stays diverse (too many active ads means each delivers less often and fewer exit learning; the hard limit is 50 ads per ad set). Structure is in [03-campaign-structure](03-campaign-structure.md).

**Why costs usually rise as you scale.** Meta says that under highest volume costs can rise as cheap opportunities run out or as the budget rises `[M]`. The mechanism, step by step `[I]`: the system first buys the impressions with the highest predicted result rate and the best price; more budget means buying the next-best impressions, which have a lower rate or cost more; the average cost per result is the average of everything bought, so it drifts up. A practitioner offers the same explanation for doubling a daily budget overnight, which he says raises cost per result even without a learning restart `[P]`.

**Formula and worked examples `[I]`.**

*Weekly results from a budget:* results per week = daily budget × 7 ÷ cost per result. At USD 200 a day and USD 25 per purchase, that is 200 × 7 ÷ 25 = 56 a week: above 50. Cut the budget to USD 150 a day with the same cost and it is 150 × 7 ÷ 25 = 42: below 50, so the ad set is likely to stay learning-limited.

*Orders from spend:* orders per day = daily spend × ROAS ÷ average order value. At USD 500 a day, ROAS 2.5 and an average order of USD 60, that is 500 × 2.5 ÷ 60 = 20.8 orders a day `[P]` (the arithmetic is ours).

*What a step schedule means:* a 20% increase every three days compounds. After four steps the budget is multiplied by 1.2 × 1.2 × 1.2 × 1.2 = 2.07, so it doubles in about 12 days; after five steps (15 days) USD 200 becomes about USD 498. A cap of "+50% a week" on the same budget gives USD 300 after one week and USD 450 after two. Meta endorses none of these schedules.

**Where.** Budget and bid fields in Ads Manager (2.6.1); activity history for recent changes; the Delivery column for "Learning" or "Learning limited" `[M]`. The account-level opportunity score may recommend a budget increase; Meta states the score does not reflect or guarantee performance (see [01-system-model](01-system-model.md#212-opportunity-score)) `[M]`.

**Decision it drives.** Whether a change is large enough to risk a restart, how many changes to bundle, how long to wait, and whether to scale one ad set or add another (which starts its own learning and competes with the first, see 01).

**Common mistakes.** Making a change and reading the first day's cost as the effect; changing budget and bid together (each is a separate test); scaling an ad set that has not left learning; assuming an ad set with a 20% budget rise is safe because a blog said so.

**What does not restart learning under Advantage+ campaign budget.** Moving budget between ad sets inside a campaign does not send ad sets back into learning; adding an ad set to the campaign does not send the others back; the first learning period takes as long as with ad set budgets `[M]`. Adjusting the campaign budget or switching the campaign bid strategy, however, can send several ad sets back at once `[M]`.

**Changing the bid strategy or goal after publishing.** The Help Centre page on editing says the optimisation goal and the bid strategy can be changed after publishing `[M]`. This sits beside other limits: a ROAS-goal campaign under Advantage+ campaign budget cannot switch strategy, and a bid strategy change is a significant edit. Read it as "the field is editable in general, and the result is a learning restart". The exact cases that are locked are those in 2.2.

**Pausing and late-day edits.** Extensive pausing can interfere with the system's ability to optimise delivery and budget, and the system works to catch up and adapt over time `[M]`. Meta's example for late edits: doubling the daily budget at 22:00 leaves the system only two hours to spend the increase `[M]`. Arithmetic `[I]`: from USD 100 to USD 200, the extra USD 100 has 2 of 24 hours (8.3% of the day) in which to be spent. The practical rule is to make budget changes early in the day and judge the day after.

**Where to look when delivery slows.** Use breakdowns in Ads Manager to see when delivery slowed or stopped, and check the campaign activity history for setup changes made just before `[M]`. For a boosted Instagram ad, changing the goal, audience or creative means ending the ad and creating a new one (see 2.12) `[M]`.

**Reading cost per result after an edit.** When you judge cost per optimisation event against a cost control, Meta says to look at data since the last significant edit, not the whole life of the ad set `[M]`. If the last significant edit was seven days ago, the most useful reporting range is the last seven days `[M]`. About 50 optimisation events since that edit indicate that current costs are more stable `[M]`. The same number, 50, that is the learning threshold is also Meta's marker for when a cost reading can be trusted `[M]`.

Why this matters `[I]`: a report range that reaches back before the edit mixes two different delivery states, so the average describes neither. Worked example: a cost per result goal was changed 7 days ago; the 30-day average cost is USD 42, but the last 7 days show USD 31 over 55 events. The 7-day figure is the one to compare with the goal; the 55 events exceed 50. (Numbers invented for the illustration.)

**Choosing the optimisation goal when delivery is stuck.**

- An ad set's performance goal can differ from the campaign's ad objective `[M]`. Some performance goals exist only with a specific objective and conversion location, and Ads Manager lists them `[M]`.
- A higher-funnel event, such as link clicks instead of conversions, is an option when an ad set cannot reach enough events `[M]`. The cost is that the system then optimises for the easier action, which may be less valuable `[I]`; 2.2.7 covers this.
- To improve performance, Meta may prioritise higher-quality clicks `[M]`.
- Creative limited or Creative fatigue can appear in the Delivery column of an ad set or ad; increasing audience size can help avoid audience fatigue; if you are still stuck, troubleshoot at a different level of the campaign structure (campaign, ad set or ad) `[M]`.

Sources: F204, F77, F61, F66, F78, F88, F218–F220; F221–F224 (AI answer); F225–F229; F680, F756–F761, F830–F835; F1039, F1044–F1046, F1048–F1051, F1067–F1069

### 2.9 Pacing and bidding theory from Meta's research, in plain words

The settings in this module sit on top of mathematics that Meta has partly published. None of it gives you a number to enter, but it explains why the settings behave as they do. The mechanisms Meta documents for its production system (the effective bid, budget pacing and bid pacing as one process, each strategy using a different pacing type) are covered in 2.1 and in [01-system-model](01-system-model.md#26-pacing-and-daily-spend).

**Allocating a budget across platforms as a "bandit" problem `[E]`.** A 2021-04-15 Meta Research post describes a budget being split across platforms (Facebook, Instagram and others) without knowing in advance how valuable an ad is on each. In plain words: each round the algorithm chooses where to bid, sees clicks and spend, and updates a *bid multiplier* for each platform, with the aim of maximising the advertiser's value within the budget. The related paper (arXiv 2103.10246, listed with the WWW 2021 conference) models this as a stochastic bandit problem with budget limits and proves that the algorithm's shortfall against a perfectly informed one stays small; the algorithm modifies a primal-dual method, each step solves a small program whose best answer gives the multiplier for each platform, and the answer is whole numbers, so no rounding step is needed `[E]`. The post says it beat earlier bandit algorithms and industry heuristics on logged data, without giving numbers, and the paper's real-data check used one dataset from a large internet advertiser `[E]`. The post's own framing is that advertisers usually treat bids as a black box and that scalability and budget management are the main challenges for automated products `[E]`.

*Illustration of what a bid multiplier does `[I]`.* With a base bid of USD 10 and multipliers of 1.2 for one platform and 0.8 for another, the system bids USD 12 and USD 8: it buys more where results are better and less where they are worse, without changing the budget.

**Pacing in a market where everyone paces `[E]`.** A 2018 paper (arXiv 1811.07166; one of seven authors was at Facebook Core Data Science according to a footnote) shows that when bidders use budget management in first-price auctions, the market has a unique steady state, can be computed efficiently with a standard convex program, and the bidders' regret stays small in realistic cases `[E]`. It is a research paper, and it does not say the production system works this way, and no Meta endorsement is implied.

**The variance reduction system (VRS) is not a bid strategy `[E]`.** A Meta AI blog describes VRS as an offline reinforcement-learning framework that aims to reduce the difference between the people who saw an ad and the wider eligible audience across demographic groups; first applied to US housing ads, then to credit and employment ads. It works through a controller that can change one of the values used to calculate an ad's total value (the post names the three parts of total value, the bid, the estimated action rate and ad quality, and gives no formula), which changes the ad's chance of winning; it uses aggregated delivery measurements, not individual age, gender or race `[E]`. It is a separate control on the auction; nothing in the bid strategy settings changes it (for the policy side see [13-policy-privacy](13-policy-privacy.md)).

**Limits of this evidence.** None of these publications states that the algorithm is used in Meta's production ads system, and none gives a setting or threshold. For that reason section 3 carries academic pacing results as outside evidence, not as Meta's method.

**Extending a campaign schedule.** This section is about research, and one practical rule follows from it: extending the campaign schedule can make the delivery system re-evaluate pacing and slow delivery `[M]`. The mechanism is pacing, which spreads the budget over the remaining time, so a new end date changes the plan `[I]`. Example `[I]`: a lifetime budget of USD 700 with 3 days left is planned at about USD 233 a day; extending the end date by 4 days moves the plan to about USD 100 a day, and the system may spend less per day than before. Meta gives no figure for the slowdown. If you must extend a campaign, do it early and expect a few days of different delivery.

**Why the average cost rises as cheap optimisation events are used up.** Within an ad set, optimisation events do not all cost the same. Meta says that as the cheap events are used up, spending moves to more expensive ones so that the budget keeps being spent `[M]`. The number of events, and the ratio of cheap to expensive ones, varies from ad set to ad set, and advertisers usually cannot see the total number of opportunities per ad set or the cost of each result when running reports `[M]`.

This is the mechanism behind the statement in 2.8 that costs rise as you scale: more budget buys the next-best events `[I]`. Meta's own example shows a consequence that surprises people. In the example, ad set A gets two optimisation events for USD 5 each when budgets are split evenly, the campaign's average cost per optimisation is USD 2.50, and switching off the ad set that looks most expensive would reduce results, so Meta does not recommend it. With ad set A turned off, the average cost per optimisation rises to USD 2.73 `[M]`.

Why switching off the dearest ad set can raise the average `[I]`: an ad set's average hides the cheap events it also buys first. Removing the ad set removes those cheap events along with the expensive ones, and the remaining budget is pushed onto the next, dearer events elsewhere. The page lists the price of all 15 opportunities and the three outcomes `[M]` F1136–F1139, and buying the cheapest first reproduces all three `[I]`; [bid-strategy-maths](maths/bid-strategy-maths.md) (Example 1) works it through with a script.

What to do differently: judge an ad set by whether total results fall when you remove it, not by its average cost alone `[I]`.

Sources: F230–F241; F242, F243; F26; F858; F1017–F1023, F1109–F1124, F1136–F1139

### 2.10 Automated rules

**What they are.** Automated rules are account-level instructions: they check campaigns, ad sets and ads and then update or notify, whoever on the team made the ads `[M]`. A rule is made of conditions, an action, and the campaign, ad set or ad it applies to.

**Why they exist `[I]`.** The delivery system manages bids inside an ad set; rules manage what happens to the ad set itself (turn off, raise a budget) at the pace you choose, without someone watching the dashboard.

**Actions `[M]`.** Turn off or on campaigns, ad sets or ads; send a notification only; adjust budget (increase or decrease the daily or lifetime budget of an ad set; with the API also a campaign's budget); adjust a manual bid (only ads with manual bids); scale a budget or bid in proportion to a target field. All conditions in a rule must be met before it triggers; to act when any one of several conditions is met, create one rule per condition. Condition families include cost metrics (cost per result, per purchase, per lead and others, CPM, meaning cost per thousand impressions), results, impressions, reach, frequency, budgets, bid amount, optimisation goal, placement, hours since creation and others, with operators such as greater than, smaller than and between, and each condition can have its own number of days of data.

**Limits `[M]`.** An ad account can hold up to 250 rules, active and inactive. Each condition can be added once to a rule. One rule applies to one level (campaigns or ad sets, not both). Rules cannot run on ads about social issues, elections or politics, and cannot pause reservation campaigns. With Advantage+ campaign budget on, cost-related conditions cannot be used in rules that turn ads or ad sets off or on, or send notifications; turning off with cost conditions can retrigger the learning phase. The options are to change the action (ad sets only), create the rule at campaign level, or use ad sets without a campaign budget.

**Worked examples `[M]` with arithmetic `[I]`.**

1. *Budget rule (Meta's example).* From Ad sets, More, Create a new rule, Custom rule, Adjust budget: increase the lifetime budget by 20% when the cost per website conversion (Meta Pixel) is below USD 5.00; the budget increases each time the conditions are met, and a Pixel is required. Arithmetic: a lifetime budget of USD 1,000 becomes USD 1,200 after one trigger and USD 1,440 after two. Because a budget change can be a significant edit (2.8), a rule that raises a budget repeatedly is subject to the same restart risk as a manual increase `[I]`.
2. *Target-field rule (developer example).* The change is scaled by how far the current value is from the target: with a target of 5.0 for cost per mobile app install and a current value of 4.0, the bid rises 25% (the gap, 1.0, is 25% of 4.0), within a limit of 2.0 to 10.0.
3. *Percentage rule (developer example).* `CHANGE_BUDGET` with an amount of −30 and unit percentage, on ad sets with lifetime impressions over 8,000 and frequency over 5.0, on Tuesdays and Fridays.
4. *Return rule (developer example).* Raise a budget 20% when purchase ROAS is over 0.50, using 7-day click, the time preset that drops the most recent seven days (`LAST_ND_14_8`) and more than 192 hours (8 days) since creation. Reason `[I]`: the most recent days' 7-day-click purchases are still arriving, so a rule on them undercounts.

**Developer rules engine `[M]`.** Rules are standalone objects in a rules library. Schedule rules run at an interval (daily, hourly, every 30 minutes or custom half-hour slots); trigger rules (API only) evaluate as soon as metadata or Insights change, with metadata changes taking a few seconds and Insights changes a few minutes (99th percentile about 7.5 minutes). Execution types include notification, pause and unpause, budget and bid changes, rotate and rebalance budget. Schedule rules send a daily summary email at 12:30 AM in the account time zone when they took actions. Rebalance types listed are EVEN, PROPORTIONAL, NO_PAUSE_PROPORTIONAL and MATCHED_ONLY_PROPORTIONAL (the page's own example uses a fifth name, so verify); daily-budget ad sets move money only to daily-budget ad sets.

**Where.** Ads Manager: Automated rules (schedule options include custom days and times); or Ad sets → More → Create a new rule. API: `/adrules_library` `[M]`.

**Decision it drives.** Which routine actions to automate, and which to leave to the delivery system.

**Common mistakes.** Building a stop-loss rule on cost with a campaign budget; relying on a ROAS pause rule fed by Meta-only conversion data (section 3); stacking rules that act on the same ad set; reading "more rules" as "more control" when one rule's trigger interacts with the learning phase `[I]`.

Sources: F244–F260; F261–F304.

### 2.11 Dated changes that affect bidding and budget

| Date | Change | Source type |
|---|---|---|
| 2024-03-11 | `bid_amount` on ads no longer supported; ad set amount is the source of truth | Changelog `[M]` |
| 2024-06-24 | `ad_schedule_start_time` and `ad_schedule_end_time` on ads for manual sales, manual app and Advantage+ app campaigns | Changelog `[M]` |
| 2025-05-01 | `value_semantic_type` on the ad set promoted object for total-value campaigns | Changelog `[M]` |
| 2025-06-10 | Insights responses mirror Ads Manager attribution settings | Changelog `[M]` |
| 2025-08-18 | `is_adset_budget_sharing` added to campaign creation | Changelog `[M]` |
| 2025-10-08 (v24.0) | Daily budget flexibility 25% → 75%; weekly cap unchanged (gradual rollout); ad set budget sharing field required for ad set budgets; legacy Advantage+ shopping/app campaigns blocked from creation; placements: up to 5% spend on excluded placements for Sales and Leads | Changelog `[M]` |
| 2026-01-12 | 7-day and 28-day view windows return no data | Changelog `[M]` |
| 2026-06-22 | Value rules: `LOCATION_DMA` replaced by `LOCATION_COMSCORE_MARKET` | Developer page `[M]` |
| 2026-07-29 (v26.0) | Remaining legacy Advantage+ campaigns blocked from edits; campaigns using the existing-customer budget cap are paused | Changelog `[M]` |
| 2026 (gradual rollout; no date stated) | Leads, App promotion and Sales campaigns default to Advantage+ placements and ad sets no longer offer placement selection; Awareness, Traffic and Engagement still allow it | Help Centre `[M]` ([source](https://www.facebook.com/business/help/175741192481247), [source](https://www.facebook.com/business/help/196554084569964)) |
| 2027 | Bid multipliers API ends | Developer page `[M]` |

The retirement stages of the legacy campaign types and the existing-customer budget cap are in [03-campaign-structure](03-campaign-structure.md).

Sources: F42, F212, F152, F115, F193, F44, F194, F181, F305, F153, F45; F126, F128; F864

### 2.12 Ad editing errors and error codes

This section lists the errors that stop you from creating or editing an app install campaign for iOS 14 and later, and the plain rules for editing ads. Error code 1860014 has no description in the sources read, so it is not described here (see 5.1).

**iOS 14 campaign errors and what each means.** Developer pages list errors that appear when you create or edit an iOS 14 campaign through the Marketing API `[M]`. In plain words, "iOS 14 campaign" means an app install campaign for people on iOS 14.5 or later, where Apple's tracking prompt limits measurement (module 09, sections 2.6 and 2.7).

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

**Editing ads and the rules that decide it.**

- To edit ads in Ads Manager from a business Instagram account, that account must be linked to a Facebook Page `[M]`.
- You need an ad account admin role, or an admin must give you admin or advertiser role. Anyone with advertiser or admin role can publish, edit or delete ads, including ads they did not create; people and roles are managed in ad account settings `[M]`. Changing a budget requires admin access `[M]`.
- For ads about social issues, elections or politics, changing the ad disclaimer counts as a significant edit and restarts learning `[M]`.
- Active Instagram ads can have budget or duration edited from the Instagram app or instagram.com. In the app: Professional dashboard, then Ad tools, then View Insights below the ad. On instagram.com: Dashboard, then Edit under Manage ads `[M]`. An active Instagram ad's budget can only be increased; to lower it, end the ad and create a new one `[M]`.
- After you publish, a new ad is reviewed and shows the status PENDING_REVIEW, then ACTIVE once approved; pausing a campaign makes its ad sets and ads show CAMPAIGN_PAUSED `[M]`. For app campaigns, insert the link that matches the destination: website link, iOS deep link or Android deep link `[M]`.

**What you need before you can edit an ad.**

- **Page role.** To edit ads on a Facebook Page you must be a Page admin or have an admin assign you a Page role `[M]`. Changing the Page that represents an ad needs admin or advertiser permission `[M]`.
- **Pixel permission.** You need permission to any pixel used in an ad before you can edit that ad; an admin can grant it `[M]`.
- **Where the ad was made.** An ad created from Meta Business Suite or a Facebook Page cannot be edited, deleted or duplicated in Ads Manager; it must be handled in the tool where it was created `[M]`.
- **Deleted post.** An ad that uses a Page post which was later deleted from the Page cannot be edited; you need a new ad or a different post `[M]`.
- **Boosted content.** Once a post, story or reel is boosted, its ad goal, audience and creative cannot be changed `[M]`.

**What can change after publishing.** Published and draft campaigns can both be edited, but after publishing only a short list of settings can be changed and most others are locked `[M]`. The page lists these as changeable: a campaign's name and spending limit; the currency amount of a budget (only while budget optimisation is off); an ad's name; an ad's creative (headline, text, image and call to action) `[M]`. The call-to-action button cannot be edited on any ad that uses an existing post `[M]`. If selected ad sets use different saved audiences, editing the audience creates a new audience `[M]`. Changes to a campaign can take up to 15 minutes to take effect, as 2.6.1 says for budgets `[M]`.

Campaigns with more than 70 ad sets face limits on which edits can be made after publishing `[M]`. 2.6.2 already records that such a campaign cannot change its bid strategy or turn the campaign budget off.

**API error: "Creative Must Provide enroll_status for Standard Enhancements".** On API v17.0 and later, this error means you must follow Meta's Standard Enhancements guide when creating the creative `[M]`. The sources give no more detail on what the field contains.

**Ad recommendations webhook.** A **webhook** is a web address of yours that Meta calls when something happens. To receive ad recommendations this way, you make a subscription call with an app access token that registers the `ad_recommendations` field and sets your callback URL `[M]`. Meta then sends a verification GET request to the callback URL, and your endpoint must echo `hub.challenge`; otherwise the subscription does not succeed `[M]`.

Sources: F590–F592, F594–F603, F621, F629, F679, F865–F869, F917, F918, F926–F929; F959, F989–F991, F1024–F1038, F1043, F1047.


### 2.13 Profile visit and multidestination ads

**What they are.** A [**profile visit ad**](14-glossary.md#profile-visit-ad) is an ad whose result is a visit to an Instagram profile (destination `INSTAGRAM_PROFILE`), a Facebook Page (destination `FACEBOOK_PAGE`), or either one chosen per person (destination `INSTAGRAM_PROFILE_AND_FACEBOOK_PAGE`) `[M]`. The either-one version is a [**multidestination ad**](14-glossary.md#multidestination-ad) in the profile-visit sense: Meta sends each clicker to the Instagram profile or Facebook Page it predicts that person is most likely to engage with `[M]`. Meta uses "multidestination" a second time for messaging ads (click to multidestination), where one ad lets people start a conversation in Messenger, WhatsApp or Instagram Direct, set by the destination `MESSAGING_INSTAGRAM_DIRECT_MESSENGER_WHATSAPP` `[M]`. The two products share a name and billing rules, and differ in goal.

**Why the bid and budget rules look the same.** All of these ad sets bill when the ad is shown, so `billing_event` must be `IMPRESSIONS` on every page read `[M]`. That is the same unit as the bid arithmetic in 2.1: the bid strategy turns your goal into a per-impression bid `[I]`.

**Bid strategy and amount.** For click to Instagram, multidestination messaging and Facebook Page and Instagram profile visit ad sets, the allowed `bid_strategy` values are `LOWEST_COST_WITHOUT_CAP`, `LOWEST_COST_WITH_BID_CAP` and `COST_CAP`. `bid_amount` is required for the bid cap and the cost cap `[M]`. The ROAS goal (`LOWEST_COST_WITH_MIN_ROAS`) is not on any of these lists. Reading `[I]`: for these ad types there is no documented way to set a Min ROAS goal, which fits their goals (conversations, profile visits) having no purchase value to defend. Example `[I]`: a profile visit ad set with `COST_CAP` and a `bid_amount` of 2.00 in account currency asks for about USD 2.00 per profile visit on average; with the bid cap the 2.00 would be the most paid per predicted visit.

**Optimisation goal, objective and other required settings.**

| Ad type | Allowed objective | Optimisation goal | Other required settings |
|---|---|---|---|
| Click to Instagram | `OUTCOME_ENGAGEMENT`, `OUTCOME_SALES` or `OUTCOME_TRAFFIC` | Not fixed on the page read | `destination_type` `INSTAGRAM_DIRECT`; `promoted_object.page_id`; `special_ad_categories` field required |
| Click to multidestination (messaging) | Same three | `CONVERSATIONS` | `page_id`; WhatsApp needs a business number connected to the Page; Instagram needs a business account connected to the Page; special ad categories must be NONE or empty; default greeting "Hello! Can I get more info on this?" |
| Facebook Page visit | `OUTCOME_ENGAGEMENT` or `OUTCOME_TRAFFIC` | `PROFILE_VISIT` when the objective is traffic; `PROFILE_AND_PAGE_ENGAGEMENT` when it is engagement | `destination_type` `FACEBOOK_PAGE`; call to action `VISIT_PROFILE` |
| Instagram profile visit | `OUTCOME_ENGAGEMENT` or `OUTCOME_TRAFFIC` | As above | `destination_type` `INSTAGRAM_PROFILE`; Page must have a connected Instagram business account; call to action `VIEW_INSTAGRAM_PROFILE`; can be built from an existing Instagram post |
| Multidestination profile visit | `OUTCOME_ENGAGEMENT` or `OUTCOME_TRAFFIC` | As above | `INSTAGRAM_PROFILE_AND_FACEBOOK_PAGE`; both calls to action; `asset_feed_spec` type `UNIFIED_PROFILE_VISIT_DESTINATION` |

All are `[M]`. Special ad categories (housing, credit, employment, politics) are not supported for profile visit or multidestination ads, so the field must be NONE or an empty array `[M]`. Messaging multidestination creatives need `asset_feed_spec` type `DOF_MESSAGING_DESTINATION`, an `instagram_user_id`, and call-to-action entries matching the ad set destination `[M]`.

**Budget limits.** The daily and lifetime rules of 2.6 apply: a budget above 0 in account currency; a daily budget only for ad sets longer than 24 hours; a lifetime budget needs an end time `[M]`. An active Instagram ad promoted from the app can have its budget increased but not decreased; to decrease it, end the ad and create a new one `[M]`. Which performance goal needs a bigger budget follows Meta's rule that some results cost more (a conversion costs more than a landing page view) `[M]`; for a profile visit goal the daily budget rule of about ten times the cost of the performance goal applies by extension `[I]`: at USD 0.50 per profile visit, about USD 5 a day.

**Availability.** Creating profile visit ads through the Marketing API is in limited availability and rolling out gradually; advertisers without access can contact their Meta representative or create profile visit ads in Ads Manager `[M]`. Whether the budget and bid limits differ in Ads Manager is not stated.

**Mistakes.** Using `bid_strategy` ROAS goal for these ad types; leaving `end_time` empty with a lifetime budget; setting a daily budget on a same-day flight; assuming "multidestination" always means messaging.

**Fields shared by the profile visit pages.**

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

Bid limits: `bid_strategy` is optional on the Facebook Page visit page, and the allowed values are the three listed under Bid strategy and amount. No page found gives a minimum or maximum bid, a default strategy or a cost goal range for profile visit or multidestination ads `[I]`.

**Click-to-Instagram messaging ads.**

- Allowed optimisation goals depend on the campaign objective: ENGAGEMENT can optimise for CONVERSATIONS or LINK_CLICKS; SALES for CONVERSATIONS, OFFSITE_CONVERSIONS, LINK_CLICKS, IMPRESSIONS or REACH; TRAFFIC for CONVERSATIONS, LANDING_PAGE_VIEWS, LINK_CLICKS, IMPRESSIONS, REACH or POST_ENGAGEMENT `[M]`.
- The app user needs the permissions ads_management, pages_manage_ads, pages_read_engagement and pages_show_list; the creative needs `instagram_actor_id`, the Instagram Account ID `[M]`.
- The greeting message is customised with `page_welcome_message` under `object_story_spec`; the greeting and automated response can use the placeholders user_first_name, user_last_name, user_full_name and page_name `[M]`.
- When a post is used as an ad, the IABP ID can be given as `object_id` instead of `page_id` `[M]`.
- An ad is published through the API by a POST to `/<AD_ID>` with status ACTIVE; if no ad set status is given it defaults to ACTIVE `[M]`.

**Click-to-multidestination messaging ads.** Optimisation goals again depend on the objective. `start_time` defaults to the current time and ad set `status` to ACTIVE `[M]`. Inside `page_welcome_message`, icebreaker titles must be 80 characters or fewer, icebreaker responses 300 or fewer, and the message text 300 or fewer `[M]`. Each ad requires a creative (an existing `creative_id` or a new one with all required fields) `[M]`.

Sources: F593, F617–F620, F697–F709, F770, F772, F870–F918; F950–F958, F960–F988.


### 2.14 App campaigns on iOS 14.5 or later

**What it is.** App campaigns for iOS 14.5 or later are app install campaigns where Apple's tracking prompt means Meta measures results with Aggregated Event Measurement or SKAdNetwork instead of individual tracking (module 09). This section collects the limits that touch bids and budgets.

**Strategy and structure rules.** Meta's Help Centre recommends: use highest volume (lowest cost), optionally with a bid cap; if you use a cost cap, schedule ad sets for at least three days; use Advantage+ app campaign ads and an Advantage+ campaign budget, and test creative in other campaigns `[M]`. The developer error list adds that target cost is not available for iOS 14 campaigns, the objective must be app installs and the buying type auction (2.12) `[M]`. Sales, leads and app promotion campaigns have Advantage+ campaign budget on by default `[M]`. Standard limits for campaigns, ad sets and ads still apply to iOS 14+ audiences `[M]`.

The pages differ in names, so one question is open: the Help Centre allows a cost cap with three days, while the developer list says target cost is unavailable. A developer page states that target_cost was deprecated from Marketing API v9, that cost cap is to be used instead, and that campaigns on target_cost were paused `[M]` ([source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/overview/bid-strategy.md)). No page says target cost and cost cap are the same strategy, so read them as different `[I]`.

**Account and campaign limits.**

- Each app can have at most 24 campaigns for iOS 14+ app promotion `[M]`.
- An account running iOS 14+ campaigns can also run campaigns for iOS 13.7 or earlier and for Android; the iOS 14+ changes do not apply to those people `[M]`.
- You choose Aggregated Event Measurement or SKAdNetwork as the attribution method for iOS 14+ campaigns; create specific iOS 14+ campaigns when planning `[M]`.
- If the app sends events server to server, SKAdNetwork events are not sent automatically: set up the SKAdNetwork API in Events Manager `[M]`.
- The app must use Facebook SDK 8.0 or later and a minimum version of the measurement partner's SDK (no number on the page) `[M]`.
- The ad account needs permission from the app owner to run app installs for that app, and must have access to every app and pixel promoted object used in cross-channel setups `[M]`. Repeat the subscribed-apps call once for each ad account that should send events `[M]`. Some accounts cannot yet create iOS 14 campaigns; Meta says permission is coming `[M]`.
- Check running app campaigns in the Apps section of Advertising settings `[M]`.

**Error conditions for iOS 14 campaigns.** Meta's iOS 14 error-code reference lists conditions that stop a campaign from saving or publishing `[M]`:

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

**The help page for iOS 14+ campaigns says something different about size.** Meta's Help Centre states that each iOS 14+ campaign can have only one optimisation type; that each Advantage+ app campaign can contain only one ad set with one fixed optimisation choice; that manual setup is not supported for these campaigns (only Advantage+ setup); and that only auction buying is available, not reservation buying `[M]`. It advises consolidating (grouping campaigns and ad sets, using an existing product catalogue, avoiding audience overlap, using placement asset customisation and working with Meta business partners) and warns that creating such a campaign may mean adjusting ad accounts, campaigns and ad sets `[M]`.

The two pages disagree on the number of ad sets: the developer error reference says up to 5 per iOS 14 campaign, the Help Centre says one per Advantage+ app campaign. Neither page says which applies to which campaign type, so for an Advantage+ app campaign plan on one ad set and treat 5 as a ceiling from the error reference only `[I]`.

**Website and app conversions counted together.** Meta's page on omnichannel conversion optimisation says that when one impression leads to a website conversion, an in-app conversion, or both, all of those conversions count as optimised events `[M]`. Set-up rules on the same page: every `custom_event_type` in the app and the pixel must be the same event; every object store URL must be associated with the app ID in the app settings at developers.facebook.com; an ad needs a `tracking_specs` entry, and its `pixel_id` and `application_id` must match those in `promoted_object`; ad creation needs a creative as an ID or a spec; only one of ios, ipad or iphone may appear in `platform_specs` `[M]`. For Advantage+ catalog ads, `template_url_spec` sets deep links and can use dynamic fields such as product URL or ID; manual upload ads use `omnichannel_link_spec`, whose web URL must equal the link in `link_data` and whose `application_id` must match the one in `omnichannel_object` inside `promoted_object` `[M]`. Advertisers must insert the link matching their destination: a website link, an iOS deep link or an Android deep link `[M]`. Support for the SUBSCRIBE and START_TRIAL events is still under consideration, not confirmed `[M]`.

Sources: F596–F603, F611–F613, F621, F628–F630, F788, F919–F936; F938–F949, F992–F1005, F1055–F1062.


## 3. Practitioner evidence

All of this section is `[P]` unless a row says otherwise. Almost every author here is a vendor, agency or tool seller with a commercial interest; where the source sells a tool the table says "vendor". Meta publishes no controlled comparison of bid strategies, no scaling step size and no benchmark, so this evidence is what exists, not proof.

### 3.1 Bid strategies and how closely cost controls hit their targets

What the evidence amounts to: one agency's audit is the largest public data set on how closely a cost per result goal and a ROAS goal hit their targets; it exists in three write-ups that do not agree with one another, and its method is only partly published. The other items are opinions and product rules.

**The agency cost-control audit (Common Thread Collective, "CTC", an agency).** It is best read as the largest public data point, not as fact: the data are self-reported by the firm, its sample and results differ between its own write-ups within three weeks, and the bid-cap figures differ between the write-ups.

| Who and when | What they found | Conditions | Relation to section 2 |
|---|---|---|---|
| CTC article, 2026-08-06 | Cost per result goals delivered about 140% of target (example: a USD 78 goal gave about USD 108 per result). ROAS goals delivered about 96.5% of target in aggregate; 67% of accounts were more than 5% below target. Bid caps delivered 123% of target in a subset of about USD 3M | 253 accounts, about USD 200M, March 2025 to July 2026; vendor; method partly published | Agrees with Meta that an average goal is not a guarantee; the size of the overshoot has no Meta counterpart |
| CTC post on X, 2026-08-14 `[S]` (social post by the same firm, included because it is the same data set) | Cost per result goal 164.1% of target (a USD 50 goal averaged USD 82); ROAS goal 91.5% across USD 125M of spend with 7-day click (144 accounts; 95.9% average across 177 mature accounts); 74.7% of cost-goal episodes more than 5% above target and 67.6% of ROAS-goal episodes more than 5% below. Account spread: ROAS goal median 90.9%, range 66% to 128%, 33.9% of accounts within 10% of target; cost goal average 154.8%, median 147.0%, range 101% to 213%, 14% within 10% (150 accounts). Bid caps: USD 3.8M across 27 accounts, CPA 9.8% below target over all activity but 24.1% above target when weighted by spend | USD 181.9M comparable spend, 2025-03-12 to 2026-07-01. An "episode" had to run at least 3 active days and spend at least USD 100; change history starts 2025-03-12 | The same direction (cost goal over target, ROAS goal under) and the wide account-level spread are the consistent findings |
| CTC, 2026-08-25 | The cost per result goal hit its target less than half the time; ROAS goals came within several points of target at portfolio scale | 320 accounts, just under USD 1.5B, March to June 2026 | A different sample and a different statement of the cost-goal result from the 2026-08-06 article |
| CTC post, 2026-08-14 `[S]` | Re-scoring the same 7-day-click episodes with 1-day-view credit moved the ROAS goal from 91.5% to 119.2% of target and the cost per result goal from 164.1% to 116.5% | Same data set | Shows that how accurately a goal "hits" depends on which attribution setting counts the results (2.5) |

Until the method is shown, the three write-ups are unreliable: they cover different accounts and spend, and give two different cost-goal results within three weeks. The firm's own incrementality estimates are in 3.4.

**Other statements about strategies.**

| Who and when | What they found or do | Conditions | Relation to section 2 |
|---|---|---|---|
| AdManage (vendor), 2026-02-11, updated 2026-10-31 | Neither a cost cap nor a bid cap guarantees cost per acquisition, profit or full delivery; a bid cap limits the auction bid, not the cost per customer; use a native experiment, because duplicated ad sets are not randomised | Opinion | Agrees with 2.1 and 2.2.5 |
| Bullock (practitioner) | A bid cap limits the bid per estimated action and a cap that is too low can make the ad barely run; goal-based bidding moves bids above and below the target and balances on a weekly average | Opinion reading Meta's pages | Agrees |
| CTC | Bid cap is the default cost control in its accounts; it says it moved away from cost per result goal | Vendor | Disagrees: Meta recommends the cost per result goal for controlling cost |
| TheOptimizer (vendor) | Classes the five strategies into three that control cost and two that control spend or volume; says to test with two identical campaigns for 14 days and not to change strategy mid-campaign | Vendor; its own classification | Adds a test design; the classification is the author's |
| Flighted (vendor) | Highest value or ROAS goal for a varied catalogue; cost goal for a single product or subscription; highest volume in a product-launch test | No data | Compatible with Meta's advice that highest value works best when values differ |
| A vendor (unnamed in the sources) | Cost controls cut cost 15% to 25% | Unsourced | Not supported; conflicts with the CTC audit |
| CTC | Turning off ads over a cost threshold (stop-loss) had no discernible effect on account results | No sample for this finding | See 3.8 |

**Cost caps, bid caps and minimum ROAS.** Practitioners mostly repeat the cautions in section 2 (a cap guarantees nothing) and add three kinds of new material: the CTC audit's headline numbers, bid-shock recipes for new ad sets, and advice on running creative tests under a ROAS goal. None of the new numbers comes from a randomised test.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| AdManage (vendor), 2026-02-11 | A cost cap or bid cap guarantees neither cost per acquisition, profit nor full delivery; a hard cost goal can leave budget unspent; a restrictive bid cap cuts the auctions you can enter; raising the budget does not fix an unreachable goal and does not make a cap a spending limit; save settings and read delivery diagnostics before changing a cap; use a native experiment because duplicating a campaign is not randomised; log bid strategy, amount, budget, IDs and dates | Opinion, no sample | Agrees with 2.1, 2.2.3, 2.2.5 and 2.6.4 |
| AdManage (vendor), 2026-02-11 | Do not change bids, audiences, creative and budget together and then credit one of them | Opinion | Agrees with the advice that "each is a separate test" |
| agrowth.io (author), no date | Keep a manual bid cap at 3 to 5 times target CPA until the ad set gets past early auction resistance; then lower it in 10 to 15% steps, only while hourly spend stays above USD 10 an hour; run a new ad set on highest volume for its first 4 to 6 hours | Opinion; no data shown | Adds to section 2; Meta gives no formula for a first cap. Example `[I]`: a USD 25 target CPA gives a starting cap of USD 75 to 125; a USD 100 cap lowered once by 10 to 15% becomes USD 85 to 90 |
| Strike Social (agency), updated August 2025 | If a cost cap must stay, raise it gradually, starting with +20% | Opinion; Instagram ads | Compatible with Meta's "increase or remove the cap"; the 20% is the author's. Example `[I]`: a USD 40 cap becomes USD 48 |
| CTC (agency), 2026-08-06 | Study of USD 200 million across 253 accounts, March 2025 to July 2026, DTC ecommerce. Min ROAS campaigns delivered 96.5% of target weighted by spend, but 67% of accounts were more than 5% below target when measured one at a time. In one account an average bid of USD 78 gave about USD 108 per result under a cost per result goal. Bid cap delivered 123% of target in a USD 3 million subset, which the author calls a limitation. CTC then made bid cap its default | Self-reported; method partly published | These numbers are already in the table above; the new items are the account-by-account versus weighted split and the stated limitation |
| CTC (agency), 2026-08-25 | In a sample of 320 Meta accounts from March to June 2026, Min ROAS landed within several points of target at portfolio scale. The author recommends Min ROAS and target ROAS as the starting point, and cost caps and cost-per-result bidding for specific situations, not as the base of a structure; account-level results vary | Agency view from its own portfolio | Same sample as the earlier CTC row in this section. The source calls this "the Meta study"; the figures come from CTC and the 320 accounts advertise on Meta. It does not contradict the 96.5% (several points of 100% is compatible with 96.5%) |
| CTC author, 2026-08-06 | The cost per result goal does not adjust for the mix of order values in a catalogue, which the author links to its overshoot | Author explanation of the study; no test | Adds a mechanism. Illustration `[I]`: two purchases of USD 30 and USD 300 both cost USD 100 to win; a cost goal sees one result each, a ROAS goal sees ROAS 0.3 and 3.0 |
| CTC author, 2026-08-25 | Worked example: with a need of 2.0 ROAS and an incrementality factor of 1.2, set the on-platform target near 1.8 | Worked example, not data | Check: 2.0 ÷ 1.2 is 1.67, not 1.8 `[I]`. Use 1.67 if you accept the author's method |
| Jon Loomer, 2026-03-04 | Even when optimising for purchases, manual bid controls would likely cause very inconsistent delivery and results; they are most viable when the campaign optimises for purchases | Opinion; podcast; no data | Disagrees in tone with CTC's bid-cap default; Meta advises caution with bid caps too (2.2.5) |
| Segwise (vendor blog), no date | In tROAS campaigns most new ads in a batch get almost no spend over a full month (operators report it, no sample). Test new creatives in a separate ABO (ad set budget optimisation, meaning each ad set has its own budget) campaign; never set a tROAS target on a testing campaign; use cost caps or cost-per-result goals for tests; add a winner as a new ad inside the existing tROAS ad set rather than rebuilding it; tROAS suits proven winners with variable order values or large catalogues, not discovery | Opinion; quotes Gencomm and Kynship | Adds practice not covered in section 2. Meta says adding an ad is a significant edit (2.8), so the "add a winner" step carries a learning cost |
| Segwise (vendor blog), no date | Budget about USD 750 per creative concept for a purchase test at a USD 25 CPA aiming for 30 conversions; give testing 20 to 30% of spend; an overly strict tCPA or very high tROAS target can throttle bids and cut delivery (quoting Gencomm) | Author calculation, no own sample | Arithmetic checks: 25 × 30 = 750 `[I]`. The throttling statement agrees with Meta's note that a tight goal can stall delivery (2.2.7). Example `[I]`: 25% of a USD 10,000 month is USD 2,500 |

Sources: F306–F323; F324–F330; F614, F616, F634–F664, F682, F683

### 3.2 Starting values, minimum volume and under-delivery

What the evidence amounts to: practitioners mostly repeat Meta's own rules (a goal based on recent history, enough weekly results) and add stories about what goes wrong.

| Who and when | What they found or do | Conditions | Relation to section 2 |
|---|---|---|---|
| Flighted (vendor) | Set a cost or ROAS target from the trailing 30-day CPA or ROAS; aspirational targets cause under-delivery; an aggressive cap can stop an ad set leaving learning | No data | Agrees with Meta's 30-day rule |
| Vizup (agency) | A harder event needs a bigger budget (USD 20 a day optimised for purchases at USD 45 CPA is too low); options are an easier event, fewer ad sets or a bigger budget; a cost goal far below market cost makes Meta skip auctions | Illustrative | Agrees with 2.6.5: 20 ÷ 45 is under half a purchase a day |
| Loomer (practitioner) | Under-delivery causes: audience too small, an ad set spend minimum under a campaign budget, cost or bid controls, an optimisation event that cannot reach about 10 actions a day, dayparting, frequency caps on Reach campaigns, automated rules, poor performance, spending limits, Meta's daily spending limit. He attributes to Meta a recommendation of a budget for 10 optimised actions a day and about 50 a week per ad set | Opinion; the 10-a-day figure is not on a Meta page read | The weekly 50 agrees with Meta; the 10 a day does not appear in Meta's pages read |
| AdManage (vendor) | When a cost-controlled or bid-capped ad set does not spend, check approval, schedule, billing, eligibility and status first, then compare the goal or bid with account history | Opinion | Compatible with 2.2.7 |
| Stackmatix (vendor), date uncertain | Raise a bid cap that delivers nothing by 20% to 30%; set a bid cap at 1.2 to 1.5 times the target CPA | The page's date metadata disagrees with its on-page dates | Meta says "increase or remove" the cap without a size and gives no formula for the first value |
| TheOptimizer (vendor) | Set a bid cap with a 10% to 20% buffer above the maximum acceptable CPA | No data | Meta gives no formula; Meta's own example sets the cap 25% above its USD 40 loss threshold (USD 50) |
| LeadEnforce and Vizup (vendors) | The daily budget should be at least 5 times the target cost per acquisition (example: USD 10 goal, USD 50 a day), which they attribute to Meta | Both vendors | Agrees with Meta's Help Centre rule for the cost per result goal (2.6.5) |

**Starting values, audience size and under-delivery.** What the evidence amounts to: practitioners add numeric thresholds that Meta does not publish (audience floors, tracking scores, warm-up spend); none shows test data. Treat them as habits to test, not rules.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Agrowth.io author (undated) `[P]` | Estimated audience under 100,000 triggers a bidding penalty; 50,000 is the absolute floor for hyper-niche offers, below which delivery halts; shrinking below 100,000 raises CPM 150% to 300% compared with broad targeting in the same country | Author claims, no data; standard conversion campaigns, and restricted offers for the 50,000 figure | No official page read gives an audience floor; section 2 says only that a small audience can limit delivery |
| Same author `[P]` | Collect 20 to 30 micro-conversions on a higher-funnel event, then switch the ad set back to the main event | Method, no data | Partly agrees with Meta's option of a higher-funnel event (2.8) |
| Same author `[P]` | 72-hour warm-up at USD 20 to USD 50 a day on a new or unverified account before higher spend | New or unverified accounts; no data | Not in any official page here |
| Same author `[P]` | Event Match Quality below 6.0 is "critical" and triggers silent throttling; adding hashed email, hashed phone, fbc and fbp to an IP and user-agent setup lifts EMQ from about 4.2 to 8.5 or higher | Single example, no test data | Meta says better match quality gives better results, with no threshold |
| growwithsakib author, 2026-06-11 `[P]` | Recommends EMQ above 7.0 before launch (the same article also cites 6.0) | Opinion | Meta sets no pre-launch EMQ threshold; this is advice, not a rule |
| Triple Whale blog, 2026-02-06 (vendor) `[P]` | Do not overhaul tracking when EMQ falls only 0.5 to 1 point, especially if conversion volume and ROAS are normal | Opinion | Compatible; no official figure |
| growwithsakib author, 2026-06-11 `[P]` | Audience of 500,000 to 2 million for standard campaigns | Opinion | No official figure |
| AdManage (vendor), 2026-02-11 `[P]` | A test arm that spends little may not produce enough data to judge | Opinion | Agrees with the learning arithmetic (2.6.5) |
| Jon Loomer podcast answer, 2026-03-04 `[P]` | A USD 10 cost per result goal does not guarantee reaching USD 10; if cost per purchase cannot be held at the goal, expect throttled delivery | Opinion, no data | Agrees with Meta that goals are not guarantees (2.2.3) |

Sources: F331–F333, F199, F334–F340, F186; F1070–F1077, F1092, F1094, F1097, F1098, F1125

### 3.3 Value optimisation and value rules

What the evidence amounts to: no source read reports a measured result for value rules; there is arithmetic, caution and conflicting statements about limits and eligibility.

| Who and when | What they found or do | Conditions | Relation to section 2 |
|---|---|---|---|
| PPC Land (trade press), 2026-01-06 | Each rule can raise bids up to 1,000% or lower them by 90%; up to 10 rules per set; two criteria per rule; placement-specific rules (25 placements) from 2025-07-25; not available for ROAS goal, bid cap, maximise-value performance goals or special ad categories; the setup screen warns overall cost per result may rise and requires a tick box | Needs an official check | The limits agree with Meta's developer page; "two criteria" disagrees (Meta's page says up to 4); the eligibility list is not on any Meta page read |
| PPC Land, 2025 | Value rules were available to all accounts by 2025-08-20; the 2025-06-04 announcement (reported from Meta) covered value optimisation expansion, incremental attribution rollout, profit-margin value optimisation and custom attribution | Not read directly | Adds dates; none confirmed by a Meta page read |
| TheOptimizer (vendor) | A value rule multiplies the bid term, so +50% is a 50% higher bid; illustration: 100 conversions at USD 45 CPA could become 85 at USD 55 with +60% on a high-lifetime-value segment; a segment that is 60% of the audience at +50% can exhaust the budget earlier; up to 6 rule sets per account; demographic ad sets multiply the learning requirement (four ad sets need about 200 events a week against 50 for one) | Hypothetical arithmetic | Agrees on mechanism; The "6" matches the developer page read in full on 1 December 2026; an earlier partial reading said 20. |
| Breznica (LinkedIn, 2025-12-15, via PPC Land); CustomerLabs (2025-12-15); Loomer guide (2026-01-02, via PPC Land) | Use value rules only with clear lifetime-value or profit differences by segment and stable tracking; they underperform when value assumptions are untested or volume is low; check the most valuable customers in your CRM first and do not assume value rules are required | Opinion | Agrees with Meta's caution that overall cost per result may rise |
| TheOptimizer (vendor) | Cost cap plus value rules is the best-performing combination; highest volume plus value rules gives no ceiling | No data | PPC Land's list of excluded strategies does not name the cost per result goal, so the two statements do not directly contradict; no Meta page read settles which strategies accept value rules |
| CTC (vendor) | Default ecommerce setup uses value optimisation with a ROAS floor and ad-set-level ROAS targets (acquisition 1.14, retention 0.60) | Vendor; figures match its incrementality estimates (3.4) | Compatible with 2.2.4 |
| A practitioner (cited by PPC Land) | The value-rules breakdown appears only for campaigns with rule sets applied; Meta has not published the full metric list | Not verified | Agrees with Meta's page that a breakdown by rule exists |
| Flighted (vendor) | Highest value and ROAS goal need conversion value tracking | | Agrees |

**Value goals and ROAS.**

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| CTC author, 2026-08-06 | A cost per result goal ignores the mix of order values, which the author ties to its overshoot | Author explanation | Adds a reason why a value-based goal can hit its target more closely; the argument in 2.3 (expected value per impression) points the same way `[I]` |
| CTC author, 2026-08-25 | Incrementality worked example: 2.0 ROAS needed, factor 1.2, target "about 1.8" | Not tested data | Arithmetic gives 1.67 `[I]` |
| growwithsakib.com (blog), 2026-06-11 | Some accounts saw ROAS fall 15 to 40% during the Andromeda rollout (Meta's ad-retrieval system update), which the author blames on attribution changes | Unsourced claim attributed to the platform; no sample | No Meta page read says this; treat as unverified |
| PPC Land (trade press), 2026-09-23 | One unnamed advertiser's ROAS rose from 1.8 to 3.2 after merging three USD 50-a-day ad sets into one USD 150-a-day Advantage+ campaign | One account; period not stated | Consistent with Meta's advice to consolidate (2.8); one case only. The budget is unchanged in total (3 × 50 = 150 `[I]`) |

Sources: F341, F342, F157, F343–F346, F160, F347–F352, F137–F140, F353, F354; F682–F685

### 3.4 Attribution setting and incremental attribution

What the evidence amounts to: three vendor datasets, none independent, point different ways; one incrementality vendor's own tests reverse between periods. The conclusion is that the question is unsettled and must be tested in your account.

| Who and when | What they found or do | Conditions | Relation to section 2 |
|---|---|---|---|
| Haus (vendor), 2025-05-22 (Dr. Squatch) | 7-day click beat 1-day click: +6.51% incremental new revenue; it also led on total revenue and direct-to-consumer orders; the brand then moved to 7-day click and planned an account-level re-test | A two-cell geo test, no holdout, 2 weeks; 80% of US spend on 1-day click against 20% on 7-day click; one brand | Shows the window changes measured outcome; one test with a vendor's interest |
| Loomer, 2025-03-26 and 2025-06-09 | Default is 7-day click and 1-day view (March) or 7-day click, 1-day view and 1-day engaged view for video (June); click attribution counts any click; 28-day click can be selected in comparison; 1-day click is the most accurate read of immediate impact; recommends 7-day click plus 1-day view for purchases and 1-day click for free conversions | Opinion | Meta's Results-metric page names 7-day click, 1-day view and 1-day engagement as the default `[M]`; his March description is an older default and his "any click" description predates Meta's 3 March 2026 redefinition (link clicks only) |
| CTC | Its default optimisation window is 7-day click; it uses 7-day click plus 1-day view only for low budgets, high order values or little organic traffic; it says 7-day click slightly under-reports incremental impact | Vendor; its own test database | Consistent with the options in 2.5 |
| CTC, reported June 2025 | An A/B of identical ads and budget differing only in setting (standard 7-day click against incremental attribution) reported USD 3,800 of conversion value in the incremental arm against USD 3,100 | Two cells, about two weeks, spend and CPA not given; one test. "18% more" matches the USD 700 gap as a share of USD 3,800 (18.4%); as a share of USD 3,100 it is 22.6% | Single test, no spend or cost data; CTC says incremental attribution is always on and could replace geo holdouts |
| AnyTrack (vendor), April 2025 | A 20% or larger gain in measured conversion impact | Not described | Agrees in direction; launch dates in the sources conflict (April, 4 June, "just rolled out" June 2025) |
| One incrementality vendor (see [10-measurement](10-measurement.md)) | Its own tests of optimising for incremental attribution reversed between periods: 0.80 times for July 2024 to June 2025, then 1.26 times for July 2025 to June 2026 | Vendor; method in 10 | Unsettled |
| CTC geo holdouts | Median incrementality factor on Meta 7-day-click revenue of 1.14 across 45 tests (one write-up says 1.15); incremental ROAS 1.14 for acquisition (63% incrementality) and 0.60 for retention (6%); benchmarks shift with seasonality, spend, customer mix, window and bidding type, so tests are re-run quarterly; CTC cites a database of 640 or more experiments from Haus as similar (not checked) | Vendor | Not a Meta statement; do not carry the factors into your own account |

Sources: F355, F356, F154, F357–F360, F155–F158, F343, F361–F365, F159, F366, F367, F160, F161; F328, F368.

### 3.5 Budgets, structure and scheduling

What the evidence amounts to: opinion on when to give a campaign one pooled budget and when to fix budgets by ad set, minimum budgets quoted as rules of thumb, and untested scheduling frameworks. Meta's comparison page says who each budget type suits but does not name scaling (2.6.2).

| Who and when | What they found or do | Conditions | Relation to section 2 |
|---|---|---|---|
| Vizup (agency) | Ad set budgets give each ad set a fixed share (suits testing); a campaign budget shifts spend to cheaper conversions (suits scaling, can starve tests); practical floor for a new campaign USD 50 to 150 a day, technical minimum about USD 1 a day for some campaigns; USD 60 a day supports one or two focused ad sets better than six; cut budgets late in the day in small steps | Opinion | Agrees with 2.6.2 and 2.6.5; the technical minimum is not on a Meta page read |
| Stackmatix (vendor), date uncertain | 70/30 prospecting and retargeting split and two to three ad sets per campaign at about USD 3,000 a month; spread budgets stop ad sets leaving learning | No data | Agrees with the learning arithmetic in direction |
| Relevant Audience (agency) | A campaign budget needs one budget type and one bid strategy across ad sets; money moves to the ad sets with the lowest cost per result | Opinion | Agrees with Meta's developer pages |
| CTC | Set budgets high ("inflated") and let a ROAS floor or cost goal govern efficiency; constrained budgets with no cost control are "backwards"; it cites a Meta "liquidity" idea without checking | Vendor; unverified | Consistent with 2.2.7: a high budget with a tight goal leaves the ad set bid-constrained `[I]`; no Meta page read states the idea |
| Loomer | Avoid ad set minimum spends under a campaign budget except in extreme cases | Opinion | Agrees with Meta that minimums are best effort |
| Loomer, 2025-03 note | Daily budget flexibility and budget scheduling rolled out to some accounts in November 2023 | Not confirmed by Meta | Meta's changelog dates only the rise from 25% to 75% (2025-10-08) |
| Loomer (budget scheduling) | A budget can hold up to 50 scheduled increases, each an amount or a percentage with start and end times; outside them the budget returns to the original amount; he does not know whether scheduled increases restart learning | Opinion | Agrees with the 50-period limit; the learning question is unanswered |
| LeadEnforce (vendor) | A dayparting test framework: five time blocks (5 to 9am, 9am to 12pm, 12 to 5pm, 5 to 9pm, 9pm to 2am), duplicate campaigns limited to a block or time rules, fixed budget, creative and targeting, 7 to 14 days per variation; test weekdays against weekends, then single days | No measured result | A test design, not evidence |
| Vizup and Loomer | Ad scheduling needs a lifetime budget | | Agrees with 2.7 |

**Budgets.**

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| agrowth.io (author), no date | Fresh or unverified accounts that launch campaigns with high daily budgets trigger Meta's automated risk filter | Author claim; no data | No Meta page read says this; it cannot be confirmed here |
| Tripledart (agency), 2026-10-27 | For a saturated ad set, cut the daily budget to about 60 to 70% of the original to match what the audience can deliver | Opinion, FAQ-level, no sample | Not stated by Meta; example `[I]`: USD 100 becomes USD 60 to 70 |
| AdManage (vendor), 2026-02-11, quoting Meta's guide | With Advantage+ campaign budget, set the bid strategy at campaign creation and enter the control amount in each ad set's Performance goal section | Quotes Meta; UI may change | Agrees with 2.2 |

Sources: F369, F197, F370, F371, F198, F372, F199, F185, F373, F186, F363, F374, F217; F805–F807

### 3.6 Scaling and learning

What the evidence amounts to: step sizes range from "a few percent" to "double", each is the author's habit, and no source reports a before-and-after test of any step size. Meta gives no percentage.

| Who and when | Step or rule | Conditions | Relation to section 2 |
|---|---|---|---|
| Meta | Gradually; bids no more than weekly; at least three weeks of running first | Help Centre `[M]` | The reference point; no percentage |
| Flighted (vendor) | 20% to 30% every 2 to 3 days (for example USD 500 to USD 1,000 in about two weeks); doubling overnight puts cost per acquisition typically 20% to 40% above the optimised level (unsourced figure); ready to scale when out of learning (about 50 conversions a week per ad set), with 5 to 7 days of stable results and day-over-day swings under 30%; watch cost per acquisition up more than 20% week on week, platform ROAS holding while back-end ROAS falls, rising frequency and a first-time impression rate under 50% | Heuristic | Not Meta thresholds; the 50 a week agrees |
| AnyTrack (vendor) | When ROAS is above target for a set window, raise the daily budget 20%, capped at +50% a week (example: 1.3 times target for 3 days; a target of 3.0 with at least 10 results) | Author's thresholds | Not Meta thresholds |
| AdLibrary (heuristic) | Ladder by headroom over target ROAS: at target move 10% to 20%; 30% to 50% above target, +20% to +40%; 50% to 100% above, +50% to +100%; 2 to 3 times target, roughly double (the 10% to 30% band is empty in the extracted table). Cadence: about USD 100 a day means one change every 3 to 4 days; about USD 1,000 a day roughly daily reviews; USD 5,000 and up a midday increase-only step. Under a campaign budget one change can send several ad sets back into learning, with no percentage given | Heuristic; not tested | Not a Meta threshold |
| Loomer | Increase the budget to scale and lower it if results disappoint; costs almost always rise as spend rises; an older rule of 5%, 10% or 20% steps existed because increases could restart learning; a budget increase on a high-performing ad set no longer restarts learning in the current period (opinion) | Opinion | Meta gives no such statement |
| Loomer (community example) | A Meta "recommended budget increase" alert under a campaign budget showed USD 100 to USD 179 "without reentering the learning phase" | One community example, not seen in his own accounts | Meta's own examples are USD 100 to 101 and USD 100 to 1,000; the USD 179 is the only explicit safe amount in any source |
| Stackmatix (vendor) | Wait 2 weeks on Meta before judging; a bid-strategy change starts learning and needs 3 to 5 days; raise bid caps 20% to 30% and front-load budget ahead of seasonal peaks | Page date uncertain | Meta says a bid strategy change is a significant edit |
| Step discipline (practitioner) | Raise the budget modestly, wait at least 3 days, keep the step if cost per result stays at target, otherwise return to the previous budget (not below); keep a dated change log; scale the ad set that hits its CPA or ROAS target, not the one with most clicks; require stable cost per result over 7 to 14 days and learning exited | Opinion | Compatible with 2.8 |
| Relevant Audience (agency) | Scale by duplicating a winning ad set; each duplicate starts its own learning and two copies on the same audience compete | Opinion | Meta recommends combining ad sets (2.8); see 4.1 for the opposite view from social authors |
| Loomer, on the opportunity score | A recommendation to "consider increasing the budget" with a projection of 29% more conversions for advertisers who followed it over 28 days; no amount given | One account, undated | Meta says the score does not reflect performance |
| Practitioner explanation | Doubling a daily budget overnight means bidding into more expensive auctions and reaching people further from the best converters, so cost per result often rises even without a learning reset | Untested | Consistent with 2.8 |

**Scaling, learning resets and tracking.**

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| growwithsakib.com (blog), 2026-06-11 | Each learning reset costs about 5 to 15% ROAS for the following week; learning-phase CPAs are typically 20 to 50% above post-learning averages; budget changes above 20% always reset; some accounts see resets below 20% after Andromeda; the April 2026 Andromeda update tightened what counts as a significant edit; pausing 7 or more days resets; raise budgets in 20% steps every 3 to 4 days and never more than 20% in one edit; Event Match Quality (EMQ) below 6.0 slows learning exit (the same article elsewhere recommends 7.0) | Opinion; no sample or source; self-contradictory on EMQ | Meta gives no percentage (module 2.8); the seven-day pause agrees; the rest is unsupported. Example `[I]`: 20% steps on USD 200 give USD 240, then USD 288 |
| PPC Land (trade press), 2026-09-23 | Meta treats targeting, placement, optimisation event or bid strategy changes, a new ad, pausing over seven days, and large budget or bid changes as significant edits | Quotes Meta documentation; ad set level | Agrees with 2.8 |
| Segwise (vendor blog), no date | Editing budget, audience or bid on a live ad set resets learning; moving a winning creative from a test campaign to a scaling campaign resets learning on both campaigns (quoting Kynship); about 50 optimisation events in 7 days exit learning | Opinion; the 50 quotes Meta guidance | The 50 agrees; "any edit resets" is stronger than Meta's size-dependent rule |
| Strike Social (agency), updated August 2025 | Switch from a manual bid or cost cap to highest volume when ads are not delivering; significant edits to targeting, creative or bidding in learning reset it; about 50 events in 7 days to exit | Opinion; Instagram | Agrees with Meta's "increase or remove" advice for stalled caps |
| Tripledart (agency), 2026-10-27 | Advantage+ bid strategy on prospecting campaigns caused 34.7% over-delivery when auction competition dropped, by widening the audience; over-delivery is fixed with bid or budget caps, under-delivery with audience expansion or creative refresh | Author's B2B software accounts; no sample size or period | Not stated by Meta; "Advantage+ bid strategy" is not a Meta strategy name (2.2) |
| agrowth.io (author), no date | A deduplication error rate above 5% makes Meta discard server signals; event_id must match 100% between browser and server events; a browser-only pixel can lose up to 50% of conversion signals | Opinion; no data | Not stated by Meta in the pages read; the signal rules belong to [02-signals](02-signals.md) |
| AdManage (vendor), 2026-02-11 | Log the bid strategy, control amount, budget, IDs, dates and every later change | Opinion | Agrees with the advice to "keep a dated change log" (3.6) |

**Learning phase, creative testing and review (practitioner).** What the evidence amounts to: one case study and several unsourced timing claims; the learning threshold itself matches Meta's.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| growwithsakib author, 2026-06-11, agency-reported `[P]` | A professional services client with 8 to 12 qualified leads a week ran a Landing Page View campaign to build a retargeting pool, then a Lead campaign to that pool; the warm pool converted at 12% to leads, gave 50+ leads a week, left learning in under a week, and cost per lead fell 40% | One client; region not given | Consistent with Meta's advice to use an easier event when volume is low (2.2.7); single case |
| Same author `[P]` | Learning exit went from 4 to 7 days to 7 to 14 days after Andromeda (the author dates its global rollout to January 2026); Advantage+ Shopping exits in 3 to 5 days against 7 to 14 for manual | Opinion, no sample; the date has no source | Not stated in official pages here |
| Same author `[P]` | AddToCart, InitiateCheckout and ViewContent events do not count toward a Purchase-optimised ad set's threshold | Opinion | Consistent with Meta counting only the optimised event `[I]` |
| Same author `[P]` | For a GBP 40 target CPA a Purchase ad set needs about GBP 285 a day; frequency above 3 to 4 signals fatigue; 6 to 10 distinct creative concepts per campaign | Opinion | The GBP figure is (40 x 50) / 7 = 285.7 `[I]`, the same arithmetic as 2.6.5 |
| Segwise author `[P]` | Cut a creative that shows nothing after 48 to 72 hours and USD 50 to USD 100 of spend; Kynship (quoted) cuts after two weeks; purchases are often only 1 to 5 percent of clicks, so purchase creatives get little signal | Opinion, no sample | Not in official pages here |
| Strike Social author, article updated August 2025 `[P]` | Ad review usually takes up to 24 hours; request manual review after 48 hours; editing an ad under review resets review; widen a lookalike to 3% to 5% instead of 1%; a custom audience under 1,000 may be too small; check text over 20% of an image (an older Meta rule, unsourced); delivery starts within a few hours of approval | Instagram ads; opinion | Review time agrees with Meta's help pages; the rest has no official counterpart here |

Sources: F375, F376, F225, F226, F369, F377, F378, F227, F379–F386, F337, F387–F389, F229, F390–F394, F75, F395–F398; F615, F837–F855; F1074, F1083–F1089, F1091, F1093, F1095, F1096, F1099–F1108

### 3.7 Pacing and bidding theory outside Meta

What the evidence amounts to: academic papers show that budget pacing is a well-studied problem with computable solutions; none says Meta uses a particular algorithm.

| Who and when | What they found | Conditions | Relation to section 2 |
|---|---|---|---|
| Academic papers on multiplicative pacing (2017 and 2018; authors not named in the sources read) | Each buyer scales its bids by one pacing multiplier between 0 and 1, applied to every auction; an equilibrium exists; one equilibrium can be inefficient; finding the best one is hard (NP-hard); multiple equilibria are rare in random test cases | Not Meta's production system | A multiplier of 0.6 on a value of USD 40 per action would mean a bid of USD 24 in every auction `[I]`; Meta describes raising or lowering the bid auction by auction, which is compatible with this idea but not stated to be it |
| Same literature | Bidders on real platforms use a proxy bidder, so per-auction incentive analysis does not apply directly | | Consistent with the system placing bids for you (2.1) |

**Pacing alerts and spend variance.** One agency (Tripledart, a B2B software agency, article of 2026-10-27) describes a pacing practice. All numbers are from its own accounts and no sample size or period is given.

| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| Tripledart (agency), 2026-10-27 | Week-over-week spend variance was 37% for campaigns with unmonitored pacing and under 8% for accounts monitored by AI | Author's own accounts; sample not stated | Not stated by Meta; no control group |
| Tripledart, 2026-10-27 | In one account after a 3-week audit, a weekly pacing report cut spend variance from 37% to under 8% within 7 days | One B2B software account | A single before-and-after; no control |
| Tripledart, 2026-10-27 | In the same account the lookalike ad set took 60% of the prospecting budget and the interest-based ad set 40%, which campaign-level pacing hid | Two ad sets under one campaign | Consistent with Meta's statement that spend may concentrate on one ad set; Meta says judge at campaign level (2.6), so this practice disagrees in emphasis |
| Tripledart, 2026-10-27 | Use a 15% spend-variance alert for daily checks and 10% for weekly roll-ups; trigger it only after three consecutive days over threshold | Opinion; no sample | The thresholds are the author's. Meta's daily flexibility is up to 75% either way (2.6), so a 15% daily alert will fire often unless the three-day rule is used `[I]`. Example: expected spend USD 1,000 a day, alert outside USD 850 to 1,150 |

**Pacing seen in one account.** What the evidence amounts to: one agency's 30-day audit of a B2B software account (3 campaigns, USD 300 a day combined) shows pacing swinging both ways; the thresholds the agency draws from it are its own.
| Who and when | What they found or do | Conditions | How it relates to the official rules |
|---|---|---|---|
| TripleDart (agency), 2026-10-27 `[P]` | Prospecting averaged USD 134.72 a day against a USD 100 budget; retargeting spent only USD 72.41 against USD 100 | 14 days; 3 campaigns, USD 300 a day | The overspend is consistent with the daily flexibility rule (up to 75% above the daily budget); retargeting spent USD 72.41 of USD 100, which is inside the lower side of the daily flexibility (2.6.1), though no official page explains why it under-spent `[I]` |
| Same `[P]` | Week two total USD 1,460 against a USD 2,100 target (30% under); week three USD 2,808 (34% over) | Days 5-11 and 12-18 of a product launch | 7 x USD 300 = USD 2,100 `[I]`; 1,460 is 69.5% and 2,808 is 133.7% of it `[I]`. The rule in 2.6.1 is that a week never exceeds seven times the daily budget, so a 34% overshoot would conflict with it; the source does not explain the gap (see 5.1) |
| Same `[P]` | Prospecting CPA went from USD 48 (week two) to USD 113 (week four) while spend ran over plan; CPM rose from USD 17.11 to USD 20.88 in week three | Same account | Illustrates Meta's statement that costs rise as cheap events are used up (2.9) |
| Same `[P]` | Retargeting frequency reached 2.25 by week four while spend fell; the team cut retargeting from USD 100 to USD 60 a day and moved USD 40 a day to the lookalike ad set with the best CPA (USD 48) | Week four | An example of reallocating by hand what a campaign budget would do automatically |
| Same, as the agency's rules `[P]` | Investigate a CPM rise above 20% over the trailing 7-day average; flag an ad set when weekly frequency rises more than 0.3 or CPM rises more than 20% week on week; retargeting frequency above 2.0 a week and prospecting above 2.5 signal saturation; track frequency per ad set because campaign averages hide an ad set at 2.5; review ad-set spend variance under 15% | Author's rules of thumb, no sample | No official thresholds exist |
| Same `[P]` | In over 90% of audited cases under-delivery was caused by frequency above 2.0, narrow targeting or creative fatigue | Agency's own claim, sample not stated | Partly agrees with Meta's list of fatigue causes (2.2.7) |

Sources: F399–F403; F859–F863; F1109–F1124

### 3.8 Automated rules

| Who and when | What they found or do | Conditions | Relation to section 2 |
|---|---|---|---|
| AnyTrack (vendor) | Pause an ad set when cost per result passes a threshold after a minimum spend and only outside learning (example: cost per purchase above USD 75 with spend above USD 100); five rules: pause at 2 times target CPA with zero conversions (3-day lookback), scale as in 3.6, lower the bid 30% in hours when CPA is 1.5 times the average, raise weekend budget 15% when CPM falls 15%, pause an ad when frequency is above 3.5 and click-through rate is down more than 25% (7-day lookback) | No data; may be incompatible with Meta's rule if a campaign budget is on (2.10) | Not tested |
| AnyTrack | Meta-only conversion data misses 20% to 30% of conversions since iOS 14.5, so ROAS pause rules built on it can stop profitable ad sets | Unsourced | Plausible direction; see [10-measurement](10-measurement.md) |
| TheOptimizer (vendor) | Its tool runs rules every 10 minutes; examples: pause at CPA above USD 50 for 3 days; raise the budget 20% after 7 stable days | Vendor product | Its interval is its own product, not Meta's |
| CTC | Stop-loss rules that turn off ads over a cost threshold had no discernible effect on account results | No sample for this finding | Unreconciled with the vendors' recommendations; no test on either side |

Sources: F309, F404, F405, F387, F406, F407, F323.

### 3.9 Benchmarks

What the evidence amounts to: benchmark figures come from vendors' own customers or aggregators; they differ in sample, period and definition, so none of them is "the" benchmark, and Meta publishes none for cost per result, CPM or ROAS. Use the data window, not the page's metadata date.

| Source and date | Sample and window | Figures |
|---|---|---|
| Influee (vendor, using Triple Whale data) | About 35,000 accounts; January to December 2025 | CPM up 20.03% across all 15 industries; click-through rate (CTR) up 13.5%; conversion rate up 8.29%; CPA up 1.04% with a platform median of USD 38.19 (vertical range USD 29.99 to 49.48; Health and Wellness USD 38.55, up 12.64%; Beauty USD 37.92; Apparel USD 36.76; the author calls USD 35 to 40 normal for core direct-to-consumer (DTC) verticals); median ROAS 1.86 (12 of 15 industries improved; the author calls 1.5 to 2.5 normal); 68.31% of budget on Meta; highest CPM Health and Wellness USD 20.70, up 38.03% |
| Triple Whale (vendor) | More than 41,000 brands, 17 verticals; 2025-11-01 to 2026-10-31 (page metadata says 2024-11-11); the vendor's own customers, not all advertisers | CPA USD 39.73 (up 4.24% from USD 38.11); CPM USD 15.72 (up 13.64% from USD 13.83); ROAS 1.88 (up 1.48% from 1.85); conversion rate 1.51%; CTR 2.48%; average order USD 74.62; 67.34% of budget on Meta. Lowest CPA E-learning and Online Courses USD 27.92; highest Travel Accessories and Luggage USD 52.30; 14 of 17 verticals more expensive. CPM rose in all 17 verticals (+2.06% to +30.70%); lowest Automotive USD 10.65, highest Health and Wellness USD 22.44. ROAS improved in 13 of 17; highest Automotive 2.75, lowest Media and Publishing 1.09 |
| Digital Applied (compiler of WordStream/LocaliQ and Triple Whale), published 2026-04-05, checked 2026-09-22 | WordStream/LocaliQ 2026 US medians; Triple Whale prior-year | Traffic campaign cost per click (CPC) USD 0.60 (2025: USD 0.70); lead campaign CPC USD 1.80; cost per lead USD 27.39 (2025: USD 27.66). Triple Whale prior year: CPM up 13.2%; CPA up 3.1%; CTR 2.06%; conversion rate 1.60%; median ROAS 1.86 |
| Lebesgue (AI marketing tool vendor), 2026-09-07 | Stores with USD 100 to 200 average order; data source not described on the page | Median ROAS from 1.82 (Food, Beverage and Pet) to 4.17 (Home and Lifestyle). Fashion CPM USD 6.67 at orders under USD 50 against USD 15.24 above USD 200; at USD 200 and above CPM runs from USD 9.95 (Services and Other) to USD 21.67 (Jewellery and Accessories) |
| Flighted (vendor) | Source unnamed; as of Q1 2026 | Meta's average price per ad up 12% year on year |

An aggregator's page (Foundry Co, 2026-04-30) is not used: its "CPA up 38%" matches the median level of another vendor's page and is most likely mislabelled, and its ROAS range does not match any labelled source. In summary, the two largest vendor panels show CPM rising 13% to 20% year on year and a median ROAS of about 1.9 in different windows.

Sources: F408–F424.

## 4. Field hypotheses (untested)

Each row is a hypothesis, not advice. The tests in the third column are ours `[I]`; none has been run. Section 4.1 is `[S]` (social posts and creator videos without disclosed data; the creator-video items are available only through AI-generated summaries of the videos). Section 4.2 is `[A]` (answers from Meta's AI business assistant, 2026-11-30, which are not Meta pages).

### 4.1 Social posts and creator videos `[S]`

**Behaviour of the strategies**

| Who and when | Claim | How to test it | Relation to Meta's statements |
|---|---|---|---|
| Creator videos, 2026 | A cost cap prioritises scale and a bid cap prioritises efficiency; a cost cap sets an average target and allows daily fluctuation, a bid cap is a strict ceiling with no averaging | Run both on the same budget in a native experiment for at least 14 days and compare volume and cost per result | Agrees with Meta's average-versus-ceiling distinction; "scale versus efficiency" is not a Meta statement |
| Antonio Ventre, 2026-03-19 | The bid cap is the most underused scaling lever | As above, in a campaign that has a stable cost history | Meta recommends the cost per result goal for cost control |
| Yoni Levy, 2022-11-18 | A cost per result goal treats the target as a goal, not a cap, so it can exceed the target to keep delivery steady and gives more volume and faster exit from learning than bid caps | Compare time to 50 results in two matched ad sets | Agrees that the goal is not a guarantee; the learning claim is not on a Meta page |
| Author (seasonal business), 2024-03 | Bid caps under-spend; an average-cost target spends more easily | Track spend as a share of budget for each | Meta says a cost goal may spend less than the budget and a low bid cap may win fewer auctions, so both can under-spend |
| Andrei Lunev, 2024-11-24 | Cost-capped campaign budgets with 3 to 5 ads each spiked spend on day one and fell to cents a day within days; Meta bids above the cost cap on day one to learn faster | Log hourly spend on day one for several launches | Meta describes weekly averages; no Meta page says it bids above the cap on day one |
| Antonio Ventre, 2026-04-05 | Bid caps let spend rise when CPMs drop (for example Black Friday) and protect efficiency when CPMs rise | Compare spend and CPM through a seasonal swing | Consistent with a cap acting on the bid per estimated action, not stated by Meta |
| Author, date not given | In highest volume, the last dollar spent earns the lowest ROAS of the day, so manual bids must sit well below the average of the rest of the spend | Compare the ROAS of the final share of daily spend with the daily average | Consistent with Meta's statement that costs rise as cheap opportunities run out (2.2.1) |
| Andrew Faris (vendor coaching), 2025-06 | Highest volume, bid cap and cost cap ask Meta to optimise for spend and purchase count; "Target ROAS" adds order value | Not a testable claim | Agrees in substance; "Target ROAS" is not a Meta name (Meta: ROAS goal) |
| Andrew Faris, 2025-06 (second-hand) | Meta representatives said there is no audience overlap between highest-volume or cost-cap ad sets and "Target ROAS" campaigns; the author puts the overlap at under 10% | Check overlap with Meta's tools where available | Second-hand; Meta's pages in [01-system-model](01-system-model.md#210-overlap-fragmentation-and-ad-volume) say overlap exists between any of an advertiser's eligible ad sets |
| Loomer (podcast), 2026-03-04 | Cost and bid caps usually cause inconsistent delivery and questionable quality and rarely beat the algorithm | A native experiment; judge on quality of customers as well as count | Contradicts the claim that cost controls reliably help; no data |
| Creator videos | Caps need 90 days of stable data and USD 30,000 a month; premature caps stop winners spending; poor creative makes cost caps spend very little of a large budget; products priced above USD 5,000, or with 30-day conversion lag, struggle with cost caps; cost caps work best alongside top-of-funnel brand activity elsewhere | Not directly testable; compare account results by size | Conflicts with other accounts' results; Meta states no minimum history beyond the two weeks of cost history it advises |
| A creator | Cost caps need a purchase Event Match Quality of 9.3 | Compare delivery of a capped ad set before and after an Event Match Quality (EMQ) improvement | [02-signals](02-signals.md) owns this: Meta's developer pages recommend 6.0 or higher and no page ties a score to cost caps |

**Setting the number.** These are all starting values proposed by individuals. Taken together they show how far apart the habits are: for a target CPA of USD 50, the proposals below give anywhere from USD 30 to USD 75.

| Who and when | Claim | How to test it | Relation to Meta's statements |
|---|---|---|---|
| Antonio Ventre, 2026-04-05 | Maximum CPA = average order value ÷ target ROAS (USD 60 order at 3.0 gives USD 20); set the cap in the ad set under a very high campaign budget; lower it 10% to 15% if spending above target CPA, raise it if not spending | Apply to one ad set and keep the attribution setting fixed | Meta gives no formula; Meta's own example sets the cap 25% above the loss threshold |
| Ben Radack, 2025-06-07 | "Inflated budget bid cap": campaign budget at 3 times the desired daily spend, bid cap about 20% above target CPA, ad set spend limits | Compare with a plain cost goal on the same product | See 2.6.2 and 2.2.7: the budget is larger than the cap allows the system to spend, so the cap governs `[I]`; the name is not Meta's |
| Others, 2022 to 2026 | Campaign budget at 2 to 3 times expected spend (2022); 3 times the desired daily spend (2025-06); 5 times the daily average (2026) | Vary the multiplier across matched campaigns | Three different multipliers; none in Meta's pages |
| Authors of working setups, 2024–26 | A cost-capped ad set at USD 3,000–6,000 a day with the cap 10% below target; a cap 15% to 20% above target in a campaign budget with 50 or more ad sets; a launch offer calls for a cap raised above the usual target and lowered when the offer ends | Run on a campaign with stable results | Direction conflicts: some set the cap below target, others above |
| Creator videos | Cap 10% to 20% above break-even cost per purchase; cost cap 10% to 20% above break-even | Compute break-even from margin and compare | Meta's rule is relative to recent actual cost, not break-even |
| Taylor Holiday (CTC), 2026-08-14 | Cold start: for a ROAS goal on 7-day click enter about 109% of the business ROAS target (2.00 becomes 2.18); for a cost per result goal enter about 61% of business CPA (a USD 50 goal becomes USD 30); with mixed or unknown attribution, 104% and 65%; after 5 qualified episodes and USD 5,000 of comparable spend, replace the cross-account factor with the account's own | Compare delivered cost per result against the target after four weeks | Opposite in direction to Meta's rule for the cost goal (Meta: above recent average); the author calibrates against a business target, not recent actuals |
| Andrew Faris, 2024-08 and 2025-03 | Migrate from automatic bidding by cutting the auto budget 25% and launching a bid-cap campaign on the same budget with caps 50% above the true target, lowering the caps until they govern, then moving spend across; or relaunch auto ads at the same budget, set controls about 50% lower ROAS than hoped and move them toward the real value by 5% to 10% a day | Reproduce on one product | Not in Meta's pages; Meta's sequence is to build cost history first |
| Author, date not given | Move a bid only when the business objective changes, not when a dashboard moves | Keep a change log | Consistent with Meta's seven-day advice |
| Creator video "Inside The Ad Account: How To Do Creative Testing In 2026" `[S]` | Cost-based bidding (cost cap, bid cap) and value-based bidding (highest value, ROAS goal) each need their own campaign | Run one campaign per type for 14 days on the same product and compare delivery | Meta says all ad sets under Advantage+ campaign budget share one bid strategy, which partly agrees; nothing says to avoid mixing across campaigns |
| Same video `[S]` | With cost controls running, set the campaign budget (CBO, campaign budget optimisation) 30 to 50% above the daily spend you are willing to pay; without cost controls, budgets can be scaled 20 to 30% safely, or 50 to 100% when targets are far exceeded | Compare outcomes of two step sizes on matched campaigns | Meta gives no step size (2.8). Example `[I]`: a wanted spend of USD 1,000 gives a budget of USD 1,300 to 1,500 |
| Creator video "Why We Turned OFF Flexible Ads & Cost Caps in 2026" `[S]` | Cost caps, bid caps and maximise conversion value enter different auctions, giving horizontal scaling for accounts above USD 300,000 a month; run cost caps in a separate ad account to avoid conflicts with maximise-conversion-value campaigns; cost-cap-only strategies damaged about half of the accounts of eight-figure brands in the creator's audit; cost caps alongside maximise conversion value were said to take conversions and last-click credit | Split spend between two accounts and compare incremental results with a holdout | No Meta page says the strategies enter different auctions or that a separate account helps; the audit is the creator's own |
| Creator video "Why We Turned OFF Flexible Ads & Cost Caps in 2026" `[S]` | Run cost caps in a separate ad account so they do not conflict with maximise-conversion campaigns | Compare delivery with the two campaign types in one versus two accounts | Not stated by Meta; the 24-campaign limit in 2.14 applies per app, not per account `[I]` |

For a target CPA of USD 50, arithmetic on those proposals `[I]`: 61% gives USD 30.50; the "10% below target" cost cap gives USD 45; the "15% to 20% above" bid caps give USD 57.50 to 60; "1.2 to 1.5 times" (3.2) gives USD 60 to 75; "50% above" for a migration test gives USD 75.

**Budgets, structure and scaling**

| Who and when | Claim | How to test it | Relation to Meta's statements |
|---|---|---|---|
| Barry Hott, 2025-08-17 | A USD 10,000 daily budget can spend USD 17,500 or as little as USD 2,500 on one day and at most USD 70,000 in a week | Read daily spend over several weeks for an account | Meta's pages state both sides (up to 75% above or below the daily budget on a day, 2.6.1) and the weekly cap of 7 times; the USD 17,500 and USD 2,500 are those limits on USD 10,000 `[I]` |
| Ben Radack, 2025-06-07 | Meta paces a daily budget evenly and so misses early-day auctions; an inflated budget lets it bid harder early | Compare the hourly spend curve before and after raising a campaign budget | Meta says the system bids to spend the average daily budget each day and may spend more on better days; the early-day claim is the author's |
| Nishimura (Japanese post), 2025-06-18; a Threads post in Malay, undated | A budget change of 20% or more (or above about 20% after 2 to 3 days) resets learning; raise by 20% or less every 2 to 3 days | Raise budgets in a controlled sequence and watch for the "Learning" status | Meta gives no percentage; the examples are 1% and 900%; Loomer's reported USD 100 to 179 alert is a counter-example |
| Phil Kiel, 2026-01-08 | Duplicating a winning campaign into several small campaigns splits the auctions so each competes with the others; scaling one campaign raised CPA from USD 19 to USD 40, which recovered over 3 to 5 days (about USD 30,000 a month) | Scale one campaign and duplicate another on a matched product | Meta recommends consolidating; opposite to the practitioner view in 3.6 |
| A community answer, 2025-04 | Raising the budget too far causes diminishing returns and higher costs (possible saturation) | Compare marginal cost per result at two budget levels | Consistent with 2.8's mechanism |
| Creator videos | Raise 5% to 10% when slightly over target ROAS, 20% to 30% when well above, over 50% when heavily above; scale by risk tolerance, not fixed percentages; use absolute dollars for large accounts | Compare outcomes of two step sizes | Meta gives no percentage |
| Phil Kiel, 2026-01-08 | One campaign, one ad set for scaling, a structure kept 60 or more days, budget changed Monday, creative Wednesday, pause Friday; judge on rolling 3- or 7-day averages | A fixed-calendar change schedule across two quarters | Consistent with "group changes" and weekly judgement |
| Ben Radack, 2026-08-18 | Test one ad set with about 30 ads on highest volume at a budget of at least 4 times the average CPA; Meta locks onto one or two favourites within days; duplicate them to a scaling campaign | Compare delivery share across ads after 7 days | Not Meta's statement; the 4 times echoes the arithmetic in 2.6.5 only loosely |
| Rich Muskett, 2024-02-19; Camm, 2026-03-07 | Hybrid: a campaign budget with a minimum spend on each test ad set at 50% or less of the campaign budget; ad set budget tests at USD 100 a day and a cost-capped campaign budget scaling at about USD 5,000 a day | Compare with ad set budgets only | Agrees that minimums are best effort; no Meta data |
| Creator videos | Use ad set budgets for 1 to 2 weeks (or 7 full days), then scale winners into a campaign budget; 80% in the campaign budget and 20% in tests; starting a campaign budget on day one risks all money going to one ad set; a minimum of USD 50 a day for a small account; splitting USD 50 a day across ad sets causes conversion droughts; small budgets scale by stacking campaigns | Compare the two structures on equal budget | The minimum-budget claims lack a Meta source; Meta's formula for ad sets per budget is in 2.6.5 |
| Rich Muskett, 2024-02-19 | A single very engaged ad blocked spend for others; moving from campaign budget to ad set budgets with dynamic creative let new ads spend | Split-test | Consistent with Meta's statement that ads are not delivered equally |
| Creator videos | A budget up to USD 1,000,000 a day ("SIB strategy", the acronym is not defined in the source) wins auctions but risks about USD 20,000 of unprofitable overspend when tracking fails | Not advisable to test | Extreme and unverified |
| Phil Kiel, 2025-11-28 | Hourly spend figures are revised upward later in the day (1 to 2pm USD 2,000 became USD 2,400; end-of-day spend 35% higher); check against API figures before scaling on hourly numbers | Compare the Ads Manager hourly view with the API at end of day | Reporting timing and data freshness are in [10-measurement](10-measurement.md) |
| Creator video "Do Custom Audiences Still Work in Meta Ads 2026?" `[S]` | Fully Advantage+ campaigns require the budget at campaign level | Try to create one with ad set budgets | Agrees with Meta's default of campaign budget for sales campaigns |
| Creator video on Advantage+ catalog `[S]` | Advantage+ catalog campaigns for sales use a campaign budget, a website location, maximum conversions and the purchase event | Follow the setup | Agrees; see module 07 |
| Creator video on catalog setup (2025) `[S]` | Advantage+ shopping campaigns use one ad set and one campaign budget; manual campaigns allow several ad sets with separate budgets | Open both setups | Partly agrees; legacy shopping campaigns are being retired (module 03) |
| Creator video on turning off Advantage+ audience in lead campaigns `[S]` | Keeping Advantage+ on in lead campaigns wastes budget on low-quality leads | Run leads with it on and off, judge by qualified leads | Meta says Advantage+ leads campaigns use Advantage+ budget, audience and placements by default and in early testing averaged 14% lower cost per lead and 10% lower cost per qualified lead than with it off (Meta claim, test conditions not given); the quality complaint is opinion |
| Creator video "Inside The Ad Account..." `[S]` | Letting CBO spread budget across creatives did better than forcing spend with ABO or minimum ad set budgets | Same creatives, two budget structures | Agrees with Meta's description that distribution is by opportunity; compare the note in 2.6.2 that minimums are best effort |
| Creator video "This NEW Meta Ads Strategy... (Post Andromeda)" `[S]` | A 30% testing and 70% scaling split failed after Andromeda because of data fragmentation and audience overlap; consolidating up to 32 to 50 active creatives into one CBO ad set improved learning and budget distribution | Same total budget, one structure versus two, compared for two weeks | Meta says too many active ads reduce delivery per ad and the hard limit is 50 ads per ad set (module 2.8); 32 to 50 sits near that limit |

**Value rules (creator videos)**

| Who and when | Claim | How to test it | Relation to Meta's statements |
|---|---|---|---|
| Creator videos, 2026 | Value rules bid higher for high-value segments without excluding lower-value audiences; may raise cost per result while raising total ROAS; stop the system chasing cheap low-quality conversions; favour locations with lower shipping cost or higher order value, and desktop users; the default increase is 50%; keep ad sets broad; they work better in direct-to-consumer than in lead generation; like Google Ads bid adjustments | A split test of a rule against none, with the same budget | Meta says more conversions may come from preferred audiences but cost per result may rise; the default adjustment on Meta's page is 1.0 (no change), not +50% |
| Creator video | Value rule settings are at ad set level only, while account settings apply globally | Check the Ads Manager settings page | Meta's page says rule sets are saved on the ad account and attached to ad sets |

**ROAS and creative decisions (creator videos)**

| Who and when | Claim | How to test it | Relation to Meta's statements |
|---|---|---|---|
| Creator video on Advantage+ audience `[S]` | Value rules change bidding for segments by raising or lowering conversion value without limiting who sees the ad | Compare delivery with and without a rule on one segment | Agrees with 2.4 |
| Creator video on product sets `[S]` | Advantage+ catalog ads featuring specific product sets gave the highest ROAS | Run a product-set ad set and an all-products ad set on the same budget | Not stated by Meta |
| Creator video "Inside The Ad Account..." `[S]` | In the creator's account Meta spent 4 times more on ads at 2.63 ROAS than on ads at 3.4 ROAS, because the lower-ROAS ads reached 61% new visitors at lower cost per thousand impressions | Split ad spend by new versus returning visitors and compare | Consistent with 2.2 of module 01 (the system optimises its own estimate, not your reported ROAS) `[I]` |
| Creator video "Meta Spends More Budget on Your WORST Ads?" `[S]` | Turn off top-spending ads whose ROAS is more than 30% below the campaign average, unless their frequency is more than 30% below average; keep them on if ROAS is less than 30% below, unless frequency is more than 30% above. A test: turning off a 0.72-ROAS top ad raised account ROAS from 1.57 to 2.91 in two days; another, a 1.22-ROAS ad, lifted monthly campaign ROAS from 3.84 to 4.26 while spend rose | Apply the rule to matched campaigns, one with and one without it | Not stated by Meta. Example `[I]`: with a campaign average of 3.0, "30% below" means under 2.1. CTC reported that stop-loss rules had no discernible effect (module 3.8), which disagrees |
| Creator video "The Meta Creative Testing Framework for 2026" `[S]` | Set an automated rule to flag a 15% ROAS drop to catch creative fatigue | Compare detection time with and without the rule | Compatible with the rule examples in 2.10 |
| Creator video "This NEW Meta Ads Strategy Increased Our ROAS by 95%..." `[S]` | Switching from separate testing and scaling campaigns to one CBO campaign raised ROAS from 0.70 to 1.37 at equal spend, reported as 94.84% | Same budget, two structures, same period | Arithmetic: 1.37 ÷ 0.70 is +95.7%, not 94.84%, so the inputs are probably rounded `[I]`. Consistent with Meta's advice to consolidate |
| Creator video "Meta Ads Case Study: Doubling ROAS in 2 Months..." `[S]` | Merging two ad accounts into one "doubled" ROAS from 16 to 30 while cutting spend by 25% | Not designed as a test | 16 to 30 is +87.5%, not a doubling `[I]`; single case |
| Creator video "Why We Turned OFF Flexible Ads & Cost Caps in 2026" `[S]` | Cost caps run beside maximise conversion value take conversions and last-click credit | See 2.2 | Not stated by Meta |

**Budgets, structure and testing (video claims)**

| Who and when | Claim | How to test it | Relation to Meta's statements |
|---|---|---|---|
| Video on Advantage+ Audience, 2026 `[S]` | Value rules can raise bids 30% for ages 18-24 and lower them 20% for ages 45+ | Run a value rule set on one ad set against a control with the same budget; compare cost per result and value per result | Example values only; Meta's developer limits are in 2.3 and 3.3 |
| Video with Jon Loomer on creative testing, 2026 `[S]` | Adding budget to winners with a low sample size will not keep the same performance rate | Raise the budget on a test winner by a small step and compare against its earlier cost over 7 days | Consistent with Meta's advice to scale gradually (2.8) |
| Video on custom audiences, 2026 `[S]` | Spend no more than 1% to 2% of budget on Audience Network | Exclude Audience Network in one ad set and compare | No official share is stated here |
| Video "Inside the Ad Account", 2026 `[S]` | One CBO (campaign budget) campaign per product or offer; raise the budget 100% to 200% if efficiency is double the target, at most 50% if it only meets target; forcing ABO (ad set budget) spend on creatives that CBO rejected failed in 100% of the presenter's tests | Two matched campaigns, one letting CBO choose and one forcing spend; same period | Meta gives no step size (2.8); the presenter's steps are far above the practitioner steps in 3.6 |
| Video on Advantage custom audiences, 2026 `[S]` | Expanding 30-day website visitors raised conversions 14% and cost per lead 5% (still profitable); expanding a 2-year customer list raised conversions 41% and cost per lead 37% (unprofitable); turn expansion on only after the campaign is profitable | Expansion on/off on the same list for 14 days; compare cost per lead against the break-even cost | Single-presenter tests; see the audiences module |
| Video on consolidation, 2026 `[S]` | Consolidating ad accounts raised purchases 32% and cut cost per purchase from USD 135 to USD 77 | Merge overlapping ad sets and compare 4 weeks before and after | Direction matches Meta's advice to combine ad sets (2.8); the 43% fall is `[I]` arithmetic from 135 to 77 |


Sources: F328, F329, F425–F474; F475–F545; F546; F632, F633, F665–F669; F686–F696; F800–F804, F808–F812; F856, F857; F937; F1126–F1135

### 4.2 AI-assistant answers `[A]`

Meta's AI business assistant was asked a set of T4 questions on 2026-11-30 and did not give page links. Treat each answer as a lead to check on a Meta page.

| Who and when | Claim | How to test it | Relation to Meta's statements |
|---|---|---|---|
| Meta AI business assistant, 2026-11-30 | The assistant describes highest volume as "formerly lowest cost", cost per result goal as formerly cost cap, and ROAS goal as formerly minimum ROAS, with a ROAS example of 3.0 | Compare the names in the Help Centre | Agrees with the names in 2.1; the rename dates are not stated |
| Same | A cost goal or ROAS goal set too aggressively throttles delivery (less spend and fewer results, not cheaper results); it skips auctions where the market price exceeds the goal (example: market price USD 10, goal USD 5) | Lower a goal in steps and watch spend | Agrees with 2.2.3 and Meta's page |
| Same | The goal should be raised toward what the market delivers and then tightened gradually; wait at least seven days | | Agrees with Meta's page |
| Same | A cost goal set too low gives "Learning limited", very few impressions and the warning "Budget too low for bid strategy" | Observe in Ads Manager | The warning text was not verified |
| Same | Cost per result goal budget: at least USD 5 to 10 a day per ad set; the lowest daily budget in Ads Manager is USD 1 per ad set; lifetime minimums depend on duration and number of ad sets | Try to set a low budget | Not on a Meta page read; Meta's Help Centre states 5 times the goal (2.6.5) |
| Same | The 5-times-the-goal figure is widely shared but not published as a Meta rule | Read the Help Centre article | Contradicted by Meta's Help Centre rule as recorded for the cost per result goal |
| Same | Daily budget weekly ceiling is 7 times the daily budget; with ad set budget sharing the ceiling per ad set is (daily + shared) × 7; Meta sets a daily spending limit from account history and ads pause for the day when the lowest applicable limit is reached | Read the Help Centre articles it names | Agrees with Meta's developer example and the changelog |
| Same | Mid-week budget change example: USD 100 changed to USD 50 gives a USD 212.50 cap for the rest of the week | | Same as Meta's example in 2.6.1 |
| Same | Always significant: any change to targeting, creative, optimisation event, adding a new ad, pausing 7 or more days, changing bid strategy; budget, bid, cost goal and ROAS goal changes depend on magnitude (USD 100 to 101 not likely; USD 100 to 1,000 may); no exact threshold; about 50 results in the week after the last significant edit | | Agrees with the sources cited in 2.8 |
| Same | Value rules are not available for manual bid strategies such as ROAS goal or bid cap; each rule has up to 2 criteria; placement rules range up to +300% or down to −50%; age and gender restrictions and some city locations cause errors in special categories | Read Meta's developer page for value rules | Contradicts Meta's developer page on criteria (4) and limits (1 to 1,000% and 1 to 90%) |
| Same | Incremental attribution: available with the Sales, Engagement or Leads objective, conversion location website or website and app, and the performance goals Maximise number of conversions or Maximise value of conversions; chosen under Show more options → Attribution model → Incremental; cannot be used with bid controls; cannot be changed after publishing; comparable through Columns → Compare attribution models | Look for the option in a new ad set | No Meta page read states the eligibility or the bid-control restriction |
| Same | A 1-day click setting counts and optimises for conversions within 1 day of a click; 7-day within 7 days; a 7-day window learns from slower decision-makers, a 1-day window favours quick actors; different ad sets may use different settings and results are added across them; compare settings shows 1-day click, 7-day click, 1-day view and 28-day click, with value goals offering only 1-day and 7-day click | Compare two ad sets with different windows | The 1-day versus 7-day mechanics are consistent with 2.5; Meta's page says results cannot be compared in the overview table across attribution models; the 28-day option is shown in comparison only |
| Same | Budget scheduling raises a daily budget without putting delivery back into learning (citing a FAQ); budget scheduling works at campaign level with a campaign budget and ad set level otherwise; ad scheduling uses the viewer's or account's time zone | Raise a budget through scheduling and watch the status | No Meta FAQ text was read; see section 5 |
| Same | Bid per impression = bid per estimated action × estimated action rate; total value uses the same three components | | Agrees with 2.1 |
| Meta AI assistant `[A]` | Creative testing works only with highest volume; cost cap and bid cap are not supported for creative testing | Open the creative testing setup in Ads Manager with a cost cap on the ad set and see whether it is refused | No Meta page found says this; compare with Segwise in 3.1, who recommends cost caps for tests |
| Meta AI assistant `[A]` | Budget type, amount and campaign budget on or off can be changed after creation | Edit a live campaign | Partly agrees; Meta's pages add a 2-hour wait and publish-first rule |
| Meta AI assistant `[A]` | A high demand period's total budget cannot exceed 8 times the daily budget (USD 800 on USD 100); delivery can spend up to 75% above the daily budget on a day but averages to the daily budget over a week | Create a period above 8 times and read the error | Section 5.1 notes the 8-times figure and that it is unclear whether it includes the base budget; this answer does not settle that |

Sources: F547–F559, F196, F221–F224, F560–F563, F116, F564–F576, F200, F577–F580, F213–F216, F581–F585 (all AI answers).

## 5. What is not known

### 5.1 What Meta does not publish

- **The pricing rule and the weights of total value.** Meta's current pages state no formula for what a winner pays and no weights for the auction score; the only formula is from 2020 (see [01-system-model](01-system-model.md#22-the-auction-and-total-value)). A Meta AI blog post on the Variance Reduction System names the three parts of total value (the bid, the estimated action rate and ad quality) and gives no formula `[E]` ([source](https://ai.meta.com/blog/advertising-fairness-variance-reduction-system-vrs/)); the 2020 explainer's additive form (bid × estimated action rate, plus ad quality) is the only formula any Meta page gives `[M]`, and it gives no units, so it is not known whether that form describes the current system.
- **Which pacing type each bid strategy uses.** Meta says each strategy uses a different type and does not say which.
- **A numeric boundary for a significant budget or bid change.** Meta's examples are USD 100 to 101 and USD 100 to 1,000. No percentage is published. It is also not stated whether the data an ad set gathered before a significant edit is discarded.
- **Whether a scheduled budget increase restarts learning.** No Meta page read answers it. A Meta FAQ is cited by the AI assistant but its text was not read.
- **How a goal's average is kept within a day.** A Meta page states that the ROAS goal keeps the weekly average near the goal over the campaign lifetime, that daily ROAS fluctuates, and that results should be judged on weekly averages after waiting at least 7 days following an adjustment `[M]` ([source](https://www.facebook.com/business/help/1113453135474912)). What the system does within a single day is not known.
- **Which bid strategies accept value rules; the range for placement rules; how value rules behave in special ad categories.** The Help Centre page on value rules was not found; the developer page was read in full for the limits, but not for which bid strategies accept value rules or for the placement range.
- **Incremental attribution.** The Help Centre article on eligibility, interaction with bid controls, whether results add across ad sets, how the estimate is calibrated and the launch date were not found. Whether the "incremental results" reporting metric and the "incremental attribution" model are one feature is not stated.
- **A matrix of which bid strategy works with which objective, optimisation goal, conversion location and budget type in the Ads Manager interface.** The developer pages list constraints for campaign budgets only.
- **A technical minimum budget.** Meta's pages read give two multipliers (5 times the goal; about 10 times the cost of the optimised action) but no minimum amount; the text of the "budget too low" warning is not verified.
- **How budget scheduling interacts with the 75% daily flexibility, whether the 8-times period maximum includes the base budget, and what "full day or part of a day" means for refunds.**
- **A scaling step size, a budget type that Meta recommends for scaling (2.6.2 gives only who each type suits), a benchmark for cost per result, CPM or ROAS, or any controlled comparison of bid strategies.** Meta publishes none; all comparisons are vendor data or single accounts.
- **When each rename happened** (lowest cost to highest volume; cost cap to cost per result goal; minimum ROAS to ROAS goal).
- **How the algorithms in Meta Research publications relate to production.** The posts state none.
- Error code 1860014: no text for it in the pages read; what triggers it is not known.
- Some numbers behind the iOS 14 limits are not given on the pages read: a Meta page states that for a cost per result goal or ROAS goal delivering to iOS 14.5+ users, the ad set should be scheduled for at least three full days `[M]` ([source](https://en-gb.facebook.com/business/help/491846184627504)); still not given are the maximum number of ad accounts per app, the minimum measurement-partner SDK version, and the maximum iOS version.
- No page read gives a recommended bid or budget for these ad types, or a cost benchmark for a profile visit.
- No page read says whether a ROAS goal is available for them in Ads Manager; the developer lists omit it.
- Which optimisation goal click to Instagram requires is not stated on the page read.
- Whether target cost and cost cap are the same strategy under two names is not stated by Meta.
- What "standard limits" means for iOS 14+ audiences is not spelled out on the page read.
- Whether the 25% mid-week proration is current is unresolved (2.6).
- Whether Meta's "lower side" of daily flexibility (25% to 175% of budget) applies to lifetime budgets is not stated.
- No page found gives a minimum or maximum bid or a default strategy for profile visit and multidestination ads; the developer pages list the allowed bid strategies (2.13) and say that `bid_strategy` is optional.
- The Meta developer error reference (up to 5 ad sets per iOS 14 campaign) and the Help Centre (one ad set per Advantage+ app campaign) disagree or apply to different campaign types; neither says which.
- Support for iOS 14 campaigns with a third-party measurement partner, and for the SUBSCRIBE and START_TRIAL events, is described as in progress or under consideration; no date is given.
- It is not stated whether "the currency amount can be changed only while budget optimisation is off" covers every edit path or only one editing screen.
- The editing and iOS 14 pages carry no dates, so when these rules took effect is unknown.
- Audience-size floors (100,000; 50,000), pre-launch EMQ thresholds, warm-up spend, the Andromeda rollout date and learning-exit times come from practitioners only; no Meta page found states them.
- One agency audit reports a week at 134% of the weekly target, which conflicts with the weekly cap of seven times the daily budget; the source gives no explanation (it may mean the budgets changed during the week).
- Meta does not publish how the daily and weekly spending limits are set for an account.

Sources: T04 consolidated conflicts C1, C3, C5, C17, C18, C25; gaps G2, G3, G4, G5, G6, G7, G9, G10, G12; F230–F241; F375, F390 (learning threshold); F242.

### 5.2 Unresolved conflicts that matter to a learner

| Topic | One side | Other side | Status |
|---|---|---|---|
| Daily budget flexibility | 75% above, weekly cap 7 times (changelog, 2025-10-08; Help Centre mid-day rule) | 25% (undated developer page; the Help Centre's mid-week example) | The 75% is current for ordinary days; the same undated Help Centre page that gives the mid-week example (which adds 25%) now also states 175% for a day, so it still does not settle whether 25% is current for mid-week changes (2.6.1) |
| Names | Help Centre: cost per result goal, ROAS goal | Developer: `COST_CAP`, `LOWEST_COST_WITH_MIN_ROAS`; older names in practitioner and AI material | Same strategies; user-facing names are the Help Centre's |
| ROAS goal range | 0.001 to 1,000.00 (Help Centre) | 0.01 to 1,000.0 (developer) | Check what Ads Manager accepts |
| Value rule limits | 4 criteria per rule, +1 to 1,000%, −1 to 90% (developer) | 2 criteria (AI assistant, a creator, a trade article); placement range +300%/−50% (AI assistant); 6 sets per account (trade article, and the developer page read in full on 1 December 2026) against 20 (an earlier partial reading of the developer page); default +50% (creator) against 1.0 (developer) | Meta's page governs; the other figures are unconfirmed |
| Value rules and strategies | Not available for ROAS goal or bid cap (AI assistant; one trade article) | Cost cap plus value rules is a good combination (a vendor); no Meta page lists eligibility | Open |
| Value rules and special ad categories | Not available for housing, employment or financial ad sets (trade article) | The older bid multipliers page restricts several bid adjustments in US housing, employment and credit ads | Scope open |
| Budget change that resets learning | No percentage (Meta); 20% (practitioners, an AI answer); USD 100 to 179 shown without re-entering learning (one community alert) | Loomer: a budget increase on a high-performing ad set no longer restarts learning | No measured threshold exists |
| Learning threshold wording | About 50 results in the week after the last significant edit (Help Centre, used in this module) | About 50 conversions a week as the minimum for predicting conversions; 50 to 100 or more a week works best for cost and ROAS goals (also Help Centre) | Both are Meta statements about different things; neither is a pass/fail rule |
| Incremental results versus incremental attribution | A reporting metric (Meta) | An optimisation setting (Meta) | Meta's attribution dialog describes incremental attribution as optimisation and reporting based on predicted incremental conversions (2.5); whether it is separate from the incremental results metric is still not stated |
| Ad set budget sharing | Up to 20% shared | A 75% figure in the same page's example | Different features: 20% is what is shared, 75% is the daily flexibility |
| Turning on budget sharing mid-flight | A listed feature | "Not supported" in a later section of the same page | A Meta page states that turning it off mid-flight is supported and turning it on is listed as not supported (2.6.3) |
| Ad scheduling and `day_parting` | `day_parting` is the campaign-budget pacing option, also called ad scheduling | Ad scheduling on the same page is individual start and end times | Terminology unresolved |
| Rebalance rule types | Four listed (EVEN, PROPORTIONAL, NO_PAUSE_PROPORTIONAL, MATCHED_ONLY_PROPORTIONAL) | The page's example uses INVERSE_PROPORTIONAL | Use the listed four until Meta confirms |
| Cost control choice | Meta: use the cost per result goal | CTC and other practitioners: bid caps | A real disagreement; Meta's pages state the reverse of the practitioners |
| Duplicating to scale | Meta recommends combining ad sets so more reach the learning threshold | Some practitioners duplicate winners; others say duplication splits auctions | No data on either side |
| Stop-loss rules | CTC: no discernible effect | Vendors: recommended rules | No test on either side |
| The audit | Cost goal 140% (2026-08-06), 164.1% (2026-08-14) and "less than half the time" (2026-08-25) of target | Samples of 253 and 320 accounts and USD 181.9M, about USD 200M and just under USD 1.5B | Same firm, three samples, method partly published; unreliable until the method is shown |

Sources: T04 consolidated conflicts C1, C3, C5, C6, C7, C11, C12, C14, C15, C20, C24, C32–C35, C37, C41, C43, C44, C51; F375, F390 (learning threshold).

### 5.3 Items waiting for verification

- Changes reported by CTC and not confirmed on any Meta page read: the exact date of the ad-set placement change (2026-08-21; Meta's pages state a gradual rollout during 2026, see 2.11); Threads added as a default placement on 2026-10-19 (with value rules able to reduce Threads bids by up to 90%); an agentic assistant in Ads Manager announced 2026-10-07; location fees on European placements from July 2026 `[P]`.
- A per-ad budget with an "Ensure delivery of this ad" option, reported from June 2026 by one agency, with no launch date given `[P]`.
- Meta's reported claim of 12% higher ROAS for "maximise value" goals (June 2025 coverage), not read.
- The statement attributed to Meta that value rules can raise cost per result by 20% to 1,000%: not in the value rules page read; the page's warning is only that cost per result may rise.
- Loomer's statement that Meta predicts about 10 optimised actions a day; the 10 a day is not on a Meta page read.
- Whether ad scheduling credits conversions outside the scheduled hours (a search snippet only).
- Meta's own name "Capped Inflated Budget Strategy" and the "liquidity" idea, both used by authors, not found on a Meta page.
- A change notice quoted by Loomer, "Changes to the cost per result goal and ROAS goal bid strategies", in which Meta is said to have updated the cost per result goal "to improve conversion volume" and the ROAS goal "to increase overall value"; undated and not confirmed.
- The Help Centre articles not read: incremental attribution; value rules (eligibility list); the high-demand period node; value optimisation for profit; best practices for campaign budgets; automated rule sub-guides; the Meta bid strategy guide and "about minimum ROAS" (both returned an error).
- Lead value optimisation: "Maximise value of conversions" is listed for leads in Ads Manager, but Meta's general requirements page does not mention leads; a separate rule on Meta's lead-goals page (50 or more a week for three weeks, 100 or more in 14 days `[M]`) is recorded in the campaign structure module (see [08-leads-messaging](08-leads-messaging.md)).

Sources: T04 consolidated unverified claims U2, U6, U7, U8, U9, U13, U14, U16, U17, U18, U19, U20, U23; gaps G12; F586–F589.

## 6. Check yourself

**1.** A cost per result goal ad set has a USD 100 daily budget and spends only USD 55 a day for a week, with the "Bid limited" status. What does Meta say this means, and what is its suggested first step?
*Answer:* The bid is too low to win enough auctions (the ad set is bid-constrained). Meta's first step for a cost per result goal is to raise the goal by about 5% to 10%, or increase or remove the control, broaden the audience or improve creative (2.2.7). Underspend is the designed behaviour when the goal is tighter than the market, not an error.

**2.** In the last 30 days an ad set spent USD 4,500 and recorded 150 purchases under 7-day click. What starting cost per result goal does Meta's rule give, and why is it invalid if you then switch the ad set to 1-day click?
*Answer:* Average = 4,500 ÷ 150 = USD 30; Meta's rule is 10% to 20% above, so USD 33 to USD 36. Under 1-day click fewer purchases count (those within one day of a click), so the same spend gives fewer results and a higher cost per result; a goal set under 7-day click now sits below what the account measures, and the system may spend less (2.5).

**3.** Spend was USD 8,000 and purchase conversion value USD 20,000. What is ROAS, and what ROAS goal does Meta's rule suggest?
*Answer:* ROAS = 20,000 ÷ 8,000 = 2.50. Meta suggests 10% to 20% below the average: 2.00 to 2.25 (2.2.4).

**4.** A bid cap of USD 60 per purchase is set and the system estimates a 0.08% chance that a given person buys. What is the maximum bid for one impression to that person, and does the cap guarantee a cost per purchase below USD 60?
*Answer:* 60 × 0.0008 = USD 0.048 per impression (USD 48 per 1,000). The cap limits the bid per estimated action, not the cost per result; in practice the cost per result is usually below the bid because winners pay less than their maximum, but Meta does not promise it (2.2.5).

**5.** An ad set's cost per result is USD 40. How large a weekly budget does Meta's formula say you need for two ad sets to reach 50 results a week each, and how does the daily budget compare with the "5 times the goal" rule?
*Answer:* Weekly budget = 2 × 40 × 50 = USD 4,000, or about USD 571 a day for both, about USD 286 each (7.14 × 40). The 5 times rule gives USD 200 per ad set, so it is lower than the learning arithmetic (2.6.5).

**6.** A daily budget is USD 80. What is the most Meta may spend in one day, the most in a Sunday-to-Saturday week, and what does a day of USD 140 followed by a day of USD 20 tell you?
*Answer:* One day: 80 × 1.75 = USD 140. Week: 7 × 80 = USD 560. A day at the maximum followed by a low day is normal: the system spends more on better days; only the daily and weekly ceilings are guaranteed (2.6; and the worked week in 01).

**7.** A value rule set has rule 1 (+40% for iOS users) and rule 2 (−20% for a region). A person on iOS in that region has a base bid of USD 50. What bid applies, and why?
*Answer:* USD 70. Rules are checked in order and, when rules overlap, only the first applicable rule adjusts the bid (50 × 1.40), not both (50 × 1.40 × 0.80 = USD 56) (2.4).

**8.** Two ad sets show a cost per result of USD 70 and USD 43.75 for the same spend and ads. What must you check before concluding that the second is better?
*Answer:* Their attribution settings. Results are counted inside the setting, so a longer click window counts more purchases per ad; Meta says results cannot be compared in the overview table across different attribution models (2.5).

**9.** A blog says "Meta lets you raise a budget by 20% a day without resetting learning". What does Meta actually say, and what would you ask the author?
*Answer:* Meta says a budget change may or may not be significant depending on its size (USD 100 to 101 unlikely; USD 100 to 1,000 may) and gives no percentage. Ask for the measurement: how many ad sets, under which strategy and what status after the change. At +20% every 3 days the budget doubles in about 12 days (2.8), so it is also a fast schedule.

**10.** An agency reports that cost per result goals delivered 140% of target across 253 accounts. Why should you not plan around "cost goals overshoot by 40%"?
*Answer:* It is the same firm's three write-ups giving different samples and results (140%, 164.1%, "less than half the time"), self-reported, with the method only partly published; it also changes with the attribution basis (164.1% became 116.5% when the same episodes were re-scored with 1-day view). It shows that averages are not guaranteed and that account spread is wide, not a reliable rate (3.1).

**11.** A day's spend on a USD 100 daily budget lands at USD 30. Is that a fault by itself, and what should you judge instead?
*Answer:* Not by itself. Meta says daily spend may vary up to 75% above or below the daily budget, so USD 25 to USD 175 is possible. Judge the week against the weekly cap of 7 times the daily budget.

**12.** With a USD 100 daily budget and budget sharing at 20%, what are the daily and weekly caps?
*Answer:* Up to USD 210 a day, from (100 + 20) × 1.75, and up to USD 840 a week, from (100 + 20) × 7.

**13.** An ad set has had 5 optimisation events since its last significant edit. Should you copy its cost per result into a cost cap?
*Answer:* Not yet. Meta says to wait for about 50 events since the last significant edit. With few events, one more event moves the average a lot, so the cap could sit far from the real cost.

**14.** Which bid strategies can you use with cross-channel conversion optimisation, and which can you not?
*Answer:* Only highest volume and bid cap. The cost cap and the ROAS goal are not listed for it.

**15.** You are at 21:00 and want to double a daily budget. Why is that a poor time?
*Answer:* Meta's own example says doubling at 22:00 leaves the system only two hours to spend the increase. Make budget changes early in the day and judge the day after.

**16.** Why can switching off the ad set that looks most expensive raise the campaign's average cost per optimisation event?
*Answer:* An ad set's average hides the cheap events it also buys first. Removing it removes those events, and the budget is pushed onto dearer events elsewhere. In Meta's example the average rises from USD 2.50 to USD 2.73.

## 7. Connects to

- [01-system-model](01-system-model.md): the bid per impression (bid × estimated action rate) is the auction's advertiser value; pacing, the 75% flexibility and the learning threshold set the limits within which every setting in this module works.
- [03-campaign-structure](03-campaign-structure.md): how many ad sets a budget can support (2.6.5), Advantage+ campaign budget against ad set budgets, the retirement stages of legacy campaigns and the existing-customer budget cap; cross-channel conversion optimisation and multidestination ads (2.2, 2.13).
- [10-measurement](10-measurement.md): attribution windows and the March 2026 redefinition, Compare attribution settings, incremental attribution and Conversion Lift; what a cost per result or ROAS figure means before you set a goal on it.
- [11-diagnostics](11-diagnostics.md): under-delivery, learning limited, how long to wait, and scaling checks; the numbers in 3.6 are the practitioner side of those diagnoses.
- [12-playbooks](12-playbooks.md): which strategy and budget approach to start with for a given business, and peak-season budget plans.
- [02-signals](02-signals.md), [08-leads-messaging](08-leads-messaging.md), [09-app](09-app.md): value optimisation depends on the quality of the value sent (02) and on the lead and app rules (08, 09). iOS 14.5 or later app campaigns (09, sections 2.6 and 2.7) are applied in 2.12 and 2.14, messaging and multidestination ads (08) in 2.13, and the event match and deduplication rules (02) sit behind the practitioner tracking claims.
- [14-glossary](14-glossary.md): definitions of the terms, including Min ROAS, multidestination ad and profile visit ad.

## 8. Changelog

What changed in this module after its first check, newest first. A statement the module no longer makes is listed with what replaced it, the date of the page reading that replaced it and its source (F numbers are resolved in `research/source-maps/04-bidding-budget.json`).

### 2026-12-15: correction to the Variance Reduction System statement

**Statements replaced**

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 2.9, 5.1 | A Meta AI blog post on the Variance Reduction System states that total value is the product of bid, estimated action rate and ad quality, and the VRS controller alters one of those three | The post names three components of total value and gives no formula (it never says "product" or "multiplied"); it says the controller can change one of the values used to calculate total value. The only formula any Meta page gives is the 2020 additive one | F235 (re-pointed to fact m03-20261215-33; the old fact v1-T04-engineering-F11-S4 stays in the facts file and is no longer cited) |

### 2026-12-15: correction to the switch-off example

**Statements replaced**

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 2.9, 5.1 | Meta's example of switching off an ad set (average cost USD 2.50 rising to USD 2.73) gives too few figures to rebuild | The page lists the price of all 15 opportunities and the outcome of three cases. Buying the cheapest first reproduces all three: 12 events at USD 2.50 with all three ad sets, 11 at USD 2.73 with ad set A off, 11 at USD 2.73 with the budget split evenly | F1136–F1139 (new in the source map, pointing to facts m03-20261215-34 to -37); the check is in `meta/maths/examples/bid-strategy-maths.py` |

### 2026-12-05: later platform pages

**Statements replaced**

| Where | Earlier statement | Now | Source |
|---|---|---|---|
| 2.6.1, 5.2 | The Help Centre mid-week example (25% extra) "probably predates" the 75% change, and the current mid-week figure is not confirmed | The same undated page now also states 175% for a day and up to 25% mid-week proration together, so it still cannot settle whether 25% is current for mid-week changes; 25% is treated as the stated mid-week figure and 75% as the figure for ordinary days | F733 |
| 4.1 (Barry Hott row) | "no Meta page read states a lower bound" for daily spend | A Meta Help Centre page says spend on a day may vary up to 75% above or below the daily budget (2.6.1) | F774 |
| 2.6.2, 3.5, 5.1 | Meta gives no recommendation on which budget type to use for scaling | A Meta comparison page says who each budget type suits (2.6.2); it does not name scaling | F626, F779–F782, F785 |
| 2.6.3, 5.2 | Turning on budget sharing mid-flight is listed as a feature and also as not supported, so it is unsupported until Meta confirms it | A Meta page states that budget sharing is enabled at campaign creation, that turning it off mid-flight is supported and that turning it on mid-flight is listed as not supported | [source](https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/guides/adset-budget-sharing.md) |
| 4.1 (Loomer row) | Loomer, podcast, "date not given" | Dated 2026-03-04; he sees manual bid controls as most viable when the campaign optimises for purchases (3.1) | F654–F655 |
| 5.1 | How a goal's average is kept: what happens at day level, and whether the average covers a different period, is not stated | A Meta page states that the ROAS goal keeps the weekly average near the goal over the campaign lifetime, that daily ROAS fluctuates, and that results should be judged on weekly averages after waiting at least 7 days; what the system does within a single day is still not known | [source](https://www.facebook.com/business/help/1113453135474912) |
| 5.2 | Incremental results versus incremental attribution: "Probably two features; not confirmed" | The attribution dialog in Ads Manager says incremental attribution enables optimisation and reporting based on incremental conversions that models predict (seen on the screen; no public page found); whether it is separate from the incremental results metric is still not stated | Ads Manager dialog (2.5) |
| 5.3, 2.11 | Ad-set placement removal on 2026-08-21 was reported only by CTC and not confirmed on a Meta page | Meta pages state a gradual rollout during 2026: Leads, App promotion and Sales campaigns default to Advantage+ placements and ad sets no longer offer placement selection; Awareness, Traffic and Engagement still allow it. The exact date and the Threads, assistant and location-fee items are still unconfirmed | [source](https://www.facebook.com/business/help/175741192481247), [source](https://www.facebook.com/business/help/196554084569964) |
| 5.3, 2.6.1 | A lifetime-budget rule (new amount at least the amount spent plus 10% of the last two days' spend) came from a practitioner and was "not read on a Meta page" | A Meta Help Centre page states the rule (2.6.1) | [source](https://en-gb.facebook.com/business/help/203183363050448) |

**Added** (nothing else earlier is replaced).

None of the Meta pages read shows a publication date, so the first column says "undated" for them. They were read on 5 December 2026, a few days after the module's first check, so "new" here means "not yet in the module", not "changed this week".

| Date | What changed | Where it matters (section) | Tag |
|---|---|---|---|
| Undated Meta Help Centre page, read 2026-12-05 | One page now states, side by side, the daily cap of 175% of the daily budget, the weekly cap of 7 times the daily budget, up to 210% a day with budget sharing, and a mid-week proration of up to 25% of the daily budget. Another page says daily spend may vary up to 75% above or below the daily budget. Until then no Meta page gave the lower side | 2.6.1, 2.6.3, 5.2 | `[M]` |
| Undated, read 2026-12-05 | Advantage+ campaign budget has further rules: publish first, wait 2 hours before switching off, one budget type and one bid strategy across ad sets, up to 200 ad sets, switched on by default for sales, leads and app promotion | 2.6.2 | `[M]` |
| Undated developer pages, read 2026-12-05 | Daily budgets through the API need an ad set longer than 24 hours when an end time is set; lifetime budgets need an end time | 2.6.1 | `[M]` |
| Undated Help Centre page, read 2026-12-05 | Before setting a cost cap from the cost per optimisation event, wait for about 50 events since the last significant edit | 2.2.3 | `[M]` |
| Undated developer pages, read 2026-12-05 | Cross-channel conversion optimisation accepts only highest volume and bid cap | 2.2, 2.3 | `[M]` |
| Undated developer pages, read 2026-12-05 | New (section 2.13): profile visit and multidestination ads list only three bid strategies (no ROAS goal), bill on impressions, and Marketing API creation of profile visit ads is in limited availability | 2.13 | `[M]` |
| Undated developer error list, read 2026-12-05 | Full list of iOS 14 campaign errors and the account and app limits behind them | 2.12, 2.14 | `[M]` |
| 2026-03-04 | Jon Loomer dates his view that manual bid controls give inconsistent delivery and sees them as most viable for purchase campaigns | 2.2, 4.1 | `[P]` |
| 2026-08-25 | CTC recommends Min ROAS and target ROAS as the starting point for Meta and Google, and says cost caps suit specific situations | 2.2, 3.1 | `[P]` |
| 2026-10-27 | A B2B software agency publishes pacing alert thresholds (15% daily, 10% weekly, three days in a row) | 2.9, 3.7 | `[P]` |

Sources: F593–F599, F602–F608, F631, F651–F655, F670–F672, F697–F700, F710, F730–F738, F753–F755, F762–F769, F774, F859–F863, F930

