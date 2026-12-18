# Auction ranking, price, pacing and budget allocation on TikTok: the maths

Verified on: 2026-12-17 (TikTok pages read on 2026-12-17; older TikTok facts from 2026-12-04 to 2026-12-16) · Card T-06 · Tags: `[M]` TikTok's own pages, `[E]` ByteDance research, `[T]` cited textbook or peer-reviewed theory (read, venue named), `[I]` our own inference or arithmetic (full list in the [evidence tags](../README.md#evidence-tags)).

This page asks how a TikTok auction ad is ranked and priced, and how a budget is paced, split across ad groups and used up. It keeps three things apart: what TikTok's pages state, what auction theory says in general, and what we reason ourselves. Every number in a worked example comes from a script ([`examples/auction-pacing.py`](examples/auction-pacing.py)) that the repository's checks re-run. Where TikTok publishes the inputs of an example the page uses them and says so; elsewhere the inputs are plain round numbers marked "illustrative input, not a benchmark", never typical values for any account.

**Read this first: TikTok publishes no ranking formula and no price rule.** Its glossary names three inputs (the ad's bid, its quality and the context of the user's view) and its bidding page says the auction ranks on bid price and the relevance an ad might have to people `[M]` (F1, F4). No page we found says how the inputs combine, what "quality" is made of, or what a winner pays beyond the billing event (per thousand impressions, per click or per view). So every ranking or price formula below is either theory `[T]` (Varian 2007; Balseiro, Lu and Mirrokni 2023) or our own `[I]`, and none of it is TikTok's. For what ByteDance's papers say about retrieval and ranking, read [the ranking-stack page](ranking-stack.md) instead of this one; it is not repeated here.

## 1. The question

1. What does TikTok state about how an auction ad is evaluated, ranked and priced?
2. What would standard auction theory add, and how far can it be trusted for TikTok?
3. How do the bid types (Maximum Results, Target Cost per Result, Cost Cap, Maximum Delivery) and the delivery types (standard, accelerated) change how a budget is spent?
4. How do daily, lifetime and dynamic daily budgets, the 125% day cap, the weekly cap and the partial-day rule turn a budget into spend?
5. How is one campaign budget split across ad groups, and what happens when a budget runs out?

## 2. The picture in plain words

**The auction is a scoring contest with a hidden score.** Each time an ad can be shown, TikTok says its system evaluates the ads that entered, compares them and shows some of them; an ad judged unlikely to succeed is not shown `[M]` (F1 to F3). How the score is made is not published `[I]`.

**The price is attached to an event, not to a rule we can see.** The bid is the price per thousand impressions, per click or per view, depending on the bidding method, and cost-per-click delivery aims at a price as close as possible to the bid `[M]` (F6 to F12). Whether the winner pays its own bid or the least needed to hold its place is not stated `[I]`.

**A budget is a pot with a speed setting.** Standard delivery spreads the budget evenly; accelerated delivery spends it faster without raising the total `[M]` (F26, F30). A daily budget caps a day at 125% and a dynamic daily budget averages over a week `[M]` (F42, F46). Theory describes pacing as a price on the budget: the tighter the budget, the more the system shades each bid `[T]` (F81).

## 3. Notation

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| b | Bid: what the advertiser enters (a price per thousand impressions, per click or per view, or a target cost per result) | currency per billing unit | `[M]` (F6 to F12, F19) |
| e | Quality index: everything in the score except the bid, collapsed into one number. TikTok publishes no such number | no unit, unpublished | `[T]` as "quality" in F78; our label `[I]` |
| s = b × e | The score in Varian's description of how Google ranked ads in 2006; not TikTok's rule | points | `[T]` (F78) |
| p | Price to keep a place: the least bid that holds the position | currency per billing unit | `[T]` (F77, F78) |
| v | Value of a win to the advertiser | currency | `[T]` (F80) |
| d | Highest competing bid in an auction | currency | `[T]` (F80) |
| μ | Price of the budget (dual multiplier), 0 or more; the bid is v ÷ (1 + μ) | no unit | `[T]` (F81) |
| D | Daily budget | currency per day | `[M]` (F40, F46) |
| W | Weekly cap of a dynamic daily budget: 7 × D | currency per week | `[M]` (F39, F42) |

