#!/usr/bin/env python3
"""Polite crawler: URLs -> corpus.sqlite (pages, page_text, passages, FTS5).

Inputs (any mix, repeatable):
  --list FILE        one URL per line ('#' comments allowed)
  --llms URL|FILE    an llms.txt; every Markdown link [t](url) is queued
  --sitemap URL|FILE a sitemap.xml (sitemap indexes are followed)
  --url URL          a single URL
  --rules FILE       per-host main-content XPath rules (JSON); sets pages.main_rule_hit (1 hit, 0 fallback)
Examples:
  python3 crawl.py --db corpus.sqlite --llms https://example.com/llms.txt --limit 10
  python3 crawl.py --db corpus.sqlite --list urls.txt        # re-run later: conditional GET
Politeness: at most 4 parallel connections, 1 per host, --delay seconds between
requests to a host (default 1.0), robots.txt respected, 30 s timeout, no cookies,
no logins. Fetched content is untrusted data: it is stored, never executed.
"""
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
# tools/select.py must never shadow the stdlib 'select': load stdlib first, then add tools/ last.
sys.path[:] = [p for p in sys.path if os.path.abspath(p or os.getcwd()) != _HERE]
import selectors  # noqa: E402,F401
sys.path.append(_HERE)

import argparse
import gzip
import io
import re
import sqlite3
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone

import kitlib as K  # noqa: E402

UA = "research-kit/1.0 (polite research crawler; respects robots.txt)"
MAX_BYTES = 12_000_000
TIMEOUT = 30
MAX_WORKERS = 4

SCHEMA = """
create table if not exists pages(
  url text primary key, final_url text, status integer, content_type text, title text, published text,
  fetched_at text, etag text, last_modified text, content_hash text, chars integer, is_stub integer default 0,
  run_id integer, error text, main_rule_hit integer);
create table if not exists page_text(url text primary key, text text);
create table if not exists passages(url text, seq integer, heading text, text text);
create index if not exists passages_url on passages(url);
create virtual table if not exists passages_fts using fts5(
  heading, text, url unindexed, seq unindexed, tokenize='porter unicode61 remove_diacritics 0');
create table if not exists runs(
  run_id integer primary key autoincrement, started text, finished text,
  n_new integer default 0, n_changed integer default 0, n_unchanged integer default 0, n_failed integer default 0);
create table if not exists page_runs(
  run_id integer, url text, http_status integer, change text, content_hash text, error text,
  primary key(run_id, url));
"""


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# --------------------------------------------------------------------------
# polite HTTP
# --------------------------------------------------------------------------
class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


