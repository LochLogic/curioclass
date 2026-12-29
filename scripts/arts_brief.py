"""The Arts and Music section and day briefs, filled for one unit from the kit the core lanes use (coursegen.py,
docs/pipeline/kit/). Printed by `kit.py brief <section|day> <write|read|fix> <course> <unit>`, the command a layer's issue
names (chain.py). The rules that hold over every job are docs/pipeline/briefs/gemini-arts.md, printed first.
"""
import csv
import datetime as dt
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import coursegen as cg  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RULES = ROOT / 'docs' / 'pipeline' / 'briefs' / 'gemini-arts.md'
NOTE = cg.KIT / 'notes' / 'subject-arts.txt'
BATCH = 6              # days written in one go

DAY_READ = '''Cold read of days {FIRST} to {LAST} of {COURSE}, unit {UNIT}. You wrote none of this. You change nothing: you write one report.

Read docs/pipeline/kit/lessons.txt, docs/courses/LESSON-DAY.md, docs/courses/{COURSE}/DEFAULTS.md, docs/courses/{COURSE}/s{UU}.md and the section plan docs/courses/{COURSE}/u{UU}-*.md. Then read each day in order, courses/{COURSE}/*/dNNN.md, with its rows of data/plans/{COURSE}/items.csv, wrongs.csv, handbacks.csv and materials.csv.

For each day, as a teacher with no prep time and then as a child in the room:
1. Rule out every fault in lessons.txt, by number.
2. Table the minutes on both paths, set-up, hand-washing and clean-up included.
3. Do the exit and each check item yourself, cold, before you look at the key.
4. Check each safety line against the unit plan's field 8, and each work, maker and tradition against its sources.csv row and the subject note below.
5. Check the hand-offs with the day before and the day after, and that nothing taught earlier is taught as new.

{SUBJNOTE}

{COMMON}
'''

REPORT = '''
# The report (this form wins over any other the job above names)

Run `python -X utf8 scripts/stamp.py line "{LINE}"` after your last edit. Write the report outside the repository. Line 1
is `STATUS: PASS` or `STATUS: FAIL`; then what you read, the findings (file:line, FIRM or SOFT, what is wrong, the exact
fix), "For the layer above", "For the lower layers", and last `<!-- read-hashes <the nodes JSON that command printed> -->`.
File it with `python -X utf8 scripts/stamp.py accept <report> --reader <your model name>`. Never pass `--final`.
A failed read is fixed, then read again in another new chat.
'''

FIX = '''
# The job: fix what the last read found

The last read of this unit failed. Its report: {REPORTS}. Read it whole, then the section plan and the unit plan.

1. Fix every FIRM finding, and each SOFT one you agree with, only in the issue's "Files in scope". Go to the cause: when
   one fault has several places, fix them all. A reader can be wrong. If a finding is wrong, change nothing for it and say
   why in the pull request.
2. A fix must not make a new fault. After each one, add up that day's minutes again on both paths. Check that every
   hand-back names the same day at both ends, that no answer is said or shown before its question, and that each question
   asks for one thing.
3. A finding "For the layer above" is Claude's. Never edit those files. Make the section work under the unit plan as it
   stands and list the point in the pull request.
4. Run `python -X utf8 scripts/gate.py --course {COURSE}` and `python -X utf8 scripts/unitplan.py check {COURSE}`.
5. Open one pull request with a table: finding, what you changed, or why not. Then stop. File no read: a new chat reads it.
'''


def failed_reports(layer, course, secs):
    """The reports of this unit's failed reads, still about the text that is there now."""
    import stamp
    nodes = (['section:%s:%s' % (course, s) for s, _ in secs] if layer == 'section' else
             ['day:%s:%d' % (course, d) for _, ds in secs for d in ds])
    return list(dict.fromkeys(stamp.latest()[n]['report'] for n in nodes if stamp.state(n) == 'failed' and n in stamp.latest()))


def missing(course=None):
    """What keeps these briefs from being ready, as readable lines."""
    return ['%s does not exist' % p.relative_to(ROOT).as_posix() for p in (RULES, NOTE) if not p.exists()]


