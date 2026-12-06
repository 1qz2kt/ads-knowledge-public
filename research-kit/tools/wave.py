#!/usr/bin/env python3
"""Run extraction in waves by relevance, and stop each topic when it saturates (no model tokens).

  pick: choose the next batches to extract.
    python3 wave.py pick --manifest batches/manifest.json --raw-dir facts/raw \
        --stats facts/stats.json --out wave.json [--per-topic 2] [--min-yield 3] [--max-batches 60]
    For each topic, batches are taken in rank order (best relevance first, set by
    make_batches.py). A topic gets --per-topic more batches while the yield of its
    last finished wave (new unique facts per page) is at least --min-yield; when
    yield drops below that, the topic is SATURATED and gets no more batches.
    Every saturated topic and every batch left unread is printed, never hidden.

  post: turn raw agent output into checked facts and record yield per batch.
    python3 wave.py post --manifest batches/manifest.json --raw-dir facts/raw \
        --db corpus.sqlite --lane official --facts-dir facts [--date YYYY-MM-DD] [--seed kb.sqlite]
    For each raw bNNNN.jsonl not yet in facts/stats.json:
      expand compact keys -> verify every quote against the corpus -> drop
      unverified (to rejected.jsonl) -> move low-value facts (filter_low_value
      rule) to low.jsonl -> mark near-duplicates of facts already kept (to
      dup.jsonl) -> append the rest to kept.jsonl -> stats per batch.
"""
import argparse, datetime, hashlib, json, os, re, sys
from collections import Counter, defaultdict

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:] = [p for p in sys.path if os.path.abspath(p or os.getcwd()) != _HERE]
import selectors  # noqa: E402,F401  (stdlib first: tools/select.py must not shadow it)
sys.path.append(_HERE)

import kitlib as K  # noqa: E402
from expand_facts import KEYMAP, TIER, page_info  # noqa: E402
from facts_tools import tokens, jaccard  # noqa: E402
from filter_low_value import is_low  # noqa: E402
from verify_quotes import verify  # noqa: E402


def load_json(path, default):
    return json.load(open(path)) if os.path.exists(path) else default


# ------------------------------------------------------------------ pick
def pick(o):
    man = json.load(open(o.manifest))
    stats = load_json(o.stats, {})
    fresh = None
    if o.db and o.min_run:  # only batches whose pages were all fetched in run >= --min-run (e.g. after a converter fix)
        fresh = {u for (u,) in K.open_ro(o.db).execute("select url from pages where run_id >= ?", (o.min_run,))}
    by_topic = defaultdict(list)
    for b in man["batches"]:
        by_topic[b["topic"]].append(b)
    chosen, report = [], []
    for topic in sorted(by_topic):
        bs = sorted(by_topic[topic], key=lambda b: b["rank"])
        done = [b for b in bs if os.path.exists(os.path.join(o.raw_dir, b["id"] + ".jsonl"))]
        left = [b for b in bs if b not in done]
        if fresh is not None:
            ready = [b for b in left if all(u in fresh for u in b["pages"])]
            if len(ready) < len(left):
                report.append(f"{topic}: {len(left) - len(ready)} batches wait for re-fetched pages")
            left = [b for b in left if b in ready] if ready else []
            if not ready and len(bs) > len(done):
                continue
        if not left:
            report.append(f"{topic}: all {len(bs)} batches done")
            continue
        if done:
            if any(b["id"] not in stats for b in done):
                report.append(f"{topic}: raw output not yet posted; run 'post' first")
                continue
            last_wave = max(stats[b["id"]]["wave"] for b in done)
            lw = [stats[b["id"]] for b in done if stats[b["id"]]["wave"] == last_wave]
            pages = sum(s.get("pages", 1) for s in lw) or 1
            y = sum(s.get("new", 0) for s in lw) / pages
            if y < o.min_yield:
                report.append(f"{topic}: SATURATED (yield {y:.1f} new facts/page in wave {last_wave}); "
                              f"{len(left)} batches left unread, {sum(len(b['pages']) for b in left)} pages")
                continue
            report.append(f"{topic}: yield {y:.1f}/page in wave {last_wave}, continue")
        else:
            report.append(f"{topic}: first wave")
        chosen += left[:o.per_topic]
    if o.max_batches and len(chosen) > o.max_batches:
        report.append(f"capped this wave at {o.max_batches} of {len(chosen)} chosen batches; the rest come next wave")
        chosen = chosen[:o.max_batches]
    os.makedirs(o.raw_dir, exist_ok=True)
    items = [{"id": b["id"], "topic": b["topic"], "file": os.path.abspath(b["file"]),
              "out": os.path.abspath(os.path.join(o.raw_dir, b["id"] + ".jsonl"))} for b in chosen]
    json.dump(items, open(o.out, "w"), indent=1)
    print("\n".join(report))
    print(f"wave.pick: {len(items)} batches -> {o.out}")


