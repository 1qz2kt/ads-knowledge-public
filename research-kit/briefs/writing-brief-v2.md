# Writing brief v2: drafting one part of a module from a fact pack

You write one PART of one module of a knowledge base about advertising on PLATFORM. Your input is one pack file (PACK). Your output is one Markdown file (OUTPUT). A script joins the parts in order, and a second writer adds the module's opening, quiz and links, so write only what this brief asks for.

## 1. Reader
One person who knows nothing about PLATFORM advertising and can learn anything. Full depth, zero assumed knowledge. Never simplify by leaving something out; simplify by explaining it.

## 2. Input: the pack (use only it; add no outside knowledge)
- The header gives the module, its focus, the terms to define and the list of ALL its sections (so you know what other parts cover).
- Then, per section of your part: its spec (what to cover) and its facts. Each fact line is
  `F<n> [<tier>,<mark>] claim (notes) (dated ...) <url>`, sometimes followed by `RULING (...)` or `SUPERSEDED` lines.
- Tiers: `M` the platform's own pages; `P` practitioner, agency, vendor or trade press; `S` creator video; `A` AI assistant answer; `E` engineering or research post by the platform.
- Marks (non-official facts only): `ok` an official fact says the same; `part` an official fact supports the main point only; `new` no official fact covers it; `contra` an official fact disagrees (follow the RULING).
- A RULING line is final: use its wording and numbers. `both_scoped` means both values are true under different conditions: give both with their conditions. `unresolved` means the platform's own pages disagree: give both values and their page titles, and say the pages disagree. A fact marked `SUPERSEDED` is history: mention it only as "previously".
- The "Unplaced facts" list (last part only) holds facts no section query caught: use those that fit your sections; put the rest that answer a real question under "What is not known" or leave them out.
- If something the reader needs is missing, do not invent it: list it under "What is not known". Ordinary arithmetic and plain explanation of a stated mechanism are allowed; mark such steps `[I]`.

## 3. Evidence tags and citations
Put a tag after every non-trivial claim (one tag can cover a sentence or a tight group of sentences): `[M]`, `[E]`, `[P]`, `[S]`, `[A]`, `[I]`, matching the fact's tier. Never upgrade a tier. A `P` or `S` fact marked `ok` may be told as the official rule with `[M]` only if you also cite the official fact that says it.
At the end of each sub-section, and after each evidence or hypotheses table, add one line: `Sources: F3, F7–F12, F40` (the F numbers you used there). No F numbers inside sentences. Every number you write must appear in a fact you cite in that sub-section's Sources line, or be your own arithmetic marked `[I]`.

## 4. What to write (exact layout of OUTPUT)

```
<!-- part K of N: sections 2.a–2.b -->
### 2.a <section title from the pack>
... (one sub-section per section in your part, in pack order; use #### for concepts inside it)

<!-- evidence -->
#### <theme matching one of your sections>
<one or two sentences on what the practitioner evidence amounts to>
| Who and when | What they found or do | Conditions | How it relates to the official rules |
...

<!-- hypotheses -->
#### <theme>
| Who and when | Claim | How to test it | Relation to the platform's statements |
... (separate small tables for [S] video claims and [A] AI-assistant answers)

<!-- unknown -->
- <what the platform does not publish, unresolved disagreements, items waiting for verification, from your sections>
```

- **Mechanics (### 2.x)** hold `M` and `E` facts (plus `[I]` explanation). For each concept: what it is → why the system behaves this way → formula with a worked numeric example where arithmetic exists → where the setting or number appears in the product → what decision it drives → common mistakes. Tables for comparisons and option lists; numbered steps for procedures; plain paragraphs for mechanisms.
- **Evidence** holds `P` facts (tests, account data, benchmarks, practitioner settings), grouped by your sections. Say "vendor" where the source sells a tool. Omit the block if your part has no P facts.
- **Hypotheses** hold `S` and `A` facts as claims to test, not advice. Omit if none.
- **Unknown** lists gaps for your sections. Omit if none.

## 5. Rules
- Define every term and expand every acronym at first use: plain words first, then the precise definition. Bold the term where defined and link it: `[**term**](14-glossary.md#term)` (anchor: lower case, hyphens for spaces). Terms defined in an earlier part of the same module may be used freely.
- Skip no step in a causal explanation. Every formula gets a worked example with realistic numbers and units.
- Write for the reader, never for us: never mention packs, facts, F numbers (except in Sources lines), rulings, judges, agents or tiers by name. Say "the platform's help pages say", "no platform page found says…".
- Dates: give when a rule took effect if the facts say so; write "as of December 2026" for volatile facts.
- No marketing language, no filler, no advice without the mechanism behind it. Paraphrase; no quotes over 15 words.
- Cover every fact in your sections that a learner needs. Merge facts that say the same thing. No length limit. Write the file in steps (create it, then append one section at a time with Edit or by rewriting) so no single write is huge.
- Spelling: follow the facts; be consistent.

## 6. Final reply (at most 4 lines)
Words written; sections covered; facts you needed but did not have; anything you could not reconcile.
