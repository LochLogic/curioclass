"""The lesson day shape: warm-up, teach and practise together, on your own, partners, exit (Lemay, 2026-12-14).

A teaching day (kind Understanding, Fluency or Application) runs in five slots, in this order:

1. **Warm-up.** Mixed fluency and retrieval; may hold one repair of at most 5 minutes.
2. **Teach** and **Together** (I do, we do). The teacher models in small steps, then the class works problems
   together and every child answers each one (a whiteboard held up, a sheet held up on the paper path).
3. **On your own** (you do). Every child works alone; the teacher circulates and pulls the small group that
   yesterday's exits flagged for a short reteach.
4. **Partners.** Compare answers and explain one, or a short partner game on the same skill.
5. **Exit ticket.**

Why: Rosenshine 2012 (guided practice with a check of every student, then independent practice) and a grade 2
teacher's review of math grade 2 unit 1 (2026-12-13), which found our days mostly partner work with no whole-class
"we do" and no solo block. The minutes are shares of the course's day (DEFAULTS.md), not one district's numbers.
The rule and its reasons: docs/courses/LESSON-DAY.md, "The day shape". Assessment (Check) and Respond days keep
their own shape.

This check is report-only (it never fails a gate) until a course is named in BINDING. Math binds from grade 1 once
grade 1's first unit passes on the new shape; every other subject binds on Lemay's word, subject by subject.

    python -X utf8 scripts/dayshape.py report [--course <course>] [--plans | --days] [--verbose]
    python -X utf8 scripts/dayshape.py ranges <minutes> [--band k2]
    python -X utf8 scripts/dayshape.py self-test
"""
import collections
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BINDING = set()   # courses where a shape finding fails the gate; empty while the check is report-only

TEACHING_KINDS = {'Understanding', 'Fluency', 'Application'}
SLOTS = ['warm', 'teach', 'together', 'own', 'partners', 'exit']
LABEL = {'warm': 'Warm-up', 'teach': 'Teach', 'together': 'Together', 'own': 'On your own', 'partners': 'Partners',
         'exit': 'Exit ticket'}
NAME = [   # a part's name -> its slot; the first match wins. "Return and repair" and the like are 'other'
    ('warm', r'^(warm-?up|retrieval|fluency|mixed facts|counting)'),
    ('exit', r'^exit'),
    ('together', r'^together|we do|guided practice'),
    ('own', r'^on (your|their) own|you do|independent|alone'),
    ('partners', r'^partners?\b|^pairs\b'),
    ('teach', r'^teach|^model|^worked|^mini-?lesson|^read-?aloud'),
]
ALL_ANSWER = re.compile(r'white-?boards?|boards? up|every child (answers|shows|writes)|all (children|students) '
                        r'(answer|show|write)|show me|held up|hold up', re.I)


def share(day_min, band=''):
    """Minute ranges for each checked slot, from the day's length. Kindergarten and grade 1 (band 'k2' here, a band
    course K to 2 included) take a lower floor for solo work, 20 percent (6 minutes of a 30-minute day), since young
    children sustain less of it; the grade 2 review asked 15 to 20 minutes of a 60-minute day."""
    r = lambda x: max(1, int(x * day_min + 0.5))
    own_lo = 0.20 if band == 'k2' else 0.25
    return {
        'warm': (max(3, r(0.08)), max(5, r(0.17))),
        'teach+together': (r(0.25), r(0.35)),
        'own': (r(own_lo), r(0.35)),
        'partners': (max(2, r(0.08)), r(0.15)),
    }


def slot(name):
    n = name.strip().lower()
    for s, p in NAME:
        if re.search(p, n):
            return s
    return 'other'


