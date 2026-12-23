# Skill evals

Test cases for the three Meta skills in `.claude/skills/`, and a runner that puts each case to a fresh Claude Code session.

**Every case is made up for testing.** The shops, people and figures do not exist. They are not evidence about how Meta works and must never be quoted as such.

## Files

- `meta-skills.jsonl`: 24 cases, eight per skill. Each has the `prompt` as a person would type it, the skill expected to start (`null` for the question that should start none), a `key` (the cause or decision, the library sections it comes from, what a right answer must and must not contain), a `split` (3 `dev` and 5 `holdout` per skill) and a `figures_check` line. Cases marked `"level": "hard"` also have `no_library_miss`, the point of the key an answer without the library is expected to miss (a prediction, not a result).
- `run_skill_evals.py`: the runner. Python 3.9, standard library, needs the `claude` command signed in.

## Run

```bash
python3 research-kit/evals/run_skill_evals.py --out <folder outside the repo>
```

Useful options: `--only id1,id2`, `--split dev`, `--tag r2` (a repeat), `--model`, `--jobs` (at most 4), `--recheck` (redo the checks on saved logs). A full run is 24 sessions; it spends your plan's usage.

Each session runs in a copy of the repository that leaves this folder out, so it cannot read the keys. It gets `Read`, `Grep`, `Glob` and `Skill` only, no MCP servers, no web, no write tools, project settings only (your own settings and instructions are not loaded) and auto memory off, with a turn limit and a time limit. It cannot run `kb_query.py`, so the skills' fact lookup is not tested.

For each case the output folder holds the transcript (`.jsonl`), the answer (`.answer.md`) and the mechanical checks (`.checks.json`): which skill started, which module sections were read, whether each cited section, node and playbook number exists, which cited sections were never read, tools tried, turns, time, tokens and cost.

## Compare versions

Run the same cases once per version, each into its own folder, from this worktree. The library and the cases are always this worktree's; only the skills change.

```bash
python3 research-kit/evals/run_skill_evals.py --out ../runs/old
python3 research-kit/evals/run_skill_evals.py --out ../runs/new --skills-from <path to the other worktree>
python3 research-kit/evals/run_skill_evals.py --out ../runs/none --no-skills
python3 research-kit/evals/run_skill_evals.py --blind old=../runs/old new=../runs/new none=../runs/none \
    --blind-out ../runs/blind.md --blind-key ../runs/blind-key.json
```

`--dry-run` builds the copy and lists the sessions without starting any. A library change in the other worktree is not picked up; if a skill depends on one, merge it here first.

Grade `blind.md` without opening the key. Skill names are blanked in the answers, but an answer can still show how it was made (which sections it cites, whether it cites at all), so the grading is only partly blind. Give the grader the blind file alone, not the run folders.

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

- A few cases per skill, one run each: a single verdict can change on a repeat. It is a smoke test, not a measure of accuracy.
- The sessions can read the whole library, so a right answer does not show that the skill was needed: compare with `--no-skills`.
- One turn: the skills ask for missing figures and the case never replies.
- "Cited but not read" counts only lines returned by `Read`. A section seen through a search result, or cited from a tree file, is listed as not read.
- The citation check knows that a section exists, not that it says what the answer claims.
- Passing says nothing about advice on a real account.

## Results so far (23 December 2026)

Nine hard cases, each run once per version with the model Sonnet, graded blind against the keys by an agent that did not know which version wrote an answer.

| Version | Points | Right / partly / wrong |
|---|---|---|
| Library in the folder, no skills | 60 of 90 | 3 / 5 / 1 |
| First version of the skills | 87 of 90 | 9 / 0 / 0 |
| Skills after the first round of fixes | 86 of 90 | 9 / 0 / 0 |

- The skills clearly help: without them Claude opened no library page in any of the nine cases.
- The fixes did not change the score on the hard cases, which was already near the top. They did fix known faults: the tracking skill now starts for a CRM upload that does not match (3 of 3 runs, 0 of 3 before), and the incident playbooks are opened.
- A skill does not always start by itself: each version missed two of the nine. Typing its name, such as `/meta-cost-spike`, avoids that.
- Limits: one run per case, made-up cases, and citations can hint to the grader that a skill was used. After the grading, the keys of `h-cs-marginal` and `h-tr-offline-backlog` were made less strict; no verdict changes.
