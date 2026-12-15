#!/usr/bin/env python3
"""Consistency checker for the knowledge base. Run: python3 -I check_kb.py [ROOT]

Reports, per module: broken relative links, missing 'Verified on' line,
missing 'Check yourself' section, evidence-tag counts, and every line that
carries a [K] or [S] tag together with a number (needs verification or hedging).
Pages in maths/ are read too (links, 'Verified on' line, tag counts, [K]/[S] numbers); the index
maths/README.md needs no 'Verified on' line.
"""
import os as _os, sys as _sys
# research-kit/tools holds select.py, which would shadow the standard library "select" module
# when this script runs without -I; drop this folder from the import path first.
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_sys.path[:] = [p for p in _sys.path if _os.path.abspath(p or _os.getcwd()) != _HERE]
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2]
TAGS = ["M", "E", "P", "S", "K", "T", "I"]
LINK = re.compile(r"\]\(([^)\s]+)\)")
problems = 0

files = sorted(ROOT.glob("*.md")) + sorted(ROOT.glob("maths/*.md"))
if not files:
    print("no markdown files in", ROOT)
    sys.exit(1)

print(f"{'file':34} " + " ".join(f"{t:>4}" for t in TAGS) + "  words")
risky = []
for path in files:
    text = path.read_text(encoding="utf-8")
    counts = [len(re.findall(rf"\[{t}\]", text)) for t in TAGS]
    shown = path.relative_to(ROOT).as_posix()
    print(f"{shown:34} " + " ".join(f"{c:>4}" for c in counts) + f"  {len(text.split())}")
    is_module = path.parent == ROOT and re.match(r"\d\d-", path.name) is not None
    is_maths_page = path.parent != ROOT and path.name != "README.md"
    if (is_module or is_maths_page) and "Verified on" not in text:
        print(f"  MISSING verified-on line: {path.name}")
        problems += 1
    if path.parent == ROOT and re.match(r"(0\d|1[0-3])-", path.name) and "Check yourself" not in text:
        print(f"  MISSING check-yourself section: {path.name}")
        problems += 1
    for target in LINK.findall(text):
        if re.match(r"(https?:|mailto:|#)", target):
            continue
        rel = target.split("#")[0]
        if rel and not (path.parent / rel).exists():
            print(f"  BROKEN link in {path.name}: {target}")
            problems += 1
    for n, line in enumerate(text.splitlines(), 1):
        if re.search(r"\[(K|S)\]", line) and re.search(r"\d", re.sub(r"\[[A-Z]\]|\]\([^)]*\)", "", line)):
            risky.append(f"{shown}:{n}: {line.strip()[:160]}")

print(f"\n[K]/[S] claims containing a number ({len(risky)}):")
print("\n".join(risky[:200]))
print(f"\nproblems: {problems}")
