"""build_trees.py --check must fail when any platform's trees/ folder is stale, and name that platform.
Works on a temporary copy of the files the script reads; no network."""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
PLATFORMS = ("meta", "tiktok", "google")
LAST_TREE = {"meta": "tree-m.yaml", "tiktok": "tree-m.yaml", "google": "tree-c.yaml"}


def run(root, *args):
    return subprocess.run([sys.executable, "-I", os.path.join(root, ".github", "scripts", "build_trees.py"), *args],
                          capture_output=True, text=True)


class BuildTreesTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, True)
        os.makedirs(os.path.join(self.tmp, ".github", "scripts"))
        shutil.copy(os.path.join(REPO, ".github", "scripts", "build_trees.py"), os.path.join(self.tmp, ".github", "scripts"))
        for p in PLATFORMS:
            os.makedirs(os.path.join(self.tmp, p, "research", "source-maps"))
            for f in ("17-project-runbook.md", "README.md"):
                shutil.copy(os.path.join(REPO, p, f), os.path.join(self.tmp, p, f))
            shutil.copy(os.path.join(REPO, p, "research", "facts.jsonl"), os.path.join(self.tmp, p, "research"))
            shutil.copy(os.path.join(REPO, p, "research", "source-maps", "17-project-runbook.json"),
                        os.path.join(self.tmp, p, "research", "source-maps"))
            shutil.copytree(os.path.join(REPO, p, "trees"), os.path.join(self.tmp, p, "trees"))

    def test_up_to_date_copy_passes_for_both(self):
        r = run(self.tmp, "--check")
        self.assertEqual(r.returncode, 0, r.stderr)
        for p in PLATFORMS:
            self.assertIn(f"{p}/trees is up to date", r.stdout)

    def test_stale_file_fails_and_names_its_platform(self):
        for stale in PLATFORMS:
            others = [p for p in PLATFORMS if p != stale]
            path = os.path.join(self.tmp, stale, "trees", LAST_TREE[stale])
            original = open(path, encoding="utf-8").read()
            with open(path, "a", encoding="utf-8") as f:
                f.write("# edited by hand\n")
            r = run(self.tmp, "--check")
            self.assertNotEqual(r.returncode, 0)
            self.assertIn(f"{stale}/trees is out of date", r.stderr)
            for other in others:
                self.assertNotIn(f"{other}/trees is out of date", r.stderr)
            open(path, "w", encoding="utf-8").write(original)

    def test_rebuild_leaves_checked_in_trees_unchanged(self):
        r = run(self.tmp)
        self.assertEqual(r.returncode, 0, r.stderr)
        for p in PLATFORMS:
            for f in os.listdir(os.path.join(REPO, p, "trees")):
                self.assertEqual(open(os.path.join(REPO, p, "trees", f), encoding="utf-8").read(),
                                 open(os.path.join(self.tmp, p, "trees", f), encoding="utf-8").read(), f)

    def test_platform_argument_errors(self):
        self.assertNotEqual(run(self.tmp, "--check", "--platform").returncode, 0)
        self.assertNotEqual(run(self.tmp, "--check", "--platform", "nope").returncode, 0)
        self.assertEqual(run(self.tmp, "--check", "--platform", "tiktok").returncode, 0)
        self.assertEqual(run(self.tmp, "--check", "--platform", "google").returncode, 0)

    def test_google_trees_have_the_modules_nodes(self):
        """Google's node formats (bold S1. and the T0.1 sub-headings) are all found, tree 0 is named 0, and nothing is invented."""
        files = sorted(os.listdir(os.path.join(self.tmp, "google", "trees")))
        self.assertEqual(files, ["README.md", "tree-0.yaml", "tree-a.yaml", "tree-c.yaml", "tree-l.yaml", "tree-s.yaml"])
        expected = {"tree-0.yaml": ["T0.1", "T0.2", "T0.3", "T0.4"], "tree-a.yaml": [f"A{i}" for i in range(1, 11)],
                    "tree-c.yaml": [f"C{i}" for i in range(1, 6)], "tree-l.yaml": [f"L{i}" for i in range(1, 11)],
                    "tree-s.yaml": [f"S{i}" for i in range(1, 11)]}
        module = open(os.path.join(REPO, "google", "17-project-runbook.md"), encoding="utf-8").read()
        for name, ids in expected.items():
            text = open(os.path.join(self.tmp, "google", "trees", name), encoding="utf-8").read()
            found = [line.split('"')[1] for line in text.split("\n") if line.startswith('  - id: "')]
            self.assertEqual(found, ids, name)
            self.assertIn("facts_not_found: []\n", text)
            for i in ids:
                self.assertTrue(f"**{i}. " in module or f"#### {i} " in module, i)
        s = open(os.path.join(self.tmp, "google", "trees", "tree-s.yaml"), encoding="utf-8").read()
        self.assertIn('id: "S"', s)
        self.assertIn('refers_to: ["T0.4"]', s)  # S6 names T0.4; no other ID-like word is taken for a node
        self.assertIn('section: "2.16"', s)  # S1 links "[2.16](02-signals.md)": a link labelled only with a section still gives it


if __name__ == "__main__":
    unittest.main()
