"""Change an item row and every copy of its text in one step (fix 3 of the social studies key-read root causes,
Lemay 2026-12-08).

An item's stem, answer or samples are written once in data/plans/<course>/items.csv, but plans and pieces quote
them: the printed card, the teacher key, the unit plan's item table, the section plan. A fixer who edits one copy
by hand misses another, and the copies drift (in kindergarten unit 6 one missed copy reopened 18 key reads). This
script makes the change everywhere the old text stands word for word, and lists the files that name the item but
hold no exact copy, so a person checks those by hand.

    python -X utf8 scripts/itemcopy.py where <course> <item_id> [field]
        every file holding the field's text (default: stem) word for word, and every file naming [[item_id]]
    python -X utf8 scripts/itemcopy.py set <course> <item_id> <field> <new text> [--dry-run]
        write the new text into items.csv (csv module, quoting and line endings kept) and replace each exact copy
        of the old text in the course's .md files (courses/<course>/ and docs/courses/<course>/)
    python -X utf8 scripts/itemcopy.py --self-test

The old text must be long enough to be unambiguous (30 characters or more; 2026-12-08: short phrases such as "enslaved people" were rewritten in unrelated pages); a shorter field is changed in
items.csv only and its copies are listed for a person. Copies in CSV files other than items.csv are never edited.
"""
import csv
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MIN = 30


def items_path(course):
    return ROOT / 'data' / 'plans' / course / 'items.csv'


def load(course):
    with open(items_path(course), encoding='utf-8', newline='') as f:
        raw = f.read()
    nl = '\r\n' if '\r\n' in raw else '\n'
    rows = list(csv.reader(io.StringIO(raw, newline='')))
    return rows, nl


def save(course, rows, nl):
    out = io.StringIO(newline='')
    csv.writer(out, lineterminator=nl).writerows(rows)
    with open(items_path(course), 'w', encoding='utf-8', newline='') as f:
        f.write(out.getvalue())


def md_files(course):
    for base in (ROOT / 'courses' / course, ROOT / 'docs' / 'courses' / course):
        if base.exists():
            yield from sorted(base.rglob('*.md'))


def row_of(rows, item):
    head = rows[0]
    for r in rows[1:]:
        if r and r[0] == item:
            return head, r
    raise SystemExit('itemcopy: no item %s' % item)


def where(course, item, field='stem'):
    rows, _ = load(course)
    head, r = row_of(rows, item)
    if field not in head:
        raise SystemExit('itemcopy: no field %s (fields: %s)' % (field, ', '.join(head)))
    old = r[head.index(field)]
    exact, named = [], []
    for p in md_files(course):
        t = p.read_text(encoding='utf-8')
        n = t.count(old) if len(old) >= MIN else 0
        if n:
            exact.append((p, n))
        elif '[[%s]]' % item in t or item in t:
            named.append(p)
    return old, exact, named


def set_field(course, item, field, new, dry=False):
    rows, nl = load(course)
    head, r = row_of(rows, item)
    i = head.index(field)
    old = r[i]
    if old == new:
        return ['no change: %s %s already reads so' % (item, field)]
    lines = []
    _, exact, named = where(course, item, field)
    r[i] = new
    if not dry:
        save(course, rows, nl)
    lines.append('%s items.csv %s %s' % ('would set' if dry else 'set', item, field))
    if len(old) < MIN:
        lines.append('old text too short to replace safely; check copies by hand')
        exact = []
    elif field != 'stem' and old in r[head.index('stem')]:
        lines.append('old text is also a choice printed in the stem; check copies by hand (2026-12-08: an answer '
                     'replace rewrote a printed choice)')
        exact = []
    import re
    label = re.compile(r'(?<![\w-])(%s|%s)(?![\w])' % (re.escape(item), re.escape(item.split('-', 1)[-1])))
    stray = [(p, n) for p, n in exact if not label.search(p.read_text(encoding='utf-8'))]
    exact = [(p, n) for p, n in exact if (p, n) not in stray]
    for p, n in stray:      # 2026-12-08: a unit 5 answer replace rewrote the same words on unit 2 cards
        lines.append('check by hand (holds the old text but never names the item): %s' % p.relative_to(ROOT).as_posix())
    for p, n in exact:
        if not dry:
            t = p.read_text(encoding='utf-8')
            p.write_text(t.replace(old, new), encoding='utf-8', newline='\n')
        lines.append('%s %s (%d cop%s)' % ('would update' if dry else 'updated', p.relative_to(ROOT).as_posix(),
                                           n, 'y' if n == 1 else 'ies'))
    for p in named:
        lines.append('check by hand (names the item, no exact copy): %s' % p.relative_to(ROOT).as_posix())
    return lines


def self_test():
    rows = [['item_id', 'stem'], ['x-1', 'Say "why" here, please.']]
    out = io.StringIO(newline='')
    csv.writer(out, lineterminator='\r\n').writerows(rows)
    back = list(csv.reader(io.StringIO(out.getvalue(), newline='')))
    assert back == rows and out.getvalue().endswith('\r\n')
    print('itemcopy self-test: all passed')
    return 0


def main(a):
    if a[:1] == ['--self-test']:
        return self_test()
    if a[:1] == ['where'] and len(a) in (3, 4):
        old, exact, named = where(*a[1:])
        print('old text: %s' % old)
        for p, n in exact:
            print('copy x%d: %s' % (n, p.relative_to(ROOT).as_posix()))
        for p in named:
            print('names it, no exact copy: %s' % p.relative_to(ROOT).as_posix())
        return 0
    if a[:1] == ['set'] and len(a) >= 5:
        dry = '--dry-run' in a
        a = [x for x in a if x != '--dry-run']
        sys.path.insert(0, str(ROOT / 'scripts'))
        import safe_write                       # parallel fixers: one read-modify-write of items.csv at a time
        with safe_write.lock(items_path(a[1])):
            print('\n'.join(set_field(a[1], a[2], a[3], ' '.join(a[4:]), dry)))
        return 0
    raise SystemExit(__doc__)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
