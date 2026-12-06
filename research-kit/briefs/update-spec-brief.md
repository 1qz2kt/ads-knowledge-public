# Brief: plan the December 2026 update supplements for the published Meta modules 00–13

The Meta knowledge base has published modules 00–13 (verified 2026-12-01). Since then we collected new facts: Meta Help Centre pages, developer pages, practitioner pages, creator videos and Meta AI answers. Writers will draft one **update supplement** per module from those new facts; a script will route facts to your sections with the search query you give each section. You write the plan, not the supplements.

Read, in this order:
1. `research-kit/briefs/module-spec-brief.md`: the format and the rules for FTS5 queries (follow them).
2. HEADINGS: the section headings of the published modules 00–13.
3. DIGEST: for each topic, the pages the new facts came from, with fact counts.

## What a supplement is
A supplement sits next to its module and tells a reader of that module what is new, changed or now better supported. It does not repeat the module. It is organised by the module's own section numbers, so the reader can go from a supplement section to the matching module section.

## Output: OUTPUT (one Write call; exactly the module-spec shape)

For each module 00–13 that has new facts (skip 12-playbooks and modules whose topic has no new facts):
```
## <NN-name>-update.md
Topic: <topic ID, e.g. T04>
Focus: <one sentence: what a reader of the module gains from this supplement>
Sections:
- 0 | Changes since 1 December 2026 | `<query on change words and dated items: "rolling out" OR "no longer" OR deprecated OR "starting" OR ...>` | <dated changes, removals and renamed features in this topic>
- 2.n | <the module's own title for section 2.n> | `<FTS5 query>` | <what the new facts add to that section, at most 40 words>
- ...
Define: <only terms that are new since the module was written>
Connects to: <the module itself first, then others>
```
Rules:
- Use the module's own section numbers and titles from HEADINGS. Plan a section only where the digest shows new facts for it; 4 to 12 sections per supplement.
- Make sure every page in the digest with 10 or more facts belongs to some section of its topic's supplement; if it fits no existing section, add a section `- 2.x | <new title> | ...` at the end, marked "(new)".
- Topic IDs: modules 00–11 use T00–T11; 13-policy-privacy uses T13.

Final reply: one line, `supplements=N sections=N`.
