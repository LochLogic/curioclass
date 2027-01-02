r"""The one count of progress (Lemay, 2027-01-01: one way of counting everywhere).

    python -X utf8 scripts/progress.py                   print the count and the scorecard
    python -X utf8 scripts/progress.py at <git ref>      the count as it stood at a commit, and what changed since
    python -X utf8 scripts/progress.py record "<why>"    add a row to data/plans/progress-log.csv and rewrite the pages
    python -X utf8 scripts/progress.py write             rewrite the marked lines of the pages from the newest row
    python -X utf8 scripts/progress.py check             fail when a page, the record and the files disagree (gate.py)
    python -X utf8 scripts/progress.py export <out.json> the Dashboard's document (ops_board.py)
    python -X utf8 scripts/progress.py --self-test

**The headline number** is lessons written out of lessons planned, over every active course. Words used here:
- planned: the rows of data/plans/<course>/days.csv; with no such file, the days of data/plans/frames.csv. Active courses
  only (data/plans/course-list.csv, status active), so a shelved or folded course counts nowhere.
- written: a day file on main (courses/<course>/u*/dNNN.md). A day goes on main only after its final read.
- core: the 52 core courses of math, English language arts, science and social studies.
- needs a re-check: written, and its read does not hold on today's text. It still counts as written. It never lowers the
  headline; it is shown beside it.
- live: open to the public.
Percents have one decimal and are cut, never rounded up.

**When numbers move.** More lessons need no row: the Dashboard counts live and a page carries its date. A change of the
planned total always needs a row that says why, or `check` fails. So does a lesson count below the newest row.

**The scorecard** has one row per effort (data/plans/efforts.csv) with the same stages: planned, written, checked, live.
The numbers are counted here; target, cost and next step are kept in that file. data/plans/push-log.csv has one row per push.
"""
import csv, datetime, io, json, os, re, subprocess, sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOG, EFFORTS, PUSHES = (ROOT / 'data' / 'plans' / n for n in ('progress-log.csv', 'efforts.csv', 'push-log.csv'))
COLS = ['date', 'ref', 'written', 'planned', 'core_written', 'core_planned', 'why']
CORE4 = ('math', 'ela', 'science', 'social-studies')
DAY = re.compile(r'^courses/([a-z0-9-]+)/u[^/]+/(d\d{3})\.md$')
PAGES = ('docs/HANDOFF.md', 'docs/ROADMAP.md')
BEGIN, END = '<!-- progress:begin (scripts/progress.py writes this) -->', '<!-- progress:end -->'
TYPED = re.compile(r'\b\d{1,2},\d{3} of (?:about )?\d{1,2},\d{3}(?= (?:lessons|days)\b|\.)')


def rows(text):
    return list(csv.DictReader(io.StringIO(text)))


def tree(ref=None):
    """(names, read): the repository's files, from the folder or from a commit."""
    if ref is None:
        names = [p.relative_to(ROOT).as_posix() for p in ROOT.glob('courses/*/u*/d*.md')]
        names += [p.relative_to(ROOT).as_posix() for p in ROOT.glob('data/plans/*/days.csv')]
        return names, lambda ps: {p: (ROOT / p).read_text(encoding='utf-8-sig') for p in ps}
    r = subprocess.run(['git', 'ls-tree', '-r', '--name-only', ref, 'courses', 'data/plans'], cwd=ROOT,
                       capture_output=True, text=True, encoding='utf-8')
    if r.returncode:
        sys.exit('progress: no such commit here: %s' % ref)

    def read(ps):
        ps = list(ps)
        out = subprocess.run(['git', 'cat-file', '--batch'], cwd=ROOT, capture_output=True,
                             input=''.join('%s:%s\n' % (ref, p) for p in ps).encode()).stdout
        got, i = {}, 0
        for p in ps:
            j = out.index(b'\n', i)
            n = int(out[i:j].split()[-1])
            got[p] = out[j + 1:j + 1 + n].decode('utf-8-sig')
            i = j + 2 + n
        return got
    return r.stdout.split('\n'), read


