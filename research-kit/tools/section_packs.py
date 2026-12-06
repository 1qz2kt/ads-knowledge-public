#!/usr/bin/env python3
"""Build drafting packs per module section from verified facts (no model tokens).

  python3 section_packs.py --specs module-specs.md --facts all-facts.jsonl [--facts more.jsonl ...]
      --judge consolidate/judge --dedup consolidate/dedup.jsonl --out drafts/packs
      [--part-chars 90000]

For each module in module-specs.md ("## <file>", "Topic: <IDs>", "- 2.n | title | `query` | notes"):
1. Takes the facts of the module's topics, drops duplicates (dedup.jsonl: the first fact of
   each cluster stays) and facts judged wrong_platform.
2. Routes each fact to the section whose FTS5 query scores it best (bm25 over claim and quote);
   facts that match no section go to a final "unplaced" list, never dropped.
3. Numbers the facts per module (F1, F2, ...) and writes one pack per module part (sections
   grouped until --part-chars): the spec of each section, then its facts, official (M) first.
   Each fact line: F<n> [tier, verdict] claim  <url> (+ RULING line when one applies).
4. Writes <out>/<module>/map.json: F<n> -> fact id, url, tier, so citations can be checked.
Verdict marks for non-official facts: ok (confirmed), part (partly), new (not covered),
contra (contradicted; the ruling follows). Rulings come from judge/rule/out/*.jsonl.
"""
import argparse
import glob
import json
import os
import re
import sqlite3
from collections import defaultdict


def parse_specs(path):
    mods, cur = [], None
    for line in open(path, encoding="utf-8"):
        line = line.rstrip("\n")
        m = re.match(r"^## +(\S+\.md)", line)
        if m:
            cur = {"file": m.group(1), "topics": [], "sections": [], "head": [], "define": "", "connects": "", "cross": False}
            mods.append(cur)
            continue
        if cur is None:
            continue
        if line.startswith("Topic:"):
            cur["topics"] = re.findall(r"[A-Z]\d{2}", line)
            cur["cross"] = "cross" in line.lower() or bool(re.search(r"\ball\b", line.lower()))
        elif line.startswith("Focus:"):
            cur["head"].append(line)
        elif line.startswith("Define:"):
            cur["define"] = line
        elif line.startswith("Connects to:"):
            cur["connects"] = line
        else:
            s = re.match(r"^- +([\d.]+) *\| *(.+?) *\| *`([^`]+)` *\| *(.*)$", line)
            if s:
                cur["sections"].append({"no": s.group(1), "title": s.group(2), "query": s.group(3), "notes": s.group(4)})
    return mods


STOP = set("""a an and are as at be been but by can for from has have how if in into is it its may more most must no not
of on one or other than that the their then there these they this to up use using was were what when where which while
who will with you your about after before between over under same new each per vs versus about ads ad campaign campaigns
google tiktok meta work works what's types type set setup steps step common mistakes example examples worked table""".split())


def safe_query(q):
    """Quote bare terms that contain characters FTS5 would read as syntax."""
    out = []
    for term in re.split(r"\s+OR\s+", q.strip()):
        term = term.strip()
        if not term:
            continue
        if not (term.startswith('"') and term.endswith('"')) and re.search(r"[^A-Za-z0-9_]", term):
            term = '"' + term.replace('"', "") + '"'
        out.append(term)
    return " OR ".join(out)


def section_words(s):
    text = " ".join([s["title"], s["query"], s["notes"]])
    seen, out = set(), []
    for w in re.findall(r"[A-Za-z][A-Za-z0-9]{2,}", text):
        k = w.lower()
        if k in STOP or k in seen or k in ("or", "and"):
            continue
        seen.add(k)
        out.append('"' + k + '"')
    return out


def fact_words(f):
    return {w.lower() for w in re.findall(r"[A-Za-z][A-Za-z0-9]{2,}", f.get("claim", "") + " " + (f.get("quote") or ""))}


def overlap_section(f, sections, min_words):
    """Best section index by distinct shared words (at least min_words), or None."""
    fw = fact_words(f)
    best, bn = None, min_words - 1
    for si, s in enumerate(sections):
        n = len(fw & {w.strip('"') for w in section_words(s)})
        if n > bn:
            best, bn = si, n
    return best


