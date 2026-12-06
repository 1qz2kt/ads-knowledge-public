# Addenda passed to kb-extractor through the wave workflow's `extra` argument

Each addendum is sent inline in the agent prompt, so the agent needs no extra Read call. Keep the wording here and in RESUME.md the same.

## practitioner (lane `practitioner`, tier P)

PRACTITIONER PAGES. These pages are written by advertisers, agencies or trade press, not by the platform. Rule 2a (be exhaustive) does NOT apply; be selective. Extract only:
(a) results of the author's own tests or account data: keep every number, the sample (accounts, spend, conversions), the period, vertical, region and campaign setup;
(b) concrete settings, steps or thresholds the author recommends, with their conditions;
(c) observed platform behaviour ("when we did X, Y happened");
(d) reported platform changes with a date.
In "x", always start with one label: "own test", "account data", "survey or benchmark", "opinion", or "quotes platform". Then add the sample, period, vertical and region if given. Use "d" for the article's publish date if the page shows one.
Skip generic advice with no specifics, promotion of the author's own tool or agency, and restatements of the platform's documentation that add no number, test or condition.

## platform case studies (lane `official`, tier M)

PLATFORM CASE STUDIES AND BLOG POSTS. These pages are published by the platform. Rule 2a does NOT apply. Extract: each reported result with its number; the setup used (campaign type, objective, bidding, budget, duration, region, vertical, creative approach); each stated best practice; and each product feature description with a limit, requirement or date. Start "x" with "platform case study" or "platform blog", then the advertiser's vertical and region if given (never the advertiser's staff names).

## youtube via NotebookLM (lane `youtube`, tier S)

YOUTUBE CLAIMS VIA NOTEBOOKLM. The page is an AI summary of practitioner YouTube videos: one line per claim, in the form SOURCE: <video title> | CLAIM: <claim> | EVIDENCE: <label>. Rule 2a does NOT apply. Make one fact per CLAIM that has a number, a setting, a threshold, a condition, an observed result or a dated change; skip vague claims. The quote q must be copied from the CLAIM text only (not the SOURCE or EVIDENCE part). In x, always start with the EVIDENCE label (own test, account data, opinion, or quotes platform), then "via NotebookLM; video: " and the SOURCE title. Merge identical claims from different videos into one fact and list all their titles in x.

Corpus: `social/notebooklm/<platform>-<topic>.md` → `social/notebooklm-corpus/<platform>-answers.jsonl` (a short script; it decodes any non-UTF-8 line as cp1252) → `answers_corpus.py --scheme notebooklm --out social/notebooklm-corpus/<platform>`. The fact URL is `notebooklm://<platform>-<topic>`; the video title is in the notes.
