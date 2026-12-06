#!/usr/bin/env python3
"""Build the evidence pack for a "15 — Sources and changelog" module.

Collects from one knowledge base:
  A. what was read: distinct sources and facts per lane and per site section, corpus fetch results;
  B. the official timeline: tier-M facts that describe a change or carry a date (2024 on), newest first;
  C. undated official change statements;
  D. extra sources given with --extra (for example API release notes read for this module);
  E. changes reported only by practitioners, videos or AI assistants;
  F. scheduled changes dated after --today;
  G. pages that could not be fetched (status, errors), grouped by site;
  H. contradictions between official pages that the consolidation judge marked "conflict" or "superseded";
  I. each module's "What is not known" section, as written now.

  python3 changelog_pack.py --kb "<P>/Google expert" --today 2026-12-06 --out pack.md

Writes a Markdown pack for the writer agent and a JSON copy (same name, .json) for checks.
"""
import argparse
import collections
import glob
import json
import os
import re
import sqlite3
import urllib.parse

MONTHS = "january february march april may june july august september october november december".split()
MON = {m: i + 1 for i, m in enumerate(MONTHS)}
MON.update({m[:3]: i + 1 for i, m in enumerate(MONTHS)})
RX_DATES = [
    (re.compile(r"\b(\d{4})-(\d{2})-(\d{2})\b"), lambda m: (int(m[1]), int(m[2]), int(m[3]))),
    (re.compile(r"\b([A-Z][a-z]{2,8})\.? (\d{1,2}),? (\d{4})\b"), lambda m: (int(m[3]), MON.get(m[1].lower()), int(m[2]))),
    (re.compile(r"\b(\d{1,2}) ([A-Z][a-z]{2,8}) (\d{4})\b"), lambda m: (int(m[3]), MON.get(m[2].lower()), int(m[1]))),
    (re.compile(r"\b([A-Z][a-z]{2,8}) (\d{4})\b"), lambda m: (int(m[2]), MON.get(m[1].lower()), 0)),
]
CHANGE = re.compile(r"\b(now|new|newly|launch\w*|roll\w* out|introduc\w*|remov\w*|replac\w*|no longer|deprecat\w*|sunset\w*|"
                    r"retir\w*|migrat\w*|starting|from (?:[A-Z][a-z]+ )?\d|beginning|will (?:be|stop|start|no)|renamed|upgrad\w*|"
                    r"discontinu\w*|phas\w* out|replaced)\b", re.I)


def topics_of(kb):
    out = {}
    for line in open(os.path.join(kb, "research", "topics.md"), encoding="utf-8"):
        m = re.match(r"\|\s*([A-Z]\d\d)\s*\|\s*([^|]+?)\s*\|\s*([0-9]{2}-[a-z0-9-]+)\s*\|", line)
        if m:
            out[m.group(1)] = m.group(3)
    return out


def text_date(s):
    """First plausible date written in a claim, as (y, m, d) with 0 for an unknown day."""
    best = None
    for rx, conv in RX_DATES:
        for m in rx.finditer(s or ""):
            try:
                y, mo, d = conv(m)
            except (TypeError, ValueError):
                continue
            if mo and 2015 <= y <= 2030:
                best = best or (y, mo, d)
    return best


def fmt(t):
    y, m, d = t
    return f"{y:04d}-{m:02d}-{d:02d}" if d else f"{y:04d}-{m:02d}"


def fact_date(f):
    d = str(f.get("date") or "")
    m = re.match(r"(\d{4})(?:-(\d{2}))?(?:-(\d{2}))?", d)
    if m and m.group(2):
        return (int(m.group(1)), int(m.group(2)), int(m.group(3) or 0))
    return text_date(f.get("claim", ""))


def section(url):
    p = urllib.parse.urlparse(url)
    seg = [s for s in p.path.split("/") if s][:1]
    return p.netloc + ("/" + seg[0] if seg else "")


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()[:140]


def not_known_sections(kb):
    out = {}
    for path in sorted(glob.glob(os.path.join(kb, "[0-2][0-9]-*.md"))):
        name = os.path.basename(path)[:-3]
        if name[:2] in ("14", "15", "16", "17"):
            continue
        lines, keep = [], False
        for line in open(path, encoding="utf-8"):
            if line.startswith("## "):
                keep = "not known" in line.lower()
                continue
            if keep and line.strip():
                lines.append(line.rstrip())
        if lines:
            out[name] = lines
    return out


