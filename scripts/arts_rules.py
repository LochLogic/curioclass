"""The arts rules of progression.py and frame.py, tried on a small made-up course list (2026-12-29).

    python -X utf8 scripts/arts_rules.py --self-test

The arts rules were written before the arts rows and frames, so a passing check on the live files proves nothing about
them. This builds a folder with four courses, six steps and three frames that pass, then breaks one thing at a time and
asserts the check says so. The made-up rows live only here. The rules: docs/courses/arts/STANDARD.md; the shapes:
progression.py's docstring and data/plans/README.md.
"""
import csv
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
MAIN, OPT, SETS, OWN = 'visual-art-grade-4', 'visual-art-grade-5', 'drama-and-dance-grades-k-to-2', 'portfolio-year'
PLACED = [(MAIN, 'va-g4-one', 'lead'), (MAIN, 'va-g4-two', 'check'), (OPT, 'va-g4-two', 'opening'),
          (OPT, 'va-g5-one', 'lead'), (SETS, 'th-k2-one', 'lead')]


def ids(strand, grade):
    """Real ids of one strand and grade, from the standards file."""
    import progression as P
    return [c for c in P.codes(P.ANCHOR['arts']) if c.startswith(strand.upper() + ':')
            and (P.code_grades('arts', c) or ([], []))[0] == [grade] and not P.ANCHOR_SKIP['arts'].search(c)]


def good():
    """{skill id: row}: two grade 4 steps, one that rides along, one grade 5 step, one step of an optional set."""
    import progression as P
    v4, v5, t2 = ids('va', '4'), ids('va', '5'), ids('th', '2')

    def row(sid, strand, grade, standard, stage, role='lead', assumes=''):
        r = dict.fromkeys(P.COLS + P.ARTS_COLS, '')
        r.update(skill_id=sid, strand=strand, grade=grade, standard=standard, stage=stage, role=role, assumes=assumes,
                 notes='made up', can_do='Does a made-up thing.', basis='craft')
        return r
    rows = [row('va-g4-one', 'va', '4', v4[0] + '; ~' + v4[1], '4'),
            row('va-g4-two', 'va', '4', '~' + v4[1], '4', 'check'),
            row('va-g4-habit', 'va', '4', '~' + v4[2], '4', 'rides along'),
            row('va-g5-one', 'va', '5', v5[0], '5', assumes='va-g4-two'),
            row('th-k2-one', 'th', '2', '~' + t2[0], 'K to 2')]
    out = {r['skill_id']: r for r in rows}
    out['va-g4-two']['hands_on'] = 'va-g5-one'
    return out


