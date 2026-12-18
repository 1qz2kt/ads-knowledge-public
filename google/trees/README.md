# Google decision trees as data

Generated from [17-project-runbook](../17-project-runbook.md) section 2 by `.github/scripts/build_trees.py`; do not edit by hand. The module is the source: change it, then run `python3 -I .github/scripts/build_trees.py`. Checked 2026-12-06, updated 2026-12-18 (the module's own dates; for Google "updated" is the date in the module's "Corrected on" header, which can name a correction outside section 2, so it is not the date the trees changed).

| Tree | What it decides | Module section | Nodes | Facts cited | Start at |
|---|---|---|---|---|---|
| [0](tree-0.yaml) | Tree 0: which objective or campaign type, which optimisation event | 2.1 | 4 | 79 | T0.1 |
| [S](tree-s.yaml) | Tree S: Sales | 2.2 | 10 | 94 | S1 |
| [L](tree-l.yaml) | Tree L: Leads | 2.3 | 10 | 99 | L1 |
| [A](tree-a.yaml) | Tree A: App promotion | 2.4 | 10 | 78 | A1 |
| [C](tree-c.yaml) | Calls and messages as the conversion | 2.5 | 5 | 43 | C1 |

## How to walk a tree (people and agents)

1. Read `use_when` to confirm the tree fits the question. (Google's module has no separate "use it when" line, so `use_when` is the opening text of the section; for tree 0 it includes the outline of its four nodes.)
2. Start at `start`. At each node, read `title` and `text`; where the text says `[table N]`, read the node's `tables[N-1]` (each row is one case, under `columns`). The text gives each branch with its reason and evidence tag.
3. Go to `next` unless the text sends you elsewhere: `refers_to` lists the nodes it names, and `see` the module sections that explain a step (module, section). An ID that is not in this file belongs to the tree whose letter or `T0.` prefix it carries (T0.x is in tree-0.yaml, S1 to S10 in tree-s.yaml, L1 to L10 in tree-l.yaml, A1 to A10 in tree-a.yaml, C1 to C5 in tree-c.yaml). `refers_to` lists only nodes that exist in these files. The starting node of each tree is `start`. Tree 0's branches name whole trees (the outline in its `use_when`: Tree S, L, A, and section 2.5 for calls), not nodes, so `refers_to` does not link them: go to the `start` of the tree named (S1, L1, A1, and C1 for section 2.5).
4. Read `tags` before relying on a node: the tags are those of the [Google README](../README.md#evidence-tags), copied below.
5. Finish with `revisit_if`: the evidence that would change a branch. A tree records today's reasons, not a permanent rule.
6. Module links inside `text` are relative to `google/` (the module's own folder).
7. To check a claim, look up its facts: each node's `sources` is its Sources line from the module, `facts` the fact IDs behind it and `facts_not_found` the numbers with no matching fact (an empty `sources` means the module has no Sources line for that node: only L1). In the module the Sources line of a tree's last node comes after "Revisit this tree if..." and covers the node and that line, so it is in the node's `sources` and also in the tree's `revisit_sources`. The tree's `revisit_sources` and `revisit_facts` do the same for its "Revisit this tree if..." line, and the tree's own `facts` and `facts_not_found` are all of them together. For example `python3 research-kit/tools/kb_query.py --facts google/research/facts.jsonl --fid <fact ID>`, or resolve one number with `--cite 17-project-runbook F12`.

## Evidence tags (copied from the Google README)

| Tag | Meaning |
|---|---|
| [M] | Google's own help pages, policies, developer docs or announcements |
| [E] | Google's own engineering or research work: engineering blog posts, research papers, patent filings, earnings-call remarks, official videos. It shows what was built and tested (a patent shows a design, not proof that it was built), not what one advertiser will see. How-to videos that Google publishes as help content are [M] |
| [P] | Practitioners: agencies, tool makers, trade press (with sample and method where given) |
| [S] | Creator videos (read through NotebookLM): a hypothesis to test, not a rule |
| [A] | An answer from the platform's AI advisor: a lead, checked against [M] where possible |
| [T] | A standard textbook or peer-reviewed paper that was actually read, with the venue named in the claim. True as theory; it says nothing about how Google applies it |
| [I] | Our own explanation, illustration or arithmetic |

Answer with the node ID and the module section, for example "tree S, node S6 (17-project-runbook §2.2) [M]", and give the date above.

## From the module: how to read a tree

How to read a tree. Each tree is a list of nodes. A node is a question. Each answer leads to the next node or to a setting. Each answer carries the tag of its reason and a link to where that reason is explained, written as `(why: [04-bidding-budget, 2.5](../04-bidding-budget.md))`; in tables the same is shortened to `[04, 2.5]`. Where a node is worked for one of the three businesses, the decision is in bold and carries a tag. For the limits and defaults a step relies on, [reference/limits](reference/limits.md), [reference/settings](reference/settings.md) and [reference/search-matching](reference/search-matching.md) hold the full lists; the arithmetic behind bids, learning data volume, attribution and lift tests is in [maths/README](maths/README.md). Strategy names: from June 2026 Google Ads shows Target CPA and Target ROAS as standalone options, and the old labels "Maximize conversions with a Target CPA" and "Maximize conversion value with a Target ROAS" function the same and both appear during the transition `[M]` ([04, 2.2](../04-bidding-budget.md)). Every tree ends with **"Revisit this tree if..."**: the concrete evidence that would change a branch. Trees choose; procedures live in module 12, and each tree points to them ("follow [12, 2.2](../12-playbooks.md)").
