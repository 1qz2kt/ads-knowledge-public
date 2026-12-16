# Brief: write module 17, "Running a full project", for one platform

ROOT is the knowledge base folder named in your task. The module is written in two parts by two writers; your task names your part and your output file (in `ROOT/research/drafts/`). The orchestrator joins them: part 1 ends after `### 2.6`, part 2 starts at `### 2.7`.

## What this module is for
Module 12 gives procedures for single moments (launch, the first weeks, the weekly review, testing, scaling, a drop in results). This module answers what comes before and around them: **which objective or campaign type, which optimisation event, goal and structure to choose for a given business** (decision trees), and **how to run a whole project for six months without surprises** (phases, cadence, incident playbooks, and three simulated six-month projects in which the usual problems happen and are solved). Read it as: an operator who has run these projects many times writes down exactly how to do it.

It adds no new facts. Every rule names its reason, the evidence tag of that reason, and the module sub-section that explains it: `(why: [04-bidding-budget, 2.3](04-bidding-budget.md))`. Where the platform is silent, say so and offer the practitioner option as an option ([P] or [S]) or our own choice ([I], reasoning shown). Never present a practitioner or creator number as the platform's. Tags: [M] the platform's own pages, [P] practitioners and trade press, [S] creator videos and social posts, [A] the platform's AI assistant (a lead to check, never a rule), [I] our own reasoning, illustration or arithmetic.

## How to look things up (token rules)
1. Read `ROOT/12-playbooks.md` in full first (do not repeat its procedures; link to them: "follow `[12, 2.2](12-playbooks.md)`").
2. `ROOT/research/drafts/headings.txt` lists every heading of every module with file and line. Use it to find the sub-section to cite.
3. Find facts with grep across modules, for example `grep -n -i "learning period" ROOT/0*.md ROOT/1*.md ROOT/2*.md | cut -c1-300`, then read only the lines you need with `sed -n 'START,ENDp' FILE`. Read a sub-section in full only when you cite it for a decision.
4. Each module's "## 5. What is not known" says what the platform's pages do not settle; check it before stating a rule as the platform's.
5. Glossary links: `[term](14-glossary.md#anchor)`; check the anchor exists with `grep -c 'id="anchor"' ROOT/14-glossary.md`.
6. Write only your output file. Do not edit any module.

## Shared businesses (both parts use exactly these; every figure invented, tagged [I])
- **Shop (Sales).** Home-goods web shop: average order value USD 80, gross margin 45%, break-even cost per purchase USD 36 (80 × 0.45), target USD 30; budget USD 9,000 a month at start (about USD 300 a day); 400 products; an e-commerce platform that can send purchase events with value and currency through the platform's standard integration.
- **Cleaning company (Leads).** Recurring home-cleaning contracts sold by phone after a lead. First-year contract value USD 1,800, gross margin 40% (gross profit USD 720); 50% of leads qualify, 20% of qualified leads sign. Value per lead = 0.5 × 0.2 × 720 = USD 72; break-even cost per lead USD 72; target USD 30. Budget USD 4,500 a month; customer list and CRM available. Not in a restricted or special category.
- **Fitness app (App).** Subscription app on iOS and Android with a 7-day free trial; a mobile measurement partner installed; trial-to-paid 35%; first-year net revenue per paying user USD 60. Value per trial = 0.35 × 60 = USD 21; target cost per trial USD 12; budget USD 15,000 a month; about 60% of installs on iOS.
Recompute every derived number and show the arithmetic.

## Part 1: header, section 1, sections 2.1 to 2.6

Header exactly like the other modules:
```
# 17 — Running a full project: decision trees, campaign structure and runbook

Verified on: <DATE> · Tags: see [README](README.md#evidence-tags)

**Where this sits:** <2–3 sentences: after 12; adds no new facts; every rule links to where it is explained.>
**Read first:** <links to 00, 01, 02, 03, 04, 10, 11, 12 and the objective modules>
**After this you can:**
- <4–6 bullets>

How to read the numbers. <one paragraph: the three businesses and their figures are invented, tagged [I], arithmetic shown; the platform's own figures are tagged [M]; a rule resting only on a practitioner is tagged [P].>
```
`## 1. The idea in plain words`: a 200–350-word story of the three owners deciding what to run on this platform, no tags or definitions. Then `### Key terms used in this module`: pointers to existing glossary entries and modules (define nothing new).

`## 2. Mechanics` opens with one paragraph on how to read a tree: each node is a question; each answer leads to the next node or a setting; each node carries its reason's tag and link; each tree ends with **"Revisit this tree if…"**: the concrete evidence that would change a branch.

