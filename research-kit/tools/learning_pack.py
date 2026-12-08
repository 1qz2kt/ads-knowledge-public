#!/usr/bin/env python3
"""Build the evidence pack for a "16 — Learning resources" module.

Collects, per topic, the sources this knowledge base actually used:
  - official pages: URLs of tier-M facts, ranked by fact count, with page titles from the corpus;
  - videos: the NotebookLM plan (research-kit/social/notebooklm-plan.json), with channel names
    checked through YouTube's public oEmbed endpoint (also confirms each video still exists),
    ranked by how many facts each video gave;
  - practitioner reading: URLs of tier-P facts, with titles and dates from the corpus.
Optionally checks a list of official training hubs (HTTP status). Every request goes through crawl.py's client:
http and https only, robots.txt obeyed, redirects followed only within the same host.

  python3 learning_pack.py --kb google --platform Google --social research-kit/social \
      --hubs hubs.json --out pack.md [--no-net]

Writes a Markdown pack for the writer agent and a JSON copy (same name, .json) for checks.
"""
import argparse
import collections
import glob
import json
import os
import re
import sqlite3
import sys
import time
import urllib.parse

_HERE = os.path.dirname(os.path.abspath(__file__))
# stdlib select first (tools/select.py must not shadow it), then make crawl.py importable.
sys.path[:] = [p for p in sys.path if os.path.abspath(p or os.getcwd()) != _HERE]
import selectors  # noqa: E402,F401
sys.path.append(_HERE)
import crawl  # noqa: E402

_fetcher = None


def allowed(url):
    """True if the URL is http(s) and robots.txt lets the crawler client fetch it."""
    return urllib.parse.urlsplit(url).scheme in ("http", "https") and _client().allowed(url)


def _client():
    global _fetcher
    if _fetcher is None:
        _fetcher = crawl.Fetcher(delay=0.5)
    return _fetcher


def get(url, timeout=15):
    """GET through crawl.py's client (http/https only, robots.txt, no redirect to another host)."""
    res = _client().get(url, same_host=True)
    if res["error"]:
        raise ValueError(res["error"])
    charset = res["headers"].get_content_charset() if hasattr(res["headers"], "get_content_charset") else None
    return res["status"], res["body"][:200000].decode(charset or "utf-8", "replace")


def topics_of(kb):
    out = {}
    for line in open(os.path.join(kb, "research", "topics.md"), encoding="utf-8"):
        m = re.match(r"\|\s*([A-Z]\d\d)\s*\|\s*([^|]+?)\s*\|\s*([0-9]{2}-[a-z0-9-]+)\s*\|", line)
        if m:
            out[m.group(1)] = {"name": m.group(2).split(":")[0], "module": m.group(3)}
    return out


