#!/usr/bin/env python3
"""Flag numbers in a module that none of its cited facts contain.

  python3 audit_numbers.py MODULE.md --kb kb.sqlite [--out flagged.md] [--min-number 10] [--json]
  python3 audit_numbers.py meta/04-bidding-budget.md --facts meta/research/facts.jsonl   # published module
For each block of the module (text ending in a 'Sources:' line) it takes every sentence
with a number, collects the facts that Sources line cites, and flags the sentence if any of
its numbers is in none of them. Internal drafts cite 'T04 official#F1-F2, F11; official-dev#F3'
(--kb). Published modules cite module-local numbers 'F1–F5, F10; F29' that
source-maps/<module>.json maps to facts of facts.jsonl (--facts; --source-maps defaults to the
source-maps folder beside it); a fact found elsewhere is then shown by its number in this
module's map when it has one (add it to the Sources line), else by its fact ID.
Each unmatched number gets a severity:
  FOUND-ELSEWHERE  the number is in a fact that is NOT cited (same topic as the Sources line first,
                   then the whole kb): a citation gap; the fact id is shown.
  NOT-FOUND        in no fact at all: a possible error. Reported as its own rate.
  I-TEXT           a sentence in [I] text (outside worked examples) holds a number that is in a fact the Sources
                   line does NOT cite: a citation gap hidden in interpretation, or our own number that happens to
                   equal a real one. Reported for review, outside the flag rate. Numbers in [I] text that are in
                   no fact (our own reasoning) and numbers in worked examples are not reported.
A sentence is NOT-FOUND if any of its numbers is. Output is a table: NOT-FOUND rows first, then FOUND-ELSEWHERE,
then I-TEXT.
Skipped on purpose (counted in the summary):
  worked examples   a sentence tagged [I]; a paragraph that opens with an example marker
                    ('Worked example', 'Example', 'Illustration', or an [I] tag) and every paragraph or
                    table after it until the next heading or the next paragraph carrying a [M]/[P]/[E]...
                    tag (or 'Sources:'); sentences saying 'for example' / 'example:'. A marker paragraph
                    that itself carries [M]/[P] and no [I] (Meta's own example) is checked normally.
  cross-references  (2.5 of 01), section 2.6.5, §2.6, module 04, 01-system-model, R76, F12, list numbering,
                    and the module's own section numbers; bare years ('since 2025') but NOT real dates
                    (2026-05-01, 11 March 2024), which must match.
  labels            lists of module numbers ('modules 06, 20 and 21', 'Modules these changes feed into: 06
                    and 21'), a table column headed Module(s), and quarter or half-year labels (Q3, H2).
  calculations      sentences with = / x / ÷ (--keep-arithmetic checks them).
Normalised: 1,000 = 1000 = 1k, 10% = 10 percent, ISO dates = 'March 11, 2024', spelled numbers in facts count
(two to twelve, the tens, hundred, and 'one' for 1).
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
# module numbers are cross-references, not claims: 'modules 06, 20, and 21' (a list ending in and/or) and a label
# ending in a colon before a list of two or more ('Modules these changes feed into: 06, 20 and 21')
_MOD_LIST = re.compile(r"\bmodules?\s+\d{2}(?:\s*,\s*\d{2})*\s*,?\s*(?:and|or|&)\s+\d{2}\b"
                       r"|\bmodules?\b[^.:\n]{0,60}:\s*\d{2}(?:\s*(?:,|and|or|&)\s*(?:(?:and|or)\s+)?\d{2})+\b", re.I)
_MOD_COL = re.compile(r"\bmodules?\b", re.I)
_PERIOD_LABEL = re.compile(r"\b[QH][1-4]\b")  # Q3 2026, H2 2024: a period label, not a count
_EX_START = re.compile(r"\W*(?:worked\s+)?(?:numeric\s+)?(?:example|illustration)\b", re.I)


def fact_numbers(text):
    """Numbers a fact holds, spelled ones included; 'one' counts as 1 (kitlib's word list starts at two)."""
    nums = K.numbers_in(text, words=True)
    if re.search(r"\bone\b", text or "", re.I):
        nums.add("1")
    return nums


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
    """Return [(line, sentence, skip)] for one block. skip is False (checked), "example" (a worked example opened
    by a word such as 'Example' or 'Illustration', or a 'for example' sentence) or "i" (other [I] text)."""
    out = []
    in_ex = bool(MARKER_HEAD.search(block.get("heading", "")))
    word_ex = in_ex  # the running example was opened by a marker word, not only by an [I] tag
    for n, table, lines in paragraphs(block):
        raw = " ".join(l.strip() for l in lines)
        has_i = bool(TAG_I.search(raw))
        real = bool(TAG_REAL.search(raw)) or "Sources:" in raw
        head = clean(lines[0])[:70]
        by_word = not table and bool(MARKER_HEAD.search(head))
        marker = by_word or (not table and bool(TAG_I.search(raw[:100])))
        if marker and real and not has_i:
            in_ex = word_ex = False  # Meta's own worked example: real numbers, check normally
            skip_all = False
        elif marker:
            in_ex, word_ex = True, by_word
            skip_all = True
        elif in_ex and real and not has_i:
            in_ex = word_ex = False
            skip_all = False
        else:
            skip_all = in_ex
        if table:
            rows_ = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines]
            # a column whose header marks it as an example ([I] or "example") holds our own arithmetic
            ex_cols = {i for i, c in enumerate(rows_[0]) if TAG_I.search(c) or re.search(r"\bexamples?\b", c, re.I)}
            # a column headed Module(s) holds cross-references (which modules a change updates), not claims
            ex_cols |= {i for i, c in enumerate(rows_[0]) if _MOD_COL.search(c)}
            units = [" ; ".join(c for i, c in enumerate(r) if c and i not in ex_cols) for r in rows_]
        else:
            units = _SPLIT.split(re.sub(r"^\s*(?:[-*+]\s+)?\d{1,2}[.)]\s+", "", raw))
        sent_ex = False  # a sentence inside an [I] paragraph that opens a worked example ('Worked example: ...')
        for u in units:
            if not u.strip():
                continue
            if not table and skip_all and _EX_START.match(clean(u)):
                sent_ex = True
            if EX_SENT.search(u) or (skip_all and (word_ex or sent_ex)):
                skip = "example"
            elif skip_all or TAG_I.search(u):
                skip = "i"
            else:
                skip = False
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


