"""Shared helpers for research-kit tools (standard library + lxml-free).

Nothing here touches the network. HTML extraction is adapted from the
Meta-expert fetch_extract.py (copied, not imported).
"""
import hashlib
import json
import re
import sqlite3
import sys
import unicodedata
import urllib.parse
from html.parser import HTMLParser
from pathlib import Path

# --------------------------------------------------------------------------
# text normalisation
# --------------------------------------------------------------------------
_ZW = dict.fromkeys(map(ord, "​‌‍﻿"), None)


def norm_text(text):
    """NFC, unix newlines, no zero-width chars, trimmed lines, <=1 blank line."""
    text = unicodedata.normalize("NFC", text or "").translate(_ZW)
    text = text.replace("\r\n", "\n").replace("\r", "\n").replace("\xa0", " ")
    text = "\n".join(ln.rstrip() for ln in text.split("\n"))
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def flat(text):
    return " ".join((text or "").split())


def content_hash(text):
    return hashlib.sha256(flat(text).encode("utf-8")).hexdigest()


_FOLD = {
    "‘": "'", "’": "'", "‚": "'", "‛": "'", "′": "'", "´": "'", "`": "",
    "“": '"', "”": '"', "„": '"', "‟": '"', "″": '"', "«": '"', "»": '"',
    "‐": "-", "‑": "-", "‒": "-", "–": "-", "—": "-", "―": "-", "−": "-",
    "…": "...", "*": "", " ": " ",
}
_FOLD_T = {ord(k): v for k, v in _FOLD.items()}


def fold(text):
    """Aggressive normalisation for quote matching: NFC, quotes/dashes, case, spaces."""
    t = unicodedata.normalize("NFC", text or "").translate(_ZW).translate(_FOLD_T)
    return unicodedata.normalize("NFC", flat(t).lower())


