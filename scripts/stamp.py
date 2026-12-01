r"""Read stamps: a passed read is tied to the exact text of the files it read, the way keyread.py ties key reads to items.

    python -X utf8 scripts/stamp.py add <node> --report <docs/reviews/...md> --reader "who" [--files f ...]
    python -X utf8 scripts/stamp.py check <node> ...        stamped and unchanged, changed since, or never stamped
    python -X utf8 scripts/stamp.py status [--layer L]      every done node of a layer: stamped, changed or bare
    python -X utf8 scripts/stamp.py would-flip              what the plan flow would show off green if STRICT were on
    python -X utf8 scripts/stamp.py --self-test

Owner, 2026-12-01: only sections were green on a check tied to the text; days, unit plans, frames, scopes and
sequences and progressions were hand flags (flow-status.csv) or "a report exists", and editing the content never
turned them back. A stamp records, for one plan-flow node, the files a passing read covered and a hash of each. The
node is green only while every file still has that hash.

Nodes and their files (FILES): unit:<course>:<n> docs/courses/<course>/sNN.md; frame:<course> frame.md;
ss:<course> scope-and-sequence.md; prog:<subject>:<grade> data/progressions/<subject>.csv; day:<course>:<n>
courses/<course>/u*/dNNN.md. --files adds or replaces the list (a read that covered more, such as a day's cards).

Stamps: data/plans/stamps.csv, append-only (node, files, hashes, date, report, reader); the latest row per node counts.
Written only by `add`, never by hand. A report under docs/reviews/ is required.

STRICT (below) switches the plan flow over: off, it shows what it always showed; on, a flow-status "done" for these
layers shows as on file (e) unless the node's stamp holds, and a written day is green only with a holding stamp, not
because its grade has a sample report. `would-flip` lists the cells that turn. Cory sees that list before STRICT goes
on (GREEN-PLAN Step 0, item 2).
"""
import argparse
import csv
import datetime as dt
import glob
import hashlib
import io
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STAMPS = ROOT / 'data' / 'plans' / 'stamps.csv'
COLS = ['node', 'files', 'hashes', 'date', 'report', 'reader']
STRICT = False
LAYERS = ('unit', 'frame', 'ss', 'prog', 'day')


def files_of(node):
    """The files a node's read covers by default, repo-relative, or [] for a node this tool does not know."""
    p = node.split(':')
    if p[0] == 'unit' and len(p) == 3 and p[2].isdigit():
        return ['docs/courses/%s/s%02d.md' % (p[1], int(p[2]))]
    if p[0] == 'frame' and len(p) == 2:
        return ['docs/courses/%s/frame.md' % p[1]]
    if p[0] == 'ss' and len(p) == 2:
        return ['docs/courses/%s/scope-and-sequence.md' % p[1]]
    if p[0] == 'prog' and len(p) == 3:
        return ['data/progressions/%s.csv' % p[1]]
    if p[0] == 'day' and len(p) == 3 and p[2].isdigit():
        hits = sorted(glob.glob(str(ROOT / 'courses' / p[1] / 'u*' / ('d%03d.md' % int(p[2])))))
        return [Path(h).relative_to(ROOT).as_posix() for h in hits]
    return []


def file_hash(rel):
    f = ROOT / rel
    if not f.exists():
        return 'missing'
    return hashlib.sha256(f.read_bytes().replace(b'\r\n', b'\n')).hexdigest()[:16]


