"""The mechanical part of a unit's DATA job, written by script before and after Codex does the judgment part.

    python -X utf8 scripts/data_prefill.py pre  <course> <unit> [--dry-run]
    python -X utf8 scripts/data_prefill.py post <course> <unit> [--dry-run]
    python -X utf8 scripts/data_prefill.py backtest [<course> ...]

A DATA job (docs/pipeline/kit/data.txt) was about half of a day's Codex cost (cost review, 2026-12-12; design doc
https://claude.ai/artifact/AHQjMr36pFx63KbGMLpZXz). Some of its rows only copy what the plans already fix:

- pre: errors.csv, the unit's error register. Every letter of the unit plan's register table (its "Error register"
  or "Expected errors" field), with its error, what it shows and its source; the example, day and five-minute
  repair come from the first section plan whose field 4 table gives that letter. A section plan's "**Register add
  X.**" paragraph adds its letter after the unit's, its source naming that section plan. Rows already on file for
  the unit are kept: pre only adds missing letters. Backtest (2026-12-13): in 137 of 141 units the letters match
  what Codex wrote.
- post: handbacks.csv defaults, once items.csv holds the unit's items. Every judged item a day sets (exit,
  practice or readiness, judged by the teacher, or any exit) that no hand-back row names yet goes back at the next
  day whose section plan has a return or feedback part, in that part, with its minutes. Backtest: 57 percent of the
  rows Codex wrote follow this default; the rest come from a section plan's own field 8, which Codex still writes.

What stays with Codex: items, wrongs, shared pieces, materials, sources and every row a plan words in its own way.
A row this script writes carries `data_prefill` in its note or source, so a reader can tell drafted defaults apart.
"""
import csv, io, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import safe_write  # noqa: E402

ERR_HEAD = ['stretch', 'letter', 'error', 'shows', 'source', 'example', 'day', 'if_many']
HB_HEAD = ['from_day', 'to_day', 'what', 'where', 'minutes', 'error', 'note']
LETTER = re.compile(r'[A-Z]{1,2}')
RETURN = re.compile(r'return|repair|hand.?back|feedback', re.I)


def tables(text):
    """Every markdown table in text: a list of (header cells, rows of cells)."""
    out, cur = [], None
    for ln in text.splitlines() + ['']:
        if ln.startswith('|'):
            cells = [c.strip() for c in ln.strip().strip('|').split('|')]
            if cur is None:
                cur = (cells, [])
            elif not re.fullmatch(r'[\s:|-]+', ln):
                cur[1].append(cells)
        elif cur is not None:
            out.append(cur)
            cur = None
    return out


def field(text, *names):
    """The body of the first `## N. <name>` (or `## U4. ...`) heading that starts with one of names."""
    for n in names:
        m = re.search(r'^## U?\d+\. %s[^\n]*\n(.*?)(?=^## |\Z)' % re.escape(n), text, re.M | re.S)
        if m:
            return m[1]
    return ''


def col(head, *words):
    for k, h in enumerate(head):
        if any(w in h.lower() for w in words):
            return k
    return None


def read_csv(path):
    if not path.exists():
        return [], None
    raw = path.read_text(encoding='utf-8')
    return list(csv.DictReader(io.StringIO(raw))), raw


def write_csv(path, head, rows, raw):
    term = '\r\n' if raw and '\r\n' in raw else '\n'
    s = io.StringIO()
    w = csv.DictWriter(s, head, lineterminator=term, extrasaction='ignore')
    w.writeheader()
    w.writerows(rows)
    safe_write.replace(path, s.getvalue())


def section_plans(course, unit):
    return sorted((ROOT / 'docs' / 'courses' / course).glob('u%02d-*.md' % unit))


def register(course, unit):
    """The unit's register as errors.csv rows (letters in plan order), and notes on what could not be read."""
    plan = ROOT / 'docs' / 'courses' / course / ('s%02d.md' % unit)
    notes, rows = [], {}
    if not plan.exists():
        return [], ['no unit plan %s' % plan.relative_to(ROOT)]
    body = field(plan.read_text(encoding='utf-8'), 'Error register', 'Expected errors')
    for head, rs in tables(body):
        ce, cs, cso = col(head, 'error', 'first idea', 'teacher sees'), col(head, 'shows'), col(head, 'source')
        if ce is None:
            continue
        for r in rs:
            if not r or not LETTER.fullmatch(r[0]) or r[0] in rows:
                continue
            get = lambda k: r[k] if k is not None and k < len(r) else ''
            rows[r[0]] = dict(stretch=str(unit), letter=r[0], error=get(ce), shows=get(cs), source=get(cso),
                              example='', day='', if_many='')
            cx, cr = col(head, 'wrong beside'), col(head, 'repair')
            if cx is not None:
                rows[r[0]]['example'] = get(cx)
            if cr is not None:
                rows[r[0]]['if_many'] = get(cr)
    if not rows:
        notes.append('no register table read in %s' % plan.relative_to(ROOT))
    adds = {}
    for sp in section_plans(course, unit):
        t = sp.read_text(encoding='utf-8')
        f4 = field(t, 'Expected errors')
        for head, rs in tables(f4):
            cx, cr = col(head, 'wrong beside'), col(head, 'response', 'repair', 'if many')
            for r in rs:
                if r and LETTER.fullmatch(r[0]) and r[0] in rows:
                    e = rows[r[0]]
                    if not e['example'] and cx is not None and cx < len(r):
                        e['example'] = r[cx]
                    if not e['if_many'] and cr is not None and cr < len(r):
                        e['if_many'] = r[cr]
        for m in re.finditer(r'\*\*Register add ([A-Z]{1,2})\.\*\* ([^\n]+)', t):
            if m[1] in rows or m[1] in adds:
                continue
            sents = re.split(r'(?<=[.!?])\s+', m[2].strip())
            adds[m[1]] = dict(stretch=str(unit), letter=m[1], error=sents[0], shows=sents[1] if len(sents) > 1 else '',
                              source='Register add, %s (data_prefill)' % sp.relative_to(ROOT).as_posix(), example='',
                              day='', if_many=' '.join(sents[2:]))
    out = list(rows.values()) + list(adds.values())
    for e in out:
        m = re.search(r'\bDays? (\d+)', e['example']) or re.match(r'(\d+):', e['example'])
        e['day'] = e['day'] or (m[1] if m else '')
    return out, notes


