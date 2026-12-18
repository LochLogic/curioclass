import csv, sys, re
from pathlib import Path
B = Path('/mnt/project-files/curriculum/math-k-section-day-reads/BRIEF.md').read_text()
rows = list(csv.DictReader(open('/home/user/curioclass/data/plans/math-kindergarten/days.csv', encoding='utf-8-sig')))
for sec in sys.argv[1:]:
    u, m = sec.split('.')
    ds = sorted(int(p.stem[1:]) for p in Path('/home/user/curioclass/courses/math-kindergarten/u%02d-%s' % (int(u), m)).glob('d[0-9][0-9][0-9].md'))
    t = B.replace('{sec}', sec).replace('{uu}', '%02d' % int(u)).replace('{m}', m).replace('{days}', ', '.join(map(str, ds))).replace('{first}', str(ds[0])).replace('{last}', str(ds[-1]))
    Path('/tmp/mk/b').mkdir(parents=True, exist_ok=True)
    Path('/tmp/mk/b/%s.md' % sec).write_text(t)
    print(sec, ds)
