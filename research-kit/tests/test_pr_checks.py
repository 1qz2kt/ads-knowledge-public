"""pr_checks.py quotation check: a short quoted phrase followed later by another quote must not be read as one long quote."""
import importlib.util
import os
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


if __name__ == "__main__":
    unittest.main()
