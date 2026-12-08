"""Published knowledge: 'Sources: F1–F5, F10' lines resolved through source-maps/<module>.json and facts.jsonl.

The same small module is written in both citation formats (internal 'T04 official#F1' with a kb.sqlite, and
published 'F1' with facts.jsonl plus a source map); diff_update and audit_numbers must give the same answer.
"""
import contextlib
import io
import json
import os
import sqlite3
import tempfile
import unittest

from helpers import load_tool

diff_update = load_tool("diff_update")
audit = load_tool("audit_numbers")
crawl = load_tool("crawl")
K = __import__("sys").modules["kitlib"]


def run(mod, argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = mod.main(argv)
    return code, out.getvalue(), err.getvalue()


BODY = """# 99 Test module

## 1. Intro

Some words without numbers.

{s1}

## 2. Rules

### 2.1 Weekly minimum

A cost cap needs at least 50 conversions per week. It exits learning after 7 days (see 2.1). The budget is USD 1,000 or 1k.
Learning ends after seven days. The record was set on 2024-03-11 and 25% of it.
Meta also says 777 events are needed.

{s2}

### 2.2 Other

Another fact says 12 ads.

{s3}
"""
OLD = BODY.format(s1="Sources: T04 official#F1", s2="Sources: T04 official#F1–F2; practitioner#F1",
                  s3="Sources: T04 meta-ai#F9")
NEW = BODY.format(s1="Sources: F1", s2="Sources: F1–F2; F3; rulings (T03: budget, 2025-05-01)",
                  s3="Sources: F9 (AI answer)")

# (topic, lane, internal number, published fact ID, claim, internal sources, published url field)
FACTS = [
    ("T04", "official", "F1", "official-aaa-001", "A cost cap needs at least 50 conversions per week.", "S1",
     "https://Example.com/docs/a/"),
    ("T04", "official", "F2", "v1-T04-official-F2-S2",
     "Budget of USD 1000 in total; exits learning after seven days; set 11 March 2024; 25 percent.", "S2",
     "https://example.com/docs/b.md"),
    ("T04", "official", "F3", "official-aaa-003", "Unrelated 5.", "S2", "https://example.com/docs/b.md"),
    ("T04", "practitioner", "F1", "v1-T04-practitioner-F1-S1, S7", "Practitioner says 12 ads.", "S1, S7",
     "https://example.com/docs/a; https://example.com/docs/c.md"),
    ("", "changelog-official", "F4", "v1--changelog-official-F4-S1", "CHANGE 2024-03-11: something", "S1",
     "https://example.com/docs/a"),
]
SOURCE_MAP = {"F1": "official-aaa-001", "F2": "v1-T04-official-F2-S2", "F3": "v1-T04-practitioner-F1-S1, S7",
              "F4": "v1--changelog-official-F4-S1"}


class PublishedSourcesTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        t = self.tmp.name
        # internal format: kb.sqlite + a module citing 'T04 official#F1'
        self.kb = os.path.join(t, "kb.sqlite")
        con = sqlite3.connect(self.kb)
        con.executescript("""create table facts(topic, lane, fid, claim, tier, src, conf, note, file);
        create table sources(topic, lane, sid, title, publisher, url, published, tier, file);""")
        for tp, lane, num, _fid, claim, src, _url in FACTS:
            con.execute("insert into facts values(?,?,?,?,?,?,?,?,?)", (tp, lane, num, claim, "M", src, "H", "", "x"))
        for lane, sid, url in (("official", "S1", "https://Example.com/docs/a/"),
                               ("official", "S2", "https://example.com/docs/b.md"),
                               ("practitioner", "S7", "https://example.com/docs/c")):
            con.execute("insert into sources values('T04',?,?,'a','b',?,'','M','x')", (lane, sid, url))
        con.commit()
        con.close()
        self.old_mods = os.path.join(t, "old")
        os.mkdir(self.old_mods)
        with open(os.path.join(self.old_mods, "99-test.md"), "w") as fh:
            fh.write(OLD)
        # published format: <platform>/99-test.md + research/facts.jsonl + research/source-maps/99-test.json
        self.plat = os.path.join(t, "plat")
        maps = os.path.join(self.plat, "research", "source-maps")
        os.makedirs(maps)
        self.facts = os.path.join(self.plat, "research", "facts.jsonl")
        with open(self.facts, "w") as fh:
            for tp, lane, _num, fid, claim, _src, url in FACTS:
                fh.write(json.dumps({"fid": fid, "topic": tp, "lane": lane, "tier": "M", "claim": claim,
                                     "url": url, "verified_at": "2026-12-01"}) + "\n")
            fh.write(json.dumps({"fid": "official-zzz-777", "topic": "T05", "lane": "official", "tier": "M",
                                 "claim": "Another topic: 777 is the cap.", "url": None}) + "\n")
        with open(os.path.join(maps, "99-test.json"), "w") as fh:
            json.dump({k: {"fid": v, "url": "x", "tier": "M", "src": "official"} for k, v in SOURCE_MAP.items()}, fh)
        self.mod = os.path.join(self.plat, "99-test.md")
        with open(self.mod, "w") as fh:
            fh.write(NEW)
        with open(os.path.join(self.plat, "README.md"), "w") as fh:
            fh.write("# Platform\n\nNo Sources lines here.\n")

    def tearDown(self):
        self.tmp.cleanup()

    def corpus(self):
        db = os.path.join(self.tmp.name, "c.sqlite")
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
        return db

    # ---------------------------------------------------------------- parsing
    def test_parse_local_sources(self):
        got = K.parse_local_sources("F1–F3, F10; F29 (AI answer); rulings (T03: 2025-05-01, Q2 2025); "
                                    "official#F12, UI3-F2, MA-F7; F5-7; F12–F12; F40–F38; F2; F400 and F401")
        self.assertEqual(got, ["F1", "F2", "F3", "F10", "F29", "F5", "F6", "F7", "F12", "F40", "F400", "F401"])
        self.assertEqual(len(K.parse_local_sources("F1–F2000")), 401)  # a range is capped at 400 more ids
        self.assertEqual(K.parse_local_sources("T04 official#F1–F2; changelog#F4"), [])

    def test_source_map_index(self):
        facts, idx = K.published_index(self.facts)  # source-maps/ found beside facts.jsonl
        keys, topics = idx.cite(self.mod, "F1–F3; F9; F4")
        self.assertEqual({k[2] for k in keys}, {"official-aaa-001", "v1-T04-official-F2-S2",
                                                "v1-T04-practitioner-F1-S1, S7", "v1--changelog-official-F4-S1"})
        self.assertEqual(topics, {"T04"})
        self.assertEqual((idx.lines, idx.numbers, idx.resolved), (1, 5, 4))  # F9 is not in the map
        self.assertEqual(idx.label(self.mod, ("T04", "practitioner", "v1-T04-practitioner-F1-S1, S7")), "F3")
        self.assertEqual(idx.label(self.mod, ("T05", "official", "official-zzz-777")), "official-zzz-777")
        # a module with numbers but no map resolves nothing and is named
        self.assertEqual(idx.cite(os.path.join(self.plat, "98-nomap.md"), "F1")[0], set())
        self.assertIn("modules with no source map: 98-nomap", K.resolution_note(idx))
        with self.assertRaises(SystemExit):
            K.published_index(self.facts, os.path.join(self.tmp.name, "nowhere"))

    def test_both_indexes_share_one_interface(self):
        old = K.LaneIndex(K.load_facts(kb_path=self.kb))
        keys, topics = old.cite("any", "T04 official#F1-F2; practitioner#F1; meta-ai#F9")
        self.assertEqual(keys, {("T04", "official", "F1"), ("T04", "official", "F2"), ("T04", "practitioner", "F1")})
        self.assertEqual(topics, {"T04"})
        self.assertEqual((old.lines, old.numbers, old.resolved), (1, 4, 3))
        self.assertEqual(old.label("any", ("T04", "official", "F1")), "T04 official#F1")
        self.assertEqual(old.label("any", ("", "changelog-official", "F4")), "changelog-official#F4")

    # ---------------------------------------------------------------- audit_numbers
    def test_audit_published_matches_internal(self):
        code, out_old, err_old = run(audit, [os.path.join(self.old_mods, "99-test.md"), "--kb", self.kb, "--json"])
        code2, out_new, err_new = run(audit, [self.mod, "--facts", self.facts, "--json"])
        self.assertEqual((code, code2), (0, 0))
        old = {r["sentence"]: r["missing"] for r in map(json.loads, out_old.splitlines())}
        new = {r["sentence"]: r for r in map(json.loads, out_new.splitlines())}
        self.assertEqual(old, {"Meta also says 777 events are needed.": ["777"], "Another fact says 12 ads.": ["12"]})
        self.assertEqual({s: r["missing"] for s, r in new.items()}, old)
        # published: 12 is in the module's own F3 (not cited by 2.2); 777 only in a fact of another topic
        self.assertEqual(new["Another fact says 12 ads."]["found"], {"12": ["F3 (other topic)"]})
        self.assertEqual(new["Meta also says 777 events are needed."]["found"],
                         {"777": ["official-zzz-777 (other topic)"]})
        self.assertIn("flagged 2 (33.3%)", err_old)
        self.assertIn("flagged 2 (33.3%)", err_new)
        self.assertIn("Sources numbers resolved: 4 of 5 (3 Sources lines)", err_new)
        # one index reused for a second module: counts are per call, not cumulative
        facts, idx = K.published_index(self.facts)
        ft = {(f["topic"], f["lane"], f["fid"]): K.numbers_in(f["claim"], words=True) for f in facts}
        for _ in range(2):
            _rows, st = audit.audit(self.mod, idx, ft)
            self.assertEqual((st["numbers_cited"], st["numbers_resolved"]), (5, 4))

    def test_i_text_rows_on_published_modules(self):
        # [I] text using a number from a fact the Sources line does not cite: reported as I-TEXT, by map number
        mod = os.path.join(self.plat, "97-itext.md")
        with open(mod, "w") as fh:
            fh.write("# 97 I-text\n\n## 1. Ads\n\nA cost cap needs at least 50 conversions per week `[M]`.\n\n"
                     "`[I]` We read this as room for about 12 ads per ad set.\n\nSources: F1\n")
        with open(os.path.join(self.plat, "research", "source-maps", "97-itext.json"), "w") as fh:
            json.dump({"F1": {"fid": "official-aaa-001"}, "F2": {"fid": "v1-T04-practitioner-F1-S1, S7"}}, fh)
        code, out, err = run(audit, [mod, "--facts", self.facts, "--json"])
        self.assertEqual(code, 0)
        rows = [json.loads(line) for line in out.splitlines()]
        self.assertEqual([(r["severity"], r["found"]) for r in rows], [("I-TEXT", {"12": ["F2"]})])
        self.assertIn("flagged 0", err)
        self.assertIn("I-TEXT 1", err)
        self.assertIn("Sources numbers resolved: 1 of 1 (1 Sources lines)", err)

    def test_audit_warns_when_nothing_resolves(self):
        # an internal-format module audited against published data: no number resolves -> warning
        code, _out, err = run(audit, [os.path.join(self.old_mods, "99-test.md"), "--facts", self.facts,
                                      "--source-maps", os.path.join(self.plat, "research", "source-maps")])
        self.assertEqual(code, 0)
        self.assertIn("WARNING: none resolved", err)

    def test_audit_needs_one_data_source(self):
        for argv in ([self.mod], [self.mod, "--kb", self.kb, "--facts", self.facts]):
            with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
                audit.main(argv)
        code, _o, err = run(audit, [self.mod, "--kb", self.kb, "--source-maps", self.plat])
        self.assertEqual(code, 1)
        self.assertIn("--source-maps needs --facts", err)

    # ---------------------------------------------------------------- diff_update
    def test_diff_update_published(self):
        db = self.corpus()
        outp = os.path.join(self.tmp.name, "r.md")
        code, _out, _err = run(diff_update, ["--db", db, "--facts", self.facts, "--modules", self.plat, "--out", outp])
        self.assertEqual(code, 0)
        with open(outp) as fh:
            rep = fh.read()
        self.assertIn("### https://example.com/docs/a (changed)", rep)
        # a -> official-aaa-001 (F1), the practitioner fact (F3, url field lists two pages), the changelog fact
        self.assertIn("- facts (3): v1--changelog-official-F4-S1; official-aaa-001; v1-T04-practitioner-F1-S1, S7", rep)
        self.assertIn("| 99-test.md | 1. Intro | 7 | F1 (1 of 1) |", rep)
        self.assertIn("| 99-test.md | 2.1 Weekly minimum | 17 | F1, F3 (2 of 3) |", rep)
        self.assertNotIn("| 99-test.md | 2.2 Other |", rep)
        self.assertIn("### https://example.com/docs/c.md (gone)", rep)  # second url of the practitioner fact
        self.assertIn("## Affected facts not cited by any module section: 1\n- v1--changelog-official-F4-S1", rep)
        self.assertIn("Sources numbers resolved: 4 of 5 (3 Sources lines)", rep)
        self.assertIn("## URLs with no fact (1)\n- https://example.com/other", rep)

    def test_diff_update_same_sections_in_both_formats(self):
        db = self.corpus()

        def table(argv):
            outp = os.path.join(self.tmp.name, "r.md")
            self.assertEqual(run(diff_update, ["--db", db, "--out", outp] + argv)[0], 0)
            with open(outp) as fh:
                return [ln.split(" | ")[:3] for ln in fh.read().splitlines() if ln.startswith("| 99-test.md")]

        old = table(["--kb", self.kb, "--modules", self.old_mods])
        new = table(["--facts", self.facts, "--modules", self.plat])
        self.assertEqual(old, new)
        self.assertEqual([r[1] for r in new], ["1. Intro", "2.1 Weekly minimum"])


if __name__ == "__main__":
    unittest.main()
