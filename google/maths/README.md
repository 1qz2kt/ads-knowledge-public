# The maths behind Google advertising

Statistics and auction maths for Google Ads, written for a reader who starts with no maths beyond school arithmetic, and checked by a script that the repository's checks re-run. Index last updated: 2026-12-17.

These pages sit beside the modules, not in the reading order. A module says what a setting does; a maths page asks how to write it as a formula and what follows. The same layout and checks as [Meta's maths pages](../../meta/maths/README.md) and [TikTok's](../../tiktok/maths/README.md) apply.

## The pages

| Card | Page | What it derives |
|---|---|---|
| G-03 | [Ad Rank, price, budget and pacing](ad-rank-pacing.md) | How Ad Rank inputs and thresholds decide who shows, who wins and what the winner pays; how daily and monthly limits and the 1 June 2026 schedule pacing spend a budget; keeps Google's statements apart from theory and from our own reasoning. Google publishes no Ad Rank formula, so every formula there is theory or ours |
| G-04 | [Learning status and conversion volume](learning-data-volume.md) | What Google's Learning status and conversion-volume table can mean statistically: how precisely a conversion rate and a cost per conversion are known from few conversions, how many conversions a stated precision needs, the chance a period misses its target by chance alone, and when a before-and-after gap is bigger than noise. Google publishes no formula behind its figures, so the statistics are theory and our own arithmetic, laid beside Google's statements |
| G-05 | [Bid strategies](bid-strategies.md) | For Maximize conversions, Maximize conversion value, Target CPA, Target ROAS, Maximize clicks, Target impression share and Manual CPC: what each maximises, what limits it and the trade-off, written as formulas from Google's research model and laid beside Google's statements; why a target is an average and the last conversions cost more; which limit binds and the 17 August 2026 change; and what bid and target simulators replay. Google publishes no formula for any strategy, so every formula is research or our own reasoning |
| G-07 | [How Google predicts and matches](ranking-stack.md) | What Google's research papers (2013, 2021, 2022) and its 2023 and 2025 articles report about predicting clicks and conversions and about matching searches beyond keywords, laid beside what Google's help pages say, with eleven script-checked examples. No Google publication that we found describes the current end-to-end ranking design, so the page is narrower than Meta's and says what is unpublished |
| G-08 | [Attribution and modelled conversions](attribution.md) | How Google assigns credit (last click, data-driven, Analytics' counterfactual description), which purchases fall inside the windows and on which day they are dated (click date against conversion date), what Google models and the two wordings of its click threshold, how enhanced conversions hashing and matching work, and a step-by-step bridge from real orders to reported conversions. Google publishes no attribution or modelling formula, so the shares and the bridge are our own arithmetic beside Google's statements |
| G-09 | [Lift tests and experiments](lift-tests.md) | What decides whether a Conversion Lift study (user-based and geo), a Brand Lift or Search Lift study or a campaign experiment can see an effect: conversions, holdback, days, certainty of lift (1 minus the p-value) and the 80% interval, Google's response table for Brand Lift, and the geo methods Google cites (geo-based regression, time-based regression, Trimmed Match). Google publishes minimums and method names but no power formula, so the sample-size arithmetic and the worked examples are standard theory and our own, beside Google's statements |
| G-10 | [Media mix modelling with Meridian](meridian-mmm.md) | What Google's open-source Meridian model does, from its documentation: the data it takes, the geo-level Bayesian model with carry-over (adstock) and saturation (Hill), its default priors and ROI as a parameter, the textbook prior-to-posterior update, how experiment results become priors (the spend, recency and duration adjustments and the Bayesian merge), how to read ROI, marginal ROI, response curves and the health checks, and the budget optimiser, with every example computed by a script; keeps Google's statements apart from theory and from our own arithmetic, and says where Robyn's documentation differs |

A page is linked here only when it exists.

## How every page is laid out

1. The question the page answers.
2. A plain-language picture.
3. A notation table: symbol, meaning, unit, source.
4. The derivation, step by step, with each worked example placed right after the step it illustrates.
5. What Google states, what is standard theory, and what is not stated, kept in separate lists.
6. What this means in practice, only where sources support it.
7. Links to the related modules.
8. Sources.

Every step carries its evidence tag (`[M]` Google's pages, `[E]` Google engineering and research, `[P]` practitioners, `[T]` cited textbook or peer-reviewed theory that was read, venue named, `[I]` our own inference or arithmetic; the full list is in the [evidence tags](../README.md#evidence-tags)) and, where a fact stands behind it, its `F` number.

## How the numbers are checked

- Each page has a script in [`examples/`](examples/), named after the page, using only the Python standard library. Run it with no arguments to see every block the page must hold.
- No number in a worked example is typed by hand. Inputs are either published (the Google page is named) or plain round numbers labelled illustrative, never Google data and never typical values.
- `python3 -I google/maths/examples/<page>.py --check [page]` exits with an error if any worked-example number differs from what the script computes. The repository's pull request checks run it, and `research-kit/tests/test_maths_mutation.py` changes marked numbers one at a time and expects it to fail.
- Facts behind a page are in `google/research/facts.jsonl`; its `F` numbers resolve through `google/research/source-maps/maths-<page>.json`. Textbook and paper facts (`[T]`) have the lane `reference`.
