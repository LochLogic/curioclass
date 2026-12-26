"""Reuse a pull request's gate run on main when the merged files are exactly the ones it checked (Lemay, 2026-12-23).

A merge used to run every gate again on files the pull request had just passed (25 to 43 minutes a merge). Now:

    python -X utf8 scripts/gate_reuse.py mark <run folder>
        in a pull request's gate job, after every gate ran and the compare passed: write the git tree the run read
        into <run folder>/reuse.json. The workflow keeps the folder as the artifact `gate-run-head`.
    python -X utf8 scripts/gate_reuse.py fetch --repo <owner/name> --sha <commit> --out <run folder>
        in main's gate job: find the pull request that made this commit, take its run and check it. Prints
        "reuse: yes ..." and writes hit=true to GITHUB_OUTPUT, or prints why not; then every gate runs as before.
    python -X utf8 scripts/gate_reuse.py --self-test

A run is used only when all of these hold; any doubt, a failed call included, means a full run:
  - the commit is the merge commit of exactly one merged pull request into main, from this repository (never a fork);
  - the latest site run on that pull request's last commit finished green, and is under a day old (some gates print
    dates);
  - the git tree it read is the tree of this commit: every file, the gates and the workflow included, is the same;
  - it ran every gate this commit would run, and each one left its output.
Main still compares the run with the live commit (gate.py compare), so nothing is waved through: only the work of
reading identical files twice is dropped. A manual run (workflow_dispatch) always runs every gate.
"""
import csv, datetime as dt, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARK, ARTIFACT, WORKFLOW = 'reuse.json', 'gate-run-head', '.github/workflows/site.yml'
MAX_AGE = dt.timedelta(days=1)


def tree():
    return subprocess.run(['git', 'rev-parse', 'HEAD^{tree}'], cwd=ROOT, capture_output=True, text=True,
                          check=True).stdout.strip()


def gate_names():
    import gate
    return {n for n, _ in gate.gates(('all', None), ROOT / 'build' / 'gates' / 'head')}


def pick_pull(pulls, repo, sha):
    """(the pull request that made this commit, or None; why not)"""
    mine = [p for p in pulls if p.get('merge_commit_sha') == sha and p.get('merged_at')
            and p['base']['ref'] == 'main']
    if len(mine) != 1:
        return None, '%d merged pull requests made this commit' % len(mine)
    if ((mine[0]['head'].get('repo') or {}).get('full_name')) != repo:
        return None, 'the pull request came from a fork'
    return mine[0], ''


def pick_run(runs, repo, head, now):
    """(the pull request's latest site run, or None; why not). Only the latest counts: an older green one does not."""
    mine = sorted((r for r in runs if r['head_sha'] == head and r['event'] == 'pull_request'
                   and r['path'].split('@')[0] == WORKFLOW
                   and (r.get('head_repository') or {}).get('full_name') == repo),
                  key=lambda r: r['created_at'])
    if not mine:
        return None, 'no site run for its last commit'
    r = mine[-1]
    if r['status'] != 'completed' or r['conclusion'] != 'success':
        return None, 'its latest site run is %s %s' % (r['status'], r['conclusion'] or '')
    if now - dt.datetime.fromisoformat(r['created_at'].replace('Z', '+00:00')) > MAX_AGE:
        return None, 'its site run is over a day old'
    return r, ''


def why_not(folder, want_tree, want_gates):
    """'' when the run in this folder can stand for this commit, else the reason it cannot."""
    try:
        m = json.loads((folder / MARK).read_text(encoding='utf-8'))
        with open(folder / 'summary.csv', encoding='utf-8', newline='') as f:
            ran = {r['gate'] for r in csv.DictReader(f)}
    except (OSError, ValueError, KeyError) as e:
        return 'the kept run cannot be read (%s)' % type(e).__name__
    if not want_tree or m.get('tree') != want_tree:
        return 'the files differ: it read tree %s, this commit is %s' % (str(m.get('tree'))[:9], want_tree[:9])
    if ran != want_gates:
        return 'its gates differ (%d run, %d wanted)' % (len(ran), len(want_gates))
    lost = sorted(g for g in ran if not (folder / (g + '.txt')).exists())
    return 'no output from %s' % ', '.join(lost[:5]) if lost else ''


