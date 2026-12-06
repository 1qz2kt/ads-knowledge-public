#!/usr/bin/env python3
"""Collect judge verdicts for consolidation (no model tokens).

  python3 consolidate_post.py --judge DIR --facts all-facts.jsonl

Reads DIR/map.json and DIR/out/*.jsonl (from kb-consolidate-judge.js), maps short ids
back to fact ids and writes:
  DIR/verdicts-conflicts.jsonl  {id, v, current, why, a, b} (a, b = fact ids)
  DIR/verdicts-tier.jsonl       {id, v, why, fid, tier, o: [official fact ids]}
  DIR/to-rule.jsonl             what a stronger model must rule on: conflicts whose current
                                side is unclear, and contradicted non-official claims
  DIR/missing.json              pack items with no verdict (re-run those packs)
Prints counts per verdict.
"""
import argparse
import collections
import glob
import json
import os


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--judge", required=True)
    a.add_argument("--facts", required=True)
    o = a.parse_args()
    mp = json.load(open(os.path.join(o.judge, "map.json")))
    facts = {}
    for line in open(o.facts, encoding="utf-8"):
        if line.strip():
            f = json.loads(line)
            facts[f["fid"]] = f
    got = {}
    bad = 0
    for path in sorted(glob.glob(os.path.join(o.judge, "out", "*.jsonl"))):
        for line in open(path, encoding="utf-8"):
            line = line.strip()
            if not line:
                continue
            try:
                d = json.loads(line)
            except json.JSONDecodeError:
                bad += 1
                continue
            if d.get("id"):
                got[d["id"]] = d
    vc, vt, rule = [], [], []
    for pid, (fa, fb) in mp["pairs"].items():
        d = got.get(pid)
        if not d:
            continue
        r = {"id": pid, "v": d.get("v"), "current": d.get("current", ""), "why": d.get("why", ""), "a": fa, "b": fb}
        vc.append(r)
        if r["v"] == "conflict" and r["current"] not in ("a", "b"):
            rule.append({"kind": "conflict", **r})
    for xid, it in mp["items"].items():
        d = got.get(xid)
        if not d:
            continue
        ofids = [it["O"].get(k) for k in d.get("o") or [] if it["O"].get(k)]
        f = facts.get(it["fid"], {})
        r = {"id": xid, "v": d.get("v"), "why": d.get("why", ""), "fid": it["fid"], "tier": f.get("tier"), "o": ofids}
        if d.get("about"):
            r["about"] = d["about"]
        vt.append(r)
        if r["v"] == "contradicted":
            rule.append({"kind": "contradicted", **r})
    for name, rows in (("verdicts-conflicts.jsonl", vc), ("verdicts-tier.jsonl", vt), ("to-rule.jsonl", rule)):
        with open(os.path.join(o.judge, name), "w", encoding="utf-8") as w:
            for r in rows:
                w.write(json.dumps(r, ensure_ascii=False) + "\n")
    missing = [k for k in list(mp["pairs"]) + list(mp["items"]) if k not in got]
    json.dump(missing, open(os.path.join(o.judge, "missing.json"), "w"))
    print(f"consolidate_post: pairs {len(vc)}/{len(mp['pairs'])}, tier items {len(vt)}/{len(mp['items'])}, "
          f"missing {len(missing)}, unreadable lines {bad}, to rule {len(rule)}")
    print("  conflicts: " + ", ".join(f"{k} {v}" for k, v in collections.Counter(r["v"] for r in vc).most_common()))
    print("  tier check: " + ", ".join(f"{k} {v}" for k, v in collections.Counter(r["v"] for r in vt).most_common()))
    by_tier = collections.defaultdict(collections.Counter)
    for r in vt:
        by_tier[r["tier"]][r["v"]] += 1
    for t, c in sorted(by_tier.items(), key=lambda kv: str(kv[0])):
        print(f"    tier {t}: " + ", ".join(f"{k} {v}" for k, v in c.most_common()))


if __name__ == "__main__":
    main()
