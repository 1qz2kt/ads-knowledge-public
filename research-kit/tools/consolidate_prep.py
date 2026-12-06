#!/usr/bin/env python3
"""Build judge packs for consolidation (no model tokens).

  python3 consolidate_prep.py --facts all-facts.jsonl --conflicts conflicts-cross.jsonl \
      --out DIR [--pairs-per-pack 40] [--facts-per-pack 25] [--top 6]

Two kinds of pack, so cheap judges read only what needs a decision:
  DIR/conflicts/cNNN.md  candidate pairs from facts_tools.py conflicts: each pair shows
                         both facts in full (claim, quote, tier, date, url). Ids P0001...
  DIR/tiercheck/tNNN.md  every fact whose tier is not M (practitioner P, video S, AI answer A,
                         engineering E): the fact, then the closest official (tier M) facts
                         found by full-text search (same topic first). Ids X0001..., the
                         official facts are numbered O1..On inside each item.
  DIR/map.json           short id -> fact id (and, per X item, O number -> fact id),
                         used by consolidate_post.py.
"""
import argparse
import json
import os
import re
import sqlite3

STOP = set("""a an and are as at be been but by can could did do does for from had has have how if in into is it its may
might more most must no not of on one only or other our shall should so some such than that the their then there these
they this to up use used uses using was were what when where which while who will with would you your also any all each
both either per via about after before between over under same new ads ad""".split())


def fact_text(f):
    bits = [f"claim: {f.get('claim', '')}"]
    if f.get("quote"):
        bits.append(f"quote: \"{f['quote']}\"")
    meta = [f"tier {f.get('tier', '?')}", f.get("src_file") or f.get("lane", "")]
    if f.get("d") or f.get("date"):
        meta.append(f"dated {f.get('d') or f.get('date')}")
    if f.get("notes"):
        meta.append(f"notes: {str(f['notes'])[:160]}")
    if f.get("url"):
        meta.append(f.get("url"))
    bits.append(" | ".join(m for m in meta if m))
    return "\n   ".join(bits)


def query_for(text):
    words = [w for w in re.findall(r"[A-Za-z][A-Za-z0-9+\-]{3,}", text or "") if w.lower() not in STOP]
    seen, out = set(), []
    for w in words:
        k = w.lower().strip("-+")
        if k and k not in seen:
            seen.add(k)
            out.append('"' + k.replace('"', '') + '"')
    return " OR ".join(out[:14])


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--facts", required=True)
    a.add_argument("--conflicts", required=True)
    a.add_argument("--out", required=True)
    a.add_argument("--pairs-per-pack", type=int, default=40)
    a.add_argument("--facts-per-pack", type=int, default=25)
    a.add_argument("--top", type=int, default=6)
    a.add_argument("--old-src", action="append", default=[],
                   help="src_file label of facts already reviewed (e.g. v1): pairs where both facts carry it, "
                        "and tier checks of its facts, are skipped")
    o = a.parse_args()
    facts = [json.loads(l) for l in open(o.facts, encoding="utf-8") if l.strip()]
    by_fid = {f["fid"]: f for f in facts}
    os.makedirs(os.path.join(o.out, "conflicts"), exist_ok=True)
    os.makedirs(os.path.join(o.out, "tiercheck"), exist_ok=True)
    mp = {"pairs": {}, "items": {}}

    # conflict pairs
    pairs = [json.loads(l) for l in open(o.conflicts, encoding="utf-8") if l.strip()]
    packs, cur = [], []
    for i, p in enumerate(pairs, 1):
        fa = by_fid.get(p["a"]["ref"].split("#", 1)[1])
        fb = by_fid.get(p["b"]["ref"].split("#", 1)[1])
        if not fa or not fb:
            continue
        if fa.get("src_file") in o.old_src and fb.get("src_file") in o.old_src:
            continue
        pid = f"P{i:04d}"
        mp["pairs"][pid] = [fa["fid"], fb["fid"]]
        cur.append(f"## {pid} (topics {fa.get('topic')} / {fb.get('topic')}; differing numbers: {p['only_a']} vs {p['only_b']})\n"
                   f"A: {fact_text(fa)}\nB: {fact_text(fb)}\n")
        if len(cur) >= o.pairs_per_pack:
            packs.append(cur)
            cur = []
    if cur:
        packs.append(cur)
    for n, pk in enumerate(packs, 1):
        with open(os.path.join(o.out, "conflicts", f"c{n:03d}.md"), "w", encoding="utf-8") as w:
            w.write("\n".join(pk))

    # tier check
    off = [f for f in facts if f.get("tier") == "M"]
    db = sqlite3.connect(":memory:")
    db.execute("create virtual table t using fts5(body, topic UNINDEXED)")
    db.executemany("insert into t(rowid, body, topic) values (?,?,?)",
                   [(i, f.get("claim", "") + " " + (f.get("quote") or ""), f.get("topic", "")) for i, f in enumerate(off)])
    others = [f for f in facts if f.get("tier") not in ("M", None, "", "—") and f.get("src_file") not in o.old_src]
    packs, cur, n_item = [], [], 0
    for f in others:
        q = query_for(f.get("claim", "") + " " + (f.get("quote") or ""))
        hits = []
        if q:
            try:
                rows = db.execute("select rowid, topic from t where t match ? order by bm25(t) limit 60", (q,)).fetchall()
            except sqlite3.OperationalError:
                rows = []
            same = [r for r, tp in rows if tp == f.get("topic")]
            rest = [r for r, tp in rows if tp != f.get("topic")]
            hits = (same[: o.top - 2] + rest)[: o.top] if len(same) >= o.top - 2 else (same + rest)[: o.top]
        n_item += 1
        xid = f"X{n_item:04d}"
        mp["items"][xid] = {"fid": f["fid"], "O": {f"O{k}": off[r]["fid"] for k, r in enumerate(hits, 1)}}
        block = [f"## {xid} (topic {f.get('topic')})\nCLAIM: {fact_text(f)}"]
        if hits:
            for k, r in enumerate(hits, 1):
                block.append(f"O{k}: {fact_text(off[r])}")
        else:
            block.append("(no official fact found by search)")
        cur.append("\n".join(block) + "\n")
        if len(cur) >= o.facts_per_pack:
            packs.append(cur)
            cur = []
    if cur:
        packs.append(cur)
    for n, pk in enumerate(packs, 1):
        with open(os.path.join(o.out, "tiercheck", f"t{n:03d}.md"), "w", encoding="utf-8") as w:
            w.write("\n".join(pk))
    json.dump(mp, open(os.path.join(o.out, "map.json"), "w"), ensure_ascii=False)
    nc = len(os.listdir(os.path.join(o.out, "conflicts")))
    nt = len(os.listdir(os.path.join(o.out, "tiercheck")))
    print(f"consolidate_prep: {len(mp['pairs'])} pairs in {nc} packs; {len(mp['items'])} non-official facts in {nt} packs")


if __name__ == "__main__":
    main()
