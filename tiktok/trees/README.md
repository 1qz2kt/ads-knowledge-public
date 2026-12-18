# TikTok decision trees as data

Generated from [17-project-runbook](../17-project-runbook.md) section 2 by `.github/scripts/build_trees.py`; do not edit by hand. The module is the source: change it, then run `python3 -I .github/scripts/build_trees.py`. Checked 2026-12-06, updated 2026-12-17 (the module's own dates).

| Tree | What it decides | Module section | Nodes | Facts cited | Start at |
|---|---|---|---|---|---|
| [0](tree-0.yaml) | Tree 0: which objective or campaign type, which optimization event | 2.1 | 7 | 103 | 0.1 |
| [S](tree-s.yaml) | Tree S: Sales | 2.2 | 10 + 1 branch | 120 | S1 |
| [L](tree-l.yaml) | Tree L: Leads | 2.3 | 10 | 109 | L1 |
| [A](tree-a.yaml) | Tree A: App promotion | 2.4 | 10 | 83 | A1 |
| [M](tree-m.yaml) | Calls and messages as the conversion | 2.5 | 5 | 37 | M1 |

## How to walk a tree (people and agents)

1. Read `use_when` to confirm the tree fits the question. (TikTok's module has no separate "use it when" line, so `use_when` is the opening text of the section.)
2. Start at `start`. At each node, read `title` and `text`; where the text says `[table N]`, read the node's `tables[N-1]` (each row is one case, under `columns`). The text gives each branch with its reason and evidence tag.
3. Go to `next` unless the text sends you elsewhere: `refers_to` lists the nodes it names, and `see` the module sections that explain a step (module, section). An ID that is not in this file belongs to the tree whose letter or `0.` prefix it carries (0.x is in tree-0.yaml, S1 in tree-s.yaml). Tree M (module section 2.5) is named in node 0.2 only as "Section 2.5", not by a node ID, and the starting node of each tree is `start`. A node with `kind: "branch"` (the module's "Branch S-Shop") is entered from the node that names it, so its `next` is null and the node before it has `next: null` too; a node without `kind` is an ordinary node.
4. Read `tags` before relying on a node: the tags are those of the [TikTok README](../README.md#evidence-tags), copied below.
5. Finish with `revisit_if`: the evidence that would change a branch. A tree records today's reasons, not a permanent rule.
6. Module links inside `text` are relative to `tiktok/` (the module's own folder).
7. To check a claim, look up its facts: each node's `sources` is its Sources line from the module, `facts` the fact IDs behind it and `facts_not_found` the numbers with no matching fact (a node with an empty `sources` has no Sources line in the module). The tree's `revisit_sources` and `revisit_facts` do the same for its "Revisit this tree if…" line, and the tree's own `facts` and `facts_not_found` are all of them together. For example `python3 research-kit/tools/kb_query.py --facts tiktok/research/facts.jsonl --fid <fact ID>`, or resolve one number with `--cite 17-project-runbook F12`.

## Evidence tags (copied from the TikTok README)

| Tag | Meaning |
|---|---|
| [M] | TikTok's own help pages, policies, developer docs or announcements |
| [E] | TikTok's own engineering or research work, including ByteDance research papers (the entry then names the system the paper itself names, which may be Douyin or another ByteDance product, not TikTok): engineering blog posts, research papers, patent filings, earnings-call remarks, official videos. It shows what was built and tested (a patent shows a design, not proof that it was built), not what one advertiser will see |
| [P] | Practitioners: agencies, tool makers, trade press (with sample and method where given) |
| [S] | Creator videos (read through NotebookLM): a hypothesis to test, not a rule |
| [A] | An answer from the platform's AI advisor: a lead, checked against [M] where possible |
| [T] | A standard textbook or peer-reviewed paper that was actually read, with the venue named in the claim. True as theory; it says nothing about how TikTok applies it |
| [I] | Our own explanation, illustration or arithmetic |

Answer with the node ID and the module section, for example "tree S, node S6 (17-project-runbook §2.2) [M]", and give the date above.

## From the module: how to read a tree

A decision tree here is a list of nodes. Each node is a question in bold. Under it, a table lists the conditions you may find, the choice each leads to, and the reason, written as `(why: module, section)`, linked to that module with the evidence tag of that reason in front of the link. An answer either sends you to the next node or fixes a setting. Where the platform's pages are silent the table says so and gives our own choice tagged [I] with its reasoning, or a practitioner option tagged [P] or [S]. Each tree ends with "Revisit this tree if…", the concrete evidence that should make you walk it again. Decisions for the three shared businesses are written in bold under the table of the node they belong to; module 12 holds the procedures that follow the decisions ([12, 2.1 to 2.9](../12-playbooks.md)). To look up a figure or a setting, use [reference/limits.md](reference/limits.md) (every threshold, minimum, cap and time window, with the date checked) and [reference/settings.md](reference/settings.md) (where a setting sits, its choices and its default; the page warns that a language model sorted the rows and none was seen on screen). The sums behind the tests are on the pages in [maths](maths/README.md).
