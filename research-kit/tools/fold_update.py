#!/usr/bin/env python3
"""Fold a Meta module's update supplement (meta/NN-*-update.md) into the module itself. Standard library only.
Written for card M-10 (December 2026): after the fold each module has one current text, and replaced statements
sit in the module's changelog section. Verbatim blocks of the update are placed by script ({{u:ID}}), so Claude
writes only rewordings, changelog rows and placement; the survival check is by script.

Usage:  FOLD_WORK=<work dir> python3 -I research-kit/tools/fold_update.py <command> NN [...]   (run from the repo root)
  FOLD_WORK  where the renumbered update, F-number map and plan live (default: ../m10-fold beside the repo)
  FOLD_BASE  git ref holding the unmerged module and update for "check" (default: main)

  fold_update.py prep  NN            renumber the update's F numbers into the module's source map, write work/NN/update.md,
                              print the block index (ids to use in a plan)
  fold_update.py addfact NN FID      cite a fact that is already in facts.jsonl: print its module F number (adds it if new)
  fold_update.py apply NN plan.json  apply a plan (list of operations) to the module; nothing is written on any error
  fold_update.py check NN            survival check: every number, link, quotation, F number and heading of the old module and
                              of the update must be in the merged module (the changelog is part of it)
  fold_update.py map   NN            list every update block with the module section it matches by number, or "NEW"
  fold_update.py dupes NN            update sentences and table rows that are (nearly) in the module already, by block
  fold_update.py leftovers NN        lines added to the module that still say "the module", "this update", "(new)"
  fold_update.py refs  NN            re-point links to the update file (other files in the repo) to the module

Plan operations (applied in order, on the module text). Text fields may hold {{u:ID}} (a block of the update,
F numbers already renumbered, Sources lines removed, #### headings turned into bold run-in headings).
  {"op":"replace","find":S,"with":R}              S must occur exactly once
  {"op":"span","start":S,"end":E,"with":R}        replace the text from S through E (S exactly once; E is the first occurrence of
        it after S, within 3000 characters): retype only the first and last words of a long old passage
  {"op":"insert_before","anchor":S,"text":R}      S exactly once; also insert_after
  {"op":"section_add","section":"2.1","text":R,"sources":"F505–F510"}
        add R at the end of module section ### 2.1 (before its last Sources: line) and append the sources to that line
  {"op":"section_new","after":"2.13","text":R}    a new section after the module section 2.13 (R starts with its ### heading)
"""
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
META = os.path.join(ROOT, "meta")
SM = os.path.join(META, "research", "source-maps")
# work files (renumbered update, F-number map, plan) live outside the repository: $FOLD_WORK or ../m10-fold
WORK = os.environ.get("FOLD_WORK") or os.path.join(os.path.dirname(ROOT), "m10-fold")
# the unmerged module and update are read from this git ref ($FOLD_BASE, default main)
BASE = os.environ.get("FOLD_BASE", "main")
FACTS = os.path.join(META, "research", "facts.jsonl")
FR = re.compile(r"\bF(\d+)(?:\s*[–-]\s*F?(\d+))?\b")


def find(nn):
    mod = [f for f in os.listdir(META) if re.match(rf"{nn}-.*\.md$", f) and not f.endswith("-update.md")]
    upd = [f for f in os.listdir(META) if re.match(rf"{nn}-.*-update\.md$", f)]
    return mod[0][:-3], (upd[0][:-3] if upd else mod[0][:-3] + "-update")


def rd(p):
    return open(p, encoding="utf-8").read()


def wr(p, t):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(t)


def expand(spec):
    out = []
    for m in FR.finditer(spec):
        a, b = int(m.group(1)), int(m.group(2) or m.group(1))
        out.extend(range(a, b + 1) if 0 <= b - a < 3000 else (a, b))
    return out


def compress(nums):
    nums = sorted(set(nums))
    out, i = [], 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        out.append(f"F{nums[i]}" if i == j else (f"F{nums[i]}, F{nums[j]}" if j == i + 1 else f"F{nums[i]}–F{nums[j]}"))
        i = j + 1
    return ", ".join(out)


def load_maps(nn):
    mod, upd = find(nn)
    m = json.load(open(os.path.join(SM, mod + ".json"), encoding="utf-8"))
    pth = os.path.join(WORK, nn, "fmap.json")
    fmap = json.load(open(pth)) if os.path.exists(pth) else {}
    return mod, upd, m, fmap