def write(path, cols, rows):
    with open(path, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, cols, lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def excluded(rows):
    """Every other id of a taught grade of a strand that has rows, each with a reason."""
    import progression as P
    named = {c.strip().lstrip('~') for r in rows.values() for c in r['standard'].split(';')}
    return [c for s in sorted({r['strand'] for r in rows.values()}) for g in P.ARTS_TAUGHT[s] for c in ids(s, g)
            if c not in named]


def put(R, rows, placed=PLACED, excl=None):
    import progression as P
    d = R / 'data' / 'progressions'
    write(d / 'arts.csv', P.COLS + P.ARTS_COLS, rows.values())
    write(d / 'arts-courses.csv', ['course', 'skill_id', 'role'], [dict(zip(('course', 'skill_id', 'role'), p)) for p in placed])
    write(d / 'arts-excluded.csv', ['code', 'reason'],
          [{'code': c, 'reason': 'made up'} for c in (excluded(rows) if excl is None else excl)])


def progression_cases(R):
    import progression as P
    v4, v5, t2 = ids('va', '4'), ids('va', '5'), ids('th', '2')

    def fails(change=None, placed=PLACED, excl=None):
        rows = good()
        if change:
            change(rows)
        put(R, rows, placed, excl)
        return P.check('arts')[0]

    def cell(sid, col, value):
        return lambda rows: rows[sid].__setitem__(col, value)
    assert not fails(), fails()
    cases = [
        ('an optional set owns nothing', dict(change=cell('th-k2-one', 'standard', t2[0])), 'claims no standard'),
        ('a step that rides along owns nothing', dict(change=cell('va-g4-habit', 'standard', v4[2])), 'claims no standard'),
        ('no step outside the sets rests on one', dict(change=cell('va-g5-one', 'assumes', 'th-k2-one')),
         'nothing outside an optional set may depend on one'),
        ('nothing rests on a step that rides along', dict(change=cell('va-g5-one', 'assumes', 'va-g4-habit')),
         'nothing may rest on it'),
        ('an id sits in its own strand', dict(change=cell('va-g4-two', 'standard', '~' + ids('mu', '4')[0])),
         'not an id of its strand'),
        ('an id has one owner', dict(change=cell('va-g4-two', 'standard', v4[0])), 'is owned by two rows'),
        ('checked and in part are two states', dict(change=cell('va-g4-two', 'standard', '~' + v4[0])),
         'both checked and in part'),
        ('no id is in none of the three states', dict(excl=excluded(good())[1:]), 'in none of the three states'),
        ('excluded and named are two states', dict(excl=excluded(good()) + [v4[0]]), 'is excluded and named by a row'),
        ('an optional stage sits in its band\'s last grade', dict(change=lambda rows: rows['th-k2-one'].update(
            grade='1', standard='')), 'stage K to 2 sits in grade 2, not 1'),
        ('a role is one of three', dict(change=cell('va-g4-two', 'role', 'deepen')), "role 'deepen' is not one of"),
        ('a step says what a child can do', dict(change=cell('va-g4-two', 'can_do', '')), 'blank can_do'),
        ('nothing sits above the second course', dict(change=lambda rows: rows['va-g5-one'].update(
            grade='11', standard='')), 'no arts course sits above'),
        ('every step has a course', dict(placed=PLACED[1:]), 'va-g4-one is in no course'),
        ('a step that rides along is not placed', dict(placed=PLACED + [(MAIN, 'va-g4-habit', 'lead')]), 'is not placed'),
        ('a placement has a known role', dict(placed=PLACED[1:] + [(MAIN, 'va-g4-one', 'review')]), "role 'review' is not one of"),
        ('a step is placed once in a course', dict(placed=PLACED + PLACED[:1]), 'placed twice'),
        ('a placement names a live course', dict(placed=PLACED + [('visual-arts-grades-3-to-5', 'va-g4-one', 'lead')]),
         'not an active arts course'),
        ('a course teaches its own grade', dict(placed=PLACED + [(OPT, 'va-g4-one', 'lead')]), 'taught in a grade 5 course'),
        ('an opening step is not from above', dict(placed=PLACED + [(MAIN, 'va-g5-one', 'opening')]), 'opens a grade 4 course'),
        ('a set\'s step stays in the set', dict(placed=PLACED + [(MAIN, 'th-k2-one', 'lead')]), 'sits in an optional set'),
        ('a strand stays in its courses', dict(placed=PLACED + [('music-grade-4', 'va-g4-one', 'lead')]), 'a va step in a course of mu'),
    ]
    missed = [(name, want) for name, kw, want in cases if not any(want in x for x in fails(**kw))]
    assert not missed, '%d rule(s) not caught: %s' % (len(missed), missed)
    # the state before any row is written passes: no strand is asked until it has rows
    put(R, {}, [], [])
    assert not P.check('arts')[0], P.check('arts')[0]
    return len(cases)


def frame_text(title, days, units, checks):
    """A frame in the arts shape. units: [(days, skills, owned)]."""
    out = ['# Course frame: ' + title, '', 'Made up.', '', '## The course in brief', '',
           '- **Units.** %d.' % len(units), '- **Days.** %d lessons, 40 minutes a lesson, 1 lesson a week.' % days,
           '- **Paper path.** A paper path runs all year.', '- **Sensitivity reads.** None.', '',
           '## Seams', '', 'va-g4-one, va-g4-two, va-g5-one.', '', '## Models carried', '', 'None.', '', '## Units', '',
           '| # | Unit and compelling question | Days | Skills | Owned standards | Processes, anchors and works | What students '
           'learn | Why this unit, here | Check set adds | Sensitive topics and teacher notes |', '|' + '---|' * 10]
    for n, (d, skills, owned) in enumerate(units, 1):
        out.append('| %d | Unit %d: what is it? | %d | %s | %s | Creating | %s | First | None | None |' % (
            n, n, d, skills or 'None', owned or 'None', ' '.join(ids('va', '4')[:3] + ids('th', '2')[:1])))
    out += ['', '## Course-level checks', '', checks, '', '## Cross-subject', '', 'None.', '', '## For the lead', '', 'None.', '']
    return '\n'.join(out)


ONE = ('| Check | After unit | Check days | Respond days | What it checks |\n|---|---|---|---|---|\n'
       '| End of course | %d | 1 | 1 | Everything |')
NONE = 'None. Each unit ends in its own showing.'


def frame_cases(R):
    v4 = ids('va', '4')

    def run(frames, placed=PLACED):
        put(R, good(), placed)
        for slug, text in frames.items():
            p = R / 'docs' / 'courses' / slug / 'frame.md'
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding='utf-8')
        out = ''
        for cmd in ('sync', 'check'):
            r = subprocess.run([sys.executable, '-X', 'utf8', str(R / 'scripts' / 'frame.py'), cmd], cwd=R, text=True,
                               encoding='utf-8', capture_output=True)
            out = r.stdout + r.stderr
        return r.returncode, out
    fine = {MAIN: frame_text('Visual Art, grade 4', 32, [(15, 'va-g4-one', v4[0]), (15, 'va-g4-two', '')], ONE % 2),
            SETS: frame_text('Drama and Dance', 12, [(12, 'th-k2-one', '')], NONE),
            OWN: frame_text('Portfolio Year', 48, [(23, '', ''), (23, '', '')], ONE % 2)}
    code, out = run(fine)
    assert code == 0, 'the good frames: ' + out
    with open(R / 'data' / 'plans' / 'calendar.csv', encoding='utf-8', newline='') as f:
        on = {r['course'] for r in csv.DictReader(f)}
    assert on == {MAIN, OWN}, 'an optional set has no place in the year: %s' % sorted(on)

    def expect(frames, wants, placed=PLACED):
        code, out = run(dict(fine, **frames), placed)
        missed = [name for name, want in wants if not code or not re.search(want, out)]
        assert not missed, 'not caught: %s\n%s' % (missed, out)
        return len(wants)
    n = expect({MAIN: frame_text('Visual Art, grade 4', 30, [(15, 'va-g4-one', v4[0]), (15, 'va-g4-two', '')], NONE),
                SETS: frame_text('Drama and Dance', 14, [(12, 'th-k2-one', '')], ONE % 2)},
               [('only an optional set may go without a course-level check', MAIN + r': no course-level check could be read'),
                ('an optional set has no course-level check', SETS + r': an optional set has no course-level check'),
                ('an optional set has no other days', SETS + r': unit days add to 12; the course has 14')])
    n += expect({MAIN: frame_text('Visual Art, grade 4', 32, [(15, 'va-g4-one; va-g5-one', v4[0] + '; ' + ids('va', '5')[0]),
                                                             (15, 'va-g4-two', '')], ONE % 2),
                 OWN: frame_text('Portfolio Year', 48, [(23, '', v4[0]), (23, '', '')], ONE % 2)},
                [('a frame teaches only steps placed in it', MAIN + r' unit 1: skill va-g5-one is not one of the course rows'),
                 ('a frame checks only ids of steps placed in it', MAIN + r' unit 1: owned standard %s is not owned'
                  % re.escape(ids('va', '5')[0])),
                 ('the Portfolio Year owns no id', OWN + r' unit 1: owned standard \S+ is not owned')])
    n += expect({}, [('a role that is not lead, check or opening places nothing',
                      MAIN + r' unit 1: skill va-g4-one is not one of the course rows'),
                     ('the Portfolio Year teaches no step', OWN + r': this course teaches no step of its own, but 1 ')],
                [(MAIN, 'va-g4-one', 'review')] + PLACED[1:] + [(OWN, 'va-g5-one', 'lead')])
    n += expect({}, [('any other course needs a step', MAIN + r': its rows cell finds no progression row')], PLACED[2:])
    # a second course teaches its first-level openings again and claims none of their ids; a first course claims them
    import frame as F
    put(R, good(), [('art-2', 'va-h1-a', 'opening'), ('art-2', 'va-h2-b', 'lead'), ('art-1', 'va-h1-a', 'opening')])
    one, two = {'va-h1-a': {'grade': '9'}}, {'va-h1-a': {'grade': '9'}, 'va-h2-b': {'grade': '10'}}
    root, F.ROOT = F.ROOT, str(R)
    try:
        assert F.returning('art-2', two) == {'va-h1-a'}, 'a second course claims a first-level opening'
        assert F.returning('art-1', one) == set(), 'a first course does not claim its openings'
    finally:
        F.ROOT = root
    return n + 2


