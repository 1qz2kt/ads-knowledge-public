#!/usr/bin/env python3
"""Cross-check "not known" statements against all official facts (no model tokens).

A module can say "no platform page states X" while a platform fact filed under another
topic states X. This finds the candidates; a reviewer agent decides; apply edits the files.

  python3 notknown_check.py prep  --modules DIR --facts all-facts.jsonl [--facts more.jsonl]
                                  --out DIR [--only GLOB] [--per-pack 40] [--top 6] [--min-shared 3]
  python3 notknown_check.py hits  --modules DIR --out DIR [--per-pack 30]   (after triage agents wrote DIR/triage/*.jsonl)
  python3 notknown_check.py apply --modules DIR --verdicts DIR/out [--supplement-for 00,01,...] [--date D] [--dry-run]

prep: items are (a) every list item or paragraph under a "What is not known" / "What is still not
known" heading, and (b) any other line that says no page or source states something ("no Meta page
states", "not documented", "does not say"). For each item, an FTS5 search over the official facts
(tier M or E) with the item's content words; a fact is a candidate if it shares at least
--min-shared distinct content words with the item. Items with candidates are packed into
DIR/pNNN.md with ids <module>:<line>, the full line, and candidates C1..Cn (tier, claim, quote, url).
Writes DIR/lines.json (id -> line) and DIR/cands.json (id -> {Cn: fid, url}).
apply: verdict JSONL lines {"id", "verdict": "answered|partly|not_answered", "line", "answer"}.
For answered/partly the module line is replaced by "line" if it is unchanged since prep. With
--supplement-for NN,..., modules whose number is listed are not edited (they are verified
originals); their answered/partly items are appended to the module's NN-*-update.md as a section
"Open questions from the module, now answered", one bullet per item using "answer".
"""
import argparse
import fnmatch
import glob
import json
import os
import re
import sqlite3

STOP = set("""the and for are with that this from not you your can will has have its was were their per any into than
which what when where who whom how why does did done doing been being also only just more most some such each other
about after before over under between there these those them they then than it's it is be or of to in on at by as an a
no none page pages source sources fact facts meta google tiktok platform official stated states state says say said
found find read reads documented document documents documentation give gives given name names named list lists listed
confirm confirms confirmed mention mentions known unknown whether exact exactly still yet given specific number numbers
module modules section sections help centre center article articles developer developers""".split())
WORD = re.compile(r"[A-Za-z][A-Za-z0-9+_-]{2,}")
NK_HEAD = re.compile(r"^##\s+(?:\d+\.\s+)?What is (?:still )?not known", re.I)
NOPAGE = re.compile(
    r"\b(?:no|none of the|not on any)\s+(?:\w+\s+){0,3}(?:page|pages|source|sources|documentation)\b[^.|]{0,80}?"
    r"\b(?:says?|states?|gives?|documents?|names?|lists?|defines?|confirms?|mentions?|publish(?:es)?|explains?|specif(?:y|ies))\b"
    r"|\bnot documented\b|\bundocumented\b|\b(?:does|do) not (?:say|state|document|publish|give)\b", re.I)


def words(t):
    return {w.lower() for w in WORD.findall(t)} - STOP


def items_of(path):
    lines = open(path, encoding="utf-8").read().split("\n")
    out, in_nk, in_code = [], False, False
    for i, l in enumerate(lines, 1):
        if l.startswith("```"):
            in_code = not in_code
        if in_code:
            continue
        if l.startswith("## "):
            in_nk = bool(NK_HEAD.match(l))
            continue
        s = l.strip()
        if not s or s.startswith("#") or s.startswith("|---") or s.lower().startswith("sources:"):
            continue
        if in_nk or NOPAGE.search(l):
            out.append((i, l))
    return lines, out


def load_facts(paths):
    facts = []
    for p in paths:
        for line in open(p, encoding="utf-8"):
            if line.strip():
                f = json.loads(line)
                if (f.get("tier") or "").upper() in ("M", "E"):
                    facts.append(f)
    return facts


