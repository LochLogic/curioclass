"""The instrument list: the one vocabulary for what a day or a plan may name as a tool (Lemay, 2026-12-08).

    python -X utf8 scripts/instruments.py check              gate step, note mode: names the list does not know
    python -X utf8 scripts/instruments.py demand [--write]   who asks for what: instrument, course, lead skill, days
    python -X utf8 scripts/instruments.py gaps [--write]     units whose asks look incomplete, with the reason
    python -X utf8 scripts/instruments.py adopt [<course> <instrument> [--class C] [--state S]]
                                                             list the new asks, or add one to the list
    python -X utf8 scripts/instruments.py --self-test

data/instruments.csv is "the tools file" docs/pipeline/briefs/sequence-write.md points at. One row per instrument:

    instrument  the id a days.csv `tools` cell or a plan uses
    title       its plain name
    subject     the subjects that use it (semicolon list)
    family      instruments one engine could serve together (number-line holds the double number line too)
    class       instrument (a representation the student thinks with), model (one phenomenon, simulated),
                practice, workbench (a plain production surface) or device (something the room has)
    state       paper     drawn by hand on purpose; no screen tool is asked for
                device    an ordinary calculator, spreadsheet, editor or recorder
                external  a named free outside tool that needs no account
                built     a live Curio Class tool serves it (see `tool`, `fit`)
                unsigned  a Curio Class tool is built for it and not signed off
                asked     a plan asks for it and nothing serves it yet
                open      days name it, and no unit plan has given it a job yet
    models      the progression model ids it serves (data/progressions/<subject>.csv model_in, model_out)
    tool, fit   the tools/<id> folder that serves it, and whether it fits or partly fits
    aliases     the other spellings days.csv files use today (semicolon list); `check` reads them as the id, so no
                read or signed day has to change for the list to work
    note        one line

The list is written from what the curriculum asks for. No row comes from the tool catalog, and this script opens no
catalog file (lint.py rule `catalog`); `tool` is only checked to be a folder.

The open door (Lemay, 2026-12-08: the list must never keep a needed tool out). A writer who needs a tool the list
does not have names it anyway and adds one row to the course's own data/plans/<course>/tool-asks.csv:

    instrument  the new id (lowercase-with-hyphens), or a listed id when the row only records a job for it
    title       its plain name
    unit, days  the unit and the days that use it ("3", "41; 42; 45")
    mark        key or light (UNIT-PLAN.md rule 9)
    job         show why, practice with feedback, or check unaided (rule 8), and what the student does
    print_cannot  what the tool does on those days that print cannot; empty for a paper or device instrument
    note        anything else

That row is enough for the gate: `check` reads a course's asks as part of the list for that course and prints each
new one as a NOTE, so the lead can add it to data/instruments.csv (state `asked`). Nothing is refused for being new.
`adopt` with no arguments lists every new ask; `adopt <course> <instrument>` writes its list row in one step (title
and subject from the ask and the course, class `instrument` and state `asked` unless given, the job as the note).
A second course asking for the same instrument then needs no step at all.

`check` fails on a fault in the list itself (a repeated id or alias, a model no progression has, a tool folder that
is not there, an unknown class or state), on a faulty asks row, and on a `tools` value that is in neither the list
nor the course's asks (a misspelling, or a new tool with no row). NOTE_ONLY = True turns that last one into a note.

`demand` joins each day's instruments to the first skill the day lists. `gaps` compares, unit by unit, the
instruments the unit's skills expect (through their models) with the instruments its days name, counts the unit's
Fluency days, and reads the unit plan's field 8. It proposes; the unit plan's key or light mark decides. It cannot
tell whether a screen would add anything on a day that draws on paper: that stays a reader's question.
"""
import csv
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIST = ROOT / 'data' / 'instruments.csv'
PLANS = ROOT / 'data' / 'plans'
DEMAND = PLANS / 'instrument-demand.csv'
GAPS = PLANS / 'instrument-gaps.csv'
COLS = ['instrument', 'title', 'subject', 'family', 'class', 'state', 'models', 'tool', 'fit', 'aliases', 'note']
CLASSES = {'instrument', 'model', 'practice', 'workbench', 'device'}
STATES = {'paper', 'device', 'external', 'built', 'unsigned', 'asked', 'open'}
FITS = {'', 'fits', 'partly'}
NOTE_ONLY = False     # binding since 2026-12-08 (Lemay): a name in neither the list nor the course's asks fails
ASK_COLS = ['instrument', 'title', 'unit', 'days', 'mark', 'job', 'print_cannot', 'note']
MARKS = {'key', 'light'}
PRACTICE_DAYS = 5     # a math unit with this many Fluency or warm-up days and no practice ask is listed
# Why a unit is listed, strongest first. `first` in the gaps file is the strongest reason a unit has.
WHY = {'ask': 'the unit plan says a tool does not exist',
       'job': 'days name a tool that is not paper or a device, and no unit plan gives it a job',
       'practice': 'many fluency or warm-up days, and practice with feedback is unasked',
       'thin': 'the lead skills expect an instrument that no day of the unit names'}
