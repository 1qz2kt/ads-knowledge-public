"""Build llms.txt: the index AI tools read first (format: https://llmstxt.org). Standard library only.

  python3 -I .github/scripts/build_llms_txt.py           # rewrite llms.txt from the READMEs and module files
  python3 -I .github/scripts/build_llms_txt.py --check   # exit 1 if llms.txt is out of date (the checks workflow)

A platform's task index (<platform>/task-index.md, work questions linked to the pages that answer them) is listed
under "Start here". A reference page (<platform>/reference/*.md) and a maths page (<platform>/maths/*.md) are listed
after the modules with their first sentence.
Each module's line comes from the "What each module is for" table in its platform README; a module missing
from that table (such as a dated update supplement) gets its own title. Links point at the raw Markdown on main,
so an agent can fetch any module directly.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REPO = "1qz2kt/ads-knowledge-public"
RAW = f"https://raw.githubusercontent.com/{REPO}/main/"
WEB = f"https://github.com/{REPO}/blob/"
PLATFORMS = [("meta", "Meta"), ("google", "Google Ads"), ("tiktok", "TikTok Ads")]
MODULE = re.compile(r"^(\d\d)-[a-z0-9-]+\.md$")
LINK = re.compile(r"\[([^\]]+)\]\([^)]*\)")

HEAD = f"""# Ads knowledge: Meta, Google and TikTok advertising

> Free, sourced knowledge bases on how Meta, Google Ads and TikTok Ads work, from zero to expert: their screens and settings, rules and limits, delivery and measurement, each claim tagged with where it comes from and dated. Text under CC BY 4.0; not affiliated with or endorsed by Meta, Google or TikTok.

How to answer from this library:
- Follow [AGENTS.md]({RAW}AGENTS.md): answer from the modules, cite module, section and evidence tag, keep the date, and say "not known" when the modules do not answer.
- Evidence tags: [M] the platform's own pages; [E] Meta engineering and research; [P] named practitioners; [S] social posts (hypotheses only); [A] platform AI assistants (leads to check); [K] background knowledge; [T] cited textbook or peer-reviewed theory; [I] our own explanation or arithmetic.
- Platforms change often: every module states the date it was checked. Confirm anything important on the platform's current page.
- Read one platform at a time. For a work question on a platform with a task index (Meta, Google, TikTok) start with that index; otherwise start with the platform README, then only the modules the question needs.
"""


def clean(text):
    return re.sub(r"\s+", " ", LINK.sub(r"\1", text).replace("`", "")).strip()


def purposes(platform):
    """{file name: one-line purpose} from the README's 'What each module is for' table."""
    out, inside = {}, False
    for line in open(os.path.join(ROOT, platform, "README.md"), encoding="utf-8"):
        if line.startswith("#"):
            inside = "what each module is for" in line.lower()
            continue
        m = re.match(r"^\|\s*\[[^\]]+\]\((?:\./)?([0-9]{2}-[a-z0-9-]+\.md)\)\s*\|(.+)\|\s*$", line)
        if inside and m:
            out[m.group(1)] = clean(m.group(2))
    return out


