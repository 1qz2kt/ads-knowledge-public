# Roadmap

The target, as cards. This file seeds the project board "Ads Knowledge roadmap" (Projects tab), where the cards are claimed and tracked; after seeding, the board is the live copy. **Agreed** cards are the current target and can be claimed; **Idea** cards wait for the maintainer's decision. How to claim and work on a card: [CONTRIBUTING.md](CONTRIBUTING.md).

Direction (owner, 8 December 2026): depth on how the platforms really work (interface, rules and limits, the maths and machine learning behind delivery), from the platforms' own pages first. Meta first, then Google and TikTok. No invented case studies.

| ID | Card | Platform | Area | Status | What done looks like |
|---|---|---|---|---|---|
| M-01 | Limits and rules reference | meta | rules | Agreed | `meta/reference/limits.md`: every threshold, minimum, maximum, spec, window and policy limit, one row each, with date and cited fact |
| M-02 | Settings reference | meta | interface | Agreed | `meta/reference/settings.md`: every Ads Manager setting with where it is, options, default, what it changes, and the module 19 screenshot when one exists |
| M-03 | Auction value, pacing and budget allocation | meta | maths | Agreed | A section that derives how total value, bid, estimated action rate and quality combine, and how pacing spends a budget, from Meta's pages and engineering posts; every example computed by script |
| M-04 | Statistics of the learning phase | meta | maths | Agreed | Why about 50 results in 7 days, what "learning limited" means statistically, worked with script-checked numbers |
| M-05 | Maths of each bid strategy | meta | maths | Agreed | Highest volume, cost per result goal, ROAS goal, bid cap, value optimisation: the formula each one optimises and the trade-off, with sources |
| M-06 | The ranking stack from Meta's engineering work | meta | machine learning | Agreed | Andromeda, GEM, Lattice and sequence learning explained from Meta engineering posts and papers `[E]`, with what each changes for an advertiser |
| M-07 | Attribution and modelled conversions | meta | maths | Agreed | How credit is assigned, what is modelled and why reported and real conversions differ, from Meta's pages |
| M-08 | Lift-test statistics | meta | maths | Agreed | Power, minimum detectable effect, sample size and duration for Conversion Lift and GeoLift, with script-checked examples |
| M-09 | Media mix modelling with Robyn | meta | maths | Agreed | What Meta's open-source Robyn does, its model, its inputs and how to read it, from its documentation |
| M-10 | Fold the December update files into modules 00–13 | meta | upkeep | Agreed | One current text per topic; replaced statements moved to each module's changelog |
| M-11 | Public citations for modules 00–17 and 19 | meta | upkeep | Agreed | Their `Sources: T01-A official#F5` lines converted to `F` numbers with source maps, like modules 20–27 |
| M-12 | Task index | meta | query | Agreed | `meta/task-index.md`: about 60 common work questions, each linked to the modules, sections and decision trees that answer it |
| M-13 | Decision trees as data | meta | query | Agreed | The trees of `17-project-runbook.md` §2 as `meta/trees/*.yaml`, each node with its question, branches, tag and source |
| A-01 | llms.txt index | all | query | Agreed | `llms.txt` at the top: one line per module of every platform, for AI tools |
| K-01 | Gemini route in the research kit | all | kit | Agreed | Gemini extraction and drafting tested against a gate and documented, so contributors can use their own Gemini quota |
| V-01 | Meta visual guide: Commerce Manager and catalog ad sets | meta | interface | Idea | Step-by-step screenshots, redacted and checked, from an account the owner may use |
| V-02 | Meta visual guide: lead forms and message ads | meta | interface | Idea | As V-01 |
| V-03 | Meta visual guide: app campaigns, automated rules, Ads Library | meta | interface | Idea | As V-01 |
| V-04 | Google Ads visual guide | google | interface | Idea | As V-01, read-only, after a cost pilot |
| V-05 | TikTok Ads Manager visual guide | tiktok | interface | Idea | As V-01, read-only, after a cost pilot |
| L-01 | MCP search server | all | query | Idea | A small local server that AI tools connect to: search facts, cite, read a section, walk a tree |
| L-02 | Public Claude Code skills | meta | query | Idea | Work skills (diagnose a cost spike, plan a launch, audit tracking), recommend-only |
| G-01 | Google depth program | google | all | Idea | Cards like M-01 to M-13 for Google |
| T-01 | TikTok depth program | tiktok | all | Idea | Cards like M-01 to M-13 for TikTok |
| W-01 | Website on GitHub Pages | all | reading | Idea | A free site built from these files, with search |
