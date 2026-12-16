"""Build <platform>/trees/: the decision trees of <platform>/17-project-runbook.md §2 as data files. Standard library only.

  python3 -I .github/scripts/build_trees.py                      # rewrite the trees/ folder of every platform
  python3 -I .github/scripts/build_trees.py --check             # exit 1 if any trees/ folder is out of date (the checks workflow)
  python3 -I .github/scripts/build_trees.py [--check] --platform tiktok   # one platform only

The module stays the source: every node's text is copied word for word, so the files add no claim of their own.
The script adds structure an agent can walk: node IDs and order, each node's tables as rows, its evidence tags,
the modules it points to, the nodes it refers to, and the facts behind each Sources line, resolved to
fact IDs through <platform>/research/source-maps/17-project-runbook.json (numbers with no fact are listed, not hidden).

Platforms are the entries of PLATFORMS below. A platform differs only in how its module writes nodes, tags,
"Revisit" lines and Sources lines, so a new platform is one more entry (and its trees/ folder is then checked too).
Meta cites once per tree (cites="tree"); TikTok and Google cite under each node (cites="node").
Optional per-platform keys (a platform without them behaves as before): "tree_id" (node ID -> tree ID), "ref_known" (keep only
node references that name a node of this platform's trees), "bare_section" (a link labelled only "2.6" names section 2.6), "updated_label" (the header word before "on:"),
"last_node_sources" (a Sources line after "Revisit this tree if" also counts as the Sources line of the tree's last node, which it covers).
build_llms_txt.py needs no change for a new platform: it lists every <platform>/trees/ folder that exists.
step3_extra-style wording is per platform on purpose; branch wording is derived from the branch nodes found.
"""
import json
import os
import re
import sys
from collections import namedtuple

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODULE = "17-project-runbook"
REPO_BLOB = "https://github.com/1qz2kt/ads-knowledge-public/blob/main/"

Heading = namedtuple("Heading", "id title rest branch")
LINK = re.compile(r"\[([^\]]+)\]\((\d\d-[a-z0-9-]+)\.md(?:#[^)]*)?\)")
FRANGE = re.compile(r"\bF(\d+)(?:\s*[–-]\s*F?(\d+))?\b")

META_LEGEND = ("`M` platform page, `E` Meta engineering, `P` practitioner, `S` social post (a hypothesis), "
               "`A` platform AI assistant, `K` background knowledge, `I` our own reasoning or arithmetic.")

