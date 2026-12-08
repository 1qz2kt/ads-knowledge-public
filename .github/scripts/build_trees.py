"""Build meta/trees/: the decision trees of meta/17-project-runbook.md §2 as data files. Standard library only.

  python3 -I .github/scripts/build_trees.py           # rewrite meta/trees/ from the module
  python3 -I .github/scripts/build_trees.py --check   # exit 1 if meta/trees/ is out of date (the checks workflow)

The module stays the source: every node's text is copied word for word, so the files add no claim of their own.
The script adds structure an agent can walk: node IDs and order, each node's tables as rows, its evidence tags,
the modules it points to, the nodes it refers to, and the facts behind each tree's Sources line, resolved to
fact IDs in meta/research/facts.jsonl (citations with no matching fact are listed, not hidden).
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODULE = "17-project-runbook"
SRC = os.path.join(ROOT, "meta", MODULE + ".md")
OUT = os.path.join(ROOT, "meta", "trees")
FACTS = os.path.join(ROOT, "meta", "research", "facts.jsonl")
BLOB = "https://github.com/1qz2kt/ads-knowledge-public/blob/main/meta/"

NODE = re.compile(r"^\*\*Node (\d+\.\d+|[A-Z]\d+)\. (.*?)\*\*\s*(.*)$")
REVISIT = re.compile(r"^\*\*Revisit this tree if:\*\*\s*(.*)$")
TAG = re.compile(r"`\[([MEPSAKI])(?:[\],])")
LINK = re.compile(r"\[([^\]]+)\]\((\d\d-[a-z0-9-]+)\.md(?:#[^)]*)?\)")
NODE_REF = re.compile(r"\b[Nn]odes? (\d+\.\d+|[A-Z]\d+)\b")
V1REF = re.compile(r"\b(T\d\d)(?:-[A-Z])?\s+([a-z][a-z0-9-]*)#((?:F\d+(?:[–-]F?\d+)?(?:,\s*)?)+)")


def slug(heading):
    return re.sub(r"\s", "-", re.sub(r"[^\w\s-]", "", heading.strip().lower()))


def expand(spec):
    out = []
    for part in re.split(r",\s*", spec.strip().rstrip(",")):
        m = re.match(r"F(\d+)(?:[–-]F?(\d+))?$", part.strip())
        if m:
            a, b = int(m.group(1)), int(m.group(2) or m.group(1))
            out.extend(range(a, b + 1))
    return out


def fact_ids():
    ids = []
    for line in open(FACTS, encoding="utf-8"):
        line = line.strip()
        if line:
            ids.append(json.loads(line)["fid"])
    return ids


def resolve(sources, all_ids):
    """Sources line -> (fact IDs in citation order, citations with no fact)."""
    by_prefix = {}
    for fid in all_ids:
        m = re.match(r"(v1-T\d\d-[a-z0-9-]+?-F\d+-)", fid)
        if m:
            by_prefix.setdefault(m.group(1), []).append(fid)
    found, missing = [], []
    for m in V1REF.finditer(sources):
        topic, lane, spec = m.groups()
        for k in expand(spec):
            pre = f"v1-{topic}-{lane}-F{k}-"
            hits = by_prefix.get(pre, [])
            if hits:
                found.extend(h for h in hits if h not in found)
            else:
                missing.append(f"{topic} {lane}#F{k}")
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


def see_also(text):
    out = []
    for label, module in LINK.findall(text):
        section = label.split(",", 1)[1].strip() if "," in label else ""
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


def parse():
    lines = open(SRC, encoding="utf-8").read().split("\n")
    head = "\n".join(lines[:6])
    verified = re.search(r"Verified on: (\d{4}-\d\d-\d\d)", head)
    updated = re.search(r"Updated on: (\d{4}-\d\d-\d\d)", head)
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
    all_ids = fact_ids()
    trees = []
    for b in blocks:
        if not any(NODE.match(x) for x in b["lines"]):
            continue
        number, title = b["heading"].split(" ", 1)
        use, nodes, revisit, sources, node, mode = [], [], [], "", None, "use"
        for line in b["lines"]:
            m, r = NODE.match(line), REVISIT.match(line)
            if m:
                node = {"id": m.group(1), "title": m.group(2).rstrip("."), "lines": [m.group(3)] if m.group(3) else []}
                nodes.append(node)
                mode = "node"
            elif r:
                mode = "revisit"
                if r.group(1):
                    revisit.append(r.group(1).strip())
            elif line.startswith("Sources:"):
                sources, mode = line[len("Sources:"):].strip(), "done"
            elif mode == "use":
                use.append(line)
            elif mode == "node":
                node["lines"].append(line)
            elif mode == "revisit" and line.startswith("- "):
                revisit.append(line[2:].strip())
        ids = [n["id"] for n in nodes]
        tree_id = ids[0].split(".")[0] if "." in ids[0] else ids[0][0]
        facts, missing = resolve(sources, all_ids)
        out_nodes = []
        for k, n in enumerate(nodes):
            raw = "\n".join(n["lines"]).strip()
            text, tables = split_tables(raw.split("\n"))
            item = {"id": n["id"], "title": n["title"], "next": ids[k + 1] if k + 1 < len(ids) else None,
                    "tags": ordered_unique(TAG.findall(raw + " " + n["title"])),
                    "refers_to": [x for x in ordered_unique(NODE_REF.findall(raw)) if x != n["id"]],
                    "see": see_also(raw), "text": text}
            if tables:
                item["tables"] = tables
            out_nodes.append(item)
        use_text = re.sub(r"^\*\*Use it when\*\*\s*", "", "\n".join(use).strip())
        trees.append({
            "id": tree_id, "title": title, "module": MODULE, "section": number,
            "url": f"{BLOB}{MODULE}.md#{slug(b['heading'])}",
            "verified_on": verified.group(1) if verified else None,
            "updated_on": updated.group(1) if updated else None,
            "use_when": use_text, "start": ids[0], "nodes": out_nodes, "revisit_if": revisit,
            "sources": sources, "facts": facts, "facts_not_found": missing})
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


HEADER = ("# Generated from meta/{m}.md section {s} by .github/scripts/build_trees.py. Do not edit by hand:\n"
          "# change the module, then run the script. Format and how to walk a tree: README.md in this folder.\n")


def readme(intro, trees):
    rows = "\n".join(f"| [{t['id']}](tree-{t['id'].lower()}.yaml) | {t['title']} | {t['section']} | {len(t['nodes'])} | "
                     f"{len(t['facts'])} | {t['start']} |" for t in trees)
    return f"""# Meta decision trees as data

