#!/usr/bin/env python3
"""Flag numbers in a module that none of its cited facts contain.

  python3 audit_numbers.py MODULE.md --kb kb.sqlite [--out flagged.md] [--min-number 10] [--json]
For each block of the module (text ending in a 'Sources:' line) it takes every sentence
with a number, collects the facts that Sources line cites (e.g. 'T04 official#F1-F2, F11;
official-dev#F3'), and flags the sentence if any of its numbers is in none of them.
Each unmatched number gets a severity:
  FOUND-ELSEWHERE  the number is in a fact that is NOT cited (same topic as the Sources line first,
                   then the whole kb): a citation gap; the fact id is shown.
  NOT-FOUND        in no fact at all: a possible error. Reported as its own rate.
A sentence is NOT-FOUND if any of its numbers is. Output is a table, NOT-FOUND rows first.
Skipped on purpose (counted in the summary):
  worked examples   a sentence tagged [I]; a paragraph that opens with an example marker
                    ('Worked example', 'Example', 'Illustration', or an [I] tag) and every paragraph or
                    table after it until the next heading or the next paragraph carrying a [M]/[P]/[E]...
                    tag (or 'Sources:'); sentences saying 'for example' / 'example:'. A marker paragraph
                    that itself carries [M]/[P] and no [I] (Meta's own example) is checked normally.
  cross-references  (2.5 of 01), section 2.6.5, §2.6, module 04, 01-system-model, R76, F12, list numbering,
                    and the module's own section numbers; bare years ('since 2025') but NOT real dates
                    (2026-05-01, 11 March 2024), which must match.
  calculations      sentences with = / x / ÷ (--keep-arithmetic checks them).
Normalised: 1,000 = 1000 = 1k, 10% = 10 percent, ISO dates = 'March 11, 2024', spelled numbers in facts count.
Text after a section's last Sources line is 'uncited' and only counted.
"""
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
# tools/select.py must never shadow the stdlib "select": load stdlib first, then add tools/ last.
sys.path[:] = [p for p in sys.path if os.path.abspath(p or os.getcwd()) != _HERE]
import selectors  # noqa: E402,F401
sys.path.append(_HERE)

import argparse
import json
import re

import kitlib as K  # noqa: E402

_BULLET = re.compile(r"^\s*(?:[-*+>]\s+|\d+[.)]\s+)+")
_ITEM = re.compile(r"^\s*(?:[-*+]\s+|\d+[.)]\s+)")
_SEP = re.compile(r"^[\s|:\-]+$")
_SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z(\"'`\[“*])")
TAG_I = re.compile(r"\[I\]")
TAG_REAL = re.compile(r"\[(?:M|P|E|S|A|K)\]")
MARKER_HEAD = re.compile(r"\bexample|illustration", re.I)
EX_SENT = re.compile(r"\bfor example\b|\bexample\s*:", re.I)
ARITH = re.compile(r"[÷×]|\s=\s|\d\s*[x*]\s*\d")
_MONTH = (r"(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|jul(?:y)?|aug(?:ust)?|"
          r"sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)")
_YEAR = re.compile(r"(?<![\d.,/-])((?:19|20)\d\d)(?![\d]|-\d|\.\d|,\d)")
_MONTH_BEFORE = re.compile(_MONTH + r"\.?\s*(?:\d{1,2}(?:st|nd|rd|th)?,?\s*)?$", re.I)


def clean(line):
    line = _BULLET.sub("", line)
    line = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", line)  # links -> text
    line = re.sub(r"`?\[(?:M|E|P|S|A|K|I|UI|AI answer)\]`?", " ", line)  # tier tags
    line = re.sub(r"(?<=\d)\s*[*x\u00d7]\s*(?=\d)", "\u00d7", line)  # 720*1280 / 720x1280 -> 720×1280, not 7201280
    return re.sub(r"[*_`]{1,3}", "", line).strip()


