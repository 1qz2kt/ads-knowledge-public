"""fetch_extract.py goes through crawl.py's client: http/https only, robots.txt, no redirect to another host."""
import unittest

from helpers import FixtureServer, load_tool, read_fixture

fx = load_tool("fetch_extract")
crawl = load_tool("crawl")


class FetchExtractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = FixtureServer().__enter__()
        cls.srv.put("/page1.html", read_fixture("page1.html"))
        cls.srv.put("/page2.html", read_fixture("page2.html"))
        cls.srv.put("/private/secret.html", read_fixture("robots_private.html"))

    @classmethod
    def tearDownClass(cls):
        cls.srv.__exit__()

    def fetcher(self):
        return crawl.Fetcher(delay=0)

    def test_file_and_ftp_schemes_are_refused(self):
        for url in ("file:///etc/hosts", "ftp://example.test/x", "data:text/html,hi", "javascript:alert(1)"):
            with self.assertRaises(ValueError, msg=url):
                fx.fetch(url, self.fetcher())

    def test_plain_http_page_is_fetched(self):
        html, final = fx.fetch(self.srv.base + "/page1.html", self.fetcher())
        self.assertIn("<", html)
        self.assertTrue(final.endswith("/page1.html"))

    def test_robots_txt_is_obeyed(self):
        with self.assertRaisesRegex(ValueError, "robots"):
            fx.fetch(self.srv.base + "/private/secret.html", self.fetcher())

    def test_redirect_inside_the_host_is_followed(self):
        html, final = fx.fetch(self.srv.base + "/redir", self.fetcher())
        self.assertTrue(final.endswith("/page2.html"))

    def test_redirect_to_another_host_is_refused(self):
        f = self.fetcher()
        f._raw = lambda url, headers: (301, {"Location": "http://other.example.test/x"}, b"")
        f.allowed = lambda url: True
        with self.assertRaisesRegex(ValueError, "another host"):
            fx.fetch("http://first.example.test/a", f)

    def test_command_line_reports_a_refused_scheme_without_reading_the_file(self):
        import io
        import contextlib
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf), unittest.mock.patch("sys.argv", ["fetch_extract.py", "file:///etc/hosts"]):
            fx.main()
        out = buf.getvalue()
        self.assertIn("FETCH_ERROR", out)
        self.assertNotIn("localhost", out)


import unittest.mock  # noqa: E402

if __name__ == "__main__":
    unittest.main()
