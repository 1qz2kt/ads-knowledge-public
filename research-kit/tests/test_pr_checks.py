"""pr_checks.py quotation check: a short quoted phrase followed later by another quote must not be read as one long quote."""
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "..", "..", ".github", "scripts", "pr_checks.py")
spec = importlib.util.spec_from_file_location("pr_checks_under_test", PATH)
pc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pc)

# The text between the two quoted phrases (more than 15 words) is not a quotation; the old pattern read it as one.
SHORT_THEN_QUOTE = ('Meta says "Learning limited" appears when the budget is too small to reach the number of results that '
                    'the system needs in a week, and that "enough opportunity to learn about each ad" matters.')
LONG = 'Meta says "' + " ".join(f"w{i}" for i in range(16)) + '" in full.'
OLD_QUOTE = __import__("re").compile(r"[\"“]([^\"“”]{20,}?)[\"”]")


def spans(rx, line):
    return [m.group(1) for m in rx.finditer(line)]


class QuoteTest(unittest.TestCase):
    def test_old_pattern_misreads_text_between_two_quotes(self):
        long_ones = [s for s in spans(OLD_QUOTE, SHORT_THEN_QUOTE) if len(s.split()) > 15]
        self.assertEqual(len(long_ones), 1)  # the false positive: the text between the quotes

    def test_new_pattern_reads_only_real_quotes(self):
        got = spans(pc.QUOTE, SHORT_THEN_QUOTE)
        self.assertEqual(got, ["Learning limited", "enough opportunity to learn about each ad"])
        self.assertFalse([s for s in got if len(s.split()) > 15])

    def test_a_real_long_quote_is_still_found(self):
        got = [s for s in spans(pc.QUOTE, LONG) if len(s.split()) > 15]
        self.assertEqual(len(got), 1)

    def test_check_quotes_reports_only_the_long_one(self):
        pc.fails.clear()
        pc.check_quotes("meta/x.md", [(1, SHORT_THEN_QUOTE), (2, LONG)])
        self.assertEqual(len(pc.fails), 1)
        self.assertIn("meta/x.md:2", pc.fails[0])
        pc.fails.clear()


PASSING = 'import sys\nsys.exit(0 if "--check" in sys.argv else 2)\n'
FAILING = 'import sys\nprint("number 3.14 differs from the script")\nsys.exit(1)\n'


class MathsExamplesTest(unittest.TestCase):
    """Every <platform>/maths/examples/*.py is run with --check; a failing script blocks."""

    def setUp(self):
        pc.fails.clear()
        self.tmp = tempfile.TemporaryDirectory()
        self.folder = os.path.join(self.tmp.name, "meta", "maths", "examples")
        os.makedirs(self.folder)

    def tearDown(self):
        pc.fails.clear()
        self.tmp.cleanup()

    def add(self, name, text):
        with open(os.path.join(self.folder, name), "w", encoding="utf-8") as fh:
            fh.write(text)

    def test_passing_scripts_do_not_block(self):
        self.add("a.py", PASSING)
        self.add("b.py", PASSING)
        pc.check_maths_examples(self.tmp.name)
        self.assertEqual(pc.fails, [])

    def test_a_failing_script_blocks_and_is_named(self):
        self.add("a.py", PASSING)
        self.add("bad.py", FAILING)
        pc.check_maths_examples(self.tmp.name)
        self.assertEqual(len(pc.fails), 1)
        self.assertIn("meta/maths/examples/bad.py", pc.fails[0])
        self.assertIn("3.14", pc.fails[0])

    def test_files_that_are_not_scripts_are_skipped(self):
        self.add("_helper.py", FAILING)
        self.add("notes.txt", "x")
        pc.check_maths_examples(self.tmp.name)
        self.assertEqual(pc.fails, [])

    def test_no_examples_folder_is_fine(self):
        pc.check_maths_examples(os.path.join(self.tmp.name, "nowhere"))
        self.assertEqual(pc.fails, [])

    def test_maths_pages_use_their_own_source_map_name(self):
        self.assertEqual(pc.module_of("meta/maths/auction-pacing.md"), "maths-auction-pacing")
        self.assertEqual(pc.module_of("meta/04-bidding-budget.md"), "04-bidding-budget")
        self.assertTrue(pc.is_maths_page("meta/maths/auction-pacing.md"))
        self.assertFalse(pc.is_maths_page("meta/maths/README.md"))
        self.assertFalse(pc.is_maths_page("meta/maths/examples/x.py"))


FACT = {"fid": "m-1", "topic": "T01", "lane": "reference", "tier": "T", "claim": "A cited result.", "url": "https://example.org/a",
        "verified_at": "2026-12-15"}


