"""Write docs/courses/<course>/DEFAULTS.md, what holds every day of a course, from band and subject blocks.

    python -X utf8 scripts/defaults.py <course>|all [--force] [--dry]

Built 2026-11-18 for later.csv L76; two lines added after the L78 confirm probe (science and math probe: neither course had a DEFAULTS.md, so caps and "what holds
every day" fell back to general defaults; docs/reviews/probe-science-math-2026-11-18.md). The day length comes from
data/plans/frames.csv; the rest from the blocks below: one per grade band, one per subject, and the probe rules every
course shares. A section plan or day writes only what differs. Never overwrites a DEFAULTS.md without --force: a
course's own file (kindergarten social studies, written at its probe) is the course's, and edits made to a generated
file by hand are kept. Grade 4 math and grade 6 ELA's older folders are never touched.

The numbers marked "ours, untested" are starting caps, to be moved by the first probe in that band.
"""
import csv
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import subjects  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FRAMES = ROOT / 'data' / 'plans' / 'frames.csv'
BLIND = ('math-4', 'ela-6')
SUBJECT = {'math': 'math', 'science': 'science', 'ela': 'English', 'social-studies': 'social studies',
           # the chain run subjects (2026-12-11): frames.csv subject -> words
           'library': 'library and research skills', 'computer-science': 'computer science', 'health': 'health',
           'physical-education': 'physical education', 'sel': 'social and emotional learning',
           'eld': 'English language development', 'cte': 'career education',
           'arts': 'Arts and Music'}


BAND_LABEL = {'k2': 'K2', '35': '35', '68': '68', '912': 'HS'}   # subjects.band_of id -> this file's block names


def band(g):
    """frames.csv grade ('K', '1' ... '12') -> block name, through subjects.band_of (data/bands.csv, L128); int()
    still refuses a span such as '6-8', as before."""
    g = g.split('-')[0].strip()        # a band course (k-2, 3-5, 6-8, 9-12) takes its youngest grade's block
    n = 0 if g.upper() == 'K' else int(g)
    return BAND_LABEL.get(subjects.band_of('k' if n <= 0 else n), 'HS')


STUDENT_CAP = {'K': 60, '1': 100, '2': 150}   # words a student reads; grades 3 to 5 350 (LESSON-DAY), then below
BAND_CAP = {'35': 350, '68': 400, 'HS': 450}

# Words a minute a slow reader manages, for test days and new ELA passages (ruled 2027-01-01 as "Count them by time";
# LESSON-DAY.md, "Tests and new passages are held by time"). Kindergarten to grade 2 keep the word limit.
SLOW_PACE = {3: 60, 4: 75, 5: 85, 6: 110}   # grade 7 and up 120; ours, untested


def time_line(r):
    """The line that holds test days, and new ELA passages, by time; None for kindergarten to grade 2."""
    g = r['grade'].split('-')[0].strip().upper()
    if g == 'K' or int(g) < 3:
        return None
    return ('**%s by time,** not by the word limit: a slow reader, at %d words a minute, reads everything and still '
            'finishes the questions in the minutes given. What does not fit is shortened or split (docs/courses/'
            'LESSON-DAY.md, "Tests and new passages are held by time").' % (
                'Test and check days, and a new passage at the end of a lesson, are held' if r['subject'] == 'ela'
                else 'Test and check days are held', SLOW_PACE.get(int(g), 120)))


