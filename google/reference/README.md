# Google Ads reference pages

Look-up pages built from the recorded facts. Use them to find a figure fast; use the numbered modules to understand it. Every row is tagged `[M]` (Google's own pages) and cites the facts behind it. See the [evidence tags](../README.md#evidence-tags).

| Page | What it holds |
|---|---|
| [limits.md](limits.md) | Every threshold, minimum, maximum, spec, time window, account limit and policy limit that a recorded fact states, one row each, with the date checked and the cited facts. Where two Google pages give different figures, both are kept and marked **Pages disagree**. |
| [search-matching.md](search-matching.md) | Which searches your ads can enter, as one ordered flow: match types, close variants, negative keywords, search themes, AI Max and Performance Max, and which keyword or campaign wins when several match. Every step cites a recorded fact. |
| [settings.md](settings.md) | The settings that a recorded fact names with a place, a choice or a default, one row each, by level (account, campaign, ad group, ad, tools): where it is, the choices, the default and what it changes, with the date checked and the cited facts. A language model sorted the rows from help-page and Google Ads API facts; almost none were seen on screen, and a Screen column says which were. |

## How the pages are made

1. A script picks every official fact that holds a number and sends it, in packs of about 290, to a language model with a fixed brief: list each limit, copy the value exactly, cite the fact IDs.
2. A script checks that every value appears in a fact its row cites, merges repeats (same value, near-identical name and scope), and marks figures that differ for the same limit. A reviewer then read a random sample of rows against their facts.
3. `python3 -I .github/scripts/pr_checks.py` repeats the value check on every added row. It confirms only that the number appears in a cited fact, not that the row's name or scope is right.

Rows can still be worded loosely or miss a limit. Before a decision that costs money, read the fact and Google's current page. To read a fact: `python3 research-kit/tools/kb_query.py --facts google/research/facts.jsonl --cite limits F1`.