def strip_bare_years(s):
    """Drop years that are not part of a date ('since 2025'); keep 'March 2024', 2026-05-01."""
    def repl(m):
        return m.group(0) if _MONTH_BEFORE.search(s[max(0, m.start() - 14):m.start()]) else " "
    return _YEAR.sub(repl, s)


def paragraphs(block):
    """Group a block's lines into paragraphs: [(first_line_no, is_table, [raw lines])]."""
    paras, cur, fence = [], None, False
    for n, raw in block["lines"]:
        if raw.lstrip().startswith("```"):
            fence = not fence
            cur = None
            continue
        if fence or _SEP.match(raw):
            continue
        if not raw.strip():
            cur = None
            continue
        table = raw.lstrip().startswith("|")
        if cur is None or cur[1] != table or (not table and _ITEM.match(raw)):
            cur = (n, table, [])
            paras.append(cur)
        cur[2].append(raw)
    return paras


def block_sentences(block):
    """Return [(line, sentence, skipped_as_example)] for one block."""
    out = []
    in_ex = bool(MARKER_HEAD.search(block.get("heading", "")))
    for n, table, lines in paragraphs(block):
        raw = " ".join(l.strip() for l in lines)
        has_i = bool(TAG_I.search(raw))
        real = bool(TAG_REAL.search(raw)) or "Sources:" in raw
        head = clean(lines[0])[:70]
        marker = not table and (bool(MARKER_HEAD.search(head)) or bool(TAG_I.search(raw[:100])))
        if marker and real and not has_i:
            in_ex = False  # Meta's own worked example: real numbers, check normally
            skip_all = False
        elif marker:
            in_ex = True
            skip_all = True
        elif in_ex and real and not has_i:
            in_ex = False
            skip_all = False
        else:
            skip_all = in_ex
        if table:
            rows_ = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines]
            # a column whose header marks it as an example ([I] or "example") holds our own arithmetic
            ex_cols = {i for i, c in enumerate(rows_[0]) if TAG_I.search(c) or re.search(r"\bexamples?\b", c, re.I)}
            units = [" ; ".join(c for i, c in enumerate(r) if c and i not in ex_cols) for r in rows_]
        else:
            units = _SPLIT.split(re.sub(r"^\s*(?:[-*+]\s+)?\d{1,2}[.)]\s+", "", raw))
        for u in units:
            if not u.strip():
                continue
            skip = skip_all or bool(TAG_I.search(u)) or bool(EX_SENT.search(u))
            c = clean(u)
            if c:
                out.append((n, c, skip))
    return out


_INTRO = r"(?:\bsee|\bin|\bwith|\band|\bor|\bof|\bto|\bfrom|\bper|\bcompatible|\bconsistent|\bsections?|\bmodule(?:'s)?|§)\s*"


def section_ref_stripper(path, extra_paths=()):
    """Regex removing references to this module's own sections: '(2.3)', 'see 2.3', 'Compatible with 2.2.4',
    'Consistent with 2.1 and 2.11'. A dotted number counts as a reference when it is a heading number of the
    module and sits in parentheses or after a linking word; three-part numbers (2.6.5) after a linking word
    or in parentheses are always references."""
    nums = set()
    for p in [path] + list(extra_paths):
        with open(p, encoding="utf-8", errors="replace") as fh:
            for line in fh:
                # dotted heading numbers only (2.3, 2.6.5): a bare '2' from '## 2. Mechanics' or '20' from
                # '# 20 — Title' would strip real values such as 'up to 7 days'
                m = re.match(r"#+\s+(\d+(?:\.\d+)+)\b", line)
                if m:
                    nums.add(re.escape(m.group(1)))
    alt = "|".join(sorted(nums, key=len, reverse=True)) or r"(?!)"
    triple = r"\d+\.\d+\.\d+"
    one = "(?:%s|%s)" % (alt, triple)
    many = r"%s(?:\s*(?:,|and|or)\s*%s)*" % (one, one)
    rng = r"%s\s*[-\u2013]\s*%s" % (one, one)
    # also: a table cell or a parenthesis holding only section numbers or a range ('2.4', '(2.1–2.4)'), and 'the 2.4 table'
    # and a table cell that starts with section numbers followed by a title, a note or 'below' ('2.1 (who sees an ad)',
    # '2.3 The assets', '2.1 below'); a lower-case word after the number ('2.5 times') is not a reference
    return re.compile(r"\(\s*(?:%s|%s)\s*\)|%s%s(?!\d|\.\d)|(?:^|(?<=; ))(?:%s|%s)\s*(?=;|$)|\bthe (?:%s) (?:table|section|list)"
                      r"|(?:^|(?<=; ))(?:%s)(?=\s*(?:\(|below\b|above\b|(?-i:[A-Z])))"
                      % (rng, many, _INTRO, many, rng, many, alt, many), re.I)