def rows():
    if not STAMPS.exists():
        return []
    with io.open(STAMPS, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


_latest = None


def latest():
    global _latest
    if _latest is None:
        _latest = {}
        for r in rows():
            _latest[r['node']] = r
    return _latest


def state(node):
    """'held' (stamped, every file unchanged), 'changed' (stamped, a file differs since) or 'bare' (never stamped)."""
    r = latest().get(node)
    if not r:
        return 'bare'
    fs, hs = r['files'].split('; '), r['hashes'].split('; ')
    return 'held' if all(file_hash(f) == h for f, h in zip(fs, hs)) and len(fs) == len(hs) else 'changed'


def shown(node, s_):
    """The plan-flow state to draw for a node whose state is s_ ('d' done, 'a', 'e', '.'). Off STRICT, s_ unchanged.
    On STRICT, a done node of a stamped layer is done only while its stamp holds, else on file (e)."""
    if not STRICT or s_ != 'd' or node.split(':')[0] not in LAYERS:
        return s_
    return 'd' if state(node) == 'held' else 'e'


def day_shown(course, day, written, closed):
    """A written day's cell: off STRICT, done when its grade has a close report (the old rule); on, done only with a
    holding stamp of its own."""
    if not written:
        return None
    if not STRICT:
        return 'd' if closed else 'a'
    return 'd' if state('day:%s:%d' % (course, day)) == 'held' else 'a'


def add(node, report, reader, files=None, date=None):
    if not report.startswith('docs/reviews/') or not (ROOT / report).exists():
        sys.exit('stamp: the report must be a file under docs/reviews/: %s' % report)
    if not reader.strip():
        sys.exit('stamp: name the reader')
    fs = list(files) if files else files_of(node)
    if not fs:
        sys.exit('stamp: no files for %s; pass --files' % node)
    missing = [f for f in fs if not (ROOT / f).exists()]
    if missing:
        sys.exit('stamp: missing: %s' % ', '.join(missing))
    new = not STAMPS.exists()
    with io.open(STAMPS, 'a', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, COLS, lineterminator='\n')
        if new:
            w.writeheader()
        w.writerow(dict(node=node, files='; '.join(fs), hashes='; '.join(file_hash(x) for x in fs),
                        date=date or dt.date.today().isoformat(), report=report, reader=reader))
    global _latest
    _latest = None
    return state(node)


def done_nodes():
    """flow-status.csv nodes of the stamped layers whose row says done."""
    p = ROOT / 'data' / 'plans' / 'flow-status.csv'
    out = []
    with io.open(p, encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f):
            if r['state'] == 'done' and r['node'].split(':')[0] in LAYERS:
                out.append(r['node'])
    return out


def green_days():
    """(course, day) for every written day that is green today: its grade has a sample report (plan_flow's rule)."""
    out = []
    for d in sorted(glob.glob(str(ROOT / 'courses' / '*'))):
        c = Path(d).name
        closed = glob.glob(str(ROOT / 'docs' / 'reviews' / c / ('ladder-sample-%s-a-*.md' % c))) + \
            glob.glob(str(ROOT / 'docs' / 'reviews' / ('ladder-sample-%s-a-*.md' % c)))
        if not closed:
            continue
        for f in glob.glob(os.path.join(d, 'u*', 'd[0-9][0-9][0-9].md')):
            out.append((c, int(Path(f).name[1:4])))
    return sorted(set(out))


def would_flip():
    """Per layer: how many green cells STRICT would turn, and the first few."""
    by = {}
    for n in done_nodes():
        if state(n) != 'held':
            by.setdefault(n.split(':')[0], []).append(n)
    for c, d in green_days():
        n = 'day:%s:%d' % (c, d)
        if state(n) != 'held':
            by.setdefault('day', []).append(n)
    return by


def self_test():
    import tempfile
    global ROOT, STAMPS, _latest
    keep = ROOT, STAMPS
    with tempfile.TemporaryDirectory() as t:
        ROOT = Path(t)
        STAMPS = ROOT / 'data' / 'plans' / 'stamps.csv'
        (ROOT / 'data' / 'plans').mkdir(parents=True)
        (ROOT / 'docs' / 'courses' / 'demo').mkdir(parents=True)
        (ROOT / 'docs' / 'reviews').mkdir(parents=True)
        (ROOT / 'docs' / 'reviews' / 'r.md').write_text('ok\n', encoding='utf-8')
        f = ROOT / 'docs' / 'courses' / 'demo' / 's01.md'
        f.write_text('plan\n', encoding='utf-8')
        _latest = None
        assert state('unit:demo:1') == 'bare'
        assert add('unit:demo:1', 'docs/reviews/r.md', 'tester') == 'held'
        f.write_text('plan, edited\n', encoding='utf-8')
        _latest = None
        assert state('unit:demo:1') == 'changed'
        f.write_bytes(b'plan\r\n')                       # a line-ending change alone is not an edit
        assert state('unit:demo:1') == 'held'
        global STRICT
        STRICT = True
        assert shown('unit:demo:1', 'd') == 'd' and shown('unit:demo:2', 'd') == 'e' and shown('unit:demo:2', 'a') == 'a'
        STRICT = False
        assert shown('unit:demo:2', 'd') == 'd'
    ROOT, STAMPS = keep
    _latest = None
    print('stamp self-test: ok')


def main(a):
    if a == ['--self-test']:
        return self_test()
    ap = argparse.ArgumentParser(prog='stamp.py')
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('add')
    p.add_argument('node')
    p.add_argument('--report', required=True)
    p.add_argument('--reader', required=True)
    p.add_argument('--files', nargs='*')
    p = sub.add_parser('check')
    p.add_argument('nodes', nargs='+')
    p = sub.add_parser('status')
    p.add_argument('--layer', choices=LAYERS)
    sub.add_parser('would-flip')
    o = ap.parse_args(a)
    if o.cmd == 'add':
        print('%s: %s' % (o.node, add(o.node, o.report, o.reader, o.files)))
    elif o.cmd == 'check':
        for n in o.nodes:
            print('%s: %s' % (n, state(n)))
    elif o.cmd == 'status':
        for n in done_nodes():
            if not o.layer or n.startswith(o.layer + ':'):
                print('%-60s %s' % (n, state(n)))
    else:
        by = would_flip()
        total = sum(len(v) for v in by.values())
        print('STRICT is %s. Green cells that would show off green with it on: %d' % ('on' if STRICT else 'off', total))
        for k in LAYERS:
            v = by.get(k, [])
            print('  %-6s %5d  %s' % (k, len(v), ', '.join(v[:4]) + (' ...' if len(v) > 4 else '')))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]) or 0)
