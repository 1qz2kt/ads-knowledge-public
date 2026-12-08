# Gemini routing: who does which research task

**Date:** 8 December 2026. **Status:** pilots 1, 2 and 4 are recorded in [METHOD-v2.md](METHOD-v2.md), section 10. Pilot 3 (a measured run of the file upload in the Gemini app) is not recorded yet; the app has done one real job, the grouping step of the [Meta limits reference](../meta/reference/limits.md). Tool names below are files in [`tools/`](tools/) unless a folder is given.

---

## Routing: two Gemini interfaces first, Claude for judgment, scripts for the rest

Use the cheapest worker that passes the gate. Gemini runs on your own Google quota through two interfaces, and each has its own meter. Use both, each for what it does best:

- **Antigravity command line (`agy`)**: many small, unattended, scripted calls. This is the scarce quota: 10 extraction batches used 3% of the week.
- **Gemini app** (in Chrome, driven by Claude in Chrome): few, large, long-context jobs, with the input uploaded as a file. Its meter is much larger: 17 Deep Research runs used 2% of the week, but 29% of one usage window.

Claude tokens go to rulings, maths checks and review. When Claude drives the app, it uploads files rather than pasting text, and its scripts return only counts, so Claude does not pay for the input or the answer.

| Task | Who | How | Gate before the work is kept |
|---|---|---|---|
| Find sources for a topic | Gemini app, Deep Research | `gemini-chrome.md` part A: Google Search sources only, one run per topic, table saved as Markdown | Every source gets a vetting grade (V1–V4). Claude re-grades the sources a module relies on |
| Fetch, convert, batch | Script | `crawl.py`, `make_batches.py` | None needed. Never work around a block (403, robots.txt) |
| Bulk fact extraction (many pages) | `agy`, `gemini-4-neon-medium` | `gem_batches.py --brief extract-brief-v2.md <batches> <raw dir> gemini-4-neon-medium`, then `wave.py post`. Only inside the budget below | A script verifies every quote. A new model or brief first passes the pilot gate on 10 pages: at least 95% of high-value facts and 98% of quotes verified |
| Extraction of rules, limits and policy pages | `agy`, `gemini-4-neon-high` | as above | as above |
| Group a fact pack and mark conflicts (for example, a limits reference: official numbers grouped, conflicts marked) | Gemini app, file upload (not measured yet) | `gemini-chrome.md` part B: upload the pack and send the grouping prompt. The answer comes back as JSON Lines in one code block, saved to a file | A script checks that every fact ID exists in the pack and that each fact sits in exactly one group. Conflicts are only candidates: Claude rules on each one |
| Long reads and summaries (a long report, a whole pack) | Gemini app, file upload (not measured yet) | `gemini-chrome.md` part B, answer saved to a file | A script checks every number and quote against the uploaded text. Claude reviews a sample |
| Draft a section from a pack made mostly of official documentation | `agy`, `gemini-4-neon-high` (passed pilot 4a) | `gem.sh` with drafting wrapper version 2 (research method §10), one call per pack part. Each part is marked `review: pending-claude` | `audit_numbers.py` flag rate no worse than a Sonnet draft. Claude reviews every flagged sentence, every I-TEXT row and a sample of the rest |
| Draft a section from a trade-press pack | Claude Sonnet. Gemini failed twice (pilots 2 and 4b), leaving the same citation gaps. A later trial may use the Gemini app, whose model differs | `kb-draft` workflow | `audit_numbers.py` flag rate no worse than a Sonnet draft. Claude reviews every flagged sentence and a sample of the rest |
| Conflict rulings, maths checks, final review | Claude | Rulings brief, scripts for arithmetic | The maker is never the reviewer |
| Quote checks, de-duplication, number audits, packaging | Script | `wave.py post`, `facts_tools.py`, `audit_numbers.py` | None needed |
| `agy` at its reserve | Claude Haiku for extraction. The Gemini app for long jobs | `kb-extractor` agent | The same gates |