PLATFORMS = {
    "meta": {
        "name": "Meta",
        # **Node 0.1. Title.** rest   /   **Node S1. Title.** rest
        "node": [re.compile(r"^\*\*Node (?P<id>\d+\.\d+|[A-Z]\d+)\. (?P<title>.*?)\*\*\s*(?P<rest>.*)$")],
        "branch": None,
        "ref": re.compile(r"\b[Nn]odes? (\d+\.\d+|[A-Z]\d+)\b"),
        "tag": re.compile(r"`\[([MEPSAKI])(?:[\],])"),
        "revisit": re.compile(r"^\*\*Revisit this tree if:\*\*\s*(.*)$"),
        "revisit_bullets": True,
        "cites": "tree",
        "legend": META_LEGEND,
        "intro_title": "From the module: how to read a tree, and the three example businesses",
        "step1_extra": "",
        "step3_extra": "",
        "branch_word": False,
        "step7": ("To check a claim, look up its facts: `facts` lists the fact IDs behind the tree's `sources` line, "
                  "for example `python3 research-kit/tools/kb_query.py --facts meta/research/facts.jsonl --fid <fact ID>`, "
                  "or resolve one number with `--cite 17-project-runbook F12`. `facts_not_found` lists numbers with no matching fact."),
    },
    "tiktok": {
        "name": "TikTok",
        # **0.1 Title?** rest   /   **S1 Title?** rest   /   **Branch S-Shop: Title.** rest
        "node": [re.compile(r"^\*\*(?P<id>\d+\.\d+|[A-Z]\d+) (?P<title>.*?)\*\*\s*(?P<rest>.*)$")],
        "branch": re.compile(r"^\*\*(?P<title>Branch (?P<id>[A-Z]-[A-Za-z]+): .*?)\*\*\s*(?P<rest>.*)$"),
        "ref": re.compile(r"(?:\b(?:[Nn]odes?|[Bb]ranch) |\()(\d+\.\d+|[ASLM]\d+|[A-Z]-[A-Za-z]+)(?=[\s).,;\]]|$)"),
        "anchors": "17-project-runbook.md",  # in-text "](#..." anchors point into the module; make them module-relative
        "tag": re.compile(r"\[([MEPSAKIT])(?:[\],])"),
        "revisit": re.compile(r"^\*\*Revisit (?:this tree|Tree [A-Z]) if…\*\*\s*(.*)$"),
        "revisit_bullets": False,
        "cites": "node",
        "legend": None,  # read from the table in tiktok/README.md, so the two cannot drift apart
        "intro_title": "From the module: how to read a tree",
        "step1_extra": " (TikTok's module has no separate \"use it when\" line, so `use_when` is the opening text of the section.)",
        "step3_extra": " An ID that is not in this file belongs to the tree whose letter or `0.` prefix it carries (0.x is in tree-0.yaml, S1 in tree-s.yaml). Tree M (module section 2.5) is named in node 0.2 only as \"Section 2.5\", not by a node ID, and the starting node of each tree is `start`.",
        "branch_word": True,
        "step7": ("To check a claim, look up its facts: each node's `sources` is its Sources line from the module, `facts` the fact IDs behind it "
                  "and `facts_not_found` the numbers with no matching fact (a node with an empty `sources` has no Sources line in the module). "
                  "The tree's `revisit_sources` and `revisit_facts` do the same for its \"Revisit this tree if…\" line, and the tree's own `facts` and "
                  "`facts_not_found` are all of them together. For example `python3 research-kit/tools/kb_query.py --facts tiktok/research/facts.jsonl --fid <fact ID>`, "
                  "or resolve one number with `--cite 17-project-runbook F12`."),
    },
    "google": {
        "name": "Google",
        # **S1. Title?** rest   /   **S8. Creative.** rest   /   #### T0.1 Title? (tree 0 uses sub-headings)
        "node": [re.compile(r"^\*\*(?P<id>[SLAC]\d+)\. (?P<title>.*?)\*\*\s*(?P<rest>.*)$"),
                 re.compile(r"^#### (?P<id>T0\.\d+) (?P<title>.*?)(?P<rest>)$")],
        "branch": None,
        "ref": re.compile(r"\b(T0\.\d+|[SLAC]\d+)\b"),
        "ref_known": True,
        "bare_section": True,
        "last_node_sources": True,
        "updated_label": "Corrected",
        "dates_note": "; for Google \"updated\" is the date in the module's \"Corrected on\" header, which can name a correction outside section 2, so it is not the date the trees changed",  # Google's header says "Corrected on", not "Updated on"
        "tree_id": lambda first: "0" if first.startswith("T0.") else first[0],
        "anchors": "17-project-runbook.md",  # in-text "](#..." anchors point into the module; make them module-relative
        "tag": re.compile(r"\[([MEPSAKIT])(?:[\],]| rules)"),
        "revisit": re.compile(r"^\*\*Revisit this tree if\.\.\.\*\*\s*(.*)$"),
        "revisit_bullets": True,
        "cites": "node",
        "legend": None,  # read from the table in google/README.md, so the two cannot drift apart
        "intro_title": "From the module: how to read a tree",
        "step1_extra": " (Google's module has no separate \"use it when\" line, so `use_when` is the opening text of the section; for tree 0 it includes the outline of its four nodes.)",
        "step3_extra": " An ID that is not in this file belongs to the tree whose letter or `T0.` prefix it carries (T0.x is in tree-0.yaml, S1 to S10 in tree-s.yaml, L1 to L10 in tree-l.yaml, A1 to A10 in tree-a.yaml, C1 to C5 in tree-c.yaml). `refers_to` lists only nodes that exist in these files. The starting node of each tree is `start`. Tree 0's branches name whole trees (the outline in its `use_when`: Tree S, L, A, and section 2.5 for calls), not nodes, so `refers_to` does not link them: go to the `start` of the tree named (S1, L1, A1, and C1 for section 2.5).",
        "branch_word": False,
        "step7": ("To check a claim, look up its facts: each node's `sources` is its Sources line from the module, `facts` the fact IDs behind it "
                  "and `facts_not_found` the numbers with no matching fact (an empty `sources` means the module has no Sources line for that node: only L1). In the module the Sources line of a tree's last node comes after \"Revisit this tree if...\" and covers the node and that line, so it is in the node's `sources` and also in the tree's `revisit_sources`. "
                  "The tree's `revisit_sources` and `revisit_facts` do the same for its \"Revisit this tree if...\" line, and the tree's own `facts` and "
                  "`facts_not_found` are all of them together. For example `python3 research-kit/tools/kb_query.py --facts google/research/facts.jsonl --fid <fact ID>`, "
                  "or resolve one number with `--cite 17-project-runbook F12`."),
    },
}


