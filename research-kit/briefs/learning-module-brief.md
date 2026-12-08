# Brief: write module 16, "Learning resources", for one platform

Input: an evidence pack (`learning-pack.md`) listing, per topic, the official pages, videos and practitioner pages this knowledge base actually used, plus official training hubs checked today. The reader is a beginner who wants to know what to read or watch next, in what order, and how far to trust each item.

Write ONE file, the module, at the output path in your task. Use only sources in the pack; never add a URL, title, channel, author or date that the pack does not show. Write descriptions in your own words; never quote more than 15 words.

## Shape (follow exactly)

```
# 16 — Learning resources
Verified on: <DATE> · Tags: see <Markdown link, text "README", target README.md#evidence-tags>

<One paragraph, 3–5 sentences: how to use this list. Start with the platform's own training and pages, because they set the rules every other source describes; then each topic's pages, videos and reading. Explain the tags used here: [M] the platform's own material (including its official YouTube channel), [P] practitioners and trade press, [S] creator videos, a hypothesis to test. Say that every item was used to build this knowledge base, and that items are dated where the source gives a date.>

## Start here: official training and reference

| Resource | What it is for | URL |
(only hubs whose status is 200, or 200 after a redirect; one row each; skip duplicates of the same site)

## Official pages worth bookmarking

| Page | What it is for | Topic | URL |
(20–30 rows: the most-used official pages across all topics, at most 3 per topic; "Topic" is a Markdown link to the module, for example text "04-bidding-budget" with target 04-bidding-budget.md)

## By topic

### <Topic name in plain words> (<Markdown link to the module, text "NN-module", target NN-module.md>)

**Official pages to read first**

| Page | What it is for | URL |
(3–6 rows from that topic's official list)

**Videos (ranked)**

| Rank | Title | Channel | Tier | Good for | URL |
(at most 10; leave out videos marked `live: False`; rank by facts, highest first; Tier [M] for the platform's own channel, else [S]; Channel "n/k" when the pack shows none)

**Practitioner reading**

| Source | Author/site | Date | Tier | Good for | URL |
(every practitioner URL for the topic; Author/site from the page title or the domain; Date from "published" or "n/d"; Tier [P])

## What this list does not cover
<3–5 bullets: no social posts (X and Threads were left out by the maintainer's choice; LinkedIn could not be read); videos that were no longer reachable on <DATE> are left out; topics with few practitioner pages; that items can date quickly and the official pages win on any conflict.>
```

Rules:
- Every topic in the pack gets a section, in the pack's order. If a topic has no videos or no practitioner pages, keep the heading and write one line: "None used for this topic."
- "What it is for" and "Good for": at most 12 words, from the title, the "why" note and the topic. Do not state facts about the platform.
- Titles: as the pack gives them, shortened only if over 90 characters (end with "…"). Replace "&amp;" with "&".
- Table cells must not contain the pipe character; replace it with a dash.
- Plain English, British or American spelling as the pack's module titles use; no jargon without a few words of explanation.

Final reply: one line, `topics=N hubs=N pages=N videos=N practitioner=N`.
