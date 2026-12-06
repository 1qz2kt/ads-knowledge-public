#!/usr/bin/env python3
"""Join a module's drafted parts and frame into one file, and build its audit kb (no model tokens).

  python3 assemble_module.py --parts DIR/<module> --packs PACKDIR/<module> --facts all-facts.jsonl
      --out MODULES_DIR [--kb-out DIR]

Inputs: frame.md (blocks "<!-- top -->" and "<!-- bottom -->") and part1.md ... partN.md
(mechanics, then optional "<!-- evidence -->", "<!-- hypotheses -->", "<!-- unknown -->" blocks).
Output: MODULES_DIR/<module>.md with sections 1-7 in order:
  top (header, 1, key terms, "## 2. Mechanics") + all mechanics + "## 3. Practitioner evidence"
  + all evidence + "## 4. Field hypotheses (untested)" + all hypotheses + "## 5. What is not known"
  + all unknowns + bottom (6, 7).
Also writes <kb-out>/<module>.kb.sqlite: a facts table (topic '', lane '', fid F<n>, claim =
claim + quote) from the pack's map.json, so audit_numbers.py can check the F numbers in
the module's "Sources:" lines.
"""
import argparse
import glob
import json
import os
import re
import sqlite3


def blocks(text, names):
    out = {n: "" for n in names}
    cur = names[0]
    for line in text.splitlines(keepends=True):
        m = re.match(r"^\s*<!--\s*(top|bottom|evidence|hypotheses|unknown|part[^>]*)\s*-->\s*$", line)
        if m:
            key = m.group(1)
            if key.startswith("part"):
                continue
            cur = key if key in out else cur
            continue
        out[cur] += line
    return out


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--parts", required=True)
    a.add_argument("--packs", required=True)
    a.add_argument("--facts", required=True)
    a.add_argument("--out", required=True)
    a.add_argument("--kb-out")
    a.add_argument("--update", action="store_true",
                   help="update supplement (update-frame-brief layout): no '## 2. Mechanics' heading; "
                        "unnumbered evidence, hypotheses and unknown headings")
    o = a.parse_args()
    module = os.path.basename(o.parts.rstrip("/"))
    frame = blocks(open(os.path.join(o.parts, "frame.md"), encoding="utf-8").read(), ["top", "bottom"])
    mech, ev, hyp, unk = [], [], [], []
    files = sorted(glob.glob(os.path.join(o.parts, "part*.md")), key=lambda p: int(re.findall(r"\d+", os.path.basename(p))[0]))
    for p in files:
        b = blocks(open(p, encoding="utf-8").read(), ["mech", "evidence", "hypotheses", "unknown"])
        mech.append(b["mech"].strip())
        for lst, k in ((ev, "evidence"), (hyp, "hypotheses"), (unk, "unknown")):
            if b[k].strip():
                lst.append(b[k].strip())
    top = frame["top"].rstrip()
    if o.update:
        h_ev, h_hyp, h_unk = "## Practitioner evidence on these changes", "## Field hypotheses (untested)", "## What is still not known"
    else:
        h_ev, h_hyp, h_unk = "## 3. Practitioner evidence", "## 4. Field hypotheses (untested)", "## 5. What is not known"
        if not re.search(r"^## 2\. Mechanics", top, re.M):
            top += "\n\n## 2. Mechanics"
    doc = [top, ""]
    doc += [m + "\n" for m in mech if m]
    doc += [h_ev + "\n", "\n\n".join(ev) if ev else "No practitioner evidence was found.", ""]
    doc += [h_hyp + "\n", "\n\n".join(hyp) if hyp else "None recorded.", ""]
    doc += [h_unk + "\n", "\n".join(unk) if unk else "Nothing recorded.", ""]
    doc += [frame["bottom"].strip(), ""]
    os.makedirs(o.out, exist_ok=True)
    path = os.path.join(o.out, module + ".md")
    text = re.sub(r"\n{3,}", "\n\n", "\n".join(doc))
    open(path, "w", encoding="utf-8").write(text)
    words = len(re.findall(r"\w+", text))
    msg = f"assemble_module: {path} ({words} words, {len(files)} parts)"
    if o.kb_out:
        facts = {}
        for line in open(o.facts, encoding="utf-8"):
            if line.strip():
                f = json.loads(line)
                facts[f["fid"]] = f
        fmap = json.load(open(os.path.join(o.packs, "map.json")))
        os.makedirs(o.kb_out, exist_ok=True)
        kp = os.path.join(o.kb_out, module + ".kb.sqlite")
        if os.path.exists(kp):
            os.remove(kp)
        db = sqlite3.connect(kp)
        db.execute("create table facts(topic, lane, fid, claim, tier, src, conf, note, file)")
        rows = []
        for fn, m in fmap.items():
            f = facts.get(m["fid"], {})
            rows.append(("X00", "f", fn, " ".join(str(x) for x in (f.get("claim", ""), f.get("quote") or "", f.get("notes") or "", f.get("d") or f.get("date") or "") if x).strip(), m.get("tier"), m.get("url"), "", f.get("notes") or "", module))
        db.executemany("insert into facts values (?,?,?,?,?,?,?,?,?)", rows)
        db.commit()
        msg += f"; audit kb {kp} ({len(rows)} facts)"
    print(msg)


if __name__ == "__main__":
    main()
