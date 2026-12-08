import os
import sqlite3
import tempfile
import unittest

from helpers import FixtureServer, load_tool, read_fixture, make_pdf_bytes

try:  # PyMuPDF and lxml are optional extras of the research tools; the project venv may lack them
    import fitz  # noqa: F401
    HAVE_FITZ = True
except ImportError:
    HAVE_FITZ = False
try:
    import lxml.html  # noqa: F401
    HAVE_LXML = True
except ImportError:
    HAVE_LXML = False

crawl = load_tool("crawl")
diff_update = load_tool("diff_update")
K = __import__("sys").modules["kitlib"]


def setup_server(srv):
    srv.put("/page1.html", read_fixture("page1.html"))
    srv.put("/page2.html", read_fixture("page2.html"))
    srv.put("/notes.md", read_fixture("notes.md"), "text/markdown")
    srv.put("/doc.pdf", make_pdf_bytes(), "application/pdf")
    srv.put("/js_shell.html", read_fixture("js_shell.html"))
    srv.put("/private/secret.html", read_fixture("robots_private.html"))


@unittest.skipUnless(HAVE_FITZ, "needs PyMuPDF (fitz)")
class CrawlTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = os.path.join(self.tmp.name, "corpus.sqlite")
        self.srv = FixtureServer().__enter__()
        setup_server(self.srv)
        b = self.srv.base
        self.urls = [b + p for p in ("/page1.html", "/page2.html", "/notes.md", "/doc.pdf", "/js_shell.html",
                                    "/missing.html", "/private/secret.html", "/redir")]
        self.listfile = os.path.join(self.tmp.name, "urls.txt")
        with open(self.listfile, "w") as fh:
            fh.write("# comment\n" + "\n".join(self.urls) + "\n")

    def tearDown(self):
        self.srv.__exit__()
        self.tmp.cleanup()

    def crawl(self, *extra):
        return crawl.main(["--db", self.db, "--list", self.listfile, "--delay", "0", "--quiet"] + list(extra))

    def q(self, sql, *p):
        con = sqlite3.connect(self.db)
        try:
            return con.execute(sql, p).fetchall()
        finally:
            con.close()

    def test_first_run_contents(self):
        self.assertEqual(self.crawl(), 0)
        b = self.srv.base
        run = self.q("select n_new, n_changed, n_unchanged, n_failed from runs")[0]
        self.assertEqual(run, (6, 0, 0, 2))  # missing (404) and robots-blocked fail
        # robots.txt respected: the private page was never requested
        self.assertNotIn("/private/secret.html", [p for p, _s, _c in self.srv.state.log])
        err = self.q("select error from pages where url=?", b + "/private/secret.html")[0][0]
        self.assertIn("robots", err)
        # HTML: nav/script/footer dropped, title/published found, hash is sha256 hex
        title, pub, h, chars, stub = self.q(
            "select title, published, content_hash, chars, is_stub from pages where url=?", b + "/page1.html")[0]
        self.assertEqual(title, "Prompt Caching Guide")
        self.assertTrue(pub.startswith("2026-03-02"))
        self.assertEqual(len(h), 64)
        self.assertEqual(stub, 0)
        text = self.q("select text from page_text where url=?", b + "/page1.html")[0][0]
        self.assertNotIn("should not appear", text)
        self.assertNotIn("Home | Docs", text)
        self.assertIn("## Limits", text)
        self.assertEqual(chars, len(text))
        # markdown stored as is (modulo normalisation)
        md = self.q("select text from page_text where url=?", b + "/notes.md")[0][0]
        self.assertEqual(md, K.norm_text(read_fixture("notes.md").decode()))
        # pdf extracted by fitz
        pdf = self.q("select text from page_text where url=?", b + "/doc.pdf")[0][0]
        self.assertIn("budget cap is 250 dollars", pdf)
        # JS shell flagged as stub
        self.assertEqual(self.q("select is_stub from pages where url=?", b + "/js_shell.html")[0][0], 1)
        # redirect followed, final_url recorded
        self.assertEqual(self.q("select final_url from pages where url=?", b + "/redir")[0][0], b + "/page2.html")
        # 404 recorded
        self.assertEqual(self.q("select status from pages where url=?", b + "/missing.html")[0][0], 404)

    def test_nfc_and_vietnamese_fts(self):
        self.crawl()
        b = self.srv.base
        text = self.q("select text from page_text where url=?", b + "/page1.html")[0][0]
        self.assertIn("tiếng appears", text)  # decomposed input became NFC
        import unicodedata
        self.assertEqual(text, unicodedata.normalize("NFC", text))
        hit = self.q("select url from passages_fts where passages_fts match ?", "tiếng")
        self.assertTrue(hit)
        miss = self.q("select url from passages_fts where passages_fts match ?", "tieng")
        self.assertEqual(miss, [])  # tone marks are kept: no diacritic stripping
        stem = self.q("select url from passages_fts where passages_fts match ?", "limit")  # porter: limits -> limit
        self.assertTrue(stem)

    def test_passages(self):
        self.crawl()
        rows = self.q("select seq, heading, text from passages where url=? order by seq", self.srv.base + "/page1.html")
        self.assertGreaterEqual(len(rows), 3)
        self.assertEqual([r[0] for r in rows], list(range(len(rows))))
        for _s, heading, text in rows:
            self.assertLessEqual(len(text), 1200)
            self.assertTrue(heading)
        self.assertIn("Limits", [r[1] for r in rows])
        sizes = [len(r[2]) for r in rows]
        self.assertTrue(any(s >= 150 for s in sizes))

    def test_conditional_get_and_change_detection(self):
        self.crawl()
        n_requests_run1 = len(self.srv.state.log)
        self.srv.state.log.clear()
        self.assertEqual(self.crawl(), 0)  # run 2: nothing changed
        run2 = self.q("select n_new, n_changed, n_unchanged, n_failed from runs where run_id=2")[0]
        self.assertEqual(run2, (0, 0, 6, 2))
        log = [e for e in self.srv.state.log if e[0] not in ("/robots.txt",)]
        self.assertTrue(any(s == 304 and c for _p, s, c in log), log)
        self.assertEqual({p for p, s, c in log if s == 304}, {"/page1.html", "/page2.html", "/notes.md", "/doc.pdf",
                                                              "/js_shell.html"})
        self.assertGreater(n_requests_run1, 0)
        # run 3: page2 changes (new etag + text)
        self.srv.put("/page2.html", read_fixture("page2.html").replace(b"50 requests", b"60 requests"))
        self.assertEqual(self.crawl(), 0)
        run3 = self.q("select n_new, n_changed, n_unchanged, n_failed from runs where run_id=3")[0]
        self.assertEqual(run3, (0, 2, 4, 2))  # page2 and /redir (which redirects to page2)
        ch = self.q("select url from page_runs where run_id=3 and change='changed' order by url")
        self.assertEqual(ch, [(self.srv.base + "/page2.html",), (self.srv.base + "/redir",)])
        text = self.q("select text from page_text where url=?", self.srv.base + "/page2.html")[0][0]
        self.assertIn("60 requests", text)
        # passages were re-indexed: old number gone, new number findable
        self.assertEqual(self.q("select 1 from passages_fts where passages_fts match '\"50 requests\"'"), [])
        self.assertTrue(self.q("select 1 from passages_fts where passages_fts match '\"60 requests\"'"))
        # unchanged content but a changed validator (no etag support) is still 'unchanged' by hash
        self.srv.put("/notes.md", read_fixture("notes.md"), "text/markdown", etag='"different"')
        self.crawl()
        self.assertEqual(self.q("select change from page_runs where run_id=4 and url=?", self.srv.base + "/notes.md"),
                         [("unchanged",)])

    def test_diff_update_statuses(self):
        self.crawl()
        self.srv.put("/page2.html", read_fixture("page2.html").replace(b"50 requests", b"60 requests"))
        del self.srv.state.pages["/doc.pdf"]  # now 404 -> gone
        self.srv.put("/extra.html", "<main><h1>Extra</h1><p>A brand new page with enough words in it to count.</p></main>")
        with open(self.listfile, "a") as fh:
            fh.write(self.srv.base + "/extra.html\n")
        self.crawl()
        prev, last = diff_update.pick_runs(K.open_ro(self.db), None)
        self.assertEqual((prev, last), (1, 2))
        res = diff_update.classify(K.open_ro(self.db), prev, last)
        b = self.srv.base
        self.assertEqual(res["new"], [b + "/extra.html"])
        self.assertEqual(res["changed"], [b + "/page2.html", b + "/redir"])
        self.assertIn(b + "/doc.pdf", res["gone"])
        self.assertIn(b + "/private/secret.html", res["failed"])
        self.assertIn(b + "/page1.html", res["unchanged"])

    def test_one_connection_per_host(self):
        self.crawl("--workers", "4")
        self.assertEqual(self.srv.state.max_active, 1)

    def test_llms_and_sitemap_inputs(self):
        b = self.srv.base
        self.srv.put("/llms.txt", "# Docs\n\n- [Page one](/page1.html): intro\n- [Notes](%s/notes.md)\n- [Dup](/page1.html#x)\n"
                     "- [mail](mailto:a@b.c)\n" % b, "text/plain")
        self.srv.put("/sitemap.xml", '<?xml version="1.0"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                     "<url><loc>%s/page2.html</loc></url><url><loc>%s/doc.pdf</loc></url></urlset>" % (b, b),
                     "application/xml")
        self.srv.put("/index.xml", '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><sitemap><loc>%s/sitemap.xml'
                     "</loc></sitemap></sitemapindex>" % b, "application/xml")
        self.assertEqual(crawl.parse_llms("[a](/x) [b](https://h/y#z) [c](mailto:q)", "https://h/"),
                         ["https://h/x", "https://h/y"])
        db = os.path.join(self.tmp.name, "b.sqlite")
        crawl.main(["--db", db, "--llms", b + "/llms.txt", "--sitemap", b + "/index.xml", "--delay", "0", "--quiet"])
        urls = sorted(r[0] for r in sqlite3.connect(db).execute("select url from pages"))
        self.assertEqual(urls, sorted(b + p for p in ("/page1.html", "/notes.md", "/page2.html", "/doc.pdf")))
        db2 = os.path.join(self.tmp.name, "c.sqlite")
        crawl.main(["--db", db2, "--llms", b + "/llms.txt", "--limit", "1", "--delay", "0", "--quiet"])
        self.assertEqual(sqlite3.connect(db2).execute("select count(*) from pages").fetchone()[0], 1)

    def test_stub_detection_unit(self):
        self.assertEqual(crawl.detect_stub(50, "html", "<noscript>Please enable JavaScript</noscript>"), 1)
        self.assertEqual(crawl.detect_stub(5000, "html", "enable javascript"), 0)
        self.assertEqual(crawl.detect_stub(100, "text", ""), 0)


