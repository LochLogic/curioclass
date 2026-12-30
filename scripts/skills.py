"""Skill ids on items (L54, Lemay 2026-12-08: every item and readiness row carries its progression skill id).

    python -X utf8 scripts/skills.py fill [course ...]        write the `skill` column where the records settle it
    python -X utf8 scripts/skills.py open [course ...]        list items still without a skill, with their candidates
    python -X utf8 scripts/skills.py picks <file.csv> [--wide] apply chosen skills (course,item_id,skill) from a pick run
    python -X utf8 scripts/skills.py check [course ...]       gate: every item's skill is a progression skill id
    python -X utf8 scripts/skills.py --self-test

The id is a `skill_id` of data/progressions/<subject>.csv. It lives in a `skill` column of
data/plans/<course>/items.csv. That column is metadata: day_version.upstream leaves it out of a day's upstream mark
and keyread.py's task and key hashes never read it, so writing it reopens no read day, key read or stamp.

How `fill` settles an item, in order (the rest stay blank for a pick run; `open` lists them). A day with no
skills (a test day) draws on its unit's skills:
1. an item whose `code` is itself a skill id takes it;
2. a non-readiness item on a day whose days.csv `skills` names one skill takes that skill;
3. an item whose `code` matches the standard of exactly one of its day's skills takes that skill;
4. a readiness item with exactly one candidate (its day skills' `assumes`, or, where none is listed, earlier
   skills whose standard carries its code) takes it;
5. an item whose code matches exactly one skill used anywhere in the course takes it (a review day's list
   often leaves the reviewed skill out);
6. an item with the same unit and code as settled items, all on one skill, takes that skill.
A pick run settles the rest: a cheap model picks among the candidates, a stronger model reviews every unsure pick
and a tenth of the sure ones. `picks` takes a pick that is a candidate or carries the item's code; `--wide` (a
reviewed file) takes any progression skill. `-` marks an item no progression skill fits: `check` counts it as a
gap for the section's next read, not a failure.

The retired grade 4 math pilot (math-4) is left out.
"""
import csv
import glob
import io
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLANS = ROOT / 'data' / 'plans'
SKIP = {'math-4'}
COL = 'skill'
GAP = '-'


def progression():
    out = {}
    for f in sorted(glob.glob(str(ROOT / 'data' / 'progressions' / '*.csv'))):
        if Path(f).stem == 'arts-courses':        # which course teaches which step, not steps
            continue
        with io.open(f, encoding='utf-8', newline='') as fh:
            for r in csv.DictReader(fh):
                if (r.get('skill_id') or '').strip():
                    out[r['skill_id'].strip()] = r
    return out


def std_codes(row):
    return {x.strip() for x in re.split(r'[;,]', row.get('standard') or '') if x.strip()}


def courses(args=()):
    have = sorted(Path(p).parent.name for p in glob.glob(str(PLANS / '*' / 'items.csv')))
    pick = [c for c in have if c not in SKIP]
    return [c for c in pick if c in args] if args else pick


def read(path):
    with io.open(path, encoding='utf-8', newline='') as fh:
        rd = csv.DictReader(fh)
        return list(rd.fieldnames or []), list(rd)


