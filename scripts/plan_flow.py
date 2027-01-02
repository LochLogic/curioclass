"""Builds the Review Desk's plan flow: the seven stages of docs/COURSE-RUN.md (pre-work to course finish), the same
for every subject, as nodes that light up as the work is done. The core four are drawn bright, every other course faint.

Run: python -X utf8 scripts/plan_flow.py out.json   (then ArtifactData set stats/plan from out.json)

Everything the Desk draws comes from here, so the flow adapts: the course list comes from data/courses.csv (via
course_status.py), unit and day counts from data/plans/frames.csv once a frame sets them (estimates until then),
and steps can be added in this file without touching the page.

Where the states come from:
- data/plans/flow-status.csv, one row per node that has moved (node, state, date, note). The lead adds or edits a
  row when a step starts (active) or ends (done). A node with no row is still to do.
- unit plans and tools are counted from the repo through scripts/course_status.py; section plans from the plan
  files, items.csv and the passes scripts/keyread.py has recorded (a report file is never a pass); days from courses/<course>/u*/dNNN.md, done once the grade's sample
  read (docs/reviews/<course>/ladder-sample-<course>-a-*.md, or at the top of docs/reviews/ before 4.H) is filed.
States, in workflow order (the Desk colors each; stamp.STRICT is on since 2026-12-01, later.csv L182):
  .  to do                     a  being written (under way)       w  written, waiting for a read
  f  its latest read failed    c  changed since its read passed   d  read passed on this exact text (green)
  e  on file from before the 2026-11-13 plan (to be re-read in its turn)
Work in flight after a failed read (2026-12-02, stamp.work()), parts of f in workflow order:
  f  read failed, not triaged yet    t  triaged, fix to come    p  fix PR open    r  fix merged, waiting for a re-read
  q  (an Arts and Music chain node, 2026-12-03) a contributor's read passed, waiting for the trusted final read
  h  (a chain node, 2026-12-10) a contributor's read passed, but the chain holds its layer (queued behind the grade
     below, or blocked under a layer above); its bubble says what it waits for (stamp.held())
A unit plan, frame, scope and sequence, progression grade or day is d only while its stamp holds (scripts/stamp.py),
else w or c. A section is d only with a recorded key pass (keyread.py status), f when its unit's latest key read
failed, c when items changed since a pass, w when its plan data is in but no pass is on record.
"""
import csv, glob, io, json, os, re, subprocess, sys, tempfile, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def reviews(pattern, course):
    """Per-course reports: docs/reviews/<course>/ since consolidation 4.H, the top of docs/reviews/ before it."""
    return (glob.glob(os.path.join(ROOT, 'docs', 'reviews', course, pattern))
            + glob.glob(os.path.join(ROOT, 'docs', 'reviews', pattern)))

ORDER = ['Social Studies', 'Science', 'English Language Arts', 'Math']   # build order; math last
SHORT = {'English Language Arts': 'ELA', 'Social Studies': 'Social studies'}
GRADES = ['K'] + [str(i) for i in range(1, 13)]
EST_DAYS, EST_UNITS = 150, 16
ARTS_UNITS = 5          # arts courses hold 4 to 6 units until a frame says (docs/courses/arts/PROGRAM.md); a set holds 8
CODE = {'todo': '.', 'active': 'a', 'done': 'd', 'earlier': 'e'}

def slug(t): return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')

# course facts from course_status.py
tmp = os.path.join(tempfile.gettempdir(), 'cc-course-status.json')
subprocess.run([sys.executable, '-X', 'utf8', os.path.join(ROOT, 'scripts', 'course_status.py'), tmp],
               check=True, stdout=subprocess.DEVNULL)
CS = json.load(io.open(tmp, encoding='utf-8'))
subj = {s['name']: s for s in CS['subjects']}
summ = {s['name']: s for s in CS['summary']}
strips = {s['title']: s for s in CS.get('strips', [])}

# hand-kept states
led = {}
p = os.path.join(ROOT, 'data', 'plans', 'flow-status.csv')
if os.path.exists(p):
    for r in csv.DictReader(io.open(p, encoding='utf-8')):
        led[r['node']] = CODE.get(r['state'].strip(), '.')
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import stamp  # noqa: E402  read stamps (2026-12-01): under stamp.STRICT a hand "done" holds only with a holding stamp
st = lambda nid, default='.': stamp.shown(nid, led.get(nid, default))

# real counts, once a course frame sets them: data/plans/frames.csv (course slug, units, days). Until then a
# course shows an estimate, drawn as "about" cells, so the flow grows or shrinks as the frames are written.
frames = {}
p = os.path.join(ROOT, 'data', 'plans', 'frames.csv')
if os.path.exists(p):
    for r in csv.DictReader(io.open(p, encoding='utf-8')):
        frames[r['course'].strip()] = (int(r['units'] or 0) or None, int(r['days'] or 0) or None)
# the join is the course id (data/plans/course-list.csv, the frame slug); a core course of the four subjects with no
# frame row is reported, not guessed
for _n in ORDER:
    for _c in [c for c in subj[_n]['courses'] if c.get('core')]:
        if frames and _c['course'] not in frames:
            print('plan_flow: no frames.csv row for core course "%s" (slug %s)' % (_c['title'], _c['course']), file=sys.stderr)
def fid(c): return c['course']   # the course id from data/plans/course-list.csv
def units_of(c):
    f = frames.get(fid(c), (None, None))[0]
    return (f, False) if f else ((c['units_total'], False) if c.get('units_total') else (est_units(c), True))
def est_units(c): return (8 if c.get('offer') == 'optional' else ARTS_UNITS) if c.get('lessons') else EST_UNITS
def est_days(c):
    """The planned lesson count of course-list.csv where the owner has set one (arts), else the flat estimate."""
    return int(c.get('lessons') or EST_DAYS)
def day_rows(c):
    """The course's real day count: the rows of data/plans/<course>/days.csv (the scope and sequence's day list), or None."""
    p_ = os.path.join(ROOT, 'data', 'plans', fid(c), 'days.csv')
    if not os.path.exists(p_):
        return None
    with io.open(p_, encoding='utf-8') as f_:
        return sum(1 for _ in csv.DictReader(f_)) or None
