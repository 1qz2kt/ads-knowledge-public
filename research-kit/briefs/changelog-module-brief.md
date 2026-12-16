# Brief: write module 15, "Sources and changelog", for one platform

Input: an evidence pack (`research/drafts/changelog-pack.md` in the knowledge base named in your task) and the knowledge base's `README.md` (section 3, "How it was made and how far to trust it"). The reader is a beginner who wants to know where the knowledge base's facts come from, what changed on the platform and when, and what is still open.

Use only the pack and the README. Never add a date, number, URL, product name or claim the pack does not show. Write in your own words; never quote more than 14 words. Evidence tags: [M] the platform's own pages, [P] practitioners and trade press, [S] creator videos and social posts, [A] the platform's AI assistant, [I] our own reasoning or arithmetic. Cite every statement taken from the pack as `[M] ([source](URL))` with the URL the pack gives for it. Link modules by file name, e.g. `[04-bidding-budget](04-bidding-budget.md)`. Table cells must not contain the pipe character. Never mention packs, agents, lanes, fact ids, judges or research files in the text.

The module is written in two parts by two writers; your task names your part and output file. Write in steps (create the file, then append section by section).

## Part A: header and sections 1 to 5

```
# 15 — Sources and changelog
Verified on: <DATE> · Tags: see [README](README.md#evidence-tags)

**Where this sits:** <1–2 sentences: the reference module behind all others; where facts come from, what changed, what is open.>
**Read first:** [README](README.md)
**After this you can:**
- <3–5 bullets>
```

`## 1. How this knowledge base was sourced`: one paragraph (4–6 sentences) on the kinds of source and how each is used (the platform's pages settle definitions, limits and dated changes; practitioners and videos show practice and are always attributed; AI-assistant answers only where a platform page confirms them, if the pack has any). Then a table `| Kind of source | Tier | Sources read | Facts taken | What it is used for |` built from pack section A (group site sections into plain kinds; say "about" where you round). Then a short paragraph on how far to trust it, from the README's section 3 (quote checks, number audit, the "not known" check, freshness).

`## 2. Official timeline of platform changes, 2024 → 2026`: one line on scope (changes that affect campaigns, delivery, cost, measurement, policy or account administration; dates as the platform gives them; newest first). Then `| Date | What changed | Affects | Source |` with 40–80 rows chosen from pack section B: the changes that matter most to someone running campaigns. Merge rows that describe one change. Write "old → new" only where the pack states both. "Affects" links the module from the row's module name.
Then `### Changes without a published date`: 10–25 bullets, the most consequential rows of pack section C.
Then `### API versions and developer changes`: the version timetable from pack section D as a table, then a table `| Date | Change | Who it affects | Source |` with 10–25 advertiser-relevant API changes from section D (objectives, optimisation goals, bidding, budgets, audiences, measurement, reporting, catalogs, creatives, policy, upcoming sunsets). One sentence first: these matter to anyone whose tools or agency platform use the API.

`## 3. Changes reported by practitioners and not confirmed on a platform page`: one sentence on how to read it. Then `| Reported | What is claimed | By | Tier | Status | Source |` with the 15–40 most useful rows of pack section E. "By" is the author, site or channel the pack shows ("n/k" if none). "Status": "not confirmed" by default; "partly confirmed" or "confirmed" only when a row of section B or C clearly says the same thing, and then cite that [M] row too.

`## 4. What could not be accessed`: 4–8 bullets from pack section G and the pack's notes: sites that refused the crawler (with counts), sites whose robots.txt disallows reading, kinds of source not used and why (LinkedIn could not be read; Reddit blocks automated reading; X and Threads were left out by the owner's choice; the platform's AI assistant if the pack has no [A] facts), pages read in a browser rather than fetched (say so where section D says "in a browser"), and that pages fetched as short pages were kept.

`## 5. What is most likely to change next`: 5–10 bullets: scheduled changes dated after today (pack section F and the upcoming rows of section D), version sunsets, and features the pack describes as rolling out, beta or pilot. Each with its date and source. End with one line: the platform's pages win over this module whenever they differ; check the date on the page.

## Part B: section 6

`## 6. Open questions`: one paragraph (2–3 sentences): these are the questions the platform's public pages do not answer, or answer two ways; each module's own "What is not known" section has the full list.

`### Where the platform's own pages contradict each other`: a table `| Topic | One page says | Another page says | What to do | Sources |` from pack section H. "What to do": follow the newer page where the pack says which is current; otherwise the safer reading, marked [I].

Then one sub-section per module in pack section I, in module order: `### <Module title in plain words> ([NN](NN-name.md))`, 3–7 bullets: the open questions that most affect a decision about money, measurement or policy, each rewritten in one or two plain sentences (keep any [M]/[A]/[S] tag and source link the original bullet carries; drop bullets that only restate a missing page title). End each sub-section with: `Full list: [NN, section 5](NN-name.md#5-what-is-not-known).`

## Final reply (at most 4 lines)
`part=A|B words=N rows_timeline=N rows_practitioner=N modules=N` and anything in the pack you could not use or that looked wrong.