def cmd_prep(nn):
    mod, upd, m, _ = load_maps(nn)
    u = json.load(open(os.path.join(SM, upd + ".json"), encoding="utf-8"))
    inv = {v["fid"]: k for k, v in m.items()}
    nxt = max(int(k[1:]) for k in m) + 1
    fmap, new, same = {}, 0, 0
    for k in sorted(u, key=lambda x: int(x[1:])):
        fid = u[k]["fid"]
        if fid in inv:
            fmap[k] = inv[fid]
            same += 1
        else:
            m[f"F{nxt}"] = u[k]
            inv[fid] = f"F{nxt}"
            fmap[k] = f"F{nxt}"
            nxt += 1
            new += 1
    text = rd(os.path.join(META, upd + ".md"))

    def sub(line):
        if not line.startswith("Sources:"):
            return line
        def one(mm):
            a, b = int(mm.group(1)), int(mm.group(2) or mm.group(1))
            return compress([int(fmap[f"F{x}"][1:]) for x in range(a, b + 1)])
        # rebuild the list: renumber each token, then compress all numbers of the line (keeps the line short)
        nums = []
        for mm in FR.finditer(line):
            a, b = int(mm.group(1)), int(mm.group(2) or mm.group(1))
            nums += [int(fmap[f"F{x}"][1:]) for x in range(a, b + 1)]
        tail = re.sub(r"F\d+(?:\s*[–-]\s*F?\d+)?", "", line[len("Sources:"):])
        return "Sources: " + compress(nums) + (tail if re.search(r"[A-Za-z]", tail) else "")
    text = "\n".join(sub(l) for l in text.split("\n"))
    wr(os.path.join(WORK, nn, "update.md"), text)
    json.dump(fmap, open(os.path.join(WORK, nn, "fmap.json"), "w"), indent=0)
    json.dump(m, open(os.path.join(SM, mod + ".json"), "w", encoding="utf-8"), indent=None, ensure_ascii=False)
    print(f"{mod}: update map {len(u)} entries: {same} already in the module map, {new} added (F{nxt - new}-F{nxt - 1})")
    blocks = parse_update(text)
    print("block ids:")
    for k, v in blocks.items():
        print(f"  {k:60.60} {len(v):6} chars")


def cmd_addfact(nn, fid):
    mod, upd, m, fmap = load_maps(nn)
    for k, v in m.items():
        if v["fid"] == fid:
            print(k)
            return
    facts = {}
    for l in open(FACTS, encoding="utf-8"):
        d = json.loads(l)
        facts[d["fid"]] = d
    d = facts[fid]
    nxt = max(int(k[1:]) for k in m) + 1
    lane = d.get("lane", "official")
    m[f"F{nxt}"] = {"fid": fid, "url": d.get("url"), "tier": d.get("tier"), "src": lane}
    json.dump(m, open(os.path.join(SM, mod + ".json"), "w", encoding="utf-8"), indent=None, ensure_ascii=False)
    print(f"F{nxt}")


# ---------- update parsing ----------

def h4_to_bold(t):
    lines, out, i = t.split("\n"), [], 0
    while i < len(lines):
        m = re.match(r"#### (.+?)\s*$", lines[i])
        if m:
            title = m.group(1)
            nxt = lines[i + 1] if i + 1 < len(lines) else ""
            if nxt.strip() and not re.match(r"\s*([|\-*>#]|\d+\.)", nxt):
                out.append(f"**{title}.** {nxt}")
                i += 2
                continue
            out.append(f"**{title}.**")
            out.append("")
            i += 1
            continue
        out.append(lines[i])
        i += 1
    return "\n".join(out)