BAND = {
    'K2': [
        '**Children read little or not at all.** The student page is pictures, boxes to draw in and short labels; a '
        'line on the teacher page says what to read aloud (in English, the text the day teaches children to read is '
        'printed for them). 18 point type.',
        '**Stems are spoken.** An exit or end item asks one thing, aloud, in a child\'s words; three asks in one stem '
        'are three items. Exit and end items have `path` spoken in items.csv unless the plan names a drawing or a '
        'written word the child can make.',
        '**Turns are counted.** A part where each child takes a turn is children times turn length, and one adult '
        'hears one child at a time: an exit or check heard one by one costs children times minutes for one adult (25 '
        'children at 1 minute is 25 minutes), so it is split across days or replaced by a move every child shows at '
        'once. A rotating six heard is fine for talk, with a record column naming who was heard, but it never stands in '
        'for an exit or a `Show:` (docs/courses/ENGINES.md).',
        '**One marking scale:** shown, shown with help, not yet seen.',
        '**Stories:** one actor per scene, so a child can say who did what; practice cases are invented and the '
        'teacher says so aloud.',
        '**At home.** 15 to 30 minutes, one grown-up or older child, any day skippable; the exit is asked aloud.',
    ],
    '35': [
        '14 point type; no sentence over 15 words.',
        '**At home.** 30 to 40 minutes, one parent and one child, at most 170 words; no timer, grade or score.',
    ],
    '68': [
        '12 point type.',
        '**At home.** 30 to 40 minutes, one parent and one student, at most 170 words; no timer, grade or score.',
    ],
    'HS': [
        '12 point type.',
        '**At home.** 30 to 40 minutes, a student working alone or with anyone at home, at most 170 words; no timer, '
        'grade or score.',
    ],
}

SUBJ = {
    'science': [
        '**Shared equipment fits the minutes.** Groups times minutes a turn fits inside the part, or the reading is a '
        'demonstration with readings shared. Field 8 of the unit plan sets supply and safety limits; a task they forbid '
        'is not written.',
        '**Real readings, with a fallback.** The class measures where it can; an invented record is the named fallback, '
        'said aloud to be invented, and the plan says what happens when a reading fails. Safety notes name the '
        'equipment actually used. A reading sits inside the instrument\'s step (a 1 g scale cannot show 0.7 g), and '
        'clean-up (goggle cleaning, handwashing) has its supplies and minutes.',
        '**Set-ups for later units** take at most 5 minutes of a day and are named as set-ups.',
    ],
    'math': [
        '**Notation is taught before it is tested,** across section edges too. The key opens with the line lesson.py '
        'picks by standard.',
        '**Every tool has a paper path,** and every question is an items.csv row with a computed key.',
    ],
    'ela': [
        '**Core texts are written or checked before days.** A text still "to write" stops the day skeleton; the day '
        'writer never writes one.',
        '**A cold check reads a new text,** not one taught, and does not restate the taught text\'s central idea.',
        '**Reading fits the minutes:** about 120 words a minute in class alongside the day\'s other parts; more goes '
        'to a read-aloud or home reading, named. Content notes name what the texts contain, not only the topic.',
    ],
    'library': [
        '**Sources are real or labeled invented,** printed or saved as pages; an open search has a stop rule and a '
        'named fallback page. The skill card is withdrawn before the check (docs/courses/library/APPROACH.md).',
    ],
    'computer-science': [
        '**Every device task has an unplugged or paper path,** and devices, accounts and rooms follow the standard\'s '
        'rules (docs/courses/computer-science/STANDARD.md); no student shares personal data or makes an account.',
    ],
    'arts': [
        '**Making comes first, and taste is never scored.** The check scores the technique and the look-fors the unit '
        'plan names, never talent, neatness or whether the work is liked; the step card is withdrawn before the check.',
        '**Set-up and clean-up have their own minutes** (docs/courses/arts/STANDARD.md 3.4), with a free or '
        'found-material option for every supply, and the unit plan\'s safe-use rules on the teacher page.',
        '**Nobody performs or shows alone unless they choose to.** Work is studied with its rights line; nothing sacred '
        'or ceremonial is copied, worn or acted out (docs/courses/arts/APPROACH.md, Sensitive ground).',
    ],
    'health': [
        '**Sensitive units follow their opt-out and family-note rules;** no talk of weight, size or good and bad foods, '
        'no scare tactics, and no student discloses (docs/courses/health/STANDARD.md).',
    ],
    'physical-education': [
        '**Safety and space first:** every activity fits the space, equipment and weather the frame names, with a '
        'low-equipment and a wet-weather version; a new skill is first tried with the teacher watching.',
    ],
    'sel': [
        '**One named skill with its steps;** cases are invented and said to be; no student is asked to share a '
        'personal struggle, and the disclosure steps hold (docs/courses/sel/STANDARD.md).',
    ],
    'eld': [
        '**One language goal a day** (a language use, its forms and the content it is used on), with the supports the '
        'band frame names; a student is never scored on content knowledge in place of language.',
    ],
    'cte': [
        '**Real jobs and data are dated and sourced;** an inventory is used for reflection, never to sort a student; '
        'no student shares family income or status (docs/courses/career-education/STANDARD.md).',
    ],
    'social-studies': [
        '**Sources are free and checked once for the course** at plan data (status `checked: <date>`); a passage that '
        'cannot be checked is cut. A reserved source is never named before its day.',
        '**Sensitive topics** follow the frame\'s lines; no student reports on home, family, money, bodies or religion.',
    ],
}