def days_of(c):
    """(day count, estimated?): days.csv first, so the strip follows a unit fix that adds or cuts days on the next
    build; then frames.csv; then the course facts; then an estimate, drawn dashed."""
    if day_rows(c):
        return day_rows(c), False
    f = frames.get(fid(c), (None, None))[1]
    return (f, False) if f else ((c['days_total'], False) if c.get('days_total') else (est_days(c), True))

def core(name): return [c for c in subj[name]['courses'] if c.get('core')]
def courses(name): return subj[name]['courses']

bands = []
names, flinks = {}, {}   # unit labels and the file each finished step opens (repo path)
def stage(id_, title, sub, lanes): bands.append(dict(type='stage', id=id_, title=title, sub=sub, lanes=lanes))
def mile(id_, title, sub): bands.append(dict(type='milestone', id=id_, title=title, sub=sub, s=st(id_)))
def N(id_, label, default='.'): return [id_, label, st(id_, default)]

# The seven stages of docs/COURSE-RUN.md (draft 3, adopted 2026-11-20), the same for every subject. Each stage is
# one band with a lane per subject: the four core subjects bright, then the core electives and the other subjects
# faint (lane `faint`), every count an estimate until a frame sets it. Node ids are kept from the earlier
# PRODUCTION-PATH flow, so every state in flow-status.csv still lights the same step.
SUBJ_ORDER = ['Social Studies', 'Science', 'English Language Arts', 'Math']   # how the lanes are listed
electives = [c for n in SUBJ_ORDER for c in courses(n) if not c.get('core')]
others = [s_ for s_ in CS['subjects'] if s_['name'] not in SUBJ_ORDER]
AFTER = ([('core-electives', 'Core electives', electives, False)] if electives else []) + \
        [(slug(s_['name']), s_['name'] + (' (shelved)' if s_['name'] == 'World Languages' else ''), s_['courses'], True) for s_ in others]
ARTS = 'arts-and-music'
STRANDS = {'mu': 'Music', 'va': 'Visual Art', 'th': 'Theater', 'da': 'Dance', 'ma': 'Media Arts'}
def groups(i, t, cs):
    """[(lane title, courses)]: a subject's courses in one lane. Arts and Music is shown in four, so the optional sets
    never read as part of the K to 5 program; an add-on says so in its name."""
    if i != ARTS:
        return [(t, cs)]
    def where(c):
        g = c['grade'].upper().replace('K', '0')
        return 1 if c.get('offer') == 'optional' else 0 if g in '012345' else 2 if g in '678' else 3
    cs = [dict(c, title=c['title'] + (' (add-on)' if c.get('offer') == 'add-on' else '')) for c in cs]
    return [(t + ', ' + w, [c for c in cs if where(c) == k])
            for k, w in enumerate(('K to 5', 'optional sets', 'grades 6 to 8', 'high school')) if any(where(c) == k for c in cs)]
AFTER_ROWS = [(i, t2, cs2) for i, t, cs, pre in AFTER for t2, cs2 in groups(i, t, cs)]
def sname(n): return SHORT.get(n, n)

def prog_default(name, g):
    return 'e' if name == 'Math' and g in ('3', '4', '5') else '.'
def frame_default(c):
    """A frame's state when flow-status.csv has no row for it: on file (e) once docs/courses/<course>/frame.md exists
    or the course has days, else not started. A frame on file with no row is reported (2026-11-26: 59 finished
    after-core frames showed as not started because their rows were never written)."""
    if os.path.exists(os.path.join(ROOT, 'docs', 'courses', fid(c), 'frame.md')):
        if ('frame:' + fid(c)) not in led:
            print('plan_flow: frame on file with no flow-status row: frame:%s (add its row once it is read and fixed)' % fid(c),
                  file=sys.stderr)
        return 'e'
    return 'e' if c.get('days_total') else '.'

def day_files(c):
    """Day numbers written for a course: courses/<course>/u*/dNNN.md."""
    out = set()
    for f in glob.glob(os.path.join(ROOT, 'courses', fid(c), 'u*', 'd[0-9][0-9][0-9].md')):
        out.add(int(os.path.basename(f)[1:4]))
    return out
def grade_closed(c):
    """A grade closes when its sample read is filed (COURSE-RUN stage 6: two fresh readers, 10 days)."""
    return close_state(c) == 'd'
_CLOSE_FAIL = re.compile(r'\*\*[^*]*\b(?:FAIL|[Hh]old|[Rr]evise|[Rr]evisions needed|need repair)\b|\b(?:[Oo]ne|[Tt]wo|[Tt]hree|[Ff]our|[Ff]ive|[Ss]ix|[Ss]even|[Ee]ight|[1-9]\d*) (?:firm|FIRM) findings?\b')
def closed_on(k):
    """The report of a grade close whose two sample readers handed back inside the close itself, not in ladder-sample
    files (ELA 6, 2026-12-24): it counts only when the close's report and its pass-marks.csv row carry the same date."""
    with io.open(os.path.join(ROOT, 'data', 'plans', 'pass-marks.csv'), encoding='utf-8') as f_:
        for r_ in reversed(list(csv.DictReader(f_))):
            p_ = 'docs/reviews/%s/grade-close-%s.md' % (k, r_['date'])
            if r_['course'] == k and os.path.exists(os.path.join(ROOT, *p_.split('/'))):
                return p_
    return ''


def close_state(c):
    """A grade close's cell. A sample read on file is not a pass (2026-12-23: seven core grades showed green on reads that
    said FAIL, revise or firm findings): f while either reader of the latest sample says so in its opening lines, until a pass-marks.csv
    row (written at the close) is as new as that sample; d otherwise; under way while days are written and none is in."""
    k = fid(c)
    fs = reviews('ladder-sample-%s-[a-z]-*.md' % k, k)
    if not any(re.search(r'-a-\d{4}-\d\d-\d\d\.md$', f) for f in fs):
        if closed_on(k):
            return 'd'
        return 'a' if day_files(c) else '.'
    day = lambda f: f[-13:-3]
    last = max(day(f) for f in fs)
    p_ = os.path.join(ROOT, 'data', 'plans', 'pass-marks.csv')
    with io.open(p_, encoding='utf-8') as f_:
        if any(r_['course'] == k and r_['date'] >= last for r_ in csv.DictReader(f_)):
            return 'd'
    for f in fs:
        if day(f) == last and _CLOSE_FAIL.search(''.join(io.open(f, encoding='utf-8').readlines()[:8])):
            return 'f'
    return 'd'

