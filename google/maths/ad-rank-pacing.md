# Ad Rank, price, budget and pacing: the maths

Verified on: 2026-12-17 (Google pages read on 2026-12-17) · Card G-03 · Tags: `[M]` Google's own pages, `[T]` cited textbook or peer-reviewed theory (read, venue named), `[I]` our own inference or arithmetic (full list in the [evidence tags](../README.md#evidence-tags)).

This page writes down, step by step, how Google's search auction decides who shows and who pays (Ad Rank, thresholds and price), and how a daily budget, the monthly limit and the 1 June 2026 schedule pacing turn a budget into spend. Every number in a worked example comes from a script ([`examples/ad-rank-pacing.py`](examples/ad-rank-pacing.py)) that the repository's checks re-run. Where Google publishes the inputs of an example the page uses them and says so; elsewhere the inputs are plain round numbers marked "illustrative input, not a benchmark", never typical values for any account.

**Read this first: Google publishes no Ad Rank formula.** The About Ad Rank page lists the factors, gives a simplified example with no formula, and says the example does not account for all the factors `[M]` (F2, F7). The actual CPC page gives no formula and no money amounts in its example (F18). So every formula for Ad Rank or price on this page is either theory `[T]` (Varian's 2007 paper) or our own `[I]`. Google's statements, theory and our reasoning are kept in separate paragraphs and tagged.

## 1. The question

1. Ten ads could show for a search. How do the **bid**, **ad quality** and the **Ad Rank thresholds** decide who is eligible, who wins and in what order?
2. What does the winner pay, and why is the price often below the bid?
3. What does the bid have to be, for an ad of a given quality, to clear a threshold or beat a rival?
4. How do a **daily budget**, a **daily limit** of twice the budget and a **monthly limit** of 30.4 times the budget spend money over a month, and what changed on **1 June 2026** for campaigns with an ad schedule?
5. If a budget is too small to buy every opportunity, how would a bidder choose which to buy? (This is theory; Google does not say it works this way.)

## 2. The picture in plain words

**The auction is a scoring contest with a bar to clear.** Each time someone searches, every eligible ad gets a score called Ad Rank. Two things happen with it: first it is compared with a minimum score (the threshold) to decide whether the ad may show at all, then the surviving ads are put in order `[M]` (F1, F4). A higher bid helps, but quality and the search context also feed the score, so a lower bid on a better ad can win `[M]` (F2, F23).

**The price is the cheapest way to keep your place.** Google says you pay only what is needed to clear the thresholds and beat the ad just below you, so the bid is a ceiling and not a price `[M]` (F16, F21). The picture is a race on a score: you pay for just enough speed to stay ahead of the runner behind you, and for the bar at the finish if nobody is behind you `[I]`.

**A budget is a pot with two taps.** The daily budget is an average. Google lets one day spend up to twice it and caps a month at 30.4 times it `[M]` (F25, F26). Pacing is how the system decides, auction by auction, when to spend. Theory describes pacing as a price on the budget: the tighter the budget, the higher the price, and the more selective the buyer `[T]` (F52, F53).

## 3. Notation

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| AR | Ad Rank, the score of an ad in one auction. Google gives no scale | points (Google's examples are unitless numbers) | `[M]` (F1, F5) |
| T | Ad Rank threshold: the minimum Ad Rank to show in a location. Set dynamically per auction | same as AR | `[M]` (F8, F12, F13) |
| b | Bid: the most you are willing to pay for a click (max CPC) | currency per click | `[M]` (F2) |
| e | Quality index of an ad: everything in Ad Rank except the bid, collapsed into one number. Google publishes no such number | no unit; unpublished | `[T]` as "quality effect" in F49; our label `[I]` |
| AR = e × b | Varian's description of how Google ranked ads in 2006 to 2007 | points | `[T]` (F49) |
| c | Actual CPC: the price paid for one click | currency per click | `[M]` (F16, F20) |
| x_s, v_s | Click-through rate of position s, and the value per click of the advertiser in it | probability; currency per click | `[T]` (F48) |
| D | Average daily budget | currency per day | `[M]` (F25) |
| n | Number of scheduled active days in a month | days | `[M]` (F55) |
| M(D, n) | Largest amount a month can cost with an ad schedule | currency | `[M]` rule (F55), notation `[I]` |
| μ | Budget "price": the shading in the pacing form of the bid, bid = v ÷ (1 + μ) | no unit, 0 or more | `[T]` (F53) |

Sources: F2, F5, F8, F12, F13, F16, F20, F25, F48, F49, F53, F55

## 4. The derivation

### 4.1 What Google states: factors, thresholds and two passes

**Google states `[M]`.** Ad Rank is a set of values that decides whether an ad is eligible and, if so, where it appears relative to other ads (F1). It is calculated twice in each auction: once for eligibility, once for position among the eligible ads (F4). Google runs a separate auction for each ad location (F54). The About Ad Rank page says Ad Rank is based on six factors (F2):

1. your bid;
2. the quality of your ads and landing page;
3. the Ad Rank thresholds;
4. the competitiveness of an auction;
5. the context of the person's search;
6. the expected impact from your ad assets and other ad formats.

The same page says its assessment of ad quality is summarized in the Quality Score (F3), while two other Google pages say Quality Score is diagnostic and is not an input at auction time, and that the auction uses real-time evaluations of the three quality components (F14, F15). Read together, "quality" in factor 2 means the real-time components, and the Quality Score is a summary of them `[I]`.

**Thresholds `[M]`.** Thresholds are set dynamically at each auction (F8). Lower-quality ads face higher thresholds (F9), ads in higher positions face higher thresholds (F10), and thresholds can vary with location, device and the topic of the search (F11). Google's own numbers are illustrative: a minimum of 0 to show anywhere and 40 for the top location (F12, F13). Google gives no real threshold values.

**Competitiveness `[M]`.** A larger Ad Rank gap makes the higher-ranking ad more likely to win, and it may pay more (F22).

**Worked example 1 (Google's own numbers).** Google's simplified example, with the eligibility and location sorted out. Whether each position is "eligible" is Google's statement (F5); the table is Google's example laid out by us `[I]`.

<!-- example:google-rank -->
Inputs: Google's own simplified numbers from the About Ad Rank page, minimum Ad Rank 0 to show anywhere and 40 for the top location.

| Advertiser | Ad Rank | Eligible to show | Where it can show | Why |
|---|---|---|---|---|
| A | 80 | yes | top location, position 1 | clears 40 |
| B | 50 | yes | top location, position 2 | clears 40 |
| C | 30 | yes | below the results, position 1 | clears 0, misses 40 |
| D | 10 | yes | below the results, position 2 | clears 0, misses 40 |
| E | -10 | no | none | not eligible for any position |
| F | -30 | no | none | not eligible for any position |
| G | -35 | no | none | not eligible for any position |

- Eligible anywhere: 4 of 7. Eligible for the top location: 2. Eligible only lower down: 2.
- Gap between the two top-location advertisers: 80 − 50 = 30 Ad Rank points. Margin of the lowest top-location advertiser over the threshold: 50 − 40 = 10.
<!-- /example:google-rank -->

The top and absolute top counts in Google's table follow from this order: the 80 has an impression on absolute top and on top, the 50 only on top, and the 30 and 10 on neither `[M]` (F6).

Sources: F1–F15, F22, F54

### 4.2 What the winner pays, according to Google

**Google states `[M]`.** You pay only what is minimally needed to clear the Ad Rank thresholds and beat the Ad Rank of the competitor immediately below you (F16). If no competitor below you clears its threshold you pay the reserve price, the threshold rounded up to the minimum billable unit (F19), which is $0.01 in the U.S. (F20). You are never charged more than your max CPC unless you use automated bidding tools (F21). Thresholds and prices are typically higher above the results than below (F24). Google adds that the price is influenced not only by the competitor immediately below but also by the competitors below them (F17).

**Worked example 2 (Google's own numbers).** Google's pricing example, written as "the Ad Rank each advertiser needs to hold its place". The "needed" column is the larger of the next advertiser's Ad Rank and the location's minimum, which is how we read Google's sentences `[I]`.

<!-- example:google-price -->
Inputs: Google's own simplified numbers from the actual CPC page. Google gives no money amounts.

| Advertiser | Ad Rank | Location | Must just beat | Ad Rank needed to hold the position | Cushion (Ad Rank − needed) |
|---|---|---|---|---|---|
| A | 80 | above the results | advertiser B (50) | 50 | 30 |
| B | 50 | above the results | the minimum (40) | 40 | 10 |
| C | 30 | below the results | advertiser D (10) | 10 | 20 |
| D | 10 | below the results | the minimum (8) | 8 | 2 |
| E | 5 | does not show | falls below the minimum (8) | none | none |

- Above the results the minimum is 40, so only 2 of 5 advertisers qualify; below the results the minimum is 8, so 2 of the remaining 3 show and 1 does not.
- The Ad Rank needed to hold a position is a quantity in Ad Rank points. Turning it into a price per click needs a rule that links points to money, which Google does not publish (section 4.3).
<!-- /example:google-price -->

Two things to notice `[I]`. The needed Ad Rank of the top ad (50) is the next ad's score, not its own, which is why a high Ad Rank does not mean a high price. And the 50-point ad is held to the threshold of 40, not to any rival, which is why ads above the results can cost more than ads below even with nobody beneath them (F24).

Sources: F16–F21, F24

### 4.3 What theory adds: a rule that turns points into money

**Theory `[T]`.** Varian's "Position auctions" (International Journal of Industrial Organization 25, 2007, pages 1163 to 1178, read in full) models an advertiser a with value v per click who is assigned a slot s with click-through rate x_s, so the advertiser's expected profit is (v − p_s) × x_s, where p_s is the price per click (F48). In the paper's base case slots go to bids in order and the price per click is the bid of the advertiser immediately below (F48). Section 8 then says Google ranks ads by the product of an ad-quality measure and the bid, and that each advertiser pays the least needed to keep its position (F49). For advertisers ordered by e × b, the price per click for advertiser s to hold position t is

> price = (e_next × b_next) ÷ e_s,

where "next" is the advertiser just below that position (Varian's equation 20) `[T]` (F49). The paper dates from 2006 and describes the auction of that time, so it is theory about a past design and not a description of Google's auction today `[T]`. Google's current page lists more factors than quality and bid (F2).

**Our derivation `[I]`.** Put the thresholds in the same units as Ad Rank. An advertiser must reach AR_needed = the larger of the next ad's Ad Rank and the location's threshold, so with AR = e × b the least bid that holds the position is b_min = AR_needed ÷ e. That is the price, and it matches Google's description of the price as "just enough" (F16). Three consequences follow by algebra:

- the price per click is below the bid whenever the advertiser's Ad Rank is above AR_needed, so the bid is a ceiling `[I]`;
- the price does not depend on the advertiser's own bid, as long as it keeps the position `[I]`;
- doubling the quality index at the same rival halves the price, and halving it doubles the price. Google says only that higher-quality ads can often pay less per click (F23); the factor of two is our result under the rule `[I]`.

**Worked example 3 (illustrative inputs, Varian's rule).** The advertisers take Google's Ad Ranks 80, 50, 30, 10 and 5 from example 2, with bids and quality indices chosen to give those Ad Ranks.

<!-- example:varian-price -->
Inputs: illustrative input, not a benchmark. Bids, the quality index and the rule Ad Rank = quality × bid are illustrative or from theory, not Google's numbers; only the minimums 40 and 8 are borrowed from Google's example.

| Advertiser | Bid (USD per click) | Quality index | Ad Rank = quality × bid | Location | Ad Rank needed to hold the position | Price per click = needed ÷ quality, rounded up to the cent | Price at or below bid |
|---|---|---|---|---|---|---|---|
| A | $10.00 | 8 | 80 | above the results | 50 | $6.25 | yes |
| B | $25.00 | 2 | 50 | above the results | 40 | $20.00 | yes |
| C | $6.00 | 5 | 30 | below the results | 10 | $2.00 | yes |
| D | $5.00 | 2 | 10 | below the results | 8 | $4.00 | yes |
| E | $1.00 | 5 | 5 | does not show | $1.60 would be needed | none | no |

- Advertiser B bids the most ($25.00) and still ranks second, because its quality index is lower than A's. Advertiser A bids $10.00 and ranks first.
- B pays $20.00 because the binding requirement above the results is the minimum 40, not an advertiser: 40 ÷ 2 = 20.00.
- A pays $6.25 = 50 ÷ 8: the bid at which its Ad Rank just reaches B's 50.
- E would need a bid of 8 ÷ 5 = $1.60 to clear the minimum 8 below the results; it bids $1.00, so it does not show.

The same rival, for different quality. Advertiser A must stay above Ad Rank 50 whatever its quality; the price is 50 ÷ quality:

| Quality index | Ad Rank to beat | Price per click, rounded up | Unrounded |
|---|---|---|---|
| 2 | 50 | $25.00 | $25.0000 |
| 4 | 50 | $12.50 | $12.5000 |
| 8 | 50 | $6.25 | $6.2500 |
| 16 | 50 | $3.13 | $3.1250 |
<!-- /example:varian-price -->

The rounding up to the cent is Google's rule (F20); the last row shows it at work: $3.125 becomes $3.13. What the example cannot show `[I]`: Google says lower-quality ads face higher thresholds (F9), but gives no way to compute that, so the example keeps the thresholds fixed; and the quality index is one number standing for several things Google estimates separately.

Sources: F9, F16, F20, F23, F48, F49

### 4.4 Which price rule? The next bid, or the harm done to the others

Section 4.3 used a price that depends on the advertiser directly below. Theory has a second rule, and Google's own wording leans toward it `[I]`.

**Theory `[T]`.** In the position auction with next-bid pricing, equilibrium bids are not simply values: each bid lies between combinations of the next bid and values (equations 5 to 7), so bidding the true value is not automatically best (F51). In the Vickrey-Clarke-Groves (VCG) mechanism an advertiser pays the harm its presence does to the others, the difference between what they get with it present and absent. For position s − 1 the payment is the sum over the lower positions t of v_t × (x_(t−1) − x_t). This is the expected payment per impression; divide it by the click-through rate x_(t−1) of the position to get the price per click, as the example below does. Truthful reporting is then a dominant strategy, and this payment equals the lowest symmetric equilibrium payment of the next-bid auction, whose lower bound is equation 11 (equations 14 and 15) (F50).

**Google states `[M]`.** The price is influenced not only by the competitor immediately below but also by the competitors below them, and this applies at every position down the page (F17). Google does not name the rule.

**Our reading `[I]`.** A price that depends on the one advertiser below does not move when advertisers further down change. A price built as harm done to everyone below does. Google's sentence describes the second pattern. That is consistent with a VCG-like price, but it does not show that Google uses VCG, and Google's examples (F16) are too simple to tell the rules apart. Treat the choice of rule as unknown.

**Worked example 4 (illustrative inputs, both rules, no quality term).**

<!-- example:gsp-vcg -->
Inputs: illustrative input, not a benchmark. Four advertisers with values per click $8.00, $5.00, $3.00, $1.00; three positions with click-through rates 0.30, 0.20, 0.10; bids equal values; no quality term.

| Position | Click-through rate | Next-bid price | Harm-on-others price | Next-bid price if the third value is $2.00 | Harm-on-others price if the third value is $2.00 |
|---|---|---|---|---|---|
| Position 1 | 0.30 | $5.00 | $3.00 | $5.00 | $2.67 |
| Position 2 | 0.20 | $3.00 | $2.00 | $2.00 | $1.50 |
| Position 3 | 0.10 | $1.00 | $1.00 | $1.00 | $1.00 |

- Position 1 under the harm-on-others rule: ($5.00 × (0.30 − 0.20) + $3.00 × (0.20 − 0.10) + $1.00 × (0.10 − 0.00)) ÷ 0.30 = $3.00.
- Lowering the third advertiser's value moves the position 1 price from $3.00 to $2.67 under the harm-on-others rule and leaves it at $5.00 under the next-bid rule.
- The harm-on-others price is never above the next-bid price in these inputs: position 1 $3.00 against $5.00, position 2 $2.00 against $3.00, position 3 $1.00 against $1.00.
<!-- /example:gsp-vcg -->

The click-through rates are made up and Google publishes no such table; the example only shows how the two rules react to a change far down the page `[I]`. The next-bid column uses bids equal to values only so the two formulas can be compared on the same inputs; in equilibrium of the next-bid auction bids differ from values (equations 5 to 7), and Varian shows the VCG outcome is the lowest symmetric equilibrium, so the comparison is not a ranking of the two auctions by revenue `[T]` (F50, F51).

Sources: F17, F50, F51

### 4.5 Thresholds and impression share

Google defines impression share as impressions divided by total eligible impressions (F46), and says it counts auctions where the ad showed and auctions where it was competitive enough to show, for example where it could show at twice its current bid, but not where it would need about a 1,000% bid increase (F47). Read with section 4.3 `[I]`: under a rule where Ad Rank rises with the bid, an ad that could show at twice its bid is one whose Ad Rank would clear the bar at that bid. The estimate of which auctions count is Google's, and it is not published `[M]` (F47).

Sources: F46, F47

### 4.6 The daily limit, the monthly limit and what is billed

**Google states `[M]`.** For most campaigns the daily spending limit is twice the average daily budget and the monthly limit is 30.4 times it, the average number of days in a month (F25, F26). Delivery is spread through the day so that spend does not exceed the average daily budget by more than twice (F44). When the budget is insufficient Google reduces how often ads appear so the budget lasts longer (F45). Spend on a single day can go to twice the budget, which Google calls overdelivery (F42), and if served cost is above a limit Google covers the difference, so billed cost stays within it (F30, F43). Some campaign types have no daily limit (F31). If a campaign starts mid-month the monthly limit counts only the days it ran (F32). If you change the daily budget mid-month, the monthly limit is the amount already spent plus the new daily budget times the remaining calendar days (F37).

**Worked example 5.** Google's numbers where it gives them; the busy and quiet month is our own, taken from module 01.

<!-- example:limits -->
Inputs: the $10 daily budget, the $23 and $310 served, and the $103 spent with 7 days left at $10 a day are Google's own examples; the month of 4 busy and 26 quiet days is illustrative input, not a benchmark (it is the one used in module 01).

| Quantity | Working | Result |
|---|---|---|
| Daily spending limit | $10 × 2 | $20 |
| Monthly spending limit | $10 × 30.4 | $304 |
| Billed on the $23 day | smaller of $23 and $20 | $20 |
| Google covers on that day | $23 − $20 | $3 |
| Billed on the $310 month | smaller of $310 and $304 | $304 |
| Google covers over that month | $310 − $304 | $6 |
| Served in a month with 4 days at $20 and 26 at $9 | 4 × 20 + 26 × 9 | $314 |
| Billed in that month | smaller of $314 and $304 | $304 |
| Monthly limit after a mid-month change | $103 + $10 × 7 | $173 |

- Every day in that month stayed at or below the daily limit of $20, so no single day broke a rule; the month as a whole was $10 over the monthly limit, and that part is not billed.
<!-- /example:limits -->

Google's two limits are statements about what you are billed. How the system chooses which auctions to enter inside those limits is not published `[M]` (F45), and section 4.8 describes a theoretical way to do it.

Sources: F25, F26, F30–F32, F37, F39, F41–F45

### 4.7 Ad schedules and the 1 June 2026 pacing change

**Google states `[M]`.** From 1 June 2026, for ad schedules that turn campaigns off on whole days of the week, the monthly limit is still 30.4 times the daily budget (F27), but pacing now aims to spend up to it however many days the campaign runs, and a campaign never runs on a day the schedule turns off (F57). Schedules that turn campaigns off only for hours inside a day are not affected (F56). The update covers all campaign types that support ad scheduling, including Performance Max, Search, Display, Video and Shopping; Local Services ads, Hotel commission ads and Smart campaigns are not affected, and App campaigns do not support ad scheduling (F58). Google gives the largest a month can cost as (F55):

- with 15 scheduled days or fewer: (daily budget × 2) × active days;
- with 16 days or more: daily budget × 30.4;

and says reaching these depends on inventory, competition and bid strategy targets (F36). A budget-limited campaign scheduled for 15 days or fewer should typically spend the maximum (F36). Changing a schedule without changing the budget does not change the monthly pacing target (F40). Campaigns in a shared budget all follow the same behaviour (F38).

**Our derivation `[I]`.** The daily limit allows at most 2 × D per active day, so n active days can cost at most 2 × D × n. The monthly limit allows at most 30.4 × D. A month can cost the smaller of the two:

> M(D, n) = min(2 × D × n, 30.4 × D)

The two meet where 2 × n = 30.4, that is n = 15.2. For whole days, n of 15 or fewer gives 2 × D × n and n of 16 or more gives 30.4 × D, which is exactly Google's rule (F55); the script checks this for every n from 1 to 31. To spend a goal S over n days, the daily budget is S ÷ (2 × n) when n is 15 or fewer and S ÷ 30.4 when it is 16 or more.

**Worked example 6 (Google's three examples, then a sweep).**

<!-- example:schedule -->
Inputs: Google's three published examples from the June 2026 pacing page (daily budget, active days and goal as Google gives them), then a sweep with a daily budget of $100 that is illustrative input, not a benchmark.

| Case | Daily budget | Active days | Old pacing target (D × n) | New pacing target (D × 30.4) | Maximum a month can cost | What binds | Daily budget for the goal |
|---|---|---|---|---|---|---|---|
| Google example 1 | $100 | 20 | $2,000 | $3,040 | $3,040 | monthly limit | $65.79 |
| Google example 2 | $100 | 10 | $1,000 | $3,040 | $2,000 | daily limit | $50.00 |
| Google example 3 | $200 | 10 | $2,000 | $6,080 | $4,000 | daily limit | $100.00 |

- Daily budget needed for the first goal: $2,000.00 ÷ 30.4 = $65.79, which Google rounds to about $66.
- The two limits meet where 2 × n = 30.4, that is n = 15.2: with 15 active days the daily limit allows 30 budget-days, below 30.4; with 16 it allows 32, above 30.4. This is why Google's rule switches between 15 and 16 days.

Sweep with a daily budget of $100:

| Active days | Daily limit × days (2 × D × n) | Monthly limit (30.4 × D) | Maximum a month can cost | What binds |
|---|---|---|---|---|
| 5 | $1,000 | $3,040 | $1,000 | daily limit |
| 10 | $2,000 | $3,040 | $2,000 | daily limit |
| 15 | $3,000 | $3,040 | $3,000 | daily limit |
| 16 | $3,200 | $3,040 | $3,040 | monthly limit |
| 20 | $4,000 | $3,040 | $3,040 | monthly limit |
| 31 | $6,200 | $3,040 | $3,040 | monthly limit |
<!-- /example:schedule -->

In Google's second example the new target (3,040) is out of reach because the daily limit stops spend at 2,000 `[M]` (F33). The page's wording "pacing aims at 30.4 times the budget" and "the month can cost at most 2 × D × n" are therefore both true at once for a short schedule, and the second is the one that binds `[I]`.

Sources: F27, F33–F36, F38, F40, F55–F59

### 4.8 Pacing as a price on the budget (theory only)

Google does not say how it decides which auctions to enter inside a budget (F45). Theory offers one answer.

**Theory `[T]`.** Balseiro, Lu and Mirrokni, "The Best of Many Worlds: Dual Mirror Descent for Online Allocation Problems", Operations Research 71(1), 2023 (read as arXiv 2011.10124, section 6.2), study an advertiser with a budget bidding in repeated second-price auctions. Looking back, the best plan wins the auctions that maximize the sum of (value − price) while the sum of prices stays within the budget (F52). With a multiplier μ on the budget constraint, the best bid in each auction is the value divided by (1 + μ): value shaded down by a budget "price", and it does not need to know the competing bid (F53). The multiplier is updated from the payments actually made (F53).

**Our reading `[I]`.** With μ = 0 the budget does not bind and you bid your value. A tighter budget needs a larger μ, so the bid drops and only the auctions where value is large compared with price are won. Pacing then is a dial on the bid, set so the money lasts. That matches Google's statement that a budget that is too small makes ads appear less often (F45), but it does not show that Google uses this method.

**Worked example 7 (illustrative inputs).**

<!-- example:pacing -->
Inputs: illustrative input, not a benchmark. Ten auctions, values v and prices d as listed, and a budget of 18; all in the same made-up money unit.

| Auction | Value v | Price d if won | v ÷ d | Bid v ÷ (1 + μ), μ = 1.00 | Result |
|---|---|---|---|---|---|
| 1 | 12 | 4 | 3.00 | 6.00 | win |
| 2 | 10 | 5 | 2.00 | 5.00 | win |
| 3 | 9 | 3 | 3.00 | 4.50 | win |
| 4 | 8 | 2 | 4.00 | 4.00 | win |
| 5 | 8 | 6 | 1.33 | 4.00 | lose |
| 6 | 6 | 2 | 3.00 | 3.00 | win |
| 7 | 5 | 4 | 1.25 | 2.50 | lose |
| 8 | 4 | 1 | 4.00 | 2.00 | win |
| 9 | 3 | 2 | 1.50 | 1.50 | lose |
| 10 | 2 | 1 | 2.00 | 1.00 | win |

- Without a budget, bidding v wins all 10 auctions, spends 30 and gains 37 (the sum of v − d).
- With the budget of 18, μ = 1.00 is the largest multiplier that still wins the same auctions: any μ above 0.50 up to 1.00 gives 7 wins, spend 18 and gain 33.
- At μ = 0.50 the tie at v ÷ d = 1.50 is won (ties go to the advertiser, as in the paper) and the spend is 20, above the budget. The auctions lost at μ = 1.00 are those with v ÷ d below 2.00.
<!-- /example:pacing -->

The example finds μ by trying breakpoints in hindsight, knowing every price. A real bidder does not know the prices in advance, which is why the paper updates μ from observed payments `[T]` (F53).

Sources: F45, F52, F53

## 5. What Google states, what is theory, what is not stated

**Google states `[M]`:**
- Ad Rank has six factors, is calculated twice per auction, and decides eligibility and position (F1, F2, F4).
- Thresholds are dynamic, depend on quality, position, location, device and topic, and the numbers on the help pages are illustrations (F8 to F13).
- You pay the least needed to clear the thresholds and beat the ad below; competitors further down also influence the price; the price is rounded up to the cent in the U.S. (F16, F17, F20).
- Daily limit 2 × budget, monthly limit 30.4 × budget, overdelivery is covered, and since 1 June 2026 pacing for day-off schedules aims at the monthly limit (F25, F26, F42, F43, F57).

**Theory `[T]`** (what these papers show, not what Google does):
- Varian 2007: in a position auction ranked by quality × bid, each advertiser pays the least bid that keeps its position (F49); next-bid pricing and VCG pricing differ (F48, F50).
- Balseiro, Lu and Mirrokni 2023: a budget-constrained bidder shades its value by 1 + μ (F53).

**Our reasoning `[I]`:** the "needed Ad Rank" table, the price per click for illustrative bids and qualities, M(D, n) and its 15.2-day crossover, and our reading of Google's sentence on competitors below.

**Not stated by Google, so unknown:**
- the Ad Rank formula, its weights, the scale of Ad Rank, and the values of the thresholds (F7, F11);
- the pricing rule beyond "just enough to beat the one below" (F16, F18);
- how the system decides which auctions to enter within a budget (F45);
- whether Google uses the multiplier method of section 4.8.

Where two Google pages seem to differ, this page says so: the About Ad Rank page says the quality assessment is summarized in the Quality Score (F3), other pages say Quality Score is not an input (F14, F15).

## 6. What this means in practice

Only where the sources support it:
- A high bid does not guarantee a place: at the same bid, quality can substitute for bid, and Google says a larger gap in Ad Rank favours the higher one (F2, F22).
- The max CPC is a ceiling, not the price (F16, F21). Judge price by the average actual CPC in the account, not by the bid `[I]`.
- If an ad schedule turns off days, check the maximum a month can cost before setting the daily budget: with 15 days or fewer the daily limit binds, and the budget needed for a goal is the goal divided by 2 × n (section 4.7, `[I]`; Google's own examples F33 to F35).
- Reaching a spending limit is not guaranteed; it depends on inventory, competition and bid strategy targets (F36).

## 7. Related modules

- [01 System model](../01-system-model.md): the auction, Ad Rank, Quality Score, price, daily budget and overdelivery in prose.
- [04 Bidding and budget](../04-bidding-budget.md): budgets and total budgets, bid strategies.
- [03 Campaign structure](../03-campaign-structure.md): budgets at campaign creation.
- [11 Diagnostics](../11-diagnostics.md): reading a campaign limited by budget.
- [Limits and rules reference](../reference/limits.md): the numbers Google sets.
- Meta's counterpart: [auction value, pacing and budget allocation](../../meta/maths/auction-pacing.md).

## 8. Sources

Google pages read on 2026-12-17: About Ad Rank, Actual CPC, Ad Rank thresholds, Changes to Google Ads budget pacing for Ad Scheduling, About spending limits (daily and monthly), About impression share. Facts are in `google/research/facts.jsonl`; the F numbers on this page resolve through `google/research/source-maps/maths-ad-rank-pacing.json`. The new facts have ids starting `g03-20261217`.

Theory read in full:
- Varian, "Position auctions", International Journal of Industrial Organization 25 (2007) 1163 to 1178 (F48 to F51).
- Balseiro, Lu and Mirrokni, "The Best of Many Worlds: Dual Mirror Descent for Online Allocation Problems", Operations Research 71(1), 2023, read as arXiv 2011.10124v3, section 6.2 (F52, F53).

Sources: F1–F59
