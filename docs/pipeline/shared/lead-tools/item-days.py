# item-days.py <course>: the written days whose question rows changed since origin/main (run in a worktree)
import csv, io, subprocess, sys
from pathlib import Path
c = sys.argv[1]; p = 'data/plans/%s/items.csv' % c
def rows(t): return {r['item_id']: r for r in csv.DictReader(io.StringIO(t))}
old = subprocess.run(['git', 'show', 'origin/main:' + p], capture_output=True, text=True, encoding='utf-8').stdout
new = Path(p).read_text(encoding='utf-8') if Path(p).exists() else ''
a, b = rows(old), rows(new)
for d in sorted({int(r['day']) for i, r in b.items() if a.get(i) != r and (r.get('day') or '').isdigit()}):
    if list(Path('courses/' + c).glob('u*/d%03d.md' % d)): print(d)