- `### 2.1 Tree 0: which objective or campaign type, which optimisation event`: business outcome → objective or campaign type (see your task's platform notes), then the **volume test**: can the budget buy enough of the chosen event for the platform's bidding to learn? Use the platform's own figures from the modules, with their exact scope; where the modules give none, say so and use a stated [I] rule. If the test fails: options in order with trade-offs (raise budget; fewer campaigns or ad groups; an event earlier in the funnel; accept limited learning knowingly). Worked with all three businesses.
- `### 2.2 Tree S: Sales`, `### 2.3 Tree L: Leads`, `### 2.4 Tree A: App promotion`: nodes in order (S1, S2, … each a bold question with a table of conditions → choice → why), from readiness of the signal through location of the conversion, catalog or feed, goal and bid strategy, automated versus manual campaign, structure by budget tier, budget and targets, creative, audiences and exclusions, measurement checks before launch. Work the matching business through every node, with its decision in bold. End each tree with "Revisit this tree if…".
- `### 2.5 Calls and messages as the conversion`: when call or message conversions fit a Sales or Leads project, what can and cannot be optimised, a short tree.
- `### 2.6 One account, several objectives`: running Sales, Leads and App campaigns side by side: overlap and priority rules, shared budgets or audiences, exclusions, budget split by marginal return, account limits, a naming convention and a change log.

Target 10,000–13,000 words.

## Part 2: sections 2.7 to 2.11, then 3 to 7

- `### 2.7 The project in phases`: Phase 0 economics and targets; 1 tracking and data (build and verify; acceptance tests); 2 account health and policy pre-check; 3 build (trees in 2.1–2.6, naming, change log); 4 launch and learning (follow 12); 5 stabilise (weeks 3–4); 6 creative engine; 7 scale (months 2–3); 8 validate incrementality (the platform's lift or experiment tools, once eligible); 9 peak season; 10 steady state. For each: entry condition, steps (linked), exit condition, the usual mistake.
- `### 2.8 Operating cadence`: daily 5-minute fault check; weekly review (link 12); monthly (reconcile platform numbers with store, CRM or measurement partner; creative audit; account health; policy and product changes, linking `[15-sources-changelog](15-sources-changelog.md)`); quarterly (structure review, incrementality, targets reset). Then copy-ready templates in fenced text blocks: change-log entry, weekly review sheet, incident record, decision record.
- `### 2.9 Incident playbooks`: at least 20 incidents, each a table row or short block: symptom → first check → likely causes (cheapest to rule out first) → action → prevention → link. Cover at least: tracking break after a site change; double counting (platform reports more than the store or CRM); match or data-quality drop; feed or catalog errors; ad disapproval; account suspension or restriction; payment failure; under-delivery (target too tight, audience too narrow, budget limited); spend above the daily budget; a bid strategy stuck learning or limited; sudden rise in cost per result; reporting lag mistaken for a drop; offline or CRM upload errors; app measurement gaps on iOS; cannibalisation between campaigns; creative fatigue; a policy or product change; a scheduled platform change.
- `### 2.10 Three simulated six-month projects`: one per business, 26 weeks each, as a week-by-week table (week, spend, results, cost per result, key event, decision) plus short narratives for the 4–6 incidents each project meets. Realistic, not rosy: at least one bad decision per project that is caught and reversed. Every number [I] and recomputed; every decision cites the rule it follows (2.x here, or 11 or 12).
- `### 2.11 Rules that keep a project smooth`: 25–30 rules, one line each with tag and link, ordered by how much money they save.

Then `## 3. Practitioner evidence` (structures practitioners use on this platform, each with who, when, data, and how it relates to the platform's guidance; reuse rows from modules 03, 04, 11 and 12 and cite them); `## 4. Field hypotheses (untested)` with `### 4.1 Creator videos and social posts [S]` and `### 4.2 AI-assistant answers [A]` (only if the modules carry [A] items; otherwise one line saying none were used for this platform), each a hypothesis plus a test you could run inside one of the three projects; `## 5. What is not known` (what the trees had to decide without the platform's guidance, each with the [I] choice made); `## 6. Check yourself` (8–10 questions with answers in a collapsed `<details>` block); `## 7. Connects to` (links to every module the trees use).

Target 12,000–15,000 words.

## Style
Write for a reader with no prior knowledge and unlimited patience: plain words first, then the precise term. Never mention research files, agents, audits, packs, lanes or fact codes. Use tables and fenced diagrams where they make a decision faster. No quotation longer than 14 words. No client or brand names except the platform's own products and practitioners as cited in the modules. Write in steps: create the file, then append one section at a time.

## Final reply (at most 6 lines)
Word count; trees, nodes, incidents and rules counted; decisions that rest only on [P], [S] or [I] (count); places where the modules contradict each other and you had to choose; anything you could not support.
