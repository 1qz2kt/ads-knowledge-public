# Brief: correct "not known" lines that a platform page answers

Input: a pack file. Each item has an id (`<module>:<line>`), a LINE from a knowledge-base module that says something is not known or not stated, and FACTS from the platform's own pages that a first reviewer judged to answer it (fully or in part). The reader is a beginner.

For each item, first check the reviewer's call yourself. Then decide `verdict`:
- `answered`: the facts state exactly what the LINE says is unknown.
- `partly`: they answer part of it.
- `not_answered`: on a close reading they do not (different feature, product, region or condition).

For `answered` and `partly` write two texts:
1. `line`: the complete new LINE. Change only the sentence or clause that says the thing is unknown; say instead what the page states, in plain words, keeping every number, unit and condition, tagged `[M]` and followed by the page link in Markdown, for example `[M] ([source](https://...))`. For `partly`, keep a short clause saying what is still not known. Keep the rest of the LINE word for word and keep its Markdown shape: a list item keeps its marker, a table row keeps the same number of cells and pipes, links and tags stay. Do not add other claims.
2. `answer`: one self-contained bullet for a reader who has only the module: `**Section <n.n if the line shows it, else "open questions">:** The module said <short paraphrase of the unknown>. A platform page states <answer> [M] ([source](url)).` For `partly`, end with what is still not known.

Rules:
- Use only the facts shown. Write the claims in your own words; never quote more than 15 words.
- A fact dated before the module's own claim may be outdated: if a fact carries "dated", give the date in the text.
- For `not_answered`, omit `line` and `answer`.

Output: write ONE file (path in your task), one JSON object per item, in pack order:
`{"id": "<module>:<line>", "verdict": "answered|partly|not_answered", "line": "<complete new line>", "answer": "<bullet text without the leading dash>", "why": "<under 12 words>"}`

Final reply: one line, `items=N answered=N partly=N not_answered=N`.