def parse_update(text):
    """id -> body text (Sources lines removed; 'src:' + id -> the Sources lines)."""
    blocks, lines = {}, text.split("\n")
    h2 = h3 = h4 = None
    cur, buf = None, []
    def flush():
        nonlocal buf
        if cur is not None:
            body, src = [], []
            for l in buf:
                (src if l.startswith("Sources:") else body).append(l)
            blocks[cur] = "\n".join(body).strip("\n")
            if src:
                blocks["src:" + cur] = "; ".join(s[len("Sources:"):].strip().rstrip(".") for s in src)
        buf = []
    for l in lines:
        m2, m3, m4 = re.match(r"## (.+)", l), re.match(r"### (.+)", l), re.match(r"#### (.+)", l)
        if m2:
            flush(); h2, h3, h4 = m2.group(1), None, None
            key = {"Summary": "summary", "What changed": "changes", "Practitioner": "P", "Field hypotheses": "H",
                   "What is still not known": "unknown", "Open questions": "answered", "Check yourself": "check",
                   "Connects to": "connects"}
            cur = next((v for k, v in key.items() if h2.startswith(k)), h2)
            continue
        if m3 and cur not in ("summary",):
            flush(); h3, h4 = m3.group(1), None
            n = re.match(r"([\d.]+)\b", h3)
            cur = (n.group(1) if n else h3) if h2.startswith("What changed") else cur.split("#")[0] + "#" + h3
            base_id, k = cur, 2
            while "title:" + cur in blocks:        # a heading that repeats (module 02): ids 2.3, 2.3~2, ...
                cur, k = f"{base_id}~{k}", k + 1
            blocks["title:" + cur] = h3
            continue
        if m4:
            flush(); h4 = m4.group(1)
            base = cur.split("/")[0]
            cur, base_id, k = f"{base}/{h4}", f"{base}/{h4}", 2
            while "title:" + cur in blocks:        # a #### heading that repeats under one ###: ids .../x, .../x~2
                cur, k = f"{base_id}~{k}", k + 1
            buf = [l]
            blocks["title:" + cur] = h4
            continue
        buf.append(l)
    flush()
    blocks = {k: v for k, v in blocks.items() if v != "" or k.startswith(("src:", "title:"))}
    return {k: v for k, v in blocks.items() if not k.startswith(("title:",)) or True}


def expand_u(text, blocks):
    def src(m):
        base = m.group(1)
        nums = []
        for k, v in blocks.items():
            if k == "src:" + base or k.startswith("src:" + base + "/"):
                nums += expand(v)
        return compress(nums)
    text = re.sub(r"\{\{src:([^}]+)\}\}", src, text)

    def rep(m):
        bid = m.group(1).partition("|")[0]
        if bid not in blocks:
            sys.exit(f"unknown update block {{{{u:{bid}}}}}")
        mod_ = m.group(1).partition("|")[2]
        t = blocks[bid]
        t = re.sub(r"^\*\*Module section:\*\*.*\n?", "", t, flags=re.M)
        if mod_ in ("S", "A"):   # table data rows; "A" = first cell starts with "Meta AI"
            rows = [l for l in t.split("\n") if l.startswith("|") and not re.match(r"\|\s*(-|Who)", l)]
            isA = lambda l: l.split("|")[1].strip().startswith("Meta AI")
            return "\n".join(l for l in rows if isA(l) == (mod_ == "A"))
        if mod_.startswith("qa:"):
            n = int(mod_[3:])
            out = []
            for q, a in re.findall(r"^\d+\. (.+?)\n\s+\*\*Answer:\*\* (.+?)(?=\n\d+\. |\Z)", t, flags=re.M | re.S):
                out.append(f"**{n}. {q.strip()}**\nA: {a.strip()}\n")
                n += 1
            return "\n".join(out).strip("\n")
        return h4_to_bold(t).strip("\n")
    return re.sub(r"\{\{u:([^}]+)\}\}", rep, text)


# ---------- apply ----------

def sec_range(lines, num):
    start = next((i for i, l in enumerate(lines) if re.match(rf"### {re.escape(num)}(\s|$)", l)), None)
    if start is None:
        sys.exit(f"module has no section ### {num}")
    end = next((i for i in range(start + 1, len(lines)) if re.match(r"##+ ", lines[i]) and re.match(r"##(#)? ", lines[i])
                and not lines[i].startswith("####")), len(lines))
    return start, end