def prep(o):
    os.makedirs(o.out, exist_ok=True)
    facts = load_facts(o.facts)
    db = sqlite3.connect(":memory:")
    db.execute("create virtual table f using fts5(body, tokenize='porter unicode61')")
    db.executemany("insert into f(rowid, body) values (?, ?)",
                   [(k, (x.get("claim") or "") + " " + (x.get("quote") or "")) for k, x in enumerate(facts)])
    fw = {}
    items, cands = [], {}
    mods = sorted(glob.glob(os.path.join(o.modules, "*.md")))
    if o.only:
        mods = [m for m in mods if any(fnmatch.fnmatch(os.path.basename(m), g) for g in o.only)]
    n_items = 0
    for mp in mods:
        m = os.path.basename(mp)[:-3]
        if m.startswith(("14-", "15-", "16-", "README")):
            continue
        _lines, its = items_of(mp)
        for n, line in its:
            n_items += 1
            iw = words(re.sub(r"\]\([^)]*\)", "]", line))
            if len(iw) < 3:
                continue
            q = " OR ".join('"%s"' % w.replace('"', "") for w in sorted(iw))
            try:
                rows = db.execute("select rowid from f where f match ? order by bm25(f) limit 60", (q,)).fetchall()
            except sqlite3.OperationalError:
                continue
            scored = []
            for (rid,) in rows:
                if rid not in fw:
                    fw[rid] = words((facts[rid].get("claim") or "") + " " + (facts[rid].get("quote") or ""))
                shared = len(iw & fw[rid])
                if shared >= o.min_shared:
                    scored.append((-shared, rid))
            if not scored:
                continue
            pick = [rid for _s, rid in sorted(scored)[: o.top]]
            iid = f"{m}:{n}"
            cands[iid] = {f"C{k}": {"fid": facts[r].get("fid"), "url": facts[r].get("url")} for k, r in enumerate(pick, 1)}
            items.append({"id": iid, "line": line, "c": [(f"C{k}", facts[r]) for k, r in enumerate(pick, 1)]})
    packs = [items[i:i + o.per_pack] for i in range(0, len(items), o.per_pack)]
    for k, p in enumerate(packs, 1):
        with open(os.path.join(o.out, f"p{k:03d}.md"), "w", encoding="utf-8") as w:
            for it in p:
                w.write(f"### {it['id']}\nLINE: {it['line']}\nCANDIDATE FACTS:\n")
                for cid, f in it["c"]:
                    d = f.get("d") or ""
                    d = d if re.match(r"\d{4}-\d\d", str(d)) else ""
                    w.write(f"  {cid} [{f.get('tier')}] {(f.get('claim') or '')[:350]} | quote: \"{(f.get('quote') or '')[:200]}\""
                            f" | {f.get('url')}{' | dated ' + d if d else ''}\n")
                w.write("\n")
    json.dump({it["id"]: it["line"] for it in items}, open(os.path.join(o.out, "lines.json"), "w"), ensure_ascii=False)
    json.dump(cands, open(os.path.join(o.out, "cands.json"), "w"), ensure_ascii=False)
    json.dump([{"id": it["id"], "line": it["line"],
                "c": [[cid, {k: f.get(k) for k in ("fid", "tier", "claim", "quote", "url", "d")}] for cid, f in it["c"]]}
               for it in items], open(os.path.join(o.out, "items.json"), "w"), ensure_ascii=False)
    print(f"notknown_check prep: {len(mods)} modules, {n_items} not-known items, {len(items)} with candidates, "
          f"{len(packs)} packs -> {o.out}")


def hits(o):
    """stage 2: keep the items a triage agent marked answered or partly, with only the candidates it cited"""
    items = {it["id"]: it for it in json.load(open(os.path.join(o.out, "items.json")))}
    tri = {}
    for path in sorted(glob.glob(os.path.join(o.out, "triage", "*.jsonl"))):
        for l in open(path, encoding="utf-8"):
            if l.strip():
                try:
                    v = json.loads(l)
                except json.JSONDecodeError:
                    continue
                tri[v.get("id")] = v
    sel = [(items[i], v) for i, v in tri.items() if i in items and v.get("v") in ("answered", "partly")]
    seen_ids = set(tri)
    missing = [i for i in items if i not in seen_ids]
    os.makedirs(os.path.join(o.out, "hits"), exist_ok=True)
    sel.sort(key=lambda x: (x[0]["id"].rsplit(":", 1)[0], int(x[0]["id"].rsplit(":", 1)[1])))
    packs = [sel[i:i + o.per_pack] for i in range(0, len(sel), o.per_pack)]
    for k, p in enumerate(packs, 1):
        with open(os.path.join(o.out, "hits", f"h{k:03d}.md"), "w", encoding="utf-8") as w:
            for it, v in p:
                cs = set(v.get("c") or []) or {c for c, _ in it["c"]}
                w.write(f"### {it['id']} (triage: {v.get('v')})\nLINE: {it['line']}\nFACTS:\n")
                for cid, f in it["c"]:
                    if cid in cs:
                        d = f.get("d") or ""
                        d = d if re.match(r"\d{4}-\d\d", str(d)) else ""
                        w.write(f"  {cid} [{f.get('tier')}] {f.get('claim')} | quote: \"{f.get('quote')}\" | {f.get('url')}"
                                f"{' | dated ' + d if d else ''}\n")
                w.write("\n")
    c = {}
    for v in tri.values():
        c[v.get("v")] = c.get(v.get("v"), 0) + 1
    print(f"notknown_check hits: triage {c}; {len(sel)} items in {len(packs)} packs -> {o.out}/hits; "
          f"{len(missing)} items had no triage verdict")


def _marker(s):
    m = re.match(r"\s*(?:[-*+] |\d+\. |\|(?=.*\|\s*$)|>|#+ )?", s)
    return m.group(0)