def count(ref=None):
    """{course id: dict(title, subject, core, planned, written)} for every active course."""
    names, read = tree(ref)
    days = {n.split('/')[2]: n for n in names if re.match(r'^data/plans/[^/]+/days\.csv$', n)}
    base = read(['data/plans/course-list.csv', 'data/plans/frames.csv'])
    courses = [r for r in rows(base['data/plans/course-list.csv']) if r['status'] == 'active']
    frames = {r['course']: int(r['days'] or 0) for r in rows(base['data/plans/frames.csv'])}
    text = read([days[r['id']] for r in courses if r['id'] in days])
    have = defaultdict(set)
    for n in names:
        m = DAY.match(n)
        if m:
            have[m[1]].add(m[2])
    out = {}
    for r in courses:
        c = r['id']
        n = (len(rows(text[days[c]])) if c in days else 0) or frames.get(c, 0)
        if not n:
            sys.exit('progress: %s has no planned days (days.csv or frames.csv)' % c)
        out[c] = dict(title=r['title'], subject=r['subject'], core=r['core'] == 'yes' and r['subject'] in CORE4,
                      planned=n, written=len(have[c]))
    return out


def total(cs, keep=lambda c: True):
    k = [c for c in cs.values() if keep(c)]
    return dict(written=sum(c['written'] for c in k), planned=sum(c['planned'] for c in k), courses=len(k),
                full=sum(c['written'] >= c['planned'] for c in k), part=sum(0 < c['written'] < c['planned'] for c in k))


def head(cs):
    return total(cs), total(cs, lambda c: c['core'])


