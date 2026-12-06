#!/usr/bin/env python3
"""Digest of a platform's facts by topic: counts, kinds and source pages with fact counts (no model tokens).

  python3 fact_digest.py --facts all-facts.jsonl --topics topics.md --out digest.md [--db corpus.sqlite ...] [--only T20,T21] [--exclude-src v1] [--top 40]
Page titles come from the pages tables of the given corpus databases; otherwise the URL is shown.
"""
import argparse
import collections
import json
import re
import sqlite3


def main():
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("--facts", required=True)
    a.add_argument("--topics", required=True)
    a.add_argument("--out", required=True)
    a.add_argument("--db", action="append", default=[])
    a.add_argument("--only")
    a.add_argument("--exclude-src", action="append", default=[])
    a.add_argument("--top", type=int, default=40)
    a.add_argument("--platform", default="")
    o = a.parse_args()
    names = {}
    for line in open(o.topics, encoding="utf-8"):
        m = re.match(r"^\|\s*([A-Z]\d{2})\s*\|\s*([^|]+)\|\s*([^|]+)\|", line)
        if m:
            names[m.group(1)] = (m.group(2).strip(), m.group(3).strip())
    titles = {}
    for d in o.db:
        try:
            for u, t in sqlite3.connect(d).execute("select url, title from pages"):
                if t:
                    titles.setdefault(u, t)
        except sqlite3.Error:
            pass
    only = set(o.only.split(",")) if o.only else None
    by = collections.defaultdict(list)
    for l in open(o.facts, encoding="utf-8"):
        f = json.loads(l)
        if f.get("src_file") in o.exclude_src:
            continue
        t = f.get("topic", "")
        if only and t not in only:
            continue
        by[t].append(f)
    L = [f"# {o.platform} fact digest by topic (source pages, with fact counts)", ""]
    for t in sorted(by):
        fs = by[t]
        nm, mod = names.get(t, ("", ""))
        kinds = collections.Counter(f.get("kind", "") for f in fs).most_common(6)
        tiers = collections.Counter(f.get("tier", "") for f in fs).most_common()
        L.append(f"## {t} {nm} -> module {mod}")
        L.append(f"facts: {len(fs)}; tiers: " + ", ".join(f"{k} {v}" for k, v in tiers) + "; kinds: " + ", ".join(f"{k} {v}" for k, v in kinds))
        pages = collections.Counter(f.get("url", "") for f in fs)
        for u, n in pages.most_common(o.top):
            L.append(f"- {titles.get(u, u)[:110]} ({n})")
        if len(pages) > o.top:
            L.append(f"- … {len(pages) - o.top} more pages ({sum(n for _u, n in pages.most_common()[o.top:])} facts)")
        L.append("")
    open(o.out, "w", encoding="utf-8").write("\n".join(L))
    print(f"fact_digest: {sum(len(v) for v in by.values())} facts in {len(by)} topics -> {o.out}")


if __name__ == "__main__":
    main()
