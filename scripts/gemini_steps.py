"""One unit of an Arts and Music course as numbered steps, one step per new Gemini chat.

    python -X utf8 scripts/gemini_steps.py make <course> <unit> [--batch 6]    the lead, once per unit
    python -X utf8 scripts/gemini_steps.py next                                what the next chat does
    python -X utf8 scripts/gemini_steps.py done <step> <last-message file>     closes a step
    python -X utf8 scripts/gemini_steps.py clear <step>                        the lead only: opens a STOP step

The brief is docs/pipeline/briefs/gemini-arts.md. Run it inside Gemini's own worktree: the steps are filled from the
same kit the Codex lanes use (coursegen.py, docs/pipeline/kit/), with every S:/CurioClass path pointed at this checkout.
Steps live in _scratch/gemini/<course>-u<NN>/ (ignored by git); `next` walks the units in the order they were made.
"""
import argparse
import csv
import datetime as dt
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import coursegen as cg  # noqa: E402
import subjects  # noqa: E402
from codex_lane import rooted  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
HOME = ROOT / '_scratch' / 'gemini'

DAY_READ = '''Cold read of days {FIRST} to {LAST} of {COURSE}, unit {UNIT}. You wrote none of this. You change nothing: you write one report.

Read docs/pipeline/kit/lessons.txt, docs/courses/LESSON-DAY.md, docs/courses/{COURSE}/DEFAULTS.md, docs/courses/{COURSE}/s{UU}.md and the section plan docs/courses/{COURSE}/u{UU}-*.md. Then read each day in order, courses/{COURSE}/*/dNNN.md, with its rows of data/plans/{COURSE}/items.csv, wrongs.csv, handbacks.csv and materials.csv.

For each day, as a teacher with no prep time and then as a child in the room:
1. Rule out every fault in lessons.txt, by number.
2. Table the minutes on both paths, set-up, hand-washing and clean-up included.
3. Do the exit and each check item yourself, cold, before you look at the key.
4. Check each safety line against the unit plan's field 8, and each work, maker and tradition against its sources.csv row and the subject note below.
5. Check the hand-offs with the day before and the day after, and that nothing taught earlier is taught as new.

{SUBJNOTE}

Write docs/reviews/{COURSE}/day-read-{COURSE}-u{UU}-{FIRST}-{LAST}-{DATE}.md: what you read; one line per day, pass or fail; findings, most serious first, each as file:line, FIRM or SOFT, what is wrong, the exact fix. An honest fail is a good result. If a day has no finding, say what you checked.

{COMMON}

Last message, under 200 words: the report path, days passed and failed, the count of FIRM and SOFT findings.
'''
DAY_FIX = '''Fix job for days {FIRST} to {LAST} of {COURSE}, unit {UNIT}, after the cold reads.

Read every file matching docs/reviews/{COURSE}/day-read-{COURSE}-u{UU}-*.md. For each finding open the file and line and confirm it, then fix its cause or reject it with a reason. Fix only this unit's days and its rows in data/plans/{COURSE}/. A fault that comes from the section plan or a layer above is not worked around: list it for the lead. Never edit a reader's report; write your answers, one line per finding, to docs/reviews/{COURSE}/day-fix-{COURSE}-u{UU}-{DATE}.md.

{VOICE}

{SUBJNOTE}

{COMMON}

Then run these, in this order, one at a time, and fix this unit's failures:
python -X utf8 scripts/gate.py --course {COURSE}
python -X utf8 scripts/lesson_course.py {COURSE}
python -X utf8 scripts/keypages.py build {COURSE}
python -X utf8 scripts/printday.py check {COURSE} {UNIT}
python -X utf8 scripts/keyprep.py check {COURSE} {UNIT}

Last message, under 250 words: findings fixed and rejected, each command's result, what is left and why, points for the lead.
'''


def stamp():
    return dt.date.today().isoformat()


