"""Mechanical checks for some math grade 1 days and their section: lesson.py day checks, printday and keyprep lines.
usage: python -X utf8 /tmp/mk/daycheck.py <section N.M>"""
import sys, re, subprocess
sys.path.insert(0, '/home/user/curioclass/scripts')
import lesson
c = 'math-grade-1'
sec = sys.argv[1]
u, m = sec.split('.')
folder = lesson.ROOT / 'courses' / c / ('u%02d-%s' % (int(u), m))
items, days, parts, errors, wrongs = lesson.load(c)
mine = []
for p in sorted(folder.glob('d*.md')):
    if not re.fullmatch(r'd\d{3}', p.stem):
        continue
    d = lesson.parse(p)
    mine.append(int(p.stem[1:]))
    out = lesson.check_day(d, items, days) + lesson.new_day_gates(d, items)
    print('%s: %s' % (p.name, 'clean' if not out else ''))
    for x in out:
        print('   ', x)
for p in sorted(folder.glob('*.md')):
    if re.fullmatch(r'd\d{3}', p.stem):
        continue
    pc = lesson.parse_piece(p)
    out = ['no header block'] if pc is None else lesson.check_piece(pc, items) + lesson.new_piece_gates(pc)
    for x in out:
        print('  piece %s: %s' % (p.name, x))
for script in ('printday', 'keyprep'):
    r = subprocess.run([sys.executable, '-X', 'utf8', 'scripts/%s.py' % script, 'check', c, u],
                       cwd=lesson.ROOT, capture_output=True, text=True)
    for ln in r.stdout.splitlines():
        if ln.startswith('FAIL') and (any(re.search(r'\bday %d\b' % n, ln) for n in mine) or folder.name in ln):
            print('  ' + ln)
print('days in section:', mine)
