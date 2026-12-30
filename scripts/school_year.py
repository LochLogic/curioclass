r"""The reference school year: one default year per grade, used to check our own work, never to bind a school
(Lemay, 2026-12-07: "soft enough that it doesn't break everything", and the data is a selling point).

    python -X utf8 scripts/school_year.py check          warnings and notes (always exits 0; the gate runs it)
    python -X utf8 scripts/school_year.py budget         each grade's default week, course by course
    python -X utf8 scripts/school_year.py page DIR       write DIR/index.html, the presentable view (ops/year/)
    python -X utf8 scripts/school_year.py pack COURSE    the late-lean block a read of COURSE carries (READ_FEEDS)

What it reads (it writes no data):
- data/plans/calendar.csv, the school calendar (docs/courses/CALENDAR.md): which weeks each course's units fall in,
  with band courses already cut into their years' grades;
- data/plans/frames.csv: each course's minutes a lesson (a range) and lessons a week;
- data/plans/day-budget.csv: the reference load, one row per grade and course. `slot` groups courses a school picks
  between (one arts studio, one grade 12 math); `load` is default (in the reference day), option (a swap for the
  slot's default, not counted) or el (added for English learners, shown apart). `year` names the calendar grade a
  band course's year sits under when it is not the grade itself (high school arts levels).
- every frame's Units table (scripts/frame.py) and the progressions' cross_subject column.

What it checks, all soft (a warning is information for a later read, never a failure):
1. Day budget. A grade's default load, in minutes a week, per week of the year. `warn day-budget` when the low end of
   the range passes DAY_LIMIT minutes a day on average (about 6 hours of teaching), `note day-budget` when only the
   high end does. Lunch, recess and passing time are not counted: these are teaching minutes.
2. Lean timing within a grade. A cross_subject lean is "nice if they've had it", never a requirement (2026-12-07), and
   progression.py already fails a lean to a later grade. This adds the week: `warn late-lean` when, in the same grade,
   the host unit that teaches the leaned-on skill starts after the leaning unit ends; `note overlap-lean` when it
   starts during it. The leaning row should then lower its demand, repoint, or say "Just in time:" in its notes; the
   check only reports.
3. Into the reads (Lemay, 2026-12-07). For the courses in READ_FEEDS (English language development and library), every
   read carries the course's open flagged leans (`pack`, appended by codex_read.py and night_reads.py; Claude's own
   briefs run it too), and the reader says per lean what applies. A lean ruled to stand goes into
   data/plans/lean-rulings.csv (skill_id, lean, ruling, report) and leaves the open count; a fixed one drops out on
   its own. stamp.py accept warns when such a course's report has no "Late leans" section. A lean that names a standard code is matched to the earliest unit whose rows own that code.
"""
import csv
import html
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
PLANS = ROOT / 'data' / 'plans'
PROG = ROOT / 'data' / 'progressions'
GRADES = ['K'] + [str(i) for i in range(1, 13)]
WEEKS = 32
READ_FEEDS = ('english-language-development-', 'library-and-research-skills-')   # Lemay 2026-12-07: their reads
                                                                                 # take up the flagged leans
DAY_LIMIT = 360          # teaching minutes a day, on average over a week (5 days), before a grade is flagged
SUBJECT_NAMES = {'ela': 'ELA', 'math': 'Math', 'science': 'Science', 'social-studies': 'Social studies',
                 'computer-science': 'Computer science', 'library': 'Library', 'health': 'Health',
                 'physical-education': 'PE', 'sel': 'SEL', 'arts': 'Arts', 'cte': 'Career', 'eld': 'ELD'}