Sources: F1, F4, F6–F12, F19, F39, F40, F42, F46, F77, F78, F80, F81

## 4. The derivation

### 4.1 What TikTok states: inputs, comparison and the quality gap

**TikTok states `[M]`.**
- Ads with the Auction buying type enter the auction, and the system uses the ad's bid, quality and the context of the user's view to evaluate it (F1).
- The system compares all the available auction ads and decides which to show; an ad it finds likely to succeed is delivered, and one it finds not competitive is not shown (F2, F3).
- The bidding page says the auction ranks ads on bid price and the relevance an ad might have to people, and that a strong bid can help reach and conversion volume (F4, F5).
- Actual results depend on real-time auction dynamics, campaign settings and user behaviour (F13).

**What the pages leave open `[I]`.** Two pages, two lists of inputs: the glossary says bid, quality and context; the bidding page says bid price and relevance. They are not contradictory, but neither says whether "relevance" is the same as "quality" or part of it. No page defines quality, gives its parts or gives a scale. "Context for the user's view" is likewise undefined. We therefore use a single placeholder, e, for everything except the bid, and say each time that it is ours.

**What ByteDance's research adds `[E]`.** The one ByteDance paper that tests on the TikTok advertising platform is about bidding for brand auction ads, assumes second-price auctions, and says it is for upper-funnel brand objectives and not for performance ads (F74 to F76). It is an assumption of the paper, not a statement of TikTok's price rule, and it is covered on the [ranking-stack page](ranking-stack.md).

Sources: F1–F5, F13, F74–F76

### 4.2 What the winner pays, as far as the pages say

**TikTok states `[M]`.** TikTok Ads Manager offers four bidding methods (F6). With CPM the bid is the price per thousand impressions (F7); with oCPM it is the price per thousand impressions, aimed at people likely to take the target action (F8); CPC delivery aims for a cost per click as close as possible to the bid (F9), and CPC is charged by click, CPM by impression (F10, F11); CPV is charged on focused views when one of the listed events happens first (F12). The developer enumeration lists the billing events CPC, CPM, CPV, OCPM, GD and the deprecated OCPC (F24).

**Not stated `[I]`.** No page says whether an oCPM winner pays its bid or less, whether the rival below it sets the price, or how a click-based and an impression-based bid are compared in one auction. If the system ranks on a common value per impression, as the word "relevance" might suggest, a click bid would have to be converted with a predicted click rate; that is our reading, not a statement.

Sources: F6–F12, F24

### 4.3 What theory adds: a rule that turns a score into a price

This section is theory. TikTok has not said it uses it.

**Theory `[T]`.** Varian ("Position auctions", International Journal of Industrial Organization 25, 2007) analyses an auction in which slots are sold by position, and the advertiser in a slot pays the bid of the advertiser just below it (F77). Section 8 of the same paper describes the Google auction of 2006 as ranked by the product of an ad-quality measure and the bid, with each advertiser paying the least needed to keep its position: the price per click to hold position t is q = b(next) × e(next) ÷ e(own), the paper's equation 20 (F78). The same paper also gives the Vickrey-Clarke-Groves payment, the harm an advertiser's presence does to the others (F79). The paper dates from 2006, concerns search ads and describes Google; it says nothing about TikTok.

**Worked example 1 (theory, illustrative inputs).** Four ads with round bids and quality indices that we chose. The score is bid × quality and the price is the next score divided by the ad's own quality.

<!-- example:theory-rank -->
Inputs: illustrative input, not a benchmark. Bids and quality indices are round numbers we chose; TikTok publishes neither a quality scale nor a price rule.

