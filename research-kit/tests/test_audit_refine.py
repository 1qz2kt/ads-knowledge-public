import os
import sqlite3
import tempfile
import unittest

from helpers import load_tool

audit = load_tool("audit_numbers")
K = __import__("sys").modules["kitlib"]

MODULE = """# 99 Test module

## 1. Plain

The cap is 50 conversions. See (2.5 of 01), §2.6, section 2.6.5, module 04, 01-system-model, R76 and F12 here.
Since 2025 the default changed, and the change date is 2026-05-01.
The old date was 2026-06-02.
1. First list item mentions nothing numeric.

Sources: T04 official#F1

## 2. Examples

Intro prose with the figure 50 [M] and a worked limit of 888 for example.

**Worked example `[I]`** (invented). A shop spends USD 4,321 and gets 77 sales.

| spend | sales |
|---|---|
| USD 1,234 | 56 |

The table above shows the invented pattern 4,321.

Real prose again says 50 `[M]` and 999 `[M]`.

Plain lead sentence that is long enough to push the tag well beyond the first hundred characters, fine. Tagged sentence has 3,333 here `[I]`. Another sentence says 424242 here.

**Meta's worked example `[M]`.** An ad set with USD 10 per day.

Sources: T04 official#F1

### 2.1 Worked example: section heading marker

The budget is 31337 in this heading-marked example section.

Sources: T04 official#F1

## 3. Severity

The ad set needs 50 events, 4242 reach and 987654 clicks and 5151 spend.

Sources: T04 official#F1
"""


class RefineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.kb = os.path.join(self.tmp.name, "kb.sqlite")
        con = sqlite3.connect(self.kb)
        con.execute("create table facts(topic, lane, fid, claim, tier, src, conf, note, file)")
        rows = [("T04", "official", "F1", "Cap is 50 conversions; Meta example USD 10; 999 events; 2026-05-01 changed; 424242."),
                ("T04", "official", "F2", "Uncited same-topic fact says 4242 reach."),
                ("T09", "practitioner", "F7", "Other topic mentions 5151 spend.")]
        for t, l, f, c in rows:
            con.execute("insert into facts values(?,?,?,?,?,?,?,?,?)", (t, l, f, c, "M", "S1", "H", "", "x"))
        con.commit()
        con.close()
        self.mod = os.path.join(self.tmp.name, "99-test.md")
        with open(self.mod, "w") as fh:
            fh.write(MODULE)
        facts = K.load_facts(kb_path=self.kb)
        ft = {(f["topic"], f["lane"], f["fid"]): K.numbers_in(f["claim"] + " " + f["note"], words=True) for f in facts}
        self.rows, self.st = audit.audit(self.mod, K.LaneIndex(facts), ft)

    def tearDown(self):
        self.tmp.cleanup()

    def flagged(self):
        return {r["sentence"]: r for r in self.rows}

    def test_examples_skipped_and_counted(self):
        text = " ".join(r["sentence"] for r in self.rows)
        for invented in ("4,321", "1,234", "3,333", "31337", "888"):
            self.assertNotIn(invented, text)
        # prose after the example resumes being checked: 999 is in the fact, so not flagged; 50 fine
        self.assertEqual(self.st["example_skipped"], 6)  # 888, example paragraph, table row, trailing line, 3,333, 31337
        # a [M]-tagged marker paragraph (Meta's own example) is checked normally: 10 matches the fact
        self.assertFalse(any("USD 10" in r["sentence"] for r in self.rows))

    def test_example_ends_at_cited_prose_but_not_before(self):
        # 'The table above shows the invented pattern 4,321.' lies between the example and the [M] paragraph
        self.assertNotIn("The table above shows the invented pattern 4,321.", self.flagged())

    def test_cross_references_and_dates(self):
        f = self.flagged()
        ref_sentence = [s for s in f if "R76" in s]
        self.assertEqual(ref_sentence, [])  # all cross-references ignored; 50 matches
        self.assertNotIn("Since 2025 the default changed, and the change date is 2026-05-01.", f)  # bare year ignored, real date matches
        old = f["The old date was 2026-06-02."]
        self.assertEqual(old["missing"], ["2", "6"])  # real dates must match: 06 and 02 differ from 05 and 01
        self.assertEqual(K.numbers_in("(2.5 of 01) §2.6 section 2.6.5 module 04 01-system-model R76 sections 3 and 4"), set())
        self.assertNotIn("2025", audit.strip_bare_years("since 2025 the default"))
        self.assertIn("2024", audit.strip_bare_years("in March 2024 it changed"))
        self.assertIn("2026-05-01", audit.strip_bare_years("on 2026-05-01 it changed"))

    def test_section_refs_with_linking_words(self):
        path = os.path.join(self.tmp.name, "m2.md")
        with open(path, "w") as fh:
            fh.write("# 1 T\n\n## 2.2 A\n\n## 2.14 B\n\nx\n")
        strip = audit.section_ref_stripper(path)
        out = K.numbers_in(strip.sub(" ", "Compatible with 2.2 and 2.14 (see 2.2.7); value 2.5"))
        self.assertEqual(out, {"2.5"})

    def test_severity_levels(self):
        r = self.flagged()["The ad set needs 50 events, 4242 reach and 987654 clicks and 5151 spend."]
        self.assertEqual(r["severity"], "NOT-FOUND")  # 987654 is in no fact
        self.assertEqual(r["found"]["987654"], [])
        self.assertEqual(r["found"]["4242"], ["T04 official#F2"])  # same topic, uncited: citation gap
        self.assertEqual(r["found"]["5151"], ["T09 practitioner#F7 (other topic)"])
        self.assertEqual(self.st["not_found"], 2)  # the 987654 sentence and the wrong date
        self.assertEqual(self.st["flagged"], self.st["not_found"] + self.st["found_elsewhere"])
        old = self.flagged()["The old date was 2026-06-02."]
        self.assertEqual(old["severity"], "NOT-FOUND")

    def test_found_elsewhere_only(self):
        facts = K.load_facts(kb_path=self.kb)
        ft = {(f["topic"], f["lane"], f["fid"]): K.numbers_in(f["claim"], words=True) for f in facts}
        path = os.path.join(self.tmp.name, "m3.md")
        with open(path, "w") as fh:
            fh.write("# 98 T\n\n## A\n\nThe reach is 4242 today.\n\nSources: T04 official#F1\n")
        rows, st = audit.audit(path, K.LaneIndex(facts), ft)
        self.assertEqual([r["severity"] for r in rows], ["FOUND-ELSEWHERE"])
        self.assertEqual((st["not_found"], st["found_elsewhere"]), (0, 1))
        self.assertIn("NOT-FOUND 0 (0.0%)", audit.summary("m3.md", st))

    def test_cli_table_has_severity(self):
        import contextlib, io
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            self.assertEqual(audit.main([self.mod, "--kb", self.kb]), 0)
        t = out.getvalue()
        self.assertIn("| severity |", t)
        self.assertLess(t.index("NOT-FOUND"), t.index("FOUND-ELSEWHERE"))  # NOT-FOUND rows first
        self.assertIn("examples", err.getvalue())


if __name__ == "__main__":
    unittest.main()
