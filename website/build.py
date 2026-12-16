#!/usr/bin/env python3
"""Build the website from the repository's Markdown files.

  python3 -I website/build.py [--out _site] [--base-path /ads-knowledge-public/]

Each .md file becomes one .html page at the same place (README.md becomes index.html), rendered with GitHub's own
Markdown engine (cmark-gfm), so a page reads on the site as it does on GitHub. Module text is never changed and needs
no front matter. Headings get GitHub's slugs, relative links are pointed at the built pages, and Pagefind writes a
static search index. Data files (facts.jsonl, source maps, llms.txt) are copied and linked, not rendered.

Anyone's pull request ends up on the site, so: symlinks stop the build, only the file types in DATA_TYPES are copied,
and HTML written inside Markdown is cut down to the tags and attributes listed below.
Needs website/requirements.txt. Check the result with website/check_site.py.
"""
import argparse
import html
import os
import posixpath
import re
import shutil
import subprocess
import sys
import time
from urllib.parse import quote, unquote

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
# On GitHub Actions this names the repository being built, so a fork's "source on GitHub" links point at the fork.
# Those links always show the main branch.
REPO = os.environ.get("GITHUB_REPOSITORY") or "1qz2kt/ads-knowledge-public"
GITHUB = "https://github.com/" + REPO
BLOB = GITHUB + "/blob/main/"
SITE = "Ads knowledge"
PLATFORMS = {"meta": "Meta", "google": "Google Ads", "tiktok": "TikTok Ads"}
# Not offered by the search: the build tools' own instructions and the pointer files for AI agents.
NOT_SEARCHED = ("research-kit/", "CLAUDE.md", "GEMINI.md")
PROJECT_PAGES = ("README.md", "ROADMAP.md", "CONTRIBUTING.md", "AGENTS.md", "field-reports/README.md",
                 "research-kit/README.md", "LICENSE.md")
LONG_TABLE = 25  # rows, header included: a longer table scrolls in its own box with the header kept in view
MARKER = ".site-build"
ASSETS = ("site.css", "site.js", "search.js")
SCHEME = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|//)", re.I)
# The only repository files served as they are. Nothing a browser would run or render as a page (html, js, svg, xml).
DATA_TYPES = (".json", ".jsonl", ".yaml", ".yml", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".txt", ".py")
# What HTML in a Markdown file may keep; every other tag is dropped (its text stays) and so is every other attribute.
TAGS = {"a", "p", "h1", "h2", "h3", "h4", "h5", "h6", "ul", "ol", "li", "table", "thead", "tbody", "tr", "th", "td",
        "img", "code", "pre", "em", "strong", "del", "blockquote", "hr", "br", "sup", "sub", "details", "summary",
        "section"}
ATTRIBUTES = {"a": {"href", "id", "name", "title"}, "img": {"src", "alt", "title", "width", "height"},
              "th": {"align"}, "td": {"align"}, "ol": {"start"}, "li": {"id"}, "details": {"open"}}
# No third-party requests and no inline script: the browser runs only the site's own script files. The search page
# alone may also run WebAssembly, which Pagefind's search needs.
CSP = ("default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; object-src 'none'; "
       "frame-src 'none'; base-uri 'self'; form-action 'self'")
SEARCH_CSP = CSP.replace("script-src 'self'", "script-src 'self' 'wasm-unsafe-eval'")


def repo_files(out=None):
    """Tracked files and new ones git does not ignore, minus dot folders, website/ and the output folder."""
    listed = subprocess.run(["git", "-C", ROOT, "ls-files", "-co", "--exclude-standard", "-z"],
                            capture_output=True, check=True).stdout.decode("utf-8")
    skip = os.path.relpath(out, ROOT).replace(os.sep, "/") + "/" if out else None
    root, files = os.path.realpath(ROOT), set()
    for f in listed.split("\0"):
        parts = f.split("/")
        if (not f or any(p.startswith(".") for p in parts) or parts[0] == "website"
                or (skip and f.startswith(skip))):
            continue
        full = os.path.join(root, *parts)
        if os.path.realpath(full) != full:  # a symlink, or a file inside a linked folder
            sys.exit(f"{f} is a symlink: the website never follows one. Replace it with the file itself.")
        if os.path.isfile(full):
            files.add(f)
    return sorted(files)


