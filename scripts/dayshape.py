"""The lesson day: blocks, role words, engines and four invariants (docs/courses/ENGINES.md; Lemay, 2026-12-14).

A teaching day is one or more blocks (data/kits/day-blocks.csv: ELA K to 5 runs two). Each block runs an engine
(data/kits/engines.csv), picked by the course's subject, band, the day's kind and the block
(data/kits/engine-defaults.csv) unless the section plan or the day names another (`Engine:` / `engine:`). Every part
name starts with one of twelve role words. Every block meets four invariants:

    I1 retrieval: the block opens with a Warm-up (after any Set-up)
    I2 every student shows: a `Show:` line from the closed list, in a part the engine names, before work alone
    I3 individual work: On your own minutes (and the engine's other own roles) meet the engine's floor
    I4 exit drives tomorrow: the block ends with an Exit ticket (before any Clean-up)

The math shape Lemay approved first (Warm-up, Teach, Together, On your own, Partners, Exit ticket) is the engine
`explicit`, with the minute ranges `share()` gives. The check is report-only (it never fails a gate) except for a
course in BINDING and an engine whose status is `proven`. Math binds from grade 1 once grade 1's first unit passes in
the shape; the lead adds each course to BINDING when its section plans are written or re-timed under this kit.
Interleaving (math grade 3 and up: an earlier-unit item in On your own) is reported, never bound.

    python -X utf8 scripts/dayshape.py report [--course <course>] [--plans | --days] [--verbose] [--triage]
    python -X utf8 scripts/dayshape.py shape --course <course>     the engines and minutes a writer plans to
    python -X utf8 scripts/dayshape.py ranges <minutes> [--band k2] the explicit engine's minute ranges
    python -X utf8 scripts/dayshape.py self-test
"""
import collections
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KITS = ROOT / 'data' / 'kits'
BINDING = set()   # courses where a shape finding from a proven engine fails the gate; empty while report-only

TEACHING_KINDS = {'Understanding', 'Fluency', 'Application'}

# ------------------------------------------------------------------ roles and Show: lines
ROLES = ['Warm-up', 'Launch', 'Teach', 'Together', 'On your own', 'Partners', 'Groups', 'Rotation', 'Share', 'Set-up',
         'Clean-up', 'Exit ticket']
SHOW_WORDS = ['boards', 'fingers', 'cards', 'say together', 'jot', 'mark the page', 'try it on the signal']
SHOW = re.compile(r'\bShow:\s*([^\n]+?)(?:\.\s|\.$|$)', re.M)
TEACH_CAP = {'k2': 8, '35': 12, '68': 15, '912': 15}   # minutes of Teach without a Show: check inside (ours)

# The first shape's slot names, kept so days written before the role words still map in reports (aliases)
SLOTS = ['warm', 'teach', 'together', 'own', 'partners', 'exit']
LABEL = {'warm': 'Warm-up', 'teach': 'Teach', 'together': 'Together', 'own': 'On your own', 'partners': 'Partners',
         'exit': 'Exit ticket'}
NAME = [   # a part's name -> its slot; the first match wins. "Return and repair" and the like are 'other'
    ('warm', r'^(warm-?up|retrieval|fluency|mixed facts|counting|oral sound work)'),
    ('exit', r'^exit'),
    ('together', r'^together|we do|guided practice'),
    ('own', r'^on (your|their) own|you do|independent|alone'),
    ('partners', r'^partners?\b|^pairs\b'),
    ('teach', r'^teach|^model|^worked|^mini-?lesson|^read-?aloud'),
]
ALIAS = [   # more legacy names -> a role, for reports only
    ('Launch', r'^(launch|hook|ask the question|engage)'),
    ('Groups', r'^(groups?|investigate|explore|stations? work|lab)\b'),
    ('Rotation', r'^rotation'),
    ('Share', r'^(share|discuss|class table|gallery|critique|seminar)'),
    ('Set-up', r'^(set-?up|safety)'),
    ('Clean-up', r'^clean-?up'),
]
ALL_ANSWER = re.compile(r'white-?boards?|boards? up|every child (answers|shows|writes)|all (children|students) '
                        r'(answer|show|write)|show me|held up|hold up', re.I)


def role(name):
    """The role word a part name starts with ("Together" or "Together: class data table"), or None."""
    n = name.strip()
    for r in ROLES:
        if n.lower() == r.lower() or n.lower().startswith(r.lower() + ':'):
            return r
    return None


def slot(name):
    n = name.strip().lower()
    for s, p in NAME:
        if re.search(p, n):
            return s
    return 'other'


def as_role(name):
    """(role, strict): the role a part plays, by its role word (strict) or by a legacy alias (not strict)."""
    r = role(name)
    if r:
        return r, True
    s = slot(name)
    if s != 'other':
        return LABEL[s], False
    n = name.strip().lower()
    for r, p in ALIAS:
        if re.search(p, n):
            return r, False
    return None, False