def cmd_apply(nn, plan_path):
    mod, upd, m, fmap = load_maps(nn)
    blocks = parse_update(rd(os.path.join(WORK, nn, "update.md")))
    path = os.path.join(META, mod + ".md")
    text = rd(path)
    if plan_path.endswith(".py"):
        ns = {}
        exec(open(plan_path, encoding="utf-8").read(), ns)
        plan = ns["PLAN"]
    else:
        plan = json.load(open(plan_path, encoding="utf-8"))
    for n, op in enumerate(plan, 1):
        kind = op["op"]
        body = expand_u(op.get("text", ""), blocks) if "text" in op else None
        if kind == "replace":
            if text.count(op["find"]) != 1:
                sys.exit(f"op {n}: 'find' occurs {text.count(op['find'])} times: {op['find'][:70]!r}")
            text = text.replace(op["find"], expand_u(op["with"], blocks))
        elif kind == "span":
            s0 = text.find(op["start"])
            if s0 < 0 or text.count(op["start"]) != 1:
                sys.exit(f"op {n}: span start occurs {text.count(op['start'])} times: {op['start'][:70]!r}")
            e0 = text.find(op["end"], s0)
            if e0 < 0 or e0 + len(op["end"]) - s0 > 3000:
                sys.exit(f"op {n}: span end not found within 3000 characters: {op['end'][:70]!r}")
            text = text[:s0] + expand_u(op["with"], blocks) + text[e0 + len(op["end"]):]
        elif kind in ("insert_before", "insert_after"):
            a = op["anchor"]
            if text.count(a) != 1:
                sys.exit(f"op {n}: anchor occurs {text.count(a)} times: {a[:70]!r}")
            text = text.replace(a, body + a if kind == "insert_before" else a + body)
        elif kind == "table_append":
            lines = text.split("\n")
            idx = [i for i, l in enumerate(lines) if l.startswith(op["after_row_startswith"])]
            if len(idx) != 1:
                sys.exit(f"op {n}: table row found {len(idx)} times: {op['after_row_startswith'][:60]!r}")
            i = idx[0]
            while i + 1 < len(lines) and lines[i + 1].startswith("|"):
                i += 1
            lines[i + 1:i + 1] = body.split("\n")
            text = "\n".join(lines)
        elif kind == "section_add":
            lines = text.split("\n")
            s, e = sec_range(lines, op["section"])
            si = max((i for i in range(s, e) if lines[i].startswith("Sources:")), default=None)
            if si is None:
                sys.exit(f"op {n}: section {op['section']} has no Sources: line")
            if body.strip():
                lines[si:si] = body.split("\n") + [""]
                si += body.count("\n") + 2
            if op.get("sources"):
                lines[si] = lines[si].rstrip().rstrip(".") + "; " + expand_u(op["sources"], blocks)
            text = "\n".join(lines)
        elif kind == "section_new":
            lines = text.split("\n")
            s, e = sec_range(lines, op["after"])
            lines[e:e] = body.split("\n") + [""]
            text = "\n".join(lines)
        else:
            sys.exit(f"op {n}: unknown op {kind}")
    wr(path, text)
    print(f"applied {n} operations to {mod}.md ({len(text)} chars)")


# ---------- check ----------

NUM = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?%?")
URL = re.compile(r"https?://[^\s)\]>`]+")
QUO = re.compile(r"(?<![\w])[\"“]([^\"“”\n]{8,160}?)[\"”](?![\w])")


def toks(text):
    body = "\n".join(l for l in text.split("\n") if not l.startswith("Sources:"))
    body = re.sub(r"\]\([^)]*\)", "]", body)
    urls = set(URL.findall(text))
    body = URL.sub("", body)
    body = re.sub(r"\bF\d+\b|\bT\d\d(-[A-Z])?\b|\b\d\d-[a-z-]+\b|\b[A-Z]\d+\b", "", body)
    nums = {n.rstrip(".,").replace(",", "") for n in NUM.findall(body)}
    quotes = {re.sub(r"\W+", " ", q).strip().lower() for q in QUO.findall(body)}
    return nums, urls, quotes


def cited(text, mp):
    out = set()
    for l in text.split("\n"):
        if l.startswith("Sources:"):
            for k in expand(re.sub(r"\bT\d\d.*?(?=;|$)", "", l)):
                if f"F{k}" in mp:
                    out.add(mp[f"F{k}"]["fid"])
    return out


def ctx(text, tok):
    i = text.find(tok)
    return text[max(0, i - 50): i + len(tok) + 40].replace("\n", " ") if i >= 0 else ""