def shape_problem(old, new):
    """Return why a rewritten line would break the module, or ''."""
    if _marker(old) != _marker(new):
        return f"marker changed {_marker(old)!r} -> {_marker(new)!r}"
    if old.lstrip().startswith("|") and old.count("|") != new.count("|"):
        return f"table cells changed {old.count('|')} -> {new.count('|')} pipes"
    if "\n" in new:
        return "new line has a line break"
    if "](http" not in new or "[M]" not in new:
        return "no [M] tag or source link"
    for q in re.findall(r'"([^"]{20,})"', new):
        if q not in old and len(q.split()) > 15:
            return "quote over 15 words"
    return ""


def apply(o):
    base = os.path.dirname(o.verdicts.rstrip("/"))
    shown = json.load(open(os.path.join(base, "lines.json")))
    sup = set(x.strip() for x in (o.supplement_for or "").split(",") if x.strip())
    counts, by_mod = {}, {}
    for path in sorted(glob.glob(os.path.join(o.verdicts, "*.jsonl"))):
        for l in open(path, encoding="utf-8"):
            if not l.strip():
                continue
            v = json.loads(l)
            counts[v.get("verdict")] = counts.get(v.get("verdict"), 0) + 1
            if v.get("verdict") in ("answered", "partly") and v.get("id") in shown:
                m, n = v["id"].rsplit(":", 1)
                by_mod.setdefault(m, []).append((int(n), v))
    edited = appended = skipped = 0
    for m, eds in sorted(by_mod.items()):
        if m[:2] in sup and not m.endswith("-update"):
            sp = glob.glob(os.path.join(o.modules, m[:2] + "-*-update.md"))
            if not sp:
                print(f"  no supplement for {m}; skipped {len(eds)}")
                skipped += len(eds)
                continue
            text = open(sp[0], encoding="utf-8").read().rstrip("\n")
            head = "## Open questions from the module, now answered"
            add = []
            if head not in text:
                add += ["", head, "",
                        f"Checked on {o.date}: open questions listed in [{m}]({m}.md) that a platform page read for this "
                        "knowledge base does answer, fully or in part.", ""]
            for n, v in sorted(eds):
                add.append(f"- {v.get('answer', '').strip()}")
                appended += 1
            # put the section before "## Check yourself" when there is one
            block = "\n".join(add) + "\n"
            if "\n## Check yourself" in text and head not in text:
                text = text.replace("\n## Check yourself", "\n" + block.strip("\n") + "\n\n## Check yourself", 1)
            elif head in text:
                i = text.index(head)
                j = text.find("\n## ", i + len(head))
                j = len(text) if j < 0 else j
                text = text[:j].rstrip("\n") + "\n" + block + text[j:]
            else:
                text += "\n" + block
            if not o.dry_run:
                open(sp[0], "w", encoding="utf-8").write(text.rstrip("\n") + "\n")
            continue
        mp = os.path.join(o.modules, m + ".md")
        lines = open(mp, encoding="utf-8").read().split("\n")
        here = 0
        for n, v in eds:
            if n > len(lines) or lines[n - 1] != shown[v["id"]] or not v.get("line"):
                print(f"  skipped {v['id']}: line changed or no new line")
                skipped += 1
                continue
            bad = shape_problem(lines[n - 1], v["line"])
            if bad:
                print(f"  skipped {v['id']}: {bad}")
                skipped += 1
                continue
            lines[n - 1] = v["line"]
            edited += 1
            here += 1
        # stamp the module's Verified-on line so readers see it changed after verification
        if here and o.date:
            for i, ln in enumerate(lines[:6]):
                if ln.startswith("Verified on:") and "Updated on:" not in ln:
                    lines[i] = (ln.rstrip() + f" · Updated on: {o.date} ({here} statement"
                                + ("s" if here > 1 else "") + " that said something was not known corrected "
                                "from platform pages)")
                    break
        if not o.dry_run:
            open(mp, "w", encoding="utf-8").write("\n".join(lines))
    print(f"notknown_check apply: verdicts {counts}; edited {edited} lines; appended {appended} to supplements; skipped {skipped}")


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("cmd", choices=["prep", "hits", "apply"])
    a.add_argument("--modules", required=True)
    a.add_argument("--facts", action="append")
    a.add_argument("--out")
    a.add_argument("--only", action="append")
    a.add_argument("--per-pack", type=int, default=40)
    a.add_argument("--top", type=int, default=6)
    a.add_argument("--min-shared", type=int, default=3)
    a.add_argument("--verdicts")
    a.add_argument("--supplement-for")
    a.add_argument("--date", default="")
    a.add_argument("--dry-run", action="store_true")
    o = a.parse_args()
    {"prep": prep, "hits": hits, "apply": apply}[o.cmd](o)


if __name__ == "__main__":
    main()
