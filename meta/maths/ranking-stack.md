# The ranking stack: from millions of ads to one winner

Verified on: 2026-12-16 (new pages read that day; facts reused from the library were read from 30 November 2026 on) · Card M-06 · Tags: `[M]` Meta's pages, `[E]` Meta engineering and research, `[T]` cited textbook theory, `[I]` our own inference or arithmetic (full list in the [evidence tags](../README.md#evidence-tags)).

This page follows one chance to show an ad from the whole pool of ads to the single ad that is shown, using Meta's engineering posts, Meta researchers' papers and Meta's own pages: what each stage does, what each model predicts, and where those predictions go in the auction.

Every number in a worked example comes from a script ([`examples/ranking-stack.py`](examples/ranking-stack.py)), not from a person typing. Meta publishes few of the counts inside this pipeline, so most inputs are plain round numbers marked "illustrative input, not a benchmark": they show how the arithmetic behaves and are never typical values.

## 1. The question

1. How can a system choose among tens of millions of ads in a fraction of a second?
2. What are the stages, and what does each one predict?
3. What are GEM, Lattice, sequence learning and the other models Meta has named, and which of them actually runs when your ad is scored?
4. Where do the predictions enter the auction, and what do Meta's percentage gains mean for an advertiser?

## 2. The picture in plain words

**It works like hiring from a huge pile of applications.** You cannot interview every applicant. A quick screen throws most away, a second screen looks harder at the rest, and only a shortlist gets the long interview. Each screen is slower and better than the one before it, and sees fewer people.

**The catch is the screens themselves.** A good applicant rejected by the quick screen is never interviewed, however good they are. So a cheap screen has to agree with the expensive one about who is worth keeping. Meta calls this problem ranking consistency `[E]`, and two of the research papers read for this page are about reducing it `[I]`.

**The big models are mostly teachers.** The largest model Meta describes is too expensive to run while you wait for a page to load. It studies huge amounts of data and passes what it learns to smaller, faster models that do the scoring `[E]`.

Sources: F1–F3

## 3. Notation