# 1. Pre-work
stage('pre', '1. Pre-work', 'Once per subject: the standard in our own words, the approach, a base text, the expert reader and its bar, the course list and shape, the dose. The expert must catch planted faults before it is trusted.', [
    dict(title='Social studies standard', nodes=[N('P1a', 'Load the Massachusetts standards'), N('P1b', 'Redraw the course list'),
         N('P1c', 'Name the check states'), N('P1d', 'Design the replaced state-study year'), N('P1e', 'Psychology and electives')]),
    dict(title='Base text and rules', nodes=[N('P2', 'Scout a social studies base text'), N('P3', 'Replace rule 25'),
         N('P4', 'Set probe and guard measures')]),
    dict(title='The expert reader', nodes=[N('P5a', 'Subject lenses'), N('P5b', 'Science and social studies bars'),
         N('P5c', 'Briefs for the new layers'), N('P5d', 'Calibration test, expert and Codex')]),
] + [dict(title=t, faint=True, nodes=[N(f'pre:{i}', 'Pre-work')]) for i, t, cs, pre in AFTER if pre])

# 2. Progression
# A subject outside the core four gets one cell per course's slice of its progression (2026-12-02, Lemay: a cell is
# what one read stamps, no finer and no coarser): Arts and Music has one a strand (prog:arts-and-music:mu), else the
# course's grade or band, green once every grade in it holds its stamp. A subject whose
# courses name no rows keeps one cell for the whole progression.
_ROWS = {r['id']: r.get('rows') or '' for r in csv.DictReader(io.open(os.path.join(ROOT, 'data', 'plans', 'course-list.csv'), encoding='utf-8'))}
WORST = 'ftprcwqh'
def agg(ls):
    """One cell for several: green only when all are, else the most urgent state among them."""
    if ls and all(x == 'd' for x in ls): return 'd'
    for x in WORST + 'aed':
        if x in ls: return 'a' if x == 'd' else x
    return '.'
def prog_slices(i, t, cs):
    """[node, label, state] per progression slice of subject i's courses, in course order. Courses that share a slice
    (Health and PE: one read stamps both files' grade rows) share its cell, labelled by the band."""
    import chain
    if i == ARTS:          # under way once the strand has rows in the progression
        with io.open(os.path.join(ROOT, 'data', 'progressions', 'arts.csv'), encoding='utf-8') as f_:
            begun = {r_['strand'] for r_ in csv.DictReader(f_)}
        return [N(f'prog:{i}:{s_}', STRANDS[s_], 'a' if s_ in begun else '.') for s_ in chain.ARTS_STRANDS]
    order, by = [], {}
    for c in cs:
        want = dict(kv.split(':', 1) for kv in _ROWS.get(fid(c), '').split('&') if ':' in kv)
        gs = [g for g in want.get('grade', '').split('|') if g]
        if not gs:
            continue
        band = chain.band_of(gs)
        nid = f'prog:{i}:{gs[0]}' if len(gs) == 1 else f'progband:{i}:{band}'
        if nid not in by:
            order.append(nid); by[nid] = (gs, [])
        by[nid][1].append(c['title'])
    out = []
    for nid in order:
        gs, titles = by[nid]
        label = titles[0] if len(titles) == 1 else '%s, %s' % (t, 'grade %s' % gs[0] if len(gs) == 1 else 'grades %s to %s' % (gs[0], gs[-1]))
        if nid.startswith('progband:'):
            out.append([nid, label, agg([st(f'prog:{i}:{g}', led.get(f'prog:{i}', '.')) for g in gs])])
        else:
            out.append(N(nid, label, led.get(f'prog:{i}', '.')))
    return out or [N(f'prog:{i}', 'Progression')]

stage('prog', '2. Progression', 'Once per subject, all grades: what every grade owns, assumes from the grade before and hands on, written blind by band, then stitched and read. The subject ledger is seeded here.', [
    dict(title=sname(n), nodes=[N(f'prog:{slug(n)}:{g}', f'{sname(n)}, grade {g}', prog_default(n, g)) for g in GRADES]
         + [N(f'prog-review:{slug(n)}', f'{sname(n)}: expert read')]) for n in SUBJ_ORDER
] + [dict(title='Across subjects', nodes=[N('prog-review:all', 'One read across all four')])]
  + [dict(title=t, faint=True, nodes=prog_slices(i, t, cs)) for i, t, cs, pre in AFTER if pre])

# 3. Course frames, then scopes and sequences
lanes3 = []
for n in SUBJ_ORDER:
    cs = core(n)
    lanes3.append(dict(title=sname(n) + ' frames', nodes=[N(f'frame:{fid(c)}', c['title'], frame_default(c)) for c in cs]))
    lanes3.append(dict(title=sname(n) + ' scopes and sequences', nodes=[N(f'ss:{fid(c)}', c['title'], 'e' if c.get('days_total') else '.') for c in cs]
                       + [N(f'ss-review:{slug(n)}', 'Review')]))
lanes3.append(dict(title='Checks', nodes=[N('b1:review', 'Whole-structure review'), N('b1:site', 'Website design check'), N('b1:codex', 'Codex read'),
                                          N('b1:pages', 'Course pages from the frames'), N('baseline1', 'Baseline 1: frames reviewed')]))
lanes3.append(dict(title='Gate: owner approves the baseline', nodes=[N(f'gate3:{slug(n)}', sname(n)) for n in SUBJ_ORDER]))
for i, t, cs, pre in AFTER:
    for t2, cs2 in groups(i, t, cs):
        lanes3.append(dict(title=t2 + ' frames', faint=True, nodes=[N(f'frame:{fid(c)}', c['title'], frame_default(c)) for c in cs2]))
        lanes3.append(dict(title=t2 + ' scopes and sequences', faint=True, nodes=[N(f'ss:{fid(c)}', c['title']) for c in cs2]))
    lanes3[-1]['nodes'].append(N(f'ss-review:{i}', 'Review'))
    lanes3.append(dict(title=t + ': gate', faint=True, nodes=[N(f'gate3:{i}', 'Owner approves the baseline')]))
stage('frames', '3. Course frames, then scopes and sequences', 'Per course, grades in order, pilot course first. A frame holds the owned skills, dose, session count, units and source map; the scope and sequence holds every day in order, the checks and the calendar fit.', lanes3)

