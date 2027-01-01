r"""The Dashboard at curioclass.org/ops: the Review Desk's Dashboard, built from main on every push (2026-12-02, Lemay).

    python -X utf8 scripts/ops_board.py [dist]        (dist defaults to $CURIO_DIST or dist/)

The Desk on claude.ai shows the same Dashboard, but only after a session pushes fresh stats into it by hand. This page
is rebuilt from git by .github/workflows/ops.yml on every push to main (since 2026-12-10; before that the site deploy
built it and it lagged behind main), which uploads <dist>/ops/ to R2, where worker/index.js serves it:
1. stamp.sweep(): every failed runner report under docs/reviews/ that is not in stamps.csv yet is recorded, in this
   build only (nothing is committed), so a committed report shows red without a lead filing it. A pass still needs
   `stamp.py accept`.
2. plan_flow.py, course_status.py, desk_stats.py and desk_roadmap.py write the Desk's stats documents.
3. desk/desk.html goes to <dist>/ops/index.html with snap.json beside it (ops: true hides the Questions tab; question
   cards never leave the Desk). The page is noindex (meta tag and an X-Robots-Tag header) and linked from nowhere.
4. scripts/school_year.py writes the reference school year (day budget and early cross-subject links) to <dist>/ops/year/.
Open fix PRs come from $CURIO_OPEN_PRS (a JSON list the workflow writes from the GitHub API; see stamp.open_prs).
plan_flow.py needs the full git history for the pace strip (fetch-depth 0).
"""
import datetime
import io
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import stamp  # noqa: E402


def run(script, out):
    subprocess.run([sys.executable, '-X', 'utf8', str(ROOT / 'scripts' / script), str(out)], cwd=ROOT, check=True,
                   stdout=subprocess.DEVNULL)


def main(argv):
    dist = Path(argv[0] if argv else os.environ.get('CURIO_DIST') or ROOT / 'dist')
    new = stamp.sweep(write=True)
    print('ops: %d failed reads not filed yet, shown red in this build' % len(new))
    stats = []
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        run('plan_flow.py', t / 'plan.json')
        for f in sorted((t / 'plan.json.parts').glob('plan-c*.json'), key=lambda p: int(p.stem[6:])):
            stats.append(dict(id=f.stem, data=json.loads(f.read_text(encoding='utf-8'))))
        for doc, script in (('courses', 'course_status.py'), ('board', 'desk_stats.py'), ('roadmap', 'desk_roadmap.py')):
            try:
                run(script, t / (doc + '.json'))
                stats.append(dict(id=doc, data=json.loads((t / (doc + '.json')).read_text(encoding='utf-8'))))
            except (subprocess.CalledProcessError, OSError, ValueError) as e:   # the plan still shows without it
                print('ops: %s skipped: %s' % (doc, e))
    try:                                       # the one count of progress and the scorecard (scripts/progress.py)
        import progress
        stats.append(dict(id='progress', data=progress.document(next((s['data'] for s in stats if s['id'] == 'board'), None))))
    except (Exception, SystemExit) as e:
        print('::warning::ops: progress skipped: %s' % e)
    sha = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    snap = dict(at=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M'), sha=sha, ops=True, items=[],
                stats=stats)
    out = dist / 'ops'
    out.mkdir(parents=True, exist_ok=True)
    html = (ROOT / 'desk' / 'desk.html').read_text(encoding='utf-8')
    html = re.sub(r'<title>.*?</title>', '', html, count=1, flags=re.S)
    head = '<meta name="robots" content="noindex,nofollow"><title>Curio Class work board</title>'
    html = html.replace('<head>', '<head>' + head, 1) if '<head>' in html else head + html
    (out / 'index.html').write_text(html, encoding='utf-8')
    (out / 'snap.json').write_text(json.dumps(snap, separators=(',', ':'), ensure_ascii=False), encoding='utf-8')
    try:                                       # the reference school year (scripts/school_year.py), at /ops/year/
        import school_year
        print('ops: %s' % school_year.page(out / 'year'))
    except Exception as e:                     # the board still ships without it
        print('ops: year page skipped: %s' % e)
    hdr = dist / '_headers'
    rule = '/ops/*\n  X-Robots-Tag: noindex, nofollow\n  Cache-Control: no-store\n'
    if hdr.exists() and rule not in hdr.read_text(encoding='utf-8'):
        with io.open(hdr, 'a', encoding='utf-8', newline='\n') as f:
            f.write(rule)
    print('ops: %s (%d stats docs, %d KB)' % (out / 'index.html', len(stats), (out / 'snap.json').stat().st_size // 1024))


if __name__ == '__main__':
    main(sys.argv[1:])