class Fetcher:
    def __init__(self, delay=1.0, timeout=TIMEOUT, user_agent=UA, respect_robots=True):
        self.delay, self.timeout, self.ua, self.robots_on = delay, timeout, user_agent, respect_robots
        self.opener = urllib.request.build_opener(_NoRedirect)  # no cookie processor: stateless
        self._locks, self._last, self._robots = {}, {}, {}
        self._mx = threading.Lock()

    def _host_lock(self, host):
        with self._mx:
            return self._locks.setdefault(host, threading.Lock())

    def _raw(self, url, headers):
        """One request, host-serialised, with delay. Returns (status, headers, body)."""
        host = urllib.parse.urlsplit(url).netloc.lower()
        with self._host_lock(host):
            wait = self._last.get(host, 0) + self.delay - time.monotonic()
            if wait > 0:
                time.sleep(wait)
            try:
                req = urllib.request.Request(url, headers=dict(headers, **{"User-Agent": self.ua}))
                try:
                    resp = self.opener.open(req, timeout=self.timeout)
                    body = resp.read(MAX_BYTES + 1)
                    return resp.status, resp.headers, body
                except urllib.error.HTTPError as e:
                    try:
                        body = e.read(MAX_BYTES + 1)
                    except Exception:
                        body = b""
                    return e.code, e.headers, body
            finally:
                self._last[host] = time.monotonic()

    def allowed(self, url):
        if not self.robots_on:
            return True
        p = urllib.parse.urlsplit(url)
        base = "%s://%s" % (p.scheme, p.netloc)
        with self._mx:
            rp = self._robots.get(base)
        if rp is None:
            rp = urllib.robotparser.RobotFileParser()
            try:
                status, _h, body = self._raw(base + "/robots.txt", {"Accept": "text/plain"})
                if status in (401, 403):
                    rp.disallow_all = True
                elif status == 200:
                    rp.parse(body.decode("utf-8", "replace").splitlines())
                else:
                    rp.allow_all = True
            except Exception:
                rp.allow_all = True
            with self._mx:
                self._robots[base] = rp
        return rp.can_fetch(self.ua, url)

    def get(self, url, etag=None, last_modified=None, accept="*/*", max_redirects=5, same_host=False):
        """Follow redirects manually (robots + delay apply to every hop).

        same_host=True refuses a redirect that leaves the first URL's host (error "redirect to another host").

        Returns dict(status, headers, body, final_url, error). status 0 = error/blocked.
        """
        headers = {"Accept": accept, "Accept-Encoding": "identity"}
        if etag:
            headers["If-None-Match"] = etag
        if last_modified:
            headers["If-Modified-Since"] = last_modified
        cur = url
        for _ in range(max_redirects + 1):
            if urllib.parse.urlsplit(cur).scheme not in ("http", "https"):
                return {"status": 0, "error": "unsupported scheme", "final_url": cur, "headers": {}, "body": b""}
            if not self.allowed(cur):
                return {"status": 0, "error": "blocked by robots.txt", "final_url": cur, "headers": {}, "body": b""}
            try:
                status, hdrs, body = self._raw(cur, headers)
            except Exception as exc:
                return {"status": 0, "error": "%s: %s" % (type(exc).__name__, exc), "final_url": cur,
                        "headers": {}, "body": b""}
            if status in (301, 302, 303, 307, 308) and hdrs.get("Location"):
                nxt = urllib.parse.urljoin(cur, hdrs["Location"])
                if same_host and urllib.parse.urlsplit(nxt).netloc.lower() != urllib.parse.urlsplit(url).netloc.lower():
                    return {"status": 0, "error": "redirect to another host", "final_url": nxt, "headers": hdrs, "body": b""}
                cur = nxt
                continue
            if len(body) > MAX_BYTES:
                return {"status": 0, "error": "response too large", "final_url": cur, "headers": hdrs, "body": b""}
            return {"status": status, "headers": hdrs, "body": body, "final_url": cur, "error": ""}
        return {"status": 0, "error": "too many redirects", "final_url": cur, "headers": {}, "body": b""}


# --------------------------------------------------------------------------
# input expansion
# --------------------------------------------------------------------------
def _read_source(src, fetcher):
    if re.match(r"https?://", src):
        r = fetcher.get(src)
        if r["status"] != 200:
            raise SystemExit("cannot read %s: %s %s" % (src, r["status"], r["error"]))
        body = r["body"]
    else:
        with open(src, "rb") as fh:
            body = fh.read()
    if body[:2] == b"\x1f\x8b":
        body = gzip.decompress(body)
    return body.decode("utf-8", "replace")


_MDLINK = re.compile(r"\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")


def parse_llms(text, base=""):
    out = []
    for m in _MDLINK.finditer(text):
        u = urllib.parse.urljoin(base, m.group(1)).split("#")[0]
        if u.startswith(("http://", "https://")):
            out.append(u)
    return out


def parse_sitemap(text, base=""):
    """Return (page_urls, child_sitemap_urls)."""
    try:
        root = ET.fromstring(text.encode("utf-8"))
    except ET.ParseError:
        return [], []
    pages, kids = [], []
    for el in root.iter():
        if el.tag.split("}")[-1] != "loc" or not (el.text or "").strip():
            continue
        u = urllib.parse.urljoin(base, el.text.strip())
        (kids if root.tag.split("}")[-1] == "sitemapindex" else pages).append(u)
    return pages, kids


def expand_inputs(args, fetcher):
    urls = list(args.url or [])
    for f in args.list or []:
        with open(f, encoding="utf-8") as fh:
            urls += [ln.strip() for ln in fh if ln.strip() and not ln.lstrip().startswith("#")]
    for s in args.llms or []:
        urls += parse_llms(_read_source(s, fetcher), s if re.match(r"https?://", s) else (args.base or ""))
    for s in args.sitemap or []:
        queue, seen = [s], set()
        while queue and len(urls) < (args.limit or 10 ** 9) * 5 + 50:
            sm = queue.pop(0)
            if sm in seen:
                continue
            seen.add(sm)
            pages, kids = parse_sitemap(_read_source(sm, fetcher), sm if re.match(r"https?://", sm) else "")
            urls += pages
            queue += kids
    seen, out = set(), []
    for u in urls:
        u = u.strip().split("#")[0]
        if u and u not in seen:
            seen.add(u)
            out.append(u)
    return out[: args.limit] if args.limit else out