# 4. Unit plans
# A unit plan is done only while it meets the stage 4 bar of COURSE-RUN: since L87 (2026-11-22) that includes field
# 5's Goal map, checked by scripts/unitplan.py (its exit-kind and practice-shape lines). A plan marked done in
# flow-status.csv that fails those lines shows as on file (e), to be brought up to the bar in its turn.
_up = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(ROOT, 'scripts', 'unitplan.py'), 'check'],
                     capture_output=True, text=True, encoding='utf-8', cwd=ROOT).stdout
below_bar = set(re.findall(r'^FAIL (?:exit-kind|practice-shape): (\S+?\.md):', _up, re.M))

def written_default(*path):
    """A step with no read or row yet: under way once its file is written, so new work never shows as to do."""
    return 'a' if os.path.exists(os.path.join(ROOT, *path)) else '.'

def unit_state(nid, path, default):
    s_ = st(nid, default)
    return 'e' if s_ == 'd' and path in below_bar else s_

lanes4 = []
for n in SUBJ_ORDER:
    unit_lanes = []
    for c in core(n):
        k = fid(c); tot, est = units_of(c)
        have = c.get('units') or 0
        cells = ''.join(unit_state(f'unit:{k}:{i + 1}', 'docs/courses/%s/s%02d.md' % (fid(c), i + 1),
                                   'e' if i < have else '.') for i in range(tot))
        unit_lanes.append(dict(title=c['title'], est=est, cells=cells, k=k))
        for i in range(tot):
            f = os.path.join('docs', 'courses', fid(c), 's%02d.md' % (i + 1))
            if os.path.exists(os.path.join(ROOT, f)):
                head = io.open(os.path.join(ROOT, f), encoding='utf-8').readline()
                t_ = re.sub(r'\*+', '', head.split(':', 1)[1]) if ':' in head else ''
                t_ = re.split(r'\s*\(|\.\s|\?|\.$', t_.strip())[0].strip().rstrip('.')
                names[f'unit:{k}:{i + 1}'] = 'Unit %d: %s' % (i + 1, t_) if t_ else 'Unit %d' % (i + 1)
                flinks[f'unit:{k}:{i + 1}'] = ['The unit plan', f]
        for name, node in (('scope-and-sequence.md', f'ss:{k}'), ('frame.md', f'frame:{k}')):
            f = os.path.join('docs', 'courses', fid(c), name)
            if os.path.exists(os.path.join(ROOT, f)):
                flinks[node] = ['The ' + ('scope and sequence' if name.startswith('scope') else 'course frame'), f]
    lanes4.append(dict(title=sname(n), group=True, rows=unit_lanes))
# No subject-wide units review or stage 4 gate (Lemay, 2026-12-18): each unit plan's own final read is the gate, and
# its read checks what the grade below teaches (docs/pipeline/kits/unit-read.md, item 7).
for i, t, cs in AFTER_ROWS:
    urows = []
    for c in cs:
        tot, est = units_of(c)
        urows.append(dict(title=c['title'], est=est, cells=''.join(st(f'unit:{fid(c)}:{j + 1}', written_default('docs', 'courses', fid(c), 's%02d.md' % (j + 1))) for j in range(tot)), k=fid(c)))
    lanes4.append(dict(title=t, group=True, rows=urows, faint=True))
stage('units', '4. Unit plans', 'Per course, units in order. Each goal names its exit kind, a practice of a different shape and review entries that point at earlier ledger rows. Each unit plan is gated by its own final read, which also checks what the grade below teaches.', lanes4)

# 5. Section plans, plan data and keys: one cell a section, from days.csv's `unit` column (the section id, 5.2).
# A section is done when its plan (docs/courses/<course>/u<uu>-<s>.md), its plan data (items.csv rows for the
# section) are in and scripts/keyread.py shows a pass for its unit's answer-key read. A recorded plan read of the
# course must have passed too; a course with none on record predates it. Under way once the plan is written. A unit not yet split holds one placeholder `N.1` section longer than six days, drawn as an
# estimate of one section per five days. A flow-status row section:<course>:<u>.<s> can hold a section back, but
# never makes it green: only a recorded pass does that.
def key_states(k):
    """{unit: cell} for course k's units with a key read on record: d a recorded pass (and every recorded plan read of
    the course passed, else w), c items changed since the pass, f the latest read failed, w incomplete."""
    import keyread
    rows = [r for r in keyread.records() if r['course'] == k]
    plans_ok = not any(r['kind'] == 'plan' for r in rows) or keyread.plans_clean(k)[0]
    out = {}
    for u in {r['unit'] for r in rows if r['kind'] == 'key'}:
        if u.isdigit():
            s_ = keyread.status(k, u)[0]
            out[int(u)] = {'pass': 'd' if plans_ok else 'w', 'changed': 'c', 'fail': 'f'}.get(s_, 'w')
    return out


def section_state(found, row):
    """The state found in the repository, or the flow-status row's when it is further back (to do or under way). A row
    never adds a pass."""
    if row == 'e' or (row in ('.', 'a') and '.awfcd'.find(row) < '.awfcd'.find(found)):
        return row
    return found


def section_cells(c):
    k, p = fid(c), os.path.join(ROOT, 'data', 'plans', fid(c), 'days.csv')
    secs, est, runs = {}, False, {}
    if os.path.exists(p):
        for i, r in enumerate(csv.DictReader(io.open(p, encoding='utf-8')), 1):
            u = (r.get('unit') or '').strip()
            if re.fullmatch(r'\d+\.\d+', u):
                secs[u] = secs.get(u, 0) + 1
                rs = runs.setdefault(u, [])       # its days as [first, count] runs: check days between units and
                if rs and sum(rs[-1]) == i:       # split sections mean a section's days are not simply the next ones
                    rs[-1][1] += 1
                else:
                    rs.append([i, 1])
    data = set()
    p = os.path.join(ROOT, 'data', 'plans', fid(c), 'items.csv')
    if os.path.exists(p):
        for r in csv.DictReader(io.open(p, encoding='utf-8')):
            data.add((r.get('unit') or '').strip())
    keys = key_states(k) if data else {}
    cells, parts = '', []
    for u, n_d in secs.items():
        a, b = u.split('.')
        f = os.path.join(ROOT, 'docs', 'courses', fid(c), 'u%02d-%s.md' % (int(a), b))
        # a long unit's only section is a guess to be split until its plan is written; then it is a real section
        if b == '1' and n_d > 6 and not os.path.exists(f) and not any(x.startswith(a + '.') and x != u for x in secs):
            n_c = max(1, round(n_d / 5))
            cells += '.' * n_c; est = True
            parts.append([u, n_d, n_c, runs[u]])
            continue
        s = (keys.get(int(a), 'w') if u in data else 'a') if os.path.exists(f) else '.'
        sn = f'section:{k}:{u}'
        cells += stamp.shown(sn, 'a') if stamp._on_record(sn) else section_state(s, led.get(sn))   # a chain section read
        parts.append([u, n_d, 1, runs[u]])
    if not secs:
        cells, est = '.' * round(days_of(c)[0] / 5), True
    SECS[k] = parts
    return cells, est
