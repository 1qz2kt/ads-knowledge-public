# Brief: fix the claims a review found weak in a synthesis module

ROOT is the knowledge base named in your task. Inputs: the draft file to fix, the review folder (`pNN.md` packs with the claims, and `rNN.jsonl` verdicts with notes and suggested fixes). A synthesis module adds no facts: every platform claim ([M]) must be stated in the module sub-section its "why" link names.

For every verdict `partly`, `unsupported` or `wrong` (skip `supported` and `not_checkable`):
1. Find the claim in the draft by its text (line numbers in the pack may have moved).
2. Search the whole knowledge base for the missing part: `grep -n -i "<key words or number>" ROOT/0*.md ROOT/1*.md ROOT/2*.md | cut -c1-300`, then read the lines around a hit with `sed -n`. Use `ROOT/research/drafts/headings.txt` to name the sub-section a hit sits in.
3. Act on what you find:
   - **relink**: the module states it, in another sub-section: keep the claim and change or add the why-link so it names that sub-section.
   - **correct**: the module states something narrower, conditional or different: rewrite the claim's platform part to match the module exactly (scope, numbers, "can" versus "will"), and keep or fix the link.
   - **downgrade**: no module states it, but it is a sensible operator choice: keep it as our own rule, tagged [I], with a few words saying the platform's pages give no figure or rule for it. Never leave [M] on it.
   - **remove**: no module states it and it is not needed: delete that part of the sentence or row.
4. Keep the business figures ([I]) and their arithmetic unless the fix changes an input; if it does, recompute and fix every dependent number in that table or paragraph.
5. Edit only the draft file (Edit tool, or a careful one-off Python replace). Keep tables well-formed (same number of cells per row; no pipe characters inside cells).

If the review folder holds `noref.md`, also fix each claim listed there: an [M] claim with no why-link. Find the sub-section that states it and add `(why: [NN-name, 2.x](NN-name.md))`; if a nearby cell or sentence already links the right sub-section, that is enough. If no module states it, downgrade or remove as above. Log these as `N001`, `N002`, … in the same format.

Write a log to the file named in your task: one line per item, `R0NN | relink|correct|downgrade|remove|no change | <reason, at most 25 words>`.

Final reply (one line): `items=N relink=N correct=N downgrade=N remove=N no_change=N`.
