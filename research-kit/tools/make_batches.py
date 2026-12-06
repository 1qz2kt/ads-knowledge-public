#!/usr/bin/env python3
"""Build extraction batches from a corpus.sqlite (no model tokens).

1. Score every page against each topic's FTS5 query (from a topics.md table
   with an `ID` column and a backticked `query:` column).
2. Give each page its best-scoring topic. Pages with no hit are left out and
   listed in the manifest ("unassigned"), never dropped silently.
3. Within each topic, order pages by relevance score (best first), so the first
   batches of a topic are its most relevant pages; this lets extraction run in
   waves and stop a topic once new pages stop adding new facts (see wave.py).
4. Pack pages into batch files of at most --max-chars characters and
   --max-lines lines (the Read tool shows 2000 lines by default). Pages longer
   than --split-chars are split on headings into parts. Lines longer than
   --wrap characters are wrapped at a sentence or word boundary. Each page in a
   batch starts with a line "=== PAGE n: <url>", so facts can carry "u": n.
5. Write batch files and manifest.json, listing batches (with their rank inside
   the topic and best score), pages, topics and the unassigned pages.

Usage:
  python3 make_batches.py --db corpus.sqlite --topics topics.md --out DIR \
      [--max-chars 20000] [--max-lines 1800] [--wrap 1500] [--split-chars 40000]
      [--min-chars 300] [--url-like PATTERN] [--urls FILE] [--exclude FILE]
  --urls keeps only the pages listed in FILE (one URL per line; a trailing .md is ignored);
  --exclude drops the pages listed in FILE (for example, pages an earlier run already read).
"""
import argparse, json, os, re, sqlite3


def read_topics(path):
    topics = []
    for line in open(path, encoding="utf-8"):
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2 or not re.match(r"^[A-Z]{1,2}\d{2}$", cells[0]):
            continue
        q = re.findall(r"`([^`]+)`", cells[-1])
        if q:
            topics.append((cells[0], q[0]))
    return topics


def split_text(text, limit):
    parts, cur = [], []
    size = 0
    for block in re.split(r"\n(?=#{1,4} )", text):
        if size + len(block) > limit and cur:
            parts.append("\n".join(cur))
            cur, size = [], 0
        cur.append(block)
        size += len(block)
    if cur:
        parts.append("\n".join(cur))
    out = []
    for p in parts:  # hard-split any single oversized block
        while len(p) > limit:
            cut = p.rfind("\n", 0, limit)
            cut = cut if cut > limit // 2 else limit
            out.append(p[:cut])
            p = p[cut:]
        out.append(p)
    return out


def wrap_long(text, width):
    out = []
    for line in text.split("\n"):
        while len(line) > width:
            cut = max(line.rfind(". ", 0, width), line.rfind("; ", 0, width))
            cut = cut + 1 if cut > width // 2 else line.rfind(" ", 0, width)
            cut = cut if cut > width // 2 else width
            out.append(line[:cut].rstrip())
            line = line[cut:].lstrip()
        out.append(line)
    return "\n".join(out)


