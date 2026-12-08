#!/usr/bin/env python3
"""Compare the checked fact sets of several extractors on the same pilot pages (no model tokens).

  python3 research-kit/tools/compare_facts.py NAME=PATH [NAME=PATH ...] [--ref REF.tsv] [--sample N] [--pages URLS.txt]

PATH is a `wave.py post` facts folder (it holds kept.jsonl, and usually dup, low and rejected) or one
JSON Lines file of facts. Each fact needs `url` and `claim`; `quote` and `kind` are used when present.
Four measures, weakest first:
1. Pool share. Two facts are "the same" when they come from the same URL and their quotes share at
   least 60% of the shorter quote's content words. An extractor that bundles several facts into one
   long quote scores low here, so never judge on this alone.
2. Numbers. Share of the pooled distinct numbers that the extractor's quotes contain (breadth check).
3. Reference (--ref): the recall figure for the pilot gate. Lines of
   page key <TAB> regex over claim and quote <TAB> what the fact is   (# starts a comment).
   A reference fact is found when one fact whose URL contains the page key matches the regex.
   Misses are listed. Write the list before the candidate runs, so the test is out of sample.
4. Quotes verified (folders only): kept + dup + low over kept + dup + low + rejected, from the
   files `wave.py post` wrote. This is the quote figure for the pilot gate.
--pages keeps only facts whose URL is in the list (one URL per line). Input files are data: parsed,
never executed. Prints counts; --sample N also prints up to N claims per page that only one
extractor found (for a human check).
"""
import os
import sys

# tools/select.py must never shadow the stdlib "select": drop this folder from the import path.
_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:] = [p for p in sys.path if os.path.abspath(p or os.getcwd()) != _HERE]
import argparse  # noqa: E402
import collections  # noqa: E402
import json  # noqa: E402
import re  # noqa: E402

POST_FILES = ("kept", "dup", "low", "rejected")


def toks(s):
    return re.findall(r"[0-9]+(?:[.,][0-9]+)*%?|[^\W\d_]{3,}", s.lower())


def nums(s):
    return {t.rstrip("%").replace(",", ".") for t in re.findall(r"[0-9]+(?:[.,][0-9]+)*%?", s) if len(t.strip("%")) >= 2}


