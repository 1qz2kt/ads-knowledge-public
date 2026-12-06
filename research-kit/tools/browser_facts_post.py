#!/usr/bin/env python3
"""Turn facts written by a browser agent (helpcentre-facts-brief.md) into wave.py input (no model tokens).

  python3 browser_facts_post.py --facts-dir pages-facts --topics topics.md --out DIR

Each input file is JSON Lines: a header {"url","final","title"}, fact lines in the
kb-extractor format (q, c, k, n, d, t, x), and optionally {"links": [...]}. The agent
already checked every quote on the live page, so no page text is kept: the corpus stores,
as each page's text, only the joined quotes (short excerpts), which lets wave.py post run
its usual quote check, de-duplication against seeds and id assignment.
Writes DIR/corpus.sqlite (pages, page_text), DIR/batches/bNNNN.md (one page each),
DIR/batches/manifest.json (topic per page = best FTS5 match of its claims against the
topics table), DIR/raw/bNNNN.jsonl (facts with "u": 1) and DIR/links.jsonl.
Then run: wave.py post --manifest DIR/batches/manifest.json --raw-dir DIR/raw
          --db DIR/corpus.sqlite --lane official --facts-dir DIR/facts --seed ...
"""
import argparse
import glob
import json
import os
import sqlite3
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location("mb", os.path.join(os.path.dirname(os.path.abspath(__file__)), "make_batches.py"))
_mb = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mb)


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--facts-dir", required=True)
    a.add_argument("--topics", required=True)
    a.add_argument("--out", required=True)
    a.add_argument("--read-date", help="drop a fact date equal to this (agents sometimes stamp the reading date)")
    a.add_argument("--max-quote-words", type=int, default=15,
                   help="cut longer quotes to their first N words (still an exact span of the page)")
    o = a.parse_args()
    topics = _mb.read_topics(o.topics)
    os.makedirs(os.path.join(o.out, "batches"), exist_ok=True)
    os.makedirs(os.path.join(o.out, "raw"), exist_ok=True)
    dbp = os.path.join(o.out, "corpus.sqlite")
    if os.path.exists(dbp):
        os.remove(dbp)
    db = sqlite3.connect(dbp)
    db.execute("create table pages(url text primary key, final_url text, status integer, title text, chars integer, is_stub integer default 0, run_id integer default 1)")
    db.execute("create table page_text(url text primary key, text text)")
    man = {"batches": [], "unassigned": [], "topics": [t[0] for t in topics]}
    links = open(os.path.join(o.out, "links.jsonl"), "w", encoding="utf-8")
    n = nf = 0
    for path in sorted(glob.glob(os.path.join(o.facts_dir, "*.jsonl"))):
        head, facts = None, []
        for line in open(path, encoding="utf-8", errors="replace"):
            line = line.strip()
            if not line:
                continue
            try:
                d = json.loads(line)
            except json.JSONDecodeError:
                continue
            if "url" in d and "q" not in d:
                head = d
            elif "links" in d:
                for item in d["links"]:
                    pid, _, title = str(item).partition(" ")
                    links.write(json.dumps({"from": (head or {}).get("url", ""), "id": pid, "title": title}, ensure_ascii=False) + "\n")
            elif d.get("q") and d.get("c"):
                if o.read_date and d.get("d") == o.read_date:
                    d.pop("d")
                w = d["q"].split()
                if o.max_quote_words and len(w) > o.max_quote_words:
                    d["q"] = " ".join(w[:o.max_quote_words])
                facts.append(d)
        if not head or not facts:
            continue
        n += 1
        bid = f"b{n:04d}"
        url = head["url"]
        text = "\n".join(f["q"] for f in facts) + "\n"
        db.execute("insert or replace into pages values (?,?,?,?,?,?,?)", (url, head.get("final", url), 200, head.get("title", ""), len(text), 0, 1))
        db.execute("insert or replace into page_text values (?,?)", (url, text))
        # topic: best bm25 of the page's claims against each topic query
        mem = sqlite3.connect(":memory:")
        mem.execute("create virtual table t using fts5(body)")
        mem.execute("insert into t(rowid, body) values (1, ?)", (" ".join(f["c"] for f in facts) + " " + head.get("title", ""),))
        best = None
        for tid, q in topics:
            try:
                r = mem.execute("select bm25(t) from t where t match ?", (q,)).fetchone()
            except sqlite3.OperationalError:
                r = None
            if r and (best is None or r[0] < best[1]):
                best = (tid, r[0])
        topic = best[0] if best else "T00"
        if not best:
            man["unassigned"].append(url)
        bf = os.path.join(o.out, "batches", bid + ".md")
        open(bf, "w", encoding="utf-8").write(f"=== PAGE 1: {url}\n{text}")
        man["batches"].append({"id": bid, "topic": topic, "rank": 1, "file": bf, "best_score": round(-best[1], 2) if best else 0, "pages": [url], "chars": len(text)})
        with open(os.path.join(o.out, "raw", bid + ".jsonl"), "w", encoding="utf-8") as w:
            for f in facts:
                f["u"] = 1
                w.write(json.dumps(f, ensure_ascii=False) + "\n")
        nf += len(facts)
    db.commit()
    json.dump(man, open(os.path.join(o.out, "batches", "manifest.json"), "w"), indent=1)
    print(f"browser_facts_post: {n} pages, {nf} facts, {len(man['unassigned'])} pages without a topic match (given T00)")


if __name__ == "__main__":
    main()
