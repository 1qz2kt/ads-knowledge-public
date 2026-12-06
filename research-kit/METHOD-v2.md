# Research pipeline v2: fewer tokens, same or better quality

**Written:** 4 December 2026, for the Meta update and the new Google and TikTok knowledge bases.
**Based on:**
- the measured numbers from the Meta build (`Meta expert/research/process-log.md`);
- the memory note `reference-research-pipeline-method`;
- current guidance from Anthropic, collected 4 December 2026: the Claude API cost-optimisation, agent-design and prompt-caching guides; the Claude Code workflow, cost and caching docs; and the engineering posts on multi-agent research, context engineering, tools and code execution.

**Tags:** `[measured]` = from the Meta build's checkpoints · `[source]` = from Anthropic guidance · `[inf]` = expectation, to be measured in the pilot.

---

## 1. Where v1 spent its tokens

| Stage | v1 cost | Why it was expensive |
|---|---|---|
| Harvest (about 2,000 sources) | 8–19k tokens per source, best 8.3k on official pages at 24 pages per agent; YouTube 22–31k before NotebookLM `[measured]` | Each agent read **whole pages** (up to 40,000 characters) to find 5–15 facts. Long-lived agents re-sent their growing context on every tool call. Each agent cost about 150–350k tokens almost whatever it read `[measured]` |
| Consolidation | One Haiku agent per topic reading 600–900 facts `[measured]` | Duplicates and non-conflicts were read alongside the real conflicts |
| Drafting | About 270k tokens for one Sonnet pilot module `[measured]` | Drafters read whole consolidated files and rulings |
| Audit | One Haiku agent per module re-checking 60–100 numbers against sources `[measured]` | Most numbers were correct (about 97–99% confirmed) `[measured]`, so most of the re-checking found nothing |
| Cross-module check | One Sonnet agent, run after drafting `[measured]` | Its 19 contradictions caused rework that would not have been needed had it run before drafting |
| Updates | None: the base was dated 4 November 2026 | Without saved page text there is no cheap way to see what changed |

## 2. v2 changes

