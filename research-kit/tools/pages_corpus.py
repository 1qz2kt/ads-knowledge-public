#!/usr/bin/env python3
"""Load page files saved by a browser agent into a corpus.sqlite (no model tokens).

  python3 pages_corpus.py --pages DIR --db corpus.sqlite [--links links.jsonl] [--run-id 1]

Each *.txt file starts with header lines "URL: ...", optional "FINAL: ..." and
"TITLE: ...", then an empty line, then the page text. An optional trailing
section that starts with a line "LINKS:" (one "<id> <title>" per line) is not
part of the page text; with --links those lines are written to a JSONL file
({"from", "id", "title"}) so new pages can be chosen from them.
Writes tables pages, page_text and the passage index in the crawl.py format, so make_batches.py,
verify_quotes.py and wave.py post work on the result. Re-running replaces
pages with the same URL.
"""
import argparse
import glob
import json
import os
import sqlite3
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import crawl  # noqa: E402  (same schema and passage index as the crawler)


def parse(path):
    raw = open(path, encoding="utf-8", errors="replace").read()
    head, _, body = raw.partition("\n\n")
    meta = {}
    for line in head.splitlines():
        k, _, v = line.partition(":")
        if k.strip().upper() in ("URL", "FINAL", "TITLE"):
            meta[k.strip().upper()] = v.strip()
    links = []
    idx = body.rfind("\nLINKS:\n")
    if idx >= 0:
        for line in body[idx + 8:].splitlines():
            pid, _, title = line.strip().partition(" ")
            if pid.isdigit() or pid.startswith("news/"):
                links.append((pid, title.strip()))
        body = body[:idx]
    return meta, body.strip() + "\n", links


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--pages", required=True)
    a.add_argument("--db", required=True)
    a.add_argument("--links")
    a.add_argument("--run-id", type=int, default=1)
    o = a.parse_args()
    db = sqlite3.connect(o.db)
    db.executescript(crawl.SCHEMA)
    n = skipped = 0
    out = open(o.links, "w", encoding="utf-8") if o.links else None
    for path in sorted(glob.glob(os.path.join(o.pages, "*.txt"))):
        meta, text, links = parse(path)
        url = meta.get("URL")
        if not url:
            skipped += 1
            continue
        db.execute("insert or replace into pages(url, final_url, status, title, chars, is_stub, run_id) values (?,?,?,?,?,?,?)",
                   (url, meta.get("FINAL", url), 200, meta.get("TITLE", ""), len(text), int(len(text) < 300), o.run_id))
        crawl.store_text(db, url, text)
        n += 1
        if out:
            for pid, title in links:
                out.write(json.dumps({"from": url, "id": pid, "title": title}, ensure_ascii=False) + "\n")
    db.commit()
    print(f"pages_corpus: {n} pages loaded, {skipped} files without a URL line")


if __name__ == "__main__":
    main()
