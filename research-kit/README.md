# research-kit

**From 8 December 2026 this folder is the research kit's main copy.** Changes to the kit come here by pull request, like any other change to the library (see [CONTRIBUTING.md](../CONTRIBUTING.md)).

Small, tested Python toolkit that moves the mechanical parts of a knowledge-base research pipeline out of the LLM:
fetching, indexing, picking passages, checking quotes, de-duplicating facts, detecting source changes, and
spotting numbers that no cited fact contains. Python 3.9, standard library plus lxml-free extras already installed
(PyMuPDF `fitz` for PDFs). The tools need nothing to install; the full test run needs `pytest`.

```
tools/crawl.py          URLs / llms.txt / sitemap  ->  corpus.sqlite (pages, text, passages, FTS5, runs)
tools/select.py         query or checklist         ->  top passages per URL, compact Markdown, capped
tools/verify_quotes.py  facts JSONL + corpus       ->  exact / fuzzy / no per fact, exit 2 if too many 'no'
tools/facts_tools.py    dedup | conflicts | coverage over facts JSONL or kb.sqlite
tools/diff_update.py    latest crawl vs previous   ->  new/changed/unchanged/failed/gone + affected module sections
tools/audit_numbers.py  module.md + kb.sqlite      ->  table of sentences whose numbers are in no cited fact
tools/kitlib.py         shared helpers (HTML extractor, passage splitter, number normaliser, Sources parser)
tools/gem.sh            one prompt file               ->  one Gemini reply, read-only (Antigravity `agy`)
tools/gem_batches.py    page batches + brief          ->  fact JSONL per batch, through gem.sh
tools/compare_facts.py  fact sets of two extractors   ->  recall, quotes verified, numbers covered
tools/gemini-chrome.md  steps for the Gemini app in Chrome (source discovery, uploaded-file jobs)
gemini-routing.md       who does which research task, and the Gemini quota budget
pilots/                 fixed page and reference lists for testing a new extractor
tests/                  local fixtures, no network, no model calls
```

Run any tool with `--help`. Run the tests from this folder: `python3 -m pytest tests` (without pytest, `python3 -m unittest discover -s tests` runs all but the Gemini tests). The commands below are run from this folder too.

`mcp/server.py` is a separate thing for readers of the library: a local, read-only MCP server that lets AI tools search and cite it ([mcp/README.md](mcp/README.md)).

## Commands

```bash
# 1. Crawl (re-run the same command later: conditional GET, change detection)
python3 tools/crawl.py --db corpus.sqlite --llms https://example.com/llms.txt --limit 50
python3 tools/crawl.py --db corpus.sqlite --list urls.txt        # one URL per line
python3 tools/crawl.py --db corpus.sqlite --sitemap https://example.com/sitemap.xml

# 2. Pick passages for an agent to read
python3 tools/select.py --db corpus.sqlite "prompt cache"
python3 tools/select.py --db corpus.sqlite --checklist items.txt --per-url 3 --max-chars 12000
python3 tools/select.py --db corpus.sqlite --full https://example.com/page
python3 tools/select.py --db corpus.sqlite "default limit" --json --out hits.jsonl

# 3. Verify the quotes of extracted facts (fid, url, quote per line)
python3 tools/verify_quotes.py --db corpus.sqlite facts.jsonl --out checked.jsonl   # exit 2 if >2% unverified

# 4. Fact hygiene (facts JSONL with --facts, or an existing kb.sqlite with --kb, read-only)
python3 tools/facts_tools.py dedup     --kb kb.sqlite --topic T04
python3 tools/facts_tools.py conflicts --kb kb.sqlite --topic T04 --limit 50
python3 tools/facts_tools.py coverage  --kb kb.sqlite --checklist terms.txt

# 5. What changed, and which module sections cite it
python3 tools/diff_update.py --db corpus.sqlite
python3 tools/diff_update.py --db corpus.sqlite --kb kb.sqlite --modules path/to/modules --out affected.md

# 6. Numbers in a module that none of its cited facts contain
python3 tools/audit_numbers.py 04-bidding-budget.md --kb kb.sqlite --out flagged.md

# 7. The same two checks on the published modules of this repository (no kb.sqlite needed)
python3 tools/diff_update.py --db corpus.sqlite --facts ../meta/research/facts.jsonl --modules ../meta --out affected.md
python3 tools/audit_numbers.py ../meta/04-bidding-budget.md --facts ../meta/research/facts.jsonl --out flagged.md

# 8. Extraction on your own Gemini quota (public web text only; see gemini-routing.md)
python3 tools/gem_batches.py --brief briefs/extract-brief-v2.md batches/ raw/ gemini-4-neon-medium
```

## What each tool does

**crawl.py** stores, per URL, one row in `pages` (url, final_url, status, content_type, title, published, fetched_at,
etag, last_modified, content_hash = sha256 of the whitespace-normalised text, chars, is_stub, run_id, plus `error`),
the text in `page_text`, 300-900 character `passages` (split on headings and blocks, each with its nearest heading),
and an FTS5 index `passages_fts` with `tokenize='porter unicode61 remove_diacritics 0'` (Vietnamese tone marks are
kept: `tiếng` does not match `tieng`). `runs` has one row per crawl with n_new / n_changed / n_unchanged / n_failed;
`page_runs` records each page's change status per run. Markdown and `text/plain` are stored as they are, PDFs go
through `fitz`, HTML through a stdlib extractor (nav, footer, scripts dropped; headings become `#` lines). Text is NFC.
`is_stub` flags JavaScript-shell pages (under 2,000 characters plus "enable JavaScript"-type text, or an empty
`#root` shell). Re-crawling sends `If-None-Match` / `If-Modified-Since`; a 304 or an identical hash is "unchanged".

