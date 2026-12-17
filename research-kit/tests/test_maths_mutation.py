"""Mutation test for the maths example scripts: a script's --check must notice a wrong number on its page.

Convention for every <platform>/maths/examples/<slug>.py: `--check [page]` compares the numbers the page marks as
computed with what the script computes; the page defaults to <platform>/maths/<slug>.md and can be given as a path
(this test gives it a doctored copy).

For each script this test copies the page to a temporary file, changes one checked number at a time (at least 3
numbers, at most MAX_MUTATIONS, spread over the page), runs `--check <copy>` and expects a non-zero exit. A script
that passes a wrong value, or ignores the page argument, fails the test.

A "checked number" is a number inside a region the page marks for its script. The marker styles in use:
  <!-- example:ID --> ... <!-- /example:ID -->    a whole worked-example block (every number in it)
  <!--c:KEY-->text<!--/c-->, <!--table:KEY--> ... <!--/table-->    inline values and whole tables
  <!-- check: key=value key=value -->    comment lines of expected values (the numbers after "=")
A page with a new style needs its regions added to REGIONS below.

Run: python3 -I research-kit/tests/test_maths_mutation.py
"""
import glob
import os
import re
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
NUMBER = r"\d(?:[\d,]*\d)?(?:\.\d+)?"   # no trailing comma: "1, 2" is the numbers 1 and 2
# (pattern, how to find numbers inside a match): "all" = every number in group 1; "values" = numbers after "=" in group 1
REGIONS = [
    (re.compile(r"<!-- example:([a-z0-9-]+) -->(.*?)<!-- /example:\1 -->", re.S), 2, "all"),
    (re.compile(r"<!--c:[^>]*?-->(.*?)<!--/c-->", re.S), 1, "all"),
    (re.compile(r"<!--table:[^>]*?-->(.*?)<!--/table-->", re.S), 1, "all"),
    (re.compile(r"<!--\s*check:(.*?)-->", re.S), 1, "values"),
]
ALL = re.compile(NUMBER)
VALUES = re.compile(rf"=\s*-?({NUMBER})")
MAX_MUTATIONS = 15
MIN_MUTATIONS = 3


def script_page_pairs(root=ROOT):
    """(script, page) for every <platform>/maths/examples/<slug>.py that has a page <platform>/maths/<slug>.md."""
    out = []
    for script in sorted(glob.glob(os.path.join(root, "*", "maths", "examples", "*.py"))):
        name = os.path.basename(script)
        if name.startswith("_"):
            continue
        page = os.path.join(os.path.dirname(os.path.dirname(script)), name[:-3] + ".md")
        if os.path.exists(page):
            out.append((script, page))
    return out


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def checked_numbers(text):
    """Character spans (start, end) of every checked number, in page order, without duplicates."""
    spans = set()
    for rx, group, how in REGIONS:
        for m in rx.finditer(text):
            base = m.start(group)
            if how == "all":
                spans.update((base + n.start(), base + n.end()) for n in ALL.finditer(m.group(group)))
            else:
                spans.update((base + n.start(1), base + n.end(1)) for n in VALUES.finditer(m.group(group)))
    return sorted(spans)