def check(parts, day_min, kind, band='', respond_ok=False):
    """Findings for one teaching day. parts: [(minutes, name, text)] in order. Empty on a day kind the shape does
    not cover."""
    if kind not in TEACHING_KINDS:
        return []
    f, rng = [], share(day_min, band)
    got = collections.Counter()
    order = []
    for m, name, _ in parts:
        s = slot(name)
        got[s] += m
        order.append(s)
    if not got['together']:
        f.append('no "Together" part (guided practice where every child answers)')
    else:
        txt = ' '.join(t + ' ' + n for m, n, t in parts if slot(n) == 'together')
        if not ALL_ANSWER.search(txt):
            f.append('the "Together" part names no all-student response (whiteboards up, or a sheet held up)')
    lo, hi = rng['own']
    if not got['own']:
        f.append('no "On your own" part (each child working alone, at least %d min)' % lo)
    elif got['own'] < lo:
        f.append('"On your own" has %d min; the shape asks at least %d' % (got['own'], lo))
    tt = got['teach'] + got['together']
    lo, hi = rng['teach+together']
    if got['together'] and not lo <= tt <= hi:
        f.append('Teach and Together run %d min; the shape asks %d to %d' % (tt, lo, hi))
    lo, hi = rng['warm']
    if got['warm'] and not lo <= got['warm'] <= hi:
        f.append('the warm-up runs %d min; the shape asks %d to %d' % (got['warm'], lo, hi))
    if not got['warm']:
        f.append('no warm-up part')
    lo, hi = rng['partners']
    if got['partners'] > hi:
        f.append('Partners run %d min; the shape asks at most %d' % (got['partners'], hi))
    if got['other'] and not respond_ok:
        names = [n for m, n, _ in parts if slot(n) == 'other']
        f.append('parts outside the shape: %s (repairs go in the warm-up or the small group during On your own)'
                 % ', '.join('"%s"' % n for n in names))
    seen = [s for s in order if s in ('warm', 'together', 'own', 'exit')]
    want = [s for s in ('warm', 'together', 'own', 'exit') if s in seen]
    if [s for i, s in enumerate(seen) if s not in seen[:i]] != want:
        f.append('slots out of order: %s' % ', '.join(LABEL.get(s, s) for s in order))
    return f


SOLO = re.compile(r'\b(alone|independent(ly)?|on (their|your) own|by themselves|privately|silent(ly)?|own (sheet|page|'
                  r'paper|card)|individual(ly)?|each child (works|writes|solves|draws|marks))\b', re.I)
PAIR = re.compile(r'\b(pairs?|partners?|small groups|in groups|table groups|teams?|stations?)\b', re.I)


def substance(parts, day_min, band=''):
    """What the day does, whatever its parts are called: (whole-class practice where all answer, solo minutes,
    solo floor). Read from wording, so a signal, not a measure: it tells a renaming pass from a rewrite."""
    guided = any(ALL_ANSWER.search(n + ' ' + t) for m, n, t in parts)
    solo = sum(m for m, n, t in parts if slot(n) == 'own' or (SOLO.search(n + ' ' + t) and not PAIR.search(n + ' ' + t)))
    return guided, solo, share(day_min, band)['own'][0]


# ------------------------------------------------------------------ reading plans and days
PART = re.compile(r'^- \*\*(\d+) min\. (.+?)\.?\*\*(.*)$', re.M)
DAYPART = re.compile(r'^#### (\d+) min\. (.+?)\.?\s*$', re.M)


def frames():
    with open(ROOT / 'data' / 'plans' / 'frames.csv', encoding='utf-8', newline='') as f:
        return {r['course']: r for r in csv.DictReader(f)}


def band_of(grade):
    g = grade.split('-')[0].strip().upper()
    return 'k2' if g in ('K', '0', '1') else ''   # the lower solo floor is for kindergarten and grade 1 only


def days_csv(course):
    p = ROOT / 'data' / 'plans' / course / 'days.csv'
    if not p.exists():
        return {}
    with open(p, encoding='utf-8', newline='') as f:
        return {r['day']: r for r in csv.DictReader(f)}


def plan_days(course):
    """(day, [(min, name, text)]) from every section plan of the course."""
    for p in sorted((ROOT / 'docs' / 'courses' / course).glob('u[0-9]*-[0-9]*.md')):
        t = p.read_text(encoding='utf-8')
        for m in re.finditer(r'^## Day (\d+)\b.*?(?=^## |\Z)', t, re.M | re.S):
            yield m.group(1), p, [(int(x.group(1)), x.group(2).strip(), x.group(3)) for x in PART.finditer(m.group(0))]


def written_days(course):
    for p in sorted((ROOT / 'courses' / course).glob('u*/d[0-9]*.md')):
        if '-home' in p.name:
            continue
        t = p.read_text(encoding='utf-8')
        day = re.search(r'^day:\s*(\d+)', t, re.M)
        body = t.split('### The day', 1)[-1].split('\n### ', 1)[0]
        ps = [(m.start(), int(m.group(1)), m.group(2).strip()) for m in DAYPART.finditer(body)]
        parts = [(mn, nm, body[s:(ps[i + 1][0] if i + 1 < len(ps) else len(body))]) for i, (s, mn, nm) in enumerate(ps)]
        yield (day.group(1) if day else re.sub(r'\D', '', p.stem).lstrip('0')), p, parts