def _cut(line, n):
    """Shorten a bullet to about n characters of text, keeping every source link whole."""
    if len(line) <= n:
        return line
    links = re.findall(r"\[[^\]]*\]\(https?://[^)]+\)", line)
    head = re.sub(r"\[[^\]]*\]\(https?://[^)]+\)", "", line)[:n].rstrip()
    return head + " … " + " ".join(links) if links else head + " …"


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--kb", required=True)
    a.add_argument("--today", required=True)
    a.add_argument("--out", required=True)
    a.add_argument("--since", type=int, default=2024)
    a.add_argument("--extra", nargs="*", default=[], help="Markdown files appended as section D")
    a.add_argument("--bullet-chars", type=int, default=350)
    o = a.parse_args()
    today = tuple(int(x) for x in o.today.split("-"))
    tops = topics_of(o.kb)
    mod = lambda f: tops.get(f.get("topic"), "?")
    facts = [json.loads(l) for l in open(os.path.join(o.kb, "research", "consolidate", "all-facts.jsonl"), encoding="utf-8")]
    by_fid = {f["fid"]: f for f in facts}

    pub = {}
    corpus = collections.Counter()
    failed = collections.defaultdict(list)
    for db in glob.glob(os.path.join(o.kb, "research", "corpus*", "corpus.sqlite")):
        con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
        for url, title, published, status, err, stub in con.execute(
                "select url, title, published, status, error, is_stub from pages"):
            pub[url] = (title or "", published or "")
            corpus["pages"] += 1
            if status == 200 and not err and not stub:
                corpus["fetched"] += 1
            elif stub:
                corpus["short page (under the length threshold, kept)"] += 1
            else:
                corpus["failed"] += 1
                failed[urllib.parse.urlparse(url).netloc].append(f"{status} {str(err or '')[:60]}".strip())
        con.close()

    # A. what was read
    lane_urls = collections.defaultdict(set)
    lane_facts = collections.Counter()
    sec = collections.defaultdict(lambda: [set(), 0])
    for f in facts:
        u = str(f.get("url", ""))
        lane_facts[(f.get("lane"), f.get("tier"))] += 1
        lane_urls[(f.get("lane"), f.get("tier"))].add(u)
        if u.startswith("http"):
            s = sec[(f.get("lane"), section(u))]
            s[0].add(u)
            s[1] += 1

    # B, C, F. official changes
    dated, undated, upcoming, seen = [], [], [], set()
    for f in facts:
        if f.get("tier") != "M":
            continue
        d = fact_date(f)
        is_change = f.get("kind") == "change" or bool(CHANGE.search(f.get("claim", "")))
        k = norm(f.get("claim"))
        if k in seen:
            continue
        row = {"fid": f["fid"], "claim": f.get("claim", ""), "module": mod(f), "url": f.get("url", ""),
               "kind": f.get("kind"), "api_version": f.get("api_version", "")}
        if d and d[0] >= o.since and (is_change or f.get("date")):
            seen.add(k)
            row["date"] = fmt(d)
            (upcoming if d > today else dated).append(row)
        elif f.get("kind") == "change":
            seen.add(k)
            undated.append(row)
    dated.sort(key=lambda r: r["date"], reverse=True)
    upcoming.sort(key=lambda r: r["date"])

    # D. extra sources (the api_version field of the v2 extractor is not reliable here: it repeats one value)

    # E. practitioner-reported changes
    prac, seen_p = [], set()
    for f in facts:
        if f.get("tier") in ("P", "S", "A") and (f.get("kind") == "change" or CHANGE.search(f.get("claim", ""))):
            k = norm(f.get("claim"))
            if k in seen_p:
                continue
            seen_p.add(k)
            d = fact_date(f)
            m = re.search(r"video:\s*(.+?)\s*$", f.get("notes", "") or "")
            prac.append({"tier": f["tier"], "claim": f.get("claim", ""), "module": mod(f), "url": f.get("url", ""),
                         "date": fmt(d) if d else (pub.get(f.get("url"), ("", ""))[1] or ""),
                         "source": (m.group(1) if m else pub.get(f.get("url"), ("", ""))[0])[:90]})

    # H. contradictions
    contra = []
    vpath = os.path.join(o.kb, "research", "consolidate", "judge", "verdicts-conflicts.jsonl")
    if os.path.exists(vpath):
        for l in open(vpath, encoding="utf-8"):
            v = json.loads(l)
            if v.get("v") in ("conflict", "superseded"):
                fa, fb = by_fid.get(v["a"], {}), by_fid.get(v["b"], {})
                contra.append({"verdict": v["v"], "current": v.get("current", ""), "why": v.get("why", ""),
                               "a": {"claim": fa.get("claim", ""), "url": fa.get("url", ""), "module": mod(fa)},
                               "b": {"claim": fb.get("claim", ""), "url": fb.get("url", ""), "module": mod(fb)}})

    nk = not_known_sections(o.kb)
    name = os.path.basename(os.path.normpath(o.kb))

    L = [f"# Evidence pack: {name}, sources and changelog", "",
         f"Today: {o.today}. Only the facts, dates and URLs below may appear in the module.", "",
         "## A. What was read", "", "Facts and distinct sources per lane and tier:", "",
         "| Lane | Tier | Distinct sources | Facts |", "|---|---|---|---|"]
    for (ln, t), n in sorted(lane_facts.items(), key=lambda x: -x[1]):
        L.append(f"| {ln} | {t} | {len(lane_urls[(ln, t)])} | {n} |")
    L += ["", "Distinct sources and facts per site section (top 40):", "", "| Lane | Site section | Sources | Facts |", "|---|---|---|---|"]
    for (ln, s), (us, n) in sorted(sec.items(), key=lambda x: -len(x[1][0]))[:40]:
        L.append(f"| {ln} | {s} | {len(us)} | {n} |")
    L += ["", "Pages fetched by the crawler: " + ", ".join(f"{k}: {v}" for k, v in corpus.items()), ""]

    L += [f"## B. Official changes with a date, {o.since} to {o.today} (newest first; {len(dated)} rows)", ""]
    L += [f"- {r['date']} | {r['module']} | {r['claim']} | {r['api_version'] or '-'} | {r['url']}" for r in dated]
    L += ["", f"## C. Official change statements without a date ({len(undated)} rows)", ""]
    L += [f"- {r['module']} | {r['claim']} | {r['url']}" for r in undated]
    L += ["", "## D. Extra sources read for this module", ""]
    for x in o.extra:
        L += [open(x, encoding="utf-8").read().rstrip(), ""]
    L += ["", f"## E. Changes reported only by practitioners [P], videos [S] or AI assistants [A] ({len(prac)} rows)", ""]
    L += [f"- [{r['tier']}] {r['date'] or 'n/d'} | {r['module']} | {r['claim']} | source: {r['source'] or 'n/k'} | {r['url']}" for r in prac]
    L += ["", f"## F. Scheduled changes dated after {o.today} ({len(upcoming)} rows)", ""]
    L += [f"- {r['date']} | {r['module']} | {r['claim']} | {r['url']}" for r in upcoming]
    L += ["", "## G. Pages that could not be fetched, by site", "", "| Site | Pages | Example status or error |", "|---|---|---|"]
    for host, errs in sorted(failed.items(), key=lambda x: -len(x[1]))[:30]:
        L.append(f"| {host} | {len(errs)} | {collections.Counter(errs).most_common(1)[0][0]} |")
    L += ["", f"## H. Contradictions between official pages ({len(contra)})", ""]
    for c in contra:
        L += [f"- {c['verdict']} (current: {c['current'] or 'n/k'}): {c['why']}",
              f"  - A ({c['a']['module']}): {c['a']['claim']} | {c['a']['url']}",
              f"  - B ({c['b']['module']}): {c['b']['claim']} | {c['b']['url']}"]
    L += ["", "## I. Each module's \"What is not known\" section, as published", ""]
    for m, lines in nk.items():
        bl = [_cut(l, o.bullet_chars) for l in lines if l.lstrip().startswith(("-", "*", "|"))]
        L += [f"### {m}", ""] + bl + [""]
    open(o.out, "w", encoding="utf-8").write("\n".join(L) + "\n")
    json.dump({"dated": dated, "undated": undated, "upcoming": upcoming, "practitioner": prac,
               "contradictions": contra, "not_known": nk, "corpus": dict(corpus),
               "extra": o.extra},
              open(os.path.splitext(o.out)[0] + ".json", "w"), ensure_ascii=False, indent=1)
    print(f"{name}: dated={len(dated)} undated={len(undated)} upcoming={len(upcoming)} practitioner={len(prac)} "
          f"contradictions={len(contra)} modules_with_not_known={len(nk)} extra={len(o.extra)} -> {o.out}")


if __name__ == "__main__":
    main()