def load_jsonl(path):
    return [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()] if path and os.path.exists(path) else []


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--specs", required=True)
    a.add_argument("--facts", required=True, action="append")
    a.add_argument("--judge", required=True)
    a.add_argument("--dedup")
    a.add_argument("--out", required=True)
    a.add_argument("--part-chars", type=int, default=90000)
    a.add_argument("--only", action="append", help="pack only these module files (repeatable)")
    a.add_argument("--min-words", type=int, default=1,
                   help="second pass: a fact needs at least this many distinct words shared with a section (2 is stricter)")
    a.add_argument("--reroute", action="store_true",
                   help="a fact that matches no section query of its own topic's module, but matches one in another "
                        "module, moves to that module (best bm25); facts with no match anywhere stay put")
    a.add_argument("--cross-top", type=int, default=50,
                   help="cross-topic modules (Topic: cross-topic): best N facts per section from all facts, phrase query only")
    o = a.parse_args()

    facts = {}
    for p in o.facts:
        for f in load_jsonl(p):
            facts.setdefault(f["fid"], f)
    drop = set()
    for c in load_jsonl(o.dedup):
        for ref in c.get("fids", [])[1:]:
            drop.add(ref.split("#", 1)[1])
    verdict = {}
    for v in load_jsonl(os.path.join(o.judge, "verdicts-tier.jsonl")):
        verdict[v["fid"]] = v
        if v["v"] == "wrong_platform":
            drop.add(v["fid"])
    rmap = {}
    rp = os.path.join(o.judge, "rule", "map.json")
    if os.path.exists(rp):
        rmap = json.load(open(rp))
    ruling = defaultdict(list)
    for path in glob.glob(os.path.join(o.judge, "rule", "out", "*.jsonl")):
        for r in load_jsonl(path):
            m = rmap.get(r.get("id"), {})
            text = f"RULING ({r.get('ruling')}): {r.get('statement', '')}"
            for fid in [m.get("a"), m.get("b"), m.get("fid")] + list((m.get("O") or {}).values()):
                if fid:
                    ruling[fid].append(text)
            if m.get("fid") and r.get("claim_use") == "drop":
                drop.add(m["fid"])
    # superseded / same conflict verdicts become notes too
    for v in load_jsonl(os.path.join(o.judge, "verdicts-conflicts.jsonl")):
        if v["v"] == "superseded" and v.get("current") in ("a", "b"):
            old = v["b"] if v["current"] == "a" else v["a"]
            ruling[old].append(f"SUPERSEDED: a newer fact replaces this ({v.get('why', '')})")

    by_topic = defaultdict(list)
    for fid, f in facts.items():
        if fid not in drop:
            by_topic[f.get("topic", "")].append(f)

    tier_order = {"M": 0, "E": 1, "A": 2, "P": 3, "S": 4}
    os.makedirs(o.out, exist_ok=True)
    summary = []
    specs = parse_specs(o.specs)
    moved_in, moved_out = defaultdict(list), set()
    if o.reroute:
        allf = [f for fs in by_topic.values() for f in fs]
        gdb = sqlite3.connect(":memory:")
        gdb.execute("create virtual table t using fts5(body)")
        gdb.executemany("insert into t(rowid, body) values (?,?)",
                        [(i, f.get("claim", "") + " " + (f.get("quote") or "")) for i, f in enumerate(allf)])
        hits = defaultdict(list)  # rid -> [(score, module index)]
        for mi, mod in enumerate(specs):
            if mod["cross"] and not mod["topics"]:
                continue
            for s_ in mod["sections"]:
                try:
                    for rid, sc in gdb.execute("select rowid, bm25(t) from t where t match ?", (safe_query(s_["query"]),)):
                        hits[rid].append((sc, mi))
                except sqlite3.OperationalError:
                    pass
        for rid, hs in hits.items():
            f = allf[rid]
            own = {mi for mi, m in enumerate(specs) if f.get("topic") in m["topics"]}
            if any(mi in own for _sc, mi in hs):
                continue
            if any(overlap_section(f, specs[mi]["sections"], max(2, o.min_words)) is not None for mi in own):
                continue  # fits its own module by words: stay
            sc, mi = min(hs)
            moved_out.add(f["fid"])
            moved_in[mi].append(f)
        print(f"  reroute: {len(moved_out)} facts moved to a module whose section queries match them")
    for mi, mod in enumerate(specs):
        if o.only and mod["file"] not in o.only:
            continue
        cross = mod["cross"] and not mod["topics"]
        fl = [f for fs in by_topic.values() for f in fs] if cross else \
            [f for t in mod["topics"] for f in by_topic.get(t, []) if f["fid"] not in moved_out] + moved_in.get(mi, [])
        if not fl or not mod["sections"]:
            continue
        db = sqlite3.connect(":memory:")
        db.execute("create virtual table t using fts5(body)")
        db.executemany("insert into t(rowid, body) values (?,?)",
                       [(i, f.get("claim", "") + " " + (f.get("quote") or "")) for i, f in enumerate(fl)])
        best = {}
        for si, s in enumerate(mod["sections"]):
            try:
                rows = db.execute("select rowid, bm25(t) from t where t match ?", (safe_query(s["query"]),)).fetchall()
            except sqlite3.OperationalError as e:
                print(f"  {mod['file']} {s['no']}: bad query ({e})")
                continue
            if cross:  # all facts are candidates: keep the best N per section, official first among equals
                rows = sorted(rows, key=lambda r: (r[1], tier_order.get(fl[r[0]].get("tier"), 9)))[:o.cross_top]
            for rid, sc in rows:
                if rid not in best or sc < best[rid][1]:
                    best[rid] = (si, sc)
        # second pass for facts no phrase query caught: single words from each section's
        # title, query and notes, scored with bm25; still unplaced only if no word matches
        left = set() if cross else set(range(len(fl))) - set(best)
        if left and o.min_words > 1:
            for i in left:
                si = overlap_section(fl[i], mod["sections"], o.min_words)
                if si is not None:
                    best[i] = (si, 0.0)
            left = set()
        if left:
            best2 = {}
            for si, s in enumerate(mod["sections"]):
                words = section_words(s)
                if not words:
                    continue
                rows = db.execute("select rowid, bm25(t) from t where t match ?", (" OR ".join(words),)).fetchall()
                for rid, sc in rows:
                    if rid in left and (rid not in best2 or sc < best2[rid][1]):
                        best2[rid] = (si, sc)
            best.update(best2)
        groups = defaultdict(list)
        for i in (sorted(best) if cross else range(len(fl))):
            groups[best[i][0] if i in best else -1].append(fl[i])
        mdir = os.path.join(o.out, mod["file"].replace(".md", ""))
        os.makedirs(mdir, exist_ok=True)
        fmap, n = {}, 0
        blocks = []
        order = list(range(len(mod["sections"]))) + [-1]
        for si in order:
            items = sorted(groups.get(si, []), key=lambda f: (tier_order.get(f.get("tier"), 9), f.get("url", "")))
            if not items:
                continue
            if si >= 0:
                s = mod["sections"][si]
                head = f"### Section {s['no']} {s['title']}\nSpec: {s['notes']}\nFacts ({len(items)}):\n"
            else:
                head = f"### Unplaced facts of this module ({len(items)}): use where they fit, or list them under 'What is not known' if they answer an open question; otherwise leave out.\n"
            lines = []
            for f in items:
                n += 1
                fid = f"F{n}"
                fmap[fid] = {"fid": f["fid"], "url": f.get("url", ""), "tier": f.get("tier"), "src": f.get("src_file", "")}
                v = verdict.get(f["fid"], {}).get("v")
                mark = {"confirmed": "ok", "partly": "part", "not_covered": "new", "contradicted": "contra"}.get(v, "")
                tag = f"{f.get('tier')}" + (f",{mark}" if mark else "")
                extra = ""
                if f.get("tier") != "M" and f.get("notes"):
                    extra = f" ({str(f['notes'])[:120]})"
                d = f.get("d") or f.get("date") or ""
                line = f"{fid} [{tag}] {f.get('claim', '')}{extra}" + (f" (dated {d})" if d else "") + f" <{f.get('url', '')}>"
                for r in ruling.get(f["fid"], [])[:2]:
                    line += f"\n   {r}"
                lines.append(line)
            blocks.append(head + "\n".join(lines) + "\n")
        parts, cur = [], ""
        for b in blocks:
            if cur and len(cur) + len(b) > o.part_chars:
                parts.append(cur)
                cur = ""
            cur += b + "\n"
        if cur:
            parts.append(cur)
        header = f"# Pack for {mod['file']} (topics {', '.join(mod['topics'])})\n" + "\n".join(mod["head"]) + f"\n{mod['define']}\n{mod['connects']}\n" \
                 f"All sections of this module: " + "; ".join(f"{s['no']} {s['title']}" for s in mod["sections"]) + "\n\n"
        for k, p in enumerate(parts, 1):
            with open(os.path.join(mdir, f"part{k}.md"), "w", encoding="utf-8") as w:
                w.write(header + f"This is part {k} of {len(parts)}.\n\n" + p)
        json.dump(fmap, open(os.path.join(mdir, "map.json"), "w"), ensure_ascii=False)
        summary.append(f"{mod['file']}: {n} facts, {len(parts)} parts, unplaced {len(groups.get(-1, []))}")
    print("section_packs:\n  " + "\n  ".join(summary))
    print(f"  dropped (duplicates, wrong platform, ruled out): {len(drop)}")


if __name__ == "__main__":
    main()
