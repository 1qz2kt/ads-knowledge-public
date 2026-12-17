# How Google predicts clicks and conversions and matches searches: what its papers and posts report

Verified on: 2026-12-17 (the papers and posts below were read on that date; facts added for this page have ids starting `g07`) · Card G-07 · Tags: `[M]` Google's own help and product pages and product posts, `[E]` Google's own engineering and research (papers, and an article by Google engineers), `[I]` our own inference or arithmetic (full list in the [evidence tags](../README.md#evidence-tags)). Every number in a worked example is computed by [`examples/ranking-stack.py`](examples/ranking-stack.py), and its `--check` fails if the page and the script disagree.

This page reports what four Google research papers and articles say about **predicting clicks**, **predicting conversions** and **matching searches to ads**, and what two Google product pages and a product post say about the same things in plain advertiser terms. It is the Google counterpart of [Meta's ranking-stack page](../../meta/maths/ranking-stack.md) and [TikTok's](../../tiktok/maths/ranking-stack.md), and it is **narrower than both**.

**Read this first: among the sources we read, no Google publication describes the machine-learning models that retrieve, rank and price ads today, or how their outputs combine.** Google's help pages do publish the sequence of steps for keyword matching and the auction ([module 01](../01-system-model.md#21-the-auction-and-ad-rank)); what we found no publication on is the models inside the steps. The click-prediction papers describe Google's *search ads* click model, in 2013 and in 2022. The conversion paper is from 2021 and tests on app-install ads from a mobile app store, not on Search. The matching article and post are from 2023 and 2025 and say what matching is meant to do, not how it works inside. None of them says "this is what Google Ads runs today for every campaign type", and none of them says how Smart Bidding, Performance Max or Demand Gen predict or rank. We therefore report each source for **the system it names, on the date it was published**, and we never present a paper's system as Google's current production system. Where a sentence goes beyond a source it is marked `[I]`. **How we looked:** on 2026-12-17 we ran two web searches limited to research.google and arXiv (Google papers on Smart Bidding and conversion prediction; Google papers on query rewriting and keyword matching). They are not a complete survey. They surfaced, and we did not read, a Google Research paper on modelling conversion-value labels (ADKDD 2021) and a survey of auto-bidding by Google authors (arXiv 2408.07685, 2024).

Papers report results of their own tests on their own systems. They show what Google built and tested, not what any advertiser will see.

## 1. The question

1. Between a search and the ad that shows, where does a click prediction enter, and what does Google's research say it is used for?
2. How do Google's papers say a click predictor is built, trained, checked and corrected, and how does a beginner read figures such as a small gain in AUC or a percentage cut in AucLoss?
3. What do Google's papers say about predicting conversions that arrive days or weeks after the click?
4. What do Google's articles say about matching a search to an ad beyond the keyword text, and how do they differ from the help pages?
5. What do these sources tell an advertiser, only where Google says so, and what is not published?

## 2. The picture in plain words

**Think of a shop assistant who must guess, for each customer who walks in, which of the shop's products the customer will actually pick up (our analogy `[I]`).** In Google's search ads, the papers describe three jobs around that guess:

1. **Find candidates.** In 2013, Google's paper says a search first gets a set of candidate ads matched from the keywords advertisers chose `[E]`. In 2023 and 2025, Google's article and post say matching can also use language models and "keywordless" technology to reach searches no keyword spells out `[M]`.
2. **Guess the chance of a click.** A model gives each candidate ad a probability that this person, on this search, will click it. That number goes into the auction as an input beside the bids `[E]`.
3. **Run the auction.** The auction then decides what shows, in what order and at what price `[E]`. Google's help pages describe the auction through Ad Rank, whose formula is not published ([module 01](../01-system-model.md#21-the-auction-and-ad-rank), [Ad Rank maths](ad-rank-pacing.md)).

**For automatic bidding there is a fourth guess**: how likely a click is to lead to a conversion, or to how much value. The help pages say Smart Bidding predicts this at auction time `[M]`. One Google paper describes a model for the expected number or value of conversions after a click, and focuses on the problem that conversions arrive late `[E]`.

**What makes the problem hard is the same in every paper.** Clicks are rare, the data are huge and keep changing, and the number must be a trustworthy *probability* and not only a ranking, because money is computed from it `[E]`. Most of the papers' effort goes into those practical matters: memory, speed, honest measurement, calibration and repeatability.

## 3. Notation and terms

| Term | Meaning | Unit | Source |
|---|---|---|---|
| Click-through rate (CTR), predicted | The model's probability that an ad is clicked when shown for a given search | 0 to 1 | `[E]` |
| Logistic regression | A model that turns a weighted sum of features into a probability between 0 and 1 | — | `[I]` (plain description; the 2013 paper's model) |
| Log loss | The penalty a probability forecast pays: large when the model was confident and wrong | nats or bits | `[I]` (plain description; the papers use it as their training loss) |
| AUC | The chance that the model scores a random clicked example above a random unclicked one: 0.5 is a coin flip, 1.0 is perfect | 0.5 to 1 | `[I]` (standard definition; the papers report AUC) |
| AucLoss | 1 minus AUC; smaller is better | 0 to 0.5 | `[E]` (the 2013 paper) |
| PerQueryAUC | AUC computed within each search, then averaged; the 2022 paper's main accuracy measure | 0.5 to 1 | `[E]` |
| Calibration | Predicted rates match observed rates: among examples given 10%, about 10% are clicked | — | `[E]` |
| Progressive validation | Score each example before the model learns from it, so every example tests the model | — | `[E]` |
| Importance weight | A multiplier that undoes the effect of sampling some examples more often than others | number | `[E]` |
| Embedding | A short list of numbers that stands for a word, an ad or another feature so a model can use it | — | `[I]` plain description |
| FTRL-Proximal, RDA, FOBOS, OGD | Online learning methods that update a model one example at a time; FTRL-Proximal is the 2013 paper's choice because it keeps most coefficients exactly zero, so the model stays small | — | `[E]` (names); `[I]` (plain description) |
| Poisson regression | A standard regression for counts, such as the number of conversions per click | — | `[E]` (used in the 2021 paper); `[I]` (plain description) |
| Distillation | A smaller or newer model is trained to match the predictions of a bigger "teacher" model | — | `[E]` (the 2022 paper's description) |
| Ensemble | Several copies of a model whose predictions are averaged | — | `[E]` |
| Rank loss | An extra training penalty that pushes clicked ads above unclicked ones for the same search | — | `[E]` |
| Deep and Cross Network | A model part that builds combinations of features (for example a query word with an ad word) directly | — | `[E]` (name); `[I]` (plain description) |
| Distributed Shampoo | A training method that uses second-order information on how the loss curves, to converge in fewer steps | — | `[E]` (name); `[I]` (plain description) |
| Delayed feedback | Conversions that arrive after the model was trained on the click | days | `[E]` |
| Keywordless targeting | Matching that does not start from a keyword the advertiser typed | — | `[M]` |
| Smart Bidding | Google's automated bid strategies that set the bid for each auction | — | `[M]` |

Sources: F8, F13, F15, F17, F25, F38, F49

## 4. What the sources report

### 4.1 What these sources can and cannot show

| Source (venue, date) | System the source names | What it covers |
|---|---|---|
| McMahan et al., "Ad Click Prediction: a View from the Trenches" (KDD 2013, Google authors) | Google's deployed system for predicting click-through rate for sponsored search ads, as of 2013 | The click model, online learning, memory, evaluation, calibration |
| Anil et al., "On the Factory Floor: ML Engineering for Industrial-Scale Ads Recommendation Models" (arXiv 12 September 2022; ORSUM workshop at ACM RecSys 2022, Google authors) | Google's search ads click-through-rate model, as of 2022 | Same task nine years later: deep model, efficiency, accuracy, repeatability, layout effects, calibration |
| Badanidiyuru et al., "Handling many conversions per click in modeling delayed feedback" (arXiv 6 January 2021; ADKDD 2021 per Google Research) | A conversion model tested on app-install ads from a commercial mobile app store | Predicting conversions that arrive up to 90 days after the click |
| Google article by two Google software engineers on broad match (Think with Google, March 2023) | Google Ads broad match, as described in March 2023 | Language models for matching; Smart Bidding pairing |
| Google post on AI Max for Search (Google Ads blog, 6 May 2025) | AI Max for Search campaigns | Search term matching, claims about uplift |
| Google Ads Help pages on Smart Bidding, Ad Rank, conversion delay (facts verified 2026-12-05; F38, F44, F47, F50–F52 and F54 re-checked 2026-12-17) | Google Ads as it is today | What advertisers can see and set |

`[E]` The three papers are research and engineering reports by Google authors. The 2023 article was written by two Google software engineers but is published on Google's Think with Google site for advertisers, so we tag it `[M]`, as the library tags other Think with Google pages; its authorship is stated here, not used to raise its tag. We tag the 2025 AI Max post `[M]` as a product announcement.

`[I]` **No paper here describes the current design.** The 2013 paper's click model is a single-layer logistic regression, and the 2022 paper's is a deep network, so the model itself changed between them. Whether it has changed again since 2022, and what Google Ads runs for Performance Max, Demand Gen, YouTube or Shopping ads, is not published in anything we read `[I]`.

Sources: F1, F13, F24, F29, F33, F44, F45

### 4.2 Where the click prediction sits

The 2013 paper's overview says: a search first gets candidate ads matched from advertiser-chosen keywords; an auction then decides whether each is shown, in what order and at what price; and the click estimate, the probability of a click given the query and the ad, is an important input to the auction besides the bids `[E]`. The 2022 paper repeats the shape for its own system: the model predicts the click probability of an ad-query pair, possibly with factors such as where and how the ad is rendered, and its predictions flow to an auction that uses bids to set pricing `[E]`.

Two requirements follow from that and the 2022 paper is explicit about them. **The number must be calibrated**, not only ranked correctly: auction pricing such as VCG (our gloss `[I]`: an auction rule that charges each winner for what its presence costs the others) depends on the relative value of possible outcomes, so predictions for all the choices must be calibrated against each other `[E]`. And **showing no ad is also a choice**, so an ad's value is measured against showing none `[E]`. The 2013 paper adds the design reason: well-calibrated predictions let the auction's optimisation be separated from the machine learning that feeds it `[E]`.

**What the sources do not give is the rule that combines the prediction with the bid.** The help pages say Ad Rank combines auction-time ad quality, the maximum CPC bid and the Ad Rank thresholds, among other factors `[M]`, and that auction-time ad quality differs from the 1 to 10 Quality Score in the account `[M]`. The expected CTR rating inside Quality Score is normalised for position `[M]`. The 2022 paper's separation of an ad's quality from its layout (section 4.5) has the same flavour; the papers do not say the two are the same thing `[I]`.

**Worked example 1: from a click estimate to a value per impression (published inputs, one illustrative bid).** The 2022 paper's own illustration gives two estimated rates for one query. In a system where the advertiser pays per click, the paper says click-rate expectations feed directly into value estimation `[E]`. The simplest reading is that the expected click value of showing an ad once is its click-through rate times the price of a click. The $1.00 click price is illustrative input, not a benchmark `[I]`.

<!--table:yarn-->
| Ad | Estimated click-through rate (paper's example) | Expected clicks per 1,000 impressions | Expected click value per impression at $1.00 a click |
|---|---|---|---|
| First site's ad | 15.3% | 153 | $0.153 |
| Second site's ad | 10.4% | 104 | $0.104 |
<!--/table-->

- The two estimates differ by <!--c:yarn_gap-->4.9<!--/c--> percentage points, and the first is <!--c:yarn_ratio-->1.47<!--/c--> times the second. `[I]`
- If the order depended only on estimated rate times click price, the second site's advertiser would need a click price of <!--c:tie_bid-->$1.47<!--/c--> to tie. Google publishes no such rule: Ad Rank has more factors and the formula is not stated, so this shows the direction of the effect and nothing about any real auction `[I]`.
- The same paper stresses that an estimate such as 15.3% is not fixed: click data are non-stationary, so the number moves with time `[E]`.

Sources: F2, F14, F15, F16, F44, F45, F46

### 4.3 How the click model was built in 2013

The 2013 paper describes the model of that date. It is a logistic regression with billions of coefficients, fed by features from the query, the ad text and ad metadata, making many billions of predictions a day and updating as new clicks and non-clicks arrive `[E]`. The paper stresses that this single-layer design was chosen to handle bigger data sets and models than a deep network could `[E]`. Its main contributions are practical.

- **Online learning with sparse models.** It trains with FTRL-Proximal, an online method that updates the model one example at a time and keeps most coefficients exactly zero, so the model stays small. Against FTRL-Proximal, RDA had 3% more non-zero coefficients and a 0.6% worse AucLoss, FOBOS had 38% more non-zero coefficients, and a simple count-threshold heuristic had 216% more. These are not one like-for-like test: RDA and FOBOS were compared on a smaller prototyping data set of millions of examples, the heuristic on a full-scale data set tuned to equal accuracy, and FOBOS and the heuristic showed a 0.0% AucLoss detriment. The paper says a 0.6% AucLoss detriment is significant for its application `[E]`.
- **One learning rate per feature.** Giving every feature its own learning rate cut AucLoss by 11.2% against one global rate, in the paper's test; the paper says a 1% cut is considered large `[E]`.
- **Memory.** Storing coefficients in a q2.13 format instead of 64-bit floating-point numbers saves 75% of the memory for coefficients, and probabilistic feature inclusion saves up to 66% for an AucLoss detriment of 0.008% `[E]`.
- **Sampling the data.** Keep every query with a click and a share r of queries without one, and give each kept no-click example the weight 1/r `[E]`.
- **Honest measurement.** Progressive validation, relative changes against a baseline and breakdowns by country, topic and layout `[E]`.
- **An uncertainty score and a calibration layer.** The uncertainty score is meant for the explore/exploit decision of showing ads with little data, and on simulated clicks drawn from a ground-truth model (real labels were discarded because checking a confidence method needs known true rates) it correlated with prediction error and performed like a bootstrap of 32 models. A calibration layer (a fitted curve per slice of data) corrects predicted rates to observed ones `[E]`.
- **What did not help.** Aggressive feature hashing, dropout, feature bagging and feature-vector normalisation `[E]`.
- **Managing the features.** The paper says thousands of input signals are consumed by hundreds of active models through a metadata index `[E]`.

**Worked example 2: sampling without bias (illustrative inputs).** Take <!--c:sub_kept-->118,000<!--/c--> as the kept sample from a pretend day of 1,000,000 queries, of which 20,000 had a click, keeping a tenth of the no-click queries. The numbers are illustrative input, not a benchmark and not Google data `[I]`.

<!--table:sub-->
| Group | Queries | Kept | Weight of each kept one | Weighted count |
|---|---|---|---|---|
| With at least one click | 20,000 | 20,000 | 1 | 20,000 |
| With no click | 980,000 | 98,000 | 10 | 980,000 |
| Total | 1,000,000 | 118,000 |  | 1,000,000 |
<!--/table-->

- The sample is <!--c:sub_share-->11.8%<!--/c--> of the queries but the weighted count returns to the full 1,000,000, and each kept no-click query counts <!--c:sub_w-->10<!--/c--> times. That is why the sampled data still give unbiased click rates `[I]`. The 2022 paper adds that very small sampling rates mean huge weights, which can destabilise the model `[E]`.

**Worked example 3: why one learning rate per feature (illustrative inputs).** The paper's thought experiment: several coins, one flipped per round, one model for all of them. With a single global rate the step size shrinks as 1 divided by the square root of the rounds, even for a coin not flipped lately. With a rate per coin it shrinks with that coin's own flips `[E]`. Suppose <!--c:rounds-->1,000<!--/c--> rounds and <!--c:coins-->10<!--/c--> coins flipped equally, so each coin has been flipped <!--c:per_coin-->100<!--/c--> times (round numbers `[I]`).

- Global rate after 1,000 rounds: 1 divided by the square root of 1,000, which is <!--c:rate_global-->0.0316<!--/c-->. `[I]`
- Rate for one coin after its 100 flips: 1 divided by the square root of 100, which is <!--c:rate_coin-->0.1000<!--/c-->, <!--c:rate_ratio-->3.16<!--/c--> times higher. `[I]`
- A feature seen rarely keeps a high rate, so the model reacts quickly to new data about it. That is the paper's reason for the design, and its measured gain is the 11.2% above `[E]`.

**Worked example 4: reading "AucLoss fell by 11.2%" (illustrative base).** AucLoss is 1 minus AUC, so a cut of a few percent of AucLoss is a small change in AUC itself. The base AUC of <!--c:auc0-->0.75<!--/c--> (AucLoss <!--c:loss0-->0.25<!--/c-->) is illustrative input, not a benchmark `[I]`.

<!--table:aucloss-->
| Change | Relative cut in AucLoss | AucLoss after | AUC after | AUC points gained |
|---|---|---|---|---|
| An AucLoss reduction the paper calls large | 1.0% | 0.2475 | 0.7525 | 0.0025 |
| Per-coordinate learning rates | 11.2% | 0.2220 | 0.7780 | 0.0280 |
<!--/table-->

- The paper's 1% "large" and 11.2% figures are on its data. On a base AUC of 0.75 they would be changes of 0.0025 and 0.028 in AUC, if the base were the same `[I]`.

**Worked example 5: why the paper only compares relative changes (published click rates, our arithmetic).** The 2013 paper says that with a click rate near 50% the best achievable log loss is much higher than near 2% `[E]`. The standard formula for the lowest possible log loss when the true click rate is p is the binary entropy, minus p times the natural log of p, minus (1 minus p) times the natural log of (1 minus p) `[I]`.

- At 50%: <!--c:h_high-->0.693<!--/c-->. At 2%: <!--c:h_low-->0.098<!--/c-->. The first is <!--c:h_ratio-->7.1<!--/c--> times the second. `[I]`
- So a log loss of 0.2 can be excellent on one slice and poor on another; only a change against a baseline on the same data says anything `[I]`.

Sources: F1–F12, F15, F18

### 4.4 The same task in 2022: what changed and what the figures mean

The 2022 paper describes Google's search ads click model nine years later. The model has billions of weights, trains on more than one hundred billion examples and must answer well over one hundred thousand requests per second `[E]`. It is now a fully connected deep network over embeddings of categorical features, with simple bi-gram and sub-word features for the query and ad headlines, trained with logistic loss in one chronological pass. The paper says it found a better accuracy-and-cost trade-off there than with attention layers on raw text `[E]`.

**Efficiency (training cost).** Low-rank bottleneck layers cut time per training step by 7%, AutoML architecture search by 16%, and data sampling cut the data to under 25% of the original, which the paper lists as a 75% training-cost decrease `[E]`.

**Accuracy.** Table 1 of the paper, on its primary measure PerQueryAUC, with training and inference cost: Deep and Cross Network 0.18% (training +3%, inference +1%); Distributed Shampoo optimizer 0.44% (training +10%); distillation 0.46% (training under 1%); rank losses 0.81% (training under 1%); and the baseline of doubling the network, 0.13% (training +36%, inference +10%). The paper says gains above 0.1% are considered significant `[E]`. Its text gives 0.41% for distillation where its table gives 0.46%, and its text gives the rank-loss gain as −0.81% with a 1% cost increase where the table has 0.81% and under 1%; distillation's cost carries an asterisk because it leaves out the teacher's cost. The paper does not reconcile these and calls the table a very rough sense of the techniques, saying precise gains on one model are not necessarily meaningful `[E]`. We report the figures as printed `[I]`.

In plain terms `[I]`: the Deep and Cross Network lets the model combine features directly; Distributed Shampoo is a training method that converges in fewer steps; distillation trains a model to match a bigger model's predictions; rank losses train it to put clicked ads above unclicked ones for the same search.

**Worked example 6: gain for the cost (published inputs, our arithmetic).** Gain divided by training-cost increase for the three rows whose cost is a single number. Rows marked "under 1%" are left out because a ratio would need the exact figure. The paper calls its table rough, so the four decimals below are only for comparing the rows, not a precise measure.

<!--table:tbl1-->
| Technique | Accuracy gain (PerQueryAUC) | Training-cost increase | Gain per percentage point of training cost |
|---|---|---|---|
| Deep and Cross Network | 0.18% | 3% | 0.0600 |
| Distributed Shampoo optimizer | 0.44% | 10% | 0.0440 |
| Doubling the network size (baseline) | 0.13% | 36% | 0.0036 |
<!--/table-->

- Simply making the network twice as big returned the least for its cost, which is the point the paper makes when it says naive scaling adds prohibitive cost for future research `[E]` `[I]`.
- Distillation's two values differ by <!--c:distil_gap-->0.05<!--/c--> percentage points between the paper's table and its text `[I]`.

**Worked example 7: why a bottleneck layer saves work (illustrative sizes).** The paper replaces one big weight matrix (m inputs by n outputs, so m times n multiply-adds per input row) with two thin ones (m times k plus k times n) `[E]`. With m = n = 1,000 and k = 100 (illustrative input `[I]`):

<!--table:bott-->
| Layer | Multiply-adds per input row, widths 1,000 × 1,000 | Widths doubled to 2,000 × 2,000 |
|---|---|---|
| Full weight matrix, m × n | 1,000,000 | 4,000,000 |
| Bottleneck, m × k + k × n, with k = 100 | 200,000 | 400,000 |
<!--/table-->

- The bottleneck needs <!--c:bott_ratio-->5.0<!--/c--> times fewer operations. Doubling both widths multiplies the full matrix's work by <!--c:full_growth-->4<!--/c--> and the bottleneck's by <!--c:bott_growth-->2<!--/c-->, which is the paper's remark that compute then grows only linearly `[E]` `[I]`.

**Repeatability.** Two copies of the same deep model, trained twice, can give different individual predictions even when their average accuracy is the same, and that can change which ads show. The paper measures it as a relative prediction difference that can be as high as 20% for deep models; a 3-component ensemble cut it from 17% to 12%, anti-distillation to 10%, and a smooth activation function allowed launching a single model with a difference under 10% and 0.1% better accuracy `[E]`.

**Worked example 8: the prediction difference (illustrative predictions).** For each example, the difference between the two copies' predictions, divided by their average, and then the mean over examples `[E]` (the paper's definition) `[I]` (the three pairs).

<!--table:pd-->
| Prediction, copy 1 | Prediction, copy 2 | Difference ÷ average of the two |
|---|---|---|
| 0.10 | 0.12 | 0.1818 |
| 0.02 | 0.02 | 0.0000 |
| 0.30 | 0.24 | 0.2222 |
<!--/table-->

- The mean is <!--c:pd_mean-->13.5%<!--/c--> even though each pair looks close. This is why a model can score equally in tests and still behave differently in the auction `[I]`.

Sources: F13, F17, F18, F19, F20, F44

### 4.5 Layout and calibration in the 2022 paper

**Layout.** The paper factorises the estimated click-through rate into a Quality model (the large part, run once per ad) and a UI model (a light part for position and rendering, run hundreds of times per ad, outputs cached) `[E]`. The reason it gives is that pricing and eligibility depend on click estimates for placements that rarely occur, and that an ad which rarely shows first may still set the price of ads that often do `[E]`.

**Worked example 9: the saving from factorising (illustrative costs).** Cost units are illustrative input, not a benchmark `[I]`: the Quality part costs 1,000, the UI part 1, and one ad is priced in 300 layouts.

- Factorised: 1,000 + 300 × 1 = <!--c:fac-->1,300<!--/c-->. Running the whole model per layout: 300 × 1,000 = <!--c:unfac-->300,000<!--/c-->. The factorised design is about <!--c:fac_ratio-->231<!--/c--> times cheaper in this made-up case `[I]`. The paper gives no such counts, only the design and the "hundreds of times" description `[E]`.

**Calibration with constraints.** The paper adds terms to the training objective that force the average prediction to match the observed rate within chosen slices, such as buckets of estimated click-through rate and rare placements. It reports bias across buckets with variance cut by more than half, and in its Table 3 bias changes of −15%, −75% and −43% on three slices of unusual ad placement, +0.03% loss and −85% in ads-per-query churn between retrains `[E]`. The 2022 paper says its constraints calibrate jointly with training, where earlier work (Borisov and co-authors, 2018) used a separate calibration step; the 2013 layer was also a separate step `[E]` `[I]`.

Sources: F13, F15, F21, F22, F23

### 4.6 Conversion prediction and late conversions

The 2021 paper treats the prediction of the expected number or value of conversions after a click as a key task in performance advertising, besides predicting the click `[E]`. Its problem is delay: conversions can take up to 90 days to be reported, a click can have several of them, the delay differs by advertiser and has a long tail, and a model trained close to real time sees fewer conversions than will finally arrive `[E]`. Google's help pages say the same about the reports: conversions can be reported up to 90 days after the click, depending on the conversion window `[M]`; Smart Bidding users can see in the bid strategy reports when more conversions may arrive in the selected date range `[M]`; and to see complete data the report should end at least 30 days back, or longer when the window is longer `[M]`.

**The paper's method.** Split the conversion count into delay buckets, each model trained only on examples old enough for its bucket to be complete; use overlapping buckets ("thermometer encoding": each model counts events from its own start time to the end of the window, like marks on a thermometer) so each keeps enough positive examples and only one runs at serving time; and feed in the conversions seen so far. The paper says 3 to 10 buckets is a reasonable choice, and the completed count is unbiased if each part is `[E]`. It tests on app-install ads from a commercial mobile app store, with last-click attribution and a Poisson regression (a standard regression for counts), reports a bias of 1% or less without absolute numbers, and says the design extends to the total conversion value with almost no change `[E]`.

**Worked example 10: how much of the best possible gain each design captured (published inputs, our arithmetic).** The paper's Table 2 gives the change in Poisson log loss (negative is better) against a baseline (the paper's M3) that trains only on fully mature data, which is 0% by definition and is left out of the table. An "oracle" that has complete labels is the upper bound: −9.1% on all data, −10.87% on long-delay advertisers, −2.0% on new advertisers `[E]`. The table divides each model's improvement by the oracle's `[I]`.

<!--table:oracle-->
| Model | All data | Long-delay advertisers | New advertisers |
|---|---|---|---|
| Naive: short fixed delay (M1) | 72.5% | 70.7% | 16.0% |
| Train on a 7-day delay (M2) | 74.7% | 73.3% | 30.0% |
| Train on a 15-day delay (M2) | 64.8% | 65.3% | 56.5% |
| Proposed without thermometer encoding (M4) | 84.6% | 84.0% | 20.0% |
| Proposed without auxiliary information (M5) | 87.0% | 85.6% | 85.0% |
| Proposed model | 94.5% | 93.5% | 90.5% |
<!--/table-->

- On all data the paper's model captures <!--c:prop_all-->94.5%<!--/c--> of the oracle's improvement against <!--c:naive_all-->72.5%<!--/c--> for the naive short delay `[I]`.
- The paper's table has the 15-day model worse than the 7-day one on all data, and its text gives a reason: the shorter the training delay, the greater the improvement, because the model trains on more recent data. On new advertisers the order reverses, with −1.13% for the 15-day model against −0.6% for the 7-day one `[E]`.
- These are results on one proprietary data set of app-install ads. They are not a measure of how Smart Bidding performs `[E]`.

**What this does not say.** The paper never says its model is Smart Bidding, or that it runs on Search, Shopping or Performance Max; it calls it a conversion-optimizer model `[E]`. The help pages say Smart Bidding predicts the conversion rate or value of each click from auction-time signals `[M]`. We do not join the two; they describe related problems, not one system `[I]`.

Sources: F24, F25, F26, F27, F28, F40, F41, F50, F51, F52

### 4.7 Bidding signals: what Google's pages say

What Google states about the signals Smart Bidding uses comes from its help pages, not from the papers. We list them so the research above is not read as a list of signals.

- Smart Bidding is trained on hundreds of billions of search queries and combinations of signals, and uses them at auction time to set bids `[M]`.
- The signals include device, location, time of day, remarketing lists, browser and language `[M]`.
- Maximize conversions and Target CPA bids use the budget or the target, auction-time contextual signals and query-level performance; Maximize conversion value and Target ROAS use the same to predict the conversion value per click `[M]`.
- Smart Bidding uses query-level data across the whole account, and considers combinations of signals that have a statistically significant effect on conversion rate and that single bid adjustments may miss `[M]`.
- The 2023 article adds that Smart Bidding considers many signals (examples named: search history, interests and past purchases) in a privacy-safe way to build a predictive model of who is likely to convert `[M]`.

**What we found no Google publication on, among the sources read:** the full list of signals and their weights, the model for conversions in Search, the training data or its freshness, and how the prediction becomes a bid. The papers on click and conversion prediction (4.3 to 4.6) do not describe Smart Bidding by name `[I]`.

Sources: F32, F38, F39, F40, F41, F42, F43

### 4.8 Matching a search to an ad: 2013, 2023, 2025 and today's help pages

| Date | Source | What it says about matching |
|---|---|---|
| 2013 | The click-prediction paper `[E]` | Candidate ads are matched to the query from advertiser-chosen keywords, and then the auction decides |
| March 2023 | Think with Google article by two Google engineers, on broad match `[M]` | Broad match was hand-written synonym lists; large language models trained on billions of pieces of text now interpret intent, including word order and users who switch languages |
| March 2023 | Same article `[M]` | For broad match, when two ads from one advertiser match a query, the system previously looked at Ad Rank and now takes supporting information, such as other keywords in the ad group and the landing page, even more into account |
| 23 September 2021 | Ads Help, matching the most relevant keyword `[M]` | When several keywords could match and none is identical, relevance signals are considered in addition to Ad Rank; relevance looks at the meaning of the search, of all keywords in the ad group and of the landing pages |
| 17 December 2026 (help page as read) | Ads Help, how keyword matching and the auction work `[M]` | The system selects the best combination of relevance and Ad Rank among candidates, and the highest Ad Rank ad from each advertiser then enters the auction |
| 6 May 2025 | AI Max post `[M]` | Search term matching expands keywords with broad match and keywordless technology; priority is as in Search and Performance Max (help pages say the AI learns from the keywords, creative assets and URLs) |
| 17 December 2026 (help pages as read) | Google Ads Help `[M]` | Broad match is the only match type that can use all available intent signals; Performance Max and AI Max use keywordless targeting; AI Max search term matching does not work with manual CPC |

Two points need care.

1. **The library's description of the first step in the auction was keyword-only.** [Module 01](../01-system-model.md#21-the-auction-and-ad-rank) said the system starts by finding all ads whose keywords match the search. That fits the 2013 description and much of Search, but Google says since 2023 that broad match interprets intent with language models, and since 2025 that AI Max and Performance Max can serve on searches no keyword spells out `[M]`. Module 01 now says so (see section 8 of the module).
2. **Which ad or keyword from one advertiser enters the auction.** The 2023 article and Google's help pages agree: relevance is weighed together with Ad Rank. The help page of 23 September 2021 says relevance signals are considered in addition to Ad Rank, and the current help page says the best combination of relevance and Ad Rank is selected before the highest Ad Rank ad from each advertiser enters the auction `[M]`. The 2023 article covers broad match only, and says supporting information is taken even more into account `[M]`. There is no conflict between them `[I]`.

**Claims about AI Max.** Google's help pages say advertisers who activate AI Max in Search campaigns typically see 14% more conversions or conversion value at a similar CPA or ROAS, and the 2025 post repeats it; neither gives a baseline, sample size, period or method `[M]`. The post gives 27% for campaigns still using mostly exact and phrase match, with a footnote naming Google internal data from 2025, campaigns where more than 70% of conversions or conversion value came from those match types, and non-Retail advertisers. It reports L'Oréal at 2 times the conversion rate and a 31% lower cost per conversion, and MyConnect at 16% more leads and a 13% lower cost per action, and the post does not describe a test design `[M]`. It does not say how queries are chosen, what signals are used beyond keywords, creative assets and URLs, or how keywordless matching works `[M]`.

**Worked example 11: what "14% more conversions at a similar CPA" means in units (illustrative inputs).** The 100 conversions and the $50 cost per conversion are illustrative input, not a benchmark and not Google data `[I]`. A similar CPA with more conversions means more spend `[I]`.

<!--table:aimax-->
| Case | Conversions | Cost per conversion | Spend implied |
|---|---|---|---|
| Before | 100 | $50 | $5,000 |
| +14% conversions | 114 | $50 | $5,700 |
| +27% conversions | 127 | $50 | $6,350 |
<!--/table-->

- The 14% case implies <!--c:aimax_extra-->$700<!--/c--> more spend for the same CPA `[I]`. Google's post does not say whether spend rises, since it gives neither a baseline nor a method `[M]`.
- The 27% applies only to the described kind of campaign (more than 70% of conversions or value from exact or phrase match keywords, non-Retail advertisers), and the 14% is described as typical without conditions. Neither is a forecast for an account `[I]`.

Sources: F2, F29, F30, F31, F32, F33, F34, F35, F36, F37, F47, F48, F49, F53, F54, F55, F56, F57

## 5. What is stated, what is standard background, what is not stated

**Google's pages state `[M]`:**

- Smart Bidding sets the bid for each auction from auction-time signals and is trained on hundreds of billions of search queries and signal combinations.
- Ad Rank combines auction-time ad quality, the maximum CPC bid, the Ad Rank thresholds and other factors, and expected CTR in Quality Score is normalised for position.
- Conversions can be reported up to 90 days after the click, and Smart Bidding reports show when more may arrive.
- Broad match can use all intent signals; relevance is weighed together with Ad Rank when choosing a keyword; AI Max search term matching expands keywords with broad match and keywordless technology; and Google reports a typical 14% uplift for AI Max, without method.
- A March 2023 article by two Google engineers, published on Think with Google, says language models now interpret search intent in broad match, and that Smart Bidding builds a predictive model of who is likely to convert.

**Google's papers report, each for the system it names `[E]`:**

- Click prediction for Google's sponsored search ads in 2013 (logistic regression, online learning, calibration) and in 2022 (deep network, efficiency, repeatability, layout, calibration constraints).
- A model for the expected number or value of post-click conversions, with delayed feedback, tested on app-install ads.

**Standard background (our wording, `[I]`):** probabilities and AUC; log loss and its lower bound at a given click rate; importance weighting; the idea that a calibrated probability can be priced.

**What we found no Google publication on, among the sources read (a plain list of what is unpublished):**

1. The machine-learning models that retrieve, rank and price ads today, or how their outputs combine, for any campaign type. (The sequence of steps for keyword matching and the auction is published on Google's help pages.)
2. How the click and conversion predictions combine with bids into Ad Rank, or the Ad Rank formula.
3. Any model used by Smart Bidding, its full list of signals and their weights, or any statement that the 2013, 2021 or 2022 models are used by it.
4. The model, signals or training data behind Performance Max, Demand Gen, YouTube, Shopping and Display ads.
5. How the broad match language model and AI Max keywordless matching choose queries, or how they differ.
6. The number of ads at each stage, latencies or traffic shares for any production system.
7. The method, baseline and sample behind the 14% and 27% AI Max figures.
8. Whether any of the models above changed after the paper's date.
9. A way to see any of this inside Google Ads.

"No publication" here means none in the sources listed in section 8 and the two searches described at the top; we did not search everything Google has published.

Sources: F13, F29, F32, F33, F34, F35, F37, F38, F40, F44, F45, F47, F50, F51, F55, F56

## 6. What this might mean in practice (only where Google says so)

Each line is what a Google page or post says to advertisers `[M]`, or our reasoning marked `[I]`.

- **Pair broad match with Smart Bidding.** The help pages say broad match works best with Smart Bidding, which limits bids to searches expected to perform `[M]`; the 2023 article says the same `[M]`.
- **Do not read recent conversions as complete.** Google says reports can lag by up to 90 days depending on the window, and tells advertisers to end report ranges at least 30 days back to see complete data `[M]`. The 2021 paper is the reason the lag is a modelling problem and not only a reporting one, but it does not say what Google Ads does `[I]`.
- **Treat AI Max uplift figures as Google's claims.** The post gives the 14% and 27% with conditions, but no method `[M]`; see example 11 `[I]`.
- **AI Max search term matching does not work with manual CPC.** Google's help page says so `[M]`.
- **Do not read a paper's percentage as a forecast.** The papers' gains come from Google's own tests on its own data with its own baselines `[I]`.

What does **not** follow: that any account setting selects a model named here, that Google Ads uses the 2013, 2021 or 2022 model today, or that a campaign should be restructured because of a paper `[I]`.

## 7. Related modules

- [01-system-model](../01-system-model.md): the auction, Ad Rank and Smart Bidding learning, as Google's help pages state them.
- [04-bidding-budget](../04-bidding-budget.md): what Smart Bidding sets and the signals Google names.
- [05-audiences](../05-audiences.md): broad match with Smart Bidding and AI Max for Search.
- [Ad Rank, price, budget and pacing](ad-rank-pacing.md): the auction maths this page does not repeat.
- [Bid strategies](bid-strategies.md): what each strategy optimises.
- [Learning status and conversion volume](learning-data-volume.md): why few conversions limit prediction.
- [Meta's ranking stack](../../meta/maths/ranking-stack.md) and [TikTok's](../../tiktok/maths/ranking-stack.md): the counterparts.

## 8. Sources

Each section above ends with a `Sources:` line; its F numbers resolve through `google/research/source-maps/maths-ranking-stack.json`. Facts for this page have fact ids starting `g07-20261217-` (F1 to F37); F38 to F57 are Google Ads Help facts already held in the library (verified 2026-12-05 or 2026-12-17; F38, F44, F47, F50 to F52 and F54 were re-checked against the live pages on 2026-12-17).

Sources read on 2026-12-17: the three papers in full (PDFs, full text), and the two web pages as full raw HTML:

- McMahan, Holt, Sculley, Young, Ebner, Grady, Nie, Phillips, Davydov, Golovin, Chikkerur, Liu, Wattenberg, Hrafnkelsson, Boulos, Kubica, "Ad Click Prediction: a View from the Trenches", KDD 2013 (Google), PDF.
- Anil, Gadanho, Huang, Jacob, Li, Lin, Phillips, Pop, Regan, Shamir, Shivanna, Yan, "On the Factory Floor: ML Engineering for Industrial-Scale Ads Recommendation Models", arXiv 2209.05310, 12 September 2022 (Google; ORSUM workshop at ACM RecSys 2022).
- Badanidiyuru, Evdokimov, Krishnan, Li, Vonnegut, Wang, "Handling many conversions per click in modeling delayed feedback", arXiv 2101.02284, 6 January 2021 (Google Research and Google; listed by Google Research as ADKDD 2021).
- Wiesmann Rothuizen and Skut (Google software engineers), article on broad match, published on Think with Google, March 2023.
- Burdick (Google Ads), post on AI Max for Search campaigns, Google Ads blog, 6 May 2025.
- Google Ads Help pages behind F34 and F38 to F57 (Smart Bidding, Ad Rank, relevance and Ad Rank, conversion delay, broad match, keywordless targeting, AI Max uplift).

Found by search and not read: "Modeling labels for conversion value prediction" (Google Research, ADKDD 2021) and a survey of auto-bidding by Google authors (arXiv 2408.07685, 2024). Not searched for or not read: other Google research on matching, any Google paper on Performance Max or Demand Gen models, and any follow-up to the 2022 paper. No source is cited here for them.
