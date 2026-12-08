# Contributing

Thank you for helping. This library aims to be the deepest free explanation of how Meta, Google and TikTok advertising really work. It stays trustworthy only if every claim can be traced to its source, so the rules below are strict. The full rules for people and AI agents are in [`AGENTS.md`](AGENTS.md); this page explains how the work is organised.

## Who can contribute right now

The project starts **invite-only**. Anyone can read, download, star and fork it. Only invited collaborators can open issues, discussions and pull requests while the checks and the review routine settle in. To ask for an invitation, contact the maintainer.

| Role | Can do | How you get it |
|---|---|---|
| Reader | Read, download, use with credit (CC BY 4.0) | Anyone |
| Reporter | Open issues: corrections, outdated facts, field reports, questions | Invitation (Triage) |
| Contributor | Claim cards, open pull requests | Invitation (Write) |
| Reviewer | Approve pull requests for one platform | Good contributions over time (Maintain) |
| Maintainer | Decide the roadmap, merge, change the rules | The owner |

## How the work is organised, so nobody steps on anyone else's feet

1. **The board shows the target.** The project board "Ads Knowledge roadmap" (Projects tab) has one card per piece of work. Columns: **Idea → Agreed → Claimed → In review → Done**. The maintainer moves cards from Idea to Agreed; Agreed is the current target.
2. **Claim before you start.** Comment "claim" on an Agreed card. The maintainer assigns it to you and moves it to Claimed. Nobody else works on a claimed card. Unclaimed after 14 days without activity, it returns to Agreed.
3. **Work on your own branch.** Name it after the card, for example `meta-limits-reference`. Keep each pull request to one card or one section.
4. **Open a pull request.** Fill in the template. Automatic checks run at once (structure, links, citations, quote length, private names). A failed check blocks the merge; fix it and push again.
5. **Review.** A reviewer for that platform reads it, comments line by line, and approves. Then the maintainer merges it, and the card moves to Done.
6. **The coverage map shows where things stand.** [The coverage map](https://github.com/1qz2kt/ads-knowledge-public/blob/coverage/COVERAGE.md) lists every module with its size, how many facts it cites, its share of official sources, its "verified on" date and its open questions. A workflow rebuilds it after each merge on the `coverage` branch, so it never needs a pull request of its own. To see it for your own copy, run `python3 .github/scripts/coverage_map.py > COVERAGE.md`.

Ideas and broader questions go to **Discussions**. Questions about one card go in that card's comments. Remarks on the text itself go on the pull request, on the line they concern.

## Kinds of contribution

- **Correction.** Something is wrong or outdated. Use the "Correction" issue form, with the module, section and the platform page that shows the right answer.
- **Field report.** You saw something in an account that the library does not say. Use the "Field report" issue form, or add a file to [`field-reports/`](field-reports/). Field reports are tagged `[S]` (no data) or `[P]` (with data) and never go straight into a module.
- **New depth.** A section that explains a mechanism, a rule or a setting more deeply, from the platform's own pages, engineering posts or papers. Claim a card first.
- **Kit improvement.** A fix to a tool in `research-kit/`. The kit's main copy is kept elsewhere, so the maintainer ports your change there.

## What gets refused

- A claim without a source, or a number that no cited fact holds (unless it is our own arithmetic, tagged `[I]`, with the working shown).
- A practitioner or social claim presented as how the platform works.
- Copied text (more than 15 words from one page), copied images, or unredacted screenshots.
- Anything about a real client, company account, person or ad account ID.
- Promotion of a product or service.

## Running the checks yourself

You need Python 3.9 or later; nothing to install.

```bash
python3 -I research-kit/tools/check_kb.py meta      # or google, tiktok
python3 .github/scripts/pr_checks.py --base origin/main
python3 -I .github/scripts/build_llms_txt.py --check
python3 -I .github/scripts/build_trees.py --check
```

`llms.txt` (the index AI tools read) is built from the platform READMEs' "What each module is for" tables. If you add a module or change its line in that table, run `python3 -I .github/scripts/build_llms_txt.py` and commit the new `llms.txt`. The files in `meta/trees/` are built the same way from section 2 of `meta/17-project-runbook.md`: if you change that section, run `python3 -I .github/scripts/build_trees.py` and commit the result.

## Licence

By contributing you agree that your text, facts and tables are published under CC BY 4.0 and your code under MIT, like the rest of the repository ([LICENSE.md](LICENSE.md)).
