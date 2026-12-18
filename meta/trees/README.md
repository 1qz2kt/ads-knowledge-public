# Meta decision trees as data

Generated from [17-project-runbook](../17-project-runbook.md) section 2 by `.github/scripts/build_trees.py`; do not edit by hand. The module is the source: change it, then run `python3 -I .github/scripts/build_trees.py`. Checked 2026-12-01, updated 2026-12-18 (the module's own dates).

| Tree | What it decides | Module section | Nodes | Facts cited | Start at |
|---|---|---|---|---|---|
| [0](tree-0.yaml) | Tree 0: which objective, which optimisation event | 2.1 | 5 | 67 | 0.1 |
| [S](tree-s.yaml) | Tree S: Sales | 2.2 | 10 | 183 | S1 |
| [L](tree-l.yaml) | Tree L: Leads | 2.3 | 8 | 106 | L1 |
| [A](tree-a.yaml) | Tree A: App promotion | 2.4 | 8 | 100 | A1 |
| [M](tree-m.yaml) | Messaging and calls as the conversion | 2.5 | 5 | 77 | M1 |

## How to walk a tree (people and agents)

1. Read `use_when` to confirm the tree fits the question.
2. Start at `start`. At each node, read `title` and `text`; where the text says `[table N]`, read the node's `tables[N-1]` (each row is one case, under `columns`). The text gives each branch with its reason and evidence tag.
3. Go to `next` unless the text sends you elsewhere: `refers_to` lists the nodes it names, and `see` the module sections that explain a step (module, section).
4. Read `tags` before relying on a node: `M` platform page, `E` Meta engineering, `P` practitioner, `S` social post (a hypothesis), `A` platform AI assistant, `K` background knowledge, `I` our own reasoning or arithmetic.
5. Finish with `revisit_if`: the evidence that would change a branch. A tree records today's reasons, not a permanent rule.
6. Module links inside `text` are relative to `meta/` (the module's own folder).
7. To check a claim, look up its facts: `facts` lists the fact IDs behind the tree's `sources` line, for example `python3 research-kit/tools/kb_query.py --facts meta/research/facts.jsonl --fid <fact ID>`, or resolve one number with `--cite 17-project-runbook F12`. `facts_not_found` lists numbers with no matching fact.

Answer with the node ID and the module section, for example "tree S, node S6 (17-project-runbook §2.2) [M]", and give the date above.

## From the module: how to read a tree, and the three example businesses

**How to read a tree.** Each tree in this module is a list of numbered nodes. A node is a question about the business or the account. Each possible answer sends you either to a later node or to a setting, and every answer carries the reason for the branch, the evidence tag of that reason and a link to the sub-section that explains it, in the form (why: [04-bidding-budget, 2.2.6](../04-bidding-budget.md)). Where Meta's pages are silent the node says so, and the branch is either an option from a named practitioner (`[P]` or `[S]`) or our own choice (`[I]`, with the reasoning shown). Nodes that need a number from the business use the three example businesses, whose sums are repeated here so that every number can be checked.

| | Shop (Sales) | Cleaning company (Leads) | Fitness app (App promotion) |
|---|---|---|---|
| What is sold | Home goods, 400 products | Recurring home-cleaning contracts | Subscription, 7-day free trial |
| Value of one unit | Average order value USD 80, gross margin 45%, so gross profit per purchase 80 × 0.45 = USD 36 | First-year contract USD 1,800, margin 40%, so gross profit USD 720 | First-year net revenue per paying user USD 60 |
| Funnel rates | none needed | 50% of leads qualify; 20% of qualified sign | Trial to paid 35% |
| Value of the event we optimise | Purchase: USD 36 (break-even cost per purchase) | Lead: 0.5 × 0.2 × 720 = USD 72 (break-even cost per lead) | Trial: 0.35 × 60 = USD 21 (break-even cost per trial) |
| Target cost per event | USD 30 per purchase | USD 30 per lead | USD 12 per trial |
| Budget | USD 9,000 a month = USD 300 a day = USD 2,100 a week | USD 4,500 a month = USD 150 a day = USD 1,050 a week | USD 15,000 a month = USD 500 a day = USD 3,500 a week |

(Monthly budgets are divided by 30 days; weekly = daily × 7. All figures `[I]`.) For the limits and defaults a step relies on, [reference/limits](reference/limits.md) and [reference/settings](reference/settings.md) hold the full lists; the arithmetic behind the volume test, bids, attribution and lift tests is in [maths/README](maths/README.md). Every tree ends with **"Revisit this tree if…"**: the concrete evidence that would change a branch, so that the tree is a record of today's reasons and not a permanent rule.