# the Dashboard's course view: each course's sections in day order, [section id, days, section cells, day runs], so the
# page can split the day strip into units and sections (days.csv `unit` column)
SECS = {}
srows = []
for n in SUBJ_ORDER:
    for c in core(n):
        cells, est = section_cells(c)
        srows.append(dict(title=c['title'], k=fid(c), group=sname(n), est=est, cells=cells, secs=SECS.get(fid(c), [])))
for i, t, cs in AFTER_ROWS:
    for c in cs:
        if day_rows(c):            # its scope and sequence has split the days into sections: draw the real ones
            cells, est = section_cells(c)
            srows.append(dict(title=c['title'], k=fid(c), group=t, est=est, faint=True, cells=cells, secs=SECS.get(fid(c), [])))
        else:
            srows.append(dict(title=c['title'], k=fid(c), group=t, est=True, faint=True, cells='.' * round(days_of(c)[0] / 5)))
bands.append(dict(type='rows', id='sections', title='5. Section plans, plan data and keys', noun='sections', tip='row:sections',
                  sub='Per grade, units in order: section plans, then plan data (items, wrong answers, sources, pieces), then a fresh key read per unit. In a subject\'s first grade, unit 1 goes all the way through days first (the probe). Then the kit is frozen for the grade.',
                  lanes=[dict(title='Unit 1 probes', nodes=[N(f'probe:{slug(n)}', sname(n)) for n in SUBJ_ORDER])], rows=srows))

# 6. Days: one cell a day. A written day (courses/<course>/u*/dNNN.md) is under way until its grade closes with a
# sample read, then done. Days on file from before the 2026-11-13 plan (grade 4 math) stay "on file".
rows = []
close_lanes = []
for n in SUBJ_ORDER:
    cl = []
    for c in core(n):
        n_days, est = days_of(c)
        have, closed = day_files(c), grade_closed(c)
        strip = strips.get(c['title'])
        old = [x in ('written', 'cheap', 'read', 'taught') for x in strip['days']] if strip else []
        cells = ''
        for d_ in range(1, n_days + 1):
            if d_ in have: ch = stamp.day_shown(fid(c), d_, True, closed)
            elif d_ <= len(old) and old[d_ - 1]: ch = 'e'
            else: ch = '.'
            cells += stamp.shown(f'day:{fid(c)}:{d_}', led[f'day:{fid(c)}:{d_}']) if f'day:{fid(c)}:{d_}' in led else ch
        rows.append(dict(title=c['title'], k=fid(c), group=sname(n), est=est, cells=cells))
        cl.append(N(f'close:{fid(c)}', c['title'], close_state(c)))
    close_lanes.append(dict(title=sname(n) + ': grade close', nodes=cl))
for i, t, cs in AFTER_ROWS:
    for c in cs:
        n_days, est = days_of(c)
        have = day_files(c)
        rows.append(dict(title=c['title'], k=fid(c), group=t, est=est, faint=True,
                         cells=''.join(st(f'day:{fid(c)}:{j + 1}', 'a' if j + 1 in have else '.') for j in range(n_days))))
    # every course closes its grade, so the top-level count covers all of them (2026-12-10, Lemay: a true top-level status)
    close_lanes.append(dict(title=t + ': grade close', faint=True, nodes=[N(f'close:{fid(c)}', c['title'], close_state(c)) for c in cs]))
bands.append(dict(type='rows', id='days', title='6. Days',
                  sub='Per grade, in order, 4 to 6 days a job, each job waiting until its ledger rows are written. A written day is under way until its grade closes: a cleanup job, then a sample read of 10 days by two fresh readers. Faint rows are the other subjects, at about %d days a course (arts courses at their planned lesson counts) until each frame sets its count.' % EST_DAYS,
                  lanes=close_lanes, rows=rows))

# 7. Course finish: per course, the checks read as one assessment plan, a coherence pass, English learner supports,
# art and voice and the tools the sections name; then the cross-grade continuity pass, a whole-course cold read and
# owner sign-off. Tools are drawn here as dots, one a tool, lit when live.
lanes7 = [dict(title=sname(n), nodes=[N(f'finish:{fid(c)}', c['title']) for c in core(n)] + [N(f'continuity:{slug(n)}', 'Continuity pass')])
          for n in SUBJ_ORDER]
lanes7 += [dict(title=t, faint=True, nodes=[N(f'finish:{fid(c)}', c['title']) for c in cs]) for i, t, cs in AFTER_ROWS]
tool_rows = []
for n in SUBJ_ORDER:
    r = summ[n]
    total, live = (r.get('spec') or 0) + (r.get('built') or 0) + (r.get('live') or 0), r.get('live') or 0
    tool_rows.append(dict(title=sname(n) + ' tools', group='Tools', cells='e' * live + '.' * (total - live)))
bands.append(dict(type='rows', id='finish', title='7. Course finish', dots=True,
                  sub='Per course: the checks read as one assessment plan, a coherence pass over units and seams, English learner supports, art and voice, and the tools the sections name. Then the cross-grade continuity pass, a whole-course cold read and owner sign-off. Dots are tools, lit when live.',
                  lanes=lanes7, rows=tool_rows))

def rle(cs):
    out, i = [], 0
    while i < len(cs):
        j = i
        while j < len(cs) and cs[j] == cs[i]: j += 1
        out.append(f'{cs[i]}{j - i}'); i = j
    return ''.join(out)
for b in bands:
    for l in b.get('lanes', []):
        for r in l.get('rows', []): r['rle'] = rle(r['cells'])
    for r in b.get('rows', []): r['rle'] = rle(r['cells'])