# ------------------------------------------------------------------ post
# Practitioner-type lanes: a fact labelled as the author's own test or data is kept even without numbers
# (for example "ABO beat CBO in our accounts"); the low-value rule targets bare definitions, not findings.
EVIDENCE_LANES = {"practitioner", "social", "youtube"}
EVIDENCE_RE = re.compile(r"\s*(own test|account data|survey or benchmark)", re.I)

class Index:
    """Near-duplicate finder over kept facts: same rule as facts_tools.dedup (Jaccard >= 0.8, same numbers)."""

    def __init__(self):
        self.toks, self.nums, self.post = [], [], defaultdict(list)

    def add(self, claim):
        t = set(tokens(claim))
        i = len(self.toks)
        self.toks.append(t)
        self.nums.append(K.numbers_in(claim))
        for w in t:
            self.post[w].append(i)

    def is_dup(self, claim, j_min=0.8):
        t = set(tokens(claim))
        if not t:
            return False
        nums = K.numbers_in(claim)
        cnt = Counter()
        for w in t:
            p = self.post.get(w)
            if p and len(p) < 5000:
                cnt.update(p)
        need = j_min * len(t)
        for i, c in cnt.most_common(50):
            if c < need * 0.8:
                break
            if self.nums[i] == nums and jaccard(t, self.toks[i]) >= j_min:
                return True
        return False


