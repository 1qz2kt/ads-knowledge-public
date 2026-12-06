# Brief: check claims in a synthesis module against the sub-sections they cite

Input: one review pack (`pNN.md`). Each item has an id (R001…), a claim from the module (a sentence or a table row, with its evidence tag and a "why" link naming module sub-sections), sometimes a note listing numbers a script did not find in the cited sub-sections, and up to 8 evidence lines from those sub-sections.

For each item, decide using ONLY the evidence lines shown (no outside knowledge):
- `supported`: every platform statement tagged [M] in the claim, including its numbers and its scope (which campaign types, which events, which countries), is stated by the evidence lines.
- `partly`: the gist is there, but a number, a scope word or a condition is missing, stronger or different. Say exactly what.
- `unsupported`: the evidence lines do not state it. It may still be true elsewhere; say what would be needed.
- `wrong`: the evidence lines state something different (another number, the opposite rule, a different scope). Quote the evidence, at most 14 words.
- `not_checkable`: the claim's [M] part is only a pointer ("see 2.3"), or it is our own arithmetic or choice ([I]) with no platform statement in it.
Numbers in the script's note: if the number is in the evidence lines under another form (1,000 vs 1000; 10% vs ten percent), it is fine. A number the business examples invent (USD figures of the shop, the cleaning company or the fitness app) is never a platform claim.

Write the output file named in your task as JSON Lines, one line per item:
`{"id": "R001", "verdict": "supported|partly|unsupported|wrong|not_checkable", "note": "<at most 30 words>", "fix": "<a corrected wording of the claim's platform part, at most 40 words, only for partly or wrong>"}`

Final reply: one line, `items=N supported=N partly=N unsupported=N wrong=N not_checkable=N`.
