"""Twelve real lesson days, frozen, that show what publishing does to a day (job J1, docs/pipeline/shared/plan-docs/
2026-12-22-job-briefs.md).

    python -X utf8 scripts/example_days.py check      publish the frozen days and compare with the saved pages
    python -X utf8 scripts/example_days.py faults     count known publishing faults in what comes out now
    python -X utf8 scripts/example_days.py accept     save today's pages as the correct ones (read each one first)

scripts/fixtures/example-days/<name>/ holds day.md and items.csv (the rows the day names) as they stood on 2026-12-21, so
a later course edit never moves the test, and page.html, the published page. The first pages were saved with the faults
in them (164 on 12 pages); the ones there now were read and accepted 2026-12-22. `faults` also builds each day's printed
teacher and student pages and looks for the faults publish_check.py knows. The gate runs `check` and `faults`.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
HOME = ROOT / 'scripts' / 'fixtures' / 'example-days'


def pages():
    import front_office                          # noqa: F401  sets the shared list of internal words
    import front_office_docs as fod
    dirs = sorted(p for p in HOME.iterdir() if (p / 'day.md').exists())
    return [(d, fod.day_doc(d / 'day.md')['h'].strip() + '\n') for d in dirs]


def printed(d, items):
    """The printed teacher and student pages of one frozen day, as lesson.py sets them."""
    import lesson
    day = lesson.parse(d / 'day.md')
    rows = list(items.values())
    return (lesson.md(lesson.teacher_prose(day), rows, teacher=True),
            lesson.md(day['student'], rows), day['student'])


def main(a):
    if len(a) != 1 or a[0] not in ('check', 'faults', 'accept'):
        print(__doc__)
        return 2
    got, bad = pages(), 0
    if len(got) != 12:
        print('FAIL example days: %d found, 12 expected' % len(got))
        return 1
    for d, out in got:
        page = d / 'page.html'
        if a[0] == 'accept':
            page.write_text(out, encoding='utf-8', newline='\n')
        elif a[0] == 'check':
            if not page.exists() or page.read_text(encoding='utf-8') != out:
                bad += 1
                print('FAIL example day %s: the published page changed' % d.name)
        else:
            import front_office_docs as fod
            import publish_check as pc
            items = fod.items_for(d / 'day.md', '')
            source = (d / 'day.md').read_text(encoding='utf-8')
            teach, student, drawn = printed(d, items)
            hits = ['question missing: ' + r for r in pc.lost(source, out, items)]
            hits += ['%s: %s' % x for x in pc.page_faults(out, source)]
            hits += ['printed teacher page: %s: %s' % x for x in pc.page_faults(teach)]
            hits += ['printed student page: %s: %s' % x for x in pc.page_faults(student, drawn, student=True)]
            bad += len(hits)
            for h in hits:
                print('FAIL example day %s: %s' % (d.name, h))
    print('example days: 12 pages, %s' % ('saved' if a[0] == 'accept' else '%d %s' % (
        bad, 'changed' if a[0] == 'check' else 'faults')))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
