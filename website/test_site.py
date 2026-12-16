"""Tests for the website build. Needs website/requirements.txt:  python website/test_site.py"""
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build  # noqa: E402
import check_site  # noqa: E402

# The ids GitHub itself gave these headings (its /markdown API, 16 December 2026), without its "user-content-" prefix.
HEADINGS = """## Hello World

## x

## x

## x

## What's new? (2026)

## Crème brûlée

## 🚀 Launch

## The `<a id>` tag_name

## A & B, C/D #1

## 1. **Bold** [link](x.md) — done
"""
GITHUB_IDS = ["hello-world", "x", "x-1", "x-2", "whats-new-2026", "crème-brûlée", "-launch", "the-a-id-tag_name",
              "a--b-cd-1", "1-bold-link--done"]

HOSTILE = """<img src="pic.png" onerror="alert(1)">
<a href="javascript:alert(1)">run</a>
<form action="https://example.com/steal"><input type="password"></form>
<meta http-equiv="refresh" content="0;url=https://example.com">
<base href="https://example.com/">
<div style="position:fixed">cover</div>
<script>alert(1)</script>
<svg onload="alert(1)"></svg>

<a id="kept-term"></a>
"""


class Repo:
    """A small git repository in a temporary folder, put in place of the real one."""

    def __init__(self, files):
        self.files = files

    def __enter__(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = os.path.realpath(self.tmp.name)
        for name, text in self.files.items():
            path = os.path.join(root, name)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text)
        subprocess.run(["git", "-C", root, "init", "-q"], check=True)
        self.old = build.ROOT, check_site.ROOT
        build.ROOT = check_site.ROOT = root
        return root

    def __exit__(self, *exc):
        build.ROOT, check_site.ROOT = self.old
        self.tmp.cleanup()


class SlugTest(unittest.TestCase):
    def test_build_and_pr_checks_give_github_ids(self):
        _, toc = build.add_heading_ids(build.render(HEADINGS))
        self.assertEqual([slug for _, slug, _ in toc], GITHUB_IDS)
        self.assertEqual(check_site.anchors_in(HEADINGS.splitlines()), set(GITHUB_IDS))

    def test_a_heading_without_letters_gets_no_empty_id(self):
        body, _ = build.add_heading_ids(build.render("## ?!\n"))
        self.assertNotIn('id=""', body)


class HtmlTest(unittest.TestCase):
    def test_html_in_markdown_is_cut_down(self):
        body = build.render(HOSTILE).lower()
        for bad in ("onerror", "onload", "javascript:", "<form", "<input", "<meta", "<base", "style=", "<script",
                    "<svg", "<div"):
            self.assertNotIn(bad, body)
        self.assertIn('<a id="kept-term"></a>', body)

    def test_single_quoted_html_links_are_rewritable(self):
        self.assertIn('href="x.md"', build.render("<a href='x.md'>t</a>"))

    def test_task_boxes_become_characters(self):
        body = build.render("- [x] done\n- [ ] open\n")
        self.assertIn("☑", body)
        self.assertIn("☐", body)
        self.assertNotIn("<input", body)


class SymlinkTest(unittest.TestCase):
    def test_a_symlink_stops_the_build(self):
        for link, target in (("meta/leak.txt", "../.git/config"), ("meta/hosts.md", "/etc/hosts"),
                             ("meta/folder", "..")):
            with Repo({"meta/README.md": "# Meta\n"}) as root:
                os.symlink(target, os.path.join(root, link))
                with self.assertRaises(SystemExit) as caught:
                    build.repo_files()
                self.assertIn("symlink", str(caught.exception))


class BuildTest(unittest.TestCase):
    FILES = {"README.md": "# Home\n\n[Meta](meta/README.md) [page](meta/page.html) [data](meta/data.json)\n",
             "LICENSE.md": "# Licence\n",
             "llms.txt": "index\n",
             "meta/README.md": "# Meta\n\n## One part\n\n[one](#one-part) [code](x.js) [line](run.py#L3)\n",
             "meta/page.html": "<script>alert(1)</script>\n",
             "meta/x.js": "alert(1)\n",
             "meta/drawing.svg": "<svg onload='alert(1)'/>\n",
             "meta/data.json": "{}\n",
             "meta/run.py": "pass\n"}

    def test_only_data_is_copied_and_the_check_catches_the_rest(self):
        with Repo(self.FILES) as root, tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(os.path.realpath(tmp), "site")
            build.Site(out, "/").build()
            for name in ("meta/page.html", "meta/x.js", "meta/drawing.svg"):
                self.assertFalse(os.path.exists(os.path.join(out, name)), name)
            self.assertTrue(os.path.exists(os.path.join(out, "meta/data.json")))
            fails, _, summary = check_site.check(out)
            self.assertEqual(fails, [], summary)

            # now plant what must never be served
            with open(os.path.join(out, "meta", "x.js"), "w", encoding="utf-8") as fh:
                fh.write("alert(1)")
            with open(os.path.join(out, "meta", "stray.html"), "w", encoding="utf-8") as fh:
                fh.write("<p>hi</p>")
            page = os.path.join(out, "meta", "index.html")
            with open(page, encoding="utf-8") as fh:
                text = fh.read()
            text = text.replace("</main>", '<meta http-equiv="refresh" content="0"><a href="javascript:x()" '
                                           'onclick="x()">x</a><script>x()</script></main>')
            with open(page, "w", encoding="utf-8") as fh:
                fh.write(text.replace("Content-Security-Policy", "X-Removed"))
            found = "\n".join(check_site.check(out)[0])
            for expected in ("meta/x.js: a file type", "meta/stray.html: a page that no", "security policy",
                             "<meta> inside the text", "script address", "onclick=", "<script>"):
                self.assertIn(expected, found)


class NameTest(unittest.TestCase):
    def test_titles_and_folder_names_are_shown_as_text(self):
        files = {"meta/README.md": "# Meta\n", 'meta/<i>"x/README.md': "# Folder <b>bold\n",
                 'meta/<i>"x/page.md': "# Title <img src=a onerror=b>\n\n## <u>one\n\n## two\n"}
        with Repo(files), tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(os.path.realpath(tmp), "site")
            build.Site(out, "/").build()
            with open(os.path.join(out, "meta", '<i>"x', "page.html"), encoding="utf-8") as fh:
                text = fh.read().lower()
            for bad in ("<i>", "<b>", "<u>", "onerror=b>"):
                self.assertNotIn(bad, text.replace("&lt;", "("))


if __name__ == "__main__":
    unittest.main()
