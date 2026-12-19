"""File section and days reports: python3 /tmp/mk/file.py 1.1 1.2 ..."""
import json, subprocess, sys
from pathlib import Path
R = Path('/tmp/mk/r'); S = Path('/tmp/mk/file'); S.mkdir(exist_ok=True)
def line(l):
    out = subprocess.run([sys.executable, '-X', 'utf8', 'scripts/stamp.py', 'line', l], capture_output=True, text=True, cwd='/home/user/curioclass').stdout
    return json.loads(out.strip().splitlines()[-1])['nodes']
for sec in sys.argv[1:]:
    u, m = sec.split('.')
    for kind in ('sec', 'days'):
        rep = (R / ('%s-%s.md' % (kind, sec))).read_text()
        if not rep.startswith('STATUS: PASS'):
            print('SKIP not pass', kind, sec); continue
        if kind == 'sec':
            l = 'section math-kindergarten %s' % sec
        else:
            ds = sorted(int(p.stem[1:]) for p in Path('/home/user/curioclass/courses/math-kindergarten/u%02d-%s' % (int(u), m)).glob('d[0-9][0-9][0-9].md'))
            l = 'days math-kindergarten %d-%d' % (ds[0], ds[-1])
        name = 'math-kindergarten-%s-%s-final-2026-12-13.md' % ('section' if kind == 'sec' else 'days', sec)
        f = S / name
        f.write_text(rep.rstrip() + '\n\n<!-- read-hashes %s -->\n' % json.dumps(line(l)))
        r = subprocess.run([sys.executable, '-X', 'utf8', 'scripts/stamp.py', 'accept', str(f), '--reader', 'Claude final read'], capture_output=True, text=True, cwd='/home/user/curioclass')
        print(sec, kind, r.returncode, (r.stdout + r.stderr).strip()[-200:])
