# The maths behind Meta's ad delivery

The maths behind Meta's ad delivery, derived step by step from Meta's own pages, engineering posts and papers, with every worked example computed by a script that the checks re-run. Index last updated: 2026-12-16.

These pages sit beside the modules, not in the reading order. A module tells you what a setting does; a maths page asks "how would you write that down as a formula, and what follows from it?". Each one is written for a reader who starts with no maths beyond school arithmetic: symbols are defined in a table before they are used, and every step is shown.

## The pages

| Card | Page | What it derives |
|---|---|---|
| M-03 | [Auction value, pacing and budget allocation](auction-pacing.md) | How bid, estimated action rate and ad quality combine into total value; what the pricing rule would be and what Meta states about it; how pacing spends a budget over a day and a week; how Advantage+ campaign budget moves money between ad sets |
| M-04 | [Statistics of the learning phase](learning-phase-stats.md) | What a threshold of about 50 results in 7 days means statistically (Meta gives no reason for 50); how precise a count, a rate and a cost per result are at small sizes; forecasting the week's count from its first days; what "Learning limited" can and cannot mean; the trade-off when an edit restarts learning |
| M-05 | [Maths of each bid strategy](bid-strategy-maths.md) | What each of highest volume, cost per result goal, bid cap, highest value and ROAS goal maximises and what limits it, as formulas with the bid each implies; what is traded for what; where Meta's pages differ |
| M-06 | [The ranking stack from Meta's engineering work](ranking-stack.md) | How one request goes from the whole pool of ads to one winner: retrieval (Andromeda), early and final ranking, what GEM, Lattice and sequence learning each predict, where that enters total value, and what Meta says it changes for an advertiser |
| M-07 | [Attribution and modelled conversions](attribution.md) | How credit is assigned and why reported and real conversions differ |
| M-08 | Lift-test statistics (not yet written) | Power, minimum detectable effect, sample size and duration for lift studies |
| M-09 | Media mix modelling with Robyn (not yet written) | What Robyn's model does, its inputs and how to read it |

A page is linked here only when it exists. The card names and order come from [ROADMAP.md](../../ROADMAP.md).

## How every page is laid out

1. The question the page answers.
2. A plain-language picture.
3. A notation table: symbol, meaning, unit, source.
4. The derivation, step by step, with each worked example placed right after the step it illustrates.
5. What Meta states, what is standard theory, and what is not stated, kept in separate lists.
6. What this means in practice, only where sources support it.
7. Links to the related modules.
8. Sources.

Every step carries its evidence tag (`[M]` Meta's pages, `[E]` Meta engineering and research, `[P]` practitioners, `[T]` cited standard theory (textbook or peer-reviewed), `[K]` background knowledge, `[I]` our own inference or arithmetic; the full list is in the [evidence tags](../README.md#evidence-tags)) and, where a fact stands behind it, its `F` number. When two Meta pages disagree, the page says "page A says X, page B says Y". Inference is labelled as inference and never presented as something Meta says.

## How the numbers are checked

- Each page has a script in [`examples/`](examples/), named after the page, using only the Python standard library. Run it with no arguments to see every number the page's worked examples use.
- No number in a worked example is typed by hand. Inputs come from a source (Meta's own example, a paper's example) with a citation, or they are plain round numbers labelled "illustrative input, not a benchmark". They are never presented as typical values.
- `python3 meta/maths/examples/<page>.py --check [page]` reads the page and exits with an error if any worked-example number differs from what the script computes. The optional path lets a test hand the script a doctored copy; without it the script reads its own page. This `--check [page]` form is the convention for every script here.
- The repository's pull request checks (`.github/scripts/pr_checks.py`) run every script in `examples/` with `--check`, so a page and its script cannot drift apart.
- The mutation test (`python3 research-kit/tests/test_maths_mutation.py`) takes each script and its page, changes one checked number at a time (at least three per page, chosen by the test), runs `--check` on the copy and expects it to fail. A script that lets a wrong number through, or ignores the page argument, fails the test. Pages mark their computed numbers as `<!-- example:ID -->` blocks, `<!--c:KEY-->…<!--/c-->` or `<!--table:KEY-->` regions, or `<!-- check: key=value -->` lines; the test lists these styles.
- Facts behind a page are in `meta/research/facts.jsonl`; its `F` numbers resolve through `meta/research/source-maps/maths-<page>.json`, the same way the modules' do.

## Adding a page

Claim the card first (see [CONTRIBUTING.md](../../CONTRIBUTING.md)). Put the page in this folder, its script in `examples/`, its source map in `meta/research/source-maps/maths-<page>.json`, add a row to the table above, and run the checks listed in [AGENTS.md](../../AGENTS.md) plus the page's own `--check`.
