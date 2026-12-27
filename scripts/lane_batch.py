#!/usr/bin/env python3
"""Merge the finished lane work into one branch for one pull request (Lemay, 2026-12-26).

    python -X utf8 scripts/lane_batch.py build                 a new branch lead/batch-<time> from main, every lane that passes
    python -X utf8 scripts/lane_batch.py build --only sel,cte  only these lanes (a piece another lane waits for)
    python -X utf8 scripts/lane_batch.py build --skip eld      every lane but these
    python -X utf8 scripts/lane_batch.py build --first lead/x  the lead's signed branches, merged before the lanes are judged

Lanes push lane/<name> after each job and open no pull request (codex_lane.own_pr). About every three hours the lead runs
this from the clean worktree _work/batch, reads what it says, looks at the diff, then pushes the branch and opens the pull request.
It pushes nothing itself. A lane stays out, with the reason printed, when:
  - it does not merge cleanly (data/plans/defects.csv, a shared list, is settled by keeping both sides);
  - plan.py check or kit21.py check shows a failure that main does not have, in a course the lane changed;
  - it changes a chain course below a layer that is not green (chain.py lock would refuse the pull request).
Its work is safe on its own branch and goes in the next batch once the cause is fixed.
"""
import argparse
import csv
import io
import re
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path.cwd()   # the worktree the batch is built in; run it from there with any copy of this file
SHARED = 'data/plans/defects.csv'
COURSE = re.compile(r'^(?:docs/courses|courses|data/plans)/([a-z0-9-]+)/')
# run in its own process after the merge: the nodes a list of paths touches that sit below a layer that is not green.
# argv[1] holds main's copy of each changed plan table, so a changed row counts as a change to its day or section
LOCK = ("import sys;sys.path.insert(0,'scripts');import chain;from pathlib import Path\n"
        "for p in sys.stdin.read().split():\n"
        "    for n in chain.nodes_of_path(p, Path(sys.argv[1])):\n"
        "        s=next((a for a in reversed(chain.ancestors(n)) if not chain.green(a)),None)\n"
        "        if s: print(p,n,s,sep='|')\n")


def git(*a, check=True):
    r = subprocess.run(['git', *a], cwd=ROOT, capture_output=True, text=True, encoding='utf-8', errors='replace')
    if check and r.returncode:
        sys.exit('git %s failed: %s' % (' '.join(a), (r.stderr or r.stdout).strip()[:400]))
    return r.stdout.strip() if check else r


def both_sides(data):
    """A conflicted table with both sides kept, or None when its rows no longer share one width."""
    text = re.sub(rb'(?m)^(<<<<<<< .*|=======|>>>>>>> .*)\r?\n', b'', data)
    widths = {len(r) for r in csv.reader(io.StringIO(text.decode('utf-8-sig'), newline='')) if r}
    return text if len(widths) == 1 else None


def merge(ref):
    """'' when the ref merged, else why not (the tree is left as it was)."""
    r = git('merge', '--no-ff', '--no-edit', ref, check=False)
    if not r.returncode:
        return ''
    bad = git('diff', '--name-only', '--diff-filter=U').split()
    if bad == [SHARED]:
        kept = both_sides((ROOT / SHARED).read_bytes())
        if kept is not None:
            (ROOT / SHARED).write_bytes(kept)
            git('add', SHARED)
            git('commit', '--no-edit')
            return ''
    git('merge', '--abort', check=False)
    return 'does not merge: ' + (', '.join(bad[:4]) or (r.stderr or r.stdout).strip()[:200])


def fails(course):
    """The failure lines plan.py and kit21.py print for a course on the tree as it stands."""
    out = set()
    for cmd in (['scripts/plan.py', 'check', course], ['scripts/kit21.py', 'check', course]):
        r = subprocess.run([sys.executable, '-X', 'utf8', *cmd], cwd=ROOT, capture_output=True, text=True,
                           encoding='utf-8', errors='replace')
        out |= {ln.strip() for ln in r.stdout.splitlines() if re.search(r'\bFAIL', ln)}
        if 'Traceback' in r.stderr:
            out.add('%s stopped: %s' % (cmd[0], r.stderr.strip().splitlines()[-1]))
    return out


def all_fails(courses):
    with ThreadPoolExecutor(4) as ex:
        return dict(zip(courses, ex.map(fails, courses)))