def pick(spans, limit=MAX_MUTATIONS):
    """Evenly spaced choice, the same every run."""
    if len(spans) <= limit:
        return spans
    return [spans[i * len(spans) // limit] for i in range(limit)]


def mutate(text, span):
    """Change the last digit of the number at span to the next digit."""
    end = span[1]
    return text[:end - 1] + str((int(text[end - 1]) + 1) % 10) + text[end:]


def check(script, page_path, cwd):
    r = subprocess.run([sys.executable, "-I", script, "--check", page_path], capture_output=True, text=True,
                       cwd=cwd, timeout=120)
    return r.returncode


def survivors(script, page, cwd):
    """(mutations that --check let through as 'line N: old -> new', number of mutations tried).
    The unchanged page must pass first, otherwise every mutation would look caught."""
    text = read(page)
    if check(script, page, cwd) != 0:
        raise AssertionError("--check fails on the unchanged page")
    spans = pick(checked_numbers(text))
    missed = []
    with tempfile.TemporaryDirectory() as tmp:
        copy = os.path.join(tmp, os.path.basename(page))
        for span in spans:
            doctored = mutate(text, span)
            with open(copy, "w", encoding="utf-8") as fh:
                fh.write(doctored)
            if check(script, copy, cwd) == 0:
                line = text.count("\n", 0, span[0]) + 1
                missed.append(f"line {line}: {text[span[0]:span[1]]} -> {doctored[span[0]:span[1]]}")
    return missed, len(spans)


class MutationTest(unittest.TestCase):
    def test_every_maths_script_notices_a_wrong_number(self):
        for script, page in script_page_pairs():
            rel = os.path.relpath(script, ROOT)
            with self.subTest(script=rel):
                found = len(checked_numbers(read(page)))
                self.assertGreaterEqual(found, MIN_MUTATIONS, f"{rel}: the page marks fewer than {MIN_MUTATIONS} "
                                        "checked numbers (see the marker styles in this test's docstring)")
                missed, tried = survivors(script, page, ROOT)
                self.assertGreaterEqual(tried, MIN_MUTATIONS)
                self.assertEqual(missed, [], f"{rel} --check passed a doctored page ({len(missed)} of {tried}): "
                                             + "; ".join(missed[:5]))


# Stand-in scripts: one that really compares the blocks with the right text, one that never looks at the page, and
# one that leaves the second block unchecked.
PAGE = ("# P\n\n<!-- example:a -->\nTotal 12.50 and 3 items, 1,000 in all.\n<!-- /example:a -->\n\n"
        "text 99\n\n<!-- example:b -->\nShare 40%\n<!-- /example:b -->\n")
HONEST = '''import re, sys
page = sys.argv[sys.argv.index("--check") + 1]
want = {"a": "Total 12.50 and 3 items, 1,000 in all.", "b": "Share 40%"}
text = open(page, encoding="utf-8").read()
bad = [k for k, v in want.items() if ("\\n" + v + "\\n") not in re.search(r"<!-- example:%s -->(.*?)<!-- /example:%s -->" % (k, k), text, re.S).group(1)]
sys.exit(1 if bad else 0)
'''
BLIND = "import sys\nsys.exit(0)\n"
PARTIAL = HONEST.replace('"b": "Share 40%"', '"b": None').replace(
    "for k, v in want.items() if", "for k, v in want.items() if v and")
BROKEN = "import sys\nsys.exit(1)\n"


class HarnessTest(unittest.TestCase):
    """The harness itself: it must catch a script that checks too little."""

    def run_with(self, script_text, page_text=PAGE):
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, "meta", "maths", "examples"))
            script = os.path.join(tmp, "meta", "maths", "examples", "p.py")
            page = os.path.join(tmp, "meta", "maths", "p.md")
            with open(script, "w", encoding="utf-8") as fh:
                fh.write(script_text)
            with open(page, "w", encoding="utf-8") as fh:
                fh.write(page_text)
            self.assertEqual(script_page_pairs(tmp), [(script, page)])
            return survivors(script, page, tmp)

    def test_numbers_are_taken_only_from_marked_regions(self):
        spans = checked_numbers(PAGE)
        self.assertEqual([PAGE[a:b] for a, b in spans], ["12.50", "3", "1,000", "40"])

    def test_inline_table_and_check_line_styles_are_read(self):
        page = ("x 7 <!--c:k-->1.96<!--/c--> y 8\n<!--table:t-->\n| 5 | 6 |\n<!--/table-->\n"
                "<!-- check: goal_3.00_events=12 avg=2.50 -->\n9\n")
        self.assertEqual([page[a:b] for a, b in checked_numbers(page)], ["1.96", "5", "6", "12", "2.50"])

    def test_mutation_changes_only_the_last_digit(self):
        a, b = checked_numbers(PAGE)[0]
        self.assertEqual(mutate(PAGE, (a, b))[a:b], "12.51")
        self.assertEqual(mutate("x 9", (2, 3)), "x 0")

    def test_an_honest_script_has_no_survivors(self):
        missed, tried = self.run_with(HONEST)
        self.assertEqual((missed, tried), ([], 4))

    def test_a_script_that_ignores_the_page_has_every_mutation_survive(self):
        missed, tried = self.run_with(BLIND)
        self.assertEqual(len(missed), tried)

    def test_a_script_that_skips_one_block_is_caught(self):
        missed, tried = self.run_with(PARTIAL)
        self.assertEqual(len(missed), 1)
        self.assertIn("40", missed[0])

    def test_a_script_that_fails_on_the_unchanged_page_is_not_counted_as_catching_everything(self):
        with self.assertRaises(AssertionError):
            self.run_with(BROKEN)


if __name__ == "__main__":
    unittest.main()
