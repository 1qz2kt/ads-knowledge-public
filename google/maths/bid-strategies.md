# Google bid strategies: what each maximises, what limits it and the trade-off

Verified on: 2026-12-17 (Google pages read on 2026-12-17) · Card G-05 · Tags: `[M]` Google's own pages, `[E]` Google's own research (the paper named), `[I]` our own inference or arithmetic (full list in the [evidence tags](../README.md#evidence-tags)).

This page takes the seven bid strategies a beginner meets in Google Ads, Maximize conversions, Maximize conversion value, Target CPA, Target ROAS, Maximize clicks, Target impression share and Manual CPC, and for each one writes down three things as plain formulas: what it **maximises**, what **limits** it, and the **trade-off** you accept. It also explains the **bid, budget and target simulators**. Every number in a worked example comes from a script ([`examples/bid-strategies.py`](examples/bid-strategies.py)) that the repository's checks re-run. Where a Google page gives the inputs of an example the page uses them and says so; everything else is a plain round "illustrative input, not a benchmark", never a typical value for any account.

**Read this first: Google publishes no formula for any of these strategies.** Google's pages say what each strategy aims for and what it needs `[M]` (F4, F43, F50, F60, F67). The only formulas on this page come from two research papers by Google authors: "Autobidding with Constraints" (WINE 2019) and a survey of auto-bidding (arXiv 2408.07685) `[E]` (F23 to F29). They study a model of an auto-bidder; they do not say that Google Ads runs that exact method. So every formula below is the research model `[E]` or our own working on it `[I]`, and each is laid beside what Google states `[M]`. Where the model and the products seem to agree, the page says "agrees with", never "proves".

**The names, exactly as the facts say `[M]`.**
- From June 2026 Google Ads shows Target CPA and Target ROAS as standalone options, separate from "Maximize conversions" and "Maximize conversion value" (F1). "Maximize conversions with a Target CPA" and "Target CPA" are the same strategy, and so are "Maximize conversion value with a Target ROAS" and "Target ROAS"; Google calls the change a visual label change, and the API, Google Ads Editor and mobile app show the new names later, so both names appear for a while (F3).
- No change in naming or behaviour is planned for Maximize conversions and Maximize conversion value when used without a target (F2). Google's page on Smart Bidding (answer 7065882) says the relabelling needs no action in your account (F96).
- This page uses the new names. "Target CPA" below means Maximize conversions with a target CPA, and "Target ROAS" means Maximize conversion value with a target ROAS (F39).
- **Enhanced CPC:** it ended for Search and Display campaigns effective the week of March 31, 2025, and campaigns not migrated before then now effectively use Manual CPC (F72, F73). The help page for hotel campaigns still describes Enhanced CPC as a setting for hotel campaigns with a Manual CPC or CPC% strategy (F13), and the same page says that starting Q4 2026 Hotel campaigns will migrate to new Search campaigns for Travel (F15), where Enhanced CPC is not available (F75, F76). The pages read do not say when any one account migrates, so check your own account.
- Target CPC exists only for Demand Gen campaigns (F97) and is outside the seven.

## 1. The question

1. For each of the seven strategies, what is it trying to maximise, and what stops it?
2. What do you give up when you choose one over another?
3. Why does a **target** (a cost per conversion or a return) behave like an average, and why can the conversions bought last cost much more than the target?
4. What does a **bid, budget or target simulator** show, and what does it leave out?
5. What changed on 17 August 2026 for campaigns limited by budget, and which strategies does it touch?

## 2. The idea in plain words

**Every auction is a small offer: pay a price, get a chance of value.** For one search, winning costs a price `p` and brings an expected value `v` (a chance of a conversion, or an expected sale amount, or just a click). A bid strategy cannot change the price; it only decides which offers to take `[I]`.

**A sensible shopper ranks offers by value for money and buys down the list until something stops them.** What stops them is the strategy's limit: a budget that runs out, an average-cost target that would be broken, a share you wish to reach, or a bid you typed `[I]`. The strategies differ only in what "value" means and which limit applies. The research paper shows that bidding in proportion to the value of the click, with one constant chosen to respect the limits, buys exactly that list `[E]` (F24).

**A target is an average, and the last purchases cost more than the average.** If you add cheap conversions first, the average stays low while each added conversion costs more than the one before. A target CPA lets the shopper keep adding until the average, not the latest purchase, reaches the target `[I]`. That is why Google says some conversions cost more and some less (F4), and why the last ones can cost a multiple of the target (Example 5).

**A simulator replays a past week.** It asks what would have happened in recent auctions at another bid or target, using auction data such as Quality Score, keyword traffic and competition `[M]` (F78, F79). It is a replay of the last 7 days, not a forecast.

## 3. Notation

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| j | One auction, one chance to show an ad | no unit | `[E]` (F23) |
| v | Expected value of winning auction j. For clicks it is 1, for Maximize conversions it is the chance a click converts, for conversion value it is that chance times the value of a conversion | clicks, conversions or currency | `[E]` (F23, F26) |
| p | Price you would pay if you won auction j | currency per click | `[I]` (the papers write the price as a cost per click) |
| b | The bid for auction j | currency per click | `[E]` (F24) |
| B | Budget for the period | currency | `[E]` (F23) |
| T | Target cost per conversion (Target CPA) | currency per conversion | `[E]` (F23) |
| R | Target ROAS written as a ratio, so 500% is 5 | value per currency | `[M]` for the 500% example (F44), `[I]` for the ratio |
| α_B, α_T | Dual variables: the price of the budget limit and of the target limit. Plainly, how much extra value the strategy would gain per extra unit of each limit | value per currency | `[E]` (F24) |
| k | Bid multiplier: the bid is k times v, so an auction is won when p ÷ v is at most k | currency per unit of value | `[I]` |
| s | Target impression share | share, 0 to 1 | `[M]` (F61, F65) |

Sources: F23, F24, F26, F44, F61, F65

## 4. The derivation

### 4.1 What Google states about each strategy

| Strategy | What Google says it aims for `[M]` | What Google says limits it or is needed |
|---|---|---|
| Maximize conversions | The most conversions for the budget, regardless of their value (F17); aims to spend the whole budget (F33) | Conversion tracking; designed to spend the full daily budget and so limited by budget by design (F34); the Lost IS (budget) column is not usable with it (F35) |
| Maximize conversion value | The most conversion value for the budget; may bid higher for auctions expected to bring more value (F17, F40) | Conversion values with transaction-specific values; Search, Shopping and Demand Gen only (F42); spends the budget without a target (F38) |
| Target CPA | As many conversions as possible at the average cost per conversion you set; some cost more and some less (F4) | The target and the budget; Google says a target set too low can forgo clicks that would convert (F49); bid limits not recommended (F10) |
| Target ROAS | Maximum bids set to maximise conversion value while aiming for a return equal to the target (F43); bids high on a likely high-value conversion and low otherwise (F18) | Conversion values; a target set too high may limit traffic (F45); at least 15 conversions in the past 30 days for Search and Shopping (F47) |
| Maximize clicks | As many clicks as possible within the budget; does not optimise for impression share (F50, F51) | The budget and an optional maximum CPC limit, which if set too low stops it reaching its goal (F52, F53); not a good choice if the goal includes a specific Ad Rank or cost per conversion (F57) |
| Target impression share | Bids set to show among top ads, as the first of the top ads, or anywhere on the results (F60); Search Network only (F59, F66) | A maximum CPC bid limit, which if set too low stops it reaching the share (F62, F63) |
| Manual CPC | You set the highest price you will pay for a click; you pay only for clicks (F67) | Your own bids; the amount charged is often below the max. CPC (F69) |

Two statements apply across the Smart Bidding rows. Existing bid adjustments are not used by these strategies, except a -100% device adjustment (F36, F37, F64). Under Target CPA a device adjustment changes the target rather than the bid (F7, Example 1).

**Example 1, Google's own device-adjustment example.**

<!-- example:device-target -->
Inputs: Google's own example on the Target CPA page, a target CPA of $10 and a +40% mobile bid adjustment.

- Under Target CPA the adjustment changes the target, not the bid: $10 × (1 + 40%) = $14 on mobile.
- Google adds that a -100% mobile adjustment prevents the ads showing on mobile devices.
<!-- /example:device-target -->

Sources: F1 to F7, F10, F17, F18, F33 to F37, F40, F42 to F45, F47, F49 to F53, F57 to F67

### 4.2 One model for the strategies that maximise something `[E]` `[I]`

The research papers write the bidder's job as: win the auctions that give the most total value, while total spend stays inside the limits `[E]` (F23, F27). With a 0 or 1 choice `x_j` for each auction:

- maximise the sum over j of `x_j · v_j`;
- limit 1, a budget: the sum of `x_j · p_j` is at most `B`;
- limit 2, a target cost per unit of value `T`: the sum of `x_j · p_j` is at most `T` times the sum of `x_j · v_j`. For Target CPA, `v` is conversions and `T` is the target CPA; for Target ROAS, `v` is value and `T = 1 ÷ R` `[E]` (F23, F26) `[I]`.

The WINE 2019 paper solves this with linear programming duality and obtains one bid for each auction, `b = (v + Σ α_c · v_c) ÷ Σ α_c`, where each constraint c has a dual variable α_c `[E]` (F24). Writing it for the two limits above, with the target's term `T · v`, gives

> **b = v · (1 + α_T · T) ÷ (α_T + α_B)** `[E]` (F24, F28), written out by us `[I]`.

Three things follow, and the paper states the first two `[E]`:
1. The bid is proportional to `v`. A click twice as likely to convert gets twice the bid.
2. Bidding this way is optimal if and only if the auction is truthful, and, by Theorem 1 of the paper (page 23), it comes within the value of `2|C|` auctions of the best possible choice, for `|C|` constraints (F24). The survey adds that for auctions that are not truthful the formula is not optimal (F29). Google does not say which of its auctions meet the paper's definition of truthful, so the match with Google Ads is not shown.
3. In practice the dual variables are estimated from past data with machine learning and updated by control loops (F29). That fits Google's statement that bids are set from historical information and auction-time signals (F4), but Google does not say it works this way `[I]`.

The paper's bid wins an auction when it reaches the price, `b ≥ p`, which is the same as `p ÷ v ≤ k` with `k = (1 + α_T · T) ÷ (α_T + α_B)` `[I]`. So **every strategy below is a rule for choosing one number k**, and the choice of k decides which auctions are won `[I]`. The toy week below has eight auctions with illustrative inputs.

**Example 2, the eight toy auctions.**

<!-- example:auctions -->
Inputs: eight auctions, each with a chance that a click converts, the price to win one click and the value of a conversion (illustrative input, not a benchmark). The last two columns are computed: price ÷ chance, and chance × value ÷ price.

| Auction | Chance a click converts | Price to win a click | Value of a conversion | Cost per conversion if won | Value per $ if won |
|---|---|---|---|---|---|
| A | 0.10 | $1.00 | $20 | $10.00 | 2.00 |
| B | 0.08 | $1.20 | $20 | $15.00 | 1.33 |
| C | 0.05 | $1.00 | $150 | $20.00 | 7.50 |
| D | 0.04 | $1.50 | $20 | $37.50 | 0.53 |
| E | 0.03 | $1.20 | $200 | $40.00 | 5.00 |
| F | 0.02 | $1.00 | $20 | $50.00 | 0.40 |
| G | 0.02 | $1.50 | $90 | $75.00 | 1.20 |
| H | 0.01 | $1.00 | $20 | $100.00 | 0.20 |

- A bid of k times the chance of converting wins an auction when k × chance is at least the price, which is the same as k being at least the cost per conversion in the fifth column.
<!-- /example:auctions -->

Sources: F4, F23, F24, F27 to F29

### 4.3 Maximize clicks, Maximize conversions, Maximize conversion value: only a budget

**Formula `[I]`.** With no target, `α_T = 0` and `k = 1 ÷ α_B`. The bid is `v ÷ α_B`: proportional to the value of each auction, with one constant set so the budget just runs out `[E]` (F24, F28). The three strategies differ only in `v`:
- Maximize clicks: `v = 1` for every click, so the bid is the same for every auction, and the strategy buys the cheapest clicks first `[I]` (the research survey names budget optimisation as maximising clicks given a daily budget, F26). This agrees with Google's note that Maximize clicks does not account for the difference between mobile and desktop clicks (F54).
- Maximize conversions: `v` is the chance a click converts.
- Maximize conversion value: `v` is that chance times the value of the conversion. Google says it may bid higher for auctions expected to bring more value (F17).

**What limits them `[M]`.** The budget. Google says Maximize conversions and Maximize conversion value are designed to spend the full daily budget and are limited by budget by design (F34), which is why the Lost IS (budget) column does not fit them (F35). Without a target, Maximize conversion value tries to spend the average daily budget fully, and if you spend much less now it could raise spend significantly (F38).

**Trade-off `[I]`.** You get the most volume the budget can buy, with no promise on cost per conversion or return: as the budget grows the strategy buys worse and worse auctions, and Google says the actual CPA or ROAS will fluctuate as you adjust the budget (F94). If you have a specific ROI goal, Google points you to Target CPA or Target ROAS instead (F32, F41).

The first example uses the click types of module 04 section 2.2; the second compares the three strategies on one budget.

**Example 3, two click types under three objectives.**

<!-- example:click-types -->
Inputs: the two click types of module 04 section 2.2 (illustrative input, not a benchmark).

| Click type | Chance a click converts | Value of a conversion | Expected value per click |
|---|---|---|---|
| A | 2% | $100 | $2.00 |
| B | 5% | $20 | $1.00 |

- Maximize conversions counts conversions, so B ranks first (5% against 2% chance).
- Maximize conversion value counts value, so A ranks first ($2.00 against $1.00 per click).
- Maximize clicks gives both click types a value of 1, so neither ranks first on this basis; only the price of the click separates them.
<!-- /example:click-types -->

**Example 4, three strategies on one budget.**

<!-- example:budget-only -->
Inputs: the eight auctions above and a budget of $5 for the period (illustrative input, not a benchmark). Each strategy takes auctions in the order of its own measure (cheapest click, lowest cost per conversion, highest value per dollar) and stops when the next one does not fit.

| Strategy | Auctions won | Clicks | Spend | Conversions | Conversion value | Cost per conversion | Value per $ spent |
|---|---|---|---|---|---|---|---|
| Maximize clicks | A, C, F, H | 4 | $4.00 | 0.18 | $10.10 | $22.22 | 2.53 |
| Maximize conversions | A, B, C, D | 4 | $4.70 | 0.27 | $11.90 | $17.41 | 2.53 |
| Maximize conversion value | C, E, A, B | 4 | $4.40 | 0.26 | $17.10 | $16.92 | 3.89 |

- The same budget buys the same number of clicks under all three, yet different conversions and value: the objective decides which clicks are bought, and the budget only says when to stop.
<!-- /example:budget-only -->

Sources: F17, F26, F28, F32, F34, F35, F38, F41, F54, F94

### 4.4 Target CPA: an average held, a margin that costs more

**Formula `[I]`.** Maximise the conversions subject to total spend ≤ `T` × total conversions (and the budget). The bid is `v · (1 + α_T · T) ÷ (α_T + α_B)` `[E]` (F24, F28). If only the target binds (`α_B = 0`) this is `v · (T + 1 ÷ α_T)`, which is **at least** `T · v` and grows as the target loosens. Once the budget also binds, the denominator grows and the multiplier can fall below `T` `[I]`.

**Marginal against average `[I]`.** The strategy keeps adding auctions until the running average cost per conversion reaches `T`. Each added auction costs more than the last, so the auction at the margin costs more than `T` while the average stays at or below it. Example 5 shows it, and shows that the shortcut "bid = target × chance of converting" understates the multiplier. Module 04 gives that shortcut as a simplification of our own, not Google's formula, and the page now calls it a lower bound when only the target binds; when the budget binds first the bid can be lower (section 4.6).

**What limits it `[M]`.** Two things can stop it, and they are different. The **target** stops it when the average would pass `T` (target-limited; budget may go unspent). The **budget** stops it when money runs out first (budget-limited; the average ends below `T`). Google says a target set too low may forgo clicks that could convert, resulting in fewer total conversions (F49), actual CPA can differ from the target because of factors outside Google's control and because the actual conversion rate can differ from the predicted one (F5), and that you should compare actual CPA with the average target CPA, which includes device adjustments and past changes (F8).

**Trade-off `[I]`.** You control the average cost per conversion and give up volume above it. The simulator rows later on show the price of that volume.

**Example 5, Target CPA on the toy auctions.**

<!-- example:tcpa -->
Inputs: the eight auctions and a target CPA of $20 (illustrative input, not a benchmark). Auctions are added in order of cost per conversion while the running average cost per conversion stays within the target.

| Auction added | Its own cost per conversion | Spend so far | Conversions so far | Average cost per conversion | Average within $20? |
|---|---|---|---|---|---|
| A | $10.00 | $1.00 | 0.10 | $10.00 | yes |
| B | $15.00 | $2.20 | 0.18 | $12.22 | yes |
| C | $20.00 | $3.20 | 0.23 | $13.91 | yes |
| D | $37.50 | $4.70 | 0.27 | $17.41 | yes |
| E | $40.00 | $5.90 | 0.30 | $19.67 | yes |
| F | $50.00 | $6.90 | 0.32 | $21.56 | no |
| G | $75.00 | $8.40 | 0.34 | $24.71 | no |
| H | $100.00 | $9.40 | 0.35 | $26.86 | no |

- Result: A, B, C, D, E are won, for $5.90 and 0.30 conversions, an average of $19.67. The last auction won (E) costs $40.00 per conversion on its own, 2.00 times the target.
- To win through E and lose F, the bid multiplier k must be at least $40.00 and below $50.00 per unit of conversion chance, which is 2.00 to 2.50 times the target.
- The shortcut "bid = target × chance of converting" is k = $20. It wins only A, B, C: $3.20 for 0.23 conversions, an average of $13.91, which leaves the target's room unused.
- Compare Maximize conversions on a budget of $9 (illustrative input, not a benchmark): it wins A, B, C, D, E, F, G for $8.40 and 0.34 conversions, an average of $24.71. Against the target run it buys 0.04 more conversions for $2.50 more, which is $62.50 per added conversion.
- Add a budget of $5 (illustrative input, not a benchmark) to the $20 target: the budget stops the run after D, at $4.70 for 0.27 conversions, an average of $17.41. The budget binds first, and the target's room goes unused.
<!-- /example:tcpa -->

Sources: F4, F5, F8, F24, F28, F49

### 4.5 Target ROAS: the same shape, with value

**Formula `[I]`.** Same as Target CPA with `v` as expected value per click and `T = 1 ÷ R`: maximise value subject to total spend ≤ total value ÷ `R`. The bid is `v · (1 + α_T ÷ R) ÷ (α_T + α_B)`, at least `v ÷ R` when only the target binds `[E]` (F24) `[I]`. Google's own description matches the structure: it sets maximum bids to maximise conversion value while aiming for a return equal to the target (F43), bidding high on a likely high-value search and low otherwise (F18), and Maximize conversion value with a target ROAS behaves like Target ROAS (F39).

**What limits it `[M]`.** The target and the budget, as above. A target ROAS set too high may limit traffic and total conversion value (F45). Bid limits are not recommended because they restrict the AI (F46). Google's example of the percentage: $5 of sales for each $1 of spend is a target ROAS of 500% (F44).

**Trade-off `[I]`.** You hold the average return and give up the value that would have come at a lower return. A target ROAS is not a minimum for each sale: the last purchases made return less than the target while the average does not (Example 6).

**Example 6, Target ROAS on the toy auctions.**

<!-- example:troas -->
Inputs: the eight auctions and a target ROAS of 300%, which is the ratio 3.0 (illustrative input, not a benchmark). Auctions are added in order of expected value per dollar while the running value per dollar stays at or above the target. Google's own example for the percentage form is $5 of sales for each $1 of spend, 500%.

| Auction added | Its own value per $ | Spend so far | Expected value so far | Value per $ so far | At or above 3.0? |
|---|---|---|---|---|---|
| C | 7.50 | $1.00 | $7.50 | 7.50 | yes |
| E | 5.00 | $2.20 | $13.50 | 6.14 | yes |
| A | 2.00 | $3.20 | $15.50 | 4.84 | yes |
| B | 1.33 | $4.40 | $17.10 | 3.89 | yes |
| G | 1.20 | $5.90 | $18.90 | 3.20 | yes |
| D | 0.53 | $7.40 | $19.70 | 2.66 | no |
| F | 0.40 | $8.40 | $20.10 | 2.39 | no |
| H | 0.20 | $9.40 | $20.30 | 2.16 | no |

- Result: C, E, A, B, G are won, for $5.90 of spend and $18.90 of expected value, 3.20 per dollar. The last auction won (G) returns only 1.20 per dollar on its own, below the target of 3.0.
- With a bid of k times the expected value of the click, winning through G and losing D needs k at least 0.8333 and below 1.8750; the shortcut "bid = value ÷ target" is k = 0.3333.
- The shortcut wins only C, E: $2.20 of spend for $13.50 of expected value, so it also leaves the target's room unused.
- The module's shortcut example (its own illustrative input, not a benchmark): a click expected to bring $60 under a 400% target gives $15.00, and one expected to bring $10 gives $2.50; when only the target limits spending, the bid in the theory's formula is not below these.
<!-- /example:troas -->

Sources: F18, F24, F39, F43 to F46

### 4.6 Which limit binds, and the 17 August 2026 change `[M]` `[I]`

With two limits, three cases exist `[I]`:

| Case | Which limit binds | What you would see |
|---|---|---|
| Target loose, budget small | Budget (`α_B > 0`, `α_T = 0`) | Spend equals the budget; actual CPA or ROAS is better than the target |
| Target tight, budget large | Target (`α_T > 0`, `α_B = 0`) | Spend below the budget; actual CPA or ROAS equals the target |
| Both bind | Both | Spend equals the budget and the average equals the target |

Google states a change that touches the first case. Since 17 August 2026, campaigns that are limited by budget and use a target-based strategy, which are Target CPA and Target ROAS in most campaign types and Target CPC for Demand Gen, are optimised more consistently toward the target, including when you change the budget (F89, F91). The change covers Search, Shopping, Performance Max, Demand Gen and Travel (F102); App campaigns and video reach and video view campaigns keep the previous behaviour, and Hotel and Display campaigns already had the new behaviour (F100, F101). Google's reason is that budget-constrained campaigns could beat their stated targets, which was confusing and gave unpredictable results when budgets were adjusted (F98). Google adds that the change is a bidding change and not an auction change (F92), does not directly increase spend (F99), leaves campaigns not limited by budget as they were (F93), and does not affect Manual CPC or Target impression share (F90). That last point fits the model: those two have no average-cost target to hold `[I]`. Google also says that Maximize conversions and Maximize conversion value, with no target, spend the full budget, so CPA or ROAS moves with the budget (F94).

**Not stated:** how the system bids differently, and how fast a campaign moves toward the target. Our table above is a way to think about the cases; it is not Google's description of the change `[I]`.

**Example 7, Google's budget-limited example.**

<!-- example:limited-by-budget -->
Inputs: the figures in Google's example for the 17 August 2026 change, a target CPA of $10 and a recent actual CPA of $5, and its custom target of $7.

- The recent actual CPA is $5 ÷ $10 = 50% of the target, so the campaign had been 50% below it.
- Google says the campaign now delivers closer to $10; setting the target to $5 keeps performance near $5, and a target of $7 is 1.40 times the recent actual.
<!-- /example:limited-by-budget -->

Sources: F11, F31, F89 to F94, F98 to F102

### 4.7 Target impression share: a share, not a value

**What it maximises `[I]`.** Not clicks, conversions or value. Google describes it as bids set to show the ad among top ads, as the first top ad, or anywhere on the results (F60), for a stated share of the possible showings: with a target of 65% on the absolute top of the page, it sets CPC bids to help show the ads in that share of the times they could show (F61). Counted only on the Google Search Network, excluding Search Partners (F59). Google's other example: a target of 100% makes the system try to show the ad in every auction of that campaign (F65).

**Formula `[I]`.** If `N` auctions were eligible and the price to win auction `j` is `p_j`, the share a bid `b` reaches is the number of auctions with `p_j ≤ b` divided by `N`. To reach a target `s`, the bid must be at least the `s`-quantile of the prices, and the bid cap `c` limits the share to the number with `p_j ≤ c` over `N`. Google publishes no formula for how it does this; the model is our reasoning `[I]`.

**What limits it `[M]`.** The maximum CPC bid limit: it caps the bids the strategy can set, and if too low it can stop the strategy reaching its goal (F62, F63). The strategy does not use bid adjustments (F64). The page used says nothing about a budget.

**Trade-off `[I]`.** Visibility at a price. The last share points sit on the dearest auctions, so the cost per added point of share climbs fast near 100%.

**Example 8, Target impression share on ten toy auctions.**

<!-- example:impression-share -->
Inputs: ten auctions in which the price needed to win is $0.20, $0.35, $0.50, $0.60, $0.80, $1.00, $1.20, $1.50, $2.00, $3.50 (illustrative input, not a benchmark), and a cap on the bid of $1.00. To show in a share s of the auctions the bid must reach the price of the auction at that rank; the spend assumes each won auction costs its own price, which is our simplification and not a stated Google rule.

| Target share | Auctions to win | Bid needed | Spend | Average price per win | Average price of the wins added since the row above | Reachable under the cap? |
|---|---|---|---|---|---|---|
| 50% | 5 | $0.80 | $2.45 | $0.49 | $0.49 | yes |
| 65% | 7 | $1.20 | $4.65 | $0.66 | $1.10 | no |
| 80% | 8 | $1.50 | $6.15 | $0.77 | $1.50 | no |
| 100% | 10 | $3.50 | $11.65 | $1.17 | $2.75 | no |

- With the cap at $1.00 the highest share reachable is 6 of 10, 60%, so a target above that cannot be met, as Google warns for a bid limit set too low.
- The price of each extra share point rises as the share nears 100%, because the last auctions are the dearest.
<!-- /example:impression-share -->

Sources: F59 to F66

### 4.8 Manual CPC, and Enhanced CPC where it applies

**What it maximises.** Nothing by itself: you choose the bid, and the system does not adjust it per auction `[I]`. Google describes it as setting the highest amount you will pay for a click, paying only for clicks (F67). Raising it generally raises the chance of an ad appearing, because Ad Rank depends partly on it (F70).

**What limits it.** Your bid. The most you can pay for `n` clicks is `n × max. CPC`, and the amount charged is often below the max. CPC because you pay what is minimally needed to clear the Ad Rank thresholds and beat the next advertiser (F21, F69). Google's guidance for the bid is to base it on the value of a sale or a visit to your business (F22). The research model agrees in one case: a bidder that only wants to maximise value minus payment, with no budget limit, bids the value of the click `[E]` (F28) `[I]`.

**Trade-off `[I]`.** Full control and a known ceiling per click, against no per-auction adjustment of the bid.

**Enhanced CPC, only as the hotel page states `[M]`.** On the hotel campaigns page it adjusts manual bids up or down slightly for clicks more or less likely to lead to a booking, tries to keep cost per conversion the same as with manual bidding, and does not allow an explicit target (F12, F16). The final bid is the bid times the Enhanced CPC adjustment times any custom adjustment (F14). It is available to hotel campaigns using Manual CPC or CPC%, needs conversion tracking, and Google advises at least 30 conversions per week for best performance (F13). The migration of Hotel campaigns to Search campaigns for Travel starting Q4 2026 is covered in the names section above (F15).

**Example 9, Manual CPC and hotel Enhanced CPC.**

<!-- example:manual-cpc -->
Inputs: Google's Manual CPC example (23 clicks at a $0.25 max. CPC) and its hotel example ($1 per night, 3 nights, +20% desktop); the conversion rate and value per conversion are illustrative input, not a benchmark.

- The most 23 clicks can cost at a $0.25 max. CPC is 23 × $0.25 = $5.75. The actual cost is usually lower, because you pay only what is needed to clear the Ad Rank thresholds and beat the next advertiser.
- A click worth $1.00 (a 2% chance of a conversion worth $50) breaks even at a max. CPC of $1.00; at a price of $0.60 per click the expected gain is $0.40 per click. This is the theory's utility-maximizer with no budget limit, which bids its value.
- Hotel Enhanced CPC: $1.00 × 3 nights = $3.00, then × (1 + 20%) = $3.60 as the effective max. CPC; the page says the actual cost is less than or equal to it.
<!-- /example:manual-cpc -->

Sources: F4, F12 to F16, F21, F22, F28, F30, F67 to F70

### 4.9 The seven at a glance

| Strategy | Maximises (formula) | Limited by | Trade-off |
|---|---|---|---|
| Maximize clicks | Sum of `x_j` (every `v_j = 1`) with spend ≤ `B`; bid `1 ÷ α_B` for every auction `[E]` `[I]` | Budget; an optional max. CPC limit `[M]` (F52, F53) | Most clicks, no say on their quality; Google says it suits goals without a cost per conversion (F57) |
| Maximize conversions | Sum of `x_j · v_j` (conversion chance) with spend ≤ `B`; bid `v ÷ α_B` `[E]` `[I]` | Budget, by design (F34) | Most conversions, any cost per conversion |
| Maximize conversion value | Sum of `x_j · v_j` (chance × value) with spend ≤ `B`; bid `v ÷ α_B` `[E]` `[I]` | Budget, by design (F34, F38) | Most value, any return |
| Target CPA | Conversions with spend ≤ `T` × conversions; bid `v · (1 + α_T · T) ÷ (α_T + α_B)` `[E]` `[I]` | The target, and the budget (F49, F5) | Average cost held; volume above it is not bought; the margin costs more than `T` |
| Target ROAS | Value with spend ≤ value ÷ `R`; same bid with `T = 1 ÷ R` `[E]` `[I]` | The target, and the budget (F45) | Average return held; value below it is not bought |
| Target impression share | Share of auctions won ≥ `s`; bid at the `s`-quantile of prices, up to the cap `[I]` | The max. CPC limit (F62, F63), Search Network only (F59) | Visibility, with rising cost per added share point |
| Manual CPC | You choose `b`; spend ≤ clicks × `b` `[M]` (F67, F21) | Your bids | Control and a ceiling per click, against no auction-time adjustment |

Sources: F5, F21, F34, F38, F45, F49, F52, F53, F57, F59, F62, F63, F67

### 4.10 Bid, budget and target simulators

**What Google states `[M]`.** The regular bid simulators estimate how a different max. CPC bid would change cost, clicks, impressions, conversions and conversion value, using the previous 7 days (F20, F78). They analyse auction data including Quality Score, keyword traffic and competition (F79), and take active bid adjustments into account (F19). There are Manual CPC simulators and Smart Bidding simulators, which forecast results if different CPA or ROAS targets or budgets had been set (F20, F87). Google tells you to use the Target CPA and Target ROAS simulators to help set targets (F88). A Campaign Bid Simulator is described in module 01 section 2.7.

**Where they do not work `[M]`.** A campaign with Limited by budget status gets budget ideas instead of the Campaign Bid Simulator (F82); shared budgets, running experiments and ones that ended in the last 8 days block it (F83, F84); a campaign that reached or nearly reached its average daily budget in the last 7 days may get no estimate (F85); few conversions may mean no conversion estimate (F86). Search, Performance Max and App simulators count conversions recorded so far plus those expected to arrive; all other types count only conversions recorded in the period (F80, F81).

**What a row means `[I]`.** A simulator row is a replay: for each auction in the window, what would have happened at the other bid or target. The toy below does that for the eight auctions: it replays the same week at six bid multipliers, and at four target CPAs. Read the added columns, not the average: the average cost per conversion moves slowly while the cost of each added conversion climbs, so a row's average hides what the last step cost. This is the same point module 01 section 2.7 makes with clicks. Google does not publish how its estimates are built beyond the inputs listed above.

**Example 10, a bid simulator on the toy week.**

<!-- example:bid-simulator -->
Inputs: the eight auctions, replayed at six bid multipliers k (dollars per unit of conversion chance; illustrative input, not a benchmark). This is a toy of what a bid simulator reports: what the same period would have produced at a different bid.

| k | Clicks | Spend | Conversions | Average cost per conversion | Added spend | Added conversions | Cost per added conversion |
|---|---|---|---|---|---|---|---|
| 10 | 1 | $1.00 | 0.10 | $10.00 | $1.00 | 0.10 | $10.00 |
| 20 | 3 | $3.20 | 0.23 | $13.91 | $2.20 | 0.13 | $16.92 |
| 40 | 5 | $5.90 | 0.30 | $19.67 | $2.70 | 0.07 | $38.57 |
| 60 | 6 | $6.90 | 0.32 | $21.56 | $1.00 | 0.02 | $50.00 |
| 80 | 7 | $8.40 | 0.34 | $24.71 | $1.50 | 0.02 | $75.00 |
| 100 | 8 | $9.40 | 0.35 | $26.86 | $1.00 | 0.01 | $100.00 |

- The average cost per conversion moves slowly while the cost of each added conversion climbs fast; a row's average hides what the last step cost.
<!-- /example:bid-simulator -->

**Example 11, a target simulator on the toy week.**

<!-- example:target-simulator -->
Inputs: the same eight auctions replayed under four target CPAs (illustrative input, not a benchmark). This is a toy of what a target simulator reports.

| Target CPA | Clicks | Auctions won | Spend | Conversions | Average cost per conversion | Cost per conversion of the last auction won |
|---|---|---|---|---|---|---|
| $15 | 3 | A, B, C | $3.20 | 0.23 | $13.91 | $20.00 |
| $20 | 5 | A, B, C, D, E | $5.90 | 0.30 | $19.67 | $40.00 |
| $25 | 7 | A, B, C, D, E, F, G | $8.40 | 0.34 | $24.71 | $75.00 |
| $30 | 8 | A, B, C, D, E, F, G, H | $9.40 | 0.35 | $26.86 | $100.00 |

- A looser target buys more conversions, and the average stays below the target while the last auctions won cost far more than it.
<!-- /example:target-simulator -->

Sources: F19, F20, F78 to F88

## 5. What Google states, what is research, what is not stated

**Google states `[M]`:**
- What each strategy aims for and what it needs (F4, F17, F18, F43, F50, F60, F67), including the June 2026 names (F1 to F3) and the end of Enhanced CPC for Search and Display (F72, F73).
- That Maximize conversions and Maximize conversion value spend the full budget by design (F34), that targets are averages (F4), and that bid adjustments are not used by these strategies except -100% on device (F36, F37, F64).
- What the simulators estimate and where they do not work (F19, F20, F78 to F86).
- The 17 August 2026 change and its scope (F89 to F94, F98, F99).

**Google's research `[E]`** (what the papers show, not what Google Ads does):
- The auto-bidding problem as maximising value subject to budget and return-on-spend limits, with budget optimisation for clicks and tCPA and tROAS as special cases (F23, F26, F27).
- The bid formula, proportional to value, and its optimality in truthful auctions (F24, F28, F29), and an equilibrium bound of one half (F25).

**Our reasoning `[I]`:** the choice of one multiplier k, the three limit cases, the impression-share quantile model, the toy auctions and simulator replays, and every number in a worked example.

**Not stated, so unknown:**
- the formulas Google Ads actually uses for any of the seven, and whether its auctions satisfy the truthfulness the paper assumes;
- how Google builds a simulator's estimate beyond the inputs listed (F78, F79);
- how the 17 August 2026 change alters the bids, and by how much a given campaign moves;
- how Target impression share chooses its bids, and whether it has any budget behaviour beyond the page used;
- when a given hotel campaign migrates to a Search campaign for Travel (F15).

## 6. What this means in practice

Only where the sources support it:
- If you have a cost per conversion or a return you must hold, Google points to Target CPA or Target ROAS (F32, F41); if you want volume and accept the cost, Maximize conversions or conversion value (F33, F38) `[M]`.
- A target is an average. Expect the conversions at the margin to cost more than the target; the model gives the reason (Example 5) `[I]`, and Google says individual conversions cost more or less (F4).
- With a target you can be limited by either the target or the budget. A budget that is never spent points to the target; a Limited by budget status with a CPA below the target points to the budget `[I]`. Since 17 August 2026 Google says the second case is treated more consistently toward the target (F91).
- Read a simulator's added columns, not its averages, and do not read it for a campaign that hits the cases in section 4.10 `[I]`.
- Maximize clicks is a visits strategy: Google says it is not a good choice if the goal includes a specific Ad Rank or cost per conversion (F57), and does not optimise impression share (F51).

## 7. Related modules

- [04 Bidding and budget](../04-bidding-budget.md), sections 2.2 to 2.10: what each strategy needs, and the changelog rows for the corrections made with this page.
- [01 System model](../01-system-model.md), section 2.7: the simulators.
- [Ad Rank, price, budget and pacing](ad-rank-pacing.md): the auction side, including how the price is set and how the budget is paced.
- [Learning status and conversion volume](learning-data-volume.md): how many conversions a target needs before it can be judged.
- [Limits and rules reference](../reference/limits.md): the numbers Google sets.
- Meta's counterpart: [the maths of each Meta bid strategy](../../meta/maths/bid-strategy-maths.md).

## 8. Sources

Google Ads Help pages read on 2026-12-17: About Maximize conversions bidding (answer 7381968), About Maximize conversion value bidding (7684216), About Target CPA bidding (6268632), About Target ROAS bidding (6268637), About Maximize clicks bidding (6268626), About Target impression share bidding (9121108), About Manual CPC bidding (2464960), About Enhanced CPC bids for hotel campaigns (2464964), About automated bidding (2979071), Changes to how Smart Bidding strategies are organized for Search campaigns (10353027), Changes to target based bid strategies (17061251), the FAQ on changes to Target-based bid strategies (17125145), Estimate your results with bid, budget, and target simulators (2470105), How to make target adjustments with Search Smart Bidding (10433846), About Target CPC bidding for Demand Gen (16262529), and Determine a bid strategy based on your goals (2472725). Facts are in `google/research/facts.jsonl`; the F numbers resolve through `google/research/source-maps/maths-bid-strategies.json`. The new facts have ids starting `g05-20261217`.

Research read in full for this page, tagged `[E]` because the authors are at Google and the system is Google Ads auto-bidding:
- Aggarwal, Badanidiyuru and Mehta, "Autobidding with Constraints", Web and Internet Economics (WINE 2019), Springer LNCS 11920, pages 17 to 30, DOI 10.1007/978-3-030-35389-6_2 (F23 to F25). The text was read from a course-seminar copy of the paper; the figures cited were checked against its theorem statements.
- Aggarwal et al., "Auto-bidding and Auctions in Online Advertising: A Survey", arXiv 2408.07685, 14 August 2024 (F26 to F29). A preprint by Google authors, so `[E]` and not `[T]`.

A note on the survey: in its section 2.1 it writes the return-on-spend constraint with the value on the larger side, and in section 3.1 it uses the same symbol τ for a target cost per unit of value. This page uses its own symbol `T`, defined in section 3, and the WINE 2019 paper's form of the Target CPA constraint, so the two usages cannot be confused.

Sources: F1 to F102