COMMON = [
    '**Repair slots fit what is routed to them.** Every hand-back lands in a named part of its day (handbacks.csv '
    '`where`) that holds its minutes; a warm-up holds one repair of at most 5 minutes, more goes to the small group '
    'during On your own (plan.py checks).',
    '**Exits ask a transfer:** a new case that needs the day\'s idea, not the worked example in new numbers.',
    '**Talk.** Every student may pass in public talk; no one is the example of a mistake.',
]


ELA_EXIT = ("**Exits ask a transfer on the day's text:** a reserved passage or an unread part of the unit's own texts "
            "that needs the day's idea, never a card invented for the exit and never the worked passage. A Goal map's "
            '"new passage" or "fresh passage" means such a passage, unless the plan names a cold assessment text in '
            'ela-texts.csv. An item on an invented card has needs_text no (cold-read fix 2026-11-24).')


SHOW_HINT = {   # the Show: word a writer reaches for first in each engine (docs/courses/ENGINES.md)
    'explicit': 'boards', 'problem-first': 'jot, then boards', 'foundations': 'say together', 'skills': 'boards', 'text': 'jot',
    'writing': 'jot', 'seminar': 'jot', 'investigation': 'jot', 'sources': 'mark the page', 'project': 'jot',
    'code': 'jot', 'language': 'say together', 'people-skill': 'fingers', 'studio': 'try it on the signal',
    'rehearsal': 'try it on the signal', 'movement': 'try it on the signal'}


def shape_line(r):
    """The course's day engines with its minutes (docs/courses/ENGINES.md; Lemay, 2026-12-14). r: its frames.csv row."""
    import dayshape
    eg, k1 = dayshape.engines(), dayshape.band_of(r['grade']) == 'k2'
    blocks = dayshape.blocks_of(r)
    out = []
    for name, bmin in blocks:
        by = {}
        for kind in ('Understanding', 'Fluency', 'Application'):
            by.setdefault(dayshape.default_engine(r, kind, name), []).append(kind)
        bits = []
        for e, kinds in by.items():
            row = eg[e]
            own = int(row['own_k1'] if k1 else row['own'] or 0)
            parts = ', '.join('/'.join(sorted(st)) + ('' if not o else ' (optional)') for st, o in row['steps'])
            if e == 'explicit':
                s_ = dayshape.share(bmin, dayshape.band_of(r['grade']))
                parts = ('Warm-up %d to %d min; Teach and Together %d to %d, every student showing each answer '
                         '(`Show: boards`: a sheet protector over card and a dry-erase marker; on the paper path a sheet '
                         'held up); On your own at least %d, with the teacher\'s small group picked from the last exit; '
                         'Partners at most %d; Exit ticket' % (s_['warm'] + s_['teach+together'] + (s_['own'][0], s_['partners'][1])))
            else:
                parts += '; %s at least %d min; `Show: %s` (or another word on the list)' % (
                    ' and '.join(sorted(row['own_set'])), int(own * bmin / 100 + 0.5), SHOW_HINT.get(e, 'jot'))
            bits.append('%s days `%s`%s: %s' % ((', '.join(kinds[:-1]) + ' and ' + kinds[-1]) if len(kinds) > 1 else kinds[0], e, '' if row['status'] == 'proven' else
                                                 ' (provisional)', parts))
        out.append(('%s block, %d min: ' % (name, bmin) if name else '') + '. '.join(bits))
    return ('**The day shape** (docs/courses/ENGINES.md; `python -X utf8 scripts/dayshape.py shape --course %s` prints '
            'it): ' % r['course']) + ' '.join(x + '.' for x in out) + (
        ' Every part name starts with a role word; each block opens with a Warm-up, carries a `Show:` line before work '
        'alone and ends with an Exit ticket. A section plan names another engine for a day only with a reason. Check '
        'and Respond days keep their own shape.')


