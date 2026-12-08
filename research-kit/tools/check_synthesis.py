#!/usr/bin/env python3
"""Check a synthesis module (15 sources and changelog, 17 runbook) before it is published.

  python3 check_synthesis.py --kb google --file research/drafts/17-draft.md \
      [--urls-from research/drafts/changelog-pack.md] [--ban WORD ...] [--show 40]
  (the ban words can also come from the KB_BAN_WORDS environment variable, comma-separated)

Checks:
  links      every (NN-name.md) link points to a module that exists; glossary anchors exist;
             every other link is a web address or an anchor (no file paths)
  sections   every "[NN-name, 2.x]" or "[NN, 2.x]" reference names a sub-section that exists in that module
  urls       every http(s) URL appears in --urls-from (module 15: the pack) or, by default, in the KB's modules
  dates      module 15 timeline rows: the row's date appears on a pack line with the same URL
  tags       only [M] [P] [S] [A] [I]
  words      no research vocabulary (pack, agent, lane, fact id, orchestrator, research/ paths)
  tables     every table row has as many cells as its header
  quotes     no quotation longer than 14 words
  ban        none of the --ban words (client names; the caller passes them, none is built in)
Prints counts and the first --show problems; exit status 1 if any problem.
"""
import argparse
import glob
import os
import re
import sys

