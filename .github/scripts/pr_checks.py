#!/usr/bin/env python3
"""Checks for a proposed change, run on every pull request and by contributors before they open one.

  python3 .github/scripts/pr_checks.py [--base origin/main] [--all]

Looks only at what changed against --base (committed, uncommitted and new files), so old text never blocks a
new contribution. Python 3.9+, standard library only, no AI.

Blocking (exit 1):
  structure   research-kit/tools/check_kb.py on each platform folder touched must report problems: 0
  links       relative links in changed Markdown files must point to files that exist (links shown as code are skipped)
  anchors     a "#section" link must name a heading or <a id> of its Markdown target: checked on links in changed files
              and on links from any Markdown file into a changed one, so a renamed heading is caught. A link that was already
              broken at --base is only a note, so old text does not block
  citations   on added "Sources:" lines, every F number must be in the module's source map, every source-map
              entry's fact must be in research/facts.jsonl, and every "T01-A official#F5" reference must match a
              fact ID v1-T01-official-F5-...
  facts       changed facts.jsonl: valid JSON, required fields, known tier and lane, unique fact IDs
  quotes      added lines: no quotation longer than 15 words
  reference   added table rows in <platform>/reference/*.md: every F number in the Source column is in the source map,
              and every number in the Value column is in one of the facts the row cites; on settings tables, every
              option is in a cited fact, every default is in a cited fact that speaks of a default, and every number
              in the row's text is in the cited facts
  maths       every <platform>/maths/examples/*.py is run with --check; each must exit 0 (its worked-example numbers
              match what the script computes). Pages in <platform>/maths/ get the citations and numbers checks, with the
              source map <platform>/research/source-maps/maths-<page>.json
  private     changed files: words in KB_BAN_WORDS (a repository secret), home-folder paths, ad-account IDs
Advisory (reported, never blocking):
  numbers     added sentences in a module whose numbers appear in none of the facts their block cites
"""
import argparse
import json
import os
import re
import subprocess
import sys
from urllib.parse import unquote

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PLATFORMS = ("meta", "google", "tiktok")
TIERS = {"M", "E", "P", "S", "A", "K", "T", "I"}
LANES = {"official", "engineering", "practitioner", "social", "youtube", "ai-advisor", "meta-ai", "ui", "earnings",
         "changelog", "reference"}
REQUIRED = ("fid", "topic", "lane", "tier", "claim", "verified_at")
LINK = re.compile(r"\]\(([^)\s]+)\)")
# Any quoted span, paired left to right. (The old pattern asked for 20 characters inside the quotes, so a short quoted
# phrase was skipped and its closing quote then opened a "quotation" that ran to the next quote mark.)
QUOTE = re.compile(r"[\"“]([^\"“”]*)[\"”]")
CODE_SPAN = re.compile(r"(?<!`)(`+)(?!`).*?(?<!`)\1(?!`)")
FNUM = re.compile(r"\bF(\d+)\b")
FRANGE = re.compile(r"\bF(\d+)(?:\s*[–-]\s*F?(\d+))?\b")
V1REF = re.compile(r"\b(T\d\d)(?:-[A-Z])?\s+([a-z][a-z0-9-]*)#((?:F\d+(?:[–-]F?\d+)?(?:,\s*)?)+)")
NUMBER = re.compile(r"(?<![\w.])\d[\d,.]*%?")
DIGITS = re.compile(r"\d+(?:,\d{3})*(?:\.\d+)?")
WORDS = {w: str(i) for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen "
                                          "fourteen fifteen sixteen seventeen eighteen nineteen twenty".split())}
WORDS.update({"thirty": "30", "forty": "40", "fifty": "50", "sixty": "60", "ninety": "90", "hundred": "100"})

fails, warns = [], []


def git(*args):
    return subprocess.run(["git", "-C", ROOT, *args], capture_output=True, text=True, check=True).stdout


def changed_files(base, everything):
    if everything:
        return [f for f in git("ls-files").splitlines()]
    mb = git("merge-base", base, "HEAD").strip()
    files = set(git("diff", "--name-only", "--diff-filter=ACMR", mb).splitlines())
    files |= set(git("ls-files", "--others", "--exclude-standard").splitlines())
    return sorted(files), mb


def base_files(mb, cache={}):
    if mb not in cache:
        cache[mb] = set(git("ls-tree", "-r", "--name-only", mb).splitlines())
    return cache[mb]


