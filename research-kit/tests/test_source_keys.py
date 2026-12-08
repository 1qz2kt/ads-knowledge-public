"""Regression: sources are keyed on (topic, file, source number).

Source numbers are per file. Keying them per topic broke 6,256 Meta URLs in the first build.
"""
import os
import sqlite3
import tempfile
import unittest

from helpers import load_tool

K = load_tool("kitlib")
diff_update = load_tool("diff_update")


class SourceKeyTests(unittest.TestCase):
    def test_same_number_in_two_files_does_not_collide(self):
        rows = [("T04", "T04/official.md", "S1", "https://example.test/a"),
                ("T04", "T04/official-dev.md", "S1", "https://example.test/b")]
        idx = K.index_sources(rows)
        self.assertEqual(len(idx), 2)
        self.assertEqual(idx[K.source_key("T04", "T04/official.md", "S1")], "https://example.test/a")
        self.assertEqual(idx[K.source_key("T04", "T04/official-dev.md", "S1")], "https://example.test/b")

    def test_source_key_includes_the_file(self):
        """Production code: two files of one topic with the same source number get different keys.

        If source_key dropped the file again (that fault), the keys would be equal and this fails.
        """
        a = K.source_key("T04", "T04/official.md", "S1")
        b = K.source_key("T04", "T04/official-dev.md", "S1")
        self.assertNotEqual(a, b)
        self.assertEqual(K.source_key("T04", "T04/official.md", "S1"), a)

    def test_same_key_two_urls_is_an_error(self):
        rows = [("T04", "T04/official.md", "S1", "https://example.test/a"),
                ("T04", "T04/official.md", "S1", "https://example.test/b")]
        with self.assertRaises(K.SourceKeyCollision):
            K.index_sources(rows)

    def test_same_key_same_url_is_fine(self):
        rows = [("T04", "T04/official.md", "S1", "https://example.test/a")] * 2
        self.assertEqual(len(K.index_sources(rows)), 1)

    def test_key_normalises_number_and_blank_parts(self):
        self.assertEqual(K.source_key(None, None, " s7 "), ("", "", "S7"))

    def test_diff_update_joins_facts_through_the_right_file(self):
        """Two files of one topic and lane both have S1; each URL maps only to its own file's facts."""
        tmp = tempfile.mkdtemp()
        path = os.path.join(tmp, "kb.sqlite")
        con = sqlite3.connect(path)
        con.executescript("""create table facts(topic, lane, fid, claim, tier, src, conf, note, file);
        create table sources(topic, lane, sid, title, publisher, url, published, tier, file);""")
        con.execute("insert into sources values('T04','official','S1','a','b','https://example.test/a','','M','one.md')")
        con.execute("insert into sources values('T04','official','S1','a','b','https://example.test/b','','M','two.md')")
        con.execute("insert into facts values('T04','official','F1','claim one','M','S1','','','one.md')")
        con.execute("insert into facts values('T04','official','F2','claim two','M','S1','','','two.md')")
        con.commit()
        con.close()
        kb = K.open_ro(path)
        got = diff_update.map_to_facts(kb, ["https://example.test/a", "https://example.test/b"])
        self.assertEqual(got["https://example.test/a"]["facts"], {("T04", "official", "F1")})
        self.assertEqual(got["https://example.test/b"]["facts"], {("T04", "official", "F2")})


if __name__ == "__main__":
    unittest.main()
