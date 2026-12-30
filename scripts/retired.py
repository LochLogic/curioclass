"""Course ids that are never used again: data/plans/retired-courses.csv (2026-12-29, the 20 arts courses).

    python -X utf8 scripts/retired.py check        a retired id that is back in use, one FAIL line each
    python -X utf8 scripts/retired.py --self-test

A retired id is one word for work that is off the plan. It may still be named in records (docs/reviews, the stamps, the
decision log) and in the tool catalog; it may not be a course again: not in course-list.csv, not in a table that says
what is taught or when, and not a folder in courses/, docs/courses/ or data/plans/. The branch in `kept_on` keeps the
old work.
"""
import csv
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIELDS = ['id', 'title', 'date', 'replaced_by', 'kept_on']
TABLES = [('data/plans/course-list.csv', 'id'), ('data/plans/frames.csv', 'course'), ('data/plans/calendar.csv', 'course'),
          ('data/plans/day-budget.csv', 'course'), ('data/progressions/arts-courses.csv', 'course')]
HOMES = ('courses', 'docs/courses', 'data/plans')


def read(p):
    if not p.exists():
        return [], []
    with open(p, encoding='utf-8-sig', newline='') as f:
        rd = csv.DictReader(f)
        return list(rd), rd.fieldnames or []


def problems(root=ROOT):
    rows, head = read(root / 'data' / 'plans' / 'retired-courses.csv')
    if head != FIELDS:
        return ['retired-courses.csv: columns are %s, not %s' % (','.join(head) or 'missing', ','.join(FIELDS))]
    ids = [r['id'] for r in rows]
    out = ['retired-courses.csv: %s is listed twice' % i for i in sorted({i for i in ids if ids.count(i) > 1})]
    listed = {r['id'] for r in read(root / 'data' / 'plans' / 'course-list.csv')[0]}
    for r in rows:
        if not r['id'] or not r['date'] or not r['kept_on']:
            out.append('retired-courses.csv: %s needs an id, a date and the branch that keeps it' % (r['id'] or '(blank)'))
        out += ['retired-courses.csv: %s is replaced by %s, which is not in course-list.csv' % (r['id'], n)
                for n in map(str.strip, r['replaced_by'].split(';')) if n and n not in listed]
    for path, col in TABLES:
        back = {(r.get(col) or '').strip() for r in read(root / path)[0]} & set(ids)
        out += ['%s names %s, a retired course id: use a new one' % (path, i) for i in sorted(back)]
    for home in HOMES:
        out += ['%s/%s exists: %s is a retired course id' % (home, i, i) for i in sorted(set(ids)) if (root / home / i).is_dir()]
    return out


def check():
    bad = problems()
    for x in bad:
        print('FAIL retired: ' + x)
    print('retired course ids: %d on file, %d problem(s)' % (len(read(ROOT / 'data/plans/retired-courses.csv')[0]), len(bad)))
    return 1 if bad else 0


def self_test():
    with tempfile.TemporaryDirectory() as t:
        R = Path(t)
        for d in ('data/plans', 'data/progressions', 'docs/courses'):
            (R / d).mkdir(parents=True)

        def put(path, text):
            (R / path).write_text(text, encoding='utf-8')
        good = 'id,title,date,replaced_by,kept_on\nold-a,Old A,2026-12-29,new-a; new-b,archive/x\nold-b,Old B,2026-12-29,,archive/x\n'
        put('data/plans/retired-courses.csv', good)
        put('data/plans/course-list.csv', 'id,title\nnew-a,A\nnew-b,B\n')
        assert problems(R) == [], problems(R)
        put('data/plans/course-list.csv', 'id,title\nnew-a,A\nnew-b,B\nold-a,Back\n')
        assert [x for x in problems(R) if 'course-list.csv names old-a' in x], 'a retired id back on the list'
        put('data/plans/course-list.csv', 'id,title\nnew-a,A\n')
        assert [x for x in problems(R) if 'replaced by new-b' in x], 'a replacement that is not a course'
        put('data/plans/course-list.csv', 'id,title\nnew-a,A\nnew-b,B\n')
        put('data/progressions/arts-courses.csv', 'course,skill_id,role\nold-b,mu-x,lead\n')
        assert [x for x in problems(R) if 'arts-courses.csv names old-b' in x], 'a step placed in a retired course'
        put('data/progressions/arts-courses.csv', 'course,skill_id,role\n')
        (R / 'docs/courses/old-b').mkdir()
        assert problems(R) == ['docs/courses/old-b exists: old-b is a retired course id'], problems(R)
        (R / 'docs/courses/old-b').rmdir()
        put('data/plans/retired-courses.csv', good + 'old-a,Old A,2026-12-29,,archive/x\n')
        assert [x for x in problems(R) if 'listed twice' in x]
        put('data/plans/retired-courses.csv', 'id,title\nold-a,Old A\n')
        assert [x for x in problems(R) if 'columns are' in x]
    print('retired self-test: ok')
    return 0


if __name__ == '__main__':
    a = sys.argv[1:]
    sys.exit(self_test() if a == ['--self-test'] else check() if a in ([], ['check']) else print(__doc__) or 2)
