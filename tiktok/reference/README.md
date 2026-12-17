# TikTok Ads reference pages

Look-up pages built from the recorded facts. Use them to find a figure fast; use the numbered modules to understand it. Every row is tagged `[M]` (TikTok's own pages) and cites the facts behind it. See the [evidence tags](../README.md#evidence-tags).

| Page | What it holds |
|---|---|
| [limits.md](limits.md) | Every threshold, minimum, maximum, spec, time window, account limit and policy limit that a recorded fact states, one row each, with the date checked and the cited facts. Where two TikTok pages give different figures, both are kept and marked **Pages disagree**. |

## How the pages are made

1. A script picks every official fact that holds a number or a fixed list of file types and sends it, in packs of about 290, to a language model with a fixed brief: list each limit, copy the value exactly, cite the fact IDs.
2. A script checks that every value appears in a fact its row cites, merges repeats (same value, near-identical name and scope), and marks figures that differ for the same limit.
3. `python3 -I .github/scripts/pr_checks.py` repeats the value check on every added row. It confirms only that the number appears in a cited fact, not that the row's name or scope is right.

Rows can still be worded loosely or miss a limit. Before a decision that costs money, read the fact and TikTok's current page. To read a fact: `python3 research-kit/tools/kb_query.py --facts tiktok/research/facts.jsonl --cite limits F1`.