# what each step is, in plain words, for the Desk's click bubbles. Keyed by node id, or by its kind (the part
# before the first colon), or by a row kind. Short: a line or two, or a few bullets ("- " lines).
ABOUT = {
    'P1a': "Load the Massachusetts social studies standards into the repo, in our own words, so every later step can point at them.",
    'P1b': "Redraw the social studies course list to follow the Massachusetts order, moving topics and worksheets without breaking links.",
    'P1c': "Choose the other states and national references every social studies unit is checked against.",
    'P1d': "Design the grade 3 year that replaces a single-state study, so it works for students in any state.",
    'P1e': "Decide where psychology and the social studies electives go: after the core subjects.",
    'P2': "Look for a free, openly licensed social studies textbook to build from. None met the bar, so social studies is written as Curio Class's own.",
    'P3': "Replace the old rule (prove at the bottom first) with the new build order: plan from the top down, test with a probe and a guard.",
    'P4': "Set the lines the probe and the guard are measured against, so a pass or fail is a number, not a feeling.",
    'P5a': "Give the expert reader a lens per subject: what a strong reviewer of that subject looks for, with sources.",
    'P5b': "Write the bar for science and social studies (what adoption reviewers expect), as math and ELA already had.",
    'P5c': "Write the job sheets the readers and writers follow for the new planning layers.",
    'P5d': "Test both readers (the expert agent and Codex) on work with planted faults, to see if they can be trusted.",
    'prog': "This grade's list of skills in this subject: what it owns, what it assumes from the grade before, and what it hands on to the next.",
    'prog-review': "Two independent readers (the expert and Codex) read this subject's whole progression cold; one fix pass applies what they find. Only big items go to the Desk.",
    'prog-review:all': ('Two readers check where the four subjects meet:\n'
                        '- Timing: a lean on another subject only uses what that subject has already taught\n'
                        '- Missing links: the same idea taught twice with neither side knowing\n'
                        '- One name for one tool across subjects\n'
                        '- No year overloaded with hard new ideas at once\n'
                        '- Reading topics line up with science and social studies\n'
                        '- Sensitive topics handled the same way everywhere'),
    'frame': "One page for this course: its grades, the standards and skills it owns, its number of days, its unit list with a reason for each, and a map of the base text.",
    'b1:review': "A read of the whole structure at once: every progression and frame, checking they fit together.",
    'b1:site': "Check the website's pages and links match the plan, from subject down to course.",
    'b1:codex': "Codex reads the progressions and frames as a second, independent reader.",
    'b1:pages': "Build the course and unit pages for all 52 core courses from the frames, hidden from the live site until Cory says.",
    'ss': "The scope and sequence for this course: its units in order, each with what it teaches and roughly how many days.",
    'ss-review': "The expert reads every scope and sequence in this subject together; one fix pass follows.",
    'units-review': "The expert reads this subject's unit plans together before any days are written.",
    'probe': "Unit 1 of the subject's first grade goes all the way through section plans, plan data, keys and days first, and is read, before the rest of the grade. The kit is retooled once after it.",
    'gate3': "Stage 3 gate: Cory approves this subject's baseline (frames and scopes and sequences), scope changes only.",
    'gate4': "Stage 4 gate: one cold read from the progression down across every course of the subject, then Cory approves the unit plans.",
    'close': "This grade's days close: one cleanup job for faults across days, then a sample read of 10 days by two fresh readers, then a retool before the next grade. Red means the latest sample read found faults and no later pass is on record.",
    'finish': "Course finish: the checks read as one assessment plan, a coherence pass, English learner supports, art and voice, the tools the sections name; then a whole-course cold read, final sensitivity and safety reads, and Cory's sign-off.",
    'continuity': "The cross-grade continuity pass: the ledger check re-run across all grades and every review claim confirmed against the written day, one fix job per grade.",
    'pre': "This subject's pre-work: the standard in our own words, the approach, a base text, the expert's lens and bar, the course list and shape, the dose, cross-subject leans and sensitive ground.",
    'baseline1': "A checkpoint: every progression and course frame reviewed, and the website matches the plan.",
    'row:units': "The unit plans for this course, one cell a unit. A plan is done once it meets the stage 4 bar, Goal map included; one written before that bar shows as on file. Dashed cells are an estimate until the course frame sets the count.",
    'row:days': "Every teaching day of this course, one cell a day. Amber: written, its grade not yet closed. Green: the grade closed with a cleanup and a sample read.",
    'row:sections': "The sections of this course, one cell a section (1 to 6 days). Amber: the section plan is written. Green: its plan data is in and its unit's answer-key read is a recorded pass, with no recorded plan read of the course still open. A report alone never counts. Dashed cells are an estimate until the unit is split.",
    'row:tools': "The interactive tools in this subject, one dot a tool. Lit dots are live; a tool is rebuilt or checked when a section names it.",
}
info = {}
p = os.path.join(ROOT, 'data', 'plans', 'flow-status.csv')
if os.path.exists(p):
    for r in csv.DictReader(io.open(p, encoding='utf-8')):
        info[r['node']] = [r.get('date') or '', r.get('note') or '']

# what was found or changed, for the bubbles of finished steps. Reviews: a short hand-written result in
# data/plans/flow-results.csv (node,result), written when the fix pass closes the step. Grade progressions: counted
# from the data, so they never go stale.
found = {}
p = os.path.join(ROOT, 'data', 'plans', 'flow-results.csv')
if os.path.exists(p):
    for r in csv.DictReader(io.open(p, encoding='utf-8')):
        found[r['node']] = ['What was found', r['result']]
import subjects  # one home for subject ids (consolidation 4.H)
PFILE = {subjects.PREFIX[s]: s for s in subjects.CORE}   # course prefix -> progression file name
for s, f in PFILE.items():
    p = os.path.join(ROOT, 'data', 'progressions', f + '.csv')
    if not os.path.exists(p):
        continue
    by = {}
    for r in csv.DictReader(io.open(p, encoding='utf-8')):
        by.setdefault(r['grade'].strip(), []).append(r)
    for g, rs in by.items():
        codes = [c.strip() for r in rs for c in (r['standard'] or '').split(';') if c.strip()]
        own = len({c for c in codes if not c.startswith('~')})
        part = len({c for c in codes if c.startswith('~')})
        links = sum(len([x for x in (r['cross_subject'] or '').split(';') if x.strip()]) for r in rs)
        std = ', '.join(x for x in [f'{own} standards owned' if own else '',
                                    f'{part} started here and finished in a later grade' if part else ''] if x)
        txt = f'{len(rs)} skills; {std}; {links} links to other subjects.'
        found[f'prog:{s}:{g}'] = ['In this grade', txt]

