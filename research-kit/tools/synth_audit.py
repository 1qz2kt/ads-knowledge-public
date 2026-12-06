#!/usr/bin/env python3
"""Audit a synthesis module (e.g. 17, the runbook) against the module sub-sections it cites.

A synthesis module adds no facts: each platform claim ([M]) carries a link such as
"(why: [04-bidding-budget, 2.3](04-bidding-budget.md))". This tool:
  1. checks every number in each [M]-only unit (a table row, or a sentence) against the cited
     sub-sections' text; a number that is not there is looked for in the whole cited module, then
     in every module (FOUND-ELSEWHERE: a citation gap) or nowhere (NOT-FOUND: a possible error);
  2. writes review packs for a reviewer agent: every flagged unit plus a deterministic sample of the
     other [M] units, each with the lines of the cited sub-sections that share most words with it.

  python3 synth_audit.py --kb "<P>/Google expert" --file research/drafts/17-draft.md \
      --out-dir research/drafts/audit17 [--sample 48] [--per-pack 12]
"""
import argparse
import hashlib
import json
import os
import re
import glob

REF = re.compile(r"\[(\d\d)(?:-[a-z0-9-]+)?,\s*([^\]]+)\]\((\d\d-[a-z0-9-]+)\.md[^)]*\)")
NUM = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?%?")
WORD = re.compile(r"[a-z][a-z0-9-]{3,}")


def units(text):
    out = []
    for i, line in enumerate(text.split("\n"), 1):
        s = line.strip()
        s = re.sub(r"^(?:[-*] |\d+\. )", "", s)
        if not s or s.startswith(("#", "```", "|---", "| ---")):
            continue
        if s.startswith("|"):
            out.append((i, s))
            continue
        parts = re.split(r"(?<=[.!?])\s+(?=[A-Z(])", s)
        refs_line = REF.findall(s)
        for p in parts:
            out.append((i, p if REF.search(p) or not refs_line else p + " " + " ".join(f"[{a}, {b}]({c}.md)" for a, b, c in refs_line[:1])))
    return out


def sections(kb):
    secs, whole = {}, {}
    for path in glob.glob(os.path.join(kb, "[0-2][0-9]-*.md")):
        name = os.path.basename(path)[:-3]
        lines = open(path, encoding="utf-8").read().split("\n")
        whole[name] = "\n".join(lines)
        cur, buf = None, []
        for line in lines + ["## end"]:
            m = re.match(r"^(#{2,4}) (\d+\.\d+(?:\.\d+)?)?", line)
            if m and (m.group(1) in ("##", "###") or m.group(2)):
                if cur:
                    secs[(name, cur)] = buf
                cur, buf = (m.group(2) if m.group(2) else None), []
            elif cur:
                buf.append(line)
    return secs, whole


def norm(n):
    return n.replace(",", "").rstrip("%")


