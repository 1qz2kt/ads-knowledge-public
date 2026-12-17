# TikTok Ads reference pages

Look-up pages built from the recorded facts. Use them to find a figure or a control fast; use the numbered modules to understand it. Every row is tagged `[M]` (TikTok's own pages) and cites the facts behind it. See the [evidence tags](../README.md#evidence-tags).

| Page | What it holds |
|---|---|
| [limits.md](limits.md) | Every threshold, minimum, maximum, spec, time window, account limit and policy limit that a recorded fact states, one row each, with the date checked and the cited facts. Where two TikTok pages give different figures, both are kept and marked **Pages disagree**. |
| [settings.md](settings.md) | The settings that a recorded fact names with a place, a choice or a default, one row each, by level (account, campaign, ad group, ad, tools): where it is, the choices, the default and what it changes, with the date checked and the cited facts. A language model sorted the rows from help-page and developer-page facts; no row was seen on screen. |

## How the pages are made

**limits.md**

1. A script picks every official fact that holds a number or a fixed list of file types and sends it, in packs of about 290, to a language model with a fixed brief: list each limit, copy the value exactly, cite the fact IDs.
2. A script checks that every value appears in a fact its row cites, merges repeats (same value, near-identical name and scope), and marks figures that differ for the same limit.
3. `python3 -I .github/scripts/pr_checks.py` repeats the value check on every added row. It confirms only that the number appears in a cited fact, not that the row's name or scope is right.

**settings.md**

1. A script picks the official help-page and developer-page facts that cite the settings modules and mention a setting, a choice or a default, and sends them in packs of about 210 to a language model with a fixed brief: one row per setting, options and defaults copied word for word, fact numbers cited.
2. A script checks every option, default and number against the cited facts, drops what fails, and merges repeats.
3. `python3 -I .github/scripts/pr_checks.py` repeats the option, default and number check on every added row.

Rows can still be worded loosely, miss a limit or sit at the wrong level. Before a decision that costs money, read the fact and TikTok's current page. To read a fact: `python3 research-kit/tools/kb_query.py --facts tiktok/research/facts.jsonl --cite limits F1` (or `--cite settings F1`).
