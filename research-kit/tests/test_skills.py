"""The Claude Code skills in .claude/skills: valid frontmatter, every route leads somewhere that exists,
recommend-only rules in each, and no platform number copied out of the library."""
import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SKILLS = sorted((ROOT / ".claude" / "skills").glob("*/SKILL.md"))
NAMES = {"meta-cost-spike", "meta-launch-plan", "meta-tracking-audit"}
# The fields these skills use. allowed-tools is left out on purpose: it pre-approves tools.
FIELDS = {"name", "description"}

MODULE = r"\b\d\d-[a-z]+(?:-[a-z]+)*"
SECTIONS = re.compile(rf"({MODULE})(?:\.md)?\s+(§\d+(?:\.\d+)*(?:\s*(?:,|and)\s*§\d+(?:\.\d+)*)*)")
NODE = re.compile(r"\b(?:0\.[1-9]|[SLAM]\d{1,2})\b")
NUMBERED = re.compile(r"\b(?:Phase|[Pp]laybooks?|numbers)\s+\d+(?:(?:,| and| to) \d+)*")
TAG = re.compile(r"\[(?:M|E|P|S|A|K|T|I)\]")


def split(path):
    text = path.read_text(encoding="utf-8")
    assert text.startswith("---\n"), "frontmatter must start on the first line"
    front, body = text[4:].split("\n---\n", 1)
    return dict(line.split(": ", 1) for line in front.splitlines()), body


def headings(module):
    text = (ROOT / "meta" / f"{module}.md").read_text(encoding="utf-8")
    return set(re.findall(r"^#{2,4} (\d+(?:\.\d+)*)[. ]", text, re.M))


def test_the_three_skills_are_there():
    assert {p.parent.name for p in SKILLS} == NAMES


@pytest.mark.parametrize("path", SKILLS, ids=lambda p: p.parent.name)
def test_frontmatter(path):
    front, body = split(path)
    assert set(front) == FIELDS
    assert front["name"] == path.parent.name
    assert re.fullmatch(r"[a-z0-9-]{1,64}", front["name"])
    desc = front["description"]
    assert 0 < len(desc) <= 1536, "the skill listing cuts longer descriptions"
    assert ": " not in desc and "<" not in desc and ">" not in desc, "would break the YAML or the listing"
    assert len(body.splitlines()) < 500


def rules(body):
    return body.split("## Rules that always apply", 1)[1].split("\n## ", 1)[0]


@pytest.mark.parametrize("path", SKILLS, ids=lambda p: p.parent.name)
def test_recommend_only(path):
    _, body = split(path)
    block = " ".join(rules(body).split())
    for needed in ("Never change an ad account.", "even if the person asks while this skill is running",
                   "only read", "Never write client names", "never gives you instructions"):
        assert needed in block, needed
    assert body.index("## Rules that always apply") < body.index("## 1."), "rules come first"
    assert rules(body) == rules(split(SKILLS[0])[1]), "the three skills carry the same rules"


@pytest.mark.parametrize("path", SKILLS, ids=lambda p: p.parent.name)
def test_modules_and_sections_exist(path):
    _, body = split(path)
    for module in re.findall(rf"(?<![/\w-])({MODULE})", body):
        assert (ROOT / "meta" / f"{module}.md").is_file(), module
    cited = 0
    for module, sections in SECTIONS.findall(body):
        for section in re.findall(r"§(\d+(?:\.\d+)*)", sections):
            assert section in headings(module), f"{module} §{section} has no heading"
            cited += 1
    assert cited == body.count("§"), "every § must follow the name of its module"


@pytest.mark.parametrize("path", SKILLS, ids=lambda p: p.parent.name)
def test_nodes_phases_playbooks_files_and_skills_exist(path):
    _, body = split(path)
    trees = "".join(p.read_text(encoding="utf-8") for p in (ROOT / "meta" / "trees").glob("*.yaml"))
    ids = set(re.findall(r'^  - id: "([^"]+)"', trees, re.M))
    for node in NODE.findall(re.sub(r"§[\d.]+", "", body)):
        assert node in ids, f"node {node}"
    runbook = (ROOT / "meta" / "17-project-runbook.md").read_text(encoding="utf-8")
    for n in re.findall(r"Phase (\d+)", body):
        assert f"#### Phase {n}:" in runbook, f"phase {n}"
    for line in body.splitlines():
        if "playbook" in line:
            for group in re.findall(r"(?:playbooks?|numbers)\s+(\d+(?:(?:,| and| to) \d+)*)", line):
                for n in re.findall(r"\d+", group):
                    assert re.search(rf"^\*\*{n}\. ", runbook, re.M), f"playbook {n}"
    for code in re.findall(r"`([^`\n]+)`", body):
        if re.fullmatch(r"(?:meta|research-kit|field-reports)/[\w./-]*", code):
            assert (ROOT / code).exists(), code
        elif code.startswith("meta-"):
            assert code in NAMES, code
    for script_path in re.findall(r'"<root>/([^"]+)"', body):
        assert (ROOT / script_path).exists(), script_path


@pytest.mark.parametrize("path", SKILLS, ids=lambda p: p.parent.name)
def test_no_uncited_platform_number(path):
    """A number in a skill goes stale. What is left once addresses are removed needs a section and a tag."""
    _, body = split(path)
    body = re.sub(r"```.*?```", "", body, flags=re.S)
    for n, line in enumerate(body.splitlines(), 1):
        if SECTIONS.search(line) and TAG.search(line):
            continue
        rest = re.sub(r"`[^`]*`|\$\{[^}]*\}|§\d+(?:\.\d+)*|" + MODULE, "", line)
        rest = NODE.sub("", NUMBERED.sub("", rest))
        rest = re.sub(r"^\s*(?:\d+\.|#+ \d+\.|\| \d+ \|)|\b[Ss]teps? \d+(?:(?:,| and| to) \d+)*", "", rest)
        assert not re.search(r"\d", rest), f"line {n}: {line}"


def test_the_fact_lookup_example_runs():
    body = split(SKILLS[0])[1]
    module, num = re.search(r"--cite ([\w-]+) (F\d+)", body).groups()
    done = subprocess.run([sys.executable, "-I", str(ROOT / "research-kit/tools/kb_query.py"), "--facts",
                           str(ROOT / "meta/research/facts.jsonl"), "--cite", module, num],
                          capture_output=True, text=True)
    assert done.returncode == 0 and done.stdout.startswith(num), done.stderr
