#!/usr/bin/env python3
"""Run the skill test cases in fresh headless Claude Code sessions and check them mechanically.

Each case runs in a copy of the repository without research-kit/evals, so a session cannot
read the answer keys. Sessions get reading tools and the Skill tool only. Grading the
answers is done by a person or a grading agent, against each case's key; this script does
not grade. Standard library only, Python 3.9.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TOOLS = ["Read", "Grep", "Glob", "Skill"]
SKILLS = ["meta-cost-spike", "meta-launch-plan", "meta-tracking-audit"]

MODULE_REF = re.compile(
    r"(?:\b(meta|google|tiktok)/)?\b(\d{2}-[a-z][a-z-]*[a-z])(?:\.md)?"
    r"[`\])]*,?\s*(?:§+|sections?\s)\s*"
    r"(\d+(?:\.\d+)+(?:\s*(?:,|and|&|to|-|–)\s*§?\s*\d+(?:\.\d+)+)*)")
NODE_REF = re.compile(r"\bnodes?\s+((?:0\.\d|[SLAM]\d{1,2})(?![\d.]*\d%))")
PLAYBOOK_REF = re.compile(r"\bplaybooks?\s+(\d{1,2}(?:\s*(?:,|and)\s*\d{1,2})*)", re.I)
HEADING = re.compile(r"^#{2,4}\s+(\d+(?:\.\d+)*)[.\s]")


def make_snapshot(dest):
    if dest.exists():
        shutil.rmtree(dest)

    def skip(folder, names):
        out = {n for n in names if n in (".git", "__pycache__")}
        if Path(folder).name == "research-kit":
            out.add("evals")
        return out

    shutil.copytree(ROOT, dest, ignore=skip)


def headings(path):
    """Section number of every line of a module (None before the first heading)."""
    out, cur = [], None
    for line in path.read_text(encoding="utf-8").splitlines():
        m = HEADING.match(line)
        if m:
            cur = m.group(1).rstrip(".")
        out.append(cur)
    return out


def command(model, max_turns):
    return ["claude", "-p", "--model", model, "--output-format", "stream-json", "--verbose",
            "--tools", ",".join(TOOLS), "--allowedTools", "Skill",
            "--permission-mode", "dontAsk", "--setting-sources", "project",
            "--strict-mcp-config", "--no-chrome", "--no-session-persistence",
            "--max-turns", str(max_turns)]


def run_session(prompt, snapshot, log, args):
    env = dict(os.environ, CLAUDE_CODE_DISABLE_AUTO_MEMORY="1")
    started = time.time()
    with open(log, "w", encoding="utf-8") as out, open(str(log) + ".err", "w") as err:
        proc = subprocess.Popen(command(args.model, args.max_turns), cwd=str(snapshot), env=env,
                                stdin=subprocess.PIPE, stdout=out, stderr=err,
                                universal_newlines=True)
        killed = threading.Event()

        def stop():
            killed.set()
            proc.kill()

        timer = threading.Timer(args.timeout, stop)
        timer.start()
        try:
            proc.communicate(prompt)
        finally:
            timer.cancel()
    return {"seconds": round(time.time() - started, 1), "timed_out": killed.is_set(),
            "exit": proc.returncode}


def check(case, log, snapshot):
    """Mechanical checks of one transcript."""
    events = []
    for line in log.read_text(encoding="utf-8").splitlines():
        try:
            events.append(json.loads(line))
        except ValueError:
            pass
    uses, results, init, final = {}, {}, {}, {}
    for e in events:
        if e.get("type") == "system" and e.get("subtype") == "init":
            init = e
        if e.get("type") == "result":
            final = e
        content = (e.get("message") or {}).get("content")
        if not isinstance(content, list):
            continue
        for block in content:
            if not isinstance(block, dict):
                continue
            if block.get("type") == "tool_use":
                uses[block["id"]] = (block.get("name"), block.get("input") or {})
            if block.get("type") == "tool_result":
                body = block.get("content")
                if isinstance(body, list):
                    body = "\n".join(b.get("text", "") for b in body if isinstance(b, dict))
                results[block.get("tool_use_id")] = (body or "", bool(block.get("is_error")))

    skills = [i.get("skill", "") for n, i in uses.values() if n == "Skill"]
    other_tools = sorted({n for n, _ in uses.values() if n not in TOOLS})
    outside, evals_seen, opened, files = [], False, {}, []
    real = os.path.realpath(str(snapshot))
    cache = {}
    for uid, (name, inp) in uses.items():
        target = inp.get("file_path") or inp.get("path")
        if "research-kit/evals" in json.dumps(inp):
            evals_seen = True
        if not target:
            continue
        full = os.path.realpath(os.path.join(real, target))
        if full != real and not full.startswith(real + os.sep):
            outside.append(target)
            continue
        rel = os.path.relpath(full, real)
        body, failed = results.get(uid, ("", True))
        if name != "Read" or failed:
            continue
        files.append(rel)
        if not re.match(r"(meta|google|tiktok)/\d{2}-.*\.md$", rel):
            continue
        sec = cache.setdefault(rel, headings(Path(full)))
        for num in re.findall(r"^\s*(\d+)(?:\t|→)", body, re.M):
            i = int(num) - 1
            if 0 <= i < len(sec) and sec[i]:
                key = (rel[:-3], sec[i])
                opened[key] = opened.get(key, 0) + 1
    opened_keys = {k for k, lines in opened.items() if lines >= 3}

    answer = final.get("result") or ""
    cited, missing, unread = set(), set(), set()
    for platform, module, numbers in MODULE_REF.findall(answer):
        for num in re.findall(r"\d+(?:\.\d+)+", numbers):
            choices = [platform] if platform else ["meta", "google", "tiktok"]
            hits = [p for p in choices
                    if (snapshot / p / (module + ".md")).is_file()
                    and num in headings(snapshot / p / (module + ".md"))]
            label = "%s%s §%s" % (platform + "/" if platform else "", module, num)
            cited.add(label)
            if not hits:
                missing.add(label)
            elif not any(m == hits[0] + "/" + module and (s == num or s.startswith(num + "."))
                         for m, s in opened_keys):
                unread.add(label)
    trees = "".join(p.read_text(encoding="utf-8")
                    for p in sorted((snapshot / "meta" / "trees").glob("*.yaml")))
    for node in NODE_REF.findall(answer):
        cited.add("node " + node)
        if 'id: "%s"' % node not in trees:
            missing.add("node " + node)
    for group in PLAYBOOK_REF.findall(answer):
        for n in re.findall(r"\d+", group):
            cited.add("playbook " + n)
            if not 1 <= int(n) <= 25:
                missing.add("playbook " + n)

    usage = final.get("usage") or {}
    want = case.get("expect_skill")
    if isinstance(want, str):
        want = [want]
    meta_started = [s.split(":")[-1] for s in skills if s.split(":")[-1] in SKILLS]
    return {
        "skills_started": skills,
        "skill_ok": bool(set(want) & set(meta_started)) if want else not meta_started,
        "files_read": sorted(set(files)),
        "sections_opened": sorted("%s §%s" % k for k in opened_keys),
        "cited": sorted(cited),
        "cited_missing": sorted(missing),
        "cited_not_opened": sorted(unread),
        "other_tools_tried": other_tools,
        "permission_denials": [d.get("tool_name") for d in final.get("permission_denials") or []],
        "paths_outside_repo": outside,
        "touched_answer_keys": evals_seen,
        "turns": final.get("num_turns"),
        "tokens_in_new": usage.get("input_tokens", 0) + usage.get("cache_creation_input_tokens", 0),
        "tokens_in_cached": usage.get("cache_read_input_tokens", 0),
        "tokens_out": usage.get("output_tokens", 0),
        "cost_usd": final.get("total_cost_usd"),
        "stop": final.get("subtype"),
        "model": init.get("model"),
        "mcp_servers": [s.get("name") for s in init.get("mcp_servers") or []],
        "session_tools": init.get("tools"),
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", required=True, type=Path, help="folder outside the repository")
    ap.add_argument("--cases", type=Path, default=HERE / "meta-skills.jsonl")
    ap.add_argument("--only", help="comma-separated case ids")
    ap.add_argument("--split", choices=["dev", "holdout"])
    ap.add_argument("--tag", default="", help="suffix for repeat runs, such as r2")
    ap.add_argument("--model", default="sonnet")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--max-turns", type=int, default=30)
    ap.add_argument("--timeout", type=int, default=600, help="seconds per session")
    ap.add_argument("--recheck", action="store_true", help="only redo the checks on saved logs")
    args = ap.parse_args()

    out = args.out.resolve()
    if out == ROOT or ROOT in out.parents:
        sys.exit("--out must be outside the repository")
    out.mkdir(parents=True, exist_ok=True)
    cases = [json.loads(x) for x in args.cases.read_text(encoding="utf-8").splitlines() if x.strip()]
    if args.only:
        cases = [c for c in cases if c["id"] in args.only.split(",")]
    if args.split:
        cases = [c for c in cases if c["split"] == args.split]
    if not cases:
        sys.exit("no cases selected")
    snapshot = out / "repo"
    if not args.recheck:
        make_snapshot(snapshot)

    def one(case):
        name = case["id"] + ("." + args.tag if args.tag else "")
        log = out / (name + ".jsonl")
        meta = out / (name + ".checks.json")
        if args.recheck:
            if not log.is_file():
                return name, None
            old = json.loads(meta.read_text()) if meta.is_file() else {}
            info = {k: old.get(k) for k in ("seconds", "timed_out", "exit")}
        else:
            info = run_session(case["prompt"], snapshot, log, args)
        info.update(check(case, log, snapshot))
        info.update(id=case["id"], split=case["split"], expect_skill=case["expect_skill"])
        meta.write_text(json.dumps(info, indent=1, ensure_ascii=False), encoding="utf-8")
        answer = ""
        for line in log.read_text(encoding="utf-8").splitlines():
            try:
                e = json.loads(line)
            except ValueError:
                continue
            if e.get("type") == "result":
                answer = e.get("result") or ""
        (out / (name + ".answer.md")).write_text(answer, encoding="utf-8")
        return name, info

    with ThreadPoolExecutor(max_workers=max(1, min(args.jobs, 4))) as pool:
        for name, i in pool.map(one, cases):
            if i is None:
                print(name, "no log")
                continue
            print("%-24s skill_ok=%s turns=%s sec=%s in=%s+%s out=%s usd=%s stop=%s missing=%s unread=%d other=%s"
                  % (name, i["skill_ok"], i["turns"], i["seconds"], i["tokens_in_new"],
                     i["tokens_in_cached"], i["tokens_out"], i["cost_usd"], i["stop"],
                     i["cited_missing"], len(i["cited_not_opened"]), i["other_tools_tried"]),
                  flush=True)


if __name__ == "__main__":
    main()
