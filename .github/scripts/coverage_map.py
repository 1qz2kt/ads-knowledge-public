#!/usr/bin/env python3
"""Write the coverage map: one row per module, built from the files alone (no AI).

  python3 .github/scripts/coverage_map.py > COVERAGE.md

Per module: words, the date it was verified, facts cited, the share of those facts from the platform's own pages
(tier M) and from Meta engineering (E), and the number of open questions in its section 5 ("What is not known").
The board shows who is working on what; this map shows what exists and how deep it goes.
"""
import datetime
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PLATFORMS = (("meta", "Meta"), ("google", "Google Ads"), ("tiktok", "TikTok Ads"))
FNUM = re.compile(r"\bF(\d+)(?:\s*[–-]\s*F?(\d+))?\b")
V1REF = re.compile(r"\b(T\d\d)(?:-[A-Z])?\s+([a-z][a-z0-9-]*)#((?:F\d+(?:[–-]F?\d+)?(?:,\s*)?)+)")


def expand(spec):
    out = []
    for part in re.split(r",\s*", spec.strip().rstrip(",")):
        m = re.match(r"F(\d+)(?:[–-]F?(\d+))?$", part.strip())
        if m:
            a, b = int(m.group(1)), int(m.group(2) or m.group(1))
            out.extend(range(a, b + 1) if b - a < 400 else [a, b])
    return out


def load(platform):
    facts, by_prefix = {}, {}
    p = os.path.join(ROOT, platform, "research", "facts.jsonl")
    for line in open(p, encoding="utf-8"):
        if line.strip():
            d = json.loads(line)
            facts[d["fid"]] = d.get("tier", "?")
            m = re.match(r"(v1-T\d\d-[a-z0-9-]+?-F\d+)-", d["fid"])
            if m:
                by_prefix.setdefault(m.group(1), []).append(d["fid"])
    return facts, by_prefix


def module_row(platform, path, facts, by_prefix):
    text = open(path, encoding="utf-8").read()
    name = os.path.splitext(os.path.basename(path))[0]
    words = len(re.sub(r"`[^`]*`|\]\([^)]*\)", " ", text).split())
    m = re.search(r"Verified on:?\s*(\d{4}-\d\d-\d\d)", text)
    verified = m.group(1) if m else "—"
    smap_p = os.path.join(ROOT, platform, "research", "source-maps", name + ".json")
    smap = json.load(open(smap_p, encoding="utf-8")) if os.path.exists(smap_p) else {}
    cited = set()
    for line in text.splitlines():
        if not line.lstrip().startswith("Sources:"):
            continue
        body = line.split("Sources:", 1)[1]
        for r in V1REF.finditer(body):
            for k in expand(r.group(3)):
                cited.update(by_prefix.get(f"v1-{r.group(1)}-{r.group(2)}-F{k}", []))
        for a, b in FNUM.findall(V1REF.sub("", body)):
            for k in range(int(a), int(b or a) + 1):
                e = smap.get(f"F{k}")
                if isinstance(e, dict) and e.get("fid") in facts:
                    cited.add(e["fid"])
    tiers = [facts[f] for f in cited]
    share = (lambda t: f"{100 * tiers.count(t) // len(tiers)}%") if tiers else (lambda t: "—")
    sec5 = re.search(r"^## (?:5\. What is not known|What is still not known).*?$(.*?)(?=^## |\Z)", text, re.M | re.S)
    open_q = 0
    if sec5:
        body = sec5.group(1).splitlines()
        open_q = sum(1 for s in body if re.match(r"\s*(?:[-*]|\d+\.)\s", s))
        rows = [s for s in body if s.startswith("|") and not re.match(r"\|\s*:?-{3,}", s)]
        tables = sum(1 for i, s in enumerate(body) if re.match(r"\|\s*:?-{3,}", s))
        open_q += max(0, len(rows) - tables)
    link = f"[{name}]({platform}/{name}.md)"
    return f"| {link} | {words:,} | {verified} | {len(cited):,} | {share('M')} | {share('E')} | {open_q} |", words, len(cited)


def main():
    out = ["# Coverage map", "",
           f"Built from the files on {datetime.date.today().isoformat()} by `.github/scripts/coverage_map.py` (no AI). "
           "**Facts cited**: distinct facts on the module's `Sources:` lines. **M** and **E**: share of those facts "
           "from the platform's own pages and from Meta engineering. **Open questions**: items in section 5, "
           "\"What is not known\". Who is working on what: the project board \"Ads Knowledge roadmap\".", ""]
    for platform, title in PLATFORMS:
        facts, by_prefix = load(platform)
        rows, tw, tc = [], 0, 0
        for f in sorted(os.listdir(os.path.join(ROOT, platform))):
            if re.match(r"\d\d-.*\.md$", f):
                row, w, c = module_row(platform, os.path.join(ROOT, platform, f), facts, by_prefix)
                rows.append(row)
                tw += w
                tc += c
        out += [f"## {title}", "",
                f"{len(rows)} module files, about {tw:,} words; {len(facts):,} facts in `{platform}/research/facts.jsonl`.",
                "", "| Module | Words | Verified on | Facts cited | M | E | Open questions |",
                "|---|---:|---|---:|---:|---:|---:|"] + rows + [""]
    print("\n".join(out))


if __name__ == "__main__":
    main()