def paths(pid):
    return {"src": os.path.join(ROOT, pid, MODULE + ".md"), "out": os.path.join(ROOT, pid, "trees"),
            "facts": os.path.join(ROOT, pid, "research", "facts.jsonl"),
            "smap": os.path.join(ROOT, pid, "research", "source-maps", MODULE + ".json"),
            "blob": REPO_BLOB + pid + "/", "readme": os.path.join(ROOT, pid, "README.md")}


def slug(heading):
    return re.sub(r"\s", "-", re.sub(r"[^\w\s-]", "", heading.strip().lower()))


def fact_ids(facts_path):
    ids = set()
    for line in open(facts_path, encoding="utf-8"):
        line = line.strip()
        if line:
            ids.add(json.loads(line)["fid"])
    return ids


def resolve(sources, all_ids, smap_path):
    """Sources line -> (fact IDs in citation order, F numbers with no fact), through the module's source map."""
    smap = json.load(open(smap_path, encoding="utf-8")) if os.path.exists(smap_path) else {}
    found, missing = [], []
    for m in FRANGE.finditer(sources):
        for k in range(int(m.group(1)), int(m.group(2) or m.group(1)) + 1):
            fid = (smap.get(f"F{k}") or {}).get("fid")
            if fid in all_ids:
                if fid not in found:
                    found.append(fid)
            else:
                missing.append(f"F{k}")
    return found, missing


def split_tables(lines):
    """Node body -> (text with each table replaced by [table N], tables as {columns, rows})."""
    text, tables, i = [], [], 0
    while i < len(lines):
        if lines[i].startswith("|"):
            block = []
            while i < len(lines) and lines[i].startswith("|"):
                block.append(lines[i])
                i += 1
            cells = [[c.strip() for c in row.strip().strip("|").split("|")] for row in block]
            body = [r for r in cells[1:] if not all(re.fullmatch(r":?-{3,}:?", c) for c in r)]
            tables.append({"columns": cells[0], "rows": body})
            text.append(f"[table {len(tables)}]")
        else:
            text.append(lines[i])
            i += 1
    return "\n".join(text).strip(), tables


def see_also(text, bare_section=False):
    out = []
    for label, module in LINK.findall(text):
        section = label.split(",", 1)[1].strip() if "," in label else ""
        if bare_section and "," not in label and re.fullmatch(r"\d+\.\d+", label.strip()):
            section = label.strip()
        item = {"module": module, "section": section}
        if item not in out:
            out.append(item)
    return out


def ordered_unique(items):
    out = []
    for x in items:
        if x not in out:
            out.append(x)
    return out


def match_node(cfg, line):
    """A node heading -> Heading(id, title, rest, branch), or None."""
    for rx in cfg["node"]:
        m = rx.match(line)
        if m:
            return Heading(m.group("id"), m.group("title"), m.group("rest"), False)
    if cfg["branch"]:
        m = cfg["branch"].match(line)
        if m:
            return Heading(m.group("id"), m.group("title"), m.group("rest"), True)
    return None