# --------------------------------------------------------------------------
# page processing
# --------------------------------------------------------------------------
JS_RE = re.compile(r"enable javascript|javascript (?:is )?(?:required|disabled|must be)|requires javascript|"
                   r"turn on javascript|you need to enable javascript|please enable js|noscript", re.I)
SHELL_RE = re.compile(r"<div[^>]+id=[\"'](?:root|app|__next|__nuxt)[\"']", re.I)


def detect_stub(chars, kind, raw_html=""):
    if kind != "html":
        return 0
    if chars < 2000 and (JS_RE.search(raw_html) or (chars < 500 and SHELL_RE.search(raw_html))):
        return 1
    return 1 if chars < 40 else 0


def kind_of(url, ctype):
    ct = (ctype or "").split(";")[0].strip().lower()
    path = urllib.parse.urlsplit(url).path.lower()
    if ct == "application/pdf" or path.endswith(".pdf"):
        return "pdf"
    if ct in ("text/html", "application/xhtml+xml"):
        return "html"  # a server may answer a .md address with an HTML page: trust the content type
    if ct in ("text/markdown", "text/x-markdown") or path.endswith((".md", ".markdown")):
        return "text"
    if ct == "text/plain" or path.endswith(".txt"):
        return "text"
    if ct in ("text/html", "application/xhtml+xml", "") or path.endswith((".html", ".htm")):
        return "html"
    return "other"


def decode(body, headers):
    cs = None
    try:
        cs = headers.get_content_charset()
    except Exception:
        pass
    if not cs:
        m = re.search(rb"<meta[^>]+charset=[\"']?([\w-]+)", body[:4096], re.I)
        cs = m.group(1).decode("ascii", "ignore") if m else "utf-8"
    try:
        return body.decode(cs, errors="replace")
    except LookupError:
        return body.decode("utf-8", errors="replace")


def extract_pdf(body):
    import fitz
    doc = fitz.open(stream=body, filetype="pdf")
    parts = []
    for i, page in enumerate(doc, 1):
        t = page.get_text("text").strip()
        if t:
            parts.append("## Page %d\n\n%s" % (i, t))
    title = (doc.metadata or {}).get("title", "") or ""
    pub = (doc.metadata or {}).get("creationDate", "") or ""
    doc.close()
    m = re.match(r"D:(\d{4})(\d{2})(\d{2})", pub)
    return title, (("%s-%s-%s" % m.groups()) if m else ""), "\n\n".join(parts)


_BR = re.compile(r"<br\s*/?>", re.I)
_INLINE = re.compile(r"</?(?:b|i|em|strong|u|code|span|a|sub|sup|small|kbd|mark)(?:\s[^<>]*)?>", re.I)


def clean_markup(text):
    """For Markdown/plain pages: unescape entities, <br> -> newline, strip simple inline tags, NFC."""
    import html
    text = html.unescape(text)
    text = _BR.sub("\n", text)
    text = _INLINE.sub("", text)
    return text


def load_rules(path):
    import json
    if not path:
        return {}
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    # "schema_version" (and any other non-rule key) is metadata, not a host
    return {k.lower(): v for k, v in data.items() if isinstance(v, dict)}


def rule_for(rules, url):
    host = (urllib.parse.urlsplit(url).hostname or "").lower()
    for key, rule in rules.items():
        if host == key or host.endswith("." + key):
            return rule
    return None


def extract_with_rule(raw_html, base, rule):
    """lxml: text of the main element only (blocks kept), plus the 'updated' text.

    Returns (doc or None, updated_text). None = the main XPath did not match."""
    import lxml.html
    try:
        root = lxml.html.fromstring(raw_html)
        hits = root.xpath(rule["main"])
    except Exception:
        return None, ""
    hits = [h for h in hits if hasattr(h, "tag")]
    if not hits:
        return None, ""
    updated = ""
    if rule.get("updated"):
        try:
            ups = [u for u in root.xpath(rule["updated"]) if hasattr(u, "text_content")]
            updated = K.flat(ups[0].text_content()) if ups else ""
        except Exception:
            updated = ""
    for el in hits[0].xpath(".//script|.//style|.//noscript|.//nav|.//form|.//svg"):
        el.getparent().remove(el)
    inner = lxml.html.tostring(hits[0], encoding="unicode")
    doc = K.html_to_doc("<html><body>" + inner + "</body></html>", base)
    return doc, updated