def shows(text):
    """The Show: words a part's text names, and any that are not on the list."""
    words, bad = [], []
    for m in SHOW.finditer(text or ''):
        for w in re.split(r',|;|\bthen\b|\band\b', m.group(1)):
            w = w.strip().strip('.').lower()
            if not w:
                continue
            (words if w in SHOW_WORDS else bad).append(w)
    return words, bad


# ------------------------------------------------------------------ the explicit engine's minutes (the first shape)
def share(day_min, band=''):
    """Minute ranges for each checked slot of the explicit engine, from the block's length. Kindergarten and grade 1
    (band 'k2' here, a band course K to 2 included) take a lower floor for solo work, 20 percent (6 minutes of a
    30-minute day), since young children sustain less of it; the grade 2 review asked 15 to 20 minutes of 60."""
    r = lambda x: max(1, int(x * day_min + 0.5))
    own_lo = 0.20 if band == 'k2' else 0.25
    return {
        'warm': (max(3, r(0.08)), max(5, r(0.17))),
        'teach+together': (r(0.25), r(0.35)),
        'own': (r(own_lo), r(0.35)),
        'partners': (max(2, r(0.08)), r(0.15)),
    }


# ------------------------------------------------------------------ data
def _csv(name):
    p = KITS / name
    if not p.exists():
        return []
    with open(p, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def engines():
    """engine -> row, with 'steps' = [(set of roles, optional)] from its order."""
    out = {}
    for r in _csv('engines.csv'):
        steps = []
        for tok in re.findall(r'(?:[A-Z][\w-]*(?: [a-z][\w-]*)*(?:\|[A-Z][\w-]*(?: [a-z][\w-]*)*)*)\??', r['order']):
            opt = tok.endswith('?')
            steps.append(({x for x in tok.rstrip('?').split('|')}, opt))
        r['steps'] = steps
        r['show_set'] = set(x for x in r['show_in'].split('|') if x)
        r['own_set'] = set(x for x in r['own_roles'].split('|') if x)
        out[r['engine']] = r
    return out


def frames():
    with open(ROOT / 'data' / 'plans' / 'frames.csv', encoding='utf-8', newline='') as f:
        return {r['course']: r for r in csv.DictReader(f)}


def band_of(grade):
    g = grade.split('-')[0].strip().upper()
    return 'k2' if g in ('K', '0', '1') else ''   # the lower solo floor is for kindergarten and grade 1 only


def band4(grade):
    """k2, 35, 68 or 912 from a frames.csv grade ('K', '7', '3-5')."""
    g = grade.split('-')[0].strip().upper()
    n = 0 if g in ('K', '') else int(g)
    return 'k2' if n <= 2 else '35' if n <= 5 else '68' if n <= 8 else '912'


def blocks_of(meta):
    """[(name, minutes)] for a course's day, from day-blocks.csv; one unnamed block when the course has none."""
    b = band4(meta.get('grade', ''))
    for r in _csv('day-blocks.csv'):
        if r['subject'] == meta.get('subject') and r['band'] == b:
            return [(x.rsplit(' ', 1)[0].strip(), int(x.rsplit(' ', 1)[1])) for x in r['blocks'].split(';')]
    return [('', int(meta.get('minutes_max') or meta.get('minutes_min') or 60))]


def parse_blocks(text):
    """'Topic 60; Foundations 60' -> [('Topic', 60), ('Foundations', 60)]."""
    out = []
    for x in (text or '').split(';'):
        m = re.match(r'\s*(.*?)\s+(\d+)\s*$', x)
        if m:
            out.append((m.group(1), int(m.group(2))))
    return out


def default_engine(meta, kind, block=''):
    subj, course, b = meta.get('subject', ''), meta.get('course', ''), band4(meta.get('grade', ''))
    for r in _csv('engine-defaults.csv'):
        if all(r[k] in ('*', v) for k, v in (('subject', subj), ('band', b), ('block', block), ('kind', kind))) and \
                (r['course_prefix'] == '*' or course.startswith(r['course_prefix'])):
            return r['engine']
    return 'explicit'


# ------------------------------------------------------------------ the checks
def check(parts, day_min, kind, band='', respond_ok=False):
    """The explicit engine's slot check, by the first shape's names and minutes. parts: [(minutes, name, text)] in
    order. Empty on a day kind the shape does not cover. Kept as the explicit engine's minute check."""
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


def _floor(expr, mins, block_min):
    """'Together>=30' or 'Teach+Together<=35' -> a finding or None (shares of the block)."""
    m = re.match(r'(.+?)(>=|<=)(\d+)$', expr.strip())
    if not m:
        return None
    rs, op, pct = [x.strip() for x in m.group(1).split('+')], m.group(2), int(m.group(3))
    got, lim = sum(mins[r] for r in rs), int(pct * block_min / 100 + 0.5)
    if op == '>=' and got < lim:
        return '%s run %d min; the engine asks at least %d (%d%%)' % (' and '.join(rs), got, lim, pct)
    if op == '<=' and got > lim:
        return '%s run %d min; the engine asks at most %d (%d%%)' % (' and '.join(rs), got, lim, pct)
    return None


def check_block(parts, block_min, kind, engine, grade='', in_run=False):
    """Findings for one block run by one engine. parts: [(minutes, name, text)]. Each finding is a plain sentence;
    the invariant it breaks is named (I1 to I4)."""
    eg = engines().get(engine)
    if not eg:
        return ['engine "%s" is not in data/kits/engines.csv' % engine]
    if engine == 'check' or not parts:
        return []
    f = []
    k1, b4 = band_of(grade) == 'k2', band4(grade) if grade else '35'
    roles = []
    for m, n, t in parts:
        r, strict = as_role(n)
        roles.append(r)
        if engine != 'respond' and not strict:
            f.append('part "%s" does not start with a role word%s' % (n, ' (reads as %s)' % r if r else ''))
    # Partners and On your own may run in either order: put a swapped pair in the engine's own order (alone then
    # partners in most engines; language and people-skill list Partners first, 2026-12-15 proof reads)
    steps, ptr, hit = eg['steps'], 0, set()
    at = {r: next((k for k, (st, _) in enumerate(steps) if r in st), None) for r in ('Partners', 'On your own')}
    first, second = ('Partners', 'On your own') if None not in at.values() and at['Partners'] < at['On your own'] \
        else ('On your own', 'Partners')
    seq = list(roles)
    for i in range(len(seq) - 1):
        if seq[i] == second and seq[i + 1] == first:
            seq[i], seq[i + 1] = seq[i + 1], seq[i]
    if steps:
        for r in seq:
            if r is None:
                continue
            j = next((k for k in range(ptr, len(steps)) if r in steps[k][0]), None)
            if j is None:
                if any(r in s for s, _ in steps):
                    f.append('parts out of the %s order: %s' % (engine, ', '.join(x or '?' for x in roles)))
                    break
                f.append('a %s part is not in the %s engine' % (r, engine))
                continue
            ptr = j
            hit.add(j)
        for k, (s, opt) in enumerate(steps):
            if not opt and k not in hit and not any(r in s for r in seq if r):
                f.append('no %s part (%s engine)' % (' or '.join(sorted(s)), engine))
    mins = collections.Counter()
    for (m, n, t), r in zip(parts, roles):
        mins[r] += m
    # I1
    if eg['i1'] == 'yes':
        first = [r for r in roles if r != 'Set-up']
        if not first or first[0] != 'Warm-up':
            f.append('the block does not open with a Warm-up (I1)')
    # I2
    if eg['show_set']:
        release = next((i for i, r in enumerate(roles) if r in eg['own_set'] | {'Partners', 'Groups', 'Rotation'}
                        and r not in eg['show_set']), len(parts))
        found = legacy = False
        for i, ((m, n, t), r) in enumerate(zip(parts, roles)):
            w, bad = shows(t)
            if bad:
                f.append('Show: "%s" is not on the list (%s)' % ('", "'.join(bad), ', '.join(SHOW_WORDS)))
            if r in eg['show_set'] and i < release:
                found = found or bool(w)
                legacy = legacy or bool(ALL_ANSWER.search(n + ' ' + t))
        if not found:
            f.append('no Show: line in %s before students work alone (I2)%s' % (
                ' or '.join(sorted(eg['show_set'])), '; the wording suggests one: add `Show: boards`' if legacy else ''))
    # I3
    pct = int(eg['own_day'] if in_run and eg['own_day'] else eg['own_k1'] if k1 else eg['own'] or 0)
    own = sum(mins[r] for r in eg['own_set'])
    lo = int(pct * block_min / 100 + 0.5)
    if pct and own < lo:
        f.append('%s run %d min; the %s engine asks at least %d (%d%% of %d, I3)' % (
            ' and '.join(sorted(eg['own_set'])), own, engine, lo, pct, block_min))
    # I4
    if eg['i4'] == 'yes':
        tail = [r for r in roles if r != 'Clean-up']
        if not tail or tail[-1] != 'Exit ticket':
            f.append('the block does not end with an Exit ticket (I4)')
        else:
            et = ' '.join(n + ' ' + t for (m, n, t), r in zip(parts, roles) if r == 'Exit ticket')
            if HEARD_SOME.search(et) and not EVERY_ONE.search(et):
                f.append('the exit is heard from only some children; every child answers it (I4)')
    # floors
    if engine == 'explicit':
        rng = share(block_min, band_of(grade))
        tt = mins['Teach'] + mins['Together']
        for lab, got, (lo_, hi_) in (('the warm-up', mins['Warm-up'], rng['warm']),
                                     ('Teach and Together', tt, rng['teach+together'])):
            if got and not lo_ <= got <= hi_:
                f.append('%s run %d min; the explicit engine asks %d to %d' % (lab, got, lo_, hi_))
        if mins['Partners'] > rng['partners'][1]:
            f.append('Partners run %d min; the explicit engine asks at most %d' % (mins['Partners'], rng['partners'][1]))
    else:
        for e in filter(None, eg['floors'].split(';')):
            x = _floor(e, mins, block_min)
            if x:
                f.append(x)
    # Teach is short
    cap = TEACH_CAP.get(b4, 12)
    for (m, n, t), r in zip(parts, roles):
        if r == 'Teach' and m > cap and not shows(t)[0]:
            f.append('Teach runs %d min with no Show: check inside (at most %d without one)' % (m, cap))
    return f


HEARD_SOME = re.compile(r"\b(rotating six|six (children )?(are )?heard|hear (the )?(day's )?six|the day's six|"
                        r"a few (children )?(answer|share|are heard))\b", re.I)
EVERY_ONE = re.compile(r'\b(each child|every child|every student|each student|all children)\b[^.]*\b(writes|marks|'
                       r'points|circles|draws|holds up|shows|answers|says)\b', re.I)


def split_blocks(parts, spec):
    """Cut a day's parts into its blocks by their minutes, in the spec's order or any other (grade 3 ELA days run the
    skills block first). Returns ([(name, minutes, parts)], finding or None)."""
    import itertools
    if len(spec) >= 2:
        for order in itertools.permutations(spec):
            got, err = _split(parts, list(order))
            if not err:
                return got, None
    return _split(parts, spec)


def _split(parts, spec):
    if len(spec) < 2:
        return [(spec[0][0] if spec else '', sum(p[0] for p in parts), parts)], None
    out, i = [], 0
    for name, want in spec:
        got, chunk = 0, []
        while i < len(parts) and got < want:
            chunk.append(parts[i])
            got += parts[i][0]
            i += 1
        if got != want:
            return [('', sum(p[0] for p in parts), parts)], 'the parts do not split into the blocks %s' % '; '.join(
                '%s %d' % x for x in spec)
        out.append((name, want, chunk))
    if i < len(parts):
        return [('', sum(p[0] for p in parts), parts)], 'parts run past the blocks %s' % '; '.join('%s %d' % x for x in spec)
    return out, None


def check_day(meta, parts, kind, engine='', blocks='', in_run=False):
    """[(block name, engine, findings)] and a day-level finding list, for one day of a course (meta: its frames.csv
    row). engine: the plan's or header's tag ('writing', or one a block: 'text; foundations'); blocks: an override
    'Topic 60; Foundations 60'."""
    spec = parse_blocks(blocks) or blocks_of(meta)
    if kind in ('Check',):
        return [], []
    if kind not in TEACHING_KINDS and kind != 'Respond':
        return [], []
    chunks, err = split_blocks(parts, spec)
    tags = [x.strip() for x in (engine or '').split(';') if x.strip()]
    out = []
    for i, (name, bmin, ps) in enumerate(chunks):
        eng = tags[i] if i < len(tags) else default_engine(meta, kind, name)
        out.append((name, eng, check_block(ps, bmin, kind, eng, meta.get('grade', ''), in_run)))
    return out, ([err] if err else [])


def gate_findings(meta, parts, kind, engine='', blocks='', in_run=False):
    """What unitplan.py and lesson.py fail: findings of proven engines in a course in BINDING; else nothing."""
    if meta.get('course') not in BINDING:
        return []
    eg = engines()
    res, day = check_day(meta, parts, kind, engine, blocks, in_run)
    out = list(day)
    for name, eng, fs in res:
        if eg.get(eng, {}).get('status') == 'proven':
            out += [('%s: %s' % (name, x)) if name else x for x in fs]
    return out


# ------------------------------------------------------------------ substance (for days written before the kit)
SOLO = re.compile(r'\b(alone|independent(ly)?|on (their|your) own|by themselves|privately|silent(ly)?|own (sheet|page|'
                  r'paper|card)|individual(ly)?|each child (works|writes|solves|draws|marks))\b', re.I)
PAIR = re.compile(r'\b(pairs?|partners?|small groups|in groups|table groups|teams?|stations?)\b', re.I)


def substance(parts, day_min, band=''):
    """What the day does, whatever its parts are called: (whole-class practice where all answer, solo minutes,
    solo floor). Read from wording, so a signal, not a measure: it tells a renaming pass from a rewrite."""
    guided = any(ALL_ANSWER.search(n + ' ' + t) or shows(t)[0] for m, n, t in parts)
    solo = sum(m for m, n, t in parts if slot(n) == 'own' or role(n) == 'On your own'
               or (SOLO.search(n + ' ' + t) and not PAIR.search(n + ' ' + t)))
    return guided, solo, share(day_min, band)['own'][0]


def triage(meta, parts, kind, version='', engine='', blocks=''):
    """The retrofit class ENGINES.md names for a day written before the kit: A rename, B re-time, C rewrite parts,
    D re-plan. A proposal; the day's read confirms it. Signed-off days take a class like any other and are re-signed
    after (Lemay, 2026-12-15). Tuned on the R3 sample read (docs/reviews/day-engines/): pair minutes come from part
    names, not any mention of pairs; a day mostly given to revising or presenting is the wrong engine."""
    res, day = check_day(meta, parts, kind, engine, blocks)
    if day:
        return 'D'
    allf = [x for _, _, fs in res for x in fs]
    if not allf:
        return 'ok'
    worst = 'A'
    spec = parse_blocks(blocks) or blocks_of(meta)
    for (name, bmin, ps) in split_blocks(parts, spec)[0]:
        guided, solo, floor = substance(ps, bmin, band_of(meta.get('grade', '')))
        if not ps:
            return 'D'
        paired = sum(m for m, n, t in ps if PAIR.search(n) and not SOLO.search(n))
        other = sum(m for m, n, t in ps if OTHER_ENGINE.search(n))
        if (paired >= 0.6 * bmin and not solo and not guided) or other >= 0.5 * bmin:
            return 'D'
        if not guided or not solo:
            worst = 'C'
        elif solo < floor and worst == 'A':
            worst = 'B'
    return worst


OTHER_ENGINE = re.compile(r'\b(revis\w*|present\w*|perform\w*|publish\w*|rehears\w*|fact hearing)\b', re.I)


def interleave(course, unit, parts):
    """Math grade 3 and up: does On your own name an item from an earlier unit ([[sNN-...]] with NN below the day's
    unit)? None when the rule does not apply."""
    m = re.match(r'(\d+)', str(unit))
    if not m:
        return None
    u = int(m.group(1))
    txt = ' '.join(t for mn, n, t in parts if (role(n) or LABEL.get(slot(n))) == 'On your own')
    if not txt:
        return None
    return any(int(x) < u for x in re.findall(r'\[\[s(\d+)-', txt))


# ------------------------------------------------------------------ reading plans and days
PART = re.compile(r'^- \*\*(\d+) min\. (.+?)\.?\*\*(.*)$', re.M)
DAYPART = re.compile(r'^#### (\d+) min\. (.+?)\.?\s*$', re.M)
TAG = re.compile(r'^(?:\*\*)?(Engine|Run|Phase|Blocks):(?:\*\*)?\s*(.+?)\.?\s*$', re.M)


def days_csv(course):
    p = ROOT / 'data' / 'plans' / course / 'days.csv'
    if not p.exists():
        return {}
    with open(p, encoding='utf-8', newline='') as f:
        return {r['day']: r for r in csv.DictReader(f)}


def plan_days(course):
    """(day, path, parts, tags) from every section plan of the course; tags: Engine, Run, Phase, Blocks lines."""
    for p in sorted((ROOT / 'docs' / 'courses' / course).glob('u[0-9]*-[0-9]*.md')):
        t = p.read_text(encoding='utf-8')
        for m in re.finditer(r'^## Day (\d+)\b.*?(?=^## |\Z)', t, re.M | re.S):
            tags = {k.lower(): v for k, v in TAG.findall(m.group(0))}
            yield m.group(1), p, [(int(x.group(1)), x.group(2).strip(), x.group(3)) for x in PART.finditer(m.group(0))], tags


def written_days(course):
    """(day, path, parts, header) from every written day of the course."""
    for p in sorted((ROOT / 'courses' / course).glob('u*/d[0-9]*.md')):
        if '-home' in p.name:
            continue
        t = p.read_text(encoding='utf-8')
        head = {}
        hm = re.match(r'---\n(.*?)\n---\n', t, re.S)
        for line in (hm.group(1).splitlines() if hm else []):
            k, _, v = line.partition(':')
            head[k.strip()] = v.strip()
        body = t.split('### The day', 1)[-1].split('\n### ', 1)[0]
        ps = [(m.start(), int(m.group(1)), m.group(2).strip()) for m in DAYPART.finditer(body)]
        parts = [(mn, nm, body[s:(ps[i + 1][0] if i + 1 < len(ps) else len(body))]) for i, (s, mn, nm) in enumerate(ps)]
        day = head.get('day') or re.sub(r'\D', '', p.stem).lstrip('0')
        yield day, p, parts, head


def runs_of(items):
    """{run id: [day numbers]} from `Run: d020 to d024, investigation` tags (plans) or `run:` headers (days)."""
    out = {}
    for day, tags in items:
        r = tags.get('run', '')
        m = re.match(r'd?(\d+)\s*(?:to|-)\s*d?(\d+)', r)
        if m:
            out[(int(m.group(1)), int(m.group(2)))] = list(range(int(m.group(1)), int(m.group(2)) + 1))
    return out


def report(courses, which, verbose, triage_on=False):
    fr = frames()
    eg = engines()
    total = collections.Counter()
    classes = collections.Counter()
    for c in courses:
        if c not in fr:
            continue
        meta = dict(fr[c])
        dc = days_csv(c)
        for kind_of, src in (('plans', plan_days), ('days', written_days)):
            if which and which != kind_of:
                continue
            rows = list(src(c))
            runs = runs_of([(d, t) for d, p, ps, t in rows])
            in_run = {d for ds in runs.values() for d in ds}
            n = off = 0
            reasons, by_engine, cls = collections.Counter(), collections.Counter(), collections.Counter()
            pf = collections.defaultdict(lambda: [0, 0])   # unit -> [understanding days, problem-first days]
            inter = [0, 0]
            run_eng = {}   # run start -> engine named on its Run: tag
            for d_, t_ in [(d, t) for d, p, ps, t in rows]:
                m_ = re.match(r'd?(\d+)\s*(?:to|-)\s*d?\d+\s*,\s*([\w-]+)', t_.get('run', ''))
                if m_:
                    run_eng[int(m_.group(1))] = m_.group(2)
            run_min = collections.defaultdict(lambda: [0, 0])   # run start -> [solo minutes, all minutes]
            for day, p, parts, tags in rows:
                row = dc.get(str(int(day))) if day and str(day).isdigit() else None
                if not row or not parts:
                    continue
                kind = row.get('kind', '')
                if kind not in TEACHING_KINDS:
                    continue
                n += 1
                for (a, b), ds in runs.items():
                    if int(day) in ds:
                        own_r = eg.get(run_eng.get(a, ''), {}).get('own_set', {'On your own'})
                        run_min[a][0] += sum(m for m, nm_, t in parts if role(nm_) in own_r)
                        run_min[a][1] += sum(m for m, nm_, t in parts)
                res, dayf = check_day(meta, parts, kind, tags.get('engine', ''), tags.get('blocks', ''),
                                      int(day) in in_run)
                fs = list(dayf) + ['%s%s' % (('%s: ' % nm) if nm else '', x) for nm, e, xs in res for x in xs]
                for nm, e, xs in res:
                    by_engine[e] += 1
                unit = str(row.get('unit', '')).split('.')[0]
                if kind == 'Understanding':
                    pf[unit][0] += 1
                    pf[unit][1] += any(e == 'problem-first' for _, e, _ in res)
                if meta.get('subject') == 'math' and band4(meta.get('grade', '')) != 'k2' and kind_of == 'days':
                    g = meta.get('grade', '').split('-')[0]
                    if g.isdigit() and int(g) >= 3:
                        il = interleave(c, tags.get('unit', row.get('unit', '')), parts)
                        if il is not None:
                            inter[0] += 1
                            inter[1] += not il
                if triage_on and kind_of == 'days':
                    cls[triage(meta, parts, kind, tags.get('version', ''), tags.get('engine', ''), tags.get('blocks', ''))] += 1
                if fs:
                    off += 1
                    for x in fs:
                        reasons[re.sub(r'\d+', 'N', re.sub(r'"[^"]*"', '"X"', x.split(' (')[0]))] += 1
                    if verbose:
                        print('  %s day %s: %s' % (p.relative_to(ROOT).as_posix(), day, '; '.join(fs)))
            if n:
                total[kind_of + ' checked'] += n
                total[kind_of + ' off their engine'] += off
                extra = []
                for u, (und, pfd) in sorted(pf.items()):
                    if pfd and (band4(meta.get('grade', '')) in ('k2', '35') or pfd * 4 > und):
                        extra.append('unit %s: %d of %d Understanding days problem-first (6 to 12 only, at most 1 in 4)'
                                     % (u, pfd, und))
                for (a, b), ds in sorted(runs.items()):
                    e_ = eg.get(run_eng.get(a, ''))
                    solo, allm = run_min[a]
                    if e_ and allm and e_['own'] and solo * 100 < int(e_['own']) * allm:
                        extra.append('run d%03d to d%03d: on your own %d of %d min, under the %s run floor of %s%% (I3)'
                                     % (a, b, solo, allm, run_eng[a], e_['own']))
                if inter[0]:
                    extra.append('%d of %d days with no earlier-unit item in On your own (interleaving, report only)'
                                 % (inter[1], inter[0]))
                eng = ', '.join('%s %d' % kv for kv in by_engine.most_common())
                line = '%-44s %-5s %4d teaching days, %4d off their engine  [%s]' % (c, kind_of, n, off, eng)
                if triage_on and kind_of == 'days':
                    line += '  triage: ' + ', '.join('%s %d' % kv for kv in sorted(cls.items()))
                    for k, v in cls.items():
                        classes[k] += v
                print(line)
                for x in extra:
                    print('      ' + x)
                if verbose:
                    for k, v in reasons.most_common(6):
                        print('      %4d  %s' % (v, k))
    print('total: ' + ', '.join('%s %d' % kv for kv in sorted(total.items())))
    if triage_on:
        print('triage: ' + ', '.join('%s %d' % kv for kv in sorted(classes.items())))
    return 0


def shape(course):
    """The engines and minute floors a writer plans to, per block and day kind."""
    fr = frames()
    if course not in fr:
        print('no course %s in frames.csv' % course)
        return 2
    meta, eg = fr[course], engines()
    k1 = band_of(meta.get('grade', '')) == 'k2'
    print('%s: blocks %s' % (course, '; '.join('%s %d' % b if b[0] else '%d min' % b[1] for b in blocks_of(meta))))
    for name, bmin in blocks_of(meta):
        for kind in ('Understanding', 'Fluency', 'Application', 'Respond'):
            e = default_engine(meta, kind, name)
            r = eg[e]
            own = int(r['own_k1'] if k1 else r['own'] or 0)
            steps = ', '.join('|'.join(sorted(s)) + ('?' if o else '') for s, o in r['steps'])
            day = int(r['own_day'] or 0)
            if day:  # a run engine: the day floor binds each day, the run floor the whole run
                floor = 'I3 %s at least %d min a day (%d%%), %d%% across the run' % (
                    ' and '.join(sorted(r['own_set'])), int(day * bmin / 100 + 0.5), day, own)
            else:
                floor = 'I3 %s at least %d min (%d%%)' % (' and '.join(sorted(r['own_set'])),
                                                         int(own * bmin / 100 + 0.5), own)
            line = '  %s%s: %s (%s): %s; %s' % ((name + ', ') if name else '', kind, e, r['status'], steps, floor)
            if e == 'explicit':
                s = share(bmin, band_of(meta.get('grade', '')))
                line += '; Warm-up %d to %d, Teach and Together %d to %d, Partners at most %d' % (
                    s['warm'] + s['teach+together'] + (s['partners'][1],))
            elif r['floors']:
                line += '; ' + r['floors'].replace(';', ', ')
            if r['show_set']:
                line += '; Show: in ' + ' or '.join(sorted(r['show_set']))
            print(line)
    print('Show: words: ' + ', '.join(SHOW_WORDS) + '. Roles: ' + ', '.join(ROLES) + '.')
    return 0


def self_test():
    ok = True

    def t(name, cond):
        nonlocal ok
        print(('ok    ' if cond else 'FAIL  ') + name)
        ok = ok and cond
    good = [(5, 'Warm-up', ''), (8, 'Teach', ''), (10, 'Together', 'Show: boards. Check every board.'),
            (20, 'On your own', ''), (7, 'Partners', ''), (10, 'Exit ticket', '')]
    t('a 60-minute explicit day passes', check_block(good, 60, 'Understanding', 'explicit', '4') == [])
    t('the first shape check still passes it', check(good, 60, 'Understanding') == [])
    t('an assessment day is not checked', check([(60, 'Check', '')], 60, 'Check') == [])
    nos = [(5, 'Warm-up', ''), (8, 'Teach', ''), (10, 'Together', 'whiteboards up after each'),
           (20, 'On your own', ''), (7, 'Partners', ''), (10, 'Exit ticket', '')]
    fs = check_block(nos, 60, 'Understanding', 'explicit', '4')
    t('whiteboard wording without a Show: line is named, with the hint', any('I2' in x and 'Show: boards' in x for x in fs))
    old = [(5, 'Warm-up', ''), (15, 'Return and repair', ''), (15, 'Model', ''), (18, 'Pairs', ''), (7, 'Exit', '')]
    fs = check_block(old, 60, 'Understanding', 'explicit', '2')
    t('the old grade 2 day is off: names, I2, I3', any('role word' in x for x in fs) and any('I2' in x for x in fs)
      and any('I3' in x for x in fs))
    t('kindergarten floor is 6 of 30', share(30, 'k2')['own'][0] == 6)
    k = [(4, 'Warm-up', ''), (9, 'Together', 'Show: boards'), (7, 'On your own', ''), (4, 'Partners', ''),
         (6, 'Exit ticket', '')]
    t('a 30-minute kindergarten explicit day passes', check_block(k, 30, 'Understanding', 'explicit', 'K') == [])
    t('partners before alone is allowed', check_block([good[0], good[1], good[2], good[4], good[3], good[5]], 60,
                                                      'Understanding', 'explicit', '4') == [])
    t('alone before together is out of order', any('out of' in x for x in check_block(
        [good[0], good[3], good[1], good[2], good[4], good[5]], 60, 'Understanding', 'explicit', '4')))
    t('a bad Show: word is named', any('not on the list' in x for x in check_block(
        [(5, 'Warm-up', ''), (25, 'Together', 'Show: thumbs'), (20, 'On your own', ''), (10, 'Exit ticket', '')],
        60, 'Understanding', 'explicit', '4')))
    t('labels after a colon are allowed', role('Together: class data table') == 'Together' and role('Togetherness') is None)
    inv = [(5, 'Warm-up', ''), (5, 'Launch', 'Each child predicts. Show: jot.'), (25, 'Groups', ''),
           (5, 'On your own', 'their record'), (5, 'Exit ticket', ''), (5, 'Clean-up', '')]
    six = [(5, 'Warm-up', ''), (8, 'Teach', ''), (10, 'Together', 'Show: boards. Check every board.'),
           (20, 'On your own', ''), (7, 'Partners', ''), (10, 'Exit ticket', 'Hear the rotating six tell one fact.')]
    t('an exit heard from six is named (I4)', any('only some' in x for x in check_block(six, 60, 'Understanding',
                                                                                       'explicit', '4')))
    six[-1] = (10, 'Exit ticket', 'Each child writes one fact on the slip; hear the rotating six.')
    t('an exit every child writes passes', check_block(six, 60, 'Understanding', 'explicit', '4') == [])
    sk = [(3, 'Warm-up', ''), (3, 'Teach', ''), (6, 'Together', 'Show: boards. Reteach if fewer than most are right.'),
          (8, 'Partners', ''), (7, 'On your own', ''), (3, 'Exit ticket', 'Each child spells two words.')]
    t('a 30-minute grade 4 skills block passes', check_block(sk, 30, 'Understanding', 'skills', '4') == [])
    t('an investigation day in a run passes at the day floor', check_block(inv, 50, 'Understanding', 'investigation',
                                                                            '3', in_run=True) == [])
    t('the same day outside a run misses the run floor', any('I3' in x for x in check_block(
        inv, 50, 'Understanding', 'investigation', '3')))
    meta = {'course': 'english-language-arts-grade-1', 'subject': 'ela', 'grade': '1', 'minutes_max': '120'}
    topic = [(8, 'Warm-up', ''), (5, 'Teach', ''), (17, 'Together', 'Show: jot'), (12, 'On your own', ''),
             (13, 'Share', ''), (5, 'Exit ticket', '')]
    found = [(5, 'Warm-up', ''), (5, 'Teach', ''), (20, 'Together', 'Show: say together'), (25, 'Rotation', ''),
             (5, 'Exit ticket', '')]
    res, day = check_day(meta, topic + found, 'Understanding')
    t('an ELA grade 1 two-block day passes, text then foundations',
      not day and [e for _, e, _ in res] == ['text', 'foundations'] and all(not fs for _, _, fs in res))
    res, day = check_day(meta, topic + found[:-1], 'Understanding')
    t('an ELA day that does not split into its blocks is named', bool(day))
    t('PE defaults to movement', default_engine({'course': 'physical-education-grades-k-to-2',
                                                 'subject': 'physical-education', 'grade': 'k-2'},
                                                'Understanding') == 'movement')
    t('music defaults to rehearsal, visual arts to studio',
      default_engine({'course': 'music-grade-4', 'subject': 'arts', 'grade': '4'}, 'Application') == 'rehearsal'
      and default_engine({'course': 'visual-art-grade-4', 'subject': 'arts', 'grade': '4'}, 'Fluency') == 'studio')
    with open(ROOT / 'data' / 'plans' / 'course-list.csv', encoding='utf-8', newline='') as fh:
        arts = [r for r in csv.DictReader(fh) if r['subject'] == 'arts']
    wrong = [r['id'] for r in arts if (default_engine({'course': r['id'], 'subject': 'arts', 'grade': r['grade']},
                                                      'Application') == 'studio') != bool({'va', 'ma'} & set(r['strand'].split('|')))]
    t('every visual and media arts course defaults to studio, every other arts course to rehearsal %s' % wrong, not wrong)
    t('every engine in the defaults exists', all(r['engine'] in engines() for r in _csv('engine-defaults.csv')))
    t('gate findings are empty outside BINDING', gate_findings(dict(meta), old, 'Understanding') == [])
    t('interleaving finds an earlier-unit item',
      interleave('math-grade-4', '3.2', [(20, 'On your own', '[[s03-P1]] [[s01-P4]]')]) is True and
      interleave('math-grade-4', '3.2', [(20, 'On your own', '[[s03-P1]]')]) is False)
    return 0 if ok else 1


def main(a):
    if not a or a[0] not in ('report', 'ranges', 'shape', 'self-test'):
        print(__doc__)
        return 2
    if a[0] == 'self-test':
        return self_test()
    if a[0] == 'ranges':
        r = share(int(a[1]), 'k2' if '--band' in a and a[a.index('--band') + 1] == 'k2' else '')
        for k, (lo, hi) in r.items():
            print('%-15s %d to %d min' % (k, lo, hi))
        return 0
    if a[0] == 'shape':
        return shape(a[a.index('--course') + 1]) if '--course' in a else 2
    courses = [a[a.index('--course') + 1]] if '--course' in a else sorted(frames())
    which = 'plans' if '--plans' in a else 'days' if '--days' in a else ''
    return report(courses, which, '--verbose' in a, '--triage' in a)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
