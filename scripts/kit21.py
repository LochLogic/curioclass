"""The gate for days written under KIT-VERSION 21 (docs/pipeline/kit/voice.txt). Older days are never checked.

    python -X utf8 scripts/kit21.py check <course>
    python -X utf8 scripts/kit21.py --self-test

A day is held to these rules when its header says `kit: 21`. The rules a script can count:
- header fields prep_min, mark_min, new_print, drop_first and look_back are filled;
- preparation at most 10 minutes (15 on a day that sets out equipment, with `prep_why`), marking after class at most
  10 (a Check day or a scored product says why in `mark_why`), at most 2 new printed items a student;
- drop_first names a part of the day of at least 10% of its minutes, never the Warm-up, On your own or the Exit ticket;
- look_back names a day at least 10 school days earlier (from day 11 on; "none, <why>" on a Check day);
- at most 6 parts a block (Set-up and Clean-up not counted) and at most 5 numbered steps in a part;
- teacher sentences read as sentences: at most 20% have five words or fewer (quoted speech left out);
- one row for the day in data/plans/<course>/hard-to-see.csv.
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KINDS = ('moves', 'hidden', 'many tries', 'picture is enough', 'none')
COLS = ['day', 'idea', 'kind', 'note']
SHORT = 0.20


def header(t):
    m = re.match(r'---\n(.*?)\n---\n', t, re.S)
    return dict((k.strip(), v.strip()) for k, v in (l.split(':', 1) for l in m[1].splitlines() if ':' in l)) if m else {}


def parts(t):
    """[(minutes, name, text)] of the `#### 5 min. Warm-up` parts on the teacher page."""
    body = t.split('## Student page')[0]
    out = re.split(r'^#### (\d+) min\. *([^\n]*)\n', body, flags=re.M)
    return [(int(out[i]), out[i + 1].strip(), re.split(r'^###? ', out[i + 2], flags=re.M)[0]) for i in range(1, len(out), 3)]


def short_share(text):
    text = re.sub(r'<!--.*?-->|\[\[[^\]]*\]\]|["\u201c][^"\u201d]*["\u201d]|\*\*[^*]*\*\*', ' ', text, flags=re.S)
    text = re.sub(r'^\s*(?:Show:.*|\|.*|#+ .*)$', ' ', text, flags=re.M)
    s = [x for x in re.split(r'(?<=[.!?])\s+', text) if re.search(r'[A-Za-z]{2}', x)]
    return (sum(len(x.split()) <= 5 for x in s) / len(s), len(s)) if s else (0, 0)


def num(h, k):
    m = re.match(r'\d+', h.get(k, ''))
    return int(m[0]) if m else None


def check_day(t, kind, seen, blocks=1):
    h, ps, f = header(t), parts(t), []
    day = num(h, 'day') or 0
    for k in ('prep_min', 'mark_min', 'new_print', 'drop_first', 'look_back'):
        if not h.get(k):
            f.append('header field "%s" is missing (kit 21)' % k)
    pm, mm, np = num(h, 'prep_min'), num(h, 'mark_min'), num(h, 'new_print')
    if pm is not None and pm > (15 if h.get('prep_why') else 10):
        f.append('preparation is %d minutes; the limit is 10 (15 with prep_why)' % pm)
    if mm is not None and mm > 10 and not h.get('mark_why'):
        f.append('marking is %d minutes; the limit is 10, or mark_why says why' % mm)
    if np is not None and np > 2:
        f.append('%d new printed items a student; the limit is 2' % np)
    df = h.get('drop_first', '')
    total = sum(m for m, _, _ in ps)
    if df and not (kind == 'Check' and df.startswith('none')):
        hit = [m for m, n, _ in ps if n.lower().startswith(df.lower())]
        if not hit:
            f.append('drop_first "%s" is not the start of a part name' % df)
        elif re.match(r'warm-?up|on your own|exit', df, re.I):
            f.append('drop_first is "%s", a part the day cannot lose' % df)
        elif max(hit) * 10 < total:
            f.append('drop_first "%s" holds %d of %d minutes; it needs at least 10%%' % (df, max(hit), total))
    lb = h.get('look_back', '')
    if lb and day > 10 and not (kind == 'Check' and lb.startswith('none')):
        m = re.match(r'day (\d+)', lb)
        if not m:
            f.append('look_back starts "day N, ..." with the day the work was taught')
        elif int(m[1]) > day - 10:
            f.append('look_back is day %s; it must be at least 10 school days before day %d' % (m[1], day))
    n = sum(not re.match(r'set-?up|clean-?up', x, re.I) for _, x, _ in ps)
    if n > 6 * blocks:
        f.append('%d parts; the limit is %d' % (n, 6 * blocks))
    for _, name, x in ps:
        steps = len(re.findall(r'^\d+\. ', x, re.M))
        if steps > 5:
            f.append('%s has %d steps; the limit is 5' % (name, steps))
    share, count = short_share('\n\n'.join(x for _, _, x in ps))
    if count >= 12 and share > SHORT:
        f.append('%d%% of the teacher sentences have five words or fewer; the limit is %d%%' % (share * 100, SHORT * 100))
    if str(day) not in seen:
        f.append('no row for the day in hard-to-see.csv')
    return ['day %d: %s' % (day, x) for x in f]


def rows(p):
    if not p.exists():
        return []
    with open(p, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def check(course):
    plan = ROOT / 'data' / 'plans' / course
    hard, fails, n = rows(plan / 'hard-to-see.csv'), [], 0
    for r in hard:
        if list(r) != COLS:
            fails.append('hard-to-see.csv: the header is %s' % ','.join(COLS))
            break
        if r['kind'] not in KINDS:
            fails.append('hard-to-see.csv day %s: kind is one of %s' % (r['day'], ', '.join(KINDS)))
        if not r['idea'].strip():
            fails.append('hard-to-see.csv day %s: idea is empty' % r['day'])
    days = {r.get('day'): r for r in rows(plan / 'days.csv')}
    import dayshape
    meta = dayshape.frames().get(course, {'course': course})
    for p in sorted((ROOT / 'courses' / course).glob('*/d[0-9]*.md')):
        t = p.read_text(encoding='utf-8')
        h = header(t)
        if h.get('kit') != '21':
            continue
        n += 1
        blocks = len(dayshape.parse_blocks(h.get('blocks', '')) or dayshape.blocks_of(meta))
        fails += check_day(t, days.get(h.get('day'), {}).get('kind', ''), {r.get('day') for r in hard}, blocks)
    for x in fails:
        print('FAIL %s %s' % (course, x))
    print('kit21 %s: %d days under kit 21, %d failures' % (course, n, len(fails)))
    return 1 if fails else 0


def self_test():
    good = ('---\nday: 40\nkit: 21\nprep_min: 8\nmark_min: 6\nnew_print: 1\ndrop_first: Partners\n'
            'look_back: day 22, reading a ruler\n---\n### The day\n\n#### 6 min. Warm-up\n\nx\n\n#### 6 min. Partners\n\nx\n\n'
            '#### 28 min. On your own\n\nx\n\n## Student page\n')
    bad = (('prep_min: 8', 'prep_min: 14', 'preparation'), ('mark_min: 6', 'mark_min: 30', 'marking'),
           ('new_print: 1', 'new_print: 4', 'printed'), ('drop_first: Partners', 'drop_first: On your own', 'cannot lose'),
           ('drop_first: Partners', 'drop_first: Share', 'not the start'), ('day 22,', 'day 35,', 'at least 10 school'),
           ('6 min. Partners\n\nx', '6 min. Partners\n\n' + ''.join('%d. x\n' % i for i in range(1, 8)), '7 steps'),
           ('28 min. On your own\n\nx', '28 min. On your own\n\n' + 'Check each tray. ' * 14, 'five words'),
           ('6 min. Partners', '3 min. Partners', '10%'))
    ok = not check_day(good, 'Understanding', {'40'})
    ok &= any('hard-to-see' in x for x in check_day(good, 'Understanding', set()))
    for a, b, want in bad:
        got = check_day(good.replace(a, b, 1), 'Understanding', {'40'})
        if not any(want in x for x in got):
            print('FAIL self-test: %r gave %s' % (b[:40], got))
            ok = False
    print('kit21 self-test: %s' % ('ok' if ok else 'FAILED'))
    return 0 if ok else 1


if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['--self-test']:
        sys.exit(self_test())
    if len(a) == 2 and a[0] == 'check':
        sys.exit(check(a[1]))
    print(__doc__)
    sys.exit(2)
