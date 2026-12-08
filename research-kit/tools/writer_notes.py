#!/usr/bin/env python3
"""Save the part writers' replies from a kb-draft.js run (missing facts, unreconciled points) as a gap list.

  python3 writer_notes.py OUTPUT_JSON PLATFORM OUT.md
OUTPUT_JSON is the workflow task output file ({"result": [{module, parts:[...], frame}]}).
"""
import json
import sys

if len(sys.argv) != 4 or sys.argv[1] in ("-h", "--help"):
    print(__doc__)
    sys.exit(0 if sys.argv[1:2] in (["-h"], ["--help"]) else 2)
src, platform, out = sys.argv[1:4]
data = json.load(open(src))["result"]
lines = [f"# Writer notes: facts missing from the packs and points not reconciled ({platform} drafting)", "",
         "Raw reports from the part writers. Use them as the gap list for the next research round.", ""]
for m in data:
    if not m:
        continue
    lines.append(f"## {m['module']}  (frame: {m.get('frame', '')})")
    for k, p in enumerate(m.get("parts") or [], 1):
        lines += [f"### part {k}", str(p).strip(), ""]
open(out, "w").write("\n".join(lines))
print(f"{len(data)} modules, {sum(len(m.get('parts') or []) for m in data if m)} parts -> {out}")
