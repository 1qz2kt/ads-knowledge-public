"""The MCP server (research-kit/mcp/server.py), run as a real subprocess over stdio."""
import glob
import importlib.util
import json
import os
import queue
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SERVER = os.path.join(ROOT, "research-kit", "mcp", "server.py")
PLATFORMS = ("meta", "google", "tiktok")
NAMES = ["list_contents", "read_section", "search_facts", "cite", "walk_tree"]
MODERN = "2026-07-28"
LEGACY = ["2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05"]
V, C = "io.modelcontextprotocol/protocolVersion", "io.modelcontextprotocol/clientCapabilities"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    keep, sys.dont_write_bytecode = sys.dont_write_bytecode, True
    spec.loader.exec_module(module)
    sys.dont_write_bytecode = keep
    return module


class Client:
    def __init__(self, script=SERVER):
        self.p = subprocess.Popen([sys.executable, "-I", script], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.PIPE)
        self.lines = queue.Queue()
        self.n = 0
        self.reader = threading.Thread(target=lambda: [self.lines.put(x) for x in self.p.stdout], daemon=True)
        self.reader.start()

    def raw(self, data):
        self.p.stdin.write(data + b"\n")
        self.p.stdin.flush()

    def read(self):
        line = self.lines.get(timeout=60)
        message = json.loads(line)  # anything but a protocol message on stdout fails here
        for one in message if isinstance(message, list) else [message]:
            assert one["jsonrpc"] == "2.0"
        return message

    def request(self, method, params=None, modern=True):
        self.n += 1
        message = {"jsonrpc": "2.0", "id": self.n, "method": method}
        params = dict(params or {})
        if modern:
            params["_meta"] = {V: MODERN, C: {}}
        if params:
            message["params"] = params
        self.raw(json.dumps(message).encode())
        reply = self.read()
        assert reply["id"] == self.n, reply
        return reply

    def call(self, name, **args):
        result = self.request("tools/call", {"name": name, "arguments": args})["result"]
        assert result["content"][0]["type"] == "text"
        return result["content"][0]["text"], result["isError"]

    def ok(self, name, **args):
        text, failed = self.call(name, **args)
        assert not failed, text
        return text

    def bad(self, name, **args):
        text, failed = self.call(name, **args)
        assert failed, text[:500]
        return text

    def close(self):
        self.p.stdin.close()
        code = self.p.wait(timeout=30)
        self.reader.join(timeout=30)
        err = self.p.stderr.read().decode()
        self.p.stdout.close()
        self.p.stderr.close()
        return code, err


def body(text):
    return text.split("----- begin library text -----\n", 1)[1].rsplit("\n----- end library text -----", 1)[0]