def cmd_check(nn):
    mod, upd, m, fmap = load_maps(nn)
    old = subprocess_show(f"meta/{mod}.md")
    new = rd(os.path.join(META, mod + ".md"))
    u = rd(os.path.join(WORK, nn, "update.md"))
    old_map = json.loads(subprocess_show(f"meta/research/source-maps/{mod}.json"))
    ok = True
    n_old, u_old, q_old = toks(old)
    n_upd, u_upd, q_upd = toks(u)
    n_new, u_new, q_new = toks(new)
    for label, (ns, us, qs), src in (("module", (n_old, u_old, q_old), old), ("update", (n_upd, u_upd, q_upd), u)):
        miss_n = sorted(ns - n_new, key=lambda x: (len(x), x))
        cited_urls = {m[k]["url"] for k in m if k in {f"F{x}" for l in new.split("\n") if l.startswith("Sources:") for x in expand(l)}}
        miss_u = sorted(u for u in us - u_new if not any(c.startswith(u.rstrip("/")) or u.startswith(c) for c in cited_urls))
        miss_q = sorted(qs - {re.sub(r"\W+", " ", q).strip().lower() for q in QUO.findall(new)} - q_new)
        print(f"-- {label}: numbers {len(ns)} (missing {len(miss_n)}), links {len(us)} (missing {len(miss_u)}), quotations {len(qs)} (missing {len(miss_q)})")
        for x in miss_n:
            print(f"   number {x}: …{ctx(src, x)}…")
        for x in miss_u:
            print(f"   link {x}")
        for x in miss_q:
            print(f"   quote {x[:90]}")
        ok &= not (miss_n or miss_u or miss_q)
    # citations
    c_old = cited(old, old_map)
    c_new = cited(new, m)
    upd_map = json.loads(subprocess_show(f"meta/research/source-maps/{upd}.json"))
    c_upd = cited(subprocess_show(f"meta/{upd}.md"), upd_map)
    for label, s in (("module", c_old), ("update", c_upd)):
        miss = sorted(s - c_new)
        print(f"-- {label} facts cited {len(s)}; missing in merged {len(miss)}")
        for f in miss[:40]:
            print("   ", f)
        ok &= not miss
    bad = [k for k, v in old_map.items() if m.get(k) != v]
    print(f"-- old source-map entries changed or lost: {len(bad)}")
    ok &= not bad
    # every F number cited in the merged module resolves
    unres = [k for l in new.split("\n") if l.startswith("Sources:") for k in expand(l) if f"F{k}" not in m]
    print(f"-- F numbers in merged Sources lines not in the source map: {len(unres)}")
    ok &= not unres
    # headings
    hs = lambda t: [re.sub(r"\s+", " ", h).strip() for h in re.findall(r"^#{2,3} (.+)$", t, flags=re.M)]
    gone = [h for h in hs(old) if h not in hs(new)]
    print(f"-- module headings no longer present: {gone}")
    print("RESULT:", "all survive" if ok else "see the lists above")