def post(o):
    man = json.load(open(o.manifest))
    batches = {b["id"]: b for b in man["batches"]}
    os.makedirs(o.facts_dir, exist_ok=True)
    stats_path = os.path.join(o.facts_dir, "stats.json")
    stats = load_json(stats_path, {})
    wave = 1 + max([s.get("wave", 0) for s in stats.values()] or [0])
    paths = {k: os.path.join(o.facts_dir, k + ".jsonl") for k in ("kept", "low", "dup", "rejected")}

    idx = Index()
    for seed in o.seed or []:  # earlier knowledge: a kb.sqlite (table facts, column claim) or a facts JSONL
        if seed.endswith((".sqlite", ".db")):
            for (claim,) in K.open_ro(seed).execute("select claim from facts"):
                idx.add(claim or "")
        else:
            for f in K.read_jsonl(seed):
                idx.add(f.get("claim", ""))
    if os.path.exists(paths["kept"]):
        for f in K.read_jsonl(paths["kept"]):
            idx.add(f["claim"])

    con = K.open_ro(o.db)
    texts = {K.norm_url(u): t for u, t in con.execute("select url, text from page_text")}
    folded = {}
    tier = TIER.get(o.lane, "?")
    outs = {k: open(p, "a", encoding="utf-8") for k, p in paths.items()}
    todo = sorted(f[:-6] for f in os.listdir(o.raw_dir) if re.match(r"b\d{4}\.jsonl$", f) and f[:-6] not in stats)
    tot = Counter()
    for bid in todo:
        b = batches.get(bid)
        if not b:
            print(f"{bid}: not in manifest, skipped")
            continue
        _, pages, _ = page_info(b["file"])
        st = Counter()
        skipped = []
        for line in open(os.path.join(o.raw_dir, bid + ".jsonl"), encoding="utf-8", errors="ignore"):
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                st["bad_json"] += 1
                continue
            if set(rec) == {"skipped_sections"}:
                skipped = rec["skipped_sections"]
                continue
            st["raw"] += 1
            full = {KEYMAP.get(k, k): v for k, v in rec.items() if k != "u"}
            if not full.get("quote") or not full.get("claim"):
                st["bad_json"] += 1
                continue
            try:
                url = pages[int(rec.get("u", 1))]
            except (KeyError, ValueError, TypeError):
                url = pages.get(1) if len(pages) == 1 else None
            if not url:
                st["no_url"] += 1
                continue
            key = K.norm_url(url)
            if key not in folded:
                folded[key] = K.fold(texts.get(key, ""))
            res, score = verify(folded[key], full["quote"], o.min_ratio) if folded[key] else ("no", 0.0)
            if res == "no" and len(pages) > 1:  # the agent may have given the wrong page number: try the batch's other pages
                for alt in pages.values():
                    if alt == url:
                        continue
                    akey = K.norm_url(alt)
                    if akey not in folded:
                        folded[akey] = K.fold(texts.get(akey, ""))
                    r2, s2 = verify(folded[akey], full["quote"], o.min_ratio) if folded[akey] else ("no", 0.0)
                    if r2 != "no":
                        res, score, url, key = r2, s2, alt, akey
                        full["page_fixed"] = True
                        st["page_fixed"] += 1
                        break
            stem = hashlib.sha1(url.encode()).hexdigest()[:6]
            qh = hashlib.sha1(full["quote"].encode()).hexdigest()[:6]
            full.update({"url": url, "topic": b["topic"], "lane": o.lane, "tier": tier, "verified_at": o.date,
                         "fid": f"{o.lane}-{stem}-{qh}", "batch": bid, "verified": res, "score": score})
            row = json.dumps(full, ensure_ascii=False) + "\n"
            if res == "no":
                st["rejected"] += 1
                outs["rejected"].write(row)
            elif is_low(full) and not (o.lane in EVIDENCE_LANES and EVIDENCE_RE.match(full.get("notes") or "")):
                st["low"] += 1
                outs["low"].write(row)
            elif idx.is_dup(full["claim"]):
                st["dup"] += 1
                outs["dup"].write(row)
            else:
                st["new"] += 1
                idx.add(full["claim"])
                outs["kept"].write(row)
        st["pages"] = len(b["pages"])
        rec = dict(st, wave=wave, topic=b["topic"], rank=b["rank"], skipped_sections=len(skipped))
        if st["raw"] and st["rejected"] / st["raw"] > 0.1:
            rec["flag"] = "over 10% of quotes unverified: check this batch"
        stats[bid] = rec
        tot.update(st)
        print(f"{bid} {b['topic']} r{b['rank']}: raw {st['raw']} new {st['new']} dup {st['dup']} low {st['low']} "
              f"rejected {st['rejected']} pages {st['pages']}" + (f"  <- {rec['flag']}" if "flag" in rec else ""))
    for f in outs.values():
        f.close()
    json.dump(stats, open(stats_path, "w"), indent=1)
    if tot["raw"]:
        print(f"wave.post: wave {wave}, {len(todo)} batches, raw {tot['raw']}, new {tot['new']}, dup {tot['dup']}, "
              f"low {tot['low']}, rejected {tot['rejected']} ({100 * tot['rejected'] / tot['raw']:.1f}%), "
              f"new per page {tot['new'] / (tot['pages'] or 1):.1f}")


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = a.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("pick")
    p.add_argument("--manifest", required=True)
    p.add_argument("--raw-dir", required=True)
    p.add_argument("--stats", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--per-topic", type=int, default=2)
    p.add_argument("--min-yield", type=float, default=3.0)
    p.add_argument("--max-batches", type=int, default=0)
    p.add_argument("--db", help="corpus.sqlite, to check that a batch's pages are fresh (with --min-run)")
    p.add_argument("--min-run", type=int, default=0)
    q = sub.add_parser("post")
    q.add_argument("--manifest", required=True)
    q.add_argument("--raw-dir", required=True)
    q.add_argument("--db", required=True)
    q.add_argument("--lane", required=True)
    q.add_argument("--facts-dir", required=True)
    q.add_argument("--date", default=datetime.date.today().isoformat())
    q.add_argument("--min-ratio", type=float, default=0.92)
    q.add_argument("--seed", action="append",
                   help="facts already known (kb.sqlite or JSONL): a near-duplicate of one counts as dup, not new")
    o = a.parse_args()
    pick(o) if o.cmd == "pick" else post(o)


if __name__ == "__main__":
    main()