def titles(kb):
    t = {}
    for db in glob.glob(os.path.join(kb, "research", "corpus*", "corpus.sqlite")):
        con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
        for url, title, pub in con.execute("select url, title, published from pages"):
            if url not in t or not t[url][0]:
                t[url] = (title or "", pub or "")
        con.close()
    return t


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--kb", required=True)
    a.add_argument("--platform", required=True)
    a.add_argument("--social", required=True)
    a.add_argument("--hubs")
    a.add_argument("--out", required=True)
    a.add_argument("--per-topic", type=int, default=6)
    a.add_argument("--no-net", action="store_true")
    o = a.parse_args()

    tops = topics_of(o.kb)
    tt = titles(o.kb)
    facts = [json.loads(l) for l in open(os.path.join(o.kb, "research", "consolidate", "all-facts.jsonl"), encoding="utf-8")]
    off = collections.defaultdict(collections.Counter)
    prac = collections.defaultdict(collections.Counter)
    vid_facts = collections.Counter()
    for f in facts:
        t = f.get("topic")
        if f.get("tier") == "M" and str(f.get("url", "")).startswith("http"):
            off[t][f["url"]] += 1
        elif f.get("lane") == "practitioner" and str(f.get("url", "")).startswith("http"):
            prac[t][f["url"]] += 1
        elif f.get("lane") == "youtube":
            m = re.search(r"video:\s*(.+?)\s*$", f.get("notes", "") or "")
            if m:
                vid_facts[m.group(1).strip().lower()] += 1

    plan = [g for g in json.load(open(os.path.join(o.social, "notebooklm-plan.json"))) if g["platform"] == o.platform]
    cands = {}
    for l in open(os.path.join(o.social, "candidates-v2.jsonl"), encoding="utf-8"):
        if l.strip():
            r = json.loads(l)
            cands[r["url"]] = r
    videos = collections.defaultdict(list)
    for g in plan:
        for v in g["videos"]:
            c = cands.get(v["url"], {})
            rec = {"url": v["url"], "title": v.get("title", ""), "why": c.get("why", ""),
                   "channel": c.get("author_or_outlet", ""), "facts": vid_facts.get(v.get("title", "").strip().lower(), 0)}
            if not o.no_net:
                q = "https://www.youtube.com/oembed?format=json&url=" + urllib.parse.quote(v["url"], safe="")
                try:
                    if allowed(q):
                        st, body = get(q)
                        j = json.loads(body)
                        rec["channel"] = j.get("author_name") or rec["channel"]
                        rec["title"] = j.get("title") or rec["title"]
                        rec["live"] = True
                    else:
                        rec["live"] = None
                except Exception as e:
                    rec["live"] = False
                    rec["error"] = str(e)[:80]
                time.sleep(0.5)
            videos[v["topic"]].append(rec)

    hubs = []
    if o.hubs:
        for h in json.load(open(o.hubs)):
            if h.get("platform") != o.platform:
                continue
            rec = dict(h)
            if not o.no_net:
                try:
                    if allowed(h["url"]):
                        st, body = get(h["url"])
                        m = re.search(r"<title[^>]*>(.*?)</title>", body, re.S | re.I)
                        rec.update(status=st, page_title=(m.group(1).strip()[:120] if m else ""))
                    else:
                        rec.update(status="robots-disallowed")
                except Exception as e:
                    rec.update(status=f"error: {str(e)[:60]}")
                time.sleep(1)
            hubs.append(rec)

    data = {"platform": o.platform, "topics": {}, "hubs": hubs}
    lines = [f"# Evidence pack: {o.platform} learning resources", "",
             "Only the sources below may appear in the module. Counts are facts this knowledge base took from each source.", ""]
    if hubs:
        lines += ["## Official training and reference hubs (checked today)", "",
                  "| Name | URL | Status | Page title |", "|---|---|---|---|"]
        lines += [f"| {h['name']} | {h['url']} | {h.get('status', 'not checked')} | {h.get('page_title', '')} |" for h in hubs]
        lines.append("")
    for t, info in sorted(tops.items()):
        o_rows = [(u, n) for u, n in off[t].most_common(o.per_topic)]
        p_rows = prac[t].most_common()
        v_rows = sorted(videos.get(t, []), key=lambda r: -r["facts"])
        data["topics"][t] = {"name": info["name"], "module": info["module"],
                             "official": [{"url": u, "facts": n, "title": tt.get(u, ("", ""))[0]} for u, n in o_rows],
                             "practitioner": [{"url": u, "facts": n, "title": tt.get(u, ("", ""))[0], "published": tt.get(u, ("", ""))[1]} for u, n in p_rows],
                             "videos": v_rows}
        lines += [f"## {t} {info['name']} → [{info['module']}]({info['module']}.md)", ""]
        lines += ["Official pages (most used):"] + [f"- {tt.get(u, ('', ''))[0] or '(no title)'} | {n} facts | {u}" for u, n in o_rows]
        lines += ["", "Videos:"] + [f"- {r['title']} | channel: {r['channel'] or 'n/k'} | {r['facts']} facts | live: {r.get('live', 'n/c')} | why: {r['why']} | {r['url']}" for r in v_rows]
        lines += ["", "Practitioner reading:"] + [f"- {tt.get(u, ('', ''))[0] or '(no title)'} | published: {tt.get(u, ('', ''))[1] or 'n/d'} | {n} facts | {u}" for u, n in p_rows]
        lines.append("")
    open(o.out, "w", encoding="utf-8").write("\n".join(lines))
    json.dump(data, open(os.path.splitext(o.out)[0] + ".json", "w"), ensure_ascii=False, indent=1)
    nv = sum(len(v) for v in videos.values())
    dead = sum(1 for v in videos.values() for r in v if r.get("live") is False)
    print(f"{o.platform}: {len(tops)} topics, {nv} videos ({dead} not reachable), "
          f"{sum(len(c) for c in prac.values())} practitioner urls, {len(hubs)} hubs -> {o.out}")


if __name__ == "__main__":
    main()