| # | Change | How it saves | Quality guard |
|---|---|---|---|
| 1 | **Scripts fetch and clean pages** (`crawl.py`) into a local library, for sites whose robots.txt allows it: Meta's developer docs, Google's help and developer sites, TikTok's help and API sites | No model tokens spent on fetching, navigating or stripping HTML `[source: filter before Claude reads]` | The raw text is kept on disk, so any fact can be re-checked |
| 2 | **Retrieve, then read** (`select.py`): agents receive the top passages per page for their topic, ranked by search score and by "signal" (numbers, limits, dates, requirements) | Expected 60–70% less harvest input `[inf]` | A pilot compares, on 10 pages, the facts found from passages with the facts found from the full page. Pass: at least 95% recall. Agents can call `--full` on any page |
| 3 | **Workflow fan-out with identical sibling prompts.** One fresh agent per batch, never a long-lived agent. The shared brief comes first and is byte-identical across siblings; the batch content goes in the user turn | Cache reads cost 0.05–0.1× of normal input `[source]`, and context no longer grows with every tool call | Fixed batch size; outputs go to files; only counts come back `[source: intermediates out of context]` |
| 4 | **Every fact carries an exact quote** of 30 words or fewer from its source, as JSON, and `verify_quotes.py` checks each quote against the saved page | Hallucinated or misread facts are removed at zero token cost. Audits no longer re-open sources to check numbers | Target: at least 98% of quotes verified; unverified facts are dropped or sent back |
| 5 | **Model and effort per stage.** Haiku 5.5 at low or medium effort to extract; Sonnet 5.5 at medium to draft; Opus 5.5 or Fable 5.2 at high for rulings and the final review. Effort chosen by a sweep on the pilot sample | `low` is a third to a half cheaper; `medium` matched `high` on research work `[source]` | Judged on the hardest 10% of the pilot, not the average `[source]` |
| 6 | **Cheap first, escalate failures.** Items that fail the quote check or an audit flag are re-run at a higher model or effort | Close to the same pass rate for a little over half the cost `[source]` | The checker is deterministic (change 4 and change 9) |
| 7 | **Scripts prepare consolidation** (`facts_tools.py`): duplicates merged, numeric conflicts detected, coverage gaps listed. The consolidating agent reads only the conflict clusters and gaps | Expected 50% or more less consolidation input `[inf]` | The full fact files stay searchable |
| 8 | **The cross-topic "nothing found" check runs before drafting,** by full-text search over all official facts; Haiku verifies only the hits | It caught 19 contradictions late in v1 `[measured]` | Same check, earlier |
| 9 | **Section packs for drafting.** A script builds, for each section, its facts, rulings and glossary terms; long modules are split into separately audited parts | Bounded input per drafter `[inf]`; splitting was the cheapest safe parallelism in v1 `[measured]` | A citation (fact ID and section) is required for every technical statement (R76) |
| 10 | **Script pre-audit** (`audit_numbers.py`): numbers in the text are checked against the cited facts. The LLM auditor checks only flagged sentences plus a random 10% sample. One rubric-based judge reviews clarity on a sample | Expected 40–60% less audit work `[inf]`; a single-call rubric judge was the most consistent `[source]` | The random sample keeps the auditor honest; the flag rate is reported |
| 11 | **Incremental updates** (`diff_update.py`): only new or changed pages are extracted, mapped to the facts and sections they affect, and only those sections are rewritten and re-audited | Expected 80–90% less than a rebuild `[inf]` | The changelog and news pages are read every time |
| 12 | **The AI-advisor lane** (Meta AI in Ads Manager, Google Ads' "Ask Advisor"). Question banks are generated from coverage gaps and from "how the system works" checklists, asked in batches in your signed-in Chrome, and only the answer text is read (no screenshots) | Explains mechanisms quickly | Answers are tagged `[A]` and checked against official facts by search. Last time several were out of date `[measured]` |
| 13 | **Unchanged where v1 already worked best:** YouTube through NotebookLM; social posts through web search plus fetch; Reddit only from threads you save | — | — |

**Respecting site rules.** facebook.com's robots.txt forbids automated collection, Help Centre included, so Meta Help Centre pages are read only through the browser, and only the pages needed: the changed ones, those named in the changelog or news, and gap questions. The crawler checks robots.txt for every site.

## 3. Measurement and checkpoints

Recorded for each stage: tokens (from the workflow counters and `/usage`), facts per 1,000 tokens, the quote-verification rate, the audit flag rate and the share of flags that were real problems.

| Checkpoint | When | Decides |
|---|---|---|
| **P0: pilot** | 10 pages per source type per platform | Recall against v1, plus the effort and model choice |
| **P1: after harvest** | Coverage against the checklist | Whether to fill gaps or stop |
| **P2: after the pilot module** | One module drafted | The writing brief |
| **P3: after audits** | All modules audited | Final review |

## 4. Order of work

1. Build and test the toolkit, then run the pilot on Meta's developer docs.
2. **Meta update.** Changelog and news since 4 November 2026; the developer docs re-crawled as a baseline; Help Centre pages through the browser where needed; the Meta AI question bank on how the system works; then only the affected sections updated.
3. **Google.** A new knowledge base in `Google expert/`, built with v2: Help Centre, API docs, Merchant Center and GA4 help, the "Ask Advisor" lane, NotebookLM for videos, practitioners.
4. **TikTok.** A new knowledge base in `TikTok expert/` from public docs only: the help centre, the Marketing API docs, TikTok Shop ads and practitioners. You are not signed in to TikTok, so there is no advisor lane.

## 5. Pilot result and the configuration in use (4 December 2026)

The pilot ran five extraction variants on 10 Meta developer pages and compared them with v1's facts. A judge rated facts high (H), medium (M) or low (L) value.

| Variant | Result |
|---|---|
| A, B: one agent reads many pages | Skipped tables, lists of allowed values and notes. Rejected |
| C: one page, or a topic batch of up to 20,000 characters, per agent; exhaustive brief; default effort | 97% of v1's high-value facts found, plus many v1 missed. **Chosen** |
| D: as C, with skip rules in the brief | Same facts, but more thinking tokens spent deciding what to skip. Rejected |
| E: as C, at low effort | Lost high-value facts. Rejected |

**In use:**
- Agent `kb-extractor`: Haiku, Read and Write tools only, default effort. The brief is `briefs/extract-brief-v2.md`; a copy of the agent is in `agents/`.
- One agent per batch. It writes compact JSON keys, does not re-read its output, and replies with counts only.
- Batches come from `make_batches.py`: whole pages, one topic per batch, at most 20,000 characters and 1,800 lines. Pages within a topic are ordered by relevance.
- `wave.py pick` runs extraction in waves: two batches per topic first. A topic continues while its last wave added at least 3 new facts per page. Below that it is marked saturated, and the batches it leaves unread are listed, never hidden.
- `wave.py post` runs after each wave:
  - adds URL, topic, lane and tier;
  - checks every quote against the saved page, with no model tokens;
  - moves unverified facts to `rejected.jsonl` and low-value facts to `low.jsonl`, using the rule in `filter_low_value.py`;
  - moves near-duplicates to `dup.jsonl` and keeps the rest;
  - records the yield per batch.
- `filter_low_value.py` removed trivia after extraction instead of the model doing it during extraction. In the pilot it cut 19 of a 60-fact sample, all L, and moved 16.6% of all variant C facts. Nothing is deleted.
- Saved workflow: `workflows/kb-extract-wave.js`. Its arguments are the lane, the batch folder, the raw-output folder and the batch IDs.

**Honest cost note.** Exhaustive extraction costs more per page than v1's skim. In return, every fact has a verified quote and tables are complete. Waves with the saturation stop keep the total down. Measured cost per wave is recorded in each project's `facts*/stats.json` and in the process log.

## 6. Faults found and fixed during the first runs

| Fault | Effect | Fix |
|---|---|---|
| HTML tables were turned into one line per cell; cells shorter than 3 characters ("No", "1") were dropped | TikTok and Google help pages lost the structure of their tables | `kitlib.py` now writes each table row as one line, `\| cell \| cell \|`, and keeps every cell (test in `tests/test_tables.py`). TikTok and Google pages re-fetched with `crawl.py --force` |
| A `.md` address that answers with an HTML page was stored as raw HTML | 62 Meta developer pages held 14.8 million characters of page code; none were cited by the knowledge base | `crawl.py` now trusts the content type over the file extension. These pages show no content without sign-in, even fully rendered; they are listed in `Meta expert/research/index/dev-html-only.txt` for the browser lane |
| Lines over 2,000 characters and files over 2,000 lines | The Read tool shows only 2,000 lines by default, so an extractor could miss the end of a batch | `make_batches.py` wraps long lines and caps batches at 1,800 lines |

## 7. Scope change: full funnel (4 December 2026)

All three platforms are now covered end to end. The lower-funnel topics keep their numbers. New topics take numbers 20 onward:
- 20: awareness and reach;
- 21: traffic and engagement;
- 22: placements and brand safety;
- 23: creators and branded content;
- 24: reporting and brand measurement;
- 25: administration and billing;
- 26 (Meta only): AI tools such as Meta's Ads MCP server, the Ads CLI and Business Agent.

The topic lists are `Meta expert/research/topics-v2.md` and the `topics.md` files in `Google expert/research/` and `TikTok expert/research/`.

## 8. Effort and second-pass tests (5 December 2026)

**Medium effort against the current setting.** Four finished batches (2 TikTok, 2 Google) were extracted again at `effort: medium`.
- **Cost:** 1.24 million weighted tokens, against 1.20 million. No saving, so the setting stays as it is.
- **Where the cost goes:** output and thinking take 33,000–66,000 tokens per batch, while the facts themselves take about 12,000.

**Run-to-run variation.** Two runs on the same batch each found about 80% of the other's facts.
- To check whether a script could find the misses, uncovered passages were compared with what the second run found. Uncovered passages are passages whose text no fact quotes.
- With any signal (numbers, limits, dates or requirement words), uncovered passages were only 6% of page text. Only 11–19% of the second run's extra facts came from them.
- So the variation is mostly granularity: the second run split the same rules into more facts. It did not find sections the first run missed.
- A targeted gap sweep is therefore not worth its cost.

**Measured cost.** About 180,000–250,000 weighted Haiku-input-equivalent tokens per 20,000-character batch, or about 3,000–4,000 per kept fact.

## 9. Consolidation, drafting and copyright lessons (5 December 2026)

**Agent overhead.** A default workflow agent starts with about 100k tokens of context before it reads its task. The consolidation judges (103 Haiku agents) used 10.9M tokens, mostly this overhead. The lean `kb-extractor` agent type (Read and Write only) costs about 36k per batch. A lean judge type would cut judging cost by about two thirds; it needs a new file in `.claude/agents`, which needs the user's OK.

**Drafting cost and quality.** Sonnet writers, one per pack part (about 90k characters of facts), then one frame writer per module:

| Platform | Modules | Words | Agents | Subagent tokens | Numbers not found in any fact |
|---|---|---|---|---|---|
| TikTok | 19 + playbooks | about 348,000 | 63 | 7.6M | 37 of about 2,150 checked (1.7%) |
| Google | 17 (+ playbooks running) | about 417,000 | 85 | 10.3M | 25 of about 2,830 checked (0.9%) |

Most "not found" numbers are worked examples the writer did not tag [I]; a few need a look (for example a camera distance in TikTok 21). About 4% of numbers sit in a section whose Sources line does not cite the fact that holds them: a citation gap, not an error.

**Audit fixes** (`audit_numbers.py`): `--block-level 3` (v2 drafts put one Sources line per ### sub-section); ordered-list numbers, table columns headed [I] or "example", section numbers alone in a table cell, image sizes such as 720×1280, and our own "as of <Month> <Year>" stamps are no longer flagged. Before the fixes, 20–40% of sentences were flagged; after, 1–10%.

**Pack routing.** Writers on both platforms reported that many facts in their packs were off-topic (up to 40% in some parts): a fact takes its page's topic, and the word-level second pass then puts it in whichever section shares one word. They skipped those facts, which costs reading tokens but not quality. Tested on Google: moving facts that match no section of their own module to the module whose section queries match them (`--reroute`) moved 23–35% of all facts, and a spot check showed as many bad moves as good ones (broad queries in 00-foundations pull in everything). Kept off. `--min-words 2` (a fact needs two shared words with a section, else it goes to the module's "unplaced" list) is the safer fix; use it for Meta.

**Cross-topic modules.** 12-playbooks: best 50 facts per section from all facts (`--cross-top`). 14-glossary: built with no model from the modules' Key terms lists (`build_glossary.py`, 263–272 terms for TikTok).

**Writer gap reports** (`writer_notes.py`): each writer lists facts it needed but did not have, and points it could not reconcile. These lists are the next research to-do list for each platform.

**Copyright.** A browser agent that copies whole pages word for word reproduces copyrighted text; one agent refused, correctly. From 5 December 2026 browser agents write facts only: claims in our own words, each with one quote of 5 to 15 words checked on the live page (`briefs/helpcentre-facts-brief.md`, then `browser_facts_post.py`). Page copies saved before that were deleted after their facts were posted (`strip_page_copies.py` keeps one line per fact: claim plus short quote). Pages fetched by `crawl.py` (robots.txt respected) stay as they are. Agents also tended to stamp the reading date as a fact's date; the brief now forbids it and `browser_facts_post.py --read-date` drops it.
