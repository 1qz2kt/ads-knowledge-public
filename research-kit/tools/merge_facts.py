#!/usr/bin/env python3
"""Merge the kept facts of every lane of one platform into one JSONL (no model tokens).

  python3 merge_facts.py --topics topics.md --out all-facts.jsonl LABEL=FILE [LABEL=FILE ...]

Each input is a kept.jsonl from wave.py post; LABEL (for example official, prac-tp,
own, youtube, browser, advisor) is stored as "src_file" so every fact can be traced to
its lane folder. Facts whose topic is not an ID in topics.md (for example "PRAC" from
the browser-page corpora) get the best-matching topic: each topic's FTS5 query
(the backticked `query:` column) is run against the facts' claim, quote and notes,
and the best bm25 score wins; facts that match no query get topic "UNASSIGNED"
(listed, never dropped). A fact id seen twice is kept once.
Prints counts per label, per tier and per topic.
"""
import argparse
import collections
import json
import os
import re
import sqlite3
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location("mb", os.path.join(os.path.dirname(os.path.abspath(__file__)), "make_batches.py"))
_mb = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mb)


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--topics", required=True)
    a.add_argument("--out", required=True)
    a.add_argument("inputs", nargs="+")
    o = a.parse_args()
    topics = _mb.read_topics(o.topics)
    ids = {t["id"] if isinstance(t, dict) else t[0] for t in topics}
    facts, seen = [], set()
    for spec in o.inputs:
        label, _, path = spec.partition("=")
        for line in open(path, encoding="utf-8"):
            line = line.strip()
            if not line:
                continue
            f = json.loads(line)
            if f.get("fid") in seen:
                continue
            seen.add(f.get("fid"))
            f["src_file"] = label
            facts.append(f)
    todo = [i for i, f in enumerate(facts) if f.get("topic") not in ids]
    if todo:
        db = sqlite3.connect(":memory:")
        db.execute("create virtual table t using fts5(body)")
        db.executemany("insert into t(rowid, body) values (?,?)",
                       [(i, " ".join(str(facts[i].get(k) or "") for k in ("claim", "quote", "notes"))) for i in todo])
        best = {}
        for t in topics:
            tid, q = (t["id"], t["query"]) if isinstance(t, dict) else (t[0], t[1])
            try:
                rows = db.execute("select rowid, bm25(t) from t where t match ?", (q,)).fetchall()
            except sqlite3.OperationalError as e:
                print(f"merge_facts: query for {tid} failed: {e}", file=sys.stderr)
                continue
            for rid, score in rows:
                if rid not in best or score < best[rid][1]:
                    best[rid] = (tid, score)
        for i in todo:
            facts[i]["topic_orig"] = facts[i].get("topic")
            facts[i]["topic"] = best.get(i, ("UNASSIGNED", 0))[0]
    with open(o.out, "w", encoding="utf-8") as w:
        for f in facts:
            w.write(json.dumps(f, ensure_ascii=False) + "\n")
    print(f"merge_facts: {len(facts)} facts, {len(todo)} re-topiced")
    for name, key in (("label", "src_file"), ("tier", "tier"), ("topic", "topic")):
        c = collections.Counter(f.get(key) for f in facts)
        print(f"  by {name}: " + ", ".join(f"{k} {v}" for k, v in sorted(c.items(), key=lambda kv: str(kv[0]))))


if __name__ == "__main__":
    main()
