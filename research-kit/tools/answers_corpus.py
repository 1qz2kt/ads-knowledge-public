#!/usr/bin/env python3
"""Turn AI-advisor answers into a mini corpus and extraction batches (no model tokens).

  python3 answers_corpus.py --answers answers.jsonl --scheme meta-ai --out DIR \
      [--bank bank.jsonl] [--max-chars 20000]

Each answer line (qid, question, answer, followup_q, followup_a) becomes one page,
<scheme>://<qid>, whose text is the question, the answer and any follow-up. Writes:
  DIR/corpus.sqlite   tables pages and page_text, so verify_quotes / wave.py post can
                      check every quote against the answer text;
  DIR/batches/bNNNN.md  pages grouped by topic (from --bank or the answer's topic),
                      "=== PAGE n: <scheme>://<qid>" lines, at most --max-chars;
  DIR/batches/manifest.json  in make_batches.py format.
Facts extracted from these batches get lane ai-advisor, so tier [A].
"""
import argparse, json, os, sqlite3


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--answers", required=True)
    a.add_argument("--scheme", required=True)
    a.add_argument("--out", required=True)
    a.add_argument("--bank")
    a.add_argument("--max-chars", type=int, default=20000)
    o = a.parse_args()
    topics = {}
    if o.bank:
        for line in open(o.bank, encoding="utf-8"):
            if line.strip():
                q = json.loads(line)
                topics[q["qid"]] = q.get("topic") or q.get("module") or "ADV"
    os.makedirs(os.path.join(o.out, "batches"), exist_ok=True)
    db = os.path.join(o.out, "corpus.sqlite")
    if os.path.exists(db):
        os.remove(db)
    con = sqlite3.connect(db)
    con.executescript("""create table pages(url text primary key, final_url text, status integer, title text,
        chars integer, is_stub integer default 0, run_id integer default 1);
        create table page_text(url text primary key, text text);""")
    pages = []
    for line in open(o.answers, encoding="utf-8"):
        if not line.strip():
            continue
        r = json.loads(line)
        if not r.get("answer"):
            continue
        url = f"{o.scheme}://{r['qid']}"
        parts = [f"Question: {r['question']}", f"Answer: {r['answer']}"]
        if r.get("followup_q") and r.get("followup_a"):
            parts += [f"Follow-up question: {r['followup_q']}", f"Follow-up answer: {r['followup_a']}"]
        text = "\n\n".join(parts)
        con.execute("insert or replace into pages values (?,?,?,?,?,0,1)", (url, url, 200, r["question"][:200], len(text)))
        con.execute("insert or replace into page_text values (?,?)", (url, text))
        pages.append((topics.get(r["qid"], r.get("topic") or "ADV"), url, text))
    con.commit()
    by_topic = {}
    for t, u, x in pages:
        by_topic.setdefault(t, []).append((u, x))
    manifest = {"batches": [], "unassigned": [], "topics": {t: len(v) for t, v in by_topic.items()}}
    n = 0
    for t in sorted(by_topic):
        cur, size, rank = [], 0, 0
        items = by_topic[t] + [None]
        for it in items:
            if it is None or (cur and size + len(it[1]) > o.max_chars):
                if cur:
                    n += 1
                    rank += 1
                    bid = f"b{n:04d}"
                    path = os.path.abspath(os.path.join(o.out, "batches", bid + ".md"))
                    with open(path, "w", encoding="utf-8") as f:
                        f.write(f"topic: {t}\n\n")
                        for k, (u, x) in enumerate(cur, 1):
                            f.write(f"=== PAGE {k}: {u}\n\n{x}\n\n")
                    manifest["batches"].append({"id": bid, "topic": t, "rank": rank, "file": path, "best_score": 0,
                                                "pages": [u for u, _ in cur], "chars": size})
                cur, size = [], 0
                if it is None:
                    break
            cur.append(it)
            size += len(it[1])
    json.dump(manifest, open(os.path.join(o.out, "batches", "manifest.json"), "w"), indent=1)
    print(f"answers_corpus: {len(pages)} answers, {len(manifest['batches'])} batches -> {o.out}")


if __name__ == "__main__":
    main()
