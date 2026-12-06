#!/usr/bin/env python3
"""Build ruling packs from judge/to-rule.jsonl (no model tokens).

  python3 rule_packs.py --judge DIR --facts all-facts.jsonl [--per-pack 25]

Each item shows every fact involved in full (claim, quote, tier, lane, date, url):
for a conflict, facts A and B; for a contradicted claim, the CLAIM and the official
facts the judge cited (O1...). Writes DIR/rule/rNNN.md and DIR/rule/map.json.
"""
import argparse
import json
import os


def show(label, f):
    meta = [f"tier {f.get('tier')}", f.get("src_file") or f.get("lane", "")]
    if f.get("d") or f.get("date"):
        meta.append(f"dated {f.get('d') or f.get('date')}")
    if f.get("verified_at"):
        meta.append(f"page read {f['verified_at']}")
    if f.get("notes"):
        meta.append(f"notes: {str(f['notes'])[:200]}")
    s = f"{label}: {f.get('claim', '')}\n"
    if f.get("quote"):
        s += f"   quote: \"{f['quote']}\"\n"
    s += f"   {' | '.join(m for m in meta if m)}\n   {f.get('url', '')}\n"
    return s


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--judge", required=True)
    a.add_argument("--facts", required=True)
    a.add_argument("--per-pack", type=int, default=25)
    o = a.parse_args()
    facts = {}
    for line in open(o.facts, encoding="utf-8"):
        if line.strip():
            f = json.loads(line)
            facts[f["fid"]] = f
    rows = [json.loads(l) for l in open(os.path.join(o.judge, "to-rule.jsonl"), encoding="utf-8") if l.strip()]
    os.makedirs(os.path.join(o.judge, "rule"), exist_ok=True)
    blocks, mp = [], {}
    for r in rows:
        if r["kind"] == "conflict":
            b = f"## {r['id']} (conflict; judge: {r['why']})\n" + show("A", facts[r["a"]]) + show("B", facts[r["b"]])
            mp[r["id"]] = {"kind": "conflict", "a": r["a"], "b": r["b"]}
        else:
            f = facts[r["fid"]]
            b = f"## {r['id']} (claim contradicted by official facts; judge: {r['why']})\n" + show("CLAIM", f)
            for k, ofid in enumerate(r["o"], 1):
                b += show(f"O{k}", facts[ofid])
            mp[r["id"]] = {"kind": "contradicted", "fid": r["fid"], "O": {f"O{k}": x for k, x in enumerate(r["o"], 1)}}
        blocks.append(b)
    n = 0
    for i in range(0, len(blocks), o.per_pack):
        n += 1
        with open(os.path.join(o.judge, "rule", f"r{n:03d}.md"), "w", encoding="utf-8") as w:
            w.write("\n".join(blocks[i:i + o.per_pack]))
    json.dump(mp, open(os.path.join(o.judge, "rule", "map.json"), "w"), ensure_ascii=False)
    print(f"rule_packs: {len(blocks)} items in {n} packs")


if __name__ == "__main__":
    main()