def audit(path, index, fact_text, min_number=0, keep_arithmetic=False, num_index=None, block_level=6, ref_modules=(),
          module_nums=None):
    """fact_text: {(topic, lane, fid): number-set}. Returns (rows, stats)."""
    num_index = num_index if num_index is not None else build_num_index(fact_text)
    rows = []
    stats = {"numeric": 0, "flagged": 0, "not_found": 0, "found_elsewhere": 0, "uncited_numeric": 0, "blocks": 0,
             "numbers": 0, "numbers_flagged": 0, "arithmetic_skipped": 0, "example_skipped": 0, "module_quoted": 0,
             "i_text_gaps": 0}
    strip = section_ref_stripper(path, ref_modules)
    base = K.resolution_counts(index)

    def numbers(s):
        if strip:
            s = strip.sub(" ", s)
        s = _PERIOD_LABEL.sub(" ", _MOD_LIST.sub(" ", s))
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
        cited, topics = index.cite(path, b["sources"])
        pool = set()
        for key in cited:
            pool |= fact_text.get(key, set())
        for n, s, skip in sents:
            nums = numbers(s)
            if not nums:
                continue
            if skip:
                stats["example_skipped"] += 1
                # [I] text is not a claim, but a number taken from an uncited fact is a hidden citation gap.
                # Worked examples are left alone: their invented numbers often equal some fact's number by chance.
                if skip == "example" or (not keep_arithmetic and ARITH.search(s)):
                    continue
                gaps = {}
                for x in sorted(nums - pool, key=lambda x: (len(x), x)):
                    keys = [k for k in num_index.get(x, ()) if k not in cited]
                    same = [k for k in keys if k[0] in topics]
                    if keys:
                        gaps[x] = [index.label(path, k) + ("" if same else " (other topic)") for k in sorted(same or keys)[:2]]
                if gaps:
                    stats["i_text_gaps"] += 1
                    rows.append({"line": n, "section": b["heading"], "sentence": s, "missing": list(gaps),
                                 "severity": "I-TEXT", "found": gaps, "cited_facts": len(cited)})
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
                    found[x] = [index.label(path, k) + ("" if same else " (other topic)") for k in pick[:2]]
                else:
                    found[x] = []
                    worst = "NOT-FOUND"
            stats["flagged"] += 1
            stats["numbers_flagged"] += len(missing)
            stats["not_found" if worst == "NOT-FOUND" else "found_elsewhere"] += 1
            rows.append({"line": n, "section": b["heading"], "sentence": s, "missing": missing,
                         "severity": worst, "found": found, "cited_facts": len(cited)})
    order = {"NOT-FOUND": 0, "FOUND-ELSEWHERE": 1, "I-TEXT": 2}
    rows.sort(key=lambda r: (order[r["severity"]], r["line"]))
    _l, stats["numbers_cited"], stats["numbers_resolved"] = (
        now - was for now, was in zip(K.resolution_counts(index), base))
    stats["resolution"] = K.resolution_note(index, base)
    return rows, stats


def summary(name, st):
    n = st["numeric"] or 1
    return ("audit_numbers %s: %d numeric sentences checked in %d cited blocks; flagged %d (%.1f%%): "
            "NOT-FOUND %d (%.1f%%), FOUND-ELSEWHERE %d (%.1f%%). Skipped: %d examples, %d calculations; "
            "%d numeric sentences in uncited text%s%s" % (
                name, st["numeric"], st["blocks"], st["flagged"], 100 * st["flagged"] / n,
                st["not_found"], 100 * st["not_found"] / n, st["found_elsewhere"], 100 * st["found_elsewhere"] / n,
                st["example_skipped"], st["arithmetic_skipped"], st["uncited_numeric"],
                "; %d quote the published module" % st["module_quoted"] if st.get("module_quoted") else "",
                "; I-TEXT %d ([I] sentences with a number from an uncited fact; not in the flag rate)"
                % st["i_text_gaps"] if st.get("i_text_gaps") else "")
            + (". " + st["resolution"] if st.get("resolution") else ""))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("module", help="module Markdown file")
    data = ap.add_mutually_exclusive_group(required=True)
    data.add_argument("--kb", help="kb.sqlite (read-only), for internal drafts citing 'T04 official#F12'")
    data.add_argument("--facts", help="published <platform>/research/facts.jsonl, for modules citing 'F1–F5, F10'")
    ap.add_argument("--source-maps", help="with --facts: folder of <module>.json maps (default: source-maps/ beside it)")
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
    if a.source_maps and not a.facts:
        return K.die("--source-maps needs --facts")
    if a.kb:
        facts = K.load_facts(kb_path=a.kb)
        index = K.LaneIndex(facts)
    else:
        facts, index = K.published_index(a.facts, a.source_maps)
    fact_text = {(f["topic"], f["lane"], f["fid"]): fact_numbers(f["claim"] + " " + f["note"]) for f in facts}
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