def added_lines(path, mb):
    """Line numbers and text added in path since the merge base (all lines for a new file)."""
    try:
        lines = open(os.path.join(ROOT, path), encoding="utf-8").read().splitlines()
    except (UnicodeDecodeError, OSError):
        return []
    if path not in base_files(mb):
        return list(enumerate(lines, 1))
    out = []
    for hunk in re.finditer(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@", git("diff", "-U0", mb, "--", path), re.M):
        start, count = int(hunk.group(1)), int(hunk.group(2) or 1)
        for n in range(start, start + count):
            if 0 < n <= len(lines):
                out.append((n, lines[n - 1]))
    return out


def load_facts(platform, cache={}):
    if platform not in cache:
        facts = {}
        p = os.path.join(ROOT, platform, "research", "facts.jsonl")
        if os.path.exists(p):
            for line in open(p, encoding="utf-8"):
                if line.strip():
                    try:
                        d = json.loads(line)
                        facts[d.get("fid")] = d
                    except json.JSONDecodeError:
                        pass
        cache[platform] = facts
    return cache[platform]


def load_map(platform, module):
    p = os.path.join(ROOT, platform, "research", "source-maps", module + ".json")
    if not os.path.exists(p):
        return None
    return json.load(open(p, encoding="utf-8"))


def check_structure(platforms):
    tool = os.path.join(ROOT, "research-kit", "tools", "check_kb.py")
    for p in sorted(platforms):
        r = subprocess.run([sys.executable, "-I", tool, os.path.join(ROOT, p)], capture_output=True, text=True)
        last = (r.stdout.strip().splitlines() or ["(no output)"])[-1]
        if last.strip() != "problems: 0":
            fails.append(f"structure: {p}: check_kb.py says '{last.strip()}' (run it to see the list)")


def without_code(text):
    """The text with fenced blocks and code spans blanked, line numbers kept: a link shown as code is no link."""
    out, fence = [], None
    for line in text.split("\n"):
        mark = re.match(r"\s{0,3}(```|~~~)", line)
        if mark:
            fence = None if fence == mark.group(1) else fence or mark.group(1)
        out.append("" if mark or fence else CODE_SPAN.sub("", line))
    return "\n".join(out)


def check_links(path, root=ROOT):
    text = without_code(open(os.path.join(root, path), encoding="utf-8").read())
    base = os.path.dirname(os.path.join(root, path))
    for m in LINK.finditer(text):
        target = m.group(1).split("#")[0]
        if not target or re.match(r"[a-z]+:", target) or target.startswith("/"):
            continue
        if not os.path.exists(os.path.normpath(os.path.join(base, target))):
            line = text.count("\n", 0, m.start()) + 1
            fails.append(f"links: {path}:{line}: '{m.group(1)}' does not exist")


def anchors_in(lines):
    """The '#...' names Markdown offers: GitHub's heading slugs (repeats get -1, -2) and <a id="..."> names."""
    names, seen, fence = set(), {}, None
    for line in lines:
        mark = re.match(r"\s{0,3}(```|~~~)", line)
        if mark:
            fence = None if fence == mark.group(1) else fence or mark.group(1)
            continue
        if fence:
            continue
        names.update(re.findall(r'<a\s+(?:id|name)="([^"]+)"', line))
        head = re.match(r"#{1,6}\s+(.*?)(?:\s+#+)?\s*$", line)
        if not head:
            continue
        text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", head.group(1))
        text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
        # HTML tags go, but what sits in a code span is text
        text = "".join(part if i % 2 else re.sub(r"<[^>]+>|\*", "", part) for i, part in enumerate(text.split("`")))
        slug = first = re.sub(r"[^\w\- ]", "", text.strip().lower()).replace(" ", "-")
        while slug in seen:
            seen[first] += 1
            slug = f"{first}-{seen[first]}"
        seen[slug] = 0
        names.add(slug)
    return names


def anchors_of(full, cache={}):
    if full not in cache:
        cache[full] = anchors_in(open(full, encoding="utf-8").read().splitlines())
    return cache[full]


def check_anchors(changed, markdown, root=ROOT, base=lambda path: None):
    """changed: the files this change touches; markdown: every Markdown file in the repository (paths from the top);
    base(path): the lines of a file at the merge base, or None."""
    changed = {f for f in changed if f.endswith(".md")}
    if not changed:
        return
    for path in markdown:
        try:
            lines = open(os.path.join(root, path), encoding="utf-8").read().splitlines()
        except (UnicodeDecodeError, OSError):
            continue
        fence = None
        for n, line in enumerate(lines, 1):
            mark = re.match(r"\s{0,3}(```|~~~)", line)
            if mark:
                fence = None if fence == mark.group(1) else fence or mark.group(1)
                continue
            if fence:
                continue
            for m in LINK.finditer(line):
                link = m.group(1)
                target, _, name = link.partition("#")
                if not name or re.match(r"[a-z]+:", link) or target.startswith("/") or re.match(r"L\d+(-L\d+)?$", name):
                    continue
                full = os.path.normpath(os.path.join(root, os.path.dirname(path), target) if target
                                        else os.path.join(root, path))
                rel = os.path.relpath(full, root).replace(os.sep, "/")
                if not full.endswith(".md") or not os.path.isfile(full) or not (path in changed or rel in changed):
                    continue
                if unquote(name) in anchors_of(full):
                    continue
                was, there = base(path), base(rel)
                old = (was is not None and there is not None and any(f"]({link})" in x for x in was)
                       and unquote(name) not in anchors_in(there))
                (warns if old else fails).append(f"anchors: {path}:{n}: '{link}' names no heading or anchor in {rel}"
                                                 + (" (already so at --base)" if old else ""))


def fnums(text):
    """'F1–F3, F9' -> ['1', '2', '3', '9'] (v2 Sources numbers, ranges expanded)."""
    out = []
    for m in FRANGE.finditer(text):
        a, b = int(m.group(1)), int(m.group(2) or m.group(1))
        out.extend(str(k) for k in (range(a, b + 1) if 0 <= b - a < 2000 else (a, b)))
    return out


def expand(spec):
    """'F1–F3, F9' -> [1, 2, 3, 9]"""
    out = []
    for part in re.split(r",\s*", spec.strip().rstrip(",")):
        m = re.match(r"F(\d+)(?:[–-]F?(\d+))?$", part.strip())
        if m:
            a, b = int(m.group(1)), int(m.group(2) or m.group(1))
            out.extend(range(a, b + 1) if b - a < 400 else [a, b])
    return out


def module_of(path):
    """Source-map name of a page: 'maths-<page>' for <platform>/maths/<page>.md, else the file name without .md."""
    name = os.path.splitext(os.path.basename(path))[0]
    return "maths-" + name if is_maths_page(path) else name


def is_maths_page(path):
    """<platform>/maths/<page>.md, not the folder's README."""
    parts = path.split("/")
    return (len(parts) == 3 and parts[0] in PLATFORMS and parts[1] == "maths" and parts[2].endswith(".md")
            and parts[2] != "README.md")


def check_citations(path, added):
    platform, module = path.split("/")[0], module_of(path)
    facts = load_facts(platform)
    smap = None
    for n, line in added:
        if not line.lstrip().startswith("Sources:"):
            continue
        body = line.split("Sources:", 1)[1]
        v1 = list(V1REF.finditer(body))
        for m in v1:
            topic, lane, spec = m.group(1), m.group(2), m.group(3)
            prefixes = {f"v1-{topic}-{lane}-F{k}-" for k in expand(spec)}
            have = {pre for pre in prefixes if any(fid.startswith(pre) for fid in facts)}
            missing = sorted(prefixes - have)
            if missing and len(missing) == len(prefixes):
                fails.append(f"citations: {path}:{n}: no fact for {topic} {lane}#{spec}")
            elif missing:
                warns.append(f"citations: {path}:{n}: {len(missing)} of {len(prefixes)} facts in {topic} {lane}#{spec} "
                             f"not found (first: {missing[0]})")
        rest = V1REF.sub("", body)
        nums = fnums(rest)
        if not nums:
            continue
        if smap is None:
            smap = load_map(platform, module)
        if smap is None:
            fails.append(f"citations: {path}:{n}: cites F numbers but {platform}/research/source-maps/{module}.json "
                         "does not exist")
            continue
        for k in nums:
            entry = smap.get(f"F{k}")
            if entry is None:
                fails.append(f"citations: {path}:{n}: F{k} is not in source-maps/{module}.json")
            elif entry.get("fid") not in facts:
                fails.append(f"citations: {path}:{n}: F{k} points to fact {entry.get('fid')}, which is not in "
                             "facts.jsonl")


def digits(text):
    return {m.group(0).replace(",", "") for m in DIGITS.finditer(text)}


DEFAULT_WORDS = re.compile(r"default|pre-?(selected|set|ticked|checked|filled)|already (selected|on|ticked|checked)|"
                           r"automatically (selected|turned on|switched on|enabled|applied|set|included|on\b)|unless you|on unless|"
                           r"starts? (on|off)|(is|are) (turned|switched) on automatically", re.I)


def loose(text):
    """Lower case, no punctuation, plural endings dropped: 'Ad sets, in-content' -> 'ad set in content'."""
    words = re.sub(r"[^a-z0-9+%]+", " ", text.lower().replace("&", " and ").replace("\u2019", "'")).split()
    return " ".join(w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w for w in words)


def check_settings_row(path, n, row, claims):
    """A row of a settings table: options are named by a cited fact, the default by one that calls it a default,
    and numbers are in the cited facts."""
    has = lambda t: bool(loose(t)) and any(f" {loose(t)} " in f" {loose(c)} " for c in claims)
    spelled = lambda t: {WORDS[w] for w in re.findall(r"[a-z]+", t.lower()) if w in WORDS}
    pool = set().union(*(digits(c) | spelled(c) | ({"1"} if re.search(r"\b(once|single)\b", c, re.I) else set())
                         | ({"2"} if re.search(r"\btwice\b", c, re.I) else set()) for c in claims))
    options = [o for o in row["Options"].split("; ") if o and o != "\u2014"]
    for o in options:
        if not has(o.replace("\\|", "|")):
            fails.append(f"reference: {path}:{n}: option '{o}' is in none of the cited facts")
    default = row["Default"]
    if default != "Not stated":
        stated = [c for c in claims if DEFAULT_WORDS.search(c)]
        for part in default.split("; "):
            value = re.sub(r"\s*\([^()]*\)\s*$", "", part).strip()
            if not any(f" {loose(value)} " in f" {loose(c)} " for c in stated):
                fails.append(f"reference: {path}:{n}: no cited fact gives '{value}' as a default")
    text = " ".join(row.get(k, "") for k in ("Setting", "Options", "Default", "What it changes"))
    missing = sorted(digits(text) - pool)
    if missing:
        fails.append(f"reference: {path}:{n}: {', '.join(missing)} not in the cited facts")


def check_reference(path, added):
    """Reference tables (| Limit | Value | ... | Source |): each added row's value must be in a fact it cites."""
    platform, module = path.split("/")[0], os.path.splitext(os.path.basename(path))[0]
    facts, smap = load_facts(platform), load_map(platform, module) or {}
    lines = open(os.path.join(ROOT, path), encoding="utf-8").read().splitlines()
    for n, line in added:
        if not line.startswith("|"):
            continue
        top = n - 1
        while top > 0 and lines[top - 1].startswith("|"):
            top -= 1
        names = [c.strip() for c in lines[top].strip().strip("|").split("|")]
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
        settings = "Options" in names and "Default" in names
        if ("Value" not in names and not settings) or "Source" not in names or len(cells) != len(names) or cells == names \
                or set(line) <= set("|-: "):
            continue
        claims = []
        for k in fnums(cells[names.index("Source")]):
            e = smap.get(f"F{k}")
            if e is None or e.get("fid") not in facts:
                fails.append(f"reference: {path}:{n}: F{k} is not in source-maps/{module}.json or facts.jsonl")
            else:
                claims.append(facts[e["fid"]].get("claim", ""))
        if not claims:
            fails.append(f"reference: {path}:{n}: the row cites no fact")
            continue
        if settings:
            check_settings_row(path, n, dict(zip(names, cells)), claims)
            continue
        value = cells[names.index("Value")]
        spelled = lambda t: {WORDS[w] for w in re.findall(r"[a-z]+", t.lower()) if w in WORDS}
        squash = lambda t: " ".join(t.lower().replace(",", " ").split())
        want = digits(value) or spelled(value)
        found = any(want <= digits(c) | spelled(c) for c in claims) if want else \
            bool(value) and any(squash(value) in squash(c) for c in claims)
        if not found:
            fails.append(f"reference: {path}:{n}: value '{value}' is in none of the cited facts")


def check_facts(path, added):
    """Added lines must be complete; a fact ID may not repeat anywhere in the file. Older facts (before
    verified_at existed) are left as they are."""
    first = {}
    for n, line in enumerate(open(os.path.join(ROOT, path), encoding="utf-8"), 1):
        try:
            first.setdefault(json.loads(line).get("fid"), n)
        except json.JSONDecodeError:
            pass
    seen = {}
    for n, line in added:
        if not line.strip():
            continue
        try:
            d = json.loads(line)
        except json.JSONDecodeError as e:
            fails.append(f"facts: {path}:{n}: not valid JSON ({e.msg})")
            continue
        if first.get(d.get("fid"), n) != n:
            fails.append(f"facts: {path}:{n}: fact ID {d.get('fid')} is already used on line {first[d.get('fid')]}")
        miss = [k for k in REQUIRED if not d.get(k)]
        if miss:
            fails.append(f"facts: {path}:{n}: missing {', '.join(miss)}")
        if "url" not in d and "source" not in d:
            fails.append(f"facts: {path}:{n}: needs a url (or a source label when there is no public page)")
        if d.get("tier") and d["tier"] not in TIERS:
            fails.append(f"facts: {path}:{n}: tier '{d['tier']}' is not one of {sorted(TIERS)}")
        if d.get("verified_at") and not re.match(r"\d{4}-\d\d-\d\d", str(d["verified_at"])):
            fails.append(f"facts: {path}:{n}: verified_at '{d['verified_at']}' is not a date (yyyy-mm-dd)")
        fid = d.get("fid")
        if fid in seen:
            fails.append(f"facts: {path}:{n}: fact ID {fid} repeats line {seen[fid]}")
        seen[fid] = n


def check_source_map(path):
    platform = path.split("/")[0]
    facts = load_facts(platform)
    try:
        m = json.load(open(os.path.join(ROOT, path), encoding="utf-8"))
    except json.JSONDecodeError as e:
        fails.append(f"facts: {path}: not valid JSON ({e.msg})")
        return
    for key, entry in m.items():
        if isinstance(entry, dict) and entry.get("fid") not in facts:
            fails.append(f"citations: {path}: {key} points to fact {entry.get('fid')}, not in facts.jsonl")


def check_quotes(path, added):
    for n, line in added:
        text = re.sub(r"`[^`]*`", "", line)
        for m in QUOTE.finditer(text):
            words = len(m.group(1).split())
            if words > 15:
                fails.append(f"quotes: {path}:{n}: a quotation of {words} words (at most 15): "
                             f"'{m.group(1)[:60]}...'")


def check_private(path, added_or_all):
    ban = [w for w in os.environ.get("KB_BAN_WORDS", "").split(",") if w.strip()]
    pats = [(f"banned word #{i + 1}", re.compile(rf"(?<![A-Za-z0-9]){re.escape(w.strip())}(?![A-Za-z0-9])", re.I))
            for i, w in enumerate(ban)]
    pats += [("home-folder path", re.compile(r"/User[s]/[A-Za-z]|/home/[a-z]")),
             ("ad-account ID", re.compile(r"\bact[_=]\d{6,}"))]
    if path.startswith(".github/scripts/"):
        pats = pats[:len(ban)]  # this script names the patterns themselves
    for label, rx in pats:
        if rx.search(path):
            fails.append(f"private: {path}: file name matches a {label}")
        for n, line in added_or_all:
            if rx.search(line):
                fails.append(f"private: {path}:{n}: matches a {label}")  # never print the word itself
                break


def check_maths_examples(root=ROOT):
    """Run every <platform>/maths/examples/*.py with --check. Each script reads its page and exits non-zero when a
    worked-example number differs from what the script computes."""
    for platform in PLATFORMS:
        folder = os.path.join(root, platform, "maths", "examples")
        if not os.path.isdir(folder):
            continue
        for name in sorted(os.listdir(folder)):
            if not name.endswith(".py") or name.startswith("_"):
                continue
            rel = f"{platform}/maths/examples/{name}"
            try:
                r = subprocess.run([sys.executable, "-I", os.path.join(folder, name), "--check"], capture_output=True,
                                   text=True, timeout=120, cwd=root)
            except subprocess.TimeoutExpired:
                fails.append(f"maths: {rel} --check took more than 120 seconds")
                continue
            if r.returncode != 0:
                last = (r.stdout.strip().splitlines() or r.stderr.strip().splitlines() or ["(no output)"])[-1]
                fails.append(f"maths: {rel} --check failed (exit {r.returncode}): {last[:200]}")


def norm_num(s):
    s = s.rstrip(".,").replace(",", "")
    return s


def check_numbers(path, added):
    """Advisory: numbers in added module sentences that none of the block's cited facts contain."""
    platform, module = path.split("/")[0], module_of(path)
    lines = open(os.path.join(ROOT, path), encoding="utf-8").read().splitlines()
    facts, smap = load_facts(platform), load_map(platform, module) or {}
    for n, line in added:
        s = line.strip()
        if (not s or s.startswith(("#", "Sources:", "|", "```", "Verified on")) or "[I]" in s
                or not NUMBER.search(s)):
            continue
        src = next((lines[i] for i in range(n, len(lines)) if lines[i].lstrip().startswith("Sources:")), "")
        claims = []
        for k in fnums(V1REF.sub("", src)):
            e = smap.get(f"F{k}")
            if e and e.get("fid") in facts:
                claims.append(facts[e["fid"]].get("claim", ""))
        for m in V1REF.finditer(src):
            for k in expand(m.group(3)):
                pre = f"v1-{m.group(1)}-{m.group(2)}-F{k}-"
                claims += [d.get("claim", "") for fid, d in facts.items() if fid.startswith(pre)]
        if not claims:
            continue
        pool = " ".join(claims).replace(",", "")
        text = re.sub(r"\]\([^)]*\)|§[\d.]+|\b\d\d-[a-z-]+\b|\bF\d+\b|\bT\d\d\b", "", s)
        missing = [x for x in (norm_num(t) for t in NUMBER.findall(text)) if len(x.rstrip("%")) > 1 and x not in pool]
        if missing:
            warns.append(f"numbers: {path}:{n}: {', '.join(sorted(set(missing))[:5])} not in the cited facts")


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--base", default="origin/main")
    a.add_argument("--all", action="store_true", help="check every file, not only the changes")
    o = a.parse_args()
    if o.all:
        files, mb = changed_files(o.base, True), None
    else:
        files, mb = changed_files(o.base, False)
    files = [f for f in files if os.path.exists(os.path.join(ROOT, f))]
    touched = {f.split("/")[0] for f in files if f.split("/")[0] in PLATFORMS}
    if not os.environ.get("KB_BAN_WORDS"):
        warns.append("private: KB_BAN_WORDS is not set, so only the generic patterns were checked")
    check_structure(touched)
    check_maths_examples()
    check_anchors(files, git("ls-files", "-co", "--exclude-standard", "--", "*.md").splitlines(),
                  base=lambda p: git("show", f"{mb}:{p}").splitlines() if mb and p in base_files(mb) else None)
    for f in files:
        full = os.path.join(ROOT, f)
        try:
            all_lines = list(enumerate(open(full, encoding="utf-8").read().splitlines(), 1))
        except (UnicodeDecodeError, OSError):
            check_private(f, [])
            continue
        added = all_lines if mb is None else added_lines(f, mb)
        check_private(f, added)
        if f.endswith(".md"):
            check_links(f)
            check_quotes(f, added)
            if f.split("/")[0] in PLATFORMS and f.count("/") == 1 and re.match(r"\d\d-", os.path.basename(f)):
                check_citations(f, added)
                check_numbers(f, added)
            elif f.split("/")[0] in PLATFORMS and f.split("/")[1] == "reference":
                check_citations(f, added)
                check_reference(f, added)
            elif is_maths_page(f):
                check_citations(f, added)
                check_numbers(f, added)
        elif f.endswith("research/facts.jsonl"):
            check_facts(f, added)
        elif "/research/source-maps/" in f and f.endswith(".json"):
            check_source_map(f)
    report = [f"Checked {len(files)} file(s) against {'everything' if mb is None else o.base}."]
    report += [f"FAIL {x}" for x in fails] + [f"note {x}" for x in warns[:80]]
    if len(warns) > 80:
        report.append(f"note ... and {len(warns) - 80} more notes")
    report.append(f"{len(fails)} blocking problem(s), {len(warns)} note(s).")
    print("\n".join(report))
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as fh:
            fh.write("### Pull request checks\n\n```\n" + "\n".join(report) + "\n```\n")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