def strip_cells(o):
    if isinstance(o, dict): return {k: strip_cells(v) for k, v in o.items() if k != 'cells'}
    if isinstance(o, list): return [strip_cells(v) for v in o]
    return o

# saved for later: data/plans/later.csv (id, state open/done, added, who, title, when, detail). Anything the work
# sets aside until a trigger (a file Cory saves by hand, a reread before a unit cites something) gets a row here.
later = []
p = os.path.join(ROOT, 'data', 'plans', 'later.csv')
if os.path.exists(p):
    later = [dict(r) for r in csv.DictReader(io.open(p, encoding='utf-8'))]

LINKS_EXTRA = {'units-review:social-studies': ['The structure pass report', 'docs/reviews/ss-units-structure-pass-2026-11-14.md']}
for n_, v_ in LINKS_EXTRA.items():
    flinks.setdefault(n_, v_)
# the Dashboard's health and history (2026-11-25, Cory: "visually show the full progress of the site overall")
def _csv(rel):
    p_ = os.path.join(ROOT, *rel.split('/'))
    if not os.path.exists(p_):
        return []
    with io.open(p_, encoding='utf-8', newline='') as f:
        return [dict(r) for r in csv.DictReader(line for line in f if not line.startswith('#'))]
health = dict(goals=[{k_: r_.get(k_, '') for k_ in ('test', 'name', 'count', 'target', 'detail', 'date')}
                     for r_ in _csv('data/plans/goal-tests.csv')],
              known={}, debt=_csv('data/plans/debt.csv'))
for r_ in _csv('data/index-baseline.csv'):
    if r_.get('report') and r_['report'] != 'report':
        health['known'][r_['report']] = health['known'].get(r_['report'], 0) + 1
# quality (pedagogy-architecture review change 4): open defects by kind and course, the ledger recheck per subject,
# and the readers' pass marks per grade close, beside the gate debt already shown
_open = [r_ for r_ in _csv('data/plans/defects.csv') if r_.get('status') == 'open']
_bykind, _bycourse = {}, {}
for r_ in _open:
    _bykind[r_.get('kind') or '?'] = _bykind.get(r_.get('kind') or '?', 0) + 1
    _bycourse[r_.get('course') or '?'] = _bycourse.get(r_.get('course') or '?', 0) + 1
health['defects'] = dict(open=len(_open), kinds=sorted(_bykind.items(), key=lambda x: -x[1]),
                         courses=sorted(_bycourse.items(), key=lambda x: -x[1]))
health['recheck'] = {}
try:
    import contextlib as _cl
    sys.path.insert(0, os.path.join(ROOT, 'scripts'))
    import ledger as _ledger
    for _s in ('math', 'ela', 'science', 'social-studies'):
        with _cl.redirect_stdout(io.StringIO()):
            health['recheck'][_s] = _ledger.recheck_tally(_s)[0]
except Exception as _e:                      # the Dashboard still builds; the panel says the recheck did not run
    health['recheck'] = {'error': str(_e)[:200]}
health['passmarks'] = _csv('data/plans/pass-marks.csv')
_kit = os.path.join(ROOT, 'docs', 'pipeline', 'kit', 'README.md')
if os.path.exists(_kit):
    _m = re.search(r'KIT-VERSION: (\d+)', io.open(_kit, encoding='utf-8').read())
    health['kit'] = int(_m.group(1)) if _m else None
# when each piece landed: the commit that first added each current unit plan, section plan and day file
_now = set(subprocess.run(['git', 'ls-files', 'courses', 'docs/courses'], cwd=ROOT, capture_output=True,
                          text=True, encoding='utf-8').stdout.splitlines())
_log = subprocess.run(['git', 'log', '--diff-filter=A', '--name-only', '--format=@%ad', '--date=short', '--',
                       'courses/*/u*/d[0-9][0-9][0-9]*.md', 'docs/courses/*/s[0-9][0-9].md',
                       'docs/courses/*/u[0-9][0-9]-*.md'], cwd=ROOT, capture_output=True, text=True,
                      encoding='utf-8').stdout
_first, _day = {}, ''            # not the retired math-4 pilot or a day's extra sheets, so the totals match the bars
for _ln in _log.splitlines():
    if _ln.startswith('@'):
        _day = _ln[1:]
    elif _ln and _ln in _now and '/math-4/' not in _ln and re.search(r'/(d\d{3}|s\d\d|u\d\d-\d+)\.md$', _ln):
        _first[_ln] = _day          # git log runs newest first, so the last date seen is the first add
def _kind(f_):
    b_ = f_.rsplit('/', 1)[-1]
    if f_.startswith('courses/'):
        return 'days'
    return 'units' if re.fullmatch(r's\d\d\.md', b_) else 'sections'
_by = {}
for f_, d_ in _first.items():
    _by.setdefault(d_, {'units': 0, 'sections': 0, 'days': 0})[_kind(f_)] += 1
# where the read work went each day (2026-12-02): reads filed (runner reports, by the day they landed in git), how many
# of them failed, triages filed and fix PRs merged (merge commits of lead/fix-* branches)
_added = stamp._first_added()
for f_, (res_, _n) in stamp.footer_reports().items():
    if f_ in _added:
        _w = _by.setdefault(_added[f_], {'units': 0, 'sections': 0, 'days': 0})
        _w['reads'] = _w.get('reads', 0) + 1
        _w['fails'] = _w.get('fails', 0) + (res_ == 'fail')
for _t, (f_, _n) in stamp.triage().items():
    if f_ in _added:
        _w = _by.setdefault(_added[f_], {'units': 0, 'sections': 0, 'days': 0})
        _w['triages'] = _w.get('triages', 0) + 1
for _ln in subprocess.run(['git', 'log', '--merges', '--format=%cs %s'], cwd=ROOT, capture_output=True, text=True,
                          encoding='utf-8').stdout.splitlines():
    if re.search(r'from \S+/lead/fix-', _ln):
        _w = _by.setdefault(_ln[:10], {'units': 0, 'sections': 0, 'days': 0})
        _w['fixes'] = _w.get('fixes', 0) + 1
