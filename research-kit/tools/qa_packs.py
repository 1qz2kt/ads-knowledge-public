#!/usr/bin/env python3
"""Build question packs for cheap answering from a corpus (no model tokens).

  python3 qa_packs.py --db corpus.sqlite --questions bank.jsonl --out DIR \
      [--route official-search] [--per-question 5000] [--per-pack 5] [--per-url 2]

For each question (JSONL with qid, question, search_terms), select.py's ranking
picks the best passages for its comma-separated search terms (bm25 x signal boost),
capped at --per-question characters. Questions are packed --per-pack to a file
(p001.md ...), each as "### Qnnn: question" followed by its passages under
"=== SOURCE: <url>" lines, so answers can cite the exact page. A question whose
terms match nothing is listed in manifest.json as "no_passages", never dropped.
"""
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:] = [p for p in sys.path if os.path.abspath(p or os.getcwd()) != _HERE]
import selectors  # noqa: E402,F401
sys.path.append(_HERE)

import argparse  # noqa: E402
import json  # noqa: E402

import kitlib as K  # noqa: E402
import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location("kit_select", os.path.join(_HERE, "select.py"))
_kit_select = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_kit_select)
pick_passages = _kit_select.select  # tools/select.py, loaded by path so the stdlib "select" is untouched


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--db", required=True)
    a.add_argument("--questions", required=True)
    a.add_argument("--out", required=True)
    a.add_argument("--route", default="")
    a.add_argument("--per-question", type=int, default=5000)
    a.add_argument("--per-pack", type=int, default=5)
    a.add_argument("--per-url", type=int, default=2)
    o = a.parse_args()
    con = K.open_ro(o.db)
    qs = [q for q in K.read_jsonl(o.questions) if not o.route or q.get("route") == o.route]
    os.makedirs(o.out, exist_ok=True)
    blocks, none = [], []
    for q in qs:
        terms = [t.strip() for t in (q.get("search_terms") or "").split(",") if t.strip()]
        queries = ['"%s"' % t.replace('"', "") for t in terms] or [q["question"]]
        picked, _omitted, used = pick_passages(con, queries, o.per_url, o.per_question, 0, False, None, False)
        if not picked:
            none.append(q["qid"])
            continue
        lines = [f"### {q['qid']}: {q['question']}"]
        cur = None
        for r in picked:
            if r["url"] != cur:
                cur = r["url"]
                lines.append(f"=== SOURCE: {cur}")
            lines.append(f"[{r['heading'] or 'top'}] {r['text']}")
        blocks.append((q["qid"], "\n".join(lines), used))
    manifest = {"packs": [], "no_passages": none}
    for n in range(0, len(blocks), o.per_pack):
        chunk = blocks[n:n + o.per_pack]
        pid = f"p{n // o.per_pack + 1:03d}"
        path = os.path.join(o.out, pid + ".md")
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n\n".join(b[1] for b in chunk) + "\n")
        manifest["packs"].append({"id": pid, "file": path, "qids": [b[0] for b in chunk],
                                  "chars": sum(b[2] for b in chunk)})
    json.dump(manifest, open(os.path.join(o.out, "manifest.json"), "w"), indent=1)
    print(f"qa_packs: {len(qs)} questions, {len(blocks)} with passages in {len(manifest['packs'])} packs, "
          f"{len(none)} with no passages: {none}")


if __name__ == "__main__":
    main()