def subprocess_show(rel):
    import subprocess
    return subprocess.run(["git", "show", f"{BASE}:{rel}"], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def cmd_map(nn):
    mod, upd, m, fmap = load_maps(nn)
    blocks = parse_update(rd(os.path.join(WORK, nn, "update.md")))
    mtext = rd(os.path.join(META, mod + ".md"))
    heads = {mm.group(1): mm.group(2) for mm in re.finditer(r"^### ([\d.]+) (.+)$", mtext, flags=re.M)}
    shown = set()
    for k, v in blocks.items():
        if k.startswith(("src:", "title:")):
            continue
        top = "/" not in k
        if not top:
            base = k.split("/", 1)[0]
            if base not in shown and base not in blocks:
                print(f"{base[:44]:44}        (sub-blocks only)")
            shown.add(base)
            print(f"      {k.split('/', 1)[1][:70]:70} {len(v):6}")
            continue
        shown.add(k)
        n = k.split("~")[0]
        if re.fullmatch(r"[\d.]+", n):
            where = f"module {n}: {heads[n][:50]}" if n in heads else "NEW section (module has none)"
        else:
            where = ""
        print(f"{k[:44]:44} {len(v):6}  {where}")


def _norm(s):
    s = re.sub(r"`[^`]*`|\bF\d+\b|\[|\]|\([^)]*\.md[^)]*\)", " ", s)
    return re.findall(r"[a-z0-9][a-z0-9.,%'+-]*", s.lower())


def _units(text):
    for i, l in enumerate(text.split("\n"), 1):
        if l.startswith(("Sources:", "|---", "#")):
            continue
        cells = [c for c in l.split("|")] if l.startswith("|") else [l]
        for c in cells:
            for s in re.split(r"(?<=[.!?])\s+(?=[A-Z\"“*])", c):
                w = _norm(s)
                if len(w) >= 8:
                    yield i, s.strip(), w


def cmd_dupes(nn, threshold="0.85"):
    import difflib
    thr = float(threshold)
    mod, upd, m, fmap = load_maps(nn)
    mtext = rd(os.path.join(META, mod + ".md"))
    cur_sec, msents, idx = "", [], {}
    for i, l in enumerate(mtext.split("\n"), 1):
        mm = re.match(r"###? ([\d.]+) ", l)
        if mm:
            cur_sec = mm.group(1)
    for ln, s, w in _units(mtext):
        msents.append((ln, s, w))
    for j, (ln, s, w) in enumerate(msents):
        for tok in set(w):
            idx.setdefault(tok, []).append(j)
    sec_of, cur = {}, ""
    for i, l in enumerate(mtext.split("\n"), 1):
        mm = re.match(r"###? ([\d.]+) ", l)
        if mm:
            cur = mm.group(1)
        sec_of[i] = cur
    blocks = parse_update(rd(os.path.join(WORK, nn, "update.md")))
    for k, v in blocks.items():
        if k.startswith(("src:", "title:")) or not v:
            continue
        total, hits = 0, []
        for _, s, w in _units(v):
            total += 1
            cand = {}
            for tok in set(w):
                if len(idx.get(tok, ())) < 60:
                    for j in idx.get(tok, ()):
                        cand[j] = cand.get(j, 0) + 1
            best = (0, None)
            for j, c in sorted(cand.items(), key=lambda x: -x[1])[:8]:
                if c < len(set(w)) * 0.5:
                    break
                r = difflib.SequenceMatcher(None, w, msents[j][2]).ratio()
                if r > best[0]:
                    best = (r, j)
            if best[0] >= thr:
                ln = msents[best[1]][0]
                hits.append((best[0], s, ln, sec_of.get(ln, "")))
        print(f"{k[:60]:60} {total:4} sentences, {len(hits):3} in the module already")
        for r, s, ln, sec in hits:
            print(f"      {r:.2f}  {s[:70]!r}  -> module line {ln} (section {sec})")


def cmd_leftovers(nn):
    import difflib
    mod, upd, m, fmap = load_maps(nn)
    old = subprocess_show(f"meta/{mod}.md").split("\n")
    new = rd(os.path.join(META, mod + ".md")).split("\n")
    pat = re.compile(r"\b(the|this) module\b|module section|\bthe update\b|this update|\(new\)|\bnew:|module (says|states|gives|has|lacks|agrees)", re.I)
    oldset = set(old)
    n = 0
    for i, l in enumerate(new, 1):
        if l not in oldset and pat.search(l):
            n += 1
            mm = pat.search(l)
            print(f"line {i}: …{l[max(0, mm.start() - 60): mm.end() + 60]}…")
    print(n, "added line(s) with such wording")


def cmd_refs(nn):
    mod, upd, m, fmap = load_maps(nn)
    pat = re.compile(rf"(\[[^\]]*\])\({re.escape(upd)}\.md(#[^)]*)?\)")
    n = 0
    for dp, dn, fn in os.walk(ROOT):
        if ".git" in dp.split(os.sep):
            continue
        for f in fn:
            if not f.endswith(".md") or f == upd + ".md":
                continue
            p = os.path.join(dp, f)
            t = rd(p)
            t2 = pat.sub(lambda mm: f"{mm.group(1)}({mod}.md{mm.group(2) or ''})", t)
            t2 = t2.replace(f"[{upd}]", f"[{mod}]")
            if t2 != t:
                wr(p, t2)
                n += 1
                print("  re-pointed in", os.path.relpath(p, ROOT))
    print(n, "file(s) changed")


if __name__ == "__main__":
    c, a = sys.argv[1], sys.argv[2:]
    {"prep": cmd_prep, "addfact": cmd_addfact, "apply": cmd_apply, "check": cmd_check, "refs": cmd_refs, "map": cmd_map, "dupes": cmd_dupes, "leftovers": cmd_leftovers}[c](*a)