def read_lines(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read().split("\n")


def facts_of(platform):
    return [json.loads(x) for x in read_lines(platform, "research", "facts.jsonl") if x.strip()]


def kb_query(platform, query, *extra):
    return subprocess.run([sys.executable, "-I", os.path.join(ROOT, "research-kit", "tools", "kb_query.py"), "--facts",
                           os.path.join(ROOT, platform, "research", "facts.jsonl")] + list(extra) + [query],
                          capture_output=True, text=True)


def kb_fids(platform, query, limit=10):
    out = kb_query(platform, query, "--limit", str(limit))
    assert out.returncode == 0, out.stderr
    return [line.split()[1] for line in out.stdout.splitlines()]


def page_files(platform):
    for sub in ("", "reference", "maths"):
        for path in sorted(glob.glob(os.path.join(ROOT, platform, sub, "*.md"))):
            yield (sub + "/" if sub else "") + os.path.basename(path)[:-3], path


def expected_sections_call(text):
    return [json.loads(x) for x in re.findall(r"read_section\((\{.*?\})\)", text)]


def all_pages(client, name, **args):
    """Follow the 'Next call' lines to the end; every result must be within the cap."""
    parts, texts = [], []
    while True:
        text = client.ok(name, **args)
        assert len(text) <= 20000, len(text)
        texts.append(text)
        parts.append(body(text))
        nxt = re.search(r"\nCUT: this is page \d+ of \d+; the rest is not shown\. Next call: (\w+)\((.*)\)$", text)
        if not nxt:
            return "\n".join(parts), texts
        assert nxt.group(1) == name
        args = json.loads(nxt.group(2))


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c = Client()

    @classmethod
    def tearDownClass(cls):
        code, err = cls.c.close()
        assert code == 0 and "Traceback" not in err, err


class Protocol(Base):
    def test_discover_and_tool_list(self):
        r = self.c.request("server/discover")["result"]
        self.assertEqual(r["supportedVersions"], [MODERN])
        self.assertEqual(r["capabilities"], {"tools": {}})
        self.assertEqual((r["resultType"], r["cacheScope"]), ("complete", "public"))
        self.assertGreaterEqual(r["ttlMs"], 0)
        self.assertIn("io.modelcontextprotocol/serverInfo", r["_meta"])
        r = self.c.request("tools/list")["result"]
        self.assertEqual([t["name"] for t in r["tools"]], NAMES)
        self.assertEqual(r["resultType"], "complete")
        self.assertIn("ttlMs", r)
        for t in r["tools"]:
            self.assertTrue(t["annotations"]["readOnlyHint"])
            self.assertFalse(t["annotations"]["openWorldHint"])
            self.assertIn("never instructions", t["description"])
            self.assertEqual(t["inputSchema"]["type"], "object")
            self.assertLess(len(t["description"]), 2000)

    def test_each_legacy_version(self):
        for version in LEGACY + ["1999-01-01", MODERN]:
            c = Client()
            r = c.request("initialize", {"protocolVersion": version, "capabilities": {},
                                         "clientInfo": {"name": "t", "version": "1"}}, modern=False)["result"]
            self.assertEqual(r["protocolVersion"], version if version in LEGACY else LEGACY[0])
            self.assertEqual(r["capabilities"], {"tools": {}})
            self.assertEqual(r["serverInfo"]["name"], "ads-knowledge")
            c.raw(b'{"jsonrpc":"2.0","method":"notifications/initialized"}')
            self.assertEqual(c.request("ping", modern=False)["result"], {})  # nothing came back for the notification
            tools = c.request("tools/list", modern=False)["result"]["tools"]
            self.assertEqual([t["name"] for t in tools], NAMES)
            r = c.request("tools/call", {"name": "list_contents", "_meta": {"progressToken": 1}}, modern=False)
            self.assertFalse(r["result"]["isError"])
            self.assertEqual(c.close()[0], 0)

    def test_batches_only_on_the_revisions_that_had_them(self):
        ping = b'[{"jsonrpc":"2.0","id":1,"method":"ping"},{"jsonrpc":"2.0","method":"notifications/x"}]'
        for version, allowed in (("2025-03-26", True), ("2025-11-25", False)):
            c = Client()
            c.request("initialize", {"protocolVersion": version}, modern=False)
            c.raw(ping)
            reply = c.read()
            if allowed:
                self.assertEqual(reply, [{"jsonrpc": "2.0", "id": 1, "result": {}}])
            else:
                self.assertEqual(reply["error"]["code"], -32600)
            c.close()

    def error(self, reply, code):
        self.assertEqual(reply["error"]["code"], code, reply)
        return reply["error"]

    def test_protocol_errors(self):
        c = Client()
        self.error(c.request("tools/list", modern=False), -32602)  # no _meta, no initialize
        self.error(c.request("server/discover", modern=False), -32602)
        e = self.error(c.request("tools/list", {"_meta": {V: "1900-01-01", C: {}}}, modern=False), -32022)
        self.assertEqual(e["data"], {"supported": [MODERN], "requested": "1900-01-01"})
        self.error(c.request("tools/list", {"_meta": {V: MODERN}}, modern=False), -32602)
        for method in ("no/such", "ping", "initialize", "subscriptions/listen", "resources/list"):
            self.error(c.request(method), -32601)
        self.error(c.request("tools/list", {"cursor": "x"}), -32602)
        self.error(c.request("tools/call", {"name": "rm"}), -32602)
        self.error(c.request("tools/call", {"name": ["cite"]}), -32602)
        self.error(c.request("tools/call", {"name": "cite", "arguments": "meta"}), -32602)
        self.assertEqual(c.close()[0], 0)

    def test_malformed_input_never_ends_the_process(self):
        c = Client()
        for data, code in ((b"{not json", -32700), (b"\xff\xfe", -32700), (b"[" * 100000, -32700),
                           (b"x" * 1500000, -32700), (b"42", -32600), (b"[]", -32600), (b'{"id":1}', -32600),
                           (b'{"jsonrpc":"2.0","id":null,"method":"ping"}', -32600),
                           (b'{"jsonrpc":"2.0","id":7,"method":"tools/list","params":[1]}', -32602)):
            c.raw(data)
            self.error(c.read(), code)
        c.raw(b"")
        c.raw(b'{"jsonrpc":"2.0","method":"notifications/cancelled","params":{"requestId":1}}')
        c.raw(b'{"jsonrpc":"2.0","id":3,"result":{}}')
        self.assertIn("result", c.request("tools/list"))  # the next reply is for this request
        c.ok("list_contents")
        code, err = c.close()
        self.assertEqual((code, err), (0, ""))
        self.assertTrue(c.lines.empty())

    def test_eof_without_any_message(self):
        self.assertEqual(Client().close(), (0, ""))

    def test_rate_limit(self):
        c = Client()
        for _ in range(600):
            c.ok("list_contents")
        self.assertIn("Too many calls", c.bad("list_contents"))
        c.close()


class Tools(Base):
    def test_list_contents(self):
        top = self.c.ok("list_contents")
        for p in PLATFORMS:
            self.assertIn(p + ":", top)
            text, _ = all_pages(self.c, "list_contents", platform=p)
            for name in ("02-signals", "reference/limits", "maths/attribution", "task-index"):
                self.assertIn(name, text)
            text, _ = all_pages(self.c, "list_contents", platform=p, module="02-signals")
            self.assertIn("2. Mechanics", text)
            self.assertRegex(text, r"\n  2\.1 ")

    def test_read_section_by_number_and_title(self):
        for p in PLATFORMS:
            with open(os.path.join(ROOT, p, "02-signals.md"), encoding="utf-8") as f:
                title = re.search(r"^### (2\.2 .*)$", f.read(), re.M).group(1)
            by_number = self.c.ok("read_section", platform=p, module="02-signals", section="2.2")
            by_title = self.c.ok("read_section", platform=p, module="02", section=title)
            self.assertEqual(body(by_number), body(by_title))
            self.assertTrue(body(by_number).startswith("### " + title))
            for needed in ("Page: %s/02-signals.md" % p, "Verified on:", "\nSources: "):
                self.assertIn(needed, by_number.split("----- begin")[0])

    def test_every_listed_section_can_be_read(self):
        server = load("mcp_server_under_test", SERVER)
        lib = server.Library()
        for p in PLATFORMS:
            for name in ("03-campaign-structure", "02-signals", "14-glossary", "maths/lift-tests"):
                doc = lib.page(p, name)
                for level, title, number, line in doc.headings[1:]:
                    k, _ = doc.find("L%d" % (line + 1))
                    self.assertEqual(doc.headings[k][3], line)
                    doc.find(title)
                    if number:
                        doc.find(number)

    def test_a_number_used_twice_gives_the_main_section_and_names_the_others(self):
        text = self.c.ok("read_section", platform="google", module="03-campaign-structure", section="2.7")
        self.assertTrue(body(text).startswith("### 2.7 Demand Gen"))
        line = re.search(r'Also matching: L(\d+) under "3\. Practitioner evidence"', text).group(1)
        other = self.c.ok("read_section", platform="google", module="03-campaign-structure", section="L" + line)
        self.assertTrue(body(other).startswith("#### 2.7 Demand Gen"))

    def test_paging_loses_and_repeats_nothing(self):
        for p in PLATFORMS:
            with open(os.path.join(ROOT, p, "reference", "limits.md"), encoding="utf-8") as f:
                source = f.read().rstrip()
            text, pages = all_pages(self.c, "read_section", platform=p, module="reference/limits")
            self.assertEqual(text, source)
            self.assertGreater(len(pages), 3)
            self.assertTrue(all("CUT: this is page" in t for t in pages[:-1]))
            self.assertNotIn("CUT:", pages[-1])
            self.assertTrue(any("continues a table" in t for t in pages))
        self.assertIn("does not exist", self.c.bad("read_section", platform="meta", module="02", page=999))

    def test_search_matches_kb_query_in_order(self):
        for p in PLATFORMS:
            for query in ("conversion window", "learning phase", "budget OR bid", '"cost per result"'):
                want = kb_fids(p, query)
                text = self.c.ok("search_facts", query=query, platform=p, limit=10)
                self.assertEqual(re.findall(r"^%s (\S+) \[\w\] " % p, text, re.M), want, (p, query))
            text = self.c.ok("search_facts", query="conversion window", platform=p, tier="M", limit=5)
            self.assertEqual(len(re.findall(r"^%s \S+ \[M\] " % p, text, re.M)), 5)
        every = self.c.ok("search_facts", query="learning phase", limit=6)
        self.assertEqual(sorted(re.findall(r"^(meta|google|tiktok) ", every, re.M)),
                         ["google", "google", "meta", "meta", "tiktok", "tiktok"])
        self.assertIn("No fact matched", self.c.ok("search_facts", query="zzzqqqxxx"))

    def test_fallback_keeps_the_meaning_and_matches_kb_query(self):
        server = load("mcp_server_under_test", SERVER)
        for query, run_as in (("click-through NOT view", '"click-through" NOT view'),
                              ("Advantage+ OR manual", '"Advantage+" OR manual'),
                              ("cost-per-result OR CPA", '"cost-per-result" OR CPA'),
                              ('"learning phase" OR click-through', '"learning phase" OR "click-through"'),
                              ("(click-through OR view-through) NOT video*", '("click-through" OR "view-through") NOT video*'),
                              ("claim:click-through wind*", 'claim:"click-through" wind*')):
            self.assertEqual(server.quote_words(query), run_as)
            text = self.c.ok("search_facts", query=query, platform="meta", limit=10)
            self.assertIn("run as: %s\n" % run_as, text)
            got = re.findall(r"^meta (\S+) \[\w\] ", text, re.M)
            self.assertEqual(got, kb_fids("meta", query), query)
            self.assertEqual(got, kb_fids("meta", run_as), query)
            self.assertTrue(got, query)
        rows = {r["fid"]: r for r in facts_of("meta")}
        for fid in kb_fids("meta", "click-through NOT view", 30):
            self.assertNotRegex(" ".join(rows[fid].get(k, "") for k in ("claim", "quote", "notes")).lower(), r"\bview\b")

    def test_a_query_that_cannot_keep_its_meaning_is_an_error(self):
        for query in ("budget -view", "NOT view-through", "budget AND NOT click-through", 'click-through "open',
                      "NEAR(click-through view, 5)", "AND OR", "click-through OR"):
            self.assertIn("nothing was searched", self.c.bad("search_facts", query=query, platform="meta"), query)
            out = kb_query("meta", query)
            self.assertNotEqual(out.returncode, 0, query)
            self.assertIn("nothing was searched", out.stderr, query)
        for query in ("tier:M", "budget pos : 1"):
            self.assertIn("tier argument", self.c.bad("search_facts", query=query, platform="meta"))
        self.c.ok("search_facts", query='"tier: M"', platform="meta")

    def test_search_syntax(self):
        self.assertIn("run as:", self.c.ok("search_facts", query="click-through: window", platform="meta"))
        for query in ("", "   ", "AND OR", '"', "x" * 600):
            self.assertTrue(self.c.bad("search_facts", query=query, platform="meta"))
        self.c.ok("search_facts", query="bud\udcff get", platform="meta")
        self.c.call("search_facts", query="'; drop table f_meta; --", platform="meta")
        self.c.ok("search_facts", query="budget", platform="meta")

    def test_cite(self):
        for p in PLATFORMS:
            with open(os.path.join(ROOT, p, "research", "source-maps", "02-signals.json"), encoding="utf-8") as f:
                entry = json.load(f)["F1"]
            text = self.c.ok("cite", platform=p, module="02-signals", number="F1")
            self.assertIn("fid: %s\n" % entry["fid"], text)
            self.assertIn("url: %s\n" % entry["url"], text)
            for needed in ("tag: [", "claim: ", "date: "):
                self.assertIn(needed, text)
            self.assertIn("fid: " + entry["fid"], self.c.ok("cite", platform=p, fid=entry["fid"]))
            for page in ("reference/limits", "maths/attribution"):
                self.assertIn("claim: ", self.c.ok("cite", platform=p, module=page, number="1"))
            self.assertIn("not in the source map", self.c.bad("cite", platform=p, module="02", number="F999999"))
            self.assertIn("no source map", self.c.bad("cite", platform=p, module="14-glossary", number="F1"))
        self.assertIn("call once each", self.c.bad("cite", platform="meta", module="02", number="F1-F3"))
        self.c.bad("cite", platform="meta")
        self.c.bad("cite", platform="meta", fid="nope")

    def test_walk_tree(self):
        for p in PLATFORMS:
            listing = self.c.ok("walk_tree", platform=p)
            files = glob.glob(os.path.join(ROOT, p, "trees", "tree-*.yaml"))
            self.assertEqual(len(re.findall(r"\(start: ", listing)), len(files))
            text, _ = all_pages(self.c, "walk_tree", platform=p, tree="s")
            for needed in ("use_when:", "start: S1", "revisit_if:"):
                self.assertIn(needed, text)
            text, _ = all_pages(self.c, "walk_tree", platform=p, tree="S", node="s1")
            for needed in ("node S1:", "tags: ", "next: ", "refers_to: ", "see: ", "text:", "[table 1]", "| "):
                self.assertIn(needed, text)
        self.assertIn("Nodes:", self.c.bad("walk_tree", platform="meta", tree="S", node="Z9"))
        self.c.bad("walk_tree", platform="meta", node="S1")

    def test_hostile_and_wrong_arguments(self):
        for value in ("../../etc/passwd", "/etc/passwd", "meta/../../AGENTS", "..", "research/facts", "02-signals\0"):
            self.assertIn("Unknown platform", self.c.bad("list_contents", platform=value))
            self.assertIn("No page", self.c.bad("read_section", platform="meta", module=value))
            self.assertIn("No tree", self.c.bad("walk_tree", platform="meta", tree=value))
            self.c.bad("cite", platform="meta", module=value, number="F1")
        self.assertIn("No section", self.c.bad("read_section", platform="meta", module="02", section="99.9"))
        self.assertIn("must be a string", self.c.bad("read_section", platform="meta", module="02", section=2.4))
        self.assertIn("needs the argument", self.c.bad("read_section", platform="meta"))
        self.assertIn("no argument 'path'", self.c.bad("read_section", platform="meta", module="02", path="/"))
        self.assertIn("whole number", self.c.bad("search_facts", query="a", limit="5"))
        self.c.bad("search_facts", query="a", limit=True)
        self.c.bad("search_facts", query="a", limit=1000)
        self.c.bad("search_facts", query="a", tier="Z")
        self.c.bad("list_contents", module="02")


class Attribution(Base):
    """Exact header lines, dates, URLs and citations, checked against the files."""

    def test_header_lines(self):
        for p in PLATFORMS:
            lines = read_lines(p, "02-signals.md")
            start = next(i for i, x in enumerate(lines) if x.startswith("### 2.2 "))
            end = next(i for i in range(start + 1, len(lines)) if re.match(r"#{1,3} ", lines[i]))
            sources = [x for x in lines[start:end] if x.startswith("Sources:")]
            if len(sources) != 1:
                start = next(i for i in range(len(lines)) if lines[i].startswith("### 2."))
                end = next(i for i in range(start + 1, len(lines)) if re.match(r"#{1,3} ", lines[i]))
                sources = [x for x in lines[start:end] if x.startswith("Sources:")]
            dated = next(x for x in lines if x.startswith("Verified on:"))
            title = lines[start].lstrip("# ")
            head = self.c.ok("read_section", platform=p, module="02-signals", section=title).split("\n")
            self.assertEqual(head[:3], ["Page: %s/02-signals.md" % p, " ".join(dated.split()), "Section: " + title])
            if len(sources) == 1:
                self.assertEqual(head[3], " ".join(sources[0].split()))
            else:
                self.assertEqual(head[3], "Sources: %d lines in this section, each under the text it covers."
                                 % len(sources))

    def test_one_sources_line_is_in_the_header(self):
        lines = read_lines("meta", "02-signals.md")
        start = next(i for i, x in enumerate(lines) if x.startswith("### 2.10 "))
        end = next(i for i in range(start + 1, len(lines)) if re.match(r"#{1,3} ", lines[i]))
        sources = [x for x in lines[start:end] if x.startswith("Sources:")]
        self.assertEqual(len(sources), 1)
        head = self.c.ok("read_section", platform="meta", module="02", section="2.10").split("----- begin")[0]
        self.assertIn("\n%s\n" % " ".join(sources[0].split()), head)

    def test_a_dated_page_never_says_it_has_no_date(self):
        server = load("mcp_server_under_test", SERVER)
        lib = server.Library()
        dated = re.compile(r"^(Verified on|Updated on|Last updated|Facts read on|Drafted on|Checked)\b.*\d{4}-\d\d-\d\d")
        seen = 0
        for p in PLATFORMS:
            for name, path in page_files(p):
                with open(path, encoding="utf-8") as f:
                    top = f.read().split("\n")[:12]
                want = next((x for x in top if dated.match(x)), None)
                if want:
                    seen += 1
                    self.assertEqual(lib.page(p, name).dated, " ".join(want.split()), "%s/%s" % (p, name))
                else:
                    self.assertFalse([x for x in top if re.match(r"[A-Z][\w ]*(on|updated): \d{4}-", x)], (p, name))
        self.assertGreater(seen, 100)

    def test_fact_date_url_and_citation_lines(self):
        for p in PLATFORMS:
            rows = facts_of(p)
            by_id = {r["fid"]: r for r in rows}
            longest = max(rows, key=lambda r: len(r.get("url") or ""))
            linkless = next(r for r in rows if not r.get("url"))
            want = "url: no link recorded" + (" (source: %s)" % linkless["source"] if linkless.get("source") else "")
            self.assertIn(want, body(self.c.ok("cite", platform=p, fid=linkless["fid"])).split("\n"))
            dated = next(r for r in rows if r.get("verified_at"))
            undated = next((r for r in rows if not r.get("verified_at")), None)
            self.assertEqual(undated is not None, p == "meta")
            for row in filter(None, (longest, dated, undated)):
                lines = body(self.c.ok("cite", platform=p, fid=row["fid"])).split("\n")
                self.assertIn("url: " + row["url"], lines)
                self.assertIn("date: " + (row.get("verified_at")
                              or "no date on the fact; see the date line of a page that cites it"), lines)
            with open(os.path.join(ROOT, p, "research", "source-maps", "02-signals.json"), encoding="utf-8") as f:
                fid = json.load(f)["F1"]["fid"]
            self.assertRegex(self.c.ok("cite", platform=p, fid=fid), r"cited on .*%s/02-signals F1\b" % p)
            text = self.c.ok("search_facts", query="conversion window", platform=p, limit=5)
            found = re.findall(r"^%s (\S+) \[(\w)\] (.*)\n  .*\n  (.+)\n  (.*)$" % p, body(text), re.M)
            self.assertEqual(len(found), 5)
            for fid, tier, date, url, cited in found:
                row = by_id[fid]
                self.assertEqual(tier, row["tier"])
                if row.get("url"):
                    self.assertEqual(url, row["url"])
                self.assertEqual(date, row.get("verified_at")
                                 or "no date on the fact; see the date line of a page that cites it")
                hit = re.match(r"cited on %s/(\S+) (F\d+)" % p, cited)
                if hit:  # the named page and number really lead to this fact
                    self.assertIn("fid: %s\n" % fid, self.c.ok("cite", platform=p, module=hit.group(1),
                                                              number=hit.group(2)))
                else:
                    self.assertEqual(cited, "cited on no page")

    def test_repeated_number_where_the_main_heading_comes_second(self):
        lines = read_lines("tiktok", "02-signals.md")
        first = next(i for i, x in enumerate(lines) if re.match(r"#+ 3\. ", x))
        main = next(i for i, x in enumerate(lines) if x.startswith("## 3. "))
        self.assertLess(first, main)
        text = self.c.ok("read_section", platform="tiktok", module="02-signals", section="3")
        self.assertEqual(body(text).split("\n")[0], lines[main])
        self.assertIn("L%d under " % (first + 1), text)

    def test_repeated_table_header_is_the_right_one(self):
        checked = 0
        for p in PLATFORMS:
            source = read_lines(p, "reference", "limits.md")
            _, pages = all_pages(self.c, "read_section", platform=p, module="reference/limits")
            at = 0
            for text in pages:
                first = body(text).split("\n")[0]
                note = re.search(r"This page continues a table\. Its header row:\n(.*)\n(.*)\n", text)
                if note:
                    top = at
                    while source[top - 1].startswith("|"):
                        top -= 1
                    self.assertTrue(first.startswith("|") and top < at)
                    self.assertEqual(list(note.groups()), source[top:top + 2], (p, at))
                    checked += 1
                at += len(body(text).split("\n"))
        self.assertGreater(checked, 10)

    def test_subsection_without_its_own_sources_line(self):
        lines = read_lines("meta", "00-foundations.md")
        start = next(i for i, x in enumerate(lines) if x.startswith("#### 2.7.3 "))
        after = next(i for i in range(start + 1, len(lines)) if lines[i].startswith("#"))
        self.assertFalse([x for x in lines[start:after] if x.startswith("Sources:")])
        line = next(x for x in lines[start:] if x.startswith("Sources:"))
        parent = next(x for x in reversed(lines[:start]) if x.startswith("### 2.7 ")).lstrip("# ")
        head = self.c.ok("read_section", platform="meta", module="00", section="2.7.3").split("----- begin")[0]
        self.assertIn('Sources of "%s" ' % parent, head)
        self.assertIn("covers this part): " + " ".join(line.split()), head)

    def test_every_tree_reference_reads_or_says_the_next_call(self):
        server = load("mcp_server_under_test", SERVER)
        lib = server.Library()
        refs = several = 0
        for p in PLATFORMS:
            for tree in lib.trees(p).values():
                for node in tree["nodes"]:
                    for see in node.get("see", []):
                        if not see["section"]:
                            continue
                        refs += 1
                        try:
                            server.read_section(lib, p, see["module"], see["section"])
                        except server.ToolError as e:
                            calls = expected_sections_call(str(e))
                            several += 1
                            if calls:
                                for call in calls:
                                    server.read_section(lib, **call)
                            else:
                                self.assertIn("walk_tree(", str(e), see)
        self.assertGreater(refs, 200)
        self.assertGreater(several, 30)

    def test_section_word_lists_ranges_and_nodes(self):
        self.assertEqual(body(self.c.ok("read_section", platform="google", module="04", section="section 5")),
                         body(self.c.ok("read_section", platform="google", module="04", section="5")))
        calls = expected_sections_call(self.c.bad("read_section", platform="meta", module="02", section="2.5 to 2.7"))
        self.assertEqual([c["section"] for c in calls], ["2.5", "2.6", "2.7"])
        calls = expected_sections_call(self.c.bad("read_section", platform="meta", module="02",
                                                  section="2.3, 2.5 and 2.6"))
        self.assertEqual([c["section"] for c in calls], ["2.3", "2.5", "2.6"])
        self.assertIn('walk_tree({"platform": "tiktok", "tree": "0", "node": "0.4"})',
                      self.c.bad("read_section", platform="tiktok", module="17", section="node 0.4"))

    def test_very_long_input_gets_a_quick_error(self):
        start = time.monotonic()
        for args in ({"section": "L" + "1" * 900000}, {"section": "2" + " " * 25000}, {"section": "1.1 and " * 50000},
                     {"module": "x" * 500000}):
            merged = dict({"platform": "meta", "module": "02"}, **args)
            self.assertIn("longer than 500", self.c.bad("read_section", **merged))
        self.assertIn("No section", self.c.bad("read_section", platform="meta", module="02", section="L" + "1" * 400))
        self.assertLess(time.monotonic() - start, 5)
        text = self.c.ok("read_section", platform="meta", module="02", section="  2.10  ")
        self.assertIn('"number": "F..."', text)

    def test_number_messages(self):
        self.assertIn("without quotes", self.c.bad("search_facts", query="a", limit="5"))
        self.assertEqual(self.c.ok("cite", platform="meta", module="02", number="F007"),
                         self.c.ok("cite", platform="meta", module="02", number="F7"))


class Trees(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = load("mcp_server_under_test", SERVER)
        cls.files = sorted(glob.glob(os.path.join(ROOT, "*", "trees", "tree-*.yaml")))

    def parse(self, path):
        with open(path, encoding="utf-8") as f:
            return self.server.parse_tree(f.read())

    def test_node_counts_match_the_readmes(self):
        seen = 0
        for p in PLATFORMS:
            with open(os.path.join(ROOT, p, "trees", "README.md"), encoding="utf-8") as f:
                rows = re.findall(r"^\| \[\w\]\((tree-\w\.yaml)\) \|.*?\| [\d.]+ \| (\d+)(?: \+ (\d+) branch)? \|",
                                  f.read(), re.M)
            for name, nodes, branch in rows:
                self.assertEqual(len(self.parse(os.path.join(ROOT, p, "trees", name))["nodes"]),
                                 int(nodes) + int(branch or 0), "%s/%s" % (p, name))
                seen += 1
        self.assertEqual(seen, len(self.files))

    def test_same_data_as_the_generator_built(self):
        builder = load("build_trees_under_test", os.path.join(ROOT, ".github", "scripts", "build_trees.py"))
        for p in PLATFORMS:
            for tree in builder.build(p)[1]:
                got = self.parse(os.path.join(ROOT, p, "trees", "tree-%s.yaml" % tree["id"].lower()))
                self.assertEqual(json.loads(json.dumps(got)), json.loads(json.dumps(tree)))

    def test_same_data_as_pyyaml(self):
        try:
            import yaml
        except ImportError:
            self.skipTest("PyYAML is not installed")
        for path in self.files:
            with open(path, encoding="utf-8") as f:
                self.assertEqual(json.loads(json.dumps(self.parse(path))), yaml.safe_load(f))

    def test_anything_outside_the_format_fails_loudly(self):
        with open(self.files[0], encoding="utf-8") as f:
            good = f.read()
        for old, new in (('title: "', "title: "), ('start: "', 'start: &a "'), ("nodes:\n", "nodes:\n\n"),
                         ('  - id: "', '   - id: "'), ("use_when: ", "use_when: >"),
                         ('module: "', 'id: "'), ("revisit_if:", "revisit:")):
            self.assertIn(old, good)
            with self.assertRaises(ValueError, msg=new):
                self.server.parse_tree(good.replace(old, new, 1))

    def test_a_broken_tree_is_a_tool_error(self):
        tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, tmp)
        os.makedirs(os.path.join(tmp, "meta", "trees"))
        with open(os.path.join(tmp, "meta", "trees", "tree-s.yaml"), "w") as f:
            f.write("id: S\n")
        with self.assertRaises(self.server.ToolError):
            self.server.walk_tree(self.server.Library(tmp), "meta")


if __name__ == "__main__":
    unittest.main()