def process(res, url, rules=None):
    """Turn a fetch result into dict(title, published, text, kind, stub)."""
    ctype = res["headers"].get("Content-Type", "") if res["headers"] else ""
    kind = kind_of(res["final_url"] or url, ctype)
    hit, rule = None, None
    if kind == "other":
        return {"kind": kind, "error": "unsupported content type: %s" % ctype}
    body = res["body"]
    raw_html = ""
    if kind == "pdf":
        title, pub, text = extract_pdf(body)
    elif kind == "text":
        text = clean_markup(decode(body, res["headers"]))
        m = re.search(r"^#\s+(.+)$", text, re.M)
        title, pub = (m.group(1).strip() if m else ""), ""
        fm = re.match(r"---\n(.*?)\n---", text, re.S)
        if fm:
            for key in ("title", "date", "published"):
                mm = re.search(r"^%s:\s*[\"']?(.+?)[\"']?\s*$" % key, fm.group(1), re.M)
                if mm and key == "title":
                    title = mm.group(1)
                elif mm and not pub:
                    pub = mm.group(1)[:25]
    else:
        raw_html = decode(body, res["headers"])
        d = K.html_to_doc(raw_html, res["final_url"])
        title, pub, text = d["title"], d["published"], d["text"]
        rule = rule_for(rules or {}, res["final_url"] or url)
        if rule:
            md, updated = extract_with_rule(raw_html, res["final_url"], rule)
            hit = 1 if md is not None and md["text"] else 0
            if hit:
                text = md["text"]
                pub = updated or pub
    text = K.norm_text(text)
    return {"main_rule_hit": hit if kind == "html" and rule else None, "kind": kind, "title": K.flat(title)[:300], "published": pub, "text": text,
            "stub": detect_stub(len(text), kind, raw_html), "error": ""}


def store_text(con, url, text):
    con.execute("delete from passages_fts where rowid in (select rowid from passages where url=?)", (url,))
    con.execute("delete from passages where url=?", (url,))
    con.execute("insert or replace into page_text values(?,?)", (url, text))
    for seq, heading, ptxt in K.split_passages(text):
        cur = con.execute("insert into passages(url,seq,heading,text) values(?,?,?,?)", (url, seq, heading, ptxt))
        con.execute("insert into passages_fts(rowid,heading,text,url,seq) values(?,?,?,?,?)",
                    (cur.lastrowid, heading, ptxt, url, seq))


def record(con, run_id, url, res, prev, rules=None):
    """Write one fetch result; return the change label."""
    status, hdrs = res["status"], res["headers"] or {}
    etag, lm = hdrs.get("ETag"), hdrs.get("Last-Modified")
    ts = now()

    def page_run(change, h, err=""):
        con.execute("insert or replace into page_runs values(?,?,?,?,?,?)", (run_id, url, status, change, h, err))
        return change

    if status == 304 and prev and prev["content_hash"]:
        con.execute("update pages set run_id=?, fetched_at=?, status=200, error='' where url=?", (run_id, ts, url))
        return page_run("unchanged", prev["content_hash"])
    if status != 200:
        err = res["error"] or "HTTP %s" % status
        change = "gone" if status in (404, 410) else "failed"
        if prev:
            con.execute("update pages set run_id=?, fetched_at=?, status=?, error=? where url=?",
                        (run_id, ts, status, err, url))
        else:
            con.execute("insert into pages(url,final_url,status,fetched_at,run_id,error,chars,is_stub) "
                        "values(?,?,?,?,?,?,0,0)", (url, res["final_url"], status, ts, run_id, err))
        return page_run(change, None, err)
    try:
        doc = process(res, url, rules)
    except Exception as exc:
        err = "extract failed: %s: %s" % (type(exc).__name__, exc)
        doc = {"error": err}
    if doc.get("error"):
        if not prev:
            con.execute("insert into pages(url,final_url,status,content_type,fetched_at,run_id,error,chars,is_stub) "
                        "values(?,?,?,?,?,?,?,0,0)",
                        (url, res["final_url"], status, hdrs.get("Content-Type", ""), ts, run_id, doc["error"]))
        else:
            con.execute("update pages set run_id=?, fetched_at=?, error=? where url=?", (run_id, ts, doc["error"], url))
        return page_run("failed", None, doc["error"])
    h = K.content_hash(doc["text"])
    had = bool(prev and prev["content_hash"])
    change = "new" if not had else ("unchanged" if prev["content_hash"] == h else "changed")
    con.execute(
        "insert or replace into pages(url,final_url,status,content_type,title,published,fetched_at,etag,last_modified,"
        "content_hash,chars,is_stub,run_id,error,main_rule_hit) values(?,?,?,?,?,?,?,?,?,?,?,?,?,'',?)",
        (url, res["final_url"], status, hdrs.get("Content-Type", ""), doc["title"], doc["published"], ts, etag, lm, h,
         len(doc["text"]), doc["stub"], run_id, doc["main_rule_hit"]))
    if change != "unchanged":
        store_text(con, url, doc["text"])
    return page_run(change, h)