def parse(pid):
    cfg, P = PLATFORMS[pid], paths(pid)
    lines = open(P["src"], encoding="utf-8").read().split("\n")
    head = "\n".join(lines[:6])
    verified = re.search(r"Verified on: (\d{4}-\d\d-\d\d)", head)
    updated = re.search(cfg.get("updated_label", "Updated") + r" on: (\d{4}-\d\d-\d\d)", head)
    start = lines.index("## 2. Mechanics")
    end = next(i for i in range(start + 1, len(lines)) if lines[i].startswith("## "))
    blocks, cur = [], None
    for i in range(start + 1, end):
        if lines[i].startswith("### "):
            cur = {"heading": lines[i][4:].strip(), "lines": []}
            blocks.append(cur)
        elif cur is not None:
            cur["lines"].append(lines[i])
    intro_end = next(i for i in range(start + 1, end) if lines[i].startswith("### "))
    intro = "\n".join(lines[start + 1:intro_end]).strip()
    all_ids = fact_ids(P["facts"])
    known = {h.id for b in blocks for x in b["lines"] for h in [match_node(cfg, x)] if h} if cfg.get("ref_known") else set()
    trees = []
    for b in blocks:
        if not any(match_node(cfg, x) for x in b["lines"]):
            continue
        number, title = b["heading"].split(" ", 1)
        use, nodes, revisit, sources, node, mode = [], [], [], "", None, "use"
        revisit_sources = ""
        for line in b["lines"]:
            m, r = match_node(cfg, line), cfg["revisit"].match(line)
            if m:
                node = {"id": m.id, "title": m.title.rstrip("."), "lines": [m.rest] if m.rest else [], "branch": m.branch, "sources": ""}
                nodes.append(node)
                mode = "node"
            elif r:
                mode = "revisit"
                if r.group(1):
                    revisit.append(r.group(1).strip())
            elif line.startswith("Sources:"):
                text = line[len("Sources:"):].strip()
                if cfg["cites"] == "tree":
                    sources, mode = text, "done"
                elif mode == "revisit":
                    revisit_sources, mode = text, "done"
                    if cfg.get("last_node_sources") and not node["sources"]:
                        node["sources"] = text
                elif mode == "node":
                    node["sources"] = text
            elif mode == "use":
                use.append(line)
            elif mode == "node":
                node["lines"].append(line)
            elif mode == "revisit" and cfg["revisit_bullets"] and line.startswith("- "):
                revisit.append(line[2:].strip())
        ids = [n["id"] for n in nodes]
        tree_id = cfg["tree_id"](ids[0]) if "tree_id" in cfg else ids[0].split(".")[0] if "." in ids[0] else ids[0][0]
        out_nodes = []
        for k, n in enumerate(nodes):
            raw = "\n".join(n["lines"]).strip()
            if cfg.get("anchors"):
                raw = raw.replace("](#", "](" + cfg["anchors"] + "#")
            text, tables = split_tables(raw.split("\n"))
            nxt = ids[k + 1] if k + 1 < len(ids) and not nodes[k + 1]["branch"] and not n["branch"] else None
            item = {"id": n["id"], "title": n["title"], "next": nxt}
            if n["branch"]:
                item["kind"] = "branch"
            item.update({"tags": ordered_unique(cfg["tag"].findall(raw + " " + n["title"])),
                         "refers_to": [x for x in ordered_unique(cfg["ref"].findall(raw))
                                       if x != n["id"] and (not cfg.get("ref_known") or x in known)],
                         "see": see_also(raw, cfg.get("bare_section", False)), "text": text})
            if tables:
                item["tables"] = tables
            if cfg["cites"] == "node":
                nf, nm = resolve(n["sources"], all_ids, P["smap"])
                item.update({"sources": n["sources"], "facts": nf, "facts_not_found": nm})
            out_nodes.append(item)
        use_text = re.sub(r"^\*\*Use it when\*\*\s*", "", "\n".join(use).strip())
        if cfg.get("anchors"):
            use_text = use_text.replace("](#", "](" + cfg["anchors"] + "#")
        tree = {
            "id": tree_id, "title": title, "module": MODULE, "section": number,
            "url": f"{P['blob']}{MODULE}.md#{slug(b['heading'])}",
            "verified_on": verified.group(1) if verified else None,
            "updated_on": updated.group(1) if updated else None,
            "use_when": use_text, "start": ids[0], "nodes": out_nodes, "revisit_if": revisit}
        if cfg["cites"] == "tree":
            facts, missing = resolve(sources, all_ids, P["smap"])
            tree.update({"sources": sources, "facts": facts, "facts_not_found": missing})
        else:
            rf, rm = resolve(revisit_sources, all_ids, P["smap"])
            facts = ordered_unique([f for n in out_nodes for f in n["facts"]] + rf)
            missing = ordered_unique([f for n in out_nodes for f in n["facts_not_found"]] + rm)
            tree.update({"revisit_sources": revisit_sources, "revisit_facts": rf, "facts": facts, "facts_not_found": missing})
        trees.append(tree)
    return intro, trees


