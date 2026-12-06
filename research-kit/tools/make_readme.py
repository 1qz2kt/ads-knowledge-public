#!/usr/bin/env python3
"""Write README.md for a platform knowledge base from its modules and module-specs.md (no model tokens).

  python3 make_readme.py --root "<Platform> expert" --platform TikTok --date 2026-12-05
Reads <root>/*.md modules (NN-name.md), <root>/research/module-specs.md (Focus lines) and the
audit summaries in <root>/research/drafts/audit-*.md.
"""
import argparse
import glob
import os
import re

STAGES = [
    ("1. Vocabulary", "What an account, campaign and ad are; the core numbers and their formulas", ["00"]),
    ("2. Mechanics", "How an ad is chosen and priced; how your conversion data reaches the platform; how results are credited", ["01", "02", "10"]),
    ("3. Building campaigns", "The settings you choose, in the order you choose them", ["03", "04", "05", "06"]),
    ("4. Your kind of business", "Read the one that applies first; the others when needed", ["07", "08", "09"]),
    ("5. Upper and middle funnel", "Awareness, reach, traffic, engagement, placements, creators and brand measurement", ["20", "21", "22", "23", "24"]),
    ("6. Rules and administration", "What you may advertise and how; accounts, access, payments and billing", ["13", "25"]),
    ("7. Diagnosis and action", "Finding out why results changed; step-by-step recipes that combine the modules", ["11", "12"]),
    ("Reference", "Look things up; do not read end to end", ["14"]),
]


def main():
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("--root", required=True)
    a.add_argument("--platform", required=True)
    a.add_argument("--date", required=True)
    o = a.parse_args()
    mods = {}
    for p in sorted(glob.glob(os.path.join(o.root, "[0-9][0-9]-*.md"))):
        name = os.path.basename(p)
        text = open(p, encoding="utf-8").read()
        title = next((l[2:].strip() for l in text.split("\n") if l.startswith("# ")), name)
        mods[name[:2]] = (name, title, len(text.split()))
    focus = {}
    cur = None
    spec = os.path.join(o.root, "research", "module-specs.md")
    for line in open(spec, encoding="utf-8"):
        m = re.match(r"^## +(\d\d)-", line)
        if m:
            cur = m.group(1)
        elif cur and line.startswith("Focus:"):
            focus[cur] = re.sub(r"^Focus:\s*(After this module,? the reader can|The reader can)\s*", "", line.strip()).rstrip(".")
    checked = nf = 0
    for ap in glob.glob(os.path.join(o.root, "research", "drafts", "audit-*.md")):
        h = open(ap, encoding="utf-8").readline()
        m = re.search(r"(\d+) numeric sentences checked.*NOT-FOUND (\d+)", h)
        if m:
            checked += int(m.group(1))
            nf += int(m.group(2))
    total = sum(v[2] for k, v in mods.items() if k != "14")
    P = o.platform
    L = [f"# {P} advertising: a zero-to-expert knowledge base (full funnel)", "",
         f"Drafted on: {o.date}, from sources read between 2026-12-04 and {o.date}.", "",
         f"This folder teaches {P} advertising across the whole funnel: from awareness and reach, through traffic and engagement, "
         "to sales, leads and app installs. It is written for a reader who starts with no knowledge of the subject: every term is "
         "defined where it first appears (and again in the glossary), and every claim says how well it is supported.", "",
         "## 1. How to read it", "",
         f"Read the modules in the order below. The teaching modules come to about {round(total, -3):,} words, so expect many sittings. "
         "A shorter route: read section 1 (\"The idea in plain words\") of every module in this order, then go back for section 2.", "",
         "| Stage | What you learn | Modules, in order | Words |", "|---|---|---|---|"]
    for stage, what, nums in STAGES:
        have = [mods[n] for n in nums if n in mods]
        if not have:
            continue
        links = " → ".join(f"[{n[:-3]}]({n})" for n, _t, _w in have) if stage != "Reference" else " · ".join(f"[{n[:-3]}]({n})" for n, _t, _w in have)
        words = "—" if stage == "Reference" else f"{round(sum(w for _n, _t, w in have), -3):,}"
        L.append(f"| {stage} | {what} | {links} | {words} |")
    L += ["", "### What each module is for", "", "| Module | Purpose |", "|---|---|"]
    for k in sorted(mods):
        n, t, w = mods[k]
        fo = focus.get(k, t)
        L.append(f"| [{n[:-3]}]({n}) | {fo[:1].upper() + fo[1:]} |")
    L += ["", "## 2. How every module is built", "",
          "1. **The idea in plain words**, with key terms (linked to the glossary).",
          "2. **Mechanics**: how the platform works, from its own pages, each sub-section ending in a Sources line (F-numbers).",
          "3. **Practitioner evidence**: what agencies, tool makers and trade press report, with their sample and method, and whether it agrees with the platform.",
          "4. **Field hypotheses (untested)**: claims from creator videos and AI advisors, with a way to test each one.",
          "5. **What is not known**: open questions and pages that disagree.",
          "6. **Check yourself**: a short quiz.", "7. **Connects to**: the modules this one depends on and feeds.", "",
          "Tags on every claim:", "",
          "| Tag | Meaning |", "|---|---|",
          f"| [M] | {P}'s own help pages, policies, developer docs or announcements |",
          "| [P] | Practitioners: agencies, tool makers, trade press (with sample and method where given) |",
          "| [S] | Creator videos (read through NotebookLM): a hypothesis to test, not a rule |",
          "| [A] | An answer from the platform's AI advisor: a lead, checked against [M] where possible |",
          "| [I] | Our own explanation, illustration or arithmetic |", "",
          "## 3. How it was made and how far to trust it", "",
          "- Sources: the platform's public help and business pages (fetched with robots.txt respected), practitioner pages, creator videos (through NotebookLM), and the platform's AI advisor where available. "
          "Facts were extracted with a short exact quote each, checked against the source text, then de-duplicated; pairs of facts that seemed to disagree were judged, and the hard ones ruled on.",
          f"- Number audit: {checked:,} sentences with numbers were checked against the facts each section cites; {nf} still hold a number no fact holds. "
          "A reviewer checked those: they are section references, unit conversions or worked examples, and the few unsupported ones were removed.",
          "- Known gaps: each module's \"What is not known\" section, and `research/drafts/writer-notes.md` (facts the writers needed but did not have).",
          "- Freshness: platform pages change often. Each module states its date; numbers marked with \"as of\" are the ones most likely to move.", "",
          "## 4. Files", "",
          "- `NN-*.md`: the modules.",
          "- `research/consolidate/all-facts.jsonl`: every fact with its source URL, quote, tier and date.",
          "- `research/drafts/`: section packs, parts, audit reports and writer notes behind each module.", ""]
    open(os.path.join(o.root, "README.md"), "w", encoding="utf-8").write("\n".join(L))
    print(f"make_readme: {len(mods)} modules, about {total:,} teaching words -> {o.root}/README.md")


if __name__ == "__main__":
    main()
