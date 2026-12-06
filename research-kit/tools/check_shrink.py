#!/usr/bin/env python3
"""Find pages whose stored text shrank after a re-fetch (no model tokens).

  python3 check_shrink.py RESEARCH_DIR [--manifest batches/manifest.json] [--db corpus/corpus.sqlite] [--ratio 0.5]

A forced re-fetch can store a temporary error page ("article ... failed to load") over
good text. Batch files keep the text that was extracted, so a page whose stored text
is now under --ratio of its batch text is listed (and saved to corpus/shrunk-after-refetch.json).
Re-fetch those URLs with crawl.py --force; if they recover, re-post their batches.
"""
import argparse, collections, json, os, re, sqlite3, sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import kitlib as K  # noqa: E402

a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument("root")
a.add_argument("--manifest", default="batches/manifest.json")
a.add_argument("--db", default="corpus/corpus.sqlite")
a.add_argument("--ratio", type=float, default=0.5)
o = a.parse_args()
man = json.load(open(os.path.join(o.root, o.manifest)))
bdir = os.path.dirname(os.path.join(o.root, o.manifest))
size = collections.Counter()
for b in man["batches"]:
    txt = open(os.path.join(bdir, b["id"] + ".md"), encoding="utf-8").read()
    parts = re.split(r"^=== PAGE \d+: (\S+)\s*$", txt, flags=re.M)
    for i in range(1, len(parts), 2):
        size[K.norm_url(parts[i])] += len(parts[i + 1])
con = sqlite3.connect(os.path.join(o.root, o.db))
db = {K.norm_url(u): (u, c or 0) for u, c in con.execute("select url, chars from pages")}
rows = [(db[k][0], n, db[k][1]) for k, n in size.items() if k in db and n > 1000 and db[k][1] < o.ratio * n]
print(f"{len(size)} pages in batches; {len(rows)} now hold under {o.ratio:.0%} of their batch text")
for u, n, c in sorted(rows, key=lambda r: -r[1]):
    print(f"  {c:>7} < {n:>7}  {u}")
json.dump([r[0] for r in rows], open(os.path.join(o.root, "corpus", "shrunk-after-refetch.json"), "w"), indent=1)
