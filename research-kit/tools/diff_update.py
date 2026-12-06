#!/usr/bin/env python3
"""What changed since the last crawl, and which knowledge-base sections it touches.

  python3 diff_update.py --db corpus.sqlite                     # latest run vs previous run
  python3 diff_update.py --db corpus.sqlite --runs 3 5          # compare two given runs
  python3 diff_update.py --db corpus.sqlite --kb kb.sqlite --modules DIR --out affected.md
Statuses: new, changed (content hash differs), unchanged, failed (error / HTTP >= 400
except 404/410), gone (404/410, or in the previous run but missing from the latest;
a smaller --limit in the latest crawl therefore shows up as 'gone').
With --kb and --modules: changed/gone URLs -> kb sources (url) -> facts (facts.src holds
sid values such as S12, matched on topic+lane) -> module sections whose 'Sources:' line
cites those facts (ranges like official#F5-F9 are expanded). Writes a Markdown report.
Use --statuses to widen the mapping (default changed,gone).
"""
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
# tools/select.py must never shadow the stdlib "select": load stdlib first, then add tools/ last.
sys.path[:] = [p for p in sys.path if os.path.abspath(p or os.getcwd()) != _HERE]
import selectors  # noqa: E402,F401
sys.path.append(_HERE)

import argparse
import glob
import re

import kitlib as K  # noqa: E402


def pick_runs(con, runs):
    if runs:
        return runs[0], runs[1]
    ids = [r[0] for r in con.execute("select run_id from runs where finished is not null order by run_id")]
    if not ids:
        raise SystemExit("no finished runs in this corpus")
    return (ids[-2] if len(ids) > 1 else None), ids[-1]


def run_rows(con, run_id):
    if run_id is None:
        return {}
    return {u: (st, ch, h, err) for u, st, ch, h, err in con.execute(
        "select url, http_status, change, content_hash, error from page_runs where run_id=?", (run_id,))}


def classify(con, prev_id, last_id):
    prev, last = run_rows(con, prev_id), run_rows(con, last_id)
    res = {k: [] for k in ("new", "changed", "unchanged", "failed", "gone")}
    for u, (st, ch, h, err) in sorted(last.items()):
        if ch in ("gone", "failed"):
            res[ch].append(u)
            continue
        p = prev.get(u)
        if not p or not p[2]:
            res["new"].append(u)
        elif p[2] != h:
            res["changed"].append(u)
        else:
            res["unchanged"].append(u)
    for u, (st, ch, h, err) in sorted(prev.items()):
        if u not in last and h:
            res["gone"].append(u)
    return res


def map_to_facts(kb, urls):
    """urls -> {url: {"sources": [(topic, lane, sid)], "facts": {(topic, lane, fid)}}}"""
    by_key = {}
    for t, l, sid, url in kb.execute("select topic, lane, sid, url from sources"):
        if url:
            by_key.setdefault(K.norm_url(url), []).append((t or "", l or "", sid))
    facts_by_sid = {}
    for t, l, fid, src in kb.execute("select topic, lane, fid, src from facts"):
        for sid in re.findall(r"S\d+", src or ""):
            facts_by_sid.setdefault((t or "", l or "", sid), set()).add((t or "", l or "", fid))
    out = {}
    for u in urls:
        srcs = by_key.get(K.norm_url(u), [])
        fs = set()
        for s in srcs:
            fs |= facts_by_sid.get(s, set())
        out[u] = {"sources": srcs, "facts": fs}
    return out


