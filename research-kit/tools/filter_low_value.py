#!/usr/bin/env python3
"""Move low-value facts out of a facts JSONL file (deterministic; no model tokens).

Rule, validated in the 4 December 2026 pilot: on a sample of 60 facts it removed
19, all rated low (L), and lost no high- or medium-value fact.
  A fact is LOW when
    (a) kind is definition, example or change AND it has no numbers, no list of
        allowed values and no condition word; or
    (b) its claim only describes request syntax: endpoint paths, HTTP verbs,
        data types, format strings or SDK fields, with no requirement word.
Low facts are written to --low-out, never deleted, so they can be restored.

Usage: python3 filter_low_value.py facts.jsonl --keep-out keep.jsonl --low-out low.jsonl
"""
import argparse, json, re

COND = re.compile(r"\b(only|must|if|unless|except|required|requires|not supported|cannot|can't|at least|"
                  r"up to|maximum|minimum|limit|default|deprecated|before|after|no longer)\b", re.I)
LIST = re.compile(r"(\w+\s*,\s*){2,}\w+|\bone of\b|\ballowed values\b|\boptions?\b", re.I)
SYNTAX = re.compile(r"(\b(GET|POST|DELETE|PUT)\s+/|/act_|\{[a-z_-]+\}|\bendpoint\b|\bfield type\b|\bdata type\b|"
                    r"\b(int32|int64|string|boolean|enum|datetime|array|object)\b|\bSDK\b|\bJSON\b|\bcURL\b|\bparameter name\b)", re.I)


def is_low(f):
    kind = (f.get("kind") or "").lower()
    claim = f.get("claim") or ""
    nums = f.get("numbers") or []
    has_cond = bool(COND.search(claim))
    if kind in ("definition", "example", "change") and not nums and not has_cond and not LIST.search(claim):
        return True
    if SYNTAX.search(claim) and not has_cond and not nums:
        return True
    return False


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("facts")
    a.add_argument("--keep-out", required=True)
    a.add_argument("--low-out", required=True)
    o = a.parse_args()
    n = low = 0
    with open(o.keep_out, "w", encoding="utf-8") as k, open(o.low_out, "w", encoding="utf-8") as l:
        for line in open(o.facts, encoding="utf-8"):
            if not line.strip():
                continue
            f = json.loads(line)
            n += 1
            if is_low(f):
                low += 1
                l.write(line if line.endswith("\n") else line + "\n")
            else:
                k.write(line if line.endswith("\n") else line + "\n")
    print(f"filter_low_value: {n} facts, kept {n - low}, low {low} ({(100 * low / n) if n else 0:.1f}%)")


if __name__ == "__main__":
    main()
