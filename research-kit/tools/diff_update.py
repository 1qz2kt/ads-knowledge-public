#!/usr/bin/env python3
"""What changed since the last crawl, and which knowledge-base sections it touches.

  python3 diff_update.py --db corpus.sqlite                     # latest run vs previous run
  python3 diff_update.py --db corpus.sqlite --runs 3 5          # compare two given runs
  python3 diff_update.py --db corpus.sqlite --kb kb.sqlite --modules DIR --out affected.md
  python3 diff_update.py --db corpus.sqlite --facts meta/research/facts.jsonl --modules meta --out affected.md
Statuses: new, changed (content hash differs), unchanged, failed (error / HTTP >= 400
except 404/410), gone (404/410, or in the previous run but missing from the latest;
a smaller --limit in the latest crawl therefore shows up as 'gone').
With --kb and --modules (internal database, drafts citing 'T04 official#F5-F9'): changed/gone
URLs -> kb sources (url) -> facts (facts.src holds sid values such as S12, matched on topic+lane)
-> module sections whose 'Sources:' line cites those facts (ranges are expanded).
With --facts and --modules (published knowledge, no kb.sqlite; modules cite 'Sources: F1–F5, F10'):
changed/gone URLs -> facts whose url is that page (a url field may list several, split on ';')
-> module sections whose Sources numbers map to those facts through source-maps/<module>.json
(--source-maps, default: the source-maps folder beside facts.jsonl).
Writes a Markdown report. Use --statuses to widen the mapping (default changed,gone).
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


def _has_file_column(kb, table):
    return any(r[1] == "file" for r in kb.execute("pragma table_info(%s)" % table))


def map_to_facts(kb, urls):
    """urls -> {url: {"sources": [(topic, lane, sid)], "facts": {(topic, lane, fid)}}}

    A source number (S12) only means something inside its own file, so sources and the facts that
    cite them are joined on (topic, file, source number), never on topic or lane alone.
    """
    src_file = "file" if _has_file_column(kb, "sources") else "lane"
    fact_file = "file" if _has_file_column(kb, "facts") else "lane"
    by_key = {}
    for t, l, sid, url, f in kb.execute("select topic, lane, sid, url, %s from sources" % src_file):
        if url:
            by_key.setdefault(K.norm_url(url), []).append((t or "", l or "", sid, K.source_key(t, f, sid)))
    facts_by_sid = {}
    for t, l, fid, src, f in kb.execute("select topic, lane, fid, src, %s from facts" % fact_file):
        for sid in re.findall(r"S\d+", src or ""):
            facts_by_sid.setdefault(K.source_key(t, f, sid), set()).add((t or "", l or "", fid))
    out = {}
    for u in urls:
        srcs = by_key.get(K.norm_url(u), [])
        fs = set()
        for s in srcs:
            fs |= facts_by_sid.get(s[3], set())
        out[u] = {"sources": [s[:3] for s in srcs], "facts": fs}
    return out


def map_published(fact_rows, urls):
    """urls -> {url: {"sources": [], "facts": {(topic, lane, fid)}}} from published facts (their url field)."""
    by_url = {}
    for r in fact_rows:
        for u in r["url"].split(";"):
            if u.strip():
                by_url.setdefault(K.norm_url(u), set()).add((r["topic"], r["lane"], r["fid"]))
    return {u: {"sources": [], "facts": by_url.get(K.norm_url(u), set())} for u in urls}


def cited_blocks(modules_dir, index):
    """[(module file, heading, Sources line no, cited keys)] for every cited block of every module."""
    out = []
    for path in sorted(glob.glob(os.path.join(modules_dir, "*.md"))):
        for b in K.module_blocks(path):
            if b["sources"] is not None:
                out.append((os.path.basename(path), b["heading"], b["sources_line"], index.cite(path, b["sources"])[0]))
    return out


def affected_sections(modules_dir, index, fact_set, blocks=None):
    """[(module, heading, sources_line_no, sorted keys hit, number cited)] for sections citing any fact in fact_set."""
    hits = []
    for mod, head, line, cited in (cited_blocks(modules_dir, index) if blocks is None else blocks):
        both = cited & fact_set
        if both:
            hits.append((mod, head, line, sorted(both), len(cited)))
    return hits


def _natural(s):
    return [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", s)]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--db", required=True, help="corpus.sqlite from crawl.py (read-only)")
    ap.add_argument("--runs", nargs=2, type=int, metavar=("PREV", "LATEST"), help="compare these run ids")
    data = ap.add_mutually_exclusive_group()
    data.add_argument("--kb", help="kb.sqlite (read-only) for the fact/section mapping (internal drafts)")
    data.add_argument("--facts", help="published <platform>/research/facts.jsonl for the mapping (no kb.sqlite)")
    ap.add_argument("--source-maps", help="with --facts: folder of <module>.json maps (default: source-maps/ beside it)")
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
    if a.source_maps and not a.facts:
        return K.die("--source-maps needs --facts")
    if a.kb or a.facts:
        if not a.modules:
            return K.die("--kb and --facts need --modules")
        want = {s.strip() for s in a.statuses.split(",")}
        urls = [u for k in want if k in res for u in res[k]]
        if a.kb:
            mapping = map_to_facts(K.open_ro(a.kb), urls)
            index = K.LaneIndex(K.load_facts(kb_path=a.kb))
            fact_str, sep = (lambda f: "%s %s#%s" % f), ", "
        else:
            facts, index = K.published_index(a.facts, a.source_maps)
            mapping = map_published(facts, urls)
            fact_str, sep = (lambda f: f[2]), "; "  # old Meta fact IDs hold commas: 'v1-T04-official-F16-S4, S5'
        all_facts = set()
        L.append("# Affected sections (statuses: %s)" % ", ".join(sorted(want)))
        L.append("")
        unmapped = []
        for u in urls:
            m = mapping[u]
            if not (m["sources"] or m["facts"]):
                unmapped.append(u)
                continue
            all_facts |= m["facts"]
            status = next(k for k in want if u in res.get(k, ()))
            L.append("### %s (%s)" % (u, status))
            if a.kb:
                L.append("- kb sources: %s" % ", ".join("%s %s#%s" % s for s in m["sources"]))
            L.append("- facts (%d): %s" % (len(m["facts"]), sep.join(
                fact_str(f) for f in sorted(m["facts"])[:40]) + (" ..." if len(m["facts"]) > 40 else "")))
            L.append("")
        blocks = cited_blocks(a.modules, index)
        hits = affected_sections(a.modules, index, all_facts, blocks) if all_facts else []
        L.append("## Module sections to re-check (%d)" % len(hits))
        L.append("")
        if hits:
            L.append("| module | section | Sources line | affected facts (of cited) |")
            L.append("|---|---|---|---|")
            for mod, head, ln, fs, ncited in hits:
                labels = sorted({index.label(mod, k) for k in fs}, key=_natural)
                L.append("| %s | %s | %d | %s (%d of %d) |" % (
                    mod, head.replace("|", "/"), ln,
                    ", ".join(labels[:12]) + (" ..." if len(labels) > 12 else ""), len(fs), ncited))
        cited_any = set()
        for _m, _h, _l, cited in blocks:
            cited_any |= cited
        orphan = all_facts - cited_any
        L.append("")
        L.append("## Affected facts not cited by any module section: %d" % len(orphan))
        L += ["- " + fact_str(f) for f in sorted(orphan)[:60]]
        L.append("")
        L.append(K.resolution_note(index))
        if index.lines and not index.resolved:
            print(K.resolution_note(index), file=sys.stderr)
        if unmapped:
            L.append("")
            L.append("## URLs with no %s (%d)" % ("kb source row" if a.kb else "fact", len(unmapped)))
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