class MarkupCleanTests(unittest.TestCase):
    def test_clean_markup(self):
        raw = "a &amp; b &quot;q&quot; &#123;x&#125; &lt;br&gt;y<br>z<br/>w <b>bold</b> <span class=\"c\">s</span> `<code>k</code>`"
        self.assertEqual(crawl.clean_markup(raw), 'a & b "q" {x} \ny\nz\nw bold s `k`'.replace("\\n", "\n"))

    def test_applied_to_md_before_hash_and_passages(self):
        with FixtureServer() as srv:
            srv.put("/m.md", "# T\n\nA &amp; B<br>C &lt;b&gt;bold&lt;/b&gt;\n", "text/markdown")
            db = os.path.join(tempfile.mkdtemp(), "m.sqlite")
            crawl.main(["--db", db, "--url", srv.base + "/m.md", "--delay", "0", "--quiet"])
            con = sqlite3.connect(db)
            text = con.execute("select text from page_text").fetchone()[0]
            self.assertEqual(text, "# T\n\nA & B\nC bold")
            self.assertEqual(con.execute("select content_hash from pages").fetchone()[0], K.content_hash(text))
            self.assertIn("A & B", con.execute("select text from passages").fetchone()[0])


@unittest.skipUnless(HAVE_LXML, "needs lxml")
class RulesTests(unittest.TestCase):
    def run_rule(self, rule):
        import json
        tmp = tempfile.mkdtemp()
        rules = os.path.join(tmp, "rules.json")
        with open(rules, "w") as fh:
            json.dump({"127.0.0.1": rule}, fh)
        db = os.path.join(tmp, "r.sqlite")
        with FixtureServer() as srv:
            srv.put("/a.html", read_fixture("rule_page.html"))
            crawl.main(["--db", db, "--url", srv.base + "/a.html", "--rules", rules, "--delay", "0", "--quiet"])
        con = sqlite3.connect(db)
        return con.execute("select p.text, g.published, g.main_rule_hit, g.chars from page_text p join pages g using(url)").fetchone()

    def test_google_style_rule_no_updated(self):
        text, pub, hit, chars = self.run_rule({"main": "//div[contains(@class,'article-content-container')]",
                                               "updated": None})
        self.assertEqual(hit, 1)
        self.assertIn("# Set a budget", text)
        self.assertIn("- First item in list", text)
        self.assertIn("Reach", text)
        self.assertNotIn("Sidebar", text)
        self.assertNotIn("Footer promotions", text)
        self.assertNotIn("hidden", text)
        self.assertEqual(pub, "")

    def test_tiktok_style_rule_with_updated(self):
        text, pub, hit, _c = self.run_rule({"main": "//div[@id='article_wrapper_slug_content']",
                                            "updated": "//div[contains(@class,'article_wrapper_slug_updated_time')]"})
        self.assertEqual(hit, 1)
        self.assertEqual(pub, "Last updated: October 2026")
        self.assertNotIn("Last updated", text)

    def test_fallback_when_xpath_misses(self):
        text, pub, hit, _c = self.run_rule({"main": "//div[@id='does-not-exist']", "updated": None})
        self.assertEqual(hit, 0)
        self.assertIn("Sidebar", text)  # whole-page extraction
        self.assertIn("Set a budget", text)

    def test_no_rule_for_host_is_null(self):
        import json
        tmp = tempfile.mkdtemp()
        rules = os.path.join(tmp, "rules.json")
        with open(rules, "w") as fh:
            json.dump({"other.example": {"main": "//div", "updated": None}}, fh)
        db = os.path.join(tmp, "r.sqlite")
        with FixtureServer() as srv:
            srv.put("/a.html", read_fixture("rule_page.html"))
            crawl.main(["--db", db, "--url", srv.base + "/a.html", "--rules", rules, "--delay", "0", "--quiet"])
        self.assertIsNone(sqlite3.connect(db).execute("select main_rule_hit from pages").fetchone()[0])

    def test_shipped_rules_file(self):
        rules = crawl.load_rules(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "rules", "hosts.json"))
        self.assertIsNone(rules["support.google.com"]["updated"])
        self.assertIn("article_wrapper_slug_updated_time", rules["ads.tiktok.com"]["updated"])


class SplitterTests(unittest.TestCase):
    def test_split_on_headings_and_size(self):
        text = "# T\n\n## A\n\n" + " ".join(["Sentence number %d is here." % i for i in range(80)]) + "\n\n## B\n\nShort."
        ps = K.split_passages(text)
        self.assertEqual({p[1] for p in ps}, {"A", "B"})
        for _seq, h, t in ps:
            self.assertLessEqual(len(t), 1200)
        self.assertGreaterEqual(len([p for p in ps if p[1] == "A"]), 3)
        self.assertEqual([p for p in ps if p[1] == "B"][0][2], "Short.")

    def test_code_fence_hash_not_heading(self):
        ps = K.split_passages("## A\n\n```\n# not a heading\nx = 1\n```\n")
        self.assertEqual(len(ps), 1)
        self.assertIn("# not a heading", ps[0][2])


if __name__ == "__main__":
    unittest.main()