def affected_sections(modules_dir, index, fact_set):
    """[(module, heading, sources_line_no, sorted fids hit)] for sections citing any fact in fact_set."""
    hits = []
    for path in sorted(glob.glob(os.path.join(modules_dir, "*.md"))):
        for b in K.module_blocks(path):
            if b["sources"] is None:
                continue
            cited = index.resolve(K.parse_sources(b["sources"]))
            both = cited & fact_set
            if both:
                hits.append((os.path.basename(path), b["heading"], b["sources_line"], sorted(both), len(cited)))
    return hits


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--db", required=True, help="corpus.sqlite from crawl.py (read-only)")
    ap.add_argument("--runs", nargs=2, type=int, metavar=("PREV", "LATEST"), help="compare these run ids")
    ap.add_argument("--kb", help="kb.sqlite (read-only) for the fact/section mapping")
    ap.add_argument("--modules", help="folder with module .md files (with 'Sources:' lines)")
    ap.add_argument("--statuses", default="changed,gone", help="statuses mapped to facts (default changed,gone)")
    ap.add_argument("--out", help="write the Markdown report here (default stdout)")
    a = ap.parse_args(argv)
    con = K.open_ro(a.db)
    prev_id, last_id = pick_runs(con, a.runs)
    res = classify(con, prev_id, last_id)
    L = ["# Crawl diff: run %s vs run %s" % (last_id, prev_id if prev_id is not None else "(none)"), "",
         "new %d | changed %d | unchanged %d | failed %d | gone %d" % tuple(
             len(res[k]) for k in ("new", "changed", "unchanged", "failed", "gone")), ""]
    for k in ("new", "changed", "failed", "gone"):
        if res[k]:
            L.append("## %s (%d)" % (k, len(res[k])))
            L += ["- " + u for u in res[k]]
            L.append("")
    if a.kb:
        if not a.modules:
            return K.die("--kb needs --modules")
        kb = K.open_ro(a.kb)
        want = {s.strip() for s in a.statuses.split(",")}
        urls = [u for k in want if k in res for u in res[k]]
        mapping = map_to_facts(kb, urls)
        index = K.LaneIndex(K.load_facts(kb_path=a.kb))
        all_facts = set()
        L.append("# Affected sections (statuses: %s)" % ", ".join(sorted(want)))
        L.append("")
        unmapped = []
        for u in urls:
            m = mapping[u]
            if not m["sources"]:
                unmapped.append(u)
                continue
            all_facts |= m["facts"]
            status = next(k for k in want if u in res.get(k, ()))
            L.append("### %s (%s)" % (u, status))
            L.append("- kb sources: %s" % ", ".join("%s %s#%s" % s for s in m["sources"]))
            L.append("- facts (%d): %s" % (len(m["facts"]), ", ".join(
                "%s %s#%s" % f for f in sorted(m["facts"])[:40]) + (" ..." if len(m["facts"]) > 40 else "")))
            L.append("")
        hits = affected_sections(a.modules, index, all_facts) if all_facts else []
        L.append("## Module sections to re-check (%d)" % len(hits))
        L.append("")
        if hits:
            L.append("| module | section | Sources line | affected facts (of cited) |")
            L.append("|---|---|---|---|")
            for mod, head, ln, fs, ncited in hits:
                L.append("| %s | %s | %d | %s (%d of %d) |" % (
                    mod, head.replace("|", "/"), ln,
                    ", ".join("%s#%s" % (l, f) for _t, l, f in fs[:12]) + (" ..." if len(fs) > 12 else ""),
                    len(fs), ncited))
        cited_any = set()
        if all_facts:
            for path in glob.glob(os.path.join(a.modules, "*.md")):
                for b in K.module_blocks(path):
                    if b["sources"] is not None:
                        cited_any |= index.resolve(K.parse_sources(b["sources"]))
        orphan = all_facts - cited_any
        L.append("")
        L.append("## Affected facts not cited by any module section: %d" % len(orphan))
        L += ["- %s %s#%s" % f for f in sorted(orphan)[:60]]
        if unmapped:
            L.append("")
            L.append("## URLs with no kb source row (%d)" % len(unmapped))
            L += ["- " + u for u in unmapped]
    text = "\n".join(L) + "\n"
    if a.out:
        with open(a.out, "w", encoding="utf-8") as fh:
            fh.write(text)
        print("wrote %s: new %d, changed %d, unchanged %d, failed %d, gone %d" % (
            a.out, *(len(res[k]) for k in ("new", "changed", "unchanged", "failed", "gone"))))
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