def build_num_index(fact_text):
    idx = {}
    for key, nums in fact_text.items():
        for x in nums:
            idx.setdefault(x, []).append(key)
    return idx


def fid_str(key):
    return "%s %s#%s" % key if key[0] else "%s#%s" % (key[1], key[2])


def audit(path, index, fact_text, min_number=0, keep_arithmetic=False, num_index=None, block_level=6, ref_modules=(),
          module_nums=None):
    """fact_text: {(topic, lane, fid): number-set}. Returns (rows, stats)."""
    num_index = num_index if num_index is not None else build_num_index(fact_text)
    rows = []
    stats = {"numeric": 0, "flagged": 0, "not_found": 0, "found_elsewhere": 0, "uncited_numeric": 0, "blocks": 0,
             "numbers": 0, "numbers_flagged": 0, "arithmetic_skipped": 0, "example_skipped": 0, "module_quoted": 0}
    strip = section_ref_stripper(path, ref_modules)

    def numbers(s):
        if strip:
            s = strip.sub(" ", s)
        # our own freshness stamp ('as of December 2026'), not a claim from a source
        s = re.sub(r"\b(?:as of|(?:as )?read(?: in| on)?|checked(?: in| on)?) " + _MONTH + r"\.?\s+\d{4}\b", " ", s, flags=re.I)
        s = re.sub(r"\b(?:read|checked)(?: on)? \d{4}-\d\d-\d\d\b", " ", s, flags=re.I)
        nums = K.numbers_in(strip_bare_years(s))
        if min_number:
            nums = {x for x in nums if not (re.fullmatch(r"\d+", x) and float(x) < min_number)}
        return nums

    for b in K.module_blocks(path, block_level):
        sents = block_sentences(b)
        if b["sources"] is None:
            for _n, s, skip in sents:
                if not skip and numbers(s):
                    stats["uncited_numeric"] += 1
            continue
        stats["blocks"] += 1
        refs = K.parse_sources(b["sources"])
        cited = index.resolve(refs)
        topics = {r[0] for r in refs if r[0]}
        pool = set()
        for key in cited:
            pool |= fact_text.get(key, set())
        for n, s, skip in sents:
            nums = numbers(s)
            if not nums:
                continue
            if skip:
                stats["example_skipped"] += 1
                continue
            if not keep_arithmetic and ARITH.search(s):
                stats["arithmetic_skipped"] += 1
                continue
            stats["numeric"] += 1
            stats["numbers"] += len(nums)
            missing = sorted(nums - pool, key=lambda x: (len(x), x))
            if not missing:
                continue
            # an update supplement quoting the published module ("the module says 50 per ad set")
            if module_nums and re.search(r"\bmodule\b", s, re.I) and all(x in module_nums for x in missing):
                stats["module_quoted"] += 1
                continue
            found, worst = {}, "FOUND-ELSEWHERE"
            for x in missing:
                keys = [k for k in num_index.get(x, ()) if k not in cited]
                same = [k for k in keys if k[0] in topics]
                pick = sorted(same or keys)
                if pick:
                    found[x] = [fid_str(k) + ("" if same else " (other topic)") for k in pick[:2]]
                else:
                    found[x] = []
                    worst = "NOT-FOUND"
            stats["flagged"] += 1
            stats["numbers_flagged"] += len(missing)
            stats["not_found" if worst == "NOT-FOUND" else "found_elsewhere"] += 1
            rows.append({"line": n, "section": b["heading"], "sentence": s, "missing": missing,
                         "severity": worst, "found": found, "cited_facts": len(cited)})
    rows.sort(key=lambda r: (r["severity"] != "NOT-FOUND", r["line"]))
    return rows, stats


