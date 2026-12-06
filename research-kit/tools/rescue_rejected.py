#!/usr/bin/env python3
"""Re-check rejected facts against every page of their batch (no model tokens).

  python3 rescue_rejected.py --manifest batches/manifest.json --db corpus.sqlite --facts-dir facts [--min-ratio 0.92]

An extractor sometimes gives the wrong page number ("u") in a multi-page batch, so a
true quote fails on the page it names. Each fact in rejected.jsonl is tried on the
other pages of its batch; when found, its url is fixed (page_fixed: true) and it goes
through the same low-value and near-duplicate checks as wave.py post. stats.json counts
are updated. Facts still not found stay in rejected.jsonl.
"""
import argparse, hashlib, json, os, sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import wave as W  # noqa: E402
K = W.K

a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument("--manifest", required=True)
a.add_argument("--db", required=True)
a.add_argument("--facts-dir", required=True)
a.add_argument("--min-ratio", type=float, default=0.92)
o = a.parse_args()
man = {b["id"]: b for b in json.load(open(o.manifest))["batches"]}
bdir = os.path.dirname(o.manifest)
P = {k: os.path.join(o.facts_dir, k + ".jsonl") for k in ("kept", "low", "dup", "rejected")}
rej = list(K.read_jsonl(P["rejected"])) if os.path.exists(P["rejected"]) else []
if not rej:
    print("rescue: nothing rejected"); sys.exit()
texts = {K.norm_url(u): t for u, t in K.open_ro(o.db).execute("select url, text from page_text")}
idx = W.Index()
for f in K.read_jsonl(P["kept"]):
    idx.add(f["claim"])
stats = json.load(open(os.path.join(o.facts_dir, "stats.json")))
keep_rej, moved = [], {"kept": [], "low": [], "dup": []}
for f in rej:
    b = man.get(f.get("batch"))
    if not b:
        keep_rej.append(f); continue
    path = os.path.join(bdir, b["id"] + ".md")
    _, pages, _ = W.page_info(path if os.path.exists(path) else b["file"])
    hit = None
    for alt in pages.values():
        if alt == f["url"]:
            continue
        t = K.fold(texts.get(K.norm_url(alt), ""))
        res, score = W.verify(t, f["quote"], o.min_ratio) if t else ("no", 0.0)
        if res != "no":
            hit = (alt, res, score); break
    if not hit:
        keep_rej.append(f); continue
    alt, res, score = hit
    lane = f.get("lane", "")
    f.update(url=alt, verified=res, score=score, page_fixed=True,
             fid=f"{lane}-{hashlib.sha1(alt.encode()).hexdigest()[:6]}-{hashlib.sha1(f['quote'].encode()).hexdigest()[:6]}")
    if W.is_low(f) and not (lane in W.EVIDENCE_LANES and W.EVIDENCE_RE.match(f.get("notes") or "")):
        dest = "low"
    elif idx.is_dup(f["claim"]):
        dest = "dup"
    else:
        dest = "kept"; idx.add(f["claim"])
    moved[dest].append(f)
    st = stats.get(f["batch"])
    if st:
        st["rejected"] -= 1
        st["new" if dest == "kept" else dest] = st.get("new" if dest == "kept" else dest, 0) + 1
        st["page_fixed"] = st.get("page_fixed", 0) + 1
        if st.get("flag") and st["rejected"] / max(st["raw"], 1) <= 0.1:
            st.pop("flag")
for k, rows in moved.items():
    with open(P[k], "a", encoding="utf-8") as fh:
        fh.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)
with open(P["rejected"], "w", encoding="utf-8") as fh:
    fh.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in keep_rej)
json.dump(stats, open(os.path.join(o.facts_dir, "stats.json"), "w"), indent=1)
print(f"rescue: {len(rej)} rejected -> fixed page for {len(rej) - len(keep_rej)} "
      f"(kept {len(moved['kept'])}, low {len(moved['low'])}, dup {len(moved['dup'])}); {len(keep_rej)} still rejected")
