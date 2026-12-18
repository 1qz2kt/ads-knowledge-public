# The maths behind TikTok advertising

Statistics for TikTok's testing tools, written for a reader who starts with no maths beyond school arithmetic, and checked by a script that the repository's checks re-run. Index last updated: 2026-12-18.

These pages sit beside the modules, not in the reading order. A module says what a setting does; a maths page asks how to write it as a formula and what follows. The same layout and checks as [Meta's maths pages](../../meta/maths/README.md) apply.

## The pages

| Card | Page | What it derives |
|---|---|---|
| T-12 | [Split-test and lift-study statistics](lift-tests.md) | Confidence, power, smallest detectable effect, sample size and duration for TikTok split tests and Conversion Lift Studies, from TikTok's stated 90% confidence, 80% power and 7 to 60 days; states that no minimum spend figure or conversion count was found |
| T-13 | [Retrieval and ranking in ByteDance research](ranking-stack.md) | What 15 ByteDance papers report about retrieving and ranking ads and recommendations, each tagged with the system the paper names (Douyin, Douyin Ads, Douyin Search and others; one TikTok-platform bidding paper); no paper is presented as TikTok's ad ranking |
| T-06 | [Auction ranking, price, pacing and budget allocation](auction-pacing.md) | What TikTok states about the auction's inputs (bid, quality, context), the billing events, standard and accelerated delivery, daily, lifetime and dynamic daily budgets, the 125% day cap and weekly cap, the partial-day rule, CBO and a spent budget; textbook ranking and pacing theory kept apart, with script-checked examples; states that no formula or price rule was found |
| T-07 | [Statistics of the learning phase](learning-phase-stats.md) | What a count of 10, 20, 25, 40 and 50 results buys statistically (relative spread, intervals for a count, a rate and a cost per result), how a budget and a window become an expected count, why an edit restarts the count; sets out which TikTok page states which threshold, finds the 40 on the LIVE shopping page and states that no page names a Learning Limited status |
| T-08 | [Maths of each bid strategy](bid-strategies.md) | What each TikTok bid strategy aims for, what limits it and what it trades away, written as textbook optimisation problems and run on eight toy auctions; settles the strategy names by page and date, finds Bid Cap defined in the glossary (November 2025) and absent from the August and September 2026 strategy pages and from the developer `bid_type` values; gathers the minimum-ROAS rule, the bid-change figures and TikTok's bid-protection examples; states that no formula was found |
| T-09 | [What GMV Max and Smart+ optimise, and what their return figure counts](gmv-max-smart-plus.md) | What each automated campaign type (Product GMV Max, LIVE GMV Max, the Smart+ family) takes in, aims for and is limited by; what its ROI, gross revenue and Net Sales figures count, with "not stated" wherever a page is silent; TikTok's own ROI protection, Growth autopilot and Smart+ Bid Protection examples recomputed; the day rules for manual bid changes compared; the 2027 GMV Max dates re-checked; states that no formula was found |
| T-11 | [Attribution and modelled conversions](attribution.md) | How TikTok credits a conversion (last touch, one credit per conversion, the Shop Ads and LIVE tie rules), the windows and defaults, the conversion date and time zone, how Ads Manager counts against an MMP and Google Analytics, the Pixel and Events API deduplication rule run on cases, what TikTok models (web, SKAN) and what it leaves unstated (AdAttributionKit, labels, shares), a toy bridge from shop orders to reported conversions with refunds, one TikTok-affiliated paper on cannibalization-corrected attribution reported as that paper's own test, and the GMV Max and Smart+ leftovers; dates the three flagged wording differences (MMP view window, six seconds, "June 2") and states that no formula was found |

A page is linked here only when it exists.

## How the numbers are checked

- Each page has a script in [`examples/`](examples/), named after the page, using only the Python standard library. Run it with no arguments to see its options.
- No number in a worked example is typed by hand. Inputs are either published (the TikTok page is named) or plain round numbers labelled illustrative, never TikTok data and never typical values.
- `python3 -I tiktok/maths/examples/<page>.py --check [page]` exits with an error if any worked-example number differs from what the script computes. The repository's pull request checks run it, and `research-kit/tests/test_maths_mutation.py` changes marked numbers one at a time and expects it to fail.
- Facts behind a page are in `tiktok/research/facts.jsonl`; its `F` numbers resolve through `tiktok/research/source-maps/maths-<page>.json`. Textbook facts (`[T]`) keep the ids they have in Meta's maths pages.