def pct(a, b):
    t = 1000 * a // b if b else 0
    return '%d.%d' % (t // 10, t % 10)


def log():
    return rows(LOG.read_text(encoding='utf-8')) if LOG.exists() else []


def moved(a, b):
    """What changed between two counts, in plain words."""
    out = []
    add = [(b[c]['written'] - a[c]['written'] if c in a else b[c]['written'], b[c]['title']) for c in b]
    up = sorted((x for x in add if x[0]), reverse=True)
    out.append('lessons %+d%s' % (sum(x[0] for x in up), (': ' + ', '.join('%s %+d' % (t, n) for n, t in up)) if up else ''))
    plan = [('%s %+d' % (b[c]['title'], b[c]['planned'] - a[c]['planned'])) for c in b if c in a and b[c]['planned'] != a[c]['planned']]
    plan += ['%s added, %d' % (b[c]['title'], b[c]['planned']) for c in b if c not in a]
    plan += ['%s dropped, %d' % (a[c]['title'], a[c]['planned']) for c in a if c not in b]
    dt = sum(c['planned'] for c in b.values()) - sum(c['planned'] for c in a.values())
    out.append('planned %+d%s' % (dt, (': ' + ', '.join(plan)) if plan else ''))
    return out


def line(r):
    w, p, cw, cp = (int(r[k]) for k in COLS[2:6])
    return ('**Lessons written: %s of %s (%s percent).** Core courses: %s of %s (%s percent). Counted %s; the live count is on '
            'curioclass.org/ops.' % (f'{w:,}', f'{p:,}', pct(w, p), f'{cw:,}', f'{cp:,}', pct(cw, cp), r['date']))


def write():
    n = 0
    for p in PAGES:
        s = io.open(ROOT / p, encoding='utf-8', newline='').read()
        nl = '\r\n' if '\r\n' in s else '\n'
        i, j = s.find(BEGIN), s.find(END)
        if i < 0 or j < i:
            sys.exit('progress: %s has lost its marked lines' % p)
        new = s[:i] + BEGIN + nl + line(log()[-1]) + nl + s[j:]
        if new != s:
            with io.open(ROOT / p, 'w', encoding='utf-8', newline='') as f:
                f.write(new)
            n += 1
    print('progress: %d page(s) rewritten' % n)


def problems(cs, lg, pages):
    """Every disagreement between the files (cs), the record (lg) and the pages ({path: text})."""
    if not lg:
        return ['data/plans/progress-log.csv has no rows']
    bad, (t, k), last = [], head(cs), lg[-1]
    for name, got in (('planned', t['planned']), ('core_planned', k['planned'])):
        if got != int(last[name]):
            bad.append('the %s total is %s and the record says %s: say why with progress.py record "<why>"'
                       % (name.replace('_', ' '), f'{got:,}', f'{int(last[name]):,}'))
    for name, got in (('written', t['written']), ('core_written', k['written'])):
        if got < int(last[name]):
            bad.append('%s lessons fell to %s from %s: say why with progress.py record "<why>"'
                       % (name.replace('_', ' '), f'{got:,}', f'{int(last[name]):,}'))
    for p, s in pages.items():
        s = s.replace('\r\n', '\n')
        i, j = s.find(BEGIN), s.find(END)
        if i < 0 or j < i:
            bad.append('%s has lost its marked progress lines' % p)
            continue
        if s[i + len(BEGIN):j].strip() != line(last):
            bad.append('%s does not match the newest row: run progress.py write' % p)
        for m in TYPED.finditer(s[:i] + s[j:]):
            bad.append('%s has a typed total ("%s"): keep the count in the marked lines only' % (p, m[0]))
    return bad


def check():
    bad = problems(count(), log(), {p: io.open(ROOT / p, encoding='utf-8').read() for p in PAGES})
    for b in bad:
        print('progress: FAIL ' + b)
    print('progress: %d page(s) read, %d problem(s)' % (len(PAGES), len(bad)))
    return 1 if bad else 0


def record(why):
    if not why.strip():
        sys.exit('progress: say why')
    cs, lg = count(), log()
    t, k = head(cs)
    ref = subprocess.run(['git', 'rev-parse', '--short=10', 'HEAD'], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    lg.append(dict(zip(COLS, (datetime.date.today().isoformat(), ref, t['written'], t['planned'], k['written'], k['planned'], why.strip()))))
    with io.open(LOG, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, COLS, lineterminator='\n')
        w.writeheader()
        w.writerows(lg)
    write()


def scorecard(cs, held, board=None):
    """One row per effort in efforts.csv, its stages counted from the files. held(course) = lessons whose read still holds."""
    def lessons(keep):
        ids = [c for c in cs if keep(cs[c])]
        return dict(planned=sum(cs[c]['planned'] for c in ids), written=sum(cs[c]['written'] for c in ids),
                    checked=sum(held(c) for c in ids), live=0)     # no course is shown to the public yet

    def tools():
        import tempfile
        t = (board or {}).get('total')
        if not t:
            with tempfile.TemporaryDirectory() as d:
                p = Path(d) / 'b.json'
                subprocess.run([sys.executable, '-X', 'utf8', str(ROOT / 'scripts' / 'desk_stats.py'), str(p)], cwd=ROOT,
                               check=True, stdout=subprocess.DEVNULL)
                t = json.loads(p.read_text(encoding='utf-8'))['total']
        done = sum(t[s] for s in ('artvoice', 'finish', 'live'))                  # past the exit check
        return dict(planned=t['planned'], written=done + sum(t[s] for s in ('build', 'selfcheck', 'refine', 'fix', 'exit')),
                    checked=done, live=t['live'])

    def breaks():
        import check_brain_breaks as b
        n = len(b.load())
        return dict(planned=n, written=n, checked=n, live=n)

    def cards():
        d = json.loads((ROOT / 'data' / 'research-cards.json').read_text(encoding='utf-8'))
        n = len(d['cards'])
        return dict(planned=n, written=n, checked=n, live=n)
    made = {'core-lessons': lambda: lessons(lambda c: c['core']), 'arts-lessons': lambda: lessons(lambda c: c['subject'] == 'arts'),
            'other-lessons': lambda: lessons(lambda c: not c['core'] and c['subject'] != 'arts'),
            'tools': tools, 'brain-breaks': breaks, 'research-cards': cards}
    return [dict(r, **made[r['id']]()) for r in rows(EFFORTS.read_text(encoding='utf-8'))]


def held_days():
    sys.path.insert(0, str(ROOT / 'scripts'))
    import stamp
    got = defaultdict(int)
    for p in ROOT.glob('courses/*/u*/d[0-9][0-9][0-9].md'):
        c, d = p.parts[-3], int(p.stem[1:])
        got[c] += stamp.state('day:%s:%d' % (c, d)) == 'held'
    return lambda c: got[c]


def document(board=None):
    cs = count()
    t, k = head(cs)
    held = held_days()
    for c in cs:
        cs[c]['held'] = held(c)
    for x, keep in ((t, lambda c: True), (k, lambda c: c['core'])):
        x['pct'] = pct(x['written'], x['planned'])
        x['recheck'] = sum(c['written'] - c['held'] for c in cs.values() if keep(c))
    shelved = [r['id'] for r in rows((ROOT / 'data' / 'plans' / 'course-list.csv').read_text(encoding='utf-8-sig')) if r['status'] == 'shelved']
    return dict(shelved=shelved, at=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='minutes'), all=t, core=k, log=log(),
                efforts=scorecard(cs, held, board), pushes=rows(PUSHES.read_text(encoding='utf-8')))


def self_test():
    cs = dict(a=dict(title='A', subject='math', core=True, planned=10, written=4),
              b=dict(title='B', subject='arts', core=False, planned=20, written=1))
    ok = dict(date='2027-01-01', ref='x', written='5', planned='30', core_written='4', core_planned='10', why='w')
    page = 'x\n%s\n%s\n%s\n' % (BEGIN, line(ok), END)
    assert pct(6522, 16747) == '38.9' and pct(1, 1) == '100.0' and pct(9999, 10000) == '99.9' and pct(0, 5) == '0.0'
    assert problems(cs, [ok], {'p': page}) == []
    assert problems(cs, [dict(ok, written='3')], {}) == []                         # more lessons than the record: fine
    for row, pages in ((dict(ok, planned='31'), {}), (dict(ok, core_planned='9'), {}), (dict(ok, written='6'), {}),
                       (ok, {'p': page.replace('5 of 30', '6 of 30')}), (ok, {'p': 'no marks'}),
                       (ok, {'p': page + '6,522 of 17,047 lessons'})):
        assert len(problems(cs, [row], pages)) == 1, (row, pages)
    b = json.loads(json.dumps(cs))
    b['a']['written'] += 3
    b['b']['planned'] -= 5
    assert moved(cs, b) == ['lessons +3: A +3', 'planned -5: B -5']
    print('progress.py self-test: all passed')
    return 0


def main(a):
    sys.path.insert(0, str(ROOT / 'scripts'))
    if a == ['--self-test']:
        return self_test()
    if a == ['check']:
        return check()
    if a == ['write']:
        return write()
    if len(a) == 2 and a[0] == 'record':
        return record(a[1])
    if len(a) == 2 and a[0] == 'export':
        Path(a[1]).write_text(json.dumps(document(), ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
        return 0
    if len(a) == 2 and a[0] == 'at':
        old, now = count(a[1]), count()
        for n, c in ((a[1], old), ('now', now)):
            t, k = head(c)
            print('%s: %s of %s (%s percent); core %s of %s (%s percent)' % (n, f"{t['written']:,}", f"{t['planned']:,}",
                  pct(t['written'], t['planned']), f"{k['written']:,}", f"{k['planned']:,}", pct(k['written'], k['planned'])))
        print('\n'.join(moved(old, now)))
        return 0
    if a:
        sys.exit(__doc__)
    d = document()
    for n, x in (('Every course', d['all']), ('Core courses', d['core'])):
        print('%s: %s of %s lessons written (%s percent); %d of %d courses full, %d part written; %d lessons need a re-check'
              % (n, f"{x['written']:,}", f"{x['planned']:,}", x['pct'], x['full'], x['courses'], x['part'], x['recheck']))
    for e in d['efforts']:
        print('  %-28s planned %6d  written %6d  checked %6d  live %5d' % (e['effort'], e['planned'], e['written'], e['checked'], e['live']))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
