#!/usr/bin/env python3
"""Check that every fact's quote really appears in its source page.

  python3 verify_quotes.py --db corpus.sqlite facts.jsonl [--out checked.jsonl]
Input JSONL: at least fid, url, quote per line. Both sides are normalised (NFC,
whitespace, smart quotes/dashes, case, markdown * and backticks). A fact is
  exact  - normalised quote is a substring of the page text      (score 1.0)
  fuzzy  - best difflib ratio over sliding windows of the quote's length >= --min-ratio (0.92)
  no     - otherwise, or the URL is not in the corpus            (score = best ratio)
Output: each fact plus verified and score (JSONL to --out, or stdout), then a summary
(stderr when JSONL goes to stdout). Exit code 2 if the share of 'no' exceeds --max-unverified.
"""
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
# tools/select.py must never shadow the stdlib 'select': load stdlib first, then add tools/ last.
sys.path[:] = [p for p in sys.path if os.path.abspath(p or os.getcwd()) != _HERE]
import selectors  # noqa: E402,F401
sys.path.append(_HERE)

import argparse
import difflib
import json
import sys

import kitlib as K  # noqa: E402


def _starts(text, quote, step_cap=3000):
    """Candidate window starts: anchored on pieces of the quote, else coarse sliding."""
    L = len(quote)
    cands = set()
    plen = 12 if L >= 24 else max(4, L // 2)
    for off in range(0, max(1, L - plen + 1), max(1, plen // 2)):
        piece = quote[off:off + plen]
        pos, n = text.find(piece), 0
        while pos != -1 and n < 40:
            cands.add(max(0, pos - off))
            pos = text.find(piece, pos + 1)
            n += 1
    if not cands:
        step = max(1, L // 4, (len(text) - L) // step_cap)
        cands.update(range(0, max(1, len(text) - L + 1), step))
    return sorted(cands)


def best_ratio(text, quote, jitter=None):
    """Best SequenceMatcher ratio of quote against windows of len(quote) in text."""
    L = len(quote)
    if not L or not text:
        return 0.0
    if len(text) <= L:
        return difflib.SequenceMatcher(None, text, quote, autojunk=False).ratio()
    sm = difflib.SequenceMatcher(None, "", quote, autojunk=False)
    scored = []
    for s in _starts(text, quote):
        sm.set_seq1(text[s:s + L])
        if sm.real_quick_ratio() < 0.5 or sm.quick_ratio() < 0.5:
            continue
        scored.append((sm.ratio(), s))
    if not scored:
        return 0.0
    scored.sort(reverse=True)
    best = scored[0][0]
    j = jitter if jitter is not None else max(2, L // 12)
    for _r, s in scored[:3]:  # refine around the best candidates
        for d in range(-j, j + 1):
            t = s + d
            if t < 0 or t == s:
                continue
            sm.set_seq1(text[t:t + L])
            if sm.quick_ratio() > best:
                best = max(best, sm.ratio())
    return best


def verify(text_f, quote, min_ratio):
    q = K.fold(quote)
    if not q:
        return "no", 0.0
    if q in text_f:
        return "exact", 1.0
    r = best_ratio(text_f, q)
    return ("fuzzy" if r >= min_ratio else "no"), round(r, 4)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("facts", help="facts JSONL (fid, url, quote)")
    ap.add_argument("--db", required=True, help="corpus.sqlite (read-only)")
    ap.add_argument("--out", help="write checked JSONL here (default stdout)")
    ap.add_argument("--min-ratio", type=float, default=0.92)
    ap.add_argument("--max-unverified", type=float, default=0.02, help="allowed share of 'no' (default 0.02)")
    a = ap.parse_args(argv)
    con = K.open_ro(a.db)
    texts = {}
    for url, text in con.execute("select url, text from page_text"):
        texts[K.norm_url(url)] = text
    for url, final in con.execute("select url, final_url from pages"):
        if final and K.norm_url(url) in texts:
            texts.setdefault(K.norm_url(final), texts[K.norm_url(url)])
    folded = {}
    facts = K.read_jsonl(a.facts)
    counts = {"exact": 0, "fuzzy": 0, "no": 0}
    out = open(a.out, "w", encoding="utf-8") if a.out else sys.stdout
    for f in facts:
        key = K.norm_url(f.get("url", ""))
        if key not in texts:
            res, score, why = "no", 0.0, "url not in corpus"
        elif not f.get("quote"):
            res, score, why = "no", 0.0, "empty quote"
        else:
            if key not in folded:
                folded[key] = K.fold(texts[key])
            res, score = verify(folded[key], f["quote"], a.min_ratio)
            why = ""
        counts[res] += 1
        rec = dict(f, verified=res, score=score)
        if why:
            rec["reason"] = why
        out.write(json.dumps(rec, ensure_ascii=False) + "\n")
    if a.out:
        out.close()
    n = len(facts)
    share = counts["no"] / n if n else 0.0
    summary = "verify_quotes: %d facts, exact %d, fuzzy %d, unverified %d (%.1f%%; allowed %.1f%%)" % (
        n, counts["exact"], counts["fuzzy"], counts["no"], 100 * share, 100 * a.max_unverified)
    print(summary, file=sys.stdout if a.out else sys.stderr)
    return 2 if share > a.max_unverified else 0


if __name__ == "__main__":
    sys.exit(main())
