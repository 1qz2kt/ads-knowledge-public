#!/usr/bin/env python3
"""Mechanical checks over a set of facts (JSONL or an existing kb.sqlite).

  python3 facts_tools.py dedup     --kb kb.sqlite [--topic T04] [--json]
  python3 facts_tools.py conflicts --facts facts.jsonl [--limit 100]
  python3 facts_tools.py coverage  --kb kb.sqlite --checklist terms.txt [--all]
Inputs: --facts FILE.jsonl (topic, lane, fid, claim, note ...) and/or --kb kb.sqlite
(opened read-only; table facts(topic, lane, fid, claim, tier, src, conf, note, file)).
  dedup      clusters near-duplicate claims within a topic: normalised-token Jaccard >= 0.8
             or difflib ratio >= 0.9, unless their numbers differ (that is a conflict candidate).
  conflicts  fact pairs that share >= 2 salient keywords (rare words) but carry different
             numbers or dates. Candidates only: an LLM or human decides.
  coverage   checklist terms (one per line) that match zero facts.
"""
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
# tools/select.py must never shadow the stdlib "select": load stdlib first, then add tools/ last.
sys.path[:] = [p for p in sys.path if os.path.abspath(p or os.getcwd()) != _HERE]
import selectors  # noqa: E402,F401
sys.path.append(_HERE)

import argparse
import difflib
import json
import re
import unicodedata

import kitlib as K  # noqa: E402

STOP = set("""a an and are as at be been but by can could did do does for from had has have how if in into is it its may
might more most must no not of on one only or other our shall should so some such than that the their then there these
they this to up use used uses using was were what when where which while who will with would you your also any all each
both either per via about after before between over under same new""".split())


def tokens(text):
    t = unicodedata.normalize("NFC", text or "").lower()
    t = re.sub(r"(?<=\d),(?=\d{3}\b)", "", t)
    return re.findall(r"\w+(?:\.\w+)*", t, re.UNICODE)


def stem(w):
    for suf in ("ies", "es", "s"):
        if len(w) > len(suf) + 3 and w.endswith(suf):
            return w[: -len(suf)] + ("y" if suf == "ies" else "")
    return w


def jaccard(a, b):
    return len(a & b) / len(a | b) if a and b else 0.0