class MathsCitationsTest(unittest.TestCase):
    """A maths page cites F numbers that resolve through source-maps/maths-<slug>.json; tags T and lane reference are known."""

    def setUp(self):
        pc.fails.clear()
        pc.warns.clear()
        self.tmp = tempfile.TemporaryDirectory()
        self.old_root = pc.ROOT
        pc.ROOT = self.tmp.name
        pc.load_facts.__defaults__[0].clear()
        os.makedirs(os.path.join(self.tmp.name, "meta", "research", "source-maps"))
        os.makedirs(os.path.join(self.tmp.name, "meta", "maths"))
        self.write("meta/research/facts.jsonl", json.dumps(FACT) + "\n")

    def tearDown(self):
        pc.ROOT = self.old_root
        pc.load_facts.__defaults__[0].clear()
        pc.fails.clear()
        pc.warns.clear()
        self.tmp.cleanup()

    def write(self, rel, text):
        with open(os.path.join(self.tmp.name, rel), "w", encoding="utf-8") as fh:
            fh.write(text)

    def smap(self, entries):
        self.write("meta/research/source-maps/maths-foo.json", json.dumps(entries))

    def cite(self, line="Sources: F1"):
        pc.check_citations("meta/maths/foo.md", [(1, line)])

    def test_a_cited_f_number_resolves_through_the_maths_map(self):
        self.smap({"F1": {"fid": "m-1", "url": "", "tier": "T", "src": "reference"}})
        self.cite()
        self.assertEqual(pc.fails, [])

    def test_the_plain_module_map_name_is_not_used_for_a_maths_page(self):
        self.write("meta/research/source-maps/foo.json", json.dumps({"F1": {"fid": "m-1"}}))
        self.cite()
        self.assertEqual(len(pc.fails), 1)
        self.assertIn("maths-foo.json", pc.fails[0])

    def test_a_missing_map_blocks(self):
        self.cite()
        self.assertEqual(len(pc.fails), 1)
        self.assertIn("does not exist", pc.fails[0])

    def test_an_f_number_missing_from_the_map_blocks(self):
        self.smap({"F1": {"fid": "m-1"}})
        self.cite("Sources: F1, F2")
        self.assertEqual(len(pc.fails), 1)
        self.assertIn("F2 is not in source-maps/maths-foo.json", pc.fails[0])

    def test_a_map_entry_pointing_at_an_unknown_fact_blocks(self):
        self.smap({"F1": {"fid": "m-404"}})
        self.cite()
        self.assertEqual(len(pc.fails), 1)
        self.assertIn("m-404", pc.fails[0])

    def test_the_map_file_itself_is_checked(self):
        self.smap({"F1": {"fid": "m-404"}})
        pc.check_source_map("meta/research/source-maps/maths-foo.json")
        self.assertEqual(len(pc.fails), 1)

    def test_tier_t_and_lane_reference_are_known(self):
        self.assertIn("T", pc.TIERS)
        self.assertIn("reference", pc.LANES)
        pc.check_facts("meta/research/facts.jsonl", [(1, json.dumps(FACT))])
        self.assertEqual(pc.fails, [])

    def test_an_unknown_tier_still_blocks(self):
        bad = dict(FACT, tier="Z")
        self.write("meta/research/facts.jsonl", json.dumps(bad) + "\n")
        pc.check_facts("meta/research/facts.jsonl", [(1, json.dumps(bad))])
        self.assertEqual(len(pc.fails), 1)
        self.assertIn("tier 'Z'", pc.fails[0])


KB_TOOL = os.path.join(HERE, "..", "tools", "check_kb.py")


class LinkTest(unittest.TestCase):
    """A link shown as code (a code span or a fenced block) is no link; a real one that points nowhere still blocks."""

    def test_links_in_code_are_ignored(self):
        pc.fails.clear()
        page = ("Write `[x](in-span.md)` and ``[y](in-`double`.md)``.\n\n"
                "```markdown\n[z](in-fence.md)\n```\n\n"
                "[`code` as link text](real.md)\n")
        with tempfile.TemporaryDirectory() as tmp:
            with open(os.path.join(tmp, "a.md"), "w", encoding="utf-8") as fh:
                fh.write(page)
            pc.check_links("a.md", root=tmp)
        self.assertEqual(len(pc.fails), 1, pc.fails)
        self.assertIn("a.md:7: 'real.md'", pc.fails[0])
        pc.fails.clear()