Generated from [17-project-runbook](../{MODULE}.md) section 2 by `.github/scripts/build_trees.py`; do not edit by hand. The module is the source: change it, then run `python3 -I .github/scripts/build_trees.py`. Checked {trees[0]['verified_on']}, updated {trees[0]['updated_on']} (the module's own dates).

| Tree | What it decides | Module section | Nodes | Facts cited | Start at |
|---|---|---|---|---|---|
{rows}

## How to walk a tree (people and agents)

1. Read `use_when` to confirm the tree fits the question.
2. Start at `start`. At each node, read `title` and `text`; where the text says `[table N]`, read the node's `tables[N-1]` (each row is one case, under `columns`). The text gives each branch with its reason and evidence tag.
3. Go to `next` unless the text sends you elsewhere: `refers_to` lists the nodes it names, and `see` the module sections that explain a step (module, section).
4. Read `tags` before relying on a node: `M` platform page, `E` Meta engineering, `P` practitioner, `S` social post (a hypothesis), `A` platform AI assistant, `K` background knowledge, `I` our own reasoning or arithmetic.
5. Finish with `revisit_if`: the evidence that would change a branch. A tree records today's reasons, not a permanent rule.
6. Module links inside `text` are relative to `meta/` (the module's own folder).
7. To check a claim, look up its facts: `facts` lists the fact IDs behind the tree's `sources` line, for example `python3 research-kit/tools/kb_query.py --facts meta/research/facts.jsonl --fid <fact ID>`. `facts_not_found` lists citations with no matching fact.

Answer with the node ID and the module section, for example "tree S, node S6 (17-project-runbook §2.2) [M]", and give the date above.

## From the module: how to read a tree, and the three example businesses

{intro}
"""


def build():
    intro, trees = parse()
    intro = re.sub(r"\]\((\d\d-[a-z0-9-]+\.md)", r"](../\1", intro)  # module links, seen from meta/trees/
    files = {"README.md": readme(intro, trees)}
    for t in trees:
        files[f"tree-{t['id'].lower()}.yaml"] = HEADER.format(m=MODULE, s=t["section"]) + "\n".join(emit(t)) + "\n"
    return files, trees


def main():
    files, trees = build()
    have = set(os.listdir(OUT)) if os.path.isdir(OUT) else set()
    if "--check" in sys.argv:
        stale = sorted(n for n in files if not os.path.exists(os.path.join(OUT, n))
                       or open(os.path.join(OUT, n), encoding="utf-8").read() != files[n])
        extra = sorted(have - set(files))
        if stale or extra:
            sys.exit(f"meta/trees is out of date (changed: {stale}, not generated: {extra}): "
                     "run python3 -I .github/scripts/build_trees.py and commit the result")
        print("meta/trees is up to date")
        return
    os.makedirs(OUT, exist_ok=True)
    for n in have - set(files):
        os.remove(os.path.join(OUT, n))
    for n, text in files.items():
        with open(os.path.join(OUT, n), "w", encoding="utf-8") as f:
            f.write(text)
    for t in trees:
        print(f"tree {t['id']}: {len(t['nodes'])} nodes, {sum(len(n.get('tables', [])) for n in t['nodes'])} tables, "
              f"{len(t['facts'])} facts, {len(t['facts_not_found'])} citations without a fact")


if __name__ == "__main__":
    main()