# ------------------------------------------------------------------ dedup
def dedup(facts, j_min=0.8, r_min=0.9, allow_number_diff=False):
    by_topic = {}
    for f in facts:
        by_topic.setdefault(f["topic"], []).append(f)
    clusters = []
    for topic, fs in sorted(by_topic.items()):
        toks = [set(tokens(f["claim"])) for f in fs]
        norm = [" ".join(tokens(f["claim"])) for f in fs]
        nums = [K.numbers_in(f["claim"]) for f in fs]
        parent = list(range(len(fs)))

        def find(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        order = sorted(range(len(fs)), key=lambda i: len(norm[i]))
        for x, i in enumerate(order):
            for k in order[x + 1:]:
                if len(norm[i]) < 0.7 * len(norm[k]):
                    break  # sorted by length: both thresholds are out of reach for all longer ones
                if find(i) == find(k) or (not allow_number_diff and nums[i] != nums[k]):
                    continue  # different numbers are a possible conflict, not a duplicate
                hit = jaccard(toks[i], toks[k]) >= j_min
                if not hit and 2 * min(len(norm[i]), len(norm[k])) / (len(norm[i]) + len(norm[k]) or 1) >= r_min:
                    sm = difflib.SequenceMatcher(None, norm[i], norm[k], autojunk=False)
                    hit = sm.real_quick_ratio() >= r_min and sm.quick_ratio() >= r_min and sm.ratio() >= r_min
                if hit:
                    parent[find(i)] = find(k)
        groups = {}
        for i in range(len(fs)):
            groups.setdefault(find(i), []).append(fs[i])
        for g in groups.values():
            if len(g) > 1:
                clusters.append({"topic": topic, "size": len(g),
                                 "fids": ["%s#%s" % (f["lane"], f["fid"]) for f in g],
                                 "claims": [f["claim"] for f in g]})
    clusters.sort(key=lambda c: (-c["size"], c["topic"]))
    return clusters


# ------------------------------------------------------------------ conflicts
def conflicts(facts, max_df=40, min_shared=2, cross_topic=False, limit=200):
    texts = [f["claim"] + " " + f["note"] for f in facts]
    kws = []
    df = {}
    for t in texts:
        ks = {stem(w) for w in tokens(t) if len(w) >= 4 and w not in STOP and not re.search(r"\d", w)}
        kws.append(ks)
        for w in ks:
            df[w] = df.get(w, 0) + 1
    nums = [K.numbers_in(t) for t in texts]
    index = {}
    for i, ks in enumerate(kws):
        if not nums[i]:
            continue
        for w in ks:
            if df[w] <= max_df:
                index.setdefault(w, []).append(i)
    shared = {}
    for w, ids in index.items():
        for x in range(len(ids)):
            for y in range(x + 1, len(ids)):
                key = (ids[x], ids[y])
                shared.setdefault(key, []).append(w)
    out = []
    for (i, k), ws in shared.items():
        if len(ws) < min_shared:
            continue
        a, b = facts[i], facts[k]
        if not cross_topic and a["topic"] != b["topic"]:
            continue
        if (a["topic"], a["lane"], a["fid"]) == (b["topic"], b["lane"], b["fid"]):
            continue
        da, db = nums[i] - nums[k], nums[k] - nums[i]
        if not da or not db:
            continue
        out.append({"shared": sorted(ws), "n_shared": len(ws),
                    "a": {"ref": "%s %s#%s" % (a["topic"], a["lane"], a["fid"]), "claim": a["claim"]},
                    "b": {"ref": "%s %s#%s" % (b["topic"], b["lane"], b["fid"]), "claim": b["claim"]},
                    "only_a": sorted(da), "only_b": sorted(db),
                    "jaccard": round(jaccard(set(tokens(a["claim"])), set(tokens(b["claim"]))), 2)})
    out.sort(key=lambda r: (-r["n_shared"], -r["jaccard"]))
    return out[:limit] if limit else out


# ------------------------------------------------------------------ coverage
def coverage(facts, terms):
    docs = [{stem(w) for w in tokens(f["claim"] + " " + f["note"])} for f in facts]
    flat_docs = [" ".join(tokens(f["claim"] + " " + f["note"])) for f in facts]
    res = []
    for term in terms:
        tt = tokens(term)
        stems = {stem(w) for w in tt}
        phrase = " ".join(tt)
        n = sum(1 for d, fl in zip(docs, flat_docs) if (phrase and phrase in fl) or (stems and stems <= d))
        res.append((term, n))
    return res


def clip(s, n=160):
    s = " ".join((s or "").split())
    return s if len(s) <= n else s[: n - 1] + "…"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("dedup", "conflicts", "coverage"):
        p = sub.add_parser(name)
        p.add_argument("--facts", help="facts JSONL")
        p.add_argument("--kb", help="kb.sqlite (read-only)")
        p.add_argument("--topic", help="restrict to one topic, e.g. T04")
        p.add_argument("--json", action="store_true", help="JSONL output")
        p.add_argument("--out", help="write output here instead of stdout")
        if name == "dedup":
            p.add_argument("--jaccard", type=float, default=0.8)
            p.add_argument("--ratio", type=float, default=0.9)
            p.add_argument("--allow-number-diff", action="store_true",
                           help="also cluster claims whose numbers differ (default: they are not duplicates)")
        if name == "conflicts":
            p.add_argument("--max-df", type=int, default=40, help="a keyword is salient if in <= N facts (default 40)")
            p.add_argument("--cross-topic", action="store_true")
            p.add_argument("--limit", type=int, default=200)
        if name == "coverage":
            p.add_argument("--checklist", required=True, help="terms, one per line")
            p.add_argument("--all", action="store_true", help="show every term with its fact count")
    a = ap.parse_args(argv)
    if not (a.facts or a.kb):
        return K.die("give --facts and/or --kb")
    facts = K.load_facts(a.facts, a.kb, a.topic)
    out = open(a.out, "w", encoding="utf-8") if a.out else sys.stdout
    w = lambda s: out.write(s + "\n")
    try:
        if a.cmd == "dedup":
            cl = dedup(facts, a.jaccard, a.ratio, a.allow_number_diff)
            if a.json:
                for c in cl:
                    w(json.dumps(c, ensure_ascii=False))
            else:
                w("<!-- %d facts, %d duplicate clusters covering %d facts -->" % (
                    len(facts), len(cl), sum(c["size"] for c in cl)))
                for c in cl:
                    w("\n### %s: %d near-duplicates" % (c["topic"], c["size"]))
                    for ref, claim in zip(c["fids"], c["claims"]):
                        w("- %s: %s" % (ref, clip(claim)))
        elif a.cmd == "conflicts":
            cs = conflicts(facts, a.max_df, 2, a.cross_topic, a.limit)
            if a.json:
                for c in cs:
                    w(json.dumps(c, ensure_ascii=False))
            else:
                w("<!-- %d facts, %d candidate conflicts (shared keywords >= 2, different numbers) -->" % (
                    len(facts), len(cs)))
                for c in cs:
                    w("\n- shared: %s | only A: %s | only B: %s" % (", ".join(c["shared"]), ", ".join(c["only_a"]),
                                                                      ", ".join(c["only_b"])))
                    w("  A %s: %s" % (c["a"]["ref"], clip(c["a"]["claim"])))
                    w("  B %s: %s" % (c["b"]["ref"], clip(c["b"]["claim"])))
        else:
            with open(a.checklist, encoding="utf-8") as fh:
                terms = [ln.strip() for ln in fh if ln.strip() and not ln.lstrip().startswith("#")]
            res = coverage(facts, terms)
            zero = [t for t, n in res if n == 0]
            if a.json:
                for t, n in res:
                    if a.all or n == 0:
                        w(json.dumps({"term": t, "facts": n}, ensure_ascii=False))
            else:
                w("<!-- %d terms, %d with zero facts, %d facts searched -->" % (len(res), len(zero), len(facts)))
                for t, n in res:
                    if a.all:
                        w("%4d  %s" % (n, t))
                    elif n == 0:
                        w("- " + t)
        return 0
    finally:
        if a.out:
            out.close()


if __name__ == "__main__":
    sys.exit(main())
