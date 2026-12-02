"""One extra worker that runs only gate-repair lines, in its own worktree (S:\CurioClass-fix-rep3)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import fix_pool as fp

k = sys.argv[1] if len(sys.argv) > 1 else 'rep3'
while not (fp.HERE / 'STOP-FIX').exists():
    pick = next(((t, r) for t, r in fp.load_queue()
                 if r[0] == 'repair' and not (fp.HERE / 'done' / t).exists() and fp.claim(t)), None)
    if pick is None:
        break
    t, r = pick
    fp.log('line %s: repair runner %s takes %s' % (t, k, r[1]))
    try:
        st = fp.run_repair(t, r, k)
    except Exception as e:
        st = 'FAILED'
        fp.log('line %s: error %r' % (t, e))
    fp.log('line %s: %s' % (t, st))
    if st != 'FAILED':
        (fp.HERE / 'done' / t).write_text(st + '\n', encoding='utf-8')
fp.log('repair runner %s: no repair lines left' % k)
