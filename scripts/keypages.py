"""Answer-key pages built from the item rows: one source for answers (pilot, science K, Lemay 2026-12-04).

A teacher key page (courses/<course>/<unit>/key-*.md) used to hold every answer a second time, typed by hand beside
the item row in data/plans/<course>/items.csv. In a built page the answers come from the item rows and the wrong
answers from wrongs.csv; only card notes (what a card or record shows, which is not an answer) stay hand-written.

    data/plans/<course>/key-pages.csv   page, items
        page    the key page, from the course folder (u01-1/key-exits-1-4.md)
        items   the item ids it answers, in order, spaces between

In the page, the built part sits between two marker lines and is never edited by hand:

    <!-- keys: built from items.csv and wrongs.csv by scripts/keypages.py; change the item row, not this block -->
    ...
    <!-- end keys -->

Where a hand key and its item row disagreed when a page was converted, the item row won (the key was changed to
agree), because the item row is what the blind key read checked. Building never changes an item row, so no key read
reopens.

    python -X utf8 scripts/keypages.py build [course]   rewrite the built block of every listed page
    python -X utf8 scripts/keypages.py check [course]   FAIL on a page whose block is not what the rows build (gate)
    python -X utf8 scripts/keypages.py --self-test
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COURSES = ('science-kindergarten', 'social-studies-grade-1', 'social-studies-grade-2', 'social-studies-grade-3', 'social-studies-grade-4', 'social-studies-grade-5')   # add a course once its key pages are mapped
START = '<!-- keys: built from items.csv and wrongs.csv by scripts/keypages.py; change the item row, not this block -->'
END = '<!-- end keys -->'
BLOCK = re.compile(re.escape(START) + r'\n.*?' + re.escape(END), re.S)


def read(p):
    if not p.exists():
        return []
    with open(p, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def mapping(course):
    return read(ROOT / 'data' / 'plans' / course / 'key-pages.csv')


def tidy(s):
    s = ' '.join((s or '').split())
    return s if not s or s[-1] in '.?!"' else s + '.'


def block(course, ids):
    """The built block for a page's items, grouped by day in the order listed."""
    plans = ROOT / 'data' / 'plans' / course
    items = {r['item_id']: r for r in read(plans / 'items.csv')}
    wrongs = {}
    for w in read(plans / 'wrongs.csv'):
        wrongs.setdefault(w['item_id'], []).append(w)
    missing = [i for i in ids if i not in items]
    if missing:
        raise SystemExit('keypages: %s names items not in items.csv: %s' % (course, ' '.join(missing)))
    out, day = [START], None
    for i in ids:
        r = items[i]
        if r['day'] != day:
            day = r['day']
            out += ['', '## Day %s' % day, '']
        out.append('- **%s** asks: %s' % (i.split('-', 1)[-1], tidy(r['stem'])))
        out.append('  - Answer: %s' % tidy(r['answer']))
        for w in wrongs.get(i, []):
            said = tidy(w.get('shown') or w.get('value'))
            if not said:
                continue
            tag = ('error %s' % w['error']) if w.get('error') else 'no letter'
            note = (', %s' % w['note'].strip().rstrip('.')) if (w.get('note') or '').strip() else ''
            out.append('  - Wrong: %s (%s%s)' % (said, tag, note))
    out += ['', END]
    return '\n'.join(out)


def built(course, row):
    p = ROOT / 'courses' / course / row['page']
    text = p.read_text(encoding='utf-8')
    if not BLOCK.search(text):
        return p, text, None
    return p, text, BLOCK.sub(lambda _: block(course, row['items'].split()), text, count=1)


def run(write, only=None):
    lines = []
    for c in COURSES:
        if only and c != only:
            continue
        for row in mapping(c):
            p, text, new = built(c, row)
            at = p.relative_to(ROOT).as_posix()
            if new is None:
                lines.append('FAIL %s: no built block (the marker lines are missing)' % at)
            elif new != text:
                if write:
                    p.write_text(new, encoding='utf-8', newline='\n')
                    lines.append('built %s' % at)
                else:
                    lines.append('FAIL %s: the answers differ from items.csv; run keypages.py build %s' % (at, c))
    return lines


def self_test():
    assert tidy('a  b') == 'a b.' and tidy('Yes.') == 'Yes.' and tidy('') == ''
    for c in COURSES:
        for row in mapping(c):
            assert (ROOT / 'courses' / c / row['page']).exists(), row['page']
            block(c, row['items'].split())
    print('keypages self-test: all passed')
    return 0


def main(a):
    if a[:1] == ['--self-test']:
        return self_test()
    if a[:1] in (['build'], ['check']):
        lines = run(a[0] == 'build', a[1] if len(a) > 1 else None)
        print('\n'.join(lines))
        n = sum(len(mapping(c)) for c in COURSES)
        print('keypages: %d page(s) mapped, %d line(s)' % (n, len(lines)))
        return 1 if any(x.startswith('FAIL') for x in lines) else 0
    raise SystemExit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
