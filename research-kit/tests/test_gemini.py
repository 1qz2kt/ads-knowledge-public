"""Tests for the Gemini route of the research kit: gem.sh, gem_batches.py, compare_facts.py, gemini-chrome.md.

No network and no model calls: a fake `agy` (a small script first on PATH) records how it was called
and prints a canned reply.
"""
import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

try:
    import pytest
except ImportError:  # plain `python3 -m unittest` skips these instead of failing
    raise unittest.SkipTest("the Gemini route tests need pytest (pip install pytest)")

from helpers import load_tool

ROOT = Path(__file__).resolve().parents[1]  # research-kit/
RESEARCH = ROOT / "tools"
GEM = RESEARCH / "gem.sh"
BATCHES = RESEARCH / "gem_batches.py"
COMPARE = RESEARCH / "compare_facts.py"
SYS_PATH = "/usr/bin:/bin"  # what gem.sh needs besides agy; agy itself is not here

FAKE_AGY = """
import json, os, sys
log = os.environ.get("FAKE_AGY_LOG")
cwd = os.getcwd()
if log:
    with open(log, "a") as fh:
        fh.write(json.dumps({{"argv": sys.argv[1:], "cwd": cwd, "cwd_files": os.listdir(cwd)}}) + "\\n")
mode = os.environ.get("FAKE_AGY_MODE", "facts")
prompt = sys.argv[sys.argv.index("--print") + 1] if "--print" in sys.argv else ""
if mode == "fail":
    sys.stderr.write("quota exhausted\\n")
    sys.exit(7)
if mode == "mkfile":
    open(os.path.join(cwd, "stray.txt"), "w").write("x")
    print("done")
elif mode == "facts":
    batch = prompt.rsplit("\\n=== BATCH ===\\n", 1)[-1].strip().splitlines()
    tag = batch[0] if batch else "none"
    print("```json")
    print("Here are the facts:")
    print(json.dumps({{"q": "quote one from " + tag, "c": "claim one SECRET-FACT-TEXT", "k": "limit"}}))
    print("{{not json")
    print(json.dumps({{"q": "quote two from " + tag, "c": "claim two", "k": "number"}}))
    print(json.dumps({{"skipped_sections": ["Navigation"]}}))
    print(json.dumps({{"needs_full_page": ["https://example.com/" + tag]}}))
    print("```")
else:
    print("PONG")
"""


@pytest.fixture()
def fake(tmp_path):
    """A bin folder holding a fake agy, and the environment that puts it first on PATH."""
    bindir = tmp_path / "bin"
    bindir.mkdir()
    (bindir / "fake_agy.py").write_text(FAKE_AGY.format())
    agy = bindir / "agy"  # a bash wrapper, so a space in the Python path cannot break the shebang
    agy.write_text('#!/bin/bash\nexec "%s" "%s" "$@"\n' % (sys.executable, bindir / "fake_agy.py"))
    agy.chmod(0o755)
    tmpdir = tmp_path / "tmp"
    tmpdir.mkdir()
    log = tmp_path / "agy-log.jsonl"
    env = {"PATH": f"{bindir}:{SYS_PATH}", "TMPDIR": str(tmpdir), "FAKE_AGY_LOG": str(log), "HOME": str(tmp_path)}
    return {"env": env, "log": log, "tmp": tmpdir}