def make(course, unit, batch):
    row = cg.frame_row(course)
    if not row or row['subject'] != 'arts':
        sys.exit('gemini_steps: %s is not an Arts and Music course' % course)
    uu = '%02d' % unit
    if not (ROOT / 'docs' / 'courses' / course / 'DEFAULTS.md').exists():
        sys.exit('gemini_steps: run scripts/defaults.py %s first' % course)
    rows = list(csv.DictReader((ROOT / 'data' / 'plans' / course / 'days.csv').open(encoding='utf-8')))
    secs = cg.sections(rows).get(unit)
    if not secs:
        sys.exit('gemini_steps: %s has no unit %d' % (course, unit))
    out = HOME / ('%s-u%s' % (course, uu))
    if out.exists():
        sys.exit('gemini_steps: %s exists; its steps are already made' % out)
    q = cg.Queue(out, 'arts', cg.kit_version(), stamp())
    base = {'UNIT': str(unit), 'UU': uu}
    names = ', '.join(cg.sname(uu, s) for s, _ in secs)
    days = [d for _, ds in secs for d in ds]
    steps = []

    def step(kind, template, extra, detail='u%d' % unit):
        steps.append((kind, q.job(kind, course, detail, template, dict(base, **extra))))

    def own(kind, text, first, last):
        q.n += 1
        mp = dict(q.base, **base, COURSE=course, FIRST=str(first), LAST=str(last), JOB=cg.safe('%s-u%d' % (kind, unit)),
                  GATE=cg.GATE.replace('COURSE', course), DATE=stamp())
        mp['GRADENOTE'] = cg.fill(cg.grade_note(cg.grade_token(course)), mp, kind)
        mp['SUBJNOTE'] = cg.fill(cg.read(cg.KIT / 'notes' / 'subject-arts.txt').strip(), mp, kind)
        mp['COMMON'] = cg.fill(cg.read(cg.KIT / 'common.txt').strip(), mp, kind)
        mp['VOICE'] = cg.fill(cg.read(cg.KIT / 'voice.txt').strip(), mp, kind)
        name = '%03d-%s-%s-%d-%d.txt' % (q.n, kind, course, first, last)
        (out / name).write_text(cg.fill(text, mp, kind), encoding='utf-8', newline='\n')
        steps.append((kind, name))

    def stop(why):
        q.n += 1
        name = '%03d-STOP.txt' % q.n
        (out / name).write_text(why + '\n', encoding='utf-8', newline='\n')
        steps.append(('STOP', name))

    step('sec', 'section', {'SECTIONS': names})
    step('plan-read', 'plan-read', {'UNITS': str(unit), 'PART': 'u' + uu})
    step('plan-fix', 'plan-fix', {})
    stop('Claude reads the section plan of unit %d before any lesson is written.' % unit)
    step('data', 'data', {'SECTIONS': names, 'FIRST': str(days[0]), 'LAST': str(days[-1]),
                          'UNITLEVEL': 'You also write the unit-level rows (error register, readiness and end-of-unit '
                          'items, family note).', 'ENDITEMS': 'the end-of-unit items'})
    batches = [(s, ds[i:i + batch]) for s, ds in secs for i in range(0, len(ds), batch)]
    prior = sorted(int(r['day']) for r in rows)
    for s, ds in batches:
        before = max((d for d in prior if d < ds[0]), default=None)
        prev = ('Day %d is the first day of this course: there is no day before it.' % ds[0] if before is None else
                'The day before your first is day %d (courses/%s/*/d%03d.md); read it in full. If it is not written '
                'yet, read the latest written day before it.' % (before, course, before))
        steps.append(('day', q.job('day', course, 'days-%d-%d' % (ds[0], ds[-1]), 'day', dict(
            base, FIRST=str(ds[0]), LAST=str(ds[-1]), PREVDAY=prev, SECTIONTEXT='section %s (folder courses/%s/%s/, '
            'days %d to %d of it)' % (s, course, cg.sname(uu, s), ds[0], ds[-1])), gate=(ds[0], ds[-1]))))
    for _, ds in batches:
        own('day-read', DAY_READ, ds[0], ds[-1])
    own('day-fix', DAY_FIX, days[0], days[-1])
    step('key', 'key', {})
    stop('Unit %d is written. Claude checks it, commits it and does the final reads.' % unit)
    for _, name in steps:
        f = out / name
        f.write_text(rooted(f.read_text(encoding='utf-8')), encoding='utf-8', newline='\n')
    (out / 'steps.csv').write_text('step,kind,file\n' + ''.join('%s,%s,%s\n' % (n[:3], k, n) for k, n in steps),
                                   encoding='utf-8', newline='\n')
    order = HOME / 'order.txt'
    with order.open('a', encoding='utf-8', newline='\n') as f:
        f.write(out.name + '\n')
    print('%s: %d steps' % (out, len(steps)))


def current():
    """(folder, step, kind, file) of the first step with no done file, or None."""
    order = HOME / 'order.txt'
    for name in (order.read_text(encoding='utf-8').split() if order.exists() else []):
        for r in csv.DictReader((HOME / name / 'steps.csv').open(encoding='utf-8')):
            if not (HOME / name / ('%s.done.txt' % r['step'])).exists():
                return HOME / name, r['step'], r['kind'], r['file']
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest='cmd', required=True)
    m = sp.add_parser('make')
    m.add_argument('course')
    m.add_argument('unit', type=int)
    m.add_argument('--batch', type=int, default=6)
    sp.add_parser('next')
    d = sp.add_parser('done')
    d.add_argument('step')
    d.add_argument('message', type=Path)
    sp.add_parser('clear').add_argument('step')
    a = ap.parse_args()
    if a.cmd == 'make':
        return make(a.course, a.unit, a.batch)
    now = current()
    if a.cmd == 'next':
        if not now:
            print('STOP: no steps left. Tell the owner every step is done.')
        elif now[2] == 'STOP':
            print('STOP: %sTell the owner to ask Claude. Do no work in this chat.'
                  % (now[0] / now[3]).read_text(encoding='utf-8').replace('\n', ' '))
        else:
            print('Step %s (%s) of %s.\nYour job file: %s' % (now[1], now[2], now[0].name, (now[0] / now[3]).as_posix()))
        return None
    if not now or now[1] != a.step or (now[2] == 'STOP') != (a.cmd == 'clear'):
        sys.exit('gemini_steps: step %s is not the open step (open: %s)' % (a.step, now and '%s %s' % now[1:3]))
    text = 'cleared by the lead %s\n' % stamp() if a.cmd == 'clear' else a.message.read_text(encoding='utf-8')
    if len(text.strip()) < 10:
        sys.exit('gemini_steps: the last message is empty')
    (now[0] / ('%s.done.txt' % a.step)).write_text(text, encoding='utf-8', newline='\n')
    print('step %s closed' % a.step)


if __name__ == '__main__':
    main()
