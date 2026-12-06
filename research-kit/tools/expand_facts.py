#!/usr/bin/env python3
"""Expand compact agent output (brief v2 keys) into full fact records.

Agents write compact JSON Lines per page:
  {"q": quote, "c": claim, "k": kind, "n": [...], "d": date, "v": api_version, "t": ttl_days, "x": notes}
plus an optional final {"skipped_sections": [...]} line.

This script adds the fields the agent should not spend output tokens on:
url (from the page file's first line "url: ..." or --url), topic (--topic, or
--topic-map JSON {substring: topic}), lane (--lane), tier (from the lane),
verified_at (--date, default today) and a stable fid per page.

Usage:
  python3 expand_facts.py --facts p02.jsonl --page p02.md --lane official-dev \
      --topic-map map.json --out full.jsonl [--append]
"""
import argparse, datetime, hashlib, json, os, re, sys

TIER = {"official": "M", "official-dev": "M", "engineering": "E", "practitioner": "P",
        "youtube": "S", "social": "S", "ai-advisor": "A", "ui": "M"}
KEYMAP = {"q": "quote", "c": "claim", "k": "kind", "n": "numbers", "d": "date",
          "v": "api_version", "t": "ttl_days", "x": "notes"}


def page_info(page_path):
    """Return (single_url, {page_no: url}, batch_topic) from a page or batch file."""
    single, pages, topic = None, {}, None
    with open(page_path, encoding="utf-8", errors="ignore") as f:
        for i, line in enumerate(f):
            s = line.strip()
            if i < 3 and s.lower().startswith("url:"):
                single = s.split(":", 1)[1].strip()
            elif i < 3 and s.lower().startswith("topic:"):
                topic = s.split(":", 1)[1].strip()
            elif s.startswith("=== PAGE "):
                m = re.match(r"=== PAGE (\d+): (\S+)", s)
                if m:
                    pages[int(m.group(1))] = m.group(2)
    return single, pages, topic


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--facts", required=True)
    a.add_argument("--page", help="page file whose first line is 'url: ...'")
    a.add_argument("--url")
    a.add_argument("--lane", required=True)
    a.add_argument("--topic")
    a.add_argument("--topic-map", help="JSON {url-substring: topic}")
    a.add_argument("--date", default=datetime.date.today().isoformat())
    a.add_argument("--out", required=True)
    a.add_argument("--append", action="store_true")
    o = a.parse_args()

    single, pages, batch_topic = page_info(o.page) if o.page else (None, {}, None)
    url = o.url or single or (pages.get(1) if len(pages) == 1 else None)
    if not url and not pages:
        sys.exit("no url: pass --url, or a --page/batch file with 'url:' or '=== PAGE n: url' lines")
    topic = o.topic or batch_topic
    if not topic and o.topic_map:
        for sub, t in json.load(open(o.topic_map)).items():
            if url and sub in url:
                topic = t
                break
    if not topic:
        sys.exit(f"no topic for {url or o.page}")
    tier = TIER.get(o.lane, "?")

    n_in = n_out = 0
    skipped = []
    with open(o.out, "a" if o.append else "w", encoding="utf-8") as out:
        for line in open(o.facts, encoding="utf-8", errors="ignore"):
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                continue
            if set(rec) == {"skipped_sections"}:
                skipped = rec["skipped_sections"]
                continue
            n_in += 1
            full = {KEYMAP.get(k, k): v for k, v in rec.items() if k != "u"}
            if not full.get("quote") or not full.get("claim"):
                continue
            furl = pages.get(int(rec["u"])) if rec.get("u") is not None and pages else url
            if not furl:
                continue
            stem = hashlib.sha1(furl.encode()).hexdigest()[:6]
            full.update({"url": furl, "topic": topic, "lane": o.lane, "tier": tier,
                         "verified_at": o.date, "fid": f"{o.lane}-{stem}-{n_out + 1:03d}"})
            out.write(json.dumps(full, ensure_ascii=False) + "\n")
            n_out += 1
    print(f"expand_facts: {n_in} in, {n_out} written, skipped_sections={len(skipped)}, url={url}")


if __name__ == "__main__":
    main()