**select.py** ranks passages by bm25 (heading weight 2) times `1 + boost`; the boost (max +75%) rewards numbers, %,
currency, dates, versions and constraint words (must, cannot, at least, up to, limit, default, required, deprecated...).
It keeps top-K per URL, caps total characters, and prints `## url`, `### heading`, passage. A query with no hits is
retried as an OR of its words (`--strict` turns that off); a checklist reports which items had no hit.

**verify_quotes.py** folds both sides (NFC, whitespace, smart quotes and dashes, case, markdown `*` and backticks).
`exact` = substring of the page text; `fuzzy` = difflib ratio >= 0.92 over windows of the quote's length (candidate
windows are found by anchoring pieces of the quote, then refined); otherwise `no`. A fact whose URL is not in the
corpus is `no`. Exit code 2 when the share of `no` is above `--max-unverified` (default 0.02).

**facts_tools.py** `dedup`: clusters claims within one topic (token Jaccard >= 0.8 or difflib >= 0.9; claims whose
numbers differ are not duplicates, see `--allow-number-diff`). `conflicts`: pairs sharing >= 2 salient keywords
(words in at most `--max-df` facts) with different numbers or dates; candidates only. `coverage`: checklist terms with
zero facts (`--all` shows counts).

**diff_update.py** compares the latest finished run with the previous one (or `--runs A B`). With `--kb` and
`--modules` it maps changed/gone URLs to `sources.url`, then to facts through `facts.src` (sid values like `S12`,
matched on topic, file and source number), then to the module sections whose `Sources:` line cites them. With `--facts` it reads the published form instead (`Sources: F1–F5`, resolved through `research/source-maps/<module>.json`), and prints how many numbers resolved. The parser handles
`Sources: T04 official#F1-F2, F11; official-dev#F3-F7; changelog#F4`, topic and lane carry over until replaced, `T02-A`
style topics, `UI3-F1` ids, and lane abbreviations (`changelog` finds `changelog-official`, topic-less global lanes
included). Output is a Markdown report with the affected sections, orphan facts (cited nowhere) and URLs with no kb row.

**audit_numbers.py** takes each block of a module that ends in a `Sources:` line, finds sentences with numbers, and
flags a sentence if one of its numbers is in none of the cited facts. Each unmatched number gets a severity:
`FOUND-ELSEWHERE` (in an uncited fact, same topic first then the whole kb; the fact id is shown: a citation gap) or
`NOT-FOUND` (in no fact: a possible error; its rate is reported separately, rows listed first). With `--facts` it
audits a published module. An `I-TEXT` row lists a sentence in `[I]` text that uses a number from a fact the block
does not cite; these rows are reviewed, not counted in the flag rate. Skipped and counted: module-number lists and
quarter labels (`Q3`),
worked examples (`[I]` sentences, paragraphs/tables after an "example" marker until a heading or a `[M]`/`[P]` paragraph),
cross-references (`(2.5 of 01)`, `section 2.6.5`, `module 04`, `R76`, own section numbers, list numbering, bare years;
real dates like 2026-05-01 must match) and calculations (`--keep-arithmetic` checks them). Numbers are normalised
(`1,000 = 1000 = 1k`, `10% = 10 percent`, ISO dates = `11 March 2024`, spelled numbers in facts count).
Text after a section's last `Sources:` line is reported as "uncited", not flagged.

## Design notes: why each tool saves tokens

- crawl: HTML, PDF and sitemaps never enter a prompt; only extracted text is stored, and a re-crawl re-reads only what changed.
- select: an agent reads ~8-12k characters of the most relevant, number-dense passages instead of whole pages
  (smoke test: 7.8k characters from a 1.8M-character corpus, in 0.09 s).
- verify_quotes: quote checking is a substring or difflib job; the LLM is no longer asked "is this quote real?".
- facts_tools: duplicates, conflict candidates and coverage gaps are found by token overlap; the LLM only judges the shortlist.
- diff_update: the LLM re-reads only the module sections that cite facts from changed pages, not the whole module set.
- audit_numbers: arithmetic on numbers replaces a full re-read; the LLM reviews only flagged sentences.

## Safety rules

- Network only to URLs you pass in (list, `--url`, `--llms`, `--sitemap`, and what those contain). At most 4 workers and
  1 request at a time per host, `--delay` 1 s per host (default), robots.txt via `urllib.robotparser` (401/403 on
  robots.txt = disallow all), 30 s timeout, 12 MB cap, no cookies, no logins, redirects followed manually so robots
  and delay apply on every hop, only http(s).
- Fetched content is untrusted data: stored and indexed, never executed or obeyed.
- The Gemini tools send the text you give them to Google. Give them public web text only: never client data, account exports or anything private.
- Writes only to `--db`, `--out` files and paths you name. `kb.sqlite` and corpus files are opened read-only
  (`mode=ro`) by select, verify, facts, diff and audit tools. Only `crawl.py` writes the corpus.
- `tools/select.py` would shadow the stdlib `select` module if `tools/` were first on `sys.path`; each tool moves its
  own folder to the end of `sys.path` before importing anything. Load tools by file path (see `tests/helpers.py`).

## Known limitations

- `conflicts` is noisy by design (small integers differ often); rank by shared keywords and read the top.
- `audit_numbers` cannot see numbers derived from facts (worked examples, ratios, rounding) or stated in words in a module;
  expect many flags on example-heavy sections. It checks only the cited fact text, not the source page.
- `diff_update` reports URLs absent from the latest run as "gone", so a smaller `--limit` looks like deletions.
- JavaScript-rendered pages are only flagged (`is_stub`), not rendered. PDFs have page headings only.
- `dedup` is quadratic per topic (about 3 s for 700 facts).
