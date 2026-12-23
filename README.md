# Ads knowledge: Meta, Google and TikTok advertising

> **Free and open.** Free to read, share and adapt with credit: the text under CC BY 4.0, the research-kit code under MIT (see [LICENSE.md](LICENSE.md)). Independent research, not affiliated with or endorsed by Meta, Google or TikTok. This repository is the main copy, and it is built together: see [Working on it together](#working-on-it-together) and [Using this material](#using-this-material) at the end.

**Read online:** [1qz2kt.github.io/ads-knowledge-public](https://1qz2kt.github.io/ads-knowledge-public/), the same text as a website with search, rebuilt on every change.

This repository holds three knowledge bases about paid advertising, written to take a reader from zero to expert, plus the toolkit that built them and keeps them up to date.

| Folder | What it covers | Size | Checked |
|---|---|---|---|
| [`meta/`](meta/README.md) | Meta (Facebook, Instagram, Messenger, WhatsApp, Threads) across the whole funnel: from awareness to sales, leads and app installs | 27 module files (modules 00–17 and 19–27), about 660,000 words | 1 December 2026, extended 5 December 2026 |
| [`google/`](google/README.md) | Google Ads across the whole funnel (Search, Performance Max, Shopping, YouTube, Demand Gen, App) | 22 module files, about 509,000 words | 5 December 2026 (modules 15–17: 6 December) |
| [`tiktok/`](tiktok/README.md) | TikTok Ads across the whole funnel | 24 module files, about 431,000 words | 5 December 2026 (modules 15–17: 6 December) |
| [`research-kit/`](research-kit/README.md) | The tools, agent instructions and method used to build and refresh the knowledge bases | Python tools, briefs, workflows, tests | — |

All three knowledge bases were researched and verified between 1 and 5 December 2026 (the Google and TikTok modules 15–17 on 6 December). Platforms change every few weeks, so treat every number as "true on the date the module states" and check the linked source before a big decision.

## Where to start

1. Pick a platform folder and open its `README.md`. It gives the reading order, a one-line purpose for every module, and how the modules are built.
2. Read the modules in that order. Every term is explained the first time it appears, and again in the glossary (`14-glossary.md`).
3. In a hurry? Read only section 1 ("The idea in plain words") of each module first, then come back for the detail.

Have a work question about Meta, Google or TikTok? Start at the task index ([Meta](meta/task-index.md), [Google](google/task-index.md), [TikTok](tiktok/task-index.md)): questions grouped by stage of work, each linked to the part of the library that answers it.

Need a figure, a control or a formula rather than a lesson? Each platform folder also has look-up pages in `reference/` (the limits and settings pages: [Meta](meta/reference/limits.md), [Google](google/reference/README.md), [TikTok](tiktok/reference/README.md); Google also has a page on how searches are matched) and maths pages in `maths/` ([Meta](meta/maths/README.md), [Google](google/maths/README.md), [TikTok](tiktok/maths/README.md)): the formulas and statistics behind auctions, pacing, the learning phase, bid strategies, ranking, attribution, lift tests and media mix models, with every worked example computed by a script.

Each module has the same seven sections: the idea in plain words; mechanics (how the platform works, from its own pages); practitioner evidence; field hypotheses (untested); what is not known; check yourself (a quiz); and connects to (related modules). A module that was corrected after its first publication ends with one more, a changelog (on Meta, modules 00–11, 13, 24 and 25).

## How to read the evidence tags

Every claim carries a tag in square brackets saying where it comes from. **Read the tag before you rely on the claim.**

| Tag | Where it comes from | How far to trust it |
|---|---|---|
| `[M]` | The platform's own pages: help centre, business pages, developer documentation, policies, announcements, or a product screen | The authority on how the platform works and what the settings do. Still the platform describing itself. |
| `[E]` | (Meta only) Meta engineering blog posts, research papers, patent filings, earnings calls, official videos | Reliable on what was built; a patent filing shows a design, not proof that it was built. Usually describes the system as a whole, not one advertiser's results. |
| `[P]` | A named practitioner, agency, tool maker or trade publication | Useful observation, sometimes with data. Not confirmed by the platform. Vendors often have something to sell. |
| `[S]` | A social post or creator video without published data | A hypothesis to test, never a fact. |
| `[A]` | An answer from the platform's AI assistant (for example Meta's business assistant or Google's "Ask Advisor") | A lead to check. Some answers turned out to be out of date. |
| `[K]` | (Meta only) Background knowledge from before this research, not re-checked on a current page | Shown only to aid understanding, always labelled. |
| `[T]` | (Meta only) A standard textbook or peer-reviewed result (statistics, auction or optimisation theory), cited | True as maths; says nothing about how the platform applies it. |
| `[I]` | Our own explanation, worked example or arithmetic | The reasoning is shown so you can check it. Worked examples are invented to show the method, not benchmarks. |

`(UI)` after a statement (Meta) means it was seen directly on an Ads Manager screen.

### Checking where a claim came from

Each part of a module ends with a `Sources:` line. You never need it to follow the text; it is there so that any sentence can be checked.

Every module uses numbers such as `Sources: F181, F7–F9`. The numbers belong to that module: look one up in the platform's `research/source-maps/<module name>.json` to get the fact ID and the source address, then find the fact (its claim, tag and date) in `research/facts.jsonl`. A tool does both steps for you:

```bash
python3 research-kit/tools/kb_query.py --facts google/research/facts.jsonl --cite 02-signals F181
```

Meta modules 00–17 and 19 were first written with references into the research notes, such as `T01-A official#F5`; on 8 December 2026 they were converted to these numbers (roadmap card M-11). The original reference survives in the fact ID: `T01-A official#F5` is the fact whose ID starts `v1-T01-official-F5-`.

## How to use it with AI agents

The modules are plain Markdown text, so any AI assistant can read them. The file [`llms.txt`](llms.txt) at the top is an index in the standard format AI tools look for: every module of every platform, one line on what it covers and a direct link. Give an agent its address first, `https://raw.githubusercontent.com/1qz2kt/ads-knowledge-public/main/llms.txt`, so it can pick the modules a question needs. Four ways that work well:

**1. Point an agent such as Claude Code at a platform folder.** Download (clone) this repository, open a terminal in it, start Claude Code, and give it a scoped task, for example:

> Read `meta/README.md`, then answer from the modules in `meta/` only: what daily budget does one ad set need to leave the learning phase? Quote the module and section you used and keep the evidence tag of each claim. Say so if the modules do not answer it.

Tips: keep it to one platform folder per question; ask it to cite module, section and tag; ask it to check important numbers with `kb_query.py` (below) or the source link.

**2. Load modules into a Claude Project or NotebookLM.** Upload the platform's `README.md`, `14-glossary.md` and the modules for your question (for example `02-signals.md` and `10-measurement.md` for tracking and attribution). Both tools limit how much you can add, so choose the modules you need rather than everything. Ask the assistant to keep the evidence tags in its answers.

**3. Search the facts directly.** Each platform has `research/facts.jsonl`: every recorded fact (about 63,000 across the three platforms), one per line, with its claim, the source address, its tag and the date it was checked. Search it with the included tool (Python 3.9 or later, nothing to install), from the top folder of this repository:

```bash
python3 research-kit/tools/kb_query.py --facts meta/research/facts.jsonl "learning phase 50"
```

```bash
python3 research-kit/tools/kb_query.py --facts tiktok/research/facts.jsonl "spark ads" --tier M
```

```bash
python3 research-kit/tools/kb_query.py --facts google/research/facts.jsonl --fid official-881f07-e01aea
```

`--tier M` keeps only the platform's own facts; `--fid` prints one fact in full; `--cite MODULE F-number` resolves a `Sources:` number. Words are combined with AND; use `OR`, `"an exact phrase"` or `prefix*` for more control.

**4. Connect it as a tool.** A small local server lets Claude Code, Claude Desktop and other MCP clients search the facts, read sections and walk the decision trees, with citations. Nothing to install: see [research-kit/mcp](research-kit/mcp/README.md).

## Skills for Claude Code

The repository carries three [Claude Code skills](https://code.claude.com/docs/en/skills) for Meta ads, in [`.claude/skills/`](.claude/skills). Each asks for your figures once, works through the library in a fixed order, shows its arithmetic, cites module, section and evidence tag, and ends with what to do next.

| Skill | Use it when |
|---|---|
| [`meta-cost-spike`](.claude/skills/meta-cost-spike/SKILL.md) | cost per result rose, or results or return on ad spend fell |
| [`meta-launch-plan`](.claude/skills/meta-launch-plan/SKILL.md) | you are planning a new sales, leads, app or messaging campaign |
| [`meta-tracking-audit`](.claude/skills/meta-tracking-audit/SKILL.md) | you need to know whether Pixel, Conversions API and CRM events can be trusted |

**Start one.** Start Claude Code in your copy of this repository and describe the problem in your own words ("my cost per purchase doubled this week"), or type the skill's name, for example `/meta-cost-spike`.

**From another folder.** Start Claude Code with `claude --add-dir <path to your copy>`, which loads the skills with the library beside them. You can also copy one skill's folder into `~/.claude/skills/`; on its own it reads the library from GitHub, starting at `llms.txt`.

**They only recommend.** Each skill tells Claude never to change an ad account; you make every change yourself. This is an instruction to the model, not a technical lock: keep your permission prompts on, check your saved allow rules (an allowed tool runs without asking), and do not give a session write access to an ad account you would not want changed.

## How to refresh it with the research kit

The `research-kit/` folder is the pipeline that built these knowledge bases. Start with [`research-kit/METHOD-v2.md`](research-kit/METHOD-v2.md) (the method, step by step, and how it keeps the AI cost down) and [`research-kit/README.md`](research-kit/README.md) (what each tool does).

In short, a refresh works like this:

1. **Re-read the sources.** `tools/crawl.py` fetches the platform pages again (politely: robots.txt respected, one request at a time per site) and notes which pages are new, changed or gone. The page copies from the original build are not included here, so the first refresh builds a fresh local copy.
2. **Find what changed.** `tools/diff_update.py` lists the changed pages and the module sections that cite them, so only those sections need re-reading.
3. **Extract and check facts.** AI agents follow the briefs in `briefs/` (for example `extract-brief-v2.md`) to record new facts, each with a short exact quote. `tools/verify_quotes.py` checks every quote against the page, and `tools/facts_tools.py` finds duplicates and conflicting numbers for a person or agent to judge.
4. **Update the modules.** Write a dated update supplement or edit the affected sections (`briefs/update-writing-brief.md`), then run `tools/audit_numbers.py` to flag any number that no cited fact supports.
5. **Check the result.** Run the consistency check on each platform folder; it should report `problems: 0`:

   ```bash
   python3 -I research-kit/tools/check_kb.py meta
   ```

The `workflows/` and `agents/` folders hold the multi-agent scripts and agent definitions used with Claude Code. To check the toolkit itself, run `python3 -m pytest tests` inside `research-kit/`.

## Working on it together

The aim is the deepest free explanation of how these platforms really work: their screens and settings, their rules and limits, and the maths and machine learning behind delivery, from the platforms' own pages first. It grows through reviewed contributions.

- **The target:** [ROADMAP.md](ROADMAP.md) and the project board "Ads Knowledge roadmap" (Projects tab), one card per piece of work. Claim a card before you start, so nobody works on the same thing twice.
- **The rules:** [AGENTS.md](AGENTS.md), for people and AI agents alike (evidence tags, sources, no invented numbers), and [CONTRIBUTING.md](CONTRIBUTING.md), for how to claim, propose and get a change reviewed.
- **What exists today:** [the coverage map](https://github.com/1qz2kt/ads-knowledge-public/blob/coverage/COVERAGE.md), rebuilt after every merge: each module's size, facts cited, share of official sources, date verified and open questions.
- **What you saw in your own account:** [field-reports/](field-reports/README.md). Field reports are evidence to test, kept apart from the modules until confirmed.
- **Checks:** every pull request is checked automatically (structure, links, citations, quote length, private names) before a reviewer reads it.

Contributions are invite-only for now; anyone can read, download and use the library.

## What is in this repository, and what is not

Included: the teaching modules, glossaries and READMEs; the task indexes, the decision trees generated from module 17 (`trees/`), the look-up pages (`reference/`) and the maths pages with their scripts (`maths/`); the facts with their source addresses (`research/facts.jsonl`, without the exact quotes); the maps from `Sources:` numbers to facts (`research/source-maps/`); 77 redacted Ads Manager screenshots for Meta module 19 (`meta/assets/ui/`); and the research kit.

Not included: copies of the web pages that were read, the exact quote kept with each fact, Meta's per-topic evidence notes, working drafts, review packs and logs. Meta module 18 is not included.

## Using this material

- **Free to use with credit.** The text, facts and tables are under CC BY 4.0 and the research-kit code under MIT ([LICENSE.md](LICENSE.md)). The screenshots in `meta/assets/` show Meta's own screens for teaching; those screens belong to Meta.
- **Written in our own words.** The modules explain the sources in our own words and quote at most 15 words from any cited page. This public copy leaves out the exact quotes used to check each fact; follow a fact's link to read its source. The pages themselves belong to their owners: follow the links to read them.
- **Not official.** This is independent research, not affiliated with or endorsed by Meta, Google or TikTok.
- **Dated.** Every module states when it was checked. Platforms change often; confirm anything important on the platform's current page before you rely on it.

Questions or corrections: open an issue in this repository.
