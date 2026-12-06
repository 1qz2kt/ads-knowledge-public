# 04 — Bidding and budget: how you tell the system what to pay and how much to spend

Verified on: 2026-11-30 · Tags: see [README](README.md#evidence-tags)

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

Sources: T04 official#F1–F2, F11, F15–F18, F28–F31, F57, F70–F82; official-dev#F3–F7, F28–F38; changelog#F4, F8, F41, F68.

### 2.2 The five bid strategies, one by one

#### 2.2.1 Highest volume

**What it is.** The default strategy. It aims to get the most results possible from the budget and does not optimise for cost per acquisition (CPA), so the cost per result can rise or fall with competition `[M]`.

**Why it behaves this way.** The system spends the full budget and has no price to hold, so when the cheapest opportunities are used it keeps buying dearer ones; Meta says costs can rise as cheap opportunities run out or as the budget rises `[M]`. That follows directly from "spend everything, maximise count" `[I]`.

**Where.** Leave the cost-control field empty in the Performance goal section `[M]`.

**When Meta recommends it.** When you want the full budget spent and the most results, and have no CPA or ROAS target `[M]`. It is also the strategy Meta recommends to start with when you have no cost history: run it for at least two weeks, then use the cost per result it reports as the starting point for a cost per result goal (2.2.6) `[M]`.

**Mistakes.** Expecting a stable cost per result; assuming it protects you when acquisition costs spike (it does not, because it has no cost control).

Sources: T04 official#F2, F12, F15, F70, F75–F76, F116.

#### 2.2.2 Highest value

**What it is.** Spends the budget while bidding for the highest possible purchase values; it needs value optimisation (2.3) and tries to spend the full budget by the end of the ad set's schedule `[M]`.

**Why.** It is the volume strategy applied to value: the unit being maximised is the sum of purchase values, so an expensive order counts for more than a cheap one `[I]`.

**When Meta recommends it.** When full spend matters most and the products have different values; Meta says it works best when product values differ `[M]`. With the optimisation goal VALUE the developer value `LOWEST_COST_WITHOUT_CAP` shows up in Ads Manager as "Highest value" `[M]`.

**Mistakes.** Using it without a good spread of values sent by the Pixel or SDK; expecting a particular return (use a ROAS goal for that).

Sources: T04 official#F3–F7, F59, F75; official-dev#F37.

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

Sources: T04 official#F8–F14, F19, F60, F67, F113–F118, F123, F162; official-dev#F39.

#### 2.2.4 ROAS goal

**What it is.** A target average return on ad spend. ROAS is purchase value ÷ spend, so 1.100 means USD 110 of purchase value for every USD 100 spent. The goal is entered as a number `[M]`.

**Why.** The system bids more for impressions it predicts will lead to larger or likelier purchases and less otherwise, to keep the average value-per-spend near the floor. Like the cost per result goal, it prioritises staying near the target over spending the whole budget in a competitive market, so it may spend less than the budget `[M]`.

**Starting value.** Meta's rule: 10–20% below the average ROAS of the account's history (an average of 1 gives 0.8 to 0.9), based on a ROAS column and the attribution window you use for reporting; with no history, run highest value for at least two weeks and use the ROAS it gives `[M]`.

**Worked example `[I]`.** Last 30 days: USD 9,000 spent, USD 27,000 of purchase conversion value. ROAS = 27,000 ÷ 9,000 = 3.00. Meta's rule gives a goal between 3.00 × 0.80 = 2.40 and 3.00 × 0.90 = 2.70. A goal of 2.50 means: for each USD 100 spent the system tries to keep about USD 250 of purchase value. A week at USD 700 spend and USD 1,610 of value is 1,610 ÷ 700 = 2.30, below the goal; as with the cost goal, Meta does not guarantee adherence and says to judge on the weekly average.

**What the goal should relate to `[I]`.** The break-even ROAS is 1 ÷ gross margin: at a 60% gross margin every USD 1 of revenue leaves USD 0.60, so USD 1.67 of revenue per USD 1 of ad spend is needed to cover the ad spend. Ignoring any later purchases by the same customer, a goal below break-even is a deliberate loss `[I]`. (One practitioner gives the same formula; section 3.)

**Requirements.** Maximise value of conversions, value optimisation eligibility (2.3), purchase value sent with each event. Because the strategy optimises the values it receives, wrong values steer it wrongly `[I]`.

**Mistakes.** Setting a goal above the account's recent average and reading the resulting delivery stall as the market's fault; changing the attribution setting after calibrating (results and purchase value are counted under that setting, so the same goal then means something else `[I]`; 2.5); leaving the goal unchanged after the account's average order value (AOV) or margin changes.

Sources: T04 official#F17–F18, F20, F57–F62, F81–F82; official-dev#F38, F44; practitioner#F167.

#### 2.2.5 Bid cap

**What it is.** The most the system may bid in any auction. It is a *manual* strategy: the bid is the cap, not a dynamic value around a target. It is not a cost cap: the cap is the most you will pay to enter the auction, and the cost per optimisation event that Ads Manager reports is usually below the bid `[M]`.

**Why.** The cap applies to the bid per estimated action; per impression the system bids the cap multiplied by the estimated action rate (2.1), and it may bid lower than the cap when bidding at the cap would spend the budget too fast `[M]`. So the cap does not set an upper limit on cost per result; it sets an upper limit on what the system will pay for one predicted action `[I]`.

**Worked example `[I]`, building on Meta's own case.** Meta describes a skin care brand that treated conversions above USD 40 as losses and tested a USD 50 bid cap; the cap cut the days with conversions above USD 40 without cutting spend much `[M]`. With that cap, the most the system will bid per impression is: for a person with an estimated action rate of 0.10%, 50 × 0.001 = USD 0.05; for 0.02%, 50 × 0.0002 = USD 0.01. It will bid more for the likelier person but never more than USD 50 per predicted action. Because the winner usually pays less than its maximum (2.5 of 01), the cost per purchase is usually below USD 50. If the cap is low relative to competition, the ad loses most auctions and delivery stalls; Meta says delivery can stall if the cap is too tight `[M]`.

**Meta's advice.** Use a bid cap only when you understand predicted conversion rates and can calculate a bid that does not constrain delivery; to control cost, use a cost per result goal instead `[M]`. Meta gives no rule for the first number beyond starting from your historical cost per optimisation event; practitioner formulas are in sections 3 and 4.

**Where.** Ad set → Performance goal → "Show more options" → bid cap; or the campaign's bid strategy with Advantage+ campaign budget `[M]`. A low cap shows as a "Bid limited" status `[M]`.

**Mistakes.** Reading the cap as a ceiling on cost per result; setting it with no headroom above the most you could pay per result (Meta's own example uses a cap of USD 50 against a loss threshold of USD 40); comparing it to a cost per result goal without noting that one limits the bid and the other steers an average.

Sources: T04 official#F29–F32, F71–F74, F76, F117, F162; official-dev#F31, F35.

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

Sources: T04 official#F7, F10, F31, F59, F62–F63, F70, F74, F116, F118–F119.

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

Sources: T04 official#F28, F32, F64–F66, F120–F123, F155–F163.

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

Sources: T14 official#F9–F14, F8; practitioner#F63–F64.

**Where you see it.** Ad set → Performance goal → Maximise value of conversions; a greyed-out option means the requirements are not yet met `[A]`. Purchase conversion value and Purchase ROAS appear as columns; how to send `value` is in [02-signals](02-signals.md).

**Decision it drives.** Whether the business should be paid in order count (volume) or in order value; whether you have the signal quality (value on every purchase, in one currency) to support it.

**Common mistakes.** Sending a fixed or missing value on events; sending value in more than one currency; choosing value optimisation when almost every order has the same price (the system gets no useful extra signal); expecting the option to appear the day the threshold is crossed.

Sources: T04 official#F3–F5, F21–F27, F137–F142; changelog#F29; meta-ai#F23 (AI answer).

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

Sources: T04 official#F45–F55, F83–F91, F46–F47; practitioner#F146–F149.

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

**Common mistakes.** Changing the attribution setting while evaluating a bid strategy; comparing results across ad sets with different settings; reading "incremental results" as a setting you can optimise for.

Sources: T04 official#F34–F39, F106–F110, F159; changelog#F27, F54; practitioner#F39, F123–F126, F133, F139, F157.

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

- *Mid-week.* Meta prorates the rest of the week. Its undated Help Centre example for a mid-week budget change still shows 25% extra flexibility: USD 100 changed to USD 50 at 00:00 on Wednesday caps Wednesday to Saturday at USD 212.50 plus what was spent from Sunday to Tuesday. Arithmetic: four remaining days × USD 50 = USD 200, plus 25% of USD 50 = USD 12.50 `[I]`. General daily flexibility has been 75% since 8 October 2025 (see section 2.11), so the example probably predates that change; the current mid-week figure is not confirmed (section 5).
- *Mid-day.* Meta sets a new spending target for the rest of the day; the limit for the rest of that day is 75% above the highest daily budget in place that day. Spend made before the change does not alter the target for the rest of the week. Reading `[I]`: raising a USD 100 budget to USD 200 at 14:00 puts the day's ceiling at 1.75 × USD 200 = USD 350; Meta gives no worked example for this rule, so verify before relying on it.
- *Timing.* An updated budget takes about 15 minutes to apply. If you paused the ad set to change its budget, unpausing can run it on the old budget for 15 minutes. Wait 15 minutes after a budget change before changing the bid, because a bid change is recognised 15 to 20 minutes after a budget change. A budget changed late in the day gives the system little time, so spend may fall short that day and catch up the next `[M]`.

**Where.** In Ads Manager, hover over the ad set or campaign, choose Edit, change the budget and Publish; you must be an ad account admin; a campaign-level budget is changed through Advantage+ campaign budget. In the mobile app: Edit, then Budget (or Budget and schedule), then Publish `[M]`.

**Decision it drives.** Daily versus lifetime follows from whether you need hour-based ad scheduling (lifetime) or scheduled budget increases and budget sharing (daily), and from whether the total or the daily rate is your real constraint.

**Common mistakes.** Treating a day at 1.75 times the daily budget as an error; making several budget edits in one day; changing a budget late in the day and judging that day.

Sources: T04 official#F44, F68, F100–F104, F128–F134, F154; official-dev#F20–F23; changelog#F46.

#### 2.6.2 Campaign budget versus ad set budget

**What they are.** With Advantage+ campaign budget on, Meta continually finds the best opportunities across ad sets and distributes the campaign budget in real time; if it is off, you give each ad set its own budget `[M]`. A campaign using it has one bid strategy for all its ad sets (2.1) and its pacing is set at campaign level (standard, accelerated delivery or ad scheduling) `[M]`.

**Why it behaves this way.** Moving money to the ad set where results cost least raises the total results for the same spend; the cost is that an ad set that is currently worse gets little, which may starve a test `[I]`. A practitioner makes the same trade-off statement (section 3).

**Controls on ad sets inside a campaign budget `[M]`.** A minimum spend target (daily or lifetime) is a best-effort floor, not a guarantee; a spend cap is a ceiling; both need a campaign-level budget. Worked example `[I]`: a campaign budget of USD 300 a day over three ad sets, with ad set A given a minimum target of USD 60 and a cap of USD 150: the system tries to give A at least USD 60 a day, never more than USD 150, and distributes the rest by opportunity.

**Where Meta stops.** Meta's pages in the sources describe the mechanics and give no recommendation on which budget type to use for scaling; practitioners disagree (section 3, section 5).

**Mistakes.** Treating a minimum spend target as a guarantee; adding minimums everywhere (a practitioner advises avoiding them except in extreme cases, section 3); not noting that a campaign with more than 70 ad sets cannot change its bid strategy or turn the campaign budget off `[M]`.

Sources: T04 official-dev#F25–F34; practitioner#F86, F122.

#### 2.6.3 Ad set budget sharing

**What it is.** A setting for campaigns that do not use a campaign budget, in which an ad set can share up to 20% of its daily budget with other ad sets in the same campaign, so budget can flex up or down when more opportunities exist (partial automation) `[M]`.

**Why.** It gives some of the benefit of moving money toward opportunity while leaving most of each ad set's budget fixed `[I]`. Compared with a campaign budget, budget sharing controls most of the budget and flexes up to 20% (daily budgets only); a campaign budget is fully automated and can take ad set minimum and maximum limits `[M]`.

**Meta's worked example `[M]`.** An ad set with a daily budget of USD 10 and the 75% daily flexibility shares USD 2 a day (USD 14 over a week); its maximum daily spend is (10 + 2) × 1.75 = USD 21 and its maximum weekly spend (10 + 2) × 7 = USD 84. A USD 20 ad set shares USD 4 a day, with a maximum of USD 42 a day and USD 168 a week.

**Limits `[M]`.** Daily-budget campaigns only; all objectives; all ad sets must use the same bid strategy; it affects only new and duplicated campaigns; with only one active ad set no sharing is applied. The field `is_adset_budget_sharing_enabled` is required when ad set budgets are used from API v24.0 (2025-10-08); it was added to campaign creation on 2025-08-18. Turning it off mid-flight is supported; Meta's page says both that turning it on mid-flight is a feature and, in a later section, that it is not supported, so it is unsupported until Meta confirms it.

**Where.** Campaign creation (ad set budgets); there is no separate path in the sources beyond the API field.

**Mistakes.** Confusing the 20% (how much an ad set shares) with the 75% (daily flexibility); expecting it in a campaign with Advantage+ campaign budget (they cannot be combined).

Sources: T04 official-dev#F45–F50; changelog#F37, F45.

#### 2.6.4 Spend limits

Three different limits are called "limits" and each does something different `[M]`:

1. *Ad set spend limits* (minimum target, cap) inside a campaign budget (2.6.2).
2. The *account spending limit* the advertiser sets; ads pause for the day when the lowest applicable limit is reached.
3. *Meta's own daily spending limit*, set from account history; if ads are paused and the budget is unspent, you may have reached it.

A cost per result goal or a bid cap is not an aggregate spend limit: it limits price, not money, and an affordable budget must be set separately `[P]`; the mechanism is that price limits act per auction `[I]`.

Sources: T04 official#F104; practitioner#F107; meta-ai#F14 (AI answer).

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

Sources: T04 official#F13, F60, F114, F158; practitioner#F60, F81, F85; meta-ai#F37 (AI answer); T11 budget arithmetic; T00 minimum-budget section (not read for this topic); T00 official#F153.

### 2.7 Budget scheduling and ad scheduling

**Budget scheduling.** It raises a campaign or ad set budget for chosen high-demand periods (times of day, days of the week, calendar dates or promotions). Each period has a start, an end and a budget value that is an absolute increase or a multiplier `[M]`. It works only with daily budgets. Limits: at most 50 periods per campaign or ad set; the total budget for a period cannot exceed 8 times the daily budget (Meta's example: a USD 100 daily budget gives a USD 800 maximum); each period lasts at least three hours; periods must not overlap (an AI answer, `[A]`). Meta may refund spend above the maximum allowed; the maximum depends on whether the period covered a full day or part of a day `[M]`. In the API, schedules are created and read on a `budget_schedules` edge; the developer page says the edge cannot be updated or deleted `[M]`. With Advantage+ campaign budget on, the setting is at campaign level, otherwise at ad set level `[A]`.

**Why it exists `[I]`.** Meta spreads a daily budget by the day; a promotion creates a short stretch with many more good opportunities, and a scheduled increase tells the system in advance that it may spend more there, rather than waiting for the daily flexibility to stretch.

**Ad scheduling.** It controls the hours and days of the week when ads can run; it works only with lifetime budgets, and outside the scheduled hours there is no spend `[M]`. In the API, `ad_schedule_start_time` and `ad_schedule_end_time` on ads are available for manual sales, manual app and Advantage+ app campaigns from 2024-06-24 `[M]`. For campaign budget pacing, the API's `day_parting` is described as ad scheduling; the developer page also describes ad scheduling there as individual start and end times, so the terms overlap in the sources (section 5). Details of standard pacing, accelerated delivery and day-parting rules are in [01-system-model](01-system-model.md#26-pacing-and-daily-spend).

**Where.** Ad set schedule (desktop): select the ad set, Edit, Budget and schedule, then set a start or stop date, specific days and times, no end date, or extend the end date of a completed ad `[M]`. In the mobile app: Edit, Schedule, Publish. An edit to an ad whose ad set has passed its end date fails with error 1487007; extend the ad set's end date to fix it `[M]`.

**Decision it drives.** Whether a known high-demand period justifies a scheduled raise; whether hour-of-day limits are worth losing the daily budget's flexibility.

**What is not known.** Whether a scheduled increase restarts the learning phase: Meta's AI assistant says it does not `[A]`, a practitioner says he does not know `[P]`, and no Meta page read answers it (section 5).

**Mistakes.** Using ad scheduling with a daily budget; expecting scheduled periods to overlap; assuming ad scheduling credits conversions outside the scheduled hours (unverified).

Sources: T04 official#F40–F44, F98–F99, F124–F127; official-dev#F27; changelog#F6; meta-ai#F42–F45; practitioner#F181.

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

Sources: T04 official#F42, F63, F67, F118–F119, F158, F164–F166; meta-ai#F15–F18 (AI answer); practitioner#F27–F28, F32, F158, F161.

### 2.9 Pacing and bidding theory from Meta's research, in plain words

The settings in this module sit on top of mathematics that Meta has partly published. None of it gives you a number to enter, but it explains why the settings behave as they do. The mechanisms Meta documents for its production system (the effective bid, budget pacing and bid pacing as one process, each strategy using a different pacing type) are covered in 2.1 and in [01-system-model](01-system-model.md#26-pacing-and-daily-spend).

**Allocating a budget across platforms as a "bandit" problem `[E]`.** A 2021-04-15 Meta Research post describes a budget being split across platforms (Facebook, Instagram and others) without knowing in advance how valuable an ad is on each. In plain words: each round the algorithm chooses where to bid, sees clicks and spend, and updates a *bid multiplier* for each platform, with the aim of maximising the advertiser's value within the budget. The related paper (arXiv 2103.10246, listed with the WWW 2021 conference) models this as a stochastic bandit problem with budget limits and proves that the algorithm's shortfall against a perfectly informed one stays small; the algorithm modifies a primal-dual method, each step solves a small program whose best answer gives the multiplier for each platform, and the answer is whole numbers, so no rounding step is needed `[E]`. The post says it beat earlier bandit algorithms and industry heuristics on logged data, without giving numbers, and the paper's real-data check used one dataset from a large internet advertiser `[E]`. The post's own framing is that advertisers usually treat bids as a black box and that scalability and budget management are the main challenges for automated products `[E]`.

*Illustration of what a bid multiplier does `[I]`.* With a base bid of USD 10 and multipliers of 1.2 for one platform and 0.8 for another, the system bids USD 12 and USD 8: it buys more where results are better and less where they are worse, without changing the budget.

**Pacing in a market where everyone paces `[E]`.** A 2018 paper (arXiv 1811.07166; one of seven authors was at Facebook Core Data Science according to a footnote) shows that when bidders use budget management in first-price auctions, the market has a unique steady state, can be computed efficiently with a standard convex program, and the bidders' regret stays small in realistic cases `[E]`. It is a research paper, and it does not say the production system works this way, and no Meta endorsement is implied.

**The variance reduction system (VRS) is not a bid strategy `[E]`.** A Meta AI blog describes VRS as an offline reinforcement-learning framework that aims to reduce the difference between the people who saw an ad and the wider eligible audience across demographic groups; first applied to US housing ads, then to credit and employment ads. It works by changing a controller that alters one of the bid, the estimated action rate or the ad quality, which changes the ad's chance of winning; it uses aggregated delivery measurements, not individual age, gender or race `[E]`. It is a separate control on the auction; nothing in the bid strategy settings changes it (for the policy side see [13-policy-privacy](13-policy-privacy.md)).

**Limits of this evidence.** None of these publications states that the algorithm is used in Meta's production ads system, and none gives a setting or threshold. For that reason section 3 carries academic pacing results as outside evidence, not as Meta's method.

Sources: T04 engineering#F6–F17, F10–F12; official#F167–F168; official-dev#F3.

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

Sources: T04 official#F69, F93–F97, F143–F153; official-dev#F60–F103.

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
| 2027 | Bid multipliers API ends | Developer page `[M]` |

The retirement stages of the legacy campaign types and the existing-customer budget cap are in [03-campaign-structure](03-campaign-structure.md).

Sources: T04 changelog#F4, F6, F27, F29, F37, F41, F45–F46, F49, F54, F68; official#F54, F83.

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

Sources: T04 practitioner#F1–F5, F10–F12, F17, F22, F95, F101, F104, F106, F110, F113–F114, F185; social#F1–F6, F12.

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

Sources: T04 practitioner#F58, F62, F84–F85, F90, F94, F100, F103, F108, F120–F122.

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

Sources: T04 practitioner#F21, F93, F125, F127, F136–F151.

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

Sources: T04 practitioner#F37–F43, F123–F135, F139, F157; social#F5, F11.

### 3.5 Budgets, structure and scheduling

What the evidence amounts to: opinion on when to give a campaign one pooled budget and when to fix budgets by ad set, minimum budgets quoted as rules of thumb, and untested scheduling frameworks. Meta gives no recommendation on budget type for scaling.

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

Sources: T04 practitioner#F29, F60, F64–F65, F81, F83, F85–F86, F98, F122, F130, F178, F181.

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

Sources: T04 practitioner#F25–F35, F71–F73, F99, F102–F103, F153, F159–F167, F175–F176, F179–F180.

### 3.7 Pacing and bidding theory outside Meta

What the evidence amounts to: academic papers show that budget pacing is a well-studied problem with computable solutions; none says Meta uses a particular algorithm.

| Who and when | What they found | Conditions | Relation to section 2 |
|---|---|---|---|
| Academic papers on multiplicative pacing (2017 and 2018; authors not named in the sources read) | Each buyer scales its bids by one pacing multiplier between 0 and 1, applied to every auction; an equilibrium exists; one equilibrium can be inefficient; finding the best one is hard (NP-hard); multiple equilibria are rare in random test cases | Not Meta's production system | A multiplier of 0.6 on a value of USD 40 per action would mean a bid of USD 24 in every auction `[I]`; Meta describes raising or lowering the bid auction by auction, which is compatible with this idea but not stated to be it |
| Same literature | Bidders on real platforms use a proxy bidder, so per-auction incentive analysis does not apply directly | | Consistent with the system placing bids for you (2.1) |

Sources: T04 engineering#F1–F5.

### 3.8 Automated rules

| Who and when | What they found or do | Conditions | Relation to section 2 |
|---|---|---|---|
| AnyTrack (vendor) | Pause an ad set when cost per result passes a threshold after a minimum spend and only outside learning (example: cost per purchase above USD 75 with spend above USD 100); five rules: pause at 2 times target CPA with zero conversions (3-day lookback), scale as in 3.6, lower the bid 30% in hours when CPA is 1.5 times the average, raise weekend budget 15% when CPM falls 15%, pause an ad when frequency is above 3.5 and click-through rate is down more than 25% (7-day lookback) | No data; may be incompatible with Meta's rule if a campaign budget is on (2.10) | Not tested |
| AnyTrack | Meta-only conversion data misses 20% to 30% of conversions since iOS 14.5, so ROAS pause rules built on it can stop profitable ad sets | Unsourced | Plausible direction; see [10-measurement](10-measurement.md) |
| TheOptimizer (vendor) | Its tool runs rules every 10 minutes; examples: pause at CPA above USD 50 for 3 days; raise the budget 20% after 7 stable days | Vendor product | Its interval is its own product, not Meta's |
| CTC | Stop-loss rules that turn off ads over a cost threshold had no discernible effect on account results | No sample for this finding | Unreconciled with the vendors' recommendations; no test on either side |

Sources: T04 practitioner#F4, F24, F152–F155, F185.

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

Sources: T04 practitioner#F47–F57, F76–F80, F168.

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
| Loomer (podcast), date not given | Cost and bid caps usually cause inconsistent delivery and questionable quality and rarely beat the algorithm | A native experiment; judge on quality of customers as well as count | Contradicts the claim that cost controls reliably help; no data |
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

For a target CPA of USD 50, arithmetic on those proposals `[I]`: 61% gives USD 30.50; the "10% below target" cost cap gives USD 45; the "15% to 20% above" bid caps give USD 57.50 to 60; "1.2 to 1.5 times" (3.2) gives USD 60 to 75; "50% above" for a migration test gives USD 75.

**Budgets, structure and scaling**

| Who and when | Claim | How to test it | Relation to Meta's statements |
|---|---|---|---|
| Barry Hott, 2025-08-17 | A USD 10,000 daily budget can spend USD 17,500 or as little as USD 2,500 on one day and at most USD 70,000 in a week | Read daily spend over several weeks for an account | Meta's pages state the upper side (up to 75% above, weekly cap 7 times); no Meta page read states a lower bound |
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

**Value rules (creator videos)**

| Who and when | Claim | How to test it | Relation to Meta's statements |
|---|---|---|---|
| Creator videos, 2026 | Value rules bid higher for high-value segments without excluding lower-value audiences; may raise cost per result while raising total ROAS; stop the system chasing cheap low-quality conversions; favour locations with lower shipping cost or higher order value, and desktop users; the default increase is 50%; keep ad sets broad; they work better in direct-to-consumer than in lead generation; like Google Ads bid adjustments | A split test of a rule against none, with the same budget | Meta says more conversions may come from preferred audiences but cost per result may rise; the default adjustment on Meta's page is 1.0 (no change), not +50% |
| Creator video | Value rule settings are at ad set level only, while account settings apply globally | Check the Ads Manager settings page | Meta's page says rule sets are saved on the ad account and attached to ad sets |

Sources: T04 social#F5–F9, F13–F16, F21–F22, F25–F29, F31–F44, F47–F68; youtube#F3–F5, F8–F9, F11, F14–F21, F28–F32, F34–F54, F58–F59, F65, F69–F71, F77–F78, F80–F96, F101–F106; practitioner#F74.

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

Sources: T04 meta-ai#F1–F50 (all AI answers).

## 5. What is not known

### 5.1 What Meta does not publish

- **The pricing rule and the weights of total value.** Meta's current pages state no formula for what a winner pays and no weights for the auction score; the only formula is from 2020 (see [01-system-model](01-system-model.md#22-the-auction-and-total-value)). A Meta AI blog post describes total value as the product of bid, estimated action rate and ad quality `[E]`, while the 2020 explainer adds the quality term `[M]`; neither gives units, so it is not known which form describes the current system.
- **Which pacing type each bid strategy uses.** Meta says each strategy uses a different type and does not say which.
- **A numeric boundary for a significant budget or bid change.** Meta's examples are USD 100 to 101 and USD 100 to 1,000. No percentage is published. It is also not stated whether the data an ad set gathered before a significant edit is discarded.
- **Whether a scheduled budget increase restarts learning.** No Meta page read answers it. A Meta FAQ is cited by the AI assistant but its text was not read.
- **How a goal's average is kept.** Meta says the weekly average is what the strategy keeps near the goal; what happens at day level, and whether the average ever covers a different period, is not stated.
- **Which bid strategies accept value rules; the range for placement rules; how value rules behave in special ad categories.** The Help Centre page on value rules was not found; the developer page was read in full for the limits, but not for which bid strategies accept value rules or for the placement range.
- **Incremental attribution.** The Help Centre article on eligibility, interaction with bid controls, whether results add across ad sets, how the estimate is calibrated and the launch date were not found. Whether the "incremental results" reporting metric and the "incremental attribution" model are one feature is not stated.
- **A matrix of which bid strategy works with which objective, optimisation goal, conversion location and budget type in the Ads Manager interface.** The developer pages list constraints for campaign budgets only.
- **A technical minimum budget.** Meta's pages read give two multipliers (5 times the goal; about 10 times the cost of the optimised action) but no minimum amount; the text of the "budget too low" warning is not verified.
- **How budget scheduling interacts with the 75% daily flexibility, whether the 8-times period maximum includes the base budget, and what "full day or part of a day" means for refunds.**
- **A scaling step size, a recommended budget type for scaling, a benchmark for cost per result, CPM or ROAS, or any controlled comparison of bid strategies.** Meta publishes none; all comparisons are vendor data or single accounts.
- **When each rename happened** (lowest cost to highest volume; cost cap to cost per result goal; minimum ROAS to ROAS goal).
- **How the algorithms in Meta Research publications relate to production.** The posts state none.

Sources: T04 consolidated conflicts C1, C3, C5, C17, C18, C25; gaps G2, G3, G4, G5, G6, G7, G9, G10, G12; engineering#F6–F17; practitioner#F25, F162 (learning threshold); official#F167.

### 5.2 Unresolved conflicts that matter to a learner

| Topic | One side | Other side | Status |
|---|---|---|---|
| Daily budget flexibility | 75% above, weekly cap 7 times (changelog, 2025-10-08; Help Centre mid-day rule) | 25% (undated developer page; the Help Centre's mid-week example) | The 75% is current; whether the mid-week Help example (which adds 25%) has been updated is not stated |
| Names | Help Centre: cost per result goal, ROAS goal | Developer: `COST_CAP`, `LOWEST_COST_WITH_MIN_ROAS`; older names in practitioner and AI material | Same strategies; user-facing names are the Help Centre's |
| ROAS goal range | 0.001 to 1,000.00 (Help Centre) | 0.01 to 1,000.0 (developer) | Check what Ads Manager accepts |
| Value rule limits | 4 criteria per rule, +1 to 1,000%, −1 to 90% (developer) | 2 criteria (AI assistant, a creator, a trade article); placement range +300%/−50% (AI assistant); 6 sets per account (trade article, and the developer page read in full on 1 December 2026) against 20 (an earlier partial reading of the developer page); default +50% (creator) against 1.0 (developer) | Meta's page governs; the other figures are unconfirmed |
| Value rules and strategies | Not available for ROAS goal or bid cap (AI assistant; one trade article) | Cost cap plus value rules is a good combination (a vendor); no Meta page lists eligibility | Open |
| Value rules and special ad categories | Not available for housing, employment or financial ad sets (trade article) | The older bid multipliers page restricts several bid adjustments in US housing, employment and credit ads | Scope open |
| Budget change that resets learning | No percentage (Meta); 20% (practitioners, an AI answer); USD 100 to 179 shown without re-entering learning (one community alert) | Loomer: a budget increase on a high-performing ad set no longer restarts learning | No measured threshold exists |
| Learning threshold wording | About 50 results in the week after the last significant edit (Help Centre, used in this module) | About 50 conversions a week as the minimum for predicting conversions; 50 to 100 or more a week works best for cost and ROAS goals (also Help Centre) | Both are Meta statements about different things; neither is a pass/fail rule |
| Incremental results versus incremental attribution | A reporting metric (Meta) | An optimisation setting (Meta) | Probably two features; not confirmed |
| Ad set budget sharing | Up to 20% shared | A 75% figure in the same page's example | Different features: 20% is what is shared, 75% is the daily flexibility |
| Turning on budget sharing mid-flight | A listed feature | "Not supported" in a later section of the same page | Unsupported until Meta confirms |
| Ad scheduling and `day_parting` | `day_parting` is the campaign-budget pacing option, also called ad scheduling | Ad scheduling on the same page is individual start and end times | Terminology unresolved |
| Rebalance rule types | Four listed (EVEN, PROPORTIONAL, NO_PAUSE_PROPORTIONAL, MATCHED_ONLY_PROPORTIONAL) | The page's example uses INVERSE_PROPORTIONAL | Use the listed four until Meta confirms |
| Cost control choice | Meta: use the cost per result goal | CTC and other practitioners: bid caps | A real disagreement; Meta's pages state the reverse of the practitioners |
| Duplicating to scale | Meta recommends combining ad sets so more reach the learning threshold | Some practitioners duplicate winners; others say duplication splits auctions | No data on either side |
| Stop-loss rules | CTC: no discernible effect | Vendors: recommended rules | No test on either side |
| The audit | Cost goal 140% (2026-08-06), 164.1% (2026-08-14) and "less than half the time" (2026-08-25) of target | Samples of 253 and 320 accounts and USD 181.9M, about USD 200M and just under USD 1.5B | Same firm, three samples, method partly published; unreliable until the method is shown |

Sources: T04 consolidated conflicts C1, C3, C5, C6, C7, C11, C12, C14, C15, C20, C24, C32–C35, C37, C41, C43, C44, C51; practitioner#F25, F162 (learning threshold).

### 5.3 Items waiting for verification

- Changes reported by CTC and not confirmed on any Meta page read: ad-set placement and platform exclusions removed on 2026-08-21; Threads added as a default placement on 2026-10-19 (with value rules able to reduce Threads bids by up to 90%); an agentic assistant in Ads Manager announced 2026-10-07; location fees on European placements from July 2026 `[P]`.
- A per-ad budget with an "Ensure delivery of this ad" option, reported from June 2026 by one agency, with no launch date given `[P]`.
- Meta's reported claim of 12% higher ROAS for "maximise value" goals (June 2025 coverage), not read.
- The statement attributed to Meta that value rules can raise cost per result by 20% to 1,000%: not in the value rules page read; the page's warning is only that cost per result may rise.
- A lifetime-budget rule attributed to Meta by one practitioner: a new lifetime amount must be at least the amount spent plus 10% of the last two days' spend; not read on a Meta page.
- Loomer's statement that Meta predicts about 10 optimised actions a day; the 10 a day is not on a Meta page read.
- Whether ad scheduling credits conversions outside the scheduled hours (a search snippet only).
- Meta's own name "Capped Inflated Budget Strategy" and the "liquidity" idea, both used by authors, not found on a Meta page.
- A change notice quoted by Loomer, "Changes to the cost per result goal and ROAS goal bid strategies", in which Meta is said to have updated the cost per result goal "to improve conversion volume" and the ROAS goal "to increase overall value"; undated and not confirmed.
- The Help Centre articles not read: incremental attribution; value rules (eligibility list); the high-demand period node; value optimisation for profit; best practices for campaign budgets; automated rule sub-guides; the Meta bid strategy guide and "about minimum ROAS" (both returned an error).
- Lead value optimisation: "Maximise value of conversions" is listed for leads in Ads Manager, but Meta's general requirements page does not mention leads; a separate rule on Meta's lead-goals page (50 or more a week for three weeks, 100 or more in 14 days `[M]`) is recorded in the campaign structure module (see [08-leads-messaging](08-leads-messaging.md)).

Sources: T04 consolidated unverified claims U2, U6, U7, U8, U9, U13, U14, U16, U17, U18, U19, U20, U23; gaps G12; practitioner#F171–F174.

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

## 7. Connects to

- [01-system-model](01-system-model.md): the bid per impression (bid × estimated action rate) is the auction's advertiser value; pacing, the 75% flexibility and the learning threshold set the limits within which every setting in this module works.
- [03-campaign-structure](03-campaign-structure.md): how many ad sets a budget can support (2.6.5), Advantage+ campaign budget against ad set budgets, the retirement stages of legacy campaigns and the existing-customer budget cap.
- [10-measurement](10-measurement.md): attribution windows and the March 2026 redefinition, Compare attribution settings, incremental attribution and Conversion Lift; what a cost per result or ROAS figure means before you set a goal on it.
- [11-diagnostics](11-diagnostics.md): under-delivery, learning limited, how long to wait, and scaling checks; the numbers in 3.6 are the practitioner side of those diagnoses.
- [12-playbooks](12-playbooks.md): which strategy and budget approach to start with for a given business, and peak-season budget plans.
- [02-signals](02-signals.md), [08-leads-messaging](08-leads-messaging.md), [09-app](09-app.md): value optimisation depends on the quality of the value sent (02) and on the lead and app rules (08, 09).