def write(path, fields, rows):
    with io.open(path, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fields, lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def day_skills(course):
    _, rows = read(PLANS / course / 'days.csv')
    return {r['day']: [s for s in re.split(r'[;\s]+', r.get('skills') or '') if s] for r in rows}


def grade_rank(g):
    g = (g or '').strip().upper()
    if g.startswith('K'):
        return 0
    m = re.match(r'(\d+)', g)
    return int(m.group(1)) if m else 99


def code_match(code, cands, prog):
    if not code:
        return []
    return [s for s in cands if any(code == x or code.startswith(x) or x.startswith(code) for x in std_codes(prog.get(s, {})))]


def settle(course, prog):
    """{item_id: (skill or '', candidates)} for one course, by rules 1 to 6. A day with no skills (a test day)
    draws on its unit's skills."""
    _, items = read(PLANS / course / 'items.csv')
    _, drows = read(PLANS / course / 'days.csv')
    days = day_skills(course)
    pool = defaultdict(list)                       # unit -> skills of its days (a test day lists none)
    for d in drows:
        for s in days.get(d['day'], []):
            if s not in pool[d.get('unit')]:
                pool[d.get('unit')].append(s)
    allsk = sorted({s for ss in days.values() for s in ss})
    top = max([grade_rank(prog.get(s, {}).get('grade')) for ss in days.values() for s in ss] or [99])
    out = {}
    for r in items:
        have = (r.get(COL) or '').strip()
        sk = days.get(r.get('day', ''), []) or pool.get(r.get('unit'), [])
        cands = sk
        if r.get('check') == 'readiness':
            cands = sorted({a.strip() for s in sk for a in re.split(r'[;,]', prog.get(s, {}).get('assumes') or '')
                            if a.strip()})
            if not cands and r.get('code'):        # no assumes listed: earlier skills that carry the item's code
                cands = sorted(s for s in code_match(r['code'], list(prog), prog)
                               if grade_rank(prog[s].get('grade')) <= top)
            if len(cands) == 1 and not have and (r.get('code') or '') not in prog:
                out[r['item_id']] = (cands[0], cands)          # rule 5: one candidate
                continue
        if have:
            out[r['item_id']] = (have, cands)
        elif r.get('check') == 'readiness' and (r.get('code') or '') in prog:
            out[r['item_id']] = (r['code'], cands)
        elif r.get('check') != 'readiness' and len(sk) == 1:
            out[r['item_id']] = (sk[0], cands)
        elif (r.get('code') or '') in prog:
            out[r['item_id']] = (r['code'], cands)             # the code is itself a skill id
        else:
            m = code_match(r.get('code'), sk, prog) if r.get('check') != 'readiness' else []
            if len(m) != 1 and r.get('check') != 'readiness':  # rule 6: one skill of the course carries the code,
                m = code_match(r.get('code'), allsk, prog)     # though the day's list leaves it out (a review day)
            out[r['item_id']] = (m[0] if len(m) == 1 else '', cands)
    sib = defaultdict(set)
    for r in items:
        s = out[r['item_id']][0]
        if s:
            sib[(r.get('unit'), r.get('code'))].add(s)
    for r in items:
        s, c = out[r['item_id']]
        if not s:
            got = sib.get((r.get('unit'), r.get('code')), set())
            if len(got) == 1 and r.get('code'):
                out[r['item_id']] = (next(iter(got)), c)
    return out


def fill(args):
    prog = progression()
    total = done = 0
    for c in courses(args):
        path = PLANS / c / 'items.csv'
        fields, rows = read(path)
        got = settle(c, prog)
        if COL not in fields:
            fields = fields + [COL]
        for r in rows:
            r[COL] = got[r['item_id']][0]
        write(path, fields, rows)
        n = sum(1 for r in rows if r[COL])
        total += len(rows)
        done += n
        print('%-45s %5d items, %5d with a skill, %4d open' % (c, len(rows), n, len(rows) - n))
    print('all: %d items, %d with a skill, %d open' % (total, done, total - done))
    return 0


def open_rows(args):
    prog = progression()
    out = []
    for c in courses(args):
        _, rows = read(PLANS / c / 'items.csv')
        got = settle(c, prog)
        for r in rows:
            s, cands = got[r['item_id']]
            if not s:
                out.append(dict(course=c, item_id=r['item_id'], check=r.get('check', ''), code=r.get('code', ''),
                                stem=r.get('stem', ''), answer=r.get('answer', ''), candidates=';'.join(cands)))
    return out


def apply_picks(path, wide=False):
    """Write picked skills. A pick must be one of the item's candidates or a skill whose standard carries the
    item's code; with wide (a reviewed picks file) any progression skill. GAP means no skill fits."""
    prog = progression()
    _, picks = read(path)
    by = defaultdict(dict)
    for p in picks:
        by[p['course']][p['item_id']] = p['skill'].strip()
    bad = 0
    for c, want in by.items():
        ipath = PLANS / c / 'items.csv'
        fields, rows = read(ipath)
        got = settle(c, prog)
        if COL not in fields:
            fields = fields + [COL]
        for r in rows:
            s = want.get(r['item_id'])
            if s is None:
                continue
            cands = got[r['item_id']][1]
            ok = s == GAP or (s in prog and (wide or not cands or s in cands
                                             or s in code_match(r.get('code'), list(prog), prog)))
            if not ok:
                print('refused %s %s: %s is not one of %s' % (c, r['item_id'], s, cands))
                bad += 1
                continue
            r[COL] = s
        write(ipath, fields, rows)
    print('picks applied; %d refused' % bad)
    return 1 if bad else 0


def check(args):
    prog = progression()
    fails = []
    gaps = seen = 0
    for c in courses(args):
        fields, rows = read(PLANS / c / 'items.csv')
        seen += len(rows)
        if COL not in fields:
            fails.append('%s: items.csv has no skill column (scripts/skills.py fill)' % c)
            continue
        for r in rows:
            s = (r.get(COL) or '').strip()
            if s == GAP:
                gaps += 1
            elif not s:
                fails.append('%s %s: no skill id (scripts/skills.py open lists the candidates)' % (c, r['item_id']))
            elif s not in prog:
                fails.append('%s %s: skill %s is not a progression skill_id' % (c, r['item_id'], s))
    for f in fails:
        print('FAIL skill: ' + f)
    print('skills: %d item(s) read, %d failure(s); %d item(s) marked %s (no progression skill fits: a gap for the next read)'
          % (seen, len(fails), gaps, GAP))
    return 1 if fails else 0


def self_test():
    prog = {'a-1': {'standard': 'K.CC.1; K.CC.2', 'assumes': 'p-0'}, 'b-2': {'standard': 'K.OA.1'}, 'p-0': {'standard': ''}}
    assert code_match('K.CC.2', ['a-1', 'b-2'], prog) == ['a-1']
    assert code_match('K.OA.1a', ['a-1', 'b-2'], prog) == ['b-2']
    assert code_match('', ['a-1'], prog) == []
    assert std_codes({'standard': 'X; Y,Z'}) == {'X', 'Y', 'Z'}
    import day_version
    d = [{'day': '1', 'goal': 'g'}]
    a = day_version.upstream(d, [{'item_id': 'i', 'day': '1', 'stem': 's'}])
    b = day_version.upstream(d, [{'item_id': 'i', 'day': '1', 'stem': 's', COL: 'a-1'}])
    assert a == b, 'the skill column must not move a day upstream mark'
    import keyread
    assert COL not in keyread.TASK and COL not in keyread.KEY, 'key-read hashes must not read the skill column'
    print('skills.py self-test: ok')
    return 0


def main(a):
    sys.path.insert(0, str(ROOT / 'scripts'))
    if a[:1] == ['--self-test']:
        return self_test()
    if a[:1] == ['fill']:
        return fill(a[1:])
    if a[:1] == ['open']:
        rows = open_rows(a[1:])
        w = csv.DictWriter(sys.stdout, ['course', 'item_id', 'check', 'code', 'candidates', 'stem', 'answer'],
                           lineterminator='\n', extrasaction='ignore')
        w.writeheader()
        w.writerows(rows)
        return 0
    if a[:1] == ['picks'] and len(a) in (2, 3):
        return apply_picks(a[1], wide='--wide' in a)
    if a[:1] == ['check']:
        return check(a[1:])
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
