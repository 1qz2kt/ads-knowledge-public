# Brief: review numbers that no fact holds

Input: a pack file (path in your task). Each item is one line of a drafted knowledge-base module that holds a number the audit found in no fact. The item shows the id (`<module>:<line>`), the numbers not found, the full LINE as it stands in the module, and the module's facts closest to it (F-number, tier, text).

For each item decide one verdict:
- `example`: the number is our own illustration or arithmetic (a worked example, an assumed spend, a calculation from cited rules). Add the tag `[I]` at the end of the sentence or table cell that holds it, unless an `[I]` is already there. Change nothing else.
- `fix`: a fact shown says something different (for example 30% where the line says 50%, or a different unit). Correct the number to what the fact says and keep the rest of the line.
- `keep`: the audit misread the line: a section number, a date, a unit conversion of a number that is in a fact (3X lower, 1,000 impressions in a definition of CPM), list numbering, or a count the line makes from items it lists. No change.
- `remove`: the line states a number as a platform rule or a source's figure, and no fact shown supports it. Remove only that sentence or clause (or empty the table cell, writing "not stated" in it). Keep the line's Markdown shape (table pipes, list marker, links, tags).

Rules:
- Use only the facts shown. Do not add new claims.
- Keep Markdown exactly: a table row stays one row with the same number of cells; a list item keeps its marker.
- `line` in your output is the complete new line (for `keep`, omit it).

Output: write ONE file (path in your task) with one JSON object per item, in pack order:
`{"id": "<module>:<line>", "verdict": "example|fix|keep|remove", "line": "<complete new line>", "why": "<under 15 words>"}`

Final reply: one line, `items=N example=N fix=N keep=N remove=N`.
