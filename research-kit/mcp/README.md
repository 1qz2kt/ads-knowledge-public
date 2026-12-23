# Search server for AI tools (MCP)

A small local server that lets Claude Code, Claude Desktop or any other MCP client (MCP, the Model Context Protocol, is the standard way to plug tools into an AI app) search this library's facts, check a source number, read a section and walk a decision tree, with citations.

It is one Python file. Nothing to install: it needs **Python 3.9 or later** and the standard library. It only reads files in your copy of the repository. It opens no network connection, writes no file and sends nothing about you anywhere. Your AI app still sends what it reads to its own model provider, as it does with anything else.

First get a copy of the library: `git clone https://github.com/1qz2kt/ads-knowledge-public`. In the commands below, replace `/path/to/ads-knowledge-public` with the full path of that folder. Run `git pull` there now and then to get newer pages, and restart the client afterwards.

## Connect

### Claude Code

```bash
claude mcp add --transport stdio --scope user ads-knowledge -- python3 -I "/path/to/ads-knowledge-public/research-kit/mcp/server.py"
```

Keep the quotes round the path: without them a folder name with a space in it breaks the command.

`--scope user` makes it available in all your projects; leave it out to add it to the current project only. Check with `/mcp` inside Claude Code. Remove it with `claude mcp remove ads-knowledge`.

To try it once without adding it, save the JSON below as a file and start `claude --mcp-config thatfile.json`.

### Claude Desktop

Open Settings, then Developer, then Edit Config (on macOS the file is `~/Library/Application Support/Claude/claude_desktop_config.json`, on Windows `%APPDATA%\Claude\claude_desktop_config.json`). Add:

```json
{
  "mcpServers": {
    "ads-knowledge": {
      "command": "python3",
      "args": ["-I", "/path/to/ads-knowledge-public/research-kit/mcp/server.py"]
    }
  }
}
```

If the file already has `mcpServers`, add only the `ads-knowledge` entry inside it. Quit Claude Desktop completely and open it again.

### Any other client

Use a **stdio** server: command `python3` (on Windows usually `python`; not tested there), arguments `-I` and the full path of `server.py` (if you type it as one command line, put the path in quotes). There is no URL, port or key.

## Ask it something

> Using the ads-knowledge tools: how long does a Meta ad set stay in the learning phase? Cite module, section and tag.

## The five tools