def norm_url(u):
    """Comparison key for URLs: no fragment, lowercase host, no trailing slash / .md / utm_*."""
    try:
        p = urllib.parse.urlsplit((u or "").strip())
    except ValueError:
        return (u or "").strip()
    host = (p.hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    path = re.sub(r"\.(md|html?)$", "", p.path.rstrip("/"))
    q = [kv for kv in urllib.parse.parse_qsl(p.query) if not kv[0].startswith("utm_")]
    return host + path + ("?" + urllib.parse.urlencode(q) if q else "")


# --------------------------------------------------------------------------
# HTML extraction (adapted from fetch_extract.py)
# --------------------------------------------------------------------------
SKIP = {"script", "style", "noscript", "svg", "nav", "footer", "form", "iframe", "template"}
BLOCK = {"p", "li", "h1", "h2", "h3", "h4", "h5", "h6", "pre", "blockquote", "dd", "dt", "figcaption"}
CELL = {"td", "th"}
HEAD = {"h1", "h2", "h3", "h4", "h5", "h6"}


class Extractor(HTMLParser):
    def __init__(self, base=""):
        super().__init__(convert_charrefs=True)
        self.base = base
        self.skip = 0
        self.stack = []
        self.buf = []
        self.blocks = []  # (tag, text, inside_main)
        self.title = ""
        self.in_title = False
        self.published = ""
        self.links = []
        self.ld = []
        self.in_ld = False
        self.main = 0
        self.row = None  # cells of the open table row; tables become "| a | b |" lines

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "script" and a.get("type") == "application/ld+json":
            self.in_ld = True
            self.ld.append("")
        if tag in SKIP:
            self.skip += 1
            return
        if tag in ("article", "main"):
            self._flush()
            self.main += 1
        if tag == "title":
            self.in_title = True
        if tag == "meta":
            key = (a.get("property") or a.get("name") or a.get("itemprop") or "").lower()
            if key in ("article:published_time", "datepublished", "date", "og:published_time", "publish-date") \
                    and not self.published:
                self.published = (a.get("content") or "")[:25]
        if tag == "time" and a.get("datetime") and not self.published:
            self.published = a["datetime"][:25]
        if tag == "a" and a.get("href"):
            self.links.append(urllib.parse.urljoin(self.base, a["href"]))
        if tag == "tr":
            self._flush()
            self.row = []
            return
        if self.row is not None:
            if tag in CELL:
                self.buf = []
            elif tag in BLOCK or tag == "br":
                self.buf.append(" ")
            return
        if tag in BLOCK:
            self._flush()
            self.stack.append(tag)
        if tag == "br":
            self.buf.append("\n" if "pre" in self.stack else " ")

    def handle_endtag(self, tag):
        if tag == "script" and self.in_ld:
            self.in_ld = False
        if tag in SKIP:
            self.skip = max(0, self.skip - 1)
            return
        if tag == "title":
            self.in_title = False
        if tag in ("article", "main"):
            self._flush()
            self.main = max(0, self.main - 1)
        if self.row is not None:
            if tag in CELL:
                self.row.append(flat("".join(self.buf)))
                self.buf = []
            elif tag in BLOCK:
                self.buf.append(" ")
            elif tag in ("tr", "table"):
                if tag == "tr" and not self.buf == [] and flat("".join(self.buf)):
                    self.row.append(flat("".join(self.buf)))
                self.buf = []
                if any(self.row):
                    self.blocks.append(("tr", "| " + " | ".join(self.row) + " |", self.main > 0))
                self.row = None
            return
        if tag in BLOCK:
            self._flush(tag)
            if self.stack:
                self.stack.pop()

    def handle_data(self, data):
        if self.in_ld and self.ld:
            self.ld[-1] += data
            return
        if self.skip:
            return
        if self.in_title:
            self.title += data
            return
        self.buf.append(data)

    def _flush(self, tag=None):
        raw = "".join(self.buf)
        self.buf = []
        cur = tag or (self.stack[-1] if self.stack else "div")
        if cur == "pre" or "pre" in self.stack:
            text = "\n".join(ln.rstrip() for ln in raw.strip("\n").split("\n")).strip()
        else:
            text = flat(raw)
        if len(text) >= 3 or (cur in HEAD and text):
            if self.blocks and self.blocks[-1][1] == text and self.blocks[-1][0] == cur:
                return
            self.blocks.append((cur, text, self.main > 0))


def _date_from_ld(chunks):
    for chunk in chunks:
        try:
            data = json.loads(chunk)
        except Exception:
            continue
        todo = [data]
        while todo:
            item = todo.pop()
            if isinstance(item, dict):
                for key in ("datePublished", "dateModified", "uploadDate"):
                    if isinstance(item.get(key), str):
                        return item[key][:25]
                todo.extend(item.values())
            elif isinstance(item, list):
                todo.extend(item)
    return ""


def html_to_doc(html, base=""):
    """Return dict(title, published, text, links). Headings become '#'-lines."""
    ex = Extractor(base)
    try:
        ex.feed(html)
        ex._flush()
    except Exception:
        pass
    inside = [b for b in ex.blocks if b[2]]
    all_chars = sum(len(b[1]) for b in ex.blocks)
    blocks = inside if inside and sum(len(b[1]) for b in inside) >= 0.4 * all_chars else ex.blocks
    parts = []
    prev = None
    for tag, text, _m in blocks:
        if tag == "tr" and prev == "tr":
            parts[-1] += "\n" + text  # keep a table's rows together
            continue
        prev = tag
        if tag in HEAD:
            parts.append("#" * int(tag[1]) + " " + text)
        elif tag == "li":
            parts.append("- " + text)
        elif tag == "pre":
            parts.append("```\n" + text + "\n```")
        else:
            parts.append(text)
    return {
        "title": flat(ex.title)[:300],
        "published": ex.published or _date_from_ld(ex.ld) or "",
        "text": norm_text("\n\n".join(parts)),
        "links": ex.links,
    }


# --------------------------------------------------------------------------
# passage splitting
# --------------------------------------------------------------------------
_HEAD_RE = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")
_SENT_RE = re.compile(r"(?<=[.!?])\s+")


def text_blocks(text):
    """Yield ('heading', level, text) or ('block', 0, text) from markdown-ish text."""
    block, fence = [], False

    def emit():
        nonlocal block
        if block:
            yield_val = ("block", 0, "\n".join(block))
            block = []
            return yield_val
        return None

    out = []
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            fence = not fence
            block.append(line)
            continue
        if fence:
            block.append(line)
            continue
        m = _HEAD_RE.match(line)
        if m:
            b = emit()
            if b:
                out.append(b)
            out.append(("heading", len(m.group(1)), m.group(2)))
        elif not line.strip():
            b = emit()
            if b:
                out.append(b)
        else:
            block.append(line)
    b = emit()
    if b:
        out.append(b)
    return out


def _pieces(block, hi):
    """Cut one block into pieces of at most hi characters."""
    if len(block) <= hi:
        return [block]
    units = block.split("\n") if block.count("\n") >= 2 else _SENT_RE.split(block)
    out, cur = [], ""
    for u in units:
        while len(u) > hi:  # hard split on whitespace
            cut = u.rfind(" ", 0, hi)
            cut = cut if cut > hi // 2 else hi
            if cur:
                out.append(cur)
                cur = ""
            out.append(u[:cut].strip())
            u = u[cut:].strip()
        sep = "\n" if block.count("\n") >= 2 else " "
        if cur and len(cur) + len(sep) + len(u) > hi:
            out.append(cur)
            cur = u
        else:
            cur = (cur + sep + u) if cur else u
    if cur:
        out.append(cur)
    return [p for p in out if p]


def split_passages(text, lo=300, hi=900):
    """Passages of about lo..hi characters; a heading always starts a new passage.

    Returns a list of (seq, heading, text).
    """
    out, heading, cur, curlen = [], "", [], 0

    def flush():
        nonlocal cur, curlen
        if cur:
            out.append((len(out), heading, "\n\n".join(cur)))
        cur, curlen = [], 0

    for kind, _lvl, txt in text_blocks(text):
        if kind == "heading":
            flush()
            heading = txt[:200]
            continue
        for piece in _pieces(txt, hi):
            limit = hi if curlen >= lo else int(hi * 1.3)
            if cur and curlen + 2 + len(piece) > limit:
                flush()
            cur.append(piece)
            curlen += len(piece) + (2 if len(cur) > 1 else 0)
            if curlen >= hi:
                flush()
    flush()
    return out


# --------------------------------------------------------------------------
# signal boost (numbers, units, dates, versions, constraint words)
# --------------------------------------------------------------------------
_PHRASES = re.compile(
    r"\b(must|cannot|can't|can not|at least|at most|up to|no more than|limits?|default|defaults|required|requires?|"
    r"deprecated|maximum|minimum|not supported|removed|mandatory|only)\b", re.I)
_NUM = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?")
_CUR = re.compile(r"[$€£¥₫]|\b(?:USD|EUR|GBP|VND|JPY)\b")
_DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b|\b(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.? \d{1,2}\b|"
                   r"\b\d{1,2} (?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\b", re.I)
_VER = re.compile(r"\bv\d+(?:\.\d+)*\b|\b\d+\.\d+\.\d+\b", re.I)


def signal_score(text):
    s = min(len(_NUM.findall(text)), 6) * 0.5
    s += min(text.count("%"), 3)
    s += min(len(_CUR.findall(text)), 3)
    s += min(len(_DATE.findall(text)), 2)
    s += min(len(_VER.findall(text)), 2)
    s += min(len(_PHRASES.findall(text)), 4) * 1.5
    return s


def signal_boost(text):
    return min(0.75, 0.05 * signal_score(text))


# --------------------------------------------------------------------------
# numbers (for conflicts and audit)
# --------------------------------------------------------------------------
_MONTHS = {m: i + 1 for i, m in enumerate(
    "january february march april may june july august september october november december".split())}
_MONTHS["sept"] = 9
_WORDS = {w: i + 2 for i, w in enumerate(
    "two three four five six seven eight nine ten eleven twelve".split())}
_WORDS.update({"twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "hundred": 100})
_MODNAMES = ("foundations|system-model|signals|campaign-structure|bidding-budget|audiences|creative|catalog-commerce|"
             "leads-messaging|app|measurement|diagnostics|playbooks|policy-privacy|glossary|sources-changelog|"
             "learning-resources|project-runbook|case-[a-z0-9-]+|ads-manager-visual-guide")
_REFS = re.compile(
    r"\b(?:MA-?|UI\d-)?[FSTCUGR]\d+(?:-[A-Z])?\b"  # fact/source/topic/ruling ids: F12, S3, T04, R76, UI3-F1
    r"|§\s*[\d.]+"
    r"|\b(?:sections?|modules?|steps?|figures?|tables?|chapters?)\s+\d+(?:\.\d+)*"
    r"(?:\s+(?:and|or|to)\s+\d+(?:\.\d+)*|[\u2013-]\d+(?:\.\d+)*)*"
    r"|\(\s*\d+(?:\.\d+)*\s+of\s+\d+\s*\)|\b\d+(?:\.\d+)*\s+of\s+(?:module\s+)?\d{2}\b"
    r"|\b\d{2}-(?:" + _MODNAMES + r")\b(?:\.md)?"
    r"(?:\s*,\s*\d+(?:\.\d+)*(?:\s*(?:,|and|or)\s*\d+(?:\.\d+)*)*)?", re.I)  # '02-signals, 2.14 and 2.18' 
_NUMTOK = re.compile(r"(?<![\d.,])(\d+(?:,\d{3})*(?:\.\d+)*)(?:\s?(%|million|billion|thousand)|([kKmM])(?![A-Za-z]))?")


def _fmt(v):
    return "%.10g" % v


def numbers_in(text, words=False):
    """Set of canonical number strings found in text.

    1,000 = 1000 = 1k ; 10% and 10 percent both give '10' (plus '%' marker kept
    out); ISO dates give year, month, day; month names add their number.
    Dotted versions such as 1.2.3 are kept as strings.
    """
    t = unicodedata.normalize("NFC", text or "")
    t = re.sub(r"\bper\s?cent\b", "%", t, flags=re.I)
    t = _REFS.sub(" ", t)
    out = set()
    for m in _NUMTOK.finditer(t):
        raw, unit, suffix = m.group(1), m.group(2), m.group(3)
        if raw.count(".") >= 2:
            out.add(raw)
            continue
        try:
            v = float(raw.replace(",", ""))
        except ValueError:
            continue
        mult = 1
        u = (unit or "").lower() or (suffix or "").lower()
        if u in ("k", "thousand"):
            mult = 1e3
        elif u in ("m", "million"):
            mult = 1e6
        elif u == "billion":
            mult = 1e9
        out.add(_fmt(v * mult))
    low = t.lower()
    for name, n in _MONTHS.items():
        for m in re.finditer(r"\b" + name + r"\b", low):
            if re.search(r"\d", low[max(0, m.start() - 4):m.end() + 8]):
                out.add(str(n))
    if words:
        for w, n in _WORDS.items():
            if re.search(r"\b" + w + r"\b", low):
                out.add(str(n))
    return out


# --------------------------------------------------------------------------
# facts input
# --------------------------------------------------------------------------
class SourceKeyCollision(ValueError):
    """Two different URLs were given the same source key."""


def source_key(topic, file, number):
    """The key of one source: (topic, file, source number), for example ('T04', 'T04/official.md', 'S12').

    Source numbers are per FILE: every lane file starts again at S1. Keying them per topic (or per
    topic and lane) lets two files' S12 overwrite each other (this broke 6,256 Meta URLs in the first build).
    """
    return (topic or "", file or "", str(number).strip().upper())


def index_sources(rows):
    """rows: iterables of (topic, file, number, url). Returns {source_key: url}.

    Raises SourceKeyCollision if one key is given two different URLs; the same number in two
    different files is fine, because the file is part of the key.
    """
    out = {}
    for topic, file, number, url in rows:
        key = source_key(topic, file, number)
        if key in out and out[key] != url:
            raise SourceKeyCollision("source key %r maps to two URLs: %s and %s" % (key, out[key], url))
        out[key] = url
    return out


def open_ro(path):
    uri = Path(path).resolve().as_uri() + "?mode=ro"
    return sqlite3.connect(uri, uri=True)


def read_jsonl(path):
    out = []
    with open(path, encoding="utf-8") as fh:
        for n, line in enumerate(fh, 1):
            line = line.strip()
            if not line:
                continue
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise SystemExit("%s line %d: invalid JSON (%s)" % (path, n, exc))
    return out


def load_facts(facts_path=None, kb_path=None, topic=None):
    """Facts as dicts with keys topic, lane, fid, claim, note, tier, src, url."""
    rows = []
    if facts_path:
        for d in read_jsonl(facts_path):
            rows.append({
                "topic": str(d.get("topic", "") or ""), "lane": str(d.get("lane", "") or ""),
                "fid": str(d.get("fid", "") or ""),
                "claim": str(d.get("claim") or d.get("quote") or d.get("text") or ""),
                "note": str(d.get("note", "") or ""), "tier": str(d.get("tier", "") or ""),
                "src": str(d.get("src", "") or ""), "url": str(d.get("url", "") or ""),
            })
    if kb_path:
        con = open_ro(kb_path)
        for t, lane, fid, claim, tier, src, note in con.execute(
                "select topic, lane, fid, claim, tier, src, note from facts"):
            rows.append({"topic": t or "", "lane": lane or "", "fid": fid or "", "claim": claim or "",
                         "note": note or "", "tier": tier or "", "src": src or "", "url": ""})
        con.close()
    if topic:
        rows = [r for r in rows if r["topic"] == topic]
    return rows


# --------------------------------------------------------------------------
# module "Sources:" lines
# --------------------------------------------------------------------------
SOURCES_RE = re.compile(r"^\s*(?:[-*]\s+)?(?:\*\*)?Sources?:(?:\*\*)?\s*(.*)$")
_REF_TOKEN = re.compile(
    r"(?P<topic>\bT\d{2})(?:-[A-Z]\b)?"
    r"|(?P<lane>\b[a-z][a-z0-9-]*)#"
    r"|(?P<f1>(?:MA-?|UI\d-)?F)(?P<n1>\d+)(?:\s*[–—-]\s*(?:(?:MA-?|UI\d-)?F)?(?P<n2>\d+))?")


def parse_sources(text, default_topic=""):
    """Parse 'T04 official#F1-F2, F11; official-dev#F3-F7' into refs.

    Returns a list of (topic, lane_token, prefix, number) with ranges expanded
    (capped at 400 ids per range). Topic and lane persist across tokens until
    replaced, so 'T04 official#F1, F2; official-dev#F3' works; a range keeps
    the prefix of its first id.

    This is the internal database format (facts keyed by topic, lane and F number). Any topic
    mention switches the topic, even a passing one ('per T10 rulings'); see METHOD-v2.md section 9.
    Published modules use parse_local_sources and SourceMapIndex instead.
    """
    refs, topic, lane = [], default_topic, ""
    for m in _REF_TOKEN.finditer(text or ""):
        if m.group("topic"):
            topic, lane = m.group("topic"), ""
        elif m.group("lane"):
            lane = m.group("lane")
        else:
            lo = int(m.group("n1"))
            hi = int(m.group("n2")) if m.group("n2") else lo
            if hi < lo:
                lo, hi = hi, lo
            for n in range(lo, min(hi, lo + 400) + 1):
                refs.append((topic, lane, m.group("f1"), n))
    return refs


class LaneIndex:
    """Resolves (topic, lane_token, prefix, n) refs against the facts of a kb."""

    def __init__(self, fact_rows):
        self.fids = {}  # (topic, lane) -> set(fid)
        self.by_lane = {}  # lane -> set(topic)
        for r in fact_rows:
            self.fids.setdefault((r["topic"], r["lane"]), set()).add(r["fid"])
            self.by_lane.setdefault(r["lane"], set()).add(r["topic"])
        self.lanes_of_topic = {}
        for (t, l) in self.fids:
            self.lanes_of_topic.setdefault(t, set()).add(l)
        self.lines = self.numbers = self.resolved = 0  # counted by cite()
        self.missing_maps = set()  # always empty here; SourceMapIndex fills it

    def cite(self, module, sources):
        """(keys, topics) for one 'Sources:' line; module is not needed (topic and lane are on the line).

        Same interface as SourceMapIndex.cite, so tools treat both formats alike.
        """
        refs = parse_sources(sources)
        self.lines += 1
        keys = set()
        for ref in refs:
            got = self.resolve([ref])
            self.numbers += 1
            if got:
                self.resolved += 1
                keys |= got
        return keys, {r[0] for r in refs if r[0]}

    @staticmethod
    def label(module, key):
        return "%s %s#%s" % key if key[0] else "%s#%s" % (key[1], key[2])

    @staticmethod
    def _match(token, pool):
        if token in pool:
            return token
        near = sorted((l for l in pool if l.startswith(token)), key=len)
        return near[0] if near else None

    def resolve(self, refs):
        """Return the set of (topic, lane, fid) that exist.

        A lane token matches exactly, else by prefix ('changelog' -> 'changelog-official').
        With a topic, that topic is tried first, then topic '' (global lanes such as the
        changelog). Without a topic every topic is tried (can over-match).
        """
        out = set()
        for topic, token, prefix, n in refs:
            fid = "%s%d" % (prefix, n)
            for t in ([topic, ""] if topic else sorted(self.lanes_of_topic)):
                lane = self._match(token, self.lanes_of_topic.get(t, set()))
                if lane and fid in self.fids.get((t, lane), ()):
                    out.add((t, lane, fid))
                    if topic:
                        break
        return out


# Published modules (meta/, google/, tiktok/ of the public repository) cite module-local numbers:
# 'Sources: F1–F5, F10; F29'. <platform>/research/source-maps/<module>.json maps each number to
# {"fid", "url", "tier", "src"}, and the fid is a fact of <platform>/research/facts.jsonl.
_LOCAL_F = re.compile(r"(?<![\w#\-–—])F(\d+)(?:\s*[–—-]\s*F?(\d+))?(?!\d)")


def parse_local_sources(text):
    """'F1–F3, F10; F29 (AI answer); rulings (T03: ...)' -> ['F1', 'F2', 'F3', 'F10', 'F29'].

    Only module-local numbers count: text around them (rulings, notes, dates) is ignored, and old-style
    ids (official#F12, UI3-F2) are skipped. Ranges are expanded (at most 400 ids each); a range whose end
    is lower than its start counts as its first number only. Repeats are dropped, order is kept.
    """
    out = []
    for m in _LOCAL_F.finditer(text or ""):
        lo = int(m.group(1))
        hi = int(m.group(2)) if m.group(2) else lo
        if hi < lo:
            hi = lo
        out.extend("F%d" % n for n in range(lo, min(hi, lo + 400) + 1))
    return list(dict.fromkeys(out))


def load_source_map(path):
    """{'F12': {"fid", "url", "tier", "src", ...}} from one source-maps/<module>.json."""
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    return {str(k).strip().upper(): v for k, v in data.items() if isinstance(v, dict)}


def module_name(module):
    """'meta/04-bidding-budget.md' -> '04-bidding-budget'."""
    name = Path(str(module)).name
    return name[:-3] if name.endswith(".md") else name


class SourceMapIndex:
    """Resolves the 'Sources:' lines of PUBLISHED modules through each module's source map.

    Keys are (topic, lane, fid) as with LaneIndex, taken from facts.jsonl, so a tool can use either index.
    A number resolves when the module's map holds it and its fid is in the facts.
    """

    def __init__(self, fact_rows, maps_dir):
        self.keys = {r["fid"]: (r["topic"], r["lane"], r["fid"]) for r in fact_rows}
        self.maps_dir = Path(maps_dir)
        self.maps, self.reverse = {}, {}
        self.lines = self.numbers = self.resolved = 0  # counted by cite()
        self.missing_maps = set()  # modules that cite numbers but have no source map

    def source_map(self, module):
        name = module_name(module)
        if name not in self.maps:
            path = self.maps_dir / (name + ".json")
            self.maps[name] = load_source_map(path) if path.is_file() else {}
        return self.maps[name]

    def cite(self, module, sources):
        """(keys, topics) for one 'Sources:' line of this module; topics are those of the cited facts."""
        smap = self.source_map(module)
        nums = parse_local_sources(sources)
        self.lines += 1
        if nums and not smap:
            self.missing_maps.add(module_name(module))
        keys = set()
        for num in nums:
            self.numbers += 1
            key = self.keys.get((smap.get(num) or {}).get("fid"))
            if key:
                self.resolved += 1
                keys.add(key)
        return keys, {k[0] for k in keys if k[0]}

    def label(self, module, key):
        """'F23' when this module's map numbers the fact (lowest number if several), else the fact ID."""
        name = module_name(module)
        if name not in self.reverse:
            rev = {}
            for num, e in sorted(self.source_map(module).items(), key=lambda kv: (len(kv[0]), kv[0])):
                rev.setdefault(e.get("fid"), num)
            self.reverse[name] = rev
        return self.reverse[name].get(key[2]) or key[2]


def published_index(facts_path, maps_dir=None):
    """(fact rows, SourceMapIndex) for a published facts.jsonl; maps default to source-maps/ beside it."""
    maps_dir = Path(maps_dir) if maps_dir else Path(facts_path).resolve().parent / "source-maps"
    if not maps_dir.is_dir():
        raise SystemExit("no source-maps folder at %s (give --source-maps)" % maps_dir)
    facts = load_facts(facts_path=facts_path)
    return facts, SourceMapIndex(facts, maps_dir)


def resolution_counts(index):
    return index.lines, index.numbers, index.resolved


def resolution_note(index, base=(0, 0, 0)):
    """One line on how many cited numbers resolved, plus a warning when none did (wrong format or data).

    base: resolution_counts(index) taken earlier, to report only the lines cited since then.
    """
    lines, numbers, resolved = (now - was for now, was in zip(resolution_counts(index), base))
    note = "Sources numbers resolved: %d of %d (%d Sources lines)" % (resolved, numbers, lines)
    if index.missing_maps:
        note += "; modules with no source map: " + ", ".join(sorted(index.missing_maps))
    if lines and not resolved:
        note += (". WARNING: none resolved. Published modules (Sources: F1–F5) need --facts facts.jsonl with "
                 "source-maps/; internal drafts (T04 official#F12) need --kb")
    return note


def module_blocks(path, block_level=6):
    """Split a module into blocks that each end with a Sources line.

    block_level: only headings of this level or higher (fewer #) start a new block; deeper
    headings stay inside it (v2 drafts put one Sources line per ### sub-section, after its #### parts).

    Returns list of dicts: heading, heading_line, start, end (line numbers),
    lines [(lineno, text)], sources (text or None), sources_line.
    Text after the last Sources line of a section is a block with sources=None.
    """
    blocks, heading, hline, cur, sline = [], "", 0, [], 0

    def close(sources, sl):
        nonlocal cur
        if cur or sources is not None:
            blocks.append({"heading": heading, "heading_line": hline, "lines": cur, "sources": sources,
                           "sources_line": sl})
        cur = []

    fence = False
    with open(path, encoding="utf-8", errors="replace") as fh:
        for n, line in enumerate(fh, 1):
            line = line.rstrip("\n")
            if line.lstrip().startswith("```"):
                fence = not fence
            m = None if fence else _HEAD_RE.match(line)
            if m and len(m.group(1)) > block_level:
                continue
            if m:
                close(None, 0)
                heading, hline = m.group(2), n
                continue
            s = None if fence else SOURCES_RE.match(line)
            if s:
                close(s.group(1), n)
                continue
            cur.append((n, line))
    close(None, 0)
    return [b for b in blocks if b["sources"] is not None or any(t.strip() for _n, t in b["lines"])]


def die(msg, code=1):
    print("error: " + msg, file=sys.stderr)
    return code