# --- a small YAML writer: block mappings and lists, "|-" blocks for multi-line text, JSON-style quoted strings
# (valid YAML) for everything else, so the output is deterministic and needs no library.
def scalar(v):
    if v is None:
        return "null"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, int):
        return str(v)
    return json.dumps(v, ensure_ascii=False)


def flat(v):
    return v is None or isinstance(v, (str, int, bool)) and "\n" not in str(v)


def emit(v, indent=0):
    pad = " " * indent
    out = []
    if isinstance(v, dict):
        for k, x in v.items():
            if isinstance(x, str) and "\n" in x:
                out.append(f"{pad}{k}: |-")
                out.extend((pad + "  " + ln) if ln else "" for ln in x.split("\n"))
            elif isinstance(x, list) and all(flat(i) for i in x):
                out.append(f"{pad}{k}: [{', '.join(scalar(i) for i in x)}]")
            elif isinstance(x, (dict, list)):
                out.append(f"{pad}{k}:")
                out.extend(emit(x, indent + 2))
            else:
                out.append(f"{pad}{k}: {scalar(x)}")
    elif isinstance(v, list):
        for x in v:
            if isinstance(x, dict):
                sub = emit(x, indent + 2)
                out.append(pad + "- " + sub[0].lstrip())
                out.extend(sub[1:])
            elif isinstance(x, list) and all(flat(i) for i in x):
                out.append(f"{pad}- [{', '.join(scalar(i) for i in x)}]")
            elif isinstance(x, str) and "\n" in x:
                out.append(f"{pad}- |-")
                out.extend((pad + "  " + ln) if ln else "" for ln in x.split("\n"))
            else:
                out.append(f"{pad}- {scalar(x)}")
    return out


HEADER = ("# Generated from {p}/{m}.md section {s} by .github/scripts/build_trees.py. Do not edit by hand:\n"
          "# change the module, then run the script. Format and how to walk a tree: README.md in this folder.\n")


def tag_legend(pid):
    """Meta: the fixed one-line legend. Others: the tag table of <platform>/README.md, row for row."""
    cfg = PLATFORMS[pid]
    if cfg["legend"]:
        return cfg["legend"]
    text = open(paths(pid)["readme"], encoding="utf-8").read()
    rows = re.findall(r"^\| (\[[A-Z]\]) \| (.*) \|$", text, re.M)
    if not rows:
        sys.exit(f"{pid}/README.md has no evidence-tag table")
    return rows


def tags_text(pid):
    """(sentence for step 4, extra section after the steps). Meta keeps its one-line legend and no extra section."""
    cfg = PLATFORMS[pid]
    legend = tag_legend(pid)
    if isinstance(legend, str):
        return legend, ""
    table = "\n".join(f"| {t} | {m} |" for t, m in legend)
    return (f"the tags are those of the [{cfg['name']} README](../README.md#evidence-tags), copied below.",
            f"## Evidence tags (copied from the {cfg['name']} README)\n\n| Tag | Meaning |\n|---|---|\n{table}\n\n")