def nums(s):
    s = REF.sub(" ", s)
    s = re.sub(r"\b\d\d-[a-z0-9-]+\.md\b|\b(?:section|sections|node|nodes|step|phase|week|weeks|tree|module|modules)\s+[\w.]+", " ", s, flags=re.I)
    s = re.sub(r"\b[SLA]\d+\b", " ", s)
    return [norm(n) for n in NUM.findall(s) if not re.fullmatch(r"(19|20)\d\d", norm(n))]


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--kb", required=True)
    a.add_argument("--file", required=True)
    a.add_argument("--out-dir", required=True)
    a.add_argument("--sample", type=int, default=48)
    a.add_argument("--per-pack", type=int, default=12)
    o = a.parse_args()
    path = o.file if os.path.isabs(o.file) else os.path.join(o.kb, o.file)
    secs, whole = sections(o.kb)
    alltext = "\n".join(v for k, v in whole.items() if k[:2] not in ("15", "17"))
    out_dir = o.out_dir if os.path.isabs(o.out_dir) else os.path.join(o.kb, o.out_dir)
    os.makedirs(out_dir, exist_ok=True)

    noref = []
    items, flagged, stats = [], [], {"units_M": 0, "with_numbers": 0, "no_ref": 0, "ok": 0, "in_module": 0, "elsewhere": 0, "not_found": 0}
    for ln, u in units(open(path, encoding="utf-8").read()):
        if "[M]" not in u:
            continue
        stats["units_M"] += 1
        refs = [(c, sec) for _, ss, c in REF.findall(u) for sec in re.findall(r"\d+\.\d+(?:\.\d+)?", ss)]
        if not refs:
            stats["no_ref"] += 1
            noref.append(f"- line {ln}: {u[:400]}")
            continue
        text = "\n".join("\n".join(secs.get((c, s), []) or secs.get((c, s.rsplit(".", 1)[0]), [])) for c, s in refs)
        rec = {"line": ln, "unit": u[:900], "refs": [f"{c} {s}" for c, s in refs], "missing": []}
        if "[I]" not in u:
            ns = nums(u)
            if ns:
                stats["with_numbers"] += 1
                hay = norm(text.replace(",", ""))
                for n in ns:
                    if re.search(r"(?<![\d.])" + re.escape(n) + r"(?![\d])", hay):
                        continue
                    mod_text = "\n".join(whole.get(c, "") for c, _ in refs).replace(",", "")
                    if re.search(r"(?<![\d.])" + re.escape(n) + r"(?![\d])", mod_text):
                        rec["missing"].append(f"{n}: in the cited module, not the cited sub-section")
                        stats["in_module"] += 1
                    elif re.search(r"(?<![\d.])" + re.escape(n) + r"(?![\d])", alltext.replace(",", "")):
                        rec["missing"].append(f"{n}: FOUND-ELSEWHERE (another module)")
                        stats["elsewhere"] += 1
                    else:
                        rec["missing"].append(f"{n}: NOT-FOUND in any module")
                        stats["not_found"] += 1
                if not rec["missing"]:
                    stats["ok"] += 1
        words = set(WORD.findall(u.lower())) | set(nums(u))
        cand = []
        for c, s in refs:
            for t in secs.get((c, s), []) or secs.get((c, s.rsplit(".", 1)[0]), []):
                if t.strip():
                    sc = len(words & (set(WORD.findall(t.lower())) | set(norm(x) for x in NUM.findall(t))))
                    cand.append((sc, f"[{c} {s}] {t.strip()[:600]}"))
        rec["evidence"] = [t for _, t in sorted(cand, key=lambda x: -x[0])[:8]]
        (flagged if rec["missing"] else items).append(rec)

    items.sort(key=lambda r: hashlib.md5(r["unit"].encode()).hexdigest())
    review = flagged + items[:o.sample]
    for k in range(0, len(review), o.per_pack):
        chunk = review[k:k + o.per_pack]
        lines = ["# Review pack", ""]
        for j, r in enumerate(chunk, k + 1):
            lines += [f"## R{j:03d} (line {r['line']}; cites {', '.join(r['refs'])})", "", "Claim:", r["unit"], ""]
            if r["missing"]:
                lines += ["Numbers the script did not find in the cited sub-section: " + "; ".join(r["missing"]), ""]
            lines += ["Evidence lines from the cited sub-sections:"] + [f"- {e}" for e in r["evidence"]] + [""]
        open(os.path.join(out_dir, f"p{k // o.per_pack + 1:02d}.md"), "w", encoding="utf-8").write("\n".join(lines))
    open(os.path.join(out_dir, "noref.md"), "w", encoding="utf-8").write(
        "# [M] claims with no why-link to a module sub-section\n\n" + "\n".join(noref) + "\n")
    json.dump({"stats": stats, "flagged": flagged}, open(os.path.join(out_dir, "flagged.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps(stats), f"flagged_units={len(flagged)} review_items={len(review)} packs={-(-len(review) // o.per_pack)} -> {out_dir}")


if __name__ == "__main__":
    main()