| Symbol or term | Meaning | Unit | Source |
|---|---|---|---|
| Stage | One filter-and-score step. Retrieval, early-stage ranking, final ranking, then the auction | — | `[E]` |
| N | Ads eligible for one request | ads | `[I]` notation |
| K₁, K₂ | Ads left after retrieval, and after early-stage ranking | ads | `[I]` notation |
| c₁, c₂, c₃ | Computing cost of scoring one ad at retrieval, early stage, final stage | compute units per ad | `[I]` notation |
| FLOP | One floating-point arithmetic operation; "FLOPs" counts computing work | operations | `[I]` background definition |
| r | Estimated action rate: the predicted probability that this person takes the wanted action | 0 to 1 | `[M]` |
| q | Ad quality, the other term of total value | unit not published | `[M]` definition |
| b | Bid | see [auction-pacing](auction-pacing.md#3-notation) | `[M]` |
| TV | Total value = b × r + q | as b × r | `[M]` 2020 formula |
| CTR, CVR | Predicted (or observed) click-through rate and conversion rate | 0 to 1 | `[E]` |
| eCPM | The value of showing an ad, expressed per 1,000 impressions | currency per 1,000 | `[E]` |
| Calibration ratio | Predicted rate ÷ observed rate; 1.0 is best | no unit | `[E]` |
| Recall at k | Of the k ads the final stage would rank best, the share that survives the earlier cut | 0 to 100% | `[E]` idea, `[I]` wording |
| NE (normalised entropy) | A score of prediction error used by Meta's researchers; lower is better | no unit | `[E]` |
| Embedding | A list of numbers that stands for a person, an ad or an event so that a model can use it | — | `[I]` background definition |
| Distillation | Training a small "student" model to reproduce what a large "teacher" model learned | — | `[E]` |

Sources: F4–F10

## 4. The derivation

**What these sources can and cannot show.** A Meta engineering post or paper `[E]` shows what Meta built or tested. It is not a specification of what runs in Ads Manager today. Only Meta's Help Centre and business pages `[M]` speak about the product.

### 4.1 One request, four steps

**Step 1: who may be shown the ad.** Meta's system gathers the ads whose advertiser-chosen audience includes the person, and only those move towards the auction `[M]`. The next generation of Andromeda, Meta's retrieval engine, applies these targeting rules inside the retrieval step itself, as "index matching" `[E]`.

**Step 2: retrieval.** A fast first stage narrows tens of millions of eligible ads to a few thousand candidates `[E]`.

**Step 3: ranking.** Heavier models score the survivors. Meta's 2024 post says they predict value for people and for advertisers and determine the final set of ads shown `[E]`. A Meta research paper splits this step in two, an early stage with efficient models and a more expensive, more accurate final stage `[E]`.

**Step 4: the auction.** The ads that remain compete on total value, which combines the bid, the estimated action rate and ad quality; the highest total value wins, subject to a price floor `[M]`.

Two Meta pages written in general terms, a 2020 explainer and the Instagram Help Center, describe only steps 1 and 4: the audience the advertiser chose, then the auction `[M]`. That is a simpler description of the same system, not a contradiction `[I]`.

| Step | Job | What Meta says about size |
|---|---|---|
| Eligibility | Keep ads whose audience includes the person | Not given separately |
| Retrieval | Cheap scoring of the whole pool | In: "tens of millions". Out: "a few thousand" |
| Early-stage ranking | Better model, fewer ads | No count published for Meta's system |
| Final ranking and auction | Best models; total value; one winner per impression | No count published |

Sources: F4, F11–F17

**Worked example 1: the funnel.**

<!-- example:funnel -->
Inputs: the counts are illustrative input, not a benchmark. The first two are chosen inside Meta's words "tens of millions" and "a few thousand"; Meta publishes no count for the early-stage cut.

| Stage | Ads in | Ads out | Share that passes | Fewer ads than it received |
|---|---|---|---|---|
| Retrieval (Andromeda) | 20,000,000 | 4,000 | 0.02% | 5,000 times |
| Early-stage ranking | 4,000 | 400 | 10.00% | 10 times |
| Final ranking and auction | 400 | 1 | 0.25% | 400 times |

- Multiplying the three reductions gives 5,000 × 10 × 400 = 20,000,000, the size of the starting pool, so one ad in 20,000,000 is shown (0.000005%). `[I]`
- Of every 10,000 eligible ads, 2 get past retrieval. The other 9,998 are never scored by a ranking model. Meta does not say whether the bid plays any part in this first cut. `[I]`
- With these illustrative counts the second stage sees 5,000 times fewer ads than the first. Meta's own phrase is three orders of magnitude (about 1,000 times), so read the counts as a shape, not a measurement. `[I]`
<!-- /example:funnel -->

The counts in Meta's sources are not one tidy set, and they are not all about the same thing:

- The 2024 Andromeda post says retrieval narrows tens of millions of candidates to a few thousand and processes three orders of magnitude more ads than later stages `[E]`.
- Meta's 2026 newsroom page says "millions" in one place and "tens of millions" in another `[M]`.
- A Meta AI preprint writes of early-stage pools "potentially in the order of billions" and later pools of about 10,000 or even hundreds `[E]`. It describes a generic design, not a measured count for Meta's ads system `[I]`.
- Meta also runs a system that decides, request by request, how much computing to spend, including the number of ads ranked `[E]`. So do not expect one fixed width for each stage `[I]`.

Sources: F13, F15, F18–F21

**Step 5: why stages at all.** Scoring every ad with the best model would cost far more than the answer is worth. If c₁ < c₂ < c₃ are the costs of scoring one ad at each stage, the work for one request is `[I]`:

> cost = N × c₁ + K₁ × c₂ + K₂ × c₃

The first term is large because N is large, so c₁ must be tiny. The expensive c₃ is paid only K₂ times. Meta's posts give the same reasons in words: retrieval handles about a thousand times more ads than the stages after it under tight time limits, and a request must rank thousands of ads within a few hundred milliseconds, while the system as a whole processes millions of candidates a second `[E]`.

**Worked example 2: what the stages save (illustrative).**

<!-- example:cost -->
Inputs: the funnel counts above and compute units per ad of 1 (retrieval), 50 (early stage) and 1,000 (final stage); all are illustrative input, not a benchmark. `[I]`

| Design | Sum | Compute units per request | Times cheaper than one stage |
|---|---|---|---|
| One stage: the heavy model scores every ad | 20,000,000 × 1,000 | 20,000,000,000 | 1 |
| Two stages: cheap on all, heavy on the survivors | 20,000,000 × 1 + 4,000 × 1,000 | 24,000,000 | 833 |
| Three stages: cheap, then middle, then heavy | 20,000,000 × 1 + 4,000 × 50 + 400 × 1,000 | 20,600,000 | 971 |

- The work after retrieval falls from 4,000,000 units with two stages to 600,000 with three, 6.7 times less, because the heavy model runs on 400 ads instead of 4,000. `[I]`
<!-- /example:cost -->

The costs are invented to show the shape of the sum. What carries over is that a design is cheap only if the expensive model sees few ads, and that each extra stage moves work from an expensive model to a cheaper one `[I]`.

Sources: F18, F22, F23

**Worked example 3: how fast retrieval is.** Meta says the 2026 Andromeda pipeline scores every eligible ad at over 1 billion ads per second on one GPU server (a graphics processor, the chip used for this arithmetic), 100 times the 2024 system `[E]`.

<!-- example:time -->
Inputs: Meta's "over 1,000,000,000 ads per second" (2026); the pool sizes are illustrative input, not a benchmark, spread across "tens of millions". `[I]`

| Eligible ads in one request | Time to score them all (milliseconds, at most) |
|---|---|
| 10,000,000 | 10 |
| 20,000,000 | 20 |
| 50,000,000 | 50 |
| 90,000,000 | 90 |

- At a speed 100 times lower, 10,000,000 ads per second (what "a 100x lift" implies for the 2024 system), scoring 20,000,000 ads one by one would take 2 seconds. That is far too slow for a page that is loading. `[I]`
<!-- /example:time -->

The 2024 design did not score every ad: it organised ads into a layered index and looked only at the most relevant branches `[E]`. Meta's post also reports over 10 billion ads per second for one kernel (one piece of GPU code) measured on its own; that is not the speed of the whole pipeline `[E]`.

Sources: F24–F27

### 4.2 Stage 1: retrieval (Andromeda)

**What it is.** Andromeda is Meta's retrieval engine, the first stage of its ads recommendation system `[E]`.

**How it got here.**

- *2024 form.* A layered (hierarchical) index of ads trained together with the retrieval model, which Meta says is more precise than the common "two-tower" design (one network for the person, one for the ad, compared at the end). Model capacity rose 10,000 times. Meta reported +6% recall and +8% ads quality on selected Instagram and Facebook segments `[E]`.
- *2026 form.* Several specialised models of the person ("experts") replace a single one. For each candidate ad, a routing network picks the few most relevant experts. Meta says this comes close to ranking-level quality with about 300 times less computation than the 2024 retrieval model, and scores every eligible ad `[E]`.

**What it predicts.** The 2026 post says the result is a user–ad relevance score `[E]`. The posts read do not say what outcome that score was trained to predict, or whether the advertiser's bid has any part in it.

**Why the candidate pool is growing.** Meta says generative AI tools have helped advertisers make hundreds of millions of new ads, and that Advantage+ automation also enlarges the pool retrieval must search `[E]`.

**Results Meta reports.** A 2.4% rise in conversions on Facebook since 2025, and in Q3 2026 a tenfold rise in model complexity without more computing, adding 1.37% conversions on Facebook and 0.24% on Instagram Reels `[M]`. Meta says small retrieval improvements can drive large gains in advertiser value `[E]`; a likely reason is that every later stage works only with what retrieval passed on `[I]`.

Sources: F18, F24–F26, F28–F38

### 4.3 Stages 2 and 3: early and final ranking

**What the final stage predicts.** Value for people and value for advertisers `[E]`. In the terms of Meta's 2020 auction formula, the advertiser side is bid × estimated action rate and the people side sits with ad quality `[I]`.

**What an early stage predicts.** In a 2023 Meta paper, one early-stage model learns several of the final stage's outputs at once: ad clicks and ad quality events (such as people crossing an ad out) `[E]`. In an online test it reported higher click-through rate, conversion rate, total value and ads quality, without publishing the figures `[E]`.

**Why the two stages disagree.** They use different inputs and different model designs, because the early one must be much faster. Ads that the final stage would rank at the top can be ranked low early, and then they are gone. The paper calls this low ads recall `[E]`.

**Worked example 4: what an early cut can lose (illustrative).**

<!-- example:recall -->
Inputs: eight ads with scores in USD of total value per impression, illustrative input, not a benchmark. The final stage's own best 3 are A B C. `[I]`

| Ad | A | B | C | D | E | F | G | H |
|---|---|---|---|---|---|---|---|---|
| Final-stage score | 0.030 | 0.027 | 0.025 | 0.022 | 0.018 | 0.015 | 0.012 | 0.010 |
| Early-stage score | 0.019 | 0.028 | 0.016 | 0.024 | 0.026 | 0.011 | 0.009 | 0.013 |

| Ads kept by the early stage | Which (early order) | Recall of the final stage's best 3 | Ad the final stage picks | Its total value | Short of the best ad by |
|---|---|---|---|---|---|
| 3 | B E D | 33.3% | B | 0.027 | 10.0% |
| 4 | B E D A | 66.7% | A | 0.030 | 0.0% |
| 5 | B E D A C | 100.0% | A | 0.030 | 0.0% |
<!-- /example:recall -->

With room for only three ads, the early stage drops the best one and the final stage picks the second best. Keeping one more ad recovers it. A wider cut costs more final-stage work: the same trade as in worked example 2 `[I]`.

Sources: F1, F4, F6, F15, F39

**A second trap: the winner of a noisy contest is over-estimated.** A Meta AI preprint explains that picking the top ads by predicted score tends to pick those the model over-estimates, even when the model is right on average. In the paper's simulation the first-stage model over-predicts on the ads it selects, while the second-stage model is well calibrated `[E]`.

**Worked example 5: why that happens (illustrative).**

<!-- example:selection -->
Inputs: illustrative input, not a benchmark. Every ad's true action rate is 1.0%; each prediction is 0.8%, 1.0% or 1.2% with equal chance, so it is right on average. The system picks the highest prediction. `[I]`

| Ads to choose from | Predicted rate of the chosen ad (average) | Its true rate | Over-estimate |
|---|---|---|---|
| 1 | 1.000% | 1.000% | 0.0% |
| 3 | 1.133% | 1.000% | 13.3% |
| 10 | 1.197% | 1.000% | 19.7% |
| 100 | 1.200% | 1.000% | 20.0% |
<!-- /example:selection -->

The average prediction is correct for any one ad. But the chosen ad is chosen *because* its prediction came out high, so chosen ads carry mostly upward errors. The more candidates, the closer the chosen ad's prediction gets to the largest possible error `[I]`. This matters because a predicted rate is multiplied by the bid in the auction: see [auction-pacing, step 5](auction-pacing.md#41-total-value-and-the-winner).

Sources: F40

**A third trap: the early model is trained on the wrong population.** Models are usually trained on ads that were shown, a very small share of what an early-stage model has to score, and Meta's researchers say this gap often hurts live performance. Their method lets later, stronger models teach earlier ones, including on ads that were never shown `[E]`.

**Worked example 6: what their calibration figures mean.** Calibration ratio = predicted rate ÷ observed rate, so 1.27 means predictions 27% too high `[I]`.

<!-- example:distil -->
Inputs: the paper's calibration ratios; the scale of 1,000 true actions is illustrative input, not a benchmark. `[I]`

| Where it is measured | Ratio before | Predicted per 1,000 true actions before | Ratio after | Predicted per 1,000 true actions after |
|---|---|---|---|---|
| Candidates that were not shown | 1.27 | 1,270 | 1.12 | 1,120 |
| Ads that were shown | 1.01 | 1,010 | 1.03 | 1,030 |

- On candidates that were not shown, the over-prediction fell from 27% to 12%, a cut of 56%. On shown ads it rose slightly, from 1% to 3%. `[I]`
<!-- /example:distil -->

This is one offline test in one paper, not a production result. The paper reports that it was deployed but gives no online figures `[E]`.

Sources: F2, F9

### 4.4 The models behind the ranking: what each one predicts

Meta names several models. They are not all stages: some are teachers, some are ways of organising models, and some describe the person rather than score an ad.

| Model | What it is for | What it predicts or produces | Runs while your ad is being scored? | Sources |
|---|---|---|---|---|
| GEM | A very large "foundation" model that improves the smaller ad models | Click-through rate across surfaces and conversion rate across major goals, predicted jointly; passes what it learns to hundreds of smaller models | Not inside the live request. Its results can be computed ahead and delivered in time | F3, F10, F41, F42 |
| Lattice | One architecture across goals, apps and attribution windows, instead of many separate models | In a deployment test, CTR and CVR predictions for (user, ad) pairs; one output per attribution window in training | Yes, in the deployment the paper describes | F43–F45 |
| Sequence learning | Reads the order of what a person did | A summary of the person's history, matched against the ad being scored; not a separate score | Partly: long histories are read ahead of time, a lighter model runs at request time | F46–F48 |
| Adaptive Ranking Model | Sends each request to a model of matching complexity | The same ranking job with a model that fits the request; no new kind of prediction is described | Yes (Instagram since Q4 2025) | F49 |
| GenRecs | Uses large language models to understand ads | Semantic "tokens" for each ad; in retrieval, a description of the ad a person is likely to want | In retrieval on Facebook Feed; it adds to Andromeda | F50, F51 |

#### GEM: the teacher

*Plain words.* A very large model that studies behaviour across ads and organic content, and hands its lessons to the models that do the live scoring.

GEM's 2025 post says it works across awareness, engagement and conversion, optimising for both people and advertisers `[E]`. Its inputs are two groups: ordered histories of activity, and everything else (such as age, location, ad format and a representation of the creative) `[E]`. The 2026 version is one central model, trained on data from all Meta's ad platforms across dozens of surfaces and goals, that jointly predicts CTR and CVR. What it learns from plentiful click data helps the sparse conversion predictions `[E]`.

*How its knowledge gets to the live models.* The 2025 and 2026 posts describe three ways:

1. **Distillation.** The small model is trained to reproduce the large one's outputs, with an adjustment for the newest real results `[E]`.
2. **Passing representations.** GEM's internal summaries and long history are stored for the smaller models, which Meta says doubles the transfer on top of distillation, at no extra computing or delay `[E]`.
3. **Precomputing.** While ranking is narrowing a live request to its top candidates, GEM scores those user–ad pairs in background jobs and delivers the result in time for the serving models. Running GEM inside the request itself is described as not affordable `[E]`.

An earlier statement, on the Q4 2025 earnings call (read as a third-party transcript), said GEM is not used directly at serving time `[E]`. The 2026 post adds the third route: GEM's outputs can now reach a live request, though GEM still does not run inside it `[I]`.

Sources: F3, F10, F41, F42, F52–F57

#### Lattice: fewer, shared models

*Plain words.* Rather than one model for every goal and every app, models share what they learn.

Meta describes Lattice as one ranking system that learns across advertiser goals and apps `[M]`. In the paper, datasets from different areas and attribution windows are merged into a small set of "portfolios", and one model serves several of them `[E]`. Because a conversion can arrive days after the ad, the model has one output "head" per attribution window; the longer window is the one used when serving, and the shorter ones supply fresher training signal `[E]`. In the deployment test, the highest-ranked (user, ad) pairs were shown based on the CTR and CVR predictions "and other factors"; the paper publishes no scoring formula `[E]`.

Meta's announcement gives ad quality up "almost 12%" and ad conversions up to 6%; the paper gives 11.5% and up to 6%, against a system with one model per isolated portfolio `[M]` `[E]`.

Sources: F43–F45, F58–F60

#### Sequence learning: the order of events

*Plain words.* "Booked a ski trip, then looked at boots" says more than a list of things someone once did.

Earlier systems summarised a person into thousands of hand-built counts, which loses the order of events `[E]`. The newer design reads the events themselves. A transformer (the model design behind language models) turns the sequence into a small set of embeddings chosen with the ad being ranked in mind `[E]`. To keep it fast, Meta splits it in two: a large model reads long histories ahead of time and caches a summary of each person, and a lighter model at request time combines that summary with fresh signals and the ad `[E]`. Its 2026 post reports a combined lift from this and other model work of 6% conversions on Instagram, 3% on Facebook and 3.5% ad clicks on Facebook, not separated by cause `[E]`.

Sources: F23, F46, F47, F61–F63

**Longer history.** *Plain words.* A model that reads only your last few weeks forgets what you shop for once a year. Meta's post of December 2026 describes Long Memory Search: instead of keeping only the last N events or days, it treats a person's history like a set of documents to search and, for each ad request, picks a few past signals that are relevant and different from one another; these feed ranking models as extra inputs and extra training data, and the indexing is done before the request arrives `[E]`. Meta reports a 1% lift in click-through rate on Facebook Feed and Reels and a 1.2% lift in conversion rate, using 5–10 times less compute than simply reading a longer history, in production since 2025 `[E]`.

Sources: F48, F64, F65

#### The Adaptive Ranking Model and GenRecs

**Adaptive Ranking Model.** Not every request needs the biggest model, so the system sends each request to a model whose complexity suits it, and computes the person's signals once per request instead of once per ad. Meta reports +3% ad conversions and +5% click-through rate since its Instagram launch in Q4 2025, for targeted users `[E]`.

**GenRecs.** Large language models read each ad's text and images and describe it in "semantic tokens", so that a new ad can be related to ads the system already knows well. In generative retrieval the model produces the description of the ad a person would want, then finds the closest real ones; it adds to Andromeda `[M]`. Meta says today's systems answer how likely a person is to click or convert on a given ad, and GenRecs improves those predictions `[M]`.

Sources: F49–F51, F66

### 4.5 Where the predictions enter total value

The auction scores each candidate with total value. The formula, its units and what is left unsaid are derived once, in [the auction page](auction-pacing.md#41-total-value-and-the-winner):

> total value = (bid × estimated action rate) + ad quality

What the ranking stack does is supply the two predicted terms. The estimated action rate is predicted from the outcome the advertiser chose, using activity on and off Meta, the ad's content, time of day and past interactions `[M]`. Ad quality comes from feedback from people and checks for low-quality traits, also predicted by models `[M]`. In plain words, Meta says its models retrieve, rank and recommend an ad using things such as where a person may be in their shopping journey, how willing they are to convert, what the ad contains and how earlier buyers experienced the purchase `[M]`.

How the named models map onto the two terms is **not published**. A reasonable reading is that click and conversion predictions (GEM, Lattice and the models they feed) help build r, and predictions of quality events feed q `[I]`. A Meta preprint says as much in general terms: the value of showing an ad is in reality built from several models `[E]`.

One thing does follow from the formula. Because r is multiplied by the bid, a prediction that is off by some percentage moves the advertiser value by the same percentage; this is why calibration matters and why the two selection traps in 4.3 matter `[I]`.

Sources: F6, F7, F67–F69

### 4.6 Reading Meta's percentages

Meta's gains are the company's own results from its own tests `[M]`, and most come without a stated baseline or method `[I]`. They are not forecasts for your account.

**Worked example 7: the same figures in counts.**

<!-- example:gains -->
Inputs: Meta's percentages; a starting count of 10,000 conversions that is illustrative input, not a benchmark. Meta states the figures for whole surfaces or for "targeted users", not for one account. `[I]`

| System | Where Meta says it applies | Meta's figure (conversions) | 10,000 conversions would become | Cost per result at the same spend |
|---|---|---|---|---|
| Andromeda | Facebook, since 2025 | +2.40% | 10,240 | −2.34% |
| Andromeda | Facebook, Q3 2026 | +1.37% | 10,137 | −1.35% |
| GEM | Facebook, targeted users, past year | +5.80% | 10,580 | −5.48% |
| GEM | Instagram, targeted users, past year | +4.10% | 10,410 | −3.94% |
| Sequence learning, low end | select segments, 2024 | +2.00% | 10,200 | −1.96% |
| Sequence learning, high end | select segments, 2024 | +4.00% | 10,400 | −3.85% |
| Lattice ("up to") | 2025 announcement | +6.00% | 10,600 | −5.66% |
| Adaptive Ranking Model | Instagram, targeted users | +3.00% | 10,300 | −2.91% |
| GenRecs Tokenization with GEM and Adaptive Ranking | across surfaces | +0.35% | 10,035 | −0.35% |

- A percentage of a rate is not percentage points. A click-through rate of 1.00% (illustrative input, not a benchmark) raised by 5% is 1.05%, not 6.00%. `[I]`
- Adding three of the figures gives 2.4% + 5.8% + 3.0% = 11.2%; compounding them gives 1.024 × 1.058 × 1.030 − 1 = 11.59%. Neither is a forecast: the three have different periods, surfaces and user groups, and they may overlap. `[I]`
- On an ad set with 100 conversions, +2.4% is 2.4 conversions, while the random spread of a count of 100 is about 10 (its square root). The gain is as large as that spread only at about 1,736 conversions. `[I]`
<!-- /example:gains -->

The last point is standard statistics: a count of n rare events varies by about the square root of n `[T]`. The learning-phase page works this through: see [learning-phase-stats](learning-phase-stats.md). A change of a few percent cannot be told apart from ordinary noise on a small ad set `[I]`.

Sources: F37, F49, F59, F70–F75

## 5. What is stated, what is standard theory, what is not stated

**Meta states about the product `[M]`:**

- The auction combines bid, estimated action rate and ad quality; the highest total value wins.
- Andromeda, GEM, Lattice and sequence learning are part of ads ranking; ranking improvements reach ads automatically, with no setting to switch on.
- Gains depend on the outcome you optimise for, the data you share (including how you measure) and how much optimisation you leave to the models.
- Meta's figures for each system, as listed above.

**Meta's engineers and researchers describe `[E]`:**

- The retrieval-then-ranking design, and in research an early and a final ranking stage.
- What particular models predict (CTR, CVR, clicks, quality events), and how knowledge moves from large models to small ones.
- The failure modes: ranking inconsistency, over-estimation of selected ads, training on shown ads only.

**Standard theory `[T]`:** the spread of a count of rare events is about its square root.

**Not stated in what we read:**

- How many ads pass from retrieval to each later stage, and whether an early ranking stage sits in today's ads system as the 2023 paper describes it.
- What Andromeda's relevance score is trained to predict, and whether the bid or estimated value enters retrieval.
- Which named model produces the estimated action rate or ad quality for a given campaign.
- The formula that turns predictions into the ranking score at each stage.
- Independent measurements of any of Meta's percentage gains.
- A way to see any of this in Ads Manager, or to choose a model.

Sources: F4, F16, F17, F39, F40, F70, F75–F79

## 6. What this means in practice (only where Meta says so)

- **You do not switch anything on.** Meta says the ranking improvements apply to your ads automatically: no setting, no new campaign type, no migration `[M]`.
- **Optimise for the outcome you want**, not a stand-in, send back the value of conversions where you can, and choose how results are measured `[M]`. These choices set what the estimated action rate predicts and what counts as value `[I]`.
- **Share good data.** Meta says how much you gain depends on the data shared, including measurement `[M]`. See [02-signals](../02-signals.md).
- **Supply creative variety and let Meta's automation work together.** Meta advises adopting Advantage+ as a whole rather than piece by piece, and supplying more creative variety `[M]`. With Andromeda, it says, more of your ads, variations and products are considered for each person `[M]`. This is Meta's advice about its own product; it gives no number of ads to run `[I]`.
- **New ads and products.** Meta says GenRecs lets them start performing sooner, by relating them to similar ads and products it already knows `[M]`.
- **Long buying cycles.** Meta says reading longer history lets ad opportunities line up with consideration cycles that do not fit a recent window, such as seasonal ones `[E]`.
- **Few conversions.** Meta says campaigns with few conversions benefit from what GEM learns from other click data `[M]`.
- **Look after the whole experience.** Ad quality covers what happens after the click; Meta lists shipping speed, support, product quality and checkout friction among things to review `[M]`.

What does **not** follow: that you should change account structure "for Andromeda", or that any figure above is what your account will gain `[I]`.

Sources: F65, F77, F78, F80–F87

## 7. Related modules

- [01-system-model](../01-system-model.md): the whole chain including eligibility, pacing and the learning phase (section 2.8 is the short version of this page).
- [auction-pacing](auction-pacing.md): total value, what the winner pays, and pacing.
- [learning-phase-stats](learning-phase-stats.md): what about 50 results in 7 days means statistically.
- [bid-strategy-maths](bid-strategy-maths.md): how a bid strategy chooses the bid that enters total value.
- [02-signals](../02-signals.md) and [06-creative](../06-creative.md): the data and the ads the models learn from.
- [14-glossary](../14-glossary.md): retrieval, ranking, total value, estimated action rate, foundation model.

## 8. Sources

Each section above ends with a `Sources:` line; its F numbers resolve through `meta/research/source-maps/maths-ranking-stack.json`. New facts for this page have fact IDs starting `m06-20261216-`.

External works read for this page (all public):

- Meta business news, "How Meta's ads system matches your ad to the right person" and "Inside the three new AI innovations in ads ranking" (both 2026-10-28), and the March 2025 announcement of four ads-ranking innovations; the Instagram Help Center page "How Instagram ads use machine learning".
- Engineering at Meta posts: sequence learning (2024-11-19), Andromeda (2024-12-02 and 2026-10-28), GEM (2025-11-10 and 2026-10-13), the Adaptive Ranking Model (2026-03-31), multi-stage sequence modelling (2026-08-05), Intelligent Delivery (2026-11-11) and Long Memory Search (2026-12-04).
- X. Wang, Q. Jin, S. Huang and co-authors (Meta), "Towards the Better Ranking Consistency: A Multi-task Learning Framework for Early Stage Ads Ranking", AdKDD 2023 workshop, arXiv 2307.11096.
- Meta AI authors, "A Unified Knowledge-Distillation and Semi-Supervised Learning Framework to Improve Industrial Ads Delivery Systems", arXiv 2502.06834 (preprint).
- Meta AI authors, "Meta Lattice: Model Space Redesign for Cost-Effective Industry-Scale Ads Recommendations", arXiv 2512.09200.
- The fourth-quarter 2025 earnings-call statement on GEM, and, for the square-root rule, the NIST/SEMATECH e-Handbook entry on the Poisson distribution.