def gh(*a):
    r = subprocess.run(['gh', *a], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
    if r.returncode:
        raise RuntimeError('gh %s: %s' % (a[0], r.stderr.strip()[-200:]))
    return r.stdout


def fetch(repo, sha, out):
    pull, why = pick_pull(json.loads(gh('api', 'repos/%s/commits/%s/pulls' % (repo, sha))), repo, sha)
    if not pull:
        return why
    head = pull['head']['sha']
    runs = json.loads(gh('api', 'repos/%s/actions/runs?event=pull_request&head_sha=%s&per_page=100' % (repo, head)))
    run, why = pick_run(runs['workflow_runs'], repo, head, dt.datetime.now(dt.timezone.utc))
    if not run:
        return 'pull request %s: %s' % (pull['number'], why)
    gh('run', 'download', str(run['id']), '--repo', repo, '-n', ARTIFACT, '-D', str(out))
    why = why_not(out, tree(), gate_names())
    if not why:
        print('reuse: yes, pull request %s run %s read these exact files' % (pull['number'], run['id']))
    return why


def self_test():
    now = dt.datetime(2026, 12, 23, 8, tzinfo=dt.timezone.utc)
    p = dict(number=1, merge_commit_sha='M', merged_at='x', base=dict(ref='main'),
             head=dict(sha='H', repo=dict(full_name='o/r')))
    r = dict(id=5, head_sha='H', event='pull_request', path=WORKFLOW, status='completed', conclusion='success',
             created_at='2026-12-23T07:00:00Z', head_repository=dict(full_name='o/r'))
    pull = lambda *ps: bool(pick_pull(list(ps), 'o/r', 'M')[0])
    run = lambda *rs: bool(pick_run(list(rs), 'o/r', 'H', now)[0])
    cases = [
        ('a merged pull request is found', pull(p), True),
        ('a fork is refused', pull(dict(p, head=dict(sha='H', repo=dict(full_name='x/r')))), False),
        ('a deleted fork is refused', pull(dict(p, head=dict(sha='H', repo=None))), False),
        ('an unmerged one is refused', pull(dict(p, merged_at=None)), False),
        ('another commit is refused', pull(dict(p, merge_commit_sha='N')), False),
        ('two at once are refused', pull(p, dict(p, number=2)), False),
        ('a direct push is refused', pull(), False),
        ('a green run is found', run(r), True),
        ('a red run is refused', run(dict(r, conclusion='failure')), False),
        ('a run still going is refused', run(dict(r, status='in_progress', conclusion=None)), False),
        ('green then red is refused', run(r, dict(r, conclusion='failure', created_at='2026-12-23T07:30:00Z')), False),
        ('an old run is refused', run(dict(r, created_at='2026-12-22T07:00:00Z')), False),
        ('another workflow is refused', run(dict(r, path='.github/workflows/ops.yml')), False),
        ('another commit\'s run is refused', run(dict(r, head_sha='G')), False),
        ('a run from a fork is refused', run(dict(r, head_repository=dict(full_name='x/r'))), False)]
    with tempfile.TemporaryDirectory() as t:
        d = Path(t)
        (d / 'summary.csv').write_text('gate,exit,last_line\na,0,ok\nb,1,"x, y"\n', encoding='utf-8')
        for g in 'ab':
            (d / (g + '.txt')).write_text('ok', encoding='utf-8')
        ok = lambda tr='T', gs='ab': not why_not(d, tr, set(gs))
        cases.append(('a run with no mark is refused', ok(), False))
        (d / MARK).write_text('{"tree": "T"}', encoding='utf-8')
        cases += [('the same files pass', ok(), True), ('one changed file is refused', ok('U'), False),
                  ('no tree is refused', ok(''), False), ('a missing gate is refused', ok(gs='abc'), False),
                  ('an extra gate is refused', ok(gs='a'), False)]
        (d / 'b.txt').unlink()
        cases.append(('a gate with no output is refused', ok(), False))
        (d / MARK).write_text('{', encoding='utf-8')
        cases.append(('a broken mark is refused', ok(), False))
    bad = [n for n, got, want in cases if got != want]
    for n in bad:
        print('FAIL gate_reuse self-test: ' + n)
    print('gate_reuse self-test: %d of %d cases pass' % (len(cases) - len(bad), len(cases)))
    return 1 if bad else 0


def main(a):
    if '--self-test' in a:
        return self_test()
    if len(a) == 2 and a[0] == 'mark':
        (Path(a[1]) / MARK).write_text(json.dumps(dict(tree=tree())) + '\n', encoding='utf-8')
        print('marked %s with tree %s' % (a[1], tree()[:9]))
        return 0
    if len(a) != 7 or a[0] != 'fetch':
        sys.exit(__doc__)
    o = dict(zip(a[1::2], a[2::2]))
    out = Path(o['--out'])
    shutil.rmtree(out, ignore_errors=True)
    try:
        why = fetch(o['--repo'], o['--sha'], out)
    except Exception as e:                       # a lookup that fails is never a reason to skip a gate
        why = '%s: %s' % (type(e).__name__, e)
    if why:
        shutil.rmtree(out, ignore_errors=True)
        print('reuse: no, every gate runs (%s)' % why)
    elif os.environ.get('GITHUB_OUTPUT'):
        with open(os.environ['GITHUB_OUTPUT'], 'a', encoding='utf-8') as f:
            f.write('hit=true\n')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