def pre(course, unit, dry):
    path = ROOT / 'data' / 'plans' / course / 'errors.csv'
    have, raw = read_csv(path)
    head = list(have[0].keys()) if have else ERR_HEAD
    mine = {e['letter'] for e in have if e.get('stretch') == str(unit)}
    reg, notes = register(course, unit)
    new = [e for e in reg if e['letter'] not in mine]
    if new and not dry:
        rest = [e for e in have if e.get('stretch') != str(unit)]
        unit_rows = [e for e in have if e.get('stretch') == str(unit)] + new
        key = lambda e: int(e['stretch']) if str(e.get('stretch', '')).isdigit() else 0
        write_csv(path, head, sorted(rest + unit_rows, key=key), raw)
    print('data_prefill pre %s u%d: errors.csv %d letter(s) added (%s), %d already on file%s'
          % (course, unit, len(new), ' '.join(e['letter'] for e in new) or 'none', len(mine),
             ''.join('; ' + n for n in notes)))
    return new


def day_parts(course, unit):
    """{day: [(minutes, part name)]} from the section plans' `## Day N` blocks."""
    out = {}
    for sp in section_plans(course, unit) + section_plans(course, unit + 1)[:1]:
        t = sp.read_text(encoding='utf-8')
        for m in re.finditer(r'^## Day (\d+)\n(.*?)(?=^## |\Z)', t, re.M | re.S):
            out[int(m[1])] = [(int(a), b.strip().rstrip('.')) for a, b in
                              re.findall(r'^- \*\*(\d+) min\. ([^*]+?)\*\*', m[2], re.M)]
    return out


def post(course, unit, dry):
    d = ROOT / 'data' / 'plans' / course
    items, _ = read_csv(d / 'items.csv')
    hbs, raw = read_csv(d / 'handbacks.csv')
    head = list(hbs[0].keys()) if hbs else HB_HEAD
    parts = day_parts(course, unit)
    days = sorted(parts)
    named = ' '.join(h.get('what', '') for h in hbs)
    judged = {}
    for i in items:
        if i.get('stretch') != str(unit) or not i.get('day', '').isdigit():
            continue
        if i['check'] == 'exit' or (i['check'] in ('practice', 'readiness') and i.get('judged') == 'teacher'):
            if not re.search(r'(?<![\w-])%s(?![\w-])' % re.escape(i['item_id']), named):
                judged.setdefault(int(i['day']), []).append(i['item_id'])
    new, stuck = [], []
    for day, ids in sorted(judged.items()):
        slot = next(((n, p) for n in days if n > day for p in parts[n] if RETURN.search(p[1])), None)
        if slot is None:
            stuck.append(day)
            continue
        n, (mins, name) = slot
        new.append(dict(from_day=str(day), to_day=str(n), what=' '.join(ids), where=name, minutes=str(mins), error='',
                        note='data_prefill: the default return slot (the next day with a return or feedback part); '
                             'change it where the section plan names another day or part'))
    if new and not dry:
        rows = hbs + new
        rows.sort(key=lambda h: (int(h['from_day']) if str(h.get('from_day', '')).isdigit() else 0,
                                 int(h['to_day']) if str(h.get('to_day', '')).isdigit() else 0))
        write_csv(d / 'handbacks.csv', head, rows, raw)
    print('data_prefill post %s u%d: handbacks.csv %d default row(s) added for days %s%s'
          % (course, unit, len(new), ' '.join(h['from_day'] for h in new) or 'none',
             '; no return part after day(s) %s: Codex names those' % ' '.join(map(str, stuck)) if stuck else ''))
    return new


def backtest(courses):
    """How far the script's rows agree with what Codex wrote, on courses whose DATA is done."""
    import glob
    courses = courses or sorted({Path(p).parent.name for p in glob.glob(str(ROOT / 'data/plans/*/errors.csv'))})
    units = same = 0
    for c in courses:
        have, _ = read_csv(ROOT / 'data' / 'plans' / c / 'errors.csv')
        for p in sorted((ROOT / 'docs' / 'courses' / c).glob('s[0-9][0-9].md')):
            u = int(p.stem[1:])
            mine = {e['letter'] for e in have if e.get('stretch') == str(u)}
            reg, _ = register(c, u)
            if not mine or not reg:
                continue
            units += 1
            same += {e['letter'] for e in reg} <= mine
    print('errors register: in %d of %d units every register letter is on file' % (same, units))


def main(a):
    dry = '--dry-run' in a
    a = [x for x in a if x != '--dry-run']
    if a[:1] == ['backtest']:
        return backtest(a[1:]) or 0
    if len(a) != 3 or a[0] not in ('pre', 'post'):
        raise SystemExit(__doc__)
    unit = int(re.sub(r'\D', '', a[2]))
    (pre if a[0] == 'pre' else post)(a[1], unit, dry)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
