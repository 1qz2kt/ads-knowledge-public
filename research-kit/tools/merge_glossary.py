#!/usr/bin/env python3
"""Add new terms from drafted modules to an existing hand-written 14-glossary.md (no model tokens).

  python3 merge_glossary.py --glossary "Meta expert/14-glossary.md" --modules drafts/modules/*.md
      --date 2026-12-05 [--out 14-glossary.md] [--dry-run]

Reads key-term lines from the modules (same format as build_glossary.py):
  - [**term**](14-glossary.md#anchor): plain words. Precise meaning. [M]
Terms whose anchor already exists in the glossary (<a id="anchor">) are skipped. Each new anchor
becomes an entry in the existing layout, inserted in A-Z order inside its letter section:
  <a id="anchor"></a>
  ### Term
  **In plain words:** first sentence of the definition.
  **Precisely:** the rest (when there is more than one sentence), tags kept.
  **Home:** first module that defines it (new modules before update supplements) · **Also in:** others
The "Verified on" line gets an "Updated on" note. Existing entries are never changed.
"""
import argparse
import os
import re
from collections import OrderedDict

TERM = re.compile(r"^\s*[-*]\s+\[\*\*(.+?)\*\*\]\(14-glossary\.md#([a-z0-9-]+)\)\s*:?\s*(.*)$")
ANCHOR = re.compile(r'<a id="([^"]+)"></a>')
TAGS = re.compile(r"(\s*(?:`?\[[A-Z](?:,\s*[A-Z])*\]`?\s*)+)$")


def split_def(d):
    d = d.strip()
    tag = ""
    m = TAGS.search(d)
    if m:
        tag, d = m.group(1).strip(), d[: m.start()].strip()
    parts = re.split(r"(?<=[a-z0-9)\]])\.\s+(?=[A-Z(])", d, maxsplit=1)
    plain = parts[0].rstrip(".") + "."
    plain = plain[:1].upper() + plain[1:]
    precise = (parts[1].strip() if len(parts) > 1 else "")
    if precise and not precise.endswith((".", ")", "]")):
        precise += "."
    return plain, precise, tag


def sort_key(term):
    """letters and digits only, as the hand-written glossaries order entries ('appeal' before 'app event')"""
    return re.sub(r"[^a-z0-9]", "", term.lower())


def letter_of(term):
    c = term.strip()[:1].upper()
    return c if c.isalpha() else "0-9"


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--glossary", required=True)
    a.add_argument("--modules", nargs="+", required=True)
    a.add_argument("--date", required=True)
    a.add_argument("--out")
    a.add_argument("--dry-run", action="store_true")
    o = a.parse_args()
    text = open(o.glossary, encoding="utf-8").read()
    have = set(ANCHOR.findall(text))
    # new modules first, then update supplements, each in file order
    mods = sorted(o.modules, key=lambda p: ("-update" in os.path.basename(p), os.path.basename(p)))
    new = OrderedDict()
    for p in mods:
        name = os.path.basename(p)
        if name.startswith("14-glossary"):
            continue
        for line in open(p, encoding="utf-8"):
            m = TERM.match(line)
            if not m or m.group(2) in have:
                continue
            term, anchor, d = m.group(1).strip(), m.group(2), m.group(3)
            if term[:1].islower() and not re.match(r"^[a-z]+[A-Z_]|^[a-z_]+_", term):  # keep camelCase and field_names
                term = term[:1].upper() + term[1:]
            e = new.setdefault(anchor, {"term": term, "def": d, "home": name, "also": []})
            if name != e["home"] and name not in e["also"]:
                e["also"].append(name)
    lines = text.split("\n")
    # letter sections: index of "## X" headings
    heads = [(i, l[3:].strip()) for i, l in enumerate(lines) if re.match(r"^## (?:[A-Z]|0-9)\s*$", l)]
    by_letter = OrderedDict()
    for anchor, e in sorted(new.items(), key=lambda kv: kv[1]["term"].lower()):
        by_letter.setdefault(letter_of(e["term"]), []).append((anchor, e))
    inserted = 0
    for li in range(len(heads) - 1, -1, -1):  # bottom up so indexes stay valid
        start, letter = heads[li]
        if letter not in by_letter:
            continue
        end = heads[li + 1][0] if li + 1 < len(heads) else next(
            (i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
        # existing entries in this section: (line index of <a id>, title)
        ents = []
        for i in range(start + 1, end):
            m = ANCHOR.match(lines[i])
            if m and i + 1 < end and lines[i + 1].startswith("### "):
                ents.append((i, sort_key(lines[i + 1][4:])))
        for anchor, e in sorted(by_letter[letter], key=lambda x: sort_key(x[1]["term"]), reverse=True):
            plain, precise, tag = split_def(e["def"])
            block = [f'<a id="{anchor}"></a>', f"### {e['term']}", f"**In plain words:** {plain}"]
            if precise or tag:
                block.append(f"**Precisely:** {precise} {tag}".replace("  ", " ").strip())
            home = f"**Home:** [{e['home'][:-3]}]({e['home']})"
            if e["also"]:
                home += " · **Also in:** " + ", ".join(f"[{x[:-3]}]({x})" for x in e["also"])
            block += [home, ""]
            pos = next((i for i, t in ents if t > sort_key(e["term"])), None)
            if pos is None:
                pos = end
                while pos - 1 > start and not lines[pos - 1].strip():
                    pos -= 1
                block = [""] + block[:-1]
            lines[pos:pos] = block
            inserted += 1
    out_text = "\n".join(lines)
    out_text = re.sub(r"^(Verified on: [^\n]*)$", lambda m: m.group(1) if "Updated on" in m.group(1) else
                      m.group(1) + f" · Updated on: {o.date} (terms from the new modules and the December 2026 supplements added)",
                      out_text, count=1, flags=re.M)
    out_text = re.sub(r"\n{3,}", "\n\n", out_text)
    print(f"merge_glossary: {len(have)} anchors in the glossary; {len(new)} new terms from {len(mods)} modules; inserted {inserted}")
    if not o.dry_run:
        open(o.out or o.glossary, "w", encoding="utf-8").write(out_text)


if __name__ == "__main__":
    main()
