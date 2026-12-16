# Maths of each bid strategy: what each one maximises, what limits it, and what it trades away

Verified on: 2026-12-15 (Meta pages and the papers cited were read on that date) · Card M-05 · Tags: `[M]` Meta's pages, `[E]` Meta engineering and research, `[T]` cited textbook or peer-reviewed theory, `[P]` named third party (here an arXiv preprint and lecture notes), `[I]` our own inference or arithmetic (full list in the [evidence tags](../README.md#evidence-tags)).

This page writes down as formulas what each of Meta's five bid strategies (highest volume, cost per result goal, bid cap, highest value and ROAS goal) maximises, what limits it, which bid each implies and what it trades away, using only what Meta's pages, Meta's research and standard theory support, and says where Meta's pages differ.

It is for a reader who already knows the five bid strategies by name (see [04-bidding-budget](../04-bidding-budget.md), section 2.2) and wants the mathematics under them: for each strategy, the thing it tries to **maximise**, the **limit** it works within, and what you **give up** to get it.

Two neighbouring topics are written on other pages of this folder and are only named here, never re-derived: how the auction turns bid, estimated action rate and ad quality into one score and how a budget is spread over time ([Auction value, pacing and budget allocation](auction-pacing.md), roadmap card M-03), and why an ad set needs a minimum amount of data to learn (the page on the statistics of the learning phase, roadmap card M-04).

**A model, not Meta's code.** Meta publishes no formula for what any bid strategy optimises. This page therefore keeps three kinds of statement apart, and every step says which kind it is:

- `[M]` and `[E]`: what Meta's own pages and papers say. Section 6.1 lists them.
- `[T]`: standard constrained-optimisation and auction theory, from a cited textbook or peer-reviewed paper (section 9), read and checked against. True as maths; it says nothing about how Meta applies it.
- `[P]`: a named third party that is not peer-reviewed: a survey by Google authors posted on arXiv (a preprint) and a Stanford lecture note. Used where no peer-reviewed source read here covers the point, or to show the same formula in a second notation.
- `[I]`: our own inference, which joins the two. Where an inference is arithmetic, the script `examples/bid-strategy-maths.py` computes it.

## 1. The question this page answers

You pick one of five options in Ads Manager: highest volume, highest value, cost per result goal, ROAS goal, or bid cap. The page answers four questions about them.

1. For each, **what is being maximised and what is the limit**, written as a formula?
2. Why is a cost per result goal a limit on an **average** while a bid cap is a limit on **each bid**, and why does Meta say to use the first to control cost?
3. Why do the goal-based strategies sometimes **leave budget unspent**, and why does highest volume's cost per result **rise as the budget rises**?
4. Why can maximising value **raise** the cost per purchase and still raise the return?

## 2. The plain-language picture

Think of every chance to show your ad as an item with a price tag. Some chances are cheap and likely to end in a result; some are dear and unlikely to. Meta's own Help Centre example is a market of 15 such chances, priced from USD 1 to USD 8, with a budget of USD 30 `[M]` F6 (Example 1).

- **Highest volume.** Spend the budget and get as many results as possible. The sensible rule is to buy the cheapest chances first and stop when the money is gone `[I]`. Meta describes the strategy in just these terms: it goes after the lowest-cost events first and moves to dearer ones as the cheap ones run out `[M]` F5.
- **Cost per result goal.** Add a second rule: the *average* price of everything bought must stay near a number you give. Buy the cheapest first, and stop when the next purchase would push the average over, even if money is left `[I]`.
- **Bid cap.** Add a different rule: never bid more than a set amount per expected result in any single auction. This is a limit on each bid, not on the average cost `[M]` F23 F20. Because the bid is built from an estimate, what you finally pay per result can still differ from the cap (section 4.4) `[I]`.
- **Highest value and ROAS goal.** The same two ideas, but each chance carries a value, so the order of buying is by value per dollar instead of results per dollar `[I]`.

Three ideas carry the whole page:

1. **The marginal price is at or above the average.** The last result you buy costs at least as much as the average of all you bought, because you bought the cheap ones first. Raising the budget buys results at the marginal price, so the average climbs once dearer results are reached `[I]`.
2. **A limit on the average and a limit on each bid are different limits.** An average can be met by mixing cheap and dear results. A limit on each bid cannot mix `[I]`.
3. **When the limit on the average bites before the budget runs out, money is left unspent `[I]`.** Meta says goal-based strategies may spend less than the full budget `[M]` F18 F33.

## 3. Notation

All amounts are in one currency. "Result" means the optimisation event you chose, such as a purchase.

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| `t` | One auction opportunity: one chance to show the ad to one person | none | `[I]` |
| `p_t` | Estimated action rate: the system's predicted chance that this person takes the result | probability per impression | `[M]` F23 |
| `v_t` | Value of one result if it happens (for a purchase, its value) | currency per result | `[M]` F34 |
| `c_t` | Price paid if the ad wins opportunity `t` | currency per impression | `[M]` F12 (what it is is only partly stated) |
| `a` | Bid per estimated action: the number a bid strategy turns your amount into | currency per result | `[M]` F23 |
| `b_t = a · p_t` | Bid per impression | currency per impression | `[M]` F23 |
| `x_t` | 1 if the ad is shown in opportunity `t`, 0 if not (a fraction from 0 to 1 in the relaxed problem of Step 3) | none | `[T]` F61 |
| `u_t = c_t / p_t` | Price per expected result of opportunity `t` ("unit price") | currency per result | `[I]` |
| `N = Σ x_t p_t` | Expected results | results | `[I]` |
| `S = Σ x_t c_t` | Spend | currency | `[I]` |
| `V = Σ x_t p_t v_t` | Expected value | currency | `[I]` |
| `B` | Budget | currency | `[M]` F4 |
| `G` | Cost per result goal | currency per result | `[M]` F16 |
| `R` | ROAS goal: value per unit of spend | ratio | `[M]` F26 |
| `C` | Bid cap: a ceiling on `a` | currency per result | `[M]` F23 |
| `λ`, `μ` | Multipliers ("shadow prices") of the budget limit (`λ`) and of the goal limit (`μ`) | `λ`: results per currency (volume) or value per currency (value). `μ`: results per currency (cost goal); none (ROAS goal) | `[T]` F48, F50 |
| `r` | Calibration ratio over the opportunities won: estimated results divided by results that really happen | none | `[E]` F52 |

Sums run over every opportunity. The estimated action rate and the expected value are predictions, never certainties `[M]` F24.

## 4. The derivation, step by step

### 4.1 What every strategy shares

**Step 1: the choice.** In each auction the system decides whether to enter and win, `x_t = 1`, or not. What it collects is expected results `N`, spend `S` and expected value `V` `[I]`.