def frames():
    with open(FRAMES, encoding='utf-8', newline='') as f:
        return [r for r in csv.DictReader(f) if not any(b in r['course'] for b in BLIND)]


def text(r):
    g, b = r['grade'], band(r['grade'])
    lo, hi = int(r['minutes_min']), int(r['minutes_max'])
    mins = '%d minutes' % lo if lo == hi else '%d to %d minutes' % (lo, hi)
    cap = 'at most {:,} words of teacher prose (15 a minute of the day)'.format(15 * hi) if lo == hi else \
        'teacher prose at most 15 words a minute of the day\'s own length (%d at %d minutes)' % (15 * hi, hi)
    g0 = g.split('-')[0].strip().upper()
    student = STUDENT_CAP.get(g0) or BAND_CAP[b]
    grade = 'Kindergarten' if g == 'K' else 'Grade %s' % g
    generic = r['title'].lower().startswith(('math', 'science', 'english', 'social', 'grade', 'kindergarten'))
    L = ['# %s: what holds every day' % (('%s %s' % (grade, SUBJECT[r['subject']])) if generic else r['title']),
         '',
         'Generated %s by scripts/defaults.py (later.csv L76) from its band and subject blocks; edit any line that '
         'differs for this course and it is kept. A section plan or day writes only what differs from this.'
         % date.today().isoformat(),
         '',
         '- **The day.** %s (frames.csv); %s.' % (mins, cap),
         '- ' + shape_line(r),
         '- **Student page:** at most %d words a student reads, everything printed included (ours, untested)%s' % (
             student, '.' if b == 'K2' else '; ' + BAND[b][0])]
    if time_line(r):
        L.append('- ' + time_line(r))
    common = [ELA_EXIT if x.startswith('**Exits ask') and r['subject'] == 'ela' else x for x in COMMON]
    L += ['- ' + x for x in (BAND[b] if b == 'K2' else BAND[b][1:]) + SUBJ[r['subject']] + common]
    return '\n'.join(L).replace('#  ', '# ').replace('  :', ':') + '\n'


def main(a):
    force, dry = '--force' in a, '--dry' in a
    a = [x for x in a if not x.startswith('--')]
    if not a:
        print(__doc__)
        return 2
    rows = frames()
    if a[0] != 'all':
        rows = [r for r in rows if r['course'] == a[0]]
        if not rows:
            print('%s is not a course in data/plans/frames.csv (or is held)' % a[0])
            return 1
    for r in rows:
        p = ROOT / 'docs' / 'courses' / r['course'] / 'DEFAULTS.md'
        if dry:
            print('---- %s\n%s' % (p, text(r)))
            continue
        if p.exists() and not force:
            print('%s: kept (exists)' % p.relative_to(ROOT))
            continue
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text(r), encoding='utf-8')
        print('%s: written' % p.relative_to(ROOT))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
