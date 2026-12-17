"""Per-section lesson-page check for ELA grade 4 R2 reads. Usage: python3 -X utf8 /tmp/rg/ela4/daycheck.py u01-2
Runs lesson.py's day checks on the section's day files and plan.py's course check lines that name the section."""
import sys, os
ROOT = os.environ.get('R', '/tmp/ela4'); sys.path.insert(0, ROOT + '/scripts'); os.chdir(ROOT)
import lesson, plan
from pathlib import Path
sec = sys.argv[1]; c = 'english-language-arts-grade-4'
d = Path(ROOT) / 'courses' / c / sec
pf, _, _, _ = plan.check(c)
days = sorted(p for p in d.glob('d[0-9]*.md'))
nums = {str(int(p.stem[1:])) for p in days}
bad = 0
for x in pf:
    if sec in x or any(('day %s' % n) in x or ('d%03d' % int(n)) in x for n in nums):
        print('  FAIL', x); bad += 1
items, drows, parts, errors, wrongs = lesson.load(c)
for p in days:
    dd = lesson.parse(p)
    if dd is None:
        print('  FAIL %s: no header block' % p); bad += 1; continue
    fails = [x for x in lesson.check_day(dd, items, drows) if not x.startswith('NOTE ')]
    print('%s: %d failure(s)' % (p.relative_to(ROOT), len(fails)))
    for x in fails: print('  FAIL', x); bad += 1
print('daycheck %s: %d FAIL line(s)' % (sec, bad))