def split_lines(text, limit):
    lines = text.split("\n")
    return ["\n".join(lines[i:i + limit]) for i in range(0, len(lines), limit)]


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--db", required=True)
    a.add_argument("--topics", required=True)
    a.add_argument("--out", required=True)
    a.add_argument("--max-chars", type=int, default=20000)
    a.add_argument("--max-lines", type=int, default=1800)
    a.add_argument("--wrap", type=int, default=1500)
    a.add_argument("--split-chars", type=int, default=40000)
    a.add_argument("--min-chars", type=int, default=300)
    a.add_argument("--url-like", default="%")
    a.add_argument("--urls")
    a.add_argument("--exclude")
    o = a.parse_args()

    db = sqlite3.connect(f"file:{os.path.abspath(o.db)}?mode=ro", uri=True)
    topics = read_topics(o.topics)
    if not topics:
        raise SystemExit("no topics found")

    # page -> {topic: best score}; bm25 is negative (lower = better), so use -bm25
    score = {}
    for tid, q in topics:
        try:
            rows = db.execute(
                "select url, bm25(passages_fts) from passages_fts where passages_fts match ?",
                (q,)).fetchall()
        except sqlite3.OperationalError as e:
            print(f"query failed for {tid}: {e}")
            continue
        best = {}
        for url, s in rows:  # bm25 is negative; keep the best (most negative) per page
            if url not in best or s < best[url]:
                best[url] = s
        for url, s in best.items():
            score.setdefault(url, {})[tid] = -s

    pages = db.execute(
        "select p.url, p.chars, t.text from pages p join page_text t using(url) "
        "where p.status=200 and p.chars>=? and p.url like ? order by p.url",
        (o.min_chars, o.url_like)).fetchall()

    def url_set(path):
        return {ln.strip().split("#")[0].removesuffix(".md") for ln in open(path) if ln.strip()}
    if o.urls:
        keep = url_set(o.urls)
        pages = [p for p in pages if p[0].removesuffix(".md") in keep]
    if o.exclude:
        drop = url_set(o.exclude)
        pages = [p for p in pages if p[0].removesuffix(".md") not in drop]

    os.makedirs(o.out, exist_ok=True)
    assigned, unassigned = [], []
    for url, chars, text in pages:
        s = score.get(url)
        if not s:
            unassigned.append({"url": url, "chars": chars})
            continue
        topic = max(s, key=s.get)
        text = wrap_long(text, o.wrap)
        parts = split_text(text, o.split_chars) if chars > o.split_chars else [text]
        parts = [q for p in parts for q in split_lines(p, o.max_lines - 20)]
        for i, part in enumerate(parts):
            assigned.append({"url": url, "topic": topic, "part": i + 1, "text": part, "score": s[topic]})

    # pack per topic, so each batch has one topic (one lens for the extractor)
    batches, by_topic = [], {}
    for item in assigned:
        by_topic.setdefault(item["topic"], []).append(item)
    for topic in sorted(by_topic):
        by_topic[topic].sort(key=lambda it: (-it["score"], it["url"], it["part"]))
        cur, size, nlines = [], 0, 0
        for item in by_topic[topic]:
            il = item["text"].count("\n") + 3
            if cur and (size + len(item["text"]) > o.max_chars or nlines + il > o.max_lines):
                batches.append((topic, cur))
                cur, size, nlines = [], 0, 0
            cur.append(item)
            size += len(item["text"])
            nlines += il
        if cur:
            batches.append((topic, cur))

    manifest = {"batches": [], "unassigned": unassigned,
                "topics": {t: len(v) for t, v in by_topic.items()}}
    rank = {}
    for n, (topic, items) in enumerate(batches, 1):
        bid = f"b{n:04d}"
        path = os.path.join(o.out, f"{bid}.md")
        with open(path, "w", encoding="utf-8") as f:
            f.write(f"topic: {topic}\n\n")
            for k, it in enumerate(items, 1):
                f.write(f"=== PAGE {k}: {it['url']}" + (f" (part {it['part']})" if it["part"] > 1 else "") + "\n\n")
                f.write(it["text"].strip() + "\n\n")
        rank[topic] = rank.get(topic, 0) + 1
        manifest["batches"].append({"id": bid, "topic": topic, "rank": rank[topic], "file": path,
                                    "best_score": round(max(it["score"] for it in items), 2),
                                    "pages": sorted({it["url"] for it in items}),
                                    "chars": sum(len(it["text"]) for it in items)})
    with open(os.path.join(o.out, "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=1)
    tot = sum(b["chars"] for b in manifest["batches"])
    print(f"make_batches: {len(pages)} pages, {len(assigned)} page-parts assigned, "
          f"{len(unassigned)} unassigned, {len(batches)} batches, {tot} chars; per topic: {manifest['topics']}")


if __name__ == "__main__":
    main()