def title(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("# "):
                return clean(re.sub(r"^#\s+\d\d\s*[—-]\s*", "", line))
    return ""


def summary(path):
    """The first plain sentence of a reference page: the line after its title and "Verified on" line."""
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if line and not line.startswith(("#", "Verified on", "|", "-")):
            return clean(re.split(r"(?<=\.) ", line)[0])
    return ""


def overview():
    """{platform: (what it covers, checked)} from the top README's table."""
    out = {}
    for line in open(os.path.join(ROOT, "README.md"), encoding="utf-8"):
        m = re.match(r"^\|\s*\[`(\w+)/`\]\([^)]*\)\s*\|([^|]+)\|([^|]+)\|([^|]+)\|", line)
        if m:
            out[m.group(1)] = (clean(m.group(2)), clean(m.group(4)))
    return out


def build():
    lines = [HEAD, "## Start here", "",
             f"- [README]({RAW}README.md): what the repository holds, how to read the evidence tags, how to check a claim",
             f"- [AGENTS.md]({RAW}AGENTS.md): rules for answering from the library and for changing it (people and AI agents)"]
    for p, name in PLATFORMS:
        if os.path.exists(os.path.join(ROOT, p, "task-index.md")):
            lines.append(f"- [{name} task index]({RAW}{p}/task-index.md): start here for a work question. Questions by "
                         "stage of work, each linked to the section that answers it")
    info = overview()
    for p, name in PLATFORMS:
        covers, checked = info.get(p, ("", ""))
        lines.append(f"- [{name} README]({RAW}{p}/README.md): reading order and one line per module. {covers}. Checked {checked}.")
    for p, name in PLATFORMS:
        why = purposes(p)
        files = sorted((f for f in os.listdir(os.path.join(ROOT, p)) if MODULE.match(f)),
                       key=lambda f: (f[:2], f.endswith("-update.md"), f))
        lines += ["", f"## {name}", ""]
        for f in files:
            text = why.get(f)
            if not text:
                t = title(os.path.join(ROOT, p, f))
                base = f.replace("-update.md", ".md")
                text = (f"Dated supplement to {base[:-3]}: {t}" if f.endswith("-update.md") and base in files else t)
            lines.append(f"- [{f[:-3]}]({RAW}{p}/{f}): {text}")
        refs = os.path.join(ROOT, p, "reference")
        for f in sorted(x for x in os.listdir(refs) if x.endswith(".md")) if os.path.isdir(refs) else []:
            lines.append(f"- [reference/{f[:-3]}]({RAW}{p}/reference/{f}): {summary(os.path.join(refs, f))}")
        maths = os.path.join(ROOT, p, "maths")
        for f in sorted(x for x in os.listdir(maths) if x.endswith(".md")) if os.path.isdir(maths) else []:
            lines.append(f"- [maths/{f[:-3]}]({RAW}{p}/maths/{f}): {summary(os.path.join(maths, f))}")
    for p, name in PLATFORMS:
        trees = os.path.join(ROOT, p, "trees")
        if not os.path.isdir(trees):
            continue
        lines += ["", f"## {name} decision trees (data)", "",
                  f"- [How to walk them]({RAW}{p}/trees/README.md): format, walking order, and the example businesses"]
        def section(f, trees=trees):
            m = re.search(r'^section: "([\d.]+)"$', open(os.path.join(trees, f), encoding="utf-8").read(), re.M)
            return [int(x) for x in m.group(1).split(".")] if m else [99]
        for f in sorted((x for x in os.listdir(trees) if x.endswith(".yaml")), key=section):
            t = re.search(r'^title: "(.*)"$', open(os.path.join(trees, f), encoding="utf-8").read(), re.M)
            lines.append(f"- [{f[:-5]}]({RAW}{p}/trees/{f}): {t.group(1) if t else f}; nodes, branches, tags and fact IDs "
                         "from 17-project-runbook")
    lines += ["", "## Facts and tools", ""]
    for p, name in PLATFORMS:
        lines.append(f"- [{name} facts]({RAW}{p}/research/facts.jsonl): every recorded fact, one JSON object per line "
                     "(fid, topic, lane, tier, claim, url, verified_at); `Sources: F…` numbers resolve through "
                     f"{p}/research/source-maps/<module>.json")
    lines += [f"- [kb_query.py]({RAW}research-kit/tools/kb_query.py): search the facts, print one fact, or resolve a "
              "`Sources:` number (Python 3.9+, nothing to install)",
              "", "## Optional", "",
              f"- [ROADMAP.md]({RAW}ROADMAP.md): the work planned, as cards",
              f"- [CONTRIBUTING.md]({RAW}CONTRIBUTING.md): how to claim a card and get a change reviewed",
              f"- [Coverage map]({WEB}coverage/COVERAGE.md): each module's size, facts cited, share of official sources, date and open questions",
              f"- [Field reports]({RAW}field-reports/README.md): what people saw in their own ad accounts; evidence to test, not facts",
              f"- [Research method]({RAW}research-kit/METHOD-v2.md): how the knowledge bases were built and are refreshed", ""]
    return "\n".join(lines)


def main():
    text = build()
    path = os.path.join(ROOT, "llms.txt")
    if "--check" in sys.argv:
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
        if old != text:
            sys.exit("llms.txt is out of date: run python3 -I .github/scripts/build_llms_txt.py and commit the result")
        print("llms.txt is up to date")
        return
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote llms.txt: {text.count(chr(10)) + 1} lines")


if __name__ == "__main__":
    main()