# --------------------------------------------------------------------------
def build_parser():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--db", required=True, help="corpus SQLite file (created if missing)")
    ap.add_argument("--list", action="append", metavar="FILE", help="file with one URL per line")
    ap.add_argument("--llms", action="append", metavar="URL|FILE", help="llms.txt with Markdown links")
    ap.add_argument("--sitemap", action="append", metavar="URL|FILE", help="sitemap.xml (or index)")
    ap.add_argument("--url", action="append", help="single URL (repeatable)")
    ap.add_argument("--rules", metavar="FILE", help="JSON {host: {main: XPATH, updated: XPATH|null}}: store only "
                    "the main element of HTML pages on that host (see rules/hosts.json); falls back to the whole page")
    ap.add_argument("--base", help="base URL for relative links in a local llms.txt")
    ap.add_argument("--limit", type=int, default=0, help="crawl at most N URLs (0 = all)")
    ap.add_argument("--delay", type=float, default=1.0, help="seconds between requests to one host (default 1.0)")
    ap.add_argument("--workers", type=int, default=MAX_WORKERS, help="parallel connections, max 4")
    ap.add_argument("--timeout", type=float, default=TIMEOUT)
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--force", action="store_true",
                    help="ignore stored ETag/Last-Modified and re-fetch every page (use after a converter change)")
    return ap


def main(argv=None):
    args = build_parser().parse_args(argv)
    if not (args.list or args.llms or args.sitemap or args.url):
        return K.die("give at least one of --list, --llms, --sitemap, --url")
    workers = max(1, min(MAX_WORKERS, args.workers))
    fetcher = Fetcher(delay=max(0.0, args.delay), timeout=min(args.timeout, TIMEOUT))
    t0 = time.time()
    rules = load_rules(args.rules)
    urls = expand_inputs(args, fetcher)
    if not urls:
        return K.die("no URLs found in the inputs")
    con = sqlite3.connect(args.db)
    con.executescript(SCHEMA)
    if "main_rule_hit" not in [r[1] for r in con.execute("pragma table_info(pages)")]:
        con.execute("alter table pages add column main_rule_hit integer")
    run_id = con.execute("insert into runs(started) values(?)", (now(),)).lastrowid
    con.commit()
    prev = {}
    for row in con.execute("select url, etag, last_modified, content_hash from pages"):
        prev[row[0]] = {"etag": row[1], "last_modified": row[2], "content_hash": row[3]}
    counts = {"new": 0, "changed": 0, "unchanged": 0, "failed": 0, "gone": 0}

    def work(u):
        p = prev.get(u)
        if args.force:
            p = None
        return u, fetcher.get(u, etag=p and p["etag"], last_modified=p and p["last_modified"],
                              accept="text/markdown,text/html,text/plain,application/pdf;q=0.9,*/*;q=0.5")

    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(work, u) for u in urls]
        for i, fu in enumerate(as_completed(futs), 1):
            u, res = fu.result()
            change = record(con, run_id, u, res, prev.get(u), rules)
            counts[change] += 1
            if i % 20 == 0:
                con.commit()
            if not args.quiet:
                print("%-9s %s" % (change, u))
    con.execute("update runs set finished=?, n_new=?, n_changed=?, n_unchanged=?, n_failed=? where run_id=?",
                (now(), counts["new"], counts["changed"], counts["unchanged"], counts["failed"] + counts["gone"], run_id))
    con.commit()
    stubs = con.execute("select count(*) from pages where run_id=? and is_stub=1", (run_id,)).fetchone()[0]
    con.close()
    print("run %d: %d urls, new %d, changed %d, unchanged %d, failed %d (gone %d), stubs %d, %.1fs" % (
        run_id, len(urls), counts["new"], counts["changed"], counts["unchanged"], counts["failed"] + counts["gone"],
        counts["gone"], stubs, time.time() - t0))
    return 0


if __name__ == "__main__":
    sys.exit(main())