def report(courses, which, verbose):
    fr = frames()
    total = collections.Counter()
    for c in courses:
        if c not in fr:
            continue
        day_min = int(fr[c].get('minutes_max') or 0)
        band, dc = band_of(fr[c].get('grade', '')), days_csv(c)
        for kind_of, src in (('plans', plan_days), ('days', written_days)):
            if which and which != kind_of:
                continue
            n = off = need = 0
            reasons = collections.Counter()
            for day, p, parts in src(c):
                row = dc.get(str(int(day))) if day else None
                if not row or not parts:
                    continue
                fs = check(parts, day_min, row.get('kind', ''), band)
                if row.get('kind') not in TEACHING_KINDS:
                    continue
                n += 1
                guided, solo, floor = substance(parts, day_min, band)
                need += not (guided and solo >= floor)
                if fs:
                    off += 1
                    for x in fs:
                        reasons[re.sub(r'\d+', 'N', x.split(':')[0].split(' (')[0])] += 1
                    if verbose:
                        print('  %s day %s: %s' % (p.relative_to(ROOT).as_posix(), day, '; '.join(fs)))
            if n:
                total[kind_of + ' checked'] += n
                total[kind_of + ' off shape'] += off
                top = ', '.join('%s %d' % (k, v) for k, v in reasons.most_common(3))
                total[kind_of + ' lacking it in substance'] += need
                print('%-44s %-5s %4d teaching days, %4d off shape by name, %4d lack guided or solo practice by wording%s'
                      % (c, kind_of, n, off, need, ('  (' + top + ')') if top and verbose else ''))
    print('total: ' + ', '.join('%s %d' % kv for kv in sorted(total.items())))
    return 0


def self_test():
    ok = True

    def t(name, cond):
        nonlocal ok
        print(('ok    ' if cond else 'FAIL  ') + name)
        ok = ok and cond
    good = [(5, 'Warm-up', ''), (8, 'Teach', ''), (10, 'Together', 'boards up after each'),
            (20, 'On your own', ''), (7, 'Partners', ''), (10, 'Exit ticket', '')]
    t('a 60-minute day in the shape passes', check(good, 60, 'Understanding') == [])
    t('an assessment day is not checked', check([(60, 'Check', '')], 60, 'Check') == [])
    old = [(5, 'Warm-up', ''), (15, 'Return and repair', ''), (15, 'Model', ''), (18, 'Pairs', ''), (7, 'Exit', '')]
    fs = check(old, 60, 'Understanding')
    t('the old grade 2 day is off shape', any('Together' in x for x in fs) and any('On your own' in x for x in fs)
      and any('outside the shape' in x for x in fs))
    t('a Together part with no all-student response is named',
      any('all-student' in x for x in check([(5, 'Warm-up', ''), (20, 'Together', 'we solve two'),
                                               (20, 'On your own', ''), (10, 'Partners', ''), (5, 'Exit ticket', '')],
                                              60, 'Understanding')))
    t('kindergarten floor is 6 of 30', share(30, 'k2')['own'][0] == 6)
    k = [(4, 'Warm-up', ''), (9, 'Together', 'show me on whiteboards'), (7, 'On your own', ''), (4, 'Partners', ''),
         (6, 'Exit ticket', '')]
    t('a 30-minute kindergarten day in the shape passes', check(k, 30, 'Understanding', 'k2') == [])
    t('partners before alone is allowed', check([good[0], good[1], good[2], good[4], good[3], good[5]], 60,
                                                'Understanding') == [])
    t('alone before together is out of order', any('out of order' in x for x in check(
        [good[0], good[3], good[1], good[2], good[4], good[5]], 60, 'Understanding')))
    return 0 if ok else 1


def main(a):
    if not a or a[0] not in ('report', 'ranges', 'self-test'):
        print(__doc__)
        return 2
    if a[0] == 'self-test':
        return self_test()
    if a[0] == 'ranges':
        r = share(int(a[1]), 'k2' if '--band' in a and a[a.index('--band') + 1] == 'k2' else '')
        for k, (lo, hi) in r.items():
            print('%-15s %d to %d min' % (k, lo, hi))
        return 0
    courses = [a[a.index('--course') + 1]] if '--course' in a else sorted(frames())
    which = 'plans' if '--plans' in a else 'days' if '--days' in a else ''
    return report(courses, which, '--verbose' in a)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
