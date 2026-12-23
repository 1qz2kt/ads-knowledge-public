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

    def test_search_matches_kb_query(self):
        for p in PLATFORMS:
            out = subprocess.run([sys.executable, "-I", os.path.join(ROOT, "research-kit", "tools", "kb_query.py"),
                                  "--facts", os.path.join(ROOT, p, "research", "facts.jsonl"), "--tier", "M",
                                  "--limit", "5", "conversion window"], capture_output=True, text=True,
                                 check=True).stdout
            want = [line.split()[1] for line in out.splitlines()]
            text = self.c.ok("search_facts", query="conversion window", platform=p, tier="M", limit=5)
            got = re.findall(r"^%s (\S+) \[M\] " % p, text, re.M)
            self.assertEqual(sorted(got), sorted(want))
            self.assertEqual(len(got), 5)
            self.assertIn("https://", text)
        every = self.c.ok("search_facts", query="learning phase", limit=6)
        self.assertEqual(sorted(re.findall(r"^(meta|google|tiktok) ", every, re.M)),
                         ["google", "google", "meta", "meta", "tiktok", "tiktok"])
        self.assertIn("No fact matched", self.c.ok("search_facts", query="zzzqqqxxx"))

    def test_search_syntax(self):
        self.assertIn("run as:", self.c.ok("search_facts", query="click-through: window", platform="meta"))
        for query in ("", "   ", "AND OR", '"', "x" * 600):
            self.assertTrue(self.c.bad("search_facts", query=query, platform="meta"))
        self.c.ok("search_facts", query="bud\udcff get", platform="meta")
        self.c.ok("search_facts", query="'; drop table f_meta; --", platform="meta")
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
