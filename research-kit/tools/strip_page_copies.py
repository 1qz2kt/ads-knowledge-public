#!/usr/bin/env python3
"""Remove word-for-word page copies made by a browser agent, keeping the facts (no model tokens).

  python3 strip_page_copies.py --corpus DIR [--pages PAGES_DIR] [--dry-run]

DIR holds corpus.sqlite, batches/ and facts/ (kept/low/dup/rejected .jsonl, as wave.py
post writes them). For every page, the stored text is replaced by one line per fact:
the claim in our own words and its short quote, so quote checks and FTS search still work; the passage index is
rebuilt from those quotes; batch .md files (page text cut into passages) are deleted,
manifest.json stays; *.txt page files in PAGES_DIR are deleted. Facts, URLs, titles
and links.jsonl are kept. Run only after the facts are posted.
"""
import argparse
import glob
import json
import os
import sqlite3
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import crawl  # noqa: E402


def quotes_by_url(facts_dir):
    out = {}
    for path in glob.glob(os.path.join(facts_dir, "*.jsonl")):
        for line in open(path, encoding="utf-8", errors="replace"):
            try:
                d = json.loads(line)
            except json.JSONDecodeError:
                continue
            q, u = d.get("quote") or d.get("q"), d.get("url")
            c = d.get("claim") or d.get("c") or ""
            if q and u:
                out.setdefault(u, []).append(f'{c} ("{q}")' if c else q)
    return out


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--corpus", required=True)
    a.add_argument("--pages")
    a.add_argument("--dry-run", action="store_true")
    o = a.parse_args()
    dbp = os.path.join(o.corpus, "corpus.sqlite")
    q = quotes_by_url(os.path.join(o.corpus, "facts"))
    db = sqlite3.connect(dbp)
    urls = [r[0] for r in db.execute("select url from page_text")]
    tables = {r[0] for r in db.execute("select name from sqlite_master where type in ('table','view')")}
    md = [p for p in glob.glob(os.path.join(o.corpus, "batches", "*.md"))]
    txt = glob.glob(os.path.join(o.pages, "*.txt")) if o.pages else []
    print(f"{len(urls)} pages in db, {sum(1 for u in urls if u in q)} with facts; {len(md)} batch files; {len(txt)} page files")
    if o.dry_run:
        return
    has_index = "passages" in tables
    if has_index:
        db.execute("delete from passages")
        if "passages_fts" in tables:
            db.execute("delete from passages_fts")
    for u in urls:
        text = "\n".join(dict.fromkeys(q.get(u, []))) + "\n"
        if has_index:
            db.execute("delete from page_text where url=?", (u,))
            crawl.store_text(db, u, text)
        else:
            db.execute("update page_text set text=? where url=?", (text, u))
        db.execute("update pages set chars=? where url=?", (len(text), u))
    db.commit()
    db.execute("vacuum")
    db.close()
    for p in md + txt:
        os.remove(p)
    print(f"stripped: {len(urls)} pages now hold quotes only; removed {len(md)} batch files and {len(txt)} page files")


if __name__ == "__main__":
    main()
