"""Remove a listed set of finished worktrees. Each one is rechecked and git never gets --force.

    python -X utf8 clear-trees.py <file with one worktree path a line> [how many]

Get the owner's yes for the list and copy each `_scratch` out first. A worktree stays when it has unsaved files, commits that are
not in main or the lead branch, or a folder link (a delete could follow a link into shared files). Do not stop it partway: a
half-removed folder has lost its `.git` file and must be finished by hand.
"""
import os, stat, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor

LEAD = 'S:/CurioClass/_work/claude'


def git(*a, cwd=LEAD):
    r = subprocess.run(['git', *a], cwd=cwd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    return r.returncode, (r.stdout + r.stderr).strip()


def link(p):
    todo = ['\\\\?\\' + os.path.abspath(p)]
    while todo:
        for e in os.scandir(todo.pop()):
            if e.stat(follow_symlinks=False).st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT:
                return e.path
            if e.is_dir(follow_symlinks=False):
                todo.append(e.path)


def one(p):
    t = time.time()
    if not os.path.isfile(p + '/.git'):
        return p, 'KEPT no .git file here'
    if git('status', '--porcelain', cwd=p) != (0, ''):
        return p, 'KEPT unsaved files'
    head = git('rev-parse', 'HEAD', cwd=p)[1]
    if all(git('merge-base', '--is-ancestor', head, r)[0] for r in ('origin/main', 'lead/lane-batches')):
        return p, 'KEPT own commits'
    got = link(p)
    if got:
        return p, 'KEPT has a link: ' + got
    code, out = git('worktree', 'remove', p)
    return p, f'removed {head[:10]} {time.time() - t:.0f}s' if not code else 'KEPT ' + out[:200]


if __name__ == '__main__':
    ps = [x.strip() for x in open(sys.argv[1], encoding='utf-8') if x.strip()]
    ps = ps[:int(sys.argv[2])] if len(sys.argv) > 2 else ps
    with ThreadPoolExecutor(4) as ex:
        for p, m in ex.map(one, ps):
            print(p, m, flush=True)
