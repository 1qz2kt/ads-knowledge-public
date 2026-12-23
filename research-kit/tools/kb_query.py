#!/usr/bin/env python3
"""Search a knowledge base's facts.

Two modes:
  1. --facts FILE.jsonl  search a platform's research/facts.jsonl directly (no build step).
  2. default             search research/kb.sqlite built by build_kb_db.py (Meta topic files);
                         point at it with --db.

Examples with a facts file (run from the repository root):
  python3 research-kit/tools/kb_query.py --facts meta/research/facts.jsonl "learning phase 50"
  python3 research-kit/tools/kb_query.py --facts google/research/facts.jsonl "enhanced conversions" --tier M
  python3 research-kit/tools/kb_query.py --facts tiktok/research/facts.jsonl --fid official-8d3f9f-be6cb3
  python3 research-kit/tools/kb_query.py --facts google/research/facts.jsonl --cite 02-signals F181

Examples with kb.sqlite (python3 research-kit/tools/build_kb_db.py meta  builds meta/research/kb.sqlite):
  python3 research-kit/tools/kb_query.py --db meta/research/kb.sqlite "learning phase 50"   # facts, best matches
  python3 research-kit/tools/kb_query.py --db meta/research/kb.sqlite "default attribution" --tier M      # only Meta-official facts
  python3 research-kit/tools/kb_query.py --db meta/research/kb.sqlite "cost cap" --in passages --file 04   # module/rulings text
  python3 research-kit/tools/kb_query.py --db meta/research/kb.sqlite "budget cap" --in items             # conflicts, unverified, gaps
  python3 research-kit/tools/kb_query.py --db meta/research/kb.sqlite --source T03 S29                     # one source's details
  python3 research-kit/tools/kb_query.py --db meta/research/kb.sqlite --sql "select tier,count(*) from facts group by tier"
Query syntax is SQLite FTS5: words are ANDed; use OR, "exact phrase", prefix*.
Output is one compact line per hit, cut to --width characters.
"""
import os as _os, sys as _sys
# research-kit/tools holds select.py, which would shadow the standard library "select" module
# when this script runs without -I; drop this folder from the import path first.
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_sys.path[:] = [p for p in _sys.path if _os.path.abspath(p or _os.getcwd()) != _HERE]
import argparse, json, os, re, sqlite3, sys

DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'kb.sqlite')


FTS_TOKEN = re.compile(r'"(?:[^"]|"")*"\*?|[()]|[^\s()"]+|"')


def quote_words(query):
    """Quote only the words FTS5 cannot read bare. AND, OR, NOT, phrases and brackets stay as written.

    Anything that cannot be rewritten without changing its meaning (a leading "-", NEAR, an unmatched
    quote) is left alone, so it still fails. The same function is in mcp/server.py.
    """
    if re.search(r"\bNEAR\s*\(", query):
        return query

    def quote(match):
        token = match.group(0)
        if token[0] in '"()-' or token in ("+", "AND", "OR", "NOT"):
            return token
        column = re.match(r"(claim|quote|notes):", token)
        head = column.group(0) if column else ""
        word, star = token[len(head):], ""
        if word.endswith("*"):
            word, star = word[:-1], "*"
        if word and not re.match(r"\^?[A-Za-z0-9_\u0080-\U0010ffff]+\Z", word):
            word = '"%s"' % word
        return head + word + star

    return FTS_TOKEN.sub(quote, query)


def runnable(c, table, q):
    """q if FTS5 accepts it, else q with the odd words quoted; exit if that fails too."""
    for attempt in (q, quote_words(q)):
        try:
            c.execute(f'select 1 from {table} where {table} match ? limit 1', [attempt]).fetchall()
        except sqlite3.OperationalError:
            continue
        if attempt == q or re.search(r'\w', attempt):
            return attempt
    sys.exit(f'bad query {q!r}: nothing was searched. Use words, a OR b, a NOT b, "an exact phrase" or prefix*; '
             'put quotes round a word that starts with "-".')