def self_test():
    import progression as P
    import stale
    with tempfile.TemporaryDirectory() as t:
        R = Path(t)
        shutil.copytree(ROOT / 'data' / 'standards', R / 'data' / 'standards')
        (R / 'scripts').mkdir()
        for p in (ROOT / 'scripts').glob('*.py'):
            shutil.copy(p, R / 'scripts')
        for d in ('data/progressions', 'data/plans', 'docs/courses'):
            (R / d).mkdir(parents=True)
        shutil.copy(ROOT / 'data' / 'courses.csv', R / 'data')
        shutil.copy(ROOT / 'docs' / 'courses' / 'CALENDAR.md', R / 'docs' / 'courses')
        with open(ROOT / 'data' / 'plans' / 'course-list.csv', encoding='utf-8', newline='') as f:
            rows = [r for r in csv.DictReader(f) if r['subject'] == 'arts']
        for r in rows:
            r['rows'] = 'placed:' + r['id'] if r['id'] in (MAIN, SETS, OWN) else ''
        write(R / 'data' / 'plans' / 'course-list.csv', list(rows[0]), rows)
        live = P.ROOT, stale.ROOT
        try:
            P.ROOT, stale.ROOT = str(R), type(stale.ROOT)(R)
            a = progression_cases(R)
            b = frame_cases(R)
        finally:
            P.ROOT, stale.ROOT = live
    print('arts_rules self-test: ok (%d progression rules, %d frame rules)' % (a, b))
    return 0


if __name__ == '__main__':
    sys.exit(self_test() if sys.argv[1:] == ['--self-test'] else print(__doc__) or 2)
