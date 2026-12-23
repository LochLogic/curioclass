"""Each check item prints on a page of its own day (fix 2 of the social studies key-read root causes, Lemay
2026-12-08).

A check item has one day in items.csv. A child meets it on a page that day uses: the day file itself, or a piece the
day leans on. Where the only page printing an item belongs to another day, a blind key reader is shown the wrong page
(or none), and a teacher hands out the wrong sheet. This script finds, for each check item of a course, the student
pages that print it (scripts/keyread.py's own page finder, so the check and the blind read agree) and fails an item
when none of them is the item's day file or a page that day file names in leans_on.

    python -X utf8 scripts/printday.py check <course> [unit]    FAIL lines for items off their day; exit 1 if any
    python -X utf8 scripts/printday.py --self-test

An item that prints on no student page at all is listed as `none`: spoken items read from the teacher page pass when
their day file names them ([[id]]).
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import keyread  # noqa: E402

ROOT = keyread.ROOT
COURSES = ('social-studies-grade-1', 'social-studies-grade-2', 'social-studies-grade-3', 'social-studies-grade-4', 'social-studies-grade-5')   # checked by the gate; add a course once its pages carry item marks
LEANS = re.compile(r'^leans_on:\s*(.*)$', re.M)


def day_file(course, day):
    hits = sorted((ROOT / 'courses' / course).glob('u*/d%03d.md' % int(day)))
    return hits[0] if hits else None


def leans_on(p):
    m = LEANS.search(p.read_text(encoding='utf-8', errors='replace'))
    return {x.strip() for x in (m.group(1).split(';') if m else []) if x.strip()}


def units(course):
    return sorted({(r.get('unit') or '').split('.')[0] for r in keyread.read_csv(keyread.plans(course) / 'days.csv')
                   if (r.get('unit') or '').split('.')[0].isdigit()}, key=int)


def check(course, only=None):
    out = []
    check.read = 0
    for u in units(course):
        if only and u != str(int(only)):
            continue
        items = [r for r in keyread.unit_items(course, u) if (r.get('day') or '').isdigit()]
        if not items:
            continue
        shown, withheld = keyread.student_pages(course, u, items)
        printed = {}
        for page, ids in list(shown.items()) + list(withheld.items()):
            for i in ids:
                printed.setdefault(i, set()).add(page)
        for r in items:
            i, d = r['item_id'], r['day']
            check.read += 1
            f = day_file(course, d)
            if f is None:
                continue                                   # day not written yet: nothing to check
            own = keyread.rel(f)
            ok = leans_on(f) | {own}
            where = printed.get(i, set())
            if where & ok:
                continue
            if not where and '[[%s]]' % i in f.read_text(encoding='utf-8', errors='replace'):
                continue                                   # spoken from the day's own teacher page
            out.append('FAIL printday: %s (day %s) prints on %s; day %s leans on none of them'
                       % (i, d, ', '.join(sorted(where)) or 'none', d))
    return out


def self_test():
    p = ROOT / '_scratch' / 'printday-selftest.md'
    p.parent.mkdir(exist_ok=True)
    p.write_text('---\nleans_on: a/b.md; c/d.md\n---\n', encoding='utf-8')
    assert leans_on(p) == {'a/b.md', 'c/d.md'}
    p.unlink()
    print('printday self-test: all passed')
    return 0


def main(a):
    if a[:1] == ['--self-test']:
        return self_test()
    if a[:1] == ['check'] and len(a) in (2, 3):
        lines = check(*a[1:])
        print('\n'.join(lines) if lines else 'printday %s: every check item prints on a page of its own day' % a[1])
        print('printday %s: %d item(s) read' % (a[1], check.read))
        return 1 if lines else 0
    raise SystemExit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
