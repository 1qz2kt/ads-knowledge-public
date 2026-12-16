#!/usr/bin/env python3
"""Check a built site. Standard library only.

  python3 -I website/check_site.py _site [--base-path /ads-knowledge-public/]

Exits 1 when:
  - a link, image, script or stylesheet inside the site points to nothing (file names compared exactly, as the web
    server does), or a "#section" link names no id on its page;
  - a heading anchor that .github/scripts/pr_checks.py knows is missing from the built page;
  - a page or stylesheet loads anything from another host;
  - the site holds a file it must not serve (a page no Markdown file or folder explains, or a type outside DATA_TYPES);
  - a page lacks the content security policy, or holds inline script, style or event attributes, a redirect, a
    javascript: link, or a form or similar control inside its text;
  - a Markdown file has no page, or the search index does not hold every page meant for it.

A link that is broken in the repository itself (so broken on GitHub too) fails in the platform folders. Elsewhere it
is only a note: it is text to fix, not a fault of the website, and pr_checks.py already blocks new ones.
"""
import argparse
import json
import os
import posixpath
import re
import sys
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path[:0] = [HERE, os.path.join(ROOT, ".github", "scripts")]
from build import ASSETS, CSP, MARKER, PLATFORMS, SEARCH_CSP, outpath, publishable, repo_files  # noqa: E402
from pr_checks import anchors_in  # noqa: E402

NOT_IN_TEXT = ("meta", "form", "base", "input", "button", "select", "textarea", "iframe", "object", "embed", "style",
               "link", "script", "svg", "math")


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids, self.links, self.loads, self.unsafe = set(), [], [], []
        self.indexed, self.csp, self.in_text = False, None, False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "main":
            self.in_text = True
        elif self.in_text and tag in NOT_IN_TEXT:
            self.unsafe.append(f"<{tag}> inside the text")
        for key, value in attrs:
            if key.startswith("on") or key == "style":
                self.unsafe.append(f"{key}= on <{tag}>")
            if key in ("href", "src", "action") and re.match(r"\s*(javascript|vbscript|data:text)", value or "", re.I):
                self.unsafe.append(f"script address on <{tag}>")
        if tag == "base" or tag == "style" or (tag == "script" and not a.get("src")):
            self.unsafe.append(f"<{tag}>")
        if tag == "meta" and a.get("http-equiv"):
            if a["http-equiv"].lower() == "content-security-policy" and self.csp is None:
                self.csp = a.get("content")
            else:
                self.unsafe.append(f"<meta http-equiv={a['http-equiv']}>")
        if "id" in a:
            self.ids.add(a["id"] or "")
        if tag == "a":
            if a.get("name"):
                self.ids.add(a["name"])
            if a.get("href") is not None:
                self.links.append(a["href"])
        elif tag == "link":
            self.loads.append(a.get("href") or "")
        for key in ("src", "srcset", "poster", "data"):
            if a.get(key):
                self.loads.append(a[key])
        if "data-pagefind-body" in a:
            self.indexed = True

    def handle_endtag(self, tag):
        if tag == "main":
            self.in_text = False


def resolve(page, url, base):
    """The file of the site that `url` on `page` asks for."""
    path = unquote(urlsplit(url).path)
    if path.startswith("/"):
        if not path.startswith(base):
            return None
        path = path[len(base):] or "./"
    elif path:
        path = posixpath.join(posixpath.dirname(page), path)
    else:
        return page
    folder = path.endswith("/")
    path = posixpath.normpath(path)
    if path == ".":
        return "index.html"
    return path + "/index.html" if folder else path


def broken_in_repository(source, url):
    """True when the page's Markdown holds this very link and it names no file there either."""
    if not source or urlsplit(url).path.startswith("/"):
        return False
    with open(os.path.join(ROOT, source), encoding="utf-8") as fh:
        written = f"]({url})" in fh.read()
    path = os.path.join(ROOT, os.path.dirname(source), unquote(urlsplit(url).path))
    return written and not os.path.exists(path)