SKIP = {'math-4'}     # the retired grade 4 pilot names catalog ids in its own `tool` column (plan.py checks those)


def split(s):
    return [x.strip() for x in (s or '').split(';') if x.strip()]


def read(p):
    with open(p, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def load(path=LIST):
    return read(path)


def index(rows):
    """Every spelling a days.csv cell may use, lower case -> instrument id."""
    ix = {}
    for r in rows:
        for name in [r['instrument']] + split(r['aliases']):
            ix[name.lower()] = r['instrument']
    return ix


def courses():
    return {r['id']: r for r in read(PLANS / 'course-list.csv') if r['status'] != 'shelved' and r['id'] not in SKIP}


def days(course):
    p = PLANS / course / 'days.csv'
    return read(p) if p.exists() else []


def asks(course):
    p = PLANS / course / 'tool-asks.csv'
    return read(p) if p.exists() else []


def ask_faults(course, rows):
    fails = []
    if rows and list(rows[0].keys()) != ASK_COLS:
        return ['%s tool-asks.csv: the header is %s' % (course, ','.join(ASK_COLS))]
    for r in rows:
        i = r['instrument']
        if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', i):
            fails.append('%s tool-asks.csv: instrument id %r is not lowercase-with-hyphens' % (course, i))
        if r['mark'] not in MARKS:
            fails.append('%s tool-asks.csv %s: mark is key or light' % (course, i))
        if not r['title'].strip() or not r['job'].strip() or not r['unit'].strip():
            fails.append('%s tool-asks.csv %s: title, unit and job are filled' % (course, i))
    return fails


def progression(subject, _cache={}):
    if subject not in _cache:
        p = ROOT / 'data' / 'progressions' / ('%s.csv' % subject)
        _cache[subject] = {r['skill_id']: r for r in read(p)} if p.exists() else {}
    return _cache[subject]


def all_models():
    out = set()
    for p in sorted((ROOT / 'data' / 'progressions').glob('*.csv')):
        rows = read(p)
        if rows and 'model_in' in rows[0]:
            for r in rows:
                out.update(split(r['model_in']) + split(r['model_out']))
    return out


def list_faults(rows, models=None, tools_dir=ROOT / 'tools'):
    fails, seen = [], {}
    for n, r in enumerate(rows, 2):
        i = r['instrument']
        if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', i):
            fails.append('line %d: instrument id %r is not lowercase-with-hyphens' % (n, i))
        if r['class'] not in CLASSES:
            fails.append('%s: class %r is not one of %s' % (i, r['class'], ', '.join(sorted(CLASSES))))
        if r['state'] not in STATES:
            fails.append('%s: state %r is not one of %s' % (i, r['state'], ', '.join(sorted(STATES))))
        if r['fit'] not in FITS or bool(r['fit']) != bool(r['tool']):
            fails.append('%s: `fit` is fits or partly, and is filled exactly when `tool` is' % i)
        if r['state'] in ('built', 'unsigned') and not r['tool']:
            fails.append('%s: state %s names no tool' % (i, r['state']))
        if r['tool'] and tools_dir is not None and not (tools_dir / r['tool']).is_dir():
            fails.append('%s: tools/%s is not a folder' % (i, r['tool']))
        for name in [i] + split(r['aliases']):
            k = name.lower()
            if k in seen:
                fails.append('%s: the name %r is also %s' % (i, name, seen[k]))
            seen[k] = i
        if models is not None:
            for m in split(r['models']):
                if m not in models:
                    fails.append('%s: model %r is in no progression' % (i, m))
    return fails


def uses(ix):
    """(course, day row, instrument id or None, the spelling used) for every item of every `tools` cell."""
    for c in courses():
        for r in days(c):
            for x in split(r.get('tools')):
                yield c, r, ix.get(x.lower()), x


def check():
    rows = load()
    fails = list_faults(rows, all_models())
    ix = index(rows)
    unknown = Counter()
    where = {}
    n = new = 0
    own = {}
    for c in courses():
        a = asks(c)
        fails += ask_faults(c, a)
        own[c] = {r['instrument'].lower() for r in a}
        for r in a:
            if r['instrument'].lower() not in ix:
                new += 1
                print('NOTE instruments: new ask %r (%s) in %s unit %s, %s: the lead adds it with '
                      '`instruments.py adopt %s %s`' % (r['instrument'], r['title'], c, r['unit'], r['mark'], c,
                                                        r['instrument']))
    for c, r, i, x in uses(ix):
        n += 1
        if i is None and x.lower() not in own[c]:
            unknown[(c, x)] += 1
            where.setdefault((c, x), r['day'])
    kind = 'NOTE' if NOTE_ONLY else 'FAIL'
    for (c, x), k in sorted(unknown.items()):
        print('%s instruments: %s names %r on %d day(s), first day %s: it is in neither data/instruments.csv nor '
              'data/plans/%s/tool-asks.csv (fix the spelling, or add one asks row for a new tool)' % (
                  kind, c, x, k, where[(c, x)], c))
    for f in fails:
        print('FAIL instruments: ' + f)
    print('instruments: %d rows, %d uses in days.csv, %d new asks, %d unknown names, %d faults' % (
        len(rows), n, new, len(unknown), len(fails)))
    return 1 if fails or (unknown and not NOTE_ONLY) else 0


def demand_rows():
    rows = load()
    by = {r['instrument']: r for r in rows}
    ix = index(rows)
    agg = defaultdict(lambda: [0, Counter()])
    for c, r, i, x in uses(ix):
        if i is None:
            continue
        lead = (split(r.get('skills')) or [''])[0]
        a = agg[(i, c, lead)]
        a[0] += 1
        a[1][r.get('kind', '')] += 1
    out = []
    for (i, c, lead), (n, kinds) in sorted(agg.items()):
        b = by[i]
        out.append({'instrument': i, 'family': b['family'], 'class': b['class'], 'state': b['state'], 'course': c,
                    'lead_skill': lead, 'days': n,
                    'kinds': '; '.join('%s %d' % (k, v) for k, v in sorted(kinds.items()) if k)})
    return out


FIELD8 = re.compile(r'^## 8\..*?$(.*?)(?=^## |\Z)', re.S | re.M)


def field8(course, stretch):
    """What the unit plan's field 8 says: 'no plan', 'none' (it opens by saying no tool), or 'names tools';
    and how many times it says a tool does not exist."""
    try:
        p = ROOT / 'docs' / 'courses' / course / ('s%02d.md' % int(stretch))
    except ValueError:
        return 'no plan', 0
    if not p.exists():
        return 'no plan', 0
    m = FIELD8.search(p.read_text(encoding='utf-8'))
    if not m:
        return 'no field 8', 0
    body = m.group(1).strip()
    missing = len(re.findall(r'does not exist|spec only', body, re.I))
    opens_none = re.match(r'\W*(digital )?tools:?\W*(none|no )', body[:80], re.I) or re.match(r'\W*none\b', body[:20], re.I)
    return ('none' if opens_none else 'names tools'), missing


def gap_rows():
    rows = load()
    ix = index(rows)
    by_model = defaultdict(set)
    for r in rows:
        for m in split(r['models']):
            by_model[m].add(r['instrument'])
    state = {r['instrument']: r['state'] for r in rows}
    out = []
    for c, cr in courses().items():
        prog = progression(cr['subject'])
        units = defaultdict(list)
        for r in days(c):
            units[r.get('stretch', '')].append(r)
        has_col = any('tools' in r for rs in units.values() for r in rs)
        for u, rs in sorted(units.items(), key=lambda kv: (len(kv[0]), kv[0])):
            named, expected, unknown = set(), set(), set()
            tool_days = 0
            for r in rs:
                items = split(r.get('tools'))
                tool_days += bool(items)
                for x in items:
                    i = ix.get(x.lower())
                    (named if i else unknown).add(i or x)
                p = prog.get((split(r.get('skills')) or [''])[0])    # the day's lead skill only: later ones are retrieval
                if p:
                    for m in split(p['model_in']) + split(p['model_out']):
                        expected |= by_model.get(m, set())
            fluency = sum(1 for r in rs if r.get('kind') == 'Fluency')
            warm = sum(1 for r in rs if 'warm-up' in (r.get('note') or '').lower())
            plan, missing = field8(c, u)
            unnamed = sorted(expected - named)
            waiting = sorted(i for i in named if state[i] in ('asked', 'open', 'unsigned'))
            why = []
            if missing:
                why.append(WHY['ask'])
            if plan == 'no plan' and waiting:
                why.append(WHY['job'])
            if cr['subject'] == 'math' and fluency + warm >= PRACTICE_DAYS and 'practice-engine' not in named:
                why.append(WHY['practice'])
            if unnamed and has_col:
                why.append(WHY['thin'])
            if not why:
                continue
            first = next(k for k, v in WHY.items() if v == why[0])
            out.append({'course': c, 'unit': u, 'first': first, 'days': len(rs), 'tool_days': tool_days, 'fluency_days': fluency,
                        'warmup_days': warm, 'plan_field_8': plan, 'says_does_not_exist': missing,
                        'expected_not_named': '; '.join(unnamed), 'named_and_waiting': '; '.join(waiting),
                        'unknown_names': '; '.join(sorted(unknown)), 'why': '; '.join(why)})
    return out


def write(path, rows, cols):
    with open(path, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, cols, lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def demand(a):
    rows = demand_rows()
    cols = ['instrument', 'family', 'class', 'state', 'course', 'lead_skill', 'days', 'kinds']
    if '--write' in a:
        write(DEMAND, rows, cols)
        print('wrote %s (%d rows)' % (DEMAND.relative_to(ROOT).as_posix(), len(rows)))
    tot = Counter()
    fam = Counter()
    st = Counter()
    for r in rows:
        tot[r['instrument']] += r['days']
        fam[r['family']] += r['days']
        st[r['state']] += r['days']
    print('uses by state: ' + ', '.join('%s %d' % kv for kv in st.most_common()))
    print('uses by family: ' + ', '.join('%s %d' % kv for kv in fam.most_common(14)))
    print('top instruments: ' + ', '.join('%s %d' % kv for kv in tot.most_common(12)))
    return 0


def gaps(a):
    rows = gap_rows()
    cols = ['course', 'unit', 'first', 'days', 'tool_days', 'fluency_days', 'warmup_days', 'plan_field_8',
            'says_does_not_exist', 'expected_not_named', 'named_and_waiting', 'unknown_names', 'why']
    if '--write' in a:
        write(GAPS, rows, cols)
        print('wrote %s (%d rows)' % (GAPS.relative_to(ROOT).as_posix(), len(rows)))
    first = Counter(r['first'] for r in rows)
    print('%d units listed, by their strongest reason' % len(rows))
    for k, w in WHY.items():
        print('  %3d  %s: %s' % (first[k], k, w))
    return 0


def new_asks():
    """(course, ask row) for every ask whose instrument the list does not have yet."""
    have = index(load())
    return [(c, r) for c in courses() for r in asks(c) if r['instrument'].lower() not in have]


def adopt(a):
    rest = [x for x in a[1:] if not x.startswith('--')]
    opt = dict(zip(a[1::1], a[2::1]))
    if not rest:
        todo = new_asks()
        for c, r in todo:
            print('%s  %s  %s (unit %s, %s): %s' % (c, r['instrument'], r['title'], r['unit'], r['mark'], r['job']))
        print('%d new ask(s); add one with: instruments.py adopt <course> <instrument> [--class C] [--state S]'
              % len(todo))
        return 0
    course, inst = rest[0], rest[1]
    row = next((r for r in asks(course) if r['instrument'] == inst), None)
    if row is None:
        print('adopt: %s has no ask %r in data/plans/%s/tool-asks.csv' % (course, inst, course))
        return 1
    rows = load()
    if inst.lower() in index(rows):
        print('adopt: %s is already on the list' % inst)
        return 0
    new = dict.fromkeys(COLS, '') | {'instrument': inst, 'title': row['title'],
                                     'subject': courses().get(course, {}).get('subject', ''),
                                     'class': opt.get('--class', 'instrument'), 'state': opt.get('--state', 'asked'),
                                     'note': ('%s unit %s (%s): %s' % (course, row['unit'], row['mark'], row['job']))}
    f = list_faults(rows + [new])
    if f:
        print('\n'.join('adopt: ' + x for x in f))
        return 1
    write(LIST, rows + [new], COLS)
    print('adopted %s (%s, %s) into data/instruments.csv' % (inst, new['class'], new['state']))
    return 0


def self_test():
    rows = [dict.fromkeys(COLS, '') | {'instrument': 'number-line', 'class': 'instrument', 'state': 'paper',
                                       'models': 'number-line', 'aliases': 'Number Line; number line drawing'},
            dict.fromkeys(COLS, '') | {'instrument': 'grapher', 'class': 'instrument', 'state': 'unsigned',
                                       'tool': 'graph-studio', 'fit': 'partly', 'aliases': 'graphing tool'}]
    assert list_faults(rows, {'number-line'}, None) == []
    ix = index(rows)
    assert ix['number line'] == 'number-line' and ix['graphing tool'] == 'grapher' and 'abacus' not in ix
    bad = [dict(rows[0], state='maybe'), dict(rows[1], aliases='number-line', fit='')]
    f = list_faults(bad, {'x'}, None)
    assert any('state' in x for x in f) and any('also number-line' in x for x in f), f
    assert any('`fit`' in x for x in f) and any('in no progression' in x for x in f), f
    assert split(' a ; b;; ') == ['a', 'b']
    ok = dict(zip(ASK_COLS, ['tide-table', 'Tide table', '3', '41', 'light', 'show why: read two tides', '', '']))
    assert ask_faults('c', [ok]) == []
    assert len(ask_faults('c', [dict(ok, mark='heavy', job='', instrument='Tide Table')])) == 3
    assert ask_faults('c', [{'instrument': 'x'}])[0].endswith(','.join(ASK_COLS))
    print('instruments self-test ok')
    return 0


def main(a):
    if '--self-test' in a:
        return self_test()
    if not a or a[0] not in ('check', 'demand', 'gaps', 'adopt'):
        print(__doc__)
        return 2
    return {'check': check, 'demand': lambda: demand(a), 'gaps': lambda: gaps(a), 'adopt': lambda: adopt(a)}[a[0]]()


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