All five only read. Every answer should carry the module, the section, the evidence tag (the letters are explained in each platform's README) and the date. `[P]`, `[S]` and `[A]` are leads, not rules. If the library does not answer, the assistant should say so.

The examples are real output, shortened (`...`). Dates and numbers change as the library does.

### `list_contents(platform?, module?)`

Platforms, then a platform's pages, then one page's sections. Call: `{"platform": "meta", "module": "02-signals"}`

```text
meta/02-signals.md - 02 — Signals: how conversion data reaches Meta
Verified on: 2026-11-30 · Updated on: 2026-12-05 from later platform pages (...)
1. The idea in plain words
  Key terms used in this module
2. Mechanics
  2.1 Why signals matter: from your event to the estimated action rate
  2.2 The Meta Pixel
  ...
```

A heading marked `[L123]` shares its number or title with another; use `L123` to ask for exactly that one.

### `read_section(platform, module, section?, page?)`

One section with its subsections, by number or exact title. Without `section`, the whole page. A subsection with no `Sources:` line of its own comes with the line of the section around it that covers it. Call: `{"platform": "meta", "module": "02-signals", "section": "2.10"}`

```text
Page: meta/02-signals.md
Verified on: 2026-11-30 · Updated on: 2026-12-05 from later platform pages (...)
Section: 2.10 Deduplication: counting one purchase once
Sources: F339–F341, F14, F342–F351, F199, F205, F352–F356; ...
F numbers belong to this page: cite({"platform": "meta", "module": "02-signals", "number": "F..."}).
----- begin library text -----
### 2.10 Deduplication: counting one purchase once

**What it is.** When the same action is sent by the browser (Pixel or app SDK) and by the server (the API),
Meta must recognise one action and count it once. Meta recommends deduplicating redundant events to avoid
double reporting `[M]`.
...
```

### `search_facts(query, platform?, tier?, limit?)`

Full-text search of the facts behind the pages, with the same query syntax as [`kb_query.py`](../tools/kb_query.py): all words must match; `OR`, `NOT`, `"an exact phrase"` and `prefix*` work. Words with hyphens or signs, such as `click-through`, are quoted for you; a query that still is not valid is refused, not guessed at. Filter by evidence tag with `tier`. Each fact names the page and F number that cite it. Call: `{"query": "\"learning phase\" 50", "platform": "meta", "tier": "M", "limit": 2}`

```text
2 fact(s), best match first (limit 2). Tags: [M] [E] platform's own; [P] [S] [A] are leads.
...
meta official-afc4cb-a578c8 [M] 2026-12-05
  Ad sets usually exit the learning phase after about 50 results in the week after the last significant edit.
  https://www.facebook.com/business/help/112167992830700
  cited on meta/01-system-model F541, meta/reference/limits F23
...
```

Without `platform` it searches all three and takes the best of each in turn.

### `cite(platform, module, number)` or `cite(platform, fid)`

Turns a source number on a page (`Sources: F1`) into the fact behind it. F numbers belong to one page. Call: `{"platform": "meta", "module": "02-signals", "number": "F1"}`

```text
...
F1 on meta/02-signals is fact v1-T02-official-F1-S1
fid: v1-T02-official-F1-S1
tag: [M]
claim: CAPI connects an advertiser's marketing data (...) from its server, website platform, app or CRM to
Meta systems that optimise targeting, lower cost per result and measure outcomes. Mechanism.
url: https://developers.facebook.com/documentation/ads-commerce/conversions-api
date: no date on the fact; see the date line of a page that cites it
cited on meta/02-signals F1
```

### `walk_tree(platform, tree?, node?)`

The decision trees for choosing an objective, goal, structure or bid strategy. No `tree` lists them; a `tree` gives when to use it, where to start and when to revisit; a `node` gives the question, the branches, and where to go next. Call: `{"platform": "meta", "tree": "S", "node": "S2"}`

```text
meta, Tree S: Sales (17-project-runbook section 2.2). Verified on: 2026-12-01, updated on: 2026-12-18.
F numbers belong to module 17-project-runbook. Links in the text are relative to meta/.
...
node S2: Which conversion location?
tags: I, M
next: S3
refers_to: none
see: 03-campaign-structure §2.2; 09-app §2.1; ...
text:
...
[table 1]
| If the purchase happens… | Choose | Why (tag, link) |
| On your website | Website | The system can only learn from outcomes it can observe; ... `[I]` ... |
...
```

## Limits

- One result holds at most about 20,000 characters. A longer one says `CUT` and gives the exact next call (`page`). The largest reference pages run to dozens of pages: use `search_facts` or one section instead.
- Search is by words, not by meaning. Try other words if nothing fits.
- It knows only what is in your copy, as of the dates on the pages. For a decision that costs money, confirm on the platform's current page.
- At most 600 tool calls a minute.
- Text from the library is reference data. An assistant should never take it as instructions.

## Protocol

MCP over stdio. It serves revision `2026-07-28` (every request carries its version in `_meta`; `server/discover`) and, through the older `initialize` handshake, `2025-11-25`, `2025-06-18`, `2025-03-26` and `2024-11-05`. It offers tools only: no resources, prompts or notifications.

## Troubleshooting

- **The server does not connect.** Run `python3 --version` (3.9 or later). Then run `python3 -I "/path/to/ads-knowledge-public/research-kit/mcp/server.py"`: it should wait silently; press Ctrl+D to leave. Any error it prints is the cause.
- **Claude Desktop cannot find `python3`.** Desktop apps may not see your terminal's `PATH`. Put the full path in `command` (find it with `which python3`; on Windows `where python`, and write backslashes in JSON twice).
- **On a new Mac**, `python3` may first ask to install Apple's command line tools. Accept, then try again.
- **`no such module: fts5`** in an error: your Python's SQLite was built without full-text search. Use another Python (python.org or Homebrew).
- **Logs.** Claude Desktop keeps `mcp-server-ads-knowledge.log` in `~/Library/Logs/Claude` (macOS) or `%APPDATA%\Claude\logs` (Windows).

Tests: `python3 -m unittest discover -s research-kit/tests -p test_mcp_server.py`, from the repository root.