def summary(name, st):
    n = st["numeric"] or 1
    return ("audit_numbers %s: %d numeric sentences checked in %d cited blocks; flagged %d (%.1f%%): "
            "NOT-FOUND %d (%.1f%%), FOUND-ELSEWHERE %d (%.1f%%). Skipped: %d examples, %d calculations; "
            "%d numeric sentences in uncited text%s" % (
                name, st["numeric"], st["blocks"], st["flagged"], 100 * st["flagged"] / n,
                st["not_found"], 100 * st["not_found"] / n, st["found_elsewhere"], 100 * st["found_elsewhere"] / n,
                st["example_skipped"], st["arithmetic_skipped"], st["uncited_numeric"],
                "; %d quote the published module" % st["module_quoted"] if st.get("module_quoted") else ""))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("module", help="module Markdown file")
    ap.add_argument("--kb", required=True, help="kb.sqlite (read-only)")
    ap.add_argument("--out", help="write the report here (default stdout)")
    ap.add_argument("--min-number", type=int, default=0,
                    help="ignore bare integers below N (e.g. 10 skips 'step 2', 'two ad sets'); default 0 = keep all")
    ap.add_argument("--keep-arithmetic", action="store_true",
                    help="also check sentences with = / x / calculations (skipped by default: derived numbers)")
    ap.add_argument("--max-rows", type=int, default=0, help="print at most N flagged rows (0 = all)")
    ap.add_argument("--json", action="store_true", help="JSONL instead of a table")
    ap.add_argument("--block-level", type=int, default=6,
                    help="heading level that starts a cited block (3 for v2 drafts: one Sources line per ### sub-section)")
    ap.add_argument("--ref-modules", nargs="*", default=[],
                    help="other module files whose heading numbers count as section references (for update supplements: "
                         "all published modules)")
    ap.add_argument("--published", help="the published module an update supplement updates: numbers it holds count as "
                                        "found in sentences that mention 'module'")
    a = ap.parse_args(argv)
    facts = K.load_facts(kb_path=a.kb)
    index = K.LaneIndex(facts)
    fact_text = {(f["topic"], f["lane"], f["fid"]): K.numbers_in(f["claim"] + " " + f["note"], words=True)
                 for f in facts}
    mnums = K.numbers_in(open(a.published, encoding="utf-8").read(), words=True) if a.published else None
    rows, st = audit(a.module, index, fact_text, a.min_number, a.keep_arithmetic, block_level=a.block_level,
                     ref_modules=a.ref_modules, module_nums=mnums)
    head = summary(os.path.basename(a.module), st)
    shown = rows[: a.max_rows] if a.max_rows else rows
    out = open(a.out, "w", encoding="utf-8") if a.out else sys.stdout
    try:
        if a.json:
            for r in shown:
                out.write(json.dumps(r, ensure_ascii=False) + "\n")
        else:
            out.write("<!-- %s -->\n\n| severity | line | section | sentence | numbers (where else) |\n|---|---|---|---|---|\n"
                      % head)
            for r in shown:
                s = r["sentence"].replace("|", "/")
                s = s if len(s) <= 240 else s[:239] + "…"
                nums = "; ".join("%s -> %s" % (x, ", ".join(r["found"][x]) if r["found"][x] else "NOT-FOUND")
                                 for x in r["missing"])
                out.write("| %s | %d | %s | %s | %s |\n" % (r["severity"], r["line"], r["section"][:40].replace("|", "/"),
                                                          s, nums))
    finally:
        if a.out:
            out.close()
    print(head, file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