def readme(pid, intro, trees):
    cfg = PLATFORMS[pid]
    step4, tags_block = tags_text(pid)
    def count(t):
        b = sum(1 for n in t["nodes"] if n.get("kind") == "branch")
        return f"{len(t['nodes']) - b} + {b} branch" if b else len(t["nodes"])
    branches = [n["id"] for t in trees for n in t["nodes"] if n.get("kind") == "branch"]
    step3 = cfg["step3_extra"]
    if cfg["branch_word"] and branches:
        step3 += (f" A node with `kind: \"branch\"` (the module's \"Branch {branches[0]}\") is entered from the node that names it, "
                  "so its `next` is null and the node before it has `next: null` too; a node without `kind` is an ordinary node.")
    rows = "\n".join(f"| [{t['id']}](tree-{t['id'].lower()}.yaml) | {t['title']} | {t['section']} | {count(t)} | "
                     f"{len(t['facts'])} | {t['start']} |" for t in trees)
    return f"""# {cfg['name']} decision trees as data

Generated from [17-project-runbook](../{MODULE}.md) section 2 by `.github/scripts/build_trees.py`; do not edit by hand. The module is the source: change it, then run `python3 -I .github/scripts/build_trees.py`. Checked {trees[0]['verified_on']}, updated {trees[0]['updated_on']} (the module's own dates{cfg.get('dates_note', '')}).

| Tree | What it decides | Module section | Nodes | Facts cited | Start at |
|---|---|---|---|---|---|
{rows}

## How to walk a tree (people and agents)

1. Read `use_when` to confirm the tree fits the question.{cfg['step1_extra']}
2. Start at `start`. At each node, read `title` and `text`; where the text says `[table N]`, read the node's `tables[N-1]` (each row is one case, under `columns`). The text gives each branch with its reason and evidence tag.
3. Go to `next` unless the text sends you elsewhere: `refers_to` lists the nodes it names, and `see` the module sections that explain a step (module, section).{step3}
4. Read `tags` before relying on a node: {step4}
5. Finish with `revisit_if`: the evidence that would change a branch. A tree records today's reasons, not a permanent rule.
6. Module links inside `text` are relative to `{pid}/` (the module's own folder).
7. {cfg['step7']}

{tags_block}Answer with the node ID and the module section, for example "tree S, node S6 (17-project-runbook §2.2) [M]", and give the date above.

## {cfg['intro_title']}

{intro}
"""


def build(pid):
    intro, trees = parse(pid)
    intro = re.sub(r"\]\((\d\d-[a-z0-9-]+\.md)", r"](../\1", intro)  # module links, seen from <platform>/trees/
    files = {"README.md": readme(pid, intro, trees)}
    for t in trees:
        files[f"tree-{t['id'].lower()}.yaml"] = HEADER.format(p=pid, m=MODULE, s=t["section"]) + "\n".join(emit(t)) + "\n"
    return files, trees


def main():
    args = sys.argv[1:]
    if "--platform" in args and args.index("--platform") == len(args) - 1:
        sys.exit("--platform needs a name: " + ", ".join(PLATFORMS))
    only = args[args.index("--platform") + 1] if "--platform" in args else None
    if only and only not in PLATFORMS:
        sys.exit(f"unknown platform {only}; known: {', '.join(PLATFORMS)}")
    problems = []
    for pid in ([only] if only else list(PLATFORMS)):
        P = paths(pid)
        files, trees = build(pid)
        out = P["out"]
        have = set(os.listdir(out)) if os.path.isdir(out) else set()
        if "--check" in args:
            stale = sorted(n for n in files if not os.path.exists(os.path.join(out, n))
                           or open(os.path.join(out, n), encoding="utf-8").read() != files[n])
            extra = sorted(have - set(files))
            if stale or extra:
                problems.append(f"{pid}/trees is out of date (changed: {stale}, not generated: {extra})")
            else:
                print(f"{pid}/trees is up to date")
            continue
        os.makedirs(out, exist_ok=True)
        for n in have - set(files):
            os.remove(os.path.join(out, n))
        for n, text in files.items():
            with open(os.path.join(out, n), "w", encoding="utf-8") as f:
                f.write(text)
        for t in trees:
            print(f"{pid} tree {t['id']}: {len(t['nodes'])} nodes, {sum(len(n.get('tables', [])) for n in t['nodes'])} tables, "
                  f"{len(t['facts'])} facts, {len(t['facts_not_found'])} citations without a fact")
    if problems:
        sys.exit("; ".join(problems) + ": run python3 -I .github/scripts/build_trees.py and commit the result")


if __name__ == "__main__":
    main()
