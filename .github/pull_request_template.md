## Card

Closes #<issue> · Board card: <ID and title, for example M-01 Limits and rules reference>

## What changed

<One or two sentences: which module and sections, and why.>

## Evidence checklist

- [ ] Every new or changed claim carries an evidence tag (`[M]`, `[E]`, `[P]`, `[S]`, `[A]`, `[I]`).
- [ ] Every new fact is in `research/facts.jsonl` (`fid`, `topic`, `lane`, `tier`, `claim`, `url`, `verified_at`) and cited on the section's `Sources:` line through the module's source map.
- [ ] Every number is in a cited fact, or the sentence is tagged `[I]` and shows its arithmetic.
- [ ] Platform pages beat practitioner and social sources on how the platform works; where they disagree, both are stated.
- [ ] Written in my own words; no more than 15 words quoted from any page.
- [ ] No client, brand or account names, account IDs, personal data or unredacted screenshots.
- [ ] I ran `python3 -I research-kit/tools/check_kb.py <platform>` and `python3 .github/scripts/pr_checks.py --base origin/main`.
- [ ] If an AI agent drafted this, a person (or a different agent) checked every new number against its source.