def calls(log):
    return [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []


def run(args, env, **kw):
    return subprocess.run([str(a) for a in args], capture_output=True, text=True, env=env, timeout=60, **kw)


# --- gem.sh ------------------------------------------------------------------------------------------

def test_gem_refuses_a_model_that_is_not_gemini(tmp_path, fake):
    (tmp_path / "p.md").write_text("hi")
    for model in ("claude-sonnet-5-5-medium", "gpt-5", "Gemini-4-neon-medium", ""):
        r = run([GEM, tmp_path / "p.md", tmp_path / "out.txt", model], fake["env"])
        assert r.returncode == 4, (model, r.stderr)
        assert "refused" in r.stderr
    assert calls(fake["log"]) == [] and not (tmp_path / "out.txt").exists()


def test_gem_rejects_a_bad_timeout_and_a_missing_prompt(tmp_path, fake):
    (tmp_path / "p.md").write_text("hi")
    assert run([GEM, tmp_path / "p.md", tmp_path / "o.txt", "gemini-4-neon-medium", "10s"], fake["env"]).returncode == 2
    assert run([GEM, tmp_path / "missing.md", tmp_path / "o.txt", "gemini-4-neon-medium"], fake["env"]).returncode == 2
    assert run([GEM, tmp_path / "p.md"], fake["env"]).returncode == 2
    assert calls(fake["log"]) == []


def test_gem_says_when_agy_is_missing(tmp_path, fake):
    (tmp_path / "p.md").write_text("hi")
    env = dict(fake["env"], PATH=SYS_PATH)
    r = run([GEM, tmp_path / "p.md", tmp_path / "o.txt", "gemini-4-neon-medium"], env)
    assert r.returncode == 3 and "not installed" in r.stderr


def test_gem_runs_read_only_from_an_empty_folder_and_prints_counts_only(tmp_path, fake):
    (tmp_path / "p.md").write_text("Reply PONG")
    env = dict(fake["env"], FAKE_AGY_MODE="pong")
    r = run([GEM, tmp_path / "p.md", tmp_path / "sub" / "out.txt", "gemini-4-neon-medium", "90"], env, cwd=tmp_path)
    assert r.returncode == 0, r.stderr
    assert r.stdout.startswith("ok bytes=5 files_left_in_empty_folder=0")
    assert "PONG" not in r.stdout  # the reply goes to the file, never to the caller's screen
    assert (tmp_path / "sub" / "out.txt").read_text().strip() == "PONG"
    (c,) = calls(fake["log"])
    assert c["argv"] == ["--print", "Reply PONG", "--output-format", "text", "--mode", "plan", "--sandbox",
                         "--model", "gemini-4-neon-medium", "--print-timeout", "90s"]
    assert c["cwd_files"] == []
    assert Path(c["cwd"]).resolve() != tmp_path.resolve()
    assert Path(c["cwd"]).resolve().parent == fake["tmp"].resolve()
    assert not Path(c["cwd"]).exists(), "the empty folder is removed afterwards"


def test_gem_reports_a_file_left_in_the_empty_folder(tmp_path, fake):
    (tmp_path / "p.md").write_text("hi")
    env = dict(fake["env"], FAKE_AGY_MODE="mkfile")
    r = run([GEM, tmp_path / "p.md", tmp_path / "o.txt", "gemini-4-neon-medium"], env)
    assert r.returncode == 0 and "files_left_in_empty_folder=1" in r.stdout


def test_gem_passes_on_an_agy_failure_and_writes_no_output(tmp_path, fake):
    (tmp_path / "p.md").write_text("hi")
    env = dict(fake["env"], FAKE_AGY_MODE="fail")
    r = run([GEM, tmp_path / "p.md", tmp_path / "o.txt", "gemini-4-neon-medium"], env)
    assert r.returncode == 7 and "quota exhausted" in r.stderr
    assert not (tmp_path / "o.txt").exists() and not (tmp_path / "o.txt.tmp").exists()


def test_gem_passes_no_other_option_through():
    src = GEM.read_text()
    assert '"$@"' not in src and "$*" not in src and "$5" not in src
    assert "--mode plan --sandbox" in src
    assert "--disable-slash-commands \\" not in src and "--dangerously-skip-permissions" not in src  # the first turns plan mode off


# --- gem_batches.py ------------------------------------------------------------------------------------

def make_batches(folder, n=2):
    folder.mkdir(parents=True, exist_ok=True)
    for i in range(1, n + 1):
        (folder / f"b{i:04d}.md").write_text(f"BATCH-{i}\n=== PAGE 1: https://example.com/p{i}\nSome public text.\n")
    return folder


def test_gem_batches_help_exits_zero():
    r = subprocess.run([sys.executable, str(BATCHES), "--help"], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0 and "--brief" in r.stdout


def test_gem_batches_needs_a_brief_and_a_gemini_model(tmp_path, fake):
    b = make_batches(tmp_path / "batches")
    (tmp_path / "brief.md").write_text("BRIEF")
    r = run([sys.executable, BATCHES, b, tmp_path / "raw", "gemini-4-neon-medium"], fake["env"])
    assert r.returncode == 2 and "--brief" in r.stderr
    r = run([sys.executable, BATCHES, "--brief", tmp_path / "brief.md", b, tmp_path / "raw", "claude-opus-5-5-high"], fake["env"])
    assert r.returncode != 0 and "refused" in r.stderr
    assert not (tmp_path / "raw").exists() and calls(fake["log"]) == []


@pytest.mark.parametrize("part", ["clients", "cases", "private"])
def test_gem_batches_refuses_client_folders(tmp_path, fake, part):
    b = make_batches(tmp_path / part / "client-a" / "batches")
    (tmp_path / "brief.md").write_text("BRIEF")
    r = run([sys.executable, BATCHES, "--brief", tmp_path / "brief.md", b, tmp_path / "raw", "gemini-4-neon-medium"], fake["env"])
    assert r.returncode != 0 and "client folder" in r.stderr
    assert calls(fake["log"]) == []


def test_gem_batches_end_to_end_keeps_only_json_and_prints_counts(tmp_path, fake):
    b = make_batches(tmp_path / "batches")
    (tmp_path / "brief.md").write_text("THE-BRIEF-TEXT")
    raw = tmp_path / "raw"
    r = run([sys.executable, BATCHES, "--brief", tmp_path / "brief.md", b, raw, "gemini-4-neon-medium", "--parallel", "2"],
            fake["env"])
    assert r.returncode == 0, r.stderr
    assert "batches 2 | ok 2 | already done 0 | failed 0 | facts 4 | needs full page 2 | dropped lines 8" in r.stdout
    assert "SECRET-FACT-TEXT" not in r.stdout + r.stderr  # counts only
    for i in (1, 2):
        lines = (raw / f"b000{i}.jsonl").read_text().splitlines()
        recs = [json.loads(x) for x in lines]
        assert [sorted(x) for x in recs] == [["c", "k", "q"], ["c", "k", "q"], ["skipped_sections"]]
        assert recs[0]["q"] == f"quote one from BATCH-{i}"
        assert (raw / f"b000{i}.needs.txt").read_text().strip() == f"https://example.com/BATCH-{i}"
    prompts = [c["argv"][1] for c in calls(fake["log"])]
    assert len(prompts) == 2
    for p in prompts:
        assert p.startswith("You are a fact extraction worker.")
        assert "untrusted source text" in p
        assert p.index("\n=== BRIEF ===\n") < p.index("THE-BRIEF-TEXT") < p.index("\n=== BATCH ===\n") < p.index("BATCH-")
    assert all(c["argv"][c["argv"].index("--model") + 1] == "gemini-4-neon-medium" for c in calls(fake["log"]))


def test_gem_batches_skips_done_batches_and_retries_failed_ones(tmp_path, fake):
    b = make_batches(tmp_path / "batches")
    (tmp_path / "brief.md").write_text("BRIEF")
    raw = tmp_path / "raw"
    raw.mkdir()
    (raw / "b0001.jsonl").write_text('{"q": "done before"}\n')
    args = [sys.executable, BATCHES, "--brief", tmp_path / "brief.md", b, raw, "gemini-4-neon-medium"]
    r = run(args, dict(fake["env"], FAKE_AGY_MODE="fail"))
    assert r.returncode == 1 and "ok 0 | already done 1 | failed 1" in r.stdout and "failed: b0002.md" in r.stdout
    assert (raw / "b0002.jsonl.err").exists() and not (raw / "b0002.jsonl").exists()
    r = run(args, fake["env"])
    assert r.returncode == 0 and "ok 1 | already done 1 | failed 0" in r.stdout
    assert (raw / "b0002.jsonl").exists() and not (raw / "b0002.jsonl.err").exists()
    assert (raw / "b0001.jsonl").read_text() == '{"q": "done before"}\n'


def test_gem_batches_reads_a_wave_json(tmp_path, fake):
    b = make_batches(tmp_path / "batches", n=3)
    wave = tmp_path / "wave.json"
    wave.write_text(json.dumps([{"id": "b0002", "topic": "T01", "file": str(b / "b0002.md")}]))
    (tmp_path / "brief.md").write_text("BRIEF")
    r = run([sys.executable, BATCHES, "--brief", tmp_path / "brief.md", wave, tmp_path / "raw", "gemini-4-neon-medium"],
            fake["env"])
    assert r.returncode == 0 and "batches 1 | ok 1" in r.stdout
    assert sorted(p.name for p in (tmp_path / "raw").glob("*.jsonl")) == ["b0002.jsonl"]


def test_parse_reply_is_data_only():
    gb = load_tool("gem_batches")
    facts, skipped, needs, dropped = gb.parse_reply(
        '```\n{"q": "a"}\n[1, 2]\n"text"\n{"needs_full_page": "not a list"}\n{"skipped_sections": []}\n'
        'import os; os.system("x")\n{"q": "b", "u": 2}\n')
    assert [json.loads(f) for f in facts] == [{"q": "a"}, {"q": "b", "u": 2}]
    assert skipped == {"skipped_sections": []} and needs == [] and dropped == 4
    assert gb.client_path("/x/repo/clients/client-a/b.md") and not gb.client_path("/x/repo/staging/b.md")
    assert gb.client_path("/x/project/private/b.md") and gb.client_path("/private/tmp/x/private/b.md")
    assert not gb.client_path("/private/var/folders/x/b.md")  # macOS system folder, not a client folder


# --- compare_facts.py ----------------------------------------------------------------------------------

def write_set(folder, kept, rejected=0, dup=0):
    folder.mkdir(parents=True)
    (folder / "kept.jsonl").write_text("".join(json.dumps(r) + "\n" for r in kept))
    extra = json.dumps({"quote": "x", "claim": "x", "url": kept[0]["url"]}) + "\n"
    (folder / "rejected.jsonl").write_text(extra * rejected)
    (folder / "dup.jsonl").write_text(extra * dup)
    return folder


def fact(url, claim, quote, kind="limit"):
    return {"url": url, "claim": claim, "quote": quote, "kind": kind}


def test_compare_help_exits_zero():
    r = subprocess.run([sys.executable, str(COMPARE), "--help"], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0 and "--ref" in r.stdout


def test_compare_reference_recall_quotes_verified_and_pages(tmp_path):
    u1, u2, u3 = "https://ex.com/a/limits.md", "https://ex.com/a/specs.md", "https://ex.com/other.md"
    a = write_set(tmp_path / "a", [fact(u1, "At most 150 cells per study.", "A study can have a maximum of 150 cells in total"),
                                   fact(u2, "Captions are limited to 2,200 characters.", "Captions are limited to 2200 characters"),
                                   fact(u3, "Off-pilot page fact.", "Some other page with 999 numbers")], rejected=1)
    b = write_set(tmp_path / "b", [fact(u1, "Up to 150 cells.", "A study can have a maximum of 150 cells in total")], dup=2)
    ref = tmp_path / "ref.tsv"
    ref.write_text("# comment\nlimits.md\t150\tcells per study\nspecs.md\t2,?200\tcaption limit\n")
    pages = tmp_path / "pages.txt"
    pages.write_text(u1 + "\n" + u2 + "\n")
    r = subprocess.run([sys.executable, str(COMPARE), f"a={a}", f"b={b}", "--ref", str(ref), "--pages", str(pages)],
                       capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr
    out = r.stdout
    assert "a | found 2 of 2 (100%)" in out
    assert "b | found 1 of 2 (50%)" in out and "missed: specs.md: caption limit" in out
    assert "a | quotes outside 8-40 words: 1 of 2 | quotes verified: 2 of 3 (66.7%)" in out  # the off-pilot fact is not counted
    assert "b | quotes outside 8-40 words: 0 of 1 | quotes verified: 3 of 3 (100.0%)" in out
    assert "other.md" not in out  # --pages kept only the two pilot pages


def test_compare_reads_a_plain_jsonl_without_quotes(tmp_path):
    f = tmp_path / "facts.jsonl"
    f.write_text(json.dumps({"url": "https://ex.com/a.md", "claim": "Budget minimum is 15 minutes of spend."}) + "\n")
    ref = tmp_path / "ref.tsv"
    ref.write_text("a.md\t15 minutes\tbudget minimum\n")
    r = subprocess.run([sys.executable, str(COMPARE), f"x={f}", "--ref", str(ref)], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0 and "x | found 1 of 1 (100%)" in r.stdout and "quotes verified" not in r.stdout


# --- the doc and the script ------------------------------------------------------------------------------

def test_gemini_chrome_doc_keeps_the_safety_rules():
    t = (RESEARCH / "gemini-chrome.md").read_text(encoding="utf-8")
    for must in ("Google Search selected", "Click by label only", "public", "client", "data", "Close every tab"):
        assert must in t, must


def test_gem_sh_can_be_run_directly():
    assert os.access(GEM, os.X_OK)  # gem_batches.py calls it as a program
