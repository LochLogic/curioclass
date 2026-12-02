"""Check only the named day files with lesson.py's own day checks (word caps and the rest), without the whole-repo run.

Usage, from the root of a checkout:  python -X utf8 day_check.py <root> <day file> [<day file> ...]
Prints one line per day (teacher words and failures) and exits 1 when any day fails.
"""
import sys
from pathlib import Path


def main(a):
    root = Path(a[0]).resolve()
    sys.path.insert(0, str(root / 'scripts'))
    import lesson                                    # noqa: E402  (the checkout's own copy)
    bad = 0
    for f in a[1:]:
        p = (root / f).resolve()
        if not p.exists():
            continue
        d = lesson.parse(p)
        lab = p.relative_to(root).as_posix()
        if d is None:
            print('FAIL %s: no header block' % lab)
            bad += 1
            continue
        c = d['head'].get('course', p.parent.parent.name)
        items, days, parts, errors, wrongs = lesson.load(c)
        fails = lesson.check_day(d, items, days)
        print('%s: teacher %d words, %d failure(s)' % (lab, lesson.words(lesson.teacher_prose(d)), len(fails)))
        for x in fails:
            print('  FAIL', x)
        bad += len(fails)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main(sys.argv[1:])
