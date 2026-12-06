# Brief: does a platform fact answer a "not known" line?

Input: a pack file. Each item has an id (`<module>:<line>`), a LINE from a knowledge-base module, and up to 6 CANDIDATE FACTS (C1, C2, ...) taken from the platform's own pages. Most LINEs say that something is not known, not stated or not documented. The candidates were found by shared words only, so most do NOT answer the line.

For each item decide `v`:
- `answered`: a candidate states the specific thing the LINE says is not known or not stated (same feature, same setting, same number, same condition), so the LINE is now wrong.
- `partly`: a candidate answers part of what the LINE says is unknown (for example one of two numbers, or the rule for one placement only).
- `no`: no candidate answers it: it only shares words, talks about a different feature, product, platform, region or setting, or restates what the LINE already says is known. Also `no` when the LINE does not claim anything is unknown.

Be strict. Shared words are not an answer. When unsure, choose `no`.

Output: write ONE file (path in your task), one JSON object per item, in pack order:
`{"id": "<module>:<line>", "v": "answered|partly|no", "c": ["C2"], "why": "<under 12 words>"}`
(`c`: the candidates that answer it; empty for `no`.)

Final reply: one line, `items=N answered=N partly=N no=N`.
