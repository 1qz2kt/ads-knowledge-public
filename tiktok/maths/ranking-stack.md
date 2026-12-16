# Retrieval and ranking in ByteDance research: what the papers report

Verified on: 2026-12-17 (the papers below were read that day from their public arXiv pages; facts added for this page have ids starting `t13`) · Card T-13 · Tags: `[M]` TikTok's own pages, `[E]` ByteDance research papers (each names the system the paper itself names), `[I]` our own inference or arithmetic (full list in the [evidence tags](../README.md#evidence-tags)). Every number in a worked example is computed by [`examples/ranking-stack.py`](examples/ranking-stack.py), and its `--check` fails if the page and the script disagree.

This page reports what fifteen research papers by ByteDance authors say about **retrieving** candidates and **ranking** them in recommendation and advertising systems. It is the TikTok counterpart of [Meta's ranking-stack page](../../meta/maths/ranking-stack.md), with one large difference: **Meta describes its own ads system, and ByteDance's papers mostly do not describe TikTok's.** Only one paper (about bidding, not ranking) names the TikTok advertising platform as a tested system; one more names "TikTok Search" once (section 4.1). The others name Douyin (the Chinese app), Douyin Ads, Douyin Search, other ByteDance products, or no product at all. Each paper is therefore tagged `[E]` with its own system named, and **no paper is presented here as how TikTok ads behave**. Where a paper might suggest something about TikTok ads, the sentence is marked `[I]`, our reasoning. TikTok's help pages say very little about how ads are ranked ([module 01](../01-system-model.md#21-how-the-tiktok-auction-works)), and nothing on them confirms any of these designs `[M]`.

Papers report results of their own tests on their own systems. They show what ByteDance built and tested, not what any advertiser will see.

## 1. The question

1. What do ByteDance's papers say about the steps between "millions of ads or videos" and "the one shown", and what each step does?
2. Which of those papers are about ads, which are about organic recommendation or search, and which system does each one name?
3. What results do the papers report for retrieval and ranking, and how should a beginner read figures such as a small AUC gain or an ADVV percentage?
4. What does this tell us about TikTok ads, and what does it not?

## 2. The picture in plain words

**Think of choosing a film for one evening from a giant library (our analogy `[I]`, with the stages as the papers describe them for the systems they name).** You cannot watch trailers for everything. A quick filter narrows the library to a few hundred titles (retrieval). A more careful judge then ranks those few hundred by how much you will like each (ranking). The last step picks one. Papers from ByteDance describe versions of the first two steps, each for the system the paper names `[E]`. For ads there is a third consideration, the money: an advertising system also has to weigh what an advertiser is willing to pay `[I]`.

**Two things set the quality of the pick.** The filter must not throw away the best title, and the judge must predict well. Most ByteDance ranking papers are about the second: making the judging model bigger and smarter while keeping it fast enough to run in a few milliseconds per request `[E]`. The retrieval papers are about the first: finding good candidates among a very large pool without scanning all of it `[E]`.

**Where the papers come from matters.** A paper on Douyin Search tells you what its authors tested in Douyin Search. It does not tell you what TikTok's ad auction does. The sections below keep that line visible.

Sources: F10, F24, F26, F33, F72, F76

## 3. Notation and terms

| Term | Meaning | Unit | Source |
|---|---|---|---|
| Retrieval (candidate generation) | The first stage: cheaply pick a manageable set of candidates from a very large pool | — | `[E]` |
| Ranking | A later stage: a heavier model scores each candidate, usually by predicting an outcome such as a click or a purchase | — | `[E]` |
| CTR, CVR | Predicted click-through rate and conversion rate | 0 to 1 | `[E]` |
| AUC | Area under the ROC curve: the chance that the model scores a random positive example above a random negative one. 0.5 is a coin flip, 1.0 is perfect | 0.5 to 1 | `[E]` (the SUMMA paper's definition) |
| Relative AUC gain, as the ADS paper measures it | The change in AUC measured above 0.5, as a percentage of the old AUC minus 0.5 | % | `[E]` |
| A/B test | Two groups of users get two versions of the system and a result is compared | — | `[K]` background |
| ADVV | "Advertiser Value", an ads metric the papers name and do not define further | not given | `[E]` |
| ADSS | An ads metric the GEAR paper calls "Advertiser Score" and the TokenMixer-Large paper "Advertiser Satisfaction Score"; neither defines it further | not given | `[E]` |
| CPM | Revenue (or cost) per thousand impressions; the ADS paper reports it as a test metric | currency | `[E]` |
| secpm | A revenue-based metric from the ranking stage, used by GEAR to weight training examples | not given | `[E]` |
| Embedding | A list of numbers that stands for a person, an ad or an item so that a model can use it | — | `[K]` background |
| Parameters, FLOPs, MFU | Model size; arithmetic operations per request; the share of a chip's peak arithmetic speed actually used | count; operations; % | `[E]` (the RankMixer paper) |
| Latency | Time a model takes to answer one request | ms | `[E]` |

Sources: F18, F20, F27, F30, F39, F43, F109

## 4. What the papers report

### 4.1 What these sources can and cannot show

A research paper `[E]` shows what its authors built and tested, in the system the paper names. It is not a specification of what runs in Ads Manager today. For TikTok, the advertiser-facing pages `[M]` say that actual results depend on real-time auction dynamics, campaign settings and user behaviour, and that with oCPM the bid is the price per thousand impressions, aimed at people likely to take the target action. They give no ranking formula. See the [module on delivery](../01-system-model.md#21-how-the-tiktok-auction-works).

| Paper (venue, year) | System the paper names | Ads or not | Stage |
|---|---|---|---|
| Monolith (ORSUM workshop at RecSys 2022) | BytePlus Recommend; one live test on "one of our Ads model[s] in production", platform not named | Both | Training of ranking models |
| Deep Retrieval (preprint, arXiv 2020, second version 2021) | An unnamed short-video platform | Organic | Retrieval |
| Adaptive Domain Scaling (SIGIR 2025) | Douyin Advertisement Platform and Douyin E-commerce | Ads and e-commerce | Ranking |
| GEAR, generative ad retrieval (preprint 2026) | Douyin Ads platform | Ads | Retrieval |
| RankMixer (preprint 2025) | Douyin feed recommendation; one advertising result | Organic, one ads result | Ranking |
| TokenMixer-Large (preprint 2026) | Douyin feed advertising, e-commerce, live streaming | Ads and others | Ranking |
| SUMMA (CIKM 2025) | The authors' own search-advertising system on a short-video platform | Ads (search ads) | Features for retrieval and relevance ranking |
| UG-Sep, "Compute Only Once" (preprint 2026) | Douyin and Hongguo feeds; Chuanshanjia Ads; Qianchuan Ads | Both | Ranking (serving cost) |
| MixFormer (KDD 2026) | Douyin and Douyin Lite feed recommendation | Organic | Ranking |
| Make It Long, Keep It Fast (WWW 2026) | Douyin and Douyin Lite recommendation | Organic | Ranking |
| Streaming vector quantization retriever (preprint 2025) | Douyin and Douyin Lite video recommendation | Organic | Retrieval |
| MDL (preprint 2026) | Douyin Search | Organic | Ranking |
| LEMUR (preprint 2025) | Douyin Search; one offline Douyin Ads figure; "TikTok Search" named once | Organic, one ads figure | Ranking |
| Large Memory Network (WWW 2025 Companion) | Douyin E-Commerce Search | Not stated to be ads | Ranking |
| Lightweight MPC bidding (AdKDD 2026) | TikTok advertising platform, brand auction ads | Ads | Bidding, not retrieval or ranking |

`[E]` Only the last row names the TikTok advertising platform as the system tested. Two others use the word "TikTok" in passing. SUMMA lists Douyin and TikTok among example short-video platforms. LEMUR's discussion reports an online A/B gain of about 0.843% in query change rate (lower is better) "in the TikTok Search scenario", while its abstract and its online-test section give the same 0.843% for Douyin Search; the paper does not say which is right `[E]`. We read it as a Douyin Search result and as no TikTok result, and we do not read SUMMA as one either `[I]`.

Sources: F5, F6, F11, F15, F17, F24, F35, F36, F43, F46, F55, F56, F61, F67, F71, F79, F85, F89, F91, F101, F105, F106

### 4.2 Why there are stages

Scoring everything with the best model is too slow. The papers describe the stages that follow from that.

- **Retrieval first.** SUMMA describes retrieval as the first stage of its search-ad system, filtering candidate ads from massive inventories `[E]`. Deep Retrieval's authors use their method as one of several candidate-generation sources feeding a fine-ranking stage `[E]`. The streaming-VQ paper says hundreds of retrievers were already deployed in the retrieval stage of Douyin's recommendation `[E]`.
- **A heavier ranking model scores what is left.** MixFormer's authors describe their model as used at the ranking stage, where many candidate items are scored per request `[E]`. GEAR's retrieval ends by sorting the ads under each generated token sequence by a rerank score and cutting each sequence to a limit, so that the candidates stay diverse `[E]`.
- **The stages are connected by revenue signals.** GEAR weights its training examples by "secpm", described as a revenue-based metric from the ranking stage `[E]`. That is the one place in these papers where a retrieval model is shaped by a later stage's money signal `[E]`. Whether TikTok's retrieval does the same is not stated `[I]`.

**Worked example 1: why the stages save work (illustrative).** Cost is the number of ads each stage scores times its cost per ad. No paper gives these counts or costs; the inputs are illustrative input, not a benchmark `[I]`: <!--c:pool-->20,000,000<!--/c--> ads in; <!--c:k1-->4,000<!--/c--> left after retrieval; <!--c:k2-->400<!--/c--> left after an early ranking stage; compute units per ad of 1, 50 and 1,000.

<!--table:cost-->
| Design | Sum | Compute units per request | Times cheaper than one stage |
|---|---|---|---|
| One stage: the heaviest model scores every ad | 20,000,000 × 1,000 | 20,000,000,000 | 1 |
| Two stages: cheap on all, heavy on the survivors | 20,000,000 × 1 + 4,000 × 1,000 | 24,000,000 | 833 |
| Three stages: cheap, then middle, then heavy | 20,000,000 × 1 + 4,000 × 50 + 400 × 1,000 | 20,600,000 | 971 |
<!--/table-->

- Each cut shrinks the pool by <!--c:cut1-->5,000<!--/c--> times, then <!--c:cut2-->10<!--/c--> times, then <!--c:cut3-->400<!--/c--> times. One ad in 20,000,000 is shown (<!--c:share_out-->0.000005%<!--/c-->). `[I]`
- The work after retrieval falls from <!--c:after2-->4,000,000<!--/c--> units with two stages to <!--c:after3-->600,000<!--/c--> with three, <!--c:after_ratio-->6.7<!--/c--> times less, because the heavy model runs on fewer ads. `[I]`
- The costs are invented to show the shape of the sum. What carries over is that a design is cheap only if the expensive model sees few ads `[I]`. The papers give no counts for how many ads pass each stage in any ByteDance ads system `[I]`. The one published stage ratio is for organic Douyin recommendation, not ads: the streaming-VQ paper says retrieval there selects thousands of candidates from billions of items, while the later stages shrink the candidate scale by about 10 times `[E]`. That is the same order as the 10 times cut between the second and third stages above, which is a coincidence of our illustrative input `[I]`.

Sources: F10, F28, F47, F65, F77, F110

### 4.3 Retrieval

**Deep Retrieval (an unnamed short-video platform, organic) `[E]`.** The paper encodes items into a learned discrete structure instead of searching vectors for nearest neighbours. On two public datasets it reaches almost the same accuracy as brute-force search, and it is 4 times faster than brute force on one of them. In a live A/B test its baseline was a tuned FFM embedding model followed by HNSW nearest-neighbour search, and it beat that baseline on video finish rate (+3.0%), app view time (+0.87%) and second-day retention (+0.036%), all described as statistically significant. The paper names no product, never mentions ads, and gives no traffic share or test length.

**Streaming vector quantization (Douyin and Douyin Lite video recommendation, organic) `[E]`.** The problem here is the index: older Douyin index builds took hours with a billion-size corpus, and the model update period equals the model dump period of 5 to 10 minutes. The paper's retriever assigns items to the index in real time rather than rebuilding it, and it reports that it replaced all major retrievers in Douyin and Douyin Lite.

**GEAR, generative end-to-end ad retrieval (Douyin Ads platform) `[E]`.** This is the one retrieval paper about ads. A generator produces token sequences that stand for ads, and one framework trains the item tokenizer, the generator and the reranker together. It runs as an extra retrieval channel next to the existing systems, not instead of them, and the paper says it serves hundreds of millions of daily active users on Douyin Ads. In a 7-day A/B test with 5% of traffic per treatment group, the paper reports against the production system without the extra channel ADSS +0.563% and ADVV +0.658%, and a +1.46% gain in cold-start activation (the share of new advertisers reaching a preset traffic threshold in a time window). It does not state how many candidates it returns, or its latency.

**SUMMA (search ads on a short-video platform the paper does not name) `[E]`.** SUMMA is not a retrieval model. It is a multimodal language model that writes text summaries of video ads, and those summaries feed the retrieval and relevance-ranking stages. Summaries are cached so that downstream models fetch them without extra latency. In a 14-day A/B test on 10% of search-ad traffic, the paper reports a statistically significant 1.5% increase in advertising revenue.

**Worked example 2: what the offline figures mean (published inputs).** The table turns the papers' own before-and-after numbers into one change each. Ratios and relative changes are our arithmetic `[I]`.

<!--table:speed-->
| Paper | Quantity | Before or baseline | After | Change we compute |
|---|---|---|---|---|
| Deep Retrieval | Time per instance, Amazon Books (public data) | 1.064 ms brute force | 0.266 ms | 4.0 times faster |
| SUMMA | Hit@10 (offline test set) | 4.6% embedding baseline | 6.5% | +41.3% relative |
| SUMMA | Hit@100 (offline test set) | 18.0% embedding baseline | 22.0% | +22.2% relative |
| SUMMA | Relevance AUC (offline test set) | 0.90 embedding baseline | 0.96 | +6.7% relative |
| UG-Sep | Serving latency, Hongguo feed (offline) | 100% of its old latency | 88.5% | 11.5% lower |
| UG-Sep | Serving latency, Chuanshanjia Ads (offline) | 100% of its old latency | 87.3% | 12.7% lower |
| UG-Sep | Serving latency, Qianchuan Ads (offline) | 100% of its old latency | 78.0% | 22.0% lower |
<!--/table-->

- The Deep Retrieval speed-up is measured on a public dataset, not in the live platform `[E]`.
- SUMMA's online revenue figure is <!--c:summa_rev-->1.5%<!--/c-->. Its Table 8 lists +0.5% for the retrieval task and +1.0% for relevance ranking, which add to <!--c:summa_sum-->1.5%<!--/c-->; the paper does not say how the rows combine, so the match is our arithmetic only `[I]`.
- The UG-Sep rows are serving latency, not revenue. The same paper reports that its online A/B tests on Douyin recommendation and Chuanshanjia Ads found no statistically significant change either way `[E]`.

Sources: F7–F14, F24–F32, F46–F52, F57–F59, F71–F77

### 4.4 Ranking

**What a ranking paper predicts.** The Adaptive Domain Scaling (ADS) paper says it focuses on the ranking model, framed as predicting a binary outcome such as click-through rate `[E]`. Its Douyin Ads offline data is a conversion-rate (CVR) task with 1.73 billion samples from 87 days `[E]`. The papers publish no scoring formula that combines predictions with bids `[I]`.

**The ads results.**

- *ADS (Douyin Advertisement Platform, SIGIR 2025).* A personalised way to represent a user's behaviour sequence in different scenarios. Offline relative AUC gains of <!--c:rel_din-->0.20%<!--/c-->, <!--c:rel_mha-->0.12%<!--/c--> and <!--c:rel_can-->0.14%<!--/c--> over the second-best compared method, in groups built on three backbones (DIN, MHA, CAN); in a 7-day online A/B test (2 to 8 November 2023, 74,079,729 Douyin app users), CPM +0.52% and ADVV +1.00%. By domain, short-video CPM rose 1.01% and ADVV 1.66%, and live-stream CPM 0.39% and ADVV 0.84%. The paper says a 0.5% change in ADVV or CPM counts as significant in this high-traffic scenario with a strong baseline; that is the paper's threshold for its own system, not a rule for other systems. Training time rose from 41.3 to 42.8 hours (<!--c:ads_train-->+3.6%<!--/c-->) on 64 Nvidia A100 chips and online latency stayed at 30 ms `[E]`.
- *RankMixer (Douyin feed recommendation, with one advertising result).* A ranking model built to use modern chips well. For the advertising scenario the paper reports that replacing the dense part of a 16M-parameter DLRM+DCN baseline with RankMixer-1B improved AUC by 0.7% (Table 5: +0.73%) and ADVV by +3.90%; it gives no traffic share or test length for the ads test. In Douyin feed ranking it was launched to full traffic, with active days up 0.3% and in-app duration up 1.08%, observed over 8 months `[E]`.
- *TokenMixer-Large (Douyin feed advertising, e-commerce and live streaming).* A deeper design of the RankMixer idea, scaled to 7 billion parameters on online traffic. Reported online gains: ADSS +2.0% in advertising (Table 7 also lists AUC +0.35%), orders +1.66% and GMV +2.98% in e-commerce, revenue +1.4% in live streaming. The advertising backbone reached 60% MFU. The paper gives no traffic share or test length `[E]`.
- *UG-Sep (Chuanshanjia Ads, Qianchuan Ads, Douyin and Hongguo feeds).* Keeps part of the model's tokens purely on the user side so that their work is done once and reused across the candidate ads. Its abstract reports "up to 20%" lower inference latency with no adverse change in online user experience or commercial metrics, while its offline latency table gives 22.0% for Qianchuan Ads; the paper does not reconcile the two. The latency figures are offline measurements, and its online tests found no significant change either way. Absolute AUC values are not given `[E]`.
- *Monolith (BytePlus Recommend; one live test on an unnamed ads model).* A training system, not a model: the model keeps training after deployment, sparse parameters are pushed to serving at minute-level intervals and dense ones at day level, and production models are several terabytes. A 7-day A/B test on "one of our Ads model[s] in production" reports online training beating batch training on online-serving AUC by between 14.028% and 18.081% a day. The metric is AUC, not clicks or revenue, and the platform is not named. The paper gives no traffic share and does not define this AUC improvement, and its size is unlike the 0.1% to 1% gains elsewhere on this page, so do not compare them `[E]` `[I]`.

**The organic and search ranking papers.** MixFormer (Douyin and Douyin Lite feeds), Make It Long, Keep It Fast (Douyin and Douyin Lite), MDL (Douyin Search), LEMUR (Douyin Search) and Large Memory Network (Douyin E-Commerce Search) never report an ads test, apart from one offline AUC gain of 0.1% for LEMUR on the Douyin Ads Platform. They show where the same families of models are used and how they are scaled. For example, Large Memory Network reports an A/B test on 20% of Douyin E-Commerce Search traffic, over 160 million users, with orders per user up 0.87% and latency up only 0.38% `[E]`.

**Worked example 3: reading "relative AUC".** The ADS paper measures AUC gains above 0.5 (F18). A relative gain of 0.20% therefore applies to AUC minus 0.5, not to AUC itself. The base AUCs are illustrative input, not a benchmark `[I]`.

<!--table:relauc-->
| Base AUC (illustrative) | Relative gain, measured from 0.5 | New AUC | Raw AUC change | Raw change in percentage points |
|---|---|---|---|---|
| 0.70 | +0.20% | 0.7004 | 0.0004 | 0.04 |
| 0.75 | +0.20% | 0.7505 | 0.0005 | 0.05 |
| 0.80 | +0.20% | 0.8006 | 0.0006 | 0.06 |
<!--/table-->

- The paper's gain is measured against the runner-up among the compared methods, not against the old production model, so a 0.20% gain over a baseline is not what was measured `[I]`.
- Multiplying the whole AUC of 0.75 by 1.002 gives <!--c:naive-->0.7515<!--/c-->, which is <!--c:naive_gap-->0.0010<!--/c--> too high. Small AUC gains look tiny and still matter at large scale, which is why the papers pair them with online tests `[I]`.

**Worked example 4: the same percentages in units.** Each reported gain applied to 10,000 illustrative units. Each row is a different paper, system and test, so the rows are not added up or compounded `[I]`.

<!--table:gains-->
| Paper | System the paper names | Metric | Reported relative change | 10,000 units would become |
|---|---|---|---|---|
| Adaptive Domain Scaling | Douyin Advertisement Platform | ADVV | +1.00% | 10,100 |
| RankMixer | an unnamed advertising scenario (the paper's system is Douyin feed recommendation) | ADVV | +3.90% | 10,390 |
| GEAR | Douyin Ads platform | ADVV | +0.658% | 10,065.8 |
| GEAR | Douyin Ads platform | ADSS | +0.563% | 10,056.3 |
| TokenMixer-Large | Douyin feed advertising | ADSS | +2.00% | 10,200 |
<!--/table-->

ADVV and ADSS are named but not defined in these papers, and the baselines differ, so the rows say nothing about one another or about any advertiser's account `[I]`.

Sources: F1–F5, F15–F23, F33–F45, F53–F66, F67–F70, F78–F96

### 4.5 Bigger models, same speed: the arithmetic

A recurring story in the ranking papers is that models grew far larger without slowing down. RankMixer's Table 6 gives before-and-after numbers for its production comparison, and we compute the ratios ourselves `[E]` `[I]`.

<!--table:scale-->
| Quantity | Production model before | RankMixer-1B | Ratio we compute | Note |
|---|---|---|---|---|
| Parameters | 15.8 million | 1.1 billion | 69.6 times | Paper's printed ratio: 70 |
| Floating-point operations per request (FLOPs) | 107 G | 2,106 G | 19.7 times | Paper's printed ratio: 20.7 |
| FLOPs per parameter (G per million) | 6.8 | 1.9 | 3.6 times lower | Paper's printed ratio: 3.6 times lower |
| Hardware use (MFU) | 4.47% | 44.57% | 10.0 times | Paper's printed ratio: 10 |
| Latency | 14.5 ms | 14.3 ms | −1.4% | Paper prints no ratio |
<!--/table-->

- The FLOPs ratio printed in the paper differs from the one computed from its own two figures by <!--c:flop_gap-->1.0<!--/c-->. The paper does not explain the gap; we use our computed ratio and flag it `[I]`.
- Why latency can stay flat while size grows: the paper's account is that the old design used the chip poorly (MFU about 4.5%), and the new one uses it about ten times better, so more arithmetic fits in the same time `[E]`. That is the paper's explanation, in the paper's system `[I]`.

Sources: F39, F45

## 5. What is stated, what is standard background, what is not stated

**TikTok states about the product `[M]`:**

- Actual results depend on real-time auction dynamics, campaign settings and user behaviour, not on the planning estimate.
- With oCPM the bid is the price per 1,000 impressions, aimed at people likely to take the target action.

**ByteDance's papers report, each about the system it names `[E]`:**

- Retrieval and ranking as separate stages in Douyin recommendation, Douyin Search and Douyin ads systems.
- A generative retrieval channel for Douyin Ads (GEAR), search-ad retrieval and relevance ranking helped by generated ad summaries (SUMMA), and ranking-model families (ADS, RankMixer, TokenMixer-Large, UG-Sep) with online ads results on Douyin and its ad platforms.
- One TikTok-platform ads test: a bidding method for brand auction ads, run as a budget split on tens of thousands of campaigns over 7 days, with a production bidding framework as control. The campaigns included max delivery and cost cap, with awareness and video view objectives. The paper gives no numeric lifts for the test, assumes second-price auctions, says it is for upper-funnel brand objectives, not performance (conversion) ads, and says nothing about retrieval or ranking `[E]`. The strategy names resemble ones on TikTok's pages (see [module 04](../04-bidding-budget.md)) `[M]`; the paper does not say who runs the bidder, an advertiser or the platform `[I]`.

**Not stated in what we read:**

- Any ByteDance paper that describes retrieval or ranking for TikTok's ad auction.
- The number of ads at each stage, the ranking score formula, or how predictions and bids combine, for any ads system.
- Definitions of ADVV and ADSS, or any traffic share and confidence interval for several of the online ads results.
- Independent measurement of any reported gain.
- A way to see any of this in Ads Manager.

Sources: F20, F27, F30, F43, F96–F104, F111, F107, F108

## 6. What this might suggest for TikTok ads (our reasoning only)

TikTok's pages do not say any of the following, and the papers do not either for TikTok. Each bullet is `[I]`.

- **Nothing to switch on.** TikTok's pages tell an advertiser which settings exist; none of the papers describes a setting that selects a model `[I]`.
- **Stages in other ByteDance systems.** The Douyin ads papers use stages, and TikTok's pages do not say whether TikTok's ad system does; no paper says so either. We make no claim either way `[I]`.
- **Gains reported in papers are not forecasts.** The papers' ads gains come from the platforms they name, with baselines and traffic shares often missing. They do not say what any advertiser's results will be `[I]`.
- **A bidding paper is not a ranking paper.** The one TikTok-platform paper is about a bidding and pacing method tested against TikTok's production bidding framework on brand campaigns; it says nothing about how candidate ads are retrieved or ranked `[I]`.

What does **not** follow: that TikTok ads use any model named here, that any figure here applies to TikTok, or that an account should be restructured for any of them `[I]`.

## 7. Related modules

- [01-system-model](../01-system-model.md): how delivery works as TikTok's own pages describe it, and what they leave out.
- [04-bidding-budget](../04-bidding-budget.md): bid strategies and budgets, as TikTok's pages state them.
- [lift-tests](lift-tests.md): how to tell luck from effect in a test, relevant to reading any reported gain.
- [Meta's ranking stack](../../meta/maths/ranking-stack.md): the counterpart, where the company describes its own system.
- [14-glossary](../14-glossary.md): terms such as retrieval and ranking.

## 8. Sources

Each section above ends with a `Sources:` line; its F numbers resolve through `tiktok/research/source-maps/maths-ranking-stack.json`. Facts for this page have fact ids starting `t13-20261217-`. F1 to F106 are the papers (all read from their public arXiv HTML pages on 2026-12-17) and F107 and F108 are TikTok pages, and F109 to F111 were added after review (SUMMA's AUC definition, the streaming-VQ stage ratio, the MPC campaign types) already in the library.

Papers read (authors affiliated with ByteDance in each paper's front matter), by arXiv id:

- Monolith: Real Time Recommendation System With Collisionless Embedding Table, 2209.07663 (workshop on online recommender systems and user modelling at RecSys 2022).
- Deep Retrieval: Learning A Retrievable Structure for Large-Scale Recommendations, 2007.07203 (preprint).
- Adaptive Domain Scaling for Personalized Sequential Modeling in Recommenders, 2502.05523 (SIGIR 2025).
- Generative End-to-end Ad Retrieval at Douyin, 2609.39327 (preprint 2026).
- RankMixer: Scaling Up Ranking Models in Industrial Recommenders, 2507.15551 (preprint 2025).
- TokenMixer-Large: Scaling Up Large Ranking Models in Industrial Recommenders, 2602.06563 (preprint 2026).
- SUMMA: A Multimodal Large Language Model for Advertisement Summarization, 2508.20582 (CIKM 2025).
- Compute Only Once: UG-Separated TokenMixer for Efficient Large Recommendation Models, 2602.10455 (preprint 2026; the arXiv listing title differs).
- MixFormer: Co-Scaling Up Dense and Sequence in Industrial Recommenders, 2602.14110 (KDD 2026).
- Make It Long, Keep It Fast: End-to-End 10k-Sequence Modeling at Billion Scale on Douyin Recommendation, 2511.06077 (WWW 2026; the arXiv listing title differs).
- Real-time Indexing for Large-scale Recommendation by Streaming Vector Quantization Retriever, 2501.08695 (preprint 2025).
- MDL: A Unified Multi-Distribution Learner in Large-scale Industrial Recommendation through Tokenization, 2602.07520 (preprint 2026).
- LEMUR: Large scale End-to-end MUltimodal Recommendation, 2511.10962 (preprint 2025).
- Large Memory Network for Recommendation, 2502.05558 (WWW 2025 Companion).
- A Lightweight MPC Bidding Framework for Brand Auction Ads, 2603.07721 (AdKDD 2026 workshop).

Read and left out: Masked Multi-Domain Network (CIKM 2023, UC Toutiao ads), because its authors are affiliated with Alibaba Group, not ByteDance. Also left out: Cannibalization-corrected attribution for TikTok ads (measurement, not retrieval or ranking; it belongs to card T-11).
