import contextlib
import io
import json
import os
import sqlite3
import tempfile
import unittest

from helpers import FIX, load_tool, make_corpus, read_fixture

select_tool = load_tool("select")
verify = load_tool("verify_quotes")
facts_tools = load_tool("facts_tools")
diff_update = load_tool("diff_update")
audit = load_tool("audit_numbers")
K = __import__("sys").modules["kitlib"]


def run(mod, argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = mod.main(argv)
    return code, out.getvalue(), err.getvalue()


PAGE1 = "http://example.test/page1"
PAGE2 = "http://example.test/page2"


def corpus(tmp):
    db = os.path.join(tmp, "c.sqlite")
    t1 = K.html_to_doc(read_fixture("page1.html").decode(), PAGE1)["text"]
    t2 = K.html_to_doc(read_fixture("page2.html").decode(), PAGE2)["text"]
    make_corpus(db, {PAGE1: t1, PAGE2: t2})
    return db


class SelectTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = corpus(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_query_markdown_and_cap(self):
        code, out, _ = run(select_tool, ["--db", self.db, "cached prefix"])
        self.assertEqual(code, 0)
        self.assertIn("## " + PAGE1, out)
        self.assertIn("### Limits", out)
        self.assertIn("1,024 tokens", out)
        code, out, _ = run(select_tool, ["--db", self.db, "rate OR prefix", "--max-chars", "120"])
        self.assertLessEqual(len(out.split("-->")[1]) , 400)  # tiny budget: one passage only

    def test_signal_boost_prefers_constraints(self):
        a = "The feature is useful for many teams and works well in practice for them."
        b = "The feature must be enabled; the limit is at least 1,024 tokens, up to 4 times, default 5%."
        self.assertGreater(K.signal_boost(b), K.signal_boost(a))
        self.assertLessEqual(K.signal_boost(b), 0.75)

    def test_checklist_json_and_fallback(self):
        cl = os.path.join(self.tmp.name, "cl.txt")
        with open(cl, "w") as fh:
            fh.write("# items\nrate limit\nzzzznothing\n")
        code, out, _ = run(select_tool, ["--db", self.db, "--checklist", cl, "--per-url", "1"])
        self.assertIn("1/2 items hit", out)
        self.assertIn("no hit: zzzznothing", out)
        code, out, _ = run(select_tool, ["--db", self.db, "prompt banana", "--json"])  # AND fails -> OR fallback
        rows = [json.loads(x) for x in out.splitlines()]
        self.assertTrue(rows)
        self.assertTrue({"url", "heading", "text", "score"} <= set(rows[0]))
        code, out, _ = run(select_tool, ["--db", self.db, "prompt banana", "--json", "--strict"])
        self.assertEqual(out.strip(), "")
        code, out, _ = run(select_tool, ["--db", self.db, 'bad "quote'])  # FTS syntax error must not crash
        self.assertEqual(code, 0)

    def test_full(self):
        code, out, _ = run(select_tool, ["--db", self.db, "--full", PAGE2])
        self.assertIn("50 requests per minute", out)
        code, out, err = run(select_tool, ["--db", self.db, "--full", "http://nope/"])
        self.assertEqual(code, 1)

    def test_diacritics_kept(self):
        code, out, _ = run(select_tool, ["--db", self.db, "tiếng", "--strict"])
        self.assertIn("Bộ nhớ đệm", out)
        code, out, _ = run(select_tool, ["--db", self.db, "tieng", "--strict"])
        self.assertNotIn("Bộ nhớ đệm", out)


class VerifyTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = corpus(self.tmp.name)
        self.facts = os.path.join(self.tmp.name, "f.jsonl")
        with open(os.path.join(FIX, "facts.jsonl")) as fh, open(self.facts, "w") as out:
            out.write(fh.read().replace("PAGE1", PAGE1))

    def tearDown(self):
        self.tmp.cleanup()

    def test_exact_fuzzy_no(self):
        outp = os.path.join(self.tmp.name, "o.jsonl")
        code, out, _ = run(verify, ["--db", self.db, self.facts, "--out", outp, "--max-unverified", "1"])
        self.assertEqual(code, 0)
        with open(outp) as fh:
            res = {r["fid"]: r for r in map(json.loads, fh)}
        self.assertEqual(res["F1"]["verified"], "exact")
        self.assertEqual(res["F2"]["verified"], "exact")  # case-insensitive
        self.assertEqual(res["F3"]["verified"], "fuzzy")
        self.assertGreaterEqual(res["F3"]["score"], 0.92)
        self.assertEqual(res["F4"]["verified"], "no")
        self.assertEqual(res["F5"]["verified"], "no")
        self.assertIn("exact 2, fuzzy 1, unverified 2", out)

    def test_exit_code_2(self):
        code, _out, err = run(verify, ["--db", self.db, self.facts])
        self.assertEqual(code, 2)
        self.assertIn("unverified 2", err)

    def test_normalisation(self):
        t = K.fold("He said “don’t” — it’s  **fine**")
        self.assertEqual(t, 'he said "don\'t" - it\'s fine')
        self.assertEqual(verify.verify(K.fold("Alpha  beta\ngamma"), "ALPHA beta gamma", 0.92), ("exact", 1.0))
        res, score = verify.verify(K.fold("x" * 500 + " the quick brown fox jumps over the lazy dog " + "y" * 500),
                                   "the quick brown fox jumpd over the lazy dog", 0.92)
        self.assertEqual(res, "fuzzy")
        self.assertEqual(verify.verify(K.fold("some unrelated text here"), "completely different statement", 0.92)[0],
                         "no")


FACTS = [
    {"fid": "F1", "topic": "T04", "lane": "official", "claim": "A cost cap needs at least 50 conversions per week per ad set.", "note": ""},
    {"fid": "F2", "topic": "T04", "lane": "practitioner", "claim": "A cost cap needs at least 50 conversions per week per ad set!", "note": ""},
    {"fid": "F3", "topic": "T04", "lane": "meta-ai", "claim": "A cost cap needs at least 100 conversions per week per ad set.", "note": ""},
    {"fid": "F4", "topic": "T04", "lane": "official", "claim": "The daily budget minimum for conversions is 1 USD for traffic ads.", "note": ""},
    {"fid": "F5", "topic": "T05", "lane": "official", "claim": "A cost cap needs at least 50 conversions per week per ad set.", "note": ""},
    {"fid": "F6", "topic": "T04", "lane": "official", "claim": "The learning phase budget ends after seven days or fifty events.", "note": "learning"},
]


class FactsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.tmp.name, "f.jsonl")
        with open(self.path, "w") as fh:
            fh.write("\n".join(json.dumps(f) for f in FACTS) + "\n\n")
        self.kb = os.path.join(self.tmp.name, "kb.sqlite")
        con = sqlite3.connect(self.kb)
        con.execute("create table facts(topic, lane, fid, claim, tier, src, conf, note, file)")
        for f in FACTS:
            con.execute("insert into facts values(?,?,?,?,?,?,?,?,?)",
                        (f["topic"], f["lane"], f["fid"], f["claim"], "M", "S1", "H", f["note"], "x.md"))
        con.commit()
        con.close()

    def tearDown(self):
        self.tmp.cleanup()

    def test_dedup_within_topic(self):
        for src in (["--facts", self.path], ["--kb", self.kb]):
            code, out, _ = run(facts_tools, ["dedup", "--json"] + src)
            clusters = [json.loads(x) for x in out.splitlines()]
            self.assertEqual(len(clusters), 1)
            self.assertEqual(sorted(clusters[0]["fids"]), ["official#F1", "practitioner#F2"])  # F3 has another number, F5 other topic
            self.assertEqual(clusters[0]["topic"], "T04")

    def test_conflicts(self):
        code, out, _ = run(facts_tools, ["conflicts", "--facts", self.path, "--json"])
        rows = [json.loads(x) for x in out.splitlines()]
        pairs = {(r["a"]["ref"].split()[-1], r["b"]["ref"].split()[-1]) for r in rows}
        self.assertTrue(any({"official#F1", "meta-ai#F3"} == set(p) for p in pairs), pairs)
        top = [r for r in rows if {r["a"]["ref"].split()[-1], r["b"]["ref"].split()[-1]} == {"official#F1", "meta-ai#F3"}][0]
        self.assertEqual((top["only_a"], top["only_b"]), (["50"], ["100"]))
        self.assertGreaterEqual(top["n_shared"], 2)
        self.assertFalse(any({"official#F1", "practitioner#F2"} == {r["a"]["ref"].split()[-1], r["b"]["ref"].split()[-1]}
                             for r in rows))  # same numbers: not a conflict

    def test_coverage(self):
        cl = os.path.join(self.tmp.name, "cl.txt")
        with open(cl, "w") as fh:
            fh.write("cost cap\nlearning phase\nbid strategies\nROAS\n")
        code, out, _ = run(facts_tools, ["coverage", "--kb", self.kb, "--checklist", cl])
        self.assertIn("- bid strategies", out)
        self.assertIn("- ROAS", out)
        self.assertNotIn("- cost cap", out)
        self.assertNotIn("- learning phase", out)
        self.assertIn("2 with zero facts", out)

    def test_kb_is_read_only(self):
        before = os.path.getmtime(self.kb)
        run(facts_tools, ["dedup", "--kb", self.kb])
        self.assertEqual(before, os.path.getmtime(self.kb))
        with self.assertRaises(sqlite3.OperationalError):
            K.open_ro(self.kb).execute("insert into facts(fid) values('x')")


MODULE = """# 99 Test module

## 1. Intro

Some words without numbers.

Sources: T04 official#F1

## 2. Rules

### 2.1 Weekly minimum

A cost cap needs at least 50 conversions per week. It exits learning after 7 days (see 2.1). The budget is USD 1,000 or 1k.
Learning ends after seven days. The record was set on 2024-03-11 and 25% of it.
Meta also says 777 events are needed.

Sources: T04 official#F1–F2; practitioner#F1

### 2.2 Other

Another fact says 12 ads.

Sources: T04 meta-ai#F9
"""


class DiffAuditTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        t = self.tmp.name
        self.kb = os.path.join(t, "kb.sqlite")
        con = sqlite3.connect(self.kb)
        con.executescript("""create table facts(topic, lane, fid, claim, tier, src, conf, note, file);
        create table sources(topic, lane, sid, title, publisher, url, published, tier, file);""")
        rows = [
            ("T04", "official", "F1", "A cost cap needs at least 50 conversions per week.", "S1"),
            ("T04", "official", "F2", "Budget of USD 1000 in total; exits learning after seven days; set 11 March 2024; 25 percent.", "S2"),
            ("T04", "official", "F3", "Unrelated 5.", "S2"),
            ("T04", "practitioner", "F1", "Practitioner says 12 ads.", "S1, S7"),
            ("", "changelog-official", "F4", "CHANGE 2024-03-11: something", "S1"),
        ]
        for tp, lane, fid, claim, src in rows:
            con.execute("insert into facts values(?,?,?,?,?,?,?,?,?)", (tp, lane, fid, claim, "M", src, "H", "", "x"))
        con.execute("insert into sources values('T04','official','S1','a','b','https://Example.com/docs/a/','','M','x')")
        con.execute("insert into sources values('T04','official','S2','a','b','https://example.com/docs/b.md','','M','x')")
        con.execute("insert into sources values('T04','practitioner','S7','a','b','https://example.com/docs/c','','M','x')")
        con.commit()
        con.close()
        self.mods = os.path.join(t, "mods")
        os.mkdir(self.mods)
        self.mod = os.path.join(self.mods, "99-test.md")
        with open(self.mod, "w") as fh:
            fh.write(MODULE)

    def tearDown(self):
        self.tmp.cleanup()

    def test_parse_sources(self):
        refs = K.parse_sources("T03 official#F12–F14, F20; official-dev#F5; changelog#F4 (AI answer); ui#UI3-F2")
        self.assertEqual([(r[0], r[1], r[2] + str(r[3])) for r in refs],
                         [("T03", "official", "F12"), ("T03", "official", "F13"), ("T03", "official", "F14"),
                          ("T03", "official", "F20"), ("T03", "official-dev", "F5"), ("T03", "changelog", "F4"),
                          ("T03", "ui", "UI3-F2")])
        idx = K.LaneIndex(K.load_facts(kb_path=self.kb))
        got = idx.resolve(K.parse_sources("T04 official#F1-F3; practitioner#F1; changelog#F4; official#F99"))
        self.assertEqual(got, {("T04", "official", "F1"), ("T04", "official", "F2"), ("T04", "official", "F3"),
                               ("T04", "practitioner", "F1"), ("", "changelog-official", "F4")})

    def test_audit_numbers(self):
        facts = K.load_facts(kb_path=self.kb)
        idx = K.LaneIndex(facts)
        ft = {(f["topic"], f["lane"], f["fid"]): K.numbers_in(f["claim"] + " " + f["note"], words=True) for f in facts}
        rows, st = audit.audit(self.mod, idx, ft)
        flagged = {r["sentence"]: r["missing"] for r in rows}
        self.assertEqual(flagged, {"Meta also says 777 events are needed.": ["777"],
                                   "Another fact says 12 ads.": ["12"]})  # F9 does not exist -> nothing cited
        self.assertEqual(st["flagged"], 2)
        # these all pass: 1,000 = 1000 = 1k; seven = 7; ISO date = 11 March 2024; 25% = 25 percent; (see 2.1) ignored
        self.assertEqual(st["numeric"], 6)
        code, out, err = run(audit, [self.mod, "--kb", self.kb])
        self.assertIn("777 -> NOT-FOUND", out)
        self.assertIn("flagged 2", err)

    def test_number_normalisation(self):
        self.assertEqual(K.numbers_in("1,000 and 1000 and 1k and $1.0k"), {"1000"})
        self.assertEqual(K.numbers_in("10% and 10 percent and 10 per cent"), {"10"})
        self.assertEqual(K.numbers_in("2.5 million"), {"2500000"})
        self.assertEqual(K.numbers_in("on March 11, 2024"), {"3", "11", "2024"})
        self.assertEqual(K.numbers_in("API v1.2.3 and F12 and section 2.4"), {"1.2.3"})

    def test_diff_update_report(self):
        db = os.path.join(self.tmp.name, "c.sqlite")
        crawl = load_tool("crawl")
        con = sqlite3.connect(db)
        con.executescript(crawl.SCHEMA)
        for rid in (1, 2):
            con.execute("insert into runs(run_id, started, finished) values(?,?,?)", (rid, "t", "t"))
        pr = [(1, "https://example.com/docs/a", "h1"), (2, "https://example.com/docs/a", "h1b"),
              (1, "https://example.com/docs/b", "h2"), (2, "https://example.com/docs/b", "h2"),
              (1, "https://example.com/docs/c.md", "h3"), (1, "https://example.com/other", "h4"),
              (2, "https://example.com/docs/c.md", None)]
        for rid, url, h in pr:
            con.execute("insert into page_runs values(?,?,?,?,?,?)",
                        (rid, url, 200 if h else 404, "x" if h else "gone", h, ""))
        con.commit()
        con.close()
        outp = os.path.join(self.tmp.name, "r.md")
        code, out, _ = run(diff_update, ["--db", db, "--kb", self.kb, "--modules", self.mods, "--out", outp])
        self.assertEqual(code, 0)
        with open(outp) as fh:
            rep = fh.read()
        self.assertIn("changed 1", rep)
        self.assertIn("gone 2", rep)  # c.md 404 and 'other' missing from latest
        self.assertIn("### https://example.com/docs/a (changed)", rep)
        # a (S1) -> facts official F1, practitioner F1, changelog F4 -> sections 1. Intro and 2.1 (not 2.2)
        self.assertIn("| 99-test.md | 1. Intro |", rep)
        self.assertIn("| 99-test.md | 2.1 Weekly minimum |", rep)
        self.assertNotIn("| 99-test.md | 2.2 Other |", rep)
        # c.md is gone and its source S7 -> practitioner F1 (already in 2.1)
        self.assertIn("kb sources: T04 practitioner#S7", rep)
        self.assertIn("https://example.com/other", rep)  # gone, but no kb source row


if __name__ == "__main__":
    unittest.main()