def check(site, base_path="/"):
    """(failures, notes, one-line summary) for the built site in the folder `site`."""
    base = "/" + base_path.strip("/") + "/" if base_path.strip("/") else "/"
    site = os.path.abspath(site)

    files, fails, notes = set(), [], []
    for folder, subfolders, names in os.walk(site):
        rel = os.path.relpath(folder, site).replace(os.sep, "/")
        for n in names + subfolders:
            if os.path.islink(os.path.join(folder, n)):
                fails.append(f"{n}: a symlink in the built site")
        files.update(n if rel == "." else f"{rel}/{n}" for n in names)
    files.discard(MARKER)

    repo = repo_files(site)
    sources = {outpath(f): f for f in repo if f.endswith(".md")}
    folders = {""} | {f.rsplit("/", i)[0] for f in repo for i in range(1, f.count("/") + 1)}
    expected = set(sources) | {posixpath.join(d, "index.html") for d in folders} | {"search.html", "404.html"}
    pages = {}
    for f in sorted(files):
        if f.startswith("pagefind/"):
            pass  # written by Pagefind at build time
        elif f.startswith("assets/"):
            if f[len("assets/"):] not in ASSETS:
                fails.append(f"{f}: not one of the website's own files")
        elif f.endswith(".html"):
            if f not in expected:
                fails.append(f"{f}: a page that no Markdown file or folder explains")
            pages[f] = Page()
            with open(os.path.join(site, f), encoding="utf-8") as fh:
                pages[f].feed(fh.read())
        elif not publishable(f):
            fails.append(f"{f}: a file type the site must not serve")
        if f.endswith(".css"):
            with open(os.path.join(site, f), encoding="utf-8") as fh:
                if re.search(r"(url\(|@import)\s*[\"']?(https?:)?//", fh.read()):
                    fails.append(f"{f}: loads from another host")

    links = sections = 0
    for name, page in pages.items():
        if page.csp != (SEARCH_CSP if name == "search.html" else CSP):
            fails.append(f"{name}: content security policy missing or changed")
        fails += [f"{name}: unsafe markup: {x}" for x in page.unsafe]
        for url in page.loads:
            parts = urlsplit(url)
            if parts.scheme == "data":
                continue
            if parts.scheme or parts.netloc:
                fails.append(f"{name}: loads from another host: {url}")
            elif resolve(name, url, base) not in files:
                fails.append(f"{name}: missing file: {url}")
        for url in page.links:
            parts = urlsplit(url)
            if parts.scheme or parts.netloc:
                continue
            links += 1
            target = resolve(name, url, base)
            if target not in files:
                if broken_in_repository(sources.get(name), url) and name.split("/")[0] not in PLATFORMS:
                    notes.append(f"{name}: broken on GitHub too: {url}")
                else:
                    fails.append(f"{name}: broken link: {url}")
            elif parts.fragment:
                sections += 1
                if target not in pages or unquote(parts.fragment) not in pages[target].ids:
                    fails.append(f"{name}: no such section: {url}")

    anchors = 0
    for page, source in sorted(sources.items(), key=lambda x: x[1]):
        if page not in pages:
            fails.append(f"{source}: has no page")
            continue
        with open(os.path.join(ROOT, source), encoding="utf-8") as fh:
            names = anchors_in(fh.read().splitlines()) - {""}  # a heading with no letters has no anchor
        anchors += len(names)
        fails += [f"{source}: heading anchor '#{x}' is not on {page}" for x in sorted(names - pages[page].ids)]

    meant = sum(1 for p in pages.values() if p.indexed)
    indexed = 0
    try:
        with open(os.path.join(site, "pagefind", "pagefind-entry.json"), encoding="utf-8") as fh:
            indexed = sum(x["page_count"] for x in json.load(fh)["languages"].values())
    except (OSError, ValueError, KeyError) as e:
        fails.append(f"search: no index ({e})")
    if indexed != meant or not meant:
        fails.append(f"search: {indexed} pages in the index, {meant} meant for it")

    summary = (f"{len(pages)} pages, {links} internal links ({sections} to a section), {anchors} source anchors, "
               f"{indexed} pages in the search index: {len(fails)} problem(s)")
    return fails, notes, summary


def main():
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("site")
    a.add_argument("--base-path", default="/")
    o = a.parse_args()
    fails, notes, summary = check(o.site, o.base_path)
    for line in notes:
        print("note", line)
    for line in fails[:60]:
        print("FAIL", line)
    print(summary)
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
