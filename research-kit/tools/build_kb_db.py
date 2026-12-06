#!/usr/bin/env python3
"""Build research/kb.sqlite: one searchable store for every fact, source,
ledger row and module/rulings passage in this knowledge base.

Usage:  python3 research-kit/tools/build_kb_db.py ROOT   (for example: meta)
ROOT is the knowledge-base folder that holds research/T*-*/ topic files; the database
is written to ROOT/research/kb.sqlite (kept out of git by .gitignore).
Re-run after any edit; it rebuilds from scratch in about a second.
"""
import os as _os, sys as _sys
# research-kit/tools holds select.py, which would shadow the standard library "select" module
# when this script runs without -I; drop this folder from the import path first.
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_sys.path[:] = [p for p in _sys.path if _os.path.abspath(p or _os.getcwd()) != _HERE]
import csv, glob, os, re, sqlite3, sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else
                       os.path.join(os.path.dirname(__file__), '..', '..'))
R = os.path.join(ROOT, 'research')
DB = os.path.join(R, 'kb.sqlite')

ROW = re.compile(r'^((?:MA-?)?(?:UI\d-)?[FSCUG]\d+)\s*\|\s*(.*)$')
TIER = re.compile(r'^\[?(M|E|P|S|A|K|I|AI answer|UI)\]?$')

def topic_of(path):
    m = re.search(r'/(T\d{2})-', path)
    return m.group(1) if m else ''

def lane_of(path):
    return os.path.splitext(os.path.basename(path))[0]

def main():
    if os.path.exists(DB):
        os.remove(DB)
    c = sqlite3.connect(DB)
    c.executescript('''
    create table facts(topic, lane, fid, claim, tier, src, conf, note, file);
    create table sources(topic, lane, sid, title, publisher, url, published, tier, file);
    create table items(topic, lane, iid, kind, text, file);
    create table ledger(url, topic, lane, status, facts, title, file);
    create table passages(file, kind, heading, line integer, text, tags);
    create virtual table facts_fts using fts5(claim, note, topic UNINDEXED, lane UNINDEXED, fid UNINDEXED, tier UNINDEXED, tokenize='porter unicode61');
    create virtual table passages_fts using fts5(text, file UNINDEXED, heading UNINDEXED, line UNINDEXED, kind UNINDEXED, tokenize='porter unicode61');
    create virtual table items_fts using fts5(text, topic UNINDEXED, lane UNINDEXED, iid UNINDEXED, kind UNINDEXED, tokenize='porter unicode61');
    ''')
    lane_files = glob.glob(os.path.join(R, 'T*', '*.md')) + glob.glob(os.path.join(R, 'changelog-official.md'))
    nf = ns = ni = 0
    for f in lane_files:
        t, lane, rel = topic_of(f), lane_of(f), os.path.relpath(f, ROOT)
        for line in open(f, encoding='utf-8', errors='replace'):
            m = ROW.match(line.strip())
            if not m:
                continue
            rid, rest = m.group(1), [p.strip() for p in m.group(2).split('|')]
            base = re.sub(r'^(MA-?|UI\d-)', '', rid)
            if base.startswith('F') and 'consolidated' not in lane:
                claim = rest[0] if rest else ''
                tier = (rest[1] if len(rest) > 1 else '').strip('[]` ')
                src = rest[2] if len(rest) > 2 else ''
                conf = rest[3] if len(rest) > 3 else ''
                note = ' | '.join(rest[4:])
                if lane.startswith('meta-ai'):
                    tier = 'A'  # Meta AI assistant answers are recorded as [M] in lane files but are AI answers
                c.execute('insert into facts values(?,?,?,?,?,?,?,?,?)', (t, lane, rid, claim, tier, src, conf, note, rel))
                c.execute('insert into facts_fts values(?,?,?,?,?,?)', (claim, note, t, lane, rid, tier))
                nf += 1
            elif base.startswith('S') and 'consolidated' not in lane:
                url = next((p for p in rest if p.startswith('http')), '')
                pub = next((p for p in rest if p.startswith('published')), '')
                tier = rest[-1].strip('[]` ') if rest and TIER.match(rest[-1]) else ''
                c.execute('insert into sources values(?,?,?,?,?,?,?,?,?)', (t, lane, rid, rest[0] if rest else '', rest[1] if len(rest) > 1 else '', url, pub, tier, rel))
                ns += 1
            else:  # consolidated conflicts (C), unverified (U), gaps (G) and similar
                kind = {'C': 'conflict', 'U': 'unverified', 'G': 'gap', 'F': 'fact', 'S': 'source'}.get(base[0], base[0])
                text = ' | '.join(rest)
                c.execute('insert into items values(?,?,?,?,?,?)', (t, lane, rid, kind, text, rel))
                c.execute('insert into items_fts values(?,?,?,?,?)', (text, t, lane, rid, kind))
                ni += 1
    nl = 0
    for f in glob.glob(os.path.join(R, 'ledger', '*.tsv')):
        for row in csv.reader(open(f, encoding='utf-8', errors='replace'), delimiter='\t'):
            if row and row[0].startswith('http'):
                row = (row + [''] * 6)[:6]
                c.execute('insert into ledger values(?,?,?,?,?,?,?)', (*row, os.path.relpath(f, ROOT)))
                nl += 1
    docs = [(p, 'module') for p in sorted(glob.glob(os.path.join(ROOT, '[0-9][0-9]-*.md')))]
    docs += [(os.path.join(ROOT, 'README.md'), 'readme'), (os.path.join(R, 'rulings.md'), 'rulings')]
    docs += [(p, 'consolidated') for p in glob.glob(os.path.join(R, 'T*', 'consolidated*.md'))]
    docs += [(p, 'audit') for p in glob.glob(os.path.join(R, 'audit', '*.md'))]
    docs += [(p, 'reddit') for p in glob.glob(os.path.join(R, 'reddit', '*.md'))]
    npg = 0
    for p, kind in docs:
        if not os.path.exists(p):
            continue
        rel, heading, buf, start = os.path.relpath(p, ROOT), '', [], 0
        def flush():
            nonlocal buf, npg
            text = ' '.join(x.strip() for x in buf).strip()
            if text:
                tags = ' '.join(sorted(set(re.findall(r'`\[([MEPSAKI])\]`', text))))
                c.execute('insert into passages values(?,?,?,?,?,?)', (rel, kind, heading, start, text, tags))
                c.execute('insert into passages_fts values(?,?,?,?,?)', (text, rel, heading, start, kind))
                npg += 1
            buf = []
        for i, line in enumerate(open(p, encoding='utf-8', errors='replace'), 1):
            if line.startswith('#'):
                flush(); heading = line.strip('# \n')[:160]; continue
            if not line.strip():
                flush(); continue
            if not buf:
                start = i
            buf.append(line)
        flush()
    c.commit()
    print(f'{DB}: facts {nf}, sources {ns}, conflict/gap items {ni}, ledger rows {nl}, passages {npg}')

if __name__ == '__main__':
    main()