def publishable(path):
    return path.lower().endswith(DATA_TYPES)


def outpath(md):
    folder, name = posixpath.split(md)
    return posixpath.join(folder, "index.html" if name == "README.md" else name[:-3] + ".html")


def href(page, target):
    """Relative address from the built page `page` to the built file `target`; a folder's index.html is 'folder/'."""
    here = posixpath.dirname(page) or "."
    if posixpath.basename(target) == "index.html":
        rel = posixpath.relpath(posixpath.dirname(target) or ".", here)
        return "./" if rel == "." else quote(rel) + "/"
    return quote(posixpath.relpath(target, here))


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as fh:
        return fh.read()


def title_of(path, text):
    fence = None
    for line in text.split("\n"):
        mark = re.match(r"\s{0,3}(```|~~~)", line)
        if mark:
            fence = None if fence == mark.group(1) else fence or mark.group(1)
        elif not fence and line.startswith("# "):
            title = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", line[2:])
            return title.replace("`", "").replace("*", "").strip()
    return posixpath.basename(path)[:-3]


def render(text):
    """Markdown to HTML with GitHub's engine and extensions, then cut down to TAGS and ATTRIBUTES."""
    import cmarkgfm
    import nh3
    from cmarkgfm.cmark import Options

    if text.startswith("---\n"):  # front matter (GitHub shows it as a table): keep it readable as a code block
        end = text.find("\n---\n", 4)
        if end != -1:
            text = "```yaml\n" + text[4:end] + "\n```\n" + text[end + 5:]
    body = cmarkgfm.markdown_to_html_with_extensions(
        text, options=Options.CMARK_OPT_UNSAFE | Options.CMARK_OPT_FOOTNOTES,
        extensions=["table", "autolink", "strikethrough", "tagfilter", "tasklist"])
    body = re.sub(r'<input type="checkbox"( checked="")? disabled="" />',
                  lambda m: "\u2611" if m.group(1) else "\u2610", body)  # task list boxes become characters
    return nh3.clean(body, tags=TAGS, attributes=ATTRIBUTES, url_schemes={"http", "https", "mailto"},
                     link_rel=None, strip_comments=True)


def add_heading_ids(body):
    """GitHub's heading slugs (repeats get -1, -2): the rule .github/scripts/pr_checks.py enforces."""
    seen, toc = {}, []

    def one(m):
        level, inner = int(m.group(1)), m.group(2)
        text = html.unescape(re.sub(r"<[^>]+>", "", inner)).strip()
        slug = first = re.sub(r"[^\w\- ]", "", text.lower()).replace(" ", "-")
        while slug in seen:
            seen[first] += 1
            slug = f"{first}-{seen[first]}"
        seen[slug] = 0
        if text:
            toc.append((level, slug, text))
        mark = "" if level == 1 or not slug else (
            f' <a class="permalink" href="#{slug}" aria-label="Link to this section" data-pagefind-ignore>#</a>')
        ident = f' id="{slug}"' if slug else ""
        return f"<h{level}{ident}>{inner}{mark}</h{level}>"

    return re.sub(r"<h([1-6])>(.*?)</h\1>", one, body, flags=re.S), toc


def wrap_tables(body):
    def one(m):
        long = " long" if m.group(0).count("<tr>") > LONG_TABLE else ""
        return f'<div class="table-wrap{long}" tabindex="0" role="region" aria-label="Table">{m.group(0)}</div>'

    return re.sub(r"<table>.*?</table>", one, body, flags=re.S)


