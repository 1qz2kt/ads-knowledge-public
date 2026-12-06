#!/usr/bin/env python3
"""Check answers from kb-qa agents and merge them with the question bank (no model tokens).

  python3 qa_post.py --db corpus.sqlite --questions bank.jsonl --answers DIR --out answered.jsonl

Every evidence quote is checked against its source page (verify_quotes rules).
An answer keeps its status only if at least one of its quotes is verified; otherwise
it becomes "unverified". Questions with no answer line are listed as "missing".
Output: one line per question (qid, question, route, status, answer, evidence with
verified flags, gaps) and a summary by status.
"""
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:] = [p for p in sys.path if os.path.abspath(p or os.getcwd()) != _HERE]
import selectors  # noqa: E402,F401
sys.path.append(_HERE)

import argparse  # noqa: E402
import glob  # noqa: E402
import json  # noqa: E402
from collections import Counter  # noqa: E402

import kitlib as K  # noqa: E402
from verify_quotes import verify  # noqa: E402


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--db", required=True)
    a.add_argument("--questions", required=True)
    a.add_argument("--answers", required=True)
    a.add_argument("--out", required=True)
    a.add_argument("--min-ratio", type=float, default=0.92)
    o = a.parse_args()
    con = K.open_ro(o.db)
    texts = {K.norm_url(u): t for u, t in con.execute("select url, text from page_text")}
    folded = {}
    answers = {}
    for path in sorted(glob.glob(os.path.join(o.answers, "*.jsonl"))):
        for line in open(path, encoding="utf-8", errors="ignore"):
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            if r.get("qid"):
                answers[r["qid"]] = r
    stats = Counter()
    with open(o.out, "w", encoding="utf-8") as out:
        for q in K.read_jsonl(o.questions):
            r = answers.get(q["qid"])
            rec = {"qid": q["qid"], "question": q["question"], "route": q.get("route"), "priority": q.get("priority")}
            if not r:
                rec["status"] = "missing" if q.get("route") == "official-search" else "not_asked"
                stats[rec["status"]] += 1
                out.write(json.dumps(rec, ensure_ascii=False) + "\n")
                continue
            ev = []
            for e in r.get("ev") or []:
                key = K.norm_url(e.get("u", ""))
                if key not in folded:
                    folded[key] = K.fold(texts.get(key, ""))
                res, score = verify(folded[key], e.get("q", ""), o.min_ratio) if folded[key] else ("no", 0.0)
                ev.append({"url": e.get("u"), "quote": e.get("q"), "verified": res})
            status = r.get("s", "not_found")
            if status in ("answered", "partial") and not any(e["verified"] != "no" for e in ev):
                status = "unverified"
            rec.update({"status": status, "answer": r.get("a"), "evidence": ev, "gaps": r.get("x")})
            stats[status] += 1
            out.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print("qa_post:", dict(stats))


if __name__ == "__main__":
    main()