class AnchorTest(unittest.TestCase):
    """A '#section' link must name a heading or anchor of its target."""

    PAGE = ('# Title\n\n## 2.1 The `budget` rule, explained\n\n## Repeat\n\n## Repeat\n\n<a id="q8"></a>\n\n'
            '```\n## not a heading\n```\n')

    def setUp(self):
        pc.fails.clear()
        pc.warns.clear()
        self.tmp = tempfile.TemporaryDirectory()

    def tearDown(self):
        pc.fails.clear()
        pc.warns.clear()
        self.tmp.cleanup()

    def run_check(self, changed, index, base=lambda path: None):
        files = {"meta/page.md": self.PAGE, "meta/index.md": index}
        for rel, text in files.items():
            full = os.path.join(self.tmp.name, rel)
            os.makedirs(os.path.dirname(full), exist_ok=True)
            with open(full, "w", encoding="utf-8") as fh:
                fh.write(text)
        pc.check_anchors(changed, list(files), root=self.tmp.name, base=base)
        return pc.fails

    def test_headings_repeats_and_ids_resolve(self):
        good = ("[a](page.md#21-the-budget-rule-explained) [b](page.md#repeat) [c](page.md#repeat-1) [d](page.md#q8) "
                "[e](page.md#L3) [f](https://example.org/x#nothing)")
        self.assertEqual(self.run_check(["meta/index.md"], good), [])

    def test_a_missing_anchor_blocks_and_is_named(self):
        got = self.run_check(["meta/index.md"], "[a](page.md#not-a-heading) [b](page.md#repeat-2)")
        self.assertEqual(len(got), 2)
        self.assertIn("meta/index.md:1", got[0])

    def test_a_renamed_heading_is_caught_in_an_unchanged_file(self):
        self.assertEqual(len(self.run_check(["meta/page.md"], "[a](page.md#old-name)")), 1)

    def test_a_link_broken_before_the_change_is_only_a_note(self):
        index = "[a](page.md#old-name)"
        base = {"meta/index.md": [index], "meta/page.md": self.PAGE.splitlines()}.get
        self.assertEqual(self.run_check(["meta/page.md"], index, base), [])
        self.assertEqual(len(pc.warns), 1)

    def test_a_heading_this_change_removed_still_blocks(self):
        index = "[a](page.md#old-name)"
        base = {"meta/index.md": [index], "meta/page.md": ["## Old name"]}.get
        self.assertEqual(len(self.run_check(["meta/page.md"], index, base)), 1)

    def test_untouched_files_do_not_block(self):
        self.assertEqual(self.run_check(["meta/other.md"], "[a](page.md#old-name)"), [])


class CheckKbMathsTest(unittest.TestCase):
    """check_kb.py reads meta/maths/*.md: links, 'Verified on', tag counts (including T)."""

    def run_tool(self, files):
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, "maths"))
            for rel, text in files.items():
                with open(os.path.join(tmp, rel), "w", encoding="utf-8") as fh:
                    fh.write(text)
            r = subprocess.run([sys.executable, "-I", KB_TOOL, tmp], capture_output=True, text=True)
            return r.stdout

    GOOD = "# Page\n\nVerified on: 2026-12-15\n\nA claim `[T]` and another `[I]`; see [home](../README.md).\n"

    def test_a_good_maths_page_is_listed_with_its_tags_and_no_problems(self):
        out = self.run_tool({"README.md": "# Index\n", "maths/foo.md": self.GOOD})
        self.assertIn("maths/foo.md", out)
        self.assertRegex(out, r"maths/foo\.md\s+0\s+0\s+0\s+0\s+0\s+1\s+1")
        self.assertIn("problems: 0", out)

    def test_a_broken_link_in_a_maths_page_is_a_problem(self):
        out = self.run_tool({"README.md": "# Index\n", "maths/foo.md": self.GOOD + "\n[x](nowhere.md)\n"})
        self.assertIn("BROKEN link in foo.md: nowhere.md", out)
        self.assertIn("problems: 1", out)

    def test_a_maths_page_needs_a_verified_on_line_but_the_index_does_not(self):
        out = self.run_tool({"README.md": "# Index\n", "maths/README.md": "# Maths index\n", "maths/foo.md": "# Page\n"})
        self.assertIn("MISSING verified-on line: foo.md", out)
        self.assertNotIn("MISSING verified-on line: README.md", out)
        self.assertIn("problems: 1", out)

    def test_k_claims_with_numbers_are_listed_for_maths_pages_too(self):
        out = self.run_tool({"README.md": "# Index\n", "maths/foo.md": self.GOOD + "\nIt is 42 `[K]`.\n"})
        self.assertIn("maths/foo.md:", out.split("claims containing a number")[1])


if __name__ == "__main__":
    unittest.main()