def read(p):
    with open(p, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def num(x, d=0.0):
    try:
        return float(x)
    except (TypeError, ValueError):
        return d


def weeks_of(cal, course, grade):
    """The weeks (1 to 32) in which a course meets under a calendar grade: every unit and check row it has there."""
    ws = set()
    for r in cal:
        if r['course'] == course and r['grade'] == grade:
            ws.update(range(int(r['first_week']), int(r['last_week']) + 1))
    return ws


def budget():
    """{grade: dict(courses=[...], el=[...], week_lo=[32], week_hi=[32])}; each course dict has course, subject, slot,
    lo, hi (minutes a week while it meets), weeks (set), options (other courses in its slot)."""
    cal = read(PLANS / 'calendar.csv')
    fr = {r['course']: r for r in read(PLANS / 'frames.csv')}
    load = read(PLANS / 'day-budget.csv')
    title = {r['id']: r['title'] for r in read(PLANS / 'course-list.csv')}
    out = {}
    for g in GRADES:
        rows = [r for r in load if r['grade'] == g]
        b = dict(courses=[], el=[], later=[], week_lo=[0] * WEEKS, week_hi=[0] * WEEKS)
        for r in rows:
            f = fr.get(r['course'])
            if not f and r['load'] == 'default':
                b['later'].append(title.get(r['course'], r['course']))      # no frame yet: no minutes to count
            if not f or r['load'] not in ('default', 'el'):
                continue
            pw = num(f['per_week'])
            c = dict(course=r['course'], subject=f['subject'], slot=r['slot'], title=f['title'],
                     lo=pw * num(f['minutes_min']), hi=pw * num(f['minutes_max']),
                     per_week=pw, minutes=(f['minutes_min'], f['minutes_max']),
                     weeks=weeks_of(cal, r['course'], r['year'] or g),
                     options=[x['course'] for x in rows if x['slot'] == r['slot'] and x['load'] == 'option'])
            if r['load'] == 'el':
                b['el'].append(c)
                continue
            b['courses'].append(c)
            for w in c['weeks']:
                if 1 <= w <= WEEKS:
                    b['week_lo'][w - 1] += c['lo']
                    b['week_hi'][w - 1] += c['hi']
        out[g] = b
    return out


def budget_lines(b):
    out = []
    for g in GRADES:
        x = b[g]
        lo, hi = max(x['week_lo']), max(x['week_hi'])
        avg = sum(x['week_lo']) / WEEKS
        if lo / 5 > DAY_LIMIT:
            out.append('warn day-budget: grade %s default load reaches %d to %d minutes a day in its busiest week '
                       '(over %d)' % (g, lo / 5, hi / 5, DAY_LIMIT))
        elif hi / 5 > DAY_LIMIT:
            out.append('note day-budget: grade %s default load reaches up to %d minutes a day at the high end of its '
                       'ranges (over %d)' % (g, hi / 5, DAY_LIMIT))
        out.append('note grade %s: %d to %d minutes a day in its busiest week, %d on average over the year; '
                   '+%d for English learners' % (g, lo / 5, hi / 5, avg / 5, sum(c['lo'] for c in x['el']) / 5)
                   + ('; not counted, no frame yet: %s' % '; '.join(x['later']) if x['later'] else ''))
    return out


# ------------------------------------------------------------------------------------------------ lean timing
def unit_places():
    """{skill_id: (course, unit)} from every frame's Units table, and {(course, unit): (grade, first week, last week)}
    from the calendar."""
    import frame
    where = {}
    for s in frame.found():
        try:
            f = frame.parse(s)
        except Exception:          # a frame that does not parse is frame.py's to report
            continue
        for i, u in enumerate(f['table']):
            m = re.match(r'\s*(\d+)', u.get('#', ''))
            n = int(m.group(1)) if m else i + 1
            for sid in re.split(r'[;,]\s*', u.get('Skills', '') or ''):
                sid = sid.strip().strip('`')
                if sid:
                    where.setdefault(sid, (s, n))
    span = {}
    for r in read(PLANS / 'calendar.csv'):
        if r['kind'] != 'unit':
            continue
        k = (r['course'], int(r['unit']))
        a, b = int(r['first_week']), int(r['last_week'])
        if k in span:
            g, a0, b0 = span[k]
            span[k] = (g, min(a, a0), max(b, b0))
        else:
            span[k] = (r['grade'], a, b)
    return where, span


def progressions():
    out = {}
    for p in sorted(PROG.glob('*.csv')):
        if p.stem.endswith('-excluded'):
            continue
        try:
            out[p.stem] = read(p)
        except (OSError, csv.Error):
            continue
    return out


def day_places():
    """{(course, skill_id): (grade, first week, last week)} from each written course's days.csv (the days that list the
    skill), placed on the calendar: a course day goes to the calendar row that holds it, spread evenly inside it."""
    rows = {}
    for r in read(PLANS / 'calendar.csv'):
        rows.setdefault(r['course'], []).append(r)
    out = {}
    for course, cal in rows.items():
        p = PLANS / course / 'days.csv'
        if not p.exists():
            continue
        try:
            days = read(p)
        except (OSError, csv.Error):
            continue
        for d in days:
            n = (d.get('day') or '').strip()
            if not n.isdigit():
                continue
            n = int(n)
            hit = [r for r in cal if int(r['first_day']) <= n <= int(r['last_day'])]
            if not hit:
                continue
            r = hit[0]
            a, b, sa, sb = int(r['first_day']), int(r['last_day']), int(r['first_school_day']), int(r['last_school_day'])
            sd = sa + (round((n - a) * (sb - sa) / (b - a)) if b > a else 0)
            w = (sd - 1) // 5 + 1
            for sid in re.split(r';\s*', d.get('skills') or ''):
                sid = sid.strip()
                if not sid:
                    continue
                k = (course, sid)
                if k in out and out[k][0] == r['grade']:
                    g, lo, hi = out[k]
                    out[k] = (g, min(lo, w), max(hi, w))
                elif k not in out:
                    out[k] = (r['grade'], w, w)
    return out


def leans():
    """[(level, line)] for leans whose host lesson comes later in the same grade. Where both courses have a written
    days.csv, the weeks are those of the days that list each skill; otherwise those of the units that hold it."""
    where, span = unit_places()
    days = day_places()
    prog = progressions()
    owners = {}   # (subject, code) -> skill ids whose standard cell names it
    for subj, rows in prog.items():
        for r in rows:
            for c in re.split(r';\s*', r.get('standard') or ''):
                c = c.strip().lstrip('~')
                if c:
                    owners.setdefault((subj, c), []).append(r['skill_id'])

    def place(sid):
        c = where.get(sid)
        if not c:
            return None
        if (c[0], sid) in days:
            return days[(c[0], sid)] + (c, 'day')
        if c in span:
            return span[c] + (c, 'unit')
        return None

    back = {r['skill_id']: r.get('cross_subject') or '' for rows in prog.values() for r in rows}
    out = []
    for subj, rows in prog.items():
        for r in rows:
            sid = r.get('skill_id', '')
            for x in re.split(r';\s*', r.get('cross_subject') or ''):
                m = re.match(r'\s*([a-z][a-z-]*):\s*(\S+)', x)
                if not m or m.group(1) == 'lit':
                    continue
                me = place(sid)
                if not me:
                    continue
                host_subj, ref = m.group(1), m.group(2)
                hosts = [ref] if ref in where else owners.get((host_subj, ref), [])
                places = [p for p in (place(h) for h in hosts) if p and p[0] == me[0]]   # same grade only
                if not places:
                    continue
                hg, ha, hb, (hc, hu), how = min(places, key=lambda p: p[1])
                (mc, mu) = me[3]
                ua, ub = span.get((mc, mu), me[:3])[1:]       # the leaning unit's weeks
                jit = ' (notes carry a "Just in time:" teach)' if 'just in time:' in (r.get('notes') or '').lower() else ''
                if any(re.search(r':\s*%s\b' % re.escape(sid), back.get(h, '')) for h in hosts):
                    jit += ' (two-way: the host row leans back on it)'
                what = '%s (%s unit %d, weeks %d-%d, grade %s) leans on %s:%s, first taught in %s unit %d in week %d' % (
                    sid, mc, mu, ua, ub, me[0], host_subj, ref, hc, hu, ha)
                if ha > ub:
                    out.append(('warn', 'warn late-lean: ' + what + ', after the unit ends' + jit, mc, sid, '%s:%s' % (host_subj, ref)))
                elif ha > me[1]:
                    out.append(('note', 'note overlap-lean: ' + what + ', during the unit (first used in week %d)' % me[1]
                                + jit, mc, sid, '%s:%s' % (host_subj, ref)))
    rules = rulings()
    out = [t for t in set(out) if (t[3], t[4]) not in rules]
    return sorted(out, key=lambda t: (t[0] != 'warn', t[1]))


def rulings():
    """{(skill_id, lean): ruling} from data/plans/lean-rulings.csv: a read's call that a flagged lean stands as written
    (or was handled another way). A ruled lean leaves the open count and the read packs."""
    p = PLANS / 'lean-rulings.csv'
    if not p.exists():
        return {}
    return {(r['skill_id'].strip(), r['lean'].strip()): r['ruling'] for r in read(p)}


def feeds_reads(course):
    """True for a course whose flagged leans go into its reads (READ_FEEDS)."""
    return any(course.startswith(p) for p in READ_FEEDS)


def read_pack(course):
    """The block every read of a READ_FEEDS course carries (codex_read.py, night_reads.py and Claude's own briefs
    append it): the course's open flagged leans and what the reader does with each. Empty for other courses and for
    a course with none open."""
    if not feeds_reads(course):
        return ''
    mine = [t for t in leans() if t[2] == course]
    if not mine:
        return ''
    L = ['', '## Cross-subject links that come late on the reference year (scripts/school_year.py, Lemay 2026-12-07)',
         '',
         'On the reference school year (docs/courses/CALENDAR.md), these leans in this course point at another '
         "subject's lesson that is first taught later in the same grade. A lean is \"nice if they've had it\", never a "
         'requirement, so a late lean is not a FIRM fault on its own. For each one that falls inside the files you '
         'read, say in a "Late leans" section of the report, one line each, which applies: (a) lower the demand so the '
         'row stands without the host lesson; (b) repoint to an earlier skill; (c) add a "Just in time:" teach to the '
         'row\'s notes; (d) it stands as written (a two-way link, or the host is reviewed, not first taught). Call it '
         'FIRM only where the row or day cannot run without the host lesson. Skip any that fall outside your files.', '']
    for t in mine:
        L.append('- ' + t[1])
    return '\n'.join(L) + '\n'


# ------------------------------------------------------------------------------------------------ the page
def page(dist):
    b = budget()
    ls = leans()
    e = html.escape
    rows, grids = [], []
    for g in GRADES:
        x = b[g]
        lo, hi = max(x['week_lo']) / 5, max(x['week_hi']) / 5
        avg = sum(x['week_lo']) / WEEKS / 5
        el = sum(c['lo'] for c in x['el']) / 5
        flag = ' over' if lo > DAY_LIMIT else ' near' if hi > DAY_LIMIT else ''
        rows.append('<tr class="%s"><th>%s</th><td>%s</td><td>%d</td><td>%s</td><td>+%d</td></tr>' % (
            flag.strip(), 'Kindergarten' if g == 'K' else 'Grade ' + g, rng(lo, hi), avg, hm(lo), el))
        cells = []
        for c in sorted(x['courses'], key=lambda c: -c['lo']):
            bar = ''.join('<i class="on"></i>' if w in c['weeks'] else '<i></i>' for w in range(1, WEEKS + 1))
            opt = (' <small>or ' + ', '.join(e(o.replace('-', ' ')) for o in c['options']) + '</small>') if c['options'] else ''
            cells.append('<tr><td>%s%s</td><td>%s</td><td>%s</td><td class="wk">%s</td></tr>' % (
                e(c['title']), opt, e(perweek(c)), rng(c['lo'], c['hi']), bar))
        for t in x['later']:
            cells.append('<tr><td>%s</td><td colspan="3">not planned yet, so its minutes are not counted above</td></tr>' % e(t))
        for c in x['el']:
            cells.append('<tr class="el"><td>%s <small>for English learners</small></td><td>%s</td><td>%s</td>'
                         '<td></td></tr>' % (e(c['title']), e(perweek(c)), rng(c['lo'], c['hi'])))
        heat = ''.join('<i style="--h:%.2f" title="week %d: %d min a day"></i>' % (
            max(0, min(1, (v / 5 - 180) / (DAY_LIMIT - 180))), w + 1, v / 5) for w, v in enumerate(x['week_lo']))
        grids.append('<details><summary><b>%s</b> <span class="heat">%s</span></summary><table class="c"><tr><th>Course'
                     '</th><th>Meets</th><th>Min a week</th><th>Weeks 1 to 32</th></tr>%s</table></details>' % (
                         'Kindergarten' if g == 'K' else 'Grade ' + g, heat, ''.join(cells)))
    warns = [l for l in ls if l[0] == 'warn']
    notes = [l for l in ls if l[0] == 'note']
    by = {}
    for k, l, c, _, _ in ls:
        by.setdefault(c, []).append((k, l.split(': ', 1)[1]))
    counts = ''.join('<tr%s><td>%s</td><td>%d</td><td>%d</td><td>%s</td></tr>' % (
        ' class="feed"' if feeds_reads(c) else '', e(c), sum(k == 'warn' for k, _ in v), sum(k == 'note' for k, _ in v),
        'in its reads' if feeds_reads(c) else 'background')
        for c, v in sorted(by.items(), key=lambda kv: (not feeds_reads(kv[0]), -len(kv[1]))))
    ruled = len(rulings())
    lean_html = ''.join(
        '<details><summary><b>%s</b> %d after the unit, %d during it</summary><ul>%s</ul></details>' % (
            e(c), sum(k == 'warn' for k, _ in v), sum(k == 'note' for k, _ in v),
            ''.join('<li%s>%s</li>' % (' class="w"' if k == 'warn' else '', e(t)) for k, t in v))
        for c, v in sorted(by.items(), key=lambda kv: -sum(k == 'warn' for k, _ in kv[1])))
    doc = TEMPLATE % dict(rows=''.join(rows), grids=''.join(grids), limit=DAY_LIMIT, limith=hm(DAY_LIMIT),
                          nw=len(warns), nn=len(notes), counts=counts, ruled=ruled, leans=lean_html or '<p>None.</p>')
    out = Path(dist)
    out.mkdir(parents=True, exist_ok=True)
    (out / 'index.html').write_text(doc, encoding='utf-8')
    return out / 'index.html'


def rng(a, b):
    return '%d' % a if round(a) == round(b) else '%d to %d' % (a, b)


def hm(m):
    return '%dh %02dm' % (m // 60, m % 60)


def perweek(c):
    pw = c['per_week']
    a, b = c['minutes']
    mins = a if a == b else '%s-%s' % (a, b)
    if pw == 0.5:
        return 'every other week, %s min' % mins
    return '%s x %s min' % (('%g' % pw), mins)


TEMPLATE = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Curio Class reference school year</title><style>
body{font:15px/1.45 system-ui,sans-serif;max-width:980px;margin:2rem auto;padding:0 1rem;color:#1d1d1f}
h1{font-size:1.6rem;margin-bottom:.2rem}h2{margin-top:2rem;font-size:1.15rem}p.lede{color:#555;margin-top:0}
table{border-collapse:collapse;width:100%%}th,td{text-align:left;padding:.3rem .5rem;border-bottom:1px solid #e5e5e5;vertical-align:top}
tr.over th,tr.over td{background:#fde8e8}tr.near th,tr.near td{background:#fdf6e3}
details{border-bottom:1px solid #e5e5e5;padding:.4rem 0}summary{cursor:pointer;display:flex;gap:1rem;align-items:center}
summary b{width:7.5rem}.heat{display:inline-flex;gap:1px}.heat i{width:12px;height:14px;background:hsl(210 70%% calc(95%% - var(--h)*50%%))}
table.c{margin:.5rem 0 .8rem;font-size:13px}.wk{white-space:nowrap}.wk i{display:inline-block;width:6px;height:10px;margin-right:1px;background:#eee}
.wk i.on{background:#3a7bd5}tr.el td{color:#666}small{color:#777}li{margin:.25rem 0}li.w{color:#a40000}
.key{font-size:13px;color:#555}tr.feed td{font-weight:600}</style></head><body>
<h1>The reference school year</h1>
<p class="lede">One default year for every grade, built from each course's own plan: 160 teaching days in 32 weeks.
It is the year we check our own work against. A school keeps its own calendar, its own bell schedule and its own
choices; nothing here is required.</p>
<h2>A school day, grade by grade</h2>
<p class="key">Teaching minutes a day, averaged over a five-day week, for the default course load (lunch, recess and passing
time not counted). Where a course gives a range, both ends are shown. Rows over %(limit)d minutes (%(limith)s) are shaded red; rows over it
only at the high end, yellow.</p>
<table><tr><th>Grade</th><th>Minutes a day, busiest week</th><th>Year average</th><th>Busiest, as time</th><th>Added for English learners</th></tr>%(rows)s</table>
<h2>What fills each week</h2>
<p class="key">Open a grade to see its courses and the weeks each one meets. The strip beside each grade shades each of the 32 weeks by its load, darker as it nears %(limith)s. Grades K to 5 count music and visual art; the drama and dance sets are optional and are not counted. In grades 6 to 12 a school may swap the arts course shown for another.</p>
%(grids)s
<h2>Cross-subject links that come early</h2>
<p class="key">A course may point to another subject's lesson ("nice if they've had it"). These are links where, on the
reference year, the other lesson comes later in the same grade: %(nw)d after the unit ends (red), %(nn)d during it.
None of them blocks a course; each is a note for that course's next read. A two-way link (each lesson
points at the other) will always show one side here. English language development and library courses take
their flags into every read (bold rows); a lean a read rules to stand leaves the count (%(ruled)d ruled so far).</p>
<table class="c"><tr><th>Course</th><th>After the unit</th><th>During it</th><th>Where it goes</th></tr>%(counts)s</table>
<p class="key">Open a course for its list.</p>
%(leans)s
</body></html>"""


def main(argv):
    cmd = argv[0] if argv else 'check'
    if cmd == 'check':
        for l in budget_lines(budget()):
            print(l)
        for l in leans():
            print(l[1])
        return 0
    if cmd == 'budget':
        b = budget()
        for g in GRADES:
            print('grade %s' % g)
            for c in sorted(b[g]['courses'], key=lambda c: -c['lo']):
                print('  %-48s %-14s %s min a week, %d weeks' % (c['course'], perweek(c), rng(c['lo'], c['hi']),
                                                                 len(c['weeks'])))
            for c in b[g]['el']:
                print('  %-48s %-14s %s min a week (English learners)' % (c['course'], perweek(c), rng(c['lo'], c['hi'])))
        return 0
    if cmd == 'pack':
        sys.stdout.write(read_pack(argv[1]) if len(argv) > 1 else '')
        return 0
    if cmd == 'page':
        print(page(argv[1] if len(argv) > 1 else ROOT / 'build' / 'year'))
        return 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