def locked(paths):
    with tempfile.TemporaryDirectory(prefix='lane-batch-') as t:
        for p in paths:
            if p.startswith('data/') and p.endswith('.csv'):
                was = subprocess.run(['git', 'show', 'origin/main:' + p], cwd=ROOT, capture_output=True)
                if not was.returncode:
                    (Path(t) / p).parent.mkdir(parents=True, exist_ok=True)
                    (Path(t) / p).write_bytes(was.stdout)
        r = subprocess.run([sys.executable, '-X', 'utf8', '-c', LOCK, t], cwd=ROOT, input='\n'.join(paths),
                           capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode:
        return ['chain check stopped: ' + r.stderr.strip()[-200:]]
    return r.stdout.split('\n')[:-1]


def lock_course(line):
    """The course of a locked() line ('path|node|the layer above it that is not green')."""
    p = line.split('|')
    return p[1].split(':')[1] if len(p) == 3 and ':' in p[1] else ''


def owner(course, paths):
    """The lane that changed the most files of a course: a failure there is laid to that lane first. When it is not the
    cause, the next round lays it to the next lane."""
    n = {k: sum(1 for p in v if (m := COURSE.match(p)) and m[1] == course) for k, v in paths.items()}
    return max(n, key=n.get) if any(n.values()) else None


def build(only, skip, first=()):
    if git('status', '--porcelain', '--untracked-files=no'):
        sys.exit('this worktree has changes that are not committed')
    git('fetch', '-q', '--prune', 'origin')
    refs = git('for-each-ref', '--format=%(refname:short)', 'refs/remotes/origin/lane/').split()
    lanes = {}
    for ref in refs:
        name = ref.split('/lane/', 1)[1]
        if (only and name not in only) or name in skip:
            continue
        # the tree this lane alone would leave on main: a list from the last shared commit also names files that reached
        # main another way, and lays another lane's fault to this one
        tree = git('merge-tree', '--write-tree', 'origin/main', ref, check=False).stdout.split('\n', 1)[0]
        paths = git('diff', '--name-only', 'origin/main', tree).split()
        if paths:
            lanes[name] = (git('rev-parse', ref), paths)
    if not lanes:
        print('nothing new on any lane')
        return 0
    branch = 'lead/batch-' + time.strftime('%m%d-%H%M')
    git('checkout', '-q', '--no-track', '-b', branch, 'origin/main')
    known = {p.name for p in (ROOT / 'data/plans').iterdir() if (p / 'days.csv').exists()}
    of = {n: sorted({m[1] for p in paths for m in [COURSE.match(p)] if m}) for n, (_, paths) in lanes.items()}
    courses = sorted({c for cs in of.values() for c in cs if c in known})
    before = all_fails(courses)
    out = {}
    while True:
        git('reset', '-q', '--hard', 'origin/main')
        for ref in first:   # the lead's signed branches: a lane that carries the same section is then judged signed
            why = merge(ref)
            if why:
                sys.exit('%s %s' % (ref, why))
        took = []
        for n, (sha, _) in lanes.items():
            if n not in out:
                why = merge(sha)
                if why:
                    out[n] = [why]
                else:
                    took.append(n)
        after = all_fails([c for c in courses if any(c in of[n] for n in took)])
        new = {}
        blame = {c: owner(c, {n: lanes[n][1] for n in took}) for c in after}
        # a lane also carries other courses' signed copies: an unsigned section is laid to the lane at work on that course
        took_paths = {n: lanes[n][1] for n in took}
        held = locked(sorted({p for n in took for p in lanes[n][1]}))
        for n in took:
            why = sorted(x for c in of[n] if blame.get(c) == n for x in after[c] - before[c])
            why += ['below a layer that is not green: ' + x for x in held if owner(lock_course(x), took_paths) in (n, None)]
            if why:
                new[n] = why
        if not new:
            break
        out.update(new)
    for n in took:
        print('IN   %-20s %3d files  %s' % (n, len(lanes[n][1]), ', '.join(of[n])))
    for n, why in out.items():
        print('OUT  %-20s %d reason(s)' % (n, len(why)))
        for w in why[:4]:
            print('       ' + w[:230])
    print('branch %s: %d lane(s) in, %d out' % (branch, len(took), len(out)))
    return 0


def self_test():
    t = b'a,b\n<<<<<<< HEAD\n1,2\n=======\n3,4\n>>>>>>> x\n'
    assert both_sides(t) == b'a,b\n1,2\n3,4\n'
    assert both_sides(b'a,b\n<<<<<<< HEAD\n1,2\n=======\n3,4,5\n>>>>>>> x\n') is None
    assert COURSE.match('data/plans/math-grade-5/days.csv')[1] == 'math-grade-5'
    assert COURSE.match('docs/courses/biology/u02-1.md')[1] == 'biology' and not COURSE.match('data/plans/defects.csv')
    assert owner('a-1', {'x': ['courses/a-1/d1.md'], 'y': ['courses/a-1/d1.md', 'docs/courses/a-1/s.md']}) == 'y'
    assert lock_course('data/x.csv|day:a-1:3|section:a-1:1.2') == 'a-1' and lock_course('chain check stopped: x') == ''
    assert owner('b-1', {'x': ['courses/a-1/d1.md']}) is None
    print('lane_batch self-test: ok')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('do', nargs='?', choices=['build'])
    ap.add_argument('--only', default='')
    ap.add_argument('--skip', default='')
    ap.add_argument('--first', default='', help='signed branches of the lead, merged before any lane')
    ap.add_argument('--self-test', action='store_true')
    a = ap.parse_args()
    if a.self_test:
        self_test()
    elif a.do:
        sys.exit(build(set(filter(None, a.only.split(','))), set(filter(None, a.skip.split(','))),
                       list(filter(None, a.first.split(',')))))
    else:
        ap.print_help()