class Site:
    def __init__(self, out, base_path):
        self.out, self.base = out, base_path
        self.files = repo_files(out)
        self.pages = {f: outpath(f) for f in self.files if f.endswith(".md")}
        taken = {}
        for source, page in self.pages.items():
            if page in taken:
                sys.exit(f"{source} and {taken[page]} would both become {page}")
            taken[page] = source
        self.file_set = set(self.files)
        self.folders = {""}
        for f in self.files:
            while "/" in f:
                f = f.rsplit("/", 1)[0]
                self.folders.add(f)
        self.has_readme = {posixpath.dirname(f) for f in self.pages if posixpath.basename(f) == "README.md"}
        self.copy = {f for f in self.files if publishable(f) and (f.split("/")[0] in PLATFORMS or f == "llms.txt")}
        self.linked_folders = set()
        self.titles = {f: title_of(f, read(f)) for f in self.pages}

    # ---- addresses

    def place(self, target, page):
        """The address, as seen from `page`, of a file or folder of the repository; None if there is none."""
        if target in self.pages:
            return href(page, self.pages[target])
        folder = "" if target == "." else target
        if folder in self.folders:
            self.linked_folders.add(folder)
            return href(page, posixpath.join(folder, "index.html"))
        if target in self.file_set and publishable(target):
            self.copy.add(target)
            return href(page, target)
        if not target.startswith("..") and os.path.exists(os.path.join(ROOT, target)):
            return BLOB + quote(target)  # in the repository but not on the site
        return None

    def rewrite_links(self, body, source, page):
        def one(m):
            url = html.unescape(m.group(2))
            if not url or url.startswith("#") or SCHEME.match(url):
                return m.group(0)
            path, mark, fragment = url.partition("#")
            target = posixpath.normpath(posixpath.join(posixpath.dirname(source), unquote(path)))
            if fragment and target in self.file_set and target not in self.pages:
                new = BLOB + quote(target)  # "#L10" and the like work on GitHub, not on a plain file
            else:
                new = self.place(target, page)
            if new is None:
                return m.group(0)  # broken on GitHub too; check_site.py reports it
            return m.group(1) + html.escape(new + mark + fragment) + m.group(3)

        return re.sub(r'(<(?:a|img)\b[^>]*?\b(?:href|src)=")([^"]*)(")', one, body)

    # ---- page parts

    def nav_groups(self, platform):
        """[(heading, [(source, label)])] for the page list beside a page."""
        def short(f):
            return self.titles[f].split(":")[0]

        if not platform:
            return [("Project", [(f, "Home" if f == "README.md" else short(f))
                                 for f in PROJECT_PAGES if f in self.pages])]
        start = [(f"{platform}/README.md", "Overview")]
        if f"{platform}/task-index.md" in self.pages:
            start.append((f"{platform}/task-index.md", "Task index"))
        mine = sorted(f for f in self.pages if f.startswith(platform + "/"))
        groups = [("Start here", [x for x in start if x[0] in self.pages]),
                  ("Modules", [(f, short(f)) for f in mine if re.match(r"[a-z]+/\d\d-[^/]+$", f)])]
        for folder, heading in (("reference", "Reference"), ("maths", "Maths"), ("trees", "Decision trees")):
            inside = [f for f in mine if f.startswith(f"{platform}/{folder}/")]
            inside.sort(key=lambda f: (not f.endswith("README.md"), f))
            groups.append((heading, [(f, "Overview" if f.endswith("README.md") else short(f)) for f in inside]))
        return [g for g in groups if g[1]]

    def nav(self, source, page, platform):
        label = f"Pages: {PLATFORMS[platform]}" if platform else "Pages"
        out = [f'<nav class="side" aria-label="Pages"><details class="fold"><summary>{label}</summary>']
        for heading, items in self.nav_groups(platform):
            out.append(f'<p class="group">{heading}</p><ul>')
            for f, text in items:
                here = ' aria-current="page"' if f == source else ""
                out.append(f'<li><a href="{href(page, self.pages[f])}"{here}>{html.escape(text)}</a></li>')
            out.append("</ul>")
        out.append("</details></nav>")
        return "".join(out)

    @staticmethod
    def toc(entries):
        items = [(level, slug, text) for level, slug, text in entries if level in (2, 3)]
        if len(items) < 2:
            return ""
        lis = "".join(f'<li class="l{level}"><a href="#{slug}">{html.escape(text)}</a></li>'
                      for level, slug, text in items)
        return f'<aside class="toc"><details class="fold"><summary>On this page</summary><ul>{lis}</ul></details></aside>'

    def shell(self, page, title, main, url=None, nav="", toc="", platform=None, attrs="", head="", scripts="",
              foot="", search_box=True, csp=CSP):
        url = url or (lambda target: href(page, target))
        current = ' aria-current="true"'
        links = "".join(f'<a href="{url(k + "/index.html")}"{current if k == platform else ""}>{v}</a>'
                        for k, v in PLATFORMS.items() if f"{k}/README.md" in self.pages)
        classes = "layout has-side" if nav else "layout"
        box = (f'<form class="search-box" role="search" action="{url("search.html")}"><input type="search" '
               'placeholder="Search all pages" aria-label="Search all pages"><button type="submit">Search</button></form>'
               if search_box else "")
        full = title if title == SITE else f"{title} · {SITE}"
        return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{csp}">