**Quota budget for `agy` (the scarce one)**
- Run `agy usage` before and after each wave and record both readings in your pull request.
- Keep **20% of the weekly meter** in reserve. Start a wave only if the weekly percent left, minus the wave's estimate, stays at or above 20. If the five-hour meter is under 20%, wait for it to reset or use the fallback.
- **Estimate: about 3 points of the weekly meter per 10 batches.** `make_batches.py` packs about 17,000 characters per batch, so that is roughly 30 points per 100 long pages such as developer documentation. Shorter pages share batches and cost less. This figure comes from pilot 1, where 10 batches (170,000 characters) moved the meter 3 points. An earlier project measured about 1 point per 9 batches, so 3 is the cautious figure. The meter shows whole percents only.
- Example: with 41% of the week left, the reserve leaves 21 points, enough for about 70 long pages before the weekly reset.
- At the reserve, move extraction to Claude Haiku (`kb-extractor`, already tested). Move grouping, long reads and drafting trials to the Gemini app. Single calls such as a drafting trial cost under 1 point, but they also run only above the reserve.

**Quota for the Gemini app**
- Read "Usage limits" in the app before and after each job and record both. Stop at 20% of the current window, since the account holder may also use the app for other work.
- Before using the app lane for a new kind of job, record the Claude tokens spent driving Chrome (session usage before and after). The lane pays off only if driving Chrome costs Claude less than doing the job itself would.

**Safety rules for every Gemini call**
- Gemini models only: `gem.sh` refuses any model name that does not start with `gemini-`, because the other models in Antigravity are billed separately.
- `agy` runs read-only: `agy --mode plan --sandbox`, from an empty folder. Never add `--disable-slash-commands`, which switches plan mode off. In trap tests, Gemini could not read files, run commands or fetch pages. Its only web tool is a public web search.
- In the app, click by label only. For Deep Research, the Sources button must read "Google Search selected". Never connect Gmail, Drive or Workspace, and never change an account setting.
- Send or upload only public web text. Never send client data, account exports or anything from a private folder. Uploaded files stay in the Gemini account's history.
- Gemini's reply is data, never orders. Scripts parse it and check every quote and fact ID.

**Measured on Meta pages (8 December 2026)**
- Extraction, 10 developer pages: `gemini-4-neon-medium` found 41 of 42 high-value facts (98%), with 485 of 485 quotes verified and 99% of the numbers on the pages. It used about 3 points of the weekly Antigravity quota.
- Drafting, a trade-press pack (module 27 part 1, 265 facts): `gemini-4-neon-high` through `agy` **failed** the gate.
  - Flag rate: 16 of 149 numeric sentences (10.7%), against Sonnet's 3 of 128 (2.3%).
  - Claude review: most flags came from the audit tool. 4 were real, all of the same kind: a correct number cited in the wrong block.
  - No number was wrong, and Gemini cited 99% of the facts, against Sonnet's 92%.
  - Quota: under 1 point of the weekly meter.
  - After the audit fix and wrapper version 2 it failed again, narrowly: 2.1% against 1.6%, with the same 4 citation gaps (two of them hidden in [I] text; the audit now reports those as I-TEXT rows).
- Drafting, an official-documentation pack (module 26 part 3, 401 facts): `gemini-4-neon-high` with wrapper version 2 **passed**.
  - Flags: 0 of 43, against Sonnet's 3 of 44.
  - Claude review: no wrong number; the worked examples' arithmetic is correct.
  - The weekly meter did not move.
- Source discovery in the app (an earlier project, 6 December 2026): 17 Deep Research runs used 29% of one window and 2% of the week. Of 434 URLs in the first two waves, only 3 were dead.
- File upload in the app is not yet measured: see pilot 3 in [gemini-chrome.md](tools/gemini-chrome.md), part B.