| Place | Ad | Bid | Quality index | Score (bid × quality) | Price to keep the place (next score ÷ own quality) |
|---|---|---|---|---|---|
| 1 | B | 3.00 | 1.5 | 4.50 | 2.67 |
| 2 | A | 4.00 | 1.0 | 4.00 | 2.50 |
| 3 | C | 2.50 | 1.0 | 2.50 | 2.00 |
| 4 | D | 1.00 | 2.0 | 2.00 | none shown (no ad below) |

- Order by bid alone: A, B, C, D. Order by score: B, A, C, D.
- The top ad bids 3.00 and would pay 2.67: the second score 4.00 divided by its own quality 1.5.
- Ad D bids 1.00, the lowest bid; its quality index 2.0 lifts its score to 2.00, which still ranks below ad C at 2.50. Quality moves a score, and does not always change the place.
<!-- /example:theory-rank -->

Two things to notice `[I]`. The ad that bids most (A) is not first: the ad that bids less but has a higher quality index is, which is the sense in which "quality can substitute for bid". And the first ad's price is below its bid, as the table shows, because the price depends on the ad below and not on its own bid. Whether TikTok's price falls below the bid is exactly what its pages do not say.

Sources: F77–F79

### 4.4 Bid types and what they do to pacing

T-08 owns the full maths of each bid strategy; this section stays at the pacing level.