def facts_mode(o):
    """Search a facts.jsonl file with an in-memory SQLite FTS5 index."""
    cut = lambda s: (s or '').replace('\n', ' ')[:o.width]
    rows = [json.loads(l) for l in open(o.facts, encoding='utf-8') if l.strip()]
    if o.cite:
        module, num = o.cite
        smap = os.path.join(os.path.dirname(os.path.abspath(o.facts)), 'source-maps', module.replace('.md', '') + '.json')
        if not os.path.exists(smap):
            sys.exit(f'no source map {smap}')
        entry = json.load(open(smap, encoding='utf-8')).get(num.upper())
        if not entry:
            sys.exit(f'{num} not in {smap}')
        print(f"{num.upper()} -> {entry.get('fid')} [{entry.get('tier')}] {entry.get('url')}")
        o.fid = entry.get('fid')
    if o.fid:
        hits = [r for r in rows if r.get('fid') == o.fid]
        for r in hits:
            for k in ('fid', 'tier', 'topic', 'claim', 'quote', 'url', 'verified_at', 'd', 'notes'):
                if r.get(k):
                    print(f'{k}: {r[k]}')
            print()
        if not hits:
            sys.exit(f'fact {o.fid} not found')
        return
    q = ' '.join(o.q)
    if not q:
        sys.exit('give a query, --fid or --cite')
    c = sqlite3.connect(':memory:')
    c.execute("create virtual table f using fts5(claim, quote, notes, fid UNINDEXED, tier UNINDEXED, "
              "topic UNINDEXED, url UNINDEXED, tokenize='porter unicode61')")
    c.executemany('insert into f values(?,?,?,?,?,?,?)',
                  [(r.get('claim', ''), r.get('quote', ''), r.get('notes', ''), r.get('fid', ''),
                    r.get('tier', ''), r.get('topic', ''), r.get('url', '')) for r in rows])
    q = runnable(c, 'f', q)
    sql, args = 'select topic, fid, tier, claim, url from f where f match ?', [q]
    if o.tier: sql += ' and tier like ?'; args.append(f'%{o.tier}%')
    if o.topic: sql += ' and topic=?'; args.append(o.topic)
    sql += ' order by bm25(f) limit ?'; args.append(o.limit)
    for t, fid, tier, claim, url in c.execute(sql, args):
        print(f'{t} {fid} [{tier}] :: {cut(claim)} <{url}>')

def main():
    a = argparse.ArgumentParser()
    a.add_argument('q', nargs='*')
    a.add_argument('--in', dest='where', default='facts', choices=['facts', 'passages', 'items'])
    a.add_argument('--tier', help='facts: tier filter, e.g. M or E (substring match)')
    a.add_argument('--topic', help='e.g. T03')
    a.add_argument('--file', help='passages: substring of file name, e.g. 04 or rulings')
    a.add_argument('--limit', type=int, default=15)
    a.add_argument('--width', type=int, default=260)
    a.add_argument('--source', nargs=2, metavar=('TOPIC', 'SID'))
    a.add_argument('--sql')
    a.add_argument('--db', default=DB, help='kb.sqlite to search (default: next to this tools folder)')
    a.add_argument('--facts', help='search this facts.jsonl instead of kb.sqlite')
    a.add_argument('--fid', help='with --facts: print one fact in full by its fact ID')
    a.add_argument('--cite', nargs=2, metavar=('MODULE', 'FNUM'),
                   help='with --facts: resolve a Sources number, e.g. 02-signals F181, through research/source-maps/')
    o = a.parse_args()
    if o.facts:
        return facts_mode(o)
    if not os.path.exists(o.db):
        sys.exit(f'no database at {o.db}: build it with build_kb_db.py, or use --facts FILE.jsonl')
    c = sqlite3.connect(o.db)
    cut = lambda s: (s or '').replace('\n', ' ')[:o.width]
    if o.sql:
        for r in c.execute(o.sql):
            print(' | '.join(cut(str(x)) for x in r))
        return
    if o.source:
        for r in c.execute('select topic,lane,sid,title,publisher,url,published,tier from sources where topic=? and sid=?', o.source):
            print(' | '.join(str(x) for x in r))
        return
    q = ' '.join(o.q)
    if not q:
        sys.exit('give a query')
    q = runnable(c, o.where + '_fts', q)
    if o.where == 'facts':
        sql = ('select f.topic, f.lane, f.fid, f.tier, f.src, f.conf, f.claim from facts_fts '
               'join facts f on f.topic=facts_fts.topic and f.lane=facts_fts.lane and f.fid=facts_fts.fid '
               'where facts_fts match ?')
        args = [q]
        if o.tier: sql += ' and f.tier like ?'; args.append(f'%{o.tier}%')
        if o.topic: sql += ' and f.topic=?'; args.append(o.topic)
        sql += ' order by bm25(facts_fts) limit ?'; args.append(o.limit)
        for t, lane, fid, tier, src, conf, claim in c.execute(sql, args):
            print(f'{t} {lane}#{fid} [{tier}] {src} {conf} :: {cut(claim)}')
    elif o.where == 'passages':
        sql = 'select file, line, heading, text from passages_fts where passages_fts match ?'
        args = [q]
        if o.file: sql += ' and file like ?'; args.append(f'%{o.file}%')
        sql += ' order by bm25(passages_fts) limit ?'; args.append(o.limit)
        for f, line, h, text in c.execute(sql, args):
            print(f'{f}:{line} [{cut(h)[:50]}] {cut(text)}')
    else:
        sql = 'select topic, lane, iid, kind, text from items_fts where items_fts match ?'
        args = [q]
        if o.topic: sql += ' and topic=?'; args.append(o.topic)
        sql += ' order by bm25(items_fts) limit ?'; args.append(o.limit)
        for t, lane, iid, kind, text in c.execute(sql, args):
            print(f'{t} {lane}#{iid} ({kind}) {cut(text)}')

if __name__ == '__main__':
    main()
