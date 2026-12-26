"""Apply or drop what a lane job proposed and the runner held back (backlog B16, 2026-12-22).

A lane job may not change a page a passing read holds, or a scope column. The runner puts such changes back and lists
them under docs/reviews/<course>/: held-proposals.csv (one patch for each job) and scope-proposals.csv (one days.csv
cell for each row). This tool settles them one by one, so none is lost and none is applied twice.

    python -X utf8 scripts/proposals.py list [course]                       what is open, and whether it still fits
    python -X utf8 scripts/proposals.py apply <course> <key> [--why "..."]  put it in, take it off the list
    python -X utf8 scripts/proposals.py drop <course> <key> --why "..."     take it off the list, with the reason
    python -X utf8 scripts/proposals.py --self-test

A key is a patch's file name without .patch, or <day>:<column> for a scope cell. Every one settled is a row in
docs/reviews/<course>/proposals-done.csv; the patch file stays as the record. Applying a patch changes a held page and
applying a cell changes the scope, so each opens a read: judge the proposal first. The tool never commits.
"""
import argparse
import csv
import datetime as dt
import io
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DONE = ['when', 'course', 'key', 'outcome', 'why']


def reviews(course):
    return ROOT / 'docs' / 'reviews' / course


def read(p):
    """(header, rows, the text's BOM, its line end); ([], [], '', newline) when there is no file."""
    if not p.exists():
        return [], [], '', '\n'
    t = p.read_bytes().decode('utf-8')
    bom = '\ufeff' if t.startswith('\ufeff') else ''
    rows = [r for r in csv.reader(io.StringIO(t[len(bom):], newline='')) if r]
    return (rows[0], rows[1:], bom, '\r\n' if '\r\n' in t else '\n') if rows else ([], [], bom, '\n')


def text_of(head, rows, bom, nl):
    b = io.StringIO()
    csv.writer(b, lineterminator=nl).writerows([head] + rows)
    return bom + b.getvalue()


def write(p, head, rows, bom='', nl='\n'):
    p.write_bytes(text_of(head, rows, bom, nl).encode('utf-8'))


def patch_state(patch):
    if not (ROOT / patch).exists():
        return 'no patch file'

    def ok(*x):
        return subprocess.run(['git', 'apply', '--check', *x, patch], cwd=ROOT, capture_output=True).returncode == 0
    return 'open' if ok() else 'already in' if ok('-R') else 'moved on'


def cell(course, day, column):
    head, rows, _, _ = read(ROOT / 'data' / 'plans' / course / 'days.csv')
    if column not in head:
        return None
    i, d = head.index(column), head.index('day')
    return next((r[i] if i < len(r) else '' for r in rows if r[d].strip() == day), None)


def cell_state(r):
    now = cell(r['course'], r['day'], r['column'])
    return ('no such day or column' if now is None else 'already in' if now == r['proposed']
            else 'open' if now == r['scope_value'] else 'moved on')


def entries(course):
    """[(key, 'patch' or 'cell', row, state)]; one entry for a patch however many files it lists."""
    out, seen = [], set()
    head, rows, _, _ = read(reviews(course) / 'held-proposals.csv')
    for r in (dict(zip(head, x)) for x in rows):
        if r['patch'] not in seen:
            seen.add(r['patch'])
            out.append((Path(r['patch']).stem, 'patch', r, patch_state(r['patch'])))
    head, rows, _, _ = read(reviews(course) / 'scope-proposals.csv')
    for r in (dict(zip(head, x)) for x in rows):
        out.append(('%s:%s' % (r['day'], r['column']), 'cell', r, cell_state(r)))
    return out


def settle(course, key, outcome, why):
    """'' when settled, else why not."""
    hits = [e for e in entries(course) if e[0] == key]
    if not hits:
        return 'no open proposal %s in %s' % (key, course)
    _, kind, r, state = hits[-1]              # the newest, when two jobs proposed the same cell
    if outcome == 'apply' and state not in ('open', 'already in'):
        return '%s: %s, so it cannot go in as written; drop it, or make the change by hand and drop it' % (key, state)
    if outcome == 'apply' and state == 'open':
        if kind == 'patch':
            p = subprocess.run(['git', 'apply', r['patch']], cwd=ROOT, capture_output=True, text=True)
            if p.returncode:
                return '%s: git apply failed: %s' % (key, p.stderr.strip()[:300])
        else:
            f = ROOT / 'data' / 'plans' / course / 'days.csv'
            head, rows, bom, nl = read(f)
            if text_of(head, rows, bom, nl).encode('utf-8') != f.read_bytes():
                return '%s: days.csv would be reformatted on writing; change the cell by hand and drop the row' % key
            i, d = head.index(r['column']), head.index('day')
            for x in rows:
                if x[d].strip() == r['day']:
                    x[i] = r['proposed']
            write(f, head, rows, bom, nl)
    lst = reviews(course) / ('held-proposals.csv' if kind == 'patch' else 'scope-proposals.csv')
    head, rows, bom, nl = read(lst)
    if kind == 'patch':
        i = head.index('patch')
        rows = [x for x in rows if Path(x[i]).stem != key]
    else:
        a, b = head.index('day'), head.index('column')
        rows = [x for x in rows if '%s:%s' % (x[a], x[b]) != key]
    write(lst, head, rows, bom, nl)
    log = reviews(course) / 'proposals-done.csv'
    old = read(log)[1]
    write(log, DONE, old + [[dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S'), course, key,
                             'applied' if outcome == 'apply' else 'dropped', why]])
    return ''


