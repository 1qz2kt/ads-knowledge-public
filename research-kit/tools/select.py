#!/usr/bin/env python3
"""Pick the few passages an agent should read from a corpus.sqlite.

  python3 select.py --db corpus.sqlite "prompt cache"                 # FTS5 query
  python3 select.py --db corpus.sqlite --checklist items.txt          # one query per line
  python3 select.py --db corpus.sqlite --full https://site/page       # one page's full text
Ranking = bm25 (heading weighted x2) x (1 + signal boost). The boost rewards
passages with numbers, %, currency, dates, versions and limit words (must,
cannot, at least, up to, limit, default, required, deprecated ...), capped at +75%.
Output is compact Markdown: url, heading, passage; total text capped by --max-chars.
Queries use SQLite FTS5 syntax (AND by default, OR, "phrases", prefix*). If a query
returns nothing, it is retried as an OR of its words (disable with --strict).
"""
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
# tools/select.py must never shadow the stdlib 'select': load stdlib first, then add tools/ last.
sys.path[:] = [p for p in sys.path if os.path.abspath(p or os.getcwd()) != _HERE]
import selectors  # noqa: E402,F401
sys.path.append(_HERE)

import argparse
import json
import re
import sqlite3
import sys

import kitlib as K  # noqa: E402


def or_query(q):
    words = re.findall(r"\w+", q, re.UNICODE)
    return " OR ".join('"%s"' % w for w in words)


def run_query(con, q, limit, include_stubs, url_like, strict):
    sql = ("select p.url, p.seq, p.heading, p.text, bm25(passages_fts, 2.0, 1.0) as b "
           "from passages_fts join passages p on p.rowid = passages_fts.rowid "
           "join pages g on g.url = p.url where passages_fts match ? %s %s order by b limit ?")
    extra = "" if include_stubs else "and g.is_stub = 0"
    like = "and p.url like ?" if url_like else ""
    for query in ([q] if strict else [q, or_query(q)]):
        if not query:
            continue
        params = [query] + ([("%" + url_like + "%")] if url_like else []) + [limit]
        try:
            rows = con.execute(sql % (extra, like), params).fetchall()
        except sqlite3.OperationalError:
            rows = []
        if rows:
            return rows
    return []


def select(con, queries, per_url, max_chars, top, include_stubs, url_like, strict):
    best = {}
    for q in queries:
        for url, seq, heading, text, b in run_query(con, q, 200, include_stubs, url_like, strict):
            score = (-b) * (1 + K.signal_boost(text))
            key = (url, seq)
            rec = best.get(key)
            if rec is None:
                best[key] = {"url": url, "seq": seq, "heading": heading, "text": text, "score": score,
                             "queries": [q]}
            else:
                rec["score"] = max(rec["score"], score) + 0.1 * min(rec["score"], score)  # multi-query hit
                if q not in rec["queries"]:
                    rec["queries"].append(q)
    ranked = sorted(best.values(), key=lambda r: -r["score"])
    seen_per_url, picked, used, omitted = {}, [], 0, 0
    for r in ranked:
        if seen_per_url.get(r["url"], 0) >= per_url:
            continue
        if (top and len(picked) >= top) or (max_chars and used + len(r["text"]) > max_chars and picked):
            omitted += 1
            continue
        seen_per_url[r["url"]] = seen_per_url.get(r["url"], 0) + 1
        picked.append(r)
        used += len(r["text"])
    order = {}
    for r in picked:
        order.setdefault(r["url"], r["score"])
    picked.sort(key=lambda r: (-order[r["url"]], r["url"], r["seq"]))
    return picked, omitted, used


def render(picked, omitted, used, queries, titles):
    n_urls = len({r["url"] for r in picked})
    hits = {q: 0 for q in queries}
    for r in picked:
        for q in r["queries"]:
            hits[q] += 1
    lines = ["<!-- %d passages, %d chars, %d pages%s -->" % (
        len(picked), used, n_urls, ", %d more omitted by caps" % omitted if omitted else "")]
    if len(queries) > 1:
        miss = [q for q in queries if not hits[q]]
        lines.append("<!-- checklist: %d/%d items hit%s -->" % (
            len(queries) - len(miss), len(queries), "; no hit: " + "; ".join(miss) if miss else ""))
    cur = None
    for r in picked:
        if r["url"] != cur:
            cur = r["url"]
            t = titles.get(cur, "")
            lines.append("\n## %s%s" % (cur, " (%s)" % t if t else ""))
        lines.append("### %s\n%s" % (r["heading"] or "(top)", r["text"]))
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("query", nargs="?", help="FTS5 query")
    ap.add_argument("--db", required=True, help="corpus.sqlite built by crawl.py (opened read-only)")
    ap.add_argument("--checklist", help="file with one query per line ('#' comments ignored)")
    ap.add_argument("--full", metavar="URL", help="print this page's full text and exit")
    ap.add_argument("--per-url", type=int, default=3, help="top-K passages per URL (default 3)")
    ap.add_argument("--top", type=int, default=0, help="at most N passages overall (0 = no limit)")
    ap.add_argument("--max-chars", type=int, default=12000, help="cap on total passage characters (default 12000)")
    ap.add_argument("--url-like", help="only URLs containing this text")
    ap.add_argument("--include-stubs", action="store_true", help="also search JavaScript-shell stub pages")
    ap.add_argument("--strict", action="store_true", help="no OR fallback when a query returns nothing")
    ap.add_argument("--json", action="store_true", help="write JSONL instead of Markdown")
    ap.add_argument("--out", help="write output to this file instead of stdout")
    a = ap.parse_args(argv)
    con = K.open_ro(a.db)
    out = open(a.out, "w", encoding="utf-8") if a.out else sys.stdout
    try:
        if a.full:
            key = K.norm_url(a.full)
            for url, text in con.execute("select url, text from page_text"):
                if url == a.full or K.norm_url(url) == key:
                    out.write(text + "\n")
                    return 0
            return K.die("url not in corpus: %s" % a.full)
        queries = []
        if a.query:
            queries.append(a.query)
        if a.checklist:
            with open(a.checklist, encoding="utf-8") as fh:
                queries += [ln.strip() for ln in fh if ln.strip() and not ln.lstrip().startswith("#")]
        if not queries:
            return K.die("give a query or --checklist")
        picked, omitted, used = select(con, queries, a.per_url, a.max_chars, a.top, a.include_stubs, a.url_like,
                                       a.strict)
        if a.json:
            for r in picked:
                out.write(json.dumps({k: r[k] for k in ("url", "seq", "heading", "score", "queries", "text")},
                                     ensure_ascii=False) + "\n")
        else:
            titles = dict(con.execute("select url, title from pages"))
            out.write(render(picked, omitted, used, queries, titles))
        return 0
    finally:
        if a.out:
            out.close()


if __name__ == "__main__":
    sys.exit(main())
