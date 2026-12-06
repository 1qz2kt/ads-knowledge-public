#!/usr/bin/env python3
"""Build 14-glossary.md from the "Key terms" lists of the drafted modules (no model tokens).

  python3 build_glossary.py --modules drafts/modules --platform TikTok --date 2026-12-05 [--out drafts/modules/14-glossary.md]

Each module's key terms look like:
  - [**auction**](14-glossary.md#auction): short gloss. Longer definition. [M]
Terms are grouped by their anchor. The entry keeps the definition from the lowest-numbered
module that defines the term (the foundations module first), lists other modules' wording
when it differs, and links every module that uses the term. Anchors match the module links.
"""
import argparse
import glob
import os
import re
from collections import defaultdict

TERM = re.compile(r"^\s*[-*]\s+\[\*\*(.+?)\*\*\]\(14-glossary\.md#([a-z0-9-]+)\)\s*:?\s*(.*)$")


def module_title(path):
    for line in open(path, encoding="utf-8"):
        if line.startswith("# "):
            return line[2:].strip()
    return os.path.basename(path)


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--modules", required=True)
    a.add_argument("--platform", required=True)
    a.add_argument("--date", required=True)
    a.add_argument("--out")
    o = a.parse_args()
    out = o.out or os.path.join(o.modules, "14-glossary.md")
    entries = defaultdict(list)  # anchor -> [(module file, term, definition)]
    titles = {}
    for path in sorted(glob.glob(os.path.join(o.modules, "*.md"))):
        name = os.path.basename(path)
        if name.startswith("14-glossary"):
            continue
        titles[name] = module_title(path)
        for line in open(path, encoding="utf-8"):
            m = TERM.match(line)
            if m:
                entries[m.group(2)].append((name, m.group(1), m.group(3).strip()))
    lines = [f"# 14 — Glossary ({o.platform})", "",
             f"Every term defined in the {o.platform} modules, A to Z, compiled from each module's \"Key terms\" list "
             f"on {o.date}. The definition shown first comes from the earliest module that defines the term; "
             "other modules' wording follows when it adds something. Tags: [M] platform pages, [P] practitioners, "
             "[S] creator videos, [A] AI advisor, [I] our explanation.", ""]
    letter = ""
    for anchor in sorted(entries, key=lambda k: entries[k][0][1].lower()):
        rows = entries[anchor]
        term = rows[0][1]
        first = term[0].upper() if term[0].isalpha() else "#"
        if first != letter:
            letter = first
            lines += [f"## {letter}", ""]
        lines.append(f'<a id="{anchor}"></a>')
        lines.append(f"### {term}")
        d0 = rows[0][2]
        lines.append(d0[:1].upper() + d0[1:] + f" *(from [{rows[0][0][:2]}]({rows[0][0]}))*")
        seen = {rows[0][2].lower()}
        for mod, _t, d in rows[1:]:
            if d.lower() not in seen and d:
                seen.add(d.lower())
                lines.append(f"- In [{mod[:2]}]({mod}): {d}")
        used = sorted({r[0] for r in rows})
        lines.append("Used in: " + ", ".join(f"[{titles.get(u, u)}]({u})" for u in used))
        lines.append("")
    open(out, "w", encoding="utf-8").write("\n".join(lines))
    print(f"build_glossary: {len(entries)} terms from {len(titles)} modules -> {out}")


if __name__ == "__main__":
    main()
