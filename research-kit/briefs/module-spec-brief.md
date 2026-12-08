# Brief: write the module specifications for one platform's knowledge base

You plan the modules of a beginner-friendly advertising knowledge base for PLATFORM. Writers will draft each module from verified facts; a script will route facts to your sections with the search query you give each section. You write the plan, not the modules.

Read, in this order:
1. `research-kit/briefs/writing-brief-v2.md` and one finished module, for example `meta/04-bidding-budget.md`: the module template every module follows (sections 1–7; "2. Mechanics" holds the numbered sub-sections you plan).
2. `meta/README.md` (what each Meta module is for) and the headings of the Meta modules: the Meta plan. Match its depth and style; mirror its module numbers and order where the platform has the same concept, so the knowledge bases can be compared.
3. TOPICS: the platform's topic table (topic ID → module file name).
4. DIGEST: for every topic, the pages the facts came from, with fact counts. This is what the facts cover. Plan sections only for what the facts can support, and make sure every page with many facts belongs to some section.

## Output: OUTPUT (one Write call; Markdown, exactly this shape)

```
# <PLATFORM> module specifications
<two lines: the reader (a beginner who will run campaigns), and that every module follows the writing brief template>

## <module file name, e.g. 04-bidding-budget.md>
Topic: <topic ID(s)>
Focus: <one or two sentences: what the reader must be able to do after this module>
Sections:
- 2.1 | <title> | `<FTS5 query>` | <what to cover, at most 40 words, including tables or worked examples wanted>
- 2.2 | ...
Define: <terms to define at first use, comma-separated>
Connects to: <module numbers>
```

Rules for sections:
- 6 to 14 sections per module; more for topics with many facts (over 2,000 facts: up to 18).
- The FTS5 query uses the platform's own terms, quoted phrases for multi-word terms, joined with OR (for example `"Target CPA" OR tCPA OR "target cost per action"`). 3 to 10 terms. No AND, no NEAR, no column filters, no hyphens outside quotes.
- Sections in a module must not overlap much: a term belongs in the query of the section that explains it.
- Put definitions and how-it-works first, then requirements and limits, then setup steps, then the platform's recommendations, then troubleshooting.
- Topic modules only, one per topic in TOPICS, plus `12-playbooks.md` (cross-topic recipes: plan 6 to 10 playbooks from what the facts support; give each a query) and `14-glossary.md` (no sections; just "compiled from all Define lists").
- Write in plain English; no marketing language.

Final reply: one line, `modules=N sections=N`.