URL = re.compile(r"https?://[^\s)\]|>\"<]+")
REF = re.compile(r"\[(\d\d)(?:-[a-z0-9-]+)?,\s*((?:\d+\.\d+(?:\.\d+)?)(?:(?:,|\s+and|\s*–|\s*-|\s+to)\s*\d+\.\d+(?:\.\d+)?)*)\]\((\d\d-[a-z0-9-]+)\.md")
LINK = re.compile(r"\]\(((?:\d\d-[a-z0-9-]+|README)\.md)(#[^)]*)?\)")
ODDLINK = re.compile(r"\]\(((?!https?://|#|\d\d-[a-z0-9-]+\.md|README\.md)[^)]*)\)")
WORDS = re.compile(r"\b(evidence pack|the pack|subagent|agent's|orchestrator|lane|fact id|fid|research/|rulings?|kb-worker|consolidat\w+ judge)\b", re.I)
TAG = re.compile(r"\[([A-Z])\]")


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--kb", required=True)
    a.add_argument("--file", required=True)
    a.add_argument("--urls-from")
    a.add_argument("--ban", nargs="*", default=[w for w in os.environ.get("KB_BAN_WORDS", "").split(",") if w],
                   help="words that must not appear (client names); default from KB_BAN_WORDS, so no name is written here")
    a.add_argument("--show", type=int, default=40)
    o = a.parse_args()
    path = o.file if os.path.isabs(o.file) else os.path.join(o.kb, o.file)
    text = open(path, encoding="utf-8").read()
    lines = text.split("\n")
    mods = {os.path.basename(p)[:-3]: p for p in glob.glob(os.path.join(o.kb, "[0-2][0-9]-*.md"))}
    mods["README"] = os.path.join(o.kb, "README.md")
    planned = {"15-sources-changelog", "17-project-runbook"}
    subs = {}
    for m, p in mods.items():
        subs[m] = set(re.findall(r"^#{3,4} (\d+\.\d+(?:\.\d+)?)\b", open(p, encoding="utf-8").read(), re.M))
    gloss = set(re.findall(r'id="([^"]+)"', open(mods["14-glossary"], encoding="utf-8").read())) if "14-glossary" in mods else set()
    full_text = "\n".join(open(p, encoding="utf-8").read() for m, p in mods.items() if m[:2] not in ("15", "17"))
    full = set(u.rstrip(".,;") for u in URL.findall(full_text))
    fpath = os.path.join(o.kb, "research", "consolidate", "all-facts.jsonl")
    if os.path.exists(fpath):
        full |= set(u.rstrip(".,;") for u in URL.findall(open(fpath, encoding="utf-8").read()))
    if o.urls_from:
        allowed_text = open(o.urls_from if os.path.isabs(o.urls_from) else os.path.join(o.kb, o.urls_from), encoding="utf-8").read()
        allowed = set(u.rstrip(".,;") for u in URL.findall(allowed_text))
        # a URL cut short in the pack is not a full source address: require it in the facts or modules too,
        # unless the pack names it as an extra source read for the module (section D)
        extra = set(u.rstrip(".,;") for u in URL.findall(allowed_text.split("## D.", 1)[-1].split("\n## E.", 1)[0]))
        allowed = {u for u in allowed if u in full or u in extra}
    else:
        allowed_text = full_text
        allowed = full
    probs = {k: [] for k in ("links", "sections", "urls", "dates", "tags", "words", "tables", "quotes", "ban")}
    counts = {"links": 0, "sections": 0, "urls": 0, "dates": 0}

    for i, line in enumerate(lines, 1):
        for m in LINK.finditer(line):
            counts["links"] += 1
            name = m.group(1)[:-3]
            if name not in mods and name not in planned:
                probs["links"].append(f"{i}: no module {m.group(1)}")
            elif name == "14-glossary" and m.group(2) and m.group(2)[1:] not in gloss:
                probs["links"].append(f"{i}: no glossary anchor {m.group(2)}")
        for m in ODDLINK.finditer(line):
            probs["links"].append(f"{i}: not a web or module link: ({m.group(1)[:60]})")
        for m in REF.finditer(line):
            mod = m.group(3)
            for sec in re.findall(r"\d+\.\d+(?:\.\d+)?", m.group(2)):
                counts["sections"] += 1
                if mod in subs and sec not in subs[mod] and sec.rsplit(".", 1)[0] not in subs[mod]:
                    probs["sections"].append(f"{i}: {mod} has no sub-section {sec}")
        for u in URL.findall(line):
            u = u.rstrip(".,;")
            counts["urls"] += 1
            if u not in allowed:
                probs["urls"].append(f"{i}: URL not in sources: {u[:120]}")
        for t in TAG.findall(line):
            if t not in "MPSAI" and not re.search(r"\[" + t + r"\]\(", line):
                probs["tags"].append(f"{i}: tag [{t}]")
        if WORDS.search(line) and not line.startswith("```"):
            probs["words"].append(f"{i}: '{WORDS.search(line).group(0)}' in: {line[:100]}")
        for q in re.findall(r'"([^"]+)"|“([^”]+)”', line):
            q = q[0] or q[1]
            if len(q.split()) > 14:
                probs["quotes"].append(f"{i}: quote of {len(q.split())} words")
        for b in o.ban:
            if re.search(r"\b" + re.escape(b) + r"\b", line, re.I):
                probs["ban"].append(f"{i}: banned word {b}")

    # tables: compare cell counts with the header row (ignore pipes inside backticks)
    head = None
    for i, line in enumerate(lines, 1):
        s = re.sub(r"`[^`]*`", "``", line.strip())
        if s.startswith("|") and s.endswith("|"):
            n = s.count("|")
            if head is None:
                head = n
            elif n != head and not re.match(r"^\|[\s:|-]+\|$", s):
                probs["tables"].append(f"{i}: {n - 1} cells, header has {head - 1}")
        else:
            head = None

    # module 15: dates of timeline rows against the pack
    if o.urls_from and "## 2." in text:
        part = text.split("## 2.", 1)[1].split("\n## 3.", 1)[0].split("\n### ", 1)[0]
        for line in part.split("\n"):
            if not line.startswith("|") or "---" in line:
                continue
            cells = [c.strip() for c in line.strip("|").split("|")]
            us = URL.findall(line)
            m = re.match(r"(\d{4}-\d{2}(?:-\d{2})?)|([A-Z][a-z]+ \d{1,2},? \d{4})|([A-Z][a-z]+ \d{4})", cells[0]) if cells else None
            if not us or not m:
                continue
            counts["dates"] += 1
            d = cells[0]
            ok = False
            for u in us:
                for pl in allowed_text.split("\n"):
                    if u.rstrip(".,;") in pl and (d[:7] in pl or d in pl or _same_date(d, pl)):
                        ok = True
                        break
            if not ok:
                probs["dates"].append(f"date '{d}' not on any pack line with its URL: {line[:110]}")

    words = len(re.findall(r"\b\w+\b", text))
    print(f"{os.path.basename(path)}: {words} words, " + ", ".join(f"{k}={v}" for k, v in counts.items()))
    bad = 0
    for k, v in probs.items():
        print(f"  {k}: {len(v)} problem(s)")
        bad += len(v)
        for p in v[:o.show]:
            print("    " + p)
    sys.exit(1 if bad else 0)


MONTHS = "January February March April May June July August September October November December".split()


def _same_date(d, line):
    m = re.match(r"([A-Z][a-z]+) (\d{1,2})?,? ?(\d{4})", d)
    if not m or m.group(1) not in MONTHS:
        return False
    iso = f"{m.group(3)}-{MONTHS.index(m.group(1)) + 1:02d}"
    return iso in line or d in line


if __name__ == "__main__":
    main()