**Step 2: what the bid means.** Meta states that the bid per impression is the bid per estimated action multiplied by the estimated action rate, `b_t = a · p_t` `[M]` F23. The developer documentation adds that the system computes an *effective bid* from the strategy, the amount you enter and the probability of the result, so that ads win only when a result is likely within limits such as cost per result `[M]` F11. A 2026 Meta post says an ad competes for every impression where Meta predicts the cost per outcome will be lower than the advertiser's willingness to pay `[M]` F10. In our symbols, that is: the ad wins opportunity `t` when `c_t / p_t ≤ a`, that is when `u_t ≤ a` `[I]`. A bid strategy is therefore a rule for choosing `a`.

**Step 3: how theory chooses `a`.** Suppose, for the moment, that all prices were known in advance. Choosing which opportunities to win is then a selection problem: maximise an objective subject to limits. Allow a fraction of an opportunity to be won (with whole items the result is off by at most a few impressions `[T]` F62, which matters little when each opportunity is small next to the budget `[I]`; Example 5 shows what that looks like). The problem is then a linear program, and its dual variables give a bidding formula: bid in proportion to the value of the opportunity, with a constant that depends on the multipliers `[T]` F62. If the auction is *truthful* (the winner's price does not depend on its own bid, as in a second-price auction), bidding by that formula falls short of the best possible selection, and breaks each limit, by no more than a few impressions (twice as many as there are limits), and the paper shows this holds only for truthful auctions `[T]` F62. If the auction is not truthful, as with a first-price auction, the best bid is a more complex function of value and the simple proportional rule is no longer optimal `[P]` F45. Every bid formula in sections 4.2 to 4.7 therefore means *the bid that reaches the best selection if the price paid does not depend on your own bid* `[I]`.

**Step 4: what a multiplier is.** Each limit gets a multiplier, a number of zero or more that is the *price of bending that limit*. It has two properties, both standard:

- It measures the limit's worth: if the limit is loosened a little, the best achievable objective rises by about the multiplier times the loosening, where the best value changes smoothly `[T]` F50. This is why a multiplier is called a shadow price `[T]` F48.
- A limit that is not tight at the best choice has a multiplier of zero `[T]` F49 (complementary slackness). So at the best choice, only the limits that bite carry a price. This is what decides *which* limit, the budget or the goal, controls the behaviour.

**Step 5: the multipliers must be learned.** The formula needs the best multipliers, which depend on prices not yet seen. In practice they are estimated from past data and nudged by a feedback loop that keeps the spend per auction close to the budget divided by the number of auctions `[P]` F44. Since a higher multiplier lowers the bid, the nudge that does this is to raise the multiplier when spend runs ahead of plan and lower it when it runs behind `[I]` (the survey's printed update has the opposite sign to its own description, so this page relies on the description, not on the printed sign); the same family of online methods is used for budget-limited bidding generally `[T]` F47. Meta's pages say that the system raises or lowers the bid auction by auction, adjusted to the budget and time left `[M]` F60 F37, and that it aims to keep a **weekly** average near the goal `[M]` F16. Meta's own research uses dual multipliers for a related problem: a 2021 Meta post on allocating a campaign across platforms describes a primal-dual method whose optimum gives a bid multiplier for each platform `[E]` F39. That is consistent with such a loop, but no Help Centre or developer page says that bid strategies are built this way `[I]`.

**Step 6: the bid is built from estimates.** `p_t` is a prediction. If the predictions run high or low on average, what you see in reports will differ from what the system aimed at. The ratio of expected results to results that actually happen is called calibration; a Facebook paper calls well-calibrated prediction essential to bidding and auctions `[E]` F52. Meta states that the actions estimated in the auction may not match reporting exactly `[M]` F24.

**What the model does not claim.** It shows what a strategy *should* achieve if it maximises its stated aim within its stated limit. It does not claim Meta's bids equal these formulas: Meta states no pricing rule on a current page and gives no formula for any strategy (section 6.4).

Sources: F10–F12, F16, F23, F24, F37, F39, F44, F45, F47–F52, F60, F62.

### 4.2 Highest volume

**What is maximised, and the limit `[I]`.**

```
maximise   N = Σ x_t p_t          (expected results)
subject to S = Σ x_t c_t ≤ B      (the budget)
```

**Derivation `[T]` applied to `[I]`.** Give the budget limit the multiplier `λ ≥ 0`. For each opportunity compare what winning adds, `p_t`, with what it costs in budget terms, `λ · c_t`. Win when `p_t − λ c_t ≥ 0`, which rearranges to

```
c_t / p_t ≤ 1 / λ        that is        u_t ≤ a   with   a = 1 / λ
```

**Reading it.** The bid per estimated action is one number, `a = 1/λ`, the *price of the marginal result*: the unit price of the last result the budget can afford. It is the bid that reaches this selection if the price paid does not depend on your own bid (Step 3) `[T]` F62. Every opportunity with a unit price at or below `a` is won, so the system buys **cheapest first** `[I]`. If the budget is large enough to buy everything, `λ = 0` and every opportunity is won; otherwise the budget limit bites and `λ > 0` `[T]` F49.

**What Meta says.** Highest volume aims for the most results from the budget and does not optimise cost per result `[M]` F4. It goes after the lowest-cost events and, as they are used up, spends on dearer ones `[M]` F5. The developer table says costs can rise as the least expensive opportunities are exhausted or the budget rises, and that there is no cost control `[M]` F13. The developer page calls the same strategy "lowest cost": Meta bids automatically for lowest cost `[M]` F15. The developer page for Advantage+ shopping campaigns adds that the system increases the effective bid as needed `[M]` F58. "Most results for a fixed budget" and "lowest spend for a fixed number of results" are the same buying order seen from two sides `[I]`; Example 1 checks it.

**Sensitivity `[T]` F50.** `λ` is the extra expected results one more unit of budget buys at the margin. Since `λ = 1/a`, an extra unit of budget buys `1/a` results, no more than the average results per unit, because the marginal price `a` is at or above the average price. Doubling the budget at most doubles the results, and gives strictly fewer once dearer results are bought `[I]`.

**What is traded.** Nothing is given up in volume or spend; cost control is given up. The strategy accepts any price up to the marginal price, so the cost per result is whatever the market charges `[M]` F4 `[I]`.

Sources: F4, F5, F13, F15, F48–F50, F58, F62.

### 4.3 Cost per result goal

**What is maximised, and the limits `[I]`.**

```
maximise   N = Σ x_t p_t
subject to S ≤ B               (the budget)
           S ≤ G · N           (the average cost per result is at most G)
```

The second line is a limit on the *average*: total spend divided by total expected results is at most `G`.

**Derivation.** Give the budget multiplier `λ` and the goal multiplier `μ`. Winning opportunity `t` adds `p_t` to the objective, costs `λ c_t` in budget terms and uses up `μ (c_t − G p_t)` of the goal limit. Win when `p_t − λ c_t − μ (c_t − G p_t) ≥ 0`, which rearranges to `[T]` `[I]`

```
u_t ≤ a    with    a = (1 + μ·G) / (λ + μ)
```

This is the bidding formula of Aggarwal, Badanidiyuru and Mehta applied to a budget limit and a target cost per acquisition, with the expected result as the "value" (every result worth 1) `[T]` F61 F62 `[I]`. The survey writes the same formula with `τ = G` `[P]` F43.

**The three cases (complementary slackness, `[T]` F49).**

1. **The goal does not bite** (`μ = 0`). Then `a = 1/λ`, exactly highest volume. The goal does nothing, because `G` is at or above the average cost that highest volume reaches on the same budget `[I]`.
2. **The goal bites and the budget does not** (`λ = 0`), which happens when `G` is below the average cost that highest volume reaches on the same budget. Then `a = G + 1/μ`, which is **above** `G`. The system is willing to pay more than `G` for the last results it buys, because the cheaper ones bought before them pull the average down to `G`. Spend ends **below** the budget `[I]`.
3. **Both bite.** This happens only by coincidence of the numbers.

**What Meta says.** You set a target average cost per result; the system raises or lowers bids per auction to maximise conversions while aiming to keep the weekly average near the goal over the campaign's life `[M]` F16. The actual weekly average may vary from the goal `[M]` F17. It may spend less than the full budget when the market is competitive `[M]` F18, and the developer table says it "may not spend full budget" once the cap is hit `[M]` F13. Meta's starting advice is a goal 10 to 20% above the recent average cost, which Meta says gives the system enough room to optimise `[M]` F19 F53.

**What is traded.** A tighter `G` gives up the **dearest** results first. The multiplier `μ` prices this: allowing one more unit of spend beyond the goal's limit buys about `μ` more results, where the best value changes smoothly `[T]` F50. Raising `G` by 1 adds `N` to the allowed spend `G·N`, so it buys about `μ·N` more results `[I]`. In case 2, `μ = 1/(a − G)`.

How fast volume falls follows from the buying order `[I]`. Each extra result costs the marginal price `a`, so `dS = a·dN`. With the goal binding, `S = G·N`, so `dS = N·dG + G·dN`. Together, `dN = N·dG / (a − G)`: tightening the goal by 1% removes `G/(a − G)`% of the results. That is less than 1%, so the average improves faster than volume falls, only when `a` is more than twice `G`; with a lower marginal price, volume falls faster than the average improves. Each result removed saves the marginal price `a`, which is at or above the average `[I]` (Example 2, where `a` is more than twice `G`).

**Whether the goal is an average or a cap.** Meta's pages use both kinds of wording. The model above uses the average form and treats `G` as a limit (`≤`). Section 6.2 sets the pages side by side.

Sources: F13, F16–F19, F43, F49, F50, F53, F61, F62.

### 4.4 Bid cap

**What is limited `[M]`.** A bid cap is a ceiling on `a`, the bid per estimated action, not on the bid per impression `[M]` F23, and not on the average cost per result `[M]` F13 F20 F21. The system may bid lower than the cap when bidding at it would spend the budget too quickly `[M]` F23. Meta's Help Centre describes it as the maximum bid in every single auction, in place of dynamic bidding on a cost or ROAS goal `[M]` F3.

**Derivation `[I]`.** Take the base strategy's choice `a*` (for highest volume, `a* = 1/λ`). With a cap the bid is

```
a = min(a*, C)
```

- If `C ≥ a*` the cap does not bite: the strategy behaves as highest volume.
- If `C < a*` the system skips every opportunity with `u_t > C`. Spend falls below the budget. Meta says delivery may stall if the bid is too low (status "Bid limited") `[M]` F38 and that the strategy may not spend the full budget `[M]` F13.

**What the cap bounds.** In both a first-price and a second-price auction, a winner never pays more than its own bid `[P]` F51 (by the definitions of the two rules; Meta states no current pricing rule, section 6.4). So for every opportunity won, `c_t ≤ a · p_t ≤ C · p_t`. Adding up over the opportunities won gives `S ≤ C · N`, where `N` is the *estimated* number of results `[I]`.

**The calibration step.** Let `N_true` be the results that really happen from the opportunities won (what reports show is itself a measurement, see [10-measurement](../10-measurement.md)), and `r = N / N_true` the calibration ratio over those opportunities. Calibration as the ratio of estimated to observed rates is Meta's own measure `[E]` F52, taken there over all predictions. Then

```
cost per result that really happens = S / N_true ≤ C · N / N_true = C · r
```

So a cap bounds the cost per result only as far as the estimates are right. If the system overestimates results (`r > 1`), costs seen in reports can exceed `C` `[I]`. Winning selects the opportunities whose estimates run high, so `r` over the opportunities won tends to be above the calibration over all predictions `[I]`. This matches Meta's wording: the bid is not the cost you will see in reporting `[M]` F13, bid cap gives no guarantee of outcomes and estimated actions may not match reporting `[M]` F24, and the cost reported is usually around or below the bid `[M]` F12 (Example 6).

**Cap versus goal.** Any choice made under a cap with average cost `A` is also allowed under a cost per result goal `G = A`, and the goal's best choice is at least as good in results `[I]`. So on the same budget and the same estimates, at the same average cost, a goal buys at least as many results as a cap (Example 3). The cap's advantage is protection against any single bid above the ceiling, as the system's own estimates judge it `[I]`. Meta says to use a cost per result goal rather than a bid cap if the aim is to control cost `[M]` F55 F56, and describes the bid cap as for advertisers who understand predicted conversion rates well enough to calculate a bid that does not constrain delivery `[M]` F3.

**What is traded.** A cap gives up the ability to average cheap and dear results, and so usually gives up volume, in return for a hard ceiling on the bid. It also depends on calibrated estimates `[I]`.

Sources: F3, F12, F13, F20, F21, F23, F24, F38, F51, F52, F55, F56.

### 4.5 Highest value, and value optimisation

**What is maximised, and the limit `[I]`.**

```
maximise   V = Σ x_t p_t v_t       (expected total value)
subject to S ≤ B
```

**Derivation.** The same steps as 4.2 with value in place of count. Win when `p_t v_t − λ c_t ≥ 0`, that is when `c_t ≤ k · p_t v_t` with `k = 1/λ`. The bid per impression is proportional to the expected value of the impression, `b_t = k · p_t · v_t` `[T]` F62. Counting every result as worth 1 (`v_t = 1`) gives back highest volume, so volume optimisation is value optimisation with all results valued alike `[I]`.

**What Meta says.** Maximise value of conversions aims for the highest total conversion value from the budget, instead of the most conversions at the lowest cost, by prioritising people more likely to convert with higher value `[M]` F34. Highest value spends the budget while bidding for the highest possible purchase values `[M]` F32. Meta's own example: with a budget of USD 200, optimising for the number of purchases gives four purchases worth USD 250 and optimising for value gives three purchases worth USD 500 `[M]` F35. Meta also warns that value optimisation can show a higher cost per result and fewer total conversions `[M]` F36.

**What is traded.** For a fixed budget, **number of results for value of results** `[I]`. Highest value has no return floor: it behaves as though it had one equal to the return of the last chance it can afford (Example 5), but nothing guarantees that return `[I]`. The objective is only as good as the values sent: if the values reaching the system are wrong or missing, the thing being maximised is wrong `[I]`.

Sources: F32, F34–F36, F62.

### 4.6 ROAS goal

**What is maximised, and the limits `[I]`.**

```
maximise   V = Σ x_t p_t v_t
subject to S ≤ B                    (the budget)
           V ≥ R · S                (the average return on spend is at least R)
```

**Derivation.** Multipliers `λ` for the budget and `μ` for the return limit. Win when `p_t v_t − λ c_t + μ (p_t v_t − R c_t) ≥ 0`, which rearranges to

```
c_t ≤ k · p_t · v_t    with    k = (1 + μ) / (λ + μ·R)
```

This is equivalent to the same paper's formula for a budget limit and a return limit `[T]` F62, after rescaling the multiplier: the survey writes the limit as spend at most `τ` times value, with `τ = 1/R`, and its multiplier is `μ·R` `[P]` F43. `k` is the amount the system will pay per unit of expected value. The "break-even" level for the goal alone is `1/R`.

**The cases `[T]` F49.**

1. `μ = 0`: `k = 1/λ`. The goal does nothing; the strategy is highest value. This is the case when `R` is at or below the average return that highest value reaches on the same budget `[I]`.
2. Return limit bites, budget does not (`λ = 0`), which happens when `R` is above the average return that highest value reaches on the same budget: `k = (1/R)(1 + 1/μ)`, which is **above** `1/R`. The system pays more per unit of value than the goal alone would allow for some opportunities, because the better ones bought earlier lift the average. The average return ends at exactly `R`, and spend ends below the budget `[I]`.

**In the model, a cost goal and a ROAS goal are one rule.** A cost per result goal `G` is a ROAS goal `R = 1/G` in which every result is worth 1 `[P]` F41 (the survey lists target CPA as an equivalent form of the return-on-spend limit, and the peer-reviewed paper treats a target cost per acquisition as one such limit `[T]` F61); Example 2 checks it on numbers `[I]`. Meta presents them as two strategies and does not say they are one rule.

**What Meta says.** The ROAS goal aims to keep the weekly average ROAS near the goal over the campaign `[M]` F26. It is less likely than highest value to spend the full budget, because Meta may not be able to hold the goal `[M]` F33. The developer table warns that a benchmark set too high may under-deliver `[M]` F31, and the developer field is a floor on total value divided by total spend `[M]` F30. Meta's starting advice is a goal 10 to 20% below the account's recent average ROAS `[M]` F29 F53.

**What is traded.** Total value and spend for a higher average return. The dollars not spent would have earned the *marginal* return, which is below the average, so the strategy gives up its worst-returning spend first `[I]` (Example 5).

Sources: F26, F29–F31, F33, F41, F43, F49, F53, F61, F62.

### 4.7 The five strategies as one family

The page's model (`[T]` applied as `[I]`); Meta states none of these formulas. Each bid is the bid that reaches the best selection if the price paid does not depend on your own bid (Step 3).

| Strategy | Maximises | Limits | Bid per result (or per unit of value) | Which limit usually bites | What it trades away `[I]` |
|---|---|---|---|---|---|
| Highest volume | Expected results `N` | `S ≤ B` | `a = 1/λ` | Budget | Cost control |
| Highest value | Expected value `V` | `S ≤ B` | `k = 1/λ` | Budget | Number of results; return control |
| Cost per result goal | Expected results `N` | `S ≤ B`; `S ≤ G·N` | `a = (1 + μG)/(λ + μ)` | The goal, when set below the average cost that highest volume gets on the same budget | Spend and volume, for an average cost |
| ROAS goal | Expected value `V` | `S ≤ B`; `V ≥ R·S` | `k = (1 + μ)/(λ + μR)` | The goal, when set above the average return that highest value gets on the same budget | Spend and value, for an average return |
| Bid cap | The base strategy's aim | The base strategy's limits; `a ≤ C` | `a = min(a*, C)` | The cap, when set below the base strategy's marginal price | Averaging, so volume; and it relies on calibrated estimates |

All five rows have the same shape: win an opportunity when its price is below a threshold that is proportional to its expected result or value. They differ in which limits are present and so in what the threshold depends on `[T]` F62 `[I]`.

Sources: F61, F62.

## 5. Worked examples

Inputs come from Meta's pages where Meta gives them; the rest are plain round numbers chosen only to show the arithmetic, **illustrative inputs, not benchmarks**. Every number below is computed by `examples/bid-strategy-maths.py`; the script finds the best choice by trying every combination, and `--check` reads this page and fails if a number differs.

### Example 1: Meta's own example, and the marginal price

**Inputs (from Meta, `[M]` F6).** 15 chances to show an ad. Ad set A has four that each cost USD 5. Ad set B has six that each cost USD 2. Ad set C has five: three at USD 1, one at USD 7 and one at USD 8. Each chance is one result. The budget is USD 30.

**Step 1.** Sort by price and buy the cheapest first until the money is gone: the three USD 1 results of C (USD 3), the six USD 2 results of B (USD 12, total USD 15), then USD 5 results of A with the remaining USD 15. The script confirms by trying every combination that nothing buys more results for USD 30 `[I]`.

| Scenario (Meta's page) | Results | Spend | Average cost per result | Split |
|---|---|---|---|---|
| All three ad sets, highest volume | 12 | USD 30 | USD 2.50 | A: 3 at USD 5 (USD 15); B: 6 at USD 2 (USD 12); C: 3 at USD 1 (USD 3) |
| Ad set A turned off | 11 | USD 30 | USD 2.73 | C: 5, averaging USD 3.60 (USD 18) |
| Budget split evenly, USD 10 each | 11 | USD 30 | USD 2.73 | A: 2; B: 5; C: 4, averaging USD 2.50 |

<!-- check: hv_events=12 hv_spend=30 hv_avg=2.50 hv_A_events=3 hv_A_spend=15 hv_B_events=6 hv_B_spend=12 hv_C_events=3 hv_C_spend=3 noA_events=11 noA_spend=30 noA_avg=2.73 noA_C_events=5 noA_C_spend=18 noA_C_avg=3.60 even_events=11 even_spend=30 even_avg=2.73 even_A_events=2 even_B_events=5 even_C_events=4 even_C_avg=2.50 -->

The three rows match the figures on Meta's page `[M]` F7 F8 F9; the cheapest-first rule reproduces all three `[I]`.

**Step 2: the marginal price.** The dearest result bought in the first row costs USD 5, and a fourth USD 5 result of ad set A is left unbought only because the money ran out. So the marginal price `a`, the price of the last result, is exactly USD 5. The average is USD 2.50, so the marginal price is 2 times the average. The least money that buys 12 results is also USD 30, the same set `[I]`.

<!-- check: hv_marginal=5 hv_next=5 hv_marginal_over_avg=2 hv_min_spend_for_same=30 -->

**Step 3: why switching off A raised the average.** A's USD 5 results are cheaper than C's USD 7 and USD 8 results. Without A, the budget must buy those dearer ones, so 11 results for the same USD 30 `[I]`. Meta's page makes a related point: it says not to judge how Advantage+ campaign budget distributes budget by the average cost per optimisation event of each ad set `[M]` F54.

### Example 2: a cost per result goal on Meta's chances

The same 15 chances and the USD 30 budget. The goals below are **illustrative inputs, not benchmarks**.

| Goal `G` | Results | Spend | Average | Dearest result bought | Budget unspent |
|---|---|---|---|---|---|
| USD 3.00 | 12 | USD 30 | USD 2.50 | USD 5 | USD 0 |
| USD 2.50 | 12 | USD 30 | USD 2.50 | USD 5 | USD 0 |
| USD 2.00 | 10 | USD 20 | USD 2.00 | USD 5 | USD 10 |
| USD 1.50 | 6 | USD 9 | USD 1.50 | USD 2 | USD 21 |

<!-- check: goal_3.00_events=12 goal_3.00_spend=30 goal_3.00_avg=2.50 goal_3.00_dearest=5 goal_3.00_unspent=0 goal_2.50_events=12 goal_2.50_spend=30 goal_2.50_avg=2.50 goal_2.50_dearest=5 goal_2.50_unspent=0 goal_2.00_events=10 goal_2.00_spend=20 goal_2.00_avg=2 goal_2.00_dearest=5 goal_2.00_unspent=10 goal_1.50_events=6 goal_1.50_spend=9 goal_1.50_avg=1.50 goal_1.50_dearest=2 goal_1.50_unspent=21 -->

**Reading it `[I]`.**

- A goal of USD 3.00 or USD 2.50 changes nothing: the budget runs out first, so this is case 1 of the cost goal derivation above (`μ = 0`).
- At USD 2.00 the goal bites. The system buys 10 results for USD 20, one USD 5 result among them, which is 2.50 times the goal. The *average* is held at the goal and one *individual* result costs more. USD 10 of budget is left unspent. This is case 2 (`λ = 0`): `a = 5.00`, so `μ = 1/(a − G) = 0.33`. Check: one more USD 5 result adds USD 5 of spend but only USD 2 to the allowed spend (the goal times one result), so it needs USD 3 more room; that is one result per USD 3, `μ = 0.33`.
- **The trade, in money.** Moving the goal from USD 2.50 to USD 2.00 loses 2 results and saves USD 10, which is USD 5 for each result lost, twice the average cost of USD 2.50. The goal removes the dearest results first.
- In percent, tightening the goal from USD 2.50 to USD 2.00 cuts the average by 20% and the results by 16.67%. The average improves faster than volume falls here because the marginal price, USD 5, is more than twice the goal (see the cost goal derivation above).

<!-- check: goal_2.00_lost_events=2 goal_2.00_saved=10 goal_2.00_saved_per_lost=5 goal_2.00_bid_over_goal=2.50 goal_2.00_mu=0.33 goal_2.00_avg_drop_pct=20 goal_2.00_vol_drop_pct=16.67 -->

**Goal and ROAS goal are one rule.** Give every result a value of 1 and set a ROAS goal of 0.50, which is 1 divided by the USD 2.00 goal. The script finds the same 10 results and USD 20 of spend `[I]`.

<!-- check: roas_equiv=0.50 roas_same_as_goal_events=10 roas_same_as_goal_spend=20 -->

### Example 3: a bid cap on the same chances

Here the cap `C` is a ceiling on the price of any single result, because each of Meta's chances is one result. The caps are **illustrative inputs, not benchmarks**.

| Cap `C` | Results | Spend | Average cost per result |
|---|---|---|---|
| USD 1.00 | 3 | USD 3 | USD 1.00 |
| USD 2.00 | 9 | USD 15 | USD 1.67 |
| USD 4.00 | 9 | USD 15 | USD 1.67 |
| USD 5.00 | 12 | USD 30 | USD 2.50 |
| USD 10.00 | 12 | USD 30 | USD 2.50 |

<!-- check: cap_1.00_events=3 cap_1.00_spend=3 cap_1.00_avg=1 cap_2.00_events=9 cap_2.00_spend=15 cap_2.00_avg=1.67 cap_4.00_events=9 cap_4.00_spend=15 cap_4.00_avg=1.67 cap_5.00_events=12 cap_5.00_spend=30 cap_5.00_avg=2.50 cap_10.00_events=12 cap_10.00_spend=30 cap_10.00_avg=2.50 -->

**Reading it `[I]`.**

- A cap works as a price filter: caps of USD 2.00 and USD 4.00 give the same result, because nothing is priced between them. Spend is USD 15 and USD 15 of budget goes unspent.
- Among these caps, the best result with an average cost of USD 2.00 or less is 9 results. The goal of USD 2.00 in Example 2 reaches 10, one more, because a goal can include one USD 5 result and pay for it with cheaper ones, which a cap cannot.
- Real prices vary smoothly, so the steps would be finer than here. The point is the direction: on the same budget and the same estimates, at the same average cost, a goal buys at least as many results as a cap.

<!-- check: cap_best_under_2_events=9 goal_beats_cap_by=1 -->

### Example 4: Meta's own value example

**Inputs (from Meta, `[M]` F35).** A budget of USD 200. Optimising for the number of purchases gives four purchases worth USD 250 in all. Optimising for value gives three purchases worth USD 500 in all.

| Optimising for | Purchases | Revenue | ROAS | Cost per purchase | Average order value |
|---|---|---|---|---|---|
| Number of purchases | 4 | USD 250 | 1.25 | USD 50 | USD 62.50 |
| Value | 3 | USD 500 | 2.50 | USD 66.67 | USD 166.67 |

<!-- check: mv_vol_roas=1.25 mv_val_roas=2.50 mv_vol_cpp=50 mv_val_cpp=66.67 mv_vol_aov=62.50 mv_val_aov=166.67 -->

**Reading it `[I]`.** Value optimisation bought 25% fewer purchases, each costing 33.33% more, and returned 2 times the revenue. This is the trade of the value derivation above: results for value. Meta's page says the same in words: a higher cost per result and fewer conversions are possible `[M]` F36.

<!-- check: mv_purchase_drop_pct=25 mv_cpp_rise_pct=33.33 mv_revenue_ratio=2 -->

### Example 5: volume, value and a ROAS goal on six pockets of audience

Six pockets of audience, each bought whole or not at all. The inputs are **illustrative inputs, not benchmarks**. Price, expected purchases and value per purchase are chosen as round numbers; the rest is computed.

| Pocket | Price | Expected purchases | Value per purchase | Expected value | Price per purchase | Return (value ÷ price) |
|---|---|---|---|---|---|---|
| P1 | USD 20 | 4 | USD 15 | USD 60 | USD 5 | 3 |
| P2 | USD 20 | 2 | USD 50 | USD 100 | USD 10 | 5 |
| P3 | USD 20 | 1 | USD 140 | USD 140 | USD 20 | 7 |
| P4 | USD 20 | 3 | USD 25 | USD 75 | USD 6.67 | 3.75 |
| P5 | USD 20 | 5 | USD 8 | USD 40 | USD 4 | 2 |
| P6 | USD 20 | 1.5 | USD 60 | USD 90 | USD 13.33 | 4.50 |

<!-- check: pocket_P1_value=60 pocket_P1_cpr=5 pocket_P1_roas=3 pocket_P2_value=100 pocket_P2_cpr=10 pocket_P2_roas=5 pocket_P3_value=140 pocket_P3_cpr=20 pocket_P3_roas=7 pocket_P4_value=75 pocket_P4_cpr=6.67 pocket_P4_roas=3.75 pocket_P5_value=40 pocket_P5_cpr=4 pocket_P5_roas=2 pocket_P6_value=90 pocket_P6_cpr=13.33 pocket_P6_roas=4.50 -->

**Part A: volume against value, budget USD 60 (three pockets).**

| Strategy | Pockets bought | Expected purchases | Expected value | Return on spend | Cost per purchase |
|---|---|---|---|---|---|
| Highest volume | P1, P4, P5 | 12 | USD 175 | 2.92 | USD 5 |
| Highest value | P2, P3, P6 | 4.50 | USD 330 | 5.50 | USD 13.33 |

<!-- check: pv_vol_names=P1+P4+P5 pv_vol_results=12 pv_vol_value=175 pv_vol_roas=2.92 pv_vol_cpr=5 pv_val_names=P2+P3+P6 pv_val_results=4.50 pv_val_value=330 pv_val_roas=5.50 pv_val_cpr=13.33 -->

Highest volume buys the pockets with most purchases per dollar; highest value buys those with most value per dollar. The highest-value choice acts as if it had a floor on return: the lowest return it accepts is 4.50 (P6), and the best-returning pocket it leaves out is 3.75 (P4). No return is guaranteed `[I]`.

**Part B: ROAS goal 5.0, budget USD 120.**

| Strategy | Pockets bought | Spend | Expected value | Return on spend |
|---|---|---|---|---|
| Highest value (no goal) | all six | USD 120 | USD 505 | 4.21 |
| ROAS goal 5.0 | P2, P3, P4, P6 | USD 80 | USD 405 | 5.06 |

<!-- check: hv120_results=16.50 hv120_value=505 hv120_spend=120 hv120_roas=4.21 rg_names=P2+P3+P4+P6 rg_results=7.50 rg_value=405 rg_spend=80 rg_roas=5.06 -->

**Reading it `[I]`.**

- The goal binds before the budget does (case 2 of the ROAS goal derivation above): USD 40 is left unspent.
- The goal holds the **average** at 5.06, above 5.0, while 2 of the 4 pockets bought (P6 at 4.50 and P4 at 3.75) return less than the goal on their own. Better pockets pay for them.
- **The trade, in value.** Compared with no goal, the goal gives up USD 100 of expected value by not spending USD 40, a return of 2.50 on the dollars not spent, well below the average of 5.06. The goal drops the worst-returning spend first.
- **The threshold.** In the relaxed problem a pocket may be bought in part. It buys the four pockets whole and USD 2.50 of P1 (one eighth of it), which brings spend to USD 82.50, value to USD 412.50 and the average return to exactly 5, the goal. P1 is therefore the marginal pocket, with a return of 3, so `k = 1/3 = 0.33`, against `1/R = 0.20` for the goal alone: the threshold is 1.67 times break-even, and `μ = 1/(R·k − 1) = 1.50`. With whole pockets only, the threshold is just bracketed: the last whole pocket bought, P4, returns 3.75 and is paid 0.27 per unit of value, which is 1.33 times break-even `[I]`.

<!-- check: rg_unspent=40 rg_value_given_up=100 rg_marginal_roas=2.50 rg_below_goal_pockets=2 rg_first_left_roas=3 rg_k=0.33 rg_break_even_k=0.20 rg_k_over_break_even=1.67 rg_mu=1.50 rg_relaxed_extra_spend=2.50 rg_relaxed_spend=82.50 rg_relaxed_value=412.50 rg_relaxed_roas=5 rg_last_k=0.27 rg_last_k_over_break_even=1.33 -->

### Example 6: the bid per impression, and a cap seen through calibration

**The bid per impression `[M]` F23.** With a bid per estimated action of USD 5.00 and an estimated action rate of 0.2% (an **illustrative input, not a benchmark**; the USD 5 echoes the marginal price of Example 1), the bid per impression is 5.00 × 0.002 = USD 0.01, which is USD 10 per 1,000 impressions.

<!-- check: bid_per_impression=0.01 bid_per_1000=10 -->

**The cap seen through calibration `[I]`.** Meta's bid cap example uses a cap of USD 50 for an advertiser who treats conversions costing more than USD 40 as losses `[M]` F25. By the bid cap derivation above, the cost per result seen in reports is at most the cap times the calibration ratio. With the ratios below (**illustrative inputs, not benchmarks**), the bound is:

| Calibration ratio `r` | Meaning | Bound on cost per result seen in reports |
|---|---|---|
| 0.80 | Estimates 20% too low | USD 40 |
| 1.00 | Estimates right on the opportunities won | USD 50 |
| 1.25 | Estimates 25% too high | USD 62.50 |

<!-- check: cal_0.80_bound=40 cal_1.00_bound=50 cal_1.25_bound=62.50 cap_vs_loss_line=10 -->

The cap sits USD 10 above the loss line, so the cap alone does not keep the cost per result below USD 40, even with right estimates `[I]`. Meta says the cap cut the number of days with conversions above USD 40 `[M]` F25; that some such days remained is our reading `[I]`. The bound is an upper limit: Meta says the cost per result is usually around or below the bid `[M]` F12, so the cost seen is often near or below this bound `[I]`.

## 6. What Meta states, what is standard theory, and what is not stated

### 6.1 What Meta states

- There are three families of strategy: spend-based (highest volume, highest value), goal-based (cost per result goal, ROAS goal) and manual (bid cap) `[M]` F1.
- Bid per impression is bid per estimated action times estimated action rate; the cap limits the bid per estimated action; the system may bid lower `[M]` F23. An effective bid is computed from strategy, amount and probability `[M]` F11. An ad competes where the predicted cost per outcome is below the advertiser's willingness to pay `[M]` F10.
- Highest volume aims for the most results, does not optimise cost per result, goes after the lowest-cost events first and moves to dearer ones as they run out `[M]` F4 F5 F13.
- A cost per result goal sets a target average; the system adjusts bids per auction, aims to keep the weekly average near the goal, may spend less than the full budget, and does not guarantee adherence `[M]` F16 F17 F18 F28.
- A ROAS goal aims at an average return near the goal and is less likely than highest value to spend the full budget `[M]` F26 F33.
- A bid cap limits the bid per estimated action, gives no guarantee of outcomes, and its estimated actions may not match reporting `[M]` F23 F24.
- Value optimisation aims at the highest total conversion value and can raise cost per result and lower the number of results `[M]` F34 F36.
- Pacing is raising or lowering the bid auction by auction, or choosing which auctions to enter, adjusted to the budget and time left `[M]` F60 F37.

### 6.2 Where Meta's pages differ

| Question | Page A says | Page B says | How this page reads it |
|---|---|---|---|
| Is a cost per result goal an average or a ceiling? | "About cost per result goal": a target average, aiming to keep the weekly average near the goal `[M]` F16 F17 | "Best practices for bid cap": a cost per result goal lets you specify the "maximum average cost" `[M]` F21. The developer table: you "hit the cap" and may not spend the full budget `[M]` F13 F14 | All three speak of an average. "Maximum" and "cap" suggest `S/N ≤ G`; "target" and "near" suggest `S/N ≈ G`. The model uses `≤`. Meta does not say whether staying below the goal is aimed for. |
| Is a ROAS goal an average or a floor on each bid? | "About ROAS goal": a target average, around the goal `[M]` F26 | "About cost and bid controls": a return "for each bid", and USD 100 should drive "at least" USD 110 `[M]` F27. The developer field is called an average floor on total value over total spend `[M]` F30 | Three pages use an average; one uses "each bid" and "at least". The model uses an average with `≥`, because the developer definition is a ratio of totals. |
| Do goal-based strategies hold the target whatever the market does? | "About bid strategies": goal-based bidding respects the target "regardless of market conditions"; the same page says adherence is not guaranteed `[M]` F2 | "About cost per result goal": it may spend less than the full budget when the market is competitive `[M]` F18 | These fit together only if the goal limit wins over the budget limit, which is case 2 of sections 4.3 and 4.6; the same page's own caveat points the same way. |
| Does a bid cap bid at the cap or lower? | "About bid cap": the system may bid lower, if bidding at the cap would spend the budget too fast `[M]` F23 | "Best practices for bid cap": when bidding for conversions you "win auctions at your maximum bid amount" `[M]` F22 | Page B can be read as the upper limit being reachable. The model uses `a = min(a*, C)`, which agrees with both. |
| Is the strategy "lowest cost" or "highest volume"? | Developer page: it bids for the lowest cost results `[M]` F15 | Help Centre: it aims for the most results from the budget `[M]` F4 | Same buying order seen from two sides (Example 1). The page names differ, not the maths. |

Sources: F2, F4, F13–F18, F21–F23, F26, F27, F30.

### 6.3 What theory says `[T]` `[P]`

- Choosing which auctions to win under a budget limit and a return-on-spend limit is a linear program (allowing fractions of an auction), and its dual multipliers give a bid proportional to value with a constant set by the multipliers `[T]` F61 F62; the survey states the same `[P]` F40–F43.
- That bidding formula is within a few impressions of optimal if and only if the auction is truthful `[T]` F62; for non-truthful auctions the best bid is a non-linear function of value `[P]` F45.
- A target cost per acquisition is one of the limits the peer-reviewed paper covers `[T]` F61; the survey calls it an equivalent form of the return-on-spend limit `[P]` F41.
- Multipliers are shadow prices; slack limits have zero multipliers `[T]` F48 F49; a multiplier is the sensitivity of the best value to its limit `[T]` F50.
- Multipliers can be learned online from feedback `[T]` F47 `[P]` F44; the systems that pace a budget limit and a return limit are not always one coordinated system, and published work compares degrees of coordination `[T]` F46.
- In a second-price auction the winner pays the second-highest bid; in a first-price auction the winner pays its own bid; in neither does the winner pay more than its bid `[P]` F51.

### 6.4 What is not stated

- **The pricing rule.** No current Meta page states what the winner pays (see [01-system-model](../01-system-model.md), section 2.5). The step "price at most bid" in 4.4 holds for first-price and second-price rules and for any rule that never charges more than the bid; it is not a Meta statement `[I]`.
- **Whether Meta's bids follow these formulas.** Meta gives no formula for any bid strategy, and no Help Centre or developer page says the system solves a constrained optimisation, uses multipliers or runs a feedback loop. Meta's own research uses dual multipliers for a related problem (`[E]` F39). This page's model describes what the stated aims imply `[I]`.
- **The form of the goal limit.** Whether the goal is `≤` or `≈`, and what "near" means in numbers (section 6.2).
- **How the multipliers are updated, and how the budget and the goal are weighed against each other.** Meta says only that each strategy uses a different type of pacing `[M]` F57.
- **The value used for `v_t`.** How Meta's predicted value for a person is formed is not published beyond the statement that value optimisation prioritises people likelier to convert with higher value `[M]` F34.
- **Which strategy is better.** No controlled comparison of strategies is published by Meta (see [04-bidding-budget](../04-bidding-budget.md), section 5.1).

## 7. What this means in practice

Only what the sources above support.

- **Why Meta's starting rule leaves room.** Meta advises a goal 10 to 20% above the recent average cost per result, or 10 to 20% below the recent average ROAS, because that gives the system room to optimise `[M]` F19 F29 F53. The model suggests why `[I]`. Suppose the recent average came from spending a similar budget without a goal. A goal at that average sits exactly where the goal and the budget both just bind (case 3 of section 4.3), so any rise in prices tips it into case 2 and leaves budget unspent. A goal 10 to 20% looser leaves the goal slack (case 1), so ordinary swings in prices do not tip it. The same holds for ROAS, in the other direction.
- **Unspent budget under a goal is the strategy working as designed.** Meta says a goal-based strategy may spend less than the budget `[M]` F18 F33. In the model, that is the goal limit biting before the budget limit does `[I]`. The fixes Meta lists are in [04-bidding-budget](../04-bidding-budget.md), section 2.2.7.
- **To control cost, Meta recommends a goal, not a cap.** Meta says to use a cost per result goal rather than a bid cap if the aim is to control cost `[M]` F55 F56. In the model, the cap bounds the bid on the system's own estimates and cannot average dear and cheap results `[I]` (Examples 3 and 6).
- **Judge a goal on the average, not on one result.** The model lets single results cost more than the goal, because the average is what is held `[I]`; Meta says to evaluate the cost per result goal and the ROAS goal on weekly averages, not daily results `[M]` F59 F26.
- **A cost per result rise under highest volume is not a fault.** More budget buys results at the marginal price, so the average climbs `[M]` F13 `[I]`.
- **Value optimisation can raise cost per purchase and still raise return.** It buys fewer, larger purchases `[M]` F35 F36 (Example 4).

## 8. Connects to

- [04-bidding-budget](../04-bidding-budget.md): the strategies as Meta's pages describe them, starting values, delivery problems and Meta's fixes (sections 2.1 to 2.5 and 2.9).
- [01-system-model](../01-system-model.md): the auction, total value and what is known about the price (sections 2.2 and 2.5).
- [10-measurement](../10-measurement.md): the attribution setting, which defines what counts as a result and so what `N`, `V`, `G` and `R` measure.
- [Auction value, pacing and budget allocation](auction-pacing.md) (card M-03) for total value, the pricing rule and pacing; the page on the statistics of the learning phase (card M-04) for why a strategy needs data, which is written in parallel and is not linked until it is merged.
- [14-glossary](../14-glossary.md): bid strategy, estimated action rate, total value.

## 9. Sources

**Meta Help Centre and developer pages `[M]`, read on 2026-12-15:**
[About bid strategies](https://www.facebook.com/business/help/1619591734742116) (F1–F3);
[About highest volume](https://www.facebook.com/business/help/721453268045071) (F4);
[Understand Advantage+ campaign budget reporting when using the highest volume bid strategy](https://www.facebook.com/business/help/258714594633281) (F5–F9, F54);
[About cost per result goal](https://www.facebook.com/business/help/272336376749096) (F16–F18, F59);
[Best practices for cost per result goal](https://www.facebook.com/business/help/176339196621566) (F19, F20, F53);
[About bid cap](https://www.facebook.com/business/help/272503946776144) (F23–F25, F56);
[Best practices for bid cap](https://www.facebook.com/business/help/586282251886816) (F21, F22, F38, F55);
[About ROAS goal](https://www.facebook.com/business/help/1113453135474912) (F26, F33);
[Best practices for ROAS goal](https://www.facebook.com/business/help/288309751798466) (F29, F53);
[About cost and bid controls](https://www.facebook.com/business/help/491846184627504) (F27, F28);
[About highest value](https://www.facebook.com/business/help/168777633739990) (F32);
[About maximising the value of conversions](https://www.facebook.com/business/help/296463804090290) (F34–F36);
[About bid and budget pacing](https://www.facebook.com/business/help/571961726580148) (F37, F57, F60);
[Bid strategy, developer documentation](https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/overview/bid-strategy) (F13–F15, F30, F31);
[Bidding overview, developer documentation](https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/overview) (F11, F12);
[Advantage+ shopping campaigns, developer documentation](https://developers.facebook.com/documentation/ads-commerce/marketing-api/advantage-shopping-campaigns) (F58);
[How Meta's ads system matches your ad to the right person](https://www.facebook.com/business/news/how-metas-ads-system-matches-your-ad-to-the-right-person) (F10).

**Meta engineering `[E]`:** He et al. (Facebook), ["Practical Lessons from Predicting Clicks on Ads at Facebook"](https://www.herbrich.me/papers/adclicksfacebook.pdf), ADKDD 2014 (F52); [auto placement of ad campaigns using multi-armed bandits](https://arxiv.org/abs/2103.10246), where Meta describes a primal-dual method that outputs a bid multiplier for each platform (F39).

**Standard theory, textbook or peer-reviewed `[T]`:**
Aggarwal, Badanidiyuru and Mehta, ["Autobidding with Constraints"](https://doi.org/10.1007/978-3-030-35389-6_2), WINE 2019, LNCS 11920, pages 17 to 30, sections 2 and 3, read from a copy of the published paper (F61, F62);
Balseiro, Bhawalkar, Feng, Lu, Mirrokni, Sivan and Wang, [A Field Guide for Pacing Budget and ROS Constraints](https://arxiv.org/abs/2302.08530), ICML 2024, PMLR 235, pages 2607 to 2638, read as the arXiv version (F46);
Balseiro, Lu and Mirrokni, [The Best of Many Worlds: Dual Mirror Descent for Online Allocation Problems](https://arxiv.org/abs/2011.10124), Operations Research 71(1), 2023, pages 101 to 119, read as the arXiv version (F47);
Boyd and Vandenberghe, [Convex Optimization](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf), textbook, sections 5.4.4, 5.5.2, 5.6.3 (F48–F50).

**Named third party, not peer-reviewed `[P]`:**
Aggarwal and co-authors (Google), [Auto-bidding and Auctions in Online Advertising: A Survey](https://arxiv.org/abs/2408.07685), arXiv 2408.07685, 2024, a preprint, sections 2.1 and 3.1 to 3.3 (F40–F45);
Roughgarden, [CS364A Lecture 2](https://theory.stanford.edu/~tim/f13/l/l2.pdf), Stanford lecture notes, 2013 (F51).

**Our own:** the script [examples/bid-strategy-maths.py](examples/bid-strategy-maths.py) and the facts `m05-20261215-01` to `-03` and `-08` to `-32` in [facts.jsonl](../research/facts.jsonl) (`-04` to `-07` were dropped as duplicates of `m03-20261215-34` to `-37`) (source map: `research/source-maps/maths-bid-strategy-maths.json`).

Sources: F1–F62.