REPO_ = 'https://github.com/LochLogic/curioclass/blob/main/'
history = [[d_, _by[d_]['units'], _by[d_]['sections'], _by[d_]['days'], _by[d_].get('reads', 0),
            _by[d_].get('fails', 0), _by[d_].get('triages', 0), _by[d_].get('fixes', 0)] for d_ in sorted(_by)]
# the bubble of a node whose latest read failed: its report, triage and open fix PR
work = {}
for n_ in stamp.latest():
    w_ = stamp.work_info(n_)
    if w_:
        work[n_] = [REPO_ + w_[0], [REPO_ + w_[1][0], w_[1][1]] if w_[1] else None, list(w_[2]) if w_[2] else None]
# the bubble of a node the chain holds (h): what it waits for
for n_, why_ in stamp.held().items():
    if n_ in stamp.latest() and stamp._letter(n_) == 'h':
        found[n_] = ['Held by the chain', why_]
REPO = 'https://github.com/LochLogic/curioclass/blob/main/'
# Every step past "to do" opens its file, and a passed read also opens its report (2026-12-11, Lemay: "everything
# green had a link to its file"). The hand-set links above came only from the core four's frames, scopes and unit
# plans; the rest come from the files each read stamps (stamp.files_of), for every subject, section and day.
FILE_LABEL = {'unit': 'The unit plan', 'frame': 'The course frame', 'ss': 'The scope and sequence',
              'prog': 'The progression', 'progband': 'The progression', 'section': 'The section plan', 'day': 'The day'}


def _cell_ids(b):
    """(node id, state) for every step and cell of a Dashboard band, as desk.html names them."""
    for ln in b.get('lanes') or []:
        for nd in ln.get('nodes') or []:
            yield nd[0], nd[2]
        for r in ln.get('rows') or []:           # unit plan rows
            for i, s_ in enumerate(r.get('cells') or ''):
                if r.get('k'):
                    yield 'unit:%s:%d' % (r['k'], i + 1), s_
    for r in b.get('rows') or []:
        if not r.get('k'):
            continue
        cs = r.get('cells') or ''
        if b.get('id') == 'sections':            # one cell a section, or n_c estimate cells for an unsplit one
            j = 0
            for u, _n, n_c, _runs in r.get('secs') or []:
                for _ in range(n_c):
                    if j < len(cs):
                        yield 'section:%s:%s' % (r['k'], u), cs[j]
                    j += 1
        elif b.get('id') == 'days':
            for i, s_ in enumerate(cs):
                yield 'day:%s:%d' % (r['k'], i + 1), s_


for s_ in CS['subjects']:          # a grade close opens its latest sample read
    for c_ in s_['courses']:
        _f = sorted(reviews('ladder-sample-%s-a-*.md' % fid(c_), fid(c_)), key=lambda f: f[-13:])
        if _f:
            flinks['close:' + fid(c_)] = ['The sample read', os.path.relpath(_f[-1], ROOT)]
        elif closed_on(fid(c_)):
            flinks['close:' + fid(c_)] = ['The grade close', closed_on(fid(c_))]
_latest = stamp.latest()
for b_ in bands:
    for n_, s_ in _cell_ids(b_):
        if s_ == '.':
            continue
        kind = n_.split(':')[0]
        if n_ not in flinks and kind in FILE_LABEL:
            if kind == 'progband':
                fs = ['data/progressions/%s.csv' % f for f in stamp.PROG_FILES.get(n_.split(':')[1], (n_.split(':')[1],))]
            else:
                fs = stamp.files_of(n_)
            fs = [f.split('#')[0] for f in fs if os.path.exists(os.path.join(ROOT, f.split('#')[0]))]
            if fs:
                flinks[n_] = [FILE_LABEL[kind], fs[0]]
        r_ = _latest.get(n_)
        if n_ in flinks and r_ and r_.get('result') == 'pass' and r_.get('report') and len(flinks[n_]) == 2 \
                and os.path.exists(os.path.join(ROOT, r_['report'])):
            flinks[n_] = flinks[n_] + [r_['report']]
flinks = {n_: [v_[0]] + [REPO + x.replace(os.sep, '/') for x in v_[1:]] for n_, v_ in flinks.items()}
out = dict(names=names, links=flinks, at=datetime.datetime.now().isoformat(timespec='minutes'), bands=bands, later=later, health=health, history=history, work=work, about=ABOUT, info=info, found=found,
           note='From docs/COURSE-RUN.md (draft 3): seven stages, the same for every subject. Day and unit counts marked "about" are estimates until each course frame sets them.')
io.open(sys.argv[1], 'w', encoding='utf-8').write(json.dumps(strip_cells(out), separators=(',', ':')))
# A Desk document holds at most 256 KB, so the plan also goes out as parts: <out>.parts/plan-c<i>.json, each
# {"stamp", "i", "n", "s"} with s a slice of the JSON text. The Desk joins the parts that share a stamp once all n
# are in, so the plan has no size cap (each publish sends every part; ArtifactData batch, at most 1 MiB a call).
_txt = json.dumps(strip_cells(out), separators=(',', ':'))
_stamp = out['at'] + ':' + str(len(_txt))
_chunk = 100000
_parts = [_txt[i:i + _chunk] for i in range(0, len(_txt), _chunk)] or ['']
_dir = sys.argv[1] + '.parts'
os.makedirs(_dir, exist_ok=True)
for _f in os.listdir(_dir):
    if _f.startswith('plan-c'):
        os.remove(os.path.join(_dir, _f))
for _i, _s in enumerate(_parts):
    io.open(os.path.join(_dir, 'plan-c%d.json' % _i), 'w', encoding='utf-8').write(
        json.dumps(dict(stamp=_stamp, i=_i, n=len(_parts), s=_s), separators=(',', ':')))
print('parts:', len(_parts), 'in', _dir)
cnt = {}
def tally(cs):
    for ch in cs: cnt[ch] = cnt.get(ch, 0) + 1
for b in bands:
    for l in b.get('lanes', []):
        tally(x[2] for x in l.get('nodes', []))
        for r in l.get('rows', []): tally(r['cells'])
    for r in b.get('rows', []): tally(r['cells'])
print('nodes by state:', cnt, 'bytes:', os.path.getsize(sys.argv[1]))
