# Auction value, pacing and budget allocation: the maths

Verified on: 2026-12-15 (sources read on 2026-12-15) · Card M-03 · Tags: `[M]` Meta's pages, `[E]` Meta engineering and research, `[P]` named third party, `[T]` cited textbook or peer-reviewed theory, `[I]` our own inference or arithmetic (full list in the [evidence tags](../README.md#evidence-tags)).

This page writes down as formulas how Meta's auction scores ads (total value), what a winning ad could pay, how pacing spreads a budget over a day and a week, and how one campaign budget moves between ad sets, using only what Meta's pages, Meta's engineering work and papers, and standard theory support.

Every number in a worked example comes from a script ([`examples/auction-pacing.py`](examples/auction-pacing.py)), not from a person typing. Where Meta publishes the inputs of an example, the example uses them and says so. Where Meta publishes none, the inputs are plain round numbers marked "illustrative input, not a benchmark": they show how the formula behaves and are never typical values for any account.

## 1. The question

Four questions, in the order Meta's system meets them:

1. When one person opens the app and there is room for an ad, how do the **bid**, the **estimated action rate** and the **ad quality** combine into the score that decides which ad is shown?
2. What does the winner pay? (Meta's current pages say very little. This page shows what is stated, what standard theory would give, and where the gap is.)
3. How does the system make a budget last through a day and a week, and what do "up to 75% over" and "seven times the daily budget" mean as arithmetic?
4. When one campaign budget feeds several ad sets, how does money move between them, and why does Meta tell you not to judge an ad set by its own average cost?

## 2. The picture in plain words

**The auction is a scoring contest, not a bidding war.** Each time an ad can be shown, every eligible ad gets one score, called total value, and the highest score wins `[M]`. The score has two parts. The first is what the impression is worth to the advertiser: the bid (what a result is worth to you) times the chance that this person gives you that result. The second is a quality term. A modest bid on an ad that this person is likely to act on can beat a large bid on an ad they will ignore.

**Pacing is a dial on the bid.** You give the system a budget and a goal. It cannot know in advance which auctions will come or what they will cost, so it turns your bid up or down, auction by auction, or skips auctions, to make the money last `[M]`. Think of it as a threshold: only opportunities good enough for their price are entered, and the threshold moves with how much budget and time are left.

**Budget allocation is a shopper with one pot of money and several shops.** Each ad set sells results. Cheap results run out first, so the next result in the same ad set costs more. A shopper who wants the most results buys the cheapest ones anywhere first, and stops when the next result would cost the same everywhere. Meta says the system "goes after the lowest-cost" results first and then moves to dearer ones `[M]`; the shopper picture is our way of writing that rule down `[I]`.

## 3. Notation

| Symbol | Meaning | Unit | Source |
|---|---|---|---|
| b | Bid. Page A (Help Centre, 2020 wording) says it is what the advertiser will pay for the desired outcome; page B (Meta, 2026-10-28) says it is the price you will pay for an impression | currency per desired outcome (page A) or per impression (page B) | `[M]` |
| r | Estimated action rate: the estimated probability that this person takes the desired action after this ad is shown | a probability between 0 and 1, per impression | `[M]` |
| q | Ad quality: a measure built from many sources, including feedback from people and checks for low-quality traits. Meta has not published its scale | not published; we assume the same unit as b × r so the two can be added | `[M]` definition, `[I]` assumption |
| b × r | Advertiser value (Meta's 2020 term) | currency per impression, if b is per desired outcome | `[M]` |
| TV | Total value = b × r + q (the 2020 formula; 2026 pages name the three parts and give no formula) | same as b × r | `[M]` |
| v, p | Value of an opportunity to the advertiser (b × r), and the smallest advertiser value that would win it | currency | `[I]` |
| α | Pacing multiplier: the share of its full value the ad actually bids; 1 means no pacing | a number from 0 to 1 | `[E]` model |
| λ | The "price" of the budget in the Lagrangian form of the problem; α = 1 ÷ (1 + λ) | a number from 0 up | `[I]` (Lagrangian form), same result in `[E]` and `[P]` |
| D | Daily budget | currency per day | `[M]` |
| s | Share of an ad set's daily budget that can be shared with other ad sets: up to 20% | a fraction | `[M]` |
| x, c(x) | Results delivered by an ad set so far, and the cost of the next result | results, currency per result | `[I]` model |

Sources: F1–F8

## 4. The derivation

**What a paper or a patent shows.** Where this page cites a Meta patent filing, a Meta engineering post or a paper by Meta researchers `[E]`, the source shows what Meta built, tested or described in a filing or post. It does not show what runs in Ads Manager today. Only the Help Centre and newsroom pages `[M]` speak about the current product.

### 4.1 Total value and the winner

**Step 1: what one impression is worth to the advertiser.** If b is what one desired outcome is worth to you and r is the chance this impression produces it, the expected value of the impression is b × r. Meta's 2020 explainer calls exactly this product the advertiser value `[M]`; a paper by Meta researchers describes the advertiser's bid as the product of a constant per-event bid and a platform-generated, impression-specific event probability `[E]`; and a Facebook speaker's 2015 talk abstract says the ranking and pricing of ads depend on the predicted probability of clicks and conversions `[E]`. Units: if b is in currency per outcome and r is outcomes per impression, b × r is currency per impression `[I]`. Meta's bid cap page states the same link between its two ways of wording a bid: bid per impression = bid per estimated action × estimated action rate `[M]`.

**Step 2: add quality.** Meta's 2020 explainer gives the whole formula `[M]`:

> total value = (bid × estimated action rate) + ad quality

Meta's 2026 pages still name the same three parts, say a more relevant ad backed by a better customer experience can beat a higher bid, and say neither the highest bid nor the biggest budget wins automatically; they give no formula and no weights `[M]`. Do not read the 2020 formula as a calculator: the unit and the scale of q are unpublished.

**What a Meta patent application describes `[E]`.** A Facebook patent application (US 2018/0150886, filed 2016, abandoned, now held by Meta Platforms) writes an auction with the same shape and a pacing multiplier in it. The advertiser's bid A is multiplied by the probability Pr that the user completes the conversion objective and by a pacing multiplier p between 0 and 1: B = Pr × p × A. The total bid of a candidate is T = B + O, where O is an "organic bid", an estimated like bid minus an estimated negative-feedback bid, and the candidate with the greatest total bid wins `[E]`. Set beside the 2020 explainer, B has the shape of bid × estimated action rate (with p in it) and O sits where ad quality sits `[I]`; the application does not call O "ad quality" and does not say which terms Ads Manager uses today.

**Step 3: pick the winner.** The ad with the highest total value wins, subject to a price floor that can affect whether the ad is shown and what is paid `[M]`. Written for two ads: ad 1 beats ad 2 when b₁r₁ + q₁ > b₂r₂ + q₂.

**Step 4: what a bid is worth against a rate.** Solve the inequality for the bid. Ad 1 wins when

b₁ > (TV₂ − q₁) ÷ r₁,

where TV₂ is the best competing total value `[I]`. Three things follow, each by simple algebra `[I]`: (a) the bid needed to win falls as the estimated action rate r₁ rises, so with the same quality a rate twice as high does the work of a bid half as high; (b) a better quality term lowers the bid needed one for one, in total-value units; (c) there is no bid that makes an ad with r₁ = 0 win unless its quality alone beats TV₂, which is why an ad nobody acts on earns nothing however high the bid.

**Worked example 1 (illustrative inputs).** Two ads compete for one impression.

<!-- example:total-value -->
Inputs: illustrative input, not a benchmark.

|  | Ad A | Ad B |
|---|---|---|
| Bid b (USD per purchase) | 40 | 25 |
| Estimated action rate r | 0.05% | 0.10% |
| Advertiser value b × r (USD per impression) | 0.0200 | 0.0250 |
| Ad quality q (assumed same unit) | 0.0020 | 0.0020 |
| **Total value** = b × r + q | **0.0220** | **0.0270** |

- Winner: Ad B, although its bid is 37.5% lower than Ad A's.
- Bid Ad A would need in order to win, quality unchanged: b > (0.0270 − 0.0020) ÷ 0.0005 = 50, that is 25% above its current bid.
- Quality Ad A would need in order to win at its current bid: q > 0.0270 − 0.0200 = 0.0070.
<!-- /example:total-value -->

Sources: F4, F9–F19

**Step 5: why the rate has to be calibrated.** In step 1 the rate multiplies the bid, so an error in r is an error in the score of the same relative size. Meta researchers wrote in 2014 that the efficiency of an ads auction depends on the accuracy and the calibration of click prediction, defined calibration as the ratio of the average estimated rate to the observed rate (the closer to 1 the better), and said a model must be accurate and not only well ordered, to avoid under-delivery or over-delivery `[E]`. Their example: a model that over-predicts by 2 times is fixed by a global multiplier of 0.5 `[E]`. Our worked example shows how a 2-times error can hand an impression to the wrong ad `[I]`. Their formula for re-calibrating after negative downsampling (training on fewer non-clicks) is also reproduced. Meta's engineering blog adds two later statements: a 2024 post says it is vital for advertiser experiences that the final prediction is well calibrated, and a 2025 post about Instagram ranking models (not the ads auction) defines calibration as predicted click-through rate ÷ empirical click-through rate, with a perfect predictor at 1 `[E]`. A 2026 preprint by Meta AI authors (MARCO) writes the conversion score used for auction ranking as click-through rate × post-click conversion rate, measures prediction quality with a calibration ratio (predicted ÷ observed conversion rate), and says miscalibration inside a subgroup pushes higher-converting candidates out of the auction `[E]`.

**Worked example 2 (illustrative inputs, plus the paper's own).**

<!-- example:calibration -->
Inputs: Ad A as in the first example; Ad B's true rate and the size of the error are illustrative input, not a benchmark.

| Ad B's rate used in the auction | r | b × r | Ad B total value | Wins against Ad A (total value 0.0220) |
|---|---|---|---|---|
| true rate | 0.07% | 0.0175 | 0.0195 | Ad A |
| rate predicted 2 times too high | 0.14% | 0.0350 | 0.0370 | Ad B |
| after the fix, a multiplier of 0.5 | 0.07% | 0.0175 | 0.0195 | Ad A |

- With the right rate Ad B's total value is 0.0195, below Ad A's 0.0220, so Ad A should win. With the rate 2 times too high Ad B's total value is 0.0370 and Ad B takes the impression.

Re-calibration after negative downsampling (inputs from He et al. 2014: average click-through rate 0.1%, negative downsampling rate 0.01):

- Click-through rate in the downsampled data: 0.001 ÷ (0.001 + 0.999 × 0.01) = 9.1% (the paper says "roughly 10%").
- Mapped back with q = p ÷ (p + (1 − p) ÷ w): 0.1%.
<!-- /example:calibration -->

Sources: F20–F29

### 4.2 What the winner pays

**What Meta's pages state `[M]`:** an ad can win with a bid lower than its maximum; Meta recommends entering your true maximum bid; adjustments that use data about you and your account (quality, relevance, auction optimisation, legal compliance, regional costs, policy enforcement) can change outcomes and prices but will not make Meta charge more than your bid; and a price floor can affect the price paid. **What no current Meta page states:** the rule that turns the scores into a price, and the size of the floor.

**What a third party says `[P]`.** Two Google economists wrote in 2014 that Facebook uses a Vickrey-Clarke-Groves (VCG) auction. Meta has not confirmed this on a current page, and the statement is dated.

**What cited theory gives `[T]`** (Varian and Harris, peer reviewed). In a VCG auction each winner pays the cost its presence imposes on the others, worked out from the stated bids, and bidding the true value is the best strategy whatever the others do. For one impression and the total value of step 2, apply the rule like this `[I]`:

- Without ad 1 in the auction the best remaining total value is TV₂. With ad 1 shown, the other advertisers get nothing from this impression.
- If the quality term q₁ is counted as value that belongs to the platform and the people using it (not to the advertiser), then ad 1 imposes a cost of TV₂ − q₁ on everyone else. That is the price in the same units as b × r.
- Equivalently, the winner pays as if it had bid b* = (TV₂ − q₁) ÷ r₁, the lowest bid that still wins (step 4). The price does not depend on its own bid, which is why truthful bidding is optimal.
- If a price floor f also applies, a natural reading is that the winner must clear it too; how the floor is set is not published.

This is our application of a standard rule, not a Meta statement. It rests on two assumptions that no Meta page confirms: that the auction is VCG-type, and that the quality term is not charged to the advertiser. Meta's advice to enter your true maximum bid `[M]` is what the rule would reward, and its statement that you are never charged more than your bid `[M]` holds in the example because the price (20) is below the bid (25).

**Worked example 3 (same two ads as example 1).**

<!-- example:price -->
Inputs: Ad A and Ad B as in the first example; the rule itself is the standard VCG payment rule, not a Meta statement.

- Smallest bid at which Ad B still wins: b* = (0.0220 − 0.0020) ÷ 0.0010 = 20.
- Price per impression if Ad B wins = b* × r = 0.0200. The same number is Ad A's total value 0.0220 minus Ad B's quality 0.0020 = 0.0200. At its own bid of 25 the advertiser value would be 0.0250, so the price is lower.

| Ad B's bid (USD) | Ad B total value | Result | Price per impression (USD) |
|---|---|---|---|
| 19 | 0.0210 | loses | — |
| 20 | 0.0220 | tie | — |
| 21 | 0.0230 | wins | 0.0200 |
| 25 | 0.0270 | wins | 0.0200 |
| 40 | 0.0420 | wins | 0.0200 |
| 100 | 0.1020 | wins | 0.0200 |
<!-- /example:price -->

**What a Meta patent application describes `[E]`.** The same application (US 2018/0150886, "Controlling a content auction with a threshold value") describes a price rule built on a per-user threshold. The threshold is set from historical auction data for the target user, and only content with a maximum bid at or above it can win. The winner is charged, when the user completes the conversion, W = max{ (T₂ − O) ÷ Pr, P }, where T₂ is the second-place total bid, O the winner's organic bid, Pr the winner's probability of conversion and P the threshold `[E]`. Next to step 4 this has the same form as the lowest winning bid b* = (TV₂ − q₁) ÷ r₁, with O in the place of q₁ and Pr in the place of r₁ `[I]`; with a pacing multiplier of 1 the two are equal, by the same algebra as step 4 `[I]`. The application does not say how the multiplier enters the charge, and it is a filing, not today's rule: it has the same second-price shape as our VCG reading, and it is not evidence of what Meta charges today.

**Worked example 3b (the application's own example).**

<!-- example:patent-price -->
Inputs: the application's own example (threshold 83; bids A1 = 84, A2 = 92, A3 = 81, A4 = 78, A5 = 101; total bids of the items that clear the threshold: T1 = -2.1, T2 = 0.8, T5 = -0.5; organic bid of the winner -8.5; its probability of conversion 0.1).

- Items at or above the threshold: 1, 2, 5. Items below it (3, 4) cannot win.
- Highest total bid among them: item 2 (0.8), so it wins. The second place is item 5 (-0.5).
- (T second − organic bid of the winner) ÷ probability = (-0.5 − (-8.5)) ÷ 0.1 = 80.
- Charge = larger of that and the threshold = max(80, 83) = 83. The charge is set by the threshold, not by the second-place total.
<!-- /example:patent-price -->

Sources: F11, F13, F30–F36

### 4.3 Pacing: making a budget last

#### 4.3.1 What Meta states

- Pacing is the process that turns your budget and goals into a bid for each impression, continually adjusted to maximise results within budget or cost constraints, based on live market conditions `[M, 2026-10-28]`. An older Help Centre wording defines it as raising or lowering your bid auction by auction, or deciding which auctions to enter and which to skip `[M]`.
- Budget pacing and bid pacing "work in tandem" and are in practice one process: the system adjusts the bid, or which auctions it enters, based on how much budget and time are left for the ad set `[M]`. Each bid strategy uses a different type of pacing; the pages do not say which `[M]`.
- The system may spend more when many optimisation events are available at costs matching the bid strategy and less when few are `[M]`. Meta's example: with a lifetime budget and the lowest-cost strategy over a week, pacing moves spend to later days when results are likely cheaper `[M]`.
- A 2023 post on Meta's AI blog (about a fairness system) says pacing adjusts an ad's total value by adjusting a "pacing multiplier", and that pacing is used in ad auctions to help make sure an advertiser's whole campaign budget is not spent in a few days `[E]`. It gives no formula and does not say how the multiplier enters total value. It also says Meta reused this pacing mechanism so that the audience that sees an ad moves closer to the eligible audience: the multipliers are adjusted when the two differ `[E]`. That second use is not budget pacing.
- Standard pacing, the default, enters your ad into every relevant auction and adjusts the bid over the day for smooth delivery. Accelerated delivery removes all pacing adjustments: the ad enters all eligible auctions at its full maximum bid, delivery is not smooth, and the budget may run out before the day ends `[M]`. Meta recommends it only for flash sales, live events and peak seasons.
- With Advantage+ campaign budget, budget pacing is at campaign level; otherwise it is at ad set level `[M]`. A campaign that runs a day or less is not a pacing issue `[M]`.
- Practical limits Meta states: change bid and budget at most two to three times a day, early in the day; doubling a budget late in the day may under-deliver that day; extending a schedule re-spreads spend and may slow delivery; frequent pauses interfere with allocating budget on schedule `[M]`.

#### 4.3.2 A model: pacing as a multiplier on the bid

Meta has not published how its pacing is built. A paper by Meta researchers (Conitzer and co-authors, Management Science 2022) models budget management with a **pacing multiplier** α between 0 and 1 that scales down a bidder's bids across all auctions: a bidder whose full value for an opportunity is v bids α × v `[E]`. In their model each opportunity goes to the highest paced bid, a bidder's total payments stay within its budget, and a bidder that does not spend its whole budget has α = 1, that is, the platform does not pace an advertiser who is not spending its full budget `[E]`. The paper presents a model, not a description of Meta's delivery system. We use the multiplier as the simplest writing-down of what Meta's pacing definition says (raise or lower the bid, auction by auction) `[I]`.

An earlier paper by two Facebook authors and two co-authors (arXiv 1706.07151, printed as forthcoming in Operations Research) defines the multiplier the same way, a factor between 0 and 1 that scales a buyer's bids uniformly across all auctions, and calls it a mechanism used in practice by several companies `[E]`. Its model uses second-price auctions `[E]`.

#### 4.3.3 Why a multiplier is the right shape

Take the advertiser's problem for one day in a second-price-type auction: choose which opportunities j to enter (x_j = 1 or 0) to maximise the surplus Σ x_j (v_j − p_j), where v_j is the value of opportunity j and p_j the price needed to win it (step 4.2), subject to the budget Σ x_j p_j ≤ B `[I]`. Attach a price λ ≥ 0 to the budget (the Lagrangian form):

- Enter opportunity j when v_j − p_j − λ p_j ≥ 0, that is when v_j ≥ (1 + λ) p_j.
- That is the same as bidding α v_j with α = 1 ÷ (1 + λ): the paced bid wins exactly the opportunities worth entering.
- If the budget is not binding, λ = 0 and α = 1: no pacing, which matches Meta's accelerated delivery ("full maximum bid") and the model's "no unnecessary pacing". If the budget is binding, λ > 0 and α < 1.
- Pacing therefore acts as a **threshold on value for money**: only opportunities whose value divided by price is at least 1 ÷ α = 1 + λ are entered. A lower α raises the bar.

A third-party guide to pacing algorithms (an arXiv paper, not peer reviewed) reaches the same result: with a budget constraint in a second-price auction the best bid is the value divided by 1 plus the budget's multiplier `[P]`. So does the introduction of the Facebook-authored paper above: for a buyer with a budget, bidding in hindsight sets the multiplier to 1 ÷ (1 + μ), where μ is the Lagrange multiplier on the budget constraint `[E]`; that is a remark about a general buyer, not a description of Meta's system. A 2024 survey by Google authors (arXiv; the PDF names no venue) gives the budget-only bid of a utility maximiser as the value divided by 1 plus the budget's dual value, for truthful auctions, and credits it to a 2015 paper in Management Science `[P]`; the survey says this form does not hold in first-price auctions `[P]`. This derivation is ours `[I]` and is a model: the best bid in a real auction also depends on how the objective and the bid strategy are defined, which is the subject of the page on the maths of each bid strategy (card M-05, not yet written).

Whether Meta scales the bid or skips auctions does not change the shape of the threshold: Meta's own definition covers both `[M]`, and a third-party paper says Facebook uses throttling (entering only a share of auctions, with the bid never altered) `[P]`, citing a 2017 Facebook guide that could not be read. The paper's own definition is a model too. Which of the two Meta uses now is not stated `[I]`.

#### 4.3.4 Who sets α, and how

λ depends on the opportunities still to come, which nobody knows, so a real system sets the multiplier by feedback: when spend runs ahead of plan it lowers the bid, and when it runs behind it raises it, continually, from live conditions `[M]`. Meta's pages give no controller, no update rule and no plan for how spend should be distributed over the day. The engineering documents read for this page that describe a pacing method are two Facebook patent filings, both now held by Meta Platforms: US 10325283 (filed 2014, granted 2019) and the application US 2018/0150886 (filed 2016, abandoned) `[E]`. A patent shows what Meta described in a filing; it is not a description of Meta's delivery system today, and nothing in the filings says otherwise `[I]`. The 2014 patent describes three pieces:

- A **pacing factor** worked out from the campaign budget and the amount spent so far. The bid amounts are multiplied by it for an interval (for a week-long campaign, a day). The patent gives no formula for the factor `[E]`.
- An **interval budget**: a portion of what is left of the budget `[E]`.
- A **scaling filter**: the ratio of the interval's objective to the number of earlier auctions in which the ad would have been selected. It sets the share of auctions that include the campaign, so a filter of 0.2 means a 20% chance of entering each auction `[E]`.

The first is the bid-scaling form of pacing and the third the auction-skipping (throttling) form; Meta's own definition covers both `[M]`. The patent also spreads an objective evenly, for example 1 million impressions over 10 days as 100,000 a day, and says a linear or sub-linear spread is possible `[E]`. Worked example 5 uses its filter ratio.

The 2016 application has a different, simpler multiplier: a pacing multiplier p between 0 and 1, assigned by the online system to help the advertiser spread its bid over a period such as 24 hours, which multiplies the bid (B = Pr × p × A, section 4.1). Its own illustration keeps p low at the start of the day and raises it in the afternoon, so that the ad wins afternoon auctions, when its target users are most active, instead of spending the budget on morning auctions `[E]`.

**Worked example 4 (illustrative inputs).** Eight blocks of 1,000 impressions, a budget of USD 12 for the day, and four values of α chosen by hand.

<!-- example:pacing -->
Inputs: illustrative input, not a benchmark. Each row is a block of 1,000 impressions that the ad could win, in arrival order; the daily budget is USD 12.

| Block | Value v (USD) | Price to win p (USD) | v ÷ p |
|---|---|---|---|
| 1 | 3 | 2.5 | 1.20 |
| 2 | 2 | 1.8 | 1.11 |
| 3 | 5 | 4.0 | 1.25 |
| 4 | 4 | 3.0 | 1.33 |
| 5 | 6 | 3.0 | 2.00 |
| 6 | 8 | 4.0 | 2.00 |
| 7 | 9 | 3.0 | 3.00 |
| 8 | 10 | 2.0 | 5.00 |

| Pacing multiplier α | Smallest v ÷ p entered (1 ÷ α) | Blocks won | Spend (USD) | Budget left (USD) | Value won (USD) |
|---|---|---|---|---|---|
| 1.00 | 1.00 | 1, 2, 3, 4 | 11.3 | 0.7 | 14 |
| 0.76 | 1.32 | 4, 5, 6, 8 | 12.0 | 0.0 | 28 |
| 0.60 | 1.67 | 5, 6, 7, 8 | 12.0 | 0.0 | 33 |
| 0.40 | 2.50 | 7, 8 | 5.0 | 7.0 | 19 |

- With hindsight, any α strictly between 0.50 and 0.75 enters exactly the blocks whose v ÷ p is 2.00 or more and spends the whole budget on them.
<!-- /example:pacing -->

What the example shows `[I]`: with no pacing (α = 1) the budget goes to whatever arrives first, so it is gone before the best blocks come; a multiplier that is a little too high still runs out early; one in the right range spends the whole budget on the best blocks; one that is too low leaves money unspent. In a real system α is not known in advance and keeps moving, so the day looks like a sequence of such thresholds, not one.

**Worked example 5 (the patent's own example, with an illustrative count).**

<!-- example:patent -->
Inputs: the patent's own example (an objective of 1,000,000 impressions over 10 days). The predicted count below is illustrative input, not a benchmark.

- Even pacing: 1,000,000 ÷ 10 days = 100,000 impressions a day (the interval objective).
- Scaling filter = interval objective ÷ predicted auctions the ad would have won in the interval = 100,000 ÷ 400,000 = 0.25.
- So the campaign is included in 25% of auctions, and the expected impressions are 0.25 × 400,000 = 100,000, the interval objective.
- The patent's own example filter of 0.2 means a 20% chance of entering each auction: of 1,000 opportunities (illustrative input, not a benchmark) about 200 would include the ad.
<!-- /example:patent -->

What the example shows `[I]`: a filter is a plain ratio, so it falls when the predicted number of winnable auctions rises (there is more than enough to reach the objective, so a smaller share is entered) and rises when that number falls. The patent adjusts the filters at set intervals as performance comes in, without giving the rule.

Sources: F6, F37–F66

#### 4.3.5 Over a week: the daily budget and its flexibility

**What Meta states `[M]`:**

- A daily budget is the approximate amount you want to spend per day, averaged over a Sunday-to-Saturday week. On some days Meta may spend up to 75% over it when better opportunities arise, and on others less.
- Meta states two limits: spending for each day (ending at midnight) will not exceed 175% of the daily budget, and spending for each week (ending Saturday at midnight) will not exceed 7 times the daily budget.
- For a campaign shorter than seven days, total spend will not exceed the daily budget × the duration.
- With ad set budget sharing on (non-campaign-budget campaigns only), Meta may share up to 20% of the flexible daily budget with other ad sets; a USD 100 ad set can then reach USD 210 on a day, and Meta's weekly figure for it is USD 840.
- The flexibility was 25% before 8 October 2025 (Marketing API v24.0) and is introduced gradually; one developer page still shows the 25% example.
- Starting an ad set mid-week or changing its daily budget mid-week prorates the rest of the week with a margin of up to 25% of the daily budget.

**The arithmetic `[I]`.** With daily budget D: the most on one day is D × (1 + 0.75) = 1.75 D; the most in a week is 7 D; so at most 7 D ÷ 1.75 D = 4 days can be at the daily maximum, and a day can be anywhere from 0 up to 1.75 D. With budget sharing of a share s, the ad set works with D × (1 + s): the most on a day is D × (1 + s) × 1.75 and in a week D × (1 + s) × 7. Meta's developer page gives the same two formulas, and its examples (a USD 10 ad set shares USD 2 a day, reaches USD 21 on a day and USD 84 in a week; a USD 20 ad set USD 4, 42 and 168) are reproduced below. For a mid-week change Meta's example (USD 100 changed to USD 50 at 00:00 on Wednesday) caps Wednesday to Saturday at USD 212.50, which is 4 days × 50 plus 25% of 50 `[I]`.

**Two pages, one apparent clash.** The page on daily budgets gives USD 840 a week for a USD 100 ad set with sharing; the page on budget sharing says turning sharing on or off does not change total campaign-level spend and that the campaign maximum is the sum of the ad sets' daily budgets times 7. Read together, the 840 is a limit for one ad set that receives budget from the others, and the campaign total is unchanged `[I]`; Meta does not put it in these words.

**Worked example 6 (Meta's USD 100 and developer-page inputs; the week is illustrative).**

<!-- example:flex -->
Daily budget D = USD 100 (the figure in Meta's own example). The week below is illustrative input, not a benchmark.

- Most spend allowed on one day: D × (1 + 0.75) = 175.
- Most spend allowed in a Sunday-to-Saturday week: 7 × D = 700.
- Days at the daily maximum that the weekly cap allows: 700 ÷ 175 = 4.00, so at most 4 (and then 0 is left for the other days).

| Day | Spend (USD) | Share of D | Within the daily maximum? |
|---|---|---|---|
| Sunday | 70 | 70% | yes |
| Monday | 175 | 175% | yes |
| Tuesday | 90 | 90% | yes |
| Wednesday | 120 | 120% | yes |
| Thursday | 60 | 60% | yes |
| Friday | 130 | 130% | yes |
| Saturday | 55 | 55% | yes |
| **Week** | **700** | 100% of 7 × D | yes |

- Campaign shorter than a week: with a duration of 3 days the total cannot exceed D × 3 = 300.
- Mid-week change (Meta's example): the daily budget goes from USD 100 to USD 50 at 00:00 on Wednesday, so 4 days are left (Wednesday to Saturday). Cap for those days: 4 × 50 + 25% × 50 = USD 212.50, plus what was spent from Sunday to Tuesday (Meta's wording).

With ad set budget sharing (share s = 20% of D, so the ad set works with D × (1 + s)):

| Daily budget D (USD) | Shared per day | Most on one day | Most in a week | Source of the inputs |
|---|---|---|---|---|
| 100 | 20 | 210 | 840 | Meta daily budget page |
| 10 | 2 | 21 | 84 | Meta developer page |
| 20 | 4 | 42 | 168 | Meta developer page |
<!-- /example:flex -->

Sources: F7–F8, F67–F80

### 4.4 Budget allocation across ad sets

#### 4.4.1 What Meta states `[M]`

- Advantage+ campaign budget is one central budget for the campaign that Meta distributes in real time to the ad sets with the best opportunities; it is best suited to campaigns with at least two ad sets and can be daily or lifetime.
- Spend across ad sets is not equal: Meta may spend most of the budget on one ad set if that gives the best overall results. Meta therefore says to look at results at campaign level.
- The highest-volume strategy goes after the lowest-cost optimisation events available; as the cheap ones are used up, spending moves to dearer ones to keep spending the budget. The number of events, and the ratio of cheap to dear ones, differs between ad sets, and advertisers usually cannot see the number of opportunities per ad set or the cost of each result.
- Do not judge the distribution by the average cost per optimisation event of each ad set; judge it by the total number of results and the average cost at campaign level.
- You can set a minimum and a maximum spend limit per ad set. Meta recommends the fewest limits, because they can stop the campaign budget from using the best opportunities.
- Ad set budgets (the alternative) suit you if you want to control the amount spent on each ad set, if ad sets differ a lot in value or audience size, or if they have mixed goals or strategies.

#### 4.4.2 A model: the equal-price rule

Write c_k(x) for the cost of the next result in ad set k after x results (it rises as cheap opportunities are used up, which Meta describes) `[M]` `[I]`. Spending a budget B over several ad sets to get the most results is the plain problem of buying the cheapest units first `[I]`:

1. List every opportunity in every ad set with its cost.
2. Buy in order of cost, cheapest first, until the budget is spent.
3. The cost of the last result bought is then about the same in every ad set: call it λ. Every opportunity cheaper than λ was bought, and none dearer.

If the last results in two ad sets cost different amounts, move a little money from the dearer one to the cheaper one: the same money buys more results, so the split was not the best. The rule is therefore **equal cost for the last result across ad sets**, called equal marginal cost. Meta's description (lowest-cost events first, then dearer ones) is this rule in words; whether the real system optimises exactly this is not stated `[I]`.

With a straight-line cost curve c_k(x) = a_k + b_k x, ad set k stops at x_k = (λ − a_k) ÷ b_k, spending a_k x_k + b_k x_k² ÷ 2, and λ is the number that makes the spends add up to B `[I]`.

#### 4.4.3 Why average cost misleads

The average cost of an ad set's results is the cost of the first and the last blended together. The decision to keep or drop an ad set depends on its *next* result, not its average. An ad set with a dear first result and a flat curve can have the highest average cost and still hold results cheaper than the last ones bought elsewhere, so switching it off forces the other ad sets to climb their own cost curves `[I]`. Meta states the same conclusion with its own example, reproduced below.

**Worked example 7 (Meta's own numbers).** Meta's example: a campaign budget of USD 30, 15 opportunities to show the ad across three ad sets; with Advantage+ campaign budget the campaign gets 12 optimisation events for USD 30; Meta says switching off the most expensive ad set (A) is not a good idea and gives the average cost with A off.

<!-- example:meta-acb -->
Inputs: Meta's Help Centre example (budget, events and the two averages are Meta's).

| Step | Calculation | Result |
|---|---|---|
| Average cost with the campaign budget on | 30 ÷ 12 | 2.50 |
| Events implied by Meta's average with ad set A off | 30 ÷ 2.73 = 10.99, the whole number nearest | 11 |
| Average cost with ad set A off, from that count | 30 ÷ 11 | 2.73 |
| Results lost by turning ad set A off | 12 − 11 | 1 |
<!-- /example:meta-acb -->

The count of 11 is our inference from Meta's average `[I]`; Meta's text gives the average but, in the sources read, not the number of events.

**Worked example 8 (illustrative inputs: the equal-price rule).**

<!-- example:allocation -->
Inputs: illustrative input, not a benchmark. The cost of the next result in ad set s is a + b × x, with x the results already delivered. Campaign budget USD 180.

| Ad set | a (USD) | b (USD) | Results x | Spend (USD) | Average cost per result (USD) | Cost of the last result (USD) |
|---|---|---|---|---|---|---|
| A | 2.00 | 0.10 | 27.6 | 93.1 | 3.38 | 4.76 |
| B | 1.00 | 0.30 | 12.5 | 36.0 | 2.88 | 4.76 |
| C | 1.50 | 0.20 | 16.3 | 50.9 | 3.13 | 4.76 |
| **All** |  |  | **56.3** | **180.0** | **3.19** |  |

- Common price of the last result, λ: 4.76. Every ad set stops where its next result would cost λ.
- Splitting the budget evenly (60 each) buys 55.1 results, against 56.3 when the budget follows the equal-price rule.
- The ad set with the highest average cost is A (3.38). Turning it off leaves 45.0 results for the same budget, 11.3 fewer, and the campaign average cost per result rises from 3.19 to 4.00.
<!-- /example:allocation -->

**Worked example 9 (Meta's own numbers: the breakdown effect).** Meta explains that people can misread the system as shifting spend and results between placements or ad sets when it is designed to maximise results for the campaign, and that this misreading arises where pacing meets automation. Its example: two placements, day-one cost per result of USD 0.35 on Facebook Stories against USD 0.72 on Instagram Stories, and final figures of USD 1.46 on USD 450 spend for Instagram Stories against USD 1.10 on USD 50 for Facebook Stories.

<!-- example:breakdown -->
Inputs: Meta's Help Centre example (the cost per result on day one, the final cost per result and the spend are Meta's).

| Placement | Day-one cost per result (USD) | Final cost per result (USD) | Spend (USD) | Results = spend ÷ cost |
|---|---|---|---|---|
| Facebook Stories | 0.35 | 1.10 | 50 | 45.5 |
| Instagram Stories | 0.72 | 1.46 | 450 | 308.2 |

- Together: 500 buys 353.7 results, a blended cost per result of 1.41.
- Share of the spend: Instagram Stories 90%, Facebook Stories 10%.
<!-- /example:breakdown -->

What the example shows `[I]`: the placement with the lower final average cost received only a tenth of the spend, which looks like a mistake if average cost is the test. A reading consistent with step 4.4.2, though Meta does not say it, is that the cheaper placement's cost per result rises quickly as spend grows, so its last results cost more than the dearer placement's; only the campaign total can show whether the allocation paid off. Meta's rule is to evaluate at campaign level with Advantage+ campaign budget, at ad set level without it.

#### 4.4.4 Limits as constraints

A minimum spend limit is a target range, not a guarantee, and a maximum caps an ad set's spend over a Sunday-to-Saturday week: a day can exceed it if the week stays within it, and the week cannot exceed 7 times the maximum `[M]`. In the model each limit is an extra constraint: the best split under limits can only equal or be worse than the best split without them, because the limits rule out some splits `[I]`. That is the arithmetic behind Meta's advice to use the fewest limits. Meta's example for a maximum: a USD 50 campaign with five ad sets at a maximum of USD 10 has maximums that add up to USD 50; pausing one lowers the total, and raising the campaign budget also needs raising the maximums, or the extra cannot be spent.

**Worked example 10 (Meta's numbers).**

<!-- example:limits -->
Inputs: Meta's Help Centre example.

| Case | Calculation | Sum of the ad set maximums (USD) |
|---|---|---|
| Five ad sets | 5 × 10 | 50 |
| One ad set paused | 4 × 10 | 40 |

- With a campaign budget of 50, the sum of the maximums falls to 40 after the pause, so 10 of the budget cannot be spent unless the other maximums are raised.
<!-- /example:limits -->

#### 4.4.5 Other mechanics Meta states

- Ad set budget sharing is a partial version: up to 20% of an ad set's daily budget can flex to other ad sets, only for campaigns without a campaign budget, and not when only one ad set is still running. Campaign budget is fully automated (100% flexible) and can take spend limits `[M]`.
- Adding a new active ad set can take about two hours for Advantage+ campaign budget to re-adjust; pausing an ad set removes it from the budget's consideration; do not manually pause and unpause ad sets; keep a campaign at 70 ad sets or fewer; more ad sets and ads can mean a longer time in the learning phase `[M]`.
- Budget changes can restart learning: a change to the budget amount is a significant edit depending on its size (Meta's example: USD 100 to USD 101 is unlikely to, USD 100 to USD 1,000 may); changing the campaign budget or bid strategy may put several ad sets back into learning `[M]`.

Sources: F81–F118

## 5. What is stated, what is standard theory, what is not stated

**Meta states `[M]`/`[E]`.** A paper, patent or engineering post `[E]` shows what Meta built, tested or described; it does not show what runs in Ads Manager today.

- The auction picks the highest total value, subject to a price floor; total value combines bid, estimated action rate and ad quality; the 2020 formula is bid × estimated action rate + ad quality `[M]`.
- You are never charged more than your bid, and you should enter your true maximum bid `[M]`.
- Pacing turns budget and goals into a bid for each impression, continually adjusted; standard pacing is the default and accelerated delivery removes the adjustments `[M]`.
- Daily budget flexibility of 75%, a weekly cap of 7 times the daily budget, a 20% share for ad set budget sharing `[M]`.
- Advantage+ campaign budget distributes one budget to the best opportunities in real time, goes for the cheapest events first, and should be judged at campaign level `[M]`.
- The efficiency of the auction depends on calibrated rate predictions `[E]`.
- A 2014 Facebook patent describes pacing by a pacing factor on the bid and by a scaling filter on the share of auctions entered `[E]`.
- A 2016 Facebook patent application describes a total bid of bid × probability × pacing multiplier plus an organic bid, and a charge equal to the larger of a per-user threshold and (second-place total bid − winner's organic bid) ÷ the winner's conversion probability `[E]`; it was abandoned and shows a design, not the current rule.
- A paper with Facebook-affiliated authors says the pacing multiplier, a factor between 0 and 1 that scales a buyer's bids, is a mechanism used in practice by several companies `[E]`.
- A 2023 Meta AI blog post says pacing adjusts an ad's total value by adjusting a pacing multiplier `[E]`.
- Meta engineering posts of 2024 and 2025 call well-calibrated predictions vital for advertisers and define calibration as predicted ÷ empirical click-through rate `[E]`.

**Cited theory `[T]`, a third-party guide `[P]`, and our use of them `[I]`:**

- VCG pricing: pay the cost your presence imposes on others; truthful bidding is optimal `[T]`.
- The multiplier form of pacing, α = 1 ÷ (1 + λ), from pricing the budget with a Lagrange multiplier `[I]`; a third-party guide and a survey give the same bid `[P]`, and so does a remark in a Facebook-authored paper `[E]`.
- Buying the cheapest units first, and equal marginal cost at the optimum `[I]`.

**Not stated (the library has found no page that says):**

- The weights and units of the three parts of total value, how ad quality becomes a number, and the size of the price floor.
- The rule that sets the price a winner pays. The VCG statement comes from a third-party paper `[P]`; a Meta patent application gives a threshold-based second-price charge `[E]`, but that is a filing, not a statement about today.
- Which pacing type each bid strategy uses, what the controller is, the formula of the pacing factor (the patent gives none), whether Meta scales bids or skips auctions today, and whether the pacing multiplier scales the bid (as in both patents and the paper) or the whole total value (as the 2023 post's wording could be read).
- How "opportunities" and their costs are estimated per ad set, and the exact rule by which Advantage+ campaign budget splits a budget.
- Whether Meta's 2026 wording of the bid ("price you will pay for an impression") and its 2020 wording ("what the advertiser will pay for the desired outcome") describe the same quantity; page A says per outcome, page B says per impression. The bid cap page links the two (bid per impression = bid per estimated action × estimated action rate `[M]`), but which one the auction uses for each strategy is not stated.

## 6. What this means in practice (only where sources support it)

- Meta says to enter the maximum you are truly willing to pay and that you are never charged more than it `[M]`; the VCG form above would reward exactly that, but the price rule itself is not confirmed.
- A cheaper bid can win if the estimated action rate or the quality is higher `[M]`: put effort into the signals and the ad that feed those two (see [02-signals](../02-signals.md) and [06-creative](../06-creative.md)).
- Do not make large or frequent budget and bid changes: Meta says at most two to three a day and early in the day `[M]`, and a large budget change can restart learning `[M]`.
- Do not expect an even day. Spend can be anything from none up to 175% of the daily budget on a day, and the week is capped at 7 times it `[M]`; judge delivery on the week, as Meta advises.
- With Advantage+ campaign budget, judge by the campaign totals, not by an ad set's average cost `[M]`; use as few spend limits as you can `[M]`.
- Use accelerated delivery only for flash sales, live events or peak seasons, and not to fix a low bid or a narrow audience `[M]`.

## 7. Related modules

- [01-system-model](../01-system-model.md): the full chain from retrieval to auction and pacing (sections 2.2, 2.5 and 2.6 hold the same sources in prose form).
- [03-campaign-structure](../03-campaign-structure.md): budget strategy, Advantage+ campaign budget and ad set limits.
- [04-bidding-budget](../04-bidding-budget.md): the bid strategies, budget rules of thumb and daily budget text.
- [00-foundations](../00-foundations.md): cost per result, return on ad spend and the unit economics behind a bid.
- [14-glossary](../14-glossary.md): total value, estimated action rate, pacing, budget pacing, bid pacing.
- Cards still to come on this page's neighbours: [the maths folder](README.md) lists them (learning-phase statistics and the maths of each bid strategy build on this page's total value and pacing).

## 8. Sources

Each section above ends with a `Sources:` line; its F numbers resolve through `meta/research/source-maps/maths-auction-pacing.json`. New facts for this page have fact IDs starting `m03-20261215-`.

External works read for this page (all public):

- Meta Help Centre pages on the ad auction, pacing, budgets, Advantage+ campaign budget, ad set budget sharing and the breakdown effect, and Meta's developer pages on pacing, budgets and Advantage campaign budget (full addresses in the source map).
- Meta, "How Meta's ads system matches your ad to the right person" (2026-10-28), and the 2020 explainer "Good questions, real answers: how does Facebook use machine learning to deliver ads?".
- X. He and co-authors (Facebook), "Practical Lessons from Predicting Clicks on Ads at Facebook", ADKDD 2014.
- V. Conitzer, C. Kroer, D. Panigrahi, O. Schrijvers, N. Stier-Moses, E. Sodomka and C. Wilkens, "Pacing Equilibrium in First Price Auction Markets", Management Science 68(12), 2022.
- H. Varian and C. Harris, "The VCG Auction in Theory and Practice", American Economic Review Papers and Proceedings 104(5), 2014.
- Y. Chen, "A Practical Guide to Budget Pacing Algorithms in Digital Advertising", arXiv 2503.06942.
- Z. Chen and co-authors, "Dynamic Budget Throttling in Repeated Second-Price Auctions", arXiv 2207.04690.
- L. Wang and T. Chakraborty (Facebook), US patent application 2018/0150886 A1, "Controlling a content auction with a threshold value", filed 2016, published 2018, abandoned.
- V. Conitzer, C. Kroer, E. Sodomka and N. Stier-Moses, "Multiplicative Pacing Equilibria in Auction Markets", arXiv 1706.07151 (forthcoming in Operations Research); G. Aggarwal and co-authors (Google), "Auto-bidding and Auctions in Online Advertising: A Survey", arXiv 2408.07685 (2024); S. Shen and co-authors (Meta AI), "MARCO: Click-Intent Decomposition for Calibrated Ads Conversion Prediction", arXiv 2608.10562 (2026).
- Meta AI blog, "A new system to help ensure ads are delivered fairly to different demographic groups" (2023-01-09), and Engineering at Meta posts of 2024-07-10 (prediction robustness) and 2025-05-21 (Instagram recommendation models).
- A. Karande, X. Jiang and Z. Zhu (Facebook), US patent 10325283 B2, "Pacing objectives of an advertising campaign throughout a duration of the advertising campaign", filed 2014, granted 2019.
- E. Sodomka (Facebook), talk abstract "On How Machine Learning and Auction Theory Power Facebook Advertising", Simons Institute, 2015.