**TikTok states `[M]`.**
- Maximum Results aims for the highest conversion volume within the budget and does not aim at a target CPA, so CPA fluctuates (F14, F15). Maximum Delivery needs no bid amount (F20); in the developer enumeration it is BID_TYPE_NO_BID, which disables bid control to spend the budget fully (F22).
- Target Cost per Result keeps the average cost per result at or below the amount you set, and also aims at it with actual CPA slightly above or below; it varies day to day while the average stays near the bid (F16 to F18). The glossary defines Cost Cap as a bid strategy that gives the system an average cost per result to achieve (F19), and the enumeration names BID_TYPE_CUSTOM "Cost Cap" and recommends it for cost stability although the budget may not be used effectively (F22, F23). Bid Cap is defined as a maximum amount the system can spend to achieve a result (F21). The two pages on Target Cost per Result differ on "at or below" against "slightly above or below"; both are given here.
- A Target Cost per Result ad group that fails to spend usually has a CPA bid that is too low; the pages say to raise the bid or switch to Maximum Results (F67). With low budget utilisation, raise the bid by at least 20% (F63). For Target Cost per Result with Reach and Video views objectives on auction, lowering a bid at once when results miss target leads to a drastic spending drop, and a bid entered high performs better than one raised gradually from low (F64, F65). After the learning phase, the same page says to raise a Maximum Results ad group budget by at least 20% at a time, for conversion events only (F60), while the budget page says to limit increases to no more than 30% per adjustment (F84): page A says at least 20%, page B says no more than 30%, and the pages do not reconcile them (see the [limits reference](../reference/limits.md#learning-period-and-start-up-thresholds), which lists the 30% figure and the disagreement). Raising a budget often raises cost per result (F61), and Maximum Results shows more cost volatility when competition is high (F66).
- The pages give budget-to-bid ratios: a Maximum Results daily budget of 10 times the average daily CPA of the past 7 days (F59); a Target Cost per Result budget of at least 10 times the CPA bid (F62); an ad group daily budget of at least 20 times the bid (F69). The minimums and steps themselves are in the [limits reference](../reference/limits.md) and are not repeated.

**Our reading `[I]`.** The glossary defines Cost Cap and Bid Cap as limits on cost per result, not as a rule for the bid in each auction, and how a cap becomes a bid per auction is not stated (section 5). If a cap acts on the bid placed in each auction, a cap below the going price would mean fewer wins and lower spend, and a loose cap would not bind, so spend would follow the budget. That would explain why the same budget can be fully spent under Maximum Delivery and left unspent under a tight cap, but it is a reading, not a statement.

<!-- example:ratios -->
Inputs: illustrative input, not a benchmark: a bid of 2.00, a target CPA of 12.00, 4 ad groups.

| Rule stated by TikTok | Arithmetic | Result |
|---|---|---|
| Ad group daily budget at least 20 × the bid | 20 × 2.00 | 40.00 |
| Target Cost per Result budget at least 10 × the CPA bid | 10 × 12.00 | 120.00 |
| Each ad group in a CBO campaign at least 5 × the target CPA | 5 × 12.00 | 60.00 |
| Campaign budget room for the ad groups in that last row (our sum) | 4 × 60.00 | 240.00 |
<!-- /example:ratios -->

Sources: F14–F23, F59–F67, F69, F84

### 4.5 Pacing as a price on the budget (theory)

This section is theory. TikTok has not said it paces this way.

**Theory `[T]`.** Balseiro, Lu and Mirrokni ("The Best of Many Worlds: Dual Mirror Descent for Online Allocation Problems", Operations Research 71(1), 2023, read as arXiv 2011.10124v3, section 6.2) take an advertiser with a budget, bidding in repeated second-price auctions. With hindsight the best plan wins the auctions that give the most value minus price within the budget (F80). With a price μ on the budget, the best bid in each auction is the value shaded by 1 + μ: x = v ÷ (1 + μ). The rule needs no knowledge of the rival's bid, and μ is adjusted using the payments actually made (F81).

**Worked example 2 (theory, illustrative inputs).** A fixed value per auction, twelve rival bids and a budget. The grid search stands in for the learning of μ.

<!-- example:pacing -->
Inputs: illustrative input, not a benchmark. Value per auction 10.00, budget 60.00, 12 auctions, highest rival bids 3, 4, 5, 5, 6, 7, 7, 8, 9, 9, 10, 12.

| Price of the budget μ | Bid = value ÷ (1 + μ) | Auctions won | Spend | Within budget | Value minus price, summed |
|---|---|---|---|---|---|
| 0.00 | 10.00 | 11 | 73.00 | no | 37.00 |
| 0.12 | 8.93 | 8 | 45.00 | yes | 35.00 |
| 0.25 | 8.00 | 8 | 45.00 | yes | 35.00 |
| 1.00 | 5.00 | 4 | 17.00 | yes | 23.00 |

- With no budget price (μ = 0) the bid is 10.00 and the spend is 73.00, which is 13.00 over the budget of 60.00.
- The smallest μ on a grid of 0.01 that keeps spend within the budget is 0.12: the bid falls to 8.93, 8 auctions are won and spend is 45.00.
- The advertiser still pays the rival's bid, never its own: shading the bid changes which auctions are won, not the price of a win.
<!-- /example:pacing -->

Notice `[I]`: spend does not change smoothly with μ, because a bid either beats a rival or does not. That is why real systems need a feedback loop, and it is why the same budget can leave money unspent.

**What a ByteDance paper reports `[E]`.** The paper on bidding for brand auction ads tested its method as a budget split on tens of thousands of TikTok brand campaigns over seven days, against the production bidding framework (F75). It is evidence that a bidding-and-pacing method exists for brand auctions, not a description of how TikTok's pacing works today (F76). See [the ranking-stack page](ranking-stack.md).

Sources: F75, F76, F80, F81

### 4.6 Budget pacing: standard, accelerated, daily, lifetime and dynamic

**Standard and accelerated delivery `[M]`.**
- Standard delivery spends the budget as evenly as possible within the delivery period (F26); it is available only with Target Cost per Result or Maximum Results (F27). Accelerated delivery is available only for Target Cost per Result ad groups with lead generation, website conversion or app promotion objectives (F28), can cause large swings in cost per action in the first three days (F29), and spends the budget faster without raising the total (F30).
- The developer enumeration names the two paces: PACING_MODE_SMOOTH spreads the budget evenly (the standard pace) and PACING_MODE_FAST spends as soon as possible; with Campaign Budget Optimization on, the setting is ignored and set to smooth (F25). Maximum delivery in GMV Max prioritises delivery and budget use while pacing spend within the campaign schedule (F83).
- Time-based budget pacing lets an advertiser set the daily budget as hourly shares, only for app advertisers in the upgraded Smart+ experience (F52, F82).

**Daily and lifetime budgets `[M]`.** A daily budget with standard delivery spreads spend evenly over the campaign (F31). A lifetime budget is spread across the scheduled period, so daily spend varies, and total spend will not exceed it by the end (F32, F33).

**Dynamic daily budget `[M]`.** BUDGET_MODE_DYNAMIC_DAILY_BUDGET is the average daily budget over a week: daily cost will not exceed 125% of the average and weekly cost will not exceed 7 times it (F42). The Help Center says the week runs from Sunday to Saturday, that a day can spend up to 25% more where delivery is better, and gives 50 USD as its example: daily spend from 37.50 to 62.50, weekly spend no more than 350 (F38 to F41). For a day, spend does not exceed 125% of the highest daily budget of that day (F46). A change made mid-week uses the new amount and the data that remains, before and after treated independently; a change mid-day is prorated and is a target, not a guarantee (F47 to F49). Availability differs by objective (F43). With campaign budget optimisation on, the campaign can use total, dynamic daily or daily mode, and the ad group budget settings are ignored (F44, F45).

**Our arithmetic `[I]`.** The 50 USD example's two daily figures are 75% and 125% of the budget, and the weekly cap of 350 is 7 times the budget. The example below combines days at the top figure with days at the lowest stated figure to see what the weekly cap allows.

<!-- example:dynamic -->
Inputs: TikTok's example, a daily budget of 50.00; the stated daily range 37.50 to 62.50; the weekly cap of 7 times the daily budget.

- Highest day: 50.00 × 1.25 = 62.50. Weekly cap: 7 × 50.00 = 350.00.
- The stated lowest day is 37.50, which is 75% of the daily budget; the highest day is 125%.

| Days at the highest spend | Days at the stated lowest spend | Week total | Against the weekly cap |
|---|---|---|---|
| 0 | 7 | 262.50 | within |
| 1 | 6 | 287.50 | within |
| 2 | 5 | 312.50 | within |
| 3 | 4 | 337.50 | within |
| 4 | 3 | 362.50 | over |
| 5 | 2 | 387.50 | over |
| 6 | 1 | 412.50 | over |
| 7 | 0 | 437.50 | over |

- If every other day were at the stated lowest spend, at most 3 days could be at the highest in one week.
- Seven days at the highest would total 437.50, 87.50 over the weekly cap, so the cap and not the daily limit decides.
<!-- /example:dynamic -->

**Partial days and fixed rules `[M]`.** If fewer than 24 hours remain in the schedule day, the daily budget is spent in proportion to the hours remaining; the page that says so covers Max Delivery for a product in GMV Max (F50). The LIVE GMV Max page we read gives two cases and no proportional rule: with a start time and continuous run the Max Delivery budget is spent from the start time onward each day, and with a start and end time between them (F51); no page found says the proportional rule applies beyond the product page. The lifetime minimum is the scheduled days times the daily minimum (F72), with 620 for 31 days as the page's own example (F71); a 1 bid over 30 days needs 600 (F70); and an unspent 3,000 over 30 days counts as 100 a day (F73).

<!-- example:lifetime -->
| Rule | Inputs | Result | Inputs from |
|---|---|---|---|
| Lifetime minimum for an ad group: scheduled days × the daily minimum | 31 days × 20 | 620.00 | TikTok's own example |
| Ad group lifetime budget: 20 × bid × campaign days | 20 × 1 × 30 | 600.00 | TikTok's own example |
| Unspent lifetime budget counted per day: unspent ÷ days | 3,000 ÷ 30 | 100.00 | TikTok's own example |
| Partial day: daily budget × hours left ÷ 24 | 120 × 6 ÷ 24 | 30.00 | illustrative input, not a benchmark |
| Hourly share: daily budget × share | 240 × 25% | 60.00 | illustrative input, not a benchmark |

- Left for the other hours in the last row: 240 − 60.00 = 180.00, which is 75% of the daily budget.
<!-- /example:lifetime -->

Sources: F25–F33, F38–F52, F70–F73, F82, F83

### 4.7 Campaign budget optimisation: how one budget is split

**TikTok states `[M]`.** With campaign budget optimisation (CBO) the platform divides one campaign budget among ad groups; the bid strategy is Maximum Results or Target Cost per Result, and delivery type is always standard (F54, F55). Each ad group should have at least 5 times the target CPA, at least 3 to 5 unique active ad groups are needed, and it does not work with one active ad group (F56 to F58). It is normal for most spend to come from one or two ad groups, because budget is auto-allocated to predicted better performers (F53).

**Not stated `[I]`.** No page gives the allocation rule, the measure of "better performer", how often it is revised, or how much an ad group may be starved.

**Theory in outline `[T]`.** The knapsack problem in Balseiro, Lu and Mirrokni (F80) is the same shape as budget allocation: with a fixed budget, take the opportunities with the best value for money first. In a smooth version, spending should move until the next unit of money buys the same extra result everywhere.

**Worked example 3 (our reasoning, illustrative inputs).** Results = a × √spend for two ad groups with different a. Equalising the marginal result per unit spent gives spend in proportion to a squared. TikTok states neither the curve nor this rule.

<!-- example:cbo -->
Inputs: illustrative input, not a benchmark. Results = a × √spend, a total budget of 100.00, and the two values of a below.

|  | a | Even split: spend | Even split: results | Equal-marginal split: spend | Equal-marginal split: results |
|---|---|---|---|---|---|
| Ad group 1 | 2.0 | 50.00 | 14.14 | 80.00 | 17.89 |
| Ad group 2 | 1.0 | 50.00 | 7.07 | 20.00 | 4.47 |

- Total results: even split 21.21, equal-marginal split 22.36, a gain of 5.4%.
- The gain exists only because the toy curve says the first ad group turns money into results faster; TikTok states no such curve.
<!-- /example:cbo -->

Sources: F53–F58, F80

### 4.8 What happens when the budget runs out

**TikTok states `[M]`.** Delivery pauses automatically when an ad group reaches its allocated budget (F35), the campaign stops when it reaches its campaign budget (F36), and with a lifetime budget delivery pauses until more is added (F34). The developer enumeration has separate statuses for an ad group over budget and a campaign over budget (F37). The pages also say non-conversion campaigns should spend 90 to 100% of the budget with cost per action at or below target before scaling (F68). Budget minimums, steps and account-balance rules are in the [limits reference](../reference/limits.md) and [module 04](../04-bidding-budget.md).

**Our reading `[I]`.** "Out of budget" and "unspent budget" have different causes. Spend stops at the cap when demand is high; spend falls short of the cap when the bid or target cannot win enough auctions. Example 2 shows the second case: the budget is not reached because wins come in whole steps.

Sources: F34–F37, F68

## 5. What TikTok states, what is theory, what is not stated

**TikTok states `[M]`:**
- the three inputs (bid, quality, context), the comparison of all eligible ads and the non-delivery of non-competitive ads (F1 to F3); ranking on bid price and relevance (F4);
- the billing event of each bidding method (F6 to F12, F24);
- standard and accelerated delivery, the smooth and fast pacing modes, and their availability (F25 to F30);
- the daily cap of 125%, the weekly cap of 7 times, the Sunday-to-Saturday week and the 37.50 to 62.50 example (F38 to F42, F46);
- the proportional-hours rule for partial days on the Max Delivery product page (F50);
- CBO's existence, settings and the normal concentration of spend (F53 to F58);
- what pauses delivery when a budget is reached (F34 to F37).

**Theory `[T]`** (what these papers show, not what TikTok does):
- Varian 2007: a position auction ranked by quality × bid, each advertiser paying the least that holds its place (F77, F78); the VCG payment as harm to others (F79).
- Balseiro, Lu and Mirrokni 2023: a budget-constrained bidder shades its value by 1 + μ (F80, F81).

**ByteDance research `[E]`:** one paper on bidding for TikTok brand auction ads assumes second-price auctions (F74 to F76).

**Our reasoning `[I]`:** the placeholder quality index e, the three worked examples, the weekly-cap combinations, the reading of caps and budget-to-bid ratios, and the square-root toy model.

**Not stated by TikTok, so unknown:**
- the score formula, its weights, the scale and the meaning of "quality" and "context";
- the price rule: first price, next price, or something else; whether the bid is a ceiling;
- how the bid types turn into the bid placed in each auction (T-08);
- how CBO decides the split, and whether Cost Cap, Bid Cap and Target Cost per Result differ in the pacing they use;
- whether the proportional-hours rule applies outside the Max Delivery product page;
- whether TikTok paces by shading bids, by entering fewer auctions, or both.

Where pages seem to differ, this page says so: Target Cost per Result "at or below" the amount (F16) against "slightly above or below" (F17).

## 6. What this means in practice

Only where the sources support it:
- Judge price by what you were charged per billing event, not by the bid: the pages give the bid as a price per unit, with no statement that the winner always pays it (F6 to F12) `[I]`.
- If a Target Cost per Result ad group is not spending, the pages point at a low CPA bid first (F67); for Target Cost per Result with Reach and Video views objectives on auction, lowering a bid at once is said to cut spend sharply (F64).
- A budget is not always spent in full: standard delivery spreads it, a dynamic daily budget averages it over a Sunday-to-Saturday week with a 125% day cap, and a lifetime budget varies by day (F26, F32, F39, F46).
- With CBO, read results at campaign level, and expect one or two ad groups to take most of the spend (F53).

## 7. Related modules

- [01 System model](../01-system-model.md): the auction, bids, budgets and delivery in prose.
- [04 Bidding and budget](../04-bidding-budget.md): bid strategies, budget types, CBO.
- [00 Foundations](../00-foundations.md): the account structure these settings sit in.
- [Limits and rules reference](../reference/limits.md): budget minimums, steps and bid limits.
- [Retrieval and ranking in ByteDance research](ranking-stack.md): what ByteDance's papers say, not repeated here.
- Counterparts: [Meta auction and pacing](../../meta/maths/auction-pacing.md), [Google Ad Rank and pacing](../../google/maths/ad-rank-pacing.md).

## 8. Sources

TikTok pages read for this card on 2026-12-17: the Ads Manager glossary, the bidding methods page and the best practices for bidding strategies page; the LIVE Max Delivery page was read to check the partial-day rule; the scaling page was read and added nothing new. The other TikTok facts, from the Help Center and the developer documentation, were read between 2026-12-04 and 2026-12-17. Facts are in `tiktok/research/facts.jsonl`; the F numbers on this page resolve through `tiktok/research/source-maps/maths-auction-pacing.json`. The new facts have ids starting `t06-20261217`; the theory facts keep the ids they have on Google's page (`g03-20261217-20` to `-22`, `-24` and `-25`).

Theory read in full:
- Varian, "Position auctions", International Journal of Industrial Organization 25 (2007) 1163 to 1178 (F77 to F79).
- Balseiro, Lu and Mirrokni, "The Best of Many Worlds: Dual Mirror Descent for Online Allocation Problems", Operations Research 71(1), 2023, read as arXiv 2011.10124v3, section 6.2 (F80, F81).

Not read: TikTok developer pages beyond those already in the library (a plain fetch returns only a title; no browser was used for this card).

Sources: F1–F84
