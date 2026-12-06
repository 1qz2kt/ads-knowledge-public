#!/usr/bin/env python3
"""Review numbers that no fact holds (audit_numbers NOT-FOUND rows): build packs, then apply verdicts (no model tokens).

  python3 flag_review.py prep  --drafts drafts --out drafts/flag-review [--per-pack 60]
  python3 flag_review.py apply --drafts drafts --verdicts drafts/flag-review/out [--dry-run]

prep: for every drafts/audit-<m>.md, each NOT-FOUND row becomes an item: the full module
line, the numbers not found, and the module's facts that share the most words with the
line (from drafts/audit-kb/<m>.kb.sqlite; up to 8, with F-number, tier and text). Items
are packed into flag-review/pNNN.md; ids are <module>:<line>.
apply: reads verdict JSONL lines {"id", "verdict", "line"} where verdict is
  example  (our own illustration: the agent added [I] to the line),
  fix      (the line is corrected to what the cited facts say, with the F-number in Sources if needed),
  keep     (a section reference, unit conversion or arithmetic the audit misread: no change),
  remove   (the claim cannot be supported: the sentence is removed from the line).
For example/fix/remove the module line is replaced by "line" only if the module's line still
equals the text the pack showed; otherwise the item is reported and skipped.
"""
import argparse
import glob
import json
import os
import re
import sqlite3

ROW = re.compile(r"^\| NOT-FOUND \| (\d+) \| ([^|]*) \| (.*) \| ([^|]*) \|\s*$")
WORD = re.compile(r"[A-Za-z][A-Za-z0-9]{2,}")
STOP = set("the and for are with that this from not you your can will has have its was were their per any into than".split())


def words(t):
    return {w.lower() for w in WORD.findall(t)} - STOP


def prep(o):
    os.makedirs(o.out, exist_ok=True)
    items = []
    for ap in sorted(glob.glob(os.path.join(o.drafts, "audit-*.md"))):
        m = os.path.basename(ap)[6:-3]
        mpath = os.path.join(o.drafts, "modules", m + ".md")
        kb = os.path.join(o.drafts, "audit-kb", m + ".kb.sqlite")
        if not (os.path.exists(mpath) and os.path.exists(kb)):
            continue
        lines = open(mpath, encoding="utf-8").read().split("\n")
        facts = sqlite3.connect(kb).execute("select fid, tier, claim from facts").fetchall()
        fw = [(f, words(c)) for f in facts for c in [f[2]]]
        seen = set()
        for row in open(ap, encoding="utf-8"):
            r = ROW.match(row)
            if not r:
                continue
            n = int(r.group(1))
            missing = re.findall(r"([\d.,]+) -> NOT-FOUND", r.group(4))
            # the audit gives a paragraph's first line; find the line in it that holds the number
            k = n
            while k <= len(lines) and lines[k - 1].strip():
                plain = re.sub(r"(?<=\d)[,\u202f](?=\d{3})", "", lines[k - 1])
                if any(re.search(r"(?<![\d.])" + re.escape(x.rstrip(".").replace(",", "")) + r"(?![\d])", plain) for x in missing):
                    n = k
                    break
                k += 1
            if n in seen or n > len(lines):
                continue
            seen.add(n)
            text = lines[n - 1]
            lw = words(text)
            near = sorted(fw, key=lambda x: -len(lw & x[1]))[:8]
            items.append({"id": f"{m}:{n}", "section": r.group(2).strip(), "line": text,
                          "missing": missing,
                          "facts": [f"{f[0]} [{f[1]}] {f[2][:400]}" for f, _w in near if lw & _w]})
    packs = [items[i:i + o.per_pack] for i in range(0, len(items), o.per_pack)]
    for k, p in enumerate(packs, 1):
        with open(os.path.join(o.out, f"p{k:03d}.md"), "w", encoding="utf-8") as w:
            for it in p:
                w.write(f"### {it['id']} (section: {it['section']}; numbers not found in any fact: {', '.join(it['missing'])})\n")
                w.write("LINE: " + it["line"] + "\n")
                w.write("FACTS (closest in this module):\n" + "\n".join("  " + f for f in it["facts"]) + "\n\n")
    json.dump({it["id"]: it["line"] for it in items}, open(os.path.join(o.out, "lines.json"), "w"), ensure_ascii=False)
    print(f"flag_review prep: {len(items)} lines in {len(packs)} packs -> {o.out}")


def apply(o):
    shown = json.load(open(os.path.join(o.verdicts, "..", "lines.json")))
    by_mod, counts = {}, {}
    for path in sorted(glob.glob(os.path.join(o.verdicts, "*.jsonl"))):
        for l in open(path, encoding="utf-8"):
            if not l.strip():
                continue
            v = json.loads(l)
            counts[v.get("verdict")] = counts.get(v.get("verdict"), 0) + 1
            if v.get("verdict") in ("example", "fix", "remove") and v.get("id") in shown:
                m, n = v["id"].rsplit(":", 1)
                by_mod.setdefault(m, []).append((int(n), v))
    skipped = 0
    for m, edits in by_mod.items():
        mpath = os.path.join(o.drafts, "modules", m + ".md")
        lines = open(mpath, encoding="utf-8").read().split("\n")
        for n, v in edits:
            if lines[n - 1] != shown[v["id"]]:
                print(f"  skipped {v['id']}: the module line changed since prep")
                skipped += 1
                continue
            lines[n - 1] = v.get("line", lines[n - 1])
        if not o.dry_run:
            open(mpath, "w", encoding="utf-8").write("\n".join(lines))
    print(f"flag_review apply: verdicts {counts}; edited {sum(len(e) for e in by_mod.values()) - skipped} lines in {len(by_mod)} modules; skipped {skipped}")


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("cmd", choices=["prep", "apply"])
    a.add_argument("--drafts", required=True)
    a.add_argument("--out")
    a.add_argument("--verdicts")
    a.add_argument("--per-pack", type=int, default=60)
    a.add_argument("--dry-run", action="store_true")
    o = a.parse_args()
    prep(o) if o.cmd == "prep" else apply(o)


if __name__ == "__main__":
    main()
