# 01 — The system model: how an ad is chosen, paced and learned

Verified on: 2026-11-30 · Tags: see [README](README.md#evidence-tags)

**Where this sits:** This is the second module in the chain. It follows one ad opportunity from "a person opens the app" to "the ad set learns", so that every later module (signals, structure, bidding and budget, audiences, creative, diagnostics) can say which stage of this chain it changes.
**Read first:** [00-foundations](00-foundations.md) (the campaign / ad set / ad hierarchy and what an objective is).
**After this you can:**
- Trace one ad opportunity through eligibility, retrieval, ranking, auction, pacing and feedback, and name the section that explains each stage.
- Explain why an ad with a lower bid can win, use the one published formula with its limits, and say what Meta does not publish.
- Work out from a daily budget and a cost per result whether an ad set can leave the learning phase, and list the edits that restart it.
- Read a week of uneven daily spend, a breakdown by placement, a diagnostics column and an overlap warning without drawing the wrong conclusion.
- Separate what Meta states, what practitioners observed, what is only a claim, and what is nobody's data.

## 1. The idea in plain words

Each time a person opens Facebook or Instagram and reaches a spot where an ad can go, Meta must choose one ad out of tens of millions. It cannot study them all, so it works in steps. First it sets aside the ads that are not allowed to reach this person. Then a fast system makes a shortlist of a few thousand. Then slower, more careful models score the shortlist: how likely is this person to do what each advertiser wants, and how good is each ad for the person seeing it? Those scores, together with what each advertiser is willing to pay, are combined into one number per ad. The ad with the highest number is shown. That contest is the auction.

Two things follow that surprise most beginners. The highest bidder does not automatically win, because the prediction and the quality count too. And the system is not fixed: every time an ad is shown, what the person does next is fed back, so the predictions for your ads improve as results come in. A new or freshly changed ad set starts with little to go on, which is why its first week is less stable and more expensive. Meta calls this the learning phase.

Your budget is not spent evenly by the clock. The system holds money back when results look expensive and spends more when they look cheap, within limits that this module spells out.

Everything later in this knowledge base changes one stage of this chain. If you understand the chain, each setting stops being a rule to memorise and becomes a lever with a reason.

### Key terms used in this module

Each term is given in plain words first, then precisely.

Every time someone opens Facebook or Instagram and there is room for an ad, Meta has to decide which ad to show. It does this with an [**ad auction**](14-glossary.md#ad-auction). In plain words, that is a very fast contest, run once for each place an ad could appear, between the ads that could be shown to that person. Precisely, an auction runs each time an ad can be shown to a person; ads whose target audience includes that person are eligible to compete; billions of auctions run every day `[M]`. When an ad wins, it appears on the person's screen, and each such appearance is an [**impression**](14-glossary.md#impression). In plain words, an impression is one showing of an ad. Precisely, it is counted each time an ad first appears on a screen, with invalid (non-human) traffic excluded `[M]`.

Advertisers do not enter the contest ad by ad. They set up an [**ad set**](14-glossary.md#ad-set). In plain words, an ad set is the box that holds one or more ads together with the choices about who sees them, where, for how long, for how much and with which bidding approach. Precisely, it is the middle level of the campaign → ad set → ad hierarchy; schedule, budget, bidding and targeting are set at this level `[M]` (see [00-foundations](00-foundations.md)). The ad set is also the unit that "learns", which is the last stage of this module.

Two stages happen before the contest itself, because the pool of ads that could be shown to one person is enormous (tens of millions) and cannot be examined closely in the few milliseconds available. First comes [**retrieval**](14-glossary.md#retrieval): in plain words, a quick shortlisting; precisely, the first stage of Meta's ads pipeline, which narrows tens of millions of eligible ads to a few thousand candidates for that request `[E]`. Then comes [**ranking**](14-glossary.md#ranking): in plain words, a careful scoring of the shortlist; precisely, heavier models score the surviving candidates and produce the predictions (chiefly the estimated action rate and the ad quality, defined below) that feed the auction `[E]`. A recruiter who first screens thousands of CVs in seconds and then interviews a handful works in the same two-step way `[I]`.

The contest scores each remaining ad by its [**total value**](14-glossary.md#total-value). In plain words, that is a single score for "how good is it to show this ad to this person right now". Precisely, it is the auction score; Meta says it combines three things `[M]`:

1. The [**bid**](14-glossary.md#bid). In plain words, this is what the advertiser is willing to pay for what it wants. Precisely, it is the amount the advertiser will pay for the desired outcome, set directly or through a bid strategy `[M]`.
2. The [**estimated action rate**](14-glossary.md#estimated-action-rate). In plain words, this is Meta's guess of how likely this person is to do what the advertiser wants after seeing this ad. Precisely, it is a machine-learning prediction of the probability that the person takes the action the ad set is optimised for `[M]`. That action is the [**optimisation event**](14-glossary.md#optimisation-event) (in plain words, the thing you ask Meta to go and get, such as a purchase), and each time it is achieved it counts as a [**result**](14-glossary.md#result) (precisely, the number of times the ad set achieved the outcome it is optimised for, under its attribution setting) `[M]`.
3. The [**ad quality**](14-glossary.md#ad-quality). In plain words, this is how good the ad, and what happens after the click, is for the people who see it. Precisely, it is a measure built from many sources, including feedback from people who view or hide the ad, detection of low-quality traits and the post-click experience `[M]`.

Because the estimated action rate and the ad quality are part of the score, the highest bid does not always win; Meta says so directly `[M]`.

Money enters through the [**daily budget**](14-glossary.md#daily-budget). In plain words, this is roughly how much you are willing to spend per day on an ad set. Precisely, it is the daily amount you set, which Meta may overspend on a single day (up to 75% above it) as long as the week does not exceed seven times the daily budget `[M]`. Meta decides when to spend through [**pacing**](14-glossary.md#pacing). In plain words, pacing is deciding when in the day and week to spend, and how hard to bid. Precisely, it spreads the budget over the schedule and adjusts your bid, or which auctions to enter, according to how much budget and time are left `[M]`.

When the ad is shown and the person acts or does not, the outcome flows back and improves the predictions. For a new or changed ad set this is the [**learning phase**](14-glossary.md#learning-phase). In plain words, it is the early period when the system is still working out how to deliver the ad set well, and results are less steady. Precisely, it starts when you create an ad set or make a [**significant edit**](14-glossary.md#significant-edit) (a change big enough that Meta restarts the phase), and the ad set usually leaves it after about 50 results in the week after the last significant edit `[M]`.

The retrieval and ranking models are very large. One of them, GEM, is described by Meta as a [**foundation model**](14-glossary.md#foundation-model). In plain words, that is a very large model trained on broad data that does not make the final decision itself but teaches the smaller models that do. Precisely, in Meta's usage GEM "improves other ads recommendation models" and is not described as the model that serves each request `[E]`.

Three counting words appear throughout:

- [**Reach**](14-glossary.md#reach): the number of people who saw the ads. Precisely, the number of Accounts Centre accounts (Meta's unit for "people") that saw the ads at least once; it is estimated and based on sampled data `[M]`.
- [**Frequency**](14-glossary.md#frequency): how many times each person saw the ads on average. Precisely, impressions ÷ reach `[M]`.
- [**CPM**](14-glossary.md#cpm): the cost of 1,000 impressions. Precisely, amount spent ÷ impressions × 1,000. Meta's own wording of the definition is in [00-foundations](00-foundations.md).

What the module does not claim: Meta publishes the form of the auction calculation only in a 2020 explainer, publishes no weights, no units and no pricing rule, and publishes most of its model-gain figures without a method. Wherever that matters, the text says so and the figure is labelled.

## 2. Mechanics

### 2.1 The whole chain in one picture

```
A person opens the app and reaches a place where an ad can go
        |
        v
1. ELIGIBILITY   Which ads may be shown to this person at all?          -> 2.2, 2.10
        |        (ads whose advertiser-chosen audience includes them)
        v
2. RETRIEVAL     Tens of millions of eligible ads -> a few thousand      -> 2.8
        |        candidates (fast, rough)
        v
3. RANKING       Heavier models score each candidate:                    -> 2.3, 2.4, 2.8
        |        estimated action rate and ad quality
        v
4. AUCTION       Total value = f(bid, estimated action rate, quality)    -> 2.2, 2.5
        |        highest total value wins; a price is set
        v
5. DELIVERY AND  Budget and goals become a bid for each impression;      -> 2.6, 2.10, 2.11, 2.13
   PACING        spend is spread over the day and week
        |
        v
6. OUTCOME       The ad is seen; the person acts or does not             -> 2.3, 2.11, 2.13
        |
        v
7. FEEDBACK      Outcomes train the predictions; the ad set learns       -> 2.7, 2.9, 2.12
```

One sentence per stage:

1. **Eligibility.** Before an auction, the system gathers every ad whose advertiser audience includes the person; these move to the auction stage `[M]`. Explained in 2.2 (what an auction is) and 2.10 (what happens when several of your own ads are eligible).
2. **Retrieval.** The first, cheap stage narrows the eligible pool to a few thousand candidates; an ad that is not shortlisted never reaches ranking or the auction `[E]` `[P]`. Explained in 2.8.
3. **Ranking.** Heavier models produce the predictions (estimated action rate, ad quality) that the auction uses `[E]`. Explained in 2.3, 2.4 and 2.8.
4. **Auction.** Meta compares total values; the highest wins, subject to a price floor `[M]`. Explained in 2.2; the price is in 2.5.
5. **Delivery and pacing.** Meta turns the advertiser's budget and goals into a bid for each impression and adjusts it continually; these adjustments are called pacing `[M]`. Explained in 2.6, with the within-ad-set choice of which ad to show in 2.10, and the cost consequences in 2.13.
6. **Outcome.** The impression is counted, the person acts or does not, and results, reach, frequency and CPM accumulate. Explained in 2.3 (what is predicted), 2.11 (reach, frequency, saturation, breakdowns) and 2.13 (CPM).
7. **Feedback.** Each impression and its outcome improve the system's predictions of where, when and to whom to show the ad `[M]`; the ad set's learning phase is the visible side of this (2.7). The reports you can read about past performance are in 2.9 (diagnostics) and 2.12 (opportunity score).

Two cautions about the picture. First, it is a simplification `[I]`: Meta describes pacing as the process that sets the bid for each impression, so stage 5 acts on the bid that enters stage 4, not only after it; Meta says its two aspects, budget pacing and bid pacing, work in tandem and are in practice one process `[M]`. Second, the sequence retrieval → ranking → auction is Meta's description of its ads pipeline; where a source places a different job on a model (for example, saying a model "makes the final ad selection"), section 2.8 and section 5 say which version Meta's own posts support.

Sources: T01-A official#F1–F3, F9, F94, F103–F105, F183; T01-B engineering#F8, F49; official#F187; practitioner#F56, F111.

### 2.2 The auction and total value

**What it is.** An auction runs each time an ad can be shown to a person; the eligible ads compete, and the winner is the ad with the highest total value, subject to a price floor (a minimum price) that can affect whether the ad is shown and the price paid `[M]`. Meta's 2026 wording adds that each ad competes for every impression where Meta predicts the cost per outcome will be lower than the advertiser's willingness to pay, and that this runs hundreds of billions of times a day across Facebook, Instagram, Threads, Messenger, WhatsApp and Audience Network (statement dated 2026-10-28) `[M]`.

**The three components.** Meta names three: the bid, the estimated action rate and the ad quality `[M]`. Their definitions are in section 1; the sources read to the estimated action rate are in 2.3, the quality in 2.4.

**Why the system works this way.** Meta's stated reasoning, in its 2020 explainer and again in 2026, is that the highest bid does not always win: lower-bid ads often win when the system predicts that the person is more likely to respond or that the ad is higher quality `[M, 2020-06-11]`; in 2026 Meta says a more relevant ad, backed by a better customer experience, can beat a higher bid, and that neither the highest bid nor the biggest budget wins automatically `[M, 2026-10-28]`. The mechanism, step by step `[I]`: the auction's job is to pick the ad that produces the most value from this one impression; the value of an impression to an advertiser is what the person is likely to do (the estimated action rate) times what that action is worth (the bid); an ad shown to someone who will ignore it earns nothing however high its bid, so a score that ignored the estimated action rate would reward the wrong ads.

**The formula, as published.** The only formula Meta has published is in its June 2020 explainer `[M, 2020-06-11]`:

> total value = (bid × estimated action rate) + ad quality

In that explainer, bid × estimated action rate is called the **advertiser value**. Meta's 2026 pages name the same three components but give no formula and no weights `[M, 2026-10-28]`. Meta has therefore published the form of the calculation (2020) but not the units or the weights. It is a model of how the pieces relate, not a calculator. Do not read "user value" as a Meta term, and do not infer that the three factors count equally: no Meta page says so.

**Worked example: the lower bid wins.** The numbers below are invented for illustration `[I]`. Meta has not published the units of "ad quality", so the example simply assumes it is on a scale that can be added to bid × estimated action rate.

| | Ad A | Ad B |
|---|---|---|
| Bid: what the advertiser will pay per optimisation event | USD 20 | USD 12 |
| Estimated action rate for this person | 1.0% (0.010) | 2.0% (0.020) |
| Advertiser value = bid × estimated action rate | 20 × 0.010 = 0.20 | 12 × 0.020 = 0.24 |
| Ad quality (assumed, same scale) | 0.02 | 0.02 |
| **Total value** | **0.22** | **0.26** |

Ad B wins although its bid is 40% lower (12 versus 20), because the system predicts this person is twice as likely to act on B's ad. Now change one number: if Ad A's quality were 0.07 instead of 0.02, A's total value would be 0.27 and A would win. In this model, a stronger prediction or better quality does the work of a higher bid `[I]`. A practitioner draws the same practical conclusion, that most advertisers should focus on ad quality rather than chase the highest or lowest bid `[P]` (section 3).

**Where you see it.** Nothing in Ads Manager displays total value, an advertiser's estimated action rate or the ad quality score. What you see is the result: which ads deliver and at what cost. The three ad relevance diagnostics (2.9) are reports about past performance and are not auction inputs `[M]`.

**What Meta does not publish.** The weights and units of the three components; how ad quality is turned into a number; how the estimated action rate is modelled for each optimisation goal; the value of the price floor; any pricing formula (2.5). Meta's 2020 explainer is the only formula, and the 2026 pages are silent on it.

**Decision it drives.** Because the lever Meta describes is the whole experience rather than the bid alone, the decisions it drives are the choice of the outcome to optimise for, the quality and accuracy of the conversion data (2.3, [02-signals](02-signals.md)), the creative and the post-click experience (2.4, [06-creative](06-creative.md)), and the bid strategy (see [04-bidding-budget](04-bidding-budget.md)). Meta's 2026 advice is to choose the outcome you actually want rather than a proxy, send the value of each conversion so that delivery favours valuable outcomes, set a goal-based bid, and judge results on cost per result or return on ad spend, testing incrementality with Conversion Lift or Brand Lift (Meta's experiments that measure the extra outcomes the ads caused; see [10-measurement](10-measurement.md)) `[M, 2026-10-28]`.

**Common mistakes.** Treating the 2020 formula as a calculator with known units; believing that a higher bid guarantees delivery; believing that a big budget wins auctions; reading the three diagnostics as the quality score used in the auction.

Sources: T01-A official#F1–F11, F89, F93, F94, F179–F185; changelog#F29 (value_semantic_type field, 2025-05-01, for campaigns that aim to maximise total value); practitioner#F1–F2.

### 2.3 Estimated action rate

**What it is.** The estimated action rate is an estimate of whether a particular person engages with, or converts from, a particular ad: the probability that showing the ad leads to the outcome the advertiser wants `[M]`. In 2026 Meta words it as a machine-learning prediction that the person takes the optimised action `[M, 2026-10-28]`. "The optimised action" is the optimisation event you chose for the ad set (a purchase, a lead, a link click and so on), so the same person has a different estimated action rate for each ad and for each optimisation event `[I]`. Meta notes that engagement bait or clickbait does not improve performance `[M]`.

**What it is built from (the official list).** The only list Meta has published is from its 2020 explainer `[M, 2020-06-11]`. The model predicts the rate from the objective the advertiser chose, using:

1. the person's behaviour on Meta's apps (for example clicking ads, liking posts);
2. the person's behaviour off Meta, shared through Meta Business Tools (for example site visits, purchases, app installs, sent through the Meta Pixel, the Conversions API or the app SDK, which are Meta's tools for sending events; see [02-signals](02-signals.md));
3. the content of the ad;
4. the time of day;
5. past interactions between people and ads.

Longer lists exist (for example one given by Meta's AI business assistant, with items such as device, placement and time since the person last saw the ad), but they are not on any Meta page read for this module; they are discussed in section 4 as `[A]` and are not part of the official list.

**Why the system behaves this way.** A prediction model learns from outcomes: Meta says its predictions of action rate and ad quality improve as more people view, give feedback or click through to purchase `[M, 2020-06-11]`. Estimating a probability for one person and one ad requires information about the person, the ad and the context; the list above is the set of information Meta says it uses.

**Why the quality of your conversion data matters.** The chain has three steps, one of which is stated by Meta and two of which are our reasoning `[I]`. (a) Behaviour off Meta that businesses share through Business Tools is one named input `[M]`. (b) The system improves as outcomes are fed back `[M]`. (c) Therefore, if conversions are not reported, are reported late or twice, or carry the wrong value, the model has fewer or poorer examples of which impressions led to which outcomes, so its predictions for your ad set are made on a worse picture `[I]`. How to send events, how Meta matches them to people and how duplicates are removed are in [02-signals](02-signals.md); this module only needs the consequence: the estimated action rate can only be as good as the outcome information it is trained on. Meta's 2026 advice points the same way: optimise for the outcome you actually want, not a proxy, and send the value of each conversion `[M, 2026-10-28]`. For campaigns with few conversions, Meta says the ranking stack (2.8) lets them benefit from what GEM learns from other click data `[M, 2026]`.

**Worked example: what a rate means in money.** Suppose the system's estimated action rate for an ad is 2.0% and the true rate is also 2.0%. One thousand impressions then produce 20 results. If the impressions cost USD 20 (a CPM of USD 20), the cost per result is USD 20 ÷ 20 = USD 1.00 `[I]`. If the true rate is 1.0%, the same impressions give 10 results and the cost per result doubles to USD 2.00. The general identity, used again in 2.13, is: cost per result = CPM ÷ (1,000 × result rate), where result rate = results ÷ impressions `[I]` (result rate and cost per result are the Help Centre definitions listed in 00-foundations).

**Where you see it.** The estimated action rate is not displayed. The nearest visible items are the result rate you can compute from your own columns and the conversion rate ranking diagnostic (2.9), which is a report on past performance and not the prediction itself `[M]`.

**Decision it drives.** Which optimisation event to choose, whether the signals behind it are complete enough to learn from, and whether a creative or audience change is likely to raise or lower the predicted rate.

**Common mistakes.** Optimising for an easy event that is only a proxy for the outcome wanted; sending incomplete or late conversion data and then blaming delivery; believing that a very high budget can make up for a low predicted rate (a practitioner claim, section 4).

Sources: T01-A official#F5, F66, F90, F92, F180–F185; T01-B official#F190; changelog (none).

### 2.4 Ad quality

**What it is.** Ad quality is a measure of how good an ad is for the people who see it. Meta's 2026 wording says the quality of the whole experience matters: the ad, the post-click experience (landing page, purchase experience) and product satisfaction `[M, 2026-10-28]`. Its inputs, as Meta describes them, are:

- feedback from people who view, click or hide ads `[M]`;
- detection of low-quality attributes such as sensationalised language, engagement bait and withholding information (the 2020 explainer also names too much text in the image) `[M, 2020-06-11]`;
- customer survey responses, more than 200 million a year, on matters such as purchase satisfaction, shipping delays, unexpected charges and feeling misled `[M, 2026-10-28]`.

Meta does not name click-through rate as a quality input, and none of the Meta pages read does `[M]`.

**Why the system behaves this way.** The 2020 explainer says quality is estimated by machine learning trained on exactly this feedback and on the low-quality assessments `[M, 2020-06-11]`. The mechanism, in steps `[I]`: people who dislike an ad hide it or report it; an ad that withholds information or misleads produces poor post-click experiences; these signals lower the ad's quality term; a lower quality term lowers total value (2.2); lower total value means fewer auction wins or a need to bid more to win. Meta's 2026 statement that customer experience (shipping speed, support, product quality, checkout friction) affects ad quality, and its recommendation to audit that experience, are the reason a post-click problem can reduce delivery `[M, 2026-10-28]`.

**Formula and example.** Ad quality enters the 2020 formula as the added term; see the table in 2.2, where raising quality from 0.02 to 0.07 changes the winner. Its units are unpublished.

**Where you see it.** There is no quality score in Ads Manager. The **quality ranking** diagnostic compares an ad's perceived quality with competing ads for the same audience; it is a report on past performance and Meta says the diagnostics are not auction inputs (2.9) `[M]`.

**Decision it drives.** What to put in the ad (avoid the low-quality attributes above), what happens after the click (landing page, shipping, support, checkout), and whether to treat a post-click problem as a delivery problem.

**Common mistakes.** Equating quality with click-through rate; assuming a high quality ranking in the diagnostics means a high quality term in the auction; treating the post-click experience as outside the advertising system.

Sources: T01-A official#F6, F7, F91, F180, F181, F185; practitioner#F4.

### 2.5 What you pay

**What Meta's pages state.**

- The bid that wins may be lower than the maximum bid you set, and Meta recommends entering your true maximum bid so that you do not miss clicks or impressions `[M]`.
- Auction adjustments that use data about you and your account (ad quality, relevance, auction optimisation, legal compliance, regional costs, policy enforcement) may change outcomes and prices, but will not make Meta charge more than your bid `[M]`.
- Meta's current auction and billing pages give no pricing formula and no value for the price floor `[M]`.

That is everything Meta's pages say. The rule that sets the price a winner pays is not stated.

**Background note `[K]`, clearly labelled and not confirmed by any current Meta page.** Facebook has historically described its auction as a Vickrey-Clarke-Groves (VCG) design `[K]`. In a VCG-type auction the winner does not pay its own bid; it pays the minimum needed to win, which is the amount that makes its total value just equal to the best competing total value. Meta's AI business assistant, asked on 2026-11-30, gave the same description `[A]`, which is an AI answer and not a confirmation. This is the likely mechanism, not a published rule. A social-media author makes the same VCG claim without a source `[S]`.

**What the background note would imply, using the 2.2 example `[I]`, valid only if the VCG-type rule holds and only as arithmetic.** Ad B's total value is 0.26 and Ad A's is 0.22. Ad B would still beat A with any bid for which 0.020 × bid + 0.02 is at least 0.22, that is bid ≥ USD 10.00. So B would pay as if it had bid USD 10, not USD 12 `[I]`. Meta charges usually on impressions unless another billing basis (for example link clicks) was chosen at creation, and the cost per result goal strategy requires impression billing (see [00-foundations](00-foundations.md) and [04-bidding-budget](04-bidding-budget.md)); which billing event applies to each optimisation goal in Ads Manager is not documented in the pages read (section 5), so this is not a statement about your invoice.

**How the charge reaches your bill (Meta's Help Centre).** You are usually charged based on delivery `[M]`. The payment method added with your first ad sets the payment schedule. Two funding modes exist: automatic billing (you are charged when you reach a payment threshold) and available funds (you add money in advance, with an optional auto-reload). Meta charges leftover accrued costs on the monthly bill date, and charges nothing on that date if there are no outstanding costs or the accrued costs are below USD 1.00. If an ad credit is active, charging works differently and the threshold may not appear as usual. Meta may add location fees for ads delivered in specific regions, to cover digital service taxes, on top of delivery charges. The final bill can exceed a single ad's budget because it includes charges for all ads and location fees. Meta may also apply a daily spending limit, limits on adding funds and payment thresholds; the linked articles on those controls were not read. To check charges, use the "Amount spent" column in Ads Manager, or Billing and payments for the full activity `[M]`.

**Decision it drives.** Enter the maximum you are truly willing to pay rather than a tactical, lowered number (Meta's advice); expect the amount charged per result to be set by the auction, not equal to your bid.

**Common mistakes.** Assuming you pay your bid; assuming a "second-price" rule as a documented fact; confusing the budget (an amount allocated, a cost control), the amount spent (approximate total spent) and the amount added (money added to available funds) `[M]`.

Sources: T01-A official#F2, F10, F101, F200–F213; meta-ai#F7 (AI answer); social#F29 (S, unsourced); rulings (K); T00 official#F84; T04 official#F78.

### 2.6 Pacing and daily spend

**What it is.** Pacing spends a budget evenly over an ad set's schedule and helps meet the cost goals of the bid strategy; Meta describes it as the intersection of budget and bid strategy `[M]`. In 2026 Meta words it this way: it turns the advertiser's budget and goals into a bid for each impression, continually adjusted to maximise results within budget or cost constraints, and these adjustments are called pacing, based on live market conditions `[M, 2026-10-28]`. An older Help Centre wording defines pacing as raising or lowering your bid auction by auction, or deciding which auctions to enter and which to skip `[M]`.

**Two aspects.** [**Budget pacing**](14-glossary.md#budget-pacing) (plain words: not spending the whole budget at once) and [**bid pacing**](14-glossary.md#bid-pacing) (plain words: changing the bid as conditions change). Precisely, Meta says they work in tandem and in practice are one process: the system adjusts your bid, or which auctions it enters, based on how much budget and time is left for the ad set `[M]`. Meta also says that each bid strategy uses a different type of pacing and that the bid is set in line with the strategy, but it does not describe which type goes with which strategy (see section 5) `[M]`. Budget pacing works at campaign level when Advantage+ campaign budget is on (a setting where one budget at campaign level is distributed across ad sets; see [03-campaign-structure](03-campaign-structure.md)), otherwise at ad set level `[M, 2026-06-26]`.

**Why the system behaves this way.** Meta's explanation: the system spends more when many optimisation events are available at costs aligned with the bid strategy and less when few are `[M]`. Its example: with a lifetime budget and the lowest-cost strategy, pacing can move spend later in the week when results are likely cheaper, instead of spending the whole budget in a few days when auctions are expensive `[M]`. With a lifetime budget, the system may spend more on days with better opportunities and less on days with fewer `[M]`. Spend is therefore not meant to be even hour by hour; it follows where results are available.

**Standard pacing and accelerated delivery (application programming interface, or API, 2026-06-26).** Standard pacing is the default: Meta enters the ad into every relevant auction and adjusts the bid over the day for smooth, optimal delivery relative to the objective and budget `[M]`. Accelerated delivery (API value `no_pacing`) removes all pacing adjustments from the bid, so the ad enters all eligible auctions at its full maximum bid; delivery is not smooth and the budget may run out before the end of the day. Meta recommends it only for flash sales or limited-time promotions, live events and peak seasons. Do not use it to fix under-delivery that is caused by a low bid or narrow targeting; Meta says it effectively removes budget pacing in those cases already `[M]`. An API option, day-parting, applies an ad schedule: only with lifetime budgets, slots on the hour at least one hour apart (four hours for Reach and Frequency), in the target audience's time zone `[M]`. Where the accelerated option appears in Ads Manager is not stated in the sources read.

**Daily budget flexibility: the 75% rule.** Meta's daily budget page says that on some days spend may reach up to 75% above the daily budget and on other days be lower; spend in the week (Sunday to Saturday) will not exceed seven times the daily budget; for a campaign shorter than seven days, total spend will not exceed daily budget × campaign duration `[M]`. This replaced a flexibility of 25% on 8 October 2025 (Marketing API v24.0), and Meta says it is being introduced gradually to accounts `[M, changelog 2025-10-08]`. The weekly cap itself did not change.

**Worked example: a week of spend on a USD 100 daily budget `[I]`** (numbers invented to illustrate the rule).

| Day | Spend (USD) | Share of daily budget | Within the 75% rule? |
|---|---|---|---|
| Sunday | 70 | 70% | Yes (under budget is allowed) |
| Monday | 175 | 175% | Yes (the maximum: 100 × 1.75) |
| Tuesday | 90 | 90% | Yes |
| Wednesday | 120 | 120% | Yes |
| Thursday | 60 | 60% | Yes |
| Friday | 130 | 130% | Yes |
| Saturday | 55 | 55% | Yes |
| **Week** | **700** | 100% of 7 × 100 | Yes: exactly the weekly cap |

No day exceeds USD 175 (100 + 75%), and the week totals USD 700 = 7 × USD 100. A day at USD 180 would break the daily limit; a week summing to USD 730 would break the weekly cap. Meta does not say that the system spends exactly the full 7 × daily budget each week, only that it will not exceed it `[M]`.

**Other pacing facts from Meta.**

- Budget changes late in the day: the system has little time to apply them, so spend may under-deliver that day and catch up the next (example: doubling a daily budget at 22:00) `[M]`.
- Extending a campaign schedule makes the system re-evaluate pacing and spread spend over the longer period, so delivery may slow `[M]`.
- Frequent pauses during the day can interfere with the system's ability to allocate budget on schedule `[M]`.
- Changes to budget or bid force the system to learn the new optimal bid; Meta's API guide says to avoid frequent changes, and if necessary to make at most two to three a day, early in the day `[M, 2026-06-26]`.
- The usual causes of under-delivery are a bid that is too low or an audience that is too narrow; over-delivery can happen when a very large audience exhausts the budget quickly `[M, 2026-06-26]`.
- If other advertisers bid more aggressively, a cost-per-result goal or bid cap may be too low to compete; options are to raise or remove it, or to optimise for a higher-funnel event such as link clicks `[M]`.
- **Paced Auction Bid** (a column): the high end of the bids entered in the auction on a given day; it fluctuates because of pacing. If your bid and the Paced Auction Bid are very close, this can indicate higher competition and difficulty spending the full budget `[M]`. Meta gives no threshold for "very close".
- Ad set budget sharing: with it enabled, up to 20% of budget can be shared with other ad sets in the same campaign; the field is required when a budget is set at ad set level (API, 2025-08-18 and 2025-10-08) `[M]`.
- Meta advises judging results at campaign level (with Advantage+ campaign budget) or ad set level, not by hourly breakdowns, which show oscillations that average out; try campaign-level breakdowns over a full week `[M]`.

**Where you see it.** Budget, Amount spent and Paced Auction Bid columns; the delivery status; activity history for recent setup changes `[M]`.

**Decision it drives.** Whether to judge a day or a week; when to make budget changes (early in the day, batched); whether low spend means a bid or audience problem rather than a pacing problem. Budget and bid mechanics in depth: [04-bidding-budget](04-bidding-budget.md).

**Common mistakes.** Treating a USD 175 day on a USD 100 budget as an error; judging spend by a single hour or day; using accelerated delivery to fix a low bid; changing the budget several times a day. The "25%" figure is the pre-October-2025 flexibility `[M]`.

Sources: T01-A official#F43–F45, F103–F109, F112–F129, F183; changelog#F37, F45, F46.

### 2.7 The learning phase

**What it is.** The learning phase is the period when the delivery system still needs to learn how an ad set may deliver and perform. It starts when you create a new ad or ad set, or make a significant edit to an existing one, and the Delivery column reads "Learning" while the ad set is in it `[M]`. Meta says the system never stops learning; an ad set exits the phase as soon as it can deliver stably, which usually occurs after about 50 results in the week after the ad set's last significant edit `[M]`. The general threshold used in this knowledge base is therefore about 50 results within 7 days of the last significant edit. Any other figure for the general rule (for example 10 results in 3 days) is unconfirmed and treated as a claim (sections 3 to 5).

**Why the system behaves this way.** During learning the system explores the best way to deliver the ad set for the chosen optimisation event; performance is less stable and the cost per result is usually higher `[M]`. Meta's reasoning in plain words: the system's predictions for a new combination of audience, creative and goal rest on few examples, so it spends partly to find out `[I]`. Each result narrows the uncertainty.

**Formula and example: can this ad set exit?** The arithmetic below uses only Meta's threshold and ordinary division `[I]`.

- Results per week = daily budget × 7 ÷ cost per result.
- Daily budget needed to reach 50 results in 7 days = 50 × cost per result ÷ 7.

| Case | Daily budget | Cost per result | Results per day | Results in 7 days | Exits learning? |
|---|---|---|---|---|---|
| A | USD 50 | USD 25 | 2.0 | 14 | No: about a quarter of the threshold; likely "Learning limited" (defined below) |
| B | USD 125 | USD 25 | 5.0 | 35 | No: below 50 |
| C | USD 200 | USD 25 | 8.0 | 56 | Yes, if the cost holds and no significant edit occurs in the week |
| D | USD 200 | USD 30 | 6.7 | 46.7 | No: slightly below 50 |

The minimum daily budget at USD 25 per result is 50 × 25 ÷ 7 = USD 178.57; at USD 30 it is 50 × 30 ÷ 7 = USD 214.29 `[I]`. Two cautions. First, cost per result is usually higher during learning (Meta), so the required budget is likely higher than the figure computed from the settled cost `[M]` `[I]`. Second, the count restarts after a significant edit: results are counted "in the week after the last significant edit", so editing on day 5 of Case C moves the window and the 56 results no longer count toward the exit `[I]`. Meta's two budget rules of thumb (a daily budget of at least 5 × the cost per result goal where a goal is set, and about 10 × the cost of the optimised action as a general recommendation) are in [04-bidding-budget](04-bidding-budget.md); Case B shows that 5 × the cost per result goal does not by itself produce 50 results in a week `[I]`.

**Significant edits: the full list as Meta states it.** Only significant edits re-enter learning; other edits affect delivery but do not reset it `[M]`.

| Always significant | Significant depending on magnitude |
|---|---|
| Any change to targeting | The ad set spending limit amount |
| Any change to ad creative | The bid control, cost-per-result goal or return-on-ad-spend (ROAS) goal amount |
| Any change to the optimisation event | The budget amount |
| Adding a new ad to the ad set | |
| Pausing the ad set for seven days or longer (it re-enters learning when unpaused) | |
| Changing the bid strategy | |
| Changing the disclaimer on ads about social issues, elections or politics | |

Pausing for less than seven days is not listed `[M]`. For the magnitude-dependent items Meta gives no percentage; its example is that raising a budget from USD 100 to USD 101 is unlikely to re-enter learning, while USD 100 to USD 1,000 may `[M]`. The "20%" figure is a practitioner and AI-assistant rule of thumb, not a documented threshold (sections 3 and 4). With Advantage+ campaign budget, switching the campaign bid strategy may make several ad sets re-enter learning, and so may adjusting the campaign budget; distributing the budget itself does not reset ad sets, edits at ad set level do not make other ad sets re-enter learning, and adding a new ad set to the campaign does not reset the others `[M]`.

**Learning limited.** An ad set is "Learning limited" when it is unlikely to get about 50 optimisation events in the week after its last significant edit; this can be diagnosed at any time after creating or significantly editing the ad set `[M]`. It is not a penalty: it means the budget is not being spent effectively because the delivery system cannot optimise with the current setup. Causes Meta lists: small audience size, low budget, low bid or cost control, high auction overlap, an infrequent optimisation event, too many ads running at once. Once enough events are received since the last significant edit, the status returns to Active. Meta's fixes: combine ad sets and campaigns, expand the audience, raise the budget (if too low), raise the bid or cost control (if too low), or change the optimisation event to a more frequent one (for example from purchases to adding to basket) `[M]`. Whether a more frequent event is advisable is contested by practitioners (section 3): the change alters what the system optimises for `[I]`.

**Shops ads (Meta's storefront ads): a separate case.** An ad set is learning limited for Shops ads if it has fewer than 17 purchases through the website and 5 through Meta after 7 days; learning completes at 17 website purchases and 5 Meta purchases `[M]`.

**What Meta says about cost.** In its peak-season post of 2026-10-21, Meta said ad sets below roughly 50 conversions a week ran about 28% more expensive per purchase; the post publishes no method, period, vertical or sample size `[M, 2026-10-21]`. Meta gives a formula in the same post for the number of ad sets a budget can support (2.10) and recommends grouping changes so one learning phase is used instead of several, and measuring a stable setup with an A/B test or Conversion Lift study rather than by reading results after each change `[M, 2026-10-21]`. A vendor reported the opposite direction in its own data (ad sets still in learning had about 10% lower acquisition cost than those that had exited, with no sample size) `[P]`; Meta's statement is the authority and the data point is unexplained (section 3).

**Where you see it.** The Delivery column (Learning, Learning limited, Active; also Preparing after passing review and Processing after changes, where Processing normally takes a few minutes and up to 8 hours for some updates); a "Last significant edit" column; an "Optimisation events" column (Columns → Customise columns → Optimisation events) to compare results with the date of the last significant edit `[M]`. The learning tooltips and any learning-status column were not observed in the account used for this knowledge base on 2026-11-30, because every campaign was off, and no learning-status column was found in Customise columns `(UI)`, so product text here comes from the Help Centre.

**Decisions it drives.** Meta's recommendations: wait to edit an ad set until it is out of learning, because edits during learning reset it and delay optimisation; avoid unnecessary edits and make edits only when you have reason to believe they will improve performance; use realistic budgets, since a small or inflated budget gives the system an inaccurate picture; avoid frequent budget changes; and do not try to avoid learning completely, since testing new creative and strategy is essential `[M]`.

**What is unknown.** Whether earlier data is discarded when an ad set re-enters learning (Meta says the status resets, not what happens to the data); whether the 7-day window is strict (Meta says "usually"); Meta's exact current wording for non-purchase goals; whether adding a new ad to an active ad set always restarts learning; the exact point at which a budget change becomes significant.

**Common mistakes.** Editing during learning; confusing "Learning limited" with an error or a penalty; expecting 50 results from a budget that cannot pay for them (cases A and B); applying the Shops thresholds (17 and 5) to all ad sets or the 50 threshold to Shops ads; counting results from before the last significant edit.

Sources: T01-A official#F19–F41, F161–F166, F169–F173; changelog (none changes learning); practitioner#F25, F26.

### 2.8 The ranking stack: retrieval, ranking and the models behind them

**Retrieval, then ranking.** For each ad opportunity the system first retrieves a small candidate set from the huge pool of eligible ads, then ranks those candidates with heavier models to produce the predictions (estimated action rates, quality) that feed the auction's total value `[E]`. Meta's engineering posts say retrieval narrows tens of millions of eligible ads to a few thousand candidates in milliseconds, and that retrieval processes about three orders of magnitude (roughly a thousand times) more ads than later stages `[E]`. Why two stages: the heavier a model, the more expensive each ad is to score, so Meta spends cheap computation on many ads and expensive computation on few `[I]`. The consequence for an ad is stated by trade press reading Meta's engineering: an ad that retrieval does not shortlist never reaches ranking or the auction `[P]`.

The names below are Meta's own labels. Each is explained in plain words first, then precisely. Two short terms first. A **FLOP** is one floating-point arithmetic operation, so "FLOPs" is a count of arithmetic steps and a measure of computing cost. A **GPU** (graphics processing unit) is the chip type used for the heavy arithmetic in these models.

**Andromeda: the retrieval engine.**
- *Plain words.* The fast shortlister: it decides which few thousand ads are worth a closer look for this person.
- *Precisely.* Andromeda is Meta's personalised ads retrieval engine. It was first described in a Meta engineering post on 2 December 2024 as an end-to-end system co-designed across hardware, software and machine learning `[E]`. Its 2024 form used a hierarchical index trained jointly with the retrieval model, and Meta states that it raised retrieval model capacity 10,000-fold (a capacity figure, not a result gain) `[E]`. The next generation was described on 28 October 2026: it replaces a single user model with an ensemble of specialised user models acting as "experts", and uses a **mixture-of-experts** design (a network that sends each item only to the few specialised sub-models most relevant to it) so that each candidate ad is routed to the top few relevant experts `[E]`. Meta reports that this reaches near ranking-level model quality at about 300 times fewer inference-time FLOPs than the 2024 retrieval model, and that the production pipeline scores every eligible ad at over 1 billion ads per second on a single GPU server, 100 times the 2024 system `[E, 2026-10-28]`. A separate figure of over 10 billion ads per second is a benchmark of one component (the gating kernel) in isolation and is not the production rate `[E]`.

**GEM (Generative Ads Recommendation Model): the large teacher.**
- *Plain words.* A very large model that does not pick ads itself; it studies enormous amounts of ad and organic behaviour and passes what it learns to the smaller models that do.
- *Precisely.* GEM is a foundation model that improves the other ads recommendation models, trained on ad and organic interaction data at large-language-model scale across thousands of GPUs `[E]`. It is not used directly at serving time: because of its size, Meta builds smaller runtime models and transfers GEM's learning to them (a Q4 2025 earnings-call statement) `[E]`. The transfer uses **knowledge distillation** (training a small "student" model to reproduce what a large "teacher" model has learned) and related techniques, to hundreds of vertical (task-specific) models `[E]`. Meta's 2026 post describes one central GEM generation replacing separate per-surface models, covering dozens of surfaces and objectives `[E, 2026-10-13]`. Meta also says campaigns with few conversions benefit from what GEM learns from other click data `[M]`. The name "Generative Ads Recommendation Model" is Meta's; one AI assistant answer expanded it differently and is wrong (section 4).

**Lattice: one ranking system across goals and apps.**
- *Plain words.* Instead of a separate ranking model for every goal and every app, Lattice lets one system learn across them, so what is learned on one surface or goal helps another.
- *Precisely.* Lattice is a model architecture and framework (first described by Meta on 2023-05-11; paper arXiv 2512.09200, dated 2025-12-09 and accepted for KDD 2026, a data-mining conference) that extends multi-domain, multi-objective learning through cross-domain knowledge sharing, data consolidation, model unification, distillation and system optimisation `[E]`. One of its components, Lattice Zipper, assigns each impression to one attribution window by deterministic hashing and trains one prediction head per window, instead of training separate models per window `[E]`. Meta's 2026 statement describes Lattice as a single ranking system for advertiser goals and apps `[M]`.

**Sequence learning: reading the order of what a person did.**
- *Plain words.* Rather than summarising a person into thousands of hand-built numbers, a model reads the sequence of their actions directly, so the order matters: after booking a ski trip, a person is more likely to be interested in ski gear than in another hotel.
- *Precisely.* Sequence learning is Meta's name for modelling the sequence of actions a person takes before and after seeing an ad. Meta's engineering post of 2024-11-19 describes it as replacing the DLRM (Deep Learning Recommendation Model) architecture at the core of the ads recommendation system, which had relied on thousands of human-engineered signals `[E]`. Meta lists it as an innovation separate from GEM, Lattice and Andromeda (2025-03-27 announcement) `[M]`. In Q4 2025 Meta adopted a more efficient sequence architecture allowing longer behaviour sequences `[M, 2026-01-28]`.

**Adaptive Ranking Model (ARM): matching model size to the request.**
- *Plain words.* Not every ad request needs the biggest model, so the system sends each request to a model whose size suits it.
- *Precisely.* Meta's engineering post dated 2026-03-31 describes routing each request to a model whose complexity matches the request, with request-oriented computation sharing (user signals are computed once per request and reused across candidates) `[E]`. It launched on Instagram in Q4 2025; the reported gains of +3% ad conversions and +5% click-through rate (CTR) apply to "targeted users", not to a platform average `[E]`.

**Meta-reported gains.** Meta has published many figures about these systems. Read the next table with one warning, stated once: these are Meta-reported results, mostly published without a method or baseline, measured over different periods, surfaces and user groups, so they cannot be added together or compared with each other. Meta itself notes that the figures are the company's own results from its tests `[M]`.

| System | Figure as Meta gave it | Date of statement | Scope as stated | Tier |
|---|---|---|---|---|
| Andromeda (2024) | +6% recall, +8% ads quality | 2024-12-02 | Selected segments on Instagram and Facebook; internal testing | `[E]` |
| Andromeda (since 2025) | +2.4% conversions on Facebook | 2026-10-28 | Aggregate, "since 2025"; no baseline or method | `[E]` |
| Andromeda (Q3 2026) | +1.37% conversions on Facebook, +0.24% on Instagram Reels, with complexity up 10x and no added compute | 2026 (Q3) | One post gives 1.4% for Facebook (rounding) | `[M]` |
| Andromeda throughput | Over 1 billion ads/s on one GPU server (100x the 2024 system); about 300x fewer inference-time FLOPs than the 2024 retrieval model | 2026-10-28 | A speed claim, not an advertiser result; the 10 billion ads/s figure is a kernel benchmark only | `[E]` |
| Sequence learning (2024) | 2–4% more conversions | 2024-11-19 | Select segments since launch; no baseline | `[E]` |
| Sequence learning (2025) | 3% increase in conversions | 2025-03-27 | Tests within selected segments | `[M]` |
| GEM at launch | Up to 5% more conversions | 2025-03-27 | Announced as March 2025 on Facebook Feed and Instagram, and as "initial Reels launch" in another line of the same announcement | `[M]` |
| Lattice (announcement) | Ad quality "almost 12%", ad conversions "up to 6%" | 2025-03-27 | Meta's announcement | `[M]` |
| Lattice (paper) | 11.5% ads quality (section 5) or user satisfaction (abstract); about 10% in revenue-driving top-line metrics; up to 6% ad conversions; 20% capacity saving | 2025-12-09 | Baseline: prior system with one model per isolated portfolio | `[E]` |
| New runtime model, Q4 2025 | Conversion rate +3% | 2026-01-28 | Instagram Feed, Stories and Reels | `[E]` `[M]` |
| Facebook model consolidation, Q4 2025 | Ads quality +12% | 2026-01-28 | Facebook Stories and other surfaces merged into the Facebook model, with back-end improvements | `[E]` `[M]` |
| Sequence architecture plus GEM change, Q4 2025 | 3.5% ad clicks on Facebook; "more than 1%" conversions on Instagram | 2026-01-28 | Combined effect, not isolated | `[M]` |
| Sequence modelling plus broader model work | 6% conversions on Instagram, 3% on Facebook, 3.5% ad clicks on Facebook | 2026-08-05 | Not isolated to sequence modelling; does not reconcile with the row above | `[E]` |
| Adaptive Ranking Model | +3% ad conversions, +5% click-through rate | Post 2026-03-31 | Instagram from Q4 2025; "targeted users" only, not a global average | `[E]` |
| GEM (2026 generation) | +18.9% conversions, +12% click-through rate across surfaces and objectives; +5.8% Facebook, +4.1% Instagram, +1.6% off-site conversions "for targeted users", over the past year | 2026-10-13 | Meta gives no baseline, period or method | `[E]` `[M]` |
| GEM and user-understanding models | 8.3% more ad clicks, 15.7% conversion uplift | Q2 2026 earnings call (2026-07-29) | Facebook; stated by Meta's CFO on the call (transcript read); the scope does not match the 5.8% Facebook figure above | `[E]` |
| LLaTTE (sequence transformer) | 4.3% conversion uplift | 2026-01-27 | Facebook Feed and Reels; two-stage framework | `[E]` |
| GenRecs (generative retrieval) | +0.35% conversion lift across surfaces (with GEM and ARM); nearly 2% conversions across targeted segments | 2026 (Q2 and Q3) | GenRecs tokenisation; generative retrieval on Facebook Feed | `[M]` |
| Intelligent Delivery (serving-resource allocation) | About 10% incremental ranking performance | 2026-11 | Cumulative from 2017 to H1 2026, not per launch | `[E]` |

**What follows for an advertiser.** Meta's own statements first `[M]`: these ranking improvements apply to ads automatically; there is no setting to switch on, no new campaign type to adopt and no migration to plan. How much an advertiser gains still depends on the outcome optimised for, the data shared (including how performance is measured) and how much optimisation is left to the models. Our inferences `[I]`:

- Because retrieval comes before the auction, an ad that is not shortlisted cannot win by bidding more.
- Because the predictions are trained on outcome data, the signal quality in 2.3 and [02-signals](02-signals.md) matters at every stage, not only at the auction.
- Meta says its rebuild of retrieval was motivated by generative tools having helped advertisers create hundreds of millions of new ads, which enlarges the pool the system must search `[E]`; whether more or more varied creatives help a given ad set is a separate question that Meta answers only through its ad-volume guidance (2.10) and that practitioners test (section 3).
- Meta's gain figures are platform or segment results; none is a prediction for one advertiser `[I]`.

**Other published parts of the stack (for orientation).** GenRecs, an approach in which a language model reads each ad's text and images and turns them into tokens used for retrieval (a 2026 Meta announcement `[M]`); LLaTTE, a sequence transformer used as a user model, whose paper reports power-law scaling with sequence length `[E]`; Intelligent Delivery, a system that allocates serving computation (regions, hardware, number of ads ranked) toward a system-wide optimum `[E]`. They matter to an advertiser only through the gains table above.

**Where you see it.** Nowhere in Ads Manager. Andromeda has no setting; its effect shows only in which ads receive delivery `[P]`.

**Common mistakes.** Assigning the wrong job to a model (for example "GEM picks the final ad" or "Lattice makes the delivery decision"); presenting the 10-billion-per-second kernel figure as production throughput; adding the gain percentages together; treating the 14% ad-quality figure attributed to Andromeda by trade press as a Meta figure (it is not on any Meta page read; section 3).

Sources: T01-B engineering#F1–F14, F18, F23, F35, F46, F49–F51, F56, F59–F65, F85, F91, F101, F105, F113–F114, F125; official#F76–F85, F186–F198; practitioner#F56, F76, F111–F112; T01 earnings#F1–F54 (Meta earnings-call transcripts Q2 2025 to Q3 2026, read 2026-12-01).

### 2.9 Ad relevance diagnostics

**What they are.** The three **ad relevance diagnostics** are the quality ranking, the engagement rate ranking and the conversion rate ranking. They replaced the older "ad relevance score" (Meta's update note on that change is dated 2019-08-08) `[M]`. Each compares an ad with other ads competing for the same audience `[M]`:

| Diagnostic | What it compares | Note |
|---|---|---|
| Quality ranking | The ad's perceived quality, from feedback on the ad and the post-click experience (as seen in the column tooltip) | Ad quality (2.4) uses similar sources, but the diagnostic is a separate report |
| Engagement rate ranking | The ad's expected engagement rate; engagement counts all clicks, likes, comments and shares (tooltip) | |
| Conversion rate ranking | The ad's expected conversion rate, against ads with the same optimisation goal competing for the same audience (tooltip) | Some products have naturally lower conversion rates |

**Why the system behaves this way, and what they are not.** Each diagnostic assesses the ad's past performance in the auction over the selected date range; it is a report, not a setting. Meta's position is explicit: the diagnostics are not inputs to the ad auction `[M]`. They apply to ads only (campaign and ad set rows show blank) and are labelled "estimated" `(UI, 2026-11-30)`. They are not available for ads with fewer than 500 impressions `[M]`. Meta's pages use the labels below average, average and above average; no cut-offs for the bands are published `[M]`.

**Where you see them.** In the default Performance column preset; for a custom preset add them via Ads tab → Columns → Customise columns → Quality ranking, Engagement rate ranking, Conversion rate ranking → Apply `[M]`. In the account observed on 2026-11-30 a fourth, unticked column, "Creative diversity", sat beside the three, with a tooltip calling it estimated and in development; no Meta page documents it, so treat it as an observation only `(UI)`.

**How Meta says to read them `[M]`.**

| Pattern | Meta's reading | Suggested direction |
|---|---|---|
| Quality below average | The ad is perceived as low quality | Fix the creative, target audiences likely to rate it highly, avoid low-quality attributes |
| Conversion rate below average, quality and engagement average | The ad is not producing conversions | Improve the call to action or post-click experience, or target higher-intent audiences |
| Engagement rate below average, quality and conversion average | The ad is not sparking interest | Make it more engaging or target more interactive audiences |
| All three below average | Room for improvement across the board | Test targeting, creative, optimisation goal and post-click |

Moving a ranking from low to average matters more than moving it from average to above average `[M]`.

**Decision it drives.** Use them to diagnose an under-performing ad, not to optimise an ad that already meets its objectives; a below-average ranking can be acceptable for a high-performing ad, and a high ranking neither is the goal nor guarantees more results `[M]`. Diagnostic workflows in [11-diagnostics](11-diagnostics.md).

**Common mistakes.** Believing a ranking moves the ad in the auction; optimising for the ranking rather than for the objective; judging an ad with fewer than 500 impressions; expecting a column at campaign level.

Sources: T01-B official#F12–F18, F61–F65; ui#UI3-F43–F47; official#S45 (dated note, no fact row).

### 2.10 Overlap, fragmentation and ad volume

**What auction overlap is.** Auction overlap occurs when ads from the same advertiser target overlapping audiences and several of them enter the same auction `[M]`. The rule Meta states: when two or more ads from one advertiser enter the same auction, only one competes and the others are excluded, so your own ads do not bid against each other `[M]`. Meta words the choice in two ways on different pages: one says only the ad with the highest total value competes; the auction-overlap article says Meta enters the ad set with the best performance history and prevents the others from competing `[M]`. The consequence is the same either way. Running ads from separate ad accounts may not avoid this, because the system may identify them as the same advertiser `[M]`.

**Why it still costs you.** The cost of overlap is not that you outbid yourself. The cost is that the losing ad sets get fewer chances to win, so they deliver less and learn more slowly `[I]`, consistent with Meta's statement that overlap can stop an ad set from spending its full budget or from reaching enough results to leave learning, that cost per action is usually worse during learning, and that too much overlap across a Page gives less predictable performance, especially when scaling budget `[M]`. For ad sets in one auction, Meta says the system enters the one with the best performance history and blocks the others `[M]`.

**Overlap is asymmetric: an example `[I]`.** Suppose audience S has 100,000 accounts and audience L has 10,000,000, and 80,000 accounts are in both. Measured against S, the overlap is 80,000 ÷ 100,000 = 80%. Measured against L it is 80,000 ÷ 10,000,000 = 0.8%. The small audience is mostly contained in the large one; the large one is barely affected. Meta says overlap is more likely to hurt ad sets that target the smaller of two overlapping audiences `[M]`. The Audiences tool shows the overlap for up to five selected audiences (Actions → Show audience overlap) and is useful only for audiences of at least 10,000 accounts; the percentage changes with which audience is selected `[M]`.

**Meta's thresholds.** Meta publishes no numeric threshold for auction overlap rate; it says in its guidance that overlap can be diagnosed through Opportunity score recommendations in Account overview or an automated rule `[M]`. The "keep overlap below 20%" figure is not on any Meta page read (section 4).

**Reducing it, per Meta.** Consolidate campaigns across fewer ad accounts; combine similar ad sets and their budgets; turn off overlapping ad sets, especially learning-limited or lowest-result ones, and move their budget to the active ad set so optimisation events stay similar or higher `[M]`. Automated rules can notify you or combine ad sets when audience fragmentation is detected `[M]`.

**Fragmentation: three forms.** In an official Meta video, audience fragmentation is several ad sets with similar audiences competing; creative fragmentation is different images or messages for similar audiences, which dilute impact and make learning harder; budget fragmentation is spend spread over so many ad sets that each lacks adequate budget `[E]`. Meta's fix: combine ad sets with similar audiences, creatives or budgets `[E]`. Too many ad sets means each gets fewer chances to learn and fewer results, so they stay longer in learning `[M]`. Meta's position is to consolidate: fewer ad sets, each with enough conversions `[M]`. Ad sets still need to be separate for some purposes (by product or audience, use value rules (bid rules for chosen audiences, placements or conversion locations), value optimisation or Advantage+ catalogue ads; by location, use item-based local inventory, omnichannel ads or conversion location value rules); for reporting by audience, use breakdowns rather than separate ad sets `[E]` `[M]`.

**Worked example: how many ad sets can a budget support?** Meta's formula, from its 2026-10-21 peak-season post: weekly budget ÷ (cost per result × 50) = the largest number of ad sets that budget can support, so that each can reach about 50 results a week `[M]`. With a weekly budget of USD 1,400 (USD 200 a day) and a cost per result of USD 25: 1,400 ÷ (25 × 50) = 1,400 ÷ 1,250 = 1.12, so one ad set. With a weekly budget of USD 5,000: 5,000 ÷ 1,250 = 4, so four ad sets `[I]`. Meta says to run it on your own account before peak season.

**Ad volume.** Meta gives no recommended number of ads per ad set. Its guidance is to decrease ads per ad set while keeping creative diverse, since one ad can hold up to ten creative assets, and to use multiple text optimisation and dynamic creative instead of several ads for text and creative variants. Its stated reason: too many active ads means each ad delivers less often, fewer ads exit learning and more budget is spent before optimisation. The hard limit is 50 ads per ad set `[M]`. Inside an ad set, the system shows the ad most likely to achieve the lowest cost per optimisation event for the given person, so ads are not delivered equal numbers of times; over time it gives the better ads more delivery `[M]`. Meta also cites Nielsen research that more than 50% of auction outcomes can be attributed to visually diverse creative, and recommends diversifying settings, characters, emotions and product benefits (a cited figure; the Nielsen source was not checked) `[M]`. All specific ad-count numbers you may see (2–3, 3–10, 6, 20+) are opinions (section 3).

**Where you see it.** Opportunity score recommendations (2.12), the automated rule "Reduce auction overlap" (named by a practitioner), the Audiences overlap tool, and the Delivery status. First-time impression ratio and auction overlap rate were not found as columns in the account observed on 2026-11-30 `(UI)`; the older Inspect tool is retired (2.11).

**Decision it drives.** How many ad sets to run, whether to merge them, how many ads to put in one ad set. Structure in depth: [03-campaign-structure](03-campaign-structure.md).

**Common mistakes.** Believing your own ad sets bid against each other; keeping a "20% overlap" rule; splitting an audience into many ad sets merely to report by audience; running more ad sets than the budget can feed with 50 results a week each.

Sources: T01-B official#F46–F51, F68, F71–F75, F135–F136, F146–F152, F168, F170, F176; youtube#F2, F83–F86; official (limit of 50 ads per ad set per rulings, T3); T01-A official#F24, F26, F68.

### 2.11 Audience saturation, frequency, first-time impression ratio and the breakdown effect

**Reach and frequency, with an example.** Reach counts accounts that saw the ads at least once; frequency is impressions ÷ reach `[M]`. Example `[I]`: an ad set delivers 28,000 impressions in a week to 10,000 accounts; frequency = 28,000 ÷ 10,000 = 2.8, meaning each account saw the ad 2.8 times on average.

**Audience saturation.** Meta defines it as a high percentage of your audience having seen your ads without taking action, and advises considering a larger audience to avoid audience fatigue `[M]`.

**First-time impression ratio.** The percentage of an ad set's daily impressions that come from people seeing the ad set for the first time; calculated as Meta Accounts reached for the first time divided by impressions `[M]`. Example `[I]`: 5,000 impressions yesterday, of which 1,200 went to accounts new to the ad set: ratio = 1,200 ÷ 5,000 = 24%. Meta's interpretation: if it drops significantly along with the ad set's performance, it may be time to broaden the audience or find a new one; Meta gives no numeric threshold `[M]`. Thresholds you may read (above 30–40%, "act below 15%", 10–20%) are vendor, AI or creator figures, not Meta's (sections 3 and 4).

**Frequency controls.** Meta's page on frequency controls covers reservation (Reach and Frequency) buying: target frequency (an average weekly frequency, for campaigns of seven days or longer, best for two to four weeks) and frequency cap (a limit per person per period), with campaigns booked at a fixed CPM `[M]`. The sources read contain no Meta statement on frequency caps for conversion-optimised delivery (section 4 lists an AI answer).

**Creative fatigue.** Meta defines it as an audience having seen the same creative too many times, so people may engage less and cost per result rises. The Delivery column can show "Creative limited" (cost per result above past ads but less than twice as much) or "Creative fatigue" (at least twice as much), relative to your own past ads. Recommendations apply only to ad sets with one creative (with listed exceptions) and are not available with the sales objective before the ad set is active; Meta's advice is to add materially different creative, expand the audience or try Advantage+ creative `[M]`.

**Tools.** The Inspect tool that older guides describe (with saturation and overlap charts) is retired: no Meta article exists for it, one named practitioner reports it removed (updated March 2025), and the account observed shows "View charts" (an Insights panel with Performance, Budget and Actions tabs, read-only) instead `(UI)` `[P]`. Do not rely on its chart groups; they are history.

**The breakdown effect.**

*What it is.* Meta defines the breakdown effect as a misinterpretation: people think the system shifts impressions and spend between placements or ad sets when it is designed to maximise results for the campaign as a whole `[M]`. Plainly: when a report breaks results down by placement, ad or ad set, the rows can look inefficient even though the total is what the system optimises.

*Why it happens.* It arises where pacing (spend the budget over the schedule) meets automation (machine-learning delivery). At the start the system delivers to several options to see which drives results, so early cost per result differs from the final one `[M]`; after that, spend goes where the system expects the next results to be cheapest, which is the mechanism the worked example below illustrates `[I]`.

*Meta's example, simplified by Meta and not account data `[M]`.* An engagement campaign with two placements. Day-one cost per result: USD 0.35 on Facebook Stories and USD 0.72 on Instagram Stories. In the end Instagram Stories had a cost per result of USD 1.46 on USD 450 of spend and Facebook Stories USD 1.10 on USD 50. Arithmetic on those figures `[I]`: Instagram Stories ≈ 450 ÷ 1.46 ≈ 308 results; Facebook Stories ≈ 50 ÷ 1.10 ≈ 45; total ≈ 353 results for USD 500, about USD 1.42 each. The cheaper-looking placement received only a tenth of the money.

*A worked example of the mechanism `[I]` (invented numbers).* Placement A has a small pool of easy results: the first USD 50 buys 50 results (USD 1.00 each), but the next USD 50 buys only 25 (USD 2.00 each at the margin). Placement B has a large pool at a steady USD 1.50 per result. The system spends USD 50 on A and USD 150 on B: 50 + 100 = 150 results for USD 200, average USD 1.33. The report shows A at USD 1.00 and B at USD 1.50, and an advertiser concludes "cut B". Suppose USD 50 is moved from B to A, so A gets USD 100 and B keeps USD 100: 50 + 25 from A, 66.7 from B: 141.7 results for the same USD 200, so results fell. B's higher average cost was cheaper than A's marginal cost. A row's average cost does not tell you what the next dollar would buy.

*Meta's evaluation rule.* With Advantage+ campaign budget, evaluate at campaign level; without it, at ad set level; with several ads in one ad set, at ad set level; do not judge a placement or ad alone. Meta also warns that deciding by one placement's cost per result at an early or partial point may not match the final result `[M]`.

*Where you see it.* The Breakdown icon (by object, time, delivery or action); breakdown → delivery offers Placement, Platform, Reels trending topic, Time of day (ad account time zone, last 13 months) and Media type. There is no explicit "breakdown effect" label `(UI, 2026-11-30)`. Statistical modelling may be used in breakdowns where conversion data is missing or partial `[M]`.

*Decision.* Judge at the level where the budget is decided and over a full week; turn any suspicion about a row into a test rather than a manual override. *Mistake.* Cutting the row with the highest average cost.

Sources: T01-B official#F95–F99, F125, F127, F130–F133, F140–F144, F153, F214–F221; ui#UI3-F48, F50, F51; practitioner#F144, F166; T0 rulings (reach, frequency, impressions).

### 2.12 Opportunity score

**What it is.** A 0–100 score shown in Ads Manager that reflects how many of Meta's recommendations you have applied, with recommendations ranked by estimated performance impact; Meta labels it as in development and may evolve `[M]`. It measures optimisation, not performance: it does not reflect actual or future performance, a high score does not guarantee better results, and a low score is no reason to turn off campaigns `[M]`. Meta states that applying recommendations is the way to raise it and that dismissing one does not change the score; dismissal applies only to that campaign, so the score can stay below 100 when some recommendations cannot be applied `[M]`.

**How points work.** Each recommendation's point value depends on business type, objective, characteristics, budget allocation and experiment results; recommendations include best practices and also errors and warnings (formatting, missing information, policy violations) `[M]`. Meta's example: a score of 60 can rise 35 points by fixing audience fragmentation and 5 points by enabling Advantage+ placements, giving up to 100 if both are applied `[M]`. Meta does not publish the full list of recommendations, their point values or how estimated impact is calculated (section 5).

**Where you see it.** In Account overview, on the Campaigns tab and when creating an ad `[M]`; with a restricted account the observed screen showed "We can't calculate a score when your account is restricted", and Meta says the score does not appear if the ad account has an error `(UI, 2026-11-30)` `[M]`. For software, Meta's developer documentation (2026-11-03) describes recommendation stages (before creation, while creating, for active objects) and returns fields such as the score, points lift per recommendation, a lift estimate (for example "Up to 8% lower cost per result") and the level (ad set, campaign or ad account); the lift estimate for eligible campaigns uses a new data source from 2026-05-04 `[M]`.

**Update timing: Meta's pages differ.** An older Help Centre page says the score may not update in near real time and that a campaign with several errors gets no points until all errors are fixed; the 2026-11-03 developer documentation says the score is refreshed near real time after changes and after applying recommendations. Both are Meta pages; the developer page is newer and they are not reconciled `[M]`. Consolidation and fragmentation recommendations ("combine ad sets") and creative fatigue recommendations appear through the score when eligible `[M]`.

**What Meta says about its effect.** The percentages Meta has attached to adopting recommendations (5%, 12%, 8%, 7–9% reductions in cost per result or cost per acquisition (CPA), from several dates, with no method) reached the sources read only through trade press and are listed in section 3, not here.

**Decision it drives.** Treat recommendations as hypotheses; check them against your objective and measurement before accepting; do not optimise for the number. **Common mistakes.** Reading the score as a performance grade; switching off a campaign because the score is low; expecting 100 to be reachable when some recommendations are dismissed or inapplicable.

Sources: T01-B official#F52–F60, F75, F145, F156–F160; ui#UI3-F49; changelog#F61.

### 2.13 What moves CPM

CPM was defined in section 1 (cost of 1,000 impressions) and is an outcome of many things; Meta publishes no data on what drives it for an advertiser (section 5). The following is sorted by how well the sources read support each statement.

**Tier 1: what Meta states.**
- For a conversion ad set, judge by the optimisation event, not the campaign objective: a high CPM can be acceptable because the system may buy costlier impressions to get a lower cost per conversion; the optimisation event is what the system bids on `[M]`.
- The delivery system uses machine learning to minimise each ad's cost per optimisation event, learning from each impression where, when and to whom to show it; the ad set with the most results is not necessarily the one with the lowest cost per optimisation event, because delivery uses predicted future performance `[M]`.
- Advantage+ placements (Meta's automatic placement selection) select the least expensive optimisation events across all placements, not the lowest average cost per placement. Meta's example: eleven opportunities across Facebook, Instagram and Audience Network; turning off one placement raised overall cost per optimisation event from USD 3 to USD 3.25. A placement with a higher average cost is not necessarily inefficient `[M]`. Meta recommends Advantage+ placements and broad audiences to give the system more flexibility `[M]`.
- The learning phase (2.7): cost per result is usually higher during it `[M]`.

**Tier 2: follows from the mechanism and arithmetic `[I]`.**
- Cost per result = CPM ÷ (1,000 × result rate) (2.3). A high CPM with a high result rate can mean a lower cost per result than a low CPM with a low result rate. Example: CPM USD 40 with a 4% result rate gives 40 ÷ (1,000 × 0.04) = USD 1.00; CPM USD 10 with a 0.5% rate gives 10 ÷ (1,000 × 0.005) = USD 2.00.
- In the 2020 formula, a lower estimated action rate or lower quality must be offset by a higher bid to reach the same total value (2.2). If what is charged tracks the bid needed to win, a weaker ad faces a higher cost per impression. Meta does not state that link. It matches the advertiser-controllable CPM drivers a practitioner lists (a low estimated action rate; low-quality ads detected through user feedback).
- A narrower set of eligible auctions (narrow audience, removed placements) gives the system less to choose from, in line with Meta's advice that flexibility helps find lower-cost conversions `[I]`.

**Tier 3: practitioner observations `[P]` (section 3).** Competition (seasonal spikes before Black Friday), restrictions the advertiser imposes, the first days of an ad set. These are observed in individual accounts without datasets.

**Tier 4: platform-wide figures that do not map to your CPM `[E]`.** Meta's Q4 2025 results (call 2026-01-28): ad impressions up 18% year on year and average price per ad up 6%. These describe all advertisers together; no Meta page read explains how "average price per ad" relates to an advertiser's CPM.

**Where you see it.** The CPM column; breakdowns by placement, time and delivery (2.11). **Decision it drives.** Optimise for cost per result or return, not for a low CPM; remove self-imposed restrictions before chasing a cheaper audience. **Common mistakes.** Judging a conversion ad set by its CPM; turning off the placement with the highest cost per result; reading earnings figures as your own CPM trend.

Sources: T01-B official#F67, F69–F70, F128, F154–F155; engineering#F67, F110; practitioner#F152–F154.

## 3. Practitioner evidence

Everything here is `[P]` unless marked: named practitioners, agencies, vendors and trade press, with the conditions where given. Vendor and agency sources sell tools or services and are flagged "vendor" where the sources read flag them. None of it is controlled testing unless stated; no independent test of learning-phase effects or of ranking-stack effects on an advertiser's results was found.

### 3.1 Auction and total value

| Who, when | What | Conditions and data | Versus section 2 |
|---|---|---|---|
| Loomer (named practitioner), 2025-09-17 | The auction is not won by the highest bidder; the three inputs are bid, estimated action rate and ad quality; Meta publishes no exact equation. Most advertisers should focus on ad quality rather than chase the highest or lowest bid. | Illustrative example only: a lower-bid ad with a much higher estimated action rate is favoured over a rival bidding twice as much | Agrees. Section 2.2 gives the 2020 formula; Loomer correctly says no current equation exists |
| Loomer, same piece | Optimisation (the performance goal) and Andromeda decide which ads enter the auction; the auction then decides which eligible ad is shown | Conceptual | Agrees with 2.1 and 2.8 |
| Loomer | Bids are dynamic per auction; advertisers influence them only through optional minimum or maximum bids or cost-per-result goals; the manual element mattered more in the old days | Opinion | Consistent with 2.6 (bids are adjusted by pacing) |
| PPC Land (trade press), 2026-10-28 | An ad not shortlisted by retrieval never reaches the auction | Reading of Meta's engineering post | Agrees with 2.8; Meta's post is the source |

Sources: T01-A practitioner#F1–F2, F4; T01-B practitioner#F56, F111.

### 3.2 Pacing and daily spend

| Who, when | What | Conditions and data | Versus section 2 |
|---|---|---|---|
| Japanese practitioner posts, 2026-03-24 and 2026-03-26 | "Push Delivery": a new ad gets a temporary priority share of an existing campaign's daily budget for 1 to 7 days with no added budget; up to 20% of the existing daily budget suggested; works only on campaigns using the maximise-conversion-value setting; learning from the push period carries over without reset | Rollout reported at about 5% of advertisers, full rollout planned for July 2026; not on any Meta page read | Not covered by section 2; unverified. Do not rely on it |
| Academic paper (arXiv 2106.09503, 2021) | A regulariser for pacing in auction markets that targets a distribution of impressions across a user population, not only total spend | Non-Meta paper; real internet-advertising data; Meta authorship unverified | Background to the idea of pacing only; says nothing about Meta's system |

Sources: T01-A social#F53–F58 (Push Delivery); cluster 4 academic note (arXiv 2106.09503).

### 3.3 Learning phase

| Who, when | What | Conditions and data | Versus section 2 |
|---|---|---|---|
| Lebesgue (vendor, ad tool), 2026-09-21 | Exit at about 50 optimisation events per ad set within 7 days; purchase-optimised ad sets need about 50 purchases; below the threshold the status is Learning Limited, which is a forecast, not a penalty | Restates Meta's documentation | Agrees |
| PPC Land, 2026-09-23 | Same threshold, "after the last significant edit"; the Learning Limited label does not stop delivery | Cites the Business Help Centre | Agrees |
| RocketShip HQ (agency), 2026-09-22 | Learning counts at ad set level, not per ad; browser Pixel events and server-side Conversions API events both count | House policy and restatement; vendor | The first agrees with Meta's ad-set unit; the second is not on a Meta page read |
| Lebesgue | Restart list at ad-set level "attributed to Facebook": targeting, placements, optimisation event, adding a new ad, bid strategy, bid amount, a budget increase of more than 20%, pausing 7 days or longer; creative changes including call to action and landing-page URL; each restart resets the 7-day window, so an often-edited account may never exit | The "20%" and the call-to-action and URL detail are not on any Meta page read | Partly disagrees: Meta gives magnitude, not 20%; placements are not on Meta's list as read |
| PPC Land, 2026-09-23 | Significant edits "per Meta": targeting, placements, optimisation event, bid strategy, adding a new ad, pausing for more than seven days, large budget or bid changes | Secondhand | Boundary differs: Meta says "seven days or longer" (the official wording settles it) |
| Loomer, 2025-10-15 | A new ad published into an active, performing ad set did not restart learning, although Meta's guidance implies it should; budget can rise more without re-entering learning when Meta classifies the ad set as high-performing and notifies the advertiser | One observation (n=1); the second point is not on a Meta page read | Disagrees with Meta's list on one case; weak evidence |
| Loomer, 2025-05-19 | The learning phase tests assets on small samples, so early results may not predict later performance | Opinion | Consistent with 2.7 and 2.11 |
| Lebesgue | Ad sets still in learning had about 10% lower customer acquisition cost (CAC) than those that had exited | Vendor's own data, no sample size | Opposite to Meta's "usually higher cost during learning"; unexplained, so treat Meta's statement as the authority |
| Meta, footnoted claim (date not read) | Advertisers with under 20% of spend in learning could cut cost per purchase by up to 68% | The footnote and guide were not readable; no current Performance 5 page was found | Meta's claim, not independently verified `[M]` |
| Social post by Mathias Schrøder (a named practitioner), 2024-03-18 | Exit after about 50 events in seven days; ad sets that exited learning had 19% lower cost per result; the same post repeats a 68% figure with no source | "Study" not identified | Direction agrees with Meta; the 19% and 68% figures have no source `[S]` |
| Schrøder | Re-entering learning does not wipe prior learnings; the ad set recalibrates on old plus new data; learning is per ad set | Attributed to Meta, unconfirmed | Unresolved: Meta says the status resets and does not say what happens to the data |
| Vendor reports via PPC Land | The threshold fell to 10 events for purchase and app-install campaigns in June 2024; Advantage+ shopping campaigns can exit after 25 purchases (August 2026) | Vendor reports, no Meta source | Disagree with the 50 figure Meta still gave on 2026-10-21; unconfirmed |
| PPC Land timeline | "Active (learning)" appeared in 2017 and "Learning Limited" in 2019 | Secondhand | History only |
| PPC Land and Relevant Audience, 2026-10-25 and 2026-10-26 | The 28% figure in Meta's post uses lift data from 2024 and 2025; the post is tagged small-business advice, not research | Trade press | Confirms the figure is Meta's but questions its vintage |
| Creator videos with screens shown (named in the video sources read for this knowledge base) | Account share of spend in learning is read in Account Overview; one account spent USD 50,000 over 7 days with 24% in learning; rebuilds or seasonal changes push the share to 50–70%; an ad set launched 18 February reached 50 purchases on 11 March; a new ad set at 13 of 50 purchases swung daily cost per purchase (USD 20, 40, 80) while ROAS stayed near 3.5 | Screens shown by the creators; single accounts | Not in section 2; illustrate that cost per result is volatile during learning, consistent with Meta |
| Client partner via PPC Land, 2026-04 | Agents with write access can trigger repeated learning resets through frequent edits | Secondhand LinkedIn post | Follows from the significant-edit list; no data |

Sources: T01-A practitioner#F7, F11–F14, F25–F27, F134, F140; social#F35–F37, F42, F44; youtube#F46–F57; official#F31.

### 3.4 The ranking stack

| Who, when | What | Conditions and data | Versus section 2 |
|---|---|---|---|
| Triple Whale (vendor) | Four interlocking systems: GEM, Lattice, Andromeda and "UTIS" (a user survey calibrating late ranking); sequence learning is a capability inside Lattice; Lattice "makes the delivery decision" | UTIS figures (63.2% precision against 48.3%) unsourced | Disagrees with Meta's engineering on Lattice's role and on sequence learning being separate; UTIS is not on any Meta page read |
| Brainlabs (agency), 2026-02-10 | A major Lattice update rolled out; it adds organic engagement signals to ad delivery and rewards creative that earns engagement; engagement, conversion and reach models learn from shared behaviour | Interpretation, announcement date unknown | Meta's 2026 pages describe cross-goal learning; the organic-engagement claim is an agency reading |
| Loomer, August 2025 | Andromeda is the retrieval step only; many changes attributed to it also involve GEM and Advantage+ defaults | Opinion | Agrees with 2.8 |
| AdExchanger, quoting Mile Marker (agency) | Creative is exhausted quickly, so volume matters more; 20+ creatives per ad set is often counterproductive; Andromeda does not replace strong signals, clear objectives and creative quality | Agency view, no data | Partly consistent with Meta's ad-volume guidance (2.10) |
| PPC Land on Meta earnings calls | Andromeda +14% ads quality on Facebook (Q3 2025); Lattice and GEM raised conversion rate on landing-page-view ads by more than 6% (Q1 2026); GEM plus user-understanding models gave 8.3% more clicks and 15.7% conversions on Facebook (Q2 2026); a 1.6% off-site conversion lift; about 100 models cut by October 2025 through Lattice; Andromeda on Nvidia, AMD and MTIA chips | Trade press relaying remarks | The transcripts were later read: the 14%, more-than-6%, 8.3% and 15.7% figures are as Meta's CFO stated them; the calls credit the 1.6% off-site lift to the Adaptive Ranking Model, not to GEM |
| CFO remarks, 2026-07-29, via trade press | Meta deployed its first generative model into the ads retrieval system; gain not quantified, Andromeda not named | Needs transcript check | Consistent with the GenRecs row in 2.8 |
| Vaizle (vendor; 9 accounts, 30 logged tests, 2025-10-15 to 2025-12-11) | After Andromeda some accounts spent in bursts or underspent despite healthy budgets and CAC moved on days with no changes; one campaign, one ad set and many ads did not hold up consistently | Vendor, no control group, no baseline volatility | Not explained by section 2; uncontrolled |
| 1ClickReport (vendor) | The 2026 GEM generation is not a campaign setting and a platform average implies no advertiser outcome | Analysis without data | Agrees with Meta's "no setting" statement |
| Precis (Minna Vainio), July 2026 | Ads sharing an "Entity ID" compete for the same audience pool | Meta has not documented such an identifier | Unsupported |
| Common Thread (agency) | Adaptive Ranking Model paper dated 31 March 2026, live first on Instagram; its FAQ says Q4 2025 launch | Internal date conflict in the same article | Meta's post date (2026-03-31) is the authority |

Sources: T01-B practitioner#F63–F65, F76, F78, F87, F89, F101–F102, F116, F121–F123, F127, F162–F165, F169–F170.

### 3.5 Ad relevance diagnostics

No practitioner source in the sources read tests the diagnostics or their effect on delivery.

Sources: T01-B cluster 6 (no practitioner source read).

### 3.6 Overlap, fragmentation, ad volume and structure

| Who, when | What | Conditions and data | Versus section 2 |
|---|---|---|---|
| Loomer, 2025-03-01 | Own ads do not bid against each other; only the highest total value enters; overlap can repeatedly stop an ad set delivering; judge overlap by performance, because a large audience, big budget or high performance can offset it | Opinion with the Meta rule | Agrees with 2.10, including that Meta gives no threshold |
| Bram Van der Hallen (advertiser, LinkedIn), 2025-11-27 | Consolidated single-campaign setups bring reach but "impact doesn't follow"; falling cost per result can come from retargeting inside mixed-funnel campaigns | Opinion | Questions Meta's consolidate-first position |
| Singular (cross-channel vendor data), 2026 | The median advertiser launches 13 new creatives a week; the top 10% of creatives capture 75–95% of spend; above 1,000 creatives, over 90% of spend goes to the top tenth | Social, Search and Display combined; not Meta-only | Consistent with Meta's statement that ads are not delivered equally |
| One advertiser, via PPC Land | Merging three USD 50-a-day ad sets into one USD 150-a-day Advantage+ campaign lifted ROAS from 1.8 to 3.2 | Anecdote, no test design | Consistent with consolidation guidance; not evidence |
| Meta's festive-season guide (2025-11-16, as reported) | At least three asset types; discourage several ad sets aimed at similar audiences | Press report; official check needed | Consistent with 2.10 |
| Ad-count recommendations | 2–3 (AI assistant), 3–10 (a creator), 6 at most (older advice), 20+ (agency creator, 1,200+ accounts); AdExchanger says 20+ is often counterproductive | Opinions, no data | Meta gives no number; the only hard limit is 50 |

Sources: T01-B practitioner#F63–F65, F95–F98, F110, F119, F141, F155–F156; youtube#F41, F55, F81.

### 3.7 Opportunity score

| Who, when | What | Conditions and data | Versus section 2 |
|---|---|---|---|
| Meta statements as relayed by Social Media Today and PPC Land, 2025-05 | 5% median decrease in cost per result for advertisers who adopted recommendations, "during early tests" | No method or sample | Meta says a high score does not guarantee performance |
| Meta, 2025-06-09 | 12% median decrease in cost per result for adopters, "during testing"; score made available globally | Reported by trade press; no test design | As above |
| Meta via B&T partner content, 2025-12 | 8% median decrease for large advertisers who adopted recommendations | Vendor-bias, partner content | As above |
| Meta test as reported | 7–9% average CPA improvement for AI optimisations and a combined score plus streamlined Advantage+ setup | No sample size; the two sources describe the test differently | As above |
| flyadeal case (vendor partner content) | ROAS up 11.5 times and purchases up 7.5 times after adopting Advantage+ audience and placement recommendations | No baseline | Single case |
| Loomer | The score is account-level at the top of the table view; applying every recommendation should give 100, but the full list is not published | Opinion | Meta's pages say the score appears in Account overview and Campaigns and covers campaigns, ad sets and ads; the account-level claim is not on a Meta page read |
| Hunch (vendor) | The score measures alignment with Meta best practices, not results | Vendor | Agrees with Meta |

The three cost reductions (5%, 12%, 8%) come from different dates, are relayed by press and have no published method; do not average or compare them.

Sources: T01-B practitioner#F33, F35–F41, F130–F133, F158, F160–F161; social#F46.

### 3.8 Saturation, frequency, first-time ratio, the breakdown effect and the Inspect tool

| Who, when | What | Conditions and data | Versus section 2 |
|---|---|---|---|
| Loomer | Audience is stale when rising frequency or reached ratio, flattening reach or a falling first-time impression ratio coincides with rising cost per optimised action; then enlarge the audience or use new ones | Heuristic; no numeric first-time threshold | Agrees with Meta's wording; adds the combination of signals |
| Triple Whale (vendor) | Aim for 10–20% of monthly impressions being new reach | "Not a Meta threshold" | Meta gives no number |
| Loomer, 2025-03-01 | The Inspect tool was removed; the clock icon now marks significant edits | Not confirmed by Meta | Agrees that the tool is retired (see 2.11) |
| Loomer | Expansion tools (Advantage Lookalike, Detailed Targeting, Custom Audience) may make audience saturation metrics unusable because there is no fixed audience boundary | Speculation | Not in Meta pages |
| Loomer | Breakdown effect: spend can shift to an asset whose average cost is higher, so the early best-looking asset ends with a lower average; his examples: USD 100 daily budget split 80/20 between ad sets with USD 4.00 and USD 2.00 CPA; ad 2 ending with 80% of spend and a higher average CPA; manual overrides usually reduce efficiency | Illustrative | Agrees with Meta's explanation and the worked example in 2.11 |
| Loomer's segment tests | An Advantage+ Audience ad set with no suggestions (Sales objective, US, Canada, UK, Australia, about USD 270 per ad set) put 35.4% of spend and 23.7% of impressions on the engaged audience and existing customers, whose CPM was almost double; a 2024 test with segment audiences as suggestions put 26% of budget there | One advertiser, small tests | Not generalisable; segment definitions are in [03-campaign-structure](03-campaign-structure.md) |

Sources: T01-B practitioner#F42–F51, F81–F85, F93, F144–F146, F166; youtube#F22, F25, F88, F92–F95.

### 3.9 CPM

| Who, when | What | Conditions and data | Versus section 2 |
|---|---|---|---|
| Loomer | CPM is not a KPI; change it only by removing self-imposed restrictions (original audiences, demographic limits, narrow geography, removed placements); also low estimated action rate and low-quality ads. Competition (seasonal spikes beginning before Black Friday), the learning phase and unexplained randomness are outside advertiser control | Observed in his accounts; no dataset | Agrees with Meta's "judge by the optimisation event" |
| Loomer, 2024 | A lead campaign with near-identical settings had a CPM 3.2 times higher for the second offer; leads per impression were 0.59% against 0.41%, so the cost gap came from CPM, not conversion rate | US, Canada, UK, Australia; one advertiser | Consistent with the identity in 2.13 |
| Backbone Media (secondhand) | CPM inflated 10 times in February 2024 with volatile ROAS | No method | Unverified |
| Singular (vendor, cross-channel) | Display average CPM near USD 0.8; Social conversion rate near 8.8% in performance verticals | Partial read | Not Meta-specific |
| Tinuiti (agency, via a summary post; Q4 2025 data) | Instagram Reels impression share 29%, passing Feed at 27%; Meta ad spend up 17% year on year; CPM growth slowed to +8% from +15% a year earlier, attributed to more Reels inventory | The report was not read | Platform-level; not an advertiser CPM |
| PPC Land on Meta's Q3 2025 results | Impressions up 14% and average price per ad up 10% year on year | Needs official check | Compare Meta's Q4 2025 figures in 2.13 |

Sources: T01-B practitioner#F101, F108, F151–F154, F157; social#F66–F67; youtube#F40.

## 4. Field hypotheses (untested)

Everything in 4.1 is `[S]`: social posts and creator videos, without disclosed data unless stated. Each is phrased as a hypothesis, with a way to test it. The test designs are ours `[I]`; none has been run. Section 4.2 lists answers from AI assistants `[A]`, which are not Meta pages.

### 4.1 Social posts and creator videos `[S]`

**Auction and total value**

| Who, when | Hypothesis | How one could test it | Versus section 2 |
|---|---|---|---|
| Social author "J.", 2025-11-18 | Total value = (bid × estimated action rate) + "user value", and the auction is Vickrey-Clarke-Groves | Not testable from outside: units and prices are unpublished | Differs from the 2020 formula (ad quality, not "user value"); the VCG claim has no source (see 2.5 for the labelled background note) |
| Same author | Event Match Quality below 6 lowers auction standing; Pixel plus Conversions API tracks 20–40% more conversions together | Compare reported conversions with and without server events on matched traffic | Signal quality is [02-signals](02-signals.md); no Meta page read states either figure here |
| Social author "jason yim", 2026-10-28 | Checkout friction, shipping delays, unexpected charges and support or product satisfaction can affect whether an ad wins | Change one post-click factor and watch delivery and cost with other things fixed | Partly consistent with Meta's 2026 wording on the post-click experience (2.4); no data |
| Creator video (no date) | Ad quality is based on engagement feedback, click-through rate and hidden signals | Not directly testable | Meta does not name click-through rate; differs |
| Creator video (agency observation) | Meta pre-selects which creatives get delivery: with 100 creatives about 20 get delivery and about 80 minimal spend; low spend does not prove a creative is a loser | Launch the low-spend creatives alone in a separate campaign and compare | Compatible with Meta's statement that ads are not delivered equally (2.10); the numbers are anecdotal |
| Ben Heath (Threads), 2026-09-24 | It is normal for most of an ad set's budget to go to a few ads | Read the ad-level spend split in your own ad sets | Agrees with 2.10 |
| Creator video | An advertiser competes only with businesses targeting the same people at the same moment | Compare CPM across audiences with different overlaps with competitors | Agrees with the auction description in 2.2 |

**Pacing**

| Who | Hypothesis | Test | Versus section 2 |
|---|---|---|---|
| Creator video | Higher daily budgets let an advertiser enter more auctions per day | Compare impressions per day at two budgets, all else equal | Compatible with Meta's description that spend follows available opportunities (2.6) |
| Creator video | In Advantage campaign budget, budget moves across ad sets to pursue a combined outcome | Read spend per ad set over a week | Agrees with 2.6 and 2.11 |
| Japanese practitioner posts, 2026-03 | The "Push Delivery" toggle gives new ads a temporary share of budget | Not testable until Meta documents it | Unverified (3.2) |

**Learning phase**

| Who, when | Hypothesis | Test | Versus section 2 |
|---|---|---|---|
| Social posts, 2024-07-19 | The threshold was cut from about 50 events in 7 days to 10 events in 3 days | Track results since the last significant edit against the date the status changes to Active | Disagrees with Meta, which still gave 50 a week on 2026-10-21 |
| Ecomdrift (Threads), 2026-01-25 | Ads can improve without fully exiting learning; "Learning Limited" is not proof of failure | Compare cost per result in learning-limited ad sets against exited ones in your own account | Consistent with Meta ("not a penalty") |
| Shopify community, 2026-07-11 | 50 a week is a guideline per ad set, not a strict requirement for purchase optimisation | As above | Meta calls it what "usually occurs"; consistent in wording, silent on strictness |
| Community replies | Optimising for landing page views finds clickers who may not buy; a fresh pixel can still find buyers, but learning takes longer; test an order first to confirm the event, value and currency | Run a test purchase and check Events Manager | Event setup is in [02-signals](02-signals.md) |
| Creator videos (several) | Inconsistent ROAS is mostly ad sets stuck in Learning or Learning Limited; about 20% of spend in learning is healthy and 80% signals a structural problem; tripling an ad set's budget at 13 of 50 purchases resets progress to 0 of 50 | Record the share of spend in learning weekly and compare with ROAS | Meta lists budget changes as significant by magnitude, no percentage; the 20% and 80% figures are coaching opinion |
| Creator video | An ad set can exit with 50 purchases over 25–30 days without aggressive daily budgets | Track one such ad set | Contradicts Meta's 7-day window |
| Creator video | Meta support calls the mechanism an "exploratory algorithm" delivering broadly until exit | Not testable | Second-hand; no Meta page read says so |
| Creator video | Spending USD 700 of USD 1,000 daily on testing with ad-set-level budgets (ABO) and USD 300 on scaling with a campaign-level budget (CBO) destabilises the account | Compare account ROAS before and after moving test spend | Opinion |
| Creator video | At USD 30–50 a day and a USD 20–30 CPM an ad set gets only about 1,000–1,500 impressions a day; running 5–20 ads at that budget leaves too few impressions per ad; spend of at least USD 100 a day is more competitive; low-budget accounts lose auctions to higher bidders | Compute impressions = budget ÷ CPM × 1,000 | The creator states 1,000–1,500 impressions a day; our arithmetic on the stated inputs gives USD 30 ÷ 30 × 1,000 = 1,000 to USD 50 ÷ 20 × 1,000 = 2,500 `[I]`, so the stated range is narrower than the inputs allow; the direction (few impressions per ad) follows from the arithmetic |

**The ranking stack and platform change**

| Who, when | Hypothesis | Test | Versus section 2 |
|---|---|---|---|
| Sarah (X), 2026-04-15 | Andromeda gives a new ad a "warm start" from the advertiser's organic Reels and posts (Entity IDs); a retrieve-then-scale loop finds people who resemble an advertiser's top organic performers | Launch two identical ads, one from an account with strong organic history and one from a fresh one | Author's inference; replies dispute it; no Meta page documents an Entity ID |
| Same author | Lattice is "officially stated" to use more organic engagement signals in delivery | Not testable; no primary page linked | Unverified |
| Olly Hudson (X), 2026-04-02 | The Adaptive Ranking Model's +3% conversions and +5% click-through rate are platform-wide rather than campaign-level; a sub-100 ms latency budget with 35% model FLOPs utilisation | Not testable | Contradicts Meta's scope ("targeted users, not a global average"); the latency figure differs from Meta's "sub-second" wording |
| Dara Denney (X), 2025-12-22 | Andromeda retrieves candidates for each user and GEM narrows them using organic, paid and cross-web behaviour | Not testable | Contradicts Meta's engineering, where GEM is not used at serving time |
| Creator videos | GEM is a "superbrain" that evaluates user intent and narrows Andromeda's candidates; Lattice houses GEM and makes the final individual ad selection | Not testable | Contradicts Meta's engineering on both roles |
| Creator video (agency, 2026) | Andromeda 2.0 cut performance for accounts that had not adapted; one caption says "cutting performance in half" | Compare your account's cost per result for matched periods before and after 2026-10-28 | No data shown; Meta's post claims gains on average, with no per-account data |
| Creator video | Andromeda 2.0 was released on 28 October "after a tokenization update on October 19" | Not testable | The 28 October date matches Meta's post; the 19 October update is not on any Meta page read |
| Creator videos | Interest targeting, lookalikes and prospecting-versus-retargeting splits are made obsolete by Meta's delivery AI; poor results blamed on Andromeda are competitors outbidding on attention; sudden drops are mainly competitors running more creative variety; recent drops are often Q4 seasonal CPM spikes or outdated setups (an agency with 1,200+ accounts) | Split-test a broad ad set against an interest ad set | Opinion; audience control is [05-audiences](05-audiences.md); the seasonal point agrees with Loomer's CPM view (3.9) |
| Social author, 2026 | Account structure matters less because the algorithm finds the right ads regardless | Compare consolidated against split structures at equal budget | Disagrees with Meta, which recommends consolidation (2.10) |
| Author's inference | A low-engagement ad pays a "bad content premium" in higher CPMs | Compare CPM of high- and low-engagement ads in the same ad set | No data; possible reading of 2.13 tier 2 |
| Reply under a June 2026 post | A sudden post-click drop across many accounts may be an attribution or signal change, so check reconciled backend revenue | Reconcile platform results with backend revenue | Measurement: [10-measurement](10-measurement.md) |
| Kody Nordquist, June 2026 | 30+ brand and agency owners reported normal CPM, CTR and landing-page-view cost for 7–10 days but worse results after the click; some found a new ad account, mass creative launches, consolidation (some down to 1–2 campaigns) or a strong seasonal offer helpful | Not a test; anecdote | Post-click diagnostics: [11-diagnostics](11-diagnostics.md) |

**Overlap, volume and fragmentation**

| Who, when | Hypothesis | Test | Versus section 2 |
|---|---|---|---|
| Creator videos, 2021 | Overlapping ad sets bid against each other, so a click that should cost 20 cents can be pushed to 50 cents ("you end up bidding against yourself") | Run two overlapping ad sets against one; compare cost per result | Contradicts Meta's rule that only the highest-total-value ad from one advertiser enters; the video predates the current stack |
| Creator video, 2021 | A standard overlap rate below 20% is the Meta-approved level, above which Meta removes ad sets from the auction (attributed to a Meta account manager) | Not testable | No Meta page gives a number |
| Creator video, 2021 | Launching 20–30 interest ad sets to test and then scaling down wastes the machine learning; when first-time impressions fall and frequency rises, tighten exclusions (for example raise a video-viewer exclusion from 10 seconds to 25 or 50) | Compare against a single broad ad set | Opinion; pre-dates current delivery |
| Ash (X) | After Andromeda, for 30–45 new ads a week use 3 ad sets with 10–15 ads each rather than 8–9 ad sets with 4–5; fewer active ad sets reduce overlap and give more efficient auction pricing; a reply says moving top ads into one ad set inside a campaign-level budget (CBO) takes over spend and holds performance longer | A/B the two structures at equal budget | Meta recommends fewer ad sets; the numbers are opinion |
| Creator videos | Build creative angles in sub-dimensions (motivations, situations, objections), one ad set per persona holding several angles | Compare per-persona against per-angle structures | Opinion |
| Creator video | A "revival" campaign forces delivery for the 75% of creatives that were not selected, while the top 25% go to a scaling campaign | Check whether revived creatives deliver and at what cost | Opinion; the 20/80 observation underlies it |

**Saturation and the breakdown effect**

| Who | Hypothesis | Test | Versus section 2 |
|---|---|---|---|
| X post, no source | Performance drops 40% after four or more impressions per user | Track conversion rate by frequency band | No Meta number; Meta only defines creative fatigue relative to your own past cost (2.11) |
| Creator videos (Madgicx, sells an ads tool) | Historical average CPA does not predict what the next block of spend will buy; use marginal cost; a low historical cost may come from the system stopping delivery after an easy-to-convert group is exhausted; a budget change can make one row look better while the total gets worse; the effect "does not prove Meta is right" about where it spends, so choose the level that controls the budget and turn suspicion into a test | Hold out a placement or ad for a week and compare total results | Agrees with Meta's evaluation rule and with the worked example in 2.11; the vendor sells an ads tool |

**Dated item**

- 2024-09-15, Ben Heath post: Meta was rolling out an Opportunity Score in Account Overview `[S]`; not confirmed by a Meta page read (the 2025 rollouts are in 3.7).

Sources: T01-A social#F4, F6, F8, F10, F24–F31, F33, F37–F38, F44, F46–F58; T01-B social#F1–F8, F11, F15, F18–F21, F24–F27, F31–F33, F46–F52, F59–F62, F65; youtube#F22, F25, F40, F43, F46–F57, F88, F91–F92, F95.

### 4.2 AI-assistant answers `[A]`

Answers from Meta's AI business assistant, asked on 2026-11-30, and from creator video "Ask" tools. They are not Meta pages and were not confirmed by a cited page that was read.

| Topic | What the assistant said | Status against section 2 |
|---|---|---|
| Total value | Total value = bid × estimated action rates + ad quality; the highest total value wins, not the highest bid | Consistent with the 2020 formula; the assistant gave no source |
| Estimated action rate | Longer list: past purchases or leads of similar people, historical click and conversion rate, negative feedback, creative quality, landing page, device, placement, competition, time since last seen; worked probability of 2.3% | Not on the official list (2.3); unverified |
| Ad quality | Includes landing-page experience and relevance to the person | Landing-page experience matches Meta's 2026 wording on the post-click experience; "relevance to the person" does not appear in it |
| Price | The winner pays the minimum needed to keep its total value just above the second-place ad | Matches the labelled background note in 2.5; not on a current Meta page |
| Pacing | Budget pacing is always on; bid pacing applies only with cost-control strategies and adjusts the bid hour by hour | Meta says each bid strategy uses a different pacing type and does not describe which; unverified |
| Overspend | Up to 25% over the daily budget in a day | The pre-October-2025 figure; Meta's current figure is 75% (2.6) |
| Learning | The target is about 50 events in 7 days, the same for every goal and not lowered for purchases; a change over 20% is significant (100 to 130 restarts, 100 to 110 usually does not); scale 10–20% every 2–3 days | The 50 matches Meta; the 20% is not a documented threshold; the Shops ads thresholds in 2.7 are a separate case |
| Diagnostics | They do not directly change delivery but matter through quality and estimated action rates; below-average bands are the bottom 10%, 20% and 35% of competing ads | The "not directly" part agrees with Meta; the indirect-effect claim is on no Meta page (Meta says only that the diagnostics are not auction inputs); the band cut-offs are on no Meta page |
| Overlap and ad volume | Own ads do not bid against each other; use 2–3 ads per ad set; with 4–5 ads and a small budget the system concentrates on 1–2 ("winner takes most") | The first agrees with Meta; the others are unverified; Meta gives no number |
| First-time impression ratio and frequency | Fine above 30–40% with frequency under 2 in 7 days, watch at 15–30%, act below 15% with frequency above 3–4; no frequency cap setting for conversion goals | Not from a cited article; Meta's page read covers only reservation frequency controls |
| Ranking stack | Lattice predicts the estimated action rate per person; GEM is the retrieval and ranking model and stands for "Generalized Entity Matching"; Andromeda is the personalisation system | Contradicted by Meta's engineering on all three roles and on the GEM name; follow Meta's posts (2.8) |
| Opportunity score | Near-real-time refresh; no score for a restricted account | Matches the 2026-11-03 developer documentation and the observed screen |
| Breakdown effect | First answer: a split of results into segments; follow-up: Meta's definition (citing article 770303663944673); numbers for day 4 (Facebook 1.10, Instagram 1.02) and day 10 (5.30, 2.70) | The first answer is wrong; the day-4 and day-10 figures are not in the Meta article as read |

Sources: T01-A meta-ai#F1, F3, F7, F10–F11, F15, F21, F26; T01-B meta-ai#F18–F38.

## 5. What is not known

### 5.1 What Meta does not publish

| Area | Not published or not found |
|---|---|
| Auction | The weights and units of bid, estimated action rate and ad quality; how ad quality becomes a number; how the estimated action rate is modelled for each optimisation goal; the value of the price floor; the rule that sets the price a winner pays (only the background note in 2.5 exists, and it is `[K]`/`[A]`); the billing event Ads Manager applies to each optimisation goal (the default, impressions, is documented) |
| Meta's wording | An older Meta page says the auction uses several factors "equally" rather than the highest bid alone; the 2026 pages repeat the total-value wording without "equally". It is loose wording, not a weighting, and is not used as one here |
| Pacing | Which pacing type each bid strategy uses; how close is "very close" for Paced Auction Bid; which accounts already have the 75% daily flexibility (the rollout is gradual); the detail of Meta's daily spending limit (the linked article was not read); where accelerated delivery appears in Ads Manager |
| Learning | Whether earlier data is discarded when an ad set re-enters learning; whether the 7-day window is strict; Meta's exact current wording for non-purchase goals; the magnitude at which a budget or bid change becomes significant; whether adding an ad to an active ad set always restarts learning; any independent test of learning effects; the learning tooltips and a learning-status column (not observed on 2026-11-30 because every campaign in the observed account was off); the `learning_stage_info` field in the Marketing API (unchecked) |
| CPM | No Meta data on what drives an advertiser's CPM; how Meta's "average price per ad" relates to an advertiser's CPM; current CPM benchmarks (only vendor data) |
| Ranking stack | The method, baseline and period behind most gain figures; any advertiser-level or independent evidence for Andromeda, GEM, Lattice or the Adaptive Ranking Model; whether GEM contributes to candidate retrieval (Meta's engineering says it is not used directly at serving time); whether Lattice makes final ad selection (only `[S]` and `[P]` sources say so); full architecture details (several of Meta's posts and papers were read only in part); the Q2 and Q3 2026 earnings transcripts (not read; their figures reach the sources read through trade press) |
| Diagnostics | Whether moving a ranking changes delivery (no test found); the cut-offs between below average, average and above average; whether the "Creative diversity" column is a live diagnostic |
| Opportunity score | The full list of recommendations, their point values and how the estimated impact is calculated; any effect measured with a stated method; whether the score is per account or per campaign (Meta's pages say it covers campaigns, ad sets and ads; a practitioner says account-level) |
| Overlap and volume | The overlap level at which harm occurs; whether consolidating ad sets improves results (anecdotes only); the effect of Andromeda on fragmentation; a number of ads per ad set (Meta gives only the limit of 50); the text of the "Reduce auction overlap" rule; Meta's own overlap example in the Help Centre lists percentages that could not be reconciled from the recorded figures, so it is not reproduced here |
| Saturation | Numeric thresholds for first-time impression ratio or frequency on conversion goals; Meta's statement on frequency caps for conversion-optimised delivery; whether saturation charts exist in the current Ads Manager (Meta's article was inaccessible; none was observed); how large the breakdown effect is in practice (Meta's example is an illustration, and three sentences of the page were truncated in the record) |

Sources: T01-A official#F2–F3, F20–F31, F89, F161–F166; T01-B official#F46–F51, F95–F99, F153, F214–F221; engineering#F8, F23, F64, F101; ui#UI3-F42–F50.

### 5.2 Unresolved conflicts that matter to a learner

| Topic | One side | Other side | Status |
|---|---|---|---|
| Does a budget increase of more than 20% restart learning? | Meta: significance depends on magnitude (USD 100 to 101 unlikely, to 1,000 may); no percentage `[M]` | Lebesgue (2026-09-21), an AI assistant and a creator: more than 20% `[P]` `[A]` `[S]` | Unresolved. The 20% is a rule of thumb, not a Meta threshold |
| Does a significant edit discard earlier learning? | Meta: edits reset learning and delay optimisation `[M]` | Schrøder (2024-03-18), attributed to Meta: old and new data are combined `[P]` | Unresolved; the status reset is confirmed, the data fate is not |
| Does adding a new ad to an active ad set restart learning? | Meta: always significant `[M]` | Loomer (2025-10-15): did not, in one case (n=1) `[P]` | Meta's list is the authority; the observation is weak |
| Is the exit threshold still 50? | Meta, 2026-10-21: roughly 50 conversions a week `[M]` | Vendor reports: 10 events (June 2024), 25 purchases for Advantage+ shopping (August 2026); social: 10 in 3 days (2024-07-19) `[P]` `[S]` | No Meta source for the lower figures; use 50 |
| Is cost higher during learning? | Meta: usually higher `[M]` | Lebesgue: about 10% lower, no sample size `[P]` | Unexplained; use Meta's statement |
| Opportunity score refresh | Older Help Centre page: may not update in near real time `[M]` | Developer documentation, 2026-11-03: near real time `[M]` | Both Meta; the newer one is the later word |
| Size of the cost reduction from recommendations | 5% (2025-05), 12% (2025-06), 8% (2025-12), 7–9% (undated test) `[P]` | No method for any | Cannot be reconciled; do not average |
| Sequence-learning gain | 2–4% more conversions on select segments (2024-11-19) `[E]` | 3% increase in tests within selected segments (2025-03-27) `[M]` | Range against point; the sources read do not say which is current |
| GEM launch surface | March 2025 on Facebook Feed and Instagram `[M]` | Initial Reels launch, same announcement `[M]` | Both Meta; not told which came first |
| Lattice headline | "Almost 12%" ad quality (2025-03-27 announcement) `[M]` | 11.5% (paper section 5, ads quality; abstract: user satisfaction) `[E]` | Same result at two precisions; keep both with their wording |
| GEM 2026 gains | +5.8% Facebook conversions "for targeted users" over the past year (2026-10-13) `[E]` | +15.7% conversions on Facebook (Meta's figure as reported by trade press) `[P]` | Different scopes and periods; not reconciled by Meta |
| Q4 2025 Instagram conversions | 6% (sequence modelling plus broader model work, 2026-08-05) `[E]` | "More than 1%" (Q4 2025, 2026-01-28) `[M]` | Different scopes; cannot both be one measure |
| Adaptive Ranking Model | Instagram launch Q4 2025; paper dated 2026-03-31; gains for targeted users `[E]` | Social post: platform-wide `[S]`; an agency article gives two dates `[P]` | Meta's post is the authority |
| Adaptive Ranking Model latency | About 100 ms bound `[E]` | Sub-second ad latency `[E]`; sub-100 ms with 35% utilisation `[S]` | The sources read do not say which is the end-to-end ad budget |
| Andromeda 2025 gain | 2.4% Facebook conversions (since 2025) `[E]` | 14% ads quality on Facebook (Q3 2025 earnings call, CFO) `[E]` | Different metrics and periods; the calls give 14% ads quality (Q3 2025) and about 1.4% Facebook conversions (Q3 2026), never 2.4% |
| Andromeda hardware timing | Body text: Q4 2025 | Same article's timeline: 28 January 2026 `[P]` | Meta's own timing was not read |
| Ad relevance diagnostics count | Three, per Meta's page `[M]` | A fourth column, "Creative diversity", in development (observed 2026-11-30) `(UI)` | Observation only |
| Inspect tool | Retired; "View charts" shown `(UI)` `[P]` | A search snippet says the panel was relabelled "Ad Details" `[P]` | No 2026 Meta source; treat as retired |
| Pacing by bid strategy | Meta: each strategy uses a different pacing type | AI assistant: highest volume has budget pacing only `[A]` | Unverified |
| Overlap rule | Meta: only the highest total value from one advertiser enters `[M]` | 2021 creator videos: "bidding against yourself" `[S]` | Meta's rule applies; the videos predate the current stack |
| Account structure | Meta: consolidate `[M]` | Social opinion: structure matters less `[S]`; an advertiser: consolidation brings reach without impact `[P]` | No independent test; consolidation is Meta's position |

**Settled in this module (not conflicts):** the daily budget flexibility is 75% (the "25%" is the pre-October-2025 figure); the Shops ads thresholds are a separate case from the general 50; GEM, Lattice and Andromeda roles follow Meta's engineering posts; the 10-billion-ads-per-second figure is a kernel benchmark; the "user value" term and the VCG claim are not Meta's published wording.

Sources: T01-A conflicts C6, C7, C13–C20, C24–C25; T01-B conflicts C12, C15–C35; official#F30–F31; engineering#F125.

### 5.3 Items waiting for verification

The 5%, 8% and 12% figures; the "Push Delivery" feature; the Meta festive-season guide recommendations; Meta's earnings remarks as relayed by trade press (Q1 and Q2 2026, and the 29 July 2026 statement on a generative retrieval model); the learning-phase 10-event and 25-purchase claims; the Nielsen figure cited by Meta (more than 50% of auction outcomes attributed to visually diverse creative); the Meta page on frequency caps for conversion goals; Meta's own definition of CPM.

Sources: T01-A U1–U7, U11–U12, U14; T01-B U1, U3, U8, U13, U15, U18–U19, U21–U22, U24, U26, U29–U30.

## 6. Check yourself

**1. Ad A bids USD 30 with an estimated action rate of 0.5%; Ad B bids USD 10 with 2.0%. Both have ad quality 0.02. Using the 2020 formula, which wins, and what bid would A need to tie?**
A: 30 × 0.005 + 0.02 = 0.17. B: 10 × 0.020 + 0.02 = 0.22. B wins with a third of A's bid. For A to tie (equal quality), bid × 0.005 must reach 0.20, so bid = USD 40. The numbers are illustrative; Meta has not published units or weights, so this shows how the pieces relate, not what Meta would compute `[I]`.

**2. Why is it wrong to use the 2020 formula as a calculator?**
Because Meta published only the form: no units for ad quality, no weights, no price-floor value and no pricing rule; its 2026 pages name the three components but give no formula `[M]`.

**3. An ad set has a USD 90 daily budget and costs USD 30 per result. Can it exit the learning phase, and what budget would it need?**
90 × 7 ÷ 30 = 21 results a week, well under about 50, so it is likely to be Learning limited. It would need 50 × 30 ÷ 7 = USD 214.29 a day, and more if cost per result is higher during learning. Meta's listed fixes are to combine ad sets, widen the audience, raise the budget, raise a too-low bid or cost control, or optimise for a more frequent event; the last changes what the system optimises for, so it is a trade-off `[M]` `[I]`.

**4. A campaign has a USD 80 daily budget. Spend on Monday is USD 150. Is that within Meta's rule?**
No. The daily maximum is 80 × 1.75 = USD 140, and the week (Sunday to Saturday) cannot exceed 7 × 80 = USD 560 `[M]` `[I]`. Spend of USD 140 on one day would be allowed.

**5. Which of these edits does Meta list as significant: raising a budget from USD 100 to USD 101; pausing the ad set for five days; changing the bid strategy; adding a new ad?**
Changing the bid strategy and adding a new ad are always significant. Pausing for five days is not on the list (seven days or longer is). The USD 100 to 101 change is unlikely to restart learning, because budget changes depend on magnitude `[M]`.

**6. Your two ad sets target overlapping audiences. Do they bid against each other, and why can overlap still hurt?**
No: when two ads from one advertiser enter the same auction, only the one with the higher total value competes `[M]`. The harm is indirect: the ad set that loses gets fewer chances, so it may not spend its budget or collect enough results to leave learning `[M]` `[I]`.

**7. A strong ad is never shown. Could a higher bid fix it?**
Not if retrieval never shortlisted it: retrieval comes before ranking and the auction, and only a few thousand candidates reach them `[E]` `[P]`. A higher bid acts only inside the auction.

**8. In a breakdown, placement A shows USD 1.00 per result and placement B USD 1.50. Should you switch B off?**
Not on that evidence. The average cost shows what the money already spent bought, not what the next dollar would buy. If A's cheap results are limited, the next USD 50 there might buy results at USD 2.00, so moving money from B lowers total results (the 2.11 example: 150 results fall to 141.7). Judge at the level where the budget is decided, over a full week `[M]` `[I]`.

**9. Meta reports 18.9% (GEM, 2026), 2.4% (Andromeda) and 3% (Adaptive Ranking Model). Can you add them to estimate your expected gain?**
No. They are Meta-reported, mostly without baseline or method, over different periods, surfaces and user groups, and some apply only to "targeted users"; they cannot be added or compared, and none is a prediction for one advertiser `[E]` `[M]` `[I]`.

**10. An ad's conversion rate ranking is below average, yet it meets its cost-per-result goal. What do you do, and are the diagnostics auction inputs?**
Meta says diagnostics are for diagnosing under-performing ads; if the ad meets its objectives they may not be needed, and a below-average ranking can be acceptable. They are reports on past performance and are not inputs to the auction `[M]`.

## 7. Connects to

- [02-signals](02-signals.md): the estimated action rate and the learning phase run on the conversion events you send; this module says why quality and completeness matter, that module says how to achieve them.
- [03-campaign-structure](03-campaign-structure.md): overlap, fragmentation, the ad-set-count formula, the 50-ads limit and the consolidate-first position (2.10) turn into structure decisions there.
- [04-bidding-budget](04-bidding-budget.md): bid strategies, the 75% daily flexibility, pacing types and the budget rules of thumb relative to cost per result (2.6, 2.7) are applied there.
- [06-creative](06-creative.md): ad quality (2.4), creative fatigue (2.11) and the ad-volume guidance (2.10) set what creative has to do for delivery.
- [10-measurement](10-measurement.md): results, attribution and the breakdown effect (2.11) determine what you can safely conclude from the numbers; Conversion Lift and A/B tests are the check Meta recommends.
- [11-diagnostics](11-diagnostics.md): the learning statuses, relevance diagnostics, saturation indicators and the opportunity score (2.7, 2.9, 2.11, 2.12) are the instruments for diagnosing a stalled account.
