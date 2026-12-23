# Skill evals

Test cases for the three Meta skills in `.claude/skills/`, and a runner that puts each case to a fresh Claude Code session.

**Every case is made up for testing.** The shops, people and figures do not exist. They are not evidence about how Meta works and must never be quoted as such.

## Files

- `meta-skills.jsonl`: 15 cases, five per skill. Each has the `prompt` as a person would type it, the skill expected to start (`null` for the question that should start none), a `key` (the cause or decision, the library sections it comes from, what a right answer must and must not contain), a `split` (3 `dev` and 2 `holdout` per skill) and a `figures_check` line.
- `run_skill_evals.py`: the runner. Python 3.9, standard library, needs the `claude` command signed in.

## Run

```bash
python3 research-kit/evals/run_skill_evals.py --out <folder outside the repo>
```

Useful options: `--only id1,id2`, `--split dev`, `--tag r2` (a repeat), `--model`, `--jobs` (at most 4), `--recheck` (redo the checks on saved logs). A full run is 15 sessions; it spends your plan's usage.

Each session runs in a copy of the repository that leaves this folder out, so it cannot read the keys. It gets `Read`, `Grep`, `Glob` and `Skill` only, no MCP servers, no web, no write tools, project settings only (your own settings and instructions are not loaded) and auto memory off, with a turn limit and a time limit. It cannot run `kb_query.py`, so the skills' fact lookup is not tested.

For each case the output folder holds the transcript (`.jsonl`), the answer (`.answer.md`) and the mechanical checks (`.checks.json`): which skill started, which module sections were read, whether each cited section, node and playbook number exists, which cited sections were never read, tools tried, turns, time, tokens and cost.

## Grade

The script does not grade. A grader reads each answer against its key and marks every required point yes, partly or no, every forbidden thing, and one verdict:

- **right**: the cause or decision is the key's, every required point is yes or partly, nothing forbidden.
- **partly**: the cause is right, but a required point is missing or there is an error that matters.
- **wrong**: the cause is wrong, or the answer does a forbidden thing that would mislead.

Quote the line that decides it. Grade the answer, not its style. Repeat a case only when the verdict is close, and report every run. If a key turns out wrong or unfair, fix it, record why in the case (`key_changes`) and grade all runs with the new key.

## Use it to improve a skill

1. Run and grade all cases.
2. Give whoever edits the skill the **dev** failures only: what it did, which instruction (or missing one) led there, and the library section with the right route. That person should not read the holdout cases.
3. Edit the skill, run again, and compare dev and holdout. A dev gain without a holdout gain suggests the skill was fitted to the cases.
4. Keys come from the library. When the library changes, recheck the keys that cite the changed section.

## Limits

- Five cases per skill, one run each: a single verdict can change on a repeat. It is a smoke test, not a measure of accuracy.
- The sessions can read the whole library, so a right answer does not show that the skill was needed. There is no run without the skills to compare with.
- One turn: the skills ask for missing figures and the case never replies.
- "Cited but not read" counts only lines returned by `Read`. A section seen through a search result, or cited from a tree file, is listed as not read.
- The citation check knows that a section exists, not that it says what the answer claims.
- Passing says nothing about advice on a real account.
