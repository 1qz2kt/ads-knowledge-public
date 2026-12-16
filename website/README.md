# website/

Builds the free website from the Markdown files in this repository. After each merge to `main`, [`.github/workflows/pages.yml`](../.github/workflows/pages.yml) builds it, checks it and publishes it on GitHub Pages.

**Writing for the library needs nothing from this folder.** Write plain Markdown as before: no front matter, no site markup.

| File | What it does |
|---|---|
| `build.py` | Renders every `.md` file with GitHub's own Markdown engine, gives headings GitHub's anchors, points relative links at the built pages, copies data and images, and runs Pagefind for the search |
| `check_site.py` | Fails the build on a broken link or section anchor, a file loaded from another host, or a page missing from the search |
| `site.css`, `site.js`, `search.js` | Page layout, the header search box, the search page |
| `requirements.txt` | The pinned packages: `cmarkgfm` (GitHub's Markdown engine) and `pagefind` (search that runs in the browser) |

How files map to addresses: `meta/04-bidding-budget.md` becomes `meta/04-bidding-budget.html`; a `README.md` becomes its folder's front page. `research/facts.jsonl`, the source maps and `llms.txt` are copied and linked, not turned into pages. Folders starting with a dot and this folder are not published. The search covers the three platforms and the project pages, not `research-kit/`.

The site has no analytics and no cookies, and every page tells the browser to load nothing from other hosts.

## Preview it on your computer

From the top folder of the repository, with Python 3.9 or later. The packages go in a separate environment outside the repository.

```bash
python3 -m venv ../site-env
```

```bash
../site-env/bin/pip install -r website/requirements.txt
```

```bash
../site-env/bin/python website/build.py
```

```bash
../site-env/bin/python website/check_site.py _site
```

```bash
../site-env/bin/python -m http.server --directory _site 8000
```

Then open `http://localhost:8000`.