def brief(layer, role, course, units):
    from codex_lane import rooted
    row = cg.frame_row(course)
    if not row or row['subject'] != 'arts':
        raise SystemExit('kit: %s is not an Arts and Music course' % course)
    if len(units) != 1 or not str(units[0]).isdigit():
        raise SystemExit('kit: name one unit')
    if role not in ('write', 'read', 'fix'):
        raise SystemExit('kit: role is write, read or fix for this layer')
    if not (ROOT / 'docs' / 'courses' / course / 'DEFAULTS.md').exists():
        raise SystemExit('kit: %s has no DEFAULTS.md yet; ask on the issue (the lead runs scripts/defaults.py)' % course)
    unit = int(units[0])
    uu = '%02d' % unit
    rows = list(csv.DictReader((ROOT / 'data' / 'plans' / course / 'days.csv').open(encoding='utf-8')))
    secs = cg.sections(rows).get(unit)
    if not secs:
        raise SystemExit('kit: %s has no unit %d' % (course, unit))
    names = ', '.join(cg.sname(uu, s) for s, _ in secs)
    days = [d for _, ds in secs for d in ds]
    base = {'UNIT': str(unit), 'UU': uu}
    parts = [cg.read(RULES)]
    if role == 'fix':
        reports = failed_reports(layer, course, secs)
        if not reports:
            raise SystemExit('kit: no failed read of %s unit %d waits for a fix' % (course, unit))
        parts.append(cg.fill(FIX, {'REPORTS': ', '.join(reports), 'COURSE': course}, 'fix'))
        return rooted('\n\n'.join(p.strip() for p in parts) + '\n')
    with tempfile.TemporaryDirectory() as t:
        q = cg.Queue(Path(t), 'arts', cg.kit_version(), dt.date.today().isoformat())

        def job(title, kind, template, extra, gate=None):
            name = q.job(kind, course, 'u%d' % unit, template, dict(base, **extra), gate=gate)
            parts.append('# %s\n\n%s' % (title, (Path(t) / name).read_text(encoding='utf-8')))

        if layer == 'section' and role == 'write':
            job('The job: the section plan', 'sec', 'section', {'SECTIONS': names})
        elif layer == 'section':
            job('The job: a cold read', 'plan-read', 'plan-read', {'UNITS': str(unit), 'PART': 'u' + uu})
            parts.append('\n'.join(cg.fill(REPORT, {'LINE': 'section %s %s' % (course, s)}, 'report') for s, _ in secs))
        elif role == 'write':
            job('Job 1: the plan data', 'data', 'data', {
                'SECTIONS': names, 'FIRST': str(days[0]), 'LAST': str(days[-1]), 'ENDITEMS': 'the end-of-unit items',
                'UNITLEVEL': 'You also write the unit-level rows (error register, readiness and end-of-unit items, '
                'family note).'})
            text = '; '.join('section %s (folder courses/%s/%s/, days %d to %d)' % (s, course, cg.sname(uu, s), ds[0], ds[-1])
                             for s, ds in secs)
            before = max((int(r['day']) for r in rows if int(r['day']) < days[0]), default=None)
            prev = ('Day %d is the first day of this course: there is no day before it.' % days[0] if before is None else
                    'The day before your first is day %d (courses/%s/*/d%03d.md); read it in full. If it is not written '
                    'yet, read the latest written day before it.' % (before, course, before))
            job('Job 2: the days, %d at a time in order' % BATCH, 'day', 'day', {
                'FIRST': str(days[0]), 'LAST': str(days[-1]), 'SECTIONTEXT': text, 'PREVDAY': prev},
                gate=(days[0], days[-1]))
            parts.append('# Job 3: the checks\n\nRun these one at a time and fix this unit\'s failures:\n\n' + '\n'.join(
                '- `python -X utf8 scripts/%s`' % c for c in (
                    'gate.py --course ' + course, 'lesson_course.py ' + course, 'keypages.py build ' + course,
                    'printday.py check %s %d' % (course, unit), 'keyprep.py check %s %d' % (course, unit))) + '\n')
        else:
            mp = dict(q.base, **base, COURSE=course, FIRST=str(days[0]), LAST=str(days[-1]), JOB='day-read-u%s' % uu,
                      GATE=cg.GATE.replace('COURSE', course))
            mp['SUBJNOTE'] = cg.fill(cg.read(NOTE).strip(), mp, 'day-read')
            mp['COMMON'] = cg.fill(cg.read(cg.KIT / 'common.txt').strip(), mp, 'day-read')
            parts.append('# The job\n\n' + cg.fill(DAY_READ, mp, 'day-read'))
            parts.append(cg.fill(REPORT, {'LINE': 'days %s %d-%d' % (course, days[0], days[-1])}, 'report'))
    return rooted('\n\n'.join(p.strip() for p in parts) + '\n')