def read_jsonl(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as fh:
        return [json.loads(ln) for ln in fh if ln.strip()]


def norm(u):
    return re.sub(r"^https?://(www\.)?", "", u.strip()).rstrip("/")


def label(u):
    """Short page label for the table: the last two parts of the address."""
    return "/".join(norm(u).split("/")[-2:])[:60]


def load_set(path, pages=None):
    """Return (facts, quote counts or None). Facts are kept facts only."""
    counts = None
    if os.path.isdir(path):
        rows = read_jsonl(os.path.join(path, "kept.jsonl"))
        counts = {k: sum(1 for r in read_jsonl(os.path.join(path, k + ".jsonl"))
                         if pages is None or norm(r.get("url", "")) in pages) for k in POST_FILES}
    else:
        rows = read_jsonl(path)
    out = []
    for r in rows:
        if "url" not in r or "claim" not in r:
            continue
        if pages is not None and norm(r["url"]) not in pages:
            continue
        q = r.get("quote") or r["claim"]
        r["_q"], r["_t"], r["_n"], r["_w"] = q, collections.Counter(toks(q)), nums(q), len(q.split())
        out.append(r)
    return out, counts


def same(a, b):
    inter = sum((a["_t"] & b["_t"]).values())
    return inter >= 0.6 * min(sum(a["_t"].values()), sum(b["_t"].values())) and inter >= 4


def read_ref(path):
    items = []
    with open(path, encoding="utf-8") as fh:
        for ln in fh:
            if not ln.strip() or ln.startswith("#"):
                continue
            parts = ln.rstrip("\n").split("\t")
            if len(parts) < 3:
                sys.exit("reference line needs 3 tab-separated fields: " + ln[:80])
            items.append((parts[0], re.compile(parts[1], re.I), parts[2]))
    return items


def ref_recall(facts, items):
    miss = [(page, what) for page, rx, what in items
            if not any(page in r["url"] and rx.search(r["claim"] + " || " + r["_q"]) for r in facts)]
    return len(items) - len(miss), miss


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("sets", nargs="+", help="NAME=PATH (a wave.py post facts folder or a .jsonl file)")
    ap.add_argument("--ref", help="reference list of high-value facts (TSV)")
    ap.add_argument("--sample", type=int, default=0, help="print up to N one-extractor-only claims per page")
    ap.add_argument("--pages", help="keep only facts from these URLs (one per line)")
    o = ap.parse_args(argv)
    sets = []
    for s in o.sets:
        if "=" not in s:
            ap.error("each set is NAME=PATH: " + s)
        sets.append(s.split("=", 1))
    pages = None
    if o.pages:
        with open(o.pages, encoding="utf-8") as fh:
            pages = {norm(u) for u in fh if u.strip() and not u.startswith("#")}
    facts, counts = {}, {}
    for name, path in sets:
        facts[name], counts[name] = load_set(path, pages)
    names = [n for n, _ in sets]
    urls = sorted({r["url"] for rows in facts.values() for r in rows})
    tot = collections.Counter()
    only = collections.defaultdict(list)
    print("page | " + " | ".join("%s: facts, %% of pool, %% of numbers" % n for n in names) + " | pool facts, pool numbers")
    for u in urls:
        pool = []
        for n in names:
            for r in (x for x in facts[n] if x["url"] == u):
                for c in pool:
                    if any(same(r, y) for ys in c.values() for y in ys):
                        c.setdefault(n, []).append(r)
                        break
                else:
                    pool.append({n: [r]})
        allnum = set().union(*[r["_n"] for n in names for r in facts[n] if r["url"] == u])
        cells = []
        for n in names:
            mine = [r for r in facts[n] if r["url"] == u]
            inpool = sum(1 for c in pool if n in c)
            mynum = set().union(*[r["_n"] for r in mine])
            cells.append("%d, %d%%, %d%%" % (len(mine), round(100 * inpool / max(1, len(pool))),
                                             round(100 * len(mynum) / max(1, len(allnum)))))
            tot[n, "facts"] += len(mine)
            tot[n, "inpool"] += inpool
            tot[n, "num"] += len(mynum)
            for c in pool:
                if list(c) == [n]:
                    only[u, n].append(c[n][0])
        tot["pool"] += len(pool)
        tot["allnum"] += len(allnum)
        print(label(u), "|", " | ".join(cells), "|", len(pool), len(allnum))
    print("ALL |", " | ".join("%d, %d%%, %d%%" % (tot[n, "facts"], round(100 * tot[n, "inpool"] / max(1, tot["pool"])),
                                                   round(100 * tot[n, "num"] / max(1, tot["allnum"]))) for n in names),
          "|", tot["pool"], tot["allnum"])
    for n in names:
        w = [r["_w"] for r in facts[n]]
        line = "%s | quotes outside 8-40 words: %d of %d" % (n, sum(1 for x in w if x < 8 or x > 40), len(w))
        c = counts[n]
        if c:
            ok = c["kept"] + c["dup"] + c["low"]
            line += " | quotes verified: %d of %d (%.1f%%)" % (ok, ok + c["rejected"], 100 * ok / max(1, ok + c["rejected"]))
        print(line)
    if o.sample:
        for (u, n), rows in sorted(only.items()):
            print("\n## only", n, "|", label(u), "|", len(rows), "facts")
            step = max(1, len(rows) // o.sample)
            for r in rows[::step][:o.sample]:
                print("-", r.get("kind", "?"), "|", r["claim"][:170])
    if o.ref:
        items = read_ref(o.ref)
        print("\nreference: %d high-value facts | %s" % (len(items), o.ref))
        for n in names:
            hit, miss = ref_recall(facts[n], items)
            print("%s | found %d of %d (%d%%)" % (n, hit, len(items), round(100 * hit / max(1, len(items)))))
            for page, what in miss:
                print("   missed: %s: %s" % (page, what))
    return 0


if __name__ == "__main__":
    sys.exit(main())
