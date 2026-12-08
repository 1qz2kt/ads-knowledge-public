"""learning_pack, changelog_pack, check_synthesis and synth_audit on a tiny knowledge base. No network."""
import json
import os
import subprocess
import sys
import tempfile
import unittest

from helpers import FixtureServer, TOOLS, load_tool

learning_pack = load_tool("learning_pack")

MOD04 = """# 04 Bidding

### 2.1 Budgets

The daily budget cap is 250 dollars. [M]

### 2.3 Targets

A target needs 30 conversions in 30 days. [M]
"""

TOPICS = """| ID | Topic | Module |
|---|---|---|
| T01 | Bidding | 04-bidding |
"""


def run(tool, *args):
    return subprocess.run([sys.executable, "-I", os.path.join(TOOLS, tool)] + list(args), capture_output=True, text=True, timeout=60)


def make_kb(root):
    kb = os.path.join(root, "kb")
    os.makedirs(os.path.join(kb, "research", "consolidate"))
    with open(os.path.join(kb, "research", "topics.md"), "w") as fh:
        fh.write(TOPICS)
    with open(os.path.join(kb, "README.md"), "w") as fh:
        fh.write("# Knowledge base\n")
    with open(os.path.join(kb, "04-bidding.md"), "w") as fh:
        fh.write(MOD04)
    facts = [
        {"fid": "F1", "topic": "T01", "lane": "official", "tier": "M", "url": "https://example.test/a",
         "claim": "From March 2026 the daily budget cap is 250 dollars.", "kind": "change", "date": "2026-03-01"},
        {"fid": "F2", "topic": "T01", "lane": "practitioner", "tier": "P", "url": "https://example.test/b",
         "claim": "A new bid strategy launched.", "kind": "change"},
    ]
    with open(os.path.join(kb, "research", "consolidate", "all-facts.jsonl"), "w") as fh:
        fh.write("\n".join(json.dumps(f) for f in facts) + "\n")
    return kb


class LearningPackTests(unittest.TestCase):
    def test_non_http_address_is_not_allowed(self):
        self.assertFalse(learning_pack.allowed("file:///etc/hosts"))
        self.assertFalse(learning_pack.allowed("ftp://example.test/x"))

    def test_get_goes_through_the_polite_client_and_obeys_robots(self):
        srv = FixtureServer().__enter__()
        try:
            srv.put("/ok.html", "<title>Hub</title>")
            srv.put("/private/x.html", "no")
            self.assertEqual(learning_pack.get(srv.base + "/ok.html")[0], 200)
            self.assertFalse(learning_pack.allowed(srv.base + "/private/x.html"))
        finally:
            srv.__exit__()

    def test_pack_without_network(self):
        with tempfile.TemporaryDirectory() as tmp:
            kb = make_kb(tmp)
            social = os.path.join(tmp, "social")
            os.makedirs(social)
            json.dump([{"platform": "Google", "videos": [{"topic": "T01", "url": "https://www.youtube.com/watch?v=x", "title": "A video"}]}],
                      open(os.path.join(social, "notebooklm-plan.json"), "w"))
            open(os.path.join(social, "candidates-v2.jsonl"), "w").write(
                json.dumps({"url": "https://www.youtube.com/watch?v=x", "why": "demo", "author_or_outlet": "Some Channel"}) + "\n")
            out = os.path.join(tmp, "pack.md")
            r = run("learning_pack.py", "--kb", kb, "--platform", "Google", "--social", social, "--out", out, "--no-net")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("A video", open(out).read())
            self.assertEqual(json.load(open(os.path.join(tmp, "pack.json")))["platform"], "Google")


class ChangelogPackTests(unittest.TestCase):
    def test_pack_sections(self):
        with tempfile.TemporaryDirectory() as tmp:
            kb = make_kb(tmp)
            out = os.path.join(tmp, "pack.md")
            r = run("changelog_pack.py", "--kb", kb, "--today", "2026-12-06", "--out", out)
            self.assertEqual(r.returncode, 0, r.stderr)
            data = json.load(open(os.path.join(tmp, "pack.json")))
            self.assertEqual(len(data["dated"]), 1)
            self.assertEqual(data["dated"][0]["date"], "2026-03-01")
            self.assertEqual(len(data["practitioner"]), 1)


class CheckSynthesisTests(unittest.TestCase):
    def check(self, text, *extra):
        with tempfile.TemporaryDirectory() as tmp:
            kb = make_kb(tmp)
            f = os.path.join(kb, "17-draft.md")
            open(f, "w").write(text)
            return run("check_synthesis.py", "--kb", kb, "--file", f, *extra)

    def test_good_draft_passes(self):
        r = self.check("# 17\n\nCap is 250 dollars [M] ([04-bidding, 2.1](04-bidding.md)).\n")
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_missing_module_and_subsection_fail(self):
        r = self.check("# 17\n\nSee [x](09-missing.md) and [04-bidding, 9.9](04-bidding.md).\n")
        self.assertEqual(r.returncode, 1)
        self.assertIn("no module 09-missing.md", r.stdout)
        self.assertIn("no sub-section 9.9", r.stdout)

    def test_no_client_name_is_built_in_and_ban_is_applied(self):
        self.assertEqual(self.check("# 17\n\nHello world.\n").returncode, 0)
        r = self.check("# 17\n\nHello Zorgon.\n", "--ban", "Zorgon")
        self.assertEqual(r.returncode, 1)
        self.assertIn("banned word", r.stdout)

    def test_a_file_path_link_fails(self):
        r = self.check("# 17\n\nSee [notes](research/drafts/x.md) and [doc](https://example.com/a).\n")
        self.assertEqual(r.returncode, 1)
        self.assertIn("not a web or module link", r.stdout)
        self.assertEqual(r.stdout.count("not a web or module link"), 1)


class SynthAuditTests(unittest.TestCase):
    def test_flags_a_number_the_cited_section_lacks(self):
        with tempfile.TemporaryDirectory() as tmp:
            kb = make_kb(tmp)
            f = os.path.join(kb, "17-draft.md")
            open(f, "w").write(
                "# 17\n\nCap is 250 dollars [M] ([04-bidding, 2.1](04-bidding.md)).\n\n"
                "Cap is 999 dollars [M] ([04-bidding, 2.1](04-bidding.md)).\n")
            out = os.path.join(tmp, "audit")
            r = run("synth_audit.py", "--kb", kb, "--file", f, "--out-dir", out)
            self.assertEqual(r.returncode, 0, r.stderr)
            data = json.load(open(os.path.join(out, "flagged.json")))
            self.assertEqual(len(data["flagged"]), 1)
            self.assertIn("NOT-FOUND", data["flagged"][0]["missing"][0])
            self.assertEqual(data["stats"]["ok"], 1)


if __name__ == "__main__":
    unittest.main()