<meta name="referrer" content="no-referrer">
<meta name="color-scheme" content="light dark">
<title>{html.escape(full)}</title>
<link rel="icon" href="data:,">
{head}<link rel="stylesheet" href="{url("assets/site.css")}">
</head>
<body>
<a class="skip" href="#content">Skip to the text</a>
<header class="top">
<a class="brand" href="{url("index.html")}">{SITE}</a>
<nav class="platforms" aria-label="Platforms">{links}</nav>
{box}
</header>
<div class="{classes}">
{nav}{toc}<main id="content"{attrs}>
{main}
</main>
</div>
<footer class="bottom">
{foot}<p>Text under <a href="{url("LICENSE.html")}">CC BY 4.0</a>, code under MIT. Independent research, not affiliated with or endorsed by Meta, Google or TikTok.</p>
<p>No analytics, no cookies, nothing loaded from other sites. <a href="{url("llms.txt")}">llms.txt</a> · <a href="{GITHUB}">GitHub repository</a></p>
</footer>
<script src="{url("assets/site.js")}" defer></script>
{scripts}</body>
</html>
"""

    def write(self, page, text):
        full = os.path.join(self.out, page)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as fh:
            fh.write(text)

    # ---- pages

    def data_files(self, platform, page):
        """On a platform's overview: links to its data files, which are not rendered."""
        facts, maps = f"{platform}/research/facts.jsonl", f"{platform}/research/source-maps"
        items = []
        if facts in self.file_set:
            size = os.path.getsize(os.path.join(ROOT, facts)) / 1e6
            items.append(f'<li><a href="{self.place(facts, page)}">facts.jsonl</a>: every recorded fact, '
                         f"one per line ({size:.0f} MB)</li>")
        if maps in self.folders:
            items.append(f'<li><a href="{self.place(maps, page)}">source maps</a>: which fact each F number '
                         "stands for</li>")
        if not items:
            return ""
        return ('<section data-pagefind-ignore><h2 id="data-files">Data files</h2>'
                f'<ul>{"".join(items)}</ul></section>')

    @staticmethod
    def linked_image(m):
        """An image on its own line opens full size when tapped."""
        src = re.search(r' src="([^"]*)"', m.group(1))
        if not src:
            return m.group(0)
        return f'<p><a class="shot" href="{src.group(1)}"><img{m.group(1)} loading="lazy"></a></p>'

    def start_here(self, page):
        """A first step for a reader who does not know the library, above the README's text."""
        first = " \u00b7 ".join(f'<a href="{href(page, self.pages[f"{k}/00-foundations.md"])}">{name}</a>'
                              for k, name in PLATFORMS.items() if f"{k}/00-foundations.md" in self.pages)
        items = [f"<li><strong>New to ads?</strong> Read the first module of a platform: {first}</li>"] if first else []
        if "meta/task-index.md" in self.pages:
            items.append('<li><strong>A work question about Meta?</strong> '
                         f'<a href="{href(page, self.pages["meta/task-index.md"])}">Find it in the task index</a></li>')
        items.append('<li><strong>Looking for a word or a setting?</strong> '
                     f'<a href="{href(page, "search.html")}">Search all pages</a></li>')
        return ('<section class="start" data-pagefind-ignore><h2 id="start-here">Start here</h2>'
                f'<ul>{"".join(items)}</ul></section>')

    def markdown_page(self, source):
        page, text = self.pages[source], read(source)
        first = source.split("/")[0]
        platform = first if first in PLATFORMS else None
        body, toc = add_heading_ids(render(text))
        body = wrap_tables(self.rewrite_links(body, source, page))
        body = re.sub(r'<p><img((?: [\w-]+="[^"]*")+)\s*/?></p>', self.linked_image, body)
        if source == "README.md":
            body = body.replace("</h1>", "</h1>\n" + self.start_here(page), 1)

        crumbs = [f'<a href="{href(page, "index.html")}">Home</a>']
        if platform and source != f"{platform}/README.md":
            crumbs.append(f'<a href="{href(page, platform + "/index.html")}">{PLATFORMS[platform]}</a>')
        folder = posixpath.dirname(source)
        if platform and folder.count("/") and not source.endswith("README.md") and folder in self.has_readme:
            crumbs.append(f'<a href="{href(page, folder + "/index.html")}">{html.escape(folder.split("/")[-1].title())}</a>')
        parts = []
        if source != "README.md":
            parts.append(f'<p class="crumbs" data-pagefind-ignore>{" › ".join(crumbs)}</p>')
        parts.append(body)
        if platform and source == f"{platform}/README.md":
            parts.append(self.data_files(platform, page))
        modules = dict(self.nav_groups(platform)).get("Modules", []) if platform else []
        order = [f for f, _ in modules]
        if source in order:
            i = order.index(source)
            prev = (f'<a href="{href(page, self.pages[order[i - 1]])}">← {html.escape(modules[i - 1][1])}</a>'
                    if i else "<span></span>")
            after = (f'<a href="{href(page, self.pages[order[i + 1]])}">{html.escape(modules[i + 1][1])} →</a>'
                     if i + 1 < len(order) else "<span></span>")
            parts.append(f'<nav class="pager" aria-label="Previous and next module" data-pagefind-ignore>{prev}{after}</nav>')

        foot = [f'<a href="{BLOB + quote(source)}">This page\'s source on GitHub</a>']
        if platform:
            name = posixpath.basename(source)[:-3]
            if folder.endswith("/maths"):
                name = "maths-" + name
            smap = f"{platform}/research/source-maps/{name}.json"
            if smap in self.file_set:
                foot.append(f'<a href="{self.place(smap, page)}">Source map for this page (JSON)</a>')
        attrs = ""
        if not source.startswith(NOT_SEARCHED):
            label = PLATFORMS.get(platform, "Project")
            attrs = f' data-pagefind-body data-pagefind-filter="Platform:{label}" data-pagefind-meta="Platform:{label}"'
        self.write(page, self.shell(page, self.titles[source], "\n".join(parts), nav=self.nav(source, page, platform),
                                    toc=self.toc(toc), platform=platform, attrs=attrs,
                                    foot=f'<p>{" · ".join(foot)}</p>\n'))

    def folder_pages(self):
        """A file list for every folder that is linked, or holds copied files, and has no README."""
        todo = set(self.linked_folders)
        for f in self.copy:
            while "/" in f:
                f = f.rsplit("/", 1)[0]
                todo.add(f)
        done = set()
        while todo - done:
            folder = sorted(todo - done)[0]
            done.add(folder)
            if folder in self.has_readme or not folder:
                continue
            page = folder + "/index.html"
            inside = [f for f in self.files if f.startswith(folder + "/")]
            subs = sorted({f[len(folder) + 1:].split("/")[0] for f in inside if "/" in f[len(folder) + 1:]})
            rows = []
            for name in subs:
                todo.add(f"{folder}/{name}")
                rows.append(f'<li><a href="{quote(name)}/">{html.escape(name)}/</a></li>')
            for f in (f for f in inside if "/" not in f[len(folder) + 1:]):
                name = f[len(folder) + 1:]
                if f in self.pages:
                    link, note = href(page, self.pages[f]), ""
                else:
                    size = os.path.getsize(os.path.join(ROOT, f))
                    note = f" ({size / 1e6:.1f} MB)" if size > 1e6 else f" ({max(size // 1000, 1)} kB)"
                    link = href(page, f) if f in self.copy else BLOB + quote(f)
                rows.append(f'<li><a href="{link}">{html.escape(name)}</a>{note}</li>')
            first = folder.split("/")[0]
            platform = first if first in PLATFORMS else None
            main = f'<h1>{html.escape(folder)}/</h1>\n<ul class="files">{"".join(rows)}</ul>'
            self.write(page, self.shell(page, folder + "/", main, nav=self.nav(None, page, platform),
                                        platform=platform))
        return len([f for f in done if f and f not in self.has_readme])

    def search_page(self):
        page = "search.html"
        main = ('<h1>Search</h1>\n<p>Every page of the library. The Platform filter keeps to one platform. '
                'The search runs in your browser.</p>\n<noscript><p>Search needs JavaScript.</p></noscript>\n'
                '<div id="search"></div>')
        self.write(page, self.shell(
            page, "Search", main, search_box=False, csp=SEARCH_CSP, head='<link rel="stylesheet" href="pagefind/pagefind-ui.css">\n',
            scripts='<script src="pagefind/pagefind-ui.js" defer></script>\n'
                    '<script src="assets/search.js" defer></script>\n'))

    def not_found_page(self):
        # served for any missing address, so its links start from the site's base path
        def url(target):
            return self.base + (target[:-len("index.html")] if target.endswith("index.html") else target)

        main = (f'<h1>Page not found</h1>\n<p>There is no page at this address. Go to the <a href="{self.base}">home '
                f'page</a> or <a href="{self.base}search.html">search</a>.</p>')
        self.write("404.html", self.shell("404.html", "Page not found", main, url=url))

    def build(self):
        if os.path.isdir(self.out) and os.listdir(self.out):
            if not os.path.exists(os.path.join(self.out, MARKER)):
                sys.exit(f"{self.out} is not empty and was not made by this script: choose another --out")
            shutil.rmtree(self.out)
        os.makedirs(self.out, exist_ok=True)
        open(os.path.join(self.out, MARKER), "w").close()
        for source in sorted(self.pages):
            self.markdown_page(source)
        listings = self.folder_pages()
        self.search_page()
        self.not_found_page()
        for f in sorted(self.copy):
            full = os.path.join(self.out, f)
            os.makedirs(os.path.dirname(full), exist_ok=True)
            shutil.copyfile(os.path.join(ROOT, f), full)
        os.makedirs(os.path.join(self.out, "assets"), exist_ok=True)
        for name in ASSETS:
            if os.path.islink(os.path.join(HERE, name)):
                sys.exit(f"website/{name} is a symlink: the website never follows one.")
            shutil.copyfile(os.path.join(HERE, name), os.path.join(self.out, "assets", name))
        subprocess.run([sys.executable, "-I", "-m", "pagefind", "--site", self.out], check=True)
        return listings


def megabytes(folder):
    return sum(os.path.getsize(os.path.join(d, f)) for d, _, files in os.walk(folder) for f in files) / 1e6


def main():
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--out", default=os.path.join(ROOT, "_site"))
    a.add_argument("--base-path", default="/", help="where the site is served from (used by the not-found page)")
    o = a.parse_args()
    start = time.monotonic()
    out = os.path.abspath(o.out)
    site = Site(out, "/" + o.base_path.strip("/") + "/" if o.base_path.strip("/") else "/")
    listings = site.build()
    print(f"Built {len(site.pages)} pages, {listings} folder pages, {len(site.copy)} copied files: "
          f"{megabytes(out):.1f} MB (search index {megabytes(os.path.join(out, 'pagefind')):.1f} MB) "
          f"in {time.monotonic() - start:.1f} s -> {o.out}")


if __name__ == "__main__":
    main()