def self_test():
    import tempfile
    global ROOT
    keep, bad = ROOT, []

    def want(label, cond):
        print('%s %s' % ('ok    ' if cond else 'FAILED', label))
        if not cond:
            bad.append(label)
    with tempfile.TemporaryDirectory() as t:
        ROOT = Path(t)
        try:
            for d in ('data/plans/demo', 'docs/reviews/demo/held-proposals', 'courses/demo'):
                (ROOT / d).mkdir(parents=True)
            subprocess.run(['git', 'init', '-q'], cwd=ROOT, capture_output=True)
            days = ROOT / 'data/plans/demo/days.csv'
            days.write_bytes(b'day,goal,note\n1,Old goal.,"a, b"\n2,Two.,\n')
            page = ROOT / 'courses/demo/p.md'
            page.write_bytes(b'one\ntwo\nthree\n')
            for n, new in (('j1', 'TWO'), ('j2', 'zwei')):
                (ROOT / ('docs/reviews/demo/held-proposals/%s.patch' % n)).write_bytes((
                    'diff --git a/courses/demo/p.md b/courses/demo/p.md\n--- a/courses/demo/p.md\n+++ b/courses/demo/p.md\n'
                    '@@ -1,3 +1,3 @@\n one\n-two\n+%s\n three\n' % new).encode())
            write(reviews('demo') / 'held-proposals.csv', ['when', 'course', 'job', 'node', 'file', 'patch'],
                  [['w', 'demo', n, 'x', 'courses/demo/p.md', 'docs/reviews/demo/held-proposals/%s.patch' % n]
                   for n in ('j1', 'j2')])
            write(reviews('demo') / 'scope-proposals.csv', ['when', 'course', 'day', 'column', 'scope_value', 'proposed'],
                  [['w', 'demo', '1', 'goal', 'Old goal.', 'New goal.'], ['w', 'demo', '2', 'goal', 'Was.', 'Then.']])
            st = {e[0]: e[3] for e in entries('demo')}
            want('open and moved-on proposals told apart', st == {'j1': 'open', 'j2': 'open', '1:goal': 'open', '2:goal': 'moved on'})
            want('a patch goes in', not settle('demo', 'j1', 'apply', '') and 'TWO' in page.read_text())
            want('a patch the page moved past is refused', bool(settle('demo', 'j2', 'apply', '')) and 'zwei' not in page.read_text())
            want('a refused one stays on the list', 'j2' in {e[0] for e in entries('demo')})
            want('a cell goes in and nothing else moves', not settle('demo', '1:goal', 'apply', '')
                 and days.read_bytes() == b'day,goal,note\n1,New goal.,"a, b"\n2,Two.,\n')
            want('a moved-on cell is refused', bool(settle('demo', '2:goal', 'apply', '')))
            want('a drop leaves the files alone', not settle('demo', 'j2', 'drop', 'r') and not settle('demo', '2:goal', 'drop', 'r')
                 and 'zwei' not in page.read_text() and b'Two.' in days.read_bytes())
            want('the list is empty and the log has four rows', not entries('demo')
                 and len(read(reviews('demo') / 'proposals-done.csv')[1]) == 4)
            want('an unknown key is refused', bool(settle('demo', 'j9', 'drop', 'r')))
        finally:
            ROOT = keep
    print('proposals self-test: %s' % ('FAILED' if bad else 'all passed'))
    return 1 if bad else 0


def main(a):
    if a == ['--self-test']:
        return self_test()
    ap = argparse.ArgumentParser(prog='proposals.py')
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('list')
    p.add_argument('course', nargs='?')
    for n in ('apply', 'drop'):
        p = sub.add_parser(n)
        p.add_argument('course')
        p.add_argument('key')
        p.add_argument('--why', default='', required=n == 'drop')
    o = ap.parse_args(a)
    if o.cmd == 'list':
        cs = [o.course] if o.course else sorted({f.parent.name for f in (ROOT / 'docs' / 'reviews').glob('*/*-proposals.csv')})
        n = 0
        for c in cs:
            for key, kind, r, state in entries(c):
                n += 1
                print('%-13s %s %s  %s' % (state, c, key, r['node'] if kind == 'patch' else
                                           '"%s" -> "%s"' % (r['scope_value'][:60], r['proposed'][:60])))
        print('proposals: %d on the list over %d course(s)' % (n, len(cs)))
        return 0
    why = settle(o.course, o.key, o.cmd, o.why)
    print(why or '%s %s: %s' % (o.course, o.key, 'applied' if o.cmd == 'apply' else 'dropped'))
    return 1 if why else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
